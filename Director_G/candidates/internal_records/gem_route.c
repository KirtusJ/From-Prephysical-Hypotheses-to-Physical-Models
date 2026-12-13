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

#define V 192
typedef int Graph[3][V];
static const int edges[3][16]={
 {12,9,8,15,14,11,13,10,2,1,7,5,0,6,4,3},
 {11,15,13,9,10,12,8,14,6,3,4,0,5,2,7,1},
 {9,8,11,13,15,14,10,12,1,0,6,2,7,3,5,4}};
static Graph g[17];
static int update(Graph a,int c,int n){
  int p[192],q[192],b[192];
  for(int i=0;i<n;i++){
    int j=i;
    int steps=0;
    do{
      j=a[c][a[(c+1)%3][j]];
      steps++;
      if(steps>n)return 1;
    }while(j!=i);
    p[i]=steps>=4?a[c][a[(c+1)%3][i]]:i;
    q[p[i]]=i;
  }
  for(int i=0;i<n;i++){
    if(q[p[i]]!=i)return 2;
    b[i]=p[a[(c+2)%3][q[i]]];
  }
  for(int i=0;i<n;i++)a[(c+2)%3][i]=b[i];
  return 0;
}
static int travel(int t,int u,const char *s,int step){
  while(*s){u=g[t%16][*s-'0'][u];t+=step;s++;}
  return u;
}
static int run(void){
  for(int m=1;m<=12;m++){
    int n=16*m;
    for(int c=0;c<3;c++)for(int j=0;j<n;j++){
      int u=j%16,v=edges[c][u],r=c==2?4:6;
      g[0][c][j]=v+16*((m+j/16+(u==r)-(v==r))%m);
    }
    for(int t=1;t<=16;t++){
      for(int c=0;c<3;c++)for(int i=0;i<n;i++)g[t][c][i]=g[t-1][c][i];
      for(int c=0;c<3;c++)if(update(g[t],c,n))return 3;
    }
    int errors=0,pick=0,shorts=0,minus=0,plus=0;
    for(int c=0;c<3;c++)for(int j=0;j<n;j++)errors+=g[0][c][j]!=g[16][c][j];
    for(int t=0;t<16;t++)for(int j=0;j<n;j++){
      int x=j,len=0;
      do{x=travel(t,x,"210",0);if(++len>n)return 4;}while(x!=j);
      if(len==2)shorts++;
      else if(len!=6*m/(m%2?1:2))errors++;
      int yes=travel(t,j,"021021",0)==j||travel(t,j,"102102",0)==j;
      pick+=yes;
      const char *w=yes?"0000000012110211":"0000000122201011";
      int u=travel(t,j,w,1);
      if(u==(j+16)%n)plus++;
      else if(u==(j+n-16)%n)minus++;
      else errors++;
      for(int k=1;k<m;k++){
        if(u==j)errors++;
        u=travel(t,u,w,1);
      }
      if(u!=j)errors++;
    }
    out("GEM");field(m);field(n);field(pick);field(shorts);field(plus);field(minus);
    field(errors);out("\n");
    if(errors)return 5;
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
