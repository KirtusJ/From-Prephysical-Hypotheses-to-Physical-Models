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
static void field(int n) {out(" ");number((unsigned)n);}
/* Hub bit 0, leaves 1 through k. Exact integer density numerators.
   H_i = (Z_i - J_0 J_i)/sqrt(2). No floating point or tables of angles. */
#define N 64
static int a[N][N], t[N][N];
static int z(int r,int bit) {return (r&bit)?-1:1;}
static int q(int r,int bit) {return -z(r,1)*z(r,bit);}
static void turn(int n,int bit) {
    int flip=1|bit;
    for(int i=0;i<n;i++) for(int j=0;j<n;j++)
        t[i][j]=z(i,bit)*a[i][j]+q(i,bit)*a[i^flip][j];
    for(int i=0;i<n;i++) for(int j=0;j<n;j++) {
        int v=z(j,bit)*t[i][j]+q(j,bit)*t[i][j^flip];
        if(v%2) __builtin_trap();
        a[i][j]=v/2;
    }
}
static void all(int n) {for(int bit=2;bit<n;bit*=2) turn(n,bit);}
static void setup(int model,int n) {
    for(int i=0;i<n;i++) {
        for(int j=0;j<n;j++) a[i][j]=0;
        a[i][i]=1;
        if(model==1) {
            for(int bit=2;bit<n;bit*=2) if(!(i&bit)) a[i][i]*=19;
        } else if(model==2) a[i][i]=(i<2)?n/2:0;
        else if(model==3) {
            int v=q(i,2);
            for(int bit=4;bit<n;bit*=2) v*=z(i,bit);
            a[i][i^3]=v;
        }
    }
    if(model==1) all(n);
}
static void row(int k,int model,int stage,int n) {
    out("COST");field(k);field(model);field(stage);
    for(int i=0;i<n;i+=2) field(a[i][i]+a[i+1][i+1]);
    out("\n");
}
static int run(void) {
    for(int k=1;k<=5;k++) {
        int n=2<<k;
        for(int model=0;model<(k==1?3:4);model++) {
            setup(model,n);
            all(n);
            row(k,model,0,n); /* entrance parity histogram */
            all(n);
            if(model==2) all(n); /* convert the pure leaves */
            if(model==3) for(int bit=4;bit<n;bit*=2) turn(n,bit);
            all(n);
            row(k,model,1,n); /* recoverable weights */
            int pop[N/2];
            for(int i=0;i<n;i++) for(int j=0;j<n;j++)
                if(i!=j && a[i][j]) return 1;
            for(int i=0;i<n/2;i++) {
                int j=i;
                int w=a[2*i][2*i]+a[2*i+1][2*i+1];
                while(j>0 && pop[j-1]<w) {pop[j]=pop[j-1];j--;}
                pop[j]=w;
            }
            out("COST");field(k);field(model);field(2);
            for(int b=0;b<=k;b++) {
                int L=1<<b, wins=0;
                /* Swap (r,0) with (0,r) for 0<r<L.
                   Enumerate all inputs, including unoccupied work labels. */
                int seen[N*N/4];
                for(int j=0;j<L*n/2;j++) seen[j]=0;
                for(int g=0;g<n/2;g++) for(int r=0;r<L;r++) {
                    int x=g,y=r;
                    if(g<L && (!g || !r)) {x=r;y=g;}
                    if(++seen[x*L+y]!=1) return 2;
                    if(!r && !x) wins+=pop[g];
                }
                field(wins);
            }
            out("\n");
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
