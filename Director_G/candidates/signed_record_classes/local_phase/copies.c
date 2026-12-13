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
/* Each trial is a prescribed sequence on the two input columns.
   Use both senses and five possible integer tangent numerators. */
static void pulse(int *v,int label,int t){
    const int from[4]={1,1,4,2},to[4]={4,2,1,1};
    int w[8],j=from[label],k=to[label];
    for(int i=0;i<8;i++){
        int m=i^j^k;
        w[i]=v[i]+t*z(m,j)*v[m];
    }
    for(int i=0;i<8;i++)v[i]=w[i];
}
static int mean(int v[2][8],int flip,int minus){
    int sum=0;
    for(int s=0;s<2;s++)for(int i=0;i<8;i++){
        int sign=1;
        for(int m=1;m<=4;m*=2)if(minus&m)sign*=z(i,m);
        sum+=sign*v[s][i]*v[s][i^flip];
    }
    return sum;
}
static int pop(int j){int n=0;for(;j;j>>=1)n+=j&1;return n;}
static int run(void){
    for(int seq=0;seq<256;seq++){
        int v[2][8]={{1},{0,1}},den=2;
        for(int k=0;k<4;k++){
            int t=(seq+2*k)%5-2;
            den*=1+t*t;
            for(int s=0;s<2;s++)pulse(v[s],(seq>>(2*k))&3,t);
        }
        out("COPY");field(0);field(seq);field(den);
        if(mean(v,0,0)!=den)return 2;
        for(int o=0;o<2;o++){
            int h=mean(v,o?3:5,7);
            int x=mean(v,o?5:3,0);
            int a=mean(v,0,o?4:2);
            field(h);field(x);field(a);field(x*x+a*a-h*h);
        }
        out("\n");
    }
    /* For a diagonal plane, contract with the normalized symmetric
       vector in each weight space by summing projector diagonals. */
    for(int n=1;n<=8;n++)for(int f=4;f<=8;f++){
        int sum=0;
        for(int k=0;k<=n;k++){
            int mult=0,value=0;
            for(int j=0;j<(1<<n);j++)if(pop(j)==k){
                int a=1;
                for(int i=0;i<n;i++)a*=((j>>i)&1)?8-f:f;
                mult++;value+=a;
            }
            if(!mult||value%mult)return 3;
            sum+=value/mult;
        }
        out("COPY");field(1);field(n);field(f);field(sum);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
