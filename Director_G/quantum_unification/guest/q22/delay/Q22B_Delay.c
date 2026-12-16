/* Q22.B. Four-dimensional Hessian and central ray clock arithmetic. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[512];
static int used;
static void append(const char *s){while(*s)line[used++]=*s++;}
static void put(I x){
    char buf[24];int i=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{buf[i++]=(char)('0'+x%10);x/=10;}while(x);
    while(i)line[used++]=buf[--i];
}
static void flush(void){
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=transfer(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
    used=0;
}
typedef I Form[4][4];
static Form U[2],W,inv;
static I square(I x){return x*x;}
static I dot(Form X,Form Y){
    I sum=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
        for(int a=0;a<4;a++)for(int b=0;b<4;b++)
            sum+=X[i][j]*inv[i][a]*inv[j][b]*Y[a][b];
    return sum;
}
static I volume(Form X,Form Y){
    return X[0][1]*Y[2][3]-X[0][2]*Y[1][3]+X[0][3]*Y[1][2]
          +X[2][3]*Y[0][1]-X[1][3]*Y[0][2]+X[1][2]*Y[0][3];
}
/* Ordered species. 4 lambda per active color includes both pair orders. */
static I value(int a,int b,int sig,int lam,int star){
    I p[4]={sig,1,0,0},x[4]={0,0,0,0};
    x[a]=x[b]=1;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)W[i][j]=p[i]*x[j]-p[j]*x[i];
    I z=-dot(W,W);
    for(int i=0;i<2;i++)z+=4*lam*(square(dot(W,U[i]))+star*square(volume(W,U[i])));
    return z;
}
static void probe(int t,int loc,int lam,int error){
    /* m=1, 8 pi G=1. (x,y) = (0,0) or (log 2,0). */
    int a=t,b=loc ? 5*t/4 : t;
    U[0][0][2]=a;U[0][2][0]=-a;
    U[1][0][3]=b;U[1][3][0]=-b;
    int K=2*t*t-a*a-b*b;
    inv[0][1]=inv[1][0]=1;inv[1][1]=-K;inv[2][2]=inv[3][3]=1;
    int sig=K/2+2*lam*(a*a+b*b)+error;
    const int basis[3]={0,2,3};
    append("Q22B form");put(t);put(loc);put(lam);put(error);put(K);put(sig);
    for(int i=0;i<3;i++)for(int j=i;j<3;j++){
        int u=basis[i],v=basis[j];
        I q=value(u,v,sig,lam,1);
        if(i!=j)q-=value(u,u,sig,lam,1)+value(v,v,sig,lam,1);
        if(i!=j && q)fail=1;
        put(q);
    }
    put(value(2,2,sig,lam,0));put(value(3,3,sig,lam,0));flush();
}
static void clock_test(int n,int b,int c,int length,int lam){
    /* A=n/16. Integrate the ray in the smooth step variable q.
     * The common denominator is 256*16^2*90. */
    const int weights[5]={7,32,12,32,7};
    I unit=256*256*90,fluence=0,delta=0;
    for(int j=0;j<5;j++){
        I r=n*(16+4*b*j+c*j*j);
        I w=length*weights[j];
        fluence+=r*r*w;
        delta-=w*(4*lam*r*r);
    }
    /* v'=v+Q with Q initially zero and final Q=1-delta.
     * The ray ends at v'=1 even when the observer measures a delay. */
    I end=unit*(length+1),shift=unit-delta,v=delta+shift;
    I recv=end-v+shift,ref=end;
    I tick=(recv-v+shift-ref)/2;
    if(tick!=-delta || v!=unit || tick<0)fail=1;
    append("Q22B clock");put(n);put(b);put(c);put(length);put(lam);
    put(fluence);put(delta);put(v);put(recv);put(tick);flush();
}
void check_all(void){
    for(int t=-8;t<=8;t+=8)for(int loc=0;loc<=1;loc++)for(int l=0;l<=2;l++)
        for(int e=-1;e<=1;e++)probe(t,loc,l,e);
    for(int n=1;n<=3;n++)for(int b=-1;b<=1;b++)for(int c=-1;c<=1;c++)
        for(int d=1;d<=3;d+=2)for(int l=0;l<=2;l++)clock_test(n,b,c,d,l);
    append(fail ? "Q22B fail 1" : "Q22B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
