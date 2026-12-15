/* Q11. Exact finite-field specialization of two sign schedules.
   Use only residues modulo 15*2^27+1. Each unscaled product is
   below 2^62. The global arrays accommodate n<=960.
   No floating point or host transcendental functions. */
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
    out("Q11 ");out(key);out(" ");out(buf+n);out("\n");
}

#define P 2013265921ULL
#define HALF ((P+1)/2)
#define MAXN 960
static U A[MAXN],B[MAXN],sig,pairs,killed,exposed,fives,miscal;
static U powm(U x,U e){
    U y=1;
    for(;e;e>>=1,x=x*x%P)if(e&1)y=y*x%P;
    return y;
}
static U sub(U x,U y){return (x+P-y)%P;}
static U inv(U x){if(!x)++fail;return powm(x,P-2);}
static void put(U x){sig=(65537*sig+x)%P;}
static void check(int ok){if(!ok)++fail;}

/* Integrate f and p, and the product of their two primitives.
   Keep the moments without division by the polynomial degree. */
static U left,F,H,area;
static void start(int n){
    for(int k=0;k<n;k++)A[k]=B[k]=0;
    left=F=H=area=0;
}
static void add(int n,U right,U f,U h){
    U a=1,b=1;
    check((f==0)!=(h==0));check(left!=right);
    for(int k=0;k<n;k++){
        a=a*left%P;b=b*right%P;
        U width=sub(b,a);
        A[k]=(A[k]+width*f)%P;
        B[k]=(B[k]+width*h)%P;
    }
    U dt=sub(right,left),prev=F*H%P;
    F=(F+dt*f)%P;H=(H+dt*h)%P;
    area=(area+dt*HALF%P*((prev+F*H)%P))%P;
    left=right;
}
static void grid(int n){
    U w=powm(31,(P-1)/(4*n)),u=1,v=1,i=inv(w);
    check(powm(w,2*n)==P-1);
    start(n);
    for(int j=0;j<2*n;j++){
        u=u*w%P;v=v*i%P;
        U r=sub(2,(u+v)%P)*HALF%P*HALF%P;
        U s=(j/2)%2?P-1:1,d=j%2?P-1:1;
        add(n,r,(s+d)%P*HALF%P,sub(s,d)*HALF%P);
    }
    check(left==1&&F==0&&H==0);
    for(int k=0;k<n-1;k++){
        check(A[k]==0&&B[k]==0);
        killed+=2;
    }
    check(A[n-1]!=0&&B[n-1]!=0);exposed+=2;
    put(n);put(A[n-1]);put(B[n-1]);put(area);
    pairs++;
}
static void five(U t){
    U z=t*t%P,y=z*t%P,x=z*HALF%P*inv(1+t)%P;
    start(2);
    add(2,x,0,1);add(2,(left+y)%P,1,0);
    add(2,(left+y)%P,P-1,0);add(2,(left+z)%P,0,P-1);
    add(2,(left+sub(z,x))%P,0,1);
    check(!F&&!H&&!B[1]&&A[1]&&area);
    put(A[1]);put(B[1]);put(area);fives++;
    /* Move a single switch. This is no uniform clock dilation. */
    U r=left; start(2);
    add(2,x,0,1);add(2,(left+y+1)%P,1,0);
    add(2,(left+y+P-1)%P,P-1,0);add(2,(left+z)%P,0,P-1);
    add(2,r,0,1);
    check(F==2&&H==0);miscal+=F!=0;
}
static int experiment(void){
    for(int n=2;n<=MAXN;n++)if((P-1)%(4*n)==0)grid(n);
    for(int k=2;k<=257;k++)five(inv(k));
    value("grids",pairs);value("zeros",killed);value("first",exposed);
    value("five",fives);value("perturbed",miscal);
    value("integral_digest",sig);value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
