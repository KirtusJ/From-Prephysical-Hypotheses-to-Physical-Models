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
    out("Q23D");out(line);used=0;
}




/* Two charged colors x,y on a magnetic plane. Twice the static
   energy, omitting other decoupled directions. Left coupling one. */
static I val(I m,I b,const I *u){
    I z=b-u[0]*u[3]+u[1]*u[2];
    I r=z*z;
    for(int j=0;j<4;j++)r+=m*u[j]*u[j];
    return r;
}
static I hess(I m,I b,I a,int i,int j){
    I p[4]={a,0,0,a};
    I t=0;
    int wt[5]={1,-8,0,8,-1};
    /* Product of exact four-point derivative stencils. */
    for(int r=-2;r<=2;r++)for(int s=-2;s<=2;s++){
        p[i]+=r;p[j]+=s;
        t+=wt[r+2]*wt[s+2]*val(m,b,p);
        p[j]-=s;p[i]-=r;
    }
    return t/288;
}
static I det(I x[4][4]){
    I y=0;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(i!=j)
    for(int k=0;k<4;k++)if(i!=k&&j!=k){
        int l=6-i-j-k;
        int s=(i>j)+(i>k)+(i>l)+(j>k)+(j>l)+(k>l);
        y+=(s%2?-1:1)*x[0][i]*x[1][j]*x[2][k]*x[3][l];
    }
    return y;
}
static int experiment(void){
    for(I m=1;m<=5;m++)for(I b=0;b<=2*m+1;b++)for(I a=-2;a<=2;a++){
        I h[4][4],u[4]={a,0,0,a};
        I d=0;
        int wt[5]={1,-8,0,8,-1};
        for(int s=-2;s<=2;s++){
            u[0]+=s;d+=wt[s+2]*val(m,b,u);u[0]-=s;
        }
        if(d%24)return 1;
        put(m);put(b);put(a);put(d/24);
        for(int i=0;i<4;i++)for(int j=0;j<4;j++){
            h[i][j]=hess(m,b,a,i,j);
            if(j>=i)put(h[i][j]);
        }
        put(det(h));
        flush();
    }
    out("Q23D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
