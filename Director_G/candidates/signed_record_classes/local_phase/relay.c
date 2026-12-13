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
static void field(int n) {out(" ");number(n);}
/* Full heat-bath dynamics of the first eight-site relay, exact downward rounding.
   Starting law is uniform. Edges (0,1),...,(7,0), terminals 0 and 4. */
typedef unsigned long long word;
#define UNIT (1ULL<<44)
static word a[256], b[256];
static int run(void) {
    for(unsigned s=0;s<256;s++) a[s]=UNIT/256;
    for(unsigned n=0;n<=8192;n++) {
        if(!(n&(n-1))) {
            word same=0,total=0;
            for(unsigned s=0;s<256;s++) {
                total+=a[s];
                if(!((s^(s>>4))&1)) same+=a[s];
            }
            if(total>UNIT || UNIT-total>256ULL*n) return 2;
            word lo=same*1000000ULL, hi=(same+UNIT-total)*1000000ULL;
            out("RELAY");field(n);field((unsigned)(lo>>44));
            field((unsigned)((hi+UNIT-1)>>44));field((unsigned)(UNIT-total));out("\n");
        }
        if(n==8192) break;
        for(unsigned s=0;s<256;s++) b[s]=0;
        for(unsigned s=0;s<256;s++) for(unsigned i=0;i<8;i++) {
            unsigned r=(s>>((i+1)&7))&1,l=(s>>((i+7)&7))&1;
            unsigned j=s&~(1U<<i);
            unsigned w=1+180*(r+l);
            b[j]+=a[s]*(362-w);
            b[j|(1U<<i)]+=a[s]*w;
        }
        /* Sum of b is at most 8*362*UNIT. Each state loses <1 unit. */
        for(unsigned s=0;s<256;s++) a[s]=b[s]/(8*362);
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
