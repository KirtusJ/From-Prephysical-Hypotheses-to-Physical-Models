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

static int run(void){
    int prime[]={2,3,5,7,11};
    for(int j=0;j<5;j++){
        int p=prime[j],n=p*p;
        for(int L=2;L<=p+1;L++){
            int blind=0,sharp=0,same=0,wrap=0,peak=0;
            for(int word=1;word<(1<<L)-1;word++){
                int cur[121],rot[121],ones=0;
                for(int k=0;k<n;k++){cur[k]=0;rot[k]=(word+k)%3;}
                int x=0,y=0;
                for(int lap=0;lap<p;lap++)for(int s=0;s<L;s++){
                    if((word>>s)&1){y=(y+1)%p;if(lap==0)ones++;}
                    else{
                        int q=y*p+x;
                        x=(x+1)%p;
                        int r=y*p+x;
                        cur[q]--;cur[r]++;
                        rot[q]=(rot[q]+2)%3;rot[r]=(rot[r]+1)%3;
                    }
                }
                if(x||y)return 1;
                int pos=0,net=0,changed=0;
                for(int k=0;k<n;k++){
                    net+=cur[k];if(cur[k]>0)pos+=cur[k];
                    changed+=rot[k]!=(word+k)%3;
                    if(((word+k+cur[k]+3*p*L)%3)!=rot[k])return 2;
                }
                if(net || (pos%p) || (!pos)!=(ones==p || L-ones==p))return 3;
                blind+=!pos;sharp+=pos==p;same+=!changed;wrap+=(pos && !changed);
                if(pos>peak)peak=pos;
            }
            out("FLOW");field(p);field(L);field((1<<L)-2);field(blind);field(sharp);
            field(same);field(wrap);field(peak);out("\n");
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
