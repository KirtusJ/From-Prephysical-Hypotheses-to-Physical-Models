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

/* At launch the lowest bit is S, next M, top bit A. */
static int tap[]={0,0,1,1,1,2,1,1};
static int indeg[4096],seen[4096];

static int flipEnds(int u,int d){
    return ((u^(u>>(d-1)))&1) ? u^((1<<(d-1))+1) : u;
}
static int writeWord(int u,int d){
    int a=1<<(d-1), v=u&(a-1), bit=(u>=a)^(!v);
    for(int y=v&tap[d];y;y&=y-1)bit^=1;
    return 2*v+bit;
}
/* State code = position times 2^d + word. Base 0..L-1, detour L..L+p-1. */
static int step(int i,int d,int L,int p,int q,int rival){
    int n=1<<d,v=i/n,u=i%n;
    if(v==0){
        if(rival)u=flipEnds(u,d);
        u=writeWord(u,d);
        if(rival)u=flipEnds(u,d);
    }
    int m=(u>>1)&1, fork=L/2;
    if(v<L){
        if(p && v==fork && m)v=L;
        else v=(v+1)%L;
    }else if(m){
        if(++v==L+p){
            if(q){v=L;u^=2;}
            else v=fork+1;
        }
    }else if(v<L+q){
        if(++v==L+q){v=fork+1;u^=2;}
    }else if(++v==L+p)v=L+q;
    return v*n+u;
}

static int trial(int d,int L,int p,int q){
    int n=1<<d,N=n*(L+p);
    for(int i=0;i<N;i++){indeg[i]=0;seen[i]=0;}
    for(int i=0;i<N;i++){
        int z=step(i,d,L,p,q,0),ii=i/n*n+flipEnds(i%n,d);
        if(z<0 || z>=N || indeg[z]++)return 1;
        if(step(ii,d,L,p,q,1)!=z/n*n+flipEnds(z%n,d))return 2;
    }
    int i=0,ns=0,k=0,e=0,h=0,biased=0,route=0,launch=0;
    int alt=0,altTime=0,s=0,a=0,lags=0,badNow=0;
    do{
        if(i<n){
            ns++;s=i&1;a=i>>(d-1);lags=0;
        }
        int j=step(i,d,L,p,q,0);
        if(seen[j]++)return 3;
        k++;lags++;
        int m=(j>>1)&1;
        h+=s;e+=m!=s;biased+=(m || j/n>=L)!=s;
        altTime+=m!=a;
        badNow+=m!=(j&1);
        if(j/n==L/2){
            launch+=m!=s;alt+=m!=a;
            if(step(j,d,L,p,q,0)/n>=L)route++;
        }
        if(j<n && lags!=L+s*(p+q))return 4;
        i=j;
    }while(i);
    for(int j=0;j<N;j++)if(seen[j]!=(j/n<L+q || ((j>>1)&1)))return 5;
    if(ns!=n || launch || biased || 2*alt!=n || 2*altTime!=k ||
       2*badNow!=k || 2*h!=k+N-k+2*e || 2*route!=(p?n:0))return 6;
    out("ROUTE");field(d);field(L);field(p);field(q);field(ns);field(k);field(h);
    field(N-k);field(e);field(biased);field(route);field(launch);
    field(alt);field(altTime);field(badNow);out("\n");
    return 0;
}
static int run(void){
    int base[]={4,6,9}, arm[]={0,1,2,4,9,18};
    for(int d=3;d<=7;d++)for(int l=0;l<3;l++)for(int j=0;j<6;j++)
      for(int q=0;q<=arm[j];q++){
        int rc=trial(d,base[l],arm[j],q);if(rc)return rc;
      }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
