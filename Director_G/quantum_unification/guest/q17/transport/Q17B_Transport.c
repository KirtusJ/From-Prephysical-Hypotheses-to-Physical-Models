/* Fold each of six boundary rays forward. Positions are measured in
 * 2^-25 length units. A signed speed index k means wall speed k/3.
 * Each inward index step multiplies the backward Doppler factor by 2. */
typedef long long I;
#define Q (1LL << 25)
static int bad;
static char row[256];
static int used;

static long transfer(long n, long a, const char *s, long len) {
    long r;
    __asm__ volatile("syscall" : "=a"(r) : "a"(n), "D"(a), "S"(s), "d"(len)
                     : "rcx", "r11", "memory");
    return r;
}

static void write_all(const char *p, long n) {
    while (n > 0) {
        long k = transfer(1, 1, p, n);
        if (k <= 0) { bad = 1; return; }
        n -= k;
        p += k;
    }
}

static void put(I v) {
    char digits[24];
    int n = 0;
    if (used > 230) { bad = 1; return; }
    row[used++] = ' ';
    if (v < 0) { row[used++] = '-'; v = -v; }
    do { digits[n++] = (char)('0' + v % 10); v /= 10; } while (v);
    while (n) row[used++] = digits[--n];
}

static void flush(void) {
    row[used++] = '\n';
    write_all("Q17B", 4);
    write_all(row, used);
    used = 0;
}

typedef struct { I x; int d; } Ray;
typedef struct { I y; int jump; } Site;

/* At the end of a constant-speed slab, the free overshoot beyond
 * a wall and the reflected undershoot have ratio (1-w)/(1+w),
 * w the inward speed. Repeat for any remaining crossings. */
static Ray advance(Ray r, int h, I A, I B, int a, int b) {
    I x = r.x + Q * h * r.d;
    for (int n = 0; x < A || x > B; n++) {
        if (n > 25 || x < -1024*Q || x > 1024*Q || ((x < A) != (r.d < 0))) {
            bad = 1;
            return r;
        }
        I wall = x < A ? A : B;
        int k = x < A ? a : -b;
        I excess = x - wall;
        if (k == 1 && excess % 2 != 0) { bad = 1; return r; }
        x = wall - (k == 1 ? excess / 2 : k == -1 ? excess * 2 : excess);
        r.d = -r.d;
    }
    if (x == A) r.d = 1;
    if (x == B) r.d = -1;
    return (Ray){x, r.d};
}

static void trial(int h, int j, int a, int b, int c, int d) {
    int dt[] = {h,j};
    int u[] = {0,a,c,0}, v[] = {0,b,d,0};
    I A[3], B[3];
    A[0] = 36*Q;
    B[0] = 48*Q;
    for (int i = 1; i <= 2; ++i) {
        A[i] = A[i-1] + (dt[i-1] / 3)*u[i]*Q;
        B[i] = B[i-1] + (dt[i-1] / 3)*v[i]*Q;
        if (B[i] - A[i] < 3*Q) return;
    }
    Site sites[6];
    int count = 0;
    for (int i = 0; i <= 2; ++i) for (int wall = 0; wall <= 1; ++wall) {
        Ray r = wall ? (Ray){B[i], -1} : (Ray){A[i], 1};
        int jump = wall ? v[i] - v[i+1] : u[i+1] - u[i];
        for (int k = i+1; k <= 2; ++k)
            r = advance(r, dt[k-1], A[k], B[k], u[k], v[k]);
        I y = r.x - A[2];
        if (r.d > 0 && y != 0) y = 2*(B[2]-A[2]) - y;
        int m = 0;
        while (m < count && sites[m].y < y) ++m;
        if (m < count && sites[m].y == y) sites[m].jump += jump;
        else {
            for (int k = count; k > m; --k) sites[k] = sites[k-1];
            sites[m] = (Site){y,jump};
            ++count;
        }
    }
    put(h); put(j); put(a); put(b); put(c); put(d);
    int sum = 0;
    for (int k = 0; k < count; ++k) {
        put(sites[k].y);
        put(sites[k].jump);
        sum += sites[k].jump;
    }
    if (sum || sites[0].y) bad = 1;
    flush();
}

void check_all(void) {
    static const int times[][2] = {
        {3,3}, {3,6}, {3,9}, {9,6}, {9,9}, {6,12}, {12,15}, {27,27}
    };
    for (int i = 0; i < 8; ++i)
    for (int a = -1; a <= 1; ++a) for (int b = -1; b <= 1; ++b)
    for (int c = -1; c <= 1; ++c) for (int d = -1; d <= 1; ++d)
        trial(times[i][0], times[i][1], a,b,c,d);
    write_all(bad ? "Q17B fail 1\n" : "Q17B fail 0\n", 12);
    transfer(60, bad, 0, 0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
