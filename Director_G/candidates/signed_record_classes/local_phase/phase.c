/* PCP-OS x86-64, or compile with -DHOST on an ordinary C compiler. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
static void number(unsigned n) { printf("%u",n); }
#else
static long syscall3(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=syscall3(1,1,s,n); if(k<=0) return; s+=k; n-=k;}
}
static void number(unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]='0'+n%10; n/=10; } while(n);
    out(s+i);
}
#endif
/* The signs below describe cos and sin at the eight equally spaced phases. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}
static int power(int a,int n){
    int v=1;
    for(int j=0;j<n;j++) v*=a;
    return v;
}
static int run(void){
    const int x[]={1,1,0,-1,-1,-1,0,1};
    const int y[]={0,1,1,1,0,-1,-1,-1};
    for(int m=0;m<=16;m++)for(int r=0;r<=m;r++){
        /* Product of r sine and m-r cosine readouts, scaled by 2^m.
           At odd phase indices each doubled coordinate is +/- sqrt(2). */
        int grid=0,radical=0;
        for(int j=0;j<8;j++){
            int s=power(x[j],m-r)*power(y[j],r);
            if(j%2 && m%2) radical+=s;
            else grid+=s*(1<<((j%2)?m/2:m));
        }
        if(radical || grid%8) return 1;
        /* Independently expand (z + z^-1)^(m-r) (z - z^-1)^r.
           Only the constant Fourier mode survives uniform integration. */
        int p[35],q[35];
        for(int i=0;i<35;i++) p[i]=(i==17);
        for(int j=0;j<m;j++){
            for(int i=1;i<34;i++) q[i]=p[i-1]+(j<r?-p[i+1]:p[i+1]);
            for(int i=1;i<34;i++) p[i]=q[i];
        }
        if((r%2) && p[17]) return 2;
        int cont=(r%4==2)?-p[17]:p[17];
        out("PHASE");field(m);field(r);field(grid/8);field(cont);
        field(grid/8-cont);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
