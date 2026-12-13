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


/* P81. Integer scale 1e9. A numerical cross-check, not the interval proof. */
typedef long long I;
#define S 1000000000LL
#define DIM 4
typedef struct {I r,i;} C;
typedef C M[DIM][DIM];
static const int gap[3][7]={
 {559,1191,1191,1118,1191,1191,559},
 {700,1048,1050,1404,1050,1048,700},
 {921,971,829,1558,829,971,921}
};
static const int sign[6]={-1,1,1,1,1,-1};
static C plus(C a,C b){C z={a.r+b.r,a.i+b.i};return z;}
static C scale(C a,I h){C z={a.r*h,a.i*h};return z;}
static C divby(C a,I h){C z={a.r/h,a.i/h};return z;}
static C times(C a,C b){C z={(a.r*b.r-a.i*b.i)/S,(a.r*b.i+a.i*b.r)/S};return z;}
static C star(C a){a.i=-a.i;return a;}
#define EACH for(int i=0;i<n;i++)for(int j=0;j<n;j++)
static void identity(M a,int n){EACH {a[i][j].r=i==j?S:0;a[i][j].i=0;}}
static void product(M a,M b,M v,int n){
 M r;
 EACH {
  C sum={0,0};
  for(int k=0;k<n;k++)sum=plus(sum,times(a[i][k],b[k][j]));
  r[i][j]=sum;
 }
 EACH v[i][j]=r[i][j];
}
static void propagate(M u,int n,int ms,int pulse,int milliW){
 static const int H[4][4]={{0,0,0,0},{0,3,1,0},{0,1,1,0},{0,0,0,2}};
 M a,z,t;
 EACH {
  I drift=n==4?H[i][j]*1000LL:(i==j?(i==0?milliW:-milliW):0);
  I area=ms*drift*1000LL+(i==(j^1)?pulse*1570796327LL:0);
  a[i][j].r=0;a[i][j].i=-area/32;
 }
 identity(z,n);identity(t,n);
 for(int m=1;m<=12;m++){
  product(a,t,t,n);
  EACH {t[i][j]=divby(t[i][j],m);z[i][j]=plus(z[i][j],t[i][j]);}
 }
 for(int h=0;h<5;h++)product(z,z,z,n);
 product(z,u,u,n);
}
static void shot(M u,int n,int idx,int width,int w){
 identity(u,n);
 for(int i=0;i<7;i++){
  propagate(u,n,gap[idx][i]-(i==0||i==6?width/2:width),0,w);
  if(i<6)propagate(u,n,width,sign[i],w);
 }
}
static C compression(M u,int a,int b,int s){
 C z=plus(u[2*a][2*b],u[2*a+1][2*b+1]);
 return divby(plus(z,scale(plus(u[2*a][2*b+1],u[2*a+1][2*b]),s)),2);
}
static C entry(M u,int a,int b,int s){
 C z={0,0};
 for(int r=0;r<2;r++)z=plus(z,times(star(compression(u,r,a,s)),compression(u,r,b,s)));
 return z;
}
static void ppm(I x){field((int)((x+(x>=0?500:-500))/1000));}
static int run(void){
 M u,v;
 for(int j=0;j<3;j++){
  int even=0,odd=0;
  for(int i=0;i<7;i++){if(i%2)odd+=gap[j][i];else even+=gap[j][i];}
  if(even!=3500||even!=odd)return 1;
  for(int d=0;d<=20;d+=20){
   shot(u,4,j,d,0);
   for(int s=-1;s<=1;s+=2){
    C off=entry(u,0,1,s);
    out("GRAM");field(j);field(d);field(s);
    ppm(entry(u,0,0,s).r);ppm(entry(u,1,1,s).r);ppm(off.r);ppm(off.i);out("\n");
   }
  }
 }
 I mx=0;int peak=-1;
 for(int w=0;w<=2000;w+=10){
  shot(u,2,0,20,w);shot(v,2,2,20,w);
  I z=0;
  for(int i=0;i<2;i++){C a=plus(u[i][0],scale(v[i][0],-1));z+=times(a,star(a)).r;}
  if(z>mx){mx=z;peak=w;}
  if(w%100==0){out("SPIN");field(w);ppm(z);out("\n");}
 }
 out("SCAN 201");field(peak);ppm(mx);out("\n");
 for(int j=0;j<3;j++){
  int kicks[3]={200,620,750};int sum=0;
  out("FIELD");field(j);
  for(int k=0;k<3;k++){
   int y=1,t=0;
   for(int i=0;i<6;i++){
    t+=gap[j][i];
    int r=t-kicks[k];if(r>=-10&&r<=10)return 2;
    if(r<0)y=-y;
   }
   field(y);sum+=y*(k==0?2:1);
  }
  field(sum);out("\n");
 }
 return mx>540000?3:0;
}
#ifdef HOST
int main(void) {return run();}
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
