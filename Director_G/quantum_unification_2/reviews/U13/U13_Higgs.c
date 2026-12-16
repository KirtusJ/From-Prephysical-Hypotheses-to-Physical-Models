/* U13. Rational comparison for top evolution, fixed point Higgs boundary tests. */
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


/* Forward comparison. Step ds=1/10000, C floor in millionths,
   E ceiling in 1e-8. No floating point or transcendental library. */
static I up(I a,I b){return (a+b-1)/b;}
static void bound(int n,int cap,int h,int t,int extra){
    I e=100000000,sum=0;
    FOR(j,n){
        I c=13000000LL*22000000/(15*(100000000LL-618*22*j))
           +3000000LL*36000000/(100000000LL-52*36*j)
           +16000000LL*60000000/(3*(100000000LL+332*60*(j+1)))-extra;
        if(c<=0||c>=6000000)bad=1;
        sum+=e;
        e=up(e*10000000000LL,10000000000LL+c);
    }
    I z=up(6*sum*cap+10000*e,1000*cap);
    I floor=1000000000LL*10000*t*t/((100+t*t)*h*h);
    if(z>=floor)bad=1;
    send("U13 0");put(n);put(cap);put(h);put(t);put(extra);
    put(e);put(sum);put(z);put(floor);send("\n");
}
/* Time to cross the perturbative cut. Lower bound on du/ds at left
   endpoints j/256, integrate reciprocal through u=13 by rectangles. */
static void crossing(void){
    I sum=0,prev=0;
    for(I j=400;j<13*256;j++){
        I den=j*(6*15700*256*j-671LL*157*65536-2200*j*j);
        if(den<=prev)bad=1;
        prev=den;
        sum+=up(15700LL*65536*1000000000LL,den);
    }
    if(sum>=201000000)bad=1;
    send("U13 1");put(400);put(13*256);put(sum);send("\n");
}

/* Rounded local x,y,z,h,lambda in 1e-8 at the six scalar scales.
   The host integrates the EFT. This guest tests the nonlinear threshold
   at these boundaries in a second, algebraically reduced implementation. */
#define U 100000000LL
static const I rows[][5]={
 {23086295,39546169,82599828,49977541,4983737},
 {23200401,39298521,80153602,48736196,4689105},
 {23442444,38790568,75489848,46319388,4119516},
 {23749292,38178577,70424307,43618190,3490136},
 {24078963,37557917,65812880,41087936,2909248},
 {24450753,36899929,61414316,38608699,2350682}
};
static I mul(I a,I b){return a*b/U;}
static I gap(int i,I t){
    I loop=633257,b=3*rows[i][0]/5,w=rows[i][1],z=rows[i][2],h=rows[i][3],g=w+b;
    I u=1000000*U/(t*t),d=(u-U)*U/(u+U),r=mul(d,d),g2=mul(g,g),w2=mul(w,w);
    I tree=mul(g,r)/8;
    I c=-mul(b,b)/4-mul(w,b)/2-3*w2/4+mul(w2,r)/6;
    I H=-3*mul(mul(g2,r),U-r)/4;
    I E=-mul(U-r,g2+2*w2)/2-mul(tree,b+3*w);
    I s=mul(mul(mul(h,h),u),6*U-u/2)+mul(mul(mul(g,h),u),mul(d,3*U-d))/4;
    I a=mul(mul(z,mul(h,h)),3*U-2*u+mul(u,u)/6);
    I qcd=-4*mul(loop,mul(loop,a));
    return rows[i][4]-tree-mul(loop,c+H+E+s)/2-qcd;
}
static I solve(int i,int lo,int hi){
    int sign=gap(i,lo)>0?1:-1;
    if(gap(i,hi)*sign>=0)bad=1;
    while(hi>lo+1){
        int a=(lo+hi)/2;
        if(gap(i,a)*sign>0)lo=a;else hi=a;
    }
    return lo;
}
static void fit(int i){
    static const int test[]={2000,2200,2500,3000,4000,5000};
    send("U13 2");put(i);
    FOR(j,5)put(rows[i][j]);
    put(solve(i,1000,6000));put(solve(i,400,600));
    FOR(j,6){
        I d=gap(i,test[j]);
        put((d+(d<0?-500:500))/1000);
    }
    send("\n");
}
void check_all(void){
    bound(3310,12,72,12,90000);
    bound(3020,12,67,10,90000);
    bound(3310,1,72,20,590000);
    crossing();
    FOR(i,6)fit(i);
    send(bad?"U13 fail 1\n":"U13 fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
