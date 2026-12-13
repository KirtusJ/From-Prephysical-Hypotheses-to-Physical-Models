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
/* A, B, T in descending bit order. Normalization is deferred. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}
static int z(int i,int b){return (i&b)?-1:1;}
/* Exact conjugation at integer multiples of pi/4. Multiplies the trace
   by two regardless of whether the rotation itself needed a sqrt(2).
   The skew word is J on 'from', with an optional X on 'to'. */
static void rotate(int M[8][8],int from,int to,int tick) {
    int tmp[8][8],m=(tick%4+4)%4;
    int c=m==2?0:1,s=m==0?0:m==3?1:-1;
    for(int i=0;i<8;i++)for(int j=0;j<8;j++){
        int u=i^from^to,v=j^from^to;
        tmp[i][j]=(m%2?1:2)*(c*c*M[i][j]+s*s*z(u,from)*z(v,from)*M[u][v]
                    +c*s*(z(u,from)*M[u][j]+z(v,from)*M[i][v]));
    }
    for(int i=0;i<8;i++)for(int j=0;j<8;j++) M[i][j]=tmp[i][j];
}
static int run(void){
    for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++)for(int c=-2;c<=2;c++){
        int avg[8][8],M[8][8];
        for(int i=0;i<8;i++)for(int j=0;j<8;j++) avg[i][j]=0;
        for(int t=0;t<4;t++){
            for(int i=0;i<8;i++)for(int j=0;j<8;j++) M[i][j]=(i==j && i<2);
            rotate(M,4,2,a*t);
            rotate(M,4,0,b*t);
            rotate(M,1,2,c*t);
            for(int i=0;i<8;i++)for(int j=0;j<8;j++) avg[i][j]+=M[i][j];
        }
        out("MEAN");field(a);field(b);field(c);
        int trace=0;
        for(int i=0;i<8;i++) {
            trace+=avg[i][i];
            for(int j=0;j<8;j++){
                if(avg[i][j]!=avg[j][i]) return 3;
                field(avg[i][j]);
            }
        }
        if(trace!=64) return 4;
        out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
