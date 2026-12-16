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
    out("U1");out(line);used=0;
}




/* A=1000 mu/m, B=1000 mA/m, T=10 tan(beta). Nonnegative divisions
   with directed rounding. S is an integer scale, not a species count.
   For the stated range every intermediate has magnitude < 3.3e18. */
#define S 100000000LL
static I up(I a,I b){return a/b + (a%b!=0);}
static int trial(I A,I B,I T){
    if(A<500 || B<500 || A>2000 || B>2000 || T<1 || T>100) return 1;
    I r=(A-B)*(A-B),d=(A+B)*(A+B);
    if(25*r>9*d) return 2;
    /* arctanh(z)/z = sum q^n/(2n+1), q=z^2=r/d.
       Sum n=0..24. Remaining tail at q<=9/25 is <1/S. */
    I pl=S,ph=S,lo=S,hi=S+(r!=0);
    for(I n=1;n<=24;++n){
        pl=pl*r/d;ph=up(ph*r,d);
        lo+=pl/(2*n+1);hi+=up(ph,2*n+1);
    }
    I num=4*A*B*B*S,den=1000*d;
    I l=(num/den)*lo/S,h=up(up(num,den)*hi,S);
    I f=l*20*T/(100+T*T),g=up(h*20*T,100+T*T);
    if(lo>hi || l>h || f>g || g-f>90) return 3;
    if(A==B && (f!=A*S/1000*20*T/(100+T*T) || g!=up(A*S/1000*20*T,100+T*T))) return 4;
    if((A==1000 && B==1000 && T==22) && (73*f>55*S || 73*g<55*S || f==0)) return 5;
    put(A);put(B);put(T);put(l);put(h);put(f);put(g);flush();
    return 0;
}
static int experiment(void){
    static const int cases[][3]={
        {1000,1000,22}, {999,1000,22}, {1001,1000,22},
        {500,500,22}, {500,2000,22}, {2000,500,22}, {2000,2000,22},
        {2000,2000,10}, {2000,2000,30}, {2000,2000,37}, {2000,2000,38},
        {2000,2000,50}, {500,2000,30}, {875,1120,47}, {1973,508,21}
    };
    for(unsigned n=0;n<sizeof(cases)/sizeof(cases[0]);++n){
        int e=trial(cases[n][0],cases[n][1],cases[n][2]);
        if(e) return e;
    }
    out("U1 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
