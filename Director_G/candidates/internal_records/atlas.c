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

/* Two independent query lanes and one loan/receipt lane.
   At a live site the two incoming replies belong to its own scan.
   A cursor lives only in the open interval between live sites. */
typedef struct {
  int live,bit,lc,rc,left,right,cmp,want,locked,retire;
  int goL,backL,goR,backR,loan,receipt;
} Cell;
enum { Q=65536, END=2*Q+1 };

/* Read only the old cells west, here, east. Output ports go one hop. */
static int local(const Cell *w,const Cell *s,const Cell *e,Cell *o){
  o->bit=s->bit;o->live=s->live;o->lc=s->lc;o->rc=s->rc;
  o->left=s->left;o->right=s->right;o->cmp=s->cmp;o->want=s->want;
  o->locked=s->locked;o->retire=s->retire;
  o->goL=o->backL=o->goR=o->backR=o->loan=o->receipt=0;
  if(e->goL){
    if(s->live||s->lc){o->lc=0;o->backL=s->bit+1;}
    else o->goL=1;
  }
  if(w->backL){
    int x=w->backL;
    if(s->live){
      if(o->left)return 1;
      o->left=x;
    }else{
      if(o->backL)return 2;
      if(x<=Q){o->lc=1;x+=Q;}
      o->backL=x;
    }
  }
  if(w->goR){
    int x=w->goR;
    if(x==END){
      if(s->live)return 3;
      if(s->rc){o->rc=0;o->goR=s->bit+1;}
      else o->goR=END;
    }else{
      if(!s->live){o->rc=1;x+=Q;}
      o->backR=x;
    }
  }
  if(e->backR){
    if(s->live){
      if(o->right)return 4;
      o->right=e->backR;
    }else{
      if(o->backR)return 5;
      o->backR=e->backR;
    }
  }
  if(!s->live){o->loan=e->loan;o->receipt=w->receipt;return 0;}
  /* Protection runs even while comparison is in progress. */
  if(w->receipt){
    if(!o->locked)return 6;
    o->locked=0;
  }
  if(e->loan){
    if(o->retire)return 7;
    if(!o->locked&&s->want)o->retire=1;
    else o->receipt=1;
  }
  if(!o->locked&&!o->retire&&!s->want){o->locked=1;o->loan=1;}
  if(o->left&&o->right){
    int a=o->left,b=o->right;
    if(a!=END&&b!=END){
      if(!o->cmp)o->cmp=(a-1)%Q-(b-1)%Q;
      if((a<=Q)!=(b<=Q))o->cmp=(a<=Q)?-1:1;
    }
    int l=(a<=Q||a==END),r=(b<=Q||b==END);
    if(l&&r){
      if(o->retire){
        if(o->locked||o->loan||o->receipt)return 8;
        o->live=o->retire=0;o->receipt=1;
        return 0;
      }
      o->want=o->cmp<0;
      o->cmp=0;
    }
    if(o->goL||o->goR)return 9;
    o->left=(l&&!r)?END:0;
    o->right=(r&&!l)?END:0;
    if(!o->left)o->goL=1;
    if(!o->right)o->goR=(l&&r)?s->bit+1:END;
  }
  return 0;
}
static void clear(Cell *x){
  x->live=x->bit=x->lc=x->rc=x->left=x->right=x->cmp=0;
  x->want=x->locked=x->retire=x->goL=x->backL=x->goR=x->backR=x->loan=x->receipt=0;
}

#define M 16
#define V (16*M)
typedef int Graph[3][V];
static const int edges[3][16]={
 {12,9,8,15,14,11,13,10,2,1,7,5,0,6,4,3},
 {11,15,13,9,10,12,8,14,6,3,4,0,5,2,7,1},
 {9,8,11,13,15,14,10,12,1,0,6,2,7,3,5,4}};
