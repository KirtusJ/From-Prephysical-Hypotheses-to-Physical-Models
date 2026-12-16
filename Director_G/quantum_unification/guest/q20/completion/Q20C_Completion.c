/* Q20.C. Direct contractions and interpolation over F_1000003.
 * Three active colors in ten. The remaining free factors are 1
 * in both normalized determinant polynomials. Slot-major arrays. */
#define D 18
#define P 1000003
typedef int Mat[D][D];
static int bad;
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,long n) {
    while (n>0) {
        long k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++bad; return; }
        s+=k; n-=k;
    }
}
static char line[200]; static int pos;
static void field(int v) {
    char a[12]; int n=0;
    line[pos++]=' ';
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) line[pos++]=a[--n];
}
static void endrow(void) {
    line[pos++]='\n'; output("Q20C",4); output(line,pos); pos=0;
}
static int mod(long long a) { int b=(int)(a%P); return b<0 ? b+P : b; }
static int mul(int a,int b) { return mod((long long)a*b); }
static int inv(int a) {
    if (!a) { ++bad; return 0; }
    int y=1;
    for (int n=P-2;n;n>>=1) { if (n&1) y=mul(y,a); a=mul(a,a); }
    return y;
}

static Mat scratch;
static int rank_number;
static int reduce(Mat a,int n,Mat out) {
    int r=0, det=1;
    for (int i=0;i<n;++i) for (int j=0;j<n;++j) {
        scratch[i][j]=a[i][j]; if (out) out[i][j]=(i==j);
    }
    for (int j=0;j<n;++j) {
        int i=r;
        while (i<n && !scratch[i][j]) ++i;
        if (i==n) continue;
        if (i!=r) {
            det=mod(-det);
            for (int k=0;k<n;++k) {
                int t=scratch[i][k]; scratch[i][k]=scratch[r][k]; scratch[r][k]=t;
                if (out) { t=out[i][k]; out[i][k]=out[r][k]; out[r][k]=t; }
            }
        }
        int s=inv(scratch[r][j]);
        det=mul(det,scratch[r][j]);
        for (int k=0;k<n;++k) {
            scratch[r][k]=mul(s,scratch[r][k]);
            if (out) out[r][k]=mul(s,out[r][k]);
        }
        for (i=0;i<n;++i) if (i!=r && scratch[i][j]) {
            int f=scratch[i][j];
            for (int k=0;k<n;++k) {
                scratch[i][k]=mod(scratch[i][k]-mul(f,scratch[r][k]));
                if (out) out[i][k]=mod(out[i][k]-mul(f,out[r][k]));
            }
        }
        ++r;
    }
    rank_number=r;
    return r==n ? det : 0;
}

static const int lo[6]={0,0,0,2,3,1}, hi[6]={1,2,3,3,1,2};
static const int g[4]={-1,1,1,1};
static int X[3][3][4][4];
static Mat one,linear,quadratic,L,H,A,U,work;
static void put(int i,int j,int t,int val) {
    int u=lo[t],v=hi[t];
    X[i][j][u][v]=X[j][i][v][u]=val;
    X[i][j][v][u]=X[j][i][u][v]=-val;
}
static int form(int t,int a,int b) {
    return (a==lo[t] && b==hi[t])-(b==lo[t] && a==hi[t]);
}
static void setup(int id) {
    for (int i=0;i<3;++i) for (int j=0;j<3;++j)
        for (int a=0;a<4;++a) for (int b=0;b<4;++b) X[i][j][a][b]=0;
    if (id==1) put(0,1,5,1);
    if (id==2) { put(0,1,0,17); put(0,1,5,17); }
    if (id==3) { put(0,1,5,1); put(1,2,2,1); }
    if (id==4) {
        put(0,1,0,2); put(0,1,3,-1); put(1,2,1,-2);
        put(1,2,5,3); put(2,0,4,1); put(2,0,2,4);
    }
    for (int i=0;i<D;++i) for (int j=0;j<D;++j) {
        int a=i/3,b=j/3,c=i%3,d=j%3;
        if (a<4 && b<4) one[i][j]=g[a]*g[b]*X[c][d][a][b];
        int h=0,s=0;
        for (int u=0;u<4;++u) for (int v=0;v<4;++v) for (int r=0;r<4;++r)
            h+=g[u]*g[v]*g[r]*X[c][d][u][v]*form(a,u,r)*form(b,v,r);
        for (int k=0;k<3;++k)
            s-=X[k][c][lo[a]][hi[a]]*X[k][d][lo[b]][hi[b]]
                *g[lo[a]]*g[hi[a]]*g[lo[b]]*g[hi[b]];
        linear[i][j]=h; quadratic[i][j]=s;
    }
}
static void build(int t,int tuned) {
    for (int i=0;i<D;++i) for (int j=0;j<D;++j) {
        if (i<12 && j<12)
            L[i][j]=mod((i==j ? g[i/3]:0)+mul(t,one[i][j]));
        H[i][j]=mod((i==j ? (i<9?-1:1):0)+mul(t,linear[i][j])
                    +(tuned ? mul(mul(t,t),quadratic[i][j]):0));
    }
}
/* Recover power coefficients via finite differences on 0,...,degree. */
static int norm2(int type) {
    int degree=type ? 36:12, size=type ? 18:12;
    int diff[37],base[38],coef[37];
    for (int i=0;i<=degree;++i) {
        build(i,1);
        diff[i]=mod(-reduce(type?H:L,size,0)); /* odd negative count */
        base[i]=coef[i]=0;
    }
    base[0]=1;
    for (int i=0;i<=degree;++i) {
        for (int j=0;j<=i;++j) coef[j]=mod(coef[j]+mul(diff[0],base[j]));
        for (int j=0;j<degree-i;++j) diff[j]=mod(diff[j+1]-diff[j]);
        int k=inv(i+1);
        for (int j=i+1;j>=0;--j)
            base[j]=mul(k,(j ? base[j-1]:0)-(j>i ? 0 : i*base[j]));
    }
    if (coef[0]!=1 || coef[1]) ++bad;
    int s=0;
    for (int j=1;j<=degree;++j) s=mod(s+mul(coef[j],coef[j]));
    return s;
}
/* Evolve (y,d) on all spatial slots. Nonzero eigenvalues automatically
 * select transverse vectors, so no direction-dependent basis is needed. */
