/* Direct Schrodinger replay, independent of the host operator pullback.
   All shifts are integers. Each pulse contributes a factor 1/2. */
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
    out("Q4 ");out(name);out(" ");out(s+i);out("\n");
}



typedef long long L;
typedef struct {int a,b;} G;
typedef struct {int v[8];G amp[9],dual[9];int h;} Word;
typedef struct {int d,k,in; L a,b;} Bin;
enum { N=560, M=4096 };
static Word paths[N];
static Bin table[M];
static int bad,n,nw,state,skipped,noise,om[8][8];
static G add(G x,G y){G a={x.a+y.a,x.b+y.b};return a;}
static G mul(G x,G y){G a={x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a};return a;}
static G times(int r,G x){G a={r*x.a,r*x.b};return a;}
static G bar(G x){x.b=-x.b;return x;}
static L mag(L x){return x<0 ? -x : x;}

/* The state has skew blocks -J,K. In the channel, the sender
   commutes with itself, but cross terms with the receiver survive. */
static void link(int i,int j){om[i][j]=1;om[j][i]=-1;}
static void setup(void){
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)om[i][j]=0;
    link(n-4,n-3);link(n-2,n-1);
    if(state){link(0,3);link(1,2);}
    else {link(0,n-1);link(1,n-3);}
}
static void make_word(const int *v,const G *x,const G *y){
    if(nw==N){bad++;return;}
    Word *z=&paths[nw++];
    z->h=0;
    for(int i=0;i<n;i++){
        z->v[i]=v[i];
        for(int j=i+1;j<n;j++)z->h+=om[i][j]*v[i]*v[j];
    }
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        z->amp[i*3+j]=mul(x[i],y[j]);
        z->dual[i*3+j]=times(0,z->amp[i*3+j]);
    }
    /* Twice the product-state witness. Paired entries link
       single excitations, or the ground to a double excitation. */
    static const int m[2][2]={{-1,-1},{-1,1}},l[2][2]={{1,-1},{-1,-1}};
    G *a=z->amp,*b=z->dual;
    for(int i=1;i<3;i++){b[i]=times(2,a[i]);b[3*i]=times(2,a[3*i]);}
    for(int i=1;i<3;i++)for(int j=1;j<3;j++){
        int s=m[i-1][j-1],u=l[i-1][j-1];
        b[3*i]=add(b[3*i],times(s,a[j]));
        b[j]=add(b[j],times(s,a[3*i]));
        b[0]=add(b[0],times(u,a[3*i+j]));
        b[3*i+j]=times(u,a[0]);
    }
}
/* Free propagation is absorbed into the displacement definitions.
   Project the local ket, retaining each nonzero history separately. */
static void walk(int i,int *v,const G *x,const G *y){
    if(i==n){make_word(v,x,y);return;}
    static const int e[8]={1,2,2,1,1,1,2,2};
    static const G phase[8]={{-1,0},{0,-1},{1,0},{0,-1},{1,0},{0,1},{1,0},{0,1}};
    int left=i<n-4,slot=i+8-n;
    const G *src=left?x:y;
    int idx=(!state && left)?i+1:e[slot];
    G f=phase[(!state && left)?0:slot];
    for(int s=-1;s<=1;s++){
        G a[3],zero={0,0};
        if(s){
            a[0]=add(src[0],times(s,mul(bar(f),src[idx])));
            a[idx]=times(s,mul(f,a[0]));
            a[3-idx]=zero;
        }else{
            a[0]=zero;a[idx]=zero;a[3-idx]=times(2,src[3-idx]);
        }
        if(!a[0].a && !a[0].b && !a[1].a && !a[1].b && !a[2].a && !a[2].b)continue;
        v[i]=i==skipped?0:(!state && left)?2*s:s;
        walk(i+1,v,left?a:x,left?y:a);
    }
}
static void collect(const Word *ket,const Word *bra){
    G w={0,0};
    for(int i=0;i<9;i++)w=add(w,mul(bar(bra->amp[i]),ket->dual[i]));
    if(!w.a && !w.b)return;
    int d[8],k=ket->h-bra->h,D=0;
    for(int i=0;i<n;i++){
        d[i]=ket->v[i]-bra->v[i];
        for(int j=0;j<n;j++)k+=bra->v[i]*om[i][j]*ket->v[j];
    }
    if(state){
        for(int i=0;i<4;i++){
            int a=d[i],b=d[4+i];
            D+=40*(a*a+b*b)-46*a*b;
        }
    }else{
        int a=d[0]-d[2],b=d[1]+d[4];
        D=20*(a*a+b*b+d[3]*d[3]+d[5]*d[5]);
        for(int i=2;i<6;i++)D+=noise*d[i]*d[i];
    }
    if(D<0){bad++;return;}
    unsigned u=((unsigned)D*211u+4357u*(unsigned)k)%M;
    for(int j=0;j<M;j++,u=(u+1)%M){
        Bin *b=&table[u];
        if(!b->in){b->in=1;b->d=D;b->k=k;b->a=0;b->b=0;}
        if(b->d==D && b->k==k){b->a+=w.a;b->b+=w.b;return;}
    }
    bad++;
}

