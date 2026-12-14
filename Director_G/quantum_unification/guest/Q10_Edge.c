/* Two kinetic prescriptions in Q10. Which sums of three signed
   harmonics overflow the band? Compute the three rational Wick
   sums modulo a prime, including the divergence-order term.
   Retain positive and negative internal momenta separately.
   Largest denominator 511^2. All modular products fit in 64 bits. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif

typedef unsigned long long U;
static int fail;
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q10 ");out(key);out(" ");out(buf+n);out("\n");
}

#define P 1000000007ULL
static U inv[512],digest,rows,outside,zeros,edge,miss;
static U power(U a,U n) {
    U r=1;
    for(;n;n>>=1,a=a*a%P)if(n&1)r=r*a%P;
    return r;
}
static int mag(int x){return x<0?-x:x;}
static void put(U v){digest=(digest*65537ULL+v)%P;}
static void calculate(int k,int r) {
    U c=0,h=0,t=0,wrong=0;
    const int m=2*k-1;
    for(int i=-m;i<=m;i+=2){
        for(int j=-m;j<=m;j+=2){
            if(mag(i+j+r)<=m)continue;
            ++c;
            h+=mag(i)*inv[mag(j)]%P;
            t+=inv[mag(i)]*inv[mag(j)]%P;
            if(mag(i+j+r)==m+2)++wrong;
        }
    }
    outside+=c;edge+=wrong;
    U v=(6*(h%P)+6*P-3*c-3*((r*r)*(t%P)%P))%P;
    U shifted=(6*(h%P)+4*P-3*((r*r)*(t%P)%P))%P;
    miss+=(v!=shifted);
    zeros+=(v==0);
    if(r==1&&c!=(U)k*k)++fail;
    ++rows;
    put(k);put(r);put(c);put(h%P);put(t%P);put(v);put(wrong);
}
static int experiment(void){
    for(int j=1;j<512;j+=2){
        inv[j]=power(j,P-2);
        if((inv[j]*j)%P!=1)++fail;
    }
    for(int k=1;k<=24;k++)for(int j=1;j<=k;j++)calculate(k,2*j-1);
    for(int k=32;k<=256;k*=2){
        calculate(k,1);calculate(k,3);calculate(k,k-1);calculate(k,2*k-1);
    }
    value("rows",rows);value("outside",outside);value("first_layer",edge);
    value("zero_mod_prime",zeros);value("omitted_ordering",miss);
    value("ordered_digest",digest);value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
