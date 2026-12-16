/* Q28.A. Alternative hidden extension, wedge obstructions and two-sector stability. */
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

static const int U[3][4]={{0,-2,1,1},{0,0,1,-1},{0,2,-2,0}};
static const int V[4][4]={{-3,-1,2,2},{1,1,0,-2},{1,-1,-1,1},{1,1,-1,-1}};
/* Homogeneous Laurent weights. The three exponents are on y2,y3,y4.
   The corresponding total degrees are U_i - U_j. */
typedef struct {int i,j,d,e,f,c;} Term;
typedef struct {int n; Term t[48];} Matrix;
static Matrix v,h[2],vh,hv,w,u,lin;
static void insert(Matrix *m,int i,int j,int d,int e,int f,int c){
    FOR(r,m->n){
        Term *t=&m->t[r];
        if(t->i==i&&t->j==j&&t->d==d&&t->e==e&&t->f==f){
            t->c+=c;return;
        }
    }
    if(m->n==48){bad=1;return;}
    Term *t=&m->t[m->n++];
    t->i=i;t->j=j;t->d=d;t->e=e;t->f=f;t->c=c;
}
static void times(Matrix *out,const Matrix *a,const Matrix *b){
    out->n=0;
    FOR(r,a->n)FOR(s,b->n){
        const Term *x=&a->t[r],*y=&b->t[s];
        if(x->j==y->i)insert(out,x->i,y->j,x->d+y->d,x->e+y->e,
                             x->f+y->f,x->c*y->c);
    }
}
static int gap(const Matrix *a,const Matrix *b,int inverse){
    w.n=0;
    FOR(r,a->n){
        const Term *t=&a->t[r];
        insert(&w,t->i,t->j,t->d,t->e,t->f,t->c);
    }
    /* Used only when the inverse is 1 minus a square-zero correction. */
    FOR(r,b->n){
        const Term *t=&b->t[r];
        int sign=inverse&&t->i!=t->j?1:-1;
        insert(&w,t->i,t->j,t->d,t->e,t->f,sign*t->c);
    }
    int count=0;FOR(r,w.n)if(w.t[r].c)count++;
    return count;
}
static int equiv(const Matrix *a,const Matrix *dest,int swap,int twist){
    u.n=0;
    FOR(r,a->n){
        const Term *t=&a->t[r];
        int i=t->i,j=t->j,d=t->d,e=t->e,f=t->f,c=t->c;
        if(twist&&((i==0)!=(j==0)))c=-c;
        if(swap){
            d=U[i][1]-U[j][1]-d;
            e=U[i][2]-U[j][2]-e;
            f=U[i][3]-U[j][3]-f;
        }else if((d+e+f)%2)c=-c;
        insert(&u,i,j,d,e,f,c);
    }
    return gap(&u,dest,swap);
}
static void record(int id,const Matrix *m){
    FOR(r,m->n){
        const Term *x=&m->t[r];
        if(!x->c||x->i==x->j)continue;
        if(x->e<0||x->e>U[x->i][2]-U[x->j][2])bad=1;
        if(id==0&&(x->d<0||x->d>2||x->f!=-1))bad=1;
        if(id==1&&x->f<0)bad=1;
        if(id==2&&x->f>U[x->i][3]-U[x->j][3])bad=1;
        send("Q28A");put(0);put(id);put(x->i+1);put(x->j+1);
        put(x->d);put(x->e);put(x->f);put(x->c);send("\n");
    }
}
static void glue(void){
    /* V : vertical x4 -> y4, H_s : horizontal x2 -> y2. */
    FOR(i,3){
        insert(&v,i,i,0,0,0,1);insert(&lin,i,i,0,0,0,1);
        FOR(s,2)insert(&h[s],i,i,0,0,0,1);
    }
    FOR(i,2)insert(&v,1,0,2*i,0,-1,1);
    /* gamma=P x4 + Q y4 with P=x3^3/(x2^3 y2), Q=y3^3/(x2 y2^3). */
    FOR(i,2){
        insert(&lin,0,2,-1-2*i,3*i,i,1);
        FOR(s,2)insert(&h[s],0,2,-1-2*i,3*i,i,1);
    }
    times(&hv,&lin,&v);times(&vh,&v,&lin);
    int adverse=gap(&hv,&vh,0);
    FOR(i,2){
        insert(&h[0],1,2,-3+2*i,3,0,-1);
        insert(&h[1],1,2,-1+2*i,0,-1,1);
    }
    times(&vh,&v,&h[0]);times(&hv,&h[1],&v);
    record(0,&v);record(1,&h[0]);record(2,&h[1]);record(3,&vh);
    int err=gap(&hv,&vh,0);
    send("Q28A");put(1);put(adverse);put(err);
    if(!adverse||err)bad=1;
    FOR(sw,2)FOR(twist,2){
        int s=equiv(&v,&v,sw,twist);
        FOR(i,2)s+=equiv(&h[i],&h[i^sw],sw,twist);
        put(s);
        if((!s)!=twist)bad=1;
    }
    send("\n");
}
static int bit(int m,int j){return (m>>j)&1;}
static void wedges(void){
    Matrix z;z.n=0;
    FOR(i,2){
        insert(&z,1,0,2*i,0,-1,1);
        insert(&z,0,2,-1-2*i,3*i,i,1);
    }
    static const int beta[6][4]={
        {0,-1,1,3},{2,-1,1,-1},{1,-2,1,-3},
        {0,-2,0,1},{2,-2,0,-3},{1,-1,0,3}};
    FOR(i,6)insert(&z,2,1,beta[i][0],beta[i][1],beta[i][2],beta[i][3]);
    for(int m=1;m<7;m++){
        int target=0,count=0,sum=0,square=0;
        FOR(t,z.n){
            Term *p=&z.t[t];
            int i=p->i,j=p->j;
            if(!bit(m,j)||bit(m,i))continue;
            int powers[3]={p->d,p->e,p->f},neg=0;
            FOR(k,3){
                int a=U[i][k+1]-U[j][k+1],b=powers[k];
                if(a<0){
                    neg++;
                    if(b<=a||b>=0)bad=1;
                }else if(b<0||b>a)bad=1;
            }
            if(neg!=1)bad=1;
            int n=m^(1<<i)^(1<<j),val=p->c;
            FOR(k,3)if(bit(m,k)&&((j<k&&k<i)||(i<k&&k<j)))val=-val;
            if(target&&target!=n)bad=1;
            target=n;count++;sum+=val;square+=val*val;
        }
        if(!square)bad=1;
        send("Q28A");put(2);put(m);put(target);put(count);put(sum);put(square);send("\n");
    }
}

