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


/* U90. Integer guard diagnostics by Claude Fable 5.2.
   Director Codex retained the U89 I/O and field constructor. */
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
    out("U90 ");out(heading);out(line);used=0;
}




typedef struct{I n,d;}Q;
static I gc(I a,I b){if(a<0)a=-a;if(b<0)b=-b;while(b){I t=a%b;a=b;b=t;}return a;}
static Q mk(I n,I d){Q r;I k=gc(n,d);if(!k)k=1;if(d<0){n=-n;d=-d;}r.n=n/k;r.d=d/k;return r;}
static Q ad(Q a,Q b){return mk(a.n*b.d+b.n*a.d,a.d*b.d);}
static Q ml(Q a,Q b){return mk(a.n*b.n,a.d*b.d);}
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
static const I UN[3][3][3]={{{3,3,4},{6,1,8},{6,2,-1}},{{6,1,-10},{6,2,-1},{6,3,-4}},{{6,1,2},{6,2,-7},{6,3,-4}}};
#define NR 12
static const int RI[NR]={1,1,1,2,2,2,0,0,0,1,1,1};
static const int RO[NR][3]={{2,1,0},{2,1,0},{2,1,0},{0,2,1},{0,2,1},{0,2,1},{2,0,1},{2,0,1},{2,0,1},{1,2,0},{1,2,0},{1,2,0}};
static const I RD[NR][4]={
{220191629,191037,27041944,68928444},{220140402,146229,27062846,69003577},
{220007430,29700,27117220,69198704},{207007806,5439910,39833945,64071393},
{206901395,5489090,39819822,64142747},{206624906,5616985,39783119,64328043},
{141317897,5098792,39936364,130000000},{141288867,5158308,39905879,130000000},
{141213501,5312951,39826602,130000000},{277905339,9728148,28719566,0},
{277869625,9786244,28697185,0},{277776766,9937303,28638985,0}};
static const I RG[NR]={118284370,118188430,117939720,118284370,118188430,117939720,0,0,0,0,0,0};
static const I RA[6][3]={{-17191077,-31034913,-27468621},{-17071321,-30939264,-27341271},
{-16759926,-30690526,-27010104},{-17121046,-31622732,-27547905},
{-17001265,-31527505,-27420593},{-16689803,-31279862,-27089523}};
static const I RL[NR]={27233000,27209090,27146940,45273870,45308930,45400120,
45035170,45064200,45139570,38447730,38483440,38576300};
static const I A0[3]={590200000,295850000,84750000};
static const I XS[3]={-6931472,0,6931472};
static const I BS[4]={0,15,30,60};
static I b30[4][3],B150[4][3][3];
static I rd(I n,I d){return n>=0?(n+d/2)/d:-((-n+d/2)/d);}
static I ab(I v){return v<0?-v:v;}
static int load(int id){int u,i,j,f=0;Q t;
  zero();gauge();f+=ferm(3);f+=field(1,2,3,1,1);
  for(u=0;u<4;u++){
    if(u){zero();f+=field(UN[id][u-1][0],UN[id][u-1][1],UN[id][u-1][2],0,2);}
    for(i=0;i<3;i++){t=ml(b[i],mk(30,1));if(t.d!=1)f++;b30[u][i]=t.n;
      for(j=0;j<3;j++){t=ml(B[i][j],mk(150,1));if(t.d!=1)f++;B150[u][i][j]=t.n;}}
  }
  return f;}
static int experiment(void){
  int f=0,mis=0,dis=0,bad=0,r,i,j,k,x,u,id;
  for(r=0;r<NR;r++){
    I cb[4][3],cB[4][3][3],an[5][3],S0[3],t[5],p[5],mn,l,w=0;int n3=0;
    id=RI[r];f+=load(id);
    for(u=1;u<4;u++)for(i=0;i<3;i++)w+=W[i]*b30[u][i];
    if(w)f++;
    for(k=0;k<4;k++)for(i=0;i<3;i++){
      u=k?1+RO[r][k-1]:0;
      cb[k][i]=(k?cb[k-1][i]:0)+b30[u][i];
      for(j=0;j<3;j++)cB[k][i][j]=(k?cB[k-1][i][j]:0)+B150[u][i][j];}
    heading="seg";put(r);put(10+id);
    for(k=0;k<4;k++){for(i=0;i<3;i++)put(cb[k][i]);if(ab(cb[k][2])<=10)n3++;}
    put(n3);flush();
    t[0]=0;for(k=0;k<4;k++)t[k+1]=t[k]+RD[r][k];
    mn=A0[0];
    for(i=0;i<3;i++){I S=0;an[0][i]=A0[i];if(A0[i]<mn)mn=A0[i];
      for(k=0;k<4;k++){S+=cb[k][i]*RD[r][k];an[k+1][i]=A0[i]-rd(S*113,21300);
        if(an[k+1][i]<mn)mn=an[k+1][i];}
      S0[i]=S;}
    heading="nod";put(r);
    for(k=1;k<5;k++)for(i=0;i<3;i++)put(an[k][i]);
    put(mn);put(mn>=50000000);flush();
    l=RD[r][1]+RD[r][2];
    heading="len";put(r);put(l);put(l-RL[r]);put(46051702-l);flush();
    heading="sen";put(r);
    for(i=0;i<3;i++){I c=0;
      for(k=1;k<4;k++)for(j=0;j<3;j++){
        if(an[k][j]<=0){bad++;continue;}
        c+=rd(B150[1+RO[r][k-1]][i][j]*10000000,an[k][j]);}
      put(c);}
    flush();
    if(RG[r]){
      heading="res";put(r);
      for(i=0;i<3;i++){I e=an[4][i]+RA[r][i]-RG[r],e2;
        put(e);if(ab(e)>30)mis++;
        e2=e-rd(cb[0][i]*100000*113,21300);
        put(e2);if(ab(e2)<=30)dis++;}
      flush();
      heading="rho";put(r);
      for(x=0;x<4;x++){int na=0,nv=0;
        for(i=0;i<3;i++){I n=0,m=ab(cb[3][i]),v=-1;
          for(j=0;j<3;j++)n+=cB[3][i][j];
          n=ab(n);if(m<BS[x])m=BS[x];
          if(m)v=rd(rd(n*113*1000000000,71*m)*1000,RG[r]);
          put(v);
          if(v>3003000)nv++;else if(v>=2997000)na++;}
        put(na);put(nv);}
      flush();
    }
    for(x=0;x<3;x++){int cap=0;
      p[0]=0;p[4]=t[4];
      for(k=1;k<4;k++){p[k]=t[k]+XS[x];if(p[k]>t[4])p[k]=t[4];if(p[k]<0)p[k]=0;
        if(p[k]-t[k]!=XS[x])cap++;}
      heading="xi";put(r);put(x);put(cap);
      for(i=0;i<3;i++){I S=0,c=0;
        for(k=0;k<4;k++)S+=cb[k][i]*(p[k+1]-p[k]);
        for(k=1;k<4;k++)c+=b30[1+RO[r][k-1]][i]*(p[k]-t[k]);
        if(S+c!=S0[i])f++;
        if(XS[x]&&S==S0[i])f++;
        put(S-S0[i]);}
      flush();
    }
  }
  heading="chk";put(f);put(mis);put(dis);put(bad);flush();
  if(f){out("U90 fail 1\n");return 1;}
  out("U90 fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
