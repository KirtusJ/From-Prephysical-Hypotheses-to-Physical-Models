/* Independent radial integrations and wall traces on PCP-OS. Units with
 * B=b=1. In log radius s, advance x=omega*r, u, v=du/ds and the integrated
 * quadratic energy. No Bessel routines or floating-point support needed. */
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
    out("Q16D");out(line);used=0;
}


static int bad;


#define Q (1LL<<48)
#define X 324975891882LL
#define T 2175620068316041LL
#define PI 884279719003555LL
typedef __int128 W;

static I mul(I x,I y){
    W a=(W)x*y;
    W b=a<0?-((-a+Q/2)>>48):((a+Q/2)>>48);
    if(b>3000*Q || b< -3000*Q){bad=1;return 0;}
    return (I)b;
}
static I dv(I x,I n){
    if(n<=0){bad=1;return 0;}
    return x<0?-((-x+n/2)/n):((x+n/2)/n);
}
static I scaled(I x){
    W v=(W)x*1000000000;
    return (I)(v<0?-((-v+Q/2)>>48):((v+Q/2)>>48));
}
static I reciprocal(I x){
    if(x<0) return -reciprocal(-x);
    if(x<Q || x>128*Q){bad=1;return 0;}
    I lo=0,hi=Q;
    for(int j=0;j<48;j++){
        I mid=(lo+hi)>>1;
        if(mul(mid,x)<Q)lo=mid;else hi=mid;
    }
    return hi;
}
static I cosine(int k){
    k%=512;
    if(k>256) k=512-k;
    int sign=k>128?-1:1;
    if(k>128)k=256-k;
    I t=dv(PI*k,256),u=mul(t,t),v=Q;
    for(int j=12;j>0;j--)v=Q-dv(mul(u,v),2*j*(2*j-1));
    return sign*v;
}

typedef struct {I x,u,v,e;} State;
static State slope(State a){
    I xu=mul(a.x,a.u);
    return (State){a.x,a.v,-mul(a.x,xu),mul(a.v,a.v)+mul(xu,xu)};
}
static State step(State a, State b, I h){
    return (State){a.x+mul(h,b.x),a.u+mul(h,b.u),a.v+mul(h,b.v),a.e+mul(h,b.e)};
}
static I avg(I a,I b,I c,I d){W p=(W)a+2*(W)b+2*(W)c+d;
    if(p>30000*Q||p< -30000*Q){bad=1;return 0;}
    return dv((I)p,6);}
static State solve(int j,int n){
    I h=dv(T,n),hh=dv(T,2*n);
    State s={j*X,0,Q,0};
    for(int p=0;p<n;p++){
        State a=slope(s),b=slope(step(s,a,hh)),c=slope(step(s,b,hh)),d=slope(step(s,c,h));
        State av={avg(a.x,b.x,c.x,d.x),avg(a.u,b.u,c.u,d.u),
                  avg(a.v,b.v,c.v,d.v),avg(a.e,b.e,c.e,d.e)};
        s=step(s,av,h);
        if(s.x<0||s.x>20*Q||s.v>60*Q||s.v< -60*Q||s.u>12*Q||s.u< -12*Q||s.e<0||s.e>2000*Q){
            bad=1;return (State){0,0,Q,0};
        }
    }
    return s;
}

static int experiment(void){
    I a=0,b=0,P=dv(99*Q,100);
    for(int n=512;n<=8192;n*=2){
        State l=solve(1,n),r=solve(7,n);
        a=reciprocal(l.v);b=reciprocal(r.v);
        I aa=mul(a,a),bb=mul(b,b);
        I q1=mul(aa,l.e),q7=mul(bb,r.e);
        if(q1>2*Q||q7>2*Q||q1<0||q7<0){bad=1;break;}
        I energy=dv(mul(P,2401*q1+q7),2*48*48);
        put(1);put(n);put(scaled(l.x));put(scaled(r.x));
        put(scaled(l.u));put(scaled(r.u));
        put(scaled(aa));put(scaled(bb));put(scaled(energy));flush();
    }
    for(int i=0;i<=256;i++){
        I p=cosine(i),q=cosine(7*i);
        I y=dv(49*p-q,48),x=dv(49*mul(a,p)-mul(b,q),48);
        put(2);put(i);put(scaled(mul(P,mul(y,y))));put(scaled(mul(P,mul(x,x))));flush();
    }
    if(bad){out("Q16D fail 1\n");return 1;}
    out("Q16D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
