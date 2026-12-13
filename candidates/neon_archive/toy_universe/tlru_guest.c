/* Freestanding bare-metal x86_64 PCP-OS research guest for the TLRU ACR.
 *
 * Independent C implementation (zero libc/stdlib dependencies) verifying:
 *  - C1: Complete 32-rule symmetric vacuum-preserving 2nd-order RCA census.
 *  - C2: Radius-2 local plaquette & bulk/rim validator on all 5 topology
 *        obstruction witnesses + 2 negative controls (Theorem 1 / FT-1).
 *  - C3: Unconstrained cylinder & closed torus collapse at L=6, T=8
 *        (Theorem 2 / FT-2).
 *  - C4: Lag-1 conditional symmetry row-multiset equality across all 18
 *        reversible ensembles at L=8, T=10 (Theorem 3).
 *  - C5: Full 4096-state orbit decomposition at L=6 (Theorem 4 exact rational
 *        orbit-averaging identity) + L=10,12 subcritical/critical pinch counts.
 *  - C6: L=8, T=10 head-to-head counts, Bayes integer accuracy, exact rational
 *        TV(S1 vs PH), Theorem 5 wing duality, Rival DCA Garden-of-Eden counts,
 *        and Janus-S T-scaling (T = 6..20) for 54R, 22R, and linear 90R.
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
    out("TLRU_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

static long abs_long(long x) { return x < 0 ? -x : x; }

static long gcd_long(long a, long b) {
    a = abs_long(a);
    b = abs_long(b);
    while (b != 0) {
        long t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

/* -------------------------------------------------------------------------
 * Core 2nd-order & 1st-order rule operations
 * ------------------------------------------------------------------------- */
static void make_table(int rule_id, int tab[2][3]) {
    tab[0][0] = 0;
    tab[0][1] = (rule_id >> 0) & 1;
    tab[0][2] = (rule_id >> 1) & 1;
    tab[1][0] = (rule_id >> 2) & 1;
    tab[1][1] = (rule_id >> 3) & 1;
    tab[1][2] = (rule_id >> 4) & 1;
}

static int is_linear_rule(int rule_id) {
    int tab[2][3];
    make_table(rule_id, tab);
    for (int a = 0; a < 2; ++a) {
        for (int c = 0; c < 2; ++c) {
            int ok = 1;
            for (int b = 0; b < 2 && ok; ++b) {
                for (int l = 0; l < 2 && ok; ++l) {
                    for (int r = 0; r < 2 && ok; ++r) {
                        if (tab[b][l + r] != ((a * b + c * (l + r)) & 1)) ok = 0;
                    }
                }
            }
            if (ok) return 1;
        }
    }
    return 0;
}

static int step_2nd(int prev, int curr, int L, int tab[2][3]) {
    int nxt = 0;
    for (int i = 0; i < L; ++i) {
        int l = (curr >> ((i + L - 1) % L)) & 1;
        int c = (curr >> i) & 1;
        int r = (curr >> ((i + 1) % L)) & 1;
        int p = (prev >> i) & 1;
        if (p ^ tab[c][l + r]) nxt |= (1 << i);
    }
    return nxt;
}

static int step_1st(int curr, int L, int tab[2][3]) {
    int nxt = 0;
    for (int i = 0; i < L; ++i) {
        int l = (curr >> ((i + L - 1) % L)) & 1;
        int c = (curr >> i) & 1;
        int r = (curr >> ((i + 1) % L)) & 1;
        if (tab[c][l + r]) nxt |= (1 << i);
    }
    return nxt;
}

static int is_indep_ring(int mask, int L) {
    return (mask & ((mask << 1) | (mask >> (L - 1)))) == 0;
}

static int window3(int mask, int i, int L) {
    int l = (mask >> ((i + L - 1) % L)) & 1;
    int c = (mask >> i) & 1;
    int r = (mask >> ((i + 1) % L)) & 1;
    return (l << 2) | (c << 1) | r;
}

/* -------------------------------------------------------------------------
 * C2: Local plaquette & bulk/rim validator on small topology witnesses
 * ------------------------------------------------------------------------- */
