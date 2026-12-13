/* Freestanding bare-metal x86_64 PCP-OS research guest for reference67/:
 * Autonomous Local Reference Growth via Discrete Photon-Gravity Coalescence (PGC-Exact).
 *
 * Independent C implementation (zero libc/stdlib, pure exact integer arithmetic,
 * Floyd tortoise-hare cycle detection on packed u64 states) verifying all 4 checks
 * against reference67/checks_output.json:
 *   - REF1: Exact reversible Liouville ceiling across all 255 nonzero radius-1
 *           boolean predicates on {0,1}^L for L = 6, 9, 11, 13.
 *   - REF2: Exact 9-bit / radius-2 locality audit (512 core patterns, 0 mismatches,
 *           radius-1 insufficiency witness) + exhaustive PGC-Exact verification across
 *           all aperiodic unmarked binary rings for L = 7, 8, 9, 10, 11, 13, 15
 *           (44,826 aperiodic states: unique count, 0 wipeouts, 0 drift, exact clock=L).
 *   - REF3: Explicit adversarial multi-marker witnesses (L=8 antipodal phase-lock
 *           '00100101', L=15 asymmetric 2:1 photon-pressure resonance '000001001001101').
 *   - REF4: Exact k-sheeted periodic covers (L=6 k=2 -> clock 3; L=12 k=3 -> clock 4),
 *           zero-photon freeze, and exhaustive off-manifold scan of all 16,383 nonempty
 *           photon configs on L=7 single marker (127 span1, 16256 span2, 0 drift, 494
 *           clock-corrupted, plus explicit sym-2 witness intervals [1, 6]).
 */

typedef unsigned long u64;

static long syscall3(long n, long a, const char *s, long len) {
    long r;
    __asm__ volatile("syscall"
                     : "=a"(r)
                     : "a"(n), "D"(a), "S"(s), "d"(len)
                     : "rcx", "r11", "memory");
    return r;
}

static void out(const char *s) {
    int n = 0;
    while (s[n]) ++n;
    while (n) {
        long k = syscall3(1, 1, s, n);
        if (k <= 0) return;
        s += k;
        n -= k;
    }
}

static void out_long(long v) {
    char buf[28];
    int i = 27;
    buf[i] = 0;
    u64 u;
    if (v < 0) {
        out("-");
        u = (u64)(-(v + 1)) + 1UL;
    } else {
        u = (u64)v;
    }
    do {
        buf[--i] = (char)('0' + (u % 10UL));
        u /= 10UL;
    } while (u);
    out(buf + i);
}

