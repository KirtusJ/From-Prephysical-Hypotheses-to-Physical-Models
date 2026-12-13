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

static int seen[3528];
static int phase(int p,int L,int h,int *stat){
    int R=p+2,k=p/2,N=L*p*p*R,b=0;
    if(N>3528)return 1;
    for(int t=0;t<L;t++)b+=(h>>t)&1;
    for(int j=0;j<N;j++)seen[j]=0;
    int active=(b%p)!=0 && ((L-b)%p)!=0;
    int pos=0,neg=0;
    for(int i=0;i<N;i++)if(!seen[i]){
        int v=i,len=0,sum=0;
        do{
            if(v<0 || v>=N || seen[v]++)return 2;
            int z=v%R,q=v/R,x=q%p,y=(q/p)%p,t=q/p/p;
            int inc=0;
            if((h>>t)&1)y=(y+1)%p;
            else{
                if(!y)inc=(x<k?k-p:k);
                x=(x+1)%p;
            }
            sum+=inc;
            z=(z+inc+R)%R;
            v=(((t+1)%L*p+y)*p+x)*R+z;
            len++;
        }while(v!=i);
        if(sum%R || (sum*p*L)%len)return 3;
        int D=sum*p*L/len;
        if((D!=0)!=active)return 4;
        if(D>0)pos+=len;
        if(D<0)neg+=len;
        stat[0]+=len;
        stat[1]+=(D==0)*len;
        stat[2]+=(D>0)*len;
        stat[3]+=(D<0)*len;
        stat[4]+=(D==1 || D==-1)*len;
        stat[5]+=(D && D%R==0)*len;
        stat[6]++;
    }
    if(active && (!pos || !neg))return 5;
    return 0;
}
static int run(void){
    for(int p=3;p<=7;p+=2)for(int L=1;L<=p+1;L++){
        int stat[7]={0,0,0,0,0,0,0};
        for(int h=0;h<(1<<L);h++){
            int rc=phase(p,L,h,stat);
            if(rc)return rc;
        }
        out("DIAL");field(p);field(L);
        for(int j=0;j<7;j++)field(stat[j]);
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
