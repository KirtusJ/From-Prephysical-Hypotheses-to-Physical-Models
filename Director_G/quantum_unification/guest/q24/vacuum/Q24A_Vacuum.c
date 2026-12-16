/* Q24.A. Projected chiral Hessian, rectangular gauge map and 331-slot mass matrix. */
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

enum { X=110, D=231, N=331 };
static short mat[N][N];
static int a[N][N],r,v,c,y,mx,ms,gl,gr;
static const I primes[8]={500000003,500000009,500000041,500000057,500000069,500000071,500000077,500000089};
static I mod(I x,I p){x%=p;return x<0?x+p:x;}
static I inv(I x,I p){
    I b=1,z=x;
    for(I j=p-2;j;j/=2,x=(x*x)%p)if(j&1)b=(b*x)%p;
    if((b*z)%p!=1)bad=1;
    return b;
}
static int s(int i){return i<r?-c:c*r/(11-r);}
static int elem(int i,int j,int b,int d){
    return (i==b&&j==d)-(i==d&&j==b);
}
static void build(void){
    FOR(i,N)FOR(j,N)mat[i][j]=0;
    int tr=r*v*v;
    FOR(i,11){
        int xx=(i<r)*v*v;
        if(ms*s(i)+y*(xx-tr/11)||(i<r&&(mx+2*y*s(i))))bad=1;
        FOR(b,10)mat[10*i+b][10*i+b]=mx+2*y*s(i);
        FOR(j,11){
            int row=X+11*i+j;
            FOR(k,11)FOR(l,11){
                int p=11*((i==k&&j==l)+(i==l&&j==k))-2*(i==j&&k==l);
                mat[row][X+11*k+l]=ms*p/22;
                if(l<r)mat[row][10*k+l]=mat[10*k+l][row]=y*v*p/11;
            }
        }
    }
    int col=D;
    FOR(side,2)FOR(b,11-side)for(int d=b+1;d<11-side;d++){
        FOR(i,11){
            FOR(j,10){
                int q=elem(i,j,b,d);
                mat[10*i+j][col]=v*q*(side?-gr*(i<r):gl*(j<r));
            }
            if(!side)FOR(j,11)mat[X+11*i+j][col]=gl*elem(i,j,b,d)*(s(j)-s(i));
        }
        FOR(i,D)mat[col][i]=2*mat[i][col];
        col++;
    }
    if(col!=N||ms%22||v%11)bad=1;
    FOR(i,D)for(int j=D;j<N;j++){
        int t=0;
        FOR(k,D)if(mat[i][k])t+=mat[i][k]*mat[k][j];
        if(t)bad=1;
    }
}
static int rank_mod(int h,int start,int n){
    I p=primes[0];
    FOR(i,h)FOR(j,n)a[i][j]=(int)mod(mat[i][j+start],p);
    int rank=0;
    FOR(j,n){
        int b=rank;
        while(b<h&&!a[b][j])b++;
        if(b==h)continue;
        I scale=inv(a[b][j],p);
        for(int d=j;d<n;d++){
            int z=a[rank][d];a[rank][d]=a[b][d];a[b][d]=z;
        }
        for(int i=rank+1;i<h;i++)if(a[i][j]){
            I x=(scale*a[i][j])%p;
            for(int d=j;d<n;d++)a[i][d]=(int)mod(a[i][d]-x*a[rank][d],p);
        }
        rank++;
    }
    return rank;
}
static I poly[3][8][21],bmat[21][21],tmp[21][21];
static void block(int *idx,int n,int type,int repeat){
    FOR(m,8){
        I p=primes[m];
        FOR(i,n)FOR(j,n)bmat[i][j]=(i==j);
        FOR(k,n){
            I tr=0;
            FOR(i,n)FOR(j,n){
                I val=0;
                FOR(h,n)val+=mat[idx[i]][idx[h]]*bmat[h][j];
                tmp[i][j]=mod(val,p);
                if(i==j)tr+=tmp[i][j];
            }
            I coeff=mod(-(tr%p)*inv(k+1,p),p);
            if(repeat&&poly[type][m][k]!=coeff)bad=1;
            poly[type][m][k]=coeff;
            FOR(i,n)FOR(j,n){
                bmat[i][j]=(tmp[i][j]+(i==j?coeff:0))%p;
                if(k==n-1&&bmat[i][j])bad=1;
            }
        }
    }
}
static void spectrum(int id){
    int seen[N],idx[N],count[3]={0,0,0},large=0;
    FOR(i,N)seen[i]=0;
    FOR(i,N)if(!seen[i]){
        int n=1;
        idx[0]=i;seen[i]=1;
        for(int b=0;b<n;b++){
            int row=idx[b],sum=0;
            FOR(j,N){
                int x=mat[row][j];
                sum+=x<0?-x:x;
                if(x&&!seen[j]){
                    seen[j]=1;idx[n++]=j;
                }
            }
            if(sum>large)large=sum;
        }
        int type=n==4?0:n==6?1:n==21?2:-1;
        if(type<0){bad=1;return;}
        block(idx,n,type,count[type]++);
    }
    if(large>=1024)bad=1;
    send("Q24A");put(1);put(id);put(v);put(c);put(y);put(gl);put(gr);
    FOR(i,3)put(count[i]);
    put(large);put(mat[1][D]);put(mat[1][D+55]);
    put(mat[100][D+9]);put(mat[X+10][D+9]);send("\n");
    FOR(m,8){
        send("Q24A");put(2);put(id);put(primes[m]);
        FOR(t,3)FOR(j,(t==0?4:t==1?6:21))put(poly[t][m][j]);
        send("\n");
    }
}
void check_all(void){
    for(r=0;r<=10;r++){
        y=2;c=11-r;v=11;mx=2*y*c;ms=22;gl=1;gr=2;
        build();
        send("Q24A");put(0);put(r);put(r*v*v);put(11*r*ms*c*c/(2*(11-r)));
        put(rank_mod(D,0,D));put(rank_mod(D,D,100));put(rank_mod(N,0,N));send("\n");
    }
    r=10;
    static const int cases[5][5]={
        {11,1,2,1,1},{11,2,4,3,4},{22,1,2,4,3},{22,4,2,2,5},{44,3,3,4,1}};
    FOR(i,5){
        const int *q=cases[i];
        v=q[0];c=q[1];y=q[2];gl=q[3];gr=q[4];
        mx=2*y*c;ms=y*v*v/(11*c);
        build();spectrum(i);
    }
    send(bad?"Q24A fail 1\n":"Q24A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
