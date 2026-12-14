/* Projective tests on three labels. Compute full signed-support maxima
   in both response laws for the detector family of the pulse problem.
   Frequencies are integers in units 1/(2 N) at norm N. */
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
static void field(const char *name,unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]=(char)('0'+n%10); n/=10; } while(n);
    out("Q1 ");out(name);out(" ");out(s+i);out("\n");
}
static int v[28][4],tot,failures,rows,z[6],hs[28];
static int hi[2][28];
static int sq(int x){return x*x;}
static int alt(int m,int n) {
    if(m<0||m>n){failures++;return 0;}
    if(!m||m==n)return m;
    int p=n;
    while((m&1)==0){m/=2;p/=2;}
    int a=0;
    for(int j=1;j<p;j*=2)a=j-a;
    return (n/p)*a;
}
static void record(int n) {
    rows++;
    int x=z[0],y=z[1],a=z[2],b=z[3];
    int k[8]={sq(x+a)+sq(y+b),sq(x-a)+sq(y-b),sq(x+b)+sq(y-a),sq(x-b)+sq(y+a),
              2*(sq(x)+sq(y)),2*(sq(z[4])+sq(z[5])),2*(sq(a)+sq(b)),2*(sq(z[4])+sq(z[5]))};
    if(k[0]+k[1]+k[5]!=2*n||k[2]+k[3]+k[5]!=2*n||k[4]+k[5]+k[6]!=2*n)failures++;
    for(int d=0;d<2;d++) {
        if(d)for(int i=0;i<8;i++)k[i]=alt(k[i],2*n);
        if(k[0]+k[1]+k[5]!=2*n||k[2]+k[3]+k[5]!=2*n||k[4]+k[5]+k[6]!=2*n)failures++;
        for(int i=0;i<tot;i++) {
            int s=0;
            for(int j=0;j<4;j++)s+=2*v[i][j]*(k[2*j]-k[2*j+1]);
            if(s<0)s=-s;
            if(s>hi[d][i])hi[d][i]=s;
        }
    }
}
static void visit(int j,int n,int m) {
    if(j==6){if(m==0)record(n);return;}
    for(int t=-8;t<=8;t++)if(sq(t)<=m) {
        z[j]=t;visit(j+1,n,m-sq(t));
    }
}
static int experiment(void){
    for(int m=1;m<81;m++) {
        int x=m,c[4],s=0,f=0;
        for(int j=0;j<4;j++){
            c[j]=x%3==2?-1:x%3;x/=3;
            if(c[j]){s++;if(!f)f=c[j];}
        }
        if(f==1&&(s==2||s==3)){
            if(tot>=28){failures++;break;}
            for(int j=0;j<4;j++)v[tot][j]=c[j];
            hs[tot++]=s;
        }
    }
    if(tot!=28)failures++;
    for(int h=0;h<=6;h++){
        rows=0;
        for(int d=0;d<2;d++)for(int j=0;j<tot;j++)hi[d][j]=0;
        visit(0,1<<h,1<<h);
        field("level",h);field("vectors",rows);
        for(int d=0;d<2;d++) {
            int a=0,b=0;
            for(int j=0;j<tot;j++)if(hs[j]==2)a+=hi[d][j];else b+=hi[d][j];
            field(d?"alt_pair":"wave_pair",a);
            field(d?"alt_triple":"wave_triple",b);
            if(d&&6*a+b>256*(2<<h))failures++;
        }
    }
    field("fail",failures);
    return failures!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
