/* Freestanding x86_64 PCP-OS research guest for the R8 8-state
 * reader lock and unexpected-bit identifiability pass (reader/).
 *
 * Independently exhausts all 256 passively correct readers in T(abc, u) = (x, c, u),
 * verifies the shift control (locks in 3, fails in 2) and universal L* >= 3 lower bound,
 * verifies the closed-form law L*(mask) = 3 + max_cyclic_run_ones (or inf for mask=255),
 * verifies the general 8-state L*=3 uniqueness proof (all 56 single + 1372 double
 * off-cycle deviations fail L=3 + passive reachability forcing identity),
 * and checks the discriminating experiment and adverse mutations.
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
    out("READER_CHECK ");
    out(key);
    out(" ");
    out_long(val);
    out("\n");
}

static const int CYCLE[8] = {0, 1, 2, 5, 3, 7, 6, 4};
static const int NEXT_BIT[8] = {1, 0, 1, 1, 1, 0, 0, 0};
static int STATE_TO_PHASE[8];
static int EXP_BIT[8];

static void init_tables(void) {
    for (int i = 0; i < 8; ++i) {
        STATE_TO_PHASE[CYCLE[i]] = i;
        EXP_BIT[CYCLE[i]] = NEXT_BIT[i];
    }
}

static void build_subclass(int mask, int T[8][2]) {
    for (int phase = 0; phase < 8; ++phase) {
        int q = CYCLE[phase];
        int b = (q >> 1) & 1;
        int c = q & 1;
        int u_exp = NEXT_BIT[phase];
        int u_bar = 1 - u_exp;
        int x_unexp = b ^ ((mask >> phase) & 1);
        T[q][u_exp] = (b << 2) | (c << 1) | u_exp;
        T[q][u_bar] = (x_unexp << 2) | (c << 1) | u_bar;
    }
}

static int is_passively_correct(const int T[8][2]) {
    for (int phase = 0; phase < 8; ++phase) {
        if (T[CYCLE[phase]][NEXT_BIT[phase]] != CYCLE[(phase + 1) & 7]) return 0;
    }
    return 1;
}

static int is_in_strict_subclass(const int T[8][2]) {
    for (int q = 0; q < 8; ++q) {
        int c = q & 1;
        for (int u = 0; u < 2; ++u) {
            int nxt = T[q][u];
            if (((nxt >> 1) & 1) != c || (nxt & 1) != u) return 0;
        }
    }
    return 1;
}

static int locks_by(const int T[8][2], int L) {
    for (int sp = 0; sp < 8; ++sp) {
        for (int q0 = 0; q0 < 8; ++q0) {
            int p = sp;
            int q = q0;
            for (int step = 0; step < L; ++step) {
                q = T[q][NEXT_BIT[p]];
                p = (p + 1) & 7;
            }
            if (q != CYCLE[p]) return 0;
        }
    }
    return 1;
}

/* Returns exact worst lock time >= 0, or -1 for infinity. */
static int worst_lock_time(const int T[8][2]) {
    int worst = 0;
    for (int sp = 0; sp < 8; ++sp) {
        for (int q0 = 0; q0 < 8; ++q0) {
            unsigned long seen = 0UL;
            int p = sp;
            int q = q0;
            int steps = 0;
            while (q != CYCLE[p]) {
                int idx = (p << 3) | q;
                if (seen & (1UL << idx)) return -1;
                seen |= (1UL << idx);
                q = T[q][NEXT_BIT[p]];
                p = (p + 1) & 7;
                steps += 1;
                if (steps > 64) return -2;
            }
            if (steps > worst) worst = steps;
        }
    }
    return worst;
}

static int max_cyclic_run_ones(int mask) {
    int bits[8];
    int all1 = 1;
    for (int j = 0; j < 8; ++j) {
        int ph = STATE_TO_PHASE[CYCLE[j] ^ 4];
        bits[j] = (mask >> ph) & 1;
        if (!bits[j]) all1 = 0;
    }
    if (all1) return 8;
    int best = 0, cur = 0;
    for (int k = 0; k < 16; ++k) {
        if (bits[k & 7]) {
            cur += 1;
            if (cur > best) best = cur;
        } else {
            cur = 0;
        }
    }
    return best;
}

