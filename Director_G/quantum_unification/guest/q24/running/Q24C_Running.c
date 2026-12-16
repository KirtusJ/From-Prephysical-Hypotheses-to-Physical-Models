/* Director Codex / Vertex. Q24.C. Integer chiral-component contractions.
 * Scalar 10*r+c names row r and column c. Use real skew matrices J
 * before multiplying by -i/sqrt(2). Store J e_j as signed (index+1),
 * with 0 the zero vector.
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
static void field(long v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }
static int act[100][110];
static int label(int x) { return (x<0 ? -x : x)-1; }
static int sign(int x) { return (x>0)-(x<0); }
static int dot(int a,int b) { return label(a)==label(b) ? sign(a)*sign(b) : 0; }
static int twice(int g,int h,int i) {
    int p=act[h][i];
    return p ? sign(p)*act[g][label(p)] : 0;
}
static void generators(void) {
    int g=0;
    for (int k=0;k<2;++k) {
        int n=11-k, step=k ? 1 : 10;
        for (int i=0;i<n;++i) for (int j=i+1;j<n;++j,++g) {
            for (int a=0;a<110;++a) {
                int l=k ? a%10 : a/10;
                if (l==i) act[g][a]=-(a+step*(j-i)+1);
                if (l==j) act[g][a]=a-step*(j-i)+1;
            }
        }
    }
    if (g!=100) ++errors;
}
/* Five qubits. Gamma_(2r), Gamma_(2r+1) use X,Y after the prefix Z's.
 * Compute generator-pair traces on the 16 even states in powers of i. */
static int parity(int word) {
    int t=0;
    while (word) { t^=word&1; word>>=1; }
    return t;
}
static int gamma_step(int j,int *state) {
    int mask=1<<(j/2), bits=*state;
    int phase=2*parity(bits&(mask-1));
    if (j&1) phase+=1+2*((bits&mask)!=0);
    *state=bits^mask;
    return phase;
}
static int spin(void) {
    int pairs=0,diag=0,re[4]={1,0,-1,0},im[4]={0,1,0,-1};
    for (int a=0;a<10;++a) for (int b=a+1;b<10;++b)
    for (int c=0;c<10;++c) for (int d=c+1;d<10;++d) {
        int r=0,t=0;
        for (int s=0;s<32;++s) if (!parity(s)) {
            int q=s,h=2; /* (-i)^2 */
            h+=gamma_step(d,&q); h+=gamma_step(c,&q);
            h+=gamma_step(b,&q); h+=gamma_step(a,&q);
            if (q==s) { r+=re[h&3]; t+=im[h&3]; }
        }
        int same=(a==c && b==d);
        if (t || (!same && r) || (same && r!=16)) ++errors;
        if (same) diag+=r;
        ++pairs;
    }
    output("Q24C S",6); field(pairs); field(diag); finish();
    if (diag%360) ++errors;
    return diag/360;
}
static int b[2];
static void gauge(int spin_index,int sym_index) {
    for (int k=0;k<2;++k) {
        int copies=k ? 11 : 10, first=k ? 55 : 0, last=k ? 100 : 55;
        int sum=0,delta=0;
        for (int g=first;g<last;++g) {
            int index=0,adj=0;
            for (int l=0;l<110;++l) index+=act[g][l]!=0;
            for (int h=0;h<100;++h) {
                int normal=0;
                for (int l=0;l<110;++l) {
                    int a=twice(g,h,l),b=twice(h,g,l);
                    normal+=(a!=0)+(b!=0)-2*dot(a,b);
                }
                if ((h<first || h>=last) && normal) ++errors;
                adj+=normal;
            }
            if (adj%(4*copies) || index%2) ++errors;
            sum+=adj/(4*copies); delta+=index/2;
        }
        int count=last-first;
        if (sum%count || delta%count) ++errors;
        int adj=sum/count,scalar=delta/count,fermion=3*k*spin_index;
        output("Q24C G",6);
        field(k); field(count); field(adj); field(scalar); field(fermion);
        field(k ? 0 : sym_index);
        b[k]=3*adj-scalar-fermion-(k ? 0 : sym_index);
        field(b[k]);
        finish();
    }
}

/* Integer orthogonal basis for traceless symmetric tensors.
 * Every squared norm divides D. */
