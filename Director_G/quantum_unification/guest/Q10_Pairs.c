/* Q10. Vacuum action of the quartic derivative interaction.
   Direct creation on two polarization labels, followed by the
   bosonic inner product. Independent check by frequency differences.
   All results are residues mod P. Absolute frequencies at most 127.
   A product of four frequencies fits in 29 bits. Weight squared
   and modular products are formed separately in unsigned 64 bits. */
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
static U inv[129],digest,rows,all4,nonzero,different,active;
static U power(U a,U n) {
    U r=1;
    for(;n;n>>=1,a=a*a%P)if(n&1)r=r*a%P;
    return r;
}
static int mag(int x){return x<0?-x:x;}
static void put(U v){digest=(digest*65537ULL+v)%P;}

static int amp(int i,int j,int m,int n) {
    return (mag(m)-mag(i))*(mag(n)-mag(j)) - (m-i)*(n-j);
}
static void calculate(int k) {
    int l=2*k-1;
    U moment=0,pair=0,quad=0,direct=0,without=0;
    for(int i=1;i<=l;i+=2){
        moment=(moment+inv[i])%P;
        pair+=8*i*i;
    }
    pair=(pair%P)*moment%P*moment%P;
    for(int i=-l;i<=l;i+=2)for(int j=-l;j<=l;j+=2){
        U left=inv[mag(i)]*inv[mag(j)]%P;
        for(int m=-l;m<=l;m+=2){
            int n=-i-j-m;
            if(mag(n)>l)continue;
            ++all4;
            int a=amp(i,j,m,n), b=amp(j,i,m,n);
            int w=a+b;
            U den=left*inv[mag(m)]%P*inv[mag(n)]%P;
            U sq=(U)((long long)w*w)%P;
            U bad=(U)((long long)a*a)%P;
            quad=(quad+sq*den)%P;
            direct=(direct+bad*den)%P;
            nonzero+=w!=0;
        }
    }
    quad=quad*power(16,P-2)%P;
    without=direct*power(4,P-2)%P;
    different+=without!=quad;
    active+=quad!=0;
    put(k);put(pair);put(quad);put(without);++rows;
}
static int experiment(void){
    for(int i=1;i<129;i+=2) {
        inv[i]=power(i,P-2);
        if(inv[i]*i%P!=1)++fail;
    }
    for(int k=1;k<=24;k++)calculate(k);
    calculate(32);calculate(48);calculate(64);
    value("bands",rows);value("tuples",all4);value("nonzero",nonzero);
    value("changed_by_exchange",different);value("active",active);
    value("norm_digest",digest);value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
