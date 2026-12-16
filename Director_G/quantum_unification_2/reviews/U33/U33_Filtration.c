/* U33. Marked tetraquadric B. Independent finite controls. */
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

static int chi(const int *x) {
    int a=1,b=1;
    for(int i=0;i<4;i++) {a*=x[i]+1;b*=x[i]-1;}
    if((a-b)%4)errors++;
    return (a-b)/4;
}

static const int V[5][4]={{-1,-1,0,2},{-1,-1,2,0},{0,1,-1,0},{0,1,0,-1},{2,0,-1,-1}};
static const int H[4][5]={{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}};
static const int T[2][8]={{0,1,-1,1,0,-1,1,1},{0,0,1,-1,0,0,0,0}};

static int root[8],count[4],comm,num;
static void hidden_root(const int *t) {
    int n=0,z=0,p=0,L[4],q=0;
    for(int k=0;k<4;k++) {
        int s=0;
        for(int j=0;j<5;j++)s+=H[k][j]*root[j];
        if(s%2)errors++;
        L[k]=s/2;
        p+=L[k]==2;n+=L[k]==-2;z+=L[k]==0;
    }
    for(int i=0;i<8;i++)q+=root[i]*t[i];
    if(q%2)errors++;
    int odd=(q%4)!=0;
    if(z==4&&!odd)comm++;
    num++;
    int e=-chi(L);
    if(p==1&&n==1&&z==2)e=odd;
    if(p==2&&n==2) {
        if(L[0]!=L[3])errors++;
        e=0;  /* On the full-rank open set of the other flattening. */
    }
    int j=(root[5]-root[6])/2,k=(root[6]-root[7])/2,l=(root[6]+root[7])/2;
    if(e>0&&j>=0&&k>=0&&l>=0) {
        if(j+k+l>1){errors++;return;}
        count[j+2*k+3*l]+=e;
    }
}
static void hidden(const int *t) {
    int pair[4],d=2;
    LABEL("U33 hidden");
    for(int i=0;i<8;i++)d+=t[i]*t[i];
    for(int i=0;i<4;i++) {
        pair[i]=0;
        for(int j=0;j<5;j++)pair[i]+=H[i][j]*t[j];
        field(pair[i]);
    }
    for(int s=0;s<3;s++) {
        int bad=0;
        for(int bits=0;bits<16;bits++) {
            int q=d/2;
            for(int i=0;i<4;i++)q+=((bits>>i)&1)*pair[i];
            bad+=s&&(q%2)!=0;
        }
        field(bad);
    }
    comm=num=0;
    for(int i=0;i<4;i++)count[i]=0;
    for(int i=0;i<8;i++)for(int j=0;j<i;j++)
    for(int a=-2;a<=2;a+=4)for(int b=-2;b<=2;b+=4) {
        for(int k=0;k<8;k++)root[k]=k==i?a:k==j?b:0;
        hidden_root(t);
    }
    for(int bits=0;bits<256;bits++) {
        int s=0;
        for(int i=0;i<8;i++){root[i]=2*((bits>>i)&1)-1;s+=root[i];}
        if(!(s%4))hidden_root(t);
    }
    field(comm);
    for(int i=0;i<4;i++)field(count[i]);
    finish();
    if(num!=240||comm!=12)errors++;
}

static void arrows(void) {
    LABEL("U33 arrows");
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)if(i!=j) {
        int odd=0,n=0,dim=1,shift=1,sn=0;
        for(int k=0;k<4;k++) {
            int d=V[j][k]-V[i][k];
            odd|=d%2!=0;
            n+=d<0;
            dim*=d+1;
            shift*=d-1;
            sn+=d<2;
        }
        if(shift&&(sn==1||sn==2))errors++;
        if(n==1&&dim) {
            int h=-dim-(odd?0:3);
            if(h<0||h%4)errors++;
            if(h){field(10*(i+1)+j+1);field(h/4);}
        }
    }
    finish();
    LABEL("U33 chamber");
    for(int s=0;s<=3;s++) {
        const int source[4]={0,1,4,4},sink[4]={3,2,2,3};
        int numsets=0,max=-100,nonneg=0;
        for(int I=1;I<=30;I++) {
            int cut=0,closed=1;
            for(int i=0;i<4;i++) {
                int d=((I>>source[i])&1)-((I>>sink[i])&1);
                if(d>0)closed=0;
                cut+=d*(i<2?2-s:2);
            }
            if(closed){
                numsets++;nonneg+=cut>=0;
                if(cut>max)max=cut;
            }
        }
        field(numsets);field(max);field(nonneg);
    }
    finish();
}

static int M[9][9];
static int rank9(void) {
    int r=0;
    for(int j=0;j<9;j++) {
        int i=r;
        while(i<9&&!M[i][j])i++;
        if(i==9)continue;
        for(int l=j;l<9;l++) {
            int a=M[i][l];M[i][l]=M[r][l];M[r][l]=a;
        }
        int p=M[r][j];
        for(int k=r+1;k<9;k++)for(int l=j+1;l<9;l++)
            M[k][l]=(p*M[k][l]-M[r][l]*M[k][j])%101;
        r++;
    }
    return r;
}
static int u[9];
static void flatten(int X,int Y) {
    for(int i=0;i<9;i++)u[i]=0;
    u[0]=Y;u[2]=X;u[6]=-X;u[8]=-Y;
    for(int t=0;t<2;t++) {
        for(int i=0;i<9;i++)for(int j=0;j<9;j++) {
            int a=i,b=j;
            if(t) {a=i/3*3+j/3;b=j%3*3+i%3;}
            M[i][j]=2*(X*X+Y*Y)*(a==b)-u[a]*u[b];
        }
        field(rank9());
    }
    int c=0;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)
        c+=(1-2*j)*u[(i+j)*3+2-i-j];
    field(c);
}

