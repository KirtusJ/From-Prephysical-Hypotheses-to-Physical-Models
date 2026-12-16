/* U38. Finite E8, root action, pushforward and wall tests. */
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

/* All roots doubled. Multiplicities by the signed tensor trace. */
enum {NR=240};
typedef struct {
    int x[8], d[4], highest, neutral, w, q, g, m, opp;
} Root;
static Root r[NR];
static int n, table[NR][NR];
static const int v[5][4]={
    {-1,-1,0,2},{-1,-1,2,0},{0,1,-1,0},{0,1,0,-1},{2,0,-1,-1}
};
static const int h[8]={1,1,-1,-1,-1,-1,-1,-1};
static const int g[8]={-1,-1,-1,-1,2,-2,0,0};
static const int qa[8]={-1,-1,-1,-1,-1,-5,3,3};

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
static int H1(const int *d,int k) {
    int t=ambient(d,2,k,2),u=ambient(d,2,k,0);
    if(ambient(d,1,k,2))errors++;
    if(t&&u) {
        if(d[0]!=d[1]||d[2]!=d[3]||d[0]!=-d[2]||d[0]*d[0]!=4)errors++;
        return k; /* Stipulated rank eight and eta kernel. */
    }
    return ambient(d,1,k,0)+t;
}
static void collect(void) {
    int a[8]={1,1,1,1,1,-1,-1,1};
    for(int l=0;l<8;l++)for(int j=0;j<l;j++)for(int k=0;k<4;k++) {
        r[n].x[l]=k&1?2:-2;
        r[n].x[j]=k&2?2:-2;
        n++;
    }
    for(int k=0;k<256;k++)if(!(bits(k)&1)) {
        for(int i=0;i<8;i++)r[n].x[i]=(k>>i)&1?-1:1;
        n++;
    }
    int count=0,alt=0,parallel=0,zero=0,cm=0,hm=0,ct=0,ht=0,tmp=0;
    int highest=0,up=0,down=0;
    if(n!=NR)errors++;
    for(int i=0;i<n;i++) {
        Root *e=r+i;
        int *x=e->x,*d=e->d,nonzero=0;
        for(int j=0;j<4;j++) {
            for(int k=0;k<5;k++)d[j]+=x[k]*v[k][j];
            if(d[j]%2)errors++;
            d[j]/=2;
            nonzero|=d[j]!=0;
        }
        e->w=((x[6]+x[7])/2)&1;
        e->q=dot(x,qa)/2;
        e->g=dot(x,g)/2;
        e->m=H1(d,e->w);
        if(!nonzero) {zero++;parallel+=!e->w;}
        count+=e->m; alt+=H1(d,0);
        if(!dot(x,a)&&x[6]==x[7]) {
            if(!x[7]) {cm++;hm+=e->m;}
            if(!e->q) {
                ct++;ht+=e->m;tmp+=H1(d,0);
                e->neutral=1;
                if(e->g>0&&e->m)errors++;
            }
        }
        if(dot(x,a)==4&&x[6]==x[7]) {
            e->highest=1; highest++;
            up+=e->q==4; down+=e->q==-2;
        }
    }
    LABEL("U38 roots");
    field(n);field(count);field(alt);field(parallel);field(zero);
    field(cm);field(hm);field(ct);field(ht);field(tmp);
    field(highest);field(up);field(down);finish();
    for(int i=0;i<n;i++)for(int j=0;j<n;j++) {
        int p=dot(r[i].x,r[j].x);
        if(p==-8)r[i].opp=j;
        table[i][j]=-1;
        if(p!=-4)continue;
        for(int k=0;k<n;k++) {
            int l=0;
            while(l<8&&r[k].x[l]==r[i].x[l]+r[j].x[l])l++;
            if(l==8) {table[i][j]=k;break;}
        }
        if(table[i][j]<0)errors++;
    }
}

