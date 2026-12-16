/* Q21.C. Director Codex / Vertex. Mass and coupling set to one.
 * Evaluate the original cubic Lagrangians on complex plane waves.
 * All vectors stored with LOWER indices. No conjugation or rounding. */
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
static Z z(int r,int i) { return (Z){r,i}; }
static Z add(Z a,Z b) { return z(a.r+b.r,a.i+b.i); }
static Z sc(int r,Z a) { return z(r*a.r,r*a.i); }
static Z sub(Z a,Z b) { return add(a,sc(-1,b)); }
static Z mul(Z a,Z b) { return z(a.r*b.r-a.i*b.i,a.i*b.r+a.r*b.i); }
static int metric(int j) { return j ? 1 : -1; }
static int nz(Z a) { return a.r!=0 || a.i!=0; }
static void pair(Z a) { field(a.r); field(a.i); }
static Z dot(Vec a,Vec b) {
    Z t=z(0,0);
    for (int j=0;j<4;++j) t=add(t,sc(metric(j),mul(a[j],b[j])));
    return t;
}
static void rotate(Vec a) {
    /* Lorentz null rotation of parameter 2, with lowered indices. */
    Z d=sc(-2,add(a[0],a[3])), shift=add(d,sc(2,a[1]));
    a[0]=sub(a[0],shift); a[1]=add(a[1],d); a[3]=add(a[3],shift);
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
static void dual(Two B,Vec p,Vec u) {
    for (int j=0;j<4;++j) for (int k=0;k<4;++k) {
        Z t=z(0,0);
        for (int r=0;r<4;++r) for (int s=r+1;s<4;++s)
            t=add(t,sc(eps(j,k,r,s)*metric(r)*metric(s),wedge(p,u,r,s)));
        B[j][k]=z(-t.i,t.r);
    }
}
static void test(int e,int h,int b,int i,int j,int l) {
    Vec p={{-e,0},{0,0},{0,0},{0,0}}, k={{0,0},{1,0},{0,h},{0,0}}, q;
    Vec a,u,v;
    for (int n=0;n<4;++n) {
        q[n]=sc(-1,add(p[n],k[n]));
        a[n]=z(n==0 ? (l==0 || l==4 ? -e : (l==1 ? e : 0)) : n==3 && l!=3,0);
        if (l>=3) a[n]=add(a[n],k[n]);
        u[n]=z(n==i,0);
        v[n]=z(n==(j==4 ? 2 : j),n==3 && j==4);
    }
    v[0]=sc(-e,dot(k,v));
    if (b) { rotate(p); rotate(q); rotate(k); rotate(a); rotate(u); rotate(v); }
    if (nz(add(dot(p,p),z(1,0))) || nz(add(dot(q,q),z(1,0))) || nz(dot(k,k)) ||
        nz(dot(k,a)) || nz(dot(p,u)) || nz(dot(q,v))) ++errors;
    Two B,D;
    dual(B,p,u); dual(D,q,v);
    Z P=z(0,0), Y=P, H=P, C=P;
    for (int r=0;r<4;++r) for (int s=r+1;s<4;++s) {
        int sign=metric(r)*metric(s);
        Z f=wedge(k,a,r,s);
        Z left=mul(wedge(p,u,r,s),wedge(a,v,r,s));
        Z right=mul(wedge(q,v,r,s),wedge(a,u,r,s));
        P=add(P,sc(sign,sub(right,left)));
        Y=add(Y,sc(sign,mul(f,wedge(u,v,r,s))));
        for (int t=0;t<4;++t) {
            Z c=sub(mul(B[r][t],D[s][t]),mul(B[s][t],D[r][t]));
            C=sub(C,sc(sign*metric(t),mul(f,c)));
            if (t<=s) continue;
            left=mul(three(p,B,r,s,t),three(a,D,r,s,t));
            right=mul(three(q,D,r,s,t),three(a,B,r,s,t));
            H=add(H,sc(sign*metric(t),sub(right,left)));
        }
    }
    if (nz(sub(P,H)) || (l==3 && (nz(P)||nz(Y)||nz(C)))) ++errors;
    output("Q21C",4); pos=0;
    field(e); field(h); field(b); field(i); field(j); field(l);
    pair(P); pair(add(P,Y)); pair(H); pair(C); pair(add(H,C));
    row[pos++]='\n'; output(row,pos);
}
void check_all(void) {
    for (int e=-1;e<=1;e+=2) for (int h=-1;h<=1;h+=2)
    for (int b=0;b<=1;++b) for (int i=1;i<=3;++i)
    for (int j=1;j<=4;++j) for (int l=0;l<5;++l) test(e,h,b,i,j,l);
    output(errors ? "Q21C fail 1\n" : "Q21C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
