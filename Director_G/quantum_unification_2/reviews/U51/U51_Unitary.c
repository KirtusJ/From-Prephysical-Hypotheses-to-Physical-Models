/* U51. Current projections, finite block completions, massive spinors and angular subtraction. */
typedef long long I;
static int errors;

static I transfer(I n,I a,const char *s,I len) {
    I r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,I n) {
    while (n>0) {
        I k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++errors; return; }
        s+=k; n-=k;
    }
}
static char row[220];
static int pos;
static void field(I v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }


#define LABEL(s) output(s,sizeof(s)-1)

typedef struct { I a,b,c,d; } Spin; /* (a+ib,c+id) */
static Spin plus(Spin u,I k,Spin v) {
    return (Spin){u.a+k*v.a,u.b+k*v.b,u.c+k*v.c,u.d+k*v.d};
}
static Spin sigma(int j,Spin u) {
    if(j==0)return (Spin){u.c,u.d,u.a,u.b};
    if(j==1)return (Spin){u.d,-u.c,-u.b,u.a};
    return (Spin){u.a,u.b,-u.c,-u.d};
}
static I size(Spin u) {return u.a*u.a+u.b*u.b+u.c*u.c+u.d*u.d;}
/* Chiral for e=0. Otherwise the two photon polarizations. */
static I projected(int a,int p,int e) {
    I s=0;
    for(int b=0;b<2;b++){
        Spin h={1-b,0,b,0},zero={0,0,0,0},trace=zero,x[3];
        for(int i=0;i<3;i++){
            Spin v=sigma(i,h);
            if(e){
                Spin w=sigma(1,v);
                v=plus(sigma(0,v),e,(Spin){-w.b,w.a,-w.d,w.c});
            }
            x[i]=plus(plus(zero,a,v),-p,sigma(2,v));
            trace=plus(trace,1,sigma(i,x[i]));
        }
        Spin check=zero;
        for(int i=0;i<3;i++){
            Spin y=plus(plus(zero,3,x[i]),-1,sigma(i,trace));
            check=plus(check,1,sigma(i,y));
            s+=size(y)*(a+(1-2*b)*(e?-p:p));
        }
        if(size(check))errors++;
    }
    return s;
}
static void current(void) {
    I sum=0,vec=0;
    int n=0;
    for(int a=1;a<=32;a++)for(int p=0;p<=a;p++)for(int m=0;m<=a;m++){
        if(m*m+p*p!=a*a)continue;
        I t=projected(a,p,0);
        if(t!=48*p*p*a)errors++;
        sum+=t;n++;
        if(p==a){
            I g=projected(a,p,-1);
            if(g!=576*a*a*a||projected(a,p,1))errors++;
            vec+=g;
        }
    }
    LABEL("U51 gamma");field(n);field(sum);field(vec);finish();
}

static I minor(I h[4][4],int r,int c) {
    if(!r)return 1;
    int i=0,sgn=1;
    while(!(r&(1<<i)))i++;
    I d=0;
    for(int j=0;j<4;j++)if(c&(1<<j)){
        d+=sgn*h[i][j]*minor(h,r^(1<<i),c^(1<<j));sgn=-sgn;
    }
    return d;
}
static void completion(int n) {
    int balanced=0,strict=0,tests=0;
    I gap=0,weight=0;
    int end=1<<n;
    for(int code=0;code<end*end;code++){
        int W=0,m=0,v[4];
        for(int i=0;i<n;i++){
            v[i]=1+((code>>(2*i))&3);
            int w=v[i]*v[i];W+=w;
            if(w>m)m=w;
        }
        int L=(2*m>W)?4*m*(W-m):W*W;
        I y[4][4],h[4][4];
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            int shift=2*m>W?(v[i]*v[i]==m?2*m:2*(W-m)):W;
            y[i][j]=2*v[i]*v[j]-(i==j?shift:0);
        }
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            h[i][j]=i==j?L:0;
            for(int k=0;k<n;k++)h[i][j]-=y[i][k]*y[k][j];
        }
        int best=0;
        for(int mask=1;mask<end;mask++){
            int w=0;
            for(int i=0;i<n;i++)if(mask&(1<<i))w+=v[i]*v[i];
            if(best<4*w*(W-w))best=4*w*(W-w);
            I d=minor(h,mask,mask);
            if(d<0||(mask+1==end&&d))errors++;
            tests++;
        }
        if(best>L||(2*m>W&&best!=L))errors++;
        balanced+=2*m<=W;strict+=best<L;gap+=L-best;weight+=L;
    }
    LABEL("U51 blocks");field(n);field(tests);field(balanced);field(strict);field(gap);field(weight);finish();
}

/* Spin-3/2 contractions multiplied by 3 m^2 h^3.
   a^2=m^2+p^2 and (l,r)/h=(cos(phi/2),sin(phi/2)). */
