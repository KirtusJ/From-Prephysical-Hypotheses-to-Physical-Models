/* Q8. Exact finite test of a pure Gaussian extension.
   Sigma here is twice the covariance.  Spatial blocks A,D,F,E
   have sizes m,m,m,2m.  F couples A to D, E carries a shear. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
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

typedef unsigned long long U;
static int fail;
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q8 ");out(key);out(" ");out(buf+n);out("\n");
}
typedef long long I;
#define N 30
static I L[N][N], B[N][N], X[N][N], Y[N][N], K[N][N], W[N][N];
static I M[2*N][2*N], vectors[12][N], rows[12][N];
static I mag(I x){return x<0?-x:x;}
static I f(int r,int i,int seed){
    return r==i ? 1 : ((r*7+i*11+seed*5+r*i)%9<5?1:-1);
}
static I g(int r,int j,int seed){
    return r==j ? 1 : (r*13+j*7+seed+r*j)%3-1;
}
/* Bounds throughout: m<=6, |L|,|B|<=1, |X|,|Y|<=30,
   |v|<=1, |rows|<=30, |K|<=360. Using actual F and G,
   |rows|<=6, |K|<=72 on disjoint supports. All entries are
   tested before the quadratic purity check. */
static void trial(int m,int seed,int wrong){
    int n=5*m;
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        L[i][j]=(i==j);
        if(i>=2*m&&i<3*m&&j<2*m)
            L[i][j]=(j<m?f(i-2*m,j,seed):g(i-2*m,j-m,seed));
        if(i>3*m&&i==j+1)L[i][j]=((seed+i)%2?1:-1);
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        I b=(i==j);
        for(int k=0;k<i;k++)b-=L[i][k]*B[k][j];
        if(mag(b)>1){fail++;return;}
        B[i][j]=b;
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        I x=0,y=0;
        for(int k=0;k<n;k++){x+=L[i][k]*L[j][k];y+=B[k][i]*B[k][j];}
        X[i][j]=x;Y[i][j]=y;
    }
    for(int t=0;t<2*m;t++)for(int i=0;i<n;i++){
        int a=t/2; I r=0;
        if(t%2==0){
            if(i==a)r=1;
            if(i>=m&&i<=m+a)r=-Y[a][i];
        } else {
            if(i==m+a)r=1;
            if(i<a)r=-Y[i][m+a];
        }
        if(wrong && ((t%2==0 && i>=m)||(t%2==1 && i<m)))r=-r;
        if(mag(r)>6){fail++;return;}
        rows[t][i]=r;
        vectors[t][i]=B[3*m+t][i];
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        I b=0;
        for(int t=0;t<2*m;t++)
            b+=vectors[t][i]*rows[t][j]+vectors[t][j]*rows[t][i];
        if(mag(b)>72){fail++;return;}
        K[i][j]=b;
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        I b=0;
        for(int t=0;t<n;t++)b+=X[i][t]*K[t][j];
        W[i][j]=b;
    }
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        M[i][j]=X[i][j];M[i][j+n]=W[i][j];M[j+n][i]=W[i][j];
        I b=Y[i][j];
        for(int t=0;t<n;t++)b+=K[i][t]*W[t][j];
        if(mag(b)>1000000){fail++;return;}
        M[i+n][j+n]=b;
    }
    U mass=0,raw=0,residual=0,energy=0,code=0;
    for(int i=0;i<2*n;i++){
        if(M[i][i]<=0)fail++;
        energy+=(U)M[i][i];
        for(int j=0;j<2*n;j++){
            I b=0;
            for(int t=0;t<n;t++)b+=M[i][t]*M[t+n][j]-M[i][t+n]*M[t][j];
            if(b!=(I)(j==i+n)-(I)(i==j+n)||M[i][j]!=M[j][i])fail++;
            if(i%n<m && j%n>=m && j%n<2*m){
                mass++; residual+=(U)mag(M[i][j]);
                if(i<m&&j<n)raw+=(U)mag(Y[i][j]);
            }
            code=(code*257+(U)(M[i][j]+1000001))%1000000007;
        }
    }
    if(!raw||mass!=(U)(4*m*m)||residual!=(wrong?2*raw:0))fail++;
    value("before",raw);value("after",residual);
    value("trace",energy);value("matrix",code);
}
static int experiment(void){
    for(int m=1;m<=6;m++){
        value("size",m);
        for(int t=0;t<4;t++)for(int w=0;w<2;w++)trial(m,t,w);
    }
    value("fail",(U)fail);return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