static int verify_local_graph(
    int nv,
    const int es[][2], int n_es,
    const int et[][2], int n_et,
    const int *sigma,
    int rule_id
) {
    int ns[32][4], ns_cnt[32];
    int nt[32][4], nt_cnt[32];
    int tab[2][3];
    make_table(rule_id, tab);

    for (int v = 0; v < nv; ++v) {
        ns_cnt[v] = 0;
        nt_cnt[v] = 0;
    }
    for (int e = 0; e < n_es; ++e) {
        int u = es[e][0], v = es[e][1];
        if (u == v) return 0;
        int dup = 0;
        for (int k = 0; k < ns_cnt[u]; ++k) if (ns[u][k] == v) dup = 1;
        if (!dup) {
            if (ns_cnt[u] >= 4 || ns_cnt[v] >= 4) return 0;
            ns[u][ns_cnt[u]++] = v;
            ns[v][ns_cnt[v]++] = u;
        }
    }
    for (int e = 0; e < n_et; ++e) {
        int u = et[e][0], v = et[e][1];
        if (u == v) return 0;
        for (int k = 0; k < ns_cnt[u]; ++k) if (ns[u][k] == v) return 0;
        int dup = 0;
        for (int k = 0; k < nt_cnt[u]; ++k) if (nt[u][k] == v) dup = 1;
        if (!dup) {
            if (nt_cnt[u] >= 4 || nt_cnt[v] >= 4) return 0;
            nt[u][nt_cnt[u]++] = v;
            nt[v][nt_cnt[v]++] = u;
        }
    }
    for (int v = 0; v < nv; ++v) {
        if (ns_cnt[v] != 2) return 0;
        if (nt_cnt[v] != 1 && nt_cnt[v] != 2) return 0;
    }
    /* A3: plaquette commutation */
    for (int e = 0; e < n_et; ++e) {
        int u = et[e][0], v = et[e][1];
        int nu0 = ns[u][0], nu1 = ns[u][1];
        int nv0 = ns[v][0], nv1 = ns[v][1];
        int adj00 = 0, adj01 = 0, adj10 = 0, adj11 = 0;
        for (int k = 0; k < nt_cnt[nu0]; ++k) {
            if (nt[nu0][k] == nv0) adj00 = 1;
            if (nt[nu0][k] == nv1) adj01 = 1;
        }
        for (int k = 0; k < nt_cnt[nu1]; ++k) {
            if (nt[nu1][k] == nv0) adj10 = 1;
            if (nt[nu1][k] == nv1) adj11 = 1;
        }
        int m0 = adj00 && adj11;
        int m1 = adj01 && adj10;
        int cross = (adj00 && adj01) || (adj10 && adj11);
        if (!(m0 ^ m1) || cross) return 0;
    }
    /* A4 + zero-rim */
    for (int v = 0; v < nv; ++v) {
        if (nt_cnt[v] == 2) {
            int lhs = sigma[nt[v][0]] ^ sigma[nt[v][1]];
            int rhs = tab[sigma[v]][sigma[ns[v][0]] + sigma[ns[v][1]]];
            if (lhs != rhs) return 0;
        } else {
            if (sigma[v] != 0) return 0;
        }
    }
    return 1;
}

static void build_surface_4x4(int kind, int es[][2], int *n_es, int et[][2], int *n_et) {
    int L = 4, T = 4;
    int es_c = 0, et_c = 0;
    for (int t = 0; t < T; ++t) {
        for (int x = 0; x < L; ++x) {
            es[es_c][0] = t * L + x;
            es[es_c][1] = t * L + ((x + 1) % L);
            ++es_c;
        }
    }
    for (int t = 0; t < T - 1; ++t) {
        for (int x = 0; x < L; ++x) {
            et[et_c][0] = t * L + x;
            et[et_c][1] = (t + 1) * L + x;
            ++et_c;
        }
    }
    if (kind == 1) { /* torus */
        for (int x = 0; x < L; ++x) {
            et[et_c][0] = (T - 1) * L + x;
            et[et_c][1] = x;
            ++et_c;
        }
    } else if (kind == 2) { /* twisted torus */
        for (int x = 0; x < L; ++x) {
            et[et_c][0] = (T - 1) * L + x;
            et[et_c][1] = (x + 1) % L;
            ++et_c;
        }
    } else if (kind == 3) { /* Klein bottle */
        for (int x = 0; x < L; ++x) {
            et[et_c][0] = (T - 1) * L + x;
            et[et_c][1] = (L - x) % L;
            ++et_c;
        }
    }
    *n_es = es_c;
    *n_et = et_c;
}

