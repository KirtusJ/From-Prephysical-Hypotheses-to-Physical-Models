/* Cartesian derivatives of a regular radial core at the origin.
   All entries scaled by 17!! and propagated by the spatial KG operator.
   In the second channel the mass term in the pressure is omitted. */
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
    out("Q14C");out(line);used=0;
}



enum { N=8 };
typedef I Jet[N+1][N+1][N+1];
static Jet core, a, b;
static I odd(int n) {
    I v=1;
    for (int k=1;k<=n;++k) v*=2*k-1;
    return v;
}
static I choose(int n,int k) {
    I v=1;
    for(int j=1;j<=k;++j)v=v*(n+1-j)/j;
    return v;
}
static I lap(Jet f,int i,int j,int k) {
    return f[i+1][j][k]+f[i][j+1][k]+f[i][j][k+1];
}
static void step(Jet f,int n,int u) {
    /* Work from low degrees up. Higher degrees still hold the old time. */
    for(int r=0;r<=n;++r)
        for(int i=0;i<=r;++i)for(int j=0;j<=r-i;++j) {
            int k=r-i-j;
            f[i][j][k]=lap(f,i,j,k)-u*f[i][j][k];
        }
}
static I line_value(Jet f,int n) {
    I v=0;
    for(int i=0;i<=n;++i)for(int j=0;j<=n-i;++j) {
        v+=choose(2*n,2*i)*choose(2*n-2*i,2*j)*f[i][j][n-i-j];
    }
    return v;
}
static int experiment(void) {
    int bad=0;
    for(int q=0;q<=3;++q)for(int J=1;J<=2;++J) {
        int u=2*q;
        I c=0,s=J;
        for(int n=0;n<=N;++n) {
            for(int i=0;i<=n;++i)for(int j=0;j<=n-i;++j) {
                int k=n-i-j;
                core[i][j][k]=c*(odd(N+1)/odd(n+1))*odd(i)*odd(j)*odd(k);
            }
            c=3*q*c+s;
            s*=u;
        }
        for(int n=0;n<N;++n) {
            for(int i=0;i<=n;++i)for(int j=0;j<=n-i;++j) {
                int k=n-i-j;
                I d=u*core[i][j][k]-lap(core,i,j,k);
                a[i][j][k]=d+q*core[i][j][k];
                b[i][j][k]=d;
            }
        }
        for(int t=0;t<N;++t) {
            if(t){step(a,N-1-t,u);step(b,N-1-t,u);}
            for(int n=0;n<N-t;++n) {
                if(t) for(int i=0;i<=n;++i)for(int j=0;j<=n-i;++j)
                    if(a[i][j][n-i-j]!=0)++bad;
                I exact=line_value(a,n), omitted=line_value(b,n);
                if(t && q && !omitted)++bad;
                put(q);put(J);put(t);put(n);put(exact);put(omitted);flush();
            }
        }
    }
    if(bad){out("Q14C fail 1\n");return 1;}
    out("Q14C fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
