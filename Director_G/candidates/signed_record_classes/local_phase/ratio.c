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
/* Each wide nonnegative integer is sent in base one billion. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}
typedef long long wide;
static void chunks(wide a){
    field((int)(a/1000000000));
    field((int)(a%1000000000));
}
/* Evaluate both weights of the rational mixture through the
   reduced polynomial and compare with 810347/2000000. */
static int run(void){
    const wide n=1000;
    for(wide x=300;x<=350;x++){
        wide top=((((-8*x-8*n)*x+2*n*n)*x+4*n*n*n)*x+n*n*n*n);
        wide bottom=4*(n+x)*n*n*n;
        if(top<0||bottom<=0)return 2;
        out("RATIO");field((int)x);
        chunks(top);chunks(bottom);
        field(top*2000000>bottom*810347);
        out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
