/* U44. Projected D equations for the U34 supports. */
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

/* Exact inverse on each real root span via Gram cofactors. */
static int gram[5][5],adj[5][8],mass[5],resp[5][5][4];
static int minor(int rows,int cols) {
    if(!rows)return 1;
    int l=0,t=0,sg=1;
    while(!(rows&(1<<l)))l++;
    for(int j=0;j<5;j++)if(cols&(1<<j)) {
        t+=sg*gram[l][j]*minor(rows^(1<<l),cols^(1<<j));
        sg=-sg;
    }
    return t;
}
static int project(int i,int m,const int *x) {
    int full=1;
    for(int l=0;l<8;l++) {
        int s=mass[i]*x[l];
        for(int j=0;j<m;j++)s-=k[i][j][l]*dot(adj[j],x);
        if(s)full=0;
    }
    return full;
}
static void prepare(int i) {
    int m=4+(i==4),mask=(1<<m)-1;
    for(int j=0;j<m;j++)for(int h=0;h<m;h++)gram[j][h]=dot(k[i][j],k[i][h]);
    mass[i]=minor(mask,mask);
    if(mass[i]<=0) {errors++;return;}
    for(int j=0;j<m;j++) {
        for(int a=0;a<8;a++)adj[j][a]=0;
        for(int h=0;h<m;h++) {
            int u=minor(mask^(1<<j),mask^(1<<h))*(((j+h)&1)?-1:1);
            for(int a=0;a<8;a++)adj[j][a]+=u*k[i][h][a];
        }
        int active=0,deg[4];
        for(int h=0;h<n;h++)if(dot(k[i][j],r[h])==8)active++;
        for(int l=0;l<4;l++) {
            deg[l]=dot(k[i][j],d[i][l])/2;
            resp[i][j][l]=-2*dot(adj[j],d[i][l]);
        }
        if(active!=1||!ambient(deg,1,(dot(twist[i],k[i][j])/2)&1,0))errors++;
    }
    int zero=0,parallel=0,remain=0,mist=0,in=0;
    for(int l=0;l<n;l++) {
        int z=1;
        for(int j=0;j<4;j++)if(dot(d[i][j],r[l]))z=0;
        if(!z)continue;
        zero++;
        if(project(i,m,r[l]))mist++;
        if((dot(twist[i],r[l])/2)&1)continue;
        parallel++;
        int survive=1;
        for(int j=0;j<m;j++)if(dot(k[i][j],r[l])==-4)survive=0;
        if(survive) {
            remain++;
            for(int j=0;j<m;j++)if(dot(k[i][j],r[l]))errors++;
        }
    }
    for(int l=0;l<4;l++)in|=project(i,m,d[i][l])<<l;
    if(!(in&(1<<(i<3?2:1))))errors++;
    LABEL("U44 support");field(i);field(m);field(mass[i]>>(2*m));
    field(zero);field(parallel);field(mist);field(remain);field(in);finish();
}

static int solve(int i,const int *x,int shift,int *w) {
    int m=4+(i==4),z[4];
    for(int j=0;j<4;j++)z[j]=x[j]+(j==(i<3?2:1)?shift:0);
    for(int j=0;j<m;j++) {
        w[j]=0;
        for(int l=0;l<4;l++)w[j]+=resp[i][j][l]*z[l];
    }
    for(int a=0;a<8;a++) {
        int s=0;
        for(int l=0;l<4;l++)s+=2*mass[i]*d[i][l][a]*z[l];
        for(int j=0;j<m;j++)s+=k[i][j][a]*w[j];
        if(s)return -1;
    }
    int strict=1;
    for(int j=0;j<m;j++) {
        if(w[j]<0)return 0;
        if(!w[j])strict=0;
    }
    return 1+strict;
}
static void grid(int v,int h) {
    int n0=0,n1=0,n2=0,n3=0,sumv=0,sumh=0,m=4+(h==4);
    for(int a=0;a<4;a++)for(int b=0;b<4;b++)
    for(int i=-5;i<=5;i++)for(int j=-5;j<=5;j++)for(int l=-5;l<=5;l++) {
        int x[4]={i,j,l,0},f[5],g[5];
        int z=solve(v,x,a,f),y=solve(h,x,-b,g);
        if(z<0||y<0)n0++;
        else if(!z||!y)n1++;
        else if(z==1||y==1)n2++;
        else {
            n3++;
            for(int p=0;p<4;p++)sumv+=f[p]/mass[v];
            for(int p=0;p<m;p++)sumh+=g[p]/mass[h];
        }
    }
    LABEL("U44 grid");field(v);field(h);field(n0);field(n1);field(n2);field(n3);
    field(sumv);field(sumh);finish();
}

