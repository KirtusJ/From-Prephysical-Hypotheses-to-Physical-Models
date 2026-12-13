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



/* 0 and 1 are events, 2 is silence. Inputs to the two readers
   are the only signals admitted at their two contacts. */
static int answer(int x,int y){return 1-x*y;}
typedef struct {int c,v;} Carrier;
typedef struct {int x,y,n; Carrier v[30];} Source;
static Source sources[4];
static int pair[10][2],conj[10][10],idx[70],phase[70];
static int make(void){
 int l=0;
 for(int i=0;i<5;i++)for(int j=i+1;j<5;j++){
   pair[l][0]=i;pair[l++][1]=j;
 }
 for(int u=0;u<10;u++)for(int v=0;v<10;v++){
   int p[5]={0,1,2,3,4};
   int a=pair[u][0],b=pair[u][1];p[a]=b;p[b]=a;
   int i=p[pair[v][0]],j=p[pair[v][1]];
   if(i>j){a=i;i=j;j=a;}
   int k=0;
   while(k<10&&(pair[k][0]!=i||pair[k][1]!=j))k++;
   if(k==10)return 1;
   conj[u][v]=k;
 }
 return 0;
}
static Carrier advance(Carrier a,const Source *s){
 int t[5]={4*s->x,7,4*s->y,7,9};
 a.v=conj[t[a.c]][a.v];a.c=(a.c+1)%5;return a;
}
static int port(Carrier a){return a.c==2&&(a.v==0||a.v==4)?a.v/4:2;}
static int build(void){
 int count=0;
 for(int i=0;i<4;i++){
  Source *s=sources+i;s->x=i/2;s->y=i%2;
  Carrier p={0,2};int n=0,signals=0;
  do{
   if(n>=30||count>=70)return 2;
   idx[count]=i;phase[count++]=n;s->v[n]=p;
   if(port(p)<2){
    if(port(p)!=answer(s->x,s->y))return 3;
    signals++;
    out("SOURCE");field(i);field(n);field(port(p));
   }
   ++n;p=advance(p,s);
  }while(p.c!=0||p.v!=2);
  if(signals!=1)return 4;
  field(n);out("\n");s->n=n;
 }
 return count==70?0:5;
}

static const int px[3][5]={{4,1,2,3,0},{1,0,2,3,4},{0,1,2,3,4}};
static const int py[3][5]={{3,4,2,0,1},{0,2,1,3,4},{0,1,2,3,4}};
static int show(int s){return s<2?2:(s>2);}
static int latch(int s,int v){return v==2?s:s==2?v:s==v?2:s;}

/* State indices q=0, A=1..b, F=b+1..2b, T=2b+1..3b. */
static int ux(int s,int v,int b){
 if(v==2)return s;
 if(v==0)return s==0?2*b+1:s==2*b+1?0:s;
 return s>b?s:s==b?0:s+1;
}
static int uy(int s,int v,int b){
 if(v==2||s==0)return s;
 int h=(2-v)*b;
 return s<=b?s+h:s>h&&s<=h+b?s-h:s;
}
static int disp(int s,int b){return s<=b?2:s>2*b;}
static int inverses(void){
 for(int a=0;a<=2;a++)for(int d=0;d<=2;d++)for(int s=0;s<5;s++)for(int c=0;c<3;c++){
  int t=py[d][px[a][s]],u=latch(c,show(s));
  int r=px[a][py[d][t]];
  if(r!=s||latch(u,show(r))!=c)return 6;
 }
 out("INVERSE 135\n");
 int count=0;
 for(int b=1;b<=64;b++){
  for(int a=0;a<=2;a++)for(int d=0;d<=2;d++)for(int s=0;s<=3*b;s++){
   int t=uy(ux(s,a,b),d,b);
   t=uy(t,d,b);
   if(a==1&&t<=b)t=t?t-1:b;
   else if(a==0)t=ux(t,a,b);
   if(t!=s)return 7;
   count++;
  }
 }
 out("FAMILY 64");field(count);out("\n");
 return 0;
}

/* Every source phase. Measure silence across the wrap as well.
   Fixed-rate substitution flips one side at a time without moving an event. */
