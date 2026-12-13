/* Freestanding bare-metal x86_64 PCP-OS research guest for the compact
 * TLRU selection & measure-underdetermination ACR (toy_universe/selection/).
 *
 * Independent C implementation (zero libc/stdlib, pure exact integer arithmetic)
 * verifying:
 *  - SEL-1: L=6 TLRU-bulk D6xZ2 unlabeled classes (T=6 -> 237, T=7 -> 240),
 *           exact rational projective inconsistency TV = 39/395, exact mu_iso
 *           blk2 cell p00 != 1/16, and exact 47 projective D6xZ2 orbit families.
 *  - SEL-2: L=8 T=10 Janus-S (3965 labeled -> 176 D8xZ2 classes), exact rational
 *           Bayes accuracy under mu_lab (past > fut) and mu_iso (past < fut:
 *           exact natural sign flip!), plus exact strongest-negative class check.
 *  - SEL-3: L=8 PH-sub (46 labeled -> 7 D8 classes): exact measure-free T=20
 *           (100%) and P=3360 (50%) invariants vs exact T=30 rational sensitivity
 *           span across strictly positive D8-invariant measures.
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
    out("SEL_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

static long abs_l(long x) { return x < 0 ? -x : x; }

static long gcd_l(long a, long b) {
    a = abs_l(a); b = abs_l(b);
    while (b != 0) { long t = a % b; a = b; b = t; }
    return a == 0 ? 1 : a;
}

static int step_54R(int prev, int curr, int L) {
    int nxt = 0;
    for (int i = 0; i < L; ++i) {
        int l = (curr >> ((i + L - 1) % L)) & 1;
        int c = (curr >> i) & 1;
        int r = (curr >> ((i + 1) % L)) & 1;
        int p = (prev >> i) & 1;
        if (p ^ (c ^ ((l | r) ? 1 : 0))) nxt |= (1 << i);
    }
    return nxt;
}

static int is_indep(int mask, int L) {
    return (mask & ((mask << 1) | (mask >> (L - 1)))) == 0;
}

static int window3(int mask, int i, int L) {
    int l = (mask >> ((i + L - 1) % L)) & 1;
    int c = (mask >> i) & 1;
    int r = (mask >> ((i + 1) % L)) & 1;
    return (l << 2) | (c << 1) | r;
}

static int reader_M0(int rA, int rC, int rB) {
    if (rA == 5 && rB == 7 && (rC == 1 || rC == 4)) return 1;
    if (rA == 7 && rB == 5 && (rC == 1 || rC == 4)) return -1;
    return 0;
}

static int rot_ring(int x, int k, int L) {
    k = ((k % L) + L) % L;
    int m = (1 << L) - 1;
    return ((x << k) | (x >> (L - k))) & m;
}

static int rev_ring(int x, int L) {
    int o = 0;
    for (int i = 0; i < L; ++i) if ((x >> i) & 1) o |= (1 << (L - 1 - i));
    return o;
}

/* Pack up to 7 6-bit slices into a single u64 for fast exact canonical comparison */
static u64 canon_L6(const unsigned char *s, int T) {
    u64 best = ~0UL;
    for (int rev_t = 0; rev_t < 2; ++rev_t) {
        for (int flip_s = 0; flip_s < 2; ++flip_s) {
            for (int k = 0; k < 6; ++k) {
                u64 code = 0UL;
                for (int t = 0; t < T; ++t) {
                    int v = s[rev_t ? (T - 1 - t) : t];
                    if (flip_s) v = rev_ring(v, 6);
                    v = rot_ring(v, k, 6);
                    code = (code << 6) | (u64)v;
                }
                if (code < best) best = code;
            }
        }
    }
    return best;
}

/* Canonicalize 10 8-bit slices (80 bits) into (hi64, lo16) */
typedef struct { u64 hi; unsigned short lo; } Key80;

static int k80_lt(Key80 a, Key80 b) {
    return (a.hi < b.hi) || (a.hi == b.hi && a.lo < b.lo);
}

static int k80_eq(Key80 a, Key80 b) {
    return a.hi == b.hi && a.lo == b.lo;
}

static Key80 canon_L8_T10(const unsigned char *s) {
    Key80 best = {~0UL, 0xFFFFU};
    for (int rev_t = 0; rev_t < 2; ++rev_t) {
        for (int flip_s = 0; flip_s < 2; ++flip_s) {
            for (int k = 0; k < 8; ++k) {
                u64 hi = 0UL;
                unsigned short lo = 0U;
                for (int t = 0; t < 10; ++t) {
                    int v = s[rev_t ? (9 - t) : t];
                    if (flip_s) v = rev_ring(v, 8);
                    v = rot_ring(v, k, 8);
                    if (t < 8) hi = (hi << 8) | (u64)v;
                    else lo = (unsigned short)((lo << 8) | v);
                }
                Key80 cur = {hi, lo};
                if (k80_lt(cur, best)) best = cur;
            }
        }
    }
    return best;
}

