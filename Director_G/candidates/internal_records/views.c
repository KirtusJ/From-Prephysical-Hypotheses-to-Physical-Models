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

static int allow[512],prefix[512],six[14][512],only8[512];
static int mirror(int a){return ((a&1)<<2)|(a&2)|((a>>2)&1);}
static int key(int a,int b,int c){
    int x=64*a+8*b+c,y=64*mirror(a)+8*mirror(b)+mirror(c);
    return x<y?x:y;
}
static int rev(int u){return key(u&7,(u>>3)&7,u>>6);}
static int five(int u){return u==75 || u==141 || u==233 || u==331 || u==335;}
static void emit(int h,int *set){
    int count=0,k=0;
    for(int i=0;i<512;i++)if(set[i]){count++;k+=!set[rev(i)];}
    out("VIEWS");field(h);field(count);field(k);
    for(int j=0;j<512;j+=16){
        int bits=0;
        for(int i=0;i<16;i++)bits+=set[j+i]<<i;
        field(bits);
    }
    out("\n");
}
static int t,n,mode,seeds,correct,wrong,orig,origWrong,reversed10;
static void sample(unsigned word){
    if(mode && (!word||((word&1)&&(word>>(n-1)))))return;
    seeds++;
    unsigned a=0,b=word;
    if(!mode){
        for(int u=1;u<t;u++){
            unsigned c=a^b^((b<<1)|(b>>1));a=b;b=c;
        }
        unsigned c=a^b^((b<<1)|(b>>1));
        int k=key((int)((a>>t)&7),(int)((b>>t)&7),(int)((c>>t)&7));
        prefix[k]=1;
        return;
    }
    unsigned mask=(1u<<n)-1;
    for(int u=1;u<=13;u++){
        unsigned c=a^b^(((b<<1)|(b>>1)|(b<<(n-1))|(b>>(n-1)))&mask);
        if(u>=2){
            int k=key((int)(a&7),(int)(b&7),(int)(c&7));
            if(n==8||n==10||n==12||n==13||n==14||n==15)six[u][k]=1;
            if(n==8&&u<=10)only8[k]=1;
            if(u<=9){
                correct+=five(k);wrong+=five(rev(k));
                orig+=k==335;origWrong+=rev(k)==335;
            }
            if(u==10)reversed10+=rev(k)==335;
        }
        a=b;b=c;
    }
}
static void list(int i,unsigned word){
    if(i>=n){sample(word);return;}
    list(i+1,word);list(i+2,word|(1u<<i));
}
static int run(void){
    for(int a=0;a<32;a++)for(int b=0;b<32;b++){
        if((a&b)&((a&b)>>1))continue;
        int c=a^b^((b<<1)|(b>>1));
        allow[key((a>>1)&7,(b>>1)&7,(c>>1)&7)]=1;
    }
    emit(0,allow);
    for(t=2;t<=13;t++){
        seeds=0;n=2*t+3;list(0,0);
        for(int j=0;j<512;j++){
            if(prefix[j]&&!allow[j])return 1;
            if(t==9 && five(j)!=(prefix[j]&&!prefix[rev(j)]))return 2;
            if(t==13 && prefix[j]!=allow[j])return 3;
        }
        emit(t,prefix);
    }
    mode=1;
    for(n=8;n<=22;n++){
        seeds=correct=wrong=orig=origWrong=reversed10=0;list(0,0);
        out("VIEWS");field(-n);field(seeds);field(orig);field(origWrong);
        field(correct);field(wrong);field(reversed10);out("\n");
    }
    for(int u=2;u<=13;u++){
        for(int k=0;k<512;k++)six[u][k]|=six[u-1][k];
        if(u>=9)emit(100+u,six[u]);
    }
    for(int k=0;k<512;k++)if(six[13][k]!=allow[k]||(only8[k]&&!six[10][rev(k)]))return 4;
    emit(108,only8);
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
