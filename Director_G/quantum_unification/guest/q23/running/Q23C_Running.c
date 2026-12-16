/* Director Codex / Vertex. Q23.C. Integer component contractions.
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
static void field(int v) {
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
    output("Q23C S",6); field(pairs); field(diag); finish();
    if (diag%360) ++errors;
    return diag/360;
}
static void gauge(int spin_index) {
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
        output("Q23C G",6);
        field(k); field(count); field(adj); field(scalar); field(fermion);
        field(22*adj-scalar-4*fermion); /* six times b */
        finish();
    }
}

/* Fourth derivative of V. Distinct row/column pairings give v. */
typedef struct { int u,v; } Quartic;
static int pairings(int i,int j,int k,int l) {
    return (i==j && k==l)+(i==k && j==l)+(i==l && j==k);
}
static Quartic vertex(int a,int b,int c,int d) {
    int r=pairings(a/10,b/10,c/10,d/10);
    int s=pairings(a%10,b%10,c%10,d%10);
    int t=pairings(a,b,c,d);
    return (Quartic){8*t,4*(r*s-t)};
}
static int anti(int g,int h,int a,int b) {
    return dot(act[g][a],act[h][b])+dot(act[h][a],act[g][b]);
}
static void channel(int a,int b,int c,int d,int *coef) {
    for (int i=0;i<110;++i) for (int j=0;j<110;++j) {
        Quartic p=vertex(a,b,i,j);
        if (!p.u && !p.v) continue;
        Quartic q=vertex(c,d,i,j);
        coef[0]+=4*p.u*q.u;
        coef[1]+=4*(p.u*q.v+p.v*q.u);
        coef[2]+=4*p.v*q.v;
    }
    for (int g=0;g<100;++g) for (int h=0;h<100;++h) {
        int l=anti(g,h,a,b);
        if (l) coef[7+(g>=55)+(h>=55)]+=3*l*anti(g,h,c,d);
    }
}
static void links(int *r,int *s) {
    int a[4],coef[10],leg[2]={0,0};
    for (int i=0;i<10;++i) coef[i]=0;
    for (int i=0;i<4;++i) {
        a[i]=10*r[i]+s[i];
        for (int g=0;g<100;++g) leg[g>=55]+=act[g][a[i]]!=0;
    }
    Quartic t=vertex(a[0],a[1],a[2],a[3]);
    channel(a[0],a[1],a[2],a[3],coef);
    channel(a[0],a[2],a[1],a[3],coef);
    channel(a[0],a[3],a[1],a[2],coef);
    for (int j=0;j<2;++j) {
        coef[3+j]=-6*leg[j]*t.u;
        coef[5+j]=-6*leg[j]*t.v;
    }
    output("Q23C B",6);
    for (int i=0;i<4;++i) field(a[i]);
    field(t.u); field(t.v);
    for (int i=0;i<10;++i) field(coef[i]);
    finish();
}
static int ok(int p[4]) {
    int high=-1;
    for (int i=0;i<4;++i) {
        if (p[i]>high+1) return 0;
        if (p[i]>high) high=p[i];
    }
    return 1;
}
void check_all(void) {
    generators(); gauge(spin());
    int count=0;
    /* Canonical row and column equality patterns, relabel by first use. */
    for (int j=0;j<64;++j) for (int k=0;k<64;++k) {
        int r[4]={0,(j/16)%4,(j/4)%4,j%4};
        int s[4]={0,(k/16)%4,(k/4)%4,k%4};
        if (!ok(r) || !ok(s)) continue;
        links(r,s); ++count;
    }
    if (count!=225) ++errors;
    output(errors ? "Q23C fail 1\n" : "Q23C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
