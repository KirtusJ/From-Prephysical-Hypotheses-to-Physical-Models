/* A collective spin channel and two lattice counts.
   The largest channel normalization is 16^15 = 2^60. */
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


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("Q15D");out(line);used=0;
}


static int bad;

/* Start with j ones. Each sign uses a fresh uniform digit in base 16.
   Each sign flips for exactly a of the sixteen digit values. */
static void flip(int n,int j,int a) {
    I v[16],total=0;
    for(int i=0;i<=n;++i) v[i]=!i;
    I den=1;
    for(int i=0;i<n;++i) {
        int b=i<j ? 16-a:a;
        v[i+1]=v[i]*b;
        for(int k=i;k>0;--k)
            v[k]=v[k]*(16-b)+v[k-1]*b;
        v[0]*=(16-b);
        den*=16;
    }
    for(int i=0;i<=n;++i) total+=v[i];
    if(total!=den || v[j]<0 || v[j]>den) bad=1;
    put(1);put(n);put(j);put(a);put(v[j]);put(den);flush();
}

/* Integer points up to a common radius by positive quadrant reflection.
   Fixed axes receive multiplicity one. The last coordinate is not reflected. */
static void count(int r) {
    I z=0,pos=0;
    for(int x=0;x<=r;++x)
    for(int y=0;y*y<=r*r-x*x;++y)
    for(int t=0;t*t<=r*r-x*x-y*y;++t) {
        int k=0,d=r*r-x*x-y*y-t*t;
        while((k+1)*(k+1)<=d) ++k;
        int weight=(x?2:1)*(y?2:1)*(t?2:1);
        z+=weight;pos+=weight*k;
    }
    put(2);put(r);put(z);put(pos);put(z+pos);put(z+2*pos);flush();
}

static int experiment(void) {
    for(int n=1;n<=15;++n)for(int a=0;a<=8;++a) {
        if(a==5 || a==7) continue;
        for(int j=0;j<=n;++j) flip(n,j,a);
    }
    for(int r=1;r<=24;++r) count(r);
    count(32);count(48);count(64);
    if(bad){out("Q15D fail 1\n");return 1;}
    out("Q15D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
