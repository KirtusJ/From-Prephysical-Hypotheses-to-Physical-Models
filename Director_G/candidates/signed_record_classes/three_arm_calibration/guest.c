/* Verify 12 two-arm certificates in integer arithmetic.
   Host: cc -O2 -DHOST guest.c -o pairs ; ./pairs
   PCP-OS: freestanding x86-64, together with pairs.inc and guest.ld. */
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
typedef long long I;
typedef __int128 Wide;
typedef struct { I a,b,c,upper,m,k,j,ppm; } Row;
static const Row rows[] = {
#include "pairs.inc"
};
static int valid(const Row *s) {
    const I n=100000000, lim=10000000;
    I m=s->m,k=s->k,j=s->j;
    if(m<0||m>n||k < -n||k>n||j < -n||j>n) return 0;
    if(s->a<0||s->a>lim||s->b<0||s->b>lim||s->c<0||s->c>lim) return 0;
    if(s->upper<=0||s->upper>lim*lim||s->ppm<=0||s->ppm>1100000) return 0;
    if(3*k*k+j*j>3*(n-m)*(n-m)||(2*m-k)*(2*m-k)+3*j*j>3*n*n) return 0;
    if(m+k+j<0||m+k-j<0||m-2*k<0) return 0;
    I L=(m+k+j)*s->a+(m+k-j)*s->b+(m-2*k)*s->c;
    // L <= 3*n*lim. Wide intermediates are below 10^37.
    Wide left=(Wide)2000000*s->upper*n*n;
    Wide sq=(Wide)L*L;
    return left<=sq*s->ppm && left>sq*(s->ppm-1);
}
static int run(void) {
    unsigned count=sizeof(rows)/sizeof(rows[0]),rejected=0;
    if(count!=12) return 1;
    for(unsigned i=0;i<count;i++) {
        const Row *s=rows+i;
        if(!valid(s)) return 2;
        Row t=*s;
        t.ppm--; rejected+=!valid(&t);
        t=*s; t.k=100000000; rejected+=!valid(&t);
        out("PAIR ");number(i);out(" ");number(s->ppm);out("\n");
    }
    out("REJECT ");number(rejected);out("\n");
    return rejected!=24;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