static void kv(const char *key, long val) {
    out("REF_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

/* Pack (M, R, L) for ring size n <= 16 into a single u64:
 *   bits  0..15: M
 *   bits 16..31: R
 *   bits 32..47: L
 */
static u64 pack_state(int m, int r, int l) {
    return ((u64)(m & 0xFFFF)) | (((u64)(r & 0xFFFF)) << 16) | (((u64)(l & 0xFFFF)) << 32);
}

static int popcount16(int x) {
    int c = 0;
    while (x) { x &= (x - 1); ++c; }
    return c;
}

static u64 step_pgc_packed(u64 st, int n) {
    int M = (int)(st & 0xFFFF);
    int R = (int)((st >> 16) & 0xFFFF);
    int Lw = (int)((st >> 32) & 0xFFFF);

    signed char d[16];
    unsigned char swL[16], swR[16];
    unsigned char r_at[16], l_at[16];

    for (int i = 0; i < n; ++i) {
        int im1 = (i + n - 1) % n;
        int ip1 = (i + 1) % n;
        r_at[i] = (unsigned char)((R >> im1) & 1);
        l_at[i] = (unsigned char)((Lw >> ip1) & 1);
        if ((M >> i) & 1) {
            if (r_at[i] && !l_at[i]) d[i] = -1;
            else if (l_at[i] && !r_at[i]) d[i] = +1;
            else d[i] = 0;
        } else {
            d[i] = 0;
        }
        swL[i] = 0;
        swR[i] = 0;
    }
    for (int i = 0; i < n; ++i) {
        int j = (i + 1) % n;
        if (((M >> i) & 1) && ((M >> j) & 1) && d[i] == +1 && d[j] == -1) {
            swL[i] = 1;
            swR[j] = 1;
        }
    }

    /* arr_mask[i]: bit0 = from i-1, bit1 = from i, bit2 = from i+1 */
    unsigned char arr_mask[16];
    unsigned char arr_cnt[16];
    for (int i = 0; i < n; ++i) { arr_mask[i] = 0; arr_cnt[i] = 0; }
    for (int i = 0; i < n; ++i) {
        if (!((M >> i) & 1)) continue;
        if (swL[i]) {
            arr_mask[i] |= 2;
            ++arr_cnt[i];
        } else if (swR[i]) {
            /* absorbed into i-1 */
        } else if (d[i] == 0) {
            arr_mask[i] |= 2;
            ++arr_cnt[i];
        } else if (d[i] == +1) {
            int tgt = (i + 1) % n;
            arr_mask[tgt] |= 1;
            ++arr_cnt[tgt];
        } else {
            int tgt = (i + n - 1) % n;
            arr_mask[tgt] |= 4;
            ++arr_cnt[tgt];
        }
    }

    int nM = 0, nR = 0, nL = 0;
    for (int i = 0; i < n; ++i) {
        if (arr_cnt[i]) nM |= (1 << i);
    }

    for (int i = 0; i < n; ++i) {
        int im1 = (i + n - 1) % n;
        int ip1 = (i + 1) % n;
        if (!((M >> i) & 1)) {
            if (arr_cnt[i] == 0) {
                if (r_at[i]) nR |= (1 << i);
                if (l_at[i]) nL |= (1 << i);
            } else if (arr_cnt[i] == 1) {
                if (arr_mask[i] & 1) {
                    if (r_at[i] || l_at[i]) nR |= (1 << i);
                } else {
                    if (l_at[i] || r_at[i]) nL |= (1 << i);
                }
            }
        } else {
            if (swL[i] || swR[i]) {
                /* annihilated */
            } else if (d[i] == 0) {
                if (r_at[i] && !(arr_mask[i] & 1)) nL |= (1 << i);
                if (l_at[i] && !(arr_mask[i] & 4)) nR |= (1 << i);
            } else if (d[i] == +1) {
                if (arr_cnt[ip1] == 1) nR |= (1 << ip1);
            } else if (d[i] == -1) {
                if (arr_cnt[im1] == 1) nL |= (1 << im1);
            }
        }
    }
    return pack_state(nM, nR, nL);
}

/* Rotate a bitmask of width n left by shift s */
static int rotl_n(int x, int s, int n) {
    int full = (1 << n) - 1;
    return ((x << s) | (x >> (n - s))) & full;
}

static int min_rot_period(u64 st, int n) {
    int M = (int)(st & 0xFFFF);
    int R = (int)((st >> 16) & 0xFFFF);
    int Lw = (int)((st >> 32) & 0xFFFF);
    for (int d = 1; d < n; ++d) {
        if (n % d != 0) continue;
        if (rotl_n(M, d, n) == M && rotl_n(R, d, n) == R && rotl_n(Lw, d, n) == Lw)
            return d;
    }
    return n;
}

/* Floyd cycle finder: returns (mu = transient length, lam = period, entry_state) */
static void find_cycle(u64 x0, int n, int *out_mu, int *out_lam, u64 *out_entry, int *mono_viol) {
    u64 slow = step_pgc_packed(x0, n);
    u64 fast = step_pgc_packed(slow, n);
    int prev_m = popcount16((int)(x0 & 0xFFFF));
    int cm = popcount16((int)(slow & 0xFFFF));
    if (cm > prev_m || cm == 0) *mono_viol = 1;
    prev_m = cm;

    while (slow != fast) {
        slow = step_pgc_packed(slow, n);
        cm = popcount16((int)(slow & 0xFFFF));
        if (cm > prev_m || cm == 0) *mono_viol = 1;
        prev_m = cm;
        fast = step_pgc_packed(step_pgc_packed(fast, n), n);
    }
    int mu = 0;
    slow = x0;
    while (slow != fast) {
        slow = step_pgc_packed(slow, n);
        fast = step_pgc_packed(fast, n);
        ++mu;
    }
    int lam = 1;
    fast = step_pgc_packed(slow, n);
    while (slow != fast) {
        fast = step_pgc_packed(fast, n);
        ++lam;
    }
    *out_mu = mu;
    *out_lam = lam;
    *out_entry = slow;
}

/* =========================================================================
 * CHECK 1: Reversible Liouville Ceiling across all 255 radius-1 predicates
 * ========================================================================= */
static unsigned char g_trip_cnt[8192][8];

static int best_r1_unique_count(int L) {
    int total = 1 << L;
    for (int x = 0; x < total; ++x) {
        for (int b = 0; b < 8; ++b) g_trip_cnt[x][b] = 0;
        for (int i = 0; i < L; ++i) {
            int l = (x >> ((i + L - 1) % L)) & 1;
            int c = (x >> i) & 1;
            int r = (x >> ((i + 1) % L)) & 1;
            ++g_trip_cnt[x][(l << 2) | (c << 1) | r];
        }
    }
    int best = 0;
    for (int rule = 1; rule < 256; ++rule) {
        int u_cnt = 0;
        for (int x = 0; x < total; ++x) {
            int s = 0;
            for (int b = 0; b < 8; ++b) {
                if ((rule >> b) & 1) {
                    s += g_trip_cnt[x][b];
                    if (s > 1) break;
                }
            }
            if (s == 1) ++u_cnt;
        }
        if (u_cnt > best) best = u_cnt;
    }
    return best;
}

static void run_ref1(void) {
    kv("ref1_L6_max_unique", best_r1_unique_count(6));
    kv("ref1_L9_max_unique", best_r1_unique_count(9));
    kv("ref1_L11_max_unique", best_r1_unique_count(11));
    kv("ref1_L13_max_unique", best_r1_unique_count(13));
}

/* =========================================================================
 * CHECK 2: Exact 9-bit / radius-2 locality audit + exhaustive PGC-Exact
 * ========================================================================= */
static unsigned char g_seen_rep[32768];

static void run_ref2(void) {
    /* 1. Exact 9-bit / radius-2 locality audit on L=7 */
    int mismatches = 0;
    for (int code = 0; code < 512; ++code) {
        int m_m1 = (code >> 0) & 1;
        int m_0  = (code >> 1) & 1;
        int m_p1 = (code >> 2) & 1;
        int r_m2 = (code >> 3) & 1;
        int r_m1 = (code >> 4) & 1;
        int r_0  = (code >> 5) & 1;
        int l_0  = (code >> 6) & 1;
        int l_p1 = (code >> 7) & 1;
        int l_p2 = (code >> 8) & 1;

        int first_out = -1;
        for (int ext = 0; ext < 3; ++ext) {
            int M = 0, R = 0, Lw = 0;
            for (int i = 0; i < 7; ++i) {
                if ((i % 2 == 0) ? (ext & 1) : ((ext >> 1) & 1)) M |= (1 << i);
                if ((i % 2 == 1) ? (ext & 1) : ((ext >> 1) & 1)) R |= (1 << i);
                if ((ext & 1) ^ ((ext >> 1) & 1)) Lw |= (1 << i);
            }
            /* Set 9 core bits */
            M = (M & ~((1<<6)|(1<<0)|(1<<1))) | (m_m1<<6) | (m_0<<0) | (m_p1<<1);
            R = (R & ~((1<<5)|(1<<6)|(1<<0))) | (r_m2<<5) | (r_m1<<6) | (r_0<<0);
            Lw = (Lw & ~((1<<0)|(1<<1)|(1<<2))) | (l_0<<0) | (l_p1<<1) | (l_p2<<2);
            u64 nxt = step_pgc_packed(pack_state(M, R, Lw), 7);
            int o0 = (int)((nxt & 1UL) | (((nxt >> 16) & 1UL) << 1) | (((nxt >> 32) & 1UL) << 2));
            if (first_out == -1) first_out = o0;
            else if (o0 != first_out) { ++mismatches; break; }
        }
    }
    /* Radius-1 insufficiency witness on L=7 */
    u64 w1 = step_pgc_packed(pack_state(1<<6, 0, 1<<0), 7);
    u64 w2 = step_pgc_packed(pack_state(1<<6, 1<<5, 1<<0), 7);
    int r1_insuff = ((((w1 & 1UL) | (((w1>>16)&1UL)<<1) | (((w1>>32)&1UL)<<2))) !=
                     (((w2 & 1UL) | (((w2>>16)&1UL)<<1) | (((w2>>32)&1UL)<<2)))) ? 1 : 0;

    kv("ref2_locality_9bit_mismatches", mismatches);
    kv("ref2_radius1_insufficient", r1_insuff);

    /* 2. Exhaustive PGC-Exact on L in {7, 8, 9, 10, 11, 13, 15} */
    const int Ls[7] = {7, 8, 9, 10, 11, 13, 15};
    long tot_wipe = 0, tot_mono_viol = 0, tot_drift = 0, tot_clk_viol = 0;

    for (int li = 0; li < 7; ++li) {
        int L = Ls[li];
        int full = (1 << L) - 1;
        for (int i = 0; i <= full; ++i) g_seen_rep[i] = 0;

        long aper = 0, uniq = 0, multi_sym = 0, multi_asym = 0;
        for (int mask = 1; mask < full; ++mask) {
            int best = mask, cur = mask, per_rot = L;
            for (int r = 1; r < L; ++r) {
                cur = ((cur << 1) | (cur >> (L - 1))) & full;
                if (cur == mask && per_rot == L) per_rot = r;
                if (cur < best) best = cur;
            }
            if (per_rot < L || g_seen_rep[best]) continue;
            g_seen_rep[best] = 1;
            aper += L;

            u64 x0 = pack_state(best, best, best);
            int mu = 0, lam = 0, mv = 0;
            u64 entry = 0;
            find_cycle(x0, L, &mu, &lam, &entry, &mv);
            if (mv) tot_mono_viol += L;

            int cnt = popcount16((int)(entry & 0xFFFF));
            if (cnt == 0) {
                tot_wipe += L;
            } else if (cnt == 1) {
                uniq += L;
                /* Check position span and exact inter-hit interval == L */
                int pos_mask = 0;
                int last_hit = -1;
                int clk_ok = (lam == L || lam == 2 * L) ? 1 : 0;
                u64 cur_s = entry;
                for (int s = 0; s < 2 * lam; ++s) {
                    int msk = (int)(cur_s & 0xFFFF);
                    int rsk = (int)((cur_s >> 16) & 0xFFFF);
                    int lsk = (int)((cur_s >> 32) & 0xFFFF);
                    if (s < lam) pos_mask |= msk;
                    int pos = 0;
                    while (!((msk >> pos) & 1)) ++pos;
                    if (((rsk >> ((pos + L - 1) % L)) & 1) || ((lsk >> ((pos + 1) % L)) & 1)) {
                        if (last_hit != -1 && (s - last_hit) != L) clk_ok = 0;
                        last_hit = s;
                    }
                    cur_s = step_pgc_packed(cur_s, L);
                }
                if (popcount16(pos_mask) > 2) tot_drift += L;
                if (!clk_ok || last_hit == -1) tot_clk_viol += L;
            } else {
                if (min_rot_period(entry, L) < L) multi_sym += L;
                else multi_asym += L;
            }
        }
        if (L == 7)  kv("ref2_L7_unique", uniq);
        if (L == 8)  kv("ref2_L8_unique", uniq);
        if (L == 9)  kv("ref2_L9_unique", uniq);
        if (L == 10) {
            kv("ref2_L10_unique", uniq);
            kv("ref2_L10_multi_sym", multi_sym);
            kv("ref2_L10_multi_asym", multi_asym);
        }
        if (L == 11) kv("ref2_L11_unique", uniq);
        if (L == 13) kv("ref2_L13_unique", uniq);
        if (L == 15) {
            kv("ref2_L15_aperiodic", aper);
            kv("ref2_L15_unique", uniq);
            kv("ref2_L15_multi_sym", multi_sym);
            kv("ref2_L15_multi_asym", multi_asym);
        }
    }
    kv("ref2_total_wipeouts", tot_wipe);
    kv("ref2_total_mono_violations", tot_mono_viol);
    kv("ref2_total_drifting", tot_drift);
    kv("ref2_total_clock_violations", tot_clk_viol);
}

/* =========================================================================
 * CHECK 3: Adversarial Multi-Marker Witnesses (L=8 antipodal & L=15 2:1)
 * ========================================================================= */
static int parse_bits_msb(const char *s) {
    int len = 0;
    while (s[len]) ++len;
    int m = 0;
    for (int i = 0; i < len; ++i) {
        if (s[len - 1 - i] == '1') m |= (1 << i);
    }
    return m;
}

static void run_ref3(void) {
    /* L=15 2:1 pressure resonance witness: '000001001001101' */
    int m15 = parse_bits_msb("000001001001101");
    int mu15 = 0, lam15 = 0, mv15 = 0;
    u64 ent15 = 0;
    find_cycle(pack_state(m15, m15, m15), 15, &mu15, &lam15, &ent15, &mv15);
    int eM = (int)(ent15 & 0xFFFF);
    int eR = (int)((ent15 >> 16) & 0xFFFF);
    int eL = (int)((ent15 >> 32) & 0xFFFF);
    int p0 = -1, p1 = -1;
    for (int i = 0; i < 15; ++i) {
        if ((eM >> i) & 1) { if (p0 == -1) p0 = i; else p1 = i; }
    }
    kv("ref3_L15_res_transient", mu15);
    kv("ref3_L15_res_period", lam15);
    kv("ref3_L15_res_markers", popcount16(eM));
    kv("ref3_L15_res_gap0", p1 - p0);
    kv("ref3_L15_res_gap1", 15 - (p1 - p0));
    kv("ref3_L15_res_photons", popcount16(eR) + popcount16(eL));
    kv("ref3_L15_res_rot_period", min_rot_period(ent15, 15));

    /* L=8 antipodal phase-lock witness: '00100101' */
    int m8 = parse_bits_msb("00100101");
    int mu8 = 0, lam8 = 0, mv8 = 0;
    u64 ent8 = 0;
    find_cycle(pack_state(m8, m8, m8), 8, &mu8, &lam8, &ent8, &mv8);
    kv("ref3_L8_antip_period", lam8);
    kv("ref3_L8_antip_markers", popcount16((int)(ent8 & 0xFFFF)));
    kv("ref3_L8_antip_rot_period", min_rot_period(ent8, 8));
}

/* =========================================================================
 * CHECK 4: Periodic Covers & Off-Manifold Exhaustive Scan
 * ========================================================================= */
static void run_ref4(void) {
    /* Periodic covers: L=6 k=2 '100100', L=12 k=3 '100010001000' */
    const char *cbits[2] = {"100100", "100010001000"};
    const int cL[2] = {6, 12};
    int intervals[2] = {-1, -1};
    for (int ci = 0; ci < 2; ++ci) {
        int L = cL[ci];
        int m = parse_bits_msb(cbits[ci]);
        int mu = 0, lam = 0, mv = 0;
        u64 ent = 0;
        find_cycle(pack_state(m, m, m), L, &mu, &lam, &ent, &mv);
        int pos0 = 0;
        while (!(((int)(ent & 0xFFFF) >> pos0) & 1)) ++pos0;
        int h0 = -1, h1 = -1;
        u64 cur = ent;
        for (int s = 0; s <= 2 * lam; ++s) {
            int rsk = (int)((cur >> 16) & 0xFFFF);
            int lsk = (int)((cur >> 32) & 0xFFFF);
            if (((rsk >> ((pos0 + L - 1) % L)) & 1) || ((lsk >> ((pos0 + 1) % L)) & 1)) {
                if (h0 == -1) h0 = s;
                else if (h1 == -1) { h1 = s; break; }
            }
            cur = step_pgc_packed(cur, L);
        }
        intervals[ci] = h1 - h0;
    }
    kv("ref4_L6_2cover_clock", intervals[0]);
    kv("ref4_L12_3cover_clock", intervals[1]);

    /* Zero-photon freeze on L=7 */
    u64 z0 = pack_state((1 << 0) | (1 << 2), 0, 0);
    kv("ref4_zero_photon_frozen", (step_pgc_packed(z0, 7) == z0) ? 1 : 0);

    /* Exhaustive off-manifold scan of ALL 16,383 nonempty photon configs on L=7 single marker */
    int sp1 = 0, sp2 = 0, drf = 0, ccor = 0;
    for (int rm = 0; rm < 128; ++rm) {
        for (int lm = 0; lm < 128; ++lm) {
            if (rm == 0 && lm == 0) continue;
            int mu = 0, lam = 0, mv = 0;
            u64 ent = 0;
            find_cycle(pack_state(1, rm, lm), 7, &mu, &lam, &ent, &mv);
            int pos_mask = 0;
            int last_hit = -1;
            int clk_ok = 1;
            u64 cur = ent;
            for (int s = 0; s < 2 * lam; ++s) {
                int msk = (int)(cur & 0xFFFF);
                int rsk = (int)((cur >> 16) & 0xFFFF);
                int lsk = (int)((cur >> 32) & 0xFFFF);
                if (s < lam) pos_mask |= msk;
                int pos = 0;
                while (!((msk >> pos) & 1)) ++pos;
                if (((rsk >> ((pos + 6) % 7)) & 1) || ((lsk >> ((pos + 1) % 7)) & 1)) {
                    if (last_hit != -1 && (s - last_hit) != 7) clk_ok = 0;
                    last_hit = s;
                }
                cur = step_pgc_packed(cur, 7);
            }
            int sp = popcount16(pos_mask);
            if (sp == 1) ++sp1;
            else if (sp == 2) ++sp2;
            else ++drf;
            if (!clk_ok) ++ccor;
        }
    }
    kv("ref4_off_L7_span1", sp1);
    kv("ref4_off_L7_span2", sp2);
    kv("ref4_off_L7_drifting", drf);
    kv("ref4_off_L7_clock_corrupted", ccor);

    /* Explicit sym-2 clock-corruption witness on L=7: R=[1,1,0,0,0,0,0], L=[1,0,0,0,0,0,1] */
    u64 cs = pack_state(1, (1 << 0) | (1 << 1), (1 << 0) | (1 << 6));
    int min_iv = 99, max_iv = 0, lh = -1;
    for (int s = 0; s < 14; ++s) {
        int rsk = (int)((cs >> 16) & 0xFFFF);
        int lsk = (int)((cs >> 32) & 0xFFFF);
        if (((rsk >> 6) & 1) || ((lsk >> 1) & 1)) {
            if (lh != -1) {
                int df = s - lh;
                if (df < min_iv) min_iv = df;
                if (df > max_iv) max_iv = df;
            }
            lh = s;
        }
        cs = step_pgc_packed(cs, 7);
    }
    kv("ref4_sym2_min_interval", min_iv);
    kv("ref4_sym2_max_interval", max_iv);
}

void _start(void) {
    run_ref1();
    run_ref2();
    run_ref3();
    run_ref4();
    out("REF_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
}
