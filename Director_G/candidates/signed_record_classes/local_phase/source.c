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
/* Basis |A B T>, A the high bit. Two unnormalized vectors have
   squared lengths 2(m^2+n^2), 4. Weight the second by r. */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}
static int z(int i,int b){return (i&b)?-1:1;}
/* Append two actual contacts, with the sign of J taken at its input.
   Common amplitude denominator 2. No dephasing inserted between gates. */
static void contact(int *v,int from,int to) {
    int tmp[8];
    for(int i=0;i<8;i++){
        int j=i^from^to;
        tmp[i]=v[i]-z(j,from)*v[j];
    }
    for(int i=0;i<8;i++) v[i]=tmp[i];
}
static int run(void){
    for(int m=1;m<=7;m++)for(int n=0;n<=m;n++)for(int r=0;r<=m*n;r++){
        int u[8]={m,n,0,0,0,0,-m,n},v[8]={-1,1,0,0,0,0,-1,-1};
        int D[8][8],M[8][8],tr=0,signal=0;
        for(int i=0;i<8;i++)for(int j=0;j<8;j++)
            M[i][j]=u[i]*u[j]+r*v[i]*v[j];
        for(int i=0;i<8;i++){
            tr+=M[i][i];
            /* X_A J_B J_T is a real symmetric involution. */
            signal+=z(i,2)*z(i,1)*M[i][i^7];
            for(int j=0;j<8;j++)
                D[i][j]=M[i][j]-z(i,4)*z(i,2)*z(j,4)*z(j,2)*M[i^6][j^6];
        }
        out("HIDE");field(m);field(n);field(r);field(tr);field(signal);
        for(int b=1;b<=4;b*=2){
            int square=0;
            for(int i=0;i<8;i++)if(!(i&b))
                for(int j=0;j<8;j++)if(!(j&b)){
                    int t=D[i][j]+D[i^b][j^b];
                    square+=t*t;
                }
            field(square);
        }
        out("\n");
    }
    /* m=0 marks a contact experiment. order=1 reverses the gates. */
    for(int order=0;order<2;order++) for(int k=0;k<=10;k++){
        int a[8]={1,0,0,0,0,0,0,0},b[8]={0,1,0,0,0,0,0,0};
        for(int turn=0;turn<2;turn++){
            int from=(turn==order)?4:1,to=(turn==order)?2:4;
            contact(a,from,to);contact(b,from,to);
        }
        int M[8][8],D[8][8],signal=0,tr=0;
        for(int i=0;i<8;i++)for(int j=0;j<8;j++)
            M[i][j]=(10+k)*a[i]*a[j]+(10-k)*b[i]*b[j];
        for(int i=0;i<8;i++){
            tr+=M[i][i];
            signal+=z(i,4)*z(i,2)*z(i,1)*M[i][i^3];
            for(int j=0;j<8;j++){
                D[i][j]=M[i][j]-z(i,4)*z(i,2)*z(j,4)*z(j,2)*M[i^6][j^6];
                if(order && D[i][j]) return 3;
            }
        }
        out("HIDE");field(0);field(order);field(k);field(tr);field(signal);
        for(int bit=1;bit<=4;bit*=2){
            int square=0;
            for(int i=0;i<8;i++)if(!(i&bit))
                for(int j=0;j<8;j++)if(!(j&bit)){
                    int t=D[i][j]+D[i^bit][j^bit];
                    square+=t*t;
                }
            field(square);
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
