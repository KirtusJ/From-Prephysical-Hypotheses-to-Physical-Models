/* PCP-OS Q17.I. Exact integer sums over n+m for the weak-deformation
 * variance and a translated two-site phase control. Units 2^-54. */
typedef long long I;
typedef __int128 W;
#define Q (1LL<<54)
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    int n=0;while(s[n])++n;
    while(n>0){
        long k=call(1,1,s,n);
        if(k<=0){bad=1;return;}
        s+=k;n-=(int)k;
    }
}
static void put(I x){
    char str[24];int j=23;str[j]=0;
    if(x<0){bad=1;return;}
    do{str[--j]='0'+x%10;x/=10;}while(x);
    str[--j]=' ';send(str+j);
}
static I fraction(W x,W y){
    if(x<0||x>=y||y>((W)1<<104)){bad=1;return 0;}
    I q=0;
    for(int i=0;i<54;i++){
        x*=2;q*=2;
        if(x>=y){x-=y;++q;}
    }
    return q;
}
static I p2(I t){return t*(t+1)*(2*t+1)/6;}
static I p3(I t){I u=t*(t+1)/2;return u*u;}
static I p4(I t){return t*(t+1)*(2*t+1)/30*(3*t*t+3*t-1)
    + (t*(t+1)*(2*t+1)%30)*(3*t*t+3*t-1)/30;}
static W first(I s,I n){return 4*((W)s*p3(n)-p4(n));}
static W second(I s,I n){return 4*((W)s*s*p2(n)-2*(W)s*p3(n)+p4(n));}
static void variance(I k){
    I all=0,square=0,anomalous=0;
    for(I s=3;s<=64*k;s+=2){
        W t=(W)s*s*s,den=t*t;
        I hi=s<=k?s-1:k;
        all+=fraction(first(s,hi),den);
        if(s<=2*k){
            I low=s>k?s-k-1:0;
            square+=fraction(first(s,hi)-first(s,low),den);
            anomalous+=fraction(second(s,hi)-second(s,low),den);
        }
    }
    if(all<=square||anomalous<=0)bad=1;
    send("Q17I weak");put(k);put(all);put(square);put(anomalous);send("\n");
}
static W cube(I x){return (W)x*x*x;}
static void phase(I n){
    W power=0,neighbor=0;
    I prev=0;
    for(I m=1;m<=64*n;m++){
        I a=fraction(8*m,cube(2*n+m));
        I b=fraction(8*m,cube(2*n+3*m));
        I x=(n+m)%2?a+b:a-b;
        power+=(W)x*x;neighbor+=(W)x*prev;
        prev=x;
    }
    if(neighbor<=0||neighbor>=power){bad=1;return;}
    send("Q17I phase");put(n);
    put((I)(((2*power-neighbor)*cube(n))>>55));
    put((I)(((2*power+neighbor)*cube(n))>>55));
    send("\n");
}
void check_all(void){
    for(int k=4;k<=2048;k*=2)variance(k);
    for(int n=4;n<=1024;n*=2)phase(n);
    send(bad?"Q17I fail 1\n":"Q17I fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
