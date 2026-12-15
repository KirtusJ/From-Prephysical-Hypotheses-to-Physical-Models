/* Q11B. Each step lies in a copy of the hexagonal lattice.
   Probe one and positive sign at phase 1 are fixed on the first contact.
   Compare branches (++),(+-) and the common coordinate record.
   Length never exceeds 6. Every coordinate has magnitude <=6, each
   skew product before accumulation <=12. No floating point. */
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
    out("Q11B ");out(key);out(" ");out(buf+n);out("\n");
}

typedef struct {int x,y,a;} V;
typedef struct {V d,r,t;} Path;
static const int x[6]={1,0,-1,-1,0,1}, y[6]={0,1,1,0,-1,-1};
static V add(V p,int i,int sign){
    int a=x[i]*sign,b=y[i]*sign;
    return (V){p.x+a,p.y+b,p.a+p.x*b-p.y*a};
}
static Path step(Path w,int i,int s,int b) {
    return (Path){add(w.d,i,1),add(w.r,i,s),add(w.t,i,b?-s:s)};
}
static int far(V a,int left){
    return a.x>left||a.x< -left||a.y>left||a.y< -left||
        a.x+a.y>left||a.x+a.y< -left;
}
static U closed[7],scalar[7],live[7],power[7],wrong[7];
static void scan(Path p,int n){
    int left=6-n;
    if(far(p.d,left)||far(p.r,left)||far(p.t,left))return;
    if(n>=4&&!far(p.d,0)&&!far(p.r,0)&&!far(p.t,0)){
        closed[n]++;
        if(p.d.a==0&&p.t.a+p.r.a==0){
            scalar[n]++;
            if(p.r.a){live[n]++;power[n]+=(U)(p.r.a*p.r.a);}
        }else if(p.r.a!=p.t.a) wrong[n]++;
    }
    if(!left)return;
    for(int i=0;i<6;++i)for(int s=-1;s<=1;s+=2)for(int b=0;b<2;++b)
        scan(step(p,i,s,b),n+1);
}
static int experiment(void){
    Path z={{0,0,0},{0,0,0},{0,0,0}};
    Path w=step(z,0,1,0);
    scan(w,1);
    if(live[4]||live[5]||!live[6])fail++;
    const char *cl[]={"closed4","closed5","closed6"};
    const char *sc[]={"clean4","clean5","clean6"};
    const char *ga[]={"gate4","gate5","gate6"};
    const char *fa[]={"false4","false5","false6"};
    for(int n=4;n<=6;n++){
        value(cl[n-4],closed[n]);value(sc[n-4],scalar[n]);
        value(ga[n-4],live[n]);value(fa[n-4],wrong[n]);
    }
    value("area_squares",power[6]);
    U receipts=0;
    for(int h=0;h<6;++h)for(int i=0;i<6;++i) {
        Path u=step(z,h,1,0);
        u=step(u,(h+3)%6,-1,0);u=step(u,i,1,1);
        u=step(u,(h+3)%6,1,0);u=step(u,h,-1,0);u=step(u,(i+3)%6,1,1);
        if(far(u.r,0)||far(u.t,0)||far(u.d,0)||u.d.a||
            u.r.a+u.t.a||u.r.a!=4*(x[h]*y[i]-x[i]*y[h]))fail++;
        receipts+=u.r.a!=0;
    }
    value("oriented",receipts);value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
