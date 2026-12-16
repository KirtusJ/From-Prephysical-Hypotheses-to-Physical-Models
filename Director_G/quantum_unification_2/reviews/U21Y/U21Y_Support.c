/* Director Codex / Vertex. U21Y. Integer line and exterior product controls.
 * All nonzero minors in the small matrices are tested over the integers.
 * The four-dimensional formal contraction strips off spectator indices.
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

static int det(int a[3][16],int x,int y,int z) {
    int d=0;
    for(int i=0;i<3;i++) {
        int j=(i+1)%3,k=(i+2)%3;
        d+=a[i][x]*(a[j][y]*a[k][z]-a[j][z]*a[k][y]);
    }
    return d;
}
static int rank(int a[3][16],int n) {
    int r=0;
    for(int i=0;i<n;i++) {
        for(int u=0;u<3;u++)if(a[u][i] && !r)r=1;
        for(int j=i+1;j<n;j++) {
            for(int u=0;u<3;u++)for(int v=u+1;v<3;v++)
                if(a[u][i]*a[v][j]!=a[u][j]*a[v][i])r=2;
            for(int k=j+1;k<n;k++)if(det(a,i,j,k))return 3;
        }
    }
    return r;
}
static int sign(int n) {return 1-2*(n&1);}
static const int degs[15][4]={
    {1,-2,1,2},{1,-2,2,1},{1,-2,0,3},{0,1,-3,0},
    {1,-3,3,3},{-1,1,1,-1},{-1,2,0,-3},{0,-1,3,0},
    {0,-1,2,1},{0,0,-1,1},{-1,2,-1,-2},{0,1,-2,-1},
    {0,0,1,-1},{1,-1,-1,1},{-1,2,-2,-1}
};
static void lines(int c) {
    output("U21Y lines",10);field(c);
    for(int m=0;m<15;m++) {
        int d[4]={0,0,0,0},used=0;
        for(int sh=0;sh<=1;sh++) {
            int g=0,v=0;
            for(int j=0;j<4;j++)g+=degs[m][j]-2*sh<0;
            for(int a=0;a<2;a++)for(int b=0;b<2;b++) {
                int p=sign((a+b)*g+a*(c>>1)+b*c);
                for(int j=0;j<4;j++) {
                    int len=count(degs[m][j]-2*sh),tr=0;
                    for(int i=0;i<len;i++)if(!b || 2*i==len-1)tr+=sign(a*i);
                    p*=tr;
                }
                v+=p;
            }
            if(v) {
                if(used || v%4 || g<sh || g-sh>3) { ++errors;return; }
                d[g-sh]=v/4;
                used=1;
            }
        }
        if(d[0] || d[3])++errors;
        field(d[1]);field(d[2]);
    }
    finish();
}
static Orbit P,E,Y,U,B,Z;
static void products(int c) {
    output("U21Y maps",9);field(c);
    make(&P,1,0,-5,2,c,0,6);
    make(&B,-4,-2,1,1,c,1,1);
    for(int l=0;l<4;l++) {
        int H[3][16],bad[3][16],J[3][16];
        for(int i=0;i<3;i++)for(int j=0;j<16;j++)H[i][j]=bad[i][j]=J[i][j]=0;
        make(&E,1,-3,3,3,c^l,0,16);
        make(&Y,-4,1,0,-7,l,1,3);
        int b0=6;
        EACH(p,P)if(p->w==1 && p->id<b0)b0=p->id;
        EACH(p,P) EACH(e,E) EACH(y,Y) {
            if(p->x+e->x!=1 || p->z!=e->z || e->y!=y->y || p->w+e->w!=y->w)continue;
            int v=p->v*e->v*y->v;
            if(p->id>=3)H[y->id][e->id]+=(p->id-2)*v;
            if(p->id==b0)bad[y->id][e->id]+=v;
        }
        make(&U,1,0,1,-4,l,0,3);
        make(&Z,1,0,-4,1,c^l,0,3);
        EACH(u,U) EACH(b,B) EACH(z,Z)
            if(u->x+z->x==1 && z->z==u->z+b->z && u->w==z->w+b->w)
                J[z->id][u->id]+=u->v*b->v*z->v;
        int r=rank(H,16),s=rank(bad,16),j=det(J,0,1,2);
        if(j<0)j=-j;
        if(r!=3 || s!=2 || j!=8)++errors;
        field(r);field(s);field(j);
    }
    finish();
}
static void roots(void) {
    int n1=0,n2=0,n3=0,n4=0;
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i!=j) {
        n1+=6;
        for(int k=j+1;k<5;k++)if(k!=i) {
            n2+=6;
            n3+=2;
            n4+=6;
        }
    }
    output("U21Y roots",10);
    field(5*6+3*2+2+2*6*3*2+2*15*3+20*2);
    field(n1);field(n2);field(n3);field(n4);
    finish();
}
/* Evaluate the two wedges by small Vandermonde determinants.
 * A mode in a three-dimensional form space times a four-dimensional
 * covector space is a sum of at most two monomials here.
 */
