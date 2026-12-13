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
static void field(int n) {out(" ");number(n);}
/* Fixed-point evolution on the pulse and two more pulse durations.
   x,y are Q30; d is the log2 number of steps per pulse. */
typedef long long I;
static I step(I x,I z,unsigned d) {
    I a=x-z;
    I h=1LL<<(d-1);
    I dz=a>=0 ? ((a+h)>>d) : -((h-a)>>d);
    return z+dz;
}
static int run(void) {
    const I one=1073741824, half=536870912, high=929887697;
    const int rates[4]={0,1,8,128};
    for(unsigned d=12;d<=18;d+=2) {
        unsigned n=1U<<d;
        for(unsigned k=0;k<4;k++) {
            I a=0,b=0,z=0,total=0;
            for(unsigned i=0;i<3*n;i++) {
                I x=0,y=0;
                if(i<n) {
                    if(!k) { x=one; y=one; } /* equal isolated reference traces */
                    else {
                        I s=((i*2*rates[k])>>d)&1 ? -half:half;
                        x=high+s; y=-high+s;
                    }
                }
                z+=((a*a)>>30)+((b*b)>>30);
                total+=((x*x)>>30)+((y*y)>>30);
                a=step(x,a,d); b=step(y,b,d);
            }
            I nominal=2*one*n;
            if(total<nominal-4*n || total>nominal+4*n) return 2;
            I ppm=(((z>>d)*1000000LL)+one)/(2*one);
            if(!k ? ppm<360000 || ppm>367000 : ppm>335000) return 3;
            out("POLE");field(n);field(rates[k]);field((int)ppm);out("\n");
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
