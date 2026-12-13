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
/* n up to 8. Bits 0 and 1 are A,B. Bit 2 is in the block
   of B and carries the second J in the final hidden word. */
#define LIM 256
static int M[LIM][LIM],tmp[LIM][LIM],avg[LIM][LIM];
static int parity(int x) {
    x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;return x&1;
}
static int count(int x){
    int r=0;
    while(x){x&=x-1;r++;}
    return r;
}
static void rotate(int N,int mask,int jbit,int tick){
    int c=tick==2?0:1,s=tick==0?0:tick==3?1:-1;
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        int u=i^mask,v=j^mask;
        tmp[i][j]=(tick%2?1:2)*(c*c*M[i][j]+s*s*z(u,jbit)*z(v,jbit)*M[u][v]
                    +c*s*(z(u,jbit)*M[u][j]+z(v,jbit)*M[i][v]));
    }
    for(int i=0;i<N;i++)for(int j=0;j<N;j++) M[i][j]=tmp[i][j];
}
static void blocks(int n,int left){
    int N=1<<n,L=1|(((1<<(left-1))-1)<<3),R=(N-1)^L;
    for(int i=0;i<N;i++) for(int j=0;j<N;j++) avg[i][j]=0;
    for(int t=0;t<4;t++){
        for(int i=0;i<N;i++)for(int j=0;j<N;j++)M[i][j]=(i==j && !(i&3));
        rotate(N,L,1,t);
        rotate(N,R,4,t);
        for(int i=0;i<N;i++)for(int j=0;j<N;j++) avg[i][j]+=M[i][j];
    }
    int tr=0,zz=0,h=0,sq=0,bad=0,visible=0;
    for(int i=0;i<N;i++){
        tr+=avg[i][i];
        zz+=z(i,1)*z(i,2)*avg[i][i];
        h+=z(i,2)*z(i,4)*avg[i][i^(N-1)];
        for(int j=0;j<N;j++){
            int aim=(i==j)*(4+2*z(i,1)*z(i,2)) + ((i^j)==N-1)*2*z(i,2)*z(i,4);
            bad+=(avg[i][j]!=aim);
            tmp[i][j]=avg[i][j]-z(i,1)*z(i,2)*z(j,1)*z(j,2)*avg[i^3][j^3];
            sq+=tmp[i][j]*tmp[i][j];
        }
    }
    for(int b=1;b<N;b*=2)for(int i=0;i<N;i++)if(!(i&b))
        for(int j=0;j<N;j++)if(!(j&b))
            visible+=(tmp[i][j]+tmp[i^b][j^b]!=0);
    out("ARITY");field(n);field(left);field(tr);field(zz);field(h);field(sq);
    field(bad);field(visible);out("\n");
}
/* A real word has X mask x, Z mask z and a J wherever both are set.
   Count nonzero commutators by product weight at one below threshold. */
static void survey(int n){
    int N=1<<n,k=(n-1)/2,lo=0,hi=0,small=0,large=n+1;
    for(int x=0;x<N;x++)for(int b=0;b<N;b++)if(parity(x&b) && count(x|b)<=k){
        if(parity(x&3)){
            int w=count(x|(b^3));lo++; if(w>small) small=w;
        }
        /* Enumerate all full symmetric words, including those commuting with Q. */
        for(int u=0;u<N;u++)for(int mask=u;;mask=(mask-1)&u){
            int v=(N-1-u)|mask;
            if(!parity(u&v) && parity((x&v)^(b&u))){
                int w=count((x^u)|(b^v));hi++;if(w<large)large=w;
            }
            if(!mask) break;
        }
    }
    out("ARITY");field(n);field(0);field(k);field(lo);field(hi);field(small);field(large);out("\n");
}
static int run(void){
    for(int n=3;n<=8;n++){
        for(int a=1;a<=n-2;a++) blocks(n,a);
        if(n<=7) survey(n);
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
