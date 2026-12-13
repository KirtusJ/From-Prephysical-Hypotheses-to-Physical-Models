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

/* Source port 0,1,2. Memory k phase modes and N positions for each nonzero input.
   An integer exponent in the memory marks a phase, not a classical value. */
static int run(void){
    for(int n=2;n<=32;n*=2)for(int k=1;k<=n;k++){
        int dim=k+2*n;
        int next[288],count[288],phase[32];
        for(int i=0;i<3*dim;i++){next[i]=i;count[i]=0;}
        for(int j=0;j<k;j++)phase[j]=0;
        /* For each nonzero symbol s, ket |s,R> is the UNIFORM
           superposition of its k launch modes. The table permutes the
           launch mode representing R in a rotated basis in that sector. */
        for(int s=1;s<3;s++){
            int start=s*dim,age=k+(s-1)*n;
            next[start]=age;
            for(int t=0;t<n;t++)next[age+t]=(t+1==n?start:age+t+1);
        }
        for(int i=0;i<3*dim;i++)if(++count[next[i]]!=1)return 1;
        int a=dim,b=dim*2,wrong=0,diag=0;
        for(int t=1;t<=n;t++){
            a=next[a];b=next[b];
            if(a!=k+t-1 || b!=k+n+t-1)return 2;
            for(int j=0;j<k;j++)phase[j]=(phase[j]+j)%n;
            int norm[16],bad[16];
            for(int h=0;h<n/2;h++)norm[h]=bad[h]=0;
            for(int l=1;l<=n;l++){
                for(int j=0;j<k;j++){
                    int e=(phase[j]+n*n-l*j)%n;
                    if(l==t){if(e)return 3;diag++;}
                    for(int i=0;i<k;i++){
                        int r=(e-phase[i]+n+l*i)%n;
                        norm[r%(n/2)]+=r<n/2?1:-1;
                    }
                }
            }
            if(norm[0]!=k*n)return 4;
            for(int j=1;j<n/2;j++)if(norm[j])return 5;
            for(int j=0;j<k;j++){
                int e=(phase[j]+t*j)%n;
                bad[e%(n/2)]+=e<n/2?1:-1;
            }
            for(int j=0;j<n/2;j++)wrong+=bad[j]*bad[j];
        }
        if(next[a]!=dim || next[b]!=2*dim)return 6;
        out("PORT");field(n);field(k);field(dim);field(diag);field(wrong);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
