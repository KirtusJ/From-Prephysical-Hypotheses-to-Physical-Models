/* U4B. Independent presentation, degree-two products and moving-fibre probes. */
typedef long long I;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;while(s[n])n++;
    while(n){
        long k=call(1,1,s,n);if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(I x){
    char b[24];int i=23;b[i]=0;int neg=x<0;
    if(neg)x=-x;
    do{b[--i]='0'+x%10;x/=10;}while(x);
    if(neg)b[--i]='-';
    b[--i]=' ';send(b+i);
}
#define FOR(i,n) for(int i=0;i<(n);i++)

/* Projective probes use F_311. Matrix reduction uses column rank. */
enum { P=311 };
static int mod(int x){ x%=P;return x<0?x+P:x; }
static int inv(int x){
    x=mod(x);
    for(int i=1;i<P;i++)if(i*x%P==1)return i;
    bad=1;return 0;
}
static int matrix[32][32],prefix;
static void clear(void){FOR(i,32)FOR(j,32)matrix[i][j]=0;}
static int rank(int m,int n){
    int r=0;
    FOR(c,n){
        if(c==n-1)prefix=r;
        int k=r;
        while(k<m&&!mod(matrix[k][c]))k++;
        if(k==m)continue;
        FOR(j,n){int a=matrix[k][j];matrix[k][j]=matrix[r][j];matrix[r][j]=a;}
        int b=inv(matrix[r][c]);
        for(int i=r+1;i<m;i++){
            int f=mod(b*matrix[i][c]);
            for(int j=c;j<n;j++)matrix[i][j]=mod(matrix[i][j]-f*matrix[r][j]);
        }
        r++;
    }
    return r;
}
/* H^0(A_i-K) in the dehomogenized base. Characters encoded as sign/swap bits. */
static const int X[3]={4,2,1},W[3]={2,2,1},tw[3]={2,0,2};
static int coeff[3][5][3];
static int slot(int i,int x,int w){
    if(x<0||x>X[i]||w<0||w>W[i]){bad=1;return 0;}
    return (i==0?0:i==1?15:24)+x*(1+W[i])+w;
}
static void column(int c,int i,int j,int u,int v,int sign){
    FOR(x,X[j]+1)FOR(w,W[j]+1)
        matrix[slot(i,x+u,w+v)][c]+=sign*coeff[j][x][w];
}
/* Multiply presentation by the invariant endomorphism basis. */
static void block(int d,int k,int invariant){
    clear();
    coeff[0][1][0]=coeff[0][3][2]=4;coeff[0][2][1]=k;
    coeff[1][0][0]=coeff[1][2][2]=-4;coeff[1][1][1]=-d;
    coeff[2][0][1]=coeff[2][1][0]=1;
    int c=0,dim=0;
    FOR(i,3){
        FOR(x,X[i]+1)FOR(w,W[i]+1)
            if(!invariant||(((x+w)%2==tw[i]/2)&&
               slot(i,x,w)<=slot(i,X[i]-x,W[i]-w)))dim++;
        FOR(j,3){
            int m=X[i]-X[j],n=W[i]-W[j];
            FOR(x,m+1)FOR(w,n+1){
                int a=m-x,b=n-w;
                if(invariant&&((x+w)%2!=(tw[i]^tw[j])/2||x>a||(x==a&&w>b)))continue;
                column(c,i,j,x,w,1);
                if(invariant&&(x!=a||w!=b))column(c,i,j,a,b,1);
                c++;
            }
        }
    }
    FOR(i,3)column(c,i,i,0,0,-1);
    c++;
    matrix[slot(1,1,1)][c]=-1;
    int aug=rank(28,c+1);
    int r=prefix;
    send("U4B 0");put(d);put(k);put(invariant);put(dim);put(c);put(r);
    put(dim-r);put(aug);
    if(c!=(invariant?8:19)||dim!=(invariant?8:28))bad=1;
    send("\n");
}
/* Character projectors on sections and dual Laurent classes. Each x^j
   pairs by residue with x^(-j-1)w^(-1) in the corresponding summand. */
static int sign(int code,int g){
    int v=code&g;return (v==1||v==2)?-1:1;
}
static int proj(int row,int col,int code,int dual){
    int a=0;
    FOR(g,4){
        int p=(g&1)&&col<3?2-col:col;
        int s=(col==1||col==3)?sign(2,g):1;
        if(dual)s*=sign(2,g);
        if(p==row)a+=s*sign(code,g);
    }
    return a;
}
static void cup(int code){
    clear();int mult=0;
    FOR(i,4){
        mult+=proj(i,i,code,0);
        FOR(j,4)FOR(k,4)matrix[i][j]+=proj(k,i,0,1)*proj(k,j,code,0);
    }
    send("U4B 1");put(code);put(mult/4);
    for(int i=1;i<=3;i+=2)FOR(j,4)put(matrix[i][j]);
    put(rank(4,4));send("\n");
    if(mult%4)bad=1;
}
static void ambient(void){
    int e=0,r=0,central=0;
    FOR(a,3)FOR(b,3)FOR(c,3)FOR(d,3){
        if((a+b+c+d)%2)continue;
        e++;
        if(a==1&&b==1&&c==1&&d==1)central++;
        if(27*a+9*b+3*c+d<=40)r++;
    }
    send("U4B 2");put(e);put(central);put(r);put(r-1);send("\n");
}
static int zz[4],y[4],wt[4],kk[4],hh[4];
static void polynomial(int step,int z,int *a,int *g,int *k){
    int z2=mod(z*z);
    if(step<0){*k=mod(1+z+z2);*a=mod(-*k);*g=1;}
    else{
        *a=mod(53+100*z2-2*step*z);
        *g=mod(step*(2+8*z2));
        *k=mod(100+98*z2-8*step*z);
    }
}
static void roots(int step){
    int n=0;
    FOR(z,P){
        int a,g,k;polynomial(step,z,&a,&g,&k);
        if(mod(a-g*z+k*mod(z*z)))continue;
        if(!z||n>=4||!k){bad=1;continue;}
        zz[n]=z;kk[n]=k;
        int q=y[n]=mod(z-g*inv(k));
        if(mod(a+g*q+k*mod(q*q))||!mod(g+2*k*q))bad=1;
        n++;
    }
    if(n!=4)bad=1;
    send("U4B 3");put(step);
    FOR(i,4){
        int d=step<0?1:98;
        FOR(j,4)if(i!=j)d=mod(d*(zz[i]-zz[j]));
        wt[i]=inv(d);
        put(zz[i]);put(y[i]);put(wt[i]);
    }
    send("\n");
}
/* Restrict a diagonal form on four points to two distinct kernels. */
static void kernel(int a[3][4],int x){
    int l[4],p=-1,n=0;
    FOR(i,4){l[i]=mod(wt[i]*(zz[i]+x));if(l[i])p=i;}
    if(p<0){bad=1;return;}
    FOR(i,4)if(i!=p){
        FOR(j,4)a[n][j]=(j==i);
        a[n++][p]=mod(-l[i]*inv(l[p]));
    }
}
static int weak(int x,int w){
    int a[3][4],b[3][4];kernel(a,x);kernel(b,w);
    clear();
    FOR(i,3)FOR(j,3)FOR(k,4)
        matrix[i][j]+=mod(a[i][k]*b[j][k])*mod(wt[k]*inv(hh[k]));
    return rank(3,3);
}
static void probe(int step,int u,int v){
    int mt[4]={0,0,0,0},hprod=1,lift=0;
    FOR(i,4){
        int z=zz[i],h=hh[i]=mod(1+u*z+v*inv(z));
        if(!h)bad=1;
        lift+=mod(h*z)*wt[i];hprod=mod(hprod*h);
        int b=mod(mod(wt[i]*kk[i])*inv(h));
        mt[0]+=b;mt[1]+=b*z;mt[2]+=b*y[i];mt[3]+=b*mod(z*y[i]);
    }
    send("U4B 4");put(step);put(u);put(v);
    put(hprod);put(mod(lift));FOR(i,4)put(mod(mt[i]));
    int x[4]={2,-2,inv(2),-inv(2)};
    for(int m=3;m>=2;m--)FOR(i,2)put(weak(x[i],x[i^m]));
    send("\n");
    if(mod(lift))bad=1;
}
void check_all(void){
    FOR(i,2)FOR(j,2)FOR(k,2)block(i?24:17,j?17:0,k);
    FOR(i,4)cup(i);
    ambient();
    int cases[3]={0,8,-1};
    FOR(i,3){
        int step=cases[i],a=step<0?1:98,e=step<0?-1:53;
        roots(step);
        probe(step,0,0);probe(step,1,0);probe(step,0,1);probe(step,1,1);
        if(step<0)probe(step,1,-1);
        else{probe(step,a,e);probe(step,a,-e);}
    }
    send(bad?"U4B fail 1\n":"U4B fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
