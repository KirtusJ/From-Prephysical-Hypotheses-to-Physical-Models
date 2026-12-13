/* Freestanding bare-metal x86_64 PCP-OS research guest for the R8
 * common-occurrence deletion review.
 *
 * Independently computes (with zero libc/stdlib dependencies):
 *  1. Exhaustive enumeration of all 105 fixed-point-free involutions on 8 phases,
 *     verifying 8 admissible R8 matchings, intrinsic D(x) addresses, and the
 *     half-turn involution adverse control.
 *  2. Level-two period control under both indexing readings (m=2 -> 64,
 *     level k=2 -> 512 on X_0 and 8 on X_2 under S_2) with proper-divisor
 *     adverse controls across negative and positive t in [-1024, 1023].
 *  3. Start-aligned witness W_{alpha^(3)} (alpha^(3) = -8^3 / 7) vs W_0:
 *     0 mismatches on levels 0..2 across [-1024, 1023], plus First Adverse
 *     Control crossing horizon to k=3 and k=4 at t=0 and seam -1 -> 0.
 *  4. Fixed rival W_{-1/7}: unshifted mismatch control at t=0 vs shift-coupled
 *     Phi_3(t) = t + 73 exact match on levels 0..2 and mismatch at k=3.
 *  5. Fixed-level adaptive stopping game (m=3) and unbounded two-way dual
 *     witnesses (C_1 -> C_0 and C_0 -> C_1) plus start-pinned semi-decider
 *     false-rejection adverse control on C_1.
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
    out("R8_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

static long floor_div(long a, long d) {
    long q = a / d;
    long r = a % d;
    if (r < 0) q -= 1;
    return q;
}

static long floor_mod(long a, long d) {
    long r = a % d;
    if (r < 0) r += d;
    return r;
}

static long pow8(int k) {
    long p = 1;
    for (int i = 0; i < k; ++i) p *= 8L;
    return p;
}

/* Model kinds:
 *   0: W_0 (alpha = 0, R8)
 *   1: W_{alpha^(param)} where alpha^(m) = -8^m / 7
 *   2: W_{-1/7} where alpha = -1/7
 *   3: W_{param} where alpha = integer param (in C_1)
 */
static long alpha_mod(int kind, long param, int k) {
    if (k <= 0) return 0;
    long p = pow8(k);
    if (kind == 0) return 0;
    if (kind == 1) {
        if (k <= (int)param) return 0;
        return (p - pow8((int)param)) / 7L;
    }
    if (kind == 2) {
        return (p - 1L) / 7L;
    }
    return floor_mod(param, p);
}

static int level_digit(long t, int k, int kind, long param) {
    long a_k = alpha_mod(kind, param, k);
    long a_k1 = alpha_mod(kind, param, k + 1);
    long step = pow8(k);
    long t_recent = t - floor_mod(t - a_k, step);
    long q = (t_recent - a_k) / step;
    long c_k = (a_k1 - a_k) / step;
    int d_inh = (int)floor_mod(q - c_k, 8L);
    int d_frm = (int)floor_mod(floor_div(t - a_k1, step), 8L);
    if (d_inh != d_frm) return -99;
    return d_inh;
}

/* -------- Part 1: Exhaustive 105-involution check -------- */
static int cur_j[8];
static long total_inv = 0;
static long admissible_inv = 0;
static int zero_phase_mask = 0;
static int orbit_ok_count = 0;
static const int CANON_ORBIT[8] = {0, 1, 2, 5, 3, 7, 6, 4};

static unsigned char reach_mask(const int *jmap, int start, int depth) {
    unsigned char mask = (unsigned char)(1u << start);
    for (int d = 0; d < depth; ++d) {
        unsigned char nxt = 0;
        for (int x = 0; x < 8; ++x) {
            if (mask & (1u << x)) {
                int sx = (x + 1) & 7;
                nxt |= (unsigned char)(1u << sx);
                nxt |= (unsigned char)(1u << jmap[sx]);
            }
        }
        mask = nxt;
    }
    return mask;
}

