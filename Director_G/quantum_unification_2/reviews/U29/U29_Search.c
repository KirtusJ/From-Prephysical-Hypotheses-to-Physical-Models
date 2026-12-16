/* U29. Exact six-row search and three marked root checks. */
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

enum {MAX=90, RAD=8, HEAD=17*17*17};
static int g[4],h[4],K[MAX][4],index0[MAX],m;
static int len[4],fi[4],shape[4],type[4],narrow[4],win[4],floor16;
static int test[6],head[HEAD],next0[MAX][MAX];
static int dot4(const int *x,const int *y) {
    int s=0;
    for(int i=0;i<4;i++)s+=x[i]*y[i];
    return s;
}
static int chi(const int *x) {
    int a=1,b=1;
    for(int i=0;i<4;i++) {a*=x[i]+1;b*=x[i]-1;}
    if((a-b)%4)errors++;
    return (a-b)/4;
}
static int key(int x,int y,int z) {
    if(x<-RAD||x>RAD||y<-RAD||y>RAD||z<-RAD||z>RAD)return -1;
    return (x+RAD)*289+(y+RAD)*17+z+RAD;
}
static int psd(int a,int b,int c,int d,int e,int f) {
    /* Elementary symmetric polynomials of real eigenvalues. */
    return a+d+f>=0 && a*d+a*f+d*f>=b*b+c*c+e*e &&
           a*d*f+2*b*c*e>=a*e*e+d*c*c+f*b*b;
}
static void accept(void) {
    int H[4][4],q[4];
    for(int i=0;i<4;i++)for(int j=0;j<4;j++) {
        int z=(i==j?g[i]:0)-4;
        for(int k=0;k<6;k++)z-=K[test[k]][i]*K[test[k]][j];
        H[i][j]=z;
    }
    if(!psd(H[0][0],H[0][1],H[0][2],H[1][1],H[1][2],H[2][2]))return;
    int zero=0,ones=0,neg=0;
    for(int k=0;k<6;k++) {
        int j=index0[test[k]];
        if(j==1)ones++;
        else if(j==-1)neg++;
        else if(j!=0)errors++;
        if(!dot4(K[test[k]],K[test[k]]))zero++;
    }
    if(zero>3||ones<3||ones>4||ones-neg!=3||g[3]!=16) {errors++;return;}
    len[zero]++;
    type[neg]++;
    /* Hidden c_2 - 12, with H the hidden Gram. */
    for(int i=0;i<4;i++) {
        q[i]=-12;
        for(int j=0;j<4;j++)for(int k=0;k<j;k++)
            if(j!=i&&k!=i)q[i]-=2*H[j][k];
    }
    int r[4];
    for(int i=0;i<4;i++)r[i]=dot4(H[i],q);
    int residual=16*dot4(r,q)-dot4(r,r);
    if(residual<0)errors++;
    if(!residual) {fi[zero]++;type[2+neg]++;}
    if(!zero)return;
    if(zero<3&&residual<floor16)floor16=residual;
    int no=neg==0;
    for(int i=0;i<6;i++)for(int j=0;j<i;j++) {
        int v[4];
        for(int k=0;k<4;k++)v[k]=K[test[i]][k]+K[test[j]][k];
        if(chi(v)<0)no=0;
    }
    if(!no)return;
    narrow[zero]++;
    if(residual==608)win[0]++;
    else if(residual==416)win[1]++;
    else errors++;
    /* Count Euler-chiral labels and possible up-Higgs labels. */
    for(int i=0;i<6;i++)for(int j=0;j<i;j++) {
        int a=0,b=0,c=0;
        for(int k=0;k<4;k++) {
            int v=K[test[i]][k]+K[test[j]][k];
            a+=v==2;b+=v==-2;c+=!v;
        }
        if(a==1&&b==1&&c==2)shape[0]++;
        if(a==2&&b==2)shape[1]++;
    }
}
static void ray(int a,int b,int c,int d) {
    g[0]=2*a;g[1]=2*b;g[2]=2*c;g[3]=2*d;
    for(int i=0;i<4;i++) {
        if(g[3]%g[i]||g[i]<12||g[i]>48) {errors++;return;}
        h[i]=g[3]/g[i];
    }
    if(g[1]>16||g[2]>24) {errors++;return;}
    m=0;
    for(int x=-3;x<=3;x++)for(int y=-3;y<=3;y++)for(int z=-4;z<=4;z++) {
        int w=-h[0]*x-h[1]*y-h[2]*z;
        if((x+y+z+w)%2||6*(h[0]*x*x+h[1]*y*y+h[2]*z*z+w*w)>5*g[3])continue;
        if(m==MAX) {errors++;return;}
        K[m][0]=x;K[m][1]=y;K[m][2]=z;K[m][3]=w;index0[m]=chi(K[m]);m++;
    }
    int trials=0;
    for(int i=0;i<4;i++)len[i]=fi[i]=shape[i]=type[i]=narrow[i]=win[i]=0;
    floor16=1000000;
    for(int z=0;z<m;z++) {
        test[2]=z;
        for(int i=0;i<HEAD;i++)head[i]=-1;
        for(int x=0;x<=z;x++)for(int y=x;y<=z;y++) {
            int k=key(K[x][0]+K[y][0],K[x][1]+K[y][1],K[x][2]+K[y][2]);
            if(k<0){errors++;return;}
            next0[x][y]=head[k];head[k]=x*MAX+y;
        }
        for(int i=z;i<m;i++)for(int j=i;j<m;j++)for(int w=j;w<m;w++) {
            int r[3];
            for(int t=0;t<3;t++)r[t]=-K[z][t]-K[i][t]-K[j][t]-K[w][t];
            int k=key(r[0],r[1],r[2]);
            if(k<0)continue;
            int target=3-index0[z]-index0[i]-index0[j]-index0[w];
            for(int val=head[k];val>=0;) {
                int x=val/MAX,y=val%MAX;
                val=next0[x][y];
                if(index0[x]+index0[y]!=target)continue;
                test[0]=x;test[1]=y;test[3]=i;test[4]=j;test[5]=w;
                trials++;accept();
            }
        }
    }
    LABEL("U29 ray");
    for(int i=0;i<4;i++)field(g[i]);
    field(m);field(trials);
    for(int i=0;i<4;i++)field(len[i]);
    for(int i=0;i<4;i++)field(fi[i]);
    for(int i=0;i<4;i++)field(type[i]);
    field(narrow[1]);field(narrow[0]+narrow[2]+narrow[3]);
    field(win[0]);field(win[1]);field(shape[0]);field(shape[1]);field(floor16==1000000?0:floor16);
    finish();
}
static void fractions(void) {
    int ct=0,ok=0;
    for(int a=5;a<=8;a++)for(int b=a;(a-2)*b<=6*a;b++) {
        int s=a*b-2*a-2*b;
        if(s<=0)continue;
        for(int c=b;c*s<=4*a*b;c++) {
            int r=s*c-2*a*b;
            if(r<=0||2*a*b*c%r)continue;
            int d=2*a*b*c/r;
            if(d<c)continue;
            ct++;
            if((a+b+c+d)%4)continue;
            ok++;ray(a,b,c,d);
        }
    }
    LABEL("U29 fractions");field(ct);field(ok);finish();
    if(ct!=23||ok!=3)errors++;
}
static const int V[3][5][4]={{{-1,-1,0,2},{-1,0,1,0},{0,0,1,-1},{0,2,-1,-1},{2,-1,-1,0}},{{-1,-1,0,2},{-1,-1,2,0},{0,1,-1,0},{0,1,0,-1},{2,0,-1,-1}},{{-1,-1,0,2},{-1,2,0,-1},{2,-1,0,-1}}};
static const int HC[3][4][5]={{{0,0,1,1,2},{0,1,0,1,-2},{-1,1,-1,-2,1},{1,-2,0,0,-1}},{{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}},{{1,1,2},{-2,-1,1},{2,-2,-2},{-1,2,-1}}};