/* Static BSS buffers */
static unsigned char g_cyl7[4096][7];
static u64 g_k6[4096], g_k7[4096];
static u64 g_u6[300], g_u7[300];
static int g_c6_sz[300], g_c7_sz[300];
static int g_id6[4096], g_id7[4096];

static int g_phi[4096];
static unsigned char g_vis[4096];
static int g_orb_reps[300];

static unsigned char g_janus[4096][10];
static Key80 g_jk[4096];
static Key80 g_ju[256];
static int g_jc_sz[256];
static int g_jid[4096];

static void run_sel1(void) {
    int L = 6, n = 64, N = 4096;
    for (int s0 = 0; s0 < n; ++s0) {
        for (int s1 = 0; s1 < n; ++s1) {
            int idx = (s0 << 6) | s1;
            g_cyl7[idx][0] = (unsigned char)s0;
            g_cyl7[idx][1] = (unsigned char)s1;
            for (int t = 2; t < 7; ++t) {
                g_cyl7[idx][t] = (unsigned char)step_54R(g_cyl7[idx][t - 2], g_cyl7[idx][t - 1], L);
            }
            g_phi[idx] = (s1 << 6) | g_cyl7[idx][2];
            g_k6[idx] = canon_L6(g_cyl7[idx], 6);
            g_k7[idx] = canon_L6(g_cyl7[idx], 7);
        }
    }

    int nu6 = 0, nu7 = 0;
    for (int i = 0; i < N; ++i) {
        int f6 = -1;
        for (int j = 0; j < nu6; ++j) if (g_u6[j] == g_k6[i]) { f6 = j; break; }
        if (f6 < 0) { f6 = nu6++; g_u6[f6] = g_k6[i]; g_c6_sz[f6] = 0; }
        g_id6[i] = f6;
        g_c6_sz[f6] += 1;

        int f7 = -1;
        for (int j = 0; j < nu7; ++j) if (g_u7[j] == g_k7[i]) { f7 = j; break; }
        if (f7 < 0) { f7 = nu7++; g_u7[f7] = g_k7[i]; g_c7_sz[f7] = 0; }
        g_id7[i] = f7;
        g_c7_sz[f7] += 1;
    }
    kv("sel1_classes_T6", nu6);
    kv("sel1_classes_T7", nu7);

    /* Exact rational TV(marg_6(mu_iso_7), mu_iso_6):
     * Each class size divides 24 (|D_6 x Z_2| = 24).
     * Scale weights by D = 24 * nu6 * nu7:
     *   w6_scaled[i] = (24 / c6_sz[id6[i]]) * nu7
     *   w7_scaled[i] = (24 / c7_sz[id7[i]]) * nu6
     * TV = sum_i |w7_scaled[i] - w6_scaled[i]| / (2 * 24 * nu6 * nu7)
     */
    long tv_num = 0, n_diff = 0;
    for (int i = 0; i < N; ++i) {
        long w6s = (24L / g_c6_sz[g_id6[i]]) * (long)nu7;
        long w7s = (24L / g_c7_sz[g_id7[i]]) * (long)nu6;
        if (w6s != w7s) ++n_diff;
        tv_num += abs_l(w7s - w6s);
    }
    long tv_den = 2L * 24L * (long)nu6 * (long)nu7;
    long g = gcd_l(tv_num, tv_den);
    kv("sel1_proj_tv_num", tv_num / g);
    kv("sel1_proj_tv_den", tv_den / g);
    kv("sel1_proj_diff_histories", n_diff);

    /* Exact p00 of blk2 at t=2 under mu_iso(T=6): scale by 24 * nu6 */
    long p00_num = 0;
    for (int i = 0; i < N; ++i) {
        int s2 = g_cyl7[i][2];
        int x = (((s2 >> 0) & 1) << 1) | ((s2 >> 1) & 1);
        int y = (((s2 >> 3) & 1) << 1) | ((s2 >> 4) & 1);
        if (x == 0 && y == 0) p00_num += (24L / g_c6_sz[g_id6[i]]);
    }
    long p00_den = 24L * (long)nu6;
    long gp = gcd_l(p00_num, p00_den);
    kv("sel1_mu_iso_p00_num", p00_num / gp);
    kv("sel1_mu_iso_p00_den", p00_den / gp);

    /* Exact dynamical Phi-orbits & D6xZ2 projective orbit families */
    for (int i = 0; i < N; ++i) g_vis[i] = 0;
    long norb = 0;
    int nfam = 0;
    for (int st = 0; st < N; ++st) {
        if (g_vis[st]) continue;
        ++norb;
        int cur = st;
        int best = 1 << 20;
        while (!g_vis[cur]) {
            g_vis[cur] = 1;
            int a = cur >> 6, b = cur & 63;
            for (int sw = 0; sw < 2; ++sw) {
                int aa = sw ? b : a, bb = sw ? a : b;
                for (int fl = 0; fl < 2; ++fl) {
                    int a1 = fl ? rev_ring(aa, 6) : aa;
                    int b1 = fl ? rev_ring(bb, 6) : bb;
                    for (int k = 0; k < 6; ++k) {
                        int code = (rot_ring(a1, k, 6) << 6) | rot_ring(b1, k, 6);
                        if (code < best) best = code;
                    }
                }
            }
            cur = g_phi[cur];
        }
        int seen = 0;
        for (int f = 0; f < nfam; ++f) if (g_orb_reps[f] == best) { seen = 1; break; }
        if (!seen) g_orb_reps[nfam++] = best;
    }
    kv("sel1_phi_orbits", norb);
    kv("sel1_projective_orbit_families", nfam);
}

