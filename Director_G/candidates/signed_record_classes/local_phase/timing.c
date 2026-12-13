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
/* A, B, T in descending bit order. Normalization is deferred. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}
static int z(int i,int b){return (i&b)?-1:1;}
/* exp(dt*(P+R/N)) on each column. Signed Q30, nearest integer,
   ties away from zero, 12 Taylor terms beyond the initial vector. */
typedef long long wide;
#define ONE (1LL<<30)
#define DT 210828714LL
static wide rounded(wide x,wide m){
    return x<0?-((-x+m/2)/m):(x+m/2)/m;
}
static void step(int v[8],int n){
    wide a[8],b[8];
    for(int i=0;i<8;i++)a[i]=v[i];
    for(int k=1;k<=12;k++){
        for(int i=0;i<8;i++){
            wide r=a[i^5]+rounded(a[i^3],n);
            b[i]=rounded(DT*z(i^5,1)*r,ONE*k);
        }
        for(int i=0;i<8;i++){
            a[i]=b[i];
            wide s=v[i]+a[i];
            if(s>ONE+ONE/8 || s< -ONE-ONE/8) __builtin_trap();
            v[i]=(int)s;
        }
    }
}
static int run(void){
    for(int n=1;n<=127;n++){
        int v[2][8]={{(int)ONE},{0,(int)ONE}};
        for(int k=1;k<=4+8*n;k++){
            for(int t=0;t<2;t++)step(v[t],n);
            if(k!=4 && k!=4+8*n)continue;
            out("TIME");field(n);field(k);
            for(int t=0;t<2;t++)for(int i=0;i<8;i++)field(v[t][i]);
            out("\n");
        }
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