/* Lossless serial words. Four fields, 2/1/3/3 base-64 digits,
   most significant digit first. Offsets 0,32,131072,131072. */
static int pos;
static char line[64];
static void put(unsigned x,int m){
    static const char digits[]="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_";
    if(m>1)put(x>>6,m-1);
    line[pos++]=digits[x&63];
}
static void flush(void){
    if(!pos)return;
    line[pos]=0;out("Q4 bins ");out(line);out("\n");pos=0;
}
static void sample(void){
    const L scale=1000000000000LL;
    int count=0,den=2<<(2*n);
    L total=0,mass=0,a0=0,b0=0;
    for(int i=0;i<M;i++){
        Bin z=table[i];
        if(!z.in || (!z.a && !z.b))continue;
        count++; mass+=mag(z.a)+mag(z.b);
        if(mass>3000000 || mass>24*den || mag(z.a)>=131072 || mag(z.b)>=131072 ||
           mag(z.k)>31 || z.d+40*mag(z.k)>2500){bad++;return;}
        put(z.d,2);put(32+z.k,1);put(131072+z.a,3);put(131072+z.b,3);
        if(pos==63)flush();
        a0+=z.a;b0+=z.b;
        L p=scale,q=0;
        /* Degree 32 at (-D+40ik)/1000, integer truncation toward 0. */
        for(int j=32;j>0;j--){
            L r=scale+(-z.d*p-40*z.k*q)/(1000*j);
            q=(-z.d*q+40*z.k*p)/(1000*j);p=r;
            if(mag(p)>2*scale || mag(q)>2*scale){bad++;return;}
        }
        total+=z.a*p-z.b*q;
    }
    flush();
    L t=total/(1000LL*den);
    if(a0 || b0 || mag(t)>1000000000 || !count)bad++;
    field("terms",count);
    field("mass",(unsigned)mass);
    field("shifted",(unsigned)(1000000000+t));
    if(state ? (skipped<0 ? t>=-31700000 : t<=0) :
               (noise==30 ? t>=-43200000 : t<=0))bad++;
}
static int experiment(void){
    static const G vac[3]={{1,0},{0,0},{0,0}};
    int v[8];
    for(int s=0;s<11;s++){
        state=s>1;n=state?8:6;nw=0;skipped=state?s-3:-1;noise=s==0?30:40;
        setup();
        for(int i=0;i<M;i++)table[i].in=0;
        walk(0,v,vac,vac);
        field("case",s);field("paths",nw);
        if(nw!=(state?560:120))bad++;
        for(int i=0;i<nw;i++)for(int j=0;j<nw;j++)collect(&paths[i],&paths[j]);
        sample();
    }
    field("fail",bad);
    return bad!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
