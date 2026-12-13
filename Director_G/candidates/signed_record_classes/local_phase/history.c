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
/* Real columns, each turn (I-J_from X_to)/sqrt(2). */
static void turn(int *v,int from,int to){
    int w[8];
    for(int i=0;i<8;i++){
        int j=i^from^to;
        w[i]=v[i]-z(j,from)*v[j];
    }
    for(int i=0;i<8;i++)v[i]=w[i];
}
static void matrix(int mirror,int bit){
    int a=mirror?2:4, b=mirror?4:2;
    int v[2][8]={{1},{0,1}};
    for(int t=0;t<2;t++){
        turn(v[t],1,a);
        turn(v[t],1,bit?a:b);
        turn(v[t],1,bit?a:b);
        turn(v[t],b,1);
    }
    for(int i=0;i<8;i++){
        out("HIST");field(0);field(mirror);field(bit);field(i);
        for(int j=0;j<8;j++)field(v[0][i]*v[0][j]+v[1][i]*v[1][j]);
        out("\n");
    }
}
static int recurrence(int phase){
    int a=0,b=0,c=0;
    for(int i=0;i<phase;i++){
        int d=a^(b|(1-c));a=b;b=c;c=d;
    }
    return c;
}
/* Ternary digit 0,1,2 means erase A,B,T. Return 2*N*2^k times TV. */
static int distance(int n,int pattern,int law){
    int N=law==0?8:(law==1?2:(1<<((n+1)/2)));
    volatile int h[256];int M=1;
    for(int i=0;i<(1<<n);i++)h[i]=0;
    for(int seed=0;seed<N;seed++){
        int label=0,t=pattern;M=1;
        for(int i=0;i<n;i++,t/=3)if(t%3==(i&1)){
            int b=law==0?recurrence(seed+i):(law==1?seed:((seed>>(i/2))&1));
            label+=M*b;M*=2;
        }
        h[label]++;
    }
    int sum=0;
    for(int j=0;j<M;j++){int x=h[j]*M-N;sum+=x<0?-x:x;}
    return sum;
}
static int run(void){
    for(int m=0;m<2;m++)for(int b=0;b<2;b++)matrix(m,b);
    for(int n=1,size=3;n<=6;n++,size*=3)for(int pat=0;pat<size;pat++){
        out("HIST");field(1);field(n);field(pat);
        for(int l=0;l<3;l++)field(distance(n,pat,l));
        out("\n");
    }
    for(int n=7;n<=8;n++)for(int r=0;r<3;r++){
        int pat=0;
        for(int i=n-1;i>=0;i--)pat=3*pat+(r==2?(i&1):r);
        out("HIST");field(1);field(n);field(pat);
        for(int l=0;l<3;l++)field(distance(n,pat,l));
        out("\n");
    }
    for(int a=0;a<8;a++){
        out("HIST");field(2);field(7*a);
        for(int j=0;j<7;j++)field(recurrence((7*a+j)%8));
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
