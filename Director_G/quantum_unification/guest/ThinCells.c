/* Finite adversarial checks of the clipped cell lift and active-set
   correction. 64-bit integer arithmetic. Use --target x86_64 ELF.
   A point is (1,z) at real mesh step 1/1024. Index the half-grid
   by 6 ternary digits. Endpoints use digits 0,2 and midpoints use 1. */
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
    out("Q2 ");out(name);out(" ");out(s+i);out("\n");
}

typedef long long I;
enum { S=1024, N=729, V=64 };
typedef struct {int x[6], re, im; } point;
typedef struct {int z[6];int a[8];} setup;
static const setup table[]={
    {{0,0,0,0,0,0},{1,0,0,0,0,0,0,0}},
    {{0,0,0,0,0,0},{0,0,1,0,-1,0,1,-1}},
    {{4,0,0,0,0,0},{0,0,1,0,0,0,0,0}},
    {{8,4,0,0,0,0},{0,0,1,0,0,0,0,0}},
    {{9,3,0,0,0,0},{0,0,1,0,0,0,0,0}},
    {{-5,7,-4,5,6,9},{0,0,1,1,1,0,0,-1}},
    {{-6,4,3,-7,9,0},{0,0,0,-1,1,0,1,1}},
    {{-2,-7,7,4,-1,-3},{0,0,-1,1,0,-1,0,1}}
};
static point nodes[N];
static unsigned failures;
static unsigned char w[N][V];
static int old[V];
static I gap[V][V],half[N][V];
static I dot(const point *a,const point *b){
    I z=4*S*S;
    for(int j=0;j<6;j++)z+=a->x[j]*b->x[j];
    return z;
}
static I E(const point *a,const point *b){
    return (I)a->re*b->re+(I)a->im*b->im;
}
static I positive(I v){return v>0?v:0;}
static void cell(int c){
    const setup *e=&table[c];
    int tr=0,olds=0;
    for(int j=0;j<8;j++)tr+=e->a[j]*e->a[j];
    for(int i=0;i<N;i++){
        int t=i,d[6],interior=0;
        point *v=nodes+i;
        for(int j=0;j<6;j++){
            d[j]=t%3; t/=3;v->x[j]=2*e->z[j]+d[j];
            if(d[j]==1)interior++;
        }
        if(interior==0)old[olds++]=i;
        v->re=2*S*e->a[0];v->im=2*S*e->a[1];
        for(int j=0;j<6;j+=2){
            v->re+=v->x[j]*e->a[j+2]+v->x[j+1]*e->a[j+3];
            v->im+=v->x[j+1]*e->a[j+2]-v->x[j]*e->a[j+3];
        }
        int sum=0;
        for(int a=0;a<V;a++){
            int prob=1;
            for(int j=0;j<6;j++)
                if(d[j]!=1)prob*=(((a>>j)&1)*2==d[j])?2:0;
            w[i][a]=(unsigned char)prob;sum+=prob;
        }
        if(sum!=64)failures++;
    }
    if(olds!=64){failures++;return;}
    unsigned neg=0;
    for(int i=0;i<V;i++)for(int j=0;j<V;j++){
        const point *a=nodes+old[i],*b=nodes+old[j];
        I g=dot(a,b),r=E(a,b);
        if(g<=0)failures++;
        if(r<0)neg++;
        gap[i][j]=positive(96*tr*g-(I)S*S*r);
    }
    /* Pull back the deficit (b-r)_+, first along one corner, then
       along the other. All vectors in the calculation use scale 2S. */
    for(int i=0;i<N;i++)for(int j=0;j<V;j++){
        I h=0;
        for(int a=0;a<V;a++)h+=w[i][a]*gap[a][j];
        half[i][j]=h;
    }
    unsigned count=0,zero=0,mid=0,full=0;
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){
        point *a=nodes+i,*b=nodes+j;
        int good=1;
        for(int k=0;k<6;k++){
            int t=a->x[k]-b->x[k];
            if(t*t>1){good=0;break;}
        }
        if(!good)continue;
        count++;
        I g=dot(a,b),r=E(a,b),parent=0;
        for(int k=0;k<V;k++)parent+=half[i][k]*w[j][k];
        I cap=4096LL*72*tr*g;
        I value=cap+4096LL*positive(24*tr*g-(I)S*S*r)-parent;
        if(value<0||value>cap)failures++;
        if(value==0)zero++;
        else if(value==cap)full++;
        else mid++;
    }
    if(count!=117649||count!=zero+mid+full)failures++;
    field("cell",c);field("negative",neg);field("zero",zero);
    field("partial",mid);field("constant",full);
}
static int powi(int a,int b){
    int r=1;
    for(int j=0;j<b;j++)r*=a;
    return r;
}
static void hashes(void){
    unsigned cases=0,pairs=0,bad=0;
    for(int n=1;n<=3;n++){
        int nh=powi(n,4);
        for(int set=0;set<16;set++)for(int i=0;i<4;i++){
            int k=0;
            for(int j=0;j<4;j++)k+=(set>>j)&1;
            int ok=0,total=0;
            for(int mask=0;mask<16;mask++)if(mask&(1<<i)){
                for(int h=0;h<nh;h++){
                    int u=h,b[4];
                    for(int j=0;j<4;j++){b[j]=u%n;u/=n;}
                    int hit=0;
                    for(int j=0;j<4;j++)if((mask&set&(1<<j))&&b[i]==b[j])hit=1;
                    total++;ok+=1-hit;
                }
            }
            if(set&(1<<i)){if(ok!=0)failures++;}
            else{
                if(ok*powi(2*n,k)!=total*powi(2*n-1,k))failures++;
                if(2*ok<total){bad++;if(k<=n)failures++;}
            }
            pairs+=total;cases++;
        }
    }
    field("events",cases);field("assignments",pairs);field("badbudget",bad);
}
static int experiment(void){
    for(unsigned c=0;c<sizeof(table)/sizeof(table[0]);c++)cell((int)c);
    hashes();field("fail",failures);return failures!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
