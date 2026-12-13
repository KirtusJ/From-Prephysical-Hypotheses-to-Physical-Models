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

/* Signed amplitude numerators. Each 1 contact adds a common denominator d. */
typedef long long ll;
static void amp(ll v){
    out(" ");
    if(v<0){out("-");v=-v;}
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+v%10);v/=10;}while(v);
    out(buf+n);
}
static ll x[8],y[8];
static int simulate(int c,int s,int d,int T,int mask,int word,int output){
    int m=1;
    for(int i=0;i<T-1;i++)m+=(mask>>i)&1;
    for(int i=0;i<8;i++){x[i]=0;y[i]=0;}
    x[0]=1;ll den=1;
    for(int k=0;k<T;k++){
        for(int b=0;b<2;b++){
            int u=(word>>b)&1;
            for(int j=0;j<=m;j++){
                ll a=x[j],v=y[j];
                if(u){x[j]=c*a+s*v;y[j]=s*a-c*v;}
                else y[j]=-v;
            }
            if(u)den*=d;
        }
        if(word==3){
            /* Cancel only after checking the exact involution. */
            if(den!=d*d || x[0]!=den || y[0])return 4;
            for(int i=1;i<=m;i++)if(x[i] || y[i])return 5;
            den=1;x[0]=1;
        }
        if(k+1==T || ((mask>>k)&1)){
            if(x[m] || y[m])return 1;
            /* A fixed controlled cycle. 0-control rotates positive ages,
               1-control rotates every label including the ready label. */
            ll p=x[m],q=y[m];
            for(int i=m;i>=2;i--){x[i]=x[i-1];y[i]=y[i-1];}
            x[1]=p;y[1]=y[0];y[0]=q;
        }
    }
    if(word==0 || word==3){
        if(x[0]!=den || y[0]!=0)return 2;
        for(int i=1;i<=m;i++)if(x[i] || y[i])return 3;
    }
    if(output){
        out("HIT");field(c);field(s);field(d);field(T);field(mask);field(m);
        amp(den);
        for(int j=0;j<=m;j++){amp(x[j]);amp(y[j]);}
        out("\n");
    }
    return 0;
}
static int run(void){
    int a[3][3]={{4,3,5},{12,5,13},{40,9,41}};
    for(int f=0;f<3;f++)for(int T=1;T<=7;T++)
        for(int mask=0;mask<(1<<(T-1));mask++){
            ll bx[8],by[8];
            for(int w=0;w<4;w++){
                if(simulate(a[f][0],a[f][1],a[f][2],T,mask,w,w==2))return 1;
                if(w==1)for(int i=0;i<=7;i++){bx[i]=x[i];by[i]=y[i];}
                if(w==2)for(int i=0;i<=7;i++)if(bx[i]!=x[i] || by[i]!=-y[i])return 2;
            }
        }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
