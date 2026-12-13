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
/* Basis index 8a+4b+2c+d. Track (u+v sqrt(2))/2048 exactly.
   The schedule uses 11 possibly controlled pi/4 rotations, with the
   other 14 operations signed permutations. */
typedef struct { int u,v; } pair;
static pair a[16][16];
static int skip,step;
static void gate(int control,int target,int angle) {
    if(++step==skip) return;
    int s=angle>0?1:-1;
    for(int i=0;i<16;i++) if(!(i&target) && (!control || (i&control))) {
        for(int j=0;j<16;j++) {
            pair x=a[i][j],y=a[i+target][j];
            if(angle==2 || angle==-2) {
                a[i][j]=(pair){-s*y.u,-s*y.v};
                a[i+target][j]=(pair){s*x.u,s*x.v};
            } else {
                if((x.u%2) || (y.u%2)) __builtin_trap();
                a[i][j]=(pair){x.v-s*y.v,(x.u-s*y.u)/2};
                a[i+target][j]=(pair){s*x.v+y.v,(s*x.u+y.u)/2};
            }
        }
    }
}
static void diagonal(void) {
    for(int mask=1;mask<8;mask++) {
        int p=mask&(-mask),v=mask^p,s=1;
        for(int j=1;j<8;j*=2) if(v&j) {gate(2*j,2*p,2);s=-s;}
        gate(2*p,1,s);
        for(int j=4;j;j/=2) if(v&j) gate(2*j,2*p,-2);
    }
}
static void circuit(void) {
    gate(2,8,-2);gate(4,8,-2);gate(0,2,1);gate(0,4,1);
    diagonal();
    gate(0,4,-1);gate(0,2,-1);gate(4,8,2);gate(2,8,2);
}
static int run(void) {
    const int v[8]={0,-1,-1,0,1,0,0,-1};
    for(skip=0;skip<=25;skip++) {
        step=0;
        for(int i=0;i<16;i++) for(int j=0;j<16;j++)
            a[i][j]=(pair){i==j?2048:0,0};
        circuit();
        if(step!=25) return 1;
        unsigned bad=0,off=0,nonid=0;
        for(int i=0;i<16;i++) for(int j=0;j<16;j++) {
            int b=(i==j?2:0)-((i^j)&1?0:v[i/2]*v[j/2]);
            pair x=a[i][j];
            if(x.u!=1024*b || x.v) ++bad;
            if(((i^j)&1) && (x.u || x.v)) ++off;
            if(!(i&1) && !(j&1)) {
                pair y=a[i+1][j+1];
                if(x.u!=y.u || x.v!=y.v) ++nonid;
            }
        }
        out("TURN ");number((unsigned)skip);out(" ");number(bad);
        out(" ");number(off);out(" ");number(nonid);out("\n");
        if((bad==0)!=(skip==0)) return 2;
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
