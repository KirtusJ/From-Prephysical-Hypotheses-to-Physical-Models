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

/* Different implementation of B. Codes 0,1,2 are cycling, 3 fixed. */
static int B(int a,int b){
  if(a==3&&b==3)return 3;
  if(a==3||b==3||a==b)return -1;
  return 1;
}
static int T(int x,int y,int n){
  int z[8],s=0;
  for(int j=0;j<n;j++)z[j]=((x>>j)&1)+2*((y>>j)&1);
  for(int r=0;r<4;r++){
    int h=1;
    for(int k=r;k<n;k+=4){
      if(z[k]!=3||z[(k+1)%n]!=3){h=0;break;}
      h*=B(z[(k+2)%n],z[(k+3)%n]);
    }
    s+=h;
  }
  return s;
}
static int turn(int x,int n){
  return ((x<<1)&((1<<n)-1))|(x>>(n-1));
}
static int reflect(int x,int n){
  int a=0;
  while(n--){a=2*a+(x&1);x>>=1;}
  return a;
}
static int advance(int x,int y,int n){
  int z=0;
  for(int i=0;i<n;i++){
    int j=(i+n-1)%n,k=(i+1)%n;
    z|=(((x>>i)^(y>>i)^((y>>j)|(y>>k)))&1)<<i;
  }
  return z;
}
typedef unsigned long long Key;
static Key words[2048];
static int sums[2048];
static int run(void){
  for(int n=4;n<=8;n+=4){
    int bins=0,count=0,pos=0,neg=0,shortSum=0,errors=0;
    int N=1<<n,M=(1<<(n-2))-1;
    for(int x=0;x<N;x++){
      int row=0;
      for(int y=0;y<N;y++){
        int t=T(x,y,n);
        row+=t;
        if(T(y,advance(x,y,n),n)!=t||T(y,x,n)!=t||
            T(turn(x,n),turn(y,n),n)!=t||T(reflect(x,n),reflect(y,n),n)!=t)errors++;
        if(!t)continue;
        count++;
        if(t>0)pos+=t;else neg-=t;
        if((x&y&M)==M)shortSum+=t;
        int a=x,b=y;
        Key w=0;
        for(int i=0;i<12;i++){
          w=(w<<(n-3))|(unsigned)(a&(M>>1));
          int z=advance(a,b,n);a=b;b=z;
        }
        int k=0;
        while(k<bins&&words[k]!=w)k++;
        if(k==bins){
          if(bins==2048)return 2;
          words[bins]=w;sums[bins]=0;bins++;
        }
        sums[k]+=t;
      }
      if(row!=0)errors++;
    }
    for(int j=0;j<bins;j++)if(sums[j])errors++;
    out("FILM");field(n);field(N*N);field(count);field(pos);field(neg);
    field(bins);field(shortSum);field(errors);out("\n");
    if(errors)return 3;
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