static int use[3][NR];
static int countclose(int *s) {
    int changed=1;
    while(changed) {
        changed=0;
        for(int i=0;i<n;i++)if(s[i])for(int j=0;j<i;j++)if(s[j]) {
            int k=table[i][j];
            if(k>=0&&!s[k]) {s[k]=1;changed=1;}
        }
    }
    int t=0;
    for(int i=0;i<n;i++)t+=s[i];
    return t;
}
static int connections(int *s,int q) {
    int total=0;
    for(int i=0;i<n;i++)if(r[i].highest&&r[i].q==q&&r[i].m) {
        int seen[NR];
        for(int j=0;j<n;j++)seen[j]=0;
        seen[i]=1;
        int change=1;
        while(change) {
            change=0;
            for(int j=0;j<n;j++)if(seen[j])for(int k=0;k<n;k++)if(s[k]) {
                int l=table[j][k];
                if(l>=0&&!seen[l]) {
                    if(!r[l].highest||r[l].q!=q)errors++;
                    seen[l]=1;change=1;
                }
            }
        }
        for(int j=0;j<n;j++)if(seen[j])total+=r[r[j].opp].m;
    }
    return total;
}
static void paths(void) {
    for(int i=0;i<n;i++)if(r[i].neutral&&r[i].m) {
        int p=dot(r[i].x,h);
        use[0][i]=1;
        use[2][i]=p*p==64;
        use[1][i]=use[2][i]||!r[i].x[7];
    }
    LABEL("U38 coupling");
    field(countclose(use[0]));field(countclose(use[1]));
    for(int q=4;q>=-2;q-=6)
        for(int i=0;i<3;i++)field(connections(use[i],q));
    finish();
}

static int component[NR];
static void tensor(void) {
    int sizes[4]={0,0,0,0},edges[2][2]={{0,0},{0,0}};
    for(int i=0;i<n;i++) {
        if(use[0][i]&&!r[i].g)sizes[0]++;
        if(use[0][i]&&r[i].g==-3)sizes[1]++;
        if(r[i].highest&&r[i].q==-2) {
            sizes[2]+=r[i].g==1;
            sizes[3]+=r[i].g==-2;
        }
        /* Identify each fundamental block by the line of its H1 generator. */
        if(use[0][i]&&r[i].g==-3&&r[i].m)component[i]=r[i].x[3]?1:2;
        if(r[i].highest&&r[i].q==-2&&r[i].g==1&&r[i].m)
            component[i]=r[i].x[0]<0?3:4;
    }
    for(int i=0;i<n;i++)if(component[i])
        for(int j=0;j<n;j++)if(use[0][j]&&!r[j].g) {
            int k=table[i][j];
            if(k>=0) {
                if(component[k]&&component[k]!=component[i])errors++;
                component[k]=component[i];
            }
        }
    for(int i=0;i<n;i++)if(component[i]&&component[i]<=2)
        for(int j=0;j<n;j++)if(component[j]>=3&&table[i][j]>=0) {
            edges[component[i]-1][component[j]-3]++;
            if(r[table[i][j]].g!=-2)errors++;
        }
    LABEL("U38 factor");
    for(int i=0;i<4;i++)field(sizes[i]);
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)field(edges[i][j]);
    finish();
}

