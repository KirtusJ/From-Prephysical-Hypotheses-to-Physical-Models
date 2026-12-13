/* Freestanding bare-metal x86_64 PCP-OS research guest for the bounded
 * TLRU storage ACR (toy_universe/storage/).
 *
 * Independent C implementation (zero libc/stdlib dependencies) using exact
 * 128-bit ring arithmetic (lo, hi) up to L=96, verifying:
 *  - SC1: Vacuum B_0 stationary-storage no-go (all 255 4-bit perturbations).
 *  - SC2: All-ones B_1 freezing (all 255 4-bit perturbations) + 64 bidirectional
 *         11-wall permanence tests.
 *  - SC3: B_(4,6) positive construction: arbitrary-delay k=1..5 non-destructive
 *         elastic reflection on L=96, repeated 2-probe query on L=88, and
 *         right-side GL0 reflection on L=64.
 *  - SC4: 6-bit P=6 stationary catalog (20 wall + 11 wall-free), 22/22 wall-free
 *         demolition queries, 0/62 clean state switches, 8/8 GR+GL pass-throughs,
 *         and time-reversed ballistic write of ST_wf=(00010,00001).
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
    out("ST_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

/* 128-bit ring state represented as two 64-bit limbs (bits 0..63 in lo, 64..L-1 in hi) */
typedef struct { u64 lo; u64 hi; } Ring;

static Ring r_zero(void) { Ring r = {0UL, 0UL}; return r; }
static Ring r_xor(Ring a, Ring b) { Ring r = {a.lo ^ b.lo, a.hi ^ b.hi}; return r; }
static Ring r_and(Ring a, Ring b) { Ring r = {a.lo & b.lo, a.hi & b.hi}; return r; }
static int r_eq(Ring a, Ring b) { return a.lo == b.lo && a.hi == b.hi; }
static int r_nonzero(Ring a) { return a.lo != 0UL || a.hi != 0UL; }

static int r_get(Ring a, int i) {
    return (i < 64) ? (int)((a.lo >> i) & 1UL) : (int)((a.hi >> (i - 64)) & 1UL);
}

static Ring r_set(Ring a, int i) {
    if (i < 64) a.lo |= (1UL << i);
    else a.hi |= (1UL << (i - 64));
    return a;
}

static Ring r_from_mask_at(u64 mask, int pos) {
    Ring r = r_zero();
    for (int b = 0; b < 32; ++b) {
        if ((mask >> b) & 1UL) r = r_set(r, pos + b);
    }
    return r;
}

static int r_popcount(Ring a, int L) {
    int c = 0;
    for (int i = 0; i < L; ++i) if (r_get(a, i)) ++c;
    return c;
}

static Ring r_rot(Ring a, int sh, int L) {
    sh = ((sh % L) + L) % L;
    Ring r = r_zero();
    for (int i = 0; i < L; ++i) {
        if (r_get(a, i)) r = r_set(r, (i + sh) % L);
    }
    return r;
}

static Ring r_tile4(int pat, int L) {
    Ring r = r_zero();
    for (int i = 0; i < L; ++i) {
        if ((pat >> (i % 4)) & 1) r = r_set(r, i);
    }
    return r;
}

static Ring r_step54(Ring prev, Ring curr, int L) {
    Ring nxt = r_zero();
    for (int i = 0; i < L; ++i) {
        int l = r_get(curr, (i + L - 1) % L);
        int c = r_get(curr, i);
        int r = r_get(curr, (i + 1) % L);
        int p = r_get(prev, i);
        int f = c ^ ((l | r) ? 1 : 0);
        if (p ^ f) nxt = r_set(nxt, i);
    }
    return nxt;
}

static int r_has_wall11(Ring x0, Ring x1, int L) {
    Ring both = r_and(x0, x1);
    for (int i = 0; i < L; ++i) {
        if (r_get(both, i) && r_get(both, (i + 1) % L)) return 1;
    }
    return 0;
}

/* Fast 64-bit step for L <= 64 */
static u64 step54_64(u64 prev, u64 curr, int L) {
    u64 mask = (L == 64) ? ~0UL : ((1UL << L) - 1UL);
    u64 left = ((curr << 1) | (curr >> (L - 1))) & mask;
    u64 right = ((curr >> 1) | (curr << (L - 1))) & mask;
    return (prev ^ curr ^ (left | right)) & mask;
}

