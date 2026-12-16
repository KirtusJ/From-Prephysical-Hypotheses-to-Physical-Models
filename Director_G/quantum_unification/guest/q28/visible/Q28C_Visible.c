/* Director Codex / Vertex. Q28.C.
 * Full Laurent monomial spaces, finite-field constraints for invariants,
 * and both parity blocks of the involution on even first degrees.
 */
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
static void field(int v) {
    char a[20]; int n=0;
    row[pos++]=' ';
    if (v<0) { row[pos++]='-'; v=-v; }
    do { a[n++]=(char)('0'+v%10); v/=10; } while (v);
    while (n) row[pos++]=a[--n];
}


static void finish(void) { row[pos++]='\n'; output(row,pos); pos=0; }

static const int V[4][4]={{-3,-1,2,2},{1,1,0,-2},{1,-1,-1,1},{1,1,-1,-1}};
static const int U[3][4]={{0,-2,1,1},{0,0,1,-1},{0,2,-2,0}};
static const int twist[4]={-1,1,-1,1};
static int poly(const int e[4]){
    static const int squares[8]={2,3,5,7,11,13,17,19};
    int j=0,m=0;
    for(int i=0;i<4;++i){
        if(e[i]<0 || e[i]>2)return 0;
        j=10*j+e[i];
        if(e[i]==2)m+=1<<i;
    }
    if(j==101 || j==2121 || j==112 || j==2110)return 29;
    for(int i=0;i<4;++i)if(e[i]==1)return 0;
    return squares[m<8 ? m : 15-m];
}
typedef struct {int e[64][4],n,q;} Space;
static void make(Space *s,const int *k,int shift){
    int span[4];
    s->n=1;s->q=0;
    for(int i=0;i<4;++i){
        int x=k[i]-shift;
        span[i]=x<0 ? -x-1 : x+1;
        s->q+=(x<0);
        s->n*=span[i];
    }
    if(s->n>64){++errors;s->n=0;}
    for(int j=0;j<s->n;++j){
        int t=j;
        for(int r=3;r>=0;--r){
            int x=t%span[r];
            t/=span[r];
            s->e[j][r]=(k[r]<shift) ? -1-x : x;
        }
    }
}
static int table[192][64],prime;
static int rank(int h,int n){
    int r=0;
    for(int j=0;j<n;++j){
        int w=r;
        while(w<h && !table[w][j])++w;
        if(w==h)continue;
        if(w!=r)for(int c=j;c<n;++c){
            int t=table[r][c];table[r][c]=table[w][c];table[w][c]=t;
        }
        for(int i=r+1;i<h;++i)if(table[i][j]){
            int t=table[i][j];
            for(int c=j;c<n;++c)table[i][c]=
                (table[r][j]*table[i][c]-t*table[r][c])%prime;
        }
        ++r;
    }
    return r;
}
static int dim(const Space *s,int chi,int parity,const Space *target){
    int n=s->n,h=2*n+(target ? target->n : 0);
    for(int i=0;i<h;++i)for(int j=0;j<n;++j)table[i][j]=0;
    for(int i=0;i<n;++i){
        const int *e=s->e[i];
        int sign=1;
        for(int l=0;l<4;++l)if(e[l]%2)sign=-sign;
        if(sign<0 || (parity && (e[0]%2 ? -1:1)!=parity))table[i][i]=1;
        table[n+i][i]=1;
        table[n+i][n-1-i]-=chi*((s->q%2) ? -1:1);
        if(target)for(int j=0;j<target->n;++j){
            int powers[4];
            for(int b=0;b<4;++b)powers[b]=target->e[j][b]-e[b];
            table[2*n+j][i]=poly(powers);
        }
    }
    return n-rank(h,n);
}
static void cohomology(int a,int b,int op){
    int chi=twist[a]*(op ? twist[b]:1),k[4];
    for(int i=0;i<4;++i)k[i]=V[a][i]+op*V[b][i];
    Space x,y;
    make(&x,k,2);make(&y,k,0);
    for(int parity=op ? -1 : 0;parity<=1;parity+=2){
        int d=dim(&x,chi,parity,0),f=dim(&y,chi,parity,0);
        int r=(x.q==y.q) ? d-dim(&x,chi,parity,&y) : 0;
        if(r<0 || r>d || r>f)++errors;
        output("Q28C H",6);field(prime);field(a);field(b);field(op);field(parity);
        field(d);field(f);field(r);
        for(int q=0;q<4;++q)field((x.q==q+1 ? d-r : 0)+(y.q==q ? f-r : 0));
        finish();
    }
}
static void sweep(int p){
    prime=p;
    cohomology(0,0,-1);
    for(int a=0;a<4;++a){
        cohomology(a,0,0);
        for(int b=0;b<4;++b){
            if(a!=b)cohomology(a,b,-1);
            if(a<b)cohomology(a,b,1);
        }
    }
}
static void cups(void){
    int c[4]={0,-1,0,1},ad[2][4]={{-1,0,1,0},{-1,0,0,1}};
    int bd[2][2][4]={
        {{0,0,-1,-1},{0,0,-2,-4}},
        {{0,0,-1,-3},{0,0,-2,-2}}
    };
    for(int b=0;b<2;++b){
        int value=0;
        for(int i=0;i<2;++i)for(int j=0;j<2;++j){
            int ok=1;
            for(int k=0;k<4;++k)
                if(c[k]+ad[i][k]+bd[b][j][k]!=-1)ok=0;
            value-=ok; /* overlaps in order 2,1,3,4 */
        }
        output("Q28C T",6);field(b);field(value);finish();
        if(value!=-2*b)++errors;
    }
}
static void slopes(int visible,int t,int shifted){
    const int (*rows)[4]=visible ? V : U;
    const int delta[4]={-4,12,8,0};
    const int d[4]={-13-2*t,-12,-25-3*t,0};
    int n=visible ? 4:3;
    int mu[4]={0,0,0,0};
    for(int i=0;i<n;++i)for(int a=0;a<4;++a)
        mu[i]+=rows[i][a]*(d[a]+(visible ? 1:-1)*shifted*delta[a]);
    output("Q28C W",6);field(visible);field(t);field(shifted);
    for(int i=0;i<n;++i)field(mu[i]);
    finish();
    for(int m=1;m<(1<<n)-1;++m){
        int total=0,closed=1;
        for(int i=0;i<n;++i)if((m>>i)&1){
            total+=mu[i];
            if(visible){
                if(i==0 && !(m&2))closed=0;
                if(t && i==2 && !(m&2))closed=0;
                if(t && i==3 && !(m&4))closed=0;
            }else{
                if(i==2 && !(m&1))closed=0;
                if(i==0 && !(m&2))closed=0;
            }
        }
        output("Q28C L",6);field(visible);field(t);field(shifted);
        field(m);field(closed);field(total);finish();
        if(closed && (t || !visible) && total>=0)++errors;
    }
}
void check_all(void){
    sweep(101);sweep(1009);
    cups();
    for(int v=0;v<2;++v)for(int t=0;t<2;++t)for(int k=0;k<2;++k)slopes(v,t,k);
    output(errors ? "Q28C fail 1\n" : "Q28C fail 0\n",12);
    transfer(60,errors!=0,0,0);
    for (;;) {}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
