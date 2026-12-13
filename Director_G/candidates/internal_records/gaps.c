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


/* Enumerate returns from all one-dark states whose zero is at site
   zero. Multiplication by m covers all rotations of that section. */
static int run(void){
  const unsigned witness[]={0x174,0xc37,0x1738,0x450a5};
  const int size[]={11,13,17,19};
  for(int u=0;u<4;u++){
    int m=size[u];
    unsigned mask=(1u<<m)-1u;
    unsigned long long sum=0;
    unsigned best=0,where=0,example=0,ties=0;
    for(unsigned start=0;start<=mask;start++){
      unsigned x=mask-1,y=start,steps=0;
      for(;;){
        unsigned z=(((x<<1)&mask)|(x>>(m-1)))^y;
        y=x;x=z;
        if(++steps==10000000u)return 12;
        unsigned off=mask^x;
        if(off && !(off&(off-1)))break;
      }
      sum+=steps;
      if(steps>best){best=steps;where=start;ties=0;}
      if(steps==best)ties++;
      if(start==witness[u])example=steps;
    }
    sum*=(unsigned)m;
    out("GAP");field(m);field((int)(sum>>20));field((int)(sum&1048575u));
    field((int)best);field((int)where);field((int)ties);field((int)example);out("\n");
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
