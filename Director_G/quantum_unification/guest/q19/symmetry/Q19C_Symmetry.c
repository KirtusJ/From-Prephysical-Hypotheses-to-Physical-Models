/* Director Codex / Symmetry. Q19.C. Differentiate pointwise contractions
 * in a coordinate basis at the central slice. m=g=a=1 at the basepoint.
 * Fields are dual integers (value, derivative). No floating point. */
typedef struct { int v, d; } Dual;
static Dual num(int a, int b) { return (Dual){a,b}; }
static Dual add(Dual a, Dual b) { return num(a.v+b.v, a.d+b.d); }
static Dual mul(Dual a, Dual b) { return num(a.v*b.v, a.d*b.v+a.v*b.d); }
static Dual scale(int x, Dual a) { return num(x*a.v, x*a.d); }
static Dual sub(Dual a, Dual b) { return add(a,scale(-1,b)); }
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
static void pair(Dual t) { field(t.v); field(t.d); }
static void put(Dual a[4][4],int j,int k,Dual v) {
    a[j][k]=v; a[k][j]=scale(-1,v);
}

/* r=spatial inverse length exponent, d=physical magnetic exponent.
 * Case 0 is the exact family; 1 is coordinate rescaling; 2 freezes
 * the metric while copying the coordinate change of F from case 0. */
static void test(int mode,int first,int second) {
    int r=mode!=2, d=1-mode;
    Dual B[2][4][4], F[4][4], inv[4];
    for (int j=0;j<4;++j) {
        inv[j]=j ? num(1,2*r) : num(-1,0);
        for (int k=0;k<4;++k) {
            F[j][k]=B[0][j][k]=B[1][j][k]=num(0,0);
        }
    }
    Dual vol=num(1,-3*r);
    put(F,1,2,num(1,d-2*r));
    /* Eight jet entries x,z,u,v, each a real doublet. For the angular
     * kernel h_2=J h_1, J(a,b)=(b,-a). B_12=u+v/s. */
    int a[8];
    for (int j=0;j<8;++j) a[j]=(j==first || j==second);
    for (int i=0;i<2;++i) {
        int sign=1-2*i;
        put(B[i],0,1,num(a[i],0));
        put(B[i],0,2,num(sign*a[1-i],0));
        put(B[i],3,1,num(a[2+i],0));
        put(B[i],3,2,num(sign*a[3-i],0));
        put(B[i],1,2,num(a[4+i]+a[6+i],-a[6+i]));
    }
    /* Four times the Hessian. Sum both spacetime index orders. */
    Dual mass=num(0,0), cross=num(0,0), tune=num(0,0);
    Dual contraction[2]={num(0,0),num(0,0)};
    for (int j=0;j<4;++j) for (int k=0;k<4;++k) {
        Dual metric=mul(inv[j],inv[k]), up=mul(metric,F[j][k]);
        for (int i=0;i<2;++i) {
            Dual v=B[i][j][k];
            mass=sub(mass,scale(2,mul(metric,mul(v,v))));
            contraction[i]=add(contraction[i],scale(1-2*i,mul(up,B[1-i][j][k])));
        }
        Dual C=num(0,0);
        for (int l=0;l<4;++l) {
            Dual skew=sub(mul(B[0][j][l],B[1][k][l]),mul(B[0][k][l],B[1][j][l]));
            C=add(C,mul(inv[l],skew));
        }
        cross=sub(cross,scale(4,mul(up,C)));
    }
    for (int i=0;i<2;++i) tune=add(tune,mul(contraction[i],contraction[i]));
    mass=mul(vol,mass); cross=mul(vol,cross); tune=mul(vol,tune);
    Dual sum=add(add(mass,cross),tune);
    if (sum.v || (mode==1 && sum.d)) ++errors;
    field(mode); field(first); field(second);
    pair(mass); pair(cross); pair(tune); pair(sum);
    row[pos++]='\n'; output("Q19C",4); output(row,pos); pos=0;
}

void check_all(void) {
    for (int mode=0;mode<3;++mode)
        for (int i=0;i<8;++i) for (int j=i;j<8;++j) test(mode,i,j);
    output(errors ? "Q19C fail 1\n" : "Q19C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
