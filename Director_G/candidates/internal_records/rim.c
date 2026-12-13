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

/* Cylindrical columns, with a possible height reversal on each lateral seam. */
static int n,L,H;
static int neighbor(int v,int dir,int mask){
    int x=v/H,y=v%H;
    if(dir==2)return y?v-1:-1;
    if(dir==3)return y<L?v+1:-1;
    int left=dir?(x+n-1)%n:x;
    if((mask>>left)&1)y=L-y;
    return (dir?left:(x+1)%n)*H+y;
}
static int bit(int v){
    int x=v/H,y=v%H%6;
    if(x>2 || y%3==0)return 0;
    return x!=1 || y==2 || y==4;
}
static int walk(int mask){
    int v=0;
    for(int t=1;t<=2*n;t++){
        v=neighbor(v,0,mask);
        if(!v)return t;
    }
    return 0;
}
/* Build a rooted isomorphism by carrying the local vertical direction. */
static int mate[364],orient[364],depth[364],q[364],seen[364];
static int ball(int root,int mask,int r){
    for(int i=0;i<n*H;i++){mate[i]=-1;seen[i]=0;}
    mate[root]=root;q[0]=root;orient[root]=0;depth[root]=0;seen[root]=1;
    int size=1;
    for(int i=0;i<size;i++){
        int a=q[i],b=mate[a];
        if(bit(a)!=bit(b))return -1;
        for(int d=0;d<4;d++){
            int s=neighbor(a,d,0);
            int t=neighbor(b,d<2?d:(d^orient[a]),mask);
            if((s<0)!=(t<0))return -2;
            if(s<0)continue;
            int rev=orient[a];
            if(d<2)rev^=(mask>>(d?(a/H+n-1)%n:a/H))&1;
            if(mate[s]>=0){
                if(mate[s]!=t || orient[s]!=rev)return -3;
            }else if(depth[a]<r){
                if(seen[t])return -4;
                seen[t]=1;mate[s]=t;orient[s]=rev;depth[s]=depth[a]+1;q[size++]=s;
            }
        }
    }
    /* Check all induced edges on the second ball including frontier edges. */
    for(int i=0;i<size;i++)for(int d=0;d<4;d++){
        int a=q[i],s=neighbor(a,d,0);
        int t=neighbor(mate[a],d<2?d:(d^orient[a]),mask);
        if(s>=0 && ((mate[s]>=0)!=seen[t]))return -5;
    }
    return size;
}
static int run(void){
    for(n=5;n<=28;n++)for(L=6;L<=12;L+=6){
        H=L+1;
        int seam=1<<(n-1),volume=0,joined=0;
        for(int v=0;v<n*H;v++){
            if(v%H && v%H!=L){
                int z=bit(v-1)^bit(v+1);
                for(int m=0;m<=seam;m+=seam)
                    if(z!=(bit(v)^(bit(neighbor(v,0,m))&bit(neighbor(v,1,m)))))return 1;
            }
            int how=ball(v,seam,n/2-1);
            if(how<1)return 2;
            volume+=how;
        }
        if(walk(0)!=n || walk(seam)!=2*n)return 3;
        if(n<=12)for(int m=0;m<(1<<n);m++){
            int t=walk(m);
            if(!t)return 4;
            joined+=t==2*n;
        }
        out("RIM");field(n);field(L);field(n*H);field(volume);
        field(n/2);field(joined);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