static int popcount8(unsigned char m) {
    int c = 0;
    for (int i = 0; i < 8; ++i) c += (m >> i) & 1;
    return c;
}

static void check_current_inv(void) {
    total_inv += 1;
    int ok = 1;
    for (int s = 0; s < 8; ++s) {
        if (reach_mask(cur_j, s, 3) != 0xFFu) {
            ok = 0;
            break;
        }
    }
    if (!ok) return;
    admissible_inv += 1;

    unsigned char r2[8];
    int dbit[8];
    int addr[8];
    for (int x = 0; x < 8; ++x) r2[x] = reach_mask(cur_j, x, 2);
    for (int x = 0; x < 8; ++x) {
        dbit[x] = (r2[(x + 1) & 7] == r2[(cur_j[x] + 1) & 7]) ? 1 : 0;
    }
    int z0 = -1;
    for (int x = 0; x < 8; ++x) {
        addr[x] = (dbit[(x + 7) & 7] << 2) | (dbit[x] << 1) | dbit[(x + 1) & 7];
        if (addr[x] == 0) z0 = x;
    }
    if (z0 >= 0) {
        zero_phase_mask |= (1 << z0);
        int match = 1;
        for (int i = 0; i < 8; ++i) {
            if (addr[(z0 + i) & 7] != CANON_ORBIT[i]) match = 0;
        }
        if (match) orbit_ok_count += 1;
    }
}

static void enum_inv(void) {
    int first = -1;
    for (int i = 0; i < 8; ++i) {
        if (cur_j[i] == -1) {
            first = i;
            break;
        }
    }
    if (first == -1) {
        check_current_inv();
        return;
    }
    for (int j = first + 1; j < 8; ++j) {
        if (cur_j[j] == -1) {
            cur_j[first] = j;
            cur_j[j] = first;
            enum_inv();
            cur_j[first] = -1;
            cur_j[j] = -1;
        }
    }
}

/* -------- Part 5: Adaptive stopping helpers -------- */
static unsigned long run_fixed_adaptive_m3(int kind, long param, long start_t,
                                           long *out_step, long *out_off, long *out_verdict) {
    long t = start_t;
    unsigned long state = 0x13579BDFUL;
    unsigned long trace_hash = 0x9E3779B97F4A7C15UL;
    int seen_seam = 0;
    for (long step = 0; step < 4096; ++step) {
        int d0 = level_digit(t, 0, kind, param);
        int d1 = level_digit(t, 1, kind, param);
        int d2 = level_digit(t, 2, kind, param);
        int p0 = level_digit(t - 1, 0, kind, param);
        int p1 = level_digit(t - 1, 1, kind, param);
        int p2 = level_digit(t - 1, 2, kind, param);
        trace_hash = trace_hash * 1315423911UL ^ (unsigned long)((t - start_t) + 10000L);
        trace_hash = trace_hash * 2654435761UL ^ (unsigned long)((d0 << 6) | (d1 << 3) | d2);

        state = ((state * 33UL) ^ (unsigned long)(d0 + 1)) & 0xFFFFFFFFUL;
        state = ((state * 33UL) ^ (unsigned long)(d1 + 1)) & 0xFFFFFFFFUL;
        state = ((state * 33UL) ^ (unsigned long)(d2 + 1)) & 0xFFFFFFFFUL;

        if (p0 == 7 && p1 == 7 && p2 == 7 && d0 == 0 && d1 == 0 && d2 == 0) {
            seen_seam = 1;
        }
        if (seen_seam && step >= 20 && (state & 0x7UL) == 0UL) {
            *out_step = step;
            *out_off = t - start_t;
            *out_verdict = (long)(state & 1UL);
            return trace_hash;
        }
        long jump;
        if (!seen_seam) {
            jump = 1;
        } else if ((state & 0x18UL) == 0x18UL) {
            jump = -3;
        } else {
            jump = 1 + (d0 ^ d2);
        }
        t += jump;
    }
    *out_step = -1;
    *out_off = 0;
    *out_verdict = -1;
    return 0;
}

