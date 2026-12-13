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


/* Four possible reductions of a segment. The zero-count state and the
   multiple-count state both map to no event, only at the final port. */
enum { LIT, ZERO, ONE, MANY };
static int merge(int a,int b){return a==LIT?b:b==LIT?a:MANY;}
static int token(int x,int y){return x?LIT:ZERO+y;}
static int report(int a){return a==MANY?0:a;}
typedef struct {int s1,s2,s3,a1,a2,e;} Stage;
typedef struct {int a,b;} Uses;

/* At time t these are old slots. A transition writes the slots for t+1.
   The argument source is read at the port only. Actuators receive trits.
   No circumference, position or time is passed in. */
static void step(int port,int source,const Stage *before,const Stage *here,
                 Stage *next){
  int s=port?source:before->s1^before->s3;
  int a=merge(port?LIT:before->a2,token(s,here->s1));
  next->s1=s;next->s2=here->s1;next->s3=here->s2;
  next->a1=a;next->a2=here->a1;
  next->e=port?report(before->a1):before->e;
}
static void actuate(Uses *r,int now,int prior){
  r->a=(r->a+now)%3;
  r->b=(r->b+prior)%3;
}

/* Harness. Index zero is the only marked site. Position j is bit j.
   In the model the source is independent of the attached reader. */
#define N 29
static Stage v[2][N];
static int X[6*N+4],Y[6*N+4],F[6*N+4],signal[6*N+4];
static int shift(int m,int a){return ((a<<1)&((1<<m)-1))^(a>>(m-1));}
static int truth(int m,int x,int y){
  int zeros=((1<<m)-1)^x;
  if(!zeros||(zeros&(zeros-1)))return 0;
  return (zeros&y)?ONE:ZERO;
}
static void at(int m,int t,int x,int y){
  X[t]=x;Y[t]=y;
  for(int i=t;i>0;i--){X[i-1]=Y[i];Y[i-1]=X[i]^shift(m,Y[i]);}
  for(int i=t;i<6*m;i++){X[i+1]=shift(m,X[i])^Y[i];Y[i+1]=X[i];}
  for(int i=0;i<=6*m;i++)F[i]=truth(m,X[i],Y[i]);
}
static void fill(int m,unsigned seed){
  for(int i=0;i<m;i++){
    seed=seed*1664525u+1013904223u;
    int z=(int)(seed>>20);
    Stage *s=&v[0][i];
    s->s1=z&1;s->s2=(z>>1)&1;s->s3=(z>>2)&1;
    s->a1=(z>>3)&3;s->a2=(z>>5)&3;s->e=(z>>7)%3;
  }
}
static int run_case(int m,int end,int *hash){
  Uses r={2,1};
  for(int t=0;t<=end;t++){
    Stage *old=v[t%2],*newrow=v[1-t%2];
    int now=report(old[m-1].a1),prior=old[m-1].e;
    int a=r.a,b=r.b;
    actuate(&r,now,prior);
    if((r.a-a+3)%3!=now||(r.b-b+3)%3!=prior)return 10;
    signal[t]=now;
    if(t>=m&&prior!=signal[t-m])return 11;
    if(t>=3*m-1&&now!=F[t-2*m+1])return 12;
    if(t>=4*m-1&&prior!=F[t-3*m+1])return 13;
    if(t>=3*m-1)*hash=(131*(*hash)+now+3*prior+9*r.a+27*r.b)%65521;
    for(int k=0;k<m;k++){
      step(k==0,k?0:X[t]&1,&old[k?k-1:m-1],&old[k],&newrow[k]);
      if(t>=3*k){
        int bit=(X[t-2*k]>>((m-k)%m))&1;
        if(newrow[k].s1!=bit)return 14;
      }
    }
  }
  return 0;
}
/* At t=3m-2 exactly one old slot can poison the payload at site 1. */
static int early(int m){
  int z[2],h=1;
  at(m,m-1,(1<<m)-3,0);
  for(int j=0;j<2;j++){
    fill(m,777u);
    v[0][0].s1=j;
    int rc=run_case(m,4*m,&h);if(rc)return rc;
    z[j]=signal[3*m-2];
  }
  if(z[0]+z[1]!=3||z[0]==z[1])return 15;
  return 0;
}
/* Hold later reports fixed when cutting one stored symbol. */
static int intervene(int m){
  at(m,m,(1<<m)-3,0);
  int count=0;
  for(int flip=0;flip<=1;flip++)for(int cut=0;cut<=1;cut++){
    fill(m,19u);
    Uses r={0,0};
    for(int t=0;t<4*m;t++){
      Stage *old=v[t%2],*newrow=v[1-t%2];
      int a=r.a,b=r.b;
      int now=report(old[m-1].a1);
      if(t==3*m-1){
        if(now!=ZERO)return 16;
        if(flip)old[m-1].a1=ONE;
        now=report(old[m-1].a1);
      }
      actuate(&r,now,old[m-1].e);
      if(t==3*m-1&&(r.a-a+3)%3!=ZERO+flip)return 17;
      if(t==4*m-1&&(r.b-b+3)%3!=(cut?0:ZERO+flip))return 18;
      for(int k=0;k<m;k++)step(k==0,k?0:X[t]&1,&old[k?k-1:m-1],&old[k],&newrow[k]);
      if(t==3*m&&cut)newrow[1].e=0;
    }
    count++;
  }
  return count==4?0:19;
}
static int run(void){
  for(int m=3;m<=N;m++){
    int rc=early(m);if(rc)return rc;
    rc=intervene(m);if(rc)return rc;
    int total=m<=7?(1<<(2*m)):4*m,zero=0,one=0,h=1;
    for(int j=0;j<total;j++){
      int x,y;
      if(m<=7){x=j% (1<<m);y=j>>m;}
      else {
        int bit=1<<(j/4);
        x=((1<<m)-1)^bit;
        y=(j&1)?bit:0;
        if(j%4==2)x^=shift(m,bit);
        if(j%4==3)x=(1<<m)-1;
      }
      at(m,m,x,y);
      fill(m,(unsigned)(j+17*m));
      rc=run_case(m,5*m-1,&h);if(rc)return rc;
      zero+=signal[3*m-1]==ZERO;
      one+=signal[3*m-1]==ONE;
    }
    out("RELAY");field(m);field(total);field(zero);field(one);field(h);out("\n");
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
