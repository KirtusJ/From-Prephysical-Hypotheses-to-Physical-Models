/* PCP-OS, Q17.C. Compute a finite Galerkin propagator in (Dq,p) with
 * Q50 integers. Time starts at 2^-11, then doubles by matrix squaring. */
typedef long long I;
typedef __int128 W;
#define Q (1LL<<50)
#define PI 3537118876014220LL
#define INVPI 358385071201416LL
enum { N=64, M=1024 };
static int bad;

static long call(long id,long fd,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;
    while(s[n]) n++;
    while(n>0){
        long w=call(1,1,s,n);
        if(w<=0){bad=1;return;}
        s+=w; n-=w;
    }
}
static void number(I x){
    char s[26];int k=25;
    s[k]=0;
    if(x<0){bad=1;return;}
    do{s[--k]=(char)('0'+x%10); x/=10;}while(x);
    s[--k]=' ';
    send(s+k);
}
static I divi(I x,I n){return x<0?-((-x+n/2)/n):(x+n/2)/n;}
static I rescale(W x){
    W y=x<0?-((-x+Q/2)>>50):((x+Q/2)>>50);
    if(y>1024*Q||y< -1024*Q){bad=1;return 0;}
    return (I)y;
}
static I mul(I x,I y){return rescale((W)x*y);}
static I potential(int j,int a4){
    /* A/L=a4/4 and x=(j+1/2)/M. Binary division of M^2 by d^2. */
    I d=2*j+1+a4*M/2, b=d*d, r=M*M, z=r/b;
    r%=b;
    for(int k=0;k<50;k++){
        z*=2; r*=2;
        if(r>=b){r-=b;z++;}
    }
    return z+(2*r>=b);
}
static I cosine(int j){
    int k=2*j+1, sign=1;
    if(k>M){k=2*M-k;sign=-1;}
    I x=divi(PI*k,2*M), u=mul(x,x), t=Q;
    for(int n=12;n>0;n--)t=Q-divi(mul(u,t),2*n*(2*n-1));
    return sign*t;
}
static I c[2*N+1];
static void moments(int a4){
    for(int k=0;k<=2*N;k++)c[k]=0;
    for(int j=0;j<M;j++){
        I v=potential(j,a4), co=cosine(j), x=Q, y=co;
        for(int k=0;k<=2*N;k++){
            if(x>2*Q || x< -2*Q){bad=1;return;}
            c[k]+=mul(v,x);
            I z=2*mul(co,y)-x;
            x=y; y=z;
        }
    }
    for(int k=0;k<=2*N;k++)c[k]=divi(c[k],M);
}
typedef I Matrix[2*N][2*N];
static Matrix step,flow,temp;
static void update(int size,int degree){
    /* Taylor in Horner form if degree>0. Otherwise square the flow. */
    for(int i=0;i<size;i++)for(int j=0;j<size;j++){
        W w=0;
        for(int k=0;k<size;k++)
            w+=(W)(degree?step[i][k]:flow[i][k])*flow[k][j];
        I v=rescale(w);
        if(degree)v=divi(v,degree)+(i==j?Q:0);
        if(v>4*Q||v< -4*Q){bad=1;return;}
        temp[i][j]=v;
    }
    for(int i=0;i<size;i++)for(int j=0;j<size;j++)flow[i][j]=temp[i][j];
}
static void record(int a4,int size,int twice){
    W total=0, diagonal=0, adjacent=0, shell=0;
    for(int i=0;i<size;i++)for(int j=0;j<size;j++){
        I x=flow[i][j]-flow[size+i][size+j];
        I y=flow[size+i][j]+flow[i][size+j];
        if(x>Q/2||x< -Q/2||y>Q/2||y< -Q/2){bad=1;return;}
        /* 2 sqrt(n/m) beta_nm = x+i y. Sum n^2 m times the modulus squared.
         * At N=64, sum n^2 sum m times Q^2/2 fits signed 128 bits. */
        W z=((W)x*x+(W)y*y)*(i+1)*(i+1)*(j+1);
        total+=z;
        if(i==j)diagonal+=z;
        if(i==j+1||j==i+1)adjacent+=z;
        if(i>=size/2)shell+=z;
    }
    if(total<=0||shell<=0||diagonal+adjacent>total){bad=1;return;}
    send("Q17C"); number(a4); number(size); number(twice);
    number(rescale(total>>2)); number(rescale(diagonal>>2));
    number(rescale(adjacent>>2)); number(rescale(shell>>2)); send("\n");
}
static void experiment(int a4,int size){
    for(int i=0;i<2*size;i++)for(int j=0;j<2*size;j++){
        flow[i][j]=i==j?Q:0;
        step[i][j]=0;
    }
    for(int i=0;i<size;i++)for(int j=0;j<size;j++){
        I u=c[i>j?i-j:j-i]-c[i+j+2], d=i==j?(j+1)*PI:0;
        step[i][size+j]=divi(d,2048);
        step[size+i][j]=divi(divi(mul(u,INVPI),j+1)-d,2048);
    }
    for(int k=10;k>=1&&!bad;k--)update(2*size,k);
    for(int k=1;k<=12&&!bad;k++){
        update(2*size,0);
        if(k>=10&&!bad)record(a4,size,1<<(k-10));
    }
}
void check_all(void){
    for(int a4=1;a4<=4&&!bad;a4*=4){
        moments(a4);
        for(int size=4;size<=N&&!bad;size*=2)experiment(a4,size);
    }
    send(bad?"Q17C fail 1\n":"Q17C fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
