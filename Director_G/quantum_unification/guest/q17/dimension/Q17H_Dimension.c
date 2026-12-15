/* Q17.H, Director Codex / Dimension. Exact rational phase tests.
 * Rows: n x y denominator scale pi*ordinary pi*projected defer.
 * The last three entries are integer numerators with common scale.
 * z=(x-iy)/denominator. Use P on each separate sum sector. */
typedef long long I;
typedef struct { I r, i; } Z;
static int errors;

static long transfer(long n, long a, const char *s, long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void write_all(const char *s, long n) {
    while (n > 0) {
        long k = transfer(1, 1, s, n);
        if (k <= 0 || k > n) { ++errors; return; }
        s += k; n -= k;
    }
}
static char row[200];
static int pos;
static void field(I v) {
    char digits[24]; int n = 0;
    row[pos++] = ' ';
    if (v < 0) { row[pos++] = '-'; v = -v; }
    do { digits[n++] = (char)('0'+v%10); v /= 10; } while (v);
    while (n) row[pos++] = digits[--n];
}

static Z product(Z a, Z b) {
    return (Z){a.r*b.r - a.i*b.i, a.r*b.i + a.i*b.r};
}
static I imag(Z a, Z b) { return a.r*b.i - a.i*b.r; }

static void test(int n, I x, I y, I d) {
    if (x*x+y*y != d*d || n<2 || n>6 || d>13 || d<1) { ++errors; return; }
    /* 60 is a multiple of every sector length and every index gap. */
    I den = 1;
    for (int j=1; j<n; ++j) den *= d;
    I scale = den*den*n*n*3600;
    Z v[6]; v[0] = (Z){den,0};
    for (int j=1; j<n; ++j) {
        Z u = product(v[j-1], (Z){x,-y});
        if (u.r%d || u.i%d) ++errors;
        v[j] = (Z){u.r/d, u.i/d};
    }
    I ordinary = 0, projected = 0, defer = 0;
    for (int sum=0; sum<=2*n-2; ++sum) {
        int left = sum<n ? 0 : sum-n+1;
        int right = sum<n ? sum : n-1;
        int len = 1+right-left;
        Z u = {0,0};
        for (int j=left; j<=right; ++j) { u.r += v[j].r; u.i += v[j].i; }
        defer += (u.r*u.r+u.i*u.i)*(3600/len);
        for (int j=left; j<right; ++j) for (int k=j+1; k<=right; k+=2) {
            /* Subtract sector mean on each side. Mean-square term is real. */
            I plain = imag(v[j],v[k]);
            I centered = len*plain - imag(v[j],u) - imag(u,v[k]);
            ordinary -= 4*plain*(3600/(k-j));
            projected -= 4*centered*(3600/(len*(k-j)));
        }
    }
    if (defer<0 || defer>scale || (n==2 && (projected || ordinary*d != y*scale)))
        ++errors;
    if (!y && (ordinary || projected)) ++errors;
    if (x==d && defer!=scale) ++errors;
    field(n); field(x); field(y); field(d); field(scale);
    field(ordinary); field(projected); field(defer);
    row[pos++] = '\n';
    write_all("Q17H",4); write_all(row,pos); pos=0;
}

void check_all(void) {
    for (int n=2; n<=6; ++n) {
        test(n,1,0,1); test(n,-1,0,1); test(n,0,1,1); test(n,0,-1,1);
        for (int d=5; d<=13; d+=8) {
            int a = d==5 ? 3 : 5, b = d==5 ? 4 : 12;
            for (int s=-1; s<=1; s+=2) for (int t=-1; t<=1; t+=2) {
                test(n,s*a,t*b,d); test(n,s*b,t*a,d);
            }
        }
    }
    write_all(errors ? "Q17H fail 1\n" : "Q17H fail 0\n",12);
    transfer(60, errors != 0, 0, 0);
    for (;;) {}
}

__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