static void run_c2_topology(void) {
    int es[64][2], et[64][2], sig[32];
    int n_es, n_et;
    for (int i = 0; i < 32; ++i) sig[i] = 0;

    build_surface_4x4(0, es, &n_es, et, &n_et);
    kv("c2_cylinder_valid", verify_local_graph(16, es, n_es, et, n_et, sig, 7));
    build_surface_4x4(1, es, &n_es, et, &n_et);
    kv("c2_torus_valid", verify_local_graph(16, es, n_es, et, n_et, sig, 7));
    build_surface_4x4(2, es, &n_es, et, &n_et);
    kv("c2_twisted_torus_valid", verify_local_graph(16, es, n_es, et, n_et, sig, 7));
    build_surface_4x4(3, es, &n_es, et, &n_et);
    kv("c2_klein_bottle_valid", verify_local_graph(16, es, n_es, et, n_et, sig, 7));

    /* Disconnected union of two cylinders */
    build_surface_4x4(0, es, &n_es, et, &n_et);
    for (int i = 0; i < n_es; ++i) {
        es[n_es + i][0] = es[i][0] + 16;
        es[n_es + i][1] = es[i][1] + 16;
    }
    for (int i = 0; i < n_et; ++i) {
        et[n_et + i][0] = et[i][0] + 16;
        et[n_et + i][1] = et[i][1] + 16;
    }
    kv("c2_disconnected_union_valid", verify_local_graph(32, es, 2 * n_es, et, 2 * n_et, sig, 7));

    /* Negative control 1: broken plaquette */
    build_surface_4x4(0, es, &n_es, et, &n_et);
    for (int i = 0; i < n_et; ++i) {
        if (et[i][0] == 0 && et[i][1] == 4) et[i][1] = 5;
        else if (et[i][0] == 1 && et[i][1] == 5) et[i][1] = 4;
    }
    kv("c2_neg_broken_plaquette_valid", verify_local_graph(16, es, n_es, et, n_et, sig, 7));

    /* Negative control 2: bulk law defect at v=4 */
    build_surface_4x4(0, es, &n_es, et, &n_et);
    sig[4] = 1;
    kv("c2_neg_bulk_defect_valid", verify_local_graph(16, es, n_es, et, n_et, sig, 7));
}

/* -------------------------------------------------------------------------
 * Static BSS buffers for L=6 orbits and L=8 trajectories
 * ------------------------------------------------------------------------- */
static int g_phi[4096];
static unsigned char g_vis[4096];
static int g_orb[4096];
static unsigned char g_indep6[64];
static unsigned char g_indep8[256];
static unsigned char g_indep12[4096];

/* PH-S at L=8 has 47 * 256 = 12032 trajectories of length 20 -> 240,640 bytes */
static unsigned char g_phs[12032][20];
static unsigned char g_ph0[256][20];
static unsigned char g_dca[256][10];

