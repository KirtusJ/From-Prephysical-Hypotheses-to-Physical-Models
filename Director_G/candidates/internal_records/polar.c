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

static int n,mask;
static int rot(int b,int k){return ((b<<k)|(b>>(n-k)))&mask;}
static int rev(int b){
    int m=0;
    for(int i=0;i<n;i++)m=2*m+((b>>i)&1);
    return m;
}
static int equiv(int a,int b){
    int t=rev(a);
    for(int i=0;i<n;i++)if(rot(a,i)==b||rot(t,i)==b)return 1;
    return 0;
}
static int f(int b,int q){
    int l=rot(b,1),r=rot(b,n-1);
    if(q==90)return l^r;
    if(q==54)return b^(l|r);
    return ((b^l^r)&~(b&l&r));
}
static int law(int q){
    int found=0,distinct=0,sparse=0,sd=0,eq=0,first=0;
    for(int v=0;v<=mask;v++){
        int a=0,b=v;
        for(int d=2;d<=64;d++){
            int c=a^f(b,q);a=b;b=c;
            if(b)continue;
            if(q==90 && rot(v,(n-d%n)%n)!=a)return 1;
            int ok=!((v&rot(v,1))|(a&rot(a,1)));
            found++;sparse+=ok;
            if(!equiv(v,a)){
                distinct++;
                if(ok){
                    sd++;
                    if(!first||first>d)first=d;
                    int diff=0;
                    for(int j=0;j<n;j++)diff+=((a>>j)&1)-((v>>j)&1);
                    eq+=diff==0;
                }
            }
            break;
        }
    }
    out("POLAR");field(q);field(n);field(found);field(distinct);field(sparse);
    field(sd);field(eq);field(first);out("\n");return 0;
}
/* Orientation of a given side. Only the two observed rows, distance
   truncated at R on each side, and k enter this decoder. */
static int sign(int b,int next,int left,int right,int k){
    int R=29*k+1;
    if(left<R || right<R){
        int side=left<R?-1:1,steps=side==-1?left:right;
        int a=b,c=side==1?next:next^f(b,54);
        for(int i=1;i<steps;i++){int z=a^f(c,54);a=c;c=z;}
        if(c)return 0;
        return (a&rot(a,4))?-side:side;
    }
    /* Either face of the middle excursion, reconstructed towards the given side. */
    int a=b,c=next;
    for(int i=1;i<29;i++){
        if(!c){
            int direct=(a&rot(a,4))?-1:1;
            return (k&1)?-direct:direct;
        }
        int z=a^f(c,54);a=c;c=z;
    }
    return 0;
}
static int x[500];
static int reader(int k){
    int R=29*k+1,L=58*k+29;
    x[0]=0;x[1]=17;
    for(int i=2;i<=L;i++)x[i]=x[i-2]^f(x[i-1],54);
    if(x[L]!=0||x[L-1]!=4128)return 2;
    for(int u=0;u<R;u++)if(x[R-1-u]!=x[R-1+u])return 3;
    int all=0,central=0;
    for(int j=1;j<L;j++){
        int a=j<R?j:R,b=L-j<R?L-j:R;
        for(int i=0;i<2*n;i++){
            int s=i<n?x[j]:rev(x[j]),p=i<n?x[j+1]:rev(x[j+1]);
            int m=i<n?x[j-1]:rev(x[j-1]);
            if(sign(rot(s,i%n),rot(p,i%n),a,b,k)!=1)return 4;
            if(sign(rot(s,i%n),rot(m,i%n),b,a,k)!=-1)return 5;
            all+=2;central+=a==R&&b==R?2:0;
        }
    }
    out("POLAR");field(-1);field(k);field(L);field(R);field(all);
    field(central);field(x[1]);field(x[L-1]);out("\n");return 0;
}
static int run(void){
    for(n=5;n<=13;n++){
        mask=(1<<n)-1;
        if(law(90)||law(54)||law(22))return 1;
    }
    n=13;
    for(int k=1;k<=8;k++){
        int err=reader(k);
        if(err)return err;
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
