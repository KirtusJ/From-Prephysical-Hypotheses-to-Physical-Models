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
/* Three receiving pairs and four clock steps. A_j is bit 2*j.
   All branch amplitudes below have common denominator 8 sqrt(2). */
static void field(int v){
    out(" ");
    if(v<0){out("-");v=-v;}
    number((unsigned)v);
}
static int branch[2][5][256];
static void gate(int *v,int from,int to,int inv){
    volatile int w[256];
    for(int i=0;i<256;i++) w[i]=0;
    for(int i=0;i<256;i++)for(int mask=0;mask<4;mask++){
        int id=i,val=v[i];
        for(int b=0;b<2;b++)if(mask&(1<<b)){
            int a=1<<(2*from+b);
            id^=a|(1<<(2*to+b));
            val*=((i&a)?1:-1)*(inv?-1:1);
        }
        w[id]+=val;
    }
    for(int i=0;i<256;i++){
        if(w[i]%2) __builtin_trap();
        v[i]=w[i]/2;
    }
}
static int run(void){
    for(int mask=0;mask<8;mask++){
        int live=0;
        for(int t=1;t<=3;t++) if(!(mask&(1<<(t-1)))) live|=3<<(2*t);
        for(int b=0;b<2;b++)for(int j=0;j<5;j++){
            int *v=branch[b][j];
            for(int r=0;r<256;r++) v[r]=0;
            v[0]=8;v[3]=b?8:-8;
            for(int t=1;t<=3 && t<=j;t++) gate(v,t-1,t,0);
            /* Decoding touches only the source and retained stations. */
            for(int t=1;t<=3 && t<=j;t++) if(live&(1<<(2*t))) gate(v,0,t,1);
            int norm=0;
            for(int r=0;r<256;r++) {
                if((r&live) && v[r]) return 1;
                norm+=v[r]*v[r];
            }
            if(norm!=128) return 2;
        }
        for(int i=0;i<5;i++) for(int j=0;j<5;j++){
            out("CROSS");field(mask);field(i);field(j);
            for(int r=0;r<4;r++) for(int t=0;t<4;t++){
                int dot=0;
                for(int x=0;x<256;x+=4)
                    dot+=branch[0][i][x+r]*branch[1][j][x+t];
                field(dot);
            }
            out("\n");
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