static void wave(int variant,int x,int y,int z,int norm) {
    int k[3]={x,y,z};
    for (int i=0;i<9;++i) for (int j=0;j<9;++j) work[i][j]=mod(-H[i][j]);
    if (!reduce(work,9,A)) { ++bad; return; }
    for (int j=0;j<D;++j) {
        int electric[9], magnetic[9];
        for (int i=0;i<9;++i) {
            int a=0;
            for (int l=0;l<9;++l)
                a=mod(a+mul(A[i][l],j<9?H[l][9+j]:(l==j-9)));
            electric[i]=a;
        }
        for (int i=0;i<9;++i) {
            int h=j<9?H[i+9][j+9]:0;
            for (int l=0;l<9;++l) h=mod(h+mul(H[9+i][l],electric[l]));
            magnetic[i]=h;
        }
        for (int i=0;i<9;++i) {
            int a=(i/3+1)%3,b=(i/3+2)%3,ia=3*a+i%3,ib=3*b+i%3;
            U[i][j]=mod(k[b]*electric[ia]-k[a]*electric[ib]);
            U[9+i][j]=mod(k[a]*magnetic[ib]-k[b]*magnetic[ia]);
        }
    }
    for (int s=-1;s<=1;s+=2) {
        for (int i=0;i<D;++i) for (int j=0;j<D;++j)
            work[i][j]=mod(U[i][j]-(i==j ? norm*s:0));
        reduce(work,D,0);
        if (!variant && rank_number!=12) ++bad;
        field(D-rank_number);
    }
}
void check_all(void) {
    for (int id=0;id<5;++id) {
        setup(id);
        build(1,1);
        field(id); field(mod(-reduce(L,12,0))); field(mod(-reduce(H,D,0)));
        int a=norm2(0), b=norm2(1);
        int rho=mod(1+120*(a+b)), t=inv(rho);
        field(a); field(b); field(rho);
        for (int variant=0;variant<2;++variant) {
            build(t,!variant);
            int l=mod(-reduce(L,12,0)), h=mod(-reduce(H,D,0));
            for (int i=0;i<D;++i) for (int j=0;j<D;++j) H[i][j]=mul(rho,H[i][j]);
            if (!variant) {
                field(l); field(h);
                for (int i=0;i<9;++i) for (int j=0;j<9;++j) work[i][j]=mod(-H[i][j]);
                int ad=reduce(work,9,0), ref=l;
                for (int n=0;n<9;++n) ref=mul(ref,rho);
                if (!ad || !h || ad!=ref) ++bad;
                field(ad);
            }
            wave(variant,0,0,1,1); wave(variant,1,2,2,3); wave(variant,2,-2,1,3);
        }
        endrow();
    }
    output(bad ? "Q20C fail 1\n" : "Q20C fail 0\n",12);
    transfer(60,bad!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
