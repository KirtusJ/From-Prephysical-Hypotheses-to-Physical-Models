/* Q26.A. Smooth jumping locus, Koszul ranks, classes and all moments. */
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

static I det(const I *a){return a[0]*a[3]-a[1]*a[2];}
static I tri(const I *a){
    I left=det(a),right=det(a+4),t[4];
    FOR(i,4)t[i]=a[i]+a[i+4];
    I mid=det(t)-left-right;
    return mid*mid-4*left*right;
}
static const int p[8]={5,2,4,7,4,1,2,2};
static void cube(void){
    I coef[16],plus=0,minus=0;
    FOR(i,16){
        coef[i]=p[i<8?i:15-i];
        plus+=coef[i];
        I term=coef[i];
        FOR(j,4)if((i>>j)&1)term=-term;
        minus+=term;
    }
    if(!plus||!minus)bad=1;
    send("Q26A");put(0);put(plus);put(minus);
    FOR(i,16)put(coef[i]);
    send("\n");
    FOR(face,81){
        int s=face,free=0,ix[16],n=1;
        ix[0]=0;
        FOR(j,4){
            int b=s%3;s/=3;
            if(b==1){FOR(i,n)ix[i]|=1<<j;}
            if(b==2){
                FOR(i,n)ix[n+i]=ix[i]|(1<<j);
                n*=2;free++;
            }
        }
        I a[16];FOR(i,n)a[i]=coef[ix[i]];
        send("Q26A");put(1);put(face);put(free);
        if(free<4){
            I h=free==3?tri(a):free==2?det(a):free?a[0]*a[1]:a[0];
            if(!h)bad=1;
            put(h);
        }else{
            I pos[8],neg[8];
            FOR(i,8){pos[i]=a[i]+a[i+8];neg[i]=a[i]-a[i+8];}
            I A=tri(a),P=tri(pos),M=tri(neg);
            I B=(P-M)/4,C=(P+M)/2-2*A,D=B*B-4*A*(C-2*A);
            if(!A||A!=tri(a+8)||!P||!M||!D||(P-M)%4)bad=1;
            put(A);put(B);put(C);put(P);put(M);put(D);
        }
        send("\n");
    }
}


static const int V[4][4]={{-2,0,1,1},{0,-1,0,1},{1,0,1,-2},{1,1,-2,0}};
static const int U[4][4]={{-2,-2,2,2},{0,2,-1,-1},{1,-1,0,0},{1,1,-1,-1}};
typedef struct {
    int q,n,h,b[64][4],lead[64];
} Space;
/* Ambient monomial indices. For H^1 of a factor, use Serre duals. */
static void describe(Space *a,int *k,int shift){
    int d[4];
    a->q=a->h=0;a->n=1;
    FOR(i,4){
        d[i]=k[i]-shift;
        if(d[i]==-1){a->q=-1;a->n=0;return;}
        if(d[i]<0){a->q++;d[i]=-d[i]-2;}
        a->n*=d[i]+1;
    }
    if(a->n>64){bad=1;a->n=0;return;}
    FOR(t,a->n){
        int y=t,r=a->q;
        FOR(i,4){
            a->b[t][i]=y%(d[i]+1);y/=d[i]+1;
            r+=a->b[t][i];
        }
        if(!(r%2)&&(2*t<a->n-1||(2*t==a->n-1&&!(a->q%2))))
            a->lead[a->h++]=t;
    }
}
static int mul(const int *v,const int *w,const int *k,int test){
    int s=0,j=0;
    for(int i=3;i>=0;i--){
        int t=k[i]>=0?v[i]-w[i]:w[i]-v[i];
        if(t<0||t>2||(!test&&t==1))return 0;
        s=2*s+t/2;j=3*j+t;
    }
    if(!test)return p[s<8?s:15-s];
    if(j&1)return 0;
    if(j>40)j=80-j;
    return 1+(j*j*j+2*j)%13;
}
static int mat[64][64];
static int rank(const Space *a,const Space *b,const int *k,int test,int inv){
    if(a->q!=b->q)return 0;
    int n=inv?a->h:a->n,r=0;
    FOR(j,n)FOR(i,b->n){
        int f=inv?a->lead[j]:j;
        mat[i][j]=mul(b->b[i],a->b[f],k,test);
        if(inv&&2*f!=a->n-1)
            mat[i][j]+=((a->q&1)?-1:1)*mul(b->b[i],a->b[a->n-1-f],k,test);
    }
    FOR(j,n){
        int t=r;
        while(t<b->n&&!mat[t][j])t++;
        if(t==b->n)continue;
        FOR(l,n){int x=mat[r][l];mat[r][l]=mat[t][l];mat[t][l]=x;}
        for(int i=r+1;i<b->n;i++){
            int c=mat[i][j];
            for(int l=j;l<n;l++)mat[i][l]=(mat[i][l]*mat[r][j]-c*mat[r][l])%101;
        }
        r++;
    }
    return r;
}
static Space dom,cod;
static void arrow(int test,int j,int i){
    int k[4];FOR(d,4)k[d]=U[i][d]-U[j][d];
    describe(&dom,k,2);describe(&cod,k,0);
    int r=rank(&dom,&cod,k,test,0),s=rank(&dom,&cod,k,test,1);
    int u=(dom.q==2?dom.n:0)+(cod.q==1?cod.n:0)-r;
    int h=(dom.q==2?dom.h:0)+(cod.q==1?cod.h:0)-s;
    if(u<0||h<0||h>u||(r&&dom.q!=2))bad=1;
    send("Q26A");put(2);put(test);put(j+1);put(i+1);
    put(dom.q);put(dom.n);put(dom.h);put(cod.q);put(cod.n);put(cod.h);
    put(r);put(s);put(u);put(h);send("\n");
}

