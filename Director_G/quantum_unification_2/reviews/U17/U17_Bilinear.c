/* Director Codex / Vertex. U17.
 * Checks of adjoint matching and soft bounds, then a separate fixed-point
 * midpoint calculation. The rigorous running enclosures are on the host. */
static int errors;

static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,long n) {
    while (n>0) {
        long k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++errors; return; }
        s+=k; n-=k;
    }
}
static char row[220];
static int pos;
static void field(long v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }


#define LABEL(x) output("U17 " x, sizeof("U17 " x)-1)
static long mag(long x){return x<0?-x:x;}
/* m=1, M=n, q=(n-alpha)/n. r, rho', c', A_H in quarters. */
static void match(long n,long alpha,long r,long d,long c,long A) {
    long q=n-alpha, S=alpha*n*n-2*q*q;
    long V=n*n+q; /* lambda_S v times n */
    if(q*(2*V-n*n)+S-n*n*n)++errors;
    long h=r*n+d+c, bH=-r*n-d+2*c;
    long mu=n*h-r*V; /* times 4n */
    long b=4*n*n*bH-r*V*(A*n-4*q); /* times 16n^2 */
    LABEL("adjoint");field(n);field(alpha);field(A);field(S);field(mu);field(b);finish();
}
/* Upper downward velocities at all corners for Y=P=L=5.
 * Scalar mass squares and their derivatives are in units 1/53. */
static void face(int i) {
    long T=i&1?0:53,D=i&2?-19:53;
    long U=T+D-53,S=(i&4?0:53)-(i&2?15:0);
    long dT=-30*(U+2*T), dD=-48*(U+D+S);
    long dS=-126*S-10*(U+D+S);
    long a=-dT,p=-dD,w=-dS+5*dD/24;
    if((i&1?a>0:a<0)||(i&2?p>0:p<0)||(i&4?w>0:w<0))++errors;
    LABEL("face");field(i);field(a);field(p);field(w);finish();
}

#define ONE 100000000L
#define N 4096
#define NV 10
static long times(long a,long b) {
    if(mag(a)>4*ONE||mag(b)>20*ONE){++errors;return 0;}
    return a*b/ONE;
}
static void law(int kind,const long *z,long *f) {
    for(int i=0;i<NV;i++)if(mag(z[i])>2*ONE){++errors;return;}
    if(kind<2){
        long g=z[0],Y=z[1],P=z[2],L=z[3];
        f[0]=-6*times(g,g);
        f[1]=2*(9*times(Y,Y)+(24*times(Y,P)-96*times(Y,g))/5);
        f[2]=2*(3*times(P,Y)+(53*times(P,P)+21*times(P,L)-98*times(P,g))/5);
        f[3]=6*(times(L,P)+21*times(L,L)/5-10*times(L,g));
        if(kind==0)return;
        long U=z[4],D=z[5],S=z[6],T=z[7];
        long top=6*times(Y,U+2*T), mix=times(P,U+D+S);
        f[4]=top+48*mix/5;
        f[5]=48*mix/5;
        f[6]=126*times(L,S)/5+2*mix;
        f[7]=top;
        f[8]=3*times(z[8],Y)+48*times(z[8],P-g)/5;
        f[9]=2*(times(z[9],P)+21*times(z[9],L)/5-10*times(z[9],g));
    } else {
        long a=z[0],b=z[1],c=z[2],y=z[3];
        long top=times(y,z[4]+z[6]+z[7]), trace=times(a,z[8]);
        f[0]=-66*times(a,a)/5;
        f[1]=-2*times(b,b);
        f[2]=6*times(c,c);
        f[3]=2*((13*times(y,a)+80*times(y,c))/15+3*times(y,b)-6*times(y,y));
        f[4]=-6*top-3*trace/5;
        f[5]=3*trace/5;
        f[6]=-2*top-trace/5;
        f[7]=-4*top+4*trace/5;
        f[8]=-66*trace/5;
        f[9]=3*times(z[9],a)/5+3*times(z[9],b-y);
    }
}
static void integrate(long *v,long delta,int kind) {
    long f[NV]={0},mid[NV]={0},carry[NV]={0};
    long den=ONE*N;
    for(int j=0;j<N;j++){
        law(kind,v,f);
        if(errors)return;
        for(int i=0;i<NV;i++){
            if(mag(f[i])>200*ONE){++errors;return;}
            mid[i]=v[i]+delta*f[i]/(2*den);
        }
        law(kind,mid,f);
        if(errors)return;
        for(int i=0;i<NV;i++){
            if(mag(f[i])>200*ONE){++errors;return;}
            long val=delta*f[i]+carry[i];
            v[i]+=val/den;
            carry[i]=val%den;
        }
    }
}
static long root(long x) {
    if(x<=0||x>2*ONE){++errors;return 0;}
    long a=0,b=2*ONE;
    while(b>a+1){
        long mid=(a+b)/2;
        if(mid*mid<=x*ONE)a=mid; else b=mid;
    }
    return a;
}
static long printed(long v){return v>=0?(v+5000)/10000:-((-v+5000)/10000);}
static void trial(int code,long y,long p,long u,long d) {
    long g=45000000L;
    long a[NV]={g,y,p,ONE,u,d,ONE,ONE,ONE,ONE};
    integrate(a,2012335,0);
    integrate(a,-2012335,1);
    if(errors)return;
    LABEL("upper");field(code);
    for(int i=4;i<NV;i++)field(printed(a[i]));
    finish();
    long b[NV]={g,g,g,y,a[4],a[5],a[7],a[7],a[4]-a[5],ONE};
    integrate(b,14581290,2);
    if(errors||b[9]<ONE/2){++errors;return;}
    LABEL("lower");field(code);
    for(int i=4;i<8;i++)field(printed(b[i]));
    field(printed(b[9]));finish();
    long x2=(25*b[5]-121*b[4])/96;
    long x=(code==1||code==2?-1:1)*root(x2);
    long b0=-5*(b[5]+x2)/11;
    long residual=(2*x-b0)*ONE/b[9]-3*(a[6]-ONE)/(p==25000000L?2:4);
    LABEL("test");field(code);field(printed(x));field(printed(b0));
    field(printed(residual));finish();
}
void check_all(void) {
    match(8,2,3,0,4,0);
    match(31,3,6,2,3,0);
    match(256,3,3,3,-4,0);
    match(2048,4,12,-1,4,-1);
    match(10000,3,6,0,4,0);
    match(10000,3,6,0,4,1);
    for(int i=0;i<8;i++)face(i);
    trial(0,65000000,6250000,ONE,ONE);
    trial(1,55100000,25000000,ONE,ONE);
    trial(2,55200000,25000000,ONE,ONE);
    trial(3,65000000,6250000,-20934055,-16375262);
    output(errors?"U17 fail 1\n":"U17 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
