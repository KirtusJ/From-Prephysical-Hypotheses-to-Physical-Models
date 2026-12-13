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

static int mask,n;
static int l(int b){return ((b<<1)&mask)|(b>>(n-1));}
static int r(int b){return (b>>1)|((b&1)<<(n-1));}
static int sparse(int v){return !(v&l(v));}
static int f(int b,int q){
    int a=l(b),c=r(b);
    if(q==90)return a^c;
    if(q==54)return b^(a|c);
    return (a^b^c)&~(a&b&c);
}
static int counts[33][2];
static int census(void){
    for(int d=1;d<=2*n;d++)counts[d][0]=counts[d][1]=0;
    for(int v=0;v<=mask;v++){
        int a=0,b=v,u=v;
        for(int d=1;d<=2*n;d++){
            u=r(u);
            if(!b){
                if(u!=a || sparse(a)!=sparse(v))return 1;
                counts[d][0]++;
                counts[d][1]+=sparse(v);
            }
            int c=a^l(b)^r(b);
            a=b;b=c;
        }
        if(a || b!=v)return 2;
    }
    for(int d=1;d<=2*n;d++){
        out("VISIT");field(n);field(d);field(counts[d][0]);field(counts[d][1]);out("\n");
    }
    return 0;
}
static unsigned char seen[65536];
static int cycles(int q){
    int N=1<<(n+n),orbits=0,longest=0,zz=0,ss=0,gg=0;
    for(int i=0;i<N;i++)seen[i]=0;
    for(int i=0;i<N;i++)if(!seen[i]){
        int size=0,x=i,z=0,s=0,g=0,rz=0,rs=0,rg=0;
        do{
            if(seen[x])return 3;
            seen[x]=1;
            size++;
            int a=x>>n,b=x&mask;
            z+=!a;s+=!a&&sparse(b);g+=sparse(a);
            rz+=!b;rs+=!b&&sparse(a);rg+=sparse(b);
            x=(b<<n)|(a^f(b,q));
        }while(x!=i);
        if(z!=rz||s!=rs||g!=rg||z>2)return 4;
        zz+=z*z;ss+=s*s;gg+=g*g;
        orbits++;
        if(size>longest)longest=size;
    }
    out("VISIT");field(-q);field(n);field(orbits);field(longest);
    field(zz);field(ss);field(gg);out("\n");
    return 0;
}
static int run(void){
    for(n=5;n<=16;n++){
        mask=(1<<n)-1;
        int e=census();
        if(e)return e;
        if(n<=8 && (cycles(90)||cycles(54)||cycles(22)))return 3;
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
