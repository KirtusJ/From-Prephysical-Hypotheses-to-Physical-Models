/* U23B. Finite grading and selection tests, conditional on cohomology input. */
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
enum {RAD=5, J=11};
/* dim, h0, h1, h2, h3, odd first degree h1, h2 */
static int g[4][J][7];
static void block(int k,int a,int r,int b,int u,int v,int odd) {
    if(a < -RAD || a>RAD) { errors++;return; }
    int *p=g[k][a+RAD];
    p[0]+=r;p[1]+=b;p[2]+=u;p[3]+=v;p[4]+=b;
    p[5]+=odd*u;p[6]+=odd*v;
}
static void arrow(int k,int a,int r,int u,int v,int odd) {
    block(k,a,r,0,u,v,odd);
    block(k,-a,r,0,v,u,odd);
}
static void decompose(int k) {
    int s=k==1, n=s, m=1-s;
    int M=s?2:0,N=k==2?1:3,R=3-M-N;
    int w=(k==0||k==3)?-2:0;
    if(k!=3) {
        /* Adjoint of the centralizer of color, plus color for full E8. */
        int add=k?8:0;
        block(k,0,12+add,4+add,10,10,0);
        block(k, 2*w,1,1,0,0,0);
        block(k,-2*w,1,1,0,0,0);
        arrow(k,M+1,3,3,0,1);
        arrow(k,N+1,3,10,1,0);
        arrow(k,R+1,3,0,0,1);
        arrow(k,N-M,1,16,0,1);
        arrow(k,N-R,1,2,0,1);
        arrow(k,M-R,1,1,0,0);
        for(int i=-1;i<=1;i+=2) {
            int b=i*w;
            /* Triple of covectors paired with the complementary triple. */
            arrow(k,b-3,1,0,0,1);
            arrow(k,b-2+M,3,3+n,3+n,0);
            arrow(k,b-2+N,3,0,0,1);
            arrow(k,b-2+R,3,3+m,m,0);
        }
    }
    if(k==0)return;
    int d[4]={-1,M,N,R},l[4]={3,1,1,1},par[4]={1,0,1,0};
    /* C = 2 V* + exterior square V.  Add dual and color copies in E8. */
    for(int i=0;i<4;i++) {
        for(int j=-1;j<=1;j+=2) {
            int a=d[i]+w*j,t=i==2?3:0;
            if(k==3)block(k,a,l[i],0,t,0,par[i]);
            else arrow(k,a,3*l[i],3*t,0,par[i]);
        }
        for(int j=i;j<4;j++) {
            if(i==j&&l[i]==1)continue; /* exterior square of a line is zero */
            int a=-d[i]-d[j],r=i==j?(i?0:3):l[i]*l[j];
            int u=i==0&&j==2?3:0;
            int v=(i==0&&(j==0||j==2))||(i==2&&j==3)?3:0;
            if(k==3)block(k,a,r,0,u,v,par[i]^par[j]);
            else arrow(k,a,3*r,3*u,3*v,par[i]^par[j]);
        }
    }
}
static void charts(void) {
    int size[4]={78,248,248,27};
    int one[4]={65,119,119,9};
    for(int k=0;k<4;k++) {
        decompose(k);
        int r=0,t=0;
        for(int j=0;j<J;j++) {
            int *a=g[k][j];
            r+=a[0];t+=a[2];
            if(!a[0])continue;
            LABEL("U23B grade");field(k);field(j-RAD);
            for(int i=0;i<7;i++)field(a[i]);
            finish();
        }
        if(r!=size[k]||t!=one[k])errors++;
    }
}
/* e,U,D,p,Q contribute heights 1,1,2,3,3.  Signed target color
   triality -1,1 for heights 2, otherwise 0 for the positive Higgs. */
static void shapes(void) {
    int count=0;
    for(int H=2;H<=4;H+=2)
    for(int t=-1;t<=1;t++) {
        if((H==4)!=(t==0))continue;
        for(int e=0;e<=H;e++)for(int u=0;u+e<=H;u++)
        for(int d=0;d*2+u+e<=H;d++)
        for(int p=0;3*p<=H;p++)for(int q=0;3*q<=H;q++) {
            if(e+u+d+p+q<2||e+u+2*d+3*(p+q)!=H||(q-u-d-t)%3)continue;
            int y=H==4?3:-2*t;
            int a=y+4*u-2*d-q;
            int slots=q+(H==4);
            if(a%3||a<0||a/3<slots)errors++;
            LABEL("U23B shape");field(H);field(t);field(e);field(u);field(d);
            field(p);field(q);field(a/3);field(slots);field(a/3==slots);finish();
            count++;
        }
    }
    if(count!=7)errors++;
}
static int det(const int *x,const int *y,const int *z) {
    return x[0]*(y[1]*z[2]-z[1]*y[2])+
           x[1]*(y[2]*z[0]-z[2]*y[0])+
           x[2]*(y[0]*z[1]-z[0]*y[1]);
}
static void ward(void) {
    /* A formal matrix illustrating Serre duality and a missing pivot. */
    int a[4][3]={{1,2,1},{0,1,3},{2,-1,2},{-1,1,2}};
    for(int bad=0;bad<=1;bad++) {
        if(bad)for(int i=0;i<4;i++)a[i][2]=a[i][0]+a[i][1];
        int v[4],area=0;
        for(int i=0;i<4;i++) {
            v[i]=det(a[(i+1)%4],a[(i+2)%4],a[(i+3)%4])*(1-2*(i%2));
            area+=v[i]*v[i];
        }
        LABEL("U23B ward");field(bad);field(area);field(v[3]!=0);
        for(int j=0;j<3;j++) {
            int r=0;
            for(int i=0;i<4;i++)r+=v[i]*a[i][j];
            if(r)errors++;
            field(r);
        }
        if((area==0)!=bad)errors++;
        finish();
    }
}
/* Lowest Taylor term test, necessary selection conditions only.
   L is the exceptional doublet, B all other charge -3 doublets. */
static void lower(void) {
    for(int n=6;n<=7;n++) {
        int a=0,b=0,c=0;
        for(int l=2;l<=n-4;l++)for(int r=1;r<=n-l-3;r++)
        for(int q=0;q<=n-l-r;q++)for(int u=0;u<=n-l-r-q;u++)
        for(int d=0;d<=n-l-r-q-u;d++) {
            if(q+u+d<3||(q-u-d)%3)continue;
            int left=n-l-r-q-u-d;
            for(int h=0;h<=left;h++)for(int z=0;z<=left-h;z++) {
                if(6*r-3*(l+z)+3*h+q-4*u+2*d)continue;
                a++;
                if((q+l+h+z)%2||l>q+h+z)continue;
                b++;
                if(q==3&&l==3&&r==1)c++;
            }
        }
        LABEL("U23B lower");field(n);field(a);field(b);field(c);finish();
        if(n==6?b!=0:c!=1)errors++;
    }
}
void check_all(void) {
    charts();shapes();ward();lower();
    output(errors?"U23B fail 1\n":"U23B fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