static unsigned long run_unbounded_adaptive(int kind, long param, long start_t,
                                            long *out_steps, long *out_max_k, long *out_verdict) {
    int k = 0;
    long offset = 0;
    unsigned long acc = 17UL;
    unsigned long qhash = 0x517CC1B727220A95UL;
    int max_k = 0;
    long steps = 0;
    for (int step = 0; step < 12; ++step) {
        int val = level_digit(start_t + offset, k, kind, param);
        if (k > max_k) max_k = k;
        steps = step + 1;
        acc = (acc * 131UL + (unsigned long)(val * 17 + k * 7 + step)) & 0xFFFFFFFFUL;
        qhash = qhash * 6364136223846793005UL + (unsigned long)((k << 4) ^ val) ^ (unsigned long)offset;
        if (step >= 5 && ((val & 1) == 0 || step == 11)) {
            break;
        }
        k = k + 1 + (val & 1);
        int pexp = k < 4 ? k : 4;
        offset = offset * (-3L) + (long)(val + 1) * pow8(pexp);
    }
    *out_steps = steps;
    *out_max_k = max_k;
    *out_verdict = (long)(acc & 1UL);
    return qhash;
}

static long semi_decider_first_nonzero(int kind, long param, long start_t, int max_k) {
    for (int k = 0; k < max_k; ++k) {
        if (level_digit(start_t, k, kind, param) != 0) return (long)k;
    }
    return -1;
}