/* mu = 0,1,2 stands for alpha, beta, gamma. */
static int from[3]={2,0,0},to[3]={0,1,3},mass[3]={16,32,16};
static void classes(void){
    FOR(m,3){
        int k[4],v[64],nz=0;
        FOR(d,4)k[d]=U[to[m]][d]-U[from[m]][d];
        describe(&dom,k,2);describe(&cod,k,0);
        send("Q26A");put(3);put(m);
        FOR(t,dom.n){
            int *b=dom.b[t];
            int first=m==0?b[0]==3*b[1]:m==1?b[1]!=1:b[0]==b[1];
            int second=b[2]%2==b[3]%2;
            v[t]=first&&second?(b[2]/2==b[3]/2?1:-2):0;
            if(v[t]){
                nz++;
                if((b[0]+b[1]+b[2]+b[3])%2)bad=1;
            }
            put(v[t]);
        }
        FOR(t,dom.n)if(v[t]!=v[dom.n-1-t])bad=1;
        if(!nz||dom.q!=2)bad=1;
        FOR(i,cod.n){
            int s=0;
            FOR(j,dom.n)s+=v[j]*mul(cod.b[i],dom.b[j],k,0);
            if(s)bad=1;
        }
        send("\n");
    }
    /* Stronger than membership in the Koszul kernel. Test each of the
       four z,w quadrics separately, for all four parity sectors. */
    FOR(a,4){
        send("Q26A");put(4);put(a);
        int row[4];
        FOR(b,4){
            int s=a+4*b;
            row[b]=p[s<8?s:15-s];
            put(row[b]);
        }
        FOR(par,4){
            int v[4][4],s=0;
            FOR(z,4)FOR(w,4){
                v[z][w]=(z%2+2*(w%2))==par?(z/2==w/2?1:-2):0;
            }
            FOR(z,2)FOR(w,2){
                int y=0;
                FOR(i,2)FOR(j,2)y+=row[i+2*j]*v[2*i+z][2*j+w];
                s+=y*y;
            }
            if(s)bad=1;
            put(s);
        }
        send("\n");
    }
}
static void moments(int N){
    /* a=4, epsilon=1/N. Multiply t by 4N before all pairings. */
    I t[4],k[4],mu[4],eps=16*N;
    FOR(i,4)t[i]=16*N+(i==1);
    send("Q26A");put(5);put(N);
    FOR(i,4){
        k[i]=0;
        FOR(j,4)FOR(l,4)if(i!=j&&i!=l&&j!=l)k[i]+=2*t[j]*t[l];
        put(k[i]);
    }
    FOR(h,2)FOR(i,4){
        I s=0,y=0;
        FOR(j,4){
            int c=h?U[i][j]:V[i][j];
            s+=c*k[j];
            y+=c*eps*(j==1?4:-4)*(h?-1:1);
        }
        I z=0;
        if(h){
            mu[i]=s;
            FOR(l,3)z+=mass[l]*eps*((to[l]==i)-(from[l]==i));
        }
        put(s);put(y);put(z);
        if(s+y+z)bad=1;
    }
    send("\n");
    for(int mask=1;mask<15;mask++){
        int closed=1;
        FOR(l,3)if((mask>>from[l]&1)&&!(mask>>to[l]&1))closed=0;
        I s=0;FOR(i,4)if(mask>>i&1)s+=mu[i];
        if((closed&&s>=0)||s>=t[0]*t[0])bad=1;
        if(closed){send("Q26A");put(6);put(N);put(mask);put(s);send("\n");}
    }
}
void check_all(void){
    cube();
    FOR(t,2)FOR(j,4)FOR(i,4)if(i!=j)arrow(t,j,i);
    classes();moments(4);moments(64);moments(256);
    send(bad?"Q26A fail 1\n":"Q26A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
