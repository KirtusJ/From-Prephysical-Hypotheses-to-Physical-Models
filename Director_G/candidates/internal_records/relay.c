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

/* Four stations per lap. Position zero is sampled before both contacts.
   At zero u and wheel r are updated with the same incoming r. */
static int tick(int i,int d,int table,int rival,int dir,int *outPulse){
    int u=i%3,x=i/3,r=x%3,v=(x/3)%4,w=x/12,h=1<<(d-1);
    *outPulse=0;
    if(v==0){
        int j=(dir*r)%3;
        *outPulse=(j==1 && u==2)||(j==2 && u==1);
        if(j==1 && u)u=3-u;
        else if(j==2)u=(u+1)%3;
        r=(r+w%2)%3;
        if(rival)w^=((w/h)^(w%2))*(h+1);
        w=2*(w%h)+((w/h)^((table>>(w%h))&1));
        if(rival)w^=((w/h)^(w%2))*(h+1);
    }
    if(v==2)r=(4+r-((w>>1)&1))%3;
    return 3*(3*(4*w+(v+1)%4)+r)+u;
}


typedef struct {int p,q,s,t,num,nonuni;} Stats;
static int visited[1152],pulse[288];
static int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
static int size[4]={3,5,11,67};
static Stats sample[4];

static int trial(int n,int hits,int bound,int k){
    int R=size[k],g=gcd(hits,R),len=n*(R/g);
    Stats *s=sample+k;
    for(int initial=0;initial<g;initial++){
        int c=initial,rotor=0,light=0;
        for(int a=0;a<R/g;a++)for(int j=0;j<n;j++){
            if(pulse[j] && ++c==R)c=0;
            if(c){light++;if(++rotor==3)rotor=0;}
        }
        if(c!=initial || rotor!=light%3)return 1;
        if(light*(R-1+bound)<(R-1)*len)return 2;
        int non=light*R!=(R-1)*len;
        if(g==1 && non)return 3;
        if(!s->q || light*s->q<len*s->p){s->p=light;s->q=len;}
        if(!s->t || light*s->t>len*s->s){s->s=light;s->t=len;}
        s->num++;s->nonuni+=non;
    }
    return 0;
}
static int sweep(int d,int table,int dir){
    int N=36<<d;
    for(int j=0;j<N;j++)visited[j]=0;
    for(int start=0;start<N;start++){
        if(visited[start] || (start/9)%4)continue;
        int x=start,n=0,hits=0;
        do{
            if(x<0 || x>=N || visited[x]++)return 4;
            int gate=(x/9)%4==0,p=0;
            x=tick(x,d,table,1,dir,&p);
            if(gate){pulse[n++]=p;hits+=p;}
        }while(x!=start);
        if(!hits || hits>(2<<d))return 5;
        for(int k=0;k<4;k++){
            int err=trial(n,hits,(3<<d)+3,k);if(err)return err;
        }
    }
    for(int i=0;i<N;i++)if(!visited[i])return 6;
    return 0;
}
static void ratio(int a,int b){int g=gcd(a,b);field(a/g);field(b/g);}
static int run(void){
    for(int d=3;d<=5;d++)for(int dir=1;dir<=2;dir++){
        int n=1<<d,h=n/2;
        for(int i=0;i<4;i++)sample[i]=(Stats){0,0,0,0,0,0};
        for(int t=0;t<(1<<h);t++){
            int x=0,len=0;
            do{x=2*(x%h)+((x/h)^((t>>(x%h))&1));len++;}while(x);
            if(len!=n)continue;
            int r=sweep(d,t,dir);if(r)return r;
        }
        for(int k=0;k<4;k++){
            Stats s=sample[k];
            out("RELAY");field(d);field(dir);field(size[k]);field(s.num);field(s.nonuni);
            ratio(s.p,s.q);ratio(s.s,s.t);out("\n");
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
