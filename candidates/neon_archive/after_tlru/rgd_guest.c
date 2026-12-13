/* Freestanding bare-metal x86_64 PCP-OS research guest for the post-TLRU
 * Reversible Gem-Dynamics Universe (RGD, rule R_{>=8}) focused ACR (after_tlru/).
 *
 * Independent C implementation (zero libc/stdlib, pure exact integer arithmetic)
 * verifying all four commissioned checks against after_tlru/checks_output.json:
 *   - RGD1: Exhaustive 2N=8 bipartite state space (13,824 gems; 10,224 connected,
 *           3,600 disconnected): exact bijection, exact Theta^2=id and
 *           Theta R Theta = R^{-1}, connectedness/bipartiteness conservation,
 *           Z_2^2 face-parity conservation (4 sectors), and R_{>=8} vs R_{=6}.
 *   - RGD2: Explicit 1-step wall-breaching (Theorem RGD-4) on canonical gadgets
 *           (cube collar, color-1-only 2-vertex digon) and adversarial 2N=12
 *           partial-frozen orbit witness (period 2, 4 frozen verts -> shattered in 1 step).
 *   - RGD3: Exhaustive 108-swap local defect scan on 5x5 flat hexagonal torus (450 verts)
 *           under R_{>=8} (108/108 detonation) vs Rival R_{=8} (108/108 frozen) and
 *           Rival R_{=6} (vacuum unstable, chi -> -60 in 1 step).
 *   - RGD4: Exact Z-voltage covering tower G16^(9) (144 verts) vs G16^(10) (160 verts):
 *           period-16 closure, 0 projection commutation violations across 48 substeps,
 *           genus oscillation (1<->10 vs 1<->11), opposite Z_2^2 parity sectors, and
 *           exact joint time-tracked spacetime-film isomorphism for radii r=1..4.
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
    out("RGD_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

#define MAXN 450

typedef struct {
    int n;
    short t[3][MAXN];
} Gem;

/* Rule IDs: 0 = R_{>=8}, 1 = R_{=8}, 2 = R_{=6} */
static int pred_active(int L, int rule) {
    if (rule == 0) return L >= 8;
    if (rule == 1) return L == 8;
    return L == 6;
}

static void compute_cycle_lengths(const short *ta, const short *tb, int n, short *lens) {
    for (int i = 0; i < n; ++i) lens[i] = 0;
    short cyc[MAXN];
    for (int v = 0; v < n; ++v) {
        if (lens[v]) continue;
        int len = 0;
        int cur = v;
        for (;;) {
            cyc[len++] = (short)cur;
            cur = ta[cur];
            cyc[len++] = (short)cur;
            cur = tb[cur];
            if (cur == v) break;
        }
        for (int i = 0; i < len; ++i) lens[cyc[i]] = (short)len;
    }
}

static void gem_copy(Gem *dst, const Gem *src) {
    dst->n = src->n;
    for (int c = 0; c < 3; ++c)
        for (int i = 0; i < src->n; ++i)
            dst->t[c][i] = src->t[c][i];
}

static int gem_equal(const Gem *a, const Gem *b) {
    if (a->n != b->n) return 0;
    for (int c = 0; c < 3; ++c)
        for (int i = 0; i < a->n; ++i)
            if (a->t[c][i] != b->t[c][i]) return 0;
    return 1;
}

static void gem_substep(const Gem *in, Gem *out_g, int a, int b, int c, int rule) {
    int n = in->n;
    short lens[MAXN];
    short rho[MAXN];
    short inv_rho[MAXN];
    compute_cycle_lengths(in->t[a], in->t[b], n, lens);
    for (int v = 0; v < n; ++v) {
        rho[v] = (short)v;
        inv_rho[v] = (short)v;
    }
    for (int v = 0; v < n; ++v) {
        if (pred_active(lens[v], rule)) {
            int w = in->t[a][in->t[b][v]];
            rho[v] = (short)w;
            inv_rho[w] = (short)v;
        }
    }
    gem_copy(out_g, in);
    for (int v = 0; v < n; ++v) {
        out_g->t[c][v] = rho[in->t[c][inv_rho[v]]];
    }
}

static void gem_step_R(const Gem *in, Gem *out_g, int rule) {
    Gem g1, g2;
    gem_substep(in, &g1, 0, 1, 2, rule);
    gem_substep(&g1, &g2, 1, 2, 0, rule);
    gem_substep(&g2, out_g, 2, 0, 1, rule);
}

