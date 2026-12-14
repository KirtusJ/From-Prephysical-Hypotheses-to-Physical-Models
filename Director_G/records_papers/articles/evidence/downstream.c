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
static Line data[4][3];
static void mark(Line *v,int j,int p,int q){
  for(j+=C;p||q;j++,p>>=1,q>>=1){v[0][j]^=p&1;v[1][j]^=q&1;}
}
static void start(Line *v,int w,int a,int flip){
  for(int i=0;i<N;i++){v[0][i]=(38>>(i%6))&1;v[1][i]=(11>>(i%6))&1;}
  if(a){
    if(w)mark(v,1,3,61);else mark(v,-1,78,23);
  }else if(w)mark(v,3,0,15);else mark(v,2,15,0);
  if(w)mark(v,-32,1,1);
  mark(v,-324+6*a,3,6);mark(v,-108+6*a,3,6);
  mark(v,13,1,1);mark(v,21,0,15);mark(v,118,1,1);mark(v,182,15,0);
  if(flip)mark(v,2,1,0);
}
static void update(Line *v,int t){
  unsigned char *x=v[(t-1)%3],*y=v[t%3],*z=v[(t+1)%3];
  for(int j=0;j<N;j++)z[j]=x[j]^y[j]^(y[j?j-1:N-1]|y[j+1==N?0:j+1]);
}
typedef unsigned long long U;
static U draw(U *s){
  U z=(*s+=0x9e3779b97f4a7c15ULL);
  z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;
  z=(z^(z>>27))*0x94d049bb133111ebULL;
  return z^(z>>31);
}
static int response(U x,U y){
  for(int t=1;t<30;t++){
    U z=x^y^((y>>1)|(y<<1));
    x=y;y=z;
  }
  return (int)((y>>32)&1ULL);
}
static int run(void){
  for(int w=0;w<=1;w++){
    int diff=-C,after=-C,first[4],second[2],source[2];
    for(int k=0;k<4;k++)start(data[k],w,k&1,k>>1);
    for(int k=0;k<2;k++)source[k]=data[k][0][C+2];
    for(int t=0;t<=601;t++){
      if(t>=2)for(int k=0;k<4;k++)update(data[k],t-1);
      for(int j=0;j<N;j++)if(data[0][t%3][j]!=data[1][t%3][j]){
        if(j-C>diff)diff=j-C;
        if(t>=30&&j-C>after)after=j-C;
      }
      if(t==30)for(int k=0;k<4;k++)first[k]=data[k][t%3][C+9];
      if(t==240)for(int k=0;k<2;k++)second[k]=data[k][t%3][C+9];
    }
    for(int a=0;a<2;a++){
      out("CAUSE");field(w);field(a);field(source[a]);field(first[a]);
      field(second[a]);field(first[a]^first[a+2]);field(diff);field(after);out("\n");
    }
  }
  U seed=65;
  for(int k=0;k<8;k++){
    int freq[4]={0,0,0,0};
    for(int j=0;j<4096;j++){
      U x=draw(&seed),y=draw(&seed),bit=1ULL<<25;
      int a=response(x&~bit,y),b=response(x|bit,y);
      freq[2*a+b]++;
    }
    out("CAUSE");field(2);field(k);
    for(int j=0;j<4;j++)field(freq[j]);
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
