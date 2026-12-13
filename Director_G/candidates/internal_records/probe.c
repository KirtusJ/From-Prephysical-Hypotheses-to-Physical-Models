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

static int n,mask,D,x[30],table[2][8192][2];
static int rot(int b,int k){return ((b<<k)|(b>>(n-k)))&mask;}
static int ok(int v){return !(v&rot(v,1));}
static void grow(int a,int b,int q){
    x[0]=a;x[1]=b;
    for(int t=2;t<=D;t++){
        int v=x[t-1],u=rot(v,1),w=rot(v,n-1);
        int f=q==54?(v^(u|w)):(q==90?(u^w):((u^v^w)&~(u&v&w)));
        x[t]=x[t-2]^f;
    }
}
static int code(int a,int i,int w){
    int m=rot(a,(n+w/2-i)%n)&((1<<w)-1),r=0;
    for(int j=0;j<w;j++)r=2*r+((m>>j)&1);
    return m<r?m:r;
}
static int pulse(int t,int i){
    if(!((x[t]>>i)&1))return 0;
    int a=code(x[t-1],i,3),b=code(x[t+1],i,3);
    return a==7&&!b?-1:(b==7&&!a?1:0);
}
static int max2(int a,int b){return a>b?a:b;}
static int sample_group(int q,int mode,int w){
    for(int j=0;j<2;j++)for(int a=0;a<(1<<w);a++){
        table[j][a][0]=0;table[j][a][1]=0;
    }
    int mass=0,hit=0,miss=0,yes=0,no=0,fp=0,fn=0;
    for(int a=0;a<=(mode==4?mask:0);a++)if(ok(a))for(int b=0;b<=mask;b++){
        if(mode!=4&&!ok(b))continue;
        grow(a,b,q);
        if(mode==4&&!ok(x[D]))continue;
        if(mode!=4 && mode && (x[D]||!ok(x[D-1])))continue;
        if(mode==2&&!b)continue;
        int weight=mode==3&&!b?26:1;
        mass+=weight;
        for(int i=0;i<n;i++){
            int m=code(x[3],i,w),v=(b>>i)&1;
            table[0][m][v]+=weight;
            table[1][m][(x[5]>>i)&1]+=weight;
            if(n==13){
                if(pulse(3,i)!=-v)return 1;
                if(w==9){fp+=(m==85 && !v)*weight;fn+=(m!=85 && v)*weight;}
                if(w==3 && mode==1)for(int t=1;t<D;t++){
                    int p=pulse(t,i);
                    if(!p)continue;
                    int right=p==(2*t<D?-1:1);
                    yes+=right;no+=!right;
                    if(t==3||t==D-3){hit+=right;miss+=!right;}
                }
            }
        }
    }
    out("PROBE");field(n);field(q);field(mode);field(w);field(mass);
    for(int j=0;j<2;j++){
        int correct=0,ones=0;
        for(int a=0;a<(1<<w);a++){
            int u=table[j][a][0],v=table[j][a][1];
            correct+=max2(u,v);ones+=v;
        }
        field(correct);field(max2(ones,mass*n-ones));
    }
    field(yes);field(no);field(hit);field(miss);field(fp);field(fn);out("\n");
    return 0;
}
static int run(void){
    n=8;D=9;mask=255;
    for(int q=0;q<3;q++){
        int f=q==0?54:(q==1?22:90);
        if(sample_group(f,0,3)||sample_group(f,1,3)||sample_group(f,4,3))return 1;
    }
    n=13;D=29;mask=8191;
    for(int j=0;j<=3;j++)for(int w=1;w<=13;w+=2)
        if(sample_group(54,j,w))return 2;
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
