/* Q27.A. Equivariant Laurent gluing and symbolic integrated moments. */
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
        if(x->d<0||x->d>U[x->i][1]-U[x->j][1])bad=1;
        if(id==0&&(x->e!=0||x->f!=-1))bad=1;
        if(id==1&&x->f<0)bad=1;
        if(id==2&&x->f>U[x->i][3]-U[x->j][3])bad=1;
        send("Q27A");put(0);put(id);put(x->i+1);put(x->j+1);
        put(x->d);put(x->e);put(x->f);put(x->c);send("\n");
    }
}
static void glue(void){
    /* V : vertical x4 -> y4, H_s : horizontal x3 -> y3. */
    FOR(i,3){
        insert(&v,i,i,0,0,0,1);insert(&lin,i,i,0,0,0,1);
        FOR(s,2)insert(&h[s],i,i,0,0,0,1);
    }
    FOR(i,2)insert(&v,1,0,2*i,0,-1,1);
    /* Columns P,Q of beta=P y4+Q x4. Each term uses d,e,f,c. */
    static const int coeff[6][4]={
        {0,-1,1,3},{2,-1,1,-1},{1,-2,1,-3},
        {0,-2,0,1},{2,-2,0,-3},{1,-1,0,3}};
    FOR(r,6){
        const int *c=coeff[r];
        insert(&lin,2,1,c[0],c[1],c[2],c[3]);
        FOR(s,2)insert(&h[s],2,1,c[0],c[1],c[2],c[3]);
    }
    times(&hv,&lin,&v);times(&vh,&v,&lin);
    int adverse=gap(&hv,&vh,0);
    FOR(r,6){
        const int *c=coeff[r];
        int s=1-c[2];
        FOR(i,2)insert(&h[s],2,0,c[0]+2*i,c[1],-s,s?-c[3]:c[3]);
    }
    times(&vh,&v,&h[0]);times(&hv,&h[1],&v);
    record(0,&v);record(1,&h[0]);record(2,&h[1]);record(3,&vh);
    int err=gap(&hv,&vh,0);
    send("Q27A");put(1);put(adverse);put(err);
    if(!adverse||err)bad=1;
    FOR(sw,2)FOR(twist,2){
        int s=equiv(&v,&v,sw,twist);
        FOR(i,2)s+=equiv(&h[i],&h[i^sw],sw,twist);
        put(s);
        if((!s)!=twist)bad=1;
    }
    send("\n");
}

/* Enumerate R-even monomials and S-orbits on the two arrows. Negative
   factors use H^1 exponents starting at -1, with swap of Cech patches. */
static int inv(int edge,int c){
    int q=0;
    FOR(d,3)FOR(e,edge?2:1)FOR(f,edge?2:1){
        int exp=edge?d-e-1+f:d-1;
        if((exp+(c&1))%2)continue;
        int a=d+3*e+6*f,r=(edge?11:2)-a;
        if(a<r||(a==r&&(c&2)))q++;
    }
    return q;
}
static void twists(void){
    FOR(a,4)FOR(b,4){
        int c=a^b,ab=inv(0,a^b),bc=inv(1,b^c);
        send("Q27A");put(2);put(a);put(b);put(c);put(ab);put(bc);send("\n");
    }
}
/* S_i = sum r - 2 r_i = 2 t_i. Compute kappa_i on all ten
   degree-two monomials in the r_j before using the radical identities. */
static int form[4][4][4];
static void moments(void){
    FOR(i,4){
        send("Q27A");put(3);put(i);
        FOR(j,4)FOR(k,j)if(j!=i&&k!=i){
            FOR(x,4)FOR(y,4){
                int a=x<y?x:y,b=x+y-a;
                form[i][a][b]+=(1-2*(j==x))*(1-2*(k==y));
            }
        }
        FOR(x,4)for(int y=x;y<4;y++)put(form[i][x][y]);
        send("\n");
    }
    static const int d[4]={1,-3,-2,0};
    int c[2][4];
    FOR(g,2){
        const int (*lines)[4]=g?U:V;
        int n=g?3:4;
        send("Q27A");put(4);put(g);
        FOR(i,4){
            int t=0;
            FOR(a,n)FOR(b,a)FOR(j,4)FOR(k,4)
                if(i!=j&&i!=k&&j!=k)t+=2*lines[a][j]*lines[b][k];
            c[g][i]=t;put(t);
            if(t!=12+(g?4:-4)*d[i])bad=1;
        }
        send("\n");
        FOR(m,n){
            int h=0,s=0,f=0;
            send("Q27A");put(5);put(g);put(m+1);
            FOR(x,4)for(int y=x;y<4;y++){
                int z=0;FOR(i,4)z+=lines[m][i]*form[i][x][y];
                put(z);
                if(x==y){h+=z;s+=d[x]*z;}
                else if(z)bad=1;
            }
            FOR(i,4)f+=lines[m][i]*(c[g][i]-12);
            int matter=g?(m==0?-32:16):0;
            put(h);put(s);put(f);put(matter);put(s+f+matter);send("\n");
            if(h||s+f+matter)bad=1;
        }
    }
}
void check_all(void){
    glue();twists();moments();
    send(bad?"Q27A fail 1\n":"Q27A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
