typedef unsigned int Pixel;
typedef long I;
static I sc(I n,I a,I b,I c,I d,I e,I f) {
  register I r10 __asm__("r10")=d,r8 __asm__("r8")=e,r9 __asm__("r9")=f;
  I result;
  __asm__ volatile("syscall":"=a"(result):"a"(n),"D"(a),"S"(b),"d"(c),
    "r"(r10),"r"(r8),"r"(r9):"rcx","r11","memory");return result;
}
static void emit(const char *s) {
  I n=0;while(s[n])n++;
  while(n){I k=sc(1,1,(I)s,n,0,0,0);if(k<=0)return;n-=k;s+=k;}
}
static void num(I n) {
  char b[24];int i=23;b[i]=0;
  if(n<0){emit("-");n=-n;}
  do{b[--i]=48+n%10;n/=10;}while(n);
  emit(b+i);
}
static void stop(I code){sc(60,code,0,0,0,0,0);for(;;){}}


/* Integer density evolution in a bipartite phase frame. No shift.
   Index 0..9 is the stem, 10+4*x+y is the pair. Index 3 per arm is latched. */
#define N 26
#define E (N*N)
static I a[E],b[E],c[E];
static int anti[N][N],haz[N],toA[N],toB[N];
static void edge(int i,int j){anti[j][i]=1;anti[i][j]=-1;}
static void generate(const I *v,I *w,int g,int q){
  for(int i=0;i<N;i++)for(int j=0;j<N;j++){
    int n=N*i+j;
    I z=-(haz[i]+haz[j])*v[n];
    {
      if(i>=10 && j>=10){
        int x=(i-10)/4,y=(i-10)%4,r=(j-10)/4,s=(j-10)%4;
        if(x==r && x>=2) z+=2*(x==3?g:q)*v[N*toA[i]+toA[j]];
        if(y==s && y>=2) z+=2*(y==3?g:q)*v[N*toB[i]+toB[j]];
      }
    }
    w[n]=z;
  }
  for(int i=0;i<N;i++)for(int k=0;k<N;k++)if(anti[i][k]){
    int t=2*anti[i][k];
    for(int j=0;j<N;j++){
      w[i*N+j]+=t*v[k*N+j];
      w[j*N+i]+=t*v[j*N+k];
    }
  }
}
static void run(int g,int q,int h){
  for(int i=0;i<E;i++)a[i]=0;
  a[0]=1L<<50;
  for(int i=10;i<N;i++){
    int x=(i-10)/4,y=(i-10)%4;
    haz[i]=g*((x==2)+(y==2))+q*((x==3)+(y==3));
    toA[i]=i+(x==3?-4:4);toB[i]=i+(y==3?-1:1);
  }
  I *v=b,*w=c;
  for(int t=0;t<=80*h;t++){
    if(!(t%h)){
      I same=0,one=0;
      for(int i=0;i<N-1;i++){
        if(i<10||((i-10)/4<3&&(i-10)%4<3))same+=a[i*N+i];
        else one+=a[i*N+i];
      }
      emit("LATCH ");num(g);emit(" ");num(q);emit(" ");num(t/h);emit(" ");
      num(same);emit(" ");num(one);emit(" ");num(a[E-1]);emit("\n");
    }
    if(t==80*h)break;
    for(int i=0;i<E;i++)v[i]=a[i];
    for(int j=1;j<=21;j++){
      generate(v,w,g,q);
      int any=0;
      for(int i=0;i<E;i++){
        I z=w[i];
        if(z){
          I u=((z>0?z:-z)+j*h)/(2*j*h);
          w[i]=z>0?u:-u;
          a[i]+=w[i];
          any|=(u!=0);
        }
      }
      if(!any)break;
      I *tmp=v;v=w;w=tmp;
    }
  }
}
void draw(void){
  for(int i=0;i<10;i++)edge(i,i+1);
  for(int i=0;i<4;i++)for(int j=0;j<2;j++){
    edge(10+4*i+j,11+4*i+j);
    edge(10+4*j+i,14+4*j+i);
  }
  run(1,0,16);run(2,0,16);run(8,0,32);run(32,0,128);run(1,1,16);
  stop(0);
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call draw\n ud2\n");
