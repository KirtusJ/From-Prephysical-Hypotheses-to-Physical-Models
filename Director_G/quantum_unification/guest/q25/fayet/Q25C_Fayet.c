/* Director Codex / Vertex. Q25.C.
 * Cartan traces in the E8 adjoint, with doubled root coordinates.
 * Gauge flux units F/(2 pi). The 8 zero weights contribute zero.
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

static int degree[2][4][4]={
    {{-2,0,1,1},{0,-1,0,1},{1,0,1,-2},{1,1,-2,0}},
    {{-2,-2,2,2},{0,2,-1,-1},{1,-1,0,0},{1,1,-1,-1}}
};
static int roots[240][8],count;
static int d(int i,int j,int k) { return i!=j && j!=k && k!=i ? 2 : 0; }
static int divide(int n,int m) {
    if (!m || n%m) { ++errors; return 0; }
    return n/m;
}
static void root_system(void) {
    for (int i=0;i<8;++i) for (int j=i+1;j<8;++j)
    for (int a=-2;a<=2;a+=4) for (int b=-2;b<=2;b+=4) {
        roots[count][i]=a; roots[count][j]=b; ++count;
    }
    for (int mask=0;mask<256;++mask) {
        int odd=0;
        for (int i=0;i<8;++i) odd^=(mask>>i)&1;
        if (odd) continue;
        for (int i=0;i<8;++i) roots[count][i]=1-2*((mask>>i)&1);
        ++count;
    }
    if (count!=240) ++errors;
    for (int a=0;a<count;++a) {
        int norm=0;
        for (int i=0;i<8;++i) norm+=roots[a][i]*roots[a][i];
        if (norm!=8) ++errors;
        for (int b=0;b<a;++b) {
            int different=0;
            for (int i=0;i<8;++i) different|=roots[a][i]!=roots[b][i];
            if (!different) ++errors;
        }
    }
}
static int tangent[4], c2[2][4],flux[2][240][4],cube[2][240];
static void geometry(void) {
    for (int l=0;l<2;++l) for (int a=0;a<count;++a) {
        int *v=flux[l][a];
        for (int i=0;i<4;++i) {
            int p=0;
            for (int r=0;r<4;++r) p+=roots[a][r]*degree[l][r][i];
            v[i]=divide(p,2);
        }
        for (int i=0;i<4;++i) for (int j=0;j<4;++j) for (int k=0;k<4;++k) {
            int h=d(i,j,k)*v[j]*v[k];
            c2[l][i]-=h;
            cube[l][a]+=h*v[i];
        }
    }
    for (int i=0;i<4;++i) {
        for (int j=0;j<4;++j) for (int k=j+1;k<4;++k) tangent[i]+=4*d(i,j,k);
        for (int l=0;l<2;++l) c2[l][i]=divide(c2[l][i],120);
        if (c2[0][i]+c2[1][i]!=tangent[i]) ++errors;
        output("Q25C H",6); field(i); field(tangent[i]);
        field(c2[0][i]); field(c2[1][i]); finish();
    }
}

typedef struct {
    int q[4],w[4],tr2,tr4,tree,loop;
} Charge;
static Charge probes[2][125];
static void evaluate(int l,int id,int x,int y,int z) {
    Charge *p=&probes[l][id];
    p->q[0]=x; p->q[1]=y; p->q[2]=z; p->q[3]=-x-y-z;
    for (int a=0;a<count;++a) {
        int q=0;
        for (int r=0;r<4;++r) q+=p->q[r]*roots[a][r];
        q=divide(q,2);
        p->tr2+=q*q;
        p->tr4+=q*cube[l][a];
        for (int i=0;i<4;++i) p->w[i]+=q*flux[l][a][i];
    }
    p->loop=divide(-p->tr4,72);
    for (int i=0;i<4;++i) {
        p->w[i]=divide(p->w[i],60);
        p->loop-=divide(p->w[i]*tangent[i],2);
        for (int j=0;j<4;++j) for (int k=0;k<4;++k)
            p->tree+=d(i,j,k)*p->w[i]*(3+j)*(3+k);
    }
    output("Q25C P",6); field(l); field(id);
    for (int i=0;i<4;++i) field(p->q[i]);
    for (int i=0;i<4;++i) field(p->w[i]);
    field(p->tr2); field(p->tr4); field(p->tree); field(p->loop); finish();
}
void check_all(void) {
    root_system(); geometry();
    int n=0;
    for (int x=-2;x<=2;++x) for (int y=-2;y<=2;++y) for (int z=-2;z<=2;++z) {
        if (x+y+z>2 || x+y+z< -2) continue;
        for (int l=0;l<2;++l) evaluate(l,n,x,y,z);
        ++n;
    }
    int total=0,obstructed=0;
    for (int i=0;i<n;++i) for (int j=0;j<n;++j) {
        Charge *p=&probes[0][i],*q=&probes[1][j];
        int matched=1;
        for (int r=0;r<4;++r) if (p->w[r]+q->w[r]) matched=0;
        if (!matched) continue;
        ++total;
        if (p->tree+q->tree) ++errors;
        if (p->loop+q->loop) ++obstructed;
        output("Q25C K",6); field(i); field(j); field(p->tree+q->tree);
        field(p->tr4+q->tr4); field(p->loop+q->loop); finish();
    }
    if (!obstructed) ++errors;
    output("Q25C N",6); field(count); field(n); field(total); field(obstructed); finish();
    output(errors ? "Q25C fail 1\n" : "Q25C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
