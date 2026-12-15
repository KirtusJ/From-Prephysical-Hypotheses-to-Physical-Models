/* Continuum radial wave packet. Direct Laplace quadrature with Q45 fixed point. */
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
    out("Q16A");out(line);used=0;
}


static int bad;


#define Q (1LL<<45)
#define PI 110534964875444LL
#define SCALE 33598600425133LL
#define TWO2 1389023334470008LL
#define FOUR2 5556093337880030LL
typedef __int128 W;

static I mul(I x,I y){
    W a=(W)x*y;
    W b=a<0?-((-a+Q/2)>>45):((a+Q/2)>>45);
    if(b>9223372036854775807LL || b< -9223372036854775807LL){bad=1;return 0;}
    return (I)b;
}
static I posdiv(I x,I d) {
    if(x<0 || d<=0){bad=1;return 0;}
    return (x+d/2)/d;
}
static I decay(I v){
    /* exp(-v), 0 <= v <= 33 */
    if(v<0||v>33*Q){bad=1;return 0;}
    I x=posdiv(v,64),s=Q;
    for(int j=14;j>=1;j--)s=Q-posdiv(mul(s,x),j);
    for(int j=1;j<=6;j++)s=mul(s,s);
    return s;
}
/* |sin(x)/x| with x=i*p/(m*q), 0<p<=q, m=256 or 512. */
static I sinc_mag(int i,int m,int p,int q){
    I x=posdiv((Q/m)*i*p,q);
    I y=x%PI;
    if(2*y>PI)y=PI-y;
    I v=mul(y,y),u=Q;
    for(int j=11;j>=1;j--)u=Q-posdiv(mul(u,v),(2*j)*(2*j+1));
    if(y==x)return u;
    return posdiv(mul(u,y)*m*q,(I)i*p);
}
static I laplace(int j,int A,int m){
    /* Rescale x=h*t, h=min(1,A/(8j)). Composite Simpson, 8jx/A >= 32 at upper limit. */
    int p=8*j>A?A:1, q=8*j>A?8*j:1;
    int n=(32*m*A*q+8*j*p-1)/(8*j*p);
    if(n%2)n++;
    if(n>131072){bad=1;return 0;}
    I s=0;
    for(int i=0;i<=n;i++){
        I u=sinc_mag(i,m,p,q);
        I v=p==1&&q==1?posdiv((Q/m)*i*(8*j),A):(Q/m)*i;
        I f=mul(u,u);
        I term=mul(mul(f,f),decay(v));
        if(term<0||term>Q+4096||s>20000*Q){bad=1;return 0;}
        s+=term*((i==0||i==n)?1:((i%2)?4:2));
    }
    s=posdiv(s,3*m);
    I g=mul(posdiv(s*p,q),SCALE);
    if(g<0||g>Q){bad=1;return 0;}
    return decay(Q-g);
}
static I five(I u){
    if(u<0||u>Q){bad=1;return 0;}
    return posdiv(u*100000,Q);
}
static void response(int A,int m){
    I ca=Q,cb=Q,sa=Q,sb=Q;
    for(int j=1;j<=34;j++){
        I d=2*j*(2*j-1);
        I w=laplace(j,A,m);
        ca=-mul(ca,posdiv(TWO2,d));
        cb=-mul(cb,posdiv(FOUR2,d));
        sa+=mul(w,ca);
        sb+=mul(w,cb);
        if(sa>170000*Q||sa< -170000*Q||sb>170000*Q||sb< -170000*Q){bad=1;return;}
        put(1);put(m);put(A);put(j);put(five(w));flush();
    }
    I p=posdiv(Q-sa,2),q=posdiv(3*Q-4*sa+sb,8);
    if(q>=p||p>=Q)bad=1;
    put(2);put(m);put(A);put(five(p));put(five(q));flush();
}
static int experiment(void){
    for(int m=256;m<=512;m*=2)
        for(int A=1;A<=64;A*=2)
            response(A,m);
    if(bad){out("Q16A fail 1\n");return 1;}
    out("Q16A fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
