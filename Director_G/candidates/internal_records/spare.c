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

typedef unsigned U;
static const U tap[]={0,0,1,1,1,2,1,1,14,8};
static U seen[16384], next[16384], controls[512], target[512], count;

static void gate(U cm, U t){
    controls[count]=cm;target[count]=t;count++;
}
static U low(U x){return x & (~x+1u);}
static void multi(U cm,U t,U spare){
    U a=low(cm);U b=low(cm-a);
    if(a+b==cm){gate(cm,t);return;}
    for(int i=0;i<2;i++){
        gate(a+b,spare);
        multi(cm-a-b+spare,t,a);
    }
}
static void slide(U d,U offset,U join){
    for(U i=d-1;i>0;i--){
        U x=1u<<(i+offset),y=x>>1;
        gate(x,y);gate(y,x);gate(x,y);
    }
    U t=1u<<offset;
    for(U i=0;i<d-1;i++)if(tap[d]&(1u<<i))gate(t<<(i+1),t);
    if(join){
        for(U i=1;i<d;i++)gate(0,1u<<i);
        multi((1u<<d)-2,1,1u<<d);
        for(U i=1;i<d;i++)gate(0,1u<<i);
    }
}
static U linear(U v,U n){
    U a=1u<<(n-1),p=v/a;
    for(U b=v&tap[n];b;b-=low(b))p^=1;
    return ((v%a)<<1)+p;
}
static void mask(U d,U r){
    for(U j=0;j<r;j++){
        U z=1u<<j;
        for(U i=0;i<d;i++){
            if(z&1)gate(1u<<(d+j),1u<<(d-1-i));
            z=linear(z,r);
        }
    }
}
static U strip(U d,U r,U z){
    U m=0;
    for(U j=0;j<d;j++){m=(m<<1)+(z&1);z=linear(z,r);}
    return m;
}
static int run(void){
    for(U d=3;d<=9;d++)for(U r=1;r<=5;r++)for(U twist=0;twist<=1;twist++){
        U words=1u<<d, n=words<<r;
        count=0;
        if(twist)mask(d,r);
        slide(d,0,1);slide(r,d,0);
        if(twist)mask(d,r);
        for(U j=0;j<count;j++){
            U v=controls[j],tail=v-low(v);
            if(tail!=low(tail) || (v&target[j]) || !target[j] ||
               low(target[j])!=target[j] || v>=n || target[j]>=n)return 1;
        }
        U changed=0,hash=0;
        for(U i=0;i<n;i++){
            U x=i;
            for(U j=0;j<count;j++)if((x&controls[j])==controls[j])x^=target[j];
            if(x>=n || (x%words)/2!=i%(words/2))return 2;
            U z=i/words,z2=linear(z,r);
            U u=(i%words)^(twist ? strip(d,r,z) : 0);
            U v=linear(u,d)^(u%(words/2)==0);
            if(x!=z2*words+(v^(twist ? strip(d,r,z2) : 0)))return 6;
            next[i]=x;seen[i]=0;
            if(i>=2*words && (x^next[words+i%words])&1)changed++;
            hash=(hash*31+x)%1000003;
        }
        U large=0,small=0,errors=0;
        for(U i=0;i<n;i++)if(!seen[i]){
            U x=i,len=0;
            do{
                if(seen[x])return 3;
                seen[x]=i+1;len++;x=next[x];
            }while(x!=i);
            if(i==0)small=len;
            else if(i==words)large=len;
            else return 4;
        }
        for(U i=0;i<n;i++)if(seen[i]!=seen[i^1])errors++;
        if(small!=words || large!=n-words || errors ||
           (!!changed)!=(twist && r>1))return 5;
        out("SPARE");field((int)d);field((int)r);field((int)twist);
        field((int)small);field((int)large);field((int)errors);
        field((int)changed);field((int)hash);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
