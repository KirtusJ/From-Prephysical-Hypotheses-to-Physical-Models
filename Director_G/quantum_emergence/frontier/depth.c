/* Fable's two-label question, native PCP-OS variant.
   All computation is integral. Different coordinates from search.py.
   Harmonic coordinates r_j = f(j,j)-2j, j>0. r_0=0.
   Off-axis values of f(a,b)-a-b equal H_(a-b)(E) r_b for a>=b.
   H_0=H_1=1, H_(k+1)=2H_k-E H_(k-1), E r_j=r_(j+1).
   Each inequality is -H r <= a+b. Objective maximize r_1. */
#include "wide.h"
#define TOP 40
#define DEG (TOP/2)
#define ROWS (DEG*DEG+TOP)
static Int dict[ROWS+1][DEG+1];
static int nonbase[DEG],basic[ROWS],a0[ROWS],b0[ROWS];
static small poly[TOP+1][DEG+1];
static Int den,scale,tmp1,tmp2,tmp3;
static Div divisor;
static char ln[384];
static int pos;

static void emit(const char *s,int n);

static void ch(char c){
    if(pos<380)ln[pos++]=c;
    else halt(26);
}
static void number(int v){
    if(v>=10)number(v/10);
    ch((char)('0'+v%10));
}
/* Integer payload in signed hexadecimal. Indices and depths decimal. */
static void report(int n, char op,int i,int j,const Int *x) {
    pos=0;
    ch('L');ch('P');ch(' ');number(n);ch(' ');ch(op);
    ch(' ');number(i);ch(' ');number(j);ch(' ');
    if(x->sign<0)ch('-');
    if(!x->sign)ch('0');
    int start=0;
    for(int k=x->n-1;k>=0;k--)for(int p=28;p>=0;p-=4){
        limb z=(x->v[k]>>p)&15;
        if(start||z){ch("0123456789abcdef"[z]);start=1;}
    }
    ch('\n');emit(ln,pos);
}
static void basis(void){
    poly[0][0]=poly[1][0]=1;
    for(int i=2;i<=TOP;i++)for(int k=0;k<=DEG;k++)
        poly[i][k]=2*poly[i-1][k]-(k?poly[i-2][k-1]:0);
}
static int setup(int n){
    int d=n/2,r=0;
    for(int level=1;level<=n;level++){
        for(int b=0;b<=level/2;b++){
            int a=level-b;
            a0[r]=a;b0[r]=b;
            for(int j=1;j<=d;j++)
                scalar(&dict[r][j-1],j<b?0:-poly[a-b][j-b]);
            scalar(&dict[r][d],level);
            basic[r]=d+r;
            r++;
        }
    }
    for(int j=0;j<d;j++){nonbase[j]=j;scalar(&dict[r][j],j?0:-1);}
    scalar(&dict[r][d],0);scalar(&den,1);
    return r;
}
static void pivot(int m,int d,int a,int b,int s){
    copy(&scale,&dict[a][b],s);
    if(scale.sign!=1){halt(27);return;}
    prepare(&divisor,&den);
    if(error)return;
    for(int i=0;i<=m;i++){
        if(i==a)continue;
        Int *c=&dict[i][b];
        for(int j=0;j<=d;j++)if(j!=b){
            Int *x=&dict[i][j];
            mul(&tmp1,&scale,x);
            mul(&tmp2,c,&dict[a][j]);
            combine(&tmp3,&tmp1,&tmp2,-s);
            if(error)return;
            exact(x,&tmp3,&divisor);
            if(error)return;
        }
        c->sign*=-s;
    }
    for(int j=0;j<=d;j++)dict[a][j].sign*=s;
    copy(&dict[a][b],&den,s);
    copy(&den,&scale,1);
    int v=nonbase[b];nonbase[b]=basic[a];basic[a]=v;
}
static void solve(int n){
    int d=n/2,m=setup(n),pivots=0;
    for(;;){
        int b=-1;
        for(int j=0;j<d;j++){
            int s=dict[m][j].sign;
            if((s<0 || (s>0 && nonbase[j]<d)) &&
                 (b<0 || nonbase[j]<nonbase[b]))b=j;
        }
        if(b<0)break;
        int s=-dict[m][b].sign;
        int a=-1;
        for(int i=0;i<m;i++)if(basic[i]>=d){
            if(dict[i][d].sign<0){halt(28);return;}
            if(dict[i][b].sign!=s)continue;
            if(a<0){a=i;continue;}
            mul(&tmp1,&dict[i][d],&dict[a][b]);
            mul(&tmp2,&dict[a][d],&dict[i][b]);
            int cmp=cmpabs(&tmp1,&tmp2);
            if(cmp<0 || (!cmp && basic[i]<basic[a]))a=i;
        }
        if(error)return;
        if(a<0 || ++pivots>10000){halt(29);return;}
        pivot(m,d,a,b,s);
        if(error)return;
    }
    report(n,'D',pivots,d,&den);
    report(n,'O',0,0,&dict[m][d]);
    for(int i=0;i<m;i++){
        if(basic[i]<d)report(n,'X',basic[i]+1,0,&dict[i][d]);
        else if(dict[i][d].sign<0)halt(30);
    }
    for(int j=0;j<d;j++){
        int k=nonbase[j]-d;
        if(k<0){if(dict[m][j].sign)halt(31);}
        else if(dict[m][j].sign<0)halt(32);
        else if(dict[m][j].sign>0)report(n,'Y',a0[k],b0[k],&dict[m][j]);
    }
}
static int run(void){
    basis();
    for(int n=2;n<=TOP&&!error;n++)solve(n);
    pos=0;
    const char *s="LP fail ";
    while(*s)ch(*s++);
    number(error);ch('\n');emit(ln,pos);
    return error;
}
