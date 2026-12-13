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
/* The two paths are applied in one frozen frame, with multiplicity. */
static int N[16][V][2];
static int rank(int p,int m){
  int a[12][24],x[12],y[12],tmp[12];
  for(int col=0;col<2*m;col++){
    for(int i=0;i<m;i++){x[i]=(col==i);y[i]=(col==i+m);}
    for(int r=0;r<2*m;r++){
      for(int i=0;i<m;i++){
        int *b=N[r%16][16*i];
        if(b[0]%16||b[1]%16)return -1;
        tmp[i]=(x[b[0]/16]+x[b[1]/16]+p-y[i])%p;
      }
      int z=(tmp[0]+p-y[0])%p;
      if(r<m)a[r][col]=z;
      else if(a[r-m][col]!=z)return -2;
      if(col==0 && z!=((r+1)%m?0:2%p))return -3;
      for(int i=0;i<m;i++){y[i]=x[i];x[i]=tmp[i];}
    }
  }
  int k=0;
  for(int col=0;col<2*m&&k<m;col++){
    int b=k;
    while(b<m&&!a[b][col])b++;
    if(b==m)continue;
    for(int j=col;j<2*m;j++){int z=a[k][j];a[k][j]=a[b][j];a[b][j]=z;}
    for(int i=k+1;i<m;i++){
      int u=a[k][col],v=a[i][col];
      for(int j=col;j<2*m;j++)a[i][j]=(p*p+u*a[i][j]-v*a[k][j])%p;
    }
    k++;
  }
  return k;
}
static int first(int w,int m){
  int s[24];
  for(int j=0;j<m;j++){s[j+m]=s[j]=w%3;w/=3;}
  for(int d=1;d<m;d++){
    int j=0;
    while(j<d&&s[j]==s[j+d])j++;
    if(j==d)return d;
  }
  return m;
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
    int errors=0,count=0;
    for(int c=0;c<3;c++)for(int j=0;j<n;j++)errors+=g[0][c][j]!=g[16][c][j];
    for(int t=0;t<16;t++)for(int j=0;j<n;j++){
      int test=travel(t,j,"021021",0)==j||travel(t,j,"120102",0)==j;
      int x=travel(t,j,test?"10210202":"02021021",0);
      int y=travel(t,j,test?"20201201":"12012020",0);
      int a=(j+16)%n,b=(j+n-16)%n;
      if(!((x==a&&y==b)||(x==b&&y==a)))errors++;
      N[t][j][0]=x;N[t][j][1]=y;
      count+=test;
    }
    int total=1,miss=0,sum=0;
    for(int j=0;j<m;j++)total*=3;
    for(int i=0;i<total;i++){
      int d=first(i,m);
      miss+=d<m;
      sum+=d;
    }
    int binary=rank(2,m),trit=rank(3,m);
    if(trit!=m||binary<0||2*miss>=total)return 4;
    out("WAVE");field(m);field(count);field(binary);field(trit);
    field(total);field(miss);field(sum);field(errors);out("\n");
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
