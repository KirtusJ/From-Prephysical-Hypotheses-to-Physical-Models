/* Q19.D. Explicitly stipulated candidate with givens, for disproof.
   Check the Bianchi I solution and the two coefficients at the regular
   singular point. Two finite-field evaluations of the rational identities.
   The integer type has at least 63 positive bits. Each product has < 62. */
#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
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
    out("Q19D");out(line);used=0;
}





static I P;
static int bad;
static I plus(I x,I y){ return (x+y)%P; }
static I minus(I x,I y){ return (x+P-y)%P; }
static I mul(I x,I y){ return (x*y)%P; }
static I inv(I x){
    if(x==0){bad=1;return 0;}
    I v=1;
    for(I k=P-2;k;k/=2){
        if(k%2)v=mul(v,x);
        x=mul(x,x);
    }
    return v;
}
static I divi(I x,I y){ return mul(x,inv(y)); }
/* Value, first and second proper-time derivatives. */
typedef struct { I v,d,h; } Jet;
static Jet prod(Jet x,Jet y){
    return (Jet){mul(x.v,y.v),plus(mul(x.v,y.d),mul(x.d,y.v)),
                 plus(plus(mul(x.v,y.h),mul(x.h,y.v)),mul(2,mul(x.d,y.d)))};
}
static Jet recip(Jet x){
    I v=inv(x.v),d=minus(0,mul(v,mul(x.d,v)));
    return (Jet){v,d,minus(0,mul(v,plus(mul(x.h,v),mul(2,mul(x.d,d)))))};
}
static void experiment_row(I j,I lam){
    I rv=divi(j,4),av=divi(plus(1,mul(rv,rv)),2);
    /* dr/dt=-1/a(r), r''=-r/a^3. */
    Jet r={rv,minus(0,inv(av)),minus(0,divi(rv,mul(av,mul(av,av))))};
    Jet a=prod(r,r);
    a.v=divi(plus(1,a.v),2);a.d=divi(a.d,2);a.h=divi(a.h,2);
    Jet l=prod(r,recip(a));
    Jet b=recip(prod(a,a));
    Jet d=prod(b,b);d.v=minus(1,d.v);d.d=minus(0,d.d);d.h=minus(0,d.h);
    I h=divi(a.d,a.v),k=divi(l.d,l.v),u=divi(a.h,a.v),v=divi(l.h,l.v);
    I g0=plus(mul(h,h),mul(2,mul(h,k)));
    I gx=minus(0,plus(plus(u,v),mul(h,k)));
    I gz=minus(0,plus(mul(2,u),mul(h,h)));
    if(g0!=gx||gx!=minus(0,gz)||gx!=mul(b.v,b.v)) bad=1;
    put(P);put(j);put(lam);
    put(h);put(k);put(u);put(v);put(g0);put(gx);put(gz);
    put(d.v);put(d.d);
    /* s=r-1, dt/ds=-a. Transfer s*A, beta/s and s*(log beta)'.
       At zero compute their extensions using the simple zero. */
    I s=minus(rv,1), ds=s?divi(d.v,s):minus(0,mul(a.v,d.d));
    I sa=mul(divi(a.v,l.v),plus(divi(s,b.v),divi(minus(lam,b.v),ds)));
    Jet beta=prod(prod(r,d),b);
    I bs=mul(mul(rv,ds),b.v),ratio=divi(minus(0,mul(a.v,beta.d)),bs);
    put(sa);put(bs);put(ratio);put(mul(sa,bs));
    if(!s&&(lam-1!=mul(4,sa)||bs!=4||ratio!=1))bad=1;
    flush();
}
static int experiment(void){
    for(int i=0;i<2;i++){
        P=i?2147483647:65537;
        for(int j=1;j<=20;j++)for(I lam=1;lam<=5;lam+=2)experiment_row(j,lam);
    }
    if(bad){out("Q19D fail 1\n");return 1;}
    out("Q19D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