static void massive(void) {
    I plus_sum=0,flip_sum=0,pseudo_sum=0;
    int count=0;
    for(int a=2;a<=17;a++)for(int p=1;p<a;p++)for(int m=1;m<a;m++){
        if(a*a!=m*m+p*p)continue;
        for(int h=1;h<=13;h++)for(int r=-h;r<=h;r++)for(int l=-h;l<=h;l++){
            if(h*h!=l*l+r*r)continue;
            for(int s=-1;s<=1;s+=2)for(int t=-1;t<=1;t+=2){
                I sc=0,ps=0;
                for(int j=0;j<=1;j++)for(int k=0;k<=1;k++){
                    int u=s*(1-2*j),w=t*(1-2*k);
                    I spin=u==w?l:-u*r; /* outgoing bra times incoming ket */
                    I pol=j?(k?-m*m*(s==t?l*l:r*r):2*s*a*m*r*l)
                           :(k?-2*t*a*m*r*l:2*(2*a*a*r*r-m*m*h*h));
                    sc+=2*(u==w?m:a)*spin*pol;
                    if(u!=w)ps+=2*p*u*spin*pol;
                }
                if(s==t){
                    if(sc!=2*m*l*((8*a*a+m*m)*r*r-3*m*m*h*h)||ps)errors++;
                    plus_sum+=sc*l;
                }else{
                    if(sc!=2*a*r*s*(6*m*m*h*h-(4*a*a+5*m*m)*r*r))errors++;
                    if(ps!=-2*p*r*((4*a*a-m*m)*r*r-2*m*m*h*h))errors++;
                    flip_sum+=sc*r*s;pseudo_sum+=ps*r;
                }
                count++;
            }
        }
    }
    LABEL("U51 massive");field(count);field(plus_sum);field(flip_sum);field(pseudo_sum);finish();
}
static I choose(int n,int k) {
    I b=1;
    for(int i=1;i<=k;i++)b=b*(n+1-i)/i;
    return b;
}
/* Shifted Jacobi via the binomial expansion. */
static void jacobi(int n,int b,I *p) {
    for(int i=0;i<10;i++)p[i]=0;
    for(int k=0;k<=n;k++)for(int j=0;j<=k;j++){
        p[n-k+j]+=((k-j)&1?-1:1)*choose(n,k)*choose(n+b,k)*choose(k,j);
    }
}
static I integ(I *p,int shift){
    I v=0;
    for(int i=0;i<10;i++)if(p[i]){
        int d=i+1+shift;
        if(d<=0||12252240%d)errors++;
        else v+=p[i]*(12252240/d);
    }
    return v;
}
static void angular(void) {
    I p[10],d[10],t[10],q[10],l1=0;
    jacobi(6,1,p);
    for(int i=0;i<10;i++){
        d[i]=(i?p[i-1]:0)-(i>=2?p[i-2]:0);
        t[i]=0;
    }
    LABEL("U51 waves");
    for(int j=1;j<=8;j++){
        jacobi(j-1,2,q);
        I dot=0;
        for(int k=0;k<j;k++)dot+=q[k]*integ(d,k+1);
        if((2*j+1)*1820*dot%12252240)errors++;
        I a=(2*j+1)*1820*dot/12252240;
        for(int i=0;i<j;i++)t[i+1]+=a*q[i];
        l1+=a<0?-a:a;
        if(j>=5)field(a);
        else if(a)errors++;
    }
    field(l1);finish();
    for(int i=0;i<10;i++)if(t[i]!=1820*d[i])errors++;
    for(int i=0;i<=4;i++)if(integ(d,i))errors++;
    for(int i=0;i<=5;i++)if(integ(p,i+1))errors++;
    LABEL("U51 moment");field(integ(d,-1));field(integ(d,5));field(integ(p,7));finish();
}
/* Residues in the scalar exchange at rho=1/t, z=k. */
static void residues(void) {
    int n=0,zeros=0;
    I sum=0;
    for(I k=1;k<=12;k++)for(I t=1;t<=16;t++)for(int type=0;type<3;type++){
        I a=type==0?-6:type==1?-2:2*t+6;
        I b=type==0?t+9:type==1?t+3:-2*t-9;
        I root=type<2?-k:1+k;
        /* v(1-v)(a+b*v)^2 reduced at the corresponding pole */
        I rem=(((-b*b*root+b*b-2*a*b)*root+2*a*b-a*a)*root+a*a)*root;
        I g=type==0?((t+9)*k+6):type==1?((t+3)*k+2):3+(2*t+9)*k;
        if(rem!=-k*(k+1)*g*g||rem>0)errors++;
        sum+=rem;zeros+=rem==0;n++;
    }
    LABEL("U51 residue");field(n);field(zeros);field(sum);finish();
}
void check_all(void) {
    current();for(int n=2;n<=4;n++)completion(n);
    massive();angular();residues();
    output(errors?"U51 fail 1\n":"U51 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
