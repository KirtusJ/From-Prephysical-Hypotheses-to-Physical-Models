/* Direct integration in the MIDDLE shell. The host uses the center
   pairing instead. Arithmetic mod a prime with an exact polynomial
   quadrature on each piece. No floating point or sample fitting. */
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
static void field(const char *name,unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]=(char)('0'+n%10); n/=10; } while(n);
    out("Q3 ");out(name);out(" ");out(s+i);out("\n");
}


typedef unsigned Z;
enum { P=1000003, TW=50, RW=74, M=12, L=25 };
static Z plus(Z a,Z b){Z v=a+b;return v>=P?v-P:v;}
static Z sub(Z a,Z b){return a<b?a+P-b:a-b;}
static Z mul(Z a,Z b){return (Z)(((unsigned long long)a*b)%P);}
static Z z(int a){return a<0?(Z)((int)P+a):(Z)a;}
static Z power(Z a,int n){
    Z s=1;
    while(n){if(n&1)s=mul(s,a);a=mul(a,a);n/=2;}
    return s;
}
static int bad;
static Z inv(Z a){if(!a)bad++;return power(a,P-2);}
static Z half,step[L+1],g[L+1],dg[L+1],F8[L+1],H8[L+1];
static Z tw[TW+1],rw[RW+1];
static Z eval(const Z *a,Z t){
    Z s=0;
    for(int j=L;j>=0;j--)s=plus(a[j],mul(s,t));
    return s;
}
/* Weights integrate p(i/n), 0 <= i <= n. Verify every monomial. */
static void weights(Z *w,int n){
    static Z b[RW+1];
    Z h=inv(n);
    for(int j=0;j<=n;j++){
        b[0]=1;Z v=1;
        int k=0;
        for(int i=0;i<=n;i++)if(i!=j){
            v=mul(v,z(j-i));b[k+1]=0;
            for(int a=k+1;a>=0;a--)
                b[a]=sub(a?mul(n,b[a-1]):0,mul(i,b[a]));
            k++;
        }
        Z s=0;
        for(int i=0;i<=n;i++)s=plus(s,mul(b[i],inv(i+1)));
        w[j]=mul(s,inv(v));
    }
    for(int i=0;i<=n;i++){
        Z s=0;
        for(int j=0;j<=n;j++)s=plus(s,mul(w[j],power(mul(j,h),i)));
        if(mul(s,i+1)!=1)bad++;
    }
}
static void build_pulse(Z *out,int left,int sign){
    /* 8th derivative wrt s of sign (s-12)^8 step((s-left)/2) */
    Z a[34];
    for(int j=0;j<=L;j++)a[j]=step[j];
    for(int i=1;i<=8;i++){
        a[L+i]=0;
        for(int j=L+i;j>=0;j--)
            a[j]=plus(mul(a[j],z(left-12)),j?mul(2,a[j-1]):0);
    }
    for(int j=0;j<=L;j++){
        Z v=mul(a[j+8],z(sign));
        for(int k=1;k<=8;k++)v=mul(v,mul(j+k,half));
        out[j]=v;
    }
}
static void setup(void){
    half=inv(2);
    Z c=1,s=0;
    for(int j=0;j<=M;j++){
        Z a=mul(c,inv(M+j+1));
        s=plus(s,a);step[M+j+1]=a;
        c=mul(c,mul(z(j-M),inv(j+1)));
    }
    s=inv(s);
    for(int i=1;i<=L;i++){
        step[i]=mul(step[i],s);
        g[i-1]=mul(half,mul(i,step[i]));
        if(i>1)dg[i-2]=mul(half,mul(i-1,g[i-1]));
    }
    build_pulse(F8,-3,1);build_pulse(H8,25,-1);
    weights(tw,TW);weights(rw,RW);
}
struct cut {int left,move,mode;};
static Z knot(struct cut c,Z y){return sub(z(c.left),c.move?y:0);}
static int sortkey(struct cut c,int j){return c.left*2-c.move*(2*j+1);}
static Z switched(int k,Z arg,const Z *p,Z upper){
    return k==0?0:k==2?upper:eval(p,arg);
}
/* y=2r in [j,j+1]. u=t-r. The knot ordering changes only at
   integer y. State 0,1,2 means before, within, after a transition. */
static Z time_integral(Z y,int j,int lo,Z l1,Z l2,Z *omitted){
    struct cut c[8]={{lo,0,0},{lo+2,0,0},{lo,1,1},{lo+2,1,1},
                     {-3,0,2},{-1,0,2},{25,1,3},{27,1,3}};
    for(int i=1;i<8;i++){
        struct cut v=c[i];int k=i;
        while(k>0 && sortkey(c[k-1],j)>sortkey(v,j)){c[k]=c[k-1];k--;}
        c[k]=v;
    }
    int state[4]={0};
    Z total=0,naive=0,h=inv(TW);
    for(int k=0;k<7;k++){
        state[c[k].mode]++;
        Z a=knot(c[k],y),len=sub(knot(c[k+1],y),a);
        if(!len || state[1]==0 || state[0]==2)continue;
        Z u=a,du=mul(len,h);
        for(int i=0;i<=TW;i++,u=plus(u,du)){
            Z v=plus(u,y),x0=mul(half,sub(u,z(lo))),x1=mul(half,sub(v,z(lo)));
            Z gsum=plus(switched(state[0],x0,g,0),switched(state[1],x1,g,0));
            Z fsub=sub(switched(state[0],x0,step,1),switched(state[1],x1,step,1));
            Z v1=switched(state[2],mul(half,plus(u,3)),F8,40320);
            Z v2=switched(state[3],mul(half,sub(v,25)),H8,P-40320);
            Z w=mul(mul(len,tw[i]),plus(v1,v2));
            Z x=mul(mul(2,l1),gsum);
            naive=plus(naive,mul(w,x));
            total=plus(total,mul(w,sub(x,mul(l2,fsub))));
        }
    }
    *omitted=naive;
    return total;
}
static void shell(int lo){
    Z I=0,naive=0,h=inv(RW);
    for(int j=16;j<20;j++)for(int a=0;a<=RW;a++){
        Z y=plus(j,mul(a,h)),x=mul(half,sub(mul(half,y),8)),n;
        Z q=time_integral(y,j,lo,sub(0,eval(g,x)),sub(0,eval(dg,x)),&n);
        I=plus(I,mul(mul(half,rw[a]),q));
        naive=plus(naive,mul(mul(half,rw[a]),n));
    }
    Z phase=mul(I,mul(128,inv(315)));
    field("start",lo);field("phase",phase);field("missing",mul(naive,mul(128,inv(315))));
    if((lo<=23 && phase!=P-32768)||(lo>=27 && phase!=0))bad++;
}
static int experiment(void){
    setup();
    field("modulus",P);
    field("moments",TW+RW+2);
    static const int times[]={10,11,12,23,24,25,26,27,32};
    for(unsigned j=0;j<sizeof(times)/sizeof(times[0]);j++)shell(times[j]);
    field("fail",bad);
    return bad!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
