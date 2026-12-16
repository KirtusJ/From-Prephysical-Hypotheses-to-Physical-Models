/* U22. Fixed-grid outward separation and independent reduced matching checks.
   Integers denote values multiplied by 1e8 unless noted. */
typedef long long I;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;while(s[n])n++;
    while(n){
        long k=call(1,1,s,n);if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(I x){
    char b[24];int i=23;b[i]=0;int neg=x<0;
    if(neg)x=-x;
    do{b[--i]='0'+x%10;x/=10;}while(x);
    if(neg)b[--i]='-';
    b[--i]=' ';send(b+i);
}
#define FOR(i,n) for(int i=0;i<(n);i++)



#define N 100000000LL

static I ceildiv(I a,I b){
    if(a<0 || b<=0){bad=1;return 0;}
    return (a+b-1)/b;
}

static I root(I x){
    if(x<0 || x>3*N){bad=1;return 0;}
    I a=0,b=2*N;
    while(b-a>1){
        I m=(a+b)/2;
        if(m*m<=x*N)a=m;else b=m;
    }
    if(a*a>x*N || (a+1)*(a+1)<=x*N)bad=1;
    return a;
}

/* f is the upper bound on mu^2. The last two terms allow soft corrections. */
static I envelope(I B){
    return B-N+ceildiv(169*(51*(3*N-B)+47*13300000)+200LL*(25*25000+169*100000),144*200);
}

/* B in [i,i+1]/200, lambda_Sigma in [j,j+1]/200.
   The cubic power of p uses lower rounding and both negative powers use
   upper rounding. All numerator and denominator arguments are positive. */
static I margin(int i,int j){
    I p=925LL*j*j;
    I hi=ceildiv(p*p,N);
    I cubic=p*(p*p/N)/N;
    I quartic=ceildiv(hi*hi,N);
    I t=p-ceildiv(hi,2)+cubic/6-ceildiv(quartic,24);
    I A=i*(N/200),B=A+N/200;
    I z=root(A*100/74);
    I d=5*A/24+3*t/4-11000;
    I left=(3*z*d)/((j+1)*(N/200));
    I f=envelope(B);
    I right=ceildiv(100*(ceildiv(20035*(root(f)+1),10000)
                      -(N-B-640000+f)*10/29),103);
    if(f<N/4 || f>=N || d<=0 || right<=0)bad=1;
    return left-right;
}

static void separate(void){
    if(envelope(89*(N/200))>=N/4)bad=1;
    int count=0;
    for(int g=89;g<240;g+=10){
        int i0=0,j0=0;
        I least=20*N;
        for(int i=g;i<g+10 && i<240;i++){
            for(int j=20;j<300;j++){
                I v=margin(i,j);
                ++count;
                if(v<least){least=v;i0=i;j0=j;}
            }
        }
        if(least<560000)bad=1;
        send("U22 1");put(g);put(i0);put(j0);put(least/10000);send("\n");
    }
    if(count!=42280)bad=1;
}

static I mul(I a,I b){return a*b/N;}
static I divr(I a,I b){if(!b){bad=1;return 0;}return a*N/b;}
static I coarse(I a){return (a+(a<0?-5000:5000))/10000;}
static I mag(I a){return a<0?-a:a;}

/* m in PeV, t, mu, mA, u, d, g2^2, wino running factor, G,
   R, Z, S_X, A_H, A_Sigma, Delta B, r, rho. A4 and ENO alternate. */
static const I data[6][17]={
    {57867811,276552406,52730409,121402302,-10762514,102537783,38494963,117223295,
     44306510,104723736,100950786,76950040,0,0,0,241642378,0},
    {55948752,277972171,52571742,121255152,-10790099,102542457,38506242,117108124,
     44332112,104751807,100970069,77700646,244412,379507,-337009,246341570,0},
    {265609529,232334548,-53037622,93258542,-14536200,45247969,38024728,122512255,
     43233984,103885270,81608881,45985021,0,0,0,303120569,121000000},
    {222423908,236695373,-52707932,92782920,-14742701,45266881,38081683,121887812,
     43359507,103981940,81585785,45131714,177728,297494,-293610,300011648,121000000},
    {400396957,220226958,-57597096,108500860,-13050402,64426258,37869039,123965351,
     42914963,103640201,106538638,41615430,0,0,0,34736842,54500000},
    {308734905,225735470,-58159817,108413293,-14543956,64427091,37948614,123043517,
     43091799,103777884,106594616,41639242,234242,327293,-290430,34736842,54500000}
};

static void match(int i){
    const I *v=data[i];
    I t=v[1],mu=v[2],z=mul(mu,mu),y=mul(v[3],v[3]);
    I w=N+mul(t,t),b=-divr(mul(t,y),w);
    I m1=v[4]+z-divr(y,w),m2=v[5]+z-y+divr(y,w);
    I a=N+v[13]/3;
    I B=2*N+v[12]-v[13]/3+v[14];
    I rho=divr(mul(v[15],mul(a,a)-v[11])-divr(mul(B,mu)+b,v[9]),3*v[10]);
    I c=divr(y-z,y+z),p=c,s=0;
    if(c<0 || c>7*N/10)bad=1;
    for(int j=1;j<=61;j+=2){
        s+=p/j;
        p=mul(p,mul(c,c));
    }
    I L=divr(mul(mul(2*mu,t),mul(y,2*s)),mul(w,y-z));
    I k=N;
    /* 1000 / (16 pi^2) rounded to the same grid. */
    const I loop=633257398;
    if(i&1)k+=18*mul(loop,v[8])/1000+10*v[13]/3;
    I factor=mul(mul(mul(loop,v[0]),v[6]),v[7]);
    I raw=mul(k+L,divr(factor,v[7]));
    I step=mul(k+L,factor);
    if(mag(m1)>30 || mag(m2)>30 || mag(rho-v[16])>50 ||
       mag(step-280000000)>2000 || (L<0)!=(mu<0))bad=1;
    send("U22 2");put(i);
    put(v[0]);put(v[1]);put(v[2]);put(v[3]);
    put(coarse(rho));put(coarse(L));put(coarse(k));
    put(coarse(raw));put(coarse(step));put(coarse(mul(L,factor)));send("\n");
}

void check_all(void){
    separate();
    FOR(i,6)match(i);
    send(bad?"U22 fail 1\n":"U22 fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
