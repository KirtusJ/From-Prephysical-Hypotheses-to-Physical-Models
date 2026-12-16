/* U45. Positive extensions of two opposite-root pairs. */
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

/* Flux columns and doubled roots, in integral orthonormal coordinates. */
static const int flux[2][4][8]={
    {{-1,-1,0,0,2},{-1,-1,1,1,0},{0,2,-1,0,-1},{2,0,0,-1,-1}},
    {{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}}
};
static const int twist[2][8]={{0,0,0,0,0,0,1,1},{0,0,0,0,0,1,-1}};
static const int grade[2][8]={{5,0,2,2,1},{-2,0,-1,1,1,-1}};
static const int vis[4][8]={
    {0,0,2,0,-2},{0,0,0,2,-2},{1,1,-1,-1,1,1,1,1},{1,1,-1,-1,-1,-1,-1,-1}
};
static const int hid[9][8]={
    {-2,0,0,0,-2},{0,-2,0,0,2},
    {-1,-1,1,-1,1,-1,-1,-1},{1,1,-1,1,1,-1,-1,-1},{-1,-1,1,1,1,1,1,1},
    {-1,-1,1,-1,1,-1,1,1},{1,1,-1,1,1,-1,1,1},{-1,-1,1,1,1,1,-1,-1},
    {0,0,2,2}
};
static const int q[8]={-1,-1,-1,-1,-1,-5,3,3};
static const int mix[2][8]={{1,-1},{0,0,-1,1}};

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

/* Rank via triangular reduction modulo 101; the host uses rational arithmetic. */
static int a[8][8];
static int pivot(const int *v) {
    int b[8];
    for(int j=0;j<8;j++)b[j]=v[j];
    for(int j=0;j<8;j++)if(b[j]) {
        int c=b[j];
        if(!a[j][j]) {
            for(int k=j;k<8;k++)a[j][k]=b[k];
            return 1;
        }
        for(int k=j;k<8;k++)b[k]=(a[j][j]*b[k]-c*a[j][k])%101;
    }
    return 0;
}
static int index_of(const int *w) {
    for(int i=0;i<n;i++)if(dot(w,r[i])==8)return i;
    errors++;return 0;
}
static int roots[240],m;
static void insert(const int *w) {
    int j=index_of(w);
    for(int i=0;i<m;i++)if(roots[i]==j)return;
    if(m==240){errors++;return;}
    roots[m++]=j;
}
static int obstruction(int k, const int *v) {
    int d[4];
    for(int l=0;l<4;l++)d[l]=dot(v,flux[k][l])/2;
    int p=(dot(v,twist[k])/2)&1;
    return ambient(d,2,p,0)+ambient(d,3,p,2);
}
/* All positive-height weights, with the two height-zero roots removed. */
static void test(int testid) {
    int k=testid!=0,u=k?8:3,w[8],count=0,tangent=0,rank=0;
    const int (*s)[8]=k?hid:vis;
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)a[i][j]=0;
    m=0;
    for(int i=0;i<=u;i++) {
        if(k&&i>=2&&i<8&&!(testid&(1<<((i-2)/3))))continue;
        if(dot(s[i],grade[k])!=2*(i<u))errors++;
        if(!k&&dot(s[i],q))errors++;
        rank+=pivot(s[i]);
        insert(s[i]);
        if(i<u) {
            for(int j=0;j<8;j++)w[j]=-s[i][j];
            int t=obstruction(k,w);
            if(!t)errors++;
            tangent+=t; count++;
        }
    }
    for(int i=0;i<8;i++)w[i]=-s[u][i];
    insert(w);
    for(int j=0;j<m;j++)for(int i=0;i<j;i++) {
        const int *x=r[roots[i]],*y=r[roots[j]];
        if(dot(x,y)!=-4)continue;
        for(int k1=0;k1<8;k1++)w[k1]=x[k1]+y[k1];
        insert(w);
    }
    int total=0,high=0,mask=0;
    for(int j=0;j<m;j++) {
        const int *x=r[roots[j]];
        if(dot(x,s[u])==8||dot(x,s[u])==-8)continue;
        int z=dot(x,grade[k])/2;
        int h=obstruction(k,x);
        if(z<=0||z>6)errors++;
        if(z>high)high=z;
        total+=h;
        if(h) {
            int t=dot(x,hid[8]);
            if(!k)errors++;
            if(h==3&&x[0]==-2&&x[2]==-2&&z==3&&t==-4)mask|=4;
            else if(h==1&&z==1&&t==-4)mask|=(x[6]==1?1:2);
            else errors++;
        }
    }
    int par=0,inside=0,keep=0;
    for(int j=0;j<n;j++) {
        int z=1;
        for(int i=0;i<4;i++)if(dot(r[j],flux[k][i]))z=0;
        if(!z||dot(r[j],twist[k])%4)continue;
        par++;
        int moved=0;
        for(int l=0;l<m;l++)if(dot(r[j],r[roots[l]]))moved=1;
        keep+=!moved;
        for(int l=0;l<8;l++)w[l]=r[j][l];
        for(int l=0;l<8;l++)if(w[l]&&a[l][l]){
            int d=w[l];
            for(int b=l;b<8;b++)w[b]=(a[l][l]*w[b]-d*a[l][b])%101;
        }
        inside+=!dot(w,w);
    }
    int ax=0;
    for(int l=0;l<4;l++)ax+=pivot(flux[k][l]);
    LABEL("U45 roots");field(testid);field(count);field(tangent);field(rank);
    field(m);field(high);field(mask);field(total);field(par);field(inside);field(keep);field(ax);finish();
}
/* Project the three target weights off h. A multiset of positive inputs must
   have the target height and its residual must be an integral multiple of h. */
