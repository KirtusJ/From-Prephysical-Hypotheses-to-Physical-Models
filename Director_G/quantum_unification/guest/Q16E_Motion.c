/* Vacuum jump check on PCP-OS, using accumulated impulse as the variable.
 * Q27 integers, b=1. This program does not integrate a wave equation. */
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
    out("Q16E");out(line);used=0;
}



static int bad;
#define Q (1LL<<27)
static I mul(I a,I b) {
    if(a>20*Q||a< -20*Q||b>20*Q||b< -20*Q){bad=1;return 0;}
    I z=a*b;
    return z<0?-((-z+Q/2)/Q):(z+Q/2)/Q;
}
static I divq(I a,I b) {
    if(a>20*Q||a< -20*Q||b<=0||b>20*Q){bad=1;return 0;}
    I z=a*Q;
    return z<0?-((-z+b/2)/b):(z+b/2)/b;
}
static I ratio(int a,int b){
    return a>=0?(a*Q+b/2)/b:-((-a*Q+b/2)/b);
}
static I sq(I a){return mul(a,a);}
static I root(I a){
    if(a<0||a>20*Q){bad=1;return 0;}
    I v=a*Q,l=0,r=5*Q;
    while(r-l>1){
        I x=(l+r)/2;
        if(x*x<=v)l=x;
        else r=x;
    }
    return v-l*l<r*r-v?l:r;
}
static I A,B,d,ea,eb;
typedef struct { I inner,outer,w1,w2; } Pair;
static Pair evaluate(I y){
    I e=divq(ea,y),f=mul(eb,y);
    I ei=divq(Q,e),fi=divq(Q,f);
    I ca=(e+ei)/2,sa=(e-ei)/2;
    I cb=(f+fi)/2,sb=(f-fi)/2;
    I c1=divq(Q-sq(A),ca+root(sq(A)+sq(sa)));
    I c2=mul(d,cb)+root(sq(B)+sq(mul(d,sb)));
    return (Pair){c1,c2,divq(mul(c1,sa),A),divq(mul(c2,mul(d,sb)),B)};
}
static int experiment(void){
    A=ratio(1,5);B=ratio(3,10);
    for(int i=12;i<=40;i+=2)for(int j=9;j<=37;j+=2){
        I w=ratio(i,100),v=ratio(-j,100);
        I u=root(Q+sq(w)),C=root(sq(u-A)-sq(w));
        I t=root(sq(C)+sq(v));d=root(sq(t-B)-sq(v));
        ea=divq(u-A+w,mul(C,u+w));
        eb=divq(mul(C,t-B+v),mul(d,t+v));
        I l=Q+Q/256,r=4*Q;
        Pair lo=evaluate(l),hi=evaluate(r);
        if(lo.inner<=lo.outer||hi.inner>=hi.outer){bad=1;break;}
        while(r-l>1){
            I x=(l+r)/2;
            Pair m=evaluate(x);
            if(m.inner>m.outer)l=x;
            else r=x;
        }
        Pair m=evaluate(r);
        if(bad||m.w1>=m.w2){bad=1;break;}
        put(i);put(j);put(d);put(r);put(m.inner);put(m.outer);put(m.w1);put(m.w2);flush();
    }
    if(bad){out("Q16E fail 1\n");return 1;}
    out("Q16E fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