static int scan(void){
 for(int u=0;u<4;u++)for(int v=0;v<4;v++){
  Source *l=sources+u,*r=sources+v;
  int truth=answer(answer(l->x,l->y),answer(r->x,r->y));
  int trials=0,worst=0,firstmax=0,longest=0,total=0,mut=0,missX=0,missY=0,hash=1;
  for(int i=0;i<l->n;i++)for(int j=0;j<r->n;j++){
   int first=0,last=0,gap=0,t=0,s=0,h=2,seen=0;
   do{
    int x=port(l->v[(t+i)%l->n]),y=port(r->v[(t+j)%r->n]);
    h=latch(h,show(s));
    if(h==1-truth)return 8;
    s=px[x][s];
    if(show(s)==1-truth)return 9;
    s=py[y][s];t++;
    if(show(s)==1-truth||t>300)return 10;
    if(show(s)==truth){
      if(!first)first=t;
      if(last&&t-last>gap)gap=t-last;
      last=t;seen++;
    }
    hash=(131*hash+7*s+h)%65521;
   }while(t%l->n||t%r->n||s);
   if(!first)return 11;
   if(first+t-last>gap)gap=first+t-last;
   if(first>firstmax)firstmax=first;
   if(gap>worst)worst=gap;
   if(t>longest)longest=t;
   total+=seen;trials++;
   for(int dir=0;dir<2;dir++){
   int want=dir?answer(answer(l->x,l->y),r->x*r->y):answer(l->x*l->y,answer(r->x,r->y));
   int z=0,p=0,k=0,err=0,live=0,al=0;
   do{
    int x=port(l->v[(k+i)%l->n]),y=port(r->v[(k+j)%r->n]);
    if(!dir&&x<2)x=1-x;
    if(dir&&y<2)y=1-y;
    z=py[y][px[x][z]];
    p=uy(ux(p,x,3),y,3);++k;
    if(show(z)==1-want)err=1;
    if(show(z)==want)live=1;
    if(disp(p,3)==1-want||k>30000)return 12;
    if(disp(p,3)==want)al=1;
   }while(k%l->n||k%r->n||z||p);
   if(!al)return 13;
   mut+=err;
   if(dir)missY+=!live;else missX+=!live;
   }
  }
  out("MERGE");field(u);field(v);field(trials);field(truth);field(firstmax);field(worst);
  field(longest);field(total);field(mut);field(missX);field(missY);field(hash);out("\n");
 }
 return 0;
}

static int isolated(void){
  for(int disable=0;disable<2;disable++)for(int flip=0;flip<2;flip++){
   Carrier p={0,flip?0:2},q={0,2};
   int s=0,c=2;
   out("LOCAL");field(disable);field(flip);
   for(int t=0;t<4;t++){
    c=latch(c,show(s));
    int x=port(p),y=port(q);
    if((x<2)!=(t==2)||(y<2)!=(t==2))return 14;
    s=py[y][px[disable?2:x][s]];
    field(show(s));field(c);
    p=advance(p,sources+1);q=advance(q,sources+1);
   }
   if(c!=(disable?2:flip))return 15;
   out("\n");
  }
  return 0;
}
/* Two independent pairs feed one more receiver, one stationary state
   per reader. Simulate every primary bit pattern from phase zero.
   The proof for other phases uses the measured gap and a general bound. */
static int tree(void){
 int mx=0,mg=0,count=0,checksum=1;
 for(int a=0;a<256;a++){
  int who[4],s[2]={0,0},state=0,t=0,first=0,last=0;
  int bits[4];
  for(int i=0;i<4;i++){
   who[i]=(a>>(2*i))&3;bits[i]=(who[i]!=3);
  }
  int truth=answer(answer(bits[0],bits[1]),answer(bits[2],bits[3]));
  do{
   for(int j=0;j<2;j++){
    Source *u=sources+who[2*j],*v=sources+who[2*j+1];
    int x=port(u->v[t%u->n]),y=port(v->v[t%v->n]);
    s[j]=py[y][px[x][s[j]]];
   }
   state=uy(ux(state,show(s[0]),61),show(s[1]),61);
   ++t;
   if(disp(state,61)==1-truth||t>150000)return 16;
   if(disp(state,61)==truth){
    if(!first)first=t;
    if(last&&t-last>mg)mg=t-last;
    last=t;count++;
   }
   checksum=(131*checksum+state)%65521;
  }while(t%60||s[0]||s[1]||state);
  if(!first)return 17;
  if(t>mx)mx=t;
  if(first+t-last>mg)mg=first+t-last;
 }
 out("TREE 256");field(mx);field(mg);field(count);field(checksum);out("\n");
 return mg>183?18:0;
}
static int run(void){
 int r=make();if(r)return r;
 r=build();if(r)return r;
 r=inverses();if(r)return r;
 r=isolated();if(r)return r;
 r=scan();if(r)return r;
 return tree();
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
