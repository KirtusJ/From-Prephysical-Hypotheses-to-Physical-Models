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
    out("Q24D");out(line);used=0;
}




/* Integer numerator tests for the B5 x D5 heterotic current hypothesis.
   k,l are levels with long roots of squared length two.
   No use of a modular invariant or of the spectator CFT. */
/* Virasoro vacuum evaluation, with polynomial variable c/2.
   Six positive and negative units of grade, at most three central factors. */
static void vacuum(int *u,int n,I mul,int j,I *ans){
    if(n==0){ans[j]+=mul;return;}
    if(u[0]<2||u[n-1]>-2)return;
    for(int i=0;i<n-1;i++) if(u[i]>u[i+1]){
        int a=u[i],b=u[i+1],v[6];
        for(int k=0;k<n;k++)v[k]=u[k];
        v[i]=b;v[i+1]=a;
        vacuum(v,n,mul,j,ans);
        v[i]=a+b;
        for(int k=i+2;k<n;k++)v[k-1]=u[k];
        vacuum(v,n-1,(a-b)*mul,j,ans);
        if(a+b==0){
            for(int k=i+2;k<n;k++)v[k-2]=u[k];
            vacuum(v,n-2,((a*a*a-a)/6)*mul,j+1,ans);
        }
        return;
    }
}
static I testnorm(void){
    const int sz[4]={1,2,2,3};
    const int p[4][3]={{6},{4,2},{3,3},{2,2,2}};
    const I v[4]={-108,-264,93,64};
    I r=0;
    for(int i=0;i<4;i++)for(int k=0;k<4;k++){
        I q[4]={0,0,0,0};
        int w[6];
        for(int j=0;j<sz[i];j++)w[j]=p[i][sz[i]-1-j];
        for(int j=0;j<sz[k];j++)w[sz[i]+j]=-p[k][j];
        vacuum(w,sz[i]+sz[k],1,0,q);
        put(i);put(k);
        I a=0;
        for(int j=0;j<4;j++){put(q[j]);a=26*a+q[j];}
        r+=v[i]*v[k]*a;
        flush();
    }
    return r;
}
static int experiment(void){
    int surviving=0;
    for(I k=1;k<=9;k++)for(I l=1;l<=9;l++){
        I a=k+9,b=l+8,r=22*a*b-55*k*b-45*l*a;
        I s=a-11,x=2*a*b-10*b-9*a,z=8*b-45;
        I ok=k>=2 && l>=1 && r>=0 && s>=0 && x>=0 && z>=0;
        I d=(55*k*b+45*l*a)*(k+l+8)-45*(k+l)*a*b;
        if(d<0) return 2;
        put(k);put(l);put(r);put(s);put(x);put(z);put(d);put(ok);flush();
        surviving+=(int)ok;
    }
    if(surviving!=4)return 1;
    I r=testnorm();
    put(4);put(1);put(26*26*26);put(r);flush();
    if(r>=0)return 3;
    out("Q24D fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
