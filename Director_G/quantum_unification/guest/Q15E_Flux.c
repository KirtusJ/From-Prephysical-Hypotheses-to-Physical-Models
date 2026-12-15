/* Curvature contractions on null pairs and a fixed point integral on the time axis. */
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
    out("Q15E");out(line);used=0;
}


static int bad;

/* Signed frequency covectors. Each row has k0^2=|k|^2. */
static const int rays[][4]={
 {1,1,0,0},{1,0,1,0},{1,0,0,1},{1,-1,0,0},{1,0,-1,0},{1,0,0,-1},
 {3,1,2,2},{3,-1,2,2},{3,1,-2,2},{3,-1,-2,2},
 {3,1,2,-2},{3,-1,2,-2},{3,1,-2,-2},{3,-1,-2,-2}};
static const int metric[4]={1,-1,-1,-1};

static void curv(int i,int j,int t) {
    int p[4],k[4],l[4],q=0,U[4][4],div[3]={0,0,0};
    for(int a=0;a<4;a++){
        k[a]=rays[i][a];l[a]=t*rays[j][a];
        p[a]=k[a]+l[a];
        q+=p[a]*p[a]*metric[a];
    }
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)
        U[a][b]=k[a]*l[b]-l[a]*k[b];
    int spatial[3]={U[2][3],U[3][1],U[1][2]};
    int total=0,trace=0,code=0,zero=0;
    for(int a=0;a<4;a++)for(int b=0;b<4;b++){
        int R=0;
        for(int c=0;c<4;c++){
            R+=metric[c]*U[c][a]*U[c][b];
            zero|=p[c]*U[a][b]+p[a]*U[b][c]+p[b]*U[c][a];
        }
        if(2*R!=-q*(k[a]*l[b]+k[b]*l[a]))bad=1;
        if(a==b)trace+=metric[a]*R;
        code+=(1+5*a+7*b+a*b)*R;
        if(a<b)total+=U[a][b]*U[a][b];
    }
    int tr=0;
    for(int a=0;a<3;a++){
        tr+=spatial[a]*spatial[a];
        for(int b=0;b<3;b++)div[b]+=p[a+1]*spatial[a]*spatial[b];
    }
    int mag=q>=0?q:-q;
    int bound=2*k[0]*t*l[0]*mag;
    if(zero || div[0] || div[1] || div[2] || total>bound ||
       (i==j ? q!=0 || total!=0 : q==0))bad=1;
    put(1);put(i);put(j);put(t);put(q);put(trace);put(code);put(tr);put(total);flush();
}

/* Q40 signed arithmetic. Wide products below use no floating instructions.
   13 separate powers of the same positive integrand are accumulated. */
typedef __int128 Wide;
#define Q (1LL<<40)
#define FPI 3454217652358LL
#define FINV 349985421095LL
static I mul(I a,I b) {
    Wide h=(Wide)a*b;
    return h>=0 ? (I)((h+Q/2)>>40) : -(I)((-h+Q/2)>>40);
}
static I si(int k,int J) {
    k%=2*J;
    int sign=1;
    if(k>J){ k-=J; sign=-1; }
    if(k>J/2)k=J-k;
    I x=(FPI*k+J/2)/J,xx=mul(x,x),u=x,s=x;
    for(int m=1;m<=10;m++){
        int den=2*m*(2*m+1);
        u=(mul(u,xx)+den/2)/den;
        if(m&1)s-=u;else s+=u;
    }
    return sign*s;
}
static I pw(I r,int e) {
    I z=Q;
    while(e){if(e&1) z=mul(z,r); r=mul(r,r);e>>=1;}
    return z;
}
static I scaled(I a,I b) {
    if(b<=0 || b>100000000000000000LL){bad=1;return 0;}
    if(a<0)return -scaled(-a,b);
    I x=a/b, rem=a%b;
    for(int k=0;k<6;k++) {
        rem*=10;
        x=10*x+rem/b;
        rem%=b;
    }
    return x+(2*rem>=b);
}
static const int ns[]={12,16,20,24,32,48,64,96,128,192,256,384,512};
static void quadrature(int J){
    I D[13],E[13],R[13],M[13];
    for(int i=0;i<13;i++)D[i]=E[i]=R[i]=M[i]=0;
    for(int k=1;k<8*J;k++){
        I u=(FPI*k+J/2)/J,s=si(k,J),cs=si(k+J/2,J);
        I w=(mul(mul(s,s),FINV)*J*11+4*k)/(8*k);
        I cube=mul(u,mul(u,u));
        if(w<0 || w>Q){bad=1;return;}
        for(int i=0;i<13;i++){
            I val=mul(cube,pw(w,ns[i]));
            D[i]+=val;
            E[i]+=mul(val,u);
            R[i]+=mul(val,cs);
            M[i]+=mul(val,s);
        }
    }
    for(int i=0;i<13;i++){
        put(2);put(J);put(ns[i]);put(scaled(E[i],D[i]));
        put(scaled(R[i],D[i]));put(scaled(M[i],D[i]));flush();
    }
}

static int experiment(void) {
    for(int i=0;i<14;i++)for(int j=0;j<14;j++)
        for(int t=-1;t<=1;t+=2)curv(i,j,t);
    quadrature(512);
    quadrature(1024);
    if(bad){out("Q15E fail 1\n");return 1;}
    out("Q15E fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
