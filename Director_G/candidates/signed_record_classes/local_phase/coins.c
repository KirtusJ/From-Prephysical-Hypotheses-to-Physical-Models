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
/* Count calibrations. Inputs are masked bits, probabilities are exact.
   A coefficient is constructed by averaging over distinct ordered pairs.
   Intermediate contributions may be negative. Only the complete conditional
   row can be used as a probability distribution. */
typedef long long I;
static void field(I z) {
    out(" ");
    if(z<0){out("-");z=-z;}
    if(z<=4000000000LL) number((unsigned)z);
    else {
        char a[24]; int j=23;a[j]=0;
        do {a[--j]=(char)('0'+(int)(z%10));z/=10;}while(z);
        out(a+j);
    }
}
static void conditional(int n,int mask,int q,I r[4]){
    for(int i=0;i<4;i++) r[i]=0;
    for(int a=0;a<n;a++) for(int b=0;b<n;b++) if(a!=b){
        int x=(mask>>a)&1,y=(mask>>b)&1;
        if(x&&y) r[0]+=24;
        else if(!x&&!y) {r[0]+=12;r[1]+=12;}
        else {r[0]+=q;r[2]+=18-q;r[3]+=6;}
    }
}
static int run(void) {
    const int coeff[]={-12,-10,-9,-6,0,12,15};
    const int setting[]={0,2,7,13,18,20};
    for(int t=0;t<7;t++){
        int q=coeff[t];
        for(int n=2;n<=6;n++){
            I low=1000000;
            for(int mask=0;mask<(1<<n);mask++){
                I r[4],sum=0;
                conditional(n,mask,q,r);
                for(int i=0;i<4;i++) {
                    sum+=r[i];
                    if(i && r[i]<0) return 1;
                }
                if(sum!=24*n*(n-1)) return 2;
                if(r[0]<low)low=r[0];
            }
            out("COIN");field(t);field(n);field(low);out("\n");
        }
        for(int j=0;j<6;j++){
            int p=setting[j];
            I total[4]={0,0,0,0};
            for(int mask=0;mask<64;mask++){
                I w=1,r[4];
                conditional(6,mask,q,r);
                for(int a=0;a<6;a++)w*=mask&(1<<a)?p:(20-p);
                for(int i=0;i<4;i++){
                    if(r[i]<0)return 3;
                    total[i]+=w*r[i];
                }
            }
            out("COIN");field(t);field(20+p);
            I sum=0;
            for(int i=0;i<4;i++){field(total[i]);sum+=total[i];}
            out("\n");
            if(sum!=46080000000LL)return 4;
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
