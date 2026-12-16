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
    out("U70");out(line);used=0;
}




/* U70. An independent positive-product lower bound on exp(15 Phi_sf).
   f ranges through 203 closed bins of width .001. Units here are .001.
   All factors are positive. Products before division are below 10^18. */
static const I q=100000000;
static I mul(I x,I y){return (x*y)/q;}
static I phi(I n,I d){
    I n1=((n+d)*q)/(2*d), n2=((n+d)*q)/(2*n);
    I a=mul(n1,n1);
    for(int j=0;j<5;j++) a=mul(a,n2);
    return a;
}
static int experiment(void){
    for(I f=-73;f<=129;f++){
        I n=3000-2*f,d=3000+3*f;
        I t=(240>=5*f)?320:1440;
        I k=3*t+240-2*f,l=3*t+3*f;
        if(n<=0||d<=0||k<=0||l<=0||2*n>=5*d||2*k>=5*l) return 2;
        I a=phi(n,d), b=phi(k,l), u=f+1;
        I c=((6000-3*u)*q)/(6000+2*u);
        I p=mul(mul(a,a),b);
        for(int j=0;j<9;j++) p=mul(p,c);
        put(f); put(a); put(b); put(c); put(p); flush();
        if(p<=67000000) return 1;
    }
    out("U70 fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
