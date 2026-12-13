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

static int seen[1152],pulse[288],ready[288];
static int verify(int d,int table,int rival,int dir,int *worst,int *armed){
    int n=36<<d,all=0,quiet=0,total=0;
    for(int i=0;i<n;i++)seen[i]=0;
    for(int i=0;i<n;i++){
        if(seen[i] || (i/9)%4)continue;
        int x=i,size=0,hits=0,zeros=0;
        do{
            if(x<0 || x>=n || seen[x]++)return 1;
            int launch=(x/9)%4==0,p=0,u=x%3;
            x=tick(x,d,table,rival,dir,&p);
            if(launch){
                pulse[size]=p;ready[size]=u==0;hits+=p;zeros+=u==0;size++;
            }else if(p)return 2;
        }while(x!=i);
        all+=size;total+=hits;
        if(!hits)quiet+=size;
        if(!rival && hits && zeros)return 3;
        if(rival && !hits)return 4;
        if(hits){
            int wait=0;
            for(int j=2*size-1;j>=0;j--){
                wait=pulse[j%size]?1:wait+1;
                if(j<size && wait>*worst)*worst=wait;
                if(j<size && ready[j] && wait>*armed)*armed=wait;
            }
        }
    }
    for(int i=0;i<n;i++)if(!seen[i])return 5;
    if(all!=n/4 || total!=(2<<d) || quiet!=(rival?0:6<<d))return 6;
    return 0;
}
static int run(void){
    for(int d=3;d<=5;d++)for(int dir=1;dir<=2;dir++){
        int n=1<<d,h=n/2,total=0,worst=0,armed=0,off=0,fail=0;
        for(int table=0;table<(1<<h);table++){
            int x=0,len=0;
            do{x=2*(x%h)+((x/h)^((table>>(x%h))&1));len++;}while(x);
            if(len!=n)continue;
            total++;
            int u=verify(d,table,0,dir,&off,&fail);if(u)return 10+u;
            int v=verify(d,table,1,dir,&worst,&armed);if(v)return 20+v;
        }
        if(fail || worst>3*n+3)return 30;
        out("ALARM");field(d);field(dir);field(total);field(total*9*n);
        field(total*6*n);field(armed);field(worst);field(off);out("\n");
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
