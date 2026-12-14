/* Q6. A frequency-by-frequency check on the detector.
   Compute the fraction of each returning angular harmonic that
   activates the excited row when the oscillator began in vacuum.
   All interval endpoints are nonnegative scaled integers. */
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
typedef __uint128_t W;
static const U D=100000000000000000ULL;
static const U axis[6]={11142330,59446605,149636816,288757178,491873371,799143699};
static const U mass[6]={45896467394996ULL,41700083077212ULL,11337338207404ULL,
                        1039919745315ULL,26101720281ULL,89854791ULL};
enum { HIGH=142, J=10 };
static int fail;
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q6 ");out(key);out(" ");out(buf+n);out("\n");
}
/* The quotient must fit a word. rem < d <= 2^62 before each
   bit step. Use no compiler runtime for wide division. */
static U md(U a,U b,U d,int up){
    W p=(W)a*b;
    U rem=(U)(p>>64), q=0, w=(U)p;
    if(!d || rem>=d || d>(1ULL<<62)){fail++;return 0;}
    for(int j=63;j>=0;--j){
        rem=2*rem+((w>>j)&1);
        if(rem>=d){rem-=d;q|=1ULL<<j;}
    }
    if(up && rem){
        if(q==~0ULL){fail++;return 0;}
        q++;
    }
    return q;
}
static U plus(U a,U b){
    if(b>~0ULL-a){fail++;return 0;}
    return a+b;
}
typedef struct {U lo,hi;} Range;
static Range exact(U x){Range r={x,x};return r;}
static Range add(Range x,Range y){Range r={plus(x.lo,y.lo),plus(x.hi,y.hi)};return r;}
static Range mul(Range x,Range y){Range r={md(x.lo,y.lo,D,0),md(x.hi,y.hi,D,1)};return r;}
static Range divr(Range x,Range y){
    if(!y.lo){fail++;return exact(0);}
    Range r={md(x.lo,D,y.hi,0),md(x.hi,D,y.lo,1)};
    return r;
}
static Range sub(Range x,Range y){
    if(x.lo<y.hi){fail++;return exact(0);}
    Range r={x.lo-y.hi,x.hi-y.lo};return r;
}
/* Moments of t/8 in [0,1]. No factorials, exponentials or square roots. */
static Range h[HIGH+1],shift[J+1],gain[J+1];
static void report(const char *name,Range v){
    if(v.lo>v.hi) fail++;
    value(name,v.lo); value(name,v.hi);
}
static int experiment(void){
    for(int i=0;i<6;i++){
        value("node",axis[i]);value("mass",mass[i]);
        Range t=exact(125000000ULL*axis[i]), v=exact(1000*mass[i]);
        for(int j=0;j<=HIGH;j++){h[j]=add(h[j],v);v=mul(v,t);}
    }
    for(int j=0;j<=J;j++){
        if(j) shift[j]=divr(h[j],h[j-1]);
        gain[j]=mul(exact(8*D),sub(divr(h[j+1],h[j]),shift[j]));
        if(gain[j].lo<=49984900000000000ULL)fail++;
        report("norm",gain[j]);
    }
    /* If l+1-j is a multiple of the number of angles then
       t^(l/2) has a nonzero angular overlap with row j. */
    const U four=399879200000000000ULL;
    for(int m=44;m<=64;m+=2){
        value("angles",(U)m);
        for(int copy=1;copy<=2;copy++){
            for(int j=0;j<=J;j++){
                int l=j-1+m*copy, k=(l+j-1)/2;
                Range excess=sub(h[k+1],mul(h[k],shift[j]));
                Range ratio=mul(divr(excess,h[l]),divr(excess,h[j]));
                Range prob=mul(exact(four),divr(ratio,mul(gain[j],gain[j])));
                if(prob.hi>D)fail++;
                report("fraction",prob);
            }
        }
    }
    value("fail",(U)fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
