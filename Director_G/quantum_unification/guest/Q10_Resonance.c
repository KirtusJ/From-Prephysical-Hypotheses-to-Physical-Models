/* Q10. Enumerate the classical fourth-degree interaction of two
   gravitational polarizations on a finite set of real wave numbers.
   A mode is (direction, signed frequency, component). Match temporal
   and spatial frequencies independently. All 24 assignments of the
   four slots are used even for coincident variables. Each term has
   absolute value at most 6*15*15. */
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

#define K 8
#define M (8*K)
static int n[M],p[M],c[M];
static int edge(int a,int b){
    return c[b]-c[a];
}
static U total, resonant, surviving, cancelled, oneSide, weight, largest, digest, controls;
static void monomial(int a,int b,int e,int f){
    int r[4]={a,b,e,f};
    ++total;
    if(n[a]+n[b]+n[e]+n[f] || p[a]+p[b]+p[e]+p[f])return;
    ++resonant;
    int value1=0, value2=0, absolute=0, wrong=0;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)
    for(int k=0;k<4;k++)if(k!=i && k!=j){
        int x=r[i], y=r[j], z=r[k], w=r[6-i-j-k];
        int sig=edge(x,y)*edge(z,w);
        int term=sig*(n[y]*n[w]-p[y]*p[w]);
        value1+=term;
        absolute+=term<0?-term:term;
        wrong+=sig*n[y]*n[w];
        if(p[x]==n[x] && p[y]==n[y] && p[z]==-n[z] && p[w]==-n[w]
           && n[x]+n[y]==0 && n[z]+n[w]==0)
            value2+=6*sig*n[y]*n[w];
    }
    if(value1!=value2)++fail;
    if(wrong!=value2)++controls;
    if((p[a]==n[a] && p[f]==n[f]) || (p[a]==-n[a] && p[f]==-n[f])){
        ++oneSide;if(value1)++fail;
    }
    if(value1){
        ++surviving;
        U v=value1<0?(U)-value1:(U)value1;
        weight+=v;if(v>largest)largest=v;
        U key=(((U)a*M+b)*M+e)*M+f;
        digest=(digest*65537ULL+key*32768+(U)(value1+16384))%1000000007ULL;
    }
    else if(absolute)++cancelled;
}
static int experiment(void){
    for(int i=0;i<M;i++){
        c[i]=i%2;
        n[i]=(i&2?-1:1)*(2*((i/4)%K)+1);
        p[i]=i<M/2?n[i]:-n[i];
    }
    for(int a=0;a<M;a++)for(int b=a;b<M;b++)
    for(int e=b;e<M;e++)for(int f=e;f<M;f++)monomial(a,b,e,f);
    value("max_n",2*K-1);value("monomials",total);value("resonant",resonant);
    value("one_side",oneSide);value("cancelled",cancelled);value("nonzero",surviving);
    value("absolute",weight);value("largest",largest);value("ordered_digest",digest);
    value("time_only_mismatches",controls);value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
