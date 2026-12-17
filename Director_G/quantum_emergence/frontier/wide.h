/* Exact integers for the finite two-label bound. All operations report
   overflow or a non-exact division, with no silent truncation allowed.
   Magnitudes are written little-endian in base 2^32. */
typedef unsigned int limb;
typedef unsigned long long wide;
typedef signed long long small;
_Static_assert(sizeof(limb)==4 && sizeof(wide)==8,"limb size");
#define SINGLE 16
#define CAP (2*SINGLE+1)

typedef struct { int sign, n; limb v[CAP]; } Int;
static int error;
static void halt(int code){ if(!error)error=code; }
static void norm(Int *a) {
    while(a->n && a->v[a->n-1]==0) a->n--;
    if(!a->n)a->sign=0;
}
static void scalar(Int *a,small x) {
    wide z=x<0?(wide)0-(wide)x:(wide)x;
    a->sign=(x>0)-(x<0);
    a->v[0]=(limb)z;
    a->v[1]=(limb)(z>>32);
    a->n=a->v[1]?2:!!z;
}
static void copy(Int *a,const Int *b,int s) {
    a->sign=b->sign*s; a->n=b->n;
    for(int i=0;i<b->n;i++)a->v[i]=b->v[i];
}
static int cmpabs(const Int *a,const Int *b) {
    if(a->n!=b->n)return a->n>b->n?1:-1;
    for(int i=a->n-1;i>=0;i--)
        if(a->v[i]!=b->v[i])return a->v[i]>b->v[i]?1:-1;
    return 0;
}
/* Separate input and output buffers. */
static void mul(Int *z,const Int *a,const Int *b) {
    if(!a->n||!b->n){scalar(z,0);return;}
    if(a->n+b->n>CAP){halt(11);scalar(z,0);return;}
    z->n=a->n+b->n; z->sign=a->sign*b->sign;
    for(int i=0;i<z->n;i++)z->v[i]=0;
    for(int i=0;i<a->n;i++) {
        wide c=0;
        for(int j=0;j<b->n;j++) {
            wide h=(wide)a->v[i]*b->v[j]+z->v[i+j]+c;
            z->v[i+j]=(limb)h;
            c=h>>32;
        }
        z->v[i+b->n]=(limb)c;
    }
    norm(z);
}
/* z = a + sign*b. */
static void combine(Int *z,const Int *a,const Int *b,int sign) {
    if(!b->n){copy(z,a,1);return;}
    if(!a->n){copy(z,b,sign);return;}
    int s=a->sign,t=sign*b->sign;
    if(cmpabs(a,b)<0) {const Int *p=a;a=b;b=p; int h=s;s=t;t=h;}
    z->n=a->n; z->sign=s;
    wide c=0;
    for(int i=0;i<a->n;i++) {
        wide x=a->v[i],y=i<b->n?b->v[i]:0;
        wide w=(s==t)? x+y+c:x-y-c;
        z->v[i]=(limb)w;
        c=(s==t)?w>>32:w>>63;
    }
    if(s==t && c) {
        if(z->n==CAP){halt(12);return;}
        z->v[z->n++]=(limb)c;
    } else if(c)halt(13);
    norm(z);
}

typedef struct { Int odd; int skip,shift; limb inv; } Div;
static void shr(Int *x,int skip,int shift) {
    if(!x->n)return;
    if(skip>=x->n){halt(14);return;}
    for(int i=0;i<skip;i++)if(x->v[i])halt(15);
    if(shift && (x->v[skip]&(((limb)1<<shift)-1)))halt(16);
    for(int i=skip;i<x->n;i++){
        limb u=x->v[i]>>shift;
        if(shift && i+1<x->n)u|=x->v[i+1]<<(32-shift);
        x->v[i-skip]=u;
    }
    x->n-=skip;norm(x);
}
static void prepare(Div *d,const Int *b){
    if(b->sign!=1){halt(17);return;}
    d->skip=0;d->shift=0;
    while(d->skip<b->n && !b->v[d->skip])++d->skip;
    if(d->skip==b->n){halt(18);return;}
    for(limb x=b->v[d->skip];!(x&1);x>>=1)d->shift++;
    copy(&d->odd,b,1);
    shr(&d->odd,d->skip,d->shift);
    /* Ordinary exact division. For an odd low limb, successive
       quotient limbs are uniquely determined by the remainder. */
    limb u=d->odd.v[0],v=1;
    for(int i=0;i<5;i++)v*=2-u*v;
    d->inv=v;
    if(u*v!=1)halt(19);
}
static void exact(Int *q,Int *a,const Div *d){
    const Int *b=&d->odd;
    if(!a->n){scalar(q,0);return;}
    shr(a,d->skip,d->shift);
    if(error){scalar(q,0);return;}
    if(b->n==1 && b->v[0]==1){
        if(a->n>SINGLE)halt(20);
        copy(q,a,1);return;
    }
    if(a->n<b->n){halt(21);return;}
    int len=a->n-b->n+1;
    if(len>SINGLE+1){halt(22);return;}
    q->sign=a->sign;q->n=len;
    for(int i=0;i<len;i++) {
        limb v=a->v[i]*d->inv;
        q->v[i]=v;
        if(!v)continue;
        wide carry=0;
        for(int j=0;j<b->n;j++){
            wide m=(wide)v*b->v[j]+carry;
            limb low=(limb)m,old=a->v[i+j];
            a->v[i+j]=old-low;
            carry=(m>>32)+(old<low);
        }
        for(int j=i+b->n;carry && j<a->n;j++){
            wide m=(wide)a->v[j]-carry;
            a->v[j]=(limb)m;carry=m>>63;
        }
        if(carry){halt(23);return;}
    }
    for(int i=0;i<a->n;i++)if(a->v[i]){halt(24);return;}
    norm(q);if(q->n>SINGLE)halt(25);
}
