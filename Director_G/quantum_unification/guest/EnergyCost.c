/* Q7. Invert the limiting energy fraction by directed arithmetic. */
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
static const U D=1000000000000000ULL;
static int fail;
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q7 ");out(key);out(" ");out(buf+n);out("\n");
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
/* S(x)=sum_{k>=0} x^(2k+1)/(2k+1). For x<=.34, the
   omitted part after 20 terms is less than 10^-18. */
static Range twice(Range x) {
    if(x.hi>34*(D/100)) {fail++;return exact(0);}
    Range y=mul(x,x), t=x, s=exact(0);
    for(int i=1;i<=39;i+=2) {
        Range q={md(t.lo,1,i,0),md(t.hi,1,i,1)};
        s=add(s,q); t=mul(t,y);
    }
    s.hi=plus(s.hi,1);
    return add(s,s);
}
static Range logunit(U x) {
    U w=D;
    if(x<D||x>2100*D){fail++;return exact(0);}
    Range s=exact(0),two=twice(divr(exact(D),exact(3*D)));
    while(2*w<=x){s=add(s,two);w*=2;}
    return add(s,twice(divr(exact(x-w),exact(plus(x,w)))));
}
static Range lnr(Range x){
    Range r={logunit(x.lo).lo,logunit(x.hi).hi};
    return r;
}
static Range geom(U b) {
    U l=b,r=plus(b,2*D);
    W p=(W)l*r;
    while(r-l>1){
        U m=l+(r-l)/2;
        if((W)m*m<=p)l=m;else r=m;
    }
    if((W)l*l>p || (W)r*r<=p)fail++;
    Range g={l,r};return g;
}
/* b has 5 decimal places, percent integer. Compare
   log(2b/target) with (2+b)/sqrt(b(b+2)) log(1+b+sqrt(b(b+2))). */
static int above(U grid,U percent) {
    U b=grid*(D/100000);
    Range g=geom(b);
    Range a=lnr(divr(exact(2*b),exact(percent*(D/100))));
    Range v=mul(divr(exact(b+2*D),g),lnr(add(exact(D+b),g)));
    if(a.lo>v.hi)return 1;
    if(a.hi>=v.lo)fail++;
    return 0;
}
static int experiment(void){
    const U percent[]={10,25,50,75,90,99};
    const U upper[]={2,2,8,32,128,1024};
    for(int j=0;j<6;j++){
        U p=percent[j],l=500*p,r=upper[j]*100000;
        U first=(U)above(l,p), last=(U)above(r,p);
        if(first||!last)fail++;
        U count=2, bits=2*first+last;
        while(r-l>1){
            U m=l+(r-l)/2;
            U yes=(U)above(m,p);
            bits=2*bits+yes;
            if(yes)r=m;else l=m;
            count++;
        }
        value("percent",p);value("lower",l);value("upper",r);value("tests",count);value("bits",bits);
    }
    value("fail",(U)fail);return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
