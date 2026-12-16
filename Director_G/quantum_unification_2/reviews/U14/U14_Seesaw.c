/* Director Codex / Vertex. U14.
 * Independent small-integer Casimir contractions, vertex enumeration and
 * extremal feedback coefficients. No inputs from the host verifier. */
static int errors;

static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void output(const char *s,long n) {
    while (n>0) {
        long k=transfer(1,1,s,n);
        if (k<=0 || k>n) { ++errors; return; }
        s+=k; n-=k;
    }
}
static char row[220];
static int pos;
static void field(long v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }


#define LABEL(x) output("U14 " x, sizeof("U14 " x)-1)
static const long K[3]={-5,3,2}, J[3]={-1,3,-2};
static long dot(const long *a,const long *b) {
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
}
static long c5[5][3];
static void contractions(void) {
    /* (6Y, doublet, (anti)triplet). Q,U,D,L,E,N,Hu,Hd,Hc */
    const int rep[9][3]={{1,1,1},{-4,0,1},{2,0,1},{-3,1,0},{6,0,0},
                          {0,0,0},{3,1,0},{-3,1,0},{-2,0,1}};
    const int index[5][3]={{1,0,6},{2,0,7},{4,3,7},{5,3,6},{5,2,8}};
    const long dim[3]={1,3,8};
    for(int i=0;i<5;i++) {
        long sum[3]={0,0,0};
        int charge=0, weak=0, color=0;
        for(int j=0;j<3;j++){
            const int *q=rep[index[i][j]];
            charge+=q[0]; weak+=q[1]; color+=q[2];
            sum[0]+=q[0]*q[0]; sum[1]+=45*q[1]; sum[2]+=80*q[2];
        }
        if(charge || weak%2 || color%2) ++errors;
        long count=(weak?2:1)*(color?3:1);
        LABEL("group"); field(i);
        for(int a=0;a<3;a++) {
            if((count*sum[a])%(6*dim[a])) ++errors;
            field(c5[i][a]=count*sum[a]/(6*dim[a]));
        }
        field(dot(K,c5[i]));field(dot(J,c5[i]));finish();
    }
}

typedef struct { long n,d; } quotient;
static long gcd(long a,long b) {
    while(b){long r=a%b;a=b;b=r;}
    return a;
}
static void update(quotient *q,long n,long d,int sign) {
    if(!q->d || sign*(n*q->d-q->n*d)>0){
        long g=gcd(n,d);
        q->n=n/g; q->d=d/g;
    }
}
static long det(long m[3][3]) {
    long r=0;
    for(int i=0;i<3;i++) {
        int j=(i+1)%3,k=(i+2)%3;
        r+=m[0][i]*(m[1][j]*m[2][k]-m[2][j]*m[1][k]);
    }
    return r;
}
static void poly(int id,int lo,int mid,int hi,int law,int cap) {
    const long a[3][3]={{1,10,100},{1,1,1},{1,2,4}};
    const long b[3][3]={{4,30,200},{2,2,2},{3,4,4}};
    long s=lo+mid+hi, w=2*hi-s;
    long A[8][4]={{-1,0,0,-lo},{0,-1,0,-lo},{0,0,-1,-lo},
                  {1,-1,-1,w},{-1,1,-1,w},{-1,-1,1,w},
                  {-1,-1,-1,-s},{a[law][0],a[law][1],a[law][2],cap}};
    quotient q[3]={{0,0},{0,0},{0,0}};
    for(int i=0;i<6;i++) for(int j=i+1;j<7;j++) for(int k=j+1;k<8;k++){
        int index[3]={i,j,k};
        long h[3][3], n[3];
        for(int t=0;t<3;t++)for(int u=0;u<3;u++)h[t][u]=A[index[t]][u];
        long d=det(h);
        if(!d) continue;
        for(int u=0;u<3;u++){
            for(int t=0;t<3;t++)h[t][u]=A[index[t]][3];
            n[u]=(d<0?-1:1)*det(h);
            for(int t=0;t<3;t++)h[t][u]=A[index[t]][u];
        }
        if(d<0)d=-d;
        int ok=1;
        for(int t=0;t<8;t++)if(dot(A[t],n)>d*A[t][3])ok=0;
        if(!ok)continue;
        long f=dot(b[law],n);
        update(q,f,d,-1);
        update(q+1,f,d,1);
        if(dot(a[law],n)==cap*d)update(q+2,f,d,-1);
    }
    LABEL("cap");field(id);field(law);field(cap);
    for(int i=0;i<3;i++){field(q[i].n);field(q[i].d);}
    finish();
}

static void feedback(int k) {
    /* 25 B, and gauge box corners in hundredths of g^2 */
    const long B25[3][3]={{199,135,440},{45,625,600},{55,225,350}};
    long a[3]={k&1?47:31,k&2?46:39,k&4?58:42};
    long v[3];
    for(int i=0;i<3;i++) {
        long c[3]={B25[0][i],B25[1][i],B25[2][i]};
        if(dot(K,c)%25)++errors;
        v[i]=dot(K,c)/25*a[i]*a[i];
    }
    LABEL("corner");field(k);
    for(int i=0;i<4;i++)field(dot(v,c5[i]));
    for(int i=0;i<3;i++) {
        long c[3]={B25[0][i],B25[1][i],B25[2][i]};
        field(dot(v,c));
    }
    finish();
}
void check_all(void) {
    contractions();
    const int caps[]={5400,5452,5453,10000,14560,51189,51190,57988};
    for(int i=0;i<8;i++)poly(i,40,95,502,0,caps[i]);
    poly(8,0,86,501,0,57988);
    poly(9,40,40,40,0,57988);
    poly(10,40,95,502,1,2000);
    poly(11,40,95,502,2,2500);
    for(int i=0;i<8;i++)feedback(i);
    output(errors?"U14 fail 1\n":"U14 fail 0\n",11);
    transfer(60,errors!=0,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
