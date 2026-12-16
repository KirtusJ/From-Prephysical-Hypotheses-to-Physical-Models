#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("U4Q");out(line);used=0;
}




/* Tensor and dual monomials in lexicographic order. Last index fastest. */
static const int degs[16][4]={
 {0,1,3,-6},{-2,0,3,3},{2,-1,-6,3},
 {1,0,-5,2},{-1,-1,2,4},{1,0,1,-4},{1,0,-4,1},
 {0,-2,4,2},{-2,3,2,-5},{2,-3,-2,5},
 {0,0,3,-3},{-2,1,3,0},{1,-3,3,3},{0,1,-4,1},{0,1,0,-3},{0,0,-3,3}
};
static const int poly[16]={5,2,4,7,4,1,2,2,2,2,1,4,7,4,2,5};
struct vec { int v[2][4],c[2],odd; };
static int parity(int x){return x%2 ? -1:1;}

/* The single negative determinant on x changes the lifted involution. */
static int basis(int k,int cut,int h,struct vec *v){
    int r[4],n=1,q=0,nx=0;
    for(int i=0;i<4;i++){
        r[i]=degs[k][i]-cut*2;
        if(r[i]==-1)return 0;
        if(r[i]<0){q++;if(!i)nx=1;r[i]=-2-r[i];}
        n*=r[i]+1;
    }
    int count=0;
    for(int p=0;p<=(n-1)/2;p++){
        int a[4],s=q,m=p;
        for(int i=3;i>=0;i--){a[i]=m%(r[i]+1);s+=a[i];m/=r[i]+1;}
        int sg=parity(q+h);
        if(s%2!=h/2 || (p*2==n-1 && sg<0))continue;
        struct vec *t=v+count++;
        for(int i=0;i<4;i++){t->v[0][i]=a[i];t->v[1][i]=r[i]-a[i];}
        t->c[0]=1;
        t->c[1]=(p*2==n-1)?0:sg;
        t->odd=(a[0]+nx)%2;
    }
    return count;
}
static struct vec a[48],b[48],c[48],v[48];

#define MOD 1009
static int norm(int x){int u=x%MOD;return u<0?u+MOD:u;}
static int inverse(int x){
    int y=1;
    for(int k=MOD-2;k;k>>=1){
        if(k&1)y=norm(x*y);
        x=norm(x*x);
    }
    return y;
}
/* Row reduction, also solving augmented systems. */
static int M[24][24],rank_;
static int reduce(int rows,int cols,int width){
    int r=0,d=1;
    for(int j=0;j<cols && r<rows;j++){
        int u=r;
        while(u<rows && !norm(M[u][j]))u++;
        if(u==rows)continue;
        if(u!=r){
            for(int k=0;k<width;k++){
                int t=M[u][k];M[u][k]=M[r][k];M[r][k]=t;
            }
            d=-d;
        }
        int piv=norm(M[r][j]),inv=inverse(piv);
        d=norm(d*piv);
        for(int k=0;k<width;k++)M[r][k]=norm(norm(M[r][k])*inv);
        for(int i=0;i<rows;i++)if(i!=r){
            int factor=norm(M[i][j]);
            for(int k=0;k<width;k++)M[i][k]=norm(M[i][k]-factor*M[r][k]);
        }
        r++;
    }
    rank_=r;return r==rows?d:0;
}

