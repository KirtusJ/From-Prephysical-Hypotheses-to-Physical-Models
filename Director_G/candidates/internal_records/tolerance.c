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

/* Residue counts of Fourier products. For powers of two N, z^(N/2)=-1.
   Fixed site 0 and initial index 0. Second initial index y varies.
   A shift of both initial indices is a time translation by m. */
static int coef[1024];
static int run(void){
    for(int q=2;q<=16;q*=2)for(int m=1;m<=128;m*=2){
        int N=q*m,half=N/2,partial=0,power=0;
        for(int y=0;y<q;y++){
            for(int a=0;a<half;a++)coef[a]=0;
            for(int k=0;k<N;k++){
                for(int j=0;j<q;j++)for(int l=0;l<q;l++){
                    int e=((l-j)*k-l*m*y+N*32)%N;
                    if(e<half)coef[e]++;else coef[e-half]--;
                }
                if(k+1==m)for(int a=0;a<half;a++){
                    int c=coef[a];
                    partial+=(c>0?c:-c);
                    power+=c*c;
                }
            }
            for(int a=0;a<half;a++){
                int want=(!y && !a ? q*N:0);
                if(coef[a]!=want)return 1;
            }
        }
        /* Compare h^2 to 1/100 using pi < 22/7. */
        int b=220*(q-1)<=7*N;
        for(int r=1;r<q;r++){
            out("TOL");field(q);field(r);field(m);field(N);
            field(r*q*N);field(partial);field(power);field(b);out("\n");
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
