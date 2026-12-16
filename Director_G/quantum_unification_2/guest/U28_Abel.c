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
    out("U28");out(line);used=0;
}




/* Outward integer bounds for elementary Abel integrals. Unit = 10^-7.
   Positive boxes only. Each multiplication fits if both operands are
   <= 420 units and one is <= 8. Here units refers to physical values. */
#define D 10000000LL
typedef struct { I l,h; } Box;
static int bad;
static Box box(I l,I h) {
    if(l<0 || h<l || h>420*D) {bad=1; return (Box){D,D};}
    return (Box){l,h};
}
static Box num(I n) {return box(n*D,n*D);}
static Box plus(Box x,Box y) {return box(x.l+y.l,x.h+y.h);}
static Box diff(Box x,Box y) {return box(x.l-y.h,x.h-y.l);}
static Box mul(Box x,Box y) {
    if(x.h>8*D && y.h>8*D){bad=1;return num(1);}
    return box(x.l*y.l/D,(x.h*y.h+D-1)/D);
}
static Box divb(Box x,Box y) {
    if(!y.l){bad=1;return num(1);}
    return box(x.l*D/y.h,(x.h*D+y.l-1)/y.l);
}
static I root(I n) {
    I l=0,h=21*D;
    while(h-l>1) {
        I m=l+(h-l)/2;
        if(m*m<=n*D) l=m; else h=m;
    }
    return l;
}
static Box sqr(Box x) {return mul(x,x);}
static Box sqrtb(Box x) {return box(root(x.l),root(x.h)+1);}
static Box s,r,k,c0;
static Box integral(int j,int n,Box end) {
    I l=0,h=0;
    for(I i=0;i<n;++i){
        Box u=box(D*i/n,(D*(i+1)+n-1)/n),v;
        if(!j) {
            Box w=mul(s,diff(num(1),sqr(u)));
            Box p=mul(diff(r,w),plus(diff(num(1),mul(k,w)),sqr(w)));
            v=divb(c0,sqrtb(mul(p,num(28))));
        } else {
            Box w=mul(u,end),p=num(28);
            p=plus(mul(p,w),num(108));
            p=plus(mul(p,w),num(133));
            p=plus(mul(p,w),num(108));
            p=plus(mul(p,w),num(28));
            v=divb(end,sqrtb(p));
        }
        l+=v.l; h+=v.h;
    }
    return box(l/n,(h+n-1)/n);
}
static void yieldbox(Box x) {put(x.l);put(x.h);}
/* Independent point counts and two translations on the curve.
   The coordinate p denotes infinity. */
static int pts[48][3];
static int reflect(int i,int coord,int n) {
    int v=i;
    for(int j=0;j<n;j++){
        if(i==j || pts[i][coord]!=pts[j][coord]) continue;
        if(v!=i)bad=1;
        v=j;
    }
    return v;
}
static void primes(int p){
    int n=0;
    for(int X=0;X<=p;X++)for(int Z=0;Z<=p;Z++)for(int W=0;W<=p;W++){
        int a=X!=p,b=Z!=p,c=W!=p;
        int u=a?X:1,v=b?Z:1,w=c?W:1;
        int f=(5*a+2*u)*b*c+(2*a+2*u)*b*w+(4*a+u)*v*c+(7*a+4*u)*v*w;
        int g=(4*a+7*u)*b*c+(a+4*u)*b*w+(2*a+2*u)*v*c+(2*a+5*u)*v*w;
        if(f%p!=0 || g%p!=0) continue;
        if(n>=48){bad=1;return;}
        pts[n][0]=X;pts[n][1]=Z;pts[n][2]=W;n++;
    }
    if(n!=(p==11?16:10)){bad=1;return;}
    int j=0;
    put(p);put(n);
    for(int i=0;i<3;i++){
        for(int k=0;k<3;k++)put(pts[j][k]);
        if(i<2)j=reflect(reflect(j,2,n),0,n);
    }
    if(j==0 || j!=reflect(reflect(0,2,n),1,n))bad=1;
    flush();
}

static int experiment(void){
    primes(11); primes(13);
    Box e=num(1),y=sqrtb(num(7)),t=sqrtb(num(190));
    Box p=divb(plus(num(27),t),num(14));
    k=divb(diff(num(27),t),num(14));
    s=divb(diff(p,sqrtb(diff(sqr(p),num(4)))),num(2));
    r=divb(e,s);
    c0=mul(num(2),sqrtb(s));
    Box x=divb(e,diff(y,e)),z=divb(num(49),plus(num(63),mul(num(31),y)));
    put(D); yieldbox(s);yieldbox(r);yieldbox(k);yieldbox(x);yieldbox(z);flush();
    for(int n=256;n<=16384;n*=2){
        Box a=integral(0,n,e),b=integral(1,n,e);
        Box c=integral(2,n,x),d=integral(3,n,z);
        Box den=mul(num(4),plus(a,b));
        Box top=diff(plus(mul(num(2),a),mul(num(3),d)),plus(mul(num(4),b),c));
        Box phase=divb(top,den);
        put(n);yieldbox(a);yieldbox(b);yieldbox(c);yieldbox(d);
        yieldbox(den);yieldbox(top);yieldbox(phase);flush();
        if(n==16384 && (phase.l<=295000 || phase.h>=297000)) bad=1;
    }
    if(bad){out("U28 fail 1\n");return 1;}
    out("U28 fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