static void gem_inv_step_R(const Gem *in, Gem *out_g, int rule) {
    Gem g1, g2;
    gem_substep(in, &g1, 0, 2, 1, rule);
    gem_substep(&g1, &g2, 2, 1, 0, rule);
    gem_substep(&g2, out_g, 1, 0, 2, rule);
}

static void gem_theta(const Gem *in, Gem *out_g, int rule) {
    Gem pi_g;
    pi_g.n = in->n;
    for (int i = 0; i < in->n; ++i) {
        pi_g.t[0][i] = in->t[2][i];
        pi_g.t[1][i] = in->t[1][i];
        pi_g.t[2][i] = in->t[0][i];
    }
    gem_substep(&pi_g, out_g, 2, 0, 1, rule);
}

typedef struct {
    int num_comps;
    int bipartite;
    int chi;
    int total_faces;
    int parity_mask; /* bit0 = F01%2, bit1 = F12%2, bit2 = F20%2 */
} CompSummary;

static void analyze_gem(const Gem *g, CompSummary *cs, short *comp_id) {
    int n = g->n;
    short q[MAXN];
    signed char col[MAXN];
    for (int i = 0; i < n; ++i) {
        comp_id[i] = -1;
        col[i] = -1;
    }
    int ncomp = 0;
    int bip = 1;
    for (int s = 0; s < n; ++s) {
        if (comp_id[s] != -1) continue;
        int head = 0, tail = 0;
        q[tail++] = (short)s;
        comp_id[s] = (short)ncomp;
        col[s] = 0;
        while (head < tail) {
            int u = q[head++];
            for (int c = 0; c < 3; ++c) {
                int w = g->t[c][u];
                if (comp_id[w] == -1) {
                    comp_id[w] = (short)ncomp;
                    col[w] = (signed char)(1 - col[u]);
                    q[tail++] = (short)w;
                } else if (col[w] == col[u]) {
                    bip = 0;
                }
            }
        }
        ++ncomp;
    }
    int f_pair[3] = {0, 0, 0};
    const int pa[3] = {0, 1, 2};
    const int pb[3] = {1, 2, 0};
    unsigned char vis[MAXN];
    for (int k = 0; k < 3; ++k) {
        for (int i = 0; i < n; ++i) vis[i] = 0;
        int cnt = 0;
        for (int v = 0; v < n; ++v) {
            if (vis[v]) continue;
            ++cnt;
            int cur = v;
            while (!vis[cur]) {
                vis[cur] = 1;
                cur = g->t[pa[k]][cur];
                vis[cur] = 1;
                cur = g->t[pb[k]][cur];
            }
        }
        f_pair[k] = cnt;
    }
    cs->num_comps = ncomp;
    cs->bipartite = bip;
    cs->total_faces = f_pair[0] + f_pair[1] + f_pair[2];
    cs->chi = cs->total_faces - (n / 2);
    cs->parity_mask = ((f_pair[0] & 1) << 0) | ((f_pair[1] & 1) << 1) | ((f_pair[2] & 1) << 2);
}

/* =========================================================================
 * CHECK 1: Exact 2N=8 bipartite state space (13,824 total, 10,224 connected)
 * ========================================================================= */
static short g_perms4[24][4];
static int g_perm_rank[256]; /* maps packed 4-perm (p0<<6|p1<<4|p2<<2|p3) -> 0..23 */
static unsigned char g_vis8[13824];
static unsigned char g_conn8[13824];

static void init_perms4(void) {
    int idx = 0;
    for (int i = 0; i < 256; ++i) g_perm_rank[i] = -1;
    for (int a = 0; a < 4; ++a)
        for (int b = 0; b < 4; ++b) if (b != a)
            for (int c = 0; c < 4; ++c) if (c != a && c != b)
                for (int d = 0; d < 4; ++d) if (d != a && d != b && d != c) {
                    g_perms4[idx][0] = (short)a;
                    g_perms4[idx][1] = (short)b;
                    g_perms4[idx][2] = (short)c;
                    g_perms4[idx][3] = (short)d;
                    g_perm_rank[(a << 6) | (b << 4) | (c << 2) | d] = idx;
                    ++idx;
                }
}

static void idx_to_gem8(int id, Gem *g) {
    int p2 = id % 24;
    int p1 = (id / 24) % 24;
    int p0 = id / 576;
    int ps[3] = {p0, p1, p2};
    g->n = 8;
    for (int c = 0; c < 3; ++c) {
        for (int i = 0; i < 4; ++i) {
            int j = g_perms4[ps[c]][i];
            g->t[c][i] = (short)(4 + j);
            g->t[c][4 + j] = (short)i;
        }
    }
}

