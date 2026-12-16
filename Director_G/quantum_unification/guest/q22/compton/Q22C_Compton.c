/* Director Codex / Vertex. Q22.C. M=g=1, all legs incoming, lower indices.
 * Direct tensor Feynman rules, six component solve in F_p[i], i^2=-1.
 * p=1000003 is 3 mod 4. Intermediates below 4*p*p fit signed long. */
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
static char row[160];
static int pos;
static void field(int v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}

typedef struct { int r,i; } Z;
typedef Z Vec[4];
typedef Z Two[4][4];

#define P 1000003
static int mod(long v) { v%=P; return (int)(v<0 ? v+P : v); }
static int inv(int v) {
    if (!mod(v)) { ++errors; return 0; }
    int t=1;
    for (int n=P-2;n;n>>=1) {
        if (n&1) t=mod((long)t*v);
        v=mod((long)v*v);
    }
    return t;
}
static Z z(long r,long i) { return (Z){mod(r),mod(i)}; }
static Z add(Z a,Z b) { return z(a.r+b.r,a.i+b.i); }
static Z sc(long r,Z a) { return z(r*a.r,r*a.i); }
static Z sub(Z a,Z b) { return add(a,sc(-1,b)); }
static Z mul(Z a,Z b) { return z((long)a.r*b.r-(long)a.i*b.i,(long)a.i*b.r+(long)a.r*b.i); }
static Z phase(Z a) { return z(-a.i,a.r); }
static int metric(int j) { return j ? 1 : -1; }
static int nz(Z a) { return a.r!=0 || a.i!=0; }
static void pair(Z a) { field(a.r); field(a.i); }
static Z dot(Vec a,Vec b) {
    Z t=z(0,0);
    for (int j=0;j<4;++j) t=add(t,sc(metric(j),mul(a[j],b[j])));
    return t;
}
static Z wedge(Vec a,Vec b,int j,int k) {
    return sub(mul(a[j],b[k]),mul(a[k],b[j]));
}
static Z three(Vec a,Two B,int j,int k,int l) {
    return add(mul(a[j],B[k][l]),add(mul(a[k],B[l][j]),mul(a[l],B[j][k])));
}
static int eps(int j,int k,int r,int s) {
    int x[4]={j,k,r,s}, t=1;
    for (int a=0;a<4;++a) for (int b=0;b<a;++b) {
        if (x[a]==x[b]) return 0;
        if (x[b]>x[a]) t=-t;
    }
    return t;
}

static void plane(Two F,Vec k,Vec a) {
    for (int r=0;r<4;++r) for (int s=0;s<4;++s)
        F[r][s]=phase(wedge(k,a,r,s));
}
static void star(Two D,Two F) {
    for (int j=0;j<4;++j) for (int k=0;k<4;++k) {
        Z t=z(0,0);
        for (int r=0;r<4;++r) for (int s=r+1;s<4;++s)
            t=add(t,sc(eps(j,k,r,s)*metric(r)*metric(s),F[r][s]));
        D[j][k]=t;
    }
}
static Z inner(Two T,Two U) {
    Z h=z(0,0);
    for (int r=0;r<4;++r) for (int s=r+1;s<4;++s)
        h=add(h,sc(metric(r)*metric(s),mul(T[r][s],U[r][s])));
    return h;
}
static Z kinetic(Vec p,Two T,Vec q,Two U) {
    Z h=z(0,0);
    for (int r=0;r<4;++r) for (int s=r+1;s<4;++s) for (int t=s+1;t<4;++t)
        h=add(h,sc(metric(r)*metric(s)*metric(t),
                    mul(three(p,T,r,s,t),three(q,U,r,s,t))));
    return h;
}
static Z current(Two T,Vec q,Vec p,Two U,Vec a,Two F,int b) {
    Z h=phase(add(kinetic(p,U,a,T),kinetic(q,T,a,U)));
    for (int r=0;r<4;++r) for (int s=r+1;s<4;++s) for (int t=0;t<4;++t) {
        Z c=sub(mul(U[r][t],T[s][t]),mul(U[s][t],T[r][t]));
        h=add(h,sc(b*metric(r)*metric(s)*metric(t),mul(F[r][s],c)));
    }
    return sc(-1,h);
}
static Two basis[6];
static void make_basis(void) {
    int j=0;
    for (int r=0;r<4;++r) for (int s=r+1;s<4;++s,++j) {
        basis[j][r][s]=z(1,0);
        basis[j][s][r]=z(-1,0);
    }
}
/* Keep both the exact exchange and a defective numerator control. */
static Z exchange(Vec p,Two U,Vec k,Vec a,Two F,Vec h,Two V,Vec l,Vec d,Two G,
                  int b,Z *bad) {
    Vec q,n;
    for (int r=0;r<4;++r) {
        q[r]=add(k[r],p[r]); n[r]=add(l[r],h[r]);
        if (nz(add(q[r],n[r]))) ++errors;
    }
    Z left[6], right[6], fake=z(0,0);
    int mat[6][6];
    for (int i=0;i<6;++i) {
        left[i]=current(basis[i],q,p,U,a,F,b);
        right[i]=current(basis[i],n,h,V,d,G,b);
        fake=add(fake,mul(inner(basis[i],basis[i]),mul(left[i],right[i])));
        for (int j=0;j<6;++j) {
            Z val=add(inner(basis[i],basis[j]),kinetic(q,basis[i],q,basis[j]));
            if (val.i) ++errors;
            mat[i][j]=val.r;
        }
    }
    *bad=sc(inv(1+dot(q,q).r),fake);
    for (int i=0;i<6;++i) {
        int r=i;
        while (r<6 && !mat[r][i]) ++r;
        if (r==6) { ++errors; return z(0,0); }
        if (r!=i) {
            for (int j=0;j<6;++j) {
                int tmp=mat[i][j]; mat[i][j]=mat[r][j]; mat[r][j]=tmp;
            }
            Z tmp=right[i]; right[i]=right[r]; right[r]=tmp;
        }
        int x=inv(mat[i][i]);
        for (int j=0;j<6;++j) mat[i][j]=mod((long)x*mat[i][j]);
        right[i]=sc(x,right[i]);
        for (int t=0;t<6;++t) if (t!=i) {
            int y=mat[t][i];
            for (int j=0;j<6;++j) mat[t][j]=mod(mat[t][j]-(long)y*mat[i][j]);
            right[t]=sub(right[t],sc(y,right[i]));
        }
    }
    Z out=z(0,0);
    for (int i=0;i<6;++i) out=add(out,mul(left[i],right[i]));
    return out;
}
static Z fourth(Two F,Two G,Two U,Two V) {
    Z total=z(0,0);
    for (int r=-1;r<=1;r+=2) for (int s=-1;s<=1;s+=2) {
        Two A[2],D[2];
        for (int j=0;j<4;++j) for (int l=0;l<4;++l) {
            A[0][j][l]=add(F[j][l],sc(r,G[j][l]));
            A[1][j][l]=add(U[j][l],sc(s,V[j][l]));
        }
        star(D[0],A[0]); star(D[1],A[1]);
        for (int j=0;j<2;++j) for (int l=0;l<2;++l) {
            Z a=inner(A[j],A[l]), b=inner(A[j],D[l]);
            total=add(total,sc(r*s,add(mul(a,a),mul(b,b))));
        }
    }
    return sc(inv(4),total);
}

