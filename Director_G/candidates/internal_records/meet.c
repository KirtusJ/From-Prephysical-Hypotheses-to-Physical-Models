/* PCP-OS x86-64, or compile with -DHOST on an ordinary C compiler. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
static void number(unsigned n) { printf("%u",n); }
#else
static long syscall3(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=syscall3(1,1,s,n); if(k<=0) return; s+=k; n-=k;}
}
static void number(unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]='0'+n%10; n/=10; } while(n);
    out(s+i);
}
#endif
/* Signed integer fields for the serial replay. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}

/* No packed shifts. Evolve a ring from a two-row initial condition. */
#define CAP 96
static int n,c,d,p[CAP],q[CAP],z[CAP],history[4][2][CAP];
static void forward(void){
    for(int i=0;i<n;i++)
        z[i]=p[i]^q[i]^(q[i?i-1:n-1]|q[i+1<n?i+1:0]);
    for(int i=0;i<n;i++){p[i]=q[i];q[i]=z[i];}
}
static void enter(int u,int v,int outside){
    for(int i=0;i<n;i++){p[i]=0;q[i]=0;}
    q[c-d]=u;q[c+d]=v;
    for(int j=0;j<6;j++)q[c+d+5+j]=(outside>>j)&1;
}
static int report(void){
    forward();
    int a=q[c];
    for(int t=0;t<4;t++)forward();
    return 2*a+q[c];
}
static int target(int u,int v){return 2*(u|v)+(u&v);}
static int one(void){
    int failures=0,signature=0,bad=0;
    for(int j=0;j<4;j++)for(int ext=0;ext<64;ext++){
        int u=j/2,v=j%2;
        enter(u,v,ext);
        for(int t=1;t<d;t++)forward();
        if(q[c-1]!=u || q[c+1]!=v || q[c])return 1;
        if(!ext)for(int i=0;i<n;i++){
            history[j][0][i]=p[i];history[j][1][i]=q[i];
        }
        int y=report();
        failures+=y!=target(u,v);
        if(!ext)signature|=y<<(2*j);
    }
    for(int s=-1;s<=1;s+=2){
        enter(0,0,0);
        q[c+s*(d+4)]=1;
        for(int t=1;t<d;t++)forward();
        bad+=report()==1;
    }
    int lanes[8],count=0;
    for(int h=0;h<=1;h++)for(int m=1;m<=4+h;m++){
        int i=c-m;
        if(history[0][h][i]!=history[2][h][i])lanes[count++]=h*CAP+i;
    }
    int number_ok=0,least=99,lead=0;
    for(int cut=0;cut<(1<<count);cut++){
        int ok=1,w=0,which=0;
        for(int m=0;m<count;m++)if((cut>>m)&1){w++;which=lanes[m];}
        for(int j=0;j<4;j++){
            for(int i=0;i<n;i++){
                p[i]=history[j][0][i];q[i]=history[j][1][i];
            }
            for(int m=0;m<count;m++)if((cut>>m)&1){
                int site=lanes[m];
                if(site<CAP)p[site]^=1;
                else q[site-CAP]^=1;
            }
            int y=report();
            if(w==1&&which==CAP+c-1)lead|=y<<(2*j);
            if(y!=target(1-j/2,j%2))ok=0;
        }
        if(ok){number_ok++;if(w<least)least=w;}
    }
    out("MEET");field(d);field(signature);field(failures);field(bad);
    field(count);field(number_ok);field(least);field(lead);out("\n");
    return 0;
}
static int run(void){
    for(d=1;d<=36;d++){
        n=2*d+15;c=d+4;
        if(one())return 2;
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
