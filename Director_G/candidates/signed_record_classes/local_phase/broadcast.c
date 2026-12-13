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
static void field(unsigned n) {out(" ");number(n);}
/* All bounds in multiples of 2^-59. Each elementary operation is
   monotone here. No floating point, Monte Carlo or virtual readers. */
typedef unsigned long long u64;
typedef unsigned __int128 wide;
#define ONE (1ULL<<59)
#define MAXM 101
typedef struct {u64 lo,hi;} interval;
static const interval zero={0,0},one={ONE,ONE};
static u64 cap(u64 x){return x>ONE?ONE:x;}
static interval blend(interval a,interval b,unsigned w,unsigned den) {
    /* den <= 20; even den*ONE + den-1 < 2^64. */
    interval z={(a.lo*w+b.lo*(den-w))/den,
       (a.hi*w+b.hi*(den-w)+den-1)/den};
    return z;
}
static interval times(interval a,interval b){
    interval z={(u64)(((wide)a.lo*b.lo)>>59),
                (u64)((((wide)a.hi*b.hi)+ONE-1)>>59)};
    return z;
}
static interval power(interval x,unsigned n){
    interval v=one;
    while(n) {
        if(n&1) v=times(v,x);
        x=times(x,x);
        n>>=1;
    }
    return v;
}
static interval success(unsigned m,unsigned d){
    /* Probability of a strict majority matching the first hub plane when
       a mask initially disagrees at d sites. m odd. Track the cdf. */
    interval c[MAXM/2+1];
    unsigned h=m/2;
    for(unsigned j=0;j<=h;j++) c[j]=one;
    for(unsigned i=0;i<m;i++)
        for(int j=(int)h;j>=0;j--) c[j]=blend(c[j],j?c[j-1]:zero,i<d?1:19,20);
    return c[h];
}
static interval masked(unsigned k,unsigned m,unsigned bits){
    /* Tail of minimum distance to a list of 2^bits independent masks,
       all with first entry +. Candidate distance is Bin(m-1,1/2). */
    interval tail[MAXM+1];
    tail[0]=one;
    for(unsigned d=1;d<=m;d++) tail[d]=zero;
    for(unsigned i=1;i<m;i++)
        for(unsigned d=i;d;d--) tail[d]=blend(tail[d],tail[d-1],1,2);
    interval total=zero;
    for(unsigned d=0;d<=m;d++) tail[d]=power(tail[d],1U<<bits);
    for(unsigned d=0;d<m;d++){
        interval a=tail[d],b=tail[d+1];
        if(a.hi<b.lo) return (interval){ONE,0};
        interval prob={a.lo>b.hi?a.lo-b.hi:0,a.hi-b.lo};
        interval term=times(prob,power(success(m,d),k));
        total.lo+=term.lo;
        total.hi=cap(total.hi+term.hi);
        if(total.lo>total.hi) return (interval){ONE,0};
    }
    return total;
}
static int row(unsigned k,unsigned m,unsigned bits,unsigned kind,interval p){
    if(p.hi>ONE || p.lo>p.hi) return 2;
    unsigned l=(unsigned)(((wide)p.lo*1000000000)>>59);
    unsigned h=(unsigned)((((wide)p.hi*1000000000)+ONE-1)>>59);
    out("CAST");field(k);field(m);field(bits);field(kind);field(l);field(h);out("\n");
    return h-l>10;
}
static int run(void){
    const unsigned readers[]={26,1000,1000000},planes[]={7,11,19};
    for(unsigned i=0;i<3;i++){
        unsigned k=readers[i],m=planes[i];
        interval p=power(success(m,0),k), q=power(success(m-2,0),k);
        if(row(k,m,m-1,0,p) || row(k,m-1,m-2,0,q) ||
           row(k,m,m-2,1,blend(p,q,1,2))) return 4;
    }
    const unsigned cases[][3]={{26,15,6},{1000,31,8},{1000,101,7},
        {1000000,101,10},{1000000,101,11},{1000000,101,12}};
    for(unsigned i=0;i<sizeof(cases)/sizeof(*cases);i++){
        unsigned k=cases[i][0],m=cases[i][1],b=cases[i][2];
        if(row(k,m,b,2,masked(k,m,b))) return 5;
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
