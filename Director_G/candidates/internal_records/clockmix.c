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
/* Signed integer fields for the serial replay. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}

/* Sum squares of integer clock density matrices. One cyclic launch,
   time labels permuted in both coordinates. Off-diagonal weight m/4. */
static int base[16][16],g[16][16];
static int run(void){
    for(int n=2;n<=16;++n)for(int a=1;a<=6;++a)for(int m=0;m<=4;++m){
        int H=a*a+n-1;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            base[i][j]=(i==j?4:m)*(i?1:a)*(j?1:a);
            g[i][j]=0;
        }
        for(int t=0;t<n;t++){
            for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++)
                g[(i+t)%n][(j+t)%n]+=base[i][k]*base[k][j];
        }
        int d=g[0][0],f=g[0][1];
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)
            if(g[i][j]!=(i==j?d:f))return 1;
        int plus=d+(n-1)*f,minus=d-f;
        if(minus<0 || plus<minus)return 2;
        if(!m && (plus!=16*(a*a*a*a+n-1) || f))return 3;
        if(m==4 && (plus!=16*H*(a+n-1)*(a+n-1) ||
                     minus!=16*H*(a-1)*(a-1)))return 4;
        out("MIX");field(n);field(a);field(m);
        field(a*a);field(H);field(plus);field(minus);field(4*H*n);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
