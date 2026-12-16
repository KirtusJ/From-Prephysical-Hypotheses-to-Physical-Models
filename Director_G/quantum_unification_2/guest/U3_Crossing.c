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
    out("U3");out(line);used=0;
}




/* Rounded midpoint control at two step counts. This is deliberately NOT
   the validated Taylor method. It probes signs well away from degeneracy.
   Time above 1 TeV is log(mu / TeV)/(2 pi). Units are 10^-9. */
#define S 1000000000LL
#define D 79577472LL
#define LENGTH 381149346LL
static I roundq(I p,I q){return (p+(p<0 ? -(q/2) : q/2))/q;}
static I times(I a,I b){return roundq(a*b,S);}
static const I beta[3][3]={{123,-95,-210},{198,30,-90},{210,30,-60}}; /* x30 */
static const I B[3][3][3]={
    {{597,405,1320},{135,875,1800},{165,675,-3900}},
    {{1194,810,2640},{270,3750,3600},{330,1350,2100}},
    {{1210,810,2960},{270,3750,3600},{370,1350,3800}}}; /* x150 */
static const I top[2][3]={{17,15,20},{52,60,40}}; /* x10 */
static const I coeff[2][3]={{51,135,480},{52,180,320}}; /* x60 */
static int map(const I a[4],I f[4],int law){
    if(a[3]<0 || a[3]>2*S) return 1;
    I r[3],q=0;
    int hi=law!=0;
    for(int i=0;i<3;i++){
        if(a[i]<7*S || a[i]>65*S) return 2;
        r[i]=roundq(S*S,a[i]);
        q+=coeff[hi][i]*r[i];
    }
    I u=times(a[3],D);
    for(int i=0;i<3;i++){
        I t=0;
        for(int j=0;j<3;j++) t+=B[law][i][j]*r[j];
        f[i]=-roundq(beta[law][i]*S,30)-times(roundq(t,150),D)
             +roundq(top[hi][i]*times(u,D),10);
    }
    f[3]=times(a[3],roundq((hi ? 12 : 9)*u,2)-roundq(q,60));
    for(int i=0;i<4;i++) if(f[i]<-8*S || f[i]>8*S) return 3;
    return 0;
}
static int step(I a[4],I n,int law){
    I u[4],w[4],v[4];
    if(map(a,u,law)) return 1;
    for(int i=0;i<4;i++)
        w[i]=a[i]+roundq(law ? u[i] : times(u[i],LENGTH),2*n);
    if(map(w,v,law)) return 2;
    for(int i=0;i<4;i++)
        a[i]+=roundq(law ? v[i] : times(v[i],LENGTH),n);
    return 0;
}
static int sample(I n,int id,I e,I s,I g,I top0,int scheme,int law,int sign){
    I a[4]={roundq(3*e*(1000000-s),5),e*s,roundq(1000000*S,g),1000*top0*top0};
    for(I p=0;p<n/4;p++) if(step(a,n/4,0)) return 1;
    if(scheme){a[1]-=53051648;a[2]-=D;}
    a[3]=roundq(26*a[3],25);
    for(I p=0;p<5*n;p++){
        I X=a[0]-a[1],F=a[1]-a[2];
        if(X<=0 || step(a,n,law)) return 2;
        I u=a[0]-a[1],v=a[1]-a[2];
        if(u>0)continue;
        if(X> S/10 || v-F>S/10 || F-v>S/10) return 3;
        I r=roundq(S*X,X-u);
        I x=roundq(S*p+r,n),f=F+times(r,v-F);
        if(sign*f<=0 || x<=4*S || x>=5*S) return 4;
        put(n);put(id);put(e);put(s);put(g);put(top0);
        put(scheme);put(law);put(x);put(f);flush();
        return 0;
    }
    return 5;
}
static int experiment(void){
    for(int n=256;n<=1024;n*=4){
        for(int i=0;i<3;i++){
            int a[3]={127930,128100,127800};
            int s[3]={231220,231500,231000};
            int g[3]={118000,120000,116000};
            for(int j=0;j<3;j++){
                int sign=(i==1 && j!=1)?1:-1;
                if(sample(n,3*i+j,a[i],s[i],g[i],j==2?1000:0,j!=0,1,sign))return 1;
            }
        }
        if(sample(n,9,128100,231500,120000,510,1,1,-1))return 2;
        if(sample(n,10,128100,231500,120000,520,1,1,1))return 3;
        if(sample(n,11,127800,231000,116000,0,1,2,1))return 4;
    }
    out("U3 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
