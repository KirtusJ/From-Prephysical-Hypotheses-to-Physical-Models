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

#define N 2400
#define C 1200
typedef unsigned char Line[N];
static Line data[3];
static void mark(Line *v,int j,int p,int q){
  for(j+=C;p||q;j++,p>>=1,q>>=1){v[0][j]^=p&1;v[1][j]^=q&1;}
}
static void update(Line *v,int t){
  unsigned char *x=v[(t-1)%3],*y=v[t%3],*z=v[(t+1)%3];
  for(int j=0;j<N;j++)z[j]=x[j]^y[j]^(y[j?j-1:N-1]|y[j+1==N?0:j+1]);
}

/* Binary, simultaneous update. Export the actual row on [-40,23]. */
static int run(void) {
  const int j[4]={2,-1,-5,-5},a[4]={15,78,1395,1555},b[4]={0,23,470,194};
  for(int n=0;n<4;n++)for(int intervene=0;intervene<2;intervene++){
    for(int i=0;i<N;i++){data[0][i]=(38>>(i%6))&1;data[1][i]=(11>>(i%6))&1;}
    mark(data,20,15,0);mark(data,j[n],a[n],b[n]);mark(data,2,intervene,0);
    for(int t=0;t<=240;t++){
      if(t>=2)update(data,t-1);
      out("FILM");field(n);field(intervene);field(t);
      for(int k=0;k<4;k++){
        int v=0;
        for(int g=0;g<16;g++)v|=data[t%3][C-40+16*k+g]<<g;
        field(v);
      }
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
