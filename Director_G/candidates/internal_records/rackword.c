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


/* Search all starting probes together. A truth table is its four
   base-n digits ordered by 00,01,10,11, with the first digit lowest. */
#define CAP 10000
static int dist[CAP],fifo[CAP],tab[10][10],pa[10],pb[10],n;
static int edge(int a,int b){
  for(int i=0;i<n;i++)if((pa[i]==a&&pb[i]==b)||(pa[i]==b&&pb[i]==a))return i;
  return -1;
}
static int apply(int e,int v){
  return v==pa[e]?pb[e]:v==pb[e]?pa[e]:v;
}
static int step(int z,int k,int one){
  int place=1,w=0;
  for(int j=0;j<4;j++){
    int e=k==n?(j>>1)*one:k==n+1?(j&1)*one:k;
    w+=place*tab[e][z%n];
    place*=n;z/=n;
  }
  return w;
}
static int count(int a){
  int v=0;
  for(int k=0;k<4;k++)v=v*n+a;
  return v;
}
static int search(int m,int pair,int full){
  int one=pair?edge(2,3):edge(1,2);
  int total=n*n*n*n,tail=0;
  for(int i=0;i<total;i++)dist[i]=-1;
  for(int i=0;i<n;i++){
    int z=count(i);
    dist[z]=0;fifo[tail++]=z;
  }
  for(int h=0;h<tail;h++){
    int z=fifo[h];
    for(int k=full?0:n;k<n+2;k++){
      int v=step(z,k,one);
      if(v<0||v>=total)return 21;
      if(dist[v]<0){
        if(tail>=total)return 22;
        dist[v]=dist[z]+1;fifo[tail++]=v;
      }
    }
  }
  int diam=0,hash=1;
  for(int j=0;j<total;j++){
    if(dist[j]>diam)diam=dist[j];
    hash=(131*hash+dist[j]+1)%65521;
  }
  int land=one*n*n*n,nand=one*(1+n+n*n);
  out("GATE");field(m);field(pair);field(full);field(tail);
  field(dist[land]);field(dist[nand]);field(diam);field(hash);out("\n");
  return 0;
}
static int run(void){
  for(int m=3;m<=5;m++){
    n=0;
    for(int a=0;a<m;a++)for(int b=a+1;b<m;b++){pa[n]=a;pb[n++]=b;}
    for(int e=0;e<n;e++)for(int j=0;j<n;j++){
      int i=edge(apply(e,pa[j]),apply(e,pb[j]));
      if(i<0)return 1;
      tab[e][j]=i;
    }
    for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++){
      if(tab[c][tab[b][a]]!=tab[tab[c][b]][tab[c][a]])return 2;
    }
    for(int pair=0;pair<=(m>3);pair++)for(int full=0;full<=1;full++){
      int rc=search(m,pair,full);if(rc)return rc;
    }
  }
  int one=edge(1,2),zero=edge(0,1);
  int word[6]={n,edge(1,4),n+1,edge(2,4),n,edge(1,3)};
  int orig[7]={edge(0,3),n,edge(1,3),n+1,edge(2,3),n,edge(1,4)};
  int typo[7]={edge(0,3),n,edge(1,3),n+1,edge(2,4),n,edge(1,4)};
  if(zero!=0)return 3;
  int wins=0;
  for(int i=0;i<n;i++){
    int s=count(i),u=s,bad=s;
    for(int j=0;j<7;j++)bad=step(bad,typo[j],one);
    for(int j=0;j<6;j++)s=step(s,word[j],one);
    for(int j=0;j<7;j++)u=step(u,orig[j],one);
    int target=one*(1+n+n*n);
    if(bad==target)return 7;
    if((s==target)!=(i==edge(0,3)))return 4;
    if((u==target)!=(i==edge(3,4)))return 5;
    wins+=s==target;
  }
  return wins==1?0:6;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
