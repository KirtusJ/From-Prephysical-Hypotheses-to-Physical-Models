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

static unsigned par(unsigned x){
    unsigned p=0; while(x){p^=1;x&=x-1;} return p;
}
static unsigned seen[4096];
static int run(void){
    for(int d=3;d<=12;++d){
        unsigned h=1u<<(d-1), n=2*h;
        for(unsigned tap=0;tap<h;++tap){
            unsigned x=1,len=0;
            do{
                x=((x&(h-1))<<1)|((x>=h)^par(x&tap));
                ++len;
            }while(x!=1 && len<n);
            if(len>=n) return 2;
            if(len!=n-1)continue;
            out("STREAM");field(1);field((int)(d));field((int)(tap));
            for(unsigned join=0;join<2;++join){
                for(unsigned i=0;i<n;i++)seen[i]=0;
                x=1;len=0;
                while(!seen[x]){
                    seen[x]=1;
                    unsigned y=x&(h-1);
                    unsigned z=(y<<1)|((x>=h)^par(y&tap)^(join && !y));
                    if((z>>1)!=y) return 3;
                    x=z;++len;
                }
                unsigned miss=0;
                for(unsigned i=0;i<n;i++)if(seen[i]&&!seen[i^1])++miss;
                if(x!=1 || len!=n-1+join || miss+join!=1) return 4;
                field((int)(len));field((int)(miss));
            }
            out("\n");
        }
    }
    for(int d=3;d<=5;++d){
        unsigned h=1u<<(d-1),n=2*h,cycles=0,exact=0,near=0,linearSize=0;
        for(unsigned table=0;table<(1u<<h);++table){
            for(unsigned i=0;i<n;i++)seen[i]=0;
            for(unsigned a=0;a<n;a++){
                if(seen[a])continue;
                unsigned x=a,len=0,missing=0,tag=a+1;
                do{
                    if(seen[x])return 5;
                    seen[x]=tag;++len;
                    unsigned y=x&(h-1);
                    x=(y<<1)|((x>=h)^((table>>y)&1));
                }while(x!=a);
                for(unsigned i=0;i<n;i++)if(seen[i]==tag && seen[i^1]!=tag)++missing;
                if((!missing)!=(len==n) || (len==n && !par(table)))return 6;
                ++cycles; exact+=len==n; near+=missing==1; linearSize+=len==n-1;
            }
        }
        out("STREAM");field(2);field((int)(d));field((int)(1u<<h));field((int)(cycles));field((int)(exact));
        field((int)(near));field((int)(linearSize));out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