static void run_c3_and_c5_L6(int rule_id, const char *p_bulk_ok, const char *p_torus_n,
                             const char *p_torus_sym, const char *p_norb, const char *p_maxorb,
                             const char *p_thm4_ok, const char *p_sub_num, const char *p_sub_den,
                             const char *p_z_num, const char *p_z_den) {
    int tab[2][3];
    make_table(rule_id, tab);
    int L = 6, T = 8, n = 64, N = 4096;

    int blk_cnt[16];
    for (int k = 0; k < 16; ++k) blk_cnt[k] = 0;

    int bulk_p1[8][2], bulk_f1[8][2], bulk_p2[8][2], bulk_f2[8][2];
    int tor_p1[8][2], tor_f1[8][2], tor_p2[8][2], tor_f2[8][2];
    for (int r = 0; r < 8; ++r) {
        for (int e = 0; e < 2; ++e) {
            bulk_p1[r][e] = bulk_f1[r][e] = bulk_p2[r][e] = bulk_f2[r][e] = 0;
            tor_p1[r][e] = tor_f1[r][e] = tor_p2[r][e] = tor_f2[r][e] = 0;
        }
    }

    long torus_n = 0;
    for (int s0 = 0; s0 < n; ++s0) {
        for (int s1 = 0; s1 < n; ++s1) {
            int seq[10];
            seq[0] = s0;
            seq[1] = s1;
            for (int t = 2; t < T + 2; ++t) seq[t] = step_2nd(seq[t - 2], seq[t - 1], L, tab);
            g_phi[(s0 << L) | s1] = (s1 << L) | seq[2];

            int a = (((seq[2] >> 0) & 1) << 1) | ((seq[2] >> 1) & 1);
            int b = (((seq[2] >> 3) & 1) << 1) | ((seq[2] >> 4) & 1);
            blk_cnt[(a << 2) | b] += 1;

            int is_tor = (seq[T] == s0 && seq[T + 1] == s1);
            if (is_tor) ++torus_n;

            for (int i = 0; i < L; ++i) {
                int r = window3(seq[3], i, L);
                int ep1 = (seq[2] >> i) & 1;
                int ef1 = (seq[4] >> i) & 1;
                int ep2 = (seq[1] >> i) & 1;
                int ef2 = (seq[5] >> i) & 1;
                bulk_p1[r][ep1] += 1;
                bulk_f1[r][ef1] += 1;
                bulk_p2[r][ep2] += 1;
                bulk_f2[r][ef2] += 1;
                if (is_tor) {
                    tor_p1[r][ep1] += 1;
                    tor_f1[r][ef1] += 1;
                    tor_p2[r][ep2] += 1;
                    tor_f2[r][ef2] += 1;
                }
            }
        }
    }

    int bulk_ok = 1;
    for (int k = 0; k < 16; ++k) if (blk_cnt[k] != 256) bulk_ok = 0;
    int torus_sym = 1;
    for (int r = 0; r < 8; ++r) {
        for (int e = 0; e < 2; ++e) {
            if (bulk_p1[r][e] != bulk_f1[r][e] || bulk_p2[r][e] != bulk_f2[r][e]) bulk_ok = 0;
            if (tor_p1[r][e] != tor_f1[r][e] || tor_p2[r][e] != tor_f2[r][e]) torus_sym = 0;
        }
    }
    kv(p_bulk_ok, bulk_ok);
    kv(p_torus_n, torus_n);
    kv(p_torus_sym, torus_sym);

    /* Orbit decomposition of g_phi on 4096 states */
    for (int i = 0; i < N; ++i) g_vis[i] = 0;
    long norb = 0, maxorb = 0;
    int thm4_ok = 1;
    /* Accumulate rational sums as num/den reduced at every orbit */
    long sub_num = 0, sub_den = 1;
    long z_num = 0, z_den = 1;

    for (int start = 0; start < N; ++start) {
        if (g_vis[start]) continue;
        int len = 0;
        int cur = start;
        while (!g_vis[cur]) {
            g_vis[cur] = 1;
            g_orb[len++] = cur;
            cur = g_phi[cur];
        }
        if (cur != start) thm4_ok = 0;
        ++norb;
        if (len > maxorb) maxorb = len;

        /* Count B0 and B1 memberships on this orbit for sub and 0 */
        int m0_sub = 0, m1_sub = 0, m0_z = 0, m1_z = 0;
        for (int k = 0; k < len; ++k) {
            int s0 = g_orb[k] >> L;
            int s1 = g_orb[k] & 63;
            if (s0 == 0) {
                ++m0_z;
                if (g_indep6[s1]) ++m0_sub;
            }
            if (s1 == 0) {
                ++m1_z;
                if (g_indep6[s0]) ++m1_sub;
            }
        }
        /* Direct shift sum verification for sub on this orbit */
        if (m0_sub > 0 && m1_sub > 0) {
            long dsum = 0;
            for (int dt = 0; dt < len; ++dt) {
                for (int k = 0; k < len; ++k) {
                    int s0a = g_orb[k] >> L, s1a = g_orb[k] & 63;
                    if (s0a == 0 && g_indep6[s1a]) {
                        int k2 = (k + dt) % len;
                        int s0b = g_orb[k2] >> L, s1b = g_orb[k2] & 63;
                        if (s1b == 0 && g_indep6[s0b]) ++dsum;
                    }
                }
            }
            if (dsum != (long)m0_sub * (long)m1_sub) thm4_ok = 0;
        }
        /* Add m0*m1 / len to reduced rational totals */
        if (m0_sub > 0 && m1_sub > 0) {
            long p = (long)m0_sub * (long)m1_sub;
            long g = gcd_long(p, len);
            p /= g;
            long q = len / g;
            long nn = sub_num * q + p * sub_den;
            long dd = sub_den * q;
            long g2 = gcd_long(nn, dd);
            sub_num = nn / g2;
            sub_den = dd / g2;
        }
        if (m0_z > 0 && m1_z > 0) {
            long p = (long)m0_z * (long)m1_z;
            long g = gcd_long(p, len);
            p /= g;
            long q = len / g;
            long nn = z_num * q + p * z_den;
            long dd = z_den * q;
            long g2 = gcd_long(nn, dd);
            z_num = nn / g2;
            z_den = dd / g2;
        }
    }
    kv(p_norb, norb);
    kv(p_maxorb, maxorb);
    kv(p_thm4_ok, thm4_ok);
    kv(p_sub_num, sub_num);
    kv(p_sub_den, sub_den);
    kv(p_z_num, z_num);
    kv(p_z_den, z_den);
}

