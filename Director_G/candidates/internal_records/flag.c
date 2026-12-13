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

/* Exact modular wavefunction polynomials in z, z^p=1.
   Reader initially uniform on the nonzero squares. */
#define M 1000003
static int v[30][60],w[30][60],sum[60],sq[30];
static int mul(int a,int b){return (int)(((long long)a*b)%M);}
static int run(void){
    int primes[9]={7,11,19,23,31,43,47,59,20};
    for(int h=0;h<9;h++){
        int p=primes[h],d=p==20?4:(p-1)/2;
        int phases[4]={0,2,3,9};
        for(int i=0;i<d;i++){
            sq[i]=p==20?phases[i]:(i+1)*(i+1)%p;
            for(int k=0;k<p;k++)v[i][k]=!k;
        }
        for(int a=0;a<p;a++){
            int num=0;
            for(int i=0;i<d;i++)for(int j=0;j<d;j++)
                num+=(p+sq[i]-sq[j])%p==a;
            if(p==20){if(num!=(a?(a%4 && a%5):4))return 3;}
            else if(num!=(a?(p-3)/4:d))return 1;
        }
        int den=d;
        for(int t=1;t<p;t++){
            /* Apply the phase, then keep only the yes projection. */
            for(int k=0;k<p;k++){
                sum[k]=0;
                for(int i=0;i<d;i++){
                    w[i][k]=v[i][(p+k-sq[i])%p];
                    sum[k]=(sum[k]+w[i][k])%M;
                }
            }
            /* Finish all shifts before writing even the first coefficient. */
            for(int k=0;k<p;k++){
                for(int i=0;i<d;i++)
                    v[i][k]=(d*w[i][k]+M-sum[k])%M;
            }
            den=mul(den,d*d);
            int first=0,other=0,poly[20];
            for(int a=0;a<p;a++){
                int coeff=0;
                for(int i=0;i<d;i++)for(int k=0;k<p;k++)
                    coeff=(coeff+mul(v[i][k],v[i][(k+a)%p]))%M;
                if(p==20)poly[a]=coeff;
                else if(!a)first=coeff;
                else if(a==1)other=coeff;
                else if(coeff!=other)return 2;
            }
            if(p==20){
                for(int a=19;a>=8;a--)
                    for(int b=2;b<=8;b+=2){
                        int sign=(b%4)?1:-1;
                        poly[a-b]=(poly[a-b]+M+sign*poly[a])%M;
                    }
                out("FLAG");field(p);field(d);field(t);
                field(5-5*(t%5==0)-4*(t%4==0));field(16);
                for(int i=0;i<8;i++)field(poly[i]);
                field(den);out("\n");
                continue;
            }
            out("FLAG");field(p);field(d);field(t);field((p+1)/4);field(d*d);
            field((first+M-other)%M);field(den);out("\n");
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