static int words(int level,int lo,int *w,int tag,int *code) {
    if(level==0) {
        int j=w[2]/2;
        for(int a1=0;a1<8;a1++)if(j*hid[8][a1]!=w[a1])return 0;
        if(j!=-1)errors++;
        *code+=tag;
        return 1;
    }
    int total=0;
    for(int i=lo;i<8;i++) {
        int t[8];
        for(int l=0;l<8;l++)t[l]=w[l]-hid[i][l];
        total+=words(level-1,i,t,10*tag+i+1,code);
    }
    return total;
}
static void wordtest(void) {
    for(int i=0;i<3;i++) {
        int t[8]={-2,0,-2},code=0;
        if(i<2)for(int j=0;j<8;j++)t[j]=hid[4+3*i][j]-hid[8][j];
        if(index_of(t)<0)errors++;
        int h=dot(t,grade[1])/2;
        if(h<1||h>3){errors++;return;}
        int u=words(h,0,t,0,&code);
        LABEL("U45 words");field(i);field(h);field(obstruction(1,t));field(u);field(code);finish();
    }
}
/* p, e0, e1, a4=4a and b4=4b. Tests are in doubled Cartan coordinates. */
static void numeric(void) {
    int total=0,strict=0,off=0,unbalanced=0,ws=0;
    for(int p=1;p<=3;p++)for(int u=0;u<=3;u++)for(int v=0;v<=3;v++)
    for(int a4=0;a4<=3;a4++)for(int b4=0;b4<=3;b4++) {
        int z=p+u+v+b4,l=p+z+a4;
        int x[4]={p,p,l,l},y[9]={p,p,u,u,2*u,v,v,2*v,0};
        int count=0,tr=0;
        for(int d=0;d<8;d++) {
            int b=2*(p*flux[0][0][d]+(z+a4)*flux[0][1][d]);
            int c=2*(p*flux[1][0][d]+(z-b4)*flux[1][1][d]);
            for(int j=0;j<4;j++)b+=x[j]*vis[j][d];
            for(int j=0;j<9;j++)c+=y[j]*hid[j][d];
            if(b||c)errors++;
            if(b-l*vis[3][d])count++;
            if(c+2*flux[1][2][d])tr++;
        }
        ws+=l; total++;strict+=(u+v>0);
        unbalanced+=(count>0);off+=(tr>0);
    }
    LABEL("U45 moments");field(total);field(strict);field(ws);field(unbalanced);field(off);finish();
}
/* Adverse hidden support h,-h,r,s. Count a mixed current missed by a
   visible-only check. Also check how every extra triple breaks this choice. */
static void bad(void) {
    int z=0,post=0;
    for(int i=0;i<4;i++) {
        int v=dot(mix[0],flux[0][i]),u=dot(mix[1],flux[1][i]);
        if(v+u || (i==1 && v-u))errors++;
        if(v)z++;
        if(dot(q,flux[0][i])||dot(mix[0],vis[i]))errors++;
    }
    for(int i=0;i<9;i++)if(dot(mix[1],hid[i])) {
        if(i<2||i==8)errors++;
        post++;
    }
    LABEL("U45 mixed");field(z);field(post);finish();
}
/* When one fraction tends to zero the lost direction must be rescaled. */
static void missing(void) {
    int w[8]={0};
    for(int i=0;i<2;i++) {
        w[5]=-2;w[6]=w[7]=1-2*i;
        int bal=0,quad=0,active=0;
        for(int k=0;k<9;k++) {
            int f=dot(w,hid[k])/2;
            int near=k>=2&&k<8&&(k-2)/3==1-i;
            if(near!=(f!=0))errors++;
            int weight=(k==4||k==7)?2:1;
            bal+=weight*f;quad+=2*weight*f*f;active+=f!=0;
            if(k<4&&dot(w,flux[1][k]))errors++;
        }
        LABEL("U45 lost");field(i);field(dot(w,w));field(active);field(bal);field(quad);finish();
    }
}
void check_all(void) {
    collect();
    test(0);test(1);test(2);test(3);
    wordtest(); numeric(); bad(); missing();
    output(errors?"U45 fail 1\n":"U45 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
