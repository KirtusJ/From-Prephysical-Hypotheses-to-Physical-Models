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

/* Both nonlinear rules fix the zero slice. Ring coordinates are explicit. */
static int f[512],gap[512],mate[512];
static int run(void){
    for(int w=3;w<=9;w++)for(int law=0;law<=1;law++){
        int M=1<<w;
        for(int a=0;a<M;a++){
            int l=((a<<1)&(M-1))|(a>>(w-1));
            int r=(a>>1)|((a&1)<<(w-1));
            f[a]=law?(a&(l^r)):(a^(l&r));
        }
        int weight=0;
        for(int s=0;s<M;s++){
            int x=0,y=s,t=1;
            while(y){
                int z=x^f[y];x=y;y=z;
                if(++t>M*M)return 1;
            }
            gap[s]=t;mate[s]=x;weight+=t;
            if(weight>M*M)return 2;
        }
        for(int s=0;s<M;s++)
            if(mate[mate[s]]!=s || gap[mate[s]]!=gap[s])return 3;
        for(int L=1;L<=48;L++){
            int first=0,live=0,sym=0,accepted=0;
            for(int s=0;s<M;s++){
                int x=0,y=s;
                for(int t=1;t<L;t++){int z=x^f[y];x=y;y=z;}
                if((y==0)!=(L%gap[s]==0))return 4;
                if(!y){
                    accepted++;
                    if(x==s)sym++;
                    if(s)live++;
                }
                if(gap[s]==L)first++;
            }
            if((accepted-sym)%2 || live+1!=accepted)return 5;
            out("RIMS");field(w);field(law);field(L);field(first);
            field(accepted);field(sym);field(weight);out("\n");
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
