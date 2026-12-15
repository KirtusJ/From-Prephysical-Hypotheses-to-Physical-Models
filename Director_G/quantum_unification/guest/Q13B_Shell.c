/* Finite analog of one barrier insertion. Compute canonical rows
   forward from vacuum, expressing the covariances in half-units.
   Old field modes 0,1 (inside), 2 (shell centroid), 3 (outer),
   4 (old gap), 5 (old exterior), 6 (shell contrast).
   Two pairs for each of the two auxiliary families at 7..10.
   The output places packet 6 last. No finite Fourier approximation
   is claimed for an infinite-dimensional symplectic isomorphism. */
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
    out("Q13B");out(line);used=0;
}

#define N 11
static I q[N][N],p[N][N],q2[N][N],p2[N][N],U[7][2],V[7][2];
static int fail;
static I inner(I *r,I *s) {
    I z=0;
    for(int i=0;i<N;++i) z+=r[i]*s[i];
    return z;
}
static void ax(I *r,I a,I *s) {
    for(int i=0;i<N;++i) r[i]+=a*s[i];
}
static void step(int i,int j,I b) {
    ax(q[i], b,q[j]); ax(p[j],-b,p[i]);
}
static int pos(int i) {return i<6?i:i==10?6:i+1;}
static int safe(I m[N][N],I lim) {
    for(int i=0;i<N;++i)for(int j=0;j<N;++j)
        if(m[i][j]<-lim || m[i][j]>lim) return 0;
    return 1;
}
static int form(void) {
    /* Bounds before products give 11*10^6 for entries of 2Q,2P,
       and 11*(11*10^6)^2 for any purity test, below 2^51. */
    if(!safe(q,1000)||!safe(p,1000))return 0;
    for(int i=0;i<N;++i)for(int j=0;j<N;++j) {
        int a=pos(i),b=pos(j);
        if(inner(q[a],p[b])!=(i==j))return 0;
        q2[i][j]=inner(q[a],q[b]);
        p2[i][j]=inner(p[a],p[b]);
    }
    for(int i=0;i<N;++i)for(int j=0;j<N;++j)
        if(inner(q2[i],p2[j])!=(i==j))return 0;
    return 1;
}
static int prior(void) {
    for(int i=0;i<N;++i) {
        if(i==4 || i==5)continue;
        if(p2[i][5] || q2[i][5]!=(i<4?q2[0][5]:0))return 0;
    }
    return q2[0][5]!=0;
}
static int run(int n,int a,int b,int u,int v,int w,int sign) {
    for(int i=0;i<N;++i)for(int j=0;j<N;++j)q[i][j]=p[i][j]=(i==j);
    step(0,3,a);step(1,3,b);step(2,0,u);
    step(3,6,v);step(6,1,w);
    for(int i=0;i<4;++i)step(i,4,1);
    step(5,4,sign);
    if(!safe(q,16)||!safe(p,16)||!form()||!prior())return 0;
    if(q2[0][3]==q2[1][3] || (!p2[0][3] && !p2[1][3]))return 0;
    for(int i=0;i<7;++i)for(int j=0;j<2;++j) U[i][j]=V[i][j]=0;
    U[1][0]=1; U[2][0]=v; U[2][1]=w;
    U[3][0]=q2[0][3]-q2[1][3]; U[3][1]=u;
    for(int j=0;j<2;++j) {
        V[j][j]=1;
        V[3][j]=-p2[j][3]; V[4][j]=-p2[j][4];
        V[2][j]=-1-V[3][j]-V[4][j];
    }
    /* Inputs to both shears from 2Q,2P are <=11*16^2.
       First shear rows use only original p and unmodified q auxiliaries.
       In the second, V touches q after the first shear. Even a bound of
       6000 per coefficient and 100000 per updated coordinate gives
       less than 5*10^9 per row entry in signed 64-bit arithmetic. */
    for(int j=0;j<2;++j)for(int i=0;i<7;++i) step(i,7+j,U[i][j]);
    for(int j=0;j<2;++j)for(int i=0;i<7;++i) step(9+j,i,-V[i][j]);
    if(!form() || !prior())return 0;
    for(int i=3;i<=5;++i)
        if(q2[0][i]!=q2[1][i]||p2[0][i]||p2[1][i])return 0;
    put(n);
    for(int t=0;t<2;++t)for(int i=0;i<N;++i)for(int j=0;j<=i;++j)
        put(t?p2[i][j]:q2[i][j]);
    flush();return 1;
}
static int experiment(void) {
    int n=0;
    for(int a=-2;a<=2;++a)for(int b=-2;b<=2;++b)
    if(a && b && a!=b)for(int j=0;j<16;++j) {
        if(!run(n,a,b,(j&1)?1:-1,(j&2)?1:-1,(j&4)?1:-1,(j&8)?1:-1))++fail;
        ++n;
    }
    put(n);put(n*132);flush();
    if(n!=192 || fail){out("Q13B fail 1\n");return 1;}
    out("Q13B fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