void run_research(void) {
    init_tables();

    /* 1. Verify 2-bit collisions (universal L* >= 3) and shift control */
    int w2_counts[4] = {0, 0, 0, 0};
    int w3_seen = 0;
    for (int i = 0; i < 8; ++i) {
        int w2 = (NEXT_BIT[i] << 1) | NEXT_BIT[(i + 1) & 7];
        w2_counts[w2] += 1;
        int w3 = (w2 << 1) | NEXT_BIT[(i + 2) & 7];
        w3_seen |= (1 << w3);
    }
    int w2_all_twice = (w2_counts[0] == 2 && w2_counts[1] == 2 && w2_counts[2] == 2 && w2_counts[3] == 2) ? 1 : 0;
    kv("w2_all_collide_twice", w2_all_twice);
    kv("w3_distinct_mask", w3_seen);

    int T_shift[8][2];
    build_subclass(0, T_shift);
    kv("shift_worst_lock", worst_lock_time(T_shift));
    kv("shift_locks_in_2", locks_by(T_shift, 2));
    kv("shift_locks_in_3", locks_by(T_shift, 3));

    /* 2. Exhaust all 256 strict-subclass readers */
    long hist[12];
    for (int i = 0; i < 12; ++i) hist[i] = 0;
    long hist_inf = 0;
    long passive_ok_cnt = 0;
    long subclass_ok_cnt = 0;
    long closed_form_ok = 0;
    long inf_mask_sum = 0;
    long lock3_mask_sum = 0;
    long postlock_ok_cnt = 0;

    int T[8][2];
    for (int mask = 0; mask < 256; ++mask) {
        build_subclass(mask, T);
        if (is_passively_correct(T)) passive_ok_cnt++;
        if (is_in_strict_subclass(T)) subclass_ok_cnt++;
        int L = worst_lock_time(T);
        int r = max_cyclic_run_ones(mask);
        int exp_L = (r == 8) ? -1 : (3 + r);
        if (L == exp_L) closed_form_ok++;
        if (L == -1) {
            hist_inf++;
            inf_mask_sum += mask;
        } else if (L >= 0 && L < 12) {
            hist[L]++;
            if (L == 3) lock3_mask_sum += mask;
        }
        /* Post-lock passive trace check over 64 ticks from all 8 phases */
        int pl_ok = 1;
        for (int sp = 0; sp < 8; ++sp) {
            int p = sp, q = CYCLE[sp];
            for (int step = 0; step < 64; ++step) {
                q = T[q][NEXT_BIT[p]];
                p = (p + 1) & 7;
                if (q != CYCLE[p]) pl_ok = 0;
            }
        }
        if (pl_ok) postlock_ok_cnt++;
    }

    kv("subclass_passive_ok_cnt", passive_ok_cnt);
    kv("subclass_form_ok_cnt", subclass_ok_cnt);
    kv("closed_form_3_plus_run_ok", closed_form_ok);
    kv("postlock_identical_256_cnt", postlock_ok_cnt);
    kv("hist_L3", hist[3]);
    kv("hist_L4", hist[4]);
    kv("hist_L5", hist[5]);
    kv("hist_L6", hist[6]);
    kv("hist_L7", hist[7]);
    kv("hist_L8", hist[8]);
    kv("hist_L9", hist[9]);
    kv("hist_L10", hist[10]);
    kv("hist_Linf", hist_inf);
    kv("finite_lock_count", 256 - hist_inf);
    kv("lock3_mask_sum", lock3_mask_sum);
    kv("inf_mask_sum", inf_mask_sum);

    int single_flip_all_L4 = 1;
    for (int ph = 0; ph < 8; ++ph) {
        build_subclass(1 << ph, T);
        if (worst_lock_time(T) != 4) single_flip_all_L4 = 0;
    }
    kv("single_flip_all_L4", single_flip_all_L4);

    /* 3. General 8-state L*=3 uniqueness verification */
    long single_dev_L3 = 0;
    long double_dev_L3 = 0;
    int T_gen[8][2];
    for (int p1 = 0; p1 < 8; ++p1) {
        int q1 = CYCLE[p1];
        int ub1 = 1 - NEXT_BIT[p1];
        int st1 = T_shift[q1][ub1];
        for (int a1 = 0; a1 < 8; ++a1) {
            if (a1 == st1) continue;
            for (int i = 0; i < 8; ++i) { T_gen[i][0] = T_shift[i][0]; T_gen[i][1] = T_shift[i][1]; }
            T_gen[q1][ub1] = a1;
            if (locks_by(T_gen, 3)) single_dev_L3++;
            for (int p2 = p1 + 1; p2 < 8; ++p2) {
                int q2 = CYCLE[p2];
                int ub2 = 1 - NEXT_BIT[p2];
                int st2 = T_shift[q2][ub2];
                for (int a2 = 0; a2 < 8; ++a2) {
                    if (a2 == st2) continue;
                    T_gen[q2][ub2] = a2;
                    if (locks_by(T_gen, 3)) double_dev_L3++;
                }
                T_gen[q2][ub2] = st2;
            }
        }
    }
    /* Verify passive-reachability forcing proof across all 8 states q */
    int target3[8];
    for (int i = 0; i < 8; ++i) {
        int w3 = (NEXT_BIT[i] << 2) | (NEXT_BIT[(i + 1) & 7] << 1) | NEXT_BIT[(i + 2) & 7];
        target3[w3] = CYCLE[(i + 3) & 7];
    }
    int gen_forcing_ok = 1;
    for (int q = 0; q < 8; ++q) {
        int b = (q >> 1) & 1, c = q & 1;
        int ph = STATE_TO_PHASE[q];
        int pm2 = (ph + 6) & 7;
        int u1 = NEXT_BIT[pm2], u2 = NEXT_BIT[(pm2 + 1) & 7];
        if (u1 != b || u2 != c) gen_forcing_ok = 0;
        if (T_shift[T_shift[CYCLE[pm2]][u1]][u2] != q) gen_forcing_ok = 0;
        int ub = 1 - EXP_BIT[q];
        if (target3[(b << 2) | (c << 1) | ub] != T_shift[q][ub]) gen_forcing_ok = 0;
    }
    kv("gen_single_dev_L3", single_dev_L3);
    kv("gen_double_dev_L3", double_dev_L3);
    kv("gen_lock3_forcing_ok", gen_forcing_ok);

    /* 4. Discriminating experiment (mask=0 vs mask=1) & adverse mutations */
    int T_flip0[8][2], T_allflip[8][2];
    build_subclass(1, T_flip0);
    build_subclass(255, T_allflip);

    kv("disc_cf_shift_000_u0", T_shift[0][0]);
    kv("disc_cf_flip0_000_u0", T_flip0[0][0]);
    int tr_s1 = T_shift[0][NEXT_BIT[7]];
    int tr_f1 = T_flip0[0][NEXT_BIT[7]];
    int tr_f2 = T_flip0[tr_f1][NEXT_BIT[0]];
    kv("disc_tr_shift_t1", tr_s1);
    kv("disc_tr_flip0_t1", tr_f1);
    kv("disc_tr_flip0_t2", tr_f2);

    /* Adverse mutation A: mask=255 permanent unlocked 8-cycle */
    int p = 0, q = CYCLE[0] ^ 4;
    int cyc_ok = 1;
    for (int step = 0; step < 8; ++step) {
        if (q != (CYCLE[p] ^ 4)) cyc_ok = 0;
        q = T_allflip[q][NEXT_BIT[p]];
        p = (p + 1) & 7;
    }
    if (p != 0 || q != (CYCLE[0] ^ 4)) cyc_ok = 0;
    kv("adv_mask255_worst_lock", worst_lock_time(T_allflip));
    kv("adv_mask255_unlocked_8cycle_ok", cyc_ok);

    /* Adverse mutation B: broken passive cycle on T_shift */
    int T_bad[8][2];
    for (int i = 0; i < 8; ++i) { T_bad[i][0] = T_shift[i][0]; T_bad[i][1] = T_shift[i][1]; }
    T_bad[0][1] = 5;
    kv("adv_broken_passive_ok", is_passively_correct(T_bad));

    out("READER_GUEST_ALL_DONE\n");
    syscall3(60, 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n"
        "_start:\n"
        " andq $-16, %rsp\n"
        " call run_research\n"
        " ud2\n");