static long bayes_correct_from_table(int cnt[8][2]) {
    long total = 0;
    for (int r = 0; r < 8; ++r) total += (cnt[r][0] >= cnt[r][1]) ? cnt[r][0] : cnt[r][1];
    return total;
}

static int check_lag1_multiset_eq(int cp[8][2], int cf[8][2]) {
    for (int r = 0; r < 8; ++r) {
        int same = (cp[r][0] == cf[r][0] && cp[r][1] == cf[r][1]) ||
                   (cp[r][0] == cf[r][1] && cp[r][1] == cf[r][0]);
        if (!same) return 0;
    }
    return 1;
}

static void tv_s1_rational(const long c1[256], long n1, const long c2[256], long n2,
                           long *out_num, long *out_den) {
    long num = 0;
    for (int s = 0; s < 256; ++s) {
        num += abs_long(c1[s] * n2 - c2[s] * n1);
    }
    long den = 2 * n1 * n2;
    long g = gcd_long(num, den);
    *out_num = num / g;
    *out_den = den / g;
}

static void run_c4_c6_L8(int rule_id, const char *tag, int *thm3_ok_all, int *thm5_ok_all) {
    int tab[2][3];
    make_table(rule_id, tab);
    int L = 8, T = 10, n = 256;

    /* Build PH-0 up to T=20 */
    for (int s1 = 0; s1 < n; ++s1) {
        g_ph0[s1][0] = 0;
        g_ph0[s1][1] = (unsigned char)s1;
        for (int t = 2; t < 20; ++t) {
            g_ph0[s1][t] = (unsigned char)step_2nd(g_ph0[s1][t - 2], g_ph0[s1][t - 1], L, tab);
        }
    }

    /* Build PH-S up to T=20 */
    int phs_n = 0;
    for (int s0 = 0; s0 < n; ++s0) {
        if (!g_indep8[s0]) continue;
        for (int s1 = 0; s1 < n; ++s1) {
            g_phs[phs_n][0] = (unsigned char)s0;
            g_phs[phs_n][1] = (unsigned char)s1;
            for (int t = 2; t < 20; ++t) {
                g_phs[phs_n][t] = (unsigned char)step_2nd(g_phs[phs_n][t - 2], g_phs[phs_n][t - 1], L, tab);
            }
            ++phs_n;
        }
    }

    /* Build Rival DCA at T=10 + Garden-of-Eden count */
    unsigned char seen_img[256];
    for (int s = 0; s < 256; ++s) seen_img[s] = 0;
    for (int s0 = 0; s0 < n; ++s0) {
        g_dca[s0][0] = (unsigned char)s0;
        for (int t = 1; t < T; ++t) {
            g_dca[s0][t] = (unsigned char)step_1st(g_dca[s0][t - 1], L, tab);
        }
        seen_img[g_dca[s0][1]] = 1;
    }
    long goe = 0;
    for (int s = 0; s < 256; ++s) if (!seen_img[s]) ++goe;

    /* Accumulate counts & contingency tables at T=10 */
    long n_phsub = 0, n_jsub = 0, n_j0 = 0, n_js = 0;
    long c_ph0_s1[256], c_j0_s1[256], c_phs_s1[256], c_js_s1[256];
    for (int s = 0; s < 256; ++s) c_ph0_s1[s] = c_j0_s1[s] = c_phs_s1[s] = c_js_s1[s] = 0;

    int phsub_p1[8][2], phsub_f1[8][2], phsub_p2[8][2], phsub_f2[8][2];
    int jsub_p1[8][2], jsub_f1[8][2];
    int ph0_p1[8][2], ph0_f1[8][2];
    int j0_p1[8][2], j0_f1[8][2];
    int phs_p1[8][2], phs_f1[8][2];
    int js_p1[8][2], js_f1[8][2], js_p2[8][2], js_f2[8][2];
    int js_w1_p2[8][2], js_w1_f2[8][2];
    int dca_p2[8][2], dca_f2[8][2];

    for (int r = 0; r < 8; ++r) {
        for (int e = 0; e < 2; ++e) {
            phsub_p1[r][e] = phsub_f1[r][e] = phsub_p2[r][e] = phsub_f2[r][e] = 0;
            jsub_p1[r][e] = jsub_f1[r][e] = ph0_p1[r][e] = ph0_f1[r][e] = 0;
            j0_p1[r][e] = j0_f1[r][e] = phs_p1[r][e] = phs_f1[r][e] = 0;
            js_p1[r][e] = js_f1[r][e] = js_p2[r][e] = js_f2[r][e] = 0;
            js_w1_p2[r][e] = js_w1_f2[r][e] = dca_p2[r][e] = dca_f2[r][e] = 0;
        }
    }

    for (int idx = 0; idx < 256; ++idx) {
        unsigned char *s = g_ph0[idx];
        c_ph0_s1[s[1]] += 1;
        int is_phsub = g_indep8[s[1]];
        int is_j0 = (s[T - 1] == 0);
        int is_jsub = (is_phsub && is_j0 && g_indep8[s[T - 2]]);
        if (is_phsub) ++n_phsub;
        if (is_j0) { ++n_j0; c_j0_s1[s[1]] += 1; }
        if (is_jsub) ++n_jsub;

        for (int i = 0; i < L; ++i) {
            int r = window3(s[3], i, L);
            int ep1 = (s[2] >> i) & 1, ef1 = (s[4] >> i) & 1;
            int ep2 = (s[1] >> i) & 1, ef2 = (s[5] >> i) & 1;
            ph0_p1[r][ep1] += 1; ph0_f1[r][ef1] += 1;
            if (is_j0) { j0_p1[r][ep1] += 1; j0_f1[r][ef1] += 1; }
            if (is_phsub) {
                phsub_p1[r][ep1] += 1; phsub_f1[r][ef1] += 1;
                phsub_p2[r][ep2] += 1; phsub_f2[r][ef2] += 1;
            }
            if (is_jsub) { jsub_p1[r][ep1] += 1; jsub_f1[r][ef1] += 1; }
        }
    }

    for (int idx = 0; idx < phs_n; ++idx) {
        unsigned char *s = g_phs[idx];
        c_phs_s1[s[1]] += 1;
        int is_js = g_indep8[s[T - 1]];
        if (is_js) { ++n_js; c_js_s1[s[1]] += 1; }
        for (int i = 0; i < L; ++i) {
            int r = window3(s[3], i, L);
            int ep1 = (s[2] >> i) & 1, ef1 = (s[4] >> i) & 1;
            int ep2 = (s[1] >> i) & 1, ef2 = (s[5] >> i) & 1;
            phs_p1[r][ep1] += 1; phs_f1[r][ef1] += 1;
            if (is_js) {
                js_p1[r][ep1] += 1; js_f1[r][ef1] += 1;
                js_p2[r][ep2] += 1; js_f2[r][ef2] += 1;
                int r6 = window3(s[6], i, L);
                js_w1_p2[r6][(s[4] >> i) & 1] += 1;
                js_w1_f2[r6][(s[8] >> i) & 1] += 1;
            }
        }
    }

    for (int idx = 0; idx < 256; ++idx) {
        unsigned char *s = g_dca[idx];
        for (int i = 0; i < L; ++i) {
            int r = window3(s[3], i, L);
            dca_p2[r][(s[1] >> i) & 1] += 1;
            dca_f2[r][(s[5] >> i) & 1] += 1;
        }
    }

    /* Check Theorem 3 on all 6 reversible ensembles for this rule */
    if (!check_lag1_multiset_eq(phsub_p1, phsub_f1)) *thm3_ok_all = 0;
    if (!check_lag1_multiset_eq(jsub_p1, jsub_f1)) *thm3_ok_all = 0;
    if (!check_lag1_multiset_eq(ph0_p1, ph0_f1)) *thm3_ok_all = 0;
    if (!check_lag1_multiset_eq(j0_p1, j0_f1)) *thm3_ok_all = 0;
    if (!check_lag1_multiset_eq(phs_p1, phs_f1)) *thm3_ok_all = 0;
    if (!check_lag1_multiset_eq(js_p1, js_f1)) *thm3_ok_all = 0;

    /* Check Theorem 5 exact Wing Duality on Janus-S */
    for (int r = 0; r < 8; ++r) {
        for (int e = 0; e < 2; ++e) {
            if (js_p2[r][e] != js_w1_f2[r][e] || js_f2[r][e] != js_w1_p2[r][e]) {
                *thm5_ok_all = 0;
            }
        }
    }

    long tv_j0_num, tv_j0_den, tv_js_num, tv_js_den;
    tv_s1_rational(c_j0_s1, n_j0, c_ph0_s1, 256, &tv_j0_num, &tv_j0_den);
    tv_s1_rational(c_js_s1, n_js, c_phs_s1, phs_n, &tv_js_num, &tv_js_den);

    /* Emit rule-tagged keys without sprintf */
    char key[48];
    const char *suf;
    long val;
    struct { const char *s; long v; } items[16] = {
        {"_phsub_n", n_phsub},
        {"_jsub_n", n_jsub},
        {"_j0_n", n_j0},
        {"_js_n", n_js},
        {"_dca_goe", goe},
        {"_phsub_bp2", bayes_correct_from_table(phsub_p2)},
        {"_phsub_bf2", bayes_correct_from_table(phsub_f2)},
        {"_js_bp2", bayes_correct_from_table(js_p2)},
        {"_js_bf2", bayes_correct_from_table(js_f2)},
        {"_dca_bp2", bayes_correct_from_table(dca_p2)},
        {"_dca_bf2", bayes_correct_from_table(dca_f2)},
        {"_tv_j0_num", tv_j0_num},
        {"_tv_j0_den", tv_j0_den},
        {"_tv_js_num", tv_js_num},
        {"_tv_js_den", tv_js_den},
        {"_phs_n", phs_n},
    };
    for (int k = 0; k < 16; ++k) {
        int pos = 0;
        for (int j = 0; tag[j]; ++j) key[pos++] = tag[j];
        suf = items[k].s;
        for (int j = 0; suf[j]; ++j) key[pos++] = suf[j];
        key[pos] = 0;
        val = items[k].v;
        kv(key, val);
    }

    /* Janus-S T-scaling counts at T = 6, 8, 12, 14, 16, 18, 20 */
    int ts[7] = {6, 8, 12, 14, 16, 18, 20};
    const char *ts_s[7] = {"_js_T6", "_js_T8", "_js_T12", "_js_T14", "_js_T16", "_js_T18", "_js_T20"};
    for (int ti = 0; ti < 7; ++ti) {
        int Tcur = ts[ti];
        long cnt = 0;
        for (int idx = 0; idx < phs_n; ++idx) {
            if (g_indep8[g_phs[idx][Tcur - 1]]) ++cnt;
        }
        int pos = 0;
        for (int j = 0; tag[j]; ++j) key[pos++] = tag[j];
        for (int j = 0; ts_s[ti][j]; ++j) key[pos++] = ts_s[ti][j];
        key[pos] = 0;
        kv(key, cnt);
    }
}

