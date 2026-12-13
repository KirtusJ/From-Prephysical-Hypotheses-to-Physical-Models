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

/* Group each source by the representative obtained by zeroing
   all entries outside its encountered set. */
static int tally[2048],card[2048];
static int gcd(int x,int y){while(y){int t=x%y;x=y;y=t;}return x;}
static int run(void){
    for(int p=2;p<=11;p++)for(int a=0;a<p;a++)for(int c=0;c<p;c++){
        int n=1<<p,min=p,max=0,classes=0,one=0,whole=0,last=0;
        for(int h=0;h<n;h++){tally[h]=0;card[h]=0;}
        for(int h=0;h<n;h++){
            int s=0,m=0,used=0,v=0,t=0,first=0;
            do{
                int b=m^((h>>s)&1);
                if(!(used&(1<<s))){used|=1<<s;++v;first=t+1;}
                s=(s+(b?c:a))%p;
                m=b;
                if(++t>2*p)return 1;
            }while(s || m);
            int key=used&h;
            if(!tally[key]){card[key]=v;classes++;}
            if(card[key]!=v)return 2;
            ++tally[key];
            if(v<min)min=v;
            if(v==p){
                whole++;
                if(first>last)last=first;
            }
        }
        for(int i=0;i<n;i++)if(tally[i]){
            if(tally[i]!=(1<<(p-card[i])))return 3;
            if(tally[i]>max)max=tally[i];
            if(tally[i]==1)one++;
        }
        int bound=p;
        for(int x=1;x<=p;x++)for(int y=0;y+x<=p;y++)
            if(!((a*x+c*y)%p) && x+y<bound)bound=x+y;
        int all=gcd(p,a)==1 && (c==0 || c==a);
        if(bound!=min || one!=whole || (whole==n)!=all ||
           (all && last!=(c?p:2*p-1)))return 4;
        out("CONTACT");field(p);field(a);field(c);field(min);field(max);
        field(classes);field(one);field(last);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
