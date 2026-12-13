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

#define N 1200
#define C 600
typedef unsigned char Row[N];
static Row state[3],pattern[2];
static int wrap(int j){return j<0?j+N:(j>=N?j-N:j);}
static void base(Row a,Row b){
  for(int j=0;j<N;j++){a[j]=(38>>(j%6))&1;b[j]=(11>>(j%6))&1;}
}
static void add(Row a,Row b,int j,int u,int v){
  for(j+=C;u||v;u>>=1,v>>=1,j++){a[j]^=u&1;b[j]^=v&1;}
}
static int match(Row a,Row b,int x,int d,int l,int r){
  int pos=wrap(x+l*d);
  for(int j=l;j<=r;j++,pos=wrap(pos+d))
    if(a[pos]!=pattern[0][C+j]||b[pos]!=pattern[1][C+j])return 0;
  return 1;
}
/* Near hits, reversed in either coordinate, complete hits, and
   (oriented time,position,dt,dx,value) for the first two complete hits. */
static int stats[13];
static void candidate(Row a,Row b,int x,int t,int dt,int d){
  if(!match(a,b,x,d,-11,-1))return;
  stats[0]++;stats[1]+=(dt<0||d<0);
  if(!match(a,b,x,d,176,191))return;
  int n=stats[2]++;
  if(n<2){
    int z=3+5*n;
    stats[z]=t;stats[z+1]=x-C;stats[z+2]=dt;stats[z+3]=d;
    stats[z+4]=a[wrap(x+d*9)];
  }
}
static unsigned word(Row a,int x,int d){
  unsigned z=0;
  for(int j=0;j<18;j++)z|=(unsigned)a[wrap(x+d*j)]<<j;
  return z;
}
static void scan(Row a,Row b,int t,int d,unsigned p,unsigned q){
  int j=wrap(12*d);
  unsigned u=word(a,j,d),v=word(b,j,d);
  j=wrap(j+18*d);
  for(int x=0;x<N;x++,j=wrap(j+d)){
    if(u==p&&v==q)candidate(a,b,wrap(d*x),t,1,d);
    if(u==q&&v==p)candidate(b,a,wrap(d*x),t+1,-1,d);
    u=(u>>1)|((unsigned)a[j]<<17);
    v=(v>>1)|((unsigned)b[j]<<17);
  }
}
static int run(void){
  base(pattern[0],pattern[1]);
  add(pattern[0],pattern[1],-5,1,1);
  add(pattern[0],pattern[1],21,0,15);
  add(pattern[0],pattern[1],182,15,0);
  unsigned p=word(pattern[0],C+12,1),q=word(pattern[1],C+12,1);
  for(int f=-3;f<=3;f+=3)for(int i=0;i<8;i++){
    for(int j=0;j<13;j++)stats[j]=0;
    unsigned char *a=state[0],*b=state[1],*c=state[2];
    base(a,b);add(a,b,2,15,0);add(a,b,20,15,0);add(a,b,182,15,0);
    if(i&4)add(a,b,13,1,1);
    if(i&2){add(a,b,58+f,1,1);add(a,b,-192-2*f,3,6);}
    if(i&1){add(a,b,160-f,1,1);add(a,b,-408+2*f,3,6);}
    for(int t=0;t<=684;t++){
      scan(a,b,t,1,p,q);scan(a,b,t,-1,p,q);
      for(int j=0;j<N;j++)c[j]=a[j]^b[j]^(b[wrap(j-1)]|b[wrap(j+1)]);
      unsigned char *tmp=a;a=b;b=c;c=tmp;
    }
    out("BEACON");field(f);field(i);
    for(int j=0;j<13;j++)field(stats[j]);
    out("\n");
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
