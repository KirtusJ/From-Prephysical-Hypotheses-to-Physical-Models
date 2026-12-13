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


/* Minimize the immediate binary history machine by distinguishing
   extensions. Then lift a minimal machine one tick of delay at a time. */
#define LIMIT (1<<18)
#define CAP (2*LIMIT)
typedef struct {int out,left,right;} Node;
static Node machine[2][LIMIT], key[LIMIT];
static int ids[2][LIMIT], head[CAP];
static int count;
static void clear_keys(void){
  count=0;
  for(int i=0;i<CAP;i++)head[i]=-1;
}
static int intern(Node k){
  unsigned h=((unsigned)k.out*0x9e3779b1u ^ (unsigned)k.left*0x85ebca77u ^
              (unsigned)k.right*0x27d4eb2fu) & (CAP-1);
  while(head[h]>=0){
    int i=head[h]; Node l=key[i];
    if(k.out==l.out&&k.left==l.left&&k.right==l.right)return i;
    h=(h+1)&(CAP-1);
  }
  if(count>=LIMIT)return -1;
  key[count]=k;head[h]=count;
  return count++;
}
/* Bit n-1 is the first sample. The center is time m. */
static int window(int word,int m){
  int answer=0;
  for(int k=0;k<m;k++){
    if(!(word&(1<<(m-1)))){
      if(answer)return 0;
      answer=1+((word>>m)&1);
    }
    word=((word<<1)^(word>>1))&((1<<(2*m))-1);
  }
  return answer;
}
#include "prefix_image.h"
static int successor(int i,int b,const void *ctx){
  const Node *v=ctx;
  return b?v[i].right:v[i].left;
}
static int freq[512];
static int controls(void){
  Node shift[5];
  for(int j=0;j<5;j++)shift[j]=(Node){0,(j*2)%4,(j*2+1)%4};
  if(pcp_prefix_image(5,2,successor,shift,ids[0],ids[1],freq))return 20;
  for(int i=0;i<4;i++)if(freq[i]!=1)return 21;
  shift[0].right=0;
  if(pcp_prefix_image(5,2,successor,shift,ids[0],ids[1],freq)!=PCP_IMAGE_COLLISION)return 22;
  shift[0].right=-1;
  if(pcp_prefix_image(5,2,successor,shift,ids[0],ids[1],freq)!=PCP_IMAGE_EDGE)return 23;
  return 0;
}
static int image_row(int m,int num,Node *u){
  int e=pcp_prefix_image(num,m,successor,u,ids[0],ids[1],freq);
  if(e)return 30+e;
  int lo=num,hi=0,sum=0,h=1;
  for(int j=0;j<(1<<m);j++){
    if(freq[j]<lo)lo=freq[j];
    if(freq[j]>hi)hi=freq[j];
    sum+=freq[j]; h=(h*131+freq[j])%65521;
  }
  if(sum!=num)return 35;
  out("IMAGES");field(m);field(sum);field(lo);field(hi);field(h);out("\n");
  return 0;
}
static int run(void){
  int control=controls();if(control)return control;
  for(int m=3;m<=9;m++){
    int n=2*m,size=1<<n,mask=size-1;
    int *p=ids[0],*q=ids[1],num=3;
    for(int w=0;w<size;w++)p[w]=window(w,m);
    Node *u=machine[0], *v=machine[1];
    int step=0;
    for(;;){
      if(++step>n)return 10;
      clear_keys();
      for(int w=0;w<size;w++){
        int next=(w<<1)&mask;
        Node sig={p[w],p[next],p[next+1]};
        q[w]=intern(sig);
        if(q[w]<0)return 11;
      }
      if(count==num)break;
      if(count<num)return 12;
      num=count;
      int *tmp=p;p=q;q=tmp;
    }
    for(int w=0;w<size;w++){
      int next=(w<<1)&mask;
      u[p[w]]=(Node){window(w,m),p[next],p[next+1]};
    }
    for(int w=0;w<size;w++){
      int next=(w<<1)&mask;Node l=u[p[w]];
      if(l.out!=window(w,m)||l.left!=p[next]||l.right!=p[next+1])return 13;
    }
    out("QUEUE");field(m);field(num);
    for(int delay=1;delay<m;delay++){
      clear_keys();
      for(int i=0;i<num;i++){
        Node a=u[i];
        p[i]=intern((Node){a.out,a.left,0});
        q[i]=intern((Node){a.out,a.right,0});
        if(p[i]<0||q[i]<0)return 14;
      }
      for(int j=0;j<count;j++){
        int state=key[j].left;
        v[j]=(Node){key[j].out,p[state],q[state]};
      }
      if(count<num)return 15;
      Node *tmp=u;u=v;v=tmp;
      num=count;
      field(num);
    }
    out("\n");
    int result=image_row(m,num,u);if(result)return result;
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
