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


/* A bit in seen belongs to the external census only. The dynamics consists
   solely of the two pipeline rows packed below. */
#define BOUND 11
static unsigned char seen[1<<(2*BOUND-3)];
static int mask;
static int turn(int x){return ((x<<1)&mask)+(x>(mask>>1));}
static int cycleProduct(int x,int y){
  int z=0;
  for(;x;x>>=1,y=turn(y))if(x&1)z^=y;
  return z;
}
static int parity(int x){
  int s=0;
  for(;x;x>>=1)s^=x&1;
  return s;
}
static int feasible(int m,int x,int y){
  int z=cycleProduct(x^y,x^y)^turn(cycleProduct(x,y)),q=parity(z),a=0;
  for(int j=0;j<m;j++)a|=(q^((z>>((2*j+2)%m))&1))<<j;
  return a;
}
static int primitive(int x,int y){
  int u=turn(x),v=turn(y);
  for(int i=1;i<BOUND+1;i++){
    if(u==x&&v==y)return i;
    u=turn(u);v=turn(v);
  }
  return -1;
}
static int scan(int m){
  int total=1<<(2*m),unique=0,miss=0,cyc=0,prim=0,maxgap=0,ever=0,first=-1;
  mask=(1<<m)-1;
  int predict=m==3||m==5||m==11;
  for(int i=0;i<(total+7)/8;i++)seen[i]=0;
  int states=0;
  for(int w=0;w<total;w++){
    if(seen[w/8]&(1<<(w%8)))continue;
    int x=w&mask,y=w>>m,s=w,len=0,tags=0,prev=-1,start=-1,sites=0;
    int mult[BOUND];
    for(int j=0;j<m;j++)mult[j]=0;
    do{
      if(seen[s/8]&(1<<(s%8)))return 1;
      seen[s/8]|=(unsigned char)(1<<(s%8));
      int q=x^mask;
      if(q&&!(q&(q-1))){
        sites|=q;
        int j=0;while((1<<j)!=q)j++;
        mult[j]++;
        if(prev>=0){if(len-prev>maxgap)maxgap=len-prev;}
        else start=len;
        prev=len;tags++;
      }
      int next=turn(x)^y;
      if((turn(x)^next)!=y)return 2;
      y=x;x=next;
      s=(y<<m)|x;
      len++;
    }while(s!=w);
    if(start>=0&&len+start-prev>maxgap)maxgap=len+start-prev;
    cyc++;states+=len;unique+=tags;
    int p=primitive(x,y);
    if(p<1)return 3;
    if(tags)ever+=len;
    if(tags&&p!=m)return 4;
    if(p==m){
      prim+=len;
      if(!tags){miss+=len;if(first<0)first=w;}
      if(predict){
        int target=feasible(m,x,y);
        int period=((1<<(m-1))+1)*((parity(x)||parity(y))?3:1);
        if(!tags||sites!=target||period!=len)return 5;
        for(int j=0;j<m;j++)if(mult[j]!=2*((sites>>j)&1))return 6;
      }
    }
  }
  if(states!=total||unique!=m*(1<<m)||prim-miss!=ever)return 7;
  out("DARK");field(m);field(cyc);field(prim);field(miss);
  field(ever);field(unique);field(first);field(maxgap);out("\n");
  return 0;
}
static int run(void){
  for(int m=2;m<=BOUND;m++){
    int rc=scan(m);if(rc)return rc;
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
