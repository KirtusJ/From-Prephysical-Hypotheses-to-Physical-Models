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

/* Coordinates are measured from the middle of a 1200-site ring. */
enum { N=1200, C=600 };
static int p[N],q[N];
static void alter(int i,int x,int y){
    for(int j=0;j<4;++j){
        p[C+i+j]^=(x>>j)&1;
        q[C+i+j]^=(y>>j)&1;
    }
}
static int window(const int *x,int i,int width){
    int v=0;
    while(width>0){ --width;v=v*2+x[C+i+width]; }
    return v;
}
static void emit(const int *x){
    for(int j=-21;j<=21;j+=21)field(window(x,j,21));
}
static int run(void){
    for(int kind=0;kind<=4;++kind)for(int word=0;word<8;++word){
        int w=(word>>2)&1,a=(word>>1)&1,b=word&1;
        for(int i=0;i<N;++i){
            p[i]=(38>>(i%6))&1;
            q[i]=(11>>(i%6))&1;
        }
        alter(2,15,0);
        if(w)alter(13,1,1);
        if(a){
            alter(49,1,1);
            if(kind!=4)alter(-168,3,6);
        }
        int x=157;
        if(kind==1||kind==2)x+=3*(kind-1-a);
        if(kind==3)x=166;
        if(b){
            alter(x,1,1);
            alter(-420,3,6);
        }
        int *u=p,*v=q;
        for(int t=0;t<=480;++t){
            if(t==0||t==48||t==72||t==102||t==216||t==288||t==318||t==480){
                out("ACQUIRE");field(kind);field(word);field(t);
                emit(u);emit(v);
                field(!u[C-5]||u[C-2]||!u[C+1]);field(u[C+9]);
                out("\n");
            }
            for(int i=0;i<N;++i)
                u[i]^=v[i]^(v[i==0?N-1:i-1]|v[i+1==N?0:i+1]);
            int *z=u;u=v;v=z;
        }
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
