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


/* One autonomous step is (H tensor H) diag(1,1,i,-i).
   Amplitudes keep a common omitted denominator 2^t. */
typedef struct {I r,i;} C;
static void tick(C *x){
 C y[4];
 for(int j=0;j<4;j++){
   I a=0,b=0;
   for(int k=0;k<4;k++){
     int t=j&k, z=(t==1||t==2)?-1:1;
     if(k==3)z=-z;
     a+=z*(k<2?x[k].r:-x[k].i);
     b+=z*(k<2?x[k].i:x[k].r);
   }
   y[j].r=a;y[j].i=b;
 }
 for(int j=0;j<4;j++)x[j]=y[j];
}
static I sq(C x){return x.r*x.r+x.i*x.i;}
static void record(I a,I b,I c,I d){
 emit("JOINT ");num(a);emit(" ");num(b);emit(" ");num(c);emit(" ");num(d);emit("\n");
}
void draw(void){
 for(int j=0;j<4;j++){
  C v[4]={{0}};v[j].r=1;
  for(int t=1;t<=5;t++){
    tick(v);
    for(int k=0;k<4;k++){
      if(t<5 && sq(v[k])!=(1L<<(2*t-2)))stop(4);
      if(t==5 && (v[k].r!=0||v[k].i!=(j==k?32:0)))stop(5);
    }
  }
 }
 /* 0 skips. 1..4 select an outcome and retain the unnormalized ket. */
 for(int code=0;code<625;code++){
    int n=code,count=0;
    C v[4]={{1,0}};
    for(int t=1;t<=4;t++){
      tick(v);
      int z=n%5;n/=5;
      if(z){count++;for(int k=0;k<4;k++)if(k+1!=z)v[k].r=v[k].i=0;}
    }
    I mass=0;
    for(int k=0;k<4;k++)mass+=sq(v[k]);
    if(mass!=(256L>>(2*count)))stop(6);
    record(0,code,count,mass);
 }
 /* B alone at t=3, then A at t=4. */
 for(int b=0;b<2;b++){
    C v[4]={{1,0}};
    for(int j=0;j<3;j++)tick(v);
    for(int k=0;k<4;k++)if((k%2)!=b)v[k].r=v[k].i=0;
    tick(v);
    record(1,b,sq(v[0])+sq(v[1]),sq(v[2])+sq(v[3]));
 }
 stop(0);
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call draw\n ud2\n");
