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

/* Contact score for all permutation pairs through q=5.
   Generate larger attaining examples with a physical three-state rotor. */
static int f[2][20];
static void unrank(int q,int a,int letter){
    int used=0;
    for(int i=0;i<q;i++){
        int k=a%(q-i),j=0;
        a/=q-i;
        while(j<q){
            if(!(used&(1<<j)) && !k--)break;
            j++;
        }
        f[letter][i]=j;used|=1<<j;
    }
}
static int quiet(int b,int r){
    int mask=0;
    for(int i=0;i<r;i++)
        for(int x=i;!(mask&(1<<x));x=f[b][x])mask|=1<<x;
    return mask;
}
static int judge(int q,int r,int *out){
    int d[2]={quiet(0,r),quiet(1,r)},all=d[0]|d[1],seen=0;
    int below[2]={0,0},above[2]={1,1};
    for(int j=0;j<q;j++)if(!(seen&(1<<j))){
        int on[2]={0,0},b=0,x=j,t=0;
        do{
            if(!b)seen|=1<<x;
            on[0]+=!(all&(1<<x));
            on[1]+=!(d[b]&(1<<x));
            x=f[b][x];b^=1;++t;
            if(t>2*q)return 1;
        }while(x!=j || b);
        for(int k=0;k<2;k++){
            int diff=2*q*on[k]-(2*q-2*r-2+k)*t;
            above[k]&=diff>0;below[k]|=diff<0;
        }
    }
    for(int k=0;k<2;k++){
        if(above[k])return 2;
        out[k]+=!below[k];
    }
    return 0;
}
static int example(int q,int r,int k){
    for(int i=0;i<q;i++){
        f[0][i]=(i<r?i:(i==q-1?r:i+1));
        f[1][i]=(i>r?i:(i==r?0:i+1));
    }
    for(int b=0;b<2;b++)for(int i=0;i<r;i++){
        int x=i;
        for(int j=0;j<=q;j++){
            if(x>r || (k && !b && x==r))return 0;
            x=f[b][x];
        }
    }
    int N=6*q,seen[120],cycles=0;
    for(int i=0;i<N;i++)seen[i]=0;
    for(int j=0;j<N;j++)if(!seen[j]){
        int t=0,z=j,on=0;
        do{
            if(z<0 || z>=N || seen[z]++)return 0;
            int b=z%2,x=(z/2)%q,y=z/2/q;
            int a=x>r || (k && !b && x==r);
            on+=a;t++;
            z=2*(q*((y+a)%3)+f[b][x])+(1-b);
        }while(z!=j);
        if(2*q*on!=(2*q-2*r-2+k)*t)return 0;
        cycles++;
    }
    return cycles;
}
static int run(void){
    int m=1;
    for(int q=2;q<=20;q++){
        if(q<=5)m*=q;
        for(int r=1;r<q;r++){
            int both[2]={0,0};
            if(q<=5){
                for(int j=0;j<m;j++)for(int k=0;k<m;k++){
                    unrank(q,j,0);unrank(q,k,1);
                    if(judge(q,r,both))return 1;
                }
                if(!both[0] || !both[1])return 2;
            }
            int u=example(q,r,0),v=example(q,r,1);
            if(!u || !v)return 3;
            out("SWITCH");field(q);field(r);field(q<=5?m*m:0);
            field(both[0]);field(both[1]);field(u);field(v);out("\n");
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
