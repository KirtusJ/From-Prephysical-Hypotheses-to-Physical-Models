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

/* Each state is (phase, position A, position B, bits, rotor).
   bits packs the two independent payloads. */
static int seen[20000], indeg[20000];
static int gcd(int a,int b){while(b){int x=a%b;a=b;b=x;}return a;}
static int trial(int P,int A,int B,int h,int g,int *stat){
    int L=P*A*B,N=12*L,K=0;
    if(N>20000 || gcd(A,B)*gcd(P,A*B)!=1)return 1;
    for(int s=0;s<P;s++)K+=((h>>((s+1)%P))^(g>>((s+2)%P)))&1;
    for(int j=0;j<N;j++){seen[j]=0;indeg[j]=0;}
    int cycles=0,positive=0,negative=0,stationary=0,signedSum=0;
    for(int k=0;k<N;k++)if(!seen[k]){
        int x=k,len=0,sum=0,start=0;
        do{
            if(x<0 || x>=N || seen[x]++)return 2;
            int w=x%3,l=x/3,z=l%4,b=(l/4)%B,a=(l/4/B)%A,s=l/4/B/A;
            int move=0,diff=(z^(z>>1))&1;
            if(!a && !b){
                move=-diff;
                if(!start)start=1-2*diff;
                if(start!=1-2*diff)return 3;
            }
            if(a==3 && b==3)move=diff;
            if(a==1 || a==P+1)z^=(h>>s)&1;
            if(b==2 || b==P+2)z^=2*((g>>s)&1);
            sum+=move;len++;
            x=(((((s+1)%P*A+(a+1)%A)*B+(b+1)%B)*4+z)*3+(w+move+3)%3);
            if(x<0 || x>=N || indeg[x]++)return 4;
        }while(x!=k);
        if(!start || len!=L*(3/gcd(3,K)) || sum*L!=start*K*len || sum%3)return 5;
        cycles++;positive+=sum>0;negative+=sum<0;stationary+=sum==0;signedSum+=sum;
    }
    if(cycles!=4*gcd(3,K) || positive!=negative || signedSum ||
       (stationary>0)!=(K==0))return 6;
    stat[0]++;stat[1]+=N;stat[2]+=cycles;stat[3]+=positive;
    stat[4]+=negative;stat[5]+=stationary;stat[6]+=(K>0 && K%3==0);stat[7]+=K;
    return 0;
}
static int run(void){
    int left[]={0,0,0,5,7,7,11,9,11};
    int right[]={0,0,0,7,9,8,13,10,13};
    for(int P=3;P<=8;P++)for(int mode=0;mode<=1;mode++){
        if(mode && P>5)continue;
        int stats[8]={0,0,0,0,0,0,0,0};
        int n=1<<P;
        for(int h=0;h<n;h++)for(int i=0;i<(mode?n:1);i++){
            int rc=trial(P,left[P],right[P],h,mode?i:h,stats);
            if(rc)return rc;
        }
        out("CURRENT");field(P);field(left[P]);field(right[P]);field(mode);
        for(int j=0;j<8;j++)field(stats[j]);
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
