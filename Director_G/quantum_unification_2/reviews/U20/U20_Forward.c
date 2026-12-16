/* Director Codex / Vertex. U20. Standalone ordered orbit contractions.
 * Field 1009. The first six entries of A supplied as residues of the rational
 * Kuranishi solution. Construct p independently by Cramer's rule.
 */
static int errors;

static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,long n) {
    while (n>0) {
        long k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++errors; return; }
        s+=k; n-=k;
    }
}
static char row[220];
static int pos;
static void field(int v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }


static int mod(long a) { int b=(int)(a%1009); return b<0?b+1009:b; }
static int inv(int a) {
    int r=1;
    if(!a)++errors;
    for(int j=1007;j;j>>=1) { if(j&1)r=mod(r*a); a=mod(a*a); }
    return r;
}
static int det3(int b[3][6],int x,int y,int z) {
    long v=0;
    for(int i=0;i<3;i++) {
        int j=(i+1)%3,k=(i+2)%3;
        v+=(long)mod(b[i][x])*(mod(b[j][y])*mod(b[k][z])-mod(b[j][z])*mod(b[k][y]));
    }
    return mod(v);
}
typedef struct {int x,y,z,w,id,v;} Term;
typedef struct { Term t[32]; int n; } Orbit;
#define EACH(a,o) for(const Term *a=(o).t; a<(o).t+(o).n; ++a)
static int count(int i) { return i>=0?i+1:-1-i; }
static void make(Orbit *o,int X,int Y,int Z,int W,int ch,int central,int dim) {
    int d0=count(X),d1=count(Y),d2=count(Z),d3=count(W);
    int size=d0*d1*d2*d3,grade=(X<0)+(Y<0)+(Z<0)+(W<0);
    int rev=1-2*((grade+ch)&1),n=0;
    o->n=0;
    for(int i=0;i<d0;i++)for(int j=0;j<d1;j++)
    for(int k=0;k<d2;k++)for(int l=0;l<d3;l++) {
        if(((i+j+k+l+grade)&1)!=(ch>>1) || (central&&i!=1))continue;
        int e=2*(((i*d1+j)*d2+k)*d3+l)+1;
        if(e>size || (e==size && rev==-1))continue;
        if(o->n>30) { ++errors; return; }
        o->t[o->n++]=(Term){i,j,k,l,n,1};
        if(e<size)o->t[o->n++]=(Term){d0-1-i,d1-1-j,d2-1-k,d3-1-l,n,rev};
        ++n;
    }
    if(n!=dim)++errors;
}
static Orbit A,U,R,T,X,C,B,L,P,D,E,Y;
static const int ac[8][6]={
    {727,274,946,540,972,18},{63,901,927,925,913,605},
    {129,880,1,702,630,880},{150,34,80,53,396,295},
    {491,25,409,358,811,314},{970,51,428,937,132,422},
    {368,874,582,296,923,53},{764,319,410,845,581,468}
};
static int poly(int i,int j,int k,int l) {
    static const int corners[8]={5,2,4,7,4,1,2,2};
    if(((i|j|k|l)&1)||i<0||j<0||k<0||l<0||i>2||j>2||k>2||l>2)return 0;
    int u=4*i+2*j+k+l/2;
    return corners[u<8?u:15-u];
}
static Orbit V,DA,DR,DW,DG;
static int M[21][25];
static void zero(int n,int w) {
    for(int i=0;i<n;i++)for(int j=0;j<w;j++)M[i][j]=0;
}
/* First independent columns, signed determinant of the chosen square. */
static int minor(int n,int w) {
    int r=0,d=1;
    for(int j=0;j<w && r<n;j++) {
        int k=r;
        while(k<n && !mod(M[k][j]))++k;
        if(k==n)continue;
        if(k!=r) {
            for(int u=j;u<w;u++) {
                int temp=M[k][u];
                M[k][u]=M[r][u];
                M[r][u]=temp;
            }
            d=-d;
        }
        int p=mod(M[r][j]),v=inv(p);
        d=mod(d*p);
        for(int i=r+1;i<n;i++) {
            int z=mod(v*mod(M[i][j]));
            if(!z)continue;
            for(int l=j+1;l<w;l++)M[i][l]=mod(M[i][l]-z*mod(M[r][l]));
        }
        ++r;
    }
    if(r!=n)++errors;
    return d;
}
static void weak(int f,int g,int h,int q,int s,int H[3][16]) {
    int n=2+(s==0),w=16+3*n;
    make(&V,0,1,-5,2,f^s,0,6);
    make(&DA,-2,-4,0,2,s,0,n);
    make(&DG,-3,0,0,-7,s^h^g^q,0,3);
    zero(21,w);
    for(int i=0;i<3;i++)for(int j=0;j<16;j++)M[i][j]=H[i][j];
    EACH(e,E) EACH(v,V) EACH(y,DG) {
        if(e->x==y->x && e->y==v->y && e->z==v->z && e->w+v->w==y->w)
            M[3+6*y->id+v->id][e->id]+=e->v*v->v*y->v;
    }
    EACH(a,A) EACH(v,V) EACH(y,DA) {
        if(a->y+v->y==y->y && a->z==v->z && a->w==v->w+y->w)
            for(int j=0;j<3;j++)
                M[3+j*6+v->id][16+j*n+y->id]+=a->v*v->v*y->v;
    }
    field(minor(21,w));
    if(h || !s || s==q)return;
    /* Only the square six-row test is needed for the fourth row. */
    make(&DR,0,1,1,-4,f^s^q,0,3);
    make(&DW,0,0,-2,2,s^q,0,1);
    zero(6,6);
    EACH(a,A) EACH(v,V) EACH(y,DA) {
        if(a->y+v->y==y->y && a->z==v->z && a->w==v->w+y->w)
            M[y->id][v->id]+=a->v*v->v*y->v;
    }
    EACH(x,X) EACH(v,V) {
        int z=x->v*(2+x->id)*v->v;
        EACH(b,DR) {
            if(b->y+v->y==x->y && b->z+x->z==v->z && b->w==v->w)
                M[2+b->id][v->id]+=z*b->v;
        }
        EACH(a,A) EACH(b,DW) {
            if(a->y+v->y==x->y && a->z+x->z==v->z+1 && a->w==b->w+v->w)
                M[5][v->id]+=z*a->v*b->v*((a->z<v->z)-(a->z>0));
        }
    }
    field(minor(6,6));
}
static void adjacent(int f,int g,int h,int q) {
    int J[3][6],H[3][6],p[6]={0,0,0,1,2,3};
    for(int i=0;i<3;i++)for(int j=0;j<6;j++)J[i][j]=H[i][j]=0;
    make(&P,1,0,-5,2,h,0,6);
    make(&D,-3,-3,0,2,f^h,0,3);
    EACH(a,A) EACH(b,P) EACH(d,D)
        if(a->y==d->y && a->z==b->z && a->w==b->w+d->w && b->x==d->x)
            J[d->id][b->id]+=a->v*b->v*d->v;
    int d=det3(J,0,1,2),t=inv(d);
    for(int j=3;j<6;j++) {
        p[0]=mod(p[0]-mod(t*det3(J,j,1,2))*p[j]);
        p[1]=mod(p[1]-mod(t*det3(J,0,j,2))*p[j]);
        p[2]=mod(p[2]-mod(t*det3(J,0,1,j))*p[j]);
    }
    for(int i=0;i<3;i++) {
        int r=0;
        for(int j=0;j<6;j++)r=mod(r+J[i][j]*p[j]);
        if(r)++errors;
    }
    make(&E,1,-3,3,3,f^g^q^h,0,16);
    make(&Y,-4,1,0,-7,f^g^q,1,3);
    int full[3][16];
    for(int i=0;i<3;i++)for(int j=0;j<16;j++)full[i][j]=0;
    EACH(b,P) EACH(e,E) EACH(y,Y) {
        if(b->x+e->x==1 && b->z==e->z && e->y==y->y && b->w+e->w==y->w)
            full[y->id][e->id]+=b->v*p[b->id]*e->v*y->v;
    }
    for(int i=0;i<3;i++)for(int j=0;j<4;j++)H[i][j]=full[i][j];
    int d2=det3(H,0,1,2),d3=det3(H,0,1,3);
    if(!d2 && !d3)++errors;
    field(d);field(d2);field(d3);
    if(q)for(int s=0;s<4;s++)weak(f,g,h,q,s,full);
}
static void evaluate(int f,int g,int q) {
    static const int c[7]={3,5,-1,1,1,-2,6};
    int m[3][6],r[3]={0,0,0};
    for(int i=0;i<3;i++)for(int j=0;j<6;j++)m[i][j]=0;
    make(&A,0,1,3,-6,f,0,10);
    for(int i=0;i<A.n;i++) {
        int j=A.t[i].id;
        A.t[i].v*=j<6?ac[4*(f/2)+g][j]:j-5;
    }
    make(&U,0,1,-4,1,f^g^q,0,3);
    make(&R,0,1,0,-3,f^g,0,1);
    make(&T,0,0,-3,3,g,0,2);
    make(&X,-2,-4,2,0,q,0,q?2:3);
    EACH(x,X) EACH(u,U) {
        int weight=x->v*u->v*(q?2+x->id:x->id==0);
        EACH(b,R)
            if(x->y==b->y+u->y && u->z==x->z && b->w==u->w)
                m[0][u->id]+=weight*b->v;
        EACH(b,T) EACH(a,A) {
            if(a->y+u->y!=x->y || a->w!=u->w+b->w || a->z+x->z!=b->z+u->z+1)continue;
            /* opposite choice of the constant in the row primitive */
            int coef=(a->z<=u->z)-(a->z>b->z+1);
            m[1+b->id][u->id]+=weight*a->v*b->v*coef;
        }
    }
    int d=det3(m,0,1,2);
    if(!d)++errors;
    if(q>=2) {
        make(&C,0,-3,-8,1,f^g,0,7);
        make(&B,0,-2,1,5,g^q,0,3);
        make(&L,-4,0,0,-4,q,0,2);
        EACH(b,B) EACH(a,A) EACH(k,C) EACH(u,L) {
            if(u->x==1)continue;
            int w=2+a->w-k->w-b->w;
            int z=poly(u->x,1+k->y-a->y,k->z-b->z-a->z,w);
            int y=((b->w<=1)-(w==0))*(1-2*a->y);
            r[b->id]+=y*z*b->v*a->v*c[k->id]*k->v*u->v;
        }
        if(!mod(r[0]))++errors;
    }
    output("U20 block",9);
    field(f);field(g);field(q);field(d);
    for(int i=0;i<3;i++)field(mod(r[i]));
    for(int h=0;h<4;h++)adjacent(f,g,h,q);
    finish();
}
void check_all(void) {
    for(int f=0;f<4;f++)for(int g=0;g<4;g++)for(int q=0;q<4;q++)evaluate(f,g,q);
    output(errors?"U20 fail 1\n":"U20 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
