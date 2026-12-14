/* Q5. Construct positive vectors on the guest. The iteration need
   not be accurate. Only its final row inequalities are used. */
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
enum {N=18};
static const U scale=10000000000000000ULL, base=1000000000000ULL;
static const U center[4]={601206389424ULL,957926492552ULL,
                           1307061777412ULL,1652200863565ULL};
static int fail;
static U C[N+1], weights[N], row[N];
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q5 ");out(key);out(" ");out(buf+n);out("\n");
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
static void coefficients(int h,U a,int up){
    U c=2*a;
    U v=md(scale,c,base,up);
    for(int j=1;j<2*h;++j)v=md(v,c,base*j,up);
    C[0]=v;
    for(int j=1;j<=N;++j){
        v=md(v,c,base*j,up);
        v=md(v,c,base*(2*h+j-1),up);
        C[j]=v;
    }
}
static void apply(int h,int up){
    for(int i=0;i<N;++i){
        U sum=0;
        for(int j=0;j<N;++j)sum=plus(sum,md(C[j],weights[j],scale*(2*h+i+j),up));
        row[i]=sum;
    }
}
static int experiment(void){
    for(int h=1;h<=4;h++){
        U a=center[h-1];
        value("weight",h);
        value("center",a);
        coefficients(h,a,0);
        for(int j=0;j<N;++j)weights[j]=scale;
        for(int iter=0;iter<22;++iter){
            apply(h,0);
            for(int j=0;j<N;++j)weights[j]=md(scale,row[j],row[0],0);
        }
        for(int j=0;j<N;++j){
            value("w",weights[j]);
            if(!weights[j] || weights[j]>scale)fail++;
        }
        /* Upper comparison at the lower endpoint, with geometric tail.
           Set all omitted weights equal to the last displayed weight. */
        if(a+2>=2*base || 2*16>=(N+1)*(2*h+N))fail++;
        coefficients(h,a-2,1);
        apply(h,1);
        U tail=md(C[N],2,2*h+N,1);
        value("tail",tail);
        for(int i=0;i<N;++i){
            U x=plus(row[i],tail);
            if(x>=weights[i])fail++;
            value("below",x<weights[i]?weights[i]-x:0);
        }
        /* Lower comparison at the upper endpoint, compression only. */
        coefficients(h,a+2,0);
        apply(h,0);
        for(int i=0;i<N;++i){
            if(row[i]<=weights[i])fail++;
            value("above",row[i]>weights[i]?row[i]-weights[i]:0);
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