static int p0(int x,int y,int z,int w){
    if(x<0||x>2||y<0||y>2||z<0||z>2||w<0||w>2||((x|y|z|w)&1))return 0;
    return poly[4*x+2*y+z+w/2];
}
static int mono[7][3];
static int monomials(void){
    int n=0;
    for(int i=0;i<=13;i++){
        int s=i/9,t=(i/3)%3,u=i%3;
        if((s+t+u)%2==0)continue;
        if(n>=7)return -1;
        mono[n][0]=s;mono[n][1]=t;mono[n][2]=u;n++;
    }
    return n;
}
static int lambda(int direction,int x,int s,int t,int u){
    if(direction<6)return p0(x,s,t,u);
    int *l=mono[direction-6];
    return x==1 && ((l[0]==s && l[1]==t && l[2]==u)||
        (2-l[0]==s && 2-l[1]==t && 2-l[2]==u));
}
/* The two y-primitives are evaluated at the ordered vertices of the cover. */
static int term(int dir,const int *x,const int *y,const int *z){
    if(dir<4)return x[1]==z[1] && x[2]+y[2]==z[2] && x[3]==y[3]+z[3];
    int sum=0;
    for(int s=0;s<3;s++){
        if(x[1]+s!=1+z[1])continue;
        int g1=s<=z[1]?2:0;
        int b0=s;
        sum+=(g1-b0)*lambda(dir,y[0],s,z[2]-x[2]-y[2],x[3]-y[3]-z[3]);
    }
    return sum;
}
static const int vc[7]={3,5,-1,1,1,-2,6};
static int va[10],field[13][7][10];
static struct vec src[48],dst[48];

static int ranks(int f,int g){
    if(basis(0,0,f,a)!=10 || basis(1,0,g,b)!=4 ||
       basis(1,1,g,b+4)!=3 || basis(2,1,f^g,c)!=7)return 1;
    for(int n=0;n<13;n++)for(int i=0;i<7;i++)for(int j=0;j<10;j++){
        int D=0,k=n<6?n:6;
        for(int t=0;t<8;t++){
            int r=t/4,s=(t/2)%2,u=t%2;
            D+=a[j].c[r]*b[k].c[s]*c[i].c[u]*term(n,a[j].v[r],b[k].v[s],c[i].v[u]);
        }
        field[n][i][j]=D;
    }
    for(int n=0;n<6;n++)for(int j=0;j<10;j++){
        int s=0;
        for(int i=0;i<7;i++)s+=vc[i]*field[n][i][j];
        M[n][j]=norm(s);
    }
    int d=reduce(6,6,10);
    if(!d)return 2;
    for(int j=6;j<10;j++)va[j]=j-5;
    for(int i=0;i<6;i++){
        int u=0;for(int j=6;j<10;j++)u-=va[j]*M[i][j];
        va[i]=norm(u);
    }
    for(int n=0;n<13;n++){
        for(int j=0;j<13;j++)M[n][j]=0;
        for(int i=0;i<7;i++)for(int j=0;j<10;j++){
            M[n][j]+=vc[i]*field[n][i][j];
            if(i<3)M[n][10+i]+=va[j]*field[n][i][j];
        }
        if(n<6){
            int t=0;for(int j=0;j<10;j++)t+=va[j]*M[n][j];
            if(norm(t))return 3;
        }
    }
    int delta=reduce(13,13,13);
    if(!delta)return 4;
    put(0);put(f);put(g);put(d);put(delta);
    for(int j=0;j<6;j++)put(va[j]);
    flush();
    return 0;
}

