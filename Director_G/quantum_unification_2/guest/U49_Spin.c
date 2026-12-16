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
    out("U49");out(line);used=0;
}




/* Symmetric tensor power. Both projections in the scattering plane.
   Quadratic weights eliminate all common phase and square roots. */
#define LIMIT 128
static I fac[2*LIMIT+2], inv[2*LIMIT+2], mod;
static I power(I b,I n){
    I t=1;
    for(; n; n>>=1){ if(n&1)t=t*b%mod; b=b*b%mod; }
    return t;
}
static I choose(int a,int b){
    return fac[a]*inv[b]%mod*inv[a-b]%mod;
}
static I integral(int a,int b){
    return fac[a]*fac[b]%mod*inv[a+b+1]%mod;
}
static I pair(int j,int k,int state){
    I t=0;
    for(int m=0;m<=j-4;++m){
        I c=choose(j+4,4+k+m)*choose(j-4,m)%mod;
        int u=2+m, v=j-2-m;
        if(state==0){ u+=1+k; v+=1-k; }
        if(state==2){ u+=2+k; v+=2-k; }
        t=(t+((m&1)?-c:c)*integral(u,v))%mod;
    }
    I q=choose(2*j,j+4)*power(choose(2*j,j-k),mod-2)%mod;
    return t*t%mod*q%mod;
}
static int experiment(void){
    for(int r=0;r<2;++r){
        mod=r?1000033:1000003;
        fac[0]=inv[0]=1;
        for(int i=1;i<=2*LIMIT+1;i++){
            fac[i]=i*fac[i-1]%mod;
            inv[i]=power(fac[i],mod-2);
            if(inv[i]*fac[i]%mod!=1) return 1;
        }
        for(int k=0;k<=2;k++){
            I cumul=0,h=0;
            for(int j=4;j<=LIMIT;j++){
                I w=pair(j,k,0);
                I contact=pair(j,k,2);
                if((j>4 && contact) || (j==4 && !contact)) return 2;
                if(k==0 && (j&1) && w) return 3;
                cumul=(cumul+(2*j+1)*w)%mod;
                h=(53*h+w)%mod;
                if(j<=7 || j==11 || j==25 || j==64 || j==LIMIT){
                    put(mod);put(j);put(k);put(w);put(cumul);put(h);put(contact);flush();
                }
            }
        }
    }
    out("U49 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
