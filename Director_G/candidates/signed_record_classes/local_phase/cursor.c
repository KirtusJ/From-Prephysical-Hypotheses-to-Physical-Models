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
/* Register bit order A0,B0,A1,B1,... . Amplitudes omit a common
   1/sqrt(2) for the two-component initial vector. Signed Q27 arithmetic. */
typedef long long I;
#define S (1LL<<27)
#define N 1792
static I psi[N],term[N],tmp[N],h[7];
static int k,m,d,n;
static int z(int r,int b) {return r&b?-1:1;}
static I near(I x,I y) {return (x+(x>=0?y/2:-y/2))/y;}
static void field(I x){
    if(x<0 || x>1500000) __builtin_trap();
    out(" ");number((unsigned)x);
}
static void ppm(I x) {field(near(near(x,2*S)*1000000,S));}
static I step(int square) {
    /* pi/48 * sqrt(square), in Q27. */
    I x=281104952LL*281104952*square, r=0;
    for(I b=1LL<<30;b;b/=2) if((r+b)*(r+b)<=x) r+=b;
    return near(r,32);
}
static void advance(void) {
    for(int i=0;i<n;i++) term[i]=psi[i];
    for(I q=1;q<=12;q++) {
        for(int i=0;i<n;i++) tmp[i]=0;
        for(int j=1;j<=m;j++) {
            int a=1<<(2*(j-1)),b=2*a;
            for(int i=0;i<d;i++) {
                int r=(j-1)*d+i, t=r+d;
                if(j>k) {
                    tmp[t]+=2*term[r]*h[j];
                    tmp[r]-=2*term[t]*h[j];
                } else {
                    /* Forward V=(I-JA XA')(I-JB XB')/2.
                       Each signed entry is also used for minus transpose. */
                    I u=term[r]*h[j];
                    for(int mask=0;mask<4;mask++) {
                        int target=t,sign=1;
                        if(mask&1) {target^=5*a;sign*=-z(i,a);}
                        if(mask&2) {target^=5*b;sign*=-z(i,b);}
                        tmp[target]+=sign*u;
                        tmp[r]-=sign*term[target]*h[j];
                    }
                }
            }
        }
        for(int i=0;i<n;i++) {
            term[i]=near(tmp[i],2*q*S);
            psi[i]+=term[i];
        }
    }
}
#ifndef CURSOR_LIBRARY
static int s;
static I prob(int pos){
    I p=0;
    for(int r=0;r<n;r++) {
        int a=1<<(2*pos),b=a*2,i=r^(a|b);
        p+=psi[r]*near(psi[r]-s*z(r,a)*z(r,b)*psi[i],2);
    }
    return p;
}
static void report(int kind,int seed,int tick) {
    I norm=0,done=0,all=0;
    for(int r=0;r<n;r++){
        term[r]=psi[r];norm+=psi[r]*psi[r];
        if(r>=k*d) done+=psi[r]*psi[r];
    }
    for(int pos=1;pos<=k;pos++) {
        int a=1<<(2*pos),b=2*a;
        for(int r=0;r<n;r++) tmp[r]=near(term[r]-s*z(r,a)*z(r,b)*term[r^(a|b)],2);
        for(int r=0;r<n;r++) term[r]=tmp[r];
    }
    for(int r=0;r<n;r++) all+=term[r]*term[r];
    out("CURSOR");field(k);field(kind);field(seed);field(tick);
    ppm(norm);ppm(done);ppm(prob(0));ppm(prob(1));ppm(prob(k));ppm(all);out("\n");
}
static int run(void){
    for(k=1;k<=3;k++){
        m=2*k; d=4<<(2*k); n=d*(m+1);
        for(int kind=0;kind<2;kind++){
            for(int j=1;j<=m;j++) h[j]=step(kind?1:j*(m+1-j));
            for(int seed=0;seed<4;seed++) {
                s=(seed&2)?-1:1;
                for(int r=0;r<n;r++) psi[r]=0;
                if(seed&1) {psi[1]=S;psi[2]=s*S;}
                else {psi[0]=S;psi[3]=-s*S;}
                for(int tick=0;tick<=12;tick++) {
                    if(tick) for(int i=0;i<4;i++) advance();
                    if(tick%2==0) report(kind,seed,tick);
                }
            }
        }
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
#endif
