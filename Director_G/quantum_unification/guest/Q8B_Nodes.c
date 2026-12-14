/* Q8.B. Differential of the explicit real 13-coordinate polynomial
   readout for two points of C^2. Compute ranks modulo 10007.
   Full rank in this finite test implies full real rank at those points. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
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

typedef unsigned long long U;
static int fail;
static void value(const char *key,U x){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+x%10);x/=10;}while(x);
    out("Q8B ");out(key);out(" ");out(buf+n);out("\n");
}

typedef struct {int r,i;} C;
static C mul(C x,C y){return (C){x.r*y.r-x.i*y.i,x.i*y.r+x.r*y.i};}
static C sub(C x,C y){return (C){x.r-y.r,x.i-y.i};}
static C sc(C x,int t){return (C){x.r*t,x.i*t};}
static int A[13][10];
#define P 10007
static int mod(int v){int a=v%P;return a<0?a+P:a;}
static void put(int i,int j,C x){
    A[1+2*i][j]=mod(x.r);
    A[2+2*i][j]=mod(x.i);
}
static void block(int a,int j,int b){
    C w={a%3-1,a/3%3-1},z={a/9%3-1,a/27-1};
    C w2=mul(w,w),z2=mul(z,z),o={1,0},zero={0,0},u={0,1};
    C val[]={w,w2,sub(mul(w2,w),sc(z2,b)),z,mul(w,z),mul(z2,z)};
    C dw[]={o,sc(w,2),sc(w2,3),zero,z,zero};
    C dz[]={zero,zero,sc(z,-2*b),o,w,sc(z2,3)};
    A[0][j]=1;
    for(int k=1;k<5;k++)A[0][j+k]=0;
    for(int k=0;k<6;k++){
        put(k,j,val[k]);put(k,j+1,dw[k]);put(k,j+2,mul(u,dw[k]));
        put(k,j+3,dz[k]);put(k,j+4,mul(u,dz[k]));
    }
}
/* Fraction-free elimination modulo P. Inputs and residues have magnitude
   <10007 so each raw difference of products has magnitude <10007^2. */
static int rank_matrix(void){
    int r=0;
    for(int j=0;j<10;j++){
        int i=r;
        while(i<13&&!A[i][j])i++;
        if(i==13)continue;
        if(i!=r)for(int a=j;a<10;a++){
            int s=A[i][a];A[i][a]=A[r][a];A[r][a]=s;
        }
        for(int l=r+1;l<13;l++){
            int t=A[l][j];
            if(t)for(int a=j;a<10;a++)
                A[l][a]=mod(A[r][j]*A[l][a]-t*A[r][a]);
        }
        r++;
    }
    return r;
}
static int experiment(void){
    for(int b=0;b<=1;b++){
        U full=0,same=0,hist[11],code=0;
        for(int j=0;j<=10;j++)hist[j]=0;
        for(int i=0;i<81;i++)for(int j=0;j<i;j++){
            block(i,0,b);block(j,5,b);
            int r=rank_matrix();
            int s=i%9==j%9;
            full+=r==10;same+=s;
            if((r==10)!=(!s||b))fail++;
            hist[r]++;
            code=(code*257+(U)r)%1000000007;
        }
        value("blend",b);value("common",same);
        for(int j=0;j<11;j++)value("histogram",hist[j]);
        value("full",full);value("ordered",code);
    }
    value("fail",fail);return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
