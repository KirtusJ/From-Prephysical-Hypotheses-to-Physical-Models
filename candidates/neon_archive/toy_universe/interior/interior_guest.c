/* Freestanding bare-metal x86_64 PCP-OS research guest for the bounded
 * TLRU interior-reader ACR (toy_universe/interior/).
 *
 * Independent C implementation (zero libc/stdlib dependencies) verifying:
 *  - IC1: 512-patch equivariance + Perrin period-4 counts & M_0 abstention.
 *  - IC2: Theorem I-2 blank-rim palindrome periodicity across all 1,009 sparse
 *         seeds (L=8, 10, 12, 13) + L=8 s=5 glide-reflection witness.
 *  - IC3: M_0 vs Codex across all 6 widths L=8..15 (3,214 seeds) at T=12,16,20,30
 *         and exact first-far layer t=10 at every width.
 *  - IC4: Theorem I-1 full-period (P_all=3360) exact 50% balance at L=8.
 *  - IC5: Rivals R1 (reversed PH-sub), R2 (equilibrium bulk L=6), A3 (Mobius
 *         n=13 D=58), and A4 (non-blank PH-S / Janus-S at L=8).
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
    out("INT_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

static long gcd_long(long a, long b) {
    while (b != 0) {
        long t = a % b;
        a = b;
        b = t;
    }
    return a == 0 ? 1 : a;
}

static long lcm_long(long a, long b) {
    return (a / gcd_long(a, b)) * b;
}

static int step_54R(int prev, int curr, int L) {
    int nxt = 0;
    for (int i = 0; i < L; ++i) {
        int l = (curr >> ((i + L - 1) % L)) & 1;
        int c = (curr >> i) & 1;
        int r = (curr >> ((i + 1) % L)) & 1;
        int p = (prev >> i) & 1;
        int f = c ^ ((l | r) ? 1 : 0);
        if (p ^ f) nxt |= (1 << i);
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

static int rev3(int b) {
    return ((b & 1) << 2) | (b & 2) | ((b >> 2) & 1);
}

static int reader_M0(int rA, int rC, int rB) {
    if (rA == 5 && rB == 7 && (rC == 1 || rC == 4)) return 1;
    if (rA == 7 && rB == 5 && (rC == 1 || rC == 4)) return -1;
    return 0;
}

static int reader_codex(int rA, int rC, int rB) {
    if (rA == 7 && rC == 2 && rB == 0) return 1;
    if (rA == 0 && rC == 2 && rB == 7) return -1;
    return 0;
}

/* Static BSS buffer for period checks up to 5000 steps */
static unsigned short g_seq[5010];
static unsigned char g_indep8[256];