static void test(int w,int axis,int mode) {
    /* k,p and l,h are the two photon-tensor pairs. */
    int den=axis==7 ? 1+w*w : 5;
    int angles[7]={-5,-4,-3,0,3,4,5}, sides[7]={0,3,4,5,4,3,0};
    int c=mod((long)(axis==7 ? 1-w*w : angles[axis])*inv(den));
    int s=mod((long)(axis==7 ? 2*w : sides[axis])*inv(den));
    int K=mod((long)(w-inv(w))*inv(2)), E=mod(w-K);
    int x=mod((long)s*K), y=mod((long)c*K);
    Vec k={{0,0},{0,0},{0,0},{0,0}}, p,h,l,a,u,d,v;
    k[0]=z(-K,0); k[3]=z(K,0);
    p[0]=z(-E,0); p[1]=p[2]=z(0,0); p[3]=z(-K,0);
    l[0]=z(K,0);  l[1]=z(-x,0); l[2]=z(0,0); l[3]=z(-y,0);
    h[0]=z(E,0);  h[1]=z(x,0);  h[2]=z(0,0); h[3]=z(y,0);
    a[0]=u[0]=a[3]=u[3]=d[0]=v[0]=z(0,0);
    a[1]=u[1]=z(1,0); d[1]=v[1]=z(c,0); d[3]=v[3]=z(-s,0);
    a[2]=v[2]=z(0,1); u[2]=d[2]=z(0,-1);
    for (int t=0;t<4;++t) {
        if (mode==1) a[t]=k[t];
        if (mode==2) d[t]=l[t];
        if (mode==3) a[t]=add(a[t],k[t]);
    }
    if (nz(dot(k,k)) || nz(dot(l,l)) || nz(dot(k,a)) || nz(dot(l,d)) ||
        nz(add(dot(p,p),z(1,0))) || nz(add(dot(h,h),z(1,0))) ||
        nz(dot(p,u)) || nz(dot(h,v))) ++errors;
    Two F,G,U,V,T;
    plane(F,k,a); plane(G,l,d); plane(T,p,u); star(U,T); plane(T,h,v); star(V,T);
    Z bs,bu;
    int b=mode!=4;
    Z direct=exchange(p,U,k,a,F,h,V,l,d,G,b,&bs);
    Z crossed=exchange(p,U,l,d,G,h,V,k,a,F,b,&bu);
    Z contact=sc(-1,add(kinetic(a,U,d,V),kinetic(d,U,a,V)));
    Z lam=fourth(F,G,U,V);
    if ((mode==1 || mode==2) && (nz(lam) || nz(add(contact,add(direct,crossed))))) ++errors;
    /* Divide by (sqrt(2))^4 for normalized physical polarizations. */
    int scale=inv(4);
    output("Q22C",4); pos=0;
    field(w); field(axis); field(mode);
    pair(sc(scale,direct)); pair(sc(scale,crossed)); pair(sc(scale,contact));
    pair(sc(scale,lam)); pair(sc(scale,bs)); pair(sc(scale,bu));
    row[pos++]='\n'; output(row,pos);
}
void check_all(void) {
    int ws[6]={2,3,9,17,64,257};
    make_basis();
    for (int i=0;i<6;++i) for (int j=0;j<8;++j)
    for (int m=0;m<5;++m) test(ws[i],j,m);
    output(errors ? "Q22C fail 1\n" : "Q22C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
