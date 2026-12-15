/* Compare two initial-data choices for local radial wave evolution.
   x = eta/s - 1, r = spatial radius/(2s). Coefficients are ordinary
   Taylor coefficients, not derivatives. Here A/s^4 = 3a and z = 5l.
   No global positivity of these test profiles is assumed. */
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
    out("Q15");out(line);used=0;
}

enum { N=14, P=8 };
typedef I Field[N+1][P+1];
static Field S;
static I choose(int n,int j){
    if(j<0 || j>n)return 0;
    I v=1;
    for(int i=1;i<=j;i++)v=v*(n+1-i)/i;
    return v;
}
static I anti(int j){
    return j<0 ? 0 : j%2 ? -(j+1) : j+1;
}
static I init(int n,I u,I D,I a,I l){
    /* half of the rescaled Wick square */
    return u*choose(1,n)+D*choose(2,n)-a*anti(n)+l*choose(6,n);
}
static int bad;
static I divide(I n,I m){
    if(n%m)bad++;
    return n/m;
}
static void propagate(I u,I D,I a,I l,int mixed,I* q){
    I d[P+1],b[P+1];
    for (int j=0;j<=P;j++){
        d[j]=(2*j+2)*init(2*j+2,u,D,a,l);
        b[j]=mixed*init(2*j+1,u,D,a,l);
    }
    for(int j=0;j<=P;j++){
        S[0][j]=d[j];
        if(j<P)S[1][j]=(2*j+2)*(2*j+3)*b[j+1];
    }
    /* g_xx = Laplacian g, with g=d, g_x=Laplacian b at zero. */
    for(int n=0;n<=N-2;n++)for(int j=0;2*j+n+2<=N;j++){
        S[n+2][j]=divide((2*j+2)*(2*j+3)*S[n][j+1],(n+1)*(n+2));
    }
    q[0]=init(0,u,D,a,l); q[1]=b[0];
    for(int n=0;n<=N;n++)q[n+2]=divide(S[n][0],(n+1)*(n+2));
}
static I cross(I *q,int j){return (j+1)*q[j+1]+j*q[j];}
static I density(I *q,int j,I D,I a,I l,int mult){
    return D*choose(2,j)-mult*cross(q,j)+q[j]+3*a*anti(j)+5*l*choose(6,j);
}
static I pressure(I *q,int j,I D,I a,I l){
    I v=D*choose(2,j);
    for(int i=0;i<=2&&i<=j;i++)v+=choose(2,i)*S[j-i][0];
    return v-3*cross(q,j)+3*q[j]+15*a*anti(j)-15*l*choose(6,j);
}
static int experiment(void) {
    I q[N+3],even[N+3];
    for(int u=-2;u<=3;u+=5)for(int D=-4;D<=3;D+=7)
    for(int a=0;a<=1;a++)for(int l=-1;l<=1;l++){
        propagate(u,D,a,l,0,even);
        propagate(u,D,a,l,1,q);
        for(int j=0;j<=N;j++){
            I r=density(q,j,D,a,l,1),p=pressure(q,j,D,a,l);
            if(r||p||q[j+2]!=init(j+2,u,D,a,l))bad++;
            put(u);put(D);put(a);put(l);put(j);
            put(S[j][0]);put(q[j+2]);put(r);put(p);
            put(density(even,j,D,a,l,1));
            put(density(q,j,D,a,l,2));
            put(density(q,j,D,-a,l,1));flush();
        }
    }
    if(bad){out("Q15 fail 1\n");return 1;}
    out("Q15 fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