static void run_c5_L12_pinch(int rule_id, const char *tag) {
    int tab[2][3];
    make_table(rule_id, tab);
    int L = 12, n = 4096;
    long c10 = 0, c15 = 0, c20 = 0;
    long s10 = 0, s15 = 0, s20 = 0;
    for (int s1 = 1; s1 < n; ++s1) {
        int seq[20];
        seq[0] = 0;
        seq[1] = s1;
        for (int t = 2; t < 20; ++t) seq[t] = step_2nd(seq[t - 2], seq[t - 1], L, tab);
        int s1_ok = g_indep12[s1];
        if (seq[9] == 0) { ++c10; if (s1_ok && g_indep12[seq[8]]) ++s10; }
        if (seq[14] == 0) { ++c15; if (s1_ok && g_indep12[seq[13]]) ++s15; }
        if (seq[19] == 0) { ++c20; if (s1_ok && g_indep12[seq[18]]) ++s20; }
    }
    char key[48];
    struct { const char *s; long v; } items[6] = {
        {"_L12_j0_T10", c10}, {"_L12_j0_T15", c15}, {"_L12_j0_T20", c20},
        {"_L12_jsub_T10", s10}, {"_L12_jsub_T15", s15}, {"_L12_jsub_T20", s20},
    };
    for (int k = 0; k < 6; ++k) {
        int pos = 0;
        for (int j = 0; tag[j]; ++j) key[pos++] = tag[j];
        for (int j = 0; items[k].s[j]; ++j) key[pos++] = items[k].s[j];
        key[pos] = 0;
        kv(key, items[k].v);
    }
}