static int gem8_to_idx(const Gem *g) {
    int ps[3];
    for (int c = 0; c < 3; ++c) {
        int code = ((g->t[c][0] - 4) << 6) | ((g->t[c][1] - 4) << 4) |
                   ((g->t[c][2] - 4) << 2) | (g->t[c][3] - 4);
        ps[c] = g_perm_rank[code];
    }
    return (ps[0] * 24 + ps[1]) * 24 + ps[2];
}

static void run_rgd1(void) {
    init_perms4();
    int conn_cnt = 0;
    int disconn_comp_viol = 0;
    for (int id = 0; id < 13824; ++id) {
        Gem g, g1;
        CompSummary cs;
        short cid0[MAXN], cid1[MAXN];
        idx_to_gem8(id, &g);
        analyze_gem(&g, &cs, cid0);
        if (cs.num_comps == 1) {
            g_conn8[id] = 1;
            ++conn_cnt;
        } else {
            g_conn8[id] = 0;
            gem_step_R(&g, &g1, 0);
            CompSummary cs1;
            analyze_gem(&g1, &cs1, cid1);
            if (cs1.num_comps != cs.num_comps) {
                ++disconn_comp_viol;
            } else {
                /* Verify exact same vertex partition (every pair u,v has cid0[u]==cid0[v] iff cid1[u]==cid1[v]) */
                int ok = 1;
                for (int u = 0; u < 8 && ok; ++u)
                    for (int v = u + 1; v < 8; ++v)
                        if ((cid0[u] == cid0[v]) != (cid1[u] == cid1[v])) ok = 0;
                if (!ok) ++disconn_comp_viol;
            }
        }
    }
    kv("rgd1_total_bipartite_2N8", 13824);
    kv("rgd1_connected_2N8", conn_cnt);
    kv("rgd1_disconn_comp_viol", disconn_comp_viol);

    /* Check R_{>=8} (rule 0) and Rival R_{=6} (rule 2) */
    const int rules[2] = {0, 2};
    const char *rtags[2] = {"ge8", "eq6"};
    for (int ri = 0; ri < 2; ++ri) {
        int rule = rules[ri];
        int inv_viol = 0, th_inv_viol = 0, th_rev_viol = 0;
        int conn_viol = 0, bip_viol = 0, par_viol = 0;
        for (int id = 0; id < 13824; ++id) {
            if (!g_conn8[id]) continue;
            Gem g, g1, g0, tg, ttg, rtg, trtg, gi;
            CompSummary cs0, cs1;
            short cid[MAXN];
            idx_to_gem8(id, &g);
            analyze_gem(&g, &cs0, cid);
            gem_step_R(&g, &g1, rule);
            gem_inv_step_R(&g1, &g0, rule);
            if (!gem_equal(&g0, &g)) ++inv_viol;
            gem_theta(&g, &tg, rule);
            gem_theta(&tg, &ttg, rule);
            if (!gem_equal(&ttg, &g)) ++th_inv_viol;
            gem_step_R(&tg, &rtg, rule);
            gem_theta(&rtg, &trtg, rule);
            gem_inv_step_R(&g, &gi, rule);
            if (!gem_equal(&trtg, &gi)) ++th_rev_viol;
            analyze_gem(&g1, &cs1, cid);
            if (cs1.num_comps != 1) ++conn_viol;
            if (!cs1.bipartite) ++bip_viol;
            if (cs1.parity_mask != cs0.parity_mask) ++par_viol;
        }
        /* Orbit decomposition */
        for (int i = 0; i < 13824; ++i) g_vis8[i] = 0;
        int orbits = 0, fixed = 0, active = 0, max_per = 0, chi_chg = 0;
        int sec_cnt[8] = {0, 0, 0, 0, 0, 0, 0, 0};
        for (int id = 0; id < 13824; ++id) {
            if (!g_conn8[id] || g_vis8[id]) continue;
            int cur_id = id;
            int per = 0;
            int min_chi = 999, max_chi = -999;
            int pmask = 0;
            while (!g_vis8[cur_id]) {
                g_vis8[cur_id] = 1;
                Gem g, g1;
                CompSummary cs;
                short cid[MAXN];
                idx_to_gem8(cur_id, &g);
                analyze_gem(&g, &cs, cid);
                if (per == 0) pmask = cs.parity_mask;
                if (cs.chi < min_chi) min_chi = cs.chi;
                if (cs.chi > max_chi) max_chi = cs.chi;
                gem_step_R(&g, &g1, rule);
                cur_id = gem8_to_idx(&g1);
                ++per;
            }
            ++orbits;
            if (per == 1) ++fixed; else ++active;
            if (per > max_per) max_per = per;
            if (max_chi > min_chi) ++chi_chg;
            sec_cnt[pmask] += per;
        }
        if (ri == 0) {
            kv("rgd1_ge8_sym_violations", inv_viol + th_inv_viol + th_rev_viol + conn_viol + bip_viol + par_viol);
            kv("rgd1_ge8_orbits", orbits);
            kv("rgd1_ge8_fixed", fixed);
            kv("rgd1_ge8_active_orbits", active);
            kv("rgd1_ge8_max_period", max_per);
            kv("rgd1_ge8_chi_changing_orbits", chi_chg);
            /* Parity masks: (0,0,0)=0, (0,1,1)=6, (1,0,1)=5, (1,1,0)=3 */
            kv("rgd1_sector_000", sec_cnt[0]);
            kv("rgd1_sector_011", sec_cnt[6]);
            kv("rgd1_sector_101", sec_cnt[5]);
            kv("rgd1_sector_110", sec_cnt[3]);
        } else {
            (void)rtags;
            kv("rgd1_eq6_sym_violations", inv_viol + th_inv_viol + th_rev_viol + conn_viol + bip_viol + par_viol);
            kv("rgd1_eq6_orbits", orbits);
            kv("rgd1_eq6_chi_changing_orbits", chi_chg);
        }
    }
}

