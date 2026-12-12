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


/*STENCIL*/
static I x[2*M],v[2*M],w[2*M];
static I floorDiv(I a,I b){return a<0?-1-((-1-a)/b):a/b;}
void draw(void){
  x[F]=1L<<45;
  for(int t=0;t<=32000;t++){
    if(!(t%320)){
      emit("METER ");num(t/32);emit(" ");num(x[F]);emit(" ");num(x[F+M]);emit("\n");
    }
    if(t==32000)break;
    for(int i=0;i<2*M;i++)v[i]=x[i];
    for(int j=1;j<=22;j++){
      for(int i=0;i<M;i++){
        w[i]=(i==F?0:-42960*v[M+i]);w[M+i]=(i==F?0:42960*v[i]);
      }
      for(unsigned k=0;k<sizeof(mat)/sizeof(mat[0]);k++){
        int i=mat[k][0],u=mat[k][1],b=mat[k][2];
        w[i]+=b*v[u];w[M+i]+=b*v[M+u];
      }
      int seen=0;
      for(int i=0;i<2*M;i++){
        I r=w[i]?floorDiv(w[i]+17184*j,34368*j):0;
        v[i]=r;x[i]+=r;seen|=r!=0;
      }
      if(!seen)break;
    }
  }
  stop(0);
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call draw\n ud2\n");