void run_research(void) {
    /* 1. Exhaustive 105 involutions + half-turn adverse control */
    for (int i = 0; i < 8; ++i) cur_j[i] = -1;
    enum_inv();
    kv("total_fpf_involutions", total_inv);
    kv("admissible_involutions", admissible_inv);
    kv("zero_phase_mask", zero_phase_mask);
    kv("canonical_orbit_matches", orbit_ok_count);

    int j_half[8];
    for (int i = 0; i < 8; ++i) j_half[i] = (i + 4) & 7;
    int half_max_reach = 0;
    for (int s = 0; s < 8; ++s) {
        int r = popcount8(reach_mask(j_half, s, 3));
        if (r > half_max_reach) half_max_reach = r;
    }
    kv("half_turn_max_depth3_reach", half_max_reach);

    /* 2. Level-two period control across W_0 (0), W_{alpha^(3)} (1,3), W_{-1/7} (2,0) */
    const int kinds[3] = {0, 1, 2};
    const long params[3] = {0, 3, 0};
    const char *m2_p64_keys[3] = {"p64_err_w0", "p64_err_a3", "p64_err_neg17"};
    const char *m2_p32_keys[3] = {"p32_adv_w0", "p32_adv_a3", "p32_adv_neg17"};
    const char *m2_small_keys[3] = {"m2_small_pass_w0", "m2_small_pass_a3", "m2_small_pass_neg17"};
    const char *k2_p512_keys[3] = {"p512_err_w0", "p512_err_a3", "p512_err_neg17"};
    const char *k2_p256_keys[3] = {"p256_adv_w0", "p256_adv_a3", "p256_adv_neg17"};
    const char *k2_small_keys[3] = {"k2_small_pass_w0", "k2_small_pass_a3", "k2_small_pass_neg17"};
    const char *k2_s2_keys[3] = {"x2_s2_p8_ok_w0", "x2_s2_p8_ok_a3", "x2_s2_p8_ok_neg17"};

    for (int idx = 0; idx < 3; ++idx) {
        int kd = kinds[idx];
        long pr = params[idx];
        long e64 = 0, e32 = 0, e512 = 0, e256 = 0;
        for (long t = -1024; t < 1024; ++t) {
            int d0 = level_digit(t, 0, kd, pr);
            int d1 = level_digit(t, 1, kd, pr);
            int d2 = level_digit(t, 2, kd, pr);
            if (level_digit(t + 64, 0, kd, pr) != d0 || level_digit(t + 64, 1, kd, pr) != d1) e64++;
            if (level_digit(t + 32, 0, kd, pr) != d0 || level_digit(t + 32, 1, kd, pr) != d1) e32++;
            if (level_digit(t + 512, 0, kd, pr) != d0 ||
                level_digit(t + 512, 1, kd, pr) != d1 ||
                level_digit(t + 512, 2, kd, pr) != d2) e512++;
            if (level_digit(t + 256, 2, kd, pr) != d2) e256++;
        }
        long m2_small_pass = 0;
        for (int lag = 1; lag < 64; ++lag) {
            int ok = 1;
            for (long t = -64; t < 64; ++t) {
                if (level_digit(t + lag, 0, kd, pr) != level_digit(t, 0, kd, pr) ||
                    level_digit(t + lag, 1, kd, pr) != level_digit(t, 1, kd, pr)) {
                    ok = 0;
                    break;
                }
            }
            if (ok) m2_small_pass++;
        }
        long k2_small_pass = 0;
        for (int lag = 1; lag < 512; ++lag) {
            int ok = 1;
            for (long t = -512; t < 512; ++t) {
                if (level_digit(t + lag, 2, kd, pr) != level_digit(t, 2, kd, pr)) {
                    ok = 0;
                    break;
                }
            }
            if (ok) k2_small_pass++;
        }
        long a2 = alpha_mod(kd, pr, 2);
        int s2_ok = 1;
        for (long q = -8; q < 16; ++q) {
            if (level_digit(a2 + 64L * (q + 8L), 2, kd, pr) != level_digit(a2 + 64L * q, 2, kd, pr)) {
                s2_ok = 0;
            }
        }
        for (int lag = 1; lag < 8; ++lag) {
            int bad_p = 1;
            for (long q = -8; q < 8; ++q) {
                if (level_digit(a2 + 64L * (q + lag), 2, kd, pr) != level_digit(a2 + 64L * q, 2, kd, pr)) {
                    bad_p = 0;
                    break;
                }
            }
            if (bad_p) s2_ok = 0;
        }
        kv(m2_p64_keys[idx], e64);
        kv(m2_p32_keys[idx], e32);
        kv(m2_small_keys[idx], m2_small_pass);
        kv(k2_p512_keys[idx], e512);
        kv(k2_p256_keys[idx], e256);
        kv(k2_small_keys[idx], k2_small_pass);
        kv(k2_s2_keys[idx], s2_ok);
    }

    /* 3. Start-aligned witness W_{alpha^(3)} vs W_0 + First Adverse Control (k=3, k=4) */
    long a3_in_horizon_err = 0;
    long a3_k3_mismatch_count = 0;
    for (long t = -1024; t < 1024; ++t) {
        for (int k = 0; k < 3; ++k) {
            if (level_digit(t, k, 0, 0) != level_digit(t, k, 1, 3)) a3_in_horizon_err++;
        }
        if (level_digit(t, 3, 0, 0) != level_digit(t, 3, 1, 3)) a3_k3_mismatch_count++;
    }
    kv("w0_vs_a3_m3_err", a3_in_horizon_err);
    kv("adv1_k3_mismatches", a3_k3_mismatch_count);
    kv("adv1_k3_w0_t0", level_digit(0, 3, 0, 0));
    kv("adv1_k3_a3_t0", level_digit(0, 3, 1, 3));
    kv("adv1_k3_w0_tm1", level_digit(-1, 3, 0, 0));
    kv("adv1_k3_a3_tm1", level_digit(-1, 3, 1, 3));
    kv("adv1_k4_w0_tm1", level_digit(-1, 4, 0, 0));
    kv("adv1_k4_w0_t0", level_digit(0, 4, 0, 0));
    kv("adv1_k4_a3_tm1", level_digit(-1, 4, 1, 3));
    kv("adv1_k4_a3_t0", level_digit(0, 4, 1, 3));

    /* 4. Fixed rival W_{-1/7}: unshifted mismatch vs shift Phi_3(t) = t + 73 */
    kv("adv2_unshifted_k0_w0_t0", level_digit(0, 0, 0, 0));
    kv("adv2_unshifted_k0_neg17_t0", level_digit(0, 0, 2, 0));
    long shift3 = alpha_mod(2, 0, 3); /* 73 */
    long shifted_m3_err = 0;
    for (long t = -1024; t < 1024; ++t) {
        for (int k = 0; k < 3; ++k) {
            if (level_digit(t, k, 0, 0) != level_digit(t + shift3, k, 2, 0)) shifted_m3_err++;
        }
    }
    kv("neg17_shift3", shift3);
    kv("w0_vs_neg17_shifted_m3_err", shifted_m3_err);
    kv("neg17_shifted_k3_w0", level_digit(0, 3, 0, 0));
    kv("neg17_shifted_k3_rival", level_digit(shift3, 3, 2, 0));

    /* 5. Adaptive stopping games & start-pinned semi-decider adverse control */
    long st0, off0, v0, st1, off1, v1, st2, off2, v2;
    unsigned long h0 = run_fixed_adaptive_m3(0, 0, 0, &st0, &off0, &v0);
    unsigned long h1 = run_fixed_adaptive_m3(1, 3, 0, &st1, &off1, &v1);
    unsigned long h2 = run_fixed_adaptive_m3(2, 0, shift3, &st2, &off2, &v2);
    kv("adapt_m3_step", st0);
    kv("adapt_m3_off", off0);
    kv("adapt_m3_verdict", v0);
    kv("adapt_m3_a3_identical", (h0 == h1 && st0 == st1 && off0 == off1 && v0 == v1) ? 1 : 0);
    kv("adapt_m3_neg17_shifted_identical", (h0 == h2 && st0 == st2 && off0 == off2 && v0 == v2) ? 1 : 0);

    long us0, um0, uv0, us1, um1, uv1;
    unsigned long uh0 = run_unbounded_adaptive(0, 0, 0, &us0, &um0, &uv0);
    unsigned long uh1 = run_unbounded_adaptive(1, um0 + 1, 0, &us1, &um1, &uv1);
    kv("unb_fwd_steps", us0);
    kv("unb_fwd_max_k", um0);
    kv("unb_fwd_witness_M", um0 + 1);
    kv("unb_fwd_identical", (uh0 == uh1 && us0 == us1 && um0 == um1 && uv0 == uv1) ? 1 : 0);

    long rs0, rm0, rv0, rs1, rm1, rv1;
    unsigned long rh0 = run_unbounded_adaptive(2, 0, 0, &rs0, &rm0, &rv0);
    long n_trunc = alpha_mod(2, 0, (int)(rm0 + 1));
    unsigned long rh1 = run_unbounded_adaptive(3, n_trunc, 0, &rs1, &rm1, &rv1);
    kv("unb_rev_steps", rs0);
    kv("unb_rev_max_k", rm0);
    kv("unb_rev_n_trunc", n_trunc);
    kv("unb_rev_identical", (rh0 == rh1 && rs0 == rs1 && rm0 == rm1 && rv0 == rv1) ? 1 : 0);

    kv("adv4_semi_w0", semi_decider_first_nonzero(0, 0, 0, 12));
    kv("adv4_semi_neg17", semi_decider_first_nonzero(2, 0, 0, 12));
    kv("adv4_semi_a3", semi_decider_first_nonzero(1, 3, 0, 12));
    kv("adv4_semi_c1_n1", semi_decider_first_nonzero(3, 1, 0, 12));
    kv("adv4_semi_c1_n512", semi_decider_first_nonzero(3, 512, 0, 12));

    out("R8_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
