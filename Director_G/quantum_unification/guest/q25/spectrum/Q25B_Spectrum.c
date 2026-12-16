/* Q25.B: exact character decomposition on a tetraquadric,
 * plus Cech cochain and residue controls. Indexing starts at one. */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[960];
static int used;
static void append(const char *s){while(*s)line[used++]=*s++;}
static void put(I x){
    char buf[24];int i=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{buf[i++]=(char)('0'+x%10);x/=10;}while(x);
    while(i)line[used++]=buf[--i];
}
static void flush(void){
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=transfer(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
    used=0;
}
static const int V[5][4]={
    {0,0,0,0},{-2,0,1,1},{0,-1,0,1},{1,0,1,-2},{1,1,-2,0}
};
typedef struct {int p,tr[4];} Rep;
static Rep ambient(const int k[4],int shift){
    Rep a={0,{0,0,0,0}};
    int dim=1,n[4];
    for(int i=0;i<4;i++){
        int d=k[i]-shift;
        if(d==-1){a.p=-1;return a;}
        if(d<0){a.p++;d=-d-2;}
        n[i]=d;dim*=d+1;
    }
    for(int m=0;m<dim;m++){
        int x=m,r=a.p;
        int fixed=1;
        for(int j=0;j<4;j++){
            int y=x%(n[j]+1);
            x/=n[j]+1;r+=y;
            if(2*y!=n[j])fixed=0;
        }
        int s=(r&1)?-1:1,t=(a.p&1)?-1:1;
        a.tr[0]++;a.tr[1]+=s;
        if(fixed){a.tr[2]+=t;a.tr[3]+=s*t;}
    }
    return a;
}
static void sector(int type,int i,int j){
    int k[4],degree=0,h[4][4]={{0}};
    append("Q25B sector");put(type);put(i);put(j);
    for(int d=0;d<4;d++){
        k[d]=V[i][d]+(type==3?1:-1)*V[j][d];
        put(k[d]);degree+=k[d];
    }
    if(degree)fail=1;
    Rep r[2]={ambient(k,0),ambient(k,2)};
    if(r[0].p>=0&&r[0].p==r[1].p)fail=1;
    for(int s=0;s<=1;s++){
        int q=r[s].p-s;
        put(r[s].p);
        for(int g=0;g<4;g++)put(r[s].tr[g]);
        if(r[s].p<0)continue;
        if(q<0||q>3){fail=1;continue;}
        for(int c=0;c<4;c++){
            int total=0;
            for(int g=0;g<4;g++){
                int n=c&g;
                total+=((n==1||n==2)?-1:1)*r[s].tr[g];
            }
            if(total<0||total%4)fail=1;
            h[q][c]+=total/4;
        }
    }
    for(int q=0;q<4;q++)for(int c=0;c<4;c++)put(h[q][c]);
    flush();
}
static int basis[4];
static void project(void){
    /* Act on x_i y_j with the negative-factor determinant included. */
    for(int g=0;g<4;g++){
        int m=(g&2)?2:1;
        basis[m]+=(g&2)?-1:1;
    }
    append("Q25B invariant");
    for(int m=0;m<4;m++){basis[m]/=2;put(basis[m]);}
    flush();
}
static void addterm(int e[4][2],int pole,int u,int v,int m){
    e[pole-1][0]--;e[pole-1][1]--;
    e[u-1][m/2]++;e[v-1][m%2]++;
}
static void cech(int i,int j,int l){
    int e[4][2]={{0}},c=basis[i]*basis[j];
    addterm(e,1,3,4,i);addterm(e,4,1,3,j);
    if(l>=0){
        addterm(e,3,1,4,l);
        c*=-basis[l]; /* sort Cech directions 1,4,3 */
    }
    int x=e[0][0],y=e[0][1],sx=0,sy=0;
    if(x>=0)sy=c;
    else if(y>=0)sx=-c;
    if(sy-sx!=c)fail=1;
    append("Q25B primitive");put(i);put(j);put(l);put(c);
    for(int a=0;a<4;a++){put(e[a][0]);put(e[a][1]);}
    put(sx);put(sy);put(sy-sx-c);flush();
}
static void control(void){
    /* Pair H^3(-3,-2,0,-3) with H^1(1,0,-2,1) on the ambient space. */
    int sum=0;
    append("Q25B trace");
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        int e[4][2]={{-1,-1},{-1,-1},{0,0},{-1,-1}};
        e[0][i/2]--;e[3][i%2]--;
        addterm(e,3,1,4,j);
        int r=-1; /* sort 1,2,4,3 */
        for(int k=0;k<4;k++)if(e[k][0]!=-1||e[k][1]!=-1)r=0;
        sum+=r*basis[i]*basis[j];put(r);
    }
    put(sum);flush();
    if(!sum)fail=1;
}
void check_all(void){
    sector(0,0,0);
    for(int i=1;i<=4;i++){
        sector(1,i,0);sector(2,0,i);
        for(int j=1;j<=4;j++){
            if(i<j)sector(3,i,j);
            if(i!=j)sector(4,i,j);
        }
    }
    project();
    for(int i=1;i<=2;i++)for(int j=1;j<=2;j++){
        cech(i,j,-1);
        for(int l=1;l<=2;l++)cech(i,j,l);
    }
    control();
    append(fail ? "Q25B fail 1":"Q25B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