/* =========================================================================
 * CHECK 2: 1-step wall-breaching & adversarial 2N=12 partial-frozen witness
 * ========================================================================= */
static void run_rgd2(void) {
    /* 1. Adversarial 2N=12 witness G_adv */
    static const short adv_t[3][12] = {
        {11, 6, 10, 9, 8, 7, 1, 5, 4, 3, 2, 0},
        {11, 9, 10, 8, 6, 7, 4, 5, 3, 1, 2, 0},
        {8, 10, 6, 11, 7, 9, 2, 4, 0, 5, 1, 3}
    };
    Gem g, g1, g2;
    g.n = 12;
    for (int c = 0; c < 3; ++c)
        for (int i = 0; i < 12; ++i) g.t[c][i] = adv_t[c][i];
    gem_step_R(&g, &g1, 0);
    gem_step_R(&g1, &g2, 0);
    int iso_per2 = (!gem_equal(&g1, &g) && gem_equal(&g2, &g)) ? 1 : 0;
    int iso_frozen = 0;
    for (int v = 0; v < 12; ++v) {
        if (g1.t[0][v] == g.t[0][v] && g1.t[1][v] == g.t[1][v] && g1.t[2][v] == g.t[2][v])
            ++iso_frozen;
    }

    /* Couple frozen vertex 0 (part 0) via color-2 swap to 8-vertex (0,1)-cycle (verts 12..19) */
    Gem gs, gs_s1, gs_full;
    gs.n = 20;
    for (int c = 0; c < 3; ++c)
        for (int i = 0; i < 12; ++i) gs.t[c][i] = g.t[c][i];
    for (int i = 0; i < 8; i += 2) {
        gs.t[0][12 + i] = (short)(12 + i + 1);
        gs.t[0][12 + i + 1] = (short)(12 + i);
        gs.t[1][12 + i + 1] = (short)(12 + ((i + 2) % 8));
        gs.t[1][12 + ((i + 2) % 8)] = (short)(12 + i + 1);
    }
    const short c2p[4][2] = {{12, 15}, {13, 14}, {16, 19}, {17, 18}};
    for (int k = 0; k < 4; ++k) {
        gs.t[2][c2p[k][0]] = c2p[k][1];
        gs.t[2][c2p[k][1]] = c2p[k][0];
    }
    /* Swap color-2 of v0=0 and w_ext=12 */
    int pv0 = gs.t[2][0], pw = gs.t[2][12];
    gs.t[2][0] = (short)pw; gs.t[2][pw] = 0;
    gs.t[2][12] = (short)pv0; gs.t[2][pv0] = 12;

    CompSummary cs;
    short cid[MAXN];
    analyze_gem(&gs, &cs, cid);
    gem_substep(&gs, &gs_s1, 0, 1, 2, 0);
    gem_step_R(&gs, &gs_full, 0);
    int shat_ok = (cs.num_comps == 1 && cs.bipartite == 1 &&
                   gs_s1.t[2][0] != gs.t[2][0] && gs_full.t[2][0] != gs.t[2][0]) ? 1 : 0;

    /* 2. Color-1-only 2-vertex digon {0,1} (t0(0)=1, t2(0)=1, dangling color-1) completed to 12 verts */
    Gem gd, gd_s1, gd_full;
    gd.n = 12;
    /* W = {0(A), 1(B)}; chain = 2(B),3(A),4(B),5(A),6(B),7(A),8(B),9(A); digon = 10(A), 11(B) */
    for (int c = 0; c < 3; ++c)
        for (int i = 0; i < 12; ++i) gd.t[c][i] = -1;
    /* Internal W */
    gd.t[0][0] = 1; gd.t[0][1] = 0;
    gd.t[2][0] = 1; gd.t[2][1] = 0;
    /* Color 1 from 0->2 and 1->9; alternating chain 2-0-3-1-4-0-5-1-6-0-7-1-8-0-9 */
    gd.t[1][0] = 2; gd.t[1][2] = 0;
    gd.t[1][1] = 9; gd.t[1][9] = 1;
    gd.t[0][2] = 3; gd.t[0][3] = 2;
    gd.t[1][3] = 4; gd.t[1][4] = 3;
    gd.t[0][4] = 5; gd.t[0][5] = 4;
    gd.t[1][5] = 6; gd.t[1][6] = 5;
    gd.t[0][6] = 7; gd.t[0][7] = 6;
    gd.t[1][7] = 8; gd.t[1][8] = 7;
    gd.t[0][8] = 9; gd.t[0][9] = 8;
    /* Private (0,1)-digon {10(A), 11(B)} */
    gd.t[0][10] = 11; gd.t[0][11] = 10;
    gd.t[1][10] = 11; gd.t[1][11] = 10;
    /* Color-2 links: 2(B)-10(A), 11(B)-3(A), 4(B)-5(A), 6(B)-7(A), 8(B)-9(A) */
    const short d2p[5][2] = {{2, 10}, {11, 3}, {4, 5}, {6, 7}, {8, 9}};
    for (int k = 0; k < 5; ++k) {
        gd.t[2][d2p[k][0]] = d2p[k][1];
        gd.t[2][d2p[k][1]] = d2p[k][0];
    }
    CompSummary csd;
    analyze_gem(&gd, &csd, cid);
    gem_substep(&gd, &gd_s1, 0, 1, 2, 0);
    gem_step_R(&gd, &gd_full, 0);
    int c1_breached = (csd.num_comps == 1 && csd.bipartite == 1 &&
                       gd_s1.t[2][1] != gd.t[2][1] && gd_full.t[2][1] != gd.t[2][1]) ? 1 : 0;

    kv("rgd2_adv12_iso_period2", iso_per2);
    kv("rgd2_adv12_iso_frozen", iso_frozen);
    kv("rgd2_adv12_shattered_1step", shat_ok);
    kv("rgd2_color1_only_breached_1step", c1_breached);
}