typedef struct {int f,x;} Atom;
static int eps(int a,int b,int c) { return (b-a)*(c-a)*(c-b)/2; }
static int term(Atom a,Atom b,int k,int inside) {
    int u=inside?0:(k+1)%3+1;
    int v=inside?k+1:(k+2)%3+1;
    int z=(k+(inside?1:2))%3;
    int w=eps(a.x,b.x,u)*(v-a.x)*(v-b.x)*(v-u)/6;
    return w*eps(a.f,b.f,z);
}
static int unnormalized(Atom a,Atom b,int inside) {
    int r=0;
    for(int k=0;k<3;k++)r+=term(a,b,k,inside);
    return r;
}
static int tab[2][4][4];
static void forms(void) {
    Atom p[3]={{0,0},{1,0},{2,0}}, q[3]={{1,1},{2,2},{1,2}};
    Atom u[3]={{0,0},{1,1},{0,1}}, v[3]={{1,1},{0,0},{1,0}};
    int J[3][16],A[3][16],B2[3][16];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++) {
        J[i][j]=term(u[i],v[j],0,0);
        A[i][j]=term(q[i],p[j],0,0);
        B2[i][j]=A[i][j]+term(q[i],p[j],1,0);
    }
    int d=det(J,0,1,2),r1=rank(A,3),r2=rank(B2,3);
    if(!d || r1>=3 || r2!=3)++errors;
    output("U21Y forms",10);field(d);field(r1);field(r2);finish();
}
static void matrices(void) {
    for(int t=0;t<2;t++)for(int a=0;a<4;a++)for(int b=0;b<4;b++) {
        int M[3][16];
        output("U21Y rank",9);
        field(t);field(a);field(b);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++) {
            Atom left=(i<a)?(Atom){i,0}:(Atom){(i+1)%3,i+1};
            Atom right={j,0};
            M[i][j]=unnormalized(left,right,t);
            if(j<3-b)M[i][j]+=unnormalized(left,(Atom){(j+1)%3,j+1},t);
            field(M[i][j]);
        }
        int r=rank(M,3);
        tab[t][a][b]=r;
        if(r!=(t?3-(a>b?a:b):(a+b>3?6-a-b:3)))++errors;
        field(r);
        finish();
    }
}
static void budgets(void) {
    for(int u=0;u<2;u++)for(int d=0;d<2;d++) {
        int best=17,n=0,w=0;
        for(int a=0;a<=3;a++)for(int b=0;b<=3;b++)
        for(int c=0;c<=3;c++)for(int e=0;e<=3;e++)for(int l=0;l<=3;l++) {
            if(tab[u][a][b]<3 || tab[d][a][c]<3 || tab[d][e][l]<3)continue;
            n++;
            int out=17-u-d-a-b-c-e-l;
            if(out<8)++errors;
            if(out<best) {best=out;w=0;}
            if(out==best)w++;
        }
        output("U21Y budget",11);
        field(u);field(d);field(n);field(best);field(w);finish();
    }
}
void check_all(void) {
    for(int c=0;c<4;c++) { lines(c);products(c); }
    roots();
    forms();
    matrices();
    budgets();
    output(errors?"U21Y fail 1\n":"U21Y fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
