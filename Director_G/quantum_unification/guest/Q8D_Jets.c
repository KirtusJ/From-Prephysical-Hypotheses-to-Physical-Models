/* Q8.D. Axial Einstein--scalar cosmologies at zero displacement.
   Taylor coefficients in the field of order 1000000007, with kappa 6
   and initial directional rates 1. Use both parity classes of a
   centered binomial row. Modular arithmetic detects differences. The
   separate host check tests equality in exact integer arithmetic.
   All primitive products below use at most 61 bits. */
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
    out("Q8D ");out(key);out(" ");out(buf+n);out("\n");
}



#define P 1000000007ULL
#define N 24
#define L (2*N+3)
static U choose[L][L],inv[L];
static U z[2][L],a[2][L],b[2][L],s[2][L];
static U h[L],f[N][L],v[N][L],w[N],q[L];
static U tests,steps,audit;
static U power(U x,U n) {
    U r=1;
    for(;n;n>>=1){
        if(n&1)r=r*x%P;
        x=x*x%P;
    }
    return r;
}
static U conv(U *x,U *y,int n){
    U r=0;
    for(int j=0;j<=n;j++) r=(r+x[j]*y[n-j])%P;
    return r;
}
static void check(U x,U y){
    tests++;
    if(x!=y)fail++;
}
static void record(U x){audit=(1009*audit+x)%P;}
static void evolve(int m,int side) {
    U *Z=z[side],*A=a[side],*B=b[side],*S=s[side];
    U norm=power(inv[2],2*m-1),total=0,cost=0;
    for(int j=0;j<=m;j++){
        w[j]=((m-j)%2==side)?choose[2*m][m+j]*norm%P*(1+(j!=0))%P:0;
        total=(total+w[j])%P;
        if(w[j])cost+=1+(j!=0);
        f[j][0]=0; v[j][0]=1;
    }
    check(total,1);
    check(cost<=(U)(m+1),1);
    Z[0]=A[0]=B[0]=1;
    for(int n=0;n<=2*m+2;n++){
        h[n]=(A[n]+2*B[n])%P;
        S[n]=q[n]=0;
        for(int j=0;j<=m;j++) if(w[j]){
            S[n]=(S[n]+w[j]*j%P*j%P*conv(f[j],f[j],n))%P;
            q[n]=(q[n]+w[j]*conv(v[j],v[j],n))%P;
            f[j][n+1]=v[j][n]*inv[n+1]%P;
            U d=(conv(h,v[j],n)+j*j*conv(Z,f[j],n))%P;
            v[j][n+1]=(P-d)*inv[n+1]%P;
            steps++;
        }
        U R=conv(Z,S,n);
        check((2*conv(A,B,n)+conv(B,B,n))%P,3*(q[n]+R)%P);
        Z[n+1]=2*(P-conv(A,Z,n))%P*inv[n+1]%P;
        A[n+1]=(6*R+P-conv(h,A,n))%P*inv[n+1]%P;
        B[n+1]=(P-conv(h,B,n))*inv[n+1]%P;
        record(Z[n]);record(A[n]);record(B[n]);record(S[n]);record(q[n]);
    }
}
static int experiment(void){
    for(int i=1;i<L;i++)inv[i]=power(i,P-2);
    for(int i=0;i<L;i++){
        choose[i][0]=choose[i][i]=1;
        for(int j=1;j<i;j++)choose[i][j]=(choose[i-1][j-1]+choose[i-1][j])%P;
    }
    for(int m=1;m<N;m++){
        evolve(m,0);evolve(m,1);
        int t=2*m;
        U ds=(m%2)?1:P-1;
        for(int i=0;i<t;i++)check(s[0][i],s[1][i]);
        for(int i=0;i<t+1;i++)check(a[0][i],a[1][i]);
        for(int i=0;i<t+2;i++)check(z[0][i],z[1][i]);
        for(int i=0;i<t+1;i++)check(b[0][i],b[1][i]);
        check((s[0][t]+P-s[1][t])%P,ds);
        U da=6*ds%P*inv[t+1]%P,dz=2*(P-da)%P*inv[t+2]%P;
        check((a[0][t+1]+P-a[1][t+1])%P,da);
        check((z[0][t+2]+P-z[1][t+2])%P,dz);
        check(dz!=0,1);
        if(m<=3 || m==N-1){value("fields",m+1);value("inverse_metric_gap",dz);}
    }
    value("pairs",N-1);value("tests",tests);value("mode_steps",steps);
    value("coefficients",audit);value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
