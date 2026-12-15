/* Polarization counts, M=8. Independent modular calculation in F_65537.
   Test all odd powers of 2 as primitive 32nd roots. U,V are unscaled
   rotation numerators, so output corresponds to 16*(2*223)^32 times W.
   No complex transcendental functions, approximations or input table.
   Multiplicands below the modulus, products widened before multiplication.
   Only the unsigned 64-bit order-sensitive summary wraps. */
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
    out("Q12 ");out(key);out(" ");out(buf+n);out("\n");
}


typedef unsigned F;
typedef struct { F a,b,c,d; } Mat;
#define P 65537U
static F z[32], K[17][17], tmp[17][17], accum[32][32], table[32][32];
static F mul(F a,F b) {return (F)(((U)a*b)%P);}
static F add(F a,F b) {F r=a+b; return r>=P?r-P:r;}
static F neg(F a) {return a?P-a:0;}
static F eighth(F a) {a=mul(a,a);a=mul(a,a);return mul(a,a);}
static F root(int a) {return z[((unsigned)a)&31U];}
static F signedF(int n) {return (F)(n+(int)P)%P;}
static Mat rot(int a,int b) {
    F t=mul(root(8),signedF(21*a));
    return (Mat){add(218,t),signedF(21*b),signedF(-21*b),add(218,neg(t))};
}
static Mat prod(Mat u,Mat v) {
    return (Mat){add(mul(u.a,v.a),mul(u.b,v.c)),add(mul(u.a,v.b),mul(u.b,v.d)),
                 add(mul(u.c,v.a),mul(u.d,v.c)),add(mul(u.c,v.b),mul(u.d,v.d))};
}
/* Conditional right-direction sum, one spin. */
static F rhs(Mat t,int p,int q,int h) {
    return add(add(mul(t.a,root(p-q)),mul(t.d,root(q-p))),
               add(mul(t.b,root(p+q-16-h)),mul(t.c,root(16-p-q+h))));
}
/* p,q are left minus counts, bra and ket. Recursively adjoin a spin.
   The other direction factors conditionally on the pair of counts. */
static void term(Mat a,Mat b,F scale) {
    for(int p=0;p<17;++p)for(int q=0;q<17;++q)K[p][q]=0;
    K[0][0]=1;
    for(int t=0;t<16;++t){
        Mat x=t<8?a:b;
        for(int p=0;p<=t+1;++p)for(int q=0;q<=t+1;++q){
            F r=mul(K[p][q],x.a);
            if(p) r=add(r,mul(K[p-1][q],x.c));
            if(q) r=add(r,mul(K[p][q-1],x.b));
            if(p&&q)r=add(r,mul(K[p-1][q-1],x.d));
            tmp[p][q]=r;
        }
        for(int p=0;p<=t+1;++p)for(int q=0;q<=t+1;++q)K[p][q]=tmp[p][q];
    }
    for(int p=0;p<17;++p)for(int q=0;q<17;++q){
        if(!K[p][q]) continue;
        F factor=mul(scale,K[p][q]);
        int f=(p-q+32)%32;
        for(int h=0;h<32;++h){
            F x=eighth(mul(rhs(a,p,q,h),rhs(b,p,q,h)));
            accum[h][f]=add(accum[h][f],mul(x,factor));
        }
    }
}
static F norm32(void) {
    F e=eighth(446);e=mul(e,e);return mul(e,e);
}
static U solve(int a){
    z[0]=1;
    for(int i=1;i<32;++i)z[i]=mul(z[i-1],a<16?((F)1<<a):neg((F)1<<(a-16)));
    if(root(16)!=P-1||mul(root(31),root(1))!=1)++fail;
    for(int h=0;h<32;++h)for(int r=0;r<32;++r)accum[h][r]=0;
    Mat id={1,0,0,1};
    for(int s=-1;s<=1;s+=2){
        Mat u=rot(2*s,-s), v=rot(-s,-2*s);
        term(prod(u,u),id,P-1);term(prod(v,v),id,P-1);
        for(int j=-1;j<=1;j+=2){
            Mat w=rot(-j,-2*j);
            term(u,w,2);
            term(prod(u,w),id,neg(root(8)));
            term(prod(w,u),id,root(8));
        }
    }
    U fold=0;
    for(int l=0;l<32;++l)for(int r=0;r<32;++r){
        F x=neg(mul(4,norm32()));
        for(int i=0;i<32;++i)x=add(x,mul(accum[l][i],root(i*r)));
        table[l][r]=x;
        fold=fold*1000003ULL+(U)x;
    }
    for(int l=0;l<32;++l)for(int r=0;r<32;++r){
        if(table[l][r]!=table[r][l]||table[l][r]!=table[(32-l)%32][(32-r)%32])++fail;
    }
    return fold;
}
static int experiment(void){
    /* For high exponents, 2^(a+16) = -2^a. */
    const char *names[]={"root01","root03","root05","root07","root09","root11","root13",
        "root15","root17","root19","root21","root23","root25","root27","root29","root31"};
    for(int j=0;j<16;++j)value(names[j],solve(2*j+1));
    U odd=0,even=0;
    for(int x=-16;x<16;++x)for(int y=-16;y<16;++y){
        int u=x<0?-x:x, v=y<0?-y:y;
        if((u+v)%2)continue;
        U cost=2U*(U)(u>v?u:v);
        if(u%2)odd+=cost;else even+=cost;
    }
    value("odd",odd);value("even",even);
    value("norm",norm32());value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
