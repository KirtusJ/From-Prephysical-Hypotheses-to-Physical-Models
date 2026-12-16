#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif


/* U88. Threshold directions by Claude Fable 5.2.
   Director Codex added the PCP-OS ABI and row-label adapter.
   The test concerns a single projected observation. */
typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static const char *heading;
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("U88 ");out(heading);out(line);used=0;
}




static const I D[] = {
1,360,3, 1,1,6,2, 3,1,4,2, 3,2,1,2,
0,600,3, 1,2,3,2, 1,3,6,2, 6,1,2,2,
1,120,2, 1,2,3,2, 3,1,-2,2,
0,1200,3, 1,3,0,1, 1,3,0,1, 6,2,5,2,
0,240,3, 1,3,0,1, 3,1,-2,2, 3,1,4,2,
1,600,3, 1,3,0,1, 3,2,-5,2, 8,1,0,1,
0,480,3, 1,3,6,2, 3,1,-2,2, 8,1,0,1,
1,840,3, 1,3,6,2, 3,2,1,2, 6,1,-4,2,
0,1920,3, 3,1,-8,2, 8,1,6,2, 8,3,0,1,
0,2160,3, 3,3,4,2, 6,1,-4,2, 6,2,5,2,
0,2160,3, 3,3,4,2, 6,1,8,2, 6,2,-1,2,
0,3600,3, 6,1,-10,2, 6,2,-1,2, 6,3,-4,2,
0,3600,3, 6,1,2,2, 6,2,-7,2, 6,3,-4,2 };
#define NCAND 13

static I gcd_(I a, I b) {
    if (a < 0) a = -a;
    if (b < 0) b = -b;
    while (b) { I r = a % b; a = b; b = r; }
    return a;
}
/* twice the Dynkin index; -1 = unsupported */
static I t3x2(I d) { return d == 1 ? 0 : d == 3 ? 1 : d == 6 ? 5 : d == 8 ? 6 : -1; }
static I t2x2(I d) { return d == 1 ? 0 : d == 2 ? 1 : d == 3 ? 4 : -1; }

static int experiment(void) {
    const I W1 = 115, W2 = -333, W3 = 218;
    const I S1 = 123, S2 = -95, S3 = -210;   /* 30 * b_SM */
    int bad = 0;
    I p = 0, c, u;
    I nsol = 0, nsu5 = 0, nsolspan = 0, nsu5span = 0;

    /* W annihilates the common shift and the SM one-loop row */
    heading="ctl"; put(W1 + W2 + W3); put(W1 * S1 + W2 * S2 + W3 * S3); flush();
    if (W1 + W2 + W3 != 0 || W1 * S1 + W2 * S2 + W3 * S3 != 0) bad = 1;

    for (c = 0; c < NCAND; c++) {
        I type = D[p], idx = D[p + 1], n = D[p + 2];
        I s1 = 0, s2 = 0, s3 = 0, st = 0, P = 0, g = 0, nz = 0;
        p += 3;
        for (u = 0; u < n; u++) {
            I d3 = D[p], d2 = D[p + 1], y = D[p + 2], nw = D[p + 3];
            I a3 = t3x2(d3), a2 = t2x2(d2), b1, b2, b3, t, det;
            p += 4;
            if (a3 < 0 || a2 < 0) { bad = 1; a3 = 0; a2 = 0; }
            b1 = 2 * y * y * d3 * d2 * nw;   /* 180 * Delta b_1 */
            b2 = 60 * a2 * d3 * nw;          /* 180 * Delta b_2 */
            b3 = 60 * a3 * d2 * nw;          /* 180 * Delta b_3 */
            t = W1 * b1 + W2 * b2 + W3 * b3;
            /* independent rank check: det[(1,1,1),(S),(b)] must equal -t */
            det = (S2 * b3 - S3 * b2) - (S1 * b3 - S3 * b1) + (S1 * b2 - S2 * b1);
            if (det != -t) bad = 1;
            s1 += b1; s2 += b2; s3 += b3; st += t;
            if (t > 0) P += t;
            if (t != 0) nz++;
            g = gcd_(g, t);
            heading="unit"; put(c); put(idx); put(d3); put(d2); put(y); put(nw);
            put(b1); put(b2); put(b3); put(t); put(det); flush();
        }
        /* unit sum must be the common shift (idx,idx,idx); then sum t = 0 */
        if (s1 != idx || s2 != idx || s3 != idx || st != 0) bad = 1;
        /* cand: type idx n  sums  sum_t  P  gcd  nonzero-units  rank(0/1) */
        heading="cand"; put(type); put(idx); put(n); put(s1); put(s2); put(s3);
        put(st); put(P); put(g); put(nz); put(nz ? 1 : 0); flush();
        if (type) { nsu5++; if (nz) nsu5span++; }
        else { nsol++; if (nz) nsolspan++; }
    }
    /* count: sol total, sol with threshold direction, su5 total, su5 with direction */
    heading="count"; put(nsol); put(nsolspan); put(nsu5); put(nsu5span); flush();
    if (nsol != 9 || nsu5 != 4) bad = 1;
    if (bad) { out("U88 fail 1\n"); return 1; }
    out("U88 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
