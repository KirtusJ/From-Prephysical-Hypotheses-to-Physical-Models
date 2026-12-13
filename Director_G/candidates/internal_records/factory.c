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

/* Exact block majority from every possible initial phase and tally state.
   Marginalize unused suffixes of each triple. Holds at most 128^7 paths. */
typedef long long ll;
static ll poly[21],next[21];
static void wide(ll a){
    char buf[24];int n=23;buf[n]=0;
    do{buf[--n]=(char)('0'+a%10);a/=10;}while(a);
    out(" ");out(buf+n);
}
static int ones(int x){
    int c=0;while(x){c+=x&1;x>>=1;}return c;
}
static int run(void){
    for(int a=0;a<=8;a++){
        int w[4]={a,8-a,16+a,56-a};
        int z=0,s=0,p=0;
        for(int word=0;word<8;word++){
            int mass=w[ones(word)];
            z+=mass;if(word&1)s+=mass;if((word&3)==3)p+=mass;
        }
        if(z!=128 || s!=96 || p!=72)return 1;
        for(int L=1;L<=19;L+=2)for(int phase=0;phase<3;phase++)
            for(int tally=0;tally<=phase;tally++){
                int r=phase,k=tally,done=0;
                for(int i=0;i<=L;i++)poly[i]=!i;
                ll den=1;
                while(done<L){
                    int slots=3-r,used=slots<L-done?slots:L-done;
                    int n=0,part[4]={0,0,0,0};
                    for(int suffix=0;suffix<(1<<slots);suffix++){
                        int mass=w[k+ones(suffix)];
                        n+=mass;
                        part[ones(suffix% (1<<used))]+=mass;
                    }
                    if(n<=0)return 2;
                    den*=n;
                    for(int i=0;i<=L;i++)next[i]=0;
                    for(int i=0;i<=done;i++)for(int j=0;j<=used;j++)
                        next[i+j]+=poly[i]*part[j];
                    for(int i=0;i<=L;i++)poly[i]=next[i];
                    done+=used;r=0;k=0;
                }
                ll err=0,total=0;
                for(int i=0;i<=L;i++){total+=poly[i];if(2*i<L)err+=poly[i];}
                if(total!=den)return 3;
                out("FACTORY");field(a);field(L);field(phase);field(tally);
                wide(err);wide(den);field(4*err<=den);out("\n");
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