/* =========================================================================
 * CHECK 3: 5x5 Flat Hexagonal Torus (450 verts) local 2-edge swap scan
 * ========================================================================= */
static Gem g_ht, g_cur, g_nxt;

static void build_hex_torus_5x5(Gem *g) {
    const int A = 15, B = 15;
    g->n = 450;
    for (int x = 0; x < A; ++x) {
        for (int y = 0; y < B; ++y) {
            int u = x * B + y;
            int c0 = ((x - y) % 3 + 3) % 3;
            int c1 = ((x - y + 1) % 3 + 3) % 3;
            int c2 = ((x - y - 1) % 3 + 3) % 3;
            int d0 = 225 + x * B + y;
            int d1 = 225 + ((x + A - 1) % A) * B + y;
            int d2 = 225 + x * B + ((y + B - 1) % B);
            g->t[c0][u] = (short)d0; g->t[c0][d0] = (short)u;
            g->t[c1][u] = (short)d1; g->t[c1][d1] = (short)u;
            g->t[c2][u] = (short)d2; g->t[c2][d2] = (short)u;
        }
    }
}

static void bfs_dist_gem(const Gem *g, int src, short *dist) {
    short q[MAXN];
    for (int i = 0; i < g->n; ++i) dist[i] = -1;
    int head = 0, tail = 0;
    dist[src] = 0;
    q[tail++] = (short)src;
    while (head < tail) {
        int u = q[head++];
        for (int c = 0; c < 3; ++c) {
            int w = g->t[c][u];
            if (dist[w] == -1) {
                dist[w] = (short)(dist[u] + 1);
                q[tail++] = (short)w;
            }
        }
    }
}

