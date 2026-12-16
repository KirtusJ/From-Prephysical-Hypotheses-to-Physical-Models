/* Director Codex / Vertex. U9. Exact integer checks of local vacuum data.
 * Syscall-only PCP-OS payload. No floating point or external input. */
static int errors;

static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,long n) {
    while (n>0) {
        long k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++errors; return; }
        s+=k; n-=k;
    }
}
static char row[220];
static int pos;
static void field(long v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }

/* Classical binary cubic discriminant. Unnormalised coefficients. */
static long disc(long a,long b,long c,long d) {
    return b*b*c*c-4*a*c*c*c-4*b*b*b*d-27*a*a*d*d+18*a*b*c*d;
}
static void invariant(void) {
    long tests=0,nonzero=0,total=0;
    for (long a=-2;a<=2;a++) for (long b=-2;b<=2;b++)
    for (long c=-2;c<=2;c++) for (long d=-2;d<=2;d++) {
        long f=disc(a,b,c,d);
        total+=f*f;
        nonzero+=(f!=0);
        for (long s=-2;s<=2;s++) {
            long g=disc(a,b+3*s*a,c+2*s*b+3*s*s*a,d+s*c+s*s*b+s*s*s*a);
            long h=disc(a+s*b+s*s*c+s*s*s*d,b+2*s*c+3*s*s*d,c+3*s*d,d);
            errors+=(f!=g)+(f!=h);
            tests+=2;
        }
    }
    output("U9 cubic",8);field(tests);field(nonzero);field(total);finish();
}
static void inverse(void) {
    /* q=(1+t)^4-1. Retain terms up through the cubic of 128 P/v. */
    const int q[]={0,4,6,4}; int p[4]={0};
    for(int i=0;i<=3;i++) {
        p[i]+=32*q[i];
        for(int j=0;j+i<=3;j++){
            p[i+j]-=12*q[i]*q[j];
            for(int k=0;k+j+i<=3;k++) p[i+j+k]+=7*q[i]*q[j]*q[k];
        }
    }
    output("U9 root",7);
    for(int i=0;i<=3;i++){ errors+=(p[i]!=(i==1?128:0)); field(p[i]); }
    finish();
}
/* Truncate products in independent y, ybar. For x=sqrt(3)y, d denotes
 * D_x w/(sqrt(3) omega). Store coefficients [1, y, ybar, y^2, y ybar, ybar^2]. */
static void hidden(int t) {
    const int w[]={1,3,0,3,0,0}, d[]={1,2,1,t,3,0};
    const int y[]={0,1,0,2,1,0}, b[]={0,0,1,0,1,2};
    int out[6]={0};
    for(int i=0;i<6;i++) for(int j=0;j<6;j++) for(int n=0;n<6;n++)
        if(y[i]+b[j]==y[n] && b[i]+y[j]==b[n])
            out[n]+=d[i]*d[j]-w[i]*w[j];
    output("U9 hidden",9);field(t);
    for(int i=0;i<6;i++){
        errors+=(out[i]!=(i==4?2:(i==3||i==5?t-1:0)));
        field(out[i]);
    }
    finish();
}
/* One visible chiral mode. a=M/omega, b=4 times holomorphic k_ss.
 * Report mass squares in units omega^2/16 on real and imaginary axes. */
static void visible(long a,long b) {
    long r=4*a+b+4, i=4*a+b-4;
    long plus=r*r-48*a, minus=i*i+48*a;
    errors+=(plus<0 || minus<0);
    output("U9 visible",10);field(a);field(b);field(plus);field(minus);finish();
}
void check_all(void) {
    invariant();inverse();hidden(1);hidden(-1);
    visible(-1000000,-4);visible(5000000,-4);visible(-5000000,-4);
    visible(0,-4);visible(0,0);visible(0,3);visible(5000000,3);
    visible(5000000,0);visible(-5000000,0);
    output(errors?"U9 fail 1\n":"U9 fail 0\n",10);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
