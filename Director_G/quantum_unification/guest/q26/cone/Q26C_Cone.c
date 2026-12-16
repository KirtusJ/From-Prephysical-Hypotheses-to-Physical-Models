/* Director Codex / Vertex. Q26.C.
 * Nonnegative feasibility of the two FI signs, for all allowed arrow subsets.
 * Extend an independent support to a basis. Record only nonzero coefficients.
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

static int left[3][8]={
    {-4,3,1,0,2,3,-3,-2},
    {1,-2,0,1,0,-1,1,0},
    {0,0,0,0,1,-3,-3,5}
};
static int f[8]={0,-8,0,8,16,-16,8,-8};
static int arrows[12][2]={
    {1,2},{1,3},{3,1},{3,2},{4,3},
    {5,6},{5,7},{7,6},{7,8},{6,5},{5,8},{8,5}
};
static int col[12][3],target[3],status[4096];

static int det(const int *a,const int *b,const int *c) {
    return a[0]*(b[1]*c[2]-b[2]*c[1])
        +a[1]*(b[2]*c[0]-b[0]*c[2])
        +a[2]*(b[0]*c[1]-b[1]*c[0]);
}
static void basis(int i,int j,int k) {
    const int *a=col[i], *b=col[j], *c=col[k];
    int w=det(a,b,c);
    if (!w) return;
    int x=det(target,b,c)*w,y=det(a,target,c)*w,z=det(a,b,target)*w;
    int mask=((x!=0)<<i)|((y!=0)<<j)|((z!=0)<<k);
    if (!mask) ++errors;
    if (x>=0 && y>=0 && z>=0) status[mask]|=1;
    if (x<=0 && y<=0 && z<=0) status[mask]|=2;
}
void check_all(void) {
    for(int l=0;l<3;++l) {
        for(int a=0;a<8;++a) target[l]-=left[l][a]*f[a];
        for(int j=0;j<12;++j)
            col[j][l]=left[l][arrows[j][0]-1]-left[l][arrows[j][1]-1];
    }
    for(int i=0;i<=12;++i) {
        int *v=i==12 ? target : col[i];
        output("Q26C P",6); field(i);
        for(int j=0;j<3;++j) field(v[j]);
        finish();
    }
    for(int i=0;i<12;++i) for(int j=i+1;j<12;++j) for(int k=j+1;k<12;++k)
        basis(i,j,k);
    for(int b=1;b<4096;b*=2) for(int m=0;m<4096;++m)
        if(m&b) status[m]|=status[m-b];
    int count[4]={0,0,0,0};
    for(int start=0;start<4096;start+=128) {
        output("Q26C B",6); field(start);
        for(int i=start;i<start+128;i+=8) {
            int bits=0;
            for(int j=0;j<8;++j) {
                int v=status[i+j];
                bits|=v<<(2*j);
                ++count[v];
            }
            field(bits);
        }
        finish();
    }
    output("Q26C N",6);
    for(int i=0;i<4;++i) field(count[i]);
    finish();
    if(status[0] || status[511]!=2 || status[4095]!=3) ++errors;
    output(errors ? "Q26C fail 1\n" : "Q26C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
