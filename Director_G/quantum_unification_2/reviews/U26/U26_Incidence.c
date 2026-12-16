/* U26. First variation of two rows on the moving y-lines.
   One finite field, smooth torus witnesses. Character h selects the
   two specified tails of p, c selects the 4-6 character.
   No file reads, floating point, clock, random input, or network. */
static int fail;
static long syscall3(long sys,long a,const char *s,long n) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[180];
static int used;
static void start(const char *s) {
    used=0;
    while(*s)line[used++]=*s++;
}
static void put(int n) {
    char b[16];int t=0;
    line[used++]=' ';
    if(n<0){line[used++]='-';n=-n;}
    do{b[t++]=(char)('0'+n%10);n/=10;}while(n);
    while(t)line[used++]=b[--t];
}
static void finish(int dot) {
    if(dot){line[used++]=' ';line[used++]='.';}
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=syscall3(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
}
enum {p=157, limit=96, width=42};
static const int P[2][2][2][2]={
    {{{5,2},{4,7}},{{4,1},{2,2}}},
    {{{2,2},{1,4}},{{7,4},{2,5}}}
};
static int X[limit],Z[limit],W[limit],count,inv[p],root[p];
static int mod(int a){a%=p;return a<0?a+p:a;}
static int powr(int x,int d){int v=1;for(int i=0;i<d;i++)v=v*x%p;return v;}
static int bil(int k,int h,int a,int b) {
    return mod(P[0][k][0][h]+P[1][k][0][h]*a+P[0][k][1][h]*b+P[1][k][1][h]*a*b);
}
static void census(void) {
    for(int u=1;u<p;u++){inv[u]=powr(u,p-2);root[u*u%p]=u;}
    int smooth=0;
    /* Keep the least x in {x,-x,1/x,-1/x}. At x^4=1 break ties in z,w. */
    for(int x=1;2*x<p;x++)for(int z=1;z<p;z++){
        int a=x*x%p,b=z*z%p;
        int A=bil(0,0,a,b),B=bil(0,1,a,b),C=bil(1,0,a,b),D=bil(1,1,a,b);
        if(mod(A*D-B*C))continue;
        int d=B?mod(-A*inv[B]):mod(-C*inv[D]);
        if(!root[d] || mod(A+B*d) || mod(C+D*d))continue;
        for(int i=0;i<2;i++){
            int w=i?root[d]:p-root[d],ok=1;
            for(int j=-1;j<=1;j+=2) {
                int u=mod(j*inv[x]),v=mod(j*inv[z]),s=mod(j*inv[w]);
                if(u<x || (u==x && (v<z || (v==z && s<w))))ok=0;
            }
            if(!ok)continue;
            /* Jacobian in square coordinates is enough on the torus. */
            int jac[2][3];
            for(int k=0;k<2;k++){
                jac[k][0]=mod(bil(k,0,1,b)-bil(k,0,0,b)+(bil(k,1,1,b)-bil(k,1,0,b))*d);
                jac[k][1]=mod(bil(k,0,a,1)-bil(k,0,a,0)+(bil(k,1,a,1)-bil(k,1,a,0))*d);
                jac[k][2]=bil(k,1,a,b);
            }
            int good=0;
            for(int k=0;k<3;k++){
                int l=(k+1)%3;
                if(mod(jac[0][k]*jac[1][l]-jac[0][l]*jac[1][k]))good=1;
            }
            if(count>=limit){fail=1;return;}
            X[count]=x;Z[count]=z;W[count++]=w;smooth+=good;
        }
    }
    start("U26 points");put(p);put(count);put(smooth);finish(1);
    if(count!=60 || smooth!=count)fail=1;
}
/* Matrices are row-major. The last six columns test the deliberately
   restricted perturbation. */
static int mat[limit][width],image[limit][width],pivot[width];
static int ka[12][12],kr[12][12];
static int rref(int m,int n) {
    int k=0;
    for(int j=0;j<n && k<m;j++){
        int i=k;
        while(i<m && !mat[i][j])i++;
        if(i==m)continue;
        int v=inv[mat[i][j]];
        for(int t=j;t<n;t++){
            int s=mat[i][t];
            mat[i][t]=mat[k][t];mat[k][t]=mod(s*v);
        }
        for(i=0;i<m;i++)if(i!=k && mat[i][j]){
            int u=mat[i][j];
            for(int t=j;t<n;t++)mat[i][t]=mod(mat[i][t]-mat[k][t]*u);
        }
        pivot[k++]=j;
    }
    return k;
}
static int nullspace(int m,int n,int out[12][12]) {
    int rank=rref(m,n),row=0;
    for(int j=0;j<n;j++){
        int used=0;
        for(int i=0;i<rank;i++)if(pivot[i]==j)used=1;
        if(used)continue;
        for(int i=0;i<n;i++)out[row][i]=i==j;
        for(int i=0;i<rank;i++)out[row][pivot[i]]=mod(-mat[i][j]);
        row++;
    }
    return row;
}
static int rank_image(int n,int offset) {
    for(int i=0;i<count;i++)for(int j=0;j<n;j++)
        mat[i][j]=image[i][j+(j>=30?offset:0)];
    return rref(count,n);
}
static const int tail[2][2][3]={{{0,1,0},{2,0,3}},{{1,0,2},{0,3,0}}};
/* Without a point (u<0), build the two kernel tests. With one, evaluate
   the projected cochains against the two computed bases. */
static void alphas(int c,int u,int out[6][2]){
    int col=0;
    for(int j=0;j<2;j++)for(int n=0;n<3;n++)for(int v=0;v<4;v++){
        if(((j+n+v)&1)!=c/2)continue;
        for(int swap=0;swap<2;swap++){
            int k=swap?1-j:j, t=swap?2-n:n, l=swap?3-v:v;
            int sign=swap && (c&1)?-1:1;
            for(int i=0;i<2;i++)for(int a=0;a<2;a++){
                if(u<0){
                    if(t==1)continue;
                    int r=12*i+6*k+l+2*a;
                    mat[r][col]=mod(mat[r][col]+sign*P[i][swap][t/2][a]);
                }else if(t<2){
                    int y=mod(sign*P[i][swap][1][a]*powr(X[u],2*i)*powr(Z[u],1-t));
                    y=mod(y*powr(W[u],l+2*a));
                    for(int d=0;d<6;d++)out[d][k]=mod(out[d][k]+ka[d][col]*y);
                }
            }
        }
        col++;
    }
    if(col!=12)fail=1;
}
static void es(int c,int h,int u,int out[5][2]){
    int col=0;
    for(int k=0;k<2;k++)for(int l=2;l<=3;l++)for(int v=0;v<4;v++){
        if(((k+l+v)&1)!=(c^h)/2)continue;
        if(u<0) {
            /* k=0 output. For k=1 reverse both inputs. */
            int sign=k && (c&1)?-1:1;
            for(int j=0;j<=2;j++){
                int m=k?5-v-j:v+j;
                mat[m][col]=mod(sign*tail[h/2][l-2][j]);
            }
        }else{
            int s=((c^h)&1)?1:-1;
            int b=mod(X[u]*powr(Z[u],l)*powr(W[u],v));
            int a=mod(s*powr(Z[u],3-l)*powr(W[u],3-v));
            for(int j=0;j<5;j++){
                out[j][k]=mod(out[j][k]+kr[j][col]*b);
                out[j][1-k]=mod(out[j][1-k]+kr[j][col]*a);
            }
        }
        col++;
    }
    if(col!=8)fail=1;
}
static void extras(int h,int u){
    int x=X[u],z=Z[u],w=W[u],a=x*x%p,b=z*z%p,d=w*w%p;
    int q[2][2][2];
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<2;k++)
        q[i][j][k]=mod(P[i][j][k][0]+P[i][j][k][1]*d);
    int e2=0,e4=0;
    for(int j=0;j<2;j++){
        int s=j?-1:1;
        e4+=s*q[0][j][1]*q[1][1-j][1];
        for(int i=0;i<2;i++)e2+=s*q[0][j][i]*q[1][1-j][1-i];
    }
    e2=mod(e2);e4=mod(e4);
    int t[4];
    t[0]=mod(z*(e2+b*e4));t[1]=mod(e2+b*e4);t[2]=mod(z*e4);t[3]=e4;
    int g0=mod(z*(1+a*d));
    int g=mod(g0+2*z*(a+d)+3*w*(1+a*b)+4*w*(a+b));
    int col=30,sign=(h&1)?-1:1;
    for(int i=0;i<4;i++)for(int j=0;j<3;j++)if(((i+j+1)&1)==h/2){
        int v=mod(t[i]*powr(w,j)+sign*x*t[3-i]*powr(w,2-j));
        image[u][col]=mod(g*v);
        image[u][6+col++]=mod(g0*v);
    }
}
static void audit(int c,int h) {
    for(int i=0;i<24;i++)for(int j=0;j<12;j++)mat[i][j]=0;
    alphas(c,-1,0);
    int a=nullspace(24,12,ka);
    for(int i=0;i<6;i++)for(int j=0;j<8;j++)mat[i][j]=0;
    es(c,h,-1,0);
    int r=nullspace(6,8,kr);
    if(a!=6||r!=5){fail=1;return;}
    for(int u=0;u<count;u++){
        int A[6][2],B[5][2];
        for(int j=0;j<2;j++){
            for(int i=0;i<6;i++)A[i][j]=0;
            for(int i=0;i<5;i++)B[i][j]=0;
        }
        alphas(c,u,A);es(c,h,u,B);
        int col=0;
        for(int i=0;i<6;i++)for(int j=0;j<5;j++)
            image[u][col++]=mod(A[i][0]*B[j][1]-A[i][1]*B[j][0]);
        extras(h,u);
    }
    int s=rank_image(30,0),full=rank_image(36,0),control=rank_image(36,6);
    if(s!=14||full!=18||control!=16)fail=1;
    start("U26 ranks");put(c);put(h);put(a);put(r);put(s);put(full);put(control);finish(1);
}
void check_all(void) {
    census();
    if(!fail)for(int c=0;c<4;c++)for(int h=0;h<4;h++)audit(c,h);
    start(fail?"U26 fail 1":"U26 fail 0");finish(0);
    syscall3(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
