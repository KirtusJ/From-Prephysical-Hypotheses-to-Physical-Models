/* PCP-OS. One output mode, exact dyadic intervals for all input modes.
 * Unsigned Q59 long division. All arguments of ratio have d < 2^63
 * and n/d < 16. Sums omit the alpha resonance at m=2 (restored on host). */
typedef unsigned long long U;
typedef unsigned __int128 W;
#define Q (1ULL<<59)
#define PI2 5689439577989151081ULL
enum { K=16384 };
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;
    while(s[n])++n;
    while(n>0){
        long k=call(1,1,s,n);
        if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(U v){
    char s[24]; int j=23; s[j]=0;
    do{s[--j]='0'+v%10;v/=10;}while(v);
    s[--j]=' ';send(s+j);
}
static U ratio(U n,U d){
    if(!d||d>=(1ULL<<63)||n/d>=16){bad=1;return 0;}
    U r=n%d,v=n/d;
    for(int j=0;j<59;j++){
        r*=2;v*=2;
        if(r>=d){r-=d;v++;}
    }
    return v;
}
static W sq(U x){return (W)x*x;}
static U root(U x){
    U a=0,b=2*Q;
    while(a+1<b){
        U m=(a+b)/2;
        if(sq(m)<=(W)x*Q)a=m;else b=m;
    }
    return a;
}
static void bound(U n,U abs_m){
    /* The remaining pi^2-scaled N and M tails are both positive
     * and within 1/1024 relative to 4/(9 K^2). */
    U lo=953505109,hi=955369245;
    if(n>=Q||abs_m>=Q||abs_m<=hi+K||n<K){bad=1;return;}
    U nl=ratio(n-K+lo,PI2+1),nu=ratio(n+K+hi,PI2)+1;
    U ml=ratio(abs_m-K-hi,PI2+1),mu=ratio(abs_m+K-lo,PI2)+1;
    U dl=(U)((sq(Q+nl)-sq(mu))>>59);
    U du=(U)((sq(Q+nu)-sq(ml))>>59)+1;
    U pl=root(ratio(Q,du)),pu=root(ratio(Q,dl)+1)+1;
    if(dl<=Q||pu<=pl||pu-pl>=Q/1000000000000ULL){bad=1;return;}
    send("Q17G enclosure");put(nl);put(nu);put(ml);put(mu);put(pl);put(pu);send("\n");
}
void check_all(void){
    U n=0,a=0,abs_m=0;
    for(U j=1;j<=K;j++){
        U w=j%2?2:(j%4?0:4);
        if(w){
            U den_b=(2+j)*(2+3*j);
            U den_a=j==1?1:(j-2)*(3*j-2);
            U x=4*j*w;
            n+=ratio(x,den_b*den_b);
            a+=ratio(x,den_a*den_a);
            U t=ratio(x,den_b*den_a);
            if(j==1)abs_m=t;
            else if(t>=abs_m){bad=1;break;}
            else abs_m-=t;
        }
        if((j&(j-1))==0||j==3){
            send("Q17G partial");put(j);put(n);put(abs_m);put(a);send("\n");
        }
    }
    if(!bad)bound(n,abs_m);
    send(bad?"Q17G fail 1\n":"Q17G fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
