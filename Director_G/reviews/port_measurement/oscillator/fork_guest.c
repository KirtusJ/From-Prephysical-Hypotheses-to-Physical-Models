/* PCP-OS x86-64. Unit-edge history clock, integer Taylor recurrence. */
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

#define N 208
#define T (10+N*N)
static I a[T],b[T],c[T];
static I delta(const I *v,int i){
  if(i<10)return (i?v[i-1]:0)-v[i+1];
  int x=(i-10)%N;
  return (i>=10+N?v[i-N]:(i==10?v[9]:0))-(i<T-N?v[i+N]:0)
          +(x?v[i-1]:0)-(x<N-1?v[i+1]:0);
}
void draw(void){
  a[0]=1L<<50;
  I *v=b,*w=c;
  for(int t=0;t<=320;t++){
    unsigned hash=0;
    I ready=0;
    for(int i=0;i<T;i++){
      v[i]=a[i];
      hash+=(unsigned)(i+1)*(unsigned)(a[i]^(a[i]>>32));
      if(i>=10+2*N&&(i-10)%N>=2){
        I y=(a[i]+(1L<<24))>>25;
        ready+=y*y;
      }
    }
    if(!(t%2)){
      emit("SAMPLE ");num(t);emit(" ");num(hash);emit(" ");num(ready);emit("\n");
    }
    if(t==320)break;
    for(int j=1;j<=16;j++){
      int seen=0;
      for(int i=0;i<T;i++){
        I d=delta(v,i)+2*j;
        I y=d>=0?d/(4*j):-1-((-1-d)/(4*j));
        w[i]=y;a[i]+=y;seen|=(y!=0);
      }
      I *tmp=v;v=w;w=tmp;
      if(!seen)break;
    }
  }
  stop(0);
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call draw\n ud2\n");
