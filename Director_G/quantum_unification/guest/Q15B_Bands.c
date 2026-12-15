/* Moments of two resummed resolvents. Compute from the hyperbolic
   functions without using the frequencies at the band endpoints. */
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


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("Q15B");out(line);used=0;
}


enum {K=20};
static I p;
static int bad;
static I mod(I a) { a%=p; return a<0 ? a+p : a; }
static I mul(I a,I b){return mod(a*b);}
static I inv(I a){
    I n=p-2, r=1;
    if(!mod(a)){++bad;return 0;}
    I x=mod(a);
    while(n){
        if(n&1)r=mul(r,x);
        n/=2;
        x=mul(x,x);
    }
    if(mul(a,r)!=1)++bad;
    return r;
}
/* Logarithmic derivative, scaled by t. The constant term is one. */
static I lcoef(I *raw,I *der,int k){
    I v=mul(k,raw[k]);
    for(int j=1;j<k;j++)v=mod(v-mul(der[j],raw[k-j]));
    return v;
}
static I resolvent(I *w,I *f,int n,I a){
    I v=w[n];
    for(int j=2;j<=n;j++)v=mod(v+mul(a,mul(w[j],f[n+1-j])));
    return mul(v,inv(mod(1-mul(a,w[1]))));
}
static void check(I top,I bottom){
    I b=mul(top,inv(bottom)), q=mul(b,b),y=1;
    I c[K+1],v[K+1],lc[K+1],lv[K+1],w[K+1],t[K+1],s[K+1];
    for(int k=1;k<=K;k++){
        y=mul(mul(y,q),inv((2*k)*(2*k-1)));
        c[k]=mul(y,inv(b));
        v[k]=mul(y,inv(2*k+1));
        lc[k]=lcoef(c,lc,k);
        lv[k]=lcoef(v,lv,k);
        w[k]=mul(2,mul(mod(lc[k]-lv[k]),inv(k)));
        t[k]=resolvent(w,t,k,1);
        s[k]=resolvent(w,s,k,-5);
        if(k==1 && w[1]!=mul(b,mod(1-mul(b,inv(3)))))++bad;
        put(p);put(top);put(bottom);put(k);
        put(w[k]);put(t[k]);put(s[k]);flush();
    }
}
static int experiment(void){
    const I primes[]={1000003,1000033,1000037};
    for(int i=0;i<3;i++){
        p=primes[i];
        check(1,128);check(1,16);check(1,2);check(1,1);check(3,2);
    }
    if(bad){out("Q15B fail 1\n");return 1;}
    out("Q15B fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
