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


/* P80. States 0..k-1 allowed at launch, then A,F,T. */
static int act(int k,int b,int x,int y,int s,int left) {
    if(left) {
        if(x) return s<k+b?(s+1)%(k+b):s;
        if(s<k) return s+1==k?k+2*b:s+1;
        return s==k+2*b?0:s;
    }
    int shift=y?b:2*b;
    if(s>=k&&s<k+b)return s+shift;
    if(s>=k+shift&&s<k+shift+b)return s-shift;
    return s;
}
static int report(int k,int b,int s) {
    return s<k+b?2:(s>=k+2*b);
}

#define MAXQ 48
#define NODES (MAXQ*17)
static int wait0[NODES],any[NODES];
/* Relax longest silent prefixes and silent stretches on the reachable graph.
   The memory and signed run length encode a vertex. -1 denotes unreached. */
static int census(int k,int b) {
    int reach=0,arcs=0,first=0,gap=0,n=k+3*b,w=2*b+1;
    if(n>MAXQ||w>17)return 1;
    for(int x=0;x<2;x++)for(int y=0;y<2;y++) {
        for(int i=0;i<w*n;i++) wait0[i]=any[i]=-1;
        for(int s=0;s<k;s++) wait0[s*w+b]=any[s*w+b]=0;
        for(int pass=0;;pass++) {
            int dirty=0;
            if(pass>w*n)return 2;
            for(int t=0;t<w*n;t++) if(any[t]>=0) {
                int r=t%w-b;
                for(int a=0;a<2;a++) {
                    int z=a?(r>0?r+1:1):(r<0?r-1:-1);
                    if(z>b||z< -b)continue;
                    int s=act(k,b,x,y,t/w,a),u=s*w+b+z,bit=report(k,b,s);
                    if(s<0||s>=n)return 3;
                    if(bit!=2&&bit==x*y)return 4;
                    int value=bit==2?any[t]+1:0;
                    if(value>any[u]) {any[u]=value;dirty++;}
                    if(bit==2&&wait0[t]>=0&&wait0[t]+1>wait0[u]) {
                        wait0[u]=wait0[t]+1;dirty++;
                    }
                }
            }
            if(!dirty)break;
        }
        for(int t=0;t<w*n;t++) if(any[t]>=0) {
            reach++;arcs+=t%w==0||t%w==2*b?1:2;
            if(any[t]+1>gap)gap=any[t]+1;
            if(wait0[t]+1>first)first=wait0[t]+1;
        }
    }
    if(first!=k*(b+1)+b||gap!=first+b+1)return 5;
    out("RUN");field(k);field(b);field(n);field(reach);field(arcs);field(first);field(gap);out("\n");
    return 0;
}

/* U is held. V changes by a controlled permutation in the U-relative frame.
   Check every pair, and count the marginals after every single letter. */
static int pairtest(int k,int b) {
    int n=k+3*b,images[MAXQ],hist[MAXQ],count=0,wrong=0;
    for(int a=0;a<2;a++)for(int val=0;val<2;val++) {
        for(int j=0;j<n;j++)hist[j]=0;
        for(int u=0;u<n;u++) {
            for(int j=0;j<n;j++)images[j]=0;
            for(int v=0;v<n;v++) {
                int s=(v+n-u)%n;
                int t=act(k,b,val,val,s,a);
                int q=(t+u)%n;
                if(++images[q]!=1||(q+n-u)%n!=t)return 6;
                if(s<k){hist[q]++;count++;}
                /* First Y1 under 01 from every extra A must be false. */
                if(a==0&&val==1&&s>=k&&s<k+b&&report(k,b,t)==0)wrong++;
            }
        }
        for(int j=0;j<n;j++)if(hist[j]!=k)return 7;
    }
    if(wrong!=n*b)return 8;
    out("PAIR");field(k);field(b);field(n);field(4*n*n);field(count);field(wrong);out("\n");
    return 0;
}

/* Two leaves with alternating events, root sees end-of-leaf symbols.
   Traverse the full joint return, including the event parity. */
static int tree(void) {
    int cases=0,steps=0,worst=0,gap=0,maxret=0,flashes=0,check=0;
    for(int raw=0;raw<16;raw++)for(int phase=0;phase<4;phase++)
    for(int l=0;l<3;l++)for(int r=0;r<3;r++)for(int m=0;m<27;m++) {
        int a=l,b=r,c=m,t=0,last=0,first=0;
        int correct=(raw&3)==3||(raw>>2)==3;
        do {
            if(t>=2*6*6*54)return 9;
            a=act(3,1,raw&1,(raw>>1)&1,a,(phase^t)&1);
            b=act(3,1,(raw>>2)&1,raw>>3,b,((phase>>1)^t)&1);
            int i=report(3,1,a),j=report(3,1,b);
            if(i!=2)c=act(27,9,i,0,c,1);
            int mid=report(27,9,c);
            if(j!=2)c=act(27,9,0,j,c,0);
            int bit=report(27,9,c);
            if(i!=2&&j!=2&&mid!=2&&bit==2)flashes++;
            t++;
            if(bit!=2) {
                if(bit!=correct)return 10;
                if(!first)first=t;
                if(last&&t-last>gap)gap=t-last;
                last=t;
            }
            check=(131*check+a+6*b+36*c)%65521;
        } while((t&1)||a!=l||b!=r||c!=m);
        if(!first)return 11;
        if(first+t-last>gap)gap=first+t-last;
        if(t>maxret)maxret=t;
        if(first>worst)worst=first;
        cases++;steps+=t;
    }
    out("TREE");field(cases);field(steps);field(worst);field(gap);field(maxret);field(flashes);field(check);out("\n");
    return gap>270||worst>270?12:0;
}
static int run(void) {
    for(int k=1;k<=16;k++)for(int b=1;b<=8;b++) {
        int a=census(k,b);if(a)return a;
        a=pairtest(k,b);if(a)return a;
    }
    return tree();
}
#ifdef HOST
int main(void) {return run();}
#else
void test(void) {int status=run(); if(status){out("FAIL");field(status);out("\n");} syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