static Graph g[17];
static int update(Graph a,int c,int n){
  int p[V],q[V],b[V];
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
static int travel(int t,int node,const char *s,int step){
  while(*s){node=g[t%16][*s-'0'][node];t+=step;s++;}
  return node;
}

/* Chart from words in a single frozen graph. Position keys in this harness
   are only array handles. The post-initialization rule reads T neighbors. */
static int go(int s,int i,const char *w){return travel(s,i,w,0);}
static const char *u[4]={"","020","0120","010"},*d[4]={"","0","2","20"};
static int anchors[4*M],west[V],east[V],slot[V][16],input[V];
static int chart(int s,int m){
  int n=16*m,h=0,seen[V];
  for(int i=0;i<n;i++)seen[i]=0;
  for(int i=0;i<n;i++)if(go(s,i,"012120")==i){
    if(h>=4*m)return 20;
    anchors[h++]=i;
    east[i]=go(s,i,"02021021");west[i]=go(s,i,"12012020");
    for(int a=0;a<4;a++)for(int b=0;b<4;b++){
      int v=go(s,go(s,i,u[a]),d[b]);slot[i][a*4+b]=v;
      if(!a)seen[v]++;
    }
  }
  if(h!=4*m)return 21;
  for(int i=0;i<n;i++)if(seen[i]!=1)return 22;
  for(int j=0;j<h;j++){
    int i=anchors[j];
    if(east[west[i]]!=i||west[east[i]]!=i)return 23;
    for(int k=0;k<n;k++)seen[k]=0;
    int x=i;
    for(int k=0;k<m;k++){
      for(int b=0;b<16;b++)if(seen[slot[x][b]]++)return 24;
      x=east[x];
    }
    if(x!=i)return 25;
  }
  return 0;
}
enum { I, A, B, C };
enum { CA, AI, BI };
typedef struct {
  Cell lane[4];
  int wait[3],move[3],buf[4],cmp[3];
} Site;
static Site www[2][V];
/* The two frozen words and their reversals. A separate finite counter at
   each anchor is initialized by a local return and advances modulo 16. */
static const char *moves[4]={"02021021","12012020","10210202","20201201"};
static const int route[16]={0,0,3,1,0,3,3,3,1,1,2,0,1,2,2,2};
static int phase[V];
static void init(Site *s,int i){
  for(int k=0;k<4;k++){
    Cell *q=&s->lane[k];
    clear(q);
    q->live=1;q->left=q->right=END;
    for(int j=0;j<16;j++)q->bit=2*q->bit+input[slot[i][j^(4*k)]];
    s->buf[k]=0;
  }
  for(int b=0;b<3;b++)s->wait[b]=s->move[b]=s->cmp[b]=0;
}
/* Pulse writes every other tick. Two separate one-bit stages.
   Earlier jobs are absorbed at live destination boundaries. */
static int front(const Site *q,int link,int dst,int src){
  return q->lane[dst].live?q->lane[src].live:q->wait[link];
}
/* Parallel update at physical T-position x. Arguments x-2,x-1,x,x+1.
   Virtual coordinates I,C=x and A,B=t-x. No time argument is used. */
static int advance(const Site *ll,const Site *l,const Site *q,const Site *r,Site *next){
  for(int k=0;k<4;k++){
    int moving=k==A||k==B;
    int rc=local(&(moving?q:l)->lane[k],&(moving?l:q)->lane[k],
                 &(moving?ll:r)->lane[k],&next->lane[k]);
    if(rc)return rc;
  }
  for(int b=0;b<3;b++)next->wait[b]=l->move[b];
  next->move[CA]=front(q,CA,A,C);
  next->move[AI]=front(q,AI,I,A);
  next->move[BI]=front(q,BI,I,B);
  /* First align C on A. A's buffer follows A, moving one hop each tick.
     AI reads that buffer on its own independent schedule. */
  next->buf[0]=front(l,CA,A,C)?l->lane[C].bit:l->buf[0];
  next->buf[1]=next->move[AI]?q->lane[A].bit:q->buf[1];
  next->buf[2]=next->move[BI]?q->lane[B].bit:q->buf[2];
  next->buf[3]=next->move[AI]?q->buf[0]:q->buf[3];
  for(int b=0;b<3;b++){
    int z=q->lane[I].bit-q->buf[b+1];
    next->cmp[b]=z?z:(r->lane[I].live?0:r->cmp[b]);
  }
  return 0;
}
static int chosen(const Site *q){
  return q->lane[I].live&&q->cmp[0]<=0&&q->cmp[1]<=0&&q->cmp[2]<=0;
}

/* Global verifier. No size, phase, oracle or stopping criterion enters advance(). */
static int facing(int x,int k,int steps){
  x=slot[x][4*k];
  for(int j=0;j<steps;j++)x=east[x];
  return x;
}
static int check(Site *s,int x,int p,int tick){
  int won=1;
  for(int k=A;k<=C;k++){
    int peer=slot[x][4*k];
    for(int j=0;j<p&&!s[peer].lane[I].live;j++)peer=east[peer];
    if(!s[peer].lane[I].live)return 31;
    int a=x,b=peer,z=0;
    for(int j=0;j<p;j++,a=east[a],b=east[b]){
      int sym=s[b].lane[I].bit;
      if(s[a].buf[k]!=sym)return 32;
      if(!z)z=s[a].lane[I].bit-sym;
      int moving=facing(a,k,k==C?0:tick%p);
      if(s[a].lane[k].bit!=s[moving].lane[I].bit||
         s[a].lane[k].live!=s[moving].lane[I].live)return 33;
    }
    if(z!=s[x].cmp[k-1])return 34;
    if(z>0)won=0;
  }
  return chosen(&s[x])==won?0:35;
}
static int experiment(int m,int frame,int *mask,int *last){
  int n=4*m,p=1;
  for(int i=0;i<n;i++){
    int x=anchors[i];
    init(&www[0][x],x);
    phase[x]=go(frame,x,"010121")==x;
  }
  for(;p<m;p++){
    int j=0;
    while(j<n){
      int x=anchors[j];
      if(www[0][x].lane[I].bit!=www[0][facing(x,0,p)].lane[I].bit)break;
      j++;
    }
    if(j==n)break;
  }
  int count=n;
  *last=0;
  for(int t=1;t<=24*m*m*m+120;t++){
    Site *a=www[1-t%2],*b=www[t%2];
    int c=0;
    for(int j=0;j<n;j++){
      int x=anchors[j],k=route[phase[x]],s=(frame+t-1)%16;
      phase[x]=(phase[x]+1)%16;
      int w=go(s,x,moves[k^1]),ww=go(s,w,moves[k^1]),e=go(s,x,moves[k]);
      if(w!=west[x]||ww!=west[west[x]]||e!=east[x])return 40;
      int rc=advance(&a[ww],&a[w],&a[x],&a[e],&b[x]);
      if(rc)return rc;
      c+=b[x].lane[I].live;
    }
    if(c>count||c<n/p)return 36;
    if(c<count){count=c;*last=t;}
    if(c==n/p&&t>=*last+5*p-2){
      int selected=0;
      for(int h=0;h<4;h++){
        int z=0;
        for(int j=16*h;j<16*h+16&&j<n;j++){
          int x=anchors[j];
          if(b[x].lane[I].live){int rc=check(b,x,p,t);if(rc)return rc;}
          if(chosen(&b[x])){z+=1<<(j%16);selected++;}
        }
        if(t==*last+5*p-2)mask[h]=z;
        if(mask[h]!=z)return 37;
      }
      if(!selected)return 38;
      if(t>=*last+16*p+5)return 0;
    }
  }
  return 39;
}
/* Retain each result. Groups of 16 words in increasing order.
   Each 8-hex-digit entry consists of last removal time then mask. */
static void detail(int word,int last,int mask){
  static char line[136];
  const char *digits="0123456789abcdef";
  if(!(word%16))out("WORDS ");
  unsigned z=((unsigned)last<<16)|(unsigned)mask;
  for(int i=0;i<8;i++)line[8*(word%16)+i]=digits[(z>>(28-4*i))&15];
  if(word%16==15){line[128]='\n';line[129]=0;out(line);}
}
static int run(void){
  for(int m=1;m<=M;m++){
    int n=16*m;
    for(int c=0;c<3;c++)for(int j=0;j<n;j++){
      int u=j%16,v=edges[c][u],r=c==2?4:6;
      g[0][c][j]=v+16*((m+j/16+(u==r)-(v==r))%m);
    }
    for(int t=1;t<=16;t++){
      for(int c=0;c<3;c++)for(int i=0;i<n;i++)g[t][c][i]=g[t-1][c][i];
      for(int c=0;c<3;c++)if(update(g[t],c,n))return 3;
    }
    for(int c=0;c<3;c++)for(int j=0;j<n;j++)if(g[0][c][j]!=g[16][c][j])return 19;
    for(int t=0;t<16;t++){
      int rc=chart(t,m);if(rc)return rc;
      if(!t&&m<=4){
        int total=1<<(4*m),uniq=0,mix=1,peak=0;
        for(int word=0;word<total;word++){
          for(int j=0;j<n;j++)input[j]=0;
          for(int j=0;j<4*m;j++)input[anchors[j]]=(word>>j)&1;
          int masks[4],last;
          rc=experiment(m,t,masks,&last);if(rc)return rc;
          if(last>65535)return 42;
          detail(word,last,masks[0]);
          if(last>peak)peak=last;
          uniq+=(masks[0]&(masks[0]-1))==0;
          mix=(131*mix+last*17+masks[0])%65521;
        }
        out("CENSUS");field(m);field(total);field(uniq);field(peak);field(mix);out("\n");
      }
      for(int sample=0;sample<7;sample++){
      unsigned seed=1234u+(unsigned)sample*2654435761u+(unsigned)(m*17+t);
      for(int j=0;j<n;j++){
        seed=1664525u*seed+1013904223u;
        input[j]=(int)(seed>>31);
        if(!sample&&t<5)input[j]=0;
        if(!sample&&t==5)input[j]=(j/16+j%16)%2;
      }
      if(!sample&&t==1)input[slot[anchors[0]][2]]=1;
      if(!sample&&t>=2&&t<=4){
        int x=anchors[0],y=facing(x,t-1,m/2+1);
        input[slot[x][1]]=input[slot[y][1]]=1;
      }
      if(!sample&&t==6)for(int j=16;j<n;j++)input[j]=input[j%16];
      int masks[4],last;
      rc=experiment(m,t,masks,&last);if(rc)return rc;
      out(sample?"EXTRA":"ATLAS");field(m);field(t);field(last);
      for(int j=0;j<4;j++)field(masks[j]);
      out("\n");
      }
    }
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
