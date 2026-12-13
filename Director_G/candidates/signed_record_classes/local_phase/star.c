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
/* Positive exponent. The tangent of a single turn is n/m. */
static void turn(int *v, int k, int m, int n){
    const int from[4]={1,1,4,2},to[4]={4,2,1,1};
    int w[8];
    for(int i=0;i<8;i++){
        int j=i^from[k]^to[k];
        w[i]=m*v[i]+n*z(j,from[k])*v[j];
    }
    for(int i=0;i<8;i++)v[i]=w[i];
}
static int run(void){
    for(int mode=0;mode<2;mode++){
        for(int j=0;j<(mode?17:256);j++){
            out("STAR");field(mode);field(j);
            for(int t=0;t<2;t++){
                int v[8]={0};v[t]=1;
                if(mode){
                    turn(v,1,16,j);
                    turn(v,0,16,-j);
                }else{
                    for(int k=0;k<4;k++)turn(v,(j>>(2*k))&3,1,1);
                }
                field(v[t]);field(v[t^5]);field(v[t^3]);field(v[t^6]);
            }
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
