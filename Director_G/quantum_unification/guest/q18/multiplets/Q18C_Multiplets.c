/* Director Codex / Multiplets, Q18.C. Integer Clifford and weight checks.
 * A ket is i^phase times a computational basis vector. */
typedef struct { int bits, phase; } Ket;
static int errors, negative[14], imaginary[14];

static long transfer(long n, long a, const char *s, long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}

static void output(const char *s, long len) {
    while (len > 0) {
        long k = transfer(1, 1, s, len);
        if (k <= 0 || k > len) { ++errors; return; }
        len -= k; s += k;
    }
}

static char row[180];
static int pos;
static void field(int v) {
    char digits[12];
    int n = 0;
    row[pos++] = ' ';
    if (v < 0) { row[pos++] = '-'; v = -v; }
    do { digits[n++] = (char)('0'+v%10); v /= 10; } while (v);
    while (n) row[pos++] = digits[--n];
}
static void endrow(void) {
    row[pos++] = '\n';
    output("Q18C", 4); output(row, pos); pos = 0;
}
static int count(int n) {
    int total = 0;
    while (n) { ++total; n &= n-1; }
    return total;
}
static int parity(int n) { return count(n) & 1; }

static Ket gamma(int a, Ket v) {
    int bit = 1 << (a/2);
    int phase = 2*parity(v.bits & (bit-1));
    if (a & 1) phase += (v.bits & bit) ? 3 : 1;
    v.phase = (v.phase + phase + negative[a]) % 4;
    v.bits ^= bit;
    return v;
}

static Ket reality(Ket v) {
    v.phase = (4-v.phase) % 4;
    for (int a = 13; a >= 0; --a) if (imaginary[a]) v = gamma(a, v);
    return v;
}

static void equal(Ket u, Ket v, int sign) {
    if (u.bits != v.bits || (u.phase+2*sign)%4 != v.phase) ++errors;
}

static void signature(int branch, int reverse) {
    int q = 0, m = 0, plus = 0, minus = 0, ne = 0, no = 0;
    int pairs = 0, commute = 0, center = 0;
    for (int a = 0; a < 14; ++a) {
        negative[a] = reverse ^ (a == 0 || (a >= 4 && branch));
        imaginary[a] = negative[a] ^ (a & 1);
        q += negative[a]; m += imaginary[a];
    }
    for (int b = 0; b < 128; ++b) {
        Ket v = {b, 0};
        for (int a = 0; a < 14; ++a) {
            equal(reality(gamma(a, v)), gamma(a, reality(v)), 0);
            ++commute;
            for (int c = a; c < 14; ++c) {
                Ket x = gamma(a, gamma(c, v));
                if (a == c) equal(x, v, negative[a]);
                else equal(x, gamma(c, gamma(a, v)), 1);
                ++pairs;
            }
        }
        Ket w = reality(v), sq = reality(w);
        if (sq.bits != b || (sq.phase & 1)) ++errors;
        if (sq.phase == 0) ++plus; else ++minus;
        if (parity(w.bits) != parity(b)) ++errors;
        if (parity(w.bits >> 2) == parity(b >> 2)) ++errors;
        if (!parity(b)) {
            if (parity(b >> 2)) ++no; else ++ne;
        }
        /* Spin lifts of 2 pi rotations in two equal-sign planes. */
        Ket t = gamma(1, gamma(2, gamma(1, gamma(2, v))));
        Ket s = gamma(4, gamma(5, gamma(4, gamma(5, t))));
        equal(t, v, 1); equal(s, v, 0); ++center;
    }
    if (plus != 128*branch || minus != 128*(1-branch)) ++errors;
    field(1); field(branch); field(reverse); field(14-q); field(q); field(m);
    field(plus); field(minus); field(pairs); field(commute); field(ne);
    field(no); field(center); endrow();
}

static int weight(int mask, int j) { return 2*((mask>>j)&1)-1; }

static void family(void) {
    int sy = 0, sy3 = 0, c3 = 0, c2y = 0, w2y = 0, doublets = 0;
    int spin[2] = {0,0};
    for (int b = 0; b < 32; ++b) if (!parity(b)) {
        int nc = count(b&7), nw = count(b>>3);
        int color = nc == 1 ? 1 : (nc == 2 ? -1 : 0);
        int t = ((b>>3)&1)-((b>>4)&1);
        int y = -2*nc + 3*nw;
        int charge = y+3*t;
        if (charge%2 || (2*color + 3*nw + y)%6) ++errors;
        sy += y; sy3 += y*y*y;
        if (color && (b&1) == (nc == 1)) {
            /* One distinguished triplet weight per weak component. */
            c3 += color; c2y += y;
        }
        if (t == 1) { w2y += y; ++doublets; }
        ++spin[b&1];
        field(2); field(b); field(color); field(t); field(y); field(charge/2);
        field(weight(b,0)); endrow();
    }
    field(3); field(sy); field(sy3); field(c3); field(c2y); field(w2y);
    field(doublets); field(spin[0]); field(spin[1]); endrow();
    if (sy || sy3 || c3 || c2y || w2y || doublets != 4) ++errors;
    for (int i = 0; i < 5; ++i) {
        int linear = 0;
        for (int b = 0; b < 32; ++b) if (!parity(b)) linear += weight(b,i);
        field(4); field(i); field(linear); endrow();
        if (linear) ++errors;
        for (int j = i; j < 5; ++j) for (int k = j; k < 5; ++k) {
            int cubic = 0;
            for (int b = 0; b < 32; ++b) if (!parity(b))
                cubic += weight(b,i)*weight(b,j)*weight(b,k);
            field(5); field(i); field(j); field(k); field(cubic); endrow();
            if (cubic) ++errors;
        }
    }
    /* Normal-plane charges of vector and its exterior square. */
    int v[10] = {-1,1,0,0,0,0,0,0,0,0};
    int nv[3] = {0,0,0}, adj[3] = {0,0,0};
    for (int i = 0; i < 10; ++i) {
        ++nv[v[i]+1];
        for (int j = i+1; j < 10; ++j) ++adj[v[i]+v[j]+1];
    }
    field(6);
    for (int i = 0; i < 3; ++i) field(nv[i]);
    for (int i = 0; i < 3; ++i) field(adj[i]);
    endrow();
}

void check_all(void) {
    for (int b = 0; b < 2; ++b)
        for (int r = 0; r < 2; ++r) signature(b,r);
    family();
    output(errors ? "Q18C fail 1\n" : "Q18C fail 0\n", 12);
    transfer(60, errors != 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
