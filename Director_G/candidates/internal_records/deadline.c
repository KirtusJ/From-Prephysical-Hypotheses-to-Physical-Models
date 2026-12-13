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

static int ilogq(int n,int q){
  int z=0;
  while(n>=q){n/=q;z++;}
  return z;
}
static int extra(int d,int q){
  if(d==1)return 2;
  int k=ilogq(d,q),r=6+k+2*ilogq(1+k,q);
  return d<r?d:r;
}
static int census(int m,int q){
  int total=1;
  for(int i=0;i<m;i++)total*=q;
  int s[26],freq[13]={0},pass[13]={0},sum=0;
  for(int w=0;w<total;w++){
    int z=w;
    for(int j=0;j<m;j++){s[j]=z%q;z/=q;}
    for(int j=m;j<=2*m;j++)s[j]=s[j-m];
    int first=0;
    for(int d=1;d<=m;d++){
      int j=0,r=extra(d,q);
      while(j<r&&s[j]==s[j+d])j++;
      if(j==r){
        pass[d]++;
        if(!first)first=d;
      }
    }
    if(!first)return 1;
    freq[first]++;sum+=first+extra(first,q);
  }
  for(int d=1;d<m;d++){
    int z=total;
    for(int i=0;i<extra(d,q);i++)z/=q;
    if(m==2)z=q;
    if(pass[d]!=z)return 2;
  }
  int miss=total-freq[m];
  int randomized=(q+1)*miss+(m==1?freq[1]:m==2?-freq[1]:0);
  if(miss*q>total||randomized>total)return 3;
  out("STOP");field(q);field(m);field(m+extra(m,q));field(total);field(miss);
  field(randomized);field(sum);field(freq[1]);field(freq[2]);out("\n");
  return 0;
}
static int run(void){
  for(int q=3;q<=7;q++){
    if(q==6)continue;
    for(int m=1;m<=(q==3?12:q==7?6:8);m++){
      int rc=census(m,q);
      if(rc)return rc;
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
