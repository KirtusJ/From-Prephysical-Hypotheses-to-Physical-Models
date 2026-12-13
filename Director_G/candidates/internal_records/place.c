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


/* Compile a stationary contact table indexed by the last 2m bits at one
   site. Code zero is a valid history. No synchronized marker state. */
#define N (1<<20)
static int root[N],obs[N],code[N],mask,m;
static int shift(int x){return ((x<<1)&mask)|(x>>(m-1));}
static int rot(int v){return shift(v&mask)|(shift(v>>m)<<m);}
static int tick(int v){return (shift(v&mask)^(v>>m))|((v&mask)<<m);}
static int samples(int v){
  int z=0;
  for(int i=0;i<2*m;i++){z=2*z+(v&1);v=tick(v);}
  return z;
}
static int run(void){
  for(m=2;m<=10;m++){
    mask=(1<<m)-1;
    int n=1<<(2*m);
    for(int i=0;i<n;i++)root[i]=code[i]=-1;
    for(int i=0;i<n;i++)if(root[i]<0){
      int v=i;
      do{
        if(root[v]>=0)return 1;
        root[v]=i;
        int w=samples(v);
        if(code[w]>=0)return 2;
        code[w]=i;obs[v]=w;
        v=tick(v);
      }while(v!=i);
    }
    int hist[11]={0};
    for(int i=0;i<n;i++){
      int v=i,lo=n,hits=0,h=0,pr=1;
      for(int k=0;k<m;k++){
        if(k&&v==i)pr=0;
        int past=obs[v];
        int after=v;
        for(int j=0;j<2*m;j++)after=tick(after);
        int next=((past<<1)&(n-1))|(after&1);
        int key=code[past];
        if(key!=code[next]||next!=obs[tick(v)])return 3;
        if(key<lo){lo=key;hits=0;}
        hits+=key==lo;
        h+=key==root[i];
        v=rot(v);
      }
      if(!hits||hits!=h||m%hits)return 4;
      if(!(m&1)&&hits%2)return 5;
      if(pr)hist[hits]++;
    }
    out("PLACE");field(m);
    for(int j=1;j<=m;j++)field(hist[j]);
    out("\n");
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
