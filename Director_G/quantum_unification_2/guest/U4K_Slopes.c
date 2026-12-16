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
    out("U4K");out(line);used=0;
}




/* Fixed root products. All 32 inputs fail the one-factor arithmetic test.
   Check real feasibility of all nonzero hidden Grams and the exact residual.
   Local symbols and the holomorphic descent checks run on the parent. */
static const I cases[][28]={
  {122,6,6,14,94,0,-7,-5,9,7,7,1,-2,1,2,-3,-1,0,2,-5,-1,2,0,-5,1,1,0,60},
  {122,6,6,14,94,0,-7,-5,9,7,7,1,-2,1,2,-3,-1,0,2,-5,0,-1,0,7,1,0,-1,60},
  {122,6,6,14,94,0,-7,-5,9,7,7,1,-2,1,2,-3,-1,2,0,-5,0,-1,0,7,1,0,-1,60},
  {122,6,6,14,94,0,-7,-5,9,7,7,1,-1,0,2,-5,-1,2,0,-5,0,-1,0,7,0,-1,-1,60},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,-1,2,-1,-2,2,-2,-1,-1,1,0,-1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,-1,2,-1,-2,3,-2,-5,2,1,-1,0,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,-1,2,0,-5,2,-2,-1,-1,1,0,-1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,-1,2,0,-5,3,-2,-5,2,1,-1,-1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,0,-1,0,7,0,-1,3,-2,-1,1,-1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,0,-1,0,7,0,-1,3,-2,0,0,-1,60},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,0,-1,0,7,2,-2,-1,-1,-1,0,-1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,0,-1,0,7,2,-2,-1,-1,0,0,0,60},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,0,-1,3,-2,2,-2,-1,-1,0,0,0,60},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,0,-1,3,-2,2,-2,-1,-1,1,0,1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-2,2,3,-5,2,-2,-1,-1,3,-2,-5,2,0,-1,1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-1,2,-1,-2,2,-2,-1,-1,3,-2,-5,2,-1,0,1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,-1,2,0,-5,2,-2,-1,-1,3,-2,-5,2,-1,-1,1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,0,-1,0,7,0,-1,3,-2,2,-2,-1,-1,-1,-1,1,28},
  {145,6,6,26,66,-4,-9,1,9,7,3,1,0,-1,0,7,0,-1,3,-2,2,-2,-1,-1,-1,0,0,60},
  {149,6,6,30,30,-3,-10,1,3,3,1,1,-1,2,-2,-1,1,1,-4,-2,2,-1,-2,-1,1,0,0,60},
  {149,6,6,30,30,-3,-10,1,3,3,1,1,-1,2,-1,-2,1,1,-2,-4,2,-1,-1,-2,0,0,1,60},
  {152,6,6,30,30,-3,-7,-2,3,3,1,1,-2,1,5,-2,-1,2,-2,-1,2,-1,-2,-1,1,0,0,60},
  {152,6,6,30,30,-3,-7,-2,3,3,1,1,-1,2,-1,-2,1,-2,-2,5,2,-1,-1,-2,0,0,1,60},
  {157,6,6,38,102,-5,-9,2,15,13,3,1,-2,2,3,-5,0,0,-3,9,2,-2,-1,-1,0,0,0,60},
  {157,6,6,38,102,-5,-9,2,15,13,3,1,-2,2,3,-5,0,1,-3,-4,2,-2,-1,-1,0,0,0,112},
  {157,6,6,38,102,-5,-9,2,15,13,3,1,-2,2,3,-5,0,1,-2,-7,2,-2,-1,-1,1,0,1,28},
  {157,6,6,38,102,-5,-9,2,15,13,3,1,-2,2,3,-5,1,0,-4,-3,2,-2,-1,-1,0,0,0,112},
  {193,6,8,26,96,-6,0,-6,13,12,3,1,0,0,-3,9,1,0,-3,-4,2,-2,0,-2,0,0,1,112},
  {193,6,8,26,96,-6,0,-6,13,12,3,1,1,0,-3,-4,1,0,-2,-7,2,-2,0,-2,0,1,0,112},
  {193,6,8,26,96,-6,0,-6,13,12,3,1,1,0,-3,-4,1,0,-2,-7,2,-2,0,-2,1,1,0,112},
  {193,6,8,26,96,-6,0,-6,13,12,3,1,1,0,-3,-4,1,0,-2,-7,2,-2,0,-2,1,1,1,112},
  {195,6,8,32,90,-6,-6,0,15,12,3,1,0,0,-3,9,1,0,-4,-3,2,-2,-2,0,0,0,1,112},
};

