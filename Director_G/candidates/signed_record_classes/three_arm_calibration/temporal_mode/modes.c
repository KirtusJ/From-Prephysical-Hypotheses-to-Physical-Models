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
static void field(int n) {out(" ");number(n);}
typedef struct {signed char amp[4], label[4]; int c[4];} Wave;
static Wave wave[1280];
static int dot(const Wave *a,const Wave *b,int d) {
    int n=0;
    for (int k=0;k<4;k++) {
        int j=(k+d)&3;
        if(a->label[k]==b->label[j]) n+=a->amp[k]*b->amp[j];
    }
    return n;
}
static const int laws[6][4]={{1,1,1,1},{1,0,1,0},{0,1,1,1},{0,1,0,0},{4,1,2,1},{3,1,0,1}};
static int run(void) {
    int size=0,matched=0;
    for (int word=0;word<13*13*13*13;word++){
        Wave a;
        int tmp=word;
        for(int i=0;i<4;i++,tmp/=13) {
            int digit=tmp%13;
            a.label[i]=digit>6;
            a.amp[i]=digit ? ((digit-1)%3+1)*(((digit-1)/3)%2 ? -1:1) : 0;
        }
        if(dot(&a,&a,0)!=12) continue;
        if(size>=1280) return 2;
        for(int i=0;i<4;i++) {
            wave[size].amp[i]=a.amp[i];
            wave[size].label[i]=a.label[i];
            wave[size].c[i]=dot(&a,&a,i);
        }
        size++;
    }
    if(size!=1280) return 3;
    int high[6],ties[6],limit[6],den[6];
    for(int i=0;i<6;i++) {
        const int *w=laws[i];
        int total=w[0]+w[1]+w[2]+w[3],odd=w[0]-w[2],even=w[0]-w[1]+w[2]-w[3];
        limit[i]=6*(3*total+(odd>even?odd:even));
        den[i]=24*total;
        high[i]=-1000;
        ties[i]=0;
    }
    for(int i=0;i<size;i++) for(int j=0;j<size;j++) {
        if(dot(wave+i,wave+j,0)!=-6) continue;
        matched++;
        for(int k=0;k<6;k++) {
            int score=0;
            for(int d=0;d<4;d++) score+=laws[k][d]*(wave[i].c[d]+wave[j].c[d]);
            if(score>limit[k]) return 4;
            if(score==limit[k]) ties[k]++;
            if(score>high[k]) high[k]=score;
        }
    }
    out("TIME");field(size);field(matched);out("\n");
    for(int k=0;k<6;k++) {
        out("LAW");field(k);field(high[k]);field(limit[k]);field(den[k]);field(ties[k]);out("\n");
    }
    return matched!=58368 || ties[0]!=32;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
