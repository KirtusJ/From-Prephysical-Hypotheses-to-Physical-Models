#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif


/* U89. Gauge coefficients by Claude Fable 5.2.
   Director Codex adapted I/O, retaining the original 14 inputs and
   appending all remaining U88 charge triples exactly once. */
typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static const char *heading;
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("U89 ");out(heading);out(line);used=0;
}




typedef struct{I n,d;}Q;
static I gc(I a,I b){if(a<0)a=-a;if(b<0)b=-b;while(b){I t=a%b;a=b;b=t;}return a;}
static Q mk(I n,I d){Q r;I k=gc(n,d);if(!k)k=1;if(d<0){n=-n;d=-d;}r.n=n/k;r.d=d/k;return r;}
static Q ad(Q a,Q b){return mk(a.n*b.d+b.n*a.d,a.d*b.d);}
static Q ml(Q a,Q b){return mk(a.n*b.n,a.d*b.d);}
static int eq(Q a,I n,I d){Q e=mk(n,d);return a.n==e.n&&a.d==e.d;}
static void pq(Q a){put(a.n);put(a.d);}
static Q b[3],B[3][3];
static const I CG[3]={0,2,3},W[3]={115,-333,218};
static void zero(void){int i,j;for(i=0;i<3;i++){b[i]=mk(0,1);for(j=0;j<3;j++)B[i][j]=mk(0,1);}}
static void gauge(void){int i;for(i=0;i<3;i++){b[i]=ad(b[i],mk(-11*CG[i],3));B[i][i]=ad(B[i][i],mk(-34*CG[i]*CG[i],3));}}
/* k=0 Weyl, k=1 complex scalar, m copies */
static int field(I d3,I d2,I y6,int k,I m){
  Q C[3],T[3];int i,j;
  C[0]=mk(y6*y6,60);T[0]=ml(C[0],mk(d3*d2,1));
  C[1]=mk(d2*d2-1,4);T[1]=mk(d2*(d2*d2-1)*d3,12);
  if(d3==1){C[2]=mk(0,1);T[2]=mk(0,1);}
  else if(d3==3){C[2]=mk(4,3);T[2]=mk(d2,2);}
  else if(d3==6){C[2]=mk(10,3);T[2]=mk(5*d2,2);}
  else if(d3==8){C[2]=mk(3,1);T[2]=mk(3*d2,1);}
  else return 1;
  for(i=0;i<3;i++){
    Q t=ml(T[i],mk(m,1));
    b[i]=ad(b[i],ml(t,mk(k?1:2,3)));
    for(j=0;j<3;j++){
      Q c=ml(C[j],mk(k?4:2,1));
      if(i==j)c=ad(c,mk((k?2:10)*CG[i],3));
      B[i][j]=ad(B[i][j],ml(t,c));
    }
  }
  return 0;
}
static int ferm(I g){int f=0;
  f|=field(3,2,1,0,g);f|=field(3,1,-4,0,g);f|=field(3,1,2,0,g);
  f|=field(1,2,-3,0,g);f|=field(1,1,6,0,g);return f;}
static Q wdot(void){Q s=mk(0,1);int i;for(i=0;i<3;i++)s=ad(s,ml(b[i],mk(W[i],1)));return s;}
static int chk(const I *en,const I *ed){int i,j,f=0;
  for(i=0;i<3;i++)for(j=0;j<3;j++)if(!eq(B[i][j],en[3*i+j],ed[3*i+j]))f++;return f;}
static void prow(void){int i,j;for(i=0;i<3;i++)pq(b[i]);pq(wdot());
  for(i=0;i<3;i++)for(j=0;j<3;j++)pq(B[i][j]);}
static const I SMn[9]={199,27,44,9,35,12,11,9,-26},SMd[9]={50,10,5,10,6,1,10,2,1};
static const I GNn[9]={19,3,44,1,49,4,11,3,76},GNd[9]={15,5,15,5,3,1,30,2,3};
static const I HGn[9]={9,9,0,3,13,0,0,0,0},HGd[9]={50,10,1,10,6,1,1,1,1};
static const I c3[24]={1,3,3,3,1,1,1,8,3,3,6,8,3,1,6,6,8,8,3,6,6,6,6,6};
static const I c2[24]={2,1,1,2,1,3,3,1,2,3,1,2,1,1,2,1,1,3,3,1,2,1,3,2};
static const I cy[24]={3,-2,4,1,6,0,6,0,-5,-2,2,3,-8,12,5,-4,6,0,4,8,-1,-10,-4,-7};
static int experiment(void){
  int f=0,i,j,k;Q s;
  zero();gauge();f+=ferm(3);f+=field(1,2,3,1,1);
  if(!eq(b[0],41,10))f++;
  if(!eq(b[1],-19,6))f++;
  if(!eq(b[2],-7,1))f++;
  f+=chk(SMn,SMd);
  heading="one";for(i=0;i<3;i++)pq(b[i]);flush();
  heading="two";for(i=0;i<3;i++)for(j=0;j<3;j++)pq(B[i][j]);flush();
  s=wdot();if(s.n)f++;
  heading="nul";put(W[0]+W[1]+W[2]);pq(s);flush();
  if(W[0]+W[1]+W[2])f++;
  heading="v";
  for(j=0;j<3;j++){Q v=mk(0,1);
    for(i=0;i<3;i++)v=ad(v,ml(B[i][j],mk(W[i],1)));
    v=ml(v,mk(b[j].d,b[j].n));pq(v);}
  flush();
  zero();f+=ferm(1);f+=chk(GNn,GNd);
  for(i=0;i<3;i++)if(!eq(b[i],4,3))f++;
  heading="gen";for(i=0;i<3;i++)pq(b[i]);flush();
  zero();f+=field(1,2,3,1,1);f+=chk(HGn,HGd);
  for(i=0;i<24;i++)for(k=1;k>=0;k--){
    zero();f+=field(c3[i],c2[i],cy[i],k,1);
    heading=k?"S":"F";put(c3[i]);put(c2[i]);put(cy[i]);prow();flush();
  }
  heading="chk";put(f);flush();
  if(f){out("U89 fail 1\n");return 1;}
  out("U89 fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
