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

/* Site zero hidden. Try each replacement pair by rerunning the entire ring. */
static int next(int x,int y,int n){
  int mask=(1<<n)-1;
  int l=(y<<1)|(y>>(n-1)),r=(y>>1)|(y<<(n-1));
  return (x^y^(l|r))&mask;
}
static int run(void){
  static int hist[10][4];
  int v[11];
  for(int n=5;n<=8;n++){
    int N=1<<n;
    for(int j=0;j<10;j++)for(int k=0;k<4;k++)hist[j][k]=0;
    for(int x=0;x<N;x++)for(int y=0;y<N;y++){
      v[0]=x;v[1]=y;
      for(int t=2;t<=10;t++)v[t]=next(v[t-2],v[t-1],n);
      int counts[11],forced[11];
      for(int t=1;t<=10;t++){counts[t]=0;forced[t]=1;}
      for(int a=0;a<4;a++){
        int p=x^(a&1),q=y^(a>>1);
        for(int t=1;t<=10;t++){
          if((q^v[t])&~1)break;
          counts[t]++;
          if(a&1)forced[t]=0;
          int u=next(p,q,n);p=q;q=u;
        }
      }
      for(int t=1;t<=10;t++){
        if(counts[t]!=4&&counts[t]!=2&&counts[t]!=1)return 2;
        hist[t-1][counts[t]>>1]++;
        hist[t-1][3]+=forced[t];
      }
    }
    for(int t=1;t<=10;t++){
      out("ACCESS");field(n);field(t);
      for(int k=0;k<4;k++)field(hist[t-1][k]);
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