static void run_rgd3(void) {
    build_hex_torus_5x5(&g_ht);
    short d0[MAXN];
    bfs_dist_gem(&g_ht, 0, d0);

    gem_step_R(&g_ht, &g_nxt, 0);
    int vac_ge8_fixed = gem_equal(&g_nxt, &g_ht);
    gem_step_R(&g_ht, &g_nxt, 2);
    CompSummary cs6;
    short cid[MAXN];
    analyze_gem(&g_nxt, &cs6, cid);

    int total_swaps = 0, chi0_swaps = 0, chi_neg2_swaps = 0;
    int ge8_detonated = 0, eq8_frozen = 0;
    int chi_t10_min = 999, chi_t10_max = -999;
    int canon_t1_diff = 0, canon_t1_rad = 0, canon_t1_chi = 0;
    int canon_t4_diff = 0, canon_t4_rad = 0, canon_t4_chi = 0;

    for (int c = 0; c < 3; ++c) {
        for (int v = 1; v < 225; ++v) {
            if (d0[v] <= 0 || d0[v] > 6) continue;
            ++total_swaps;
            gem_copy(&g_cur, &g_ht);
            int p0 = g_cur.t[c][0], pv = g_cur.t[c][v];
            g_cur.t[c][0] = (short)pv; g_cur.t[c][pv] = 0;
            g_cur.t[c][v] = (short)p0; g_cur.t[c][p0] = (short)v;

            CompSummary cs0;
            analyze_gem(&g_cur, &cs0, cid);
            if (cs0.chi == 0) ++chi0_swaps;
            else if (cs0.chi == -2) ++chi_neg2_swaps;

            /* Rival R_{=8} */
            gem_step_R(&g_cur, &g_nxt, 1);
            if (gem_equal(&g_nxt, &g_cur)) ++eq8_frozen;

            /* R_{>=8} for 10 steps */
            for (int t = 1; t <= 10; ++t) {
                gem_step_R(&g_cur, &g_nxt, 0);
                gem_copy(&g_cur, &g_nxt);
                if (t == 5 || (c == 0 && v == 1 && (t == 1 || t == 4))) {
                    int diff = 0, max_r = 0;
                    for (int u = 0; u < 450; ++u) {
                        if (g_cur.t[0][u] != g_ht.t[0][u] ||
                            g_cur.t[1][u] != g_ht.t[1][u] ||
                            g_cur.t[2][u] != g_ht.t[2][u]) {
                            ++diff;
                            if (d0[u] > max_r) max_r = d0[u];
                        }
                    }
                    if (t == 5 && diff == 450) ++ge8_detonated;
                    if (c == 0 && v == 1 && t == 1) {
                        CompSummary cs1; analyze_gem(&g_cur, &cs1, cid);
                        canon_t1_diff = diff; canon_t1_rad = max_r; canon_t1_chi = cs1.chi;
                    }
                    if (c == 0 && v == 1 && t == 4) {
                        CompSummary cs4; analyze_gem(&g_cur, &cs4, cid);
                        canon_t4_diff = diff; canon_t4_rad = max_r; canon_t4_chi = cs4.chi;
                    }
                }
            }
            CompSummary cs10;
            analyze_gem(&g_cur, &cs10, cid);
            if (cs10.chi < chi_t10_min) chi_t10_min = cs10.chi;
            if (cs10.chi > chi_t10_max) chi_t10_max = cs10.chi;
        }
    }

    kv("rgd3_vac_ge8_fixed", vac_ge8_fixed);
    kv("rgd3_vac_eq6_chi_step1", cs6.chi);
    kv("rgd3_total_swaps", total_swaps);
    kv("rgd3_chi0_swaps", chi0_swaps);
    kv("rgd3_chi_neg2_swaps", chi_neg2_swaps);
    kv("rgd3_ge8_detonated_by_t5", ge8_detonated);
    kv("rgd3_ge8_chi_t10_min", chi_t10_min);
    kv("rgd3_ge8_chi_t10_max", chi_t10_max);
    kv("rgd3_eq8_frozen", eq8_frozen);
    kv("rgd3_canon_t1_diff", canon_t1_diff);
    kv("rgd3_canon_t1_rad", canon_t1_rad);
    kv("rgd3_canon_t1_chi", canon_t1_chi);
    kv("rgd3_canon_t4_diff", canon_t4_diff);
    kv("rgd3_canon_t4_rad", canon_t4_rad);
    kv("rgd3_canon_t4_chi", canon_t4_chi);
}

/* =========================================================================
 * CHECK 4: G16^(m) Z-voltage covering tower (m=9 vs m=10, 48 substeps)
 * ========================================================================= */
static short g_base48[48][3][16];
static short g_seq9[48][3][144];
static short g_seq10[48][3][160];