static void run_sel2(void) {
    int L = 8, T = 10, n = 256;
    unsigned char indep8[256];
    for (int x = 0; x < 256; ++x) indep8[x] = (unsigned char)is_indep(x, 8);

    int nj = 0;
    for (int s0 = 0; s0 < n; ++s0) {
        if (!indep8[s0]) continue;
        for (int s1 = 0; s1 < n; ++s1) {
            unsigned char seq[10];
            seq[0] = (unsigned char)s0;
            seq[1] = (unsigned char)s1;
            for (int t = 2; t < T; ++t) seq[t] = (unsigned char)step_54R(seq[t - 2], seq[t - 1], L);
            if (indep8[seq[T - 1]]) {
                for (int t = 0; t < T; ++t) g_janus[nj][t] = seq[t];
                g_jk[nj] = canon_L8_T10(seq);
                ++nj;
            }
        }
    }
    kv("sel2_janus_labeled", nj);

    int nju = 0;
    for (int i = 0; i < nj; ++i) {
        int found = -1;
        for (int j = 0; j < nju; ++j) if (k80_eq(g_ju[j], g_jk[i])) { found = j; break; }
        if (found < 0) { found = nju++; g_ju[found] = g_jk[i]; g_jc_sz[found] = 0; }
        g_jid[i] = found;
        g_jc_sz[found] += 1;
    }
    kv("sel2_janus_classes", nju);

    /* Exact rational Bayes accuracy at t=3, dt=-2/+2 under mu_lab (w=1) and mu_iso (w = 32 / class_sz) */
    long lp[8][2], lf[8][2], ip[8][2], ifut[8][2];
    for (int r = 0; r < 8; ++r) lp[r][0] = lp[r][1] = lf[r][0] = lf[r][1] = ip[r][0] = ip[r][1] = ifut[r][0] = ifut[r][1] = 0;

    for (int idx = 0; idx < nj; ++idx) {
        long w_iso = 32L / g_jc_sz[g_jid[idx]];
        int s3 = g_janus[idx][3], s1 = g_janus[idx][1], s5 = g_janus[idx][5];
        for (int i = 0; i < L; ++i) {
            int r = window3(s3, i, L);
            int ep = (s1 >> i) & 1;
            int ef = (s5 >> i) & 1;
            lp[r][ep] += 1;
            lf[r][ef] += 1;
            ip[r][ep] += w_iso;
            ifut[r][ef] += w_iso;
        }
    }

    long bl_p = 0, bl_f = 0, bi_p = 0, bi_f = 0;
    for (int r = 0; r < 8; ++r) {
        bl_p += (lp[r][0] >= lp[r][1]) ? lp[r][0] : lp[r][1];
        bl_f += (lf[r][0] >= lf[r][1]) ? lf[r][0] : lf[r][1];
        bi_p += (ip[r][0] >= ip[r][1]) ? ip[r][0] : ip[r][1];
        bi_f += (ifut[r][0] >= ifut[r][1]) ? ifut[r][0] : ifut[r][1];
    }
    long lab_tot = (long)nj * 8L;
    long iso_tot = (long)nju * 32L * 8L;
    long g1 = gcd_l(bl_p, lab_tot), g2 = gcd_l(bl_f, lab_tot);
    long g3 = gcd_l(bi_p, iso_tot), g4 = gcd_l(bi_f, iso_tot);
    kv("sel2_mulab_bp_num", bl_p / g1);
    kv("sel2_mulab_bp_den", lab_tot / g1);
    kv("sel2_mulab_bf_num", bl_f / g2);
    kv("sel2_mulab_bf_den", lab_tot / g2);
    kv("sel2_muiso_bp_num", bi_p / g3);
    kv("sel2_muiso_bp_den", iso_tot / g3);
    kv("sel2_muiso_bf_num", bi_f / g4);
    kv("sel2_muiso_bf_den", iso_tot / g4);
    kv("sel2_natural_bayes_sign_flip", (bl_p > bl_f && bi_p < bi_f) ? 1 : 0);
}