/* Root coordinates are doubled. Cases A,B include Wilson lines.
   In case C count positive and negative indices only, before Wilson. */
static int root[8],counts[2][14],alternate;
static int positive(int n) {return n>0?n:0;}
static void one_root(int t,int side) {
    int L[4],*a=counts[side],p=0,n=0,z=0;
    for(int k=0;k<4;k++) {
        int s=0;
        for(int i=0;i<5;i++)s+=root[i]*(side?HC[t][k][i]:V[t][i][k]);
        if(s%2)errors++;
        L[k]=s/2;
        p+=L[k]==2;n+=L[k]==-2;z+=!L[k];
    }
    int W=side?(root[5]-root[6])/2:(root[6]+root[7])/2;
    if(alternate)W=(root[1]-root[2]+root[3]-root[5]+root[6]+root[7])/2;
    int parity=t==2?0:W%2!=0;
    int y=side?0:-(root[0]+root[1]+root[2]+root[3]+root[4]+5*root[5])/2;
    int I=chi(L);
    a[0]++;a[1]+=z==4;a[2]+=(z==4&&!parity);
    a[3]+=positive(-I);a[4]+=positive(I);
    if(t==2)return;
    int h1=positive(-I);
    if(p==1&&n==1&&z==2)h1=parity;
    if(p==2&&n==2)h1=t==1&&!side&&parity;
    a[5]+=h1;
    if(!h1)return;
    if(alternate) {
        int j=(root[5]-root[6])/2,k=(root[6]-root[7])/2,l=(root[6]+root[7])/2;
        if(j>=0&&k>=0&&l>=0) {
            if(j+k+l>1){errors++;return;}
            a[6+j+2*k+3*l]+=h1;
        }
    } else if(side) {
        int j=(root[5]-root[6])/2,k=(root[5]+root[6])/2;
        if(j>=0&&k>=0) {
            if(j>1||k>1){errors++;return;}
            a[6+j+2*k]+=h1;
        }
        if(root[7]==1)a[10]+=h1;
        if(root[7]==-1)a[11]+=h1;
    } else {
        int j=(root[0]+root[1]+root[2]+root[3]+root[4]-root[5]-root[6]+root[7])/4;
        int k=(root[6]-root[7])/2,l=(root[6]+root[7])/2;
        if(j<0||k<0||l<0)return;
        int ix=j==1&&!k&&l==1&&y==1?6:
               !j&&k==1&&!l&&y==-4?7:
               !j&&k==1&&!l&&y==2?8:
               !j&&!k&&l==1&&y==-3?9:
               !j&&!k&&l==1&&y==3?10:
               !j&&!k&&!l&&y==6?11:
               !j&&!k&&!l&&!y?12:13;
        a[ix]+=h1;
    }
}
static void model(int t) {
    for(int i=0;i<4;i++) {
        int a=0,b=0;
        for(int l=0;l<5;l++){a+=V[t][l][i];b+=HC[t][i][l];}
        if(a||b%2)errors++;
        for(int j=0;j<4;j++) {
            int g0=0;
            for(int l=0;l<5;l++)g0+=V[t][l][i]*V[t][l][j]+HC[t][i][l]*HC[t][j][l];
            if(g0!=16*(i==j)-4)errors++;
        }
    }
    for(int side=alternate;side<2;side++) {
        for(int i=0;i<14;i++)counts[side][i]=0;
        for(int i=0;i<8;i++)for(int j=0;j<i;j++)
        for(int x=-2;x<=2;x+=4)for(int y=-2;y<=2;y+=4) {
            for(int k=0;k<8;k++)root[k]=k==i?x:k==j?y:0;
            one_root(t,side);
        }
        for(int mask=0;mask<256;mask++) {
            int s=0;
            for(int k=0;k<8;k++){root[k]=2*((mask>>k)&1)-1;s+=root[k];}
            if(!(s%4))one_root(t,side);
        }
        LABEL("U29 roots");field(t);field(side+alternate);
        for(int j=0;j<(alternate?10:t==2?5:side?12:14);j++)field(counts[side][j]);
        finish();
        if(counts[side][0]!=240)errors++;
    }
}
/* Exact sample in the linear system for case B. */
static int M[9][9];
static int rank9(void) {
    int r=0,last=1;
    for(int j=0;j<9;j++) {
        int i=r;
        while(i<9&&!M[i][j])i++;
        if(i==9)continue;
        for(int l=j;l<9;l++) {
            int a=M[i][l];M[i][l]=M[r][l];M[r][l]=a;
        }
        int p=M[r][j];
        for(int k=r+1;k<9;k++)for(int l=j+1;l<9;l++) {
            int a=p*M[k][l]-M[r][l]*M[k][j];
            if(a%last)errors++;
            M[k][l]=a/last;
        }
        last=p;r++;
    }
    return r;
}
static int alt(int i) {return (i==2)-(i==6);}
static void flatten(void) {
    LABEL("U29 flatten");
    for(int t=0;t<3;t++) {
        for(int i=0;i<9;i++)for(int j=0;j<9;j++) {
            int a=i,b=j;
            if(t==1) {a=i/3*3+j/3;b=j%3*3+i%3;}
            M[i][j]=2*(a==b)-(t==2?0:alt(a)*alt(b));
        }
        field(rank9());
    }
    int c=0;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        c+=(1-2*j)*alt((i+j)*3+2-i-j);
    field(c);finish();
}
void check_all(void) {
    fractions();
    for(int i=0;i<3;i++)model(i);
    alternate=1;model(0);model(1);
    flatten();
    output(errors?"U29 fail 1\n":"U29 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
