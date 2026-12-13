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

typedef unsigned long long U;
static U canon(U a,int n,U mask){
    U low=a,b=0;
    for(int j=0;j<n;++j)b=2*b+((a>>j)&1);
    for(int i=0;i<n;++i){
        if(a<low)low=a;
        if(b<low)low=b;
        a=((a<<1)&mask)|(a>>(n-1));b=((b<<1)&mask)|(b>>(n-1));
    }
    return low;
}
static U seen[12][2048];
static int run(void){
    for(int m=1;m<=11;++m){
        int n=4*m;
        U mask=(1ULL<<n)-1;
        int count[12],orbits[12],sparse[12],escape[12];
        for(int j=1;j<=m;++j)count[j]=orbits[j]=sparse[j]=escape[j]=0;
        for(int r=0;r<(1<<m);++r){
            U a=0,b=0;
            for(int j=0;j<m;++j){
                b|=1ULL<<(4*j+2);
                if((r>>j)&1)b|=1ULL<<(4*j+1);
                else b|=1ULL<<((4*j+n-1)%n);
            }
            U sig=canon(b,n,mask);
            int clean=!(b&(((b<<1)&mask)|(b>>(n-1))));
            for(int t=1;t<3*m;++t){
                U c=a^b^(((b<<1)&mask)|(b>>(n-1))|(b>>1)|((b&1)<<(n-1)));
                a=b;b=c;
                if(!b){
                    if((t+1)%3!=0)return 1;
                    int s=(t+1)/3;
                    ++count[s];sparse[s]+=clean;
                    if(canon(a,n,mask)!=sig)++escape[s];
                    int j=0;
                    while(j<orbits[s]&&seen[s][j]!=sig)++j;
                    if(j==orbits[s])seen[s][orbits[s]++]=sig;
                }
            }
        }
        for(int j=1;j<=m;++j){
            out("RIMS");field(m);field(j);field(count[j]);field(orbits[j]);
            field(sparse[j]);field(escape[j]);out("\n");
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