static void exact(int v,int h) {
    int x[4]={0,0,-1,0},z[4]={0,0,0,0},tmp[5];
    if(v==3) {x[0]=1;x[1]=-2;x[2]=0;}
    int f[5],g[5],y[5],w[5],m=4+(h==4),N=0,K=0;
    if(solve(v,x,0,f)!=2||solve(h,x,0,g)!=2)errors++;
    solve(v,z,1,y);solve(h,z,-1,w);
    for(int i=0;i<4;i++){f[i]/=mass[v];y[i]/=mass[v];N+=f[i];K+=y[i];}
    for(int i=0;i<m;i++){g[i]/=mass[h];w[i]/=mass[h];N+=g[i];K+=w[i];}
    int den=4096-4*N,flat=0,mixed=0,limit=0,off=0;
    for(int L=0;L<=5;L++) {
        int num=4096+K*L,total=0,good=1,leading=1;
        for(int i=0;i<4;i++) {
            int t=4*num*f[i]+L*den*y[i];
            if(t<=0)good=0;
            if(4*f[i]+L*y[i]<=0)leading=0;
            total+=t;
            if(i==0&&L==4)limit=t;
        }
        for(int i=0;i<m;i++) {
            int t=4*num*g[i]+L*den*w[i];
            if(t<=0)good=0;
            if(4*g[i]+L*w[i]<=0)leading=0;
            total+=t;
        }
        if(total!=4096*(num-den))errors++;
        flat|=leading<<L;mixed|=good<<L;
        z[v==3?2:0]=1;
        if(solve(h,z,-L,tmp)==-1)off++;
        z[v==3?2:0]=0;
    }
    LABEL("U44 exact");field(v);field(h);field(N);field(K);field(den);
    field(flat);field(mixed);field(limit);field(off);finish();
}
static int test(int u) {
    int t[3],ok=0;
    for(int i=0;i<3;i++){t[i]=u%3-1;u/=3;}
    if(!t[0]&&!t[1]&&!t[2])return -1;
    for(int x=0;x<2;x++)for(int z=0;z<2;z++) {
        int s=0;
        for(int p=0;p<2;p++)for(int j=0;j<3;j++)
            if(((1+p+j)&1)==z)
                s+=((x+p==0&&j==2)-(x+p==2&&j==0))*(1-2*p)*t[p?2-j:j];
        ok+=s*s;
    }
    return ok;
}
static void weak(void) {
    int good=0,fail=0,total=0;
    for(int i=0;i<27;i++)for(int j=0;j<27;j++) {
        int p=test(i),q=test(j);
        if(p<0||q<0)continue;
        if(p||q)fail++;else good++;
        total+=p+q;
    }
    LABEL("U44 weak");field(good);field(fail);field(total);finish();
}
void check_all(void) {
    collect();
    for(int i=0;i<5;i++)prepare(i);
    grid(0,1);grid(0,2);grid(3,4);
    exact(0,1);exact(0,2);exact(3,4);
    weak();
    output(errors?"U44 fail 1\n":"U44 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
