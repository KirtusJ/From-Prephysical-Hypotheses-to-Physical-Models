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

/* Query time is unknown. A lookup table is built for the clock only.
   Rows record exact success numerators and denominators. */
static int run(void){
    int cnt[24],phase[24],mult[24],dual[24][24];
    for(int n=2;n<=24;n++)for(int b=1;b<=n;b++){
        int H=0,S=0;
        for(int j=0;j<b;j++){
            int a=j+1;
            cnt[j]=0;phase[j]=0;S+=a;H+=a*a;
        }
        int tick=0;
        for(int t=0;t<n;t++){
            cnt[tick]++;
            tick=(tick+1)%b;
            int aligned=0;
            for(int j=0;j<b;j++){
                if(phase[j]!=t*j%n)return 1;
                aligned+=j+1;
                phase[j]=(phase[j]+j)%n;
            }
            if(aligned!=S)return 2;
        }
        int worst=0,avg=0;
        for(int j=0;j<b;j++){
            if(!cnt[j] || phase[j])return 3;
            if(cnt[j]>worst)worst=cnt[j];
            avg+=1;
            /* Nontrivial character sums vanish. The histogram of exponents
               is invariant under addition of the frequency. */
            if(j){
                for(int l=0;l<n;l++)mult[l]=0;
                for(int t=0;t<n;t++)mult[t*j%n]++;
                for(int l=0;l<n;l++)if(mult[l]!=mult[(l+j)%n])return 4;
            }
        }
        /* Sum the two-coordinate positive forms (x_i-x_j)^2.
           Complex phases only conjugate this certificate by a diagonal unitary. */
        for(int i=0;i<b;i++)for(int j=0;j<b;j++)dual[i][j]=0;
        for(int i=0;i<b;i++)for(int j=i+1;j<b;j++){
            int g=(i+1)*(j+1);
            dual[i][i]+=g;dual[j][j]+=g;
            dual[i][j]-=g;dual[j][i]-=g;
        }
        for(int i=0;i<b;i++)for(int j=0;j<b;j++)
            if(dual[i][j]!=(i+1)*((i==j?S:0)-(j+1)))return 5;
        if(n>worst*avg || S*S>n*H)return 6;
        out("CLOCK");field(n);field(b);field(worst);field(avg);
        field(S*S);field(n*H);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
