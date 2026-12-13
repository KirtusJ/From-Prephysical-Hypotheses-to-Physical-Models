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


/* P82. Integer scale 1e9. A numerical cross-check, not the interval proof. */
typedef long long I;
#define S 1000000000LL
#define DIM 4
typedef struct {I r,i;} C;
typedef C M[DIM][DIM];
static const int gap[36][7]={
 {489,930,496,1207,512,1863,2503},
 {1518,1776,946,1029,712,1195,824},
 {340,915,674,2452,1016,633,1970},
 {907,1038,804,615,997,2347,1292},
 {692,907,496,1064,1701,2029,1111},
 {580,1595,2160,1043,1094,1362,166},
 {961,2446,506,449,454,1105,2079},
 {775,1279,1067,1617,1145,1104,1013},
 {675,1482,1567,1056,1122,1462,636},
 {674,1650,1143,1521,964,829,1219},
 {476,2114,866,819,2113,1067,545},
 {984,1339,1187,922,937,1739,892},
 {1029,1697,1053,473,1174,1830,744},
 {2199,966,1035,1702,443,1332,323},
 {467,2036,968,1393,842,571,1723},
 {1221,690,895,1640,1248,1670,636},
 {457,1564,451,1861,1396,575,1696},
 {2485,1813,783,831,435,1356,297},
 {569,1780,1435,737,869,1483,1127},
 {576,1590,577,796,675,1614,2172},
 {426,1298,1024,749,1583,1953,967},
 {424,1014,1257,926,1675,2060,644},
 {928,1801,717,1339,863,860,1492},
 {944,1068,697,779,1237,2153,1122},
 {595,960,834,969,1986,2071,585},
 {1946,1149,745,1202,784,1649,525},
 {580,578,455,2975,2157,447,808},
 {800,981,712,2102,1364,917,1124},
 {788,1193,700,2206,1036,601,1476},
 {2185,911,526,1037,714,2052,575},
 {766,1144,1320,1559,1211,1297,703},
 {313,1700,2111,1043,1354,1257,222},
 {492,1580,433,1398,1311,1022,1764},
 {1926,1135,570,1785,671,1080,833},
 {568,1595,2203,990,584,1415,645},
 {1194,939,924,1180,1028,1881,854}
};
static const int col[28][4]={
 {1,1,0,0},
 {1,-1,0,0},
 {1,0,1,0},
 {1,0,-1,0},
 {1,0,0,1},
 {1,0,0,-1},
 {0,1,1,0},
 {0,1,-1,0},
 {0,1,0,1},
 {0,1,0,-1},
 {0,0,1,1},
 {0,0,1,-1},
 {1,1,1,0},
 {1,1,-1,0},
 {1,-1,1,0},
 {1,-1,-1,0},
 {1,1,0,1},
 {1,1,0,-1},
 {1,-1,0,1},
 {1,-1,0,-1},
 {1,0,1,1},
 {1,0,1,-1},
 {1,0,-1,1},
 {1,0,-1,-1},
 {0,1,1,1},
 {0,1,1,-1},
 {0,1,-1,1},
 {0,1,-1,-1}
};
static const int sign[6]={1,1,-1,1,-1,1};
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
static void shot(M u,int n,int idx,int width,int polarity){
 identity(u,n);
 for(int i=0;i<7;i++){
  propagate(u,n,gap[idx][i]-(i==0||i==6?width/2:width),0,0);
  if(i<6)propagate(u,n,width,sign[i]*polarity,0);
 }
}
static C compression(M u,int a,int b,int s){
 C z=plus(u[2*a][2*b],u[2*a+1][2*b+1]);
 return divby(plus(z,scale(plus(u[2*a][2*b+1],u[2*a+1][2*b]),s)),2);
}
static void ppm(I x){field((int)((x+(x>=0?500:-500))/1000));}
static int edge(int r,int k) {
    return (r%2?-1:1)*col[k][r/2];
}
static int classical(void) {
 int best=0,nmax=0,old=0;
 for(int code=0;code<6561;code++){
  int score=0,pairs=0,msg[8],v=code;
  for(int r=0;r<8;r++){msg[r]=v%3;v/=3;}
  for(int k=0;k<28;k++){
   int bin[3]={0,0,0};
   for(int r=0;r<8;r++)bin[msg[r]]+=edge(r,k);
   for(int i=0;i<3;i++){
    int z=bin[i]<0?-bin[i]:bin[i];
    if(k<12)pairs+=z;
    score+=z*(k<12?6:1);
   }
  }
  if(score>best){best=score;nmax=0;}
  if(score==best)nmax++;
  if(pairs>old)old=pairs;
 }
 out("TRIT 6561");field(old);field(best);field(nmax);out("\n");
 return old!=34||best!=256;
}
static M table[2][36];
static int evaluate(int d){
 int n=4,weight=0;
 M total;
 EACH {total[i][j].r=0;total[i][j].i=0;}
 for(int z=0;z<2;z++)for(int a=0;a<36;a++){
  int balance=0,mass=0;
  for(int i=0;i<7;i++){
   if(gap[a][i]<=d)return 2;
   balance+=(i%2?-1:1)*gap[a][i];mass+=gap[a][i];
  }
  if(balance||mass!=8000)return 3;
  shot(table[z][a],n,a,d,z?-1:1);
 }
 for(int r=0;r<8;r++)for(int k=0;k<28;k++){
  M obs;
  EACH {obs[i][j].r=0;obs[i][j].i=0;}
  for(int z=0;z<2;z++){
   M u;
   product(table[z][8+k],table[z][r],u,n);
   EACH for(int l=0;l<4;l++)
      obs[i][j]=plus(obs[i][j],times(star(u[l][i]),u[l^1][j]));
  }
  int coeff=(k<12?6:1)*edge(r,k);
  weight+=coeff<0?-coeff:coeff;
  EACH {
   obs[i][j]=divby(obs[i][j],2);
   total[i][j]=plus(total[i][j],scale(obs[i][j],coeff));
  }
  if(d){
   out("CELL");field(r+1);field(k+1);
   for(int s=-1;s<=1;s+=2){
    C a=compression(obs,0,0,s),b=compression(obs,1,1,s),c=compression(obs,0,1,s);
    ppm(s*a.r);ppm(s*b.r);ppm(s*c.r);ppm(s*c.i);
   }
   out("\n");
  }
 }
 if(weight!=384)return 4;
 for(int i=0;i<n;i++){
  out("SCORE");field(d);field(i);
  for(int j=0;j<4;j++){
   C a=divby(total[i][j],384);ppm(a.r);ppm(a.i);
  }
  out("\n");
 }
 return 0;
}
static int run(void){
 int r=classical();if(r)return r;
 r=evaluate(0);if(r)return r;
 return evaluate(20);
}
#ifdef HOST
int main(void) {return run();}
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
