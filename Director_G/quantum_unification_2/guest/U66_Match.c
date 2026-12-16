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
    out("U66");out(line);used=0;
}




/* Local fixed-point check only. All inputs are centers rounded on grid 10^-8.
   m in PeV, X/10^16, squares of gauge and Yukawa couplings.
   Implements the three raw heavy shifts at X, then both signed wino terms. */
#define Q 100000000LL
static const I a[4][15]={
    {2427484961,190047283,-65423568,125157000,24747022,37297541,59297153,47194296,51728524,64272868,41314890,41535584,41661683,130491475,100000000},
    {2572243960,189320920,-67848048,129979098,24764186,37274484,59123305,47126992,51419201,64237956,41270060,41490463,41616526,130705204,103681079},
    {2956032507,187456461,-74194293,142333318,24805447,37219028,58709330,46985592,50678684,64154139,41162532,41382239,41508214,131219369,113312564},
    {2940903213,182084730,-70533598,141317135,24805441,37227115,58545601,48075881,49563504,64156622,41135835,41385443,41435543,131200203,113247535}
};
static I mul(I x,I y){return (x*y)/Q;}
static I ratio(I x,I y){return (x*Q)/y;}
static I mag(I x){return x<0?-x:x;}
static I lnq(I x) {
    I w=ratio(x-Q,x+Q),s=0,v=w;
    for(int i=1;i<=75;i+=2){s+=v/i;v=mul(mul(v,w),w);}
    return 2*s;
}
static int test(int k) {
    const I *p=a[k];
    const I m=p[0],t=p[1],u=p[2],ma=p[3],x=p[4],y=p[5],z=p[6],Y=p[7];
    const I X=p[8],g=p[9],r=p[13],k2=p[14],h=k==3?48000000:68000000,l=108000000;
    const I pi2=986960440LL;
    I logh=lnq(ratio(g,h)),logs=lnq(ratio(g,l)),inv=ratio(Q,mul(g,g));
    I sh[3]={2*logh/5,2*logs,logh+3*logs};
    int bad=0;
    for(int j=0;j<3;j++){
        I dr=ratio(Q,p[j+10])-inv-ratio(sh[j],8*pi2);
        put(k);put(j);put(dr);put(sh[j]);flush();
        bad|=mag(dr)>40;
    }
    I v=ratio(mul(u,u),mul(ma,ma));
    I L=mul(mul(u,ratio(2*t,Q+mul(t,t))),ratio(lnq(v),v-Q));
    I beta=ratio(9*x/5+25*y+24*z-6*Y,16*pi2);
    I coeff=k>=2?Q+beta:k2;
    I w=mul(mul(mul(m,y),r),coeff+L);
    /* GeV = (m/PeV)*1e6*.../(16*pi^2).
       Here w carries Q and the last division is performed at the end. */
    I wgev100=(w*Q)/(16*pi2);
    I HC=mul(X,ratio(h,g)),Sigma=mul(X,ratio(l,g));
    put(k);put(3);put(L);put(beta);put(wgev100);put(HC);put(Sigma);flush();
    bad|=mag(wgev100-280000)>10 || mag(coeff-k2)>3;
    /* Adverse controls. Wrong sign in L, or sign reversals in either
       nontrivial weak adjoint or hypercharge matching logarithm. */
    I other=k2-L;
    I hfail=mag(ratio(Q,p[10])-inv+ratio(sh[0],8*pi2));
    I sfail=mag(ratio(Q,p[11])-inv+ratio(sh[1],8*pi2));
    put(k);put(4);put(other);put(hfail);put(sfail);flush();
    bad|=other<18*Q/10||hfail<10000||sfail<100000;
    return bad;
}
static int experiment(void) {
    int bad=0;
    for(int i=0;i<4;i++) bad|=test(i);
    out(bad?"U66 fail 1\n":"U66 fail 0\n");
    return bad;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
