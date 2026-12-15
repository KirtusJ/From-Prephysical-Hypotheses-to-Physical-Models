/* Spacelike lifting check on three finite periodic square grids.
   Work in doubled spatial coordinates. Unscaled positive lengths
   are shortest distances on an odd torus. First edge starts at zero.
   Use strict inequalities for the nonincident spacelike pairs.
   No continuum field, noise model or timing calibration is simulated. */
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
    out("Q13C");out(line);used=0;
}

typedef struct { int x, y; } point;
static point grid[169];
static point minus(point a, point b) {
    point c={a.x-b.x,a.y-b.y};
    return c;
}
static int wrap(int a,int n){
    a%=n;if(2*a>n)a-=n;if(2*a< -n)a+=n;return a;
}
static int norm2(point a,int n){
    int x=wrap(a.x,n), y=wrap(a.y,n);
    return x*x+y*y;
}
static int larger(int a,int b){return a>b?a:b;}
static int pass(int D,int a,int b,int den,int num){
    /* den² D > num² (sqrt(a)-sqrt(b))². Each argument of the
       norm has magnitude below 60 in the grids here. */
    I q=(I)num*num*(a+b)-(I)den*den*D;
    return q<0 || q*q < 4LL*num*num*num*num*a*b;
}
static int row(int n,int K) {
    int m=n/2,t=0;
    for(int i=-m;i<=m;++i) for(int j=-m;j<=m;++j){
        grid[t].x=i;grid[t].y=j;++t;
    }
    int A=0,B=0,C=0,D=0,E=0,F=0,V=0,U=0;
    for(int i=0;i<t;++i){
        point x=grid[i];
        int a=norm2(x,n);
        if(!a || a>=K)continue;
        for(int j=0;j<t;++j){
            point y=grid[j],twice={2*y.x,2*y.y};
            int z=norm2(y,n),h=norm2(minus(x,y),n);
            if(z && h){
                int s=norm2(minus(x,twice),2*n);
                if(larger(z,h)>=K){
                    ++A;
                    if(s<=a)++V;
                }else{
                    ++B;
                    if(1024*s<=961*a)++C;
                }
            }
            for(int k=0;k<t;++k){
                point e=grid[k];
                int b=norm2(e,n);
                if(!b || b>=K)continue;
                point w={y.x+e.x,y.y+e.y}, centre={2*y.x+e.x,2*y.y+e.y};
                int u=norm2(w,n),v=norm2(minus(w,x),n);
                if((!z && !v) || (!h && !u))continue;
                int d=norm2(minus(centre,x),2*n);
                if(larger(larger(z,h),larger(u,v))>=K){
                    ++D;
                    if(!pass(d,a,b,1,1))++U;
                }else{
                    ++E;
                    if(!pass(d,a,b,32,31))++F;
                }
            }
        }
    }
    put(n);put(K);put(A);put(B);put(C);put(D);put(E);put(F);put(V);put(U);flush();
    return V==0 && U==0 && A>0 && D>0 && B>=C && E>=F;
}
static int experiment(void){
    int ok=1;
    for(int n=9;n<=13;n+=2)for(int i=2;i<=4;++i)
        if(!row(n,i*i+1))ok=0;
    if(!ok){out("Q13C fail 1\n");return 1;}
    out("Q13C fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
