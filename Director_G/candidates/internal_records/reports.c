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

/* Labels +-1 represented as bits. h=a/4 and the launch is plus.
   Construct both signs by complementing the report words. */
typedef long long ll;
static int binom(int n,int k){
    int v=1;
    for(int i=1;i<=k;i++)v=v*(n+1-i)/i;
    return v;
}
static ll one[14],two[14][14];
static int run(void){
    for(int n=2;n<=14;n++)for(int a=1;a<=3;a++){
        int B=16*n+n*(n-1)*a*a;
        int l=n%2;
        while(16*(l+2)*(l+2)<=B)l+=2;
        int u=l+2, f=16*u*u-B, g=B-16*l*l, q=f+g;
        if(u>n)return 1;
        int lo=binom(n,(n+l)/2),hi=binom(n,(n+u)/2);
        int den=4*(l*f+u*g),num=n*a*q;
        if(num>=den)return 2;
        ll mass=0,tri=0;
        for(int i=0;i<n;i++){
            one[i]=0;
            for(int j=0;j<n;j++)two[i][j]=0;
        }
        for(int w=0;w<(1<<n);w++){
            int x=-n;
            for(int j=0;j<n;j++)x+=2*((w>>j)&1);
            int y=x<0?-x:x;
            ll z=(y==l?(ll)f*hi:y==u?(ll)g*lo:0);
            if(!z)continue;
            z*=x==0?2*den:(x>0?den+num:den-num);
            mass+=z;
            if(n>=3 && (w&7)==7)tri+=z;
            for(int i=0;i<n;i++)if((w>>i)&1){
                one[i]+=z;
                for(int j=i+1;j<n;j++)if((w>>j)&1)two[i][j]+=z;
            }
        }
        if(mass!=2LL*q*den*lo*hi)return 3;
        for(int i=0;i<n;i++){
            if(8*one[i]!=(4+a)*mass)return 4;
            for(int j=i+1;j<n;j++)
                if(64*two[i][j]!=(4+a)*(4+a)*mass)return 5;
        }
        out("REPORT");field(n);field(a);field(l);field(u);field(f);field(g);
        field(num);field(den);field((int)(mass%1000003));field((int)(tri%1000003));out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