static void build_g16_cover(Gem *gm, int m) {
    static const short b16[3][16] = {
        {12, 9, 8, 15, 14, 11, 13, 10, 2, 1, 7, 5, 0, 6, 4, 3},
        {11, 15, 13, 9, 10, 12, 8, 14, 6, 3, 4, 0, 5, 2, 7, 1},
        {9, 8, 11, 13, 15, 14, 10, 12, 1, 0, 6, 2, 7, 3, 5, 4}
    };
    gm->n = 16 * m;
    for (int c = 0; c < 3; ++c) {
        for (int u = 0; u < 8; ++u) {
            int v = b16[c][u];
            int dv = 0;
            if ((c == 0 && u == 6) || (c == 1 && u == 6) || (c == 2 && u == 4)) dv = 1 % m;
            for (int j = 0; j < m; ++j) {
                int j2 = (j + dv) % m;
                gm->t[c][j * 16 + u] = (short)(j2 * 16 + v);
                gm->t[c][j2 * 16 + v] = (short)(j * 16 + u);
            }
        }
    }
}

static int check_joint_iso_r(int r) {
    /* Verify single static sheet-identifying map (v, sh mod 9) <-> (v, sh mod 10)
       is an exact spacetime-film isomorphism on B_r((u,0); substep s) for all u=0..15, s=0..47 */
    for (int u = 0; u < 16; ++u) {
        for (int s = 0; s < 48; ++s) {
            /* BFS in seq9 from u (sheet 0) */
            short dist9[144], q9[144];
            for (int i = 0; i < 144; ++i) dist9[i] = -1;
            int h = 0, tl = 0;
            dist9[u] = 0; q9[tl++] = (short)u;
            while (h < tl) {
                int x = q9[h++];
                if (dist9[x] == r) continue;
                for (int c = 0; c < 3; ++c) {
                    int y = g_seq9[s][c][x];
                    if (dist9[y] == -1) {
                        dist9[y] = (short)(dist9[x] + 1);
                        q9[tl++] = (short)y;
                    }
                }
            }
            /* BFS in seq10 from u (sheet 0) */
            short dist10[160], q10[160];
            for (int i = 0; i < 160; ++i) dist10[i] = -1;
            int h2 = 0, tl2 = 0;
            dist10[u] = 0; q10[tl2++] = (short)u;
            while (h2 < tl2) {
                int x = q10[h2++];
                if (dist10[x] == r) continue;
                for (int c = 0; c < 3; ++c) {
                    int y = g_seq10[s][c][x];
                    if (dist10[y] == -1) {
                        dist10[y] = (short)(dist10[x] + 1);
                        q10[tl2++] = (short)y;
                    }
                }
            }
            if (tl != tl2) return 0;
            /* Verify every node x in q9 has signed sheet strictly inside [-3..+3], maps to same node in q10,
               and all 3 incident edges match bit-for-bit! */
            for (int i = 0; i < tl; ++i) {
                int x9 = q9[i];
                int bv = x9 % 16;
                int sh = x9 / 16;
                if (sh > 4) sh -= 9;
                if (sh <= -4 || sh >= 4) return 0; /* wraparound boundary guard: abs(sh) < (9-1)/2 = 4 */
                int sh10 = (sh + 10) % 10;
                int x10 = sh10 * 16 + bv;
                if (dist10[x10] != dist9[x9]) return 0;
                for (int c = 0; c < 3; ++c) {
                    int y9 = g_seq9[s][c][x9];
                    int y10 = g_seq10[s][c][x10];
                    int in9 = (dist9[y9] != -1);
                    int in10 = (dist10[y10] != -1);
                    if (in9 != in10) return 0;
                    if (in9) {
                        int ybv9 = y9 % 16, ysh9 = y9 / 16;
                        if (ysh9 > 4) ysh9 -= 9;
                        int ybv10 = y10 % 16, ysh10 = y10 / 16;
                        if (ysh10 > 5) ysh10 -= 10;
                        if (ybv9 != ybv10 || ysh9 != ysh10) return 0;
                    }
                }
            }
        }
    }
    return 1;
}