static I small_det(I p,I q,I r,I a,I b,I c){
    return p*q*r+2*a*b*c-p*c*c-q*b*b-r*a*a;
}
static int valid(I G[3][3],I B[4][4],const I *z,const I *k){
    /* Full visible Gram. After each pivot the trailing entries are bordered
       minors. Omit a zero row only if every entry on it is zero. */
    I A[6][6];
    for(int i=0;i<3;++i)for(int j=0;j<3;++j){
        A[i][j]=G[i][j]-B[i][j];
        A[3+i][3+j]=i==j?2:k[i+j-1];
        A[3+i][j]=A[j][3+i]=z[4*i+j];
    }
    I d=1;
    for(int i=0;i<6;++i){
        I p=A[i][i];
        if(p<0)return 0;
        if(!p){
            for(int j=i+1;j<6;++j)if(A[i][j])return 0;
            continue;
        }
        for(int j=i+1;j<6;++j)for(int l=j;l<6;++l){
            if(A[j][l]<-10000000 || A[j][l]>10000000 || p>10000000 ||
               A[i][j]<-10000000 || A[i][j]>10000000 ||
               A[i][l]<-10000000 || A[i][l]>10000000)return -1;
            I m=A[j][l]*p-A[i][j]*A[i][l];
            if(m%d)return -1;
            A[j][l]=m/d;
        }
        d=p;
    }
    return 1;
}

static I residual(I B[4][4],I G[3][3],I det){
    I C[4],v[4],s=0;
    for(int i=0;i<4;++i){
        C[i]=-12;
        for(int j=0;j<4;++j)for(int k=j+1;k<4;++k)
            if(i!=j && i!=k)C[i]-=2*B[j][k];
    }
    for(int i=0;i<4;++i){
        v[i]=0;
        for(int j=0;j<4;++j)v[i]+=B[i][j]*C[j];
        s+=C[i]*v[i];
    }
    s*=det;
    for(int i=0;i<3;++i)for(int j=0;j<3;++j){
        int a=(i+1)%3,b=(i+2)%3,c=(j+1)%3,d=(j+2)%3;
        s-=v[i]*v[j]*(G[a][c]*G[b][d]-G[a][d]*G[b][c]);
    }
    return s;
}
static int run_case(int n){
    const I *t=cases[n]+1,*h=t+7,*z=t+11,*k=t+23;
    I G[3][3]={{t[0],t[4],t[5]},{t[4],t[1],t[6]},{t[5],t[6],t[2]}};
    I det=small_det(t[0],t[1],t[2],t[4],t[5],t[6]);
    if(h[3]!=1 || det<=0 || t[0]>6 || t[1]>8 || t[2]>38 || t[3]>102)return 1;
    I cnt=0,marked=0,zero=0,extra=0,best=-1,sum=0;
    for(I p=0;p<=t[0];p+=2)for(I q=0;q<=t[1];q+=2)for(I a=-7;a<=7;++a){
        if(a*a>p*q || (t[4]-a)*(t[4]-a)>(t[0]-p)*(t[1]-q))continue;
        for(I r=0;r<=t[2];r+=2)for(I b=-16;b<=16;++b){
            if(b*b>p*r || (t[5]-b)*(t[5]-b)>(t[0]-p)*(t[2]-r))continue;
            for(I c=-18;c<=18;++c){
                if(!(p+q+r) || c*c>q*r || (t[6]-c)*(t[6]-c)>(t[1]-q)*(t[2]-r))continue;
                if(small_det(p,q,r,a,b,c)<0)continue;
                I B[4][4]={{p,a,b,0},{a,q,c,0},{b,c,r,0},{0,0,0,0}};
                for(int i=0;i<3;++i){
                    for(int j=0;j<3;++j)B[i][3]-=B[i][j]*h[j];
                    B[3][i]=B[i][3];
                    B[3][3]-=B[i][3]*h[i];
                }
                if(B[3][3]<0 || B[3][3]>t[3])continue;
                int ok=valid(G,B,z,k);
                if(ok<0)return 1;
                if(!ok)continue;
                ++cnt;
                int lift=1;
                I all=0;
                for(int i=0;i<4;++i){
                    I row=0;
                    for(int j=0;j<4;++j)row+=B[i][j];
                    if(row%2)lift=0;
                    all+=row;
                }
                I val=residual(B,G,det);
                if(val<0)return 1;
                if(lift && !(all%8)){
                    ++marked;
                    if(!val)++zero;
                    if(best<0 || val<best)best=val;
                    sum+=val;
                }else if(!val)++extra;
            }
        }
    }
    if(!marked)return 1;
    put(n+1);put(cases[n][0]);put(cnt);put(marked);put(zero);put(extra);
    put(best);put(det);put(sum);flush();
    return 0;
}
static int experiment(void){
    if(sizeof(cases)/sizeof(cases[0])!=32)return 1;
    for(int j=0;j<32;++j)if(run_case(j)){out("U4K fail 1\n");return 1;}
    out("U4K fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
