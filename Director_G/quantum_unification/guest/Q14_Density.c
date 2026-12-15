/* Connected cross-pairings of two distinct legs at each of up to
   four collinear sites. Evaluate the integer Hessian sum directly.
   No input state, random sampling, floating point or external libraries. */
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
    out("Q14");out(line);used=0;
}


static int n;
static int a[4], b[4], component[4];
static I Hess[4][4], total;
static int connected, disconnected, bad;

static void evaluate(void) {
    int seen=1;
    for(int k=0;k<n;k++){
        for(int i=0;i<n;i++){
            int pair=(1<<a[i])|(1<<b[i]);
            if(pair&seen)seen|=pair;
        }
    }
    if(seen!=(1<<n)-1){
        ++disconnected;
        return;
    }
    ++connected;
    int prod=1;
    for(int i=0;i<n;i++){
        int d=a[i]-b[i];
        prod*=d*d*d*d;
    }
    if(prod<=0||20736%prod){++bad;return;}
    for(int code=0;code<(1<<(2*n));code++){
        for(int i=0;i<n;i++)component[i]=(code>>(2*i))&3;
        I val=20736/prod;
        for(int i=0;i<n;i++)val*=Hess[component[a[i]]][component[b[i]]];
        total+=val;
    }
}
/* Select the least remaining leg and each possible cross partner. */
static void match(unsigned remaining, int k) {
    if(!remaining) {evaluate();return;}
    int u=0;
    while(!(remaining&(1u<<u)))++u;
    remaining^=1u<<u;
    for(int v=u+1;v<2*n;v++)if((remaining&(1u<<v))&&u/2!=v/2){
        a[k]=u/2;
        b[k]=v/2;
        match(remaining^(1u<<v),k+1);
    }
}
static void row(int t,int x,int y,int z,int q){
    int cov[4]={-t,x,y,z};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        int g=i==j?(i==0?-1:1):0;
        Hess[i][j]=g*q-4*cov[i]*cov[j];
    }
    put(t);put(x);put(y);put(z);
    for(n=2;n<=4;n++){
        total=connected=disconnected=0;
        match((1u<<(2*n))-1,0);
        if(connected!=(n==2?2:(n==3?8:48))||
           disconnected!=(n==4?12:0)||((n==3)?(total>=0):(total<=0)))++bad;
        put(total);
    }
    flush();
}
static int experiment(void){
    for(int t=-2;t<=2;t++)for(int x=-2;x<=2;x++)
        for(int y=-2;y<=2;y++)for(int z=-2;z<=2;z++) {
            int q=x*x+y*y+z*z-t*t;
            if(q>0)row(t,x,y,z,q);
        }
    if(bad){out("Q14 fail 1\n");return 1;}
    out("Q14 fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
