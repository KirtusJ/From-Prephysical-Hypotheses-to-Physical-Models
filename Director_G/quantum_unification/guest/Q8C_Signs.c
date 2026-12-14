/* Q8.C. Each new layer has three clusters of 32 equal mass patches.
   Only their signs vary. Verify a nonlinear reading and a missing cluster.
   Units D = 2^17, readings use Q = 64 D^2. The largest intermediate in
   a valid step is below 2^51. Rounding ties go away from zero. */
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
    out("Q8C ");out(key);out(" ");out(buf+n);out("\n");
}


typedef long long I;
#define D (1LL<<17)
#define Q (64LL*D*D)
#define MOD 1000000007ULL
static I mag(I a){return a>=0?a:-a;}
static I choose(I a,I b){
    I k=(mag(a)+b/2)/b;
    if(k>16){fail++;return 0;}
    return a>=0?k:-k;
}
static I larger(I a,I b){return a>b?a:b;}
static int experiment(void){
    U audit=0, count=0, stages=0, lost=0, ties=0;
    for(I h=0;h<=8;h++){
        I worst=0,end=0;
        for(I x=-8;x<=8;x++)for(I y=-8;y<=8;y++){
            I u=0,v=0,w=0;
            I rx=x*(Q/16),ry=y*(Q/16);
            count++;
            if(h==8 && y<0)lost++;
            for(int j=0;j<14;j++){
                I scale=Q>>j;
                if(larger(mag(rx),mag(ry))>scale/2){fail++;return 1;}
                I nums[]={8*rx-h*ry,(8+h)*ry,h*ry}, k[3];
                for(int a=0;a<3;a++){
                    I b=16*nums[a],d=8*scale;
                    ties+=(mag(b)%d==d/2);
                    k[a]=choose(b,d);
                    audit=(audit*37+(U)(k[a]+16))%MOD;
                }
                I stride=D>>(j+4);
                u+=k[0]*stride;v+=k[1]*stride;w+=k[2]*stride;
                rx=x*(Q/16)-64*D*(u+w)-v*w;
                ry=y*(Q/16)-8*D*((8-h)*v+h*w)-(u*u-w*w);
                I e=larger(mag(rx),mag(ry));
                if(e>scale/4){fail++;return 1;}
                worst=larger(worst,e*(1LL<<(j+1)));
                if(j==13)end=larger(end,e);
                stages++;
            }
        }
        value("setting",h);value("worst",worst);value("end",end);
    }
    value("cases",count);value("stages",stages);
    value("round_ties",ties);value("plus_counts",audit);
    value("negative_lost",lost);
    value("fail",fail);
    return fail!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