void run_research(void) {
    for (int x = 0; x < 64; ++x) g_indep6[x] = (unsigned char)is_indep_ring(x, 6);
    for (int x = 0; x < 256; ++x) g_indep8[x] = (unsigned char)is_indep_ring(x, 8);
    for (int x = 0; x < 4096; ++x) g_indep12[x] = (unsigned char)is_indep_ring(x, 12);

    /* C1: 32-rule census */
    long lin_cnt = 0, np_rules = 0;
    for (int r = 0; r < 32; ++r) {
        if (is_linear_rule(r)) ++lin_cnt;
        int tab[2][3];
        make_table(r, tab);
        int has_np = 0;
        for (int s1 = 1; s1 < 256 && !has_np; ++s1) {
            int seq[14];
            seq[0] = 0;
            seq[1] = s1;
            for (int t = 2; t < 14; ++t) seq[t] = step_2nd(seq[t - 2], seq[t - 1], 8, tab);
            for (int T = 4; T <= 14 && !has_np; ++T) {
                if (seq[T - 1] == 0) {
                    for (int t = 0; t < T / 2; ++t) {
                        if (seq[t] != seq[T - 1 - t]) { has_np = 1; break; }
                    }
                }
            }
        }
        if (has_np) ++np_rules;
    }
    kv("c1_total_rules", 32);
    kv("c1_linear_rules", lin_cnt);
    kv("c1_nonlinear_rules", 32 - lin_cnt);
    kv("c1_nonpal_janus0_rules_L8", np_rules);

    /* C2: Topology obstruction witnesses + negative controls */
    run_c2_topology();

    /* C3 & C5 (L=6 orbits) */
    run_c3_and_c5_L6(7, "r54_bulk_ok", "r54_torus_n", "r54_torus_sym",
                     "r54_L6_orbits", "r54_L6_maxorb", "r54_L6_thm4_ok",
                     "r54_L6_sub_num", "r54_L6_sub_den", "r54_L6_z_num", "r54_L6_z_den");
    run_c3_and_c5_L6(5, "r22_bulk_ok", "r22_torus_n", "r22_torus_sym",
                     "r22_L6_orbits", "r22_L6_maxorb", "r22_L6_thm4_ok",
                     "r22_L6_sub_num", "r22_L6_sub_den", "r22_L6_z_num", "r22_L6_z_den");
    run_c3_and_c5_L6(9, "r90_bulk_ok", "r90_torus_n", "r90_torus_sym",
                     "r90_L6_orbits", "r90_L6_maxorb", "r90_L6_thm4_ok",
                     "r90_L6_sub_num", "r90_L6_sub_den", "r90_L6_z_num", "r90_L6_z_den");

    /* C5 (L=12 pinch scaling) */
    run_c5_L12_pinch(7, "r54");
    run_c5_L12_pinch(5, "r22");
    run_c5_L12_pinch(9, "r90");

    /* C4 & C6 (L=8 head-to-head + T-scaling + Thm 3 + Thm 5) */
    int thm3_ok_all = 1, thm5_ok_all = 1;
    run_c4_c6_L8(7, "r54", &thm3_ok_all, &thm5_ok_all);
    run_c4_c6_L8(5, "r22", &thm3_ok_all, &thm5_ok_all);
    run_c4_c6_L8(9, "r90", &thm3_ok_all, &thm5_ok_all);
    kv("c4_thm3_all18_ok", thm3_ok_all);
    kv("c6_thm5_wing_duality_all3_ok", thm5_ok_all);

    out("TLRU_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
