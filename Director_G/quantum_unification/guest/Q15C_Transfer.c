/* Diagonal mass counts by squared minors. Ordered vacuum products by a
   finite null-shell sum. Integers throughout, no continuum extrapolation. */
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
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("Q15C");out(line);used=0;
}


static int bad;
static int weight(int pattern,int i,int n) {
    switch(pattern){
    case 0: return 1;
    case 1: return 1+(i%2);
    case 2: return i==0?257:1;
    default:return i==n-1?257:1;
    }
}
static void project(int n,int r,int pat){
    I norm=0,partial=0,check=0;
    for(int mask=1;mask<(1<<n);mask++){
        int count=0,low=0;
        for(int i=0;i<n;++i)if(mask&(1<<i)){
            ++count; if(2*i>=n-1)++low;
        }
        if(count!=r)continue;
        I v=1;
        for(int i=0;i<n;++i)if(mask&(1<<i)){
            v*=weight(pat,i,n);
            for(int j=0;j<i;++j)if(mask&(1<<j))v*=(i-j)*(i-j);
        }
        norm+=v;partial+=low*v;check+=count*v;
    }
    if(norm<=0||partial<=0||check!=norm*r||partial>check)++bad;
    put(1);put(n);put(r);put(pat);put(norm);put(partial);put(check);flush();
}
typedef struct { int e,x,y,z; } Four;
static Four shell[160];
static int size;
static int build(void){
    for(int e=1;e<=4;++e)
    for(int x=-e;x<=e;++x)
    for(int y=-e;y<=e;++y)
    for(int z=-e;z<=e;++z)
        if(x*x+y*y+z*z==e*e){
            if(size>=160)return 0;
            Four v={e,x,y,z};shell[size++]=v;
        }
    return 1;
}
static int kernel(Four p,Four k,int tau,int a,int b,int c){
    int sum=0;
    for(int j=0;j<size;++j) {
        Four r=shell[j];
        if(r.e+k.e!=b||r.x+k.x||r.y+k.y||r.z+k.z!=c)continue;
        if(p.z!=r.z||p.y!=r.y)continue;
        if((p.e-r.e==tau&&p.x-r.x==a)||(p.e-r.e==-tau&&p.x-r.x==-a))
            sum+=12/r.e;
    }
    return sum;
}
static void products(int tau,int a,int b,int c) {
    I s=0;
    for(int i=0;i<size;++i) for(int j=0;j<size;++j){
        Four p=shell[i],k=shell[j];
        int x=kernel(p,k,tau,a,b,c)+kernel(k,p,tau,a,b,c);
        s+=8LL*(12/p.e)*(12/k.e)*x*x;
    }
    int m=(tau*tau-a*a)*(b*b-c*c);
    if(m>=0)++bad;
    put(2);put(tau);put(a);put(b);put(c);put(s);put(s*m*m);flush();
}
static int experiment(void) {
    for(int n=2;n<=7;++n)for(int r=1;r<=n;++r)
        for(int pat=0;pat<4;++pat) project(n,r,pat);
    if(!build())++bad;
    for(int a=1;a<=4;++a)for(int t=1-a;t<a;++t)
    for(int b=2;b<=6;++b)for(int c=0;c<b;++c)products(t,a,b,c);
    if(bad){out("Q15C fail 1\n");return 1;}
    out("Q15C fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
