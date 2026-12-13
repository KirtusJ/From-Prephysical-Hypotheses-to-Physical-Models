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

enum { RAD=660, WIDTH=2*RAD+1 };
static int a[WIDTH],b[WIDTH];
static int pack(const int *r,int n){
    int v=0;
    for(int i=n;i>=-n;--i)v=2*v+r[RAD+i];
    return v;
}
static int run(void){
    for(int trial=8;trial<=22;++trial){
        int k=trial<=19?trial:trial==20?24:trial==21?32:64;
        int s=6*k-12;
        for(int off=-1;off<=1;++off)for(int p=-3;p<=3;p+=6)for(int q=0;q<2;++q){
            for(int j=0;j<WIDTH;++j)a[j]=b[j]=0;
            b[RAD+p]=1;
            b[RAD+4*k+off]=q;
            out("WAKE");field(k);field(off);field(p);field(q);
            int *prev=a,*now=b;
            for(int t=1;t<=s+11;++t){
                if(t==3||t==4)field(pack(now,2));
                if(t==s)field(pack(now,10));
                if(t==s+1)field(pack(now,9));
                if(t>=s+9)field(now[RAD]);
                for(int j=RAD-t-4;j<=RAD+4*k+t+2;++j)
                    prev[j]^=now[j]^(now[j-1]|now[j+1]);
                int *tmp=prev;prev=now;now=tmp;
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