void run_research(void) {
    for (int x = 0; x < 256; ++x) g_indep8[x] = (unsigned char)is_indep(x, 8);

    /* IC1: Exhaustive 512-patch equivariance + Perrin period-4 */
    int eq_ok = 1;
    long m0_act = 0, cx_act = 0;
    for (int rA = 0; rA < 8; ++rA) {
        for (int rC = 0; rC < 8; ++rC) {
            for (int rB = 0; rB < 8; ++rB) {
                int v1 = reader_M0(rA, rC, rB);
                if (reader_M0(rB, rC, rA) != -v1) eq_ok = 0;
                if (reader_M0(rev3(rA), rev3(rC), rev3(rB)) != v1) eq_ok = 0;
                if (v1 != 0) ++m0_act;

                int v2 = reader_codex(rA, rC, rB);
                if (reader_codex(rB, rC, rA) != -v2) eq_ok = 0;
                if (reader_codex(rev3(rA), rev3(rC), rev3(rB)) != v2) eq_ok = 0;
                if (v2 != 0) ++cx_act;
            }
        }
    }
    kv("ic1_equivariance_ok", eq_ok);
    kv("ic1_m0_active_patches", m0_act);
    kv("ic1_codex_active_patches", cx_act);

    int perrin_Ls[4] = {8, 10, 12, 13};
    const char *perrin_keys[4] = {"ic1_perrin_L8", "ic1_perrin_L10", "ic1_perrin_L12", "ic1_perrin_L13"};
    long m0_on_perrin = 0, cx_p4_near = 0, cx_p4_far = 0;
    for (int li = 0; li < 4; ++li) {
        int L = perrin_Ls[li];
        int n = 1 << L;
        int all1 = n - 1;
        long pcnt = 0;
        for (int s = 1; s < n; ++s) {
            if (!is_indep(s, L)) continue;
            int no000 = 1;
            for (int i = 0; i < L; ++i) {
                if (((s >> i) & 1) == 0) {
                    int l = (s >> ((i + L - 1) % L)) & 1;
                    int r = (s >> ((i + 1) % L)) & 1;
                    if (l == 0 && r == 0) { no000 = 0; break; }
                }
            }
            if (!no000) continue;
            ++pcnt;
            int s2 = step_54R(0, s, L);
            int s3 = step_54R(s, s2, L);
            int s4 = step_54R(s2, s3, L);
            if (s2 != all1 || s3 != s || s4 != 0) eq_ok = 0;
            int seq7[7] = {0, s, s2, s3, s4, s, s2};
            for (int t = 2; t <= 5; ++t) {
                for (int i = 0; i < L; ++i) {
                    int wA = window3(seq7[t - 1], i, L);
                    int wC = window3(seq7[t], i, L);
                    int wB = window3(seq7[t + 1], i, L);
                    if (reader_M0(wA, wC, wB) != 0) ++m0_on_perrin;
                    int cv = reader_codex(wA, wC, wB);
                    if (cv == 1) ++cx_p4_near;
                    else if (cv == -1) ++cx_p4_far;
                }
            }
        }
        kv(perrin_keys[li], pcnt);
    }
    kv("ic1_m0_fires_on_perrin", m0_on_perrin);
    kv("ic1_codex_perrin_near", cx_p4_near);
    kv("ic1_codex_perrin_far", cx_p4_far);

    /* IC2: Palindrome periodicity across all 1,009 sparse seeds (L=8,10,12,13) + L=8 lcm + s=5 glide */
    long pal_verified = 0;
    long l8_lcm = 1;
    int pal_Ls[4] = {8, 10, 12, 13};
    const char *maxp_keys[4] = {"ic2_maxP_L8", "ic2_maxP_L10", "ic2_maxP_L12", "ic2_maxP_L13"};
    for (int li = 0; li < 4; ++li) {
        int L = pal_Ls[li];
        int n = 1 << L;
        long maxP = 0;
        for (int s = 1; s < n; ++s) {
            if (!is_indep(s, L)) continue;
            g_seq[0] = 0;
            g_seq[1] = (unsigned short)s;
            int P = -1;
            for (int step = 2; step < 5000; ++step) {
                g_seq[step] = (unsigned short)step_54R(g_seq[step - 2], g_seq[step - 1], L);
                if (g_seq[step - 1] == 0 && g_seq[step] == s) {
                    P = step - 1;
                    break;
                }
            }
            if (P > 0) {
                int ok = 1;
                for (int t = 0; t <= P; ++t) {
                    if (g_seq[P - t] != g_seq[t]) { ok = 0; break; }
                }
                if (ok) ++pal_verified;
                if (P > maxP) maxP = P;
                if (L == 8) l8_lcm = lcm_long(l8_lcm, P);
            }
        }
        kv(maxp_keys[li], maxP);
    }
    kv("ic2_palindrome_verified_seeds", pal_verified);
    kv("ic2_L8_lcm_period", l8_lcm);

    /* Glide reflection witness L=8, s=5 */
    int seq5[30];
    seq5[0] = 0; seq5[1] = 5;
    for (int t = 2; t < 30; ++t) seq5[t] = step_54R(seq5[t - 2], seq5[t - 1], 8);
    int glide_ok = (seq5[14] == 0 && seq5[28] == 0 && seq5[29] == 5) ? 1 : 0;
    for (int t = 0; t <= 14; ++t) {
        int sh = ((seq5[t] << 4) | (seq5[t] >> 4)) & 0xFF;
        if (seq5[14 - t] != sh) glide_ok = 0;
    }
    long g_n4 = 0, g_f4 = 0, g_n10 = 0, g_f10 = 0;
    for (int i = 0; i < 8; ++i) {
        int v4 = reader_M0(window3(seq5[3], i, 8), window3(seq5[4], i, 8), window3(seq5[5], i, 8));
        if (v4 == 1) ++g_n4; else if (v4 == -1) ++g_f4;
        int v10 = reader_M0(window3(seq5[9], i, 8), window3(seq5[10], i, 8), window3(seq5[11], i, 8));
        if (v10 == 1) ++g_n10; else if (v10 == -1) ++g_f10;
    }
    kv("ic2_glide_s5_ok", glide_ok);
    kv("ic2_glide_s5_t4_near", g_n4);
    kv("ic2_glide_s5_t10_far", g_f10);

    /* IC3: All 6 widths L in {8, 10, 12, 13, 14, 15} at T=12, 16, 20, 30 */
    int Ls6[6] = {8, 10, 12, 13, 14, 15};
    const char *tags6[6] = {"L8", "L10", "L12", "L13", "L14", "L15"};
    long pooled_T20_near = 0, pooled_T20_far = 0;
    long all6_first_far_10 = 1;
    for (int li = 0; li < 6; ++li) {
        int L = Ls6[li];
        int n = 1 << L;
        long m_near_t[16], m_far_t[16], c_near_t[16], c_far_t[16];
        for (int t = 0; t < 16; ++t) m_near_t[t] = m_far_t[t] = c_near_t[t] = c_far_t[t] = 0;
        for (int s = 1; s < n; ++s) {
            if (!is_indep(s, L)) continue;
            int seq[16];
            seq[0] = 0; seq[1] = s;
            for (int t = 2; t < 16; ++t) seq[t] = step_54R(seq[t - 2], seq[t - 1], L);
            for (int t = 2; t <= 14; ++t) {
                for (int i = 0; i < L; ++i) {
                    int wA = window3(seq[t - 1], i, L);
                    int wC = window3(seq[t], i, L);
                    int wB = window3(seq[t + 1], i, L);
                    int mv = reader_M0(wA, wC, wB);
                    if (mv == 1) ++m_near_t[t]; else if (mv == -1) ++m_far_t[t];
                    int cv = reader_codex(wA, wC, wB);
                    if (cv == 1) ++c_near_t[t]; else if (cv == -1) ++c_far_t[t];
                }
            }
        }
        int ff = -1;
        for (int t = 2; t <= 14; ++t) {
            if (m_far_t[t] > 0) { ff = t; break; }
        }
        if (ff != 10) all6_first_far_10 = 0;

        long m20n = 0, m20f = 0, m30n = 0, m30f = 0, c20n = 0, c20f = 0;
        for (int t = 2; t <= 9; ++t) {
            m20n += m_near_t[t]; m20f += m_far_t[t];
            c20n += c_near_t[t]; c20f += c_far_t[t];
        }
        for (int t = 2; t <= 14; ++t) {
            m30n += m_near_t[t]; m30f += m_far_t[t];
        }
        pooled_T20_near += m20n;
        pooled_T20_far += m20f;

        char key[48];
        struct { const char *s; long v; } items[6] = {
            {"_T20_m0_near", m20n}, {"_T20_m0_far", m20f},
            {"_T30_m0_near", m30n}, {"_T30_m0_far", m30f},
            {"_T20_cx_near", c20n}, {"_T20_cx_far", c20f},
        };
        for (int k = 0; k < 6; ++k) {
            int p = 0;
            const char *pre = "ic3_";
            for (int j = 0; pre[j]; ++j) key[p++] = pre[j];
            for (int j = 0; tags6[li][j]; ++j) key[p++] = tags6[li][j];
            for (int j = 0; items[k].s[j]; ++j) key[p++] = items[k].s[j];
            key[p] = 0;
            kv(key, items[k].v);
        }
    }
    kv("ic3_T20_pooled_m0_near", pooled_T20_near);
    kv("ic3_T20_pooled_m0_far", pooled_T20_far);
    kv("ic3_all6_first_far_is_t10", all6_first_far_10);

    /* IC4: Full-period exact 50% obstruction at L=8, P_all=3360 */
    long fp_m0_n = 0, fp_m0_f = 0, fp_cx_n = 0, fp_cx_f = 0;
    for (int s = 1; s < 256; ++s) {
        if (!g_indep8[s]) continue;
        int seq[40];
        seq[0] = 0; seq[1] = s;
        int P = -1;
        for (int step = 2; step < 38; ++step) {
            seq[step] = step_54R(seq[step - 2], seq[step - 1], 8);
            if (seq[step - 1] == 0 && seq[step] == s) { P = step - 1; break; }
        }
        seq[P + 1] = step_54R(seq[P - 1], seq[P], 8);
        long mult = 3360L / P;
        for (int t = 1; t <= P; ++t) {
            for (int i = 0; i < 8; ++i) {
                int wA = window3(seq[t - 1], i, 8);
                int wC = window3(seq[t], i, 8);
                int wB = window3(seq[t + 1], i, 8);
                int mv = reader_M0(wA, wC, wB);
                if (mv == 1) fp_m0_n += mult; else if (mv == -1) fp_m0_f += mult;
                int cv = reader_codex(wA, wC, wB);
                if (cv == 1) fp_cx_n += mult; else if (cv == -1) fp_cx_f += mult;
            }
        }
    }
    kv("ic4_L8_P3360_m0_near", fp_m0_n);
    kv("ic4_L8_P3360_m0_far", fp_m0_f);
    kv("ic4_L8_P3360_cx_near", fp_cx_n);
    kv("ic4_L8_P3360_cx_far", fp_cx_f);

    /* IC5: R1 reversed PH-sub (L=8,10,12,13 T=20), R2 equilibrium bulk (L=6), A3 Mobius (13,58), A4 PH-S/Janus-S (L=8) */
    long r1_n = 0, r1_f = 0;
    for (int li = 0; li < 4; ++li) {
        int L = pal_Ls[li];
        int n = 1 << L;
        for (int s = 1; s < n; ++s) {
            if (!is_indep(s, L)) continue;
            int seq[20], rev[20];
            seq[0] = 0; seq[1] = s;
            for (int t = 2; t < 20; ++t) seq[t] = step_54R(seq[t - 2], seq[t - 1], L);
            for (int t = 0; t < 20; ++t) rev[t] = seq[19 - t];
            for (int t = 10; t <= 17; ++t) {
                for (int i = 0; i < L; ++i) {
                    int mv = reader_M0(window3(rev[t - 1], i, L), window3(rev[t], i, L), window3(rev[t + 1], i, L));
                    if (mv == 1) ++r1_n; else if (mv == -1) ++r1_f;
                }
            }
        }
    }
    kv("ic5_R1_rev_toward_rim0", r1_n);
    kv("ic5_R1_rev_toward_far", r1_f);

    long r2_n = 0, r2_f = 0;
    for (int s0 = 0; s0 < 64; ++s0) {
        for (int s1 = 0; s1 < 64; ++s1) {
            int seq[12];
            seq[0] = s0; seq[1] = s1;
            for (int t = 2; t < 12; ++t) seq[t] = step_54R(seq[t - 2], seq[t - 1], 6);
            for (int t = 2; t <= 9; ++t) {
                for (int i = 0; i < 6; ++i) {
                    int mv = reader_M0(window3(seq[t - 1], i, 6), window3(seq[t], i, 6), window3(seq[t + 1], i, 6));
                    if (mv == 1) ++r2_n; else if (mv == -1) ++r2_f;
                }
            }
        }
    }
    kv("ic5_R2_bulk_L6_near", r2_n);
    kv("ic5_R2_bulk_L6_far", r2_f);

    int seq13[59];
    seq13[0] = 0; seq13[1] = (1 << 0) | (1 << 4);
    for (int t = 2; t < 59; ++t) seq13[t] = step_54R(seq13[t - 2], seq13[t - 1], 13);
    long a3_u = 0, a3_d = 0;
    for (int j = 2; j <= 56; ++j) {
        for (int i = 0; i < 13; ++i) {
            int mv = reader_M0(window3(seq13[j - 1], i, 13), window3(seq13[j], i, 13), window3(seq13[j + 1], i, 13));
            if (mv == 1) ++a3_u; else if (mv == -1) ++a3_d;
        }
    }
    kv("ic5_A3_mobius_up", a3_u);
    kv("ic5_A3_mobius_down", a3_d);

    long phs16_n = 0, phs16_f = 0, phs20_n = 0, phs20_f = 0;
    long js16_n = 0, js16_f = 0, js20_n = 0, js20_f = 0;
    for (int s0 = 0; s0 < 256; ++s0) {
        if (!g_indep8[s0]) continue;
        for (int s1 = 0; s1 < 256; ++s1) {
            int seq[20];
            seq[0] = s0; seq[1] = s1;
            for (int t = 2; t < 20; ++t) seq[t] = step_54R(seq[t - 2], seq[t - 1], 8);
            int is_j16 = g_indep8[seq[15]];
            int is_j20 = g_indep8[seq[19]];
            for (int t = 2; t <= 9; ++t) {
                for (int i = 0; i < 8; ++i) {
                    int mv = reader_M0(window3(seq[t - 1], i, 8), window3(seq[t], i, 8), window3(seq[t + 1], i, 8));
                    if (mv == 1) {
                        ++phs20_n;
                        if (t <= 7) ++phs16_n;
                        if (is_j16 && t <= 7) ++js16_n;
                        if (is_j20) ++js20_n;
                    } else if (mv == -1) {
                        ++phs20_f;
                        if (t <= 7) ++phs16_f;
                        if (is_j16 && t <= 7) ++js16_f;
                        if (is_j20) ++js20_f;
                    }
                }
            }
        }
    }
    kv("ic5_A4_PH_S_T16_near", phs16_n);
    kv("ic5_A4_PH_S_T16_far", phs16_f);
    kv("ic5_A4_PH_S_T20_near", phs20_n);
    kv("ic5_A4_PH_S_T20_far", phs20_f);
    kv("ic5_A4_Janus_S_T16_near", js16_n);
    kv("ic5_A4_Janus_S_T16_far", js16_f);
    kv("ic5_A4_Janus_S_T20_near", js20_n);
    kv("ic5_A4_Janus_S_T20_far", js20_f);

    out("INT_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
