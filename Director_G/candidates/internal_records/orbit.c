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
static int weight(int a){
    int q=0;
    while(a){q+=a&1;a>>=1;}
    return q;
}
/* The k low bits of z are the memory. In transfer mode the
   leading memory bit moves to the source port. */
static int write(int k,int mode,int s,int z){
    int mask=(1<<k)-1,b=z&mask;
    int u=mode?b>>(k-1):s;
    if(mode){
        b&=mask>>1;
        if(2*weight(b)>k)b^=mask;
    }
    return (((z&~mask)|(b^(s*mask)))<<1)|u;
}
static int run(void){
    const int budget[5]={0,10,25,38,49};
    for(int k=1;k<=9;k++)for(int r=0;r<=2;r++)for(int mode=0;mode<=1;mode++)
    for(int j=0;j<5;j++){
        int count=0,loss=0,cap=1<<(k+r),mask=(1<<k)-1;
        unsigned hash=0;
        for(int w=0;w<=k;w++)for(int z=0;z<cap;z++){
            int a=write(k,mode,0,z),b=write(k,mode,1,z);
            if(weight((a>>1)&mask)!=w)continue;
            if(100*(loss+w)>budget[j]*k*(count+1))continue;
            if(((a^b)>>1)!=mask)return 1;
            count++;loss+=w;
            hash=257u*hash+(unsigned)a;
            hash=257u*hash+(unsigned)b;
        }
        out("ORBIT");field(k);field(r);field(mode);field(budget[j]);
        field(count);field(loss);field((int)(hash&0x3fffffffu));out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