static int arrow(int t,int p,int q) {
    for(int i=0;i<(p?2-q:q);i++)t/=3;
    return (1-2*p)*(t%3-1);
}
static int first(int t) {
    int ob[4]={0,0,0,0};
    for(int i=0;i<3;i+=2)for(int j=0;j<3;j+=2)
    for(int p=0;p<2;p++)if(0<=i-p&&i-p<=1)
        ob[(i-p)*2+((1+p+j)%2)]+=u[3*i+j]*arrow(t,p,j);
    int n=0;
    for(int i=0;i<4;i++)n+=ob[i]*ob[i];
    return n;
}
static int second(int a,int b) {
    int ob[4]={0,0,0,0};
    for(int i=0;i<3;i+=2)for(int j=0;j<3;j+=2)
    for(int p=0;p<2;p++)for(int P=0;P<2;P++)if(p+P==i)
    for(int q=0;q<3;q++)for(int Q=0;Q<3;Q++)if(q+Q==j+1) {
        int w=(1+p+q)%2,z=(1+P+Q)%2;
        ob[2*z+w]+=u[3*i+j]*arrow(a,p,q)*arrow(b,P,Q)*((q>j)-(Q>j));
    }
    if(ob[0]||ob[3]||ob[1]!=ob[2])errors++;
    return ob[1];
}
static void weak(int X,int Y) {
    LABEL("U33 weak");field(X);field(Y);flatten(X,Y);
    int f=0,g=0,y=0,n=0,total=0;
    for(int i=0;i<27;i++)for(int j=0;j<27;j++) {
        if(first(i)||first(j)){f++;continue;}
        int v=second(i,j);
        if(v){g++;total+=v*v;continue;}
        y++;if(i!=13&&j!=13)n++;
    }
    field(f);field(g);field(y);field(n);field(total);finish();
}
/* P=2I-uu^t at X=1,Y=0.  On the trivial sector 2P^{-1}=I.
   Contract each of the three coefficient vectors against the
   antisymmetric z,w polynomial squared. */
static void texture(void) {
    LABEL("U33 texture");
    for(int T=14;T<=22;T=13+3*(T-13)) {
        int f[9];
        for(int i=0;i<9;i++)f[i]=0;
        for(int p=0;p<2;p++)for(int q=0;q<3;q++) {
            int d=(1+p+q)%2;
            f[(p+1-d)*3+q]+=arrow(T,p,q)*(2*d-1);
        }
        int contraction=0;
        for(int a=0;a<2;a++)for(int b=0;b<2;b++)
            contraction+=(1-2*a)*(1-2*b)*f[(a+b)*3+2-a-b];
        if(contraction%2)errors++;
        field(contraction/2);
    }
    finish();
}

/* Models in the report.  delta=0 gives the original left kernel.
   Trial arrows (1,0,-delta), (0,1,0) span its primary plane. */
static int g0(int i) {return (i==0)-(i==8);}
static int g1(int i) {return (i==2)-(i==6);}
static int f0(int i) {return (i==0)+(i==8);}
static int f1(int i) {return (i==2)+(i==6);}
static int coeff(int i,int j,int d,int g) {
    return 2*(i==j)-g1(i)*(g1(j)+d*g0(j))+g*f1(i)*f0(j);
}
static void model(int d,int g) {
    LABEL("U33 test");field(d);field(g);
    field(coeff(2,0,d,g));
    for(int i=0;i<9;i++) {
        int left=0,right=0;
        for(int j=0;j<9;j++) {
            left+=(g1(j)+d*g0(j))*coeff(j,i,d,g);
            right+=coeff(i,j,d,g)*g1(j);
            M[i][j]=coeff(i,j,d,g);
        }
        if(left||right)errors++;
    }
    field(rank9());
    for(int i=0;i<9;i++)for(int j=0;j<9;j++)
        M[i][j]=coeff(i/3*3+j/3,j%3*3+i%3,d,g);
    field(rank9());
    for(int k=0;k<2;k++) {
        int v[9];
        for(int j=0;j<9;j++)v[j]=k?-2*(j==4):f0(j)-(d+g)*f1(j);
        for(int i=0;i<9;i++) {
            int s=0;
            for(int j=0;j<9;j++)s+=coeff(i,j,d,g)*v[j];
            if(s!=2*(k?-2*(i==4):f0(i)-d*f1(i)))errors++;
        }
        for(int e=-1;e<=1;e+=2) {
            int z=0;
            for(int a=0;a<2;a++)for(int b=0;b<2;b++)
                z+=(a==b?1:e)*v[(a+b)*3+2-a-b];
            if(z%2)errors++;
            field(z/2);
        }
    }
    finish();
}
void check_all(void) {
    hidden(T[0]);hidden(T[1]);arrows();
    weak(1,0);weak(0,1);weak(1,1);weak(2,-3);
    texture();
    model(0,0);model(0,1);model(2,-2);
    output(errors?"U33 fail 1\n":"U33 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
