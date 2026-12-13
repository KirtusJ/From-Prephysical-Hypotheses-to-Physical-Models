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

/* T is a full-cycle shift chosen from all reversible binary feedbacks.
   Each trial uses a short four-position loop with two contacts. */
static int tick(int i,int d,int table,int rival,int wrong){
    int r=i%3,x=i/3,v=x%4,w=x/4,h=1<<(d-1);
    if(v==0){
        int a=w/h,s=w%2;
        r=(r+(wrong ? a : s))%3;
        if(rival)w^=(a^s)*(h+1);
        w=2*(w%h)+((w/h)^((table>>(w%h))&1));
        if(rival)w^=((w/h)^(w%2))*(h+1);
    }
    if(v==2)r=(4+r-((w>>1)&1))%3;
    return 3*(4*w+(v+1)%4)+r;
}
static int verify(int d,int table,int rival,int wrong,int *bins){
    int n=12<<d,wheel[96],seen[384];
    for(int i=0;i<n;i++)seen[i]=0;
    int x=0,size=n/4;
    for(int t=0;t<n;t++){
        if(x<0 || x>=n || seen[x]++)return 1;
        if(t%4==0)wheel[t/4]=x%3;
        x=tick(x,d,table,rival,wrong);
    }
    if(x)return 2;
    for(int j=0;j<size;j++){
        int k;
        for(k=1;k<=d;k++){
            int y=wheel[(j+k)%size];
            if(y==wheel[(j+k-1)%size] || (k>1 && y==wheel[(j+k-2)%size]))break;
        }
        if((k>d)!=(rival==wrong))return 3;
        if(rival && !wrong)bins[k]++;
    }
    return 0;
}
static int run(void){
    for(int d=3;d<=5;d++){
        int n=1<<d,h=n/2,total=0,bins[6]={0,0,0,0,0,0};
        for(int table=0;table<1<<h;table++){
            int x=0,len=0;
            do{
                x=2*(x%h)+((x/h)^((table>>(x%h))&1));
                ++len;
            }while(x);
            if(len!=n)continue;
            total++;
            for(int rival=0;rival<=1;rival++)for(int wrong=0;wrong<=1;wrong++){
                int result=verify(d,table,rival,wrong,bins);
                if(result)return result;
            }
        }
        if(!bins[d])return 4;
        out("WHEEL");field(d);field(total);field(n*total*3);
        for(int j=1;j<=d;j++)field(bins[j]);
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
