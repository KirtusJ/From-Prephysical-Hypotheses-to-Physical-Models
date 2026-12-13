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

/* Four symbols 0,1,w,1+w. w^2=w+1. High nonzero digit of a direction is 1. */
static int mul[4][4]={{0,0,0,0},{0,1,2,3},{0,2,3,1},{0,3,1,2}};
static int hit[342][1024],dirs[342];
static int norm(int x){while(x>3)x>>=2;return x==1;}
static int nonzero(int v,int x){
    int y=0;
    while(v){y^=mul[v&3][x&3];v>>=2;x>>=2;}
    return !!y;
}
static int run(void){
    for(int m=2;m<=5;m++){
        int M=1<<(2*m),n=0;
        for(int v=1;v<M;v++)if(norm(v))dirs[n++]=v;
        if(3*n+1!=M || dirs[4]!=7)return 1;
        for(int t=0;t<n;t++){
            int sum=0;
            for(int i=0;i<M;i++){
                hit[t][i]=nonzero(dirs[t],i);sum+=hit[t][i];
            }
            if(4*sum!=3*M)return 2;
            for(int u=0;u<t;u++){
                int both=0;
                for(int i=0;i<M;i++)both+=hit[t][i]*hit[u][i];
                if(16*both!=9*M)return 3;
            }
        }
        /* Walk every tick on both full cycles. Ready and inverted launches. */
        for(int start=0;start<2;start++){
            int s=0,x=0,r=start,phase=0,tally=0,five=0,checksum=0;
            int period=2*M*(n+1);
            for(int j=0;j<period;j++){
                if(phase==0){
                    if(s!=(j/(n+1))%2 || x!=j/(2*(n+1)) || r!=start)return 4;
                    tally=five=checksum=0;
                }
                if(phase<n){
                    int ok=hit[phase][x],signal=s^(!ok);
                    tally+=ok;checksum+=ok*(phase+1);
                    if(phase<5){
                        five+=ok;r^=signal^(phase==4);
                    }
                    phase++;
                    if(phase>=5 && r!=(s^start))return 5;
                }else{
                    if(five!=0 && five!=4)return 6;
                    if(!start && !s){
                        out("PROJ");field(m);field(x);field(n);field(tally);
                        field(five);field(checksum);field(period);out("\n");
                    }
                    r^=s;x=(x+s)%M;s^=1;phase=0;
                }
            }
            if(phase || s || x || r!=start)return 7;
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
