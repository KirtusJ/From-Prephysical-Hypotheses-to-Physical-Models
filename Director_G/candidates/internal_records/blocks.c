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

#define N 132
static unsigned char x[33][N];
static int width,expect[N],direction[N];
static int mod(int i){return (i+width)%width;}
static int tri(int t,int i){
    return 4*x[t][mod(i-1)]+2*x[t][i]+x[t][mod(i+1)];
}
/* Returns the direction of the 101 side and the spatial offset of the single one. */
static int findmark(int t,int i,int *side){
    int a=tri(t-1,i),b=tri(t,i),c=tri(t+1,i);
    if(b!=1 && b!=4)return 0;
    *side=b==1?1:-1;
    if(a==5 && c==7)return -1;
    if(a==7 && c==5)return 1;
    return 0;
}
static void grow(int last){
    for(int t=1;t<last;t++)for(int i=0;i<width;i++)
        x[t+1][i]=(unsigned char)(x[t-1][i]^x[t][i]^(x[t][mod(i-1)]|x[t][mod(i+1)]));
}
static void clearrow(void){
    for(int i=0;i<N;i++){
        x[0][i]=x[1][i]=0;expect[i]=-1;direction[i]=0;
    }
}
static int sweep(int blocks){
    int calls=0,ones=0,near=0,far=0,sites=0;
    for(int seed=0;seed<(1<<blocks);seed++){
        clearrow();width=0;
        for(int j=0;j<blocks;j++){
            int b=(seed>>j)&1,start=width;
            width+=11+2*b;
            x[1][start]=x[1][start+2]=x[1][start+4]=1;
            expect[start+5]=expect[width-1]=b;
            direction[start+5]=1;direction[width-1]=-1;
        }
        grow(32);
        sites+=width*15;
        for(int i=0;i<width;i++){
            if(x[8][i]||x[16][i]||x[32][i])return 1;
            if(x[1][i]!=x[15][i] || x[1][i]!=x[31][i])return 2;
            for(int t=1;t<32;t++){
                int s=0,p=findmark(t,i,&s);
                if((p!=0)!=(t%8==4 && expect[i]>=0))return 3;
                if(!p)continue;
                int j=mod(i+3*s);
                if(s!=direction[i]||x[t][j]!=1-expect[i]||x[t-p][j]!=expect[i])return 4;
                if(t<16){
                    if(p!=(t<8?-1:1))return 5;
                    calls++;ones+=x[t-p][j];
                }
                if(p==(t<16?-1:1))near++;else far++;
            }
        }
    }
    out("TILES");field(blocks);field(1<<blocks);field(sites);
    field(calls);field(ones);field(near);field(far);out("\n");
    return 0;
}
static int run(void){
    for(int k=1;k<=10;k++){
        int e=sweep(k);
        if(e)return e;
    }
    clearrow();width=8;x[1][0]=x[1][2]=1;grow(14);
    for(int i=0;i<8;i++)if(x[14][i] || (x[13][i]&&x[13][mod(i+1)]))return 6;
    int side=0,sign=findmark(4,3,&side);
    if(sign!=-1 || side!=1 || !x[4][6] || !x[5][6])return 7;
    out("TILES");field(0);field(8);field(14);field(sign);field(side);
    field(x[4][6]);field(x[5][6]);out("\n");
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
