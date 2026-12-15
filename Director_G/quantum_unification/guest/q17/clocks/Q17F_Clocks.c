/* Q17.F, Director Codex / Clocks. PCP-OS arithmetic replay.
 * Signed Q52 sine, direct odd-gap sum. Print every positive grid row
 * (i, mixture, A, B), biases rounded to units of 10^-8. */
typedef long long I;
typedef __int128 Wide;
#define Q (1LL << 52)
#define PI 14148475504056881LL
#define FOUR_OVER_PI 5734161139222659LL

static const int energy[] = {0,623,638,654,705,918,994,1157,1172,1185,1200,1308};
static const I amplitudes[2][12] = {
    {34375,20010,7952,19446,16788,15171,17814,23563,13239,37817,69208,14033},
    {24316,24611,22689,25496,24051,26046,30202,29377,32999,35520,36255,30679}
};
static int fail;

static long transfer(long n, long a, const char *buf, long count) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(buf),"d"(count):"rcx","r11","memory");
    return r;
}

static void write_all(const char *s, long n) {
    while (n) {
        long k = transfer(1, 1, s, n);
        if (k <= 0 || k > n) { fail = 1; return; }
        s += k;
        n -= k;
    }
}

static void row(int i, const I *bias) {
    char buf[96];
    int n = 0;
    for (int j = 0; j < 4; ++j) {
        I v = (j == 0 ? i : bias[j-1]);
        if (j) {
            if (v <= 0 || v > Q) { fail = 1; return; }
            v = (I)(((Wide)v * 100000000 + Q/2) >> 52);
        }
        char a[20];
        int m = 0;
        do { a[m++] = (char)('0' + v%10); v /= 10; } while (v);
        buf[n++] = ' ';
        while (m) buf[n++] = a[--m];
    }
    buf[n++] = '\n';
    write_all("Q17F", 4);
    write_all(buf, n);
}

static I mul(I x, I y) {
    Wide v = (Wide)x * y;
    return (I)(v < 0 ? -((-v + Q/2) >> 52) : ((v + Q/2) >> 52));
}

/* Nearest integer to Q*x/d for 0 <= x < d < 2^35. */
static I ratio(I x, I d) {
    if (x < 0 || x >= d || d >= (1LL << 35)) { fail = 1; return 0; }
    I v = 0;
    for (int i = 0; i < 52; ++i) {
        v *= 2;
        x *= 2;
        if (x >= d) { x -= d; ++v; }
    }
    return v + (2*x >= d);
}

/* Unit of k is pi/65536. Reduce to [0, pi/2], then degree 25. */
static I sine(int k) {
    int r = (k % 131072 + 131072) % 131072;
    int sign = (r < 65536 ? 1 : -1);
    r %= 65536;
    if (r > 32768) r = 65536-r;
    I z = (I)(((Wide)PI*r + 32768) >> 16);
    I v = Q, z2 = mul(z, z);
    for (int i = 12; i >= 1; --i) {
        I d = 2*i*(2*i+1);
        v = Q - (mul(v, z2) + d/2)/d;
    }
    return sign * mul(z, v);
}

void check_all(void) {
    I norm[2] = {0, 0};
    for (int s = 0; s < 2; ++s)
        for (int j = 0; j < 12; ++j)
            norm[s] += amplitudes[s][j] * amplitudes[s][j];

    I weight[2][36];
    int gap[36], step[36], m = 0;
    for (int j = 0; j < 12; ++j) for (int k = j+1; k < 12; k += 2) {
        gap[m] = k-j;
        step[m] = energy[k] - energy[j];
        for (int s = 0; s < 2; ++s) {
            I xy = ratio(amplitudes[s][j]*amplitudes[s][k], norm[s]);
            weight[s][m] = (mul(FOUR_OVER_PI, xy) + (k-j)/2)/(k-j);
        }
        ++m;
    }

    for (int i = 16; i <= 4096; ++i) {
        I bias[3] = {0, 0, 0};
        for (int j = 0; j < m; ++j) {
            int t = step[j]*i, tilt = gap[j]*4096;
            I mix = sine(t+tilt) + sine(t-tilt);
            bias[0] += mul(FOUR_OVER_PI, mix)/(24*gap[j]);
            I y = sine(t);
            for (int s = 0; s < 2; ++s) bias[s+1] += mul(weight[s][j], y);
        }
        row(i, bias);
    }
    write_all(fail ? "Q17F fail 1\n" : "Q17F fail 0\n", 12);
    transfer(60, fail, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
