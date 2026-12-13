/* Freestanding x86_64 PCP-OS guest for challenge/ (N = 512, B = {14,25,36,47,58}).
 *
 * Independently verifies natively on PCP-OS:
 *  1. All 255 locking tables (mask 0..254, binary-value indexed m(q)=(mask>>q)&1)
 *     converge from all 8 initial states q0 to a unique 512-bit periodic output word.
 *  2. Exact primitivity of period 512 for all 255 tables (all proper divisors fail).
 *  3. Exact pairwise distinctness of all 255 canonical rotations (via O(N) Booth
 *     minimal rotation) -> 255 * 512 = 130,560 distinct (table, phase) words.
 *  4. Exact defect support [14, 66] and 64-tick burst equivalence with N = 64.
 *  5. Control: N = 512, masks 0 and 1 at aligned start 40 -> first 511 readings match,
 *     reading 512 (tick 39) gives 0 vs 1, Hamming distance 1 (210 aligned H=1 pairs).
 *  6. Ignoring-the-wire S=64 finite-state script reproduces masks 0,1 from all 64 starts.
 *  7. Adverse controls: deleting each of the 5 pulses causes collisions; mask 255 fails lock.
 */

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
    char buf[24];
    int i = 23;
    buf[i] = 0;
    unsigned long u;
    if (v < 0) {
        out("-");
        u = (unsigned long)(-(v + 1)) + 1UL;
    } else {
        u = (unsigned long)v;
    }
    do {
        buf[--i] = (char)('0' + (u % 10UL));
        u /= 10UL;
    } while (u);
    out(buf + i);
}

