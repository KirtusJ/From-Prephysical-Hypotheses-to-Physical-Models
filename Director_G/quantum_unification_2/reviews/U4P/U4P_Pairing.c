/* U4P. Line classes and the equivariant wall pairing in the Koszul trace. */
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

static const int D[6][4]={{1,0,0,-3},{0,-1,2,1},{0,0,-1,1},
                          {1,-1,-3,3},{-1,0,3,0},{-1,2,-1,-2}};
static int sg(int n){return n%2?-1:1;}

/* Character multiplicities from paired indices and determinant factors. */
static void term(int row,int twist){
    int q=0,m[4],n=1,dim[4]={0,0,0,0};
    FOR(i,4){
        int k=row<6?D[row][i]:D[row-2][i]-D[0][i];
        if(row==4||row==5)k=-k;
        k-=2*twist;
        m[i]=k<0?-2-k:k;
        n*=1+m[i];q+=k<0;
    }
    FOR(u,n){
        int t=u,s=q;
        FOR(i,4){s+=t%(1+m[i]);t/=1+m[i];}
        int rev=n-1-u;
        if(rev<u)continue;
        FOR(j,2)if(rev!=u||j==q%2)dim[2*(s%2)+j]++;
    }
    send("U4P 0");put(row);put(twist);put(n?q:-1);put(n);
    int total=0;FOR(j,4){put(dim[j]);total+=dim[j];}
    if(total!=n)bad=1;
    send("\n");
}
/* x_a times a dual negative-factor index k, with the representative at a=0. */
static int external(int a,int k,int chi){
    if((1+a+k)%2!=chi/2)return 0;
    return a?-sg(chi):1;
}
/* Trace of one ordered product w,z,x,y. z indexes B and w indexes A. */
static int trace(int ca,int cb,int i,int z,int w){
    int t=0;
    FOR(a,2)FOR(b,2)if(a+b==i)t-=external(a,w,ca)*external(b,z,cb);
    return t;
}
static int M[4][4][3];
static int det(int *a,int *b,int *c){
    int d=0;
    FOR(i,3){
        int j=(i+1)%3,k=(i+2)%3;
        d+=a[i]*(b[j]*c[k]-b[k]*c[j]);
    }
    return d;
}
static void pairing(int rho){
    int count=0,nonzero=0;
    FOR(i,3)FOR(w,2)FOR(z,2){
        if((i+z+w)%2!=rho/2||i>1||(i==1&&w==1))continue;
        int column=2*i+w;count++;
        FOR(ca,4)FOR(cb,4){
            int t=trace(ca,cb,i,z,w)+sg(rho)*trace(ca,cb,2-i,1-z,1-w);
            if((ca^cb)!=rho){if(t)bad=1;}
            else{M[rho][ca][column]=t;nonzero+=t!=0;}
        }
    }
    if(count!=3||nonzero!=8)bad=1;
    FOR(a,4){
        int *m=M[rho][a];
        send("U4P 1");put(rho);put(a);put(rho^a);
        FOR(k,3)put(m[k]);
        put(m[0]+m[1]);send("\n");
        if(m[0]+m[1]!=-2)bad=1;
    }
    send("U4P 2");put(rho);put(nonzero);
    FOR(j,4){
        int *m[3],p=0;
        FOR(i,4)if(i!=j)m[p++]=M[rho][i];
        int v=det(m[0],m[1],m[2]);put(v);
        if(v*v!=256)bad=1;
    }
    send("\n");
}
void check_all(void){
    FOR(i,4){
        int s=0;FOR(j,6)s+=D[j][i];if(s)bad=1;
    }
    FOR(row,8)FOR(k,2)term(row,k);
    FOR(rho,4)pairing(rho);
    int total=0,hits[4][4]={{0}};
    FOR(t,4096){
        int x=t,prod=0,c[6];
        FOR(j,6){c[j]=x%4;prod^=c[j];x/=4;}
        if(prod)continue;
        total++;
        int *f=M[c[0]^c[4]][c[0]];
        hits[c[0]][c[4]]+=f[0]+f[1]!=0;
    }
    send("U4P 3");put(total);
    FOR(i,4)FOR(j,4){put(hits[i][j]);if(hits[i][j]!=64)bad=1;}
    send("\n");
    send(bad?"U4P fail 1\n":"U4P fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