/* Tensor H^1 cups into H^2, with the dual represented by a third H^1. */
static int cross(int kind,const int *x,const int *y,const int *z){
    if(kind==2)return x[2]==y[2] && y[0]==z[0] && x[1]==z[1] && x[3]==y[3]+z[3];
    if(kind==3)return y[0]+z[0]==x[0] && z[2]==y[2]+x[2] && y[3]==z[3]+x[3];
    /* Two contributing terms, with the other differentiated term zero
       because two degree-one cochains on the y factor multiply to zero. */
    int n=0;
    for(int i=0;i<16;i++){
        int ax=2*(i/8),ay=2*((i/4)%2),az=2*((i/2)%2),aw=2*(i%2);
        if(ay<=x[1])continue;
        for(int j=0;j<16;j++){
            int bx=2*(j/8),by=2*((j/4)%2),bz=2*((j/2)%2),bw=2*(j%2);
            if(ax+bx!=2 || ay+by+z[1]!=1+x[1]+y[1] ||
                    az+bz+y[2]!=x[2] || aw+bw+x[3]!=z[3])continue;
            n+=poly[i]*poly[j]*((bx==0)-(bx==2));
        }
    }
    return n;
}
static int crossmap(int kind,int f,int g,int h){
    int ns,nd,n;
    if(kind==2){
        ns=basis(3,0,h,src);nd=basis(4,1,f^h,dst);n=10;
    }else if(kind==3){
        ns=basis(5,0,h,src);nd=basis(6,0,h^g,dst);n=1;
    }else{
        ns=basis(7,1,h,src);
        nd=basis(8,1,h^f^g,v);n=7;
        int m=0;
        for(int j=0;j<nd;j++)if(!v[j].odd){
            for(int t=0;t<2;t++){
                dst[m].c[t]=v[j].c[t];
                for(int u=0;u<4;u++)dst[m].v[t][u]=v[j].v[t][u];
            }
            m++;
        }
        nd=m;
    }
    if(nd!=3 || ns!=(kind==2?6:kind==3?3:(h?2:3)))return 1;
    for(int i=0;i<nd;i++)for(int j=0;j<ns;j++){
        int r=0;
        for(int l=0;l<n;l++){
            int sc=kind==2?va[l]:kind==3?1:vc[l];
            struct vec *x=kind==2?a+l:kind==3?b+6:c+l;
            for(int t=0;t<8;t++){
                int q=t/4,vv=(t/2)%2,z=t%2;
                int coeff=sc*x->c[q]*src[j].c[vv]*dst[i].c[z];
                r+=coeff*cross(kind,x->v[q],src[j].v[vv],dst[i].v[z]);
            }
        }
        M[i][j]=norm(r);
    }
    put(kind);put(f);put(g);put(h);
    for(int i=0;i<nd;i++)for(int j=0;j<ns;j++)put(M[i][j]);
    int d=reduce(nd,ns,ns);
    if(rank_!= (ns<3?ns:3))return 2;
    put(rank_);put(d);flush();
    return 0;
}
static int linear(int h){
    int n=basis(9,1,h,src),m=basis(9,0,h,dst);
    if(n!=12||m!=9)return 1;
    for(int i=0;i<m;i++)for(int j=0;j<n;j++){
        int *z=dst[i].v[0],r=0;
        for(int l=0;l<2;l++){
            int *u=src[j].v[l];
            r+=src[j].c[l]*p0(z[0]-u[0],u[1]-z[1],u[2]-z[2],z[3]-u[3]);
        }
        M[i][j]=norm(r);
    }
    reduce(m,n,n);
    if(rank_!=6)return 2;
    put(1);put(h);put(n);put(m);put(rank_);flush();
    return 0;
}
/* Six further ambient lines numbered from ten:
   15, -(14), 2-6, 46, -(45), -(15); 5-6 and 6-4 are already at 7,8.
   Character projection is done before testing ranks. */
static struct vec qa[24],qb[24],qc[24],qx[24];
static int umap(int f,int g){
    if(basis(10,0,g,qa)!=2||basis(11,0,f,qb)!=2)return 1;
    put(4);put(f);put(g);
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){
        int sum=0;
        for(int k=0;k<7;k++)for(int l=0;l<8;l++){
            int e=l/4,y=(l/2)%2,z=l%2;
            int *u=qa[j].v[e],*w=qb[i].v[y],*v0=c[k].v[z];
            if(v0[1]==w[1] && v0[2]==u[2]+w[2] && v0[3]==u[3])
                sum+=qa[j].c[e]*qb[i].c[y]*c[k].c[z]*vc[k];
        }
        M[i][j]=norm(sum);put(M[i][j]);
    }
    int det=reduce(2,2,2);
    if(!det)return 2;
    put(det);flush();return 0;
}