static u64 tile4_64(int pat, int L) {
    u64 r = 0UL;
    for (int i = 0; i < L; ++i) if ((pat >> (i % 4)) & 1) r |= (1UL << i);
    return r;
}

static int pop64(u64 x) {
    int c = 0;
    while (x) { x &= (x - 1UL); ++c; }
    return c;
}

static u64 rot64(u64 x, int sh, int L) {
    sh = ((sh % L) + L) % L;
    if (sh == 0) return x;
    u64 mask = (L == 64) ? ~0UL : ((1UL << L) - 1UL);
    return ((x << sh) | (x >> (L - sh))) & mask;
}

static int has_wall11_64(u64 x0, u64 x1, int L) {
    u64 b = x0 & x1;
    u64 mask = (L == 64) ? ~0UL : ((1UL << L) - 1UL);
    u64 rot1 = ((b << 1) | (b >> (L - 1))) & mask;
    return (b & rot1) != 0UL;
}

static Ring g_bg96[100];
static Ring g_bg88[96];
static u64 g_bg64[80];
static int g_wall_m0[32], g_wall_m1[32], g_wf_m0[32], g_wf_m1[32];

void run_research(void) {
    /* SC1: Vacuum B_0 stationary-storage no-go (L=64, 255 4-bit perturbations) */
    long sc1_exp = 0, sc1_trap = 0;
    u64 box64 = 0xFUL << 30;
    for (u64 m0 = 0; m0 < 16; ++m0) {
        for (u64 m1 = 0; m1 < 16; ++m1) {
            if (m0 == 0 && m1 == 0) continue;
            u64 p = m0 << 30, c = m1 << 30;
            int esc = 0;
            for (int t = 2; t < 16; ++t) {
                u64 nx = step54_64(p, c, 64);
                if (nx & ~box64) esc = 1;
                p = c; c = nx;
            }
            if (esc) ++sc1_exp; else ++sc1_trap;
        }
    }
    kv("sc1_vacuum_escaped", sc1_exp);
    kv("sc1_vacuum_trapped", sc1_trap);

    /* SC2: All-ones B_1 transport no-go (L=32) + 64 bidirectional 11-wall checks (L=12) */
    long sc2_trap = 0, sc2_esc = 0;
    u64 all1_32 = (1UL << 32) - 1UL;
    u64 box32 = 0xFUL << 14;
    for (u64 m0 = 0; m0 < 16; ++m0) {
        for (u64 m1 = 0; m1 < 16; ++m1) {
            if (m0 == 0 && m1 == 0) continue;
            u64 p = all1_32 ^ (m0 << 14), c = all1_32 ^ (m1 << 14);
            int esc = 0;
            for (int t = 2; t < 32; ++t) {
                u64 nx = step54_64(p, c, 32);
                if ((nx ^ all1_32) & ~box32) esc = 1;
                p = c; c = nx;
            }
            if (esc) ++sc2_esc; else ++sc2_trap;
        }
    }
    kv("sc2_b1_trapped", sc2_trap);
    kv("sc2_b1_escaped", sc2_esc);

    long sc2_wall_ok = 0;
    u64 wbits = (1UL << 5) | (1UL << 6);
    for (u64 ext = 0; ext < 64; ++ext) {
        u64 x0 = wbits | (ext & 0x1FUL) | (((ext >> 5) & 1UL) << 7);
        u64 x1 = wbits | ((ext * 37UL) & 0x1FUL) | (((ext * 13UL) & 0x1FUL) << 7);
        x1 = (x1 & 0xFFFUL) | wbits;
        int ok = 1;
        u64 p = x0, c = x1;
        for (int t = 2; t < 22; ++t) {
            u64 nx = step54_64(p, c, 12);
            if ((nx & wbits) != wbits) ok = 0;
            p = c; c = nx;
        }
        p = x1; c = x0;
        for (int t = 2; t < 22; ++t) {
            u64 nx = step54_64(p, c, 12);
            if ((nx & wbits) != wbits) ok = 0;
            p = c; c = nx;
        }
        if (ok) ++sc2_wall_ok;
    }
    kv("sc2_wall11_bidir_ok", sc2_wall_ok);

    /* SC3: Positive construction in B_(4,6) */
    g_bg96[0] = r_tile4(0x1, 96);
    g_bg96[1] = r_tile4(0x4, 96);
    for (int t = 2; t < 96; ++t) g_bg96[t] = r_step54(g_bg96[t - 2], g_bg96[t - 1], 96);

    int mem_pos = 52;
    Ring m1_0 = r_from_mask_at(0x6UL, mem_pos); /* 00110 */
    Ring m1_1 = r_from_mask_at(0x3UL, mem_pos); /* 00011 */
    Ring mem_win = r_from_mask_at(0x1FUL, mem_pos);

    long delays_ok = 0;
    for (int k = 1; k <= 5; ++k) {
        int sep = 4 * (k + 2);
        int g_pos = mem_pos - sep;
        int t_obs = 12 * (k + 2);
        Ring g0 = r_from_mask_at(0x1UL, g_pos);
        Ring g1 = r_from_mask_at(0x2UL, g_pos);
        Ring p0 = r_xor(g_bg96[0], g0), c0 = r_xor(g_bg96[1], g1);
        Ring p1 = r_xor(p0, m1_0), c1 = r_xor(c0, m1_1);
        for (int t = 2; t <= t_obs + 1; ++t) {
            Ring n0 = r_step54(p0, c0, 96);
            Ring n1 = r_step54(p1, c1, 96);
            p0 = c0; c0 = n0;
            p1 = c1; c1 = n1;
        }
        /* Now p0,p1 are at t_obs; c0,c1 are at t_obs+1 */
        Ring d0 = r_xor(p0, g_bg96[t_obs]);
        Ring d1 = r_xor(p1, g_bg96[t_obs]);
        Ring d1_nxt = r_xor(c1, g_bg96[t_obs + 1]);
        Ring exp0 = r_set(r_zero(), mem_pos + sep);
        Ring exp1 = r_set(r_set(r_set(r_zero(), g_pos), mem_pos + 1), mem_pos + 2);
        int intact = r_eq(r_and(d1, mem_win), m1_0) && r_eq(r_and(d1_nxt, mem_win), m1_1);
        if (r_eq(d0, exp0) && r_eq(d1, exp1) && intact) ++delays_ok;
    }
    kv("sc3_arbitrary_delays_ok", delays_ok);

    /* Repeated 2-probe query on L=88 at t=90 */
    g_bg88[0] = r_tile4(0x1, 88);
    g_bg88[1] = r_tile4(0x4, 88);
    for (int t = 2; t < 94; ++t) g_bg88[t] = r_step54(g_bg88[t - 2], g_bg88[t - 1], 88);
    Ring p10 = r_from_mask_at(0x1UL, 24), p11 = r_from_mask_at(0x2UL, 24);
    Ring p20 = r_from_mask_at(0x1UL, 8), p21 = r_from_mask_at(0x2UL, 8);
    Ring m20 = r_from_mask_at(0x6UL, 44), m21 = r_from_mask_at(0x3UL, 44);
    Ring m2win = r_from_mask_at(0x1FUL, 44);
    Ring a0 = r_xor(g_bg88[0], r_xor(p10, p20)), a1 = r_xor(g_bg88[1], r_xor(p11, p21));
    Ring b0 = r_xor(a0, m20), b1 = r_xor(a1, m21);
    for (int t = 2; t <= 91; ++t) {
        Ring na = r_step54(a0, a1, 88);
        Ring nb = r_step54(b0, b1, 88);
        a0 = a1; a1 = na;
        b0 = b1; b1 = nb;
    }
    Ring da90 = r_xor(a0, g_bg88[90]);
    Ring db90 = r_xor(b0, g_bg88[90]);
    Ring db91 = r_xor(b1, g_bg88[91]);
    Ring exp_a90 = r_set(r_set(r_zero(), 68), 84);
    Ring exp_b90 = r_set(r_set(r_set(r_set(r_zero(), 4), 20), 45), 46);
    int p2_ok = r_eq(da90, exp_a90) && r_eq(db90, exp_b90) &&
                r_eq(r_and(db90, m2win), m20) && r_eq(r_and(db91, m2win), m21);
    kv("sc3_2probe_exact_ok", p2_ok);

    /* Right-side GL0 reflection on L=64 at t=48 */
    g_bg64[0] = tile4_64(0x1, 64);
    g_bg64[1] = tile4_64(0x4, 64);
    for (int t = 2; t < 75; ++t) g_bg64[t] = step54_64(g_bg64[t - 2], g_bg64[t - 1], 64);
    u64 gl0 = 0x8UL << 44, gl1 = 0x4UL << 44;
    u64 mr0 = 0x6UL << 28, mr1 = 0x3UL << 28;
    u64 rp0 = g_bg64[0] ^ gl0, rc0 = g_bg64[1] ^ gl1;
    u64 rp1 = rp0 ^ mr0, rc1 = rc0 ^ mr1;
    for (int t = 2; t <= 49; ++t) {
        u64 n0 = step54_64(rp0, rc0, 64);
        u64 n1 = step54_64(rp1, rc1, 64);
        rp0 = rc0; rc0 = n0;
        rp1 = rc1; rc1 = n1;
    }
    u64 rd0 = rp0 ^ g_bg64[48];
    u64 rd1 = rp1 ^ g_bg64[48];
    u64 rd1n = rc1 ^ g_bg64[49];
    int right_ok = (pop64(rd0) == 1 && (rd0 < (1UL << 28))) &&
                   (pop64(rd1) == 3 && ((rd1 & (0x1FUL << 28)) == mr0) && ((rd1n & (0x1FUL << 28)) == mr1) && ((rd1 >> 33) != 0UL));
    kv("sc3_right_side_GL0_ok", right_ok);

    /* SC4: 6-bit P=6 stationary catalog + wall-free queries + switches + GR+GL + reversed write */
    int n_wall = 0, n_wf = 0;
    for (int m0 = 0; m0 < 64; ++m0) {
        for (int m1 = 0; m1 < 64; ++m1) {
            if (m0 == 0 && m1 == 0) continue;
            if (((m0 | m1) & 0xF) == 0) continue;
            u64 x0 = g_bg64[0] ^ ((u64)m0 << 32);
            u64 x1 = g_bg64[1] ^ ((u64)m1 << 32);
            u64 p = x0, c = x1;
            for (int t = 2; t <= 7; ++t) {
                u64 nx = step54_64(p, c, 64);
                p = c; c = nx;
            }
            if ((p ^ g_bg64[6]) == ((u64)m0 << 32) && (c ^ g_bg64[7]) == ((u64)m1 << 32)) {
                if (has_wall11_64(x0, x1, 64)) {
                    g_wall_m0[n_wall] = m0; g_wall_m1[n_wall] = m1; ++n_wall;
                } else {
                    g_wf_m0[n_wf] = m0; g_wf_m1[n_wf] = m1; ++n_wf;
                }
            }
        }
    }
    kv("sc4_catalog_total", n_wall + n_wf);
    kv("sc4_catalog_wall", n_wall);
    kv("sc4_catalog_wallfree", n_wf);

    long wf_clean = 0, wf_exp = 0, switches = 0;
    u64 cmask = ((1UL << 20) - 1UL) << 24;
    u64 g_m0s[2] = {0x1UL, 0x2UL}, g_m1s[2] = {0x2UL, 0x4UL};
    for (int kind = 0; kind < 2; ++kind) {
        int cnt = (kind == 0) ? n_wall : n_wf;
        for (int idx = 0; idx < cnt; ++idx) {
            u64 sd0 = (u64)(kind == 0 ? g_wall_m0[idx] : g_wf_m0[idx]) << 32;
            u64 sd1 = (u64)(kind == 0 ? g_wall_m1[idx] : g_wf_m1[idx]) << 32;
            for (int gi = 0; gi < 2; ++gi) {
                u64 p = g_bg64[0] ^ (g_m0s[gi] << 12) ^ sd0;
                u64 c = g_bg64[1] ^ (g_m1s[gi] << 12) ^ sd1;
                u64 d60 = 0, d61 = 0, d66 = 0, d67 = 0;
                for (int t = 2; t <= 67; ++t) {
                    u64 nx = step54_64(p, c, 64);
                    if (t == 60) d60 = nx ^ g_bg64[60];
                    if (t == 61) d61 = nx ^ g_bg64[61];
                    if (t == 66) d66 = nx ^ g_bg64[66];
                    if (t == 67) d67 = nx ^ g_bg64[67];
                    p = c; c = nx;
                }
                int w60 = pop64(d60), w66 = pop64(d66);
                if (kind == 1) {
                    if (w60 <= 8 && w66 <= 8) ++wf_clean; else ++wf_exp;
                }
                if (w60 <= 10 && w66 <= 10) {
                    u64 m60 = d60 & cmask, m61 = d61 & cmask;
                    u64 m66 = d66 & cmask, m67 = d67 & cmask;
                    if (m60 == m66 && m61 == m67 && (m60 != sd0 || m61 != sd1)) ++switches;
                }
            }
        }
    }
    kv("sc4_wf_clean", wf_clean);
    kv("sc4_wf_explosive", wf_exp);
    kv("sc4_clean_switches", switches);

    /* 2-glider GR + GL head-on collisions (8 tests) */
    long gl_pass = 0, gl_stat = 0;
    u64 l_m0s[2] = {0x8UL, 0x10UL}, l_m1s[2] = {0x4UL, 0x8UL};
    u64 mid24 = ((1UL << 24) - 1UL) << 20;
    for (int gi = 0; gi < 2; ++gi) {
        u64 rd0 = g_m0s[gi] << 12, rd1 = g_m1s[gi] << 12;
        for (int li = 0; li < 2; ++li) {
            for (int sub = 0; sub < 2; ++sub) {
                u64 ld0, ld1;
                if (sub == 0) {
                    ld0 = l_m0s[li] << 48; ld1 = l_m1s[li] << 48;
                } else {
                    u64 tp = g_bg64[0] ^ (l_m0s[li] << 48), tc = g_bg64[1] ^ (l_m1s[li] << 48);
                    u64 s3 = 0, s4 = 0;
                    for (int t = 2; t <= 4; ++t) {
                        u64 nx = step54_64(tp, tc, 64);
                        if (t == 3) s3 = nx;
                        if (t == 4) s4 = nx;
                        tp = tc; tc = nx;
                    }
                    ld0 = rot64(s3 ^ g_bg64[3], -2, 64);
                    ld1 = rot64(s4 ^ g_bg64[4], -2, 64);
                }
                u64 p = g_bg64[0] ^ rd0 ^ ld0, c = g_bg64[1] ^ rd1 ^ ld1;
                u64 d60 = 0, d66 = 0;
                for (int t = 2; t <= 66; ++t) {
                    u64 nx = step54_64(p, c, 64);
                    if (t == 60) d60 = nx ^ g_bg64[60];
                    if (t == 66) d66 = nx ^ g_bg64[66];
                    p = c; c = nx;
                }
                if (pop64(d60) == 2 && (d60 & mid24) == 0UL) ++gl_pass;
                else if ((d60 & mid24) != 0UL && (d60 & mid24) == (d66 & mid24)) ++gl_stat;
            }
        }
    }
    kv("sc4_gr_gl_passthrough", gl_pass);
    kv("sc4_gr_gl_created_stat", gl_stat);

    /* Time-reversed ballistic write of wall-free ST_wf = (00010, 00001) at pos 32 */
    u64 f0 = g_bg64[0] ^ (0x1UL << 16) ^ (0x2UL << 32);
    u64 f1 = g_bg64[1] ^ (0x2UL << 16) ^ (0x1UL << 32);
    u64 fp = f0, fc = f1;
    for (int t = 2; t <= 49; ++t) {
        u64 nx = step54_64(fp, fc, 64);
        fp = fc; fc = nx;
    }
    /* fp = fwd[48], fc = fwd[49] */
    u64 deb48 = fp ^ g_bg64[48];
    long deb_wt = pop64(deb48);
    int lo = 64, hi = -1;
    for (int i = 0; i < 64; ++i) {
        if ((deb48 >> i) & 1UL) { if (i < lo) lo = i; if (i > hi) hi = i; }
    }
    long deb_span = hi - lo + 1;
    u64 rp = fc, rc = fp;
    for (int t = 2; t <= 49; ++t) {
        u64 nx = step54_64(rp, rc, 64);
        rp = rc; rc = nx;
    }
    int rev_ok = (rp == f1 && rc == f0 && !has_wall11_64(fc, fp, 64)) ? 1 : 0;
    kv("sc4_rev_write_debris_wt", deb_wt);
    kv("sc4_rev_write_debris_span", deb_span);
    kv("sc4_rev_write_exact_ok", rev_ok);

    out("ST_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
