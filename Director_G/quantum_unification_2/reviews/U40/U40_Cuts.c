/* U40. Neutral cuts, projected charges, ambient and HYM checks. */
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


#define LABEL(s) output(s,sizeof(s)-1)

/* Columns in the two E8 factors. Wilson vector is on swap. */
static const int d[5][4][8]={
    {{-1,-1,0,0,2},{-1,0,0,2,-1},{0,1,1,-1,-1},{2,0,-1,-1,0}},
    {{0,0,1,1,2},{0,1,0,1,-2},{-1,1,-1,-2,1},{1,-2,0,0,-1}},
    {{0,0,1,1,2},{0,1,0,1,-2},{-1,1,-1,-2,1},{1,-2,0,0,-1}},
    {{-1,-1,0,0,2},{-1,-1,1,1,0},{0,2,-1,0,-1},{2,0,0,-1,-1}},
    {{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}}
};
static const int twist[5][8]={
    {0,0,0,0,0,0,1,1},{0,0,0,0,0,1,-1,0},{0,1,-1,1,0,-1,1,1},
    {0,0,0,0,0,0,1,1},{0,0,0,0,0,1,-1,0}
};
/* Directed U34 entries in doubled root coordinates. */
static const int k[5][5][8]={
    {{-2,2},{-2,0,2},{0,0,0,-2,2},{2,0,0,0,-2}},
    {{-2,2},{1,-1,-1,-1,-1,-1,1,-1},{1,-1,-1,-1,1,1,-1,1},{1,-1,1,-1,1,-1,1,-1}},
    {{-2,2},{0,0,-2,0,-2},{1,-1,-1,-1,1,1,1,-1},{1,-1,1,-1,1,-1,-1,1}},
    {{-2,0,0,2},{0,-2,2},{0,0,2,0,-2},{0,0,0,2,-2}},
    {{-2,0,0,0,-2},{-1,-1,-1,-1,-1,-1,1,1},{1,-1,-1,-1,-1,1,-1,-1},
     {1,1,-1,-1,1,1,1,1},{1,1,1,1,-1,-1,-1,-1}}
};
static int q[5][8];
static int r[240][8],n;
static int bits(int x) {
    int t=0;
    while (x>0) { t+=x&1; x>>=1; }
    return t;
}
static int dot(const int *a,const int *b) {
    int out=0;
    for(int i=0;i<8;i++)out+=a[i]*b[i];
    return out;
}
static int ambient(const int *x,int j,int k,int s) {
    int t=0,all=1,p=1;
    for(int i=0;i<4;i++) {
        int y=x[i]-s;
        if(y<0)t++;
        p*=y<0?-y-1:y+1;
        if(y&1)all=0;
    }
    if(t!=j)return 0;
    p+=all*(k?-1:3)*(j&1?-1:1);
    if(p%4||p<0)errors++;
    return p/4;
}
static void collect(void) {
    for(int l=0;l<8;l++)for(int j=0;j<l;j++)for(int k=0;k<4;k++) {
        r[n][l]=k&1?2:-2;
        r[n][j]=k&2?2:-2;
        n++;
    }
    for(int k=0;k<256;k++)if(!(bits(k)&1)) {
        for(int i=0;i<8;i++)r[n][i]=(k>>i)&1?-1:1;
        n++;
    }
    if(n!=240)errors++;
}
static int mat[9][9];
static int rank101(int m,int ncol) {
    int i=0;
    for(int j=0;j<ncol&&i<m;j++) {
        int k=i;
        while(k<m&&mat[k][j]%101==0)k++;
        if(k==m)continue;
        for(int l=j;l<ncol;l++) {
            int b=mat[k][l];
            mat[k][l]=mat[i][l];mat[i][l]=b;
        }
        for(k=i+1;k<m;k++) {
            int a=mat[k][j],b=mat[i][j];
            for(int l=j;l<ncol;l++)mat[k][l]=(b*mat[k][l]-a*mat[i][l])%101;
        }
        i++;
    }
    return i;
}

