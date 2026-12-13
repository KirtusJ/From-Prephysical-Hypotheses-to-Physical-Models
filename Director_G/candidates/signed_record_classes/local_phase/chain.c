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
/* Full amplitude evolution on 2..9 real planes. Hub is bit zero.
   All coefficients and amplitudes are signed, fixed point with 28 fraction bits. */
typedef long long I;
#define S (1LL<<28)
#define N 512
static I psi[N],term[N],tmp[N],left[9],right[9];
static int k,d,start;
static I near(I a,I b){return (a+(a>=0?b/2:-b/2))/b;}
static int z(int i,int bit){return (i&bit)?-1:1;}
static I link(int square) {
    /* (pi/4) times 2^27 rounded, then divide by 16 for 32 steps. */
    I value=105414357LL*105414357*square;
    I r=0;
    for(I step=1LL<<30;step;step/=2) if((r+step)*(r+step)<=value) r+=step;
    return near(r,16);
}
static void advance(void) {
    for(int i=0;i<d;i++) term[i]=psi[i];
    for(I h=1;h<=12;h++) {
        for(int i=0;i<d;i++) {
            I v=0;
            for(int j=1;j<=k;j++) {
                int b=1<<j,a=b/2,r=i^a^b;
                v+=term[r]*(-left[j]*z(r,a)+right[j]*z(r,b));
            }
            tmp[i]=near(v,h*S);
        }
        for(int i=0;i<d;i++) {term[i]=tmp[i];psi[i]+=tmp[i];}
    }
}
static void field(I x) {
    if(x<0 || x>1500000) __builtin_trap();
    out(" ");number((unsigned)x);
}
static I ppm(I x) {return near(near(x,S)*1000000,S);}
static void report(int sample,int tick) {
    I norm=0,complement=0;
    for(int r=0;r<d;r++) {
        term[r]=psi[r];
        norm+=psi[r]*psi[r];
        if((r>>1)==(((d-1)^start)>>1)) complement+=psi[r]*psi[r];
    }
    I good=0;
    for(int j=1;j<=k;j++) {
        int b=1<<j,a=b/2;
        int desired=z(start,1<<(k+1-j));
        for(int r=0;r<d;r++) {
            int i=r^a^b,s=-z(i,a)*z(i,b);
            good+=psi[r]*near(psi[r]+desired*s*psi[i],2);
            tmp[r]=near(term[r]+s*term[i],2);
        }
        for(int r=0;r<d;r++) term[r]=tmp[r];
    }
    I win=0;
    for(int r=0;r<d;r++) win+=term[r]*term[r];
    out("CHAIN");field(k);field(sample);field(tick);
    field(ppm(norm));field(ppm(win));field(ppm(near(good,k)));field(ppm(complement));
    out("\n");
}
static int run(void) {
    for(k=1;k<=8;k++) {
        d=2<<k;
        for(int j=1;j<=k;j++) {
            left[j]=link(j*(k+1-j));
            right[j]=link((j-1)*(k+1-j));
        }
        for(int a=0;a<3;a++) {
            start=a==2?((d-1)&170):a;
            for(int r=0;r<d;r++) psi[r]=(r==start?S:0);
            for(int tick=0;tick<=4;tick++) {
                if(tick) for(int n=0;n<16;n++) advance();
                report(a,tick);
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
