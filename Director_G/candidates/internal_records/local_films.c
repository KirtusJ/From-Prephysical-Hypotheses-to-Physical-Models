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

static int block(int x,int y,int m){
  int mask=3;
  for(int i=0;i<m;i++)mask=(mask<<4)|3;
  if((x&y&mask)!=mask)return 0;
  int v=1;
  for(int j=2;j<4*m;j+=4){
    int a=((x>>j)&1)+2*((y>>j)&1);
    int b=((x>>(j+1))&1)+2*((y>>(j+1))&1);
    v*=a==3&&b==3?3:(a==3||b==3||a==b?-1:1);
  }
  return v;
}
static int bitcount(int a){
  int r=0;
  for(;a;a>>=1)r+=a&1;
  return r;
}
static int totals[1024];
static int run(void){
  for(int m=1;m<=2;m++){
    int n=4*m+2,N=1<<n,mask=N-1;
    int bad=0,num=0,visible=0,smallest=n,accepted=0,mass=0;
    for(int j=0;j<N;j++)totals[j]=0;
    for(int x=0;x<N;x++){
      int sum=0;
      for(int y=0;y<N;y++){
        int v=block(x,y,m);
        sum+=v;
        int z=(x^y^((y<<1)|(y>>1)))&mask;
        /* Both choices of each exterior middle-row neighbor. */
        for(int e=0;e<4;e++){
          int code=((e&1)|((e>>1)<<(n-1)));
          int w=z^(code&~((y<<1)|(y>>1)));
          if(v!=block(y,w,m))bad++;
        }
        if(v!=block(y,x,m))bad++;
        if(!v)continue;
        num++;
        for(int k=0;k<N;k++)if((x&y&k)==k)totals[k]+=v;
      }
      if(sum)bad++;
    }
    for(int k=0;k<N;k++)if(totals[k]){
      visible++;
      int b=bitcount(k);
      if(b<smallest)smallest=b;
      if(totals[k]!=block(mask,mask,m))bad++;
    }
    /* All start proposals in the length 2n-1 window around one site. */
    for(int h=0;h<(1<<(2*n-1));h++){
      int count=0;
      for(int i=0;i<n;i++)if(((h>>i)&mask)==1)count++;
      if(count>1)bad++;
      accepted+=count;
    }
    for(int h=1;h<N;h++){
      int weight=1;
      for(int i=0;i<n;i++)if(!(h&(1<<i)))weight*=n-1;
      if(h==1)mass+=weight;
    }
    out("LOCAL");field(m);field(n);field(num);field(visible);field(smallest);
    field(accepted);field(mass);field(bad);out("\n");
    if(bad)return 1;
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