static void run_rgd4(void) {
    Gem base, bcur, bs1, bs2;
    build_g16_cover(&base, 1);
    gem_copy(&bcur, &base);
    int base_period = 0;
    for (int t = 0; t < 16; ++t) {
        for (int c = 0; c < 3; ++c)
            for (int i = 0; i < 16; ++i) g_base48[3 * t][c][i] = bcur.t[c][i];
        gem_substep(&bcur, &bs1, 0, 1, 2, 0);
        for (int c = 0; c < 3; ++c)
            for (int i = 0; i < 16; ++i) g_base48[3 * t + 1][c][i] = bs1.t[c][i];
        gem_substep(&bs1, &bs2, 1, 2, 0, 0);
        for (int c = 0; c < 3; ++c)
            for (int i = 0; i < 16; ++i) g_base48[3 * t + 2][c][i] = bs2.t[c][i];
        gem_substep(&bs2, &bcur, 2, 0, 1, 0);
        if (base_period == 0 && gem_equal(&bcur, &base)) base_period = t + 1;
    }

    /* Evolve m=9 (144 verts) and m=10 (160 verts) for 16 full steps (48 substeps) */
    const int ms[2] = {9, 10};
    int per_out[2] = {0, 0}, comm_viol[2] = {0, 0};
    int chi_even[2] = {0, 0}, chi_odd[2] = {0, 0}, par_out[2] = {0, 0};
    int conn_bip[2] = {0, 0};

    for (int mi = 0; mi < 2; ++mi) {
        int m = ms[mi];
        int N = 16 * m;
        Gem g0, cur, s1, s2;
        build_g16_cover(&g0, m);
        CompSummary cs0;
        short cid[MAXN];
        analyze_gem(&g0, &cs0, cid);
        conn_bip[mi] = (cs0.num_comps == 1 && cs0.bipartite == 1) ? 1 : 0;
        par_out[mi] = cs0.parity_mask;
        gem_copy(&cur, &g0);
        for (int t = 0; t < 16; ++t) {
            CompSummary cst;
            analyze_gem(&cur, &cst, cid);
            if (t == 0) chi_even[mi] = cst.chi;
            if (t == 1) chi_odd[mi] = cst.chi;
            for (int c = 0; c < 3; ++c) {
                for (int u = 0; u < N; ++u) {
                    if (mi == 0) g_seq9[3 * t][c][u] = cur.t[c][u];
                    else g_seq10[3 * t][c][u] = cur.t[c][u];
                    if ((cur.t[c][u] % 16) != g_base48[3 * t][c][u % 16]) ++comm_viol[mi];
                }
            }
            gem_substep(&cur, &s1, 0, 1, 2, 0);
            for (int c = 0; c < 3; ++c) {
                for (int u = 0; u < N; ++u) {
                    if (mi == 0) g_seq9[3 * t + 1][c][u] = s1.t[c][u];
                    else g_seq10[3 * t + 1][c][u] = s1.t[c][u];
                    if ((s1.t[c][u] % 16) != g_base48[3 * t + 1][c][u % 16]) ++comm_viol[mi];
                }
            }
            gem_substep(&s1, &s2, 1, 2, 0, 0);
            for (int c = 0; c < 3; ++c) {
                for (int u = 0; u < N; ++u) {
                    if (mi == 0) g_seq9[3 * t + 2][c][u] = s2.t[c][u];
                    else g_seq10[3 * t + 2][c][u] = s2.t[c][u];
                    if ((s2.t[c][u] % 16) != g_base48[3 * t + 2][c][u % 16]) ++comm_viol[mi];
                }
            }
            gem_substep(&s2, &cur, 2, 0, 1, 0);
            if (per_out[mi] == 0 && gem_equal(&cur, &g0)) per_out[mi] = t + 1;
        }
    }

    int iso_r1 = check_joint_iso_r(1);
    int iso_r2 = check_joint_iso_r(2);
    int iso_r3 = check_joint_iso_r(3);
    int iso_r4 = check_joint_iso_r(4);

    kv("rgd4_base_period", base_period);
    kv("rgd4_m9_conn_bip", conn_bip[0]);
    kv("rgd4_m9_period", per_out[0]);
    kv("rgd4_m9_comm_viol", comm_viol[0]);
    kv("rgd4_m9_chi_even", chi_even[0]);
    kv("rgd4_m9_chi_odd", chi_odd[0]);
    kv("rgd4_m9_parity_mask", par_out[0]);
    kv("rgd4_m10_conn_bip", conn_bip[1]);
    kv("rgd4_m10_period", per_out[1]);
    kv("rgd4_m10_comm_viol", comm_viol[1]);
    kv("rgd4_m10_chi_even", chi_even[1]);
    kv("rgd4_m10_chi_odd", chi_odd[1]);
    kv("rgd4_m10_parity_mask", par_out[1]);
    kv("rgd4_joint_iso_r1", iso_r1);
    kv("rgd4_joint_iso_r2", iso_r2);
    kv("rgd4_joint_iso_r3", iso_r3);
    kv("rgd4_joint_iso_r4", iso_r4);
}

void _start(void) {
    run_rgd1();
    run_rgd2();
    run_rgd3();
    run_rgd4();
    out("RGD_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
}
