/* Director Codex / Vertex. U12. Physical polarizations in a flat-space
 * stress-tensor two-point cut. Syscall-only PCP-OS payload. */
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
static void field(long v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }

static void states(int n) {
    int g=5,vec=g*g-1;
    int c=3*(g*(g-1)/2+g)+vec+2*g+n;
    int left=3*3-1+2*2-1+1, k=vec-left;
    int real=2*c-k, weyl=c+vec;
    int bosons=real+3*k+2*left;
    int weight=real+3*weyl+13*k+12*left;
    errors+=(bosons!=2*weyl || weight!=5*c+15*vec);
    output("U12 basis",9);field(n);field(c);field(vec);field(left);field(k);
    field(real);field(weyl);field(bosons);field(weight);finish();
}
/* Three times the squared symmetric traceless norm. */
static long norm3(long x[4][4]) {
    long tr=0,sum=0;
    for(int i=1;i<=3;i++) {
        tr+=x[i][i];
        for(int j=1;j<=3;j++) sum+=x[i][j]*x[i][j];
    }
    return 3*sum-tr*tr;
}
static long dot(long x[4],long y[4]) {
    return x[0]*y[0]-x[1]*y[1]-x[2]*y[2]-x[3]*y[3];
}
static void wave(long a,long p,long m,int sign,int k,long q[4],long e[4]) {
    /* Lower Lorentz indices. For m>0 the polarization carries factor m. */
    long scale=m?m:1;
    q[0]=a;q[1]=q[2]=0;q[3]=-sign*p;
    e[0]=k==3?p:0;e[1]=k==1?-scale:0;e[2]=k==2?-scale:0;
    e[3]=k==3?-sign*a:0;
    errors+=(dot(q,q)!=m*m || dot(q,e)!=0 || dot(e,e)!=-scale*scale);
}
static long tensor(long q[4],long e[4],int i,int r) {
    return q[i]*e[r]-q[r]*e[i];
}
static void shell(long a,long p,long m) {
    long t[4][4],q[4],k[4],e[4],f[4],v[3]={0,0,0};
    int n=m?3:2;
    long scale=m?m*m*m*m:1;
    for(int r=1;r<=n;r++) for(int l=1;l<=n;l++) {
        wave(a,p,m,1,r,q,e);wave(a,p,m,-1,l,k,f);
        for(int i=1;i<=3;i++) for(int j=1;j<=3;j++) {
            long z=m*m*(e[i]*f[j]+f[i]*e[j]);
            for(int b=0;b<4;b++) z+=(b?-1:1)*
                (tensor(q,e,i,b)*tensor(k,f,j,b)+tensor(k,f,i,b)*tensor(q,e,j,b));
            t[i][j]=z;
        }
        v[(r==3)+(l==3)]+=norm3(t);
    }
    for(int r=0;r<3;r++){errors+=v[r]%scale!=0;v[r]/=scale;}
    for(int i=1;i<=3;i++) for(int j=1;j<=3;j++) t[i][j]=q[i]*k[j]+k[i]*q[j];
    long scalar=norm3(t),dirac=0;
    for(int r=1;r<=3;r++) {
        /* Diagonal spin sum of the vector current. Use twice the stress amplitude. */
        for(int i=1;i<=3;i++) for(int j=1;j<=3;j++)
            t[i][j]=((i==r)*(q[j]-k[j])+(j==r)*(q[i]-k[i]))/2;
        dirac+=norm3(t)*(8*a*a-8*p*p*(r==3));
    }
    long s=4*a*a,vm=v[0]+v[1]+v[2];
    errors+=(8*scalar+dirac!=10*s*(s-4*m*m));
    if(m) errors+=(2*vm+2*scalar+dirac!=20*s*(s+2*m*m));
    else errors+=(2*vm+dirac/2!=15*s*s);
    output("U12 shell",9);field(a);field(p);field(m);field(scalar);field(dirac);
    for(int r=0;r<3;r++) field(v[r]);
    finish();
}
static void inverse(void) {
    /* E=10. beta_i^3 in units of 1/125. */
    const int m[5]={0,3,4,5,6};int w[5];
    for(int i=0;i<5;i++) {
        int p=0,x=25-m[i]*m[i];
        if(x<0)x=0;
        while(p*p<x)p++;
        errors+=p*p!=x; w[i]=p*p*p;
    }
    int tests=0,satlo=0,sathi=0;long checksum=0;
    for(int i=0;i<5;i++) for(int j=i;j<5;j++) for(int k=j;k<5;k++) {
        const int seq[3]={w[i],w[j],w[k]};
        int s=seq[0]+seq[1]+seq[2];
        for(int r=0;r<3;r++) {
            int lo=(r+1)*seq[r],hi=r*125+(3-r)*seq[r];
            errors+=lo>s||s>hi;
            satlo+=lo==s;sathi+=hi==s;
        }
        tests++;checksum+=(long)tests*s*s;
    }
    output("U12 order",9);field(tests);field(satlo);field(sathi);field(checksum);finish();
}
void check_all(void) {
    for(int k=0;k<=3;k++) states(k);
    shell(5,5,0);shell(5,4,3);shell(5,3,4);shell(5,0,5);
    shell(13,12,5);shell(13,5,12);shell(25,24,7);shell(25,7,24);
    inverse();
    output(errors?"U12 fail 1\n":"U12 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