static int block(int t,int extra) {
    int m=4+(t==4);
    for(int i=0;i<m;i++)for(int j=0;j<8;j++)mat[i][j]=k[t][i][j];
    if(extra==1)for(int j=0;j<8;j++)mat[m][j]=q[t][j];
    if(extra==4)for(int i=0;i<4;i++)for(int j=0;j<8;j++)mat[m+i][j]=d[t][i][j];
    return rank101(m+extra,8);
}
static void census(int t) {
    int am[5]={8,0,0,0,0},h1=0,ambiguous=0,survive=0,m=4+(t==4);
    for(int l=0;l<n;l++) {
        const int *b=r[l];
        int w=(dot(twist[t],b)/2)&1,deg[4],z=1;
        for(int i=0;i<4;i++) {
            int u=dot(d[t][i],b);
            if(u%2)errors++;
            deg[i]=u/2;
            if(u)z=0;
        }
        for(int i=0;i<=4;i++)am[i]+=ambient(deg,i,w,0);
        if(ambient(deg,1,w,2))errors++;
        int a=ambient(deg,2,w,0),c=ambient(deg,2,w,2);
        int h=ambient(deg,1,w,0)+c;
        if(a&&c) {
            int ok=1;
            for(int i=0;i<4;i++)ok&=deg[i]*deg[i]==4;
            if(!ok)errors++;
            if(t==3)h=w;
            else {
                if(t==0||w)errors++;
                ambiguous++;h=0;
            }
        }
        h1+=h;
        for(int i=0;i<8;i++)q[t][i]+=b[i]*h;
        if(z&&!w) {
            int keep=1;
            for(int i=0;i<m;i++)if(dot(b,k[t][i])==-4)keep=0;
            if(keep) {
                for(int i=0;i<m;i++)if(dot(b,k[t][i]))errors++;
                survive++;
            }
        }
    }
    for(int i=0;i<8;i++) {
        if(q[t][i]%3)errors++;
        q[t][i]/=3; /* roots doubled, mixed anomaly 3q/2 */
    }
    if(am[3]||am[4]||block(t,0)!=m||block(t,1)!=m)errors++;
    LABEL("U40 census");field(t);
    for(int i=0;i<3;i++)field(am[i]);
    field(h1);field(ambiguous);field(dot(q[t],q[t]));field(survive);
    field(8-m+survive);field(block(t,4)-m);finish();
}
static void projection(int v,int h) {
    int p[4];
    for(int i=0;i<4;i++) {
        for(int j=0;j<4;j++)
            if(dot(d[v][i],d[v][j])+dot(d[h][i],d[h][j])!=16*(i==j)-4)errors++;
        p[i]=dot(q[v],d[v][i])+dot(q[h],d[h][i]);
    }
    int raw=dot(q[v],q[v])+dot(q[h],q[h]),loss=0;
    LABEL("U40 projection");field(v);field(h);field(raw);
    for(int i=0;i<4;i++) {field(p[i]);loss+=p[i]*p[i];}
    if(loss%16)errors++;
    field(raw-loss/16);finish();
}
static int sgn(int x,int y) { return (x==0&&y==2)-(x==2&&y==0); }
static int triv(int i,int a,int b) {
    return i==0?(a==b&&a!=1):i==1?(a+b==2&&a!=1):a*b==1;
}
static void flatten(void) {
    LABEL("U40 flatten");
    for(int m=0;m<3;m++) {
        int w[3][3]={{0}};
        for(int a=0;a<3;a++)for(int b=0;b<3;b++)
        for(int c=0;c<3;c++)for(int e=0;e<3;e++) {
            int x=2*(a==c&&b==e)-sgn(a,b)*sgn(c,e);
            int j=m==0?b:m==1?c:e, l=m==0?c:b,r0=m==2?c:e;
            mat[a*3+j][l*3+r0]=x;
            for(int p=0;p<3;p++)for(int r1=0;r1<3;r1++)
                w[p][r1]+=x*triv(p,a,j)*triv(r1,l,r0);
        }
        field(rank101(9,9));
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)mat[i][j]=w[i][j];
        field(rank101(3,3));
    }
    finish();
}

static int fact(int n0) {int p=1;for(int i=2;i<=n0;i++)p*=i;return p;}
static void cuts(void) {
    int f[3],p[3];
    LABEL("U40 cuts");
    for(int l=0;l<=2;l++) {
        f[l]=fact(2+l)*fact(2-l)*60/fact(5);
        int a=fact(3+l)*fact(3-l),b=fact(8)/fact(4+l)/fact(4-l);
        long long s=12600LL*a*a*b,u=fact(7);u*=u;
        if(s%u)errors++;
        p[l]=(int)(s/u);
        field(f[l]);field(p[l]);
    }
    field((f[0]+f[1])/5);field((f[1]+f[2])/5);
    field(p[0]+p[1]);field(p[1]+p[2]);field(3*(p[0]+p[1])-(p[1]+p[2]));finish();
    /* t8 on a single skew matrix, with and without primitivity. */
    LABEL("U40 quartic");
    int tests=0,max=0;
    for(int a=-3;a<=3;a++)for(int b=-3;b<=3;b++)for(int c=-3;c<=3;c++) {
        int t=a+b+c,e=a*b+a*c+b*c,y=a*a+b*b+c*c;
        int z=2*(a*a*a*a+b*b*b*b+c*c*c*c)-y*y;
        if(z!=t*(t*t*t-4*t*e+8*a*b*c))errors++;
        if(!t) { tests++;if(z)errors++; }
        if(z>max)max=z;
    }
    field(tests);field(max);finish();
}
void check_all(void) {
    collect();for(int i=0;i<5;i++)census(i);
    projection(0,1);projection(0,2);projection(3,4);
    flatten();cuts();
    output(errors?"U40 fail 1\n":"U40 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
