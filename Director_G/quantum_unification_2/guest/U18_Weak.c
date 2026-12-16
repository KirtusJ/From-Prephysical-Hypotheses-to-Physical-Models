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
    out("U18");out(line);used=0;
}




/* Tensor and dual monomials in lexicographic order. Last index fastest. */
static const int degs[13][4]={
 {0,1,3,-6},{-2,3,2,-5},{1,0,-5,2},{1,-3,3,3},
 {0,-2,4,2},{2,-1,-6,3},{-1,-1,4,2},{-1,2,2,-5},
 {0,1,-5,2},{0,-2,2,4},{0,1,1,-4},{0,0,-2,2},
 {-1,-1,2,4}
};
static const int vc[7]={3,5,-1,1,1,-2,6};
/* Solved residues from U4Q, checked by the host with a fresh rational solve. */
static const int input[16][10]={
 {727,274,946,540,972,18,1,2,3,4},
 {63,901,927,925,913,605,1,2,3,4},
 {129,880,1,702,630,880,1,2,3,4},
 {150,34,80,53,396,295,1,2,3,4},
 {727,274,946,540,972,18,1,2,3,4},
 {63,901,927,925,913,605,1,2,3,4},
 {129,880,1,702,630,880,1,2,3,4},
 {150,34,80,53,396,295,1,2,3,4},
 {491,25,409,358,811,314,1,2,3,4},
 {970,51,428,937,132,422,1,2,3,4},
 {368,874,582,296,923,53,1,2,3,4},
 {764,319,410,845,581,468,1,2,3,4},
 {491,25,409,358,811,314,1,2,3,4},
 {970,51,428,937,132,422,1,2,3,4},
 {368,874,582,296,923,53,1,2,3,4},
 {764,319,410,845,581,468,1,2,3,4}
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
static struct vec vecs[13][24],odd1[24];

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
static int M[24][28],rank_;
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


/* Products in monomial order from WeakPairs.md. Sum over the independent
   terms in the defining equation when all three inputs are boundaries. */
static int term(int kind,const int *a,const int *b,const int *c){
    switch(kind){
        case 0: return a[2]==b[2]&&a[1]==c[1]&&b[0]==c[0]&&a[3]==b[3]+c[3];
        case 1: return a[0]+b[0]==1&&b[1]==c[1]&&a[2]==b[2]&&a[3]+b[3]==c[3];
        case 2: return a[0]==b[0]&&b[1]==c[1]&&a[2]==b[2]+c[2]&&a[3]==c[3];
        case 3: return a[1]+b[1]==c[1]&&a[2]==b[2]&&a[3]==b[3]+c[3];
        case 4: return a[1]==b[1]+c[1]&&b[2]==a[2]+c[2]&&b[3]==c[3];
        case 5: return a[0]==c[0]&&a[1]==b[1]&&a[2]==b[2]&&a[3]+b[3]==c[3];
        case 6: break;
        default: return 0;
    }
    int sum=0;
    for(int r=0;r<16;r++){
        int x=2*(r/8),y=2*((r>>2)&1),z=2*((r>>1)&1),w=2*(r&1);
        if(y<=a[1])continue;
        for(int l=0;l<16;l++){
            int i=2*(l/8),j=2*((l>>2)&1),k=2*((l>>1)&1),m=2*(l&1);
            if(x+i!=1+b[0]+c[0]||y+j!=1+a[1]+b[1])continue;
            if(z+k+b[2]!=a[2]||w+m+a[3]!=c[3])continue;
            /* The x-degree after either lift is -1. */
            sum+=poly[r]*poly[l]*((i<=c[0])-(i>b[0]));
        }
    }
    return sum;
}

static int triple(int n,struct vec *a,struct vec *b,struct vec *c){
    int t=0;
    for(int p=0;p<8;p++){
        int i=p/4,j=(p>>1)&1,k=p&1;
        t+=a->c[i]*b->c[j]*c->c[k]*term(n,a->v[i],b->v[j],c->v[k]);
    }
    return t;
}
static int blend(int n,int m,const int *v,struct vec *a,struct vec *b,struct vec *c){
    int t=0;
    for(int l=0;l<m;l++)t+=v[l]*triple(n,a+l,b,c);
    return norm(t);
}

/* The secondary row with the constant placed on chart one.
   Only k=0,2 appear in the chosen class x. */
static int second(struct vec *u,const int *va){
    struct vec *d=vecs[11], *x=vecs[4];
    int s=0;
    for(int l=0;l<10;l++)for(int t=0;t<16;t++){
        struct vec *a=vecs[0]+l;
        int i=t/8,j=(t>>2)&1,k=(t>>1)&1,m=t&1;
        int *b=d->v[i],*w=a->v[j],*v=u->v[k],*y=x->v[m];
        if(v[1]+w[1]!=y[1]||b[3]+v[3]!=w[3])continue;
        int p=3-w[2],q=3-v[2],r=2-y[2];
        if(p+r!=q+1)continue;
        /* Reversal in z, now with z-line degrees -2,+1. */
        int count=(p-1>=0)-(p-1-q<=-2);
        s+=va[l]*count*d->c[i]*a->c[j]*u->c[k]*x->c[m];
    }
    return norm(s);
}
static int bases(int f,int g,int h,int o,int r){
    const int tw[13]={f,f^g,h,h^f^g,0,f^g,o^f^g,o,f^r,r,f^r,r,f^h};
    const int cut[13]={0,1,0,0,1,1,1,1,0,1,0,0,1};
    const int num[13]={10,0,6,16,3,7,3,3,6,r?2:3,3,r?1:0,3};
    for(int i=0;i<13;i++){
        int z=basis(i,cut[i],tw[i],vecs[i]);
        if(i!=1 && z!=num[i])return 1;
        if(i==1){
            int j=0;
            for(int l=0;l<z;l++)if(!vecs[1][l].odd){
                for(int d=0;d<2;d++){
                    odd1[j].c[d]=vecs[1][l].c[d];
                    for(int b=0;b<4;b++)odd1[j].v[d][b]=vecs[1][l].v[d][b];
                }
                j++;
            }
            if(j!=3)return 2;
        }
    }
    return 0;
}

/* Rank without kernel bases. A row restriction to ker A is defined
   modulo the row span of A. Adjoin THREE distinct copies of this
   ambiguity to the 16 columns that represent e. */
static int experiment(void){
    for(int f=0;f<4;f++)for(int g=0;g<4;g++)
    for(int h=0;h<4;h++)for(int o=0;o<4;o++){
        int r=g^o^h,na=r?2:3;
        const int *va=input[4*f+g];
        if(bases(f,g,h,o,r))return 1;
        put(f);put(g);put(h);put(o);put(r);
        for(int j=0;j<6;j++)put(va[j]);
        int p[6]={0,0,0,1,2,3};
        for(int i=0;i<3;i++)for(int j=0;j<6;j++)
            M[i][j]=blend(0,10,va,vecs[0],vecs[2]+j,vecs[12]+i);
        if(!reduce(3,3,6))return 2;
        for(int i=0;i<3;i++){
            for(int j=3;j<6;j++)p[i]=norm(p[i]-M[i][j]*p[j]);
            put(p[i]);
        }
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)
            M[i][j]=blend(6,7,vc,vecs[5],vecs[6]+j,vecs[7]+i);
        int y=reduce(3,3,3);if(!y)return 3;put(y);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)
            M[i][j]=blend(2,6,p,vecs[2],vecs[6]+j,vecs[10]+i);
        int z=reduce(3,3,3);if(!z)return 4;put(z);
        int A[3][6];
        for(int j=0;j<6;j++){
            for(int i=0;i<na;i++)
                M[i][j]=A[i][j]=blend(3,10,va,vecs[0],vecs[8]+j,vecs[9]+i);
            for(int i=0;i<3;i++)
                M[i+na][j]=norm(triple(4,vecs[4],vecs[8]+j,vecs[10]+i));
            if(r)M[5][j]=second(vecs[8]+j,va);
        }
        int w=reduce(6,6,6);
        if(!w)return 5;
        put(w);
        int n=16+3*na;
        for(int i=0;i<21;i++)for(int j=0;j<n;j++)M[i][j]=0;
        for(int i=0;i<3;i++){
            for(int j=0;j<16;j++){
                M[i][j]=blend(1,6,p,vecs[2],vecs[3]+j,odd1+i);
                for(int k=0;k<6;k++)
                    M[3+6*i+k][j]=norm(triple(5,vecs[3]+j,vecs[8]+k,vecs[7]+i));
            }
            for(int k=0;k<6;k++)for(int t=0;t<na;t++)
                M[3+6*i+k][16+i*na+t]=A[t][k];
        }
        int d=reduce(21,n,n);
        if(!d)return 6;
        put(rank_);put(d);
        flush();
    }
    out("U18 fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
