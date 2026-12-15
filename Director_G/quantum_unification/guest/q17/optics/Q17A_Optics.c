/* PCP-OS. Direct real-axis integration of a quadratic phase on [0,1].
 * Rows contain max(n,m), then the even and odd contributions to
 * sum n^3 F_nm^2 / m, in units of 2^-60. No jump formula is used. */
typedef long long Int;
#define ONE (1LL << 30)
#define PI 3373259426LL
#define PANELS 2048
#define LIMIT 64

static long request(long op, long arg, const char *ptr, long len) {
    long ret;
    __asm__ volatile("syscall" : "=a"(ret)
                     : "a"(op), "D"(arg), "S"(ptr), "d"(len)
                     : "rcx", "r11", "memory");
    return ret;
}
static int write_line(const char *s) {
    long size = 0;
    while (s[size]) ++size;
    while (size) {
        long done = request(1, 1, s, size);
        if (done <= 0 || done > size) return 0;
        s += done;
        size -= done;
    }
    return 1;
}
static char *number(char *end, Int v) {
    char digits[20];
    int count = 0;
    *end++ = ' ';
    do { digits[count++] = (char)('0' + v % 10); v /= 10; } while (v);
    while (count) *end++ = digits[--count];
    return end;
}

/* Reduce the phase exactly in half-turns before approximating cosine.
 * Taylor through degree 16, nested from the highest order. */
static Int cosine(Int phase) {
    const Int unit = 2LL * PANELS * PANELS;
    Int r = phase % (2 * unit);
    if (r > unit) r = 2 * unit - r;
    int negative = r > unit / 2;
    if (negative) r = unit - r;
    Int x = (PI * r + unit / 2) / unit;
    Int z = (x * x + ONE / 2) / ONE;
    Int p = ONE;
    for (Int k = 16; k >= 2; k -= 2) {
        Int d = k * (k - 1) * ONE;
        p = ONE - (p * z + d / 2) / d;
    }
    return negative ? -p : p;
}

/* Composite Boole quadrature of cos(pi (n y + m (y+y^2)/2)). */
static Int integral(int n, int m) {
    Int sum = 0;
    for (Int j = 0; j <= PANELS; ++j) {
        int w = (j == 0 || j == PANELS) ? 7 :
                (j & 1) ? 32 : (j & 2) ? 12 : 14;
        Int phase = j * ((2 * n + m) * PANELS + m * j);
        sum += w * cosine(phase);
    }
    const Int denom = 45LL * PANELS;
    return (2 * sum + (sum < 0 ? -1 : 1) * denom / 2) / denom;
}

static int run(void) {
    for (int k = 1; k <= LIMIT; ++k) {
        Int weight[2] = {0, 0};
        for (int j = 1; j < 2 * k; ++j) {
            int n = j <= k ? k : j - k;
            int m = j <= k ? j : k;
            int parity = (n + m) & 1;
            Int u = n * integral(n, m);
            if (u < -(1LL << 28) || u > (1LL << 28)) return 1;
            Int item = (u * u * n + m / 2) / m;
            if (weight[parity] > (1LL << 62) - item) return 1;
            weight[parity] += item;
        }
        char line[80];
        line[0] = 'Q'; line[1] = '1'; line[2] = '7'; line[3] = 'A';
        char *end = number(line + 4, k);
        end = number(end, weight[0]);
        end = number(end, weight[1]);
        *end++ = '\n';
        *end = 0;
        if (!write_line(line)) return 1;
    }
    return 0;
}
void check_all(void) {
    int err = run();
    if (!write_line(err ? "Q17A fail 1\n" : "Q17A fail 0\n")) err = 1;
    request(60, err, 0, 0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