#define D 27720L
typedef int Mat[11][11];
static Mat basis[65],action[65],prod;
static int norm[65],cas[65][65],X[11][11];
static long cubic[65][65];
static int inner(Mat a,Mat b) {
    int t=0;
    for (int i=0;i<11;++i) for (int j=0;j<11;++j) t+=a[i][j]*b[i][j];
    return t;
}
static long divide(long n,long d) {
    if (d==0 || n%d) { ++errors; return 0; }
    return n/d;
}
static void make_basis(void) {
    int a=0;
    for (int i=0;i<11;++i) for (int j=i+1;j<11;++j,++a)
        basis[a][i][j]=basis[a][j][i]=1;
    for (int k=1;k<11;++k,++a) {
        for (int r=0;r<k;++r) basis[a][r][r]=1;
        basis[a][k][k]=-k;
    }
    for (int l=0;l<a;++l) {
        norm[l]=inner(basis[l],basis[l]);
        if (D%norm[l]) ++errors;
        for (int r=0;r<l;++r) if (inner(basis[l],basis[r])) ++errors;
    }
}
static int symmetric_index(void) {
    int first=-1;
    for (int r=0;r<11;++r) for (int s=r+1;s<11;++s) {
        for (int a=0;a<65;++a) for (int i=0;i<11;++i) for (int j=0;j<11;++j)
            action[a][i][j]=(i==r)*basis[a][s][j]-(i==s)*basis[a][r][j]
                          +(j==r)*basis[a][i][s]-(j==s)*basis[a][i][r];
        long tr=0;
        for (int a=0;a<65;++a) {
            for (int c=0;c<65;++c) cas[a][c]+=inner(action[a],action[c]);
            tr+=inner(action[a],action[a])*(D/norm[a]);
        }
        int index=(int)divide(tr,2*D);
        if (first<0) first=index;
        if (first!=index) ++errors;
    }
    return first;
}
static int sx,xx,cx[2],cs;
static void y_vertices(void) {
    /* Y_(SXX)=2 y E^A_ij delta_ab. Two X orderings in gamma_X. */
    for (int a=0;a<65;++a) for (int i=0;i<11;++i) for (int j=0;j<11;++j)
    for (int k=0;k<11;++k)
        X[i][j]+=4*basis[a][i][k]*basis[a][j][k]*(int)(D/norm[a]);
    for (int i=0;i<11;++i) {
        int q=(int)divide(11L*X[i][i],D);
        if (i && q!=xx) ++errors;
        xx=q;
        for (int j=0;j<11;++j) if (i!=j && X[i][j]) ++errors;
        for (int j=0;j<10;++j) {
            int v[2]={0,0};
            for (int g=0;g<100;++g) v[g>=55]+=act[g][10*i+j]!=0;
            for (int l=0;l<2;++l) {
                if ((i || j) && cx[l]!=v[l]) ++errors;
                cx[l]=v[l];
            }
        }
        output("Q24C X",6); field(i); field(X[i][i]); field(xx); field(cx[0]); field(cx[1]);
        finish();
    }
}

static void s_vertices(void) {
    /* Probe rho/3 Tr S^3 by contracting all D_abc=Tr E_a E_b E_c. */
    for (int b=0;b<65;++b) for (int c=0;c<65;++c) {
        for (int i=0;i<11;++i) for (int j=0;j<11;++j) {
            int p=0;
            for (int k=0;k<11;++k) p+=basis[b][i][k]*basis[c][k][j];
            prod[i][j]=p;
        }
        int d[65];
        for (int a=0;a<65;++a) d[a]=inner(prod,basis[a]);
        long weight=2*(D/norm[b])*(D/norm[c]);
        for (int a=0;a<65;++a) if (d[a]) for (int e=0;e<65;++e)
            cubic[a][e]+=weight*d[a]*d[e];
    }
    for (int a=0;a<65;++a) {
        for (int c=0;c<65;++c) if (a!=c && (cubic[a][c] || cas[a][c])) ++errors;
        int y=(int)divide(2*10*inner(basis[a],basis[a]),norm[a]);
        int g=(int)divide(cas[a][a],norm[a]);
        if (a && (sx!=y || cs!=g)) ++errors;
        sx=y; cs=g;
        output("Q24C T",6); field(a); field(norm[a]); field(cas[a][a]); field(y);
        field(cubic[a][a]); field(divide(22*cubic[a][a],D*D*norm[a]));
        finish();
    }
}
static void flows(void) {
    /* On the common-rate gauge ray check opposite sides of a reduction
     * solution. Units for the two logarithmic derivatives are 1/11.
     * Couplings can be uniformly rescaled by arbitrarily small epsilon. */
    int L=2590,R=1480;
    if (b[0]*L!=b[1]*R) ++errors;
    for (int h=1858;h<=1860;++h) {
        int slope=2*((11*sx+2*xx)*h-11*(cs+2*cx[0])*L-22*cx[1]*R);
        int relative=slope+22*b[0]*L;
        output("Q24C F",6); field(L); field(R); field(h); field(slope); field(relative);
        finish();
    }
}
void check_all(void) {
    generators(); make_basis();
    int sym=symmetric_index();
    gauge(spin(),sym); y_vertices(); s_vertices(); flows();
    output(errors ? "Q24C fail 1\n" : "Q24C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
