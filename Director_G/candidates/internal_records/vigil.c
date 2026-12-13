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
#define LIMIT 24
static Cell world[2][LIMIT];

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
      if(x<=2){o->lc=1;x+=2;}
      o->backL=x;
    }
  }
  if(w->goR){
    int x=w->goR;
    if(x==5){
      if(s->live)return 3;
      if(s->rc){o->rc=0;o->goR=s->bit+1;}
      else o->goR=5;
    }else{
      if(!s->live){o->rc=1;x+=2;}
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
    if(a!=5&&b!=5){
      if(!o->cmp)o->cmp=(a-1)%2-(b-1)%2;
      if((a<=2)!=(b<=2))o->cmp=(a<=2)?-1:1;
    }
    int l=(a<=2||a==5),r=(b<=2||b==5);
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
    o->left=(l&&!r)?5:0;
    o->right=(r&&!l)?5:0;
    if(!o->left)o->goL=1;
    if(!o->right)o->goR=(l&&r)?s->bit+1:5;
  }
  return 0;
}
static void clear(Cell *x){
  x->live=x->bit=x->lc=x->rc=x->left=x->right=x->cmp=0;
  x->want=x->locked=x->retire=x->goL=x->backL=x->goR=x->backR=x->loan=x->receipt=0;
}
static int period(int n,int x){
  for(int k=1;k<n;k++)if(n%k==0&&(x>>k)==(x% (1<<(n-k))))return k;
  return n;
}
/* Auxiliary invariants. Do not enter local(). */
static int audit(Cell *b,int n){
  int loans=0,l=0,r=0;
  for(int i=0;i<n;i++){
    Cell *u=&b[i];
    l+=(u->goL!=0)+(u->backL!=0)-(u->live&&!u->left);
    r+=(u->goR!=0)+(u->backR!=0)-(u->live&&!u->right);
    loans+=u->locked-u->loan-u->receipt-u->retire;
    if(!u->live)continue;
    int j=(i+1)%n,left=0,right=0;
    while(!b[j].live){
      left+=b[j].lc;right+=b[j].rc;j=(j+1)%n;
    }
    if(left>1||right>1)return 13;
    if(u->retire&&(j==i||!b[j].locked))return 14;
  }
  if(l||r||loans)return 15;
  return 0;
}
/* Global tests below never feed back to the local update. */
static int testword(int n,int x,int *when,int *where){
  int p=period(n,x),count=n;
  int hits[LIMIT],last[LIMIT];
  for(int i=0;i<n;i++){
    Cell *a=&world[0][i];clear(a);
    a->live=1;a->bit=(x>>i)&1;a->left=a->right=5;
    last[i]=-1;hits[i]=0;
  }
  *when=0;
  for(int t=0;t<24*n*n*n+100;t++){
    Cell *a=world[t%2],*b=world[1-t%2];
    int c=0,good=0,mask=0;
    for(int i=0;i<n;i++){
      int rc=local(&a[(i+n-1)%n],&a[i],&a[(i+1)%n],&b[i]);
      if(rc)return rc;
      c+=b[i].live;
      if(b[i].live){
        mask+=1<<i;
        if(b[i].loan){
          if(last[i]>=0&&t-last[i]==2*p)hits[i]++;
          else hits[i]=0;
          last[i]=t;
        }
        good+=hits[i]>=3;
      }
    }
    if(c>count||c<n/p)return 10;
    int check=audit(b,n);if(check)return check;
    if(c<count){count=c;*when=t+1;}
    if(c==n/p&&good==c&&t>=*when+6*p){
      if(period(n,mask)!=p)return 11;
      *where=mask;return 0;
    }
  }
  return 12;
}
static int run(void){
  for(int n=1;n<=12;n++){
    int prim=0,peak=0,sum=0,maskSum=0,digest=1;
    for(int x=0;x<(1<<n);x++){
      int t,y,rc=testword(n,x,&t,&y);
      if(rc){out("FAIL");field(n);field(x);field(rc);out("\n");return rc;}
      prim+=period(n,x)==n;if(t>peak)peak=t;sum+=t;maskSum+=y;
      digest=(131*digest+31*t+y)%65521;
    }
    out("VIGIL");field(n);field(1<<n);field(prim);field(peak);field(sum);field(maskSum);field(digest);out("\n");
  }
  for(int x=0;x<2;x++){
    int t,y,s=x?0x14a7:0x24d;
    int rc=testword(15,s,&t,&y);if(rc)return rc;
    out("VIGIL");field(15);field(s);field(period(15,s));field(t);field(y);field(0);field(0);out("\n");
  }
  for(int n=16;n<=24;n++){
    int alt=(1<<n)/3;
    int examples[5]={1,alt,alt^4,((1<<n)-1)^1,0x5c57e3% (1<<n)};
    int peak=0,sum=0,digest=1;
    for(int j=0;j<5;j++){
      int t,y,rc=testword(n,examples[j],&t,&y);
      if(rc){out("FAIL");field(n);field(j);field(rc);out("\n");return rc;}
      if(t>peak)peak=t;sum+=t;digest=(131*digest+31*t+y)%65521;
    }
    out("VIGIL");field(n);field(5);field(peak);field(sum);field(digest);field(0);field(0);out("\n");
  }
  return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
