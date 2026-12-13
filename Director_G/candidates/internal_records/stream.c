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

/* Orbit tests use actual binary rows. One step retrieves both new time slices. */
enum { N=48 };
static int rows[2][N];
static int bit(int n,int i){return (n>>i)&1;}
static void six(int n){
    for(int t=0;t<6;++t){
        int *old=rows[t&1],*now=rows[1-(t&1)];
        for(int j=0;j<n;++j)old[j]^=now[j]^(now[(j+n-1)%n]|now[(j+1)%n]);
    }
}
static int code(int r,int l,int j,int t,int naive){
    int a=bit(r,j/4),b=bit(l,j/4);
    if(!t)return j%4==0&&a==b;
    switch(j%4){
    case 0:return !naive&&a&&b;
    case 1:return a;
    case 2:return 1;
    default:return bit(l,(j/4+1)%6);
    }
}
/* Window centered on the left edge of the actual wall. Zero far extension. */
static int bank(int w,int j,int t){
    if(j>=0)return 1;
    if(j==-1)return 0;
    if(j==-2)return t?1:bit(w,3);
    if(j< -14)return 0;
    if(j== -14)return t;
    if(j== -13)return t&&bit(w,0);
    int k=(3-j)/4;
    int a=bit(w,3+k),b=bit(w,3-k);
    if(!t)return j%4==0&&a==b;
    switch((j+16)%4){
    case 0:return a&&b;
    case 1:return a;
    case 2:return 1;
    default:return bit(w,4-k);
    }
}
static int run(void){
    for(int r=0;r<64;++r){
        int good=0,drift=0;
        for(int l=0;l<64;++l)for(int naive=0;naive<2;++naive){
            int rr=(2*r)%64+r/32,ll=l/2+32*(l&1);
            for(int j=0;j<24;++j)for(int t=0;t<2;++t)rows[t][j]=code(r,l,j,t,naive);
            six(24);
            int err=0;
            for(int j=0;j<24;++j)for(int t=0;t<2;++t)
                err+=rows[t][j]!=code(rr,ll,j,t,naive);
            if(!naive)good+=err==0;
            else drift+=err!=0;
        }
        out("STREAM");field(0);field(r);field(good);field(drift);out("\n");
    }
    for(int w=0;w<128;++w){
        for(int j=0;j<N;++j)for(int t=0;t<2;++t)rows[t][j]=bank(w,j-24,t);
        six(N);
        int diff0=0,diff1=0;
        for(int j=-8;j<0;++j){
            diff0|=(rows[0][24+j]^bank(w/2,j,0))<<(8+j);
            diff1|=(rows[1][24+j]^bank(w/2,j,1))<<(8+j);
        }
        out("STREAM");field(1);field(w);field(diff0);field(diff1);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