static void tree(int id,int loop,int vis,int *slopes){
    /* A -> B <- C <- D on visible. Hidden 3 -> 1 -> 2. */
    static const int source[2][3]={{2,0,0},{0,2,3}};
    static const int sink[2][3]={{0,1,0},{1,1,2}};
    int n=3+vis,weights[3],num=0,top=-10000;
    send("Q28A");put(3);put(id);put(loop);put(vis);
    FOR(i,n)put(slopes[i]);
    FOR(e,n-1){
        int seen=1<<source[vis][e];
        FOR(j,n)FOR(k,n-1)if(k!=e&&(bit(seen,source[vis][k])||bit(seen,sink[vis][k])))
            seen|=(1<<source[vis][k])|(1<<sink[vis][k]);
        weights[e]=0;
        FOR(i,n)if(bit(seen,i))weights[e]+=slopes[i];
        put(weights[e]);
    }
    FOR(i,n){
        int s=slopes[i];
        FOR(e,n-1)s+=weights[e]*((sink[vis][e]==i)-(source[vis][e]==i));
        if(s)bad=1;
    }
    for(int m=1;m<(1<<n)-1;m++){
        int ok=1,s=0;
        FOR(e,n-1)if(bit(m,source[vis][e])&&!bit(m,sink[vis][e]))ok=0;
        FOR(i,n)if(bit(m,i))s+=slopes[i];
        if(ok){num++;if(top<s)top=s;}
    }
    put(num);put(top);
    if(id<0&&top>=0)bad=1;
    if(!vis){
        /* Additional cycle 1 -> 2 -> 3 -> 1. */
        int z=1;if(z<=-slopes[0])z=1-slopes[0];if(z<=slopes[2])z=1+slopes[2];
        int y[3]={z+slopes[0],z-slopes[2],z};
        FOR(i,3){
            put(y[i]);
            if(y[i]<=0||slopes[i]+y[(i+2)%3]!=y[i])bad=1;
        }
    }
    send("\n");
}
static void direction(int id){
    int d[4]={4-id,-12,-8-id,0};
    if(id<0){d[0]=-15;d[1]=-12;d[2]=-28;}
    static const int shift[4]={4,-12,-8,0};
    FOR(loop,2)FOR(vis,2){
        const int (*k)[4]=vis?V:U;
        int t[4],r[4],s[4];
        FOR(i,4){
            t[i]=d[i]+loop*(vis?-1:1)*shift[i];
            if(id<0&&t[i]<-36)bad=1;
        }
        /* t is the coefficient of epsilon in four times each squared radical.
           r keeps just the diagonal coefficients of the four kappa_i. */
        FOR(i,4){
            r[i]=0;
            FOR(j,4)r[i]+=i==j?3*t[j]:-t[j];
        }
        FOR(i,3+vis){
            s[i]=0;
            FOR(j,4)s[i]+=k[i][j]*r[j];
            if(s[i]%4)bad=1;
            s[i]/=4;
        }
        if(id<0||!vis)tree(id,loop,vis,s);
    }
}
void check_all(void){
    static const int inputs[8]={-1,0,4,5,8,10,32,40};
    glue();wedges();FOR(i,8)direction(inputs[i]);
    send(bad?"Q28A fail 1\n":"Q28A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
