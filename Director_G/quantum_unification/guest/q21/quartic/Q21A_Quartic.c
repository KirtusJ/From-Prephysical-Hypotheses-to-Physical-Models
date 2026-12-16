/* Q21.A. Hessian by polarization in the null coframe (du,dv,dx,dy).
   3 tensor colors, their 3 gauge pairs, one sextic control. */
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
static I t,k,s,a[6],mat[12][12],red[6][6];
static const I basis[6][6]={
 {0,0,0,0,1,0},{0,0,0,0,0,1}, /* spectator */
 {1,0,0,-1,0,0},{0,1,1,0,0,0}, /* trace-free symmetric */
 {1,0,0,1,0,0},{0,1,-1,0,0,0} /* trace, skew */
};
static I twice(int r,int c,I z){
    /* W entries 0..5 transverse U, 6..8 longitudinal U,
       9..11 longitudinal F for pairs 01,02,12. */
    I W[12],X[3][4][4],total=0,gg=0,hh=0,gh=0,trg=0,trh=0;
    FOR(i,12) W[i]=z*((i==r)+(i==c));
    FOR(i,3){
        FOR(b,4)FOR(d,4)X[i][b][d]=0;
        X[i][1][0]=W[6+i];X[i][0][1]=-W[6+i];
        FOR(b,2){
            X[i][0][2+b]=t*(i==b)+s*W[2*i+b];
            X[i][1][2+b]=W[2*i+b];
            FOR(d,2)X[i][2+b][d]=-X[i][d][2+b];
        }
    }
    int f=9;
    FOR(i,3)FOR(j,3){
        I g=0,h=0;
        /* Raising exchanges slots 0 and 1. */
        FOR(b,4)for(int d=b+1;d<4;d++){
            g+=X[i][b][d]*X[j][b<2?1-b:b][d<2?1-d:d];
        }
        h=X[i][0][1]*X[j][2][3]+X[i][2][3]*X[j][0][1]
         -X[i][0][2]*X[j][1][3]-X[i][1][3]*X[j][0][2]
         +X[i][0][3]*X[j][1][2]+X[i][1][2]*X[j][0][3];
        if(i==j){trg+=g;trh+=h;}
        gg+=g*g;hh+=h*h;gh+=g*h;
        if(i<j){
            I cvu=0;
            FOR(b,4){
                int d=b<2?1-b:b;
                cvu+=X[i][1][b]*X[j][0][d]-X[i][0][b]*X[j][1][d];
            }
            total+=W[f]*W[f]+2*k*W[f]*cvu;f++;
        }
    }
    return total-trg+2*(a[0]*trg*trg+a[1]*gg+a[2]*trh*trh+
                         a[3]*hh+a[4]*trg*trh+a[5]*gh+trg*trg*trg);
}
static I q(int i,int j){
    /* Exact second derivative for degree <= 6, divide out the factor 2. */
    I n=2*(twice(i,j,3)+twice(i,j,-3))-27*(twice(i,j,2)+twice(i,j,-2))
        +270*(twice(i,j,1)+twice(i,j,-1))-490*twice(i,j,0);
    if(n%360)bad=1;
    return n/360;
}
static void sample(int j,int l){
    t=j==0?0:2;k=j%5==0?0:1+j%2;
    FOR(i,6)a[i]=j<8?(i+2==j):((j*5+i*3+j*i)%7-3);
    I b=a[1]+a[3];
    s=l==0?0:l==1?-1:l==2?(4*b-k*k)*t*t/2:4*b*t*t;
    FOR(i,12)mat[i][i]=q(i,-1);
    FOR(i,12)for(int r=i+1;r<12;r++){
        I z=q(i,r)-mat[i][i]-mat[r][r];
        if(z%2)bad=1;
        mat[i][r]=mat[r][i]=z/2;
    }
    FOR(i,6)FOR(r,6){
        if(mat[6+i][6+r]!=(i==r))bad=1;
        I z=mat[i][r];
        FOR(d,6)z-=mat[i][6+d]*mat[6+d][r];
        red[i][r]=z;
    }
    I out[6][6];
    FOR(i,6)FOR(r,6){
        I z=0,norm=i<2?1:2;
        FOR(h,6)FOR(d,6)z+=basis[i][h]*red[h][d]*basis[r][d];
        if(z%norm || (i!=r&&(i<4||r<4)&&z))bad=1;
        out[i][r]=z/norm;
    }
    if(out[0][0]!=out[1][1]||out[2][2]!=out[3][3])bad=1;
    if((l==2&&out[0][0])||(l==3&&out[2][2]))bad=1;
    send("Q21A");put(j);put(l);put(t);put(k);put(s);put(mat[4][10]);
    put(out[0][0]);put(out[2][2]);put(out[4][4]);put(out[5][5]);put(out[4][5]);
    send("\n");
}
void check_all(void){
    FOR(j,18)FOR(l,4)sample(j,l);
    send(bad?"Q21A fail 1\n":"Q21A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