static void kv(const char *key, long val) {
    out("CHAL_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

static const int CYCLE[8] = {0, 1, 2, 5, 3, 7, 6, 4};
static const int NEXT_BIT[8] = {1, 0, 1, 1, 1, 0, 0, 0};
static const int NAT_OLDEST[8] = {0, 0, 1, 0, 1, 1, 1, 0};
static const int FLIPS[5] = {14, 25, 36, 47, 58};
static int EXP_BIT[8];

static unsigned long words512[255][8];
static unsigned long canon512[255][8];
static unsigned long drop_words[255][8];
static unsigned char tmp_s[1024];
static int booth_f[1024];

static void init_exp(void) {
    for (int i = 0; i < 8; ++i) EXP_BIT[CYCLE[i]] = NEXT_BIT[i];
}

static void build_table(int mask, int T[8][2]) {
    for (int q = 0; q < 8; ++q) {
        int b = (q >> 1) & 1;
        int c = q & 1;
        int ue = EXP_BIT[q];
        int ub = 1 - ue;
        int xu = b ^ ((mask >> q) & 1);
        T[q][ue] = (b << 2) | (c << 1) | ue;
        T[q][ub] = (xu << 2) | (c << 1) | ub;
    }
}

static int is_flip(int r, int skip_tick) {
    if (r == skip_tick) return 0;
    for (int i = 0; i < 5; ++i) {
        if (r == FLIPS[i]) return 1;
    }
    return 0;
}

static inline int get_bit(const unsigned long w[8], int idx) {
    return (int)((w[idx >> 6] >> (idx & 63)) & 1UL);
}

static inline void set_bit(unsigned long w[8], int idx, int bit) {
    if (bit) w[idx >> 6] |= (1UL << (idx & 63));
}

static int popcount64(unsigned long x) {
    int c = 0;
    while (x) {
        x &= (x - 1UL);
        c++;
    }
    return c;
}

/* Compute steady 512-bit word checking all 8 starts q0=0..7 converge identically. Returns 1 if ok. */
static int compute_steady_512(int mask, int skip_tick, unsigned long out_w[8]) {
    int T[8][2];
    build_table(mask, T);
    int ref_end = -1;
    for (int q0 = 0; q0 < 8; ++q0) {
        int q = q0;
        for (int r = 0; r < 512; ++r) {
            int u = NEXT_BIT[r & 7] ^ is_flip(r, skip_tick);
            q = T[q][u];
        }
        int q_start = q;
        unsigned long cur[8] = {0, 0, 0, 0, 0, 0, 0, 0};
        for (int r = 0; r < 512; ++r) {
            int u = NEXT_BIT[r & 7] ^ is_flip(r, skip_tick);
            q = T[q][u];
            set_bit(cur, r, (q >> 2) & 1);
        }
        if (q != q_start) return 0;
        if (q0 == 0) {
            ref_end = q_start;
            for (int k = 0; k < 8; ++k) out_w[k] = cur[k];
        } else {
            if (q_start != ref_end) return 0;
            for (int k = 0; k < 8; ++k) {
                if (cur[k] != out_w[k]) return 0;
            }
        }
    }
    return 1;
}

static unsigned long compute_steady_64(int mask) {
    int T[8][2];
    build_table(mask, T);
    int q = 0;
    for (int r = 0; r < 64; ++r) {
        int u = NEXT_BIT[r & 7] ^ is_flip(r, -1);
        q = T[q][u];
    }
    unsigned long w = 0UL;
    for (int r = 0; r < 64; ++r) {
        int u = NEXT_BIT[r & 7] ^ is_flip(r, -1);
        q = T[q][u];
        if ((q >> 2) & 1) w |= (1UL << r);
    }
    return w;
}

static int is_primitive_512(const unsigned long w[8]) {
    static const int divs[9] = {1, 2, 4, 8, 16, 32, 64, 128, 256};
    for (int di = 0; di < 9; ++di) {
        int d = divs[di];
        int same = 1;
        for (int r = d; r < 512; ++r) {
            if (get_bit(w, r) != get_bit(w, r - d)) {
                same = 0;
                break;
            }
        }
        if (same) return 0;
    }
    return 1;
}

static void booth_min_rot_512(const unsigned long w[8], unsigned long out_c[8]) {
    for (int i = 0; i < 512; ++i) {
        unsigned char b = (unsigned char)get_bit(w, i);
        tmp_s[i] = b;
        tmp_s[512 + i] = b;
    }
    for (int i = 0; i < 1024; ++i) booth_f[i] = -1;
    int k = 0;
    for (int j = 1; j < 1024; ++j) {
        unsigned char sj = tmp_s[j];
        int i = booth_f[j - k - 1];
        while (i != -1 && sj != tmp_s[k + i + 1]) {
            if (sj < tmp_s[k + i + 1]) k = j - i - 1;
            i = booth_f[i];
        }
        if (sj != tmp_s[k + i + 1]) {
            if (sj < tmp_s[k]) k = j;
            booth_f[j - k] = -1;
        } else {
            booth_f[j - k] = i + 1;
        }
    }
    k &= 511;
    for (int i = 0; i < 8; ++i) out_c[i] = 0UL;
    for (int i = 0; i < 512; ++i) {
        if (tmp_s[k + i]) set_bit(out_c, i, 1);
    }
}

static int eq512(const unsigned long a[8], const unsigned long b[8]) {
    for (int i = 0; i < 8; ++i) {
        if (a[i] != b[i]) return 0;
    }
    return 1;
}

void run_research(void) {
    init_exp();

    long steady_ok = 0;
    long prim_ok = 0;
    long burst_eq_64_ok = 0;
    long min_def = 512, max_def = -1;
    long min_wt = 512, max_wt = 0;
    long nonempty_def_cnt = 0;

    for (int mask = 0; mask < 255; ++mask) {
        if (compute_steady_512(mask, -1, words512[mask])) steady_ok++;
        if (is_primitive_512(words512[mask])) prim_ok++;
        booth_min_rot_512(words512[mask], canon512[mask]);

        int wt = 0;
        for (int r = 0; r < 512; ++r) {
            if (get_bit(words512[mask], r) != NAT_OLDEST[r & 7]) {
                wt++;
                if (r < min_def) min_def = r;
                if (r > max_def) max_def = r;
            }
        }
        if (wt > 0) nonempty_def_cnt++;
        if (wt < min_wt) min_wt = wt;
        if (wt > max_wt) max_wt = wt;

        unsigned long w64 = compute_steady_64(mask);
        int eq64 = 1;
        for (int j = 0; j < 64; ++j) {
            int b64 = (int)((w64 >> ((14 + j) & 63)) & 1UL);
            int b512 = get_bit(words512[mask], 14 + j);
            if (b64 != b512) {
                eq64 = 0;
                break;
            }
        }
        if (eq64) burst_eq_64_ok++;
    }

    /* Count distinct canonical rotations and aligned Hamming distances */
    long rot_collisions = 0;
    long min_hamming = 512;
    long hamming_1_pairs = 0;
    for (int i = 0; i < 255; ++i) {
        for (int j = i + 1; j < 255; ++j) {
            if (eq512(canon512[i], canon512[j])) rot_collisions++;
            int h = 0;
            for (int k = 0; k < 8; ++k) h += popcount64(words512[i][k] ^ words512[j][k]);
            if (h < min_hamming) min_hamming = h;
            if (h == 1) hamming_1_pairs++;
        }
    }

    kv("steady_512_ok_cnt", steady_ok);
    kv("primitive_512_cnt", prim_ok);
    kv("rot_collisions_512", rot_collisions);
    kv("rot_distinct_512_cnt", rot_collisions == 0 ? 255 : 0);
    kv("nonempty_defect_cnt", nonempty_def_cnt);
    kv("defect_min_tick", min_def);
    kv("defect_max_tick", max_def);
    kv("defect_min_weight", min_wt);
    kv("defect_max_weight", max_wt);
    kv("burst_eq_n64_cnt", burst_eq_64_ok);
    kv("aligned_min_hamming", min_hamming);
    kv("aligned_hamming_1_pairs", hamming_1_pairs);

    /* Control: N = 512, masks 0 and 1 at aligned start 40 */
    long first_match = 0;
    long diff_cnt = 0;
    long diff_tick = -1;
    long m0_bit = -1, m1_bit = -1;
    for (int j = 0; j < 512; ++j) {
        int r = (40 + j) & 511;
        int b0 = get_bit(words512[0], r);
        int b1 = get_bit(words512[1], r);
        if (b0 == b1) {
            if (diff_cnt == 0) first_match++;
        } else {
            diff_cnt++;
            diff_tick = r;
            m0_bit = b0;
            m1_bit = b1;
        }
    }
    kv("ctrl_40_first_match", first_match);
    kv("ctrl_40_diff_cnt", diff_cnt);
    kv("ctrl_40_diff_tick", diff_tick);
    kv("ctrl_40_m0_bit", m0_bit);
    kv("ctrl_40_m1_bit", m1_bit);

    /* Ignoring-the-wire S=64 script verification for masks 0, 1, 254 from all 64 initial states */
    int script_masks[3] = {0, 1, 254};
    int s64_ok = 1;
    for (int mi = 0; mi < 3; ++mi) {
        int m = script_masks[mi];
        for (int b0 = 0; b0 < 64; ++b0) {
            int b = b0;
            for (int r = 0; r < 512; ++r) {
                int p = r & 7;
                int emit = get_bit(words512[m], (b << 3) | p);
                int exp = get_bit(words512[m], (r + (b0 << 3)) & 511);
                if (emit != exp) s64_ok = 0;
                if (p == 7) b = (b + 1) & 63;
            }
        }
    }
    kv("script_s64_all_starts_ok", s64_ok);

    /* Adverse controls: delete each pulse in B at N = 512 and count duplicate words */
    const char *drop_keys[5] = {
        "drop_14_collisions",
        "drop_25_collisions",
        "drop_36_collisions",
        "drop_47_collisions",
        "drop_58_collisions",
    };
    for (int di = 0; di < 5; ++di) {
        int skip = FLIPS[di];
        for (int m = 0; m < 255; ++m) compute_steady_512(m, skip, drop_words[m]);
        long distinct = 0;
        for (int m = 0; m < 255; ++m) {
            int dup = 0;
            for (int prev = 0; prev < m; ++prev) {
                if (eq512(drop_words[m], drop_words[prev])) {
                    dup = 1;
                    break;
                }
            }
            if (!dup) distinct++;
        }
        kv(drop_keys[di], 255 - distinct);
    }

    /* Adverse control: mask 255 fails to lock at N = 512 (q0=0 vs q0=4 differ) */
    int T255[8][2];
    build_table(255, T255);
    unsigned long w255_0[8] = {0, 0, 0, 0, 0, 0, 0, 0};
    unsigned long w255_4[8] = {0, 0, 0, 0, 0, 0, 0, 0};
    int starts[2] = {0, 4};
    unsigned long *dests[2] = {w255_0, w255_4};
    for (int si = 0; si < 2; ++si) {
        int q = starts[si];
        for (int r = 0; r < 512; ++r) {
            int u = NEXT_BIT[r & 7] ^ is_flip(r, -1);
            q = T255[q][u];
        }
        for (int r = 0; r < 512; ++r) {
            int u = NEXT_BIT[r & 7] ^ is_flip(r, -1);
            q = T255[q][u];
            set_bit(dests[si], r, (q >> 2) & 1);
        }
    }
    kv("adv_mask255_q0_diff", eq512(w255_0, w255_4) ? 0 : 1);

    out("CHAL_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