/* crossmap(2) leaves the reduced array for 4-2. Use this first. */
static int bridge(int f,int g,int h){
    int z[6]={0,0,0,1,2,3},n=0;
    if(rank_!=3)return 1;
    for(int i=0;i<3;i++){
        for(int j=0;j<3;j++)if(M[i][j]!=(i==j))return 2;
        for(int j=3;j<6;j++)z[i]=norm(z[i]-M[i][j]*z[j]);
    }
    if(basis(3,0,h,qa)!=6||basis(12,0,h^f^g,qb)!=16)return 3;
    int k0=basis(8,1,f^g,qc);
    put(5);put(f);put(g);put(h);
    for(int i=0;i<3;i++)put(z[i]);
    for(int t=0;t<k0;t++)if(!qc[t].odd){
        if(n>=3)return 4;
        for(int j=0;j<16;j++){
            int sum=0;
            for(int k=0;k<6;k++)for(int l=0;l<8;l++){
                int d=l/4,y=(l/2)%2,p=l%2;
                int *u=qa[k].v[d],*w=qb[j].v[y],*r=qc[t].v[p];
                if(u[0]+w[0]==1 && w[1]==r[1] && u[2]==w[2] && u[3]+w[3]==r[3])
                    sum+=z[k]*qa[k].c[d]*qb[j].c[y]*qc[t].c[p];
            }
            M[n][j]=norm(sum);put(M[n][j]);
        }
        n++;
    }
    if(n!=3)return 5;
    int det=reduce(3,16,16);
    if(!det)return 6;
    put(det);flush();return 0;
}

/* Use z' = 1/z. A dual index of degree -2-m changes to m-i.
   The two incoming degree-one signs multiply to +1. The trace is odd.
   A constant goes to chart zero in z', thus chart one in z. */
static int ordered(const int *d,const int *w,const int *u,const int *x){
    int n=1-d[2],s=3-w[2],r=2-u[2],k=2-x[2];
    int eu=s-1-r,eb=s-1-n;
    if(u[1]+w[1]!=x[1]||d[3]+u[3]!=w[3])return 0;
    int first=0,second=0;
    /* b cup u_1 with u_1 on the second chart. */
    if(eu<=-1 && eu-1-n+k==-1)first=1;
    /* b_1 cup u with b_1 on the first chart, w before z. */
    if(eb>=0 && eb-1-r+k==-1)second=-1;
    return -(first+second);
}
static int secondary(int f,int g){
    if(basis(13,0,f^g,qa)!=3||basis(14,0,f^g,qb)!=1||
       basis(15,0,g,qc)!=2||basis(7,1,0,qx)!=3)return 1;
    put(7);put(f);put(g);
    for(int j=0;j<3;j++){
        int r=0;
        for(int l=0;l<8;l++){
            int i=l/4,k=(l/2)%2,p=l%2;
            int *u=qa[j].v[i],*w=qb[0].v[k],*x=qx[0].v[p];
            if(w[1]+u[1]==x[1]&&u[2]==x[2]&&u[3]==w[3])
                r+=qa[j].c[i]*qb[0].c[k]*qx[0].c[p];
        }
        M[0][j]=norm(r);
    }
    for(int i=0;i<2;i++)for(int j=0;j<3;j++){
        int r=0;
        for(int t=0;t<10;t++)for(int l=0;l<16;l++){
            int m=l/8,k=(l/4)%2,y=(l/2)%2,p=l%2;
            r+=va[t]*qc[i].c[m]*a[t].c[k]*qa[j].c[y]*qx[0].c[p]*
                 ordered(qc[i].v[m],a[t].v[k],qa[j].v[y],qx[0].v[p]);
        }
        M[i+1][j]=norm(r);
    }
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)put(M[i][j]);
    int det=reduce(3,3,3);
    if(!det)return 2;
    put(det);flush();return 0;
}
static int experiment(void){
    if(monomials()!=7)return 1;
    for(int h=0;h<4;h++)if(linear(h))return 2;
    for(int f=0;f<4;f++)for(int g=0;g<4;g++){
        if(ranks(f,g))return 3;
        if(umap(f,g))return 7;
        if(secondary(f,g))return 8;
        for(int h=0;h<4;h++){
            if(crossmap(2,f,g,h))return 4;
            if(bridge(f,g,h))return 9;
            if(crossmap(3,f,g,h))return 5;
            if(crossmap(6,f,g,h))return 6;
        }
    }
    out("U4Q fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
