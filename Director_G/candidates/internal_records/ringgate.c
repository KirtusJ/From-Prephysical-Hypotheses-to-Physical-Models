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


/* A target cell carries its fixed symbol. Mobile symbol 4 in the
   extended dynamics is an explicitly supplied inert register value. */
static const int tetra[5][5]={
 {0,3,1,2,4},{2,1,3,0,4},{3,0,2,1,4},{1,2,0,3,4},{0,1,2,3,4}
};
static int dynamics(void){
  for(int i=0;i<5;i++)for(int j=0;j<5;j++)for(int k=0;k<5;k++){
    if(tetra[k][tetra[j][i]]!=tetra[tetra[k][j]][tetra[k][i]])return 1;
  }
  int inv[5][5];
  for(int c=0;c<5;c++)for(int p=0;p<5;p++)inv[c][tetra[c][p]]=p;
  static int seen[15625];
  for(int z=0;z<15625;z++){
    int s[3],p[3],next[3],v=z,h=0;
    for(int i=0;i<3;i++){s[i]=v%5;v/=5;p[i]=v%5;v/=5;}
    for(int i=0;i<3;i++)next[(i+1)%3]=tetra[s[i]][p[i]];
    for(int i=2;i>=0;i--){
      if(inv[s[i]][next[(i+1)%3]]!=p[i])return 2;
      h=25*h+5*next[i]+s[i];
    }
    if(h<0||h>=15625||seen[h]++)return 3;
  }
  out("RING 15625 125\n");
  for(int xy=0;xy<4;xy++){
    int s[3]={xy/2,xy%2,0},p[3]={2,4,4},next[3],mask=0;
    out("TRACE");field(xy);
    for(int t=1;t<=6;t++){
      for(int i=0;i<3;i++)next[(i+1)%3]=tetra[s[i]][p[i]];
      int code=0;
      for(int i=0;i<3;i++){
        p[i]=next[i];code=code*10+p[i];
        if(p[i]==(xy==3))return 4;
        if(p[i]<2)mask|=1<<(t-1);
      }
      field(code);
    }
    field(mask);out("\n");
    if(p[0]!=2||p[1]!=4||p[2]!=4||!mask)return 5;
  }
  return 0;
}

/* No fixed-step cap. For one input the lap permutation comes
   from A4 or S5, so each orbit closes in at most six laps. The
   four traces can have a longer joint least common multiple. */
static int q,b,m,T[10][10],word[6],period[4],hit[4][40];
static int cases,fixed,quiet,stable,fixedcut,strictsync,cutonly,tmin,qmin;
static int gcd(int a,int c){while(c){int r=a%c;a=c;c=r;}return a;}
static int trial(int probe){
  int joint=1,good=1,allhit=1,early=10000,valid=(1<<m)-1,common=valid;
  for(int i=0;i<4;i++){
    int target=i==3?0:b;
    int bad=0,yes=0,z=probe,t=0;
    do {
      for(int j=0;j<m;j++){
        int c=word[j];
        if(c>=q)c=(c==q?i/2:i%2)*b;
        z=T[c][z];
        if(t>=40)return 6;
        hit[i][t]=z==target;
        ++t;
        if(z==0||z==b){
          if(t<early)early=t;
          if(z==target)yes|=1<<(t%m);
          else bad|=1<<(t%m);
        }
      }
    }while(z!=probe);
    if(bad)good=0;
    if(!yes)allhit=0;
    common&=yes;
    valid&=yes&~bad;
    period[i]=t;joint=joint/gcd(joint,t)*t;
  }
  cases++;cutonly+=valid!=0;
  if(!allhit)return 0;
  stable+=good;fixedcut+=good&&common;
  for(int k=0;k<joint;k++){
    if(!hit[0][k%period[0]]||!hit[1][k%period[1]]||
       !hit[2][k%period[2]]||!hit[3][k%period[3]])continue;
    fixed++;strictsync+=good;
    if(k+1<tmin)tmin=k+1;
    if(k+1==early&&probe!=0&&probe!=b){
      quiet++;
      if(k+1<qmin)qmin=k+1;
    }
    break;
  }
  return 0;
}
static int search(void){
  int top=1;
  for(int j=2;j<m;j++)top*=q;
  cases=fixed=quiet=stable=fixedcut=strictsync=cutonly=0;tmin=qmin=10000;
  for(int x=0;x<m;x++)for(int y=x+1;y<m;y++)for(int i=0;i<top;i++){
    int v=i;
    for(int j=0;j<m;j++){
      if(j==x)word[j]=q;
      else if(j==y)word[j]=q+1;
      else{word[j]=v%q;v/=q;}
    }
    for(int p=0;p<q;p++){int r=trial(p);if(r)return r;}
  }
  out("LOOP");field(q);field(b);field(m);field(cases);field(fixed);field(quiet);
  field(stable);field(fixedcut);field(strictsync);field(cutonly);
  field(tmin==10000?-1:tmin);field(qmin==10000?-1:qmin);out("\n");
  return 0;
}
static int run(void){
  int r=dynamics();if(r)return r;
  q=4;b=1;
  for(int i=0;i<q;i++)for(int j=0;j<q;j++)T[i][j]=tetra[i][j];
  for(m=2;m<=6;m++){r=search();if(r)return r;}
  int a[10],d[10];q=0;
  for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){a[q]=i;d[q++]=j;}
  for(int i=0;i<10;i++)for(int j=0;j<10;j++){
    int u=a[j],v=d[j];
    if(u==a[i]||u==d[i])u=a[i]+d[i]-u;
    if(v==a[i]||v==d[i])v=a[i]+d[i]-v;
    int e=0;
    while(e<10&&!((u==a[e]&&v==d[e])||(v==a[e]&&u==d[e])))e++;
    if(e==10)return 7;
    T[i][j]=e;
  }
  for(b=4;b<=7;b+=3)for(m=2;m<=5;m++){r=search();if(r)return r;}
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