static void run_sel3(void) {
    int L = 8;
    int cls_rep[16], cls_sz[16], ncls = 0;
    int t20_ok = 1, t20_fire = 0, fp_ok = 1;
    long low_num = 0, low_den = 0, high_num = 0, high_den = 0;
    int n30_arr[16], f30_arr[16];

    for (int s = 1; s < 256; ++s) {
        if (!is_indep(s, L)) continue;
        /* Canonicalize seed s under D_8 */
        int best = 256;
        for (int fl = 0; fl < 2; ++fl) {
            int s1 = fl ? rev_ring(s, L) : s;
            for (int k = 0; k < L; ++k) {
                int r = rot_ring(s1, k, L);
                if (r < best) best = r;
            }
        }
        int cid = -1;
        for (int c = 0; c < ncls; ++c) if (cls_rep[c] == best) { cid = c; break; }
        if (cid < 0) { cid = ncls++; cls_rep[cid] = best; cls_sz[cid] = 0; }
        cls_sz[cid] += 1;
    }
    kv("sel3_phsub_D8_classes", ncls);

    int low_cid = -1, high_cid = -1;
    for (int c = 0; c < ncls; ++c) {
        int s = cls_rep[c];
        int seq[40];
        seq[0] = 0; seq[1] = s;
        int P = -1;
        for (int step = 2; step < 38; ++step) {
            seq[step] = step_54R(seq[step - 2], seq[step - 1], L);
            if (P < 0 && seq[step - 1] == 0 && seq[step] == s) P = step - 1;
        }
        seq[P + 1] = step_54R(seq[P - 1], seq[P], L);
        int n20 = 0, f20 = 0, n30 = 0, f30 = 0, nfp = 0, ffp = 0;
        for (int t = 2; t <= 14; ++t) {
            for (int i = 0; i < L; ++i) {
                int v = reader_M0(window3(seq[t - 1], i, L), window3(seq[t], i, L), window3(seq[t + 1], i, L));
                if (v == 1) { ++n30; if (t <= 9) ++n20; }
                else if (v == -1) { ++f30; if (t <= 9) ++f20; }
            }
        }
        for (int t = 1; t <= P; ++t) {
            for (int i = 0; i < L; ++i) {
                int v = reader_M0(window3(seq[t - 1], i, L), window3(seq[t], i, L), window3(seq[t + 1], i, L));
                if (v == 1) ++nfp; else if (v == -1) ++ffp;
            }
        }
        if (f20 != 0) t20_ok = 0;
        if (n20 > 0) ++t20_fire;
        if (nfp != ffp) fp_ok = 0;
        n30_arr[c] = n30;
        f30_arr[c] = f30;
        if (n30 + f30 > 0) {
            if (n30 == f30) low_cid = c;
            if (f30 == 0) high_cid = c;
        }
    }
    kv("sel3_T20_measure_free_ok", t20_ok);
    kv("sel3_T20_firing_classes", t20_fire);
    kv("sel3_P3360_measure_free_ok", fp_ok);

    /* Compute exact T=30 rational accuracies under w_c = 1/700 + (99/100 if c==target) -> scale by 700: 1 + 693*(c==target) */
    for (int c = 0; c < ncls; ++c) {
        long wl = 1L + (c == low_cid ? 693L : 0L);
        long wh = 1L + (c == high_cid ? 693L : 0L);
        low_num += wl * n30_arr[c];
        low_den += wl * (n30_arr[c] + f30_arr[c]);
        high_num += wh * n30_arr[c];
        high_den += wh * (n30_arr[c] + f30_arr[c]);
    }
    long gl = gcd_l(low_num, low_den), gh = gcd_l(high_num, high_den);
    kv("sel3_T30_low_num", low_num / gl);
    kv("sel3_T30_low_den", low_den / gl);
    kv("sel3_T30_high_num", high_num / gh);
    kv("sel3_T30_high_den", high_den / gh);
}

void run_research(void) {
    run_sel1();
    run_sel2();
    run_sel3();
    out("SEL_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
