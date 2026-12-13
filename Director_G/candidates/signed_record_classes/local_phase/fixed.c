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
/* Input amplitudes (c,a,b). For test 0 they are the coordinates
   of c I - a A - b B. For test 1 the last two parameters encode
   the tangents of the two angles relative to denominator c. */
static void step(int v[8],int from,int to,int c,int a) {
    int w[8];
    for(int j=0;j<8;j++){
        int i=j^from^to;
        w[j]=c*v[j]-a*z(i,from)*v[i];
    }
    for(int i=0;i<8;i++) v[i]=w[i];
}
static int run(void){
    for(int mode=0;mode<2;mode++)for(int c=mode;c<=3;c++)
    for(int a=-3;a<=3;a++)for(int b=-3;b<=3;b++){
        if(!c&&!a&&!b) continue;
        int v[2][8],M[8][8],D[8][8];
        for(int t=0;t<2;t++){
            for(int i=0;i<8;i++) v[t][i]=i==t;
            if(mode){
                step(v[t],2,4,c,a);step(v[t],1,4,c,b);
            }else{
                v[t][t]=c;v[t][t^6]=-a;v[t][t^5]=-b*z(t,1);
            }
        }
        int tr=0,q=0,u=0,x=0,y=0,d2=0;
        for(int i=0;i<8;i++)for(int j=0;j<8;j++)
            M[i][j]=v[0][i]*v[0][j]+v[1][i]*v[1][j];
        for(int i=0;i<8;i++){
            tr+=M[i][i];
            q-=z(i,4)*z(i,2)*M[i][i^6];
            u+=z(i,4)*z(i,2)*z(i,1)*M[i][i^3];
            x+=z(i,4)*M[i][i];y+=z(i,2)*M[i][i];
            for(int j=0;j<8;j++){
                D[i][j]=M[i][j]-z(i,4)*z(i,2)*z(j,4)*z(j,2)*M[i^6][j^6];
                d2+=D[i][j]*D[i][j];
            }
        }
        out("FIXED");field(mode);field(c);field(a);field(b);
        field(tr);field(q);field(x);field(y);field(u);field(d2);
        for(int bit=1;bit<=4;bit*=2){
            int sq=0;
            for(int i=0;i<8;i++)if(!(i&bit))
                for(int j=0;j<8;j++)if(!(j&bit)){
                    int t=D[i][j]+D[i^bit][j^bit];
                    sq+=t*t;
                }
            field(sq);
        }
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