/* Tensor-product Bott dimensions, with the y factor removed. */
static int dim3(const int *x,const int *y,int mul,int j) {
    int t=1,k=0;
    for(int i=0;i<3;i++) {
        int a=x[i]+mul*y[i];
        if(a<0)k++;
        t*=a<0?-1-a:a+1;
    }
    return k==j?t:0;
}
static void project(void) {
    int p[4][3],m[3],q[3],t[3];
    for(int i=0;i<3;i++) {
        int k=i?i+1:0;
        m[i]=-v[4][k];q[i]=-v[0][k]-v[3][k];
        for(int j=0;j<4;j++) {
            int s=(j==0||j==3)?1:-1;
            p[j][i]=s*v[3-j][k]+(s*v[3-j][1]<0?-2:0);
        }
        t[i]=m[i]+q[i];
    }
    LABEL("U38 project");
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)
        if(dim3(p[j],p[i],-1,1))field(4*dim3(p[j],p[i],-1,1));
    for(int l=0;l<2;l++) {
        int k=0;
        for(int i=0;i<4;i++) {
            k+=2*dim3(p[i],l?m:q,1,1);
            if(dim3(p[i],l?m:q,1,2))errors++;
        }
        field(k);
    }
    int e[3]={0,-2,0};
    for(int i=0;i<3;i++) {
        e[0]=i==2?-1:i;
        field(dim3(t,e,2,2));
    }
    finish();
}

static void polar(void) {
    /* Re-solve from the receiving vertex sums, then visit all cuts. */
    int supports=0,good=0,bad=0,cuts=0;
    for(int a=0;a<6561;a++) {
        int t=a,w[5],f[4],negative=0,s=0;
        for(int j=0;j<5;j++)w[j]=0;
        for(int i=0;i<4;i++) {
            int d=t%9-4;
            for(int j=0;j<5;j++)w[j]+=v[j][i]*d;
            t/=9;
        }
        f[0]=-w[1]-w[2]-w[3]-w[4]; f[1]=-w[0]-w[2]-w[3]-w[4];
        f[2]=w[0]+w[3]+w[4]; f[3]=w[1]+w[2]+w[4];
        for(int j=0;j<4;j++) {
            if(f[j]<0)negative=1;
            if(f[j])s|=1<<j;
        }
        if(negative) {bad++;continue;}
        good++;supports|=1<<s;
        for(int m=1;m<31;m++) {
            if(f[0]&&(m&1)&&!(m&8))continue;
            if(f[1]&&(m&2)&&!(m&4))continue;
            if(f[2]&&(m&16)&&!(m&4))continue;
            if(f[3]&&(m&16)&&!(m&8))continue;
            int mu=0;
            for(int j=0;j<5;j++)if((m>>j)&1)mu+=w[j];
            if(mu>0)errors++;
            cuts+=mu<0;
        }
    }
    LABEL("U38 polar");
    field(good);field(bad);field(bits(supports));field(supports);field(cuts);finish();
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
static int yval(int i) { return (i==2)-(i==6); }
static void transverse(void) {
    LABEL("U38 transverse");
    int derivative=0,square=0;
    for(int t=0;t<2;t++) {
        for(int i=0;i<9;i++)for(int j=0;j<9;j++) {
            int d=yval(i)*yval(j);
            mat[i][j]=2*(i==j)+(t-1)*d;
            if(t)derivative+=d*d;
        }
        field(rank101(9,9));
    }
    for(int p=0;p<2;p++)for(int q=0;q<2;q++)square+=(1-2*q)*yval(3*(p+q)+2-p-q);
    field(derivative);field(square);
    for(int l=0;l<3;l++) {
        int t=0;
        for(int x=0;x<2;x++)for(int z=0;z<2;z++) {
            int s=0;
            for(int p=0;p<2;p++) {
                int j=p?2-l:l;
                if(((1+p+j)&1)==z)s+=(1-2*p)*yval(3*(x+p)+j);
            }
            t+=s*s;
        }
        field(t);
    }
    int m=0;
    for(int i=0;i<n;i++)if(r[i].m&&r[i].neutral&&
        (!r[i].x[7]||dot(r[i].x,h)==8)) {
        if(m>=9) {errors++;continue;}
        for(int j=0;j<8;j++)mat[m][j]=r[i].x[j];
        m++;
    }
    if(m!=5)errors++;
    field(rank101(m,8));finish();
}
void check_all(void) {
    collect(); paths(); tensor(); project(); polar(); transverse();
    output(errors?"U38 fail 1\n":"U38 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
