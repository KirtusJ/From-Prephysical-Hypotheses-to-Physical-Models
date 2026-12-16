/* Q25.A. A smooth free tetraquadric and integral descent checks. */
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
static void cube(void){
    static const int p[8]={2,3,5,7,11,13,17,19};
    I coef[16],plus=0,minus=0;
    FOR(i,16){
        coef[i]=p[i<8?i:15-i];
        plus+=coef[i];
        I term=coef[i];
        FOR(j,4)if((i>>j)&1)term=-term;
        minus+=term;
    }
    if(!plus||!minus)bad=1;
    send("Q25A");put(0);put(plus);put(minus);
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
        send("Q25A");put(1);put(face);put(free);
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

/* Integral Smith factors. Clear pivot row and column by Euclidean division,
   then fold a nondivisible entry into the row whenever needed. */
static I a[9][27],steps;
static I magnitude(I n){return n<0?-n:n;}
static void smith(int id,int m,int n){
    send("Q25A");put(2);put(id);
    FOR(k,m){
        for(;;){
            if(++steps>3000){bad=1;return;}
            int x=-1,y=-1;
            for(int i=k;i<m;i++)for(int j=k;j<n;j++){
                if(a[i][j]&&(x<0||magnitude(a[i][j])<magnitude(a[x][y]))){x=i;y=j;}
            }
            if(x<0){send("\n");return;}
            FOR(j,n){I t=a[k][j];a[k][j]=a[x][j];a[x][j]=t;}
            FOR(i,m){I t=a[i][k];a[i][k]=a[i][y];a[i][y]=t;}
            I d=a[k][k];int again=0;
            for(int i=k+1;i<m;i++){
                I f=a[i][k]/d;
                FOR(j,n)a[i][j]-=f*a[k][j];
                if(a[i][k])again=1;
            }
            for(int j=k+1;j<n;j++){
                I f=a[k][j]/d;
                FOR(i,m)a[i][j]-=f*a[i][k];
                if(a[k][j])again=1;
            }
            if(again)continue;
            for(int i=k+1;i<m&&!again;i++)for(int j=k+1;j<n;j++)if(a[i][j]%d){
                FOR(w,n)a[k][w]+=a[i][w];
                again=1;break;
            }
            if(!again){put(magnitude(d));break;}
        }
    }
    send("\n");
}
static const int D[4][4]={{1,-1,0,0},{0,1,-1,0},{0,0,1,-1},{0,0,0,2}};
static void lattice(void){
    /* Normalized group bar boundaries, trivial integral coefficients. */
    FOR(g,3)FOR(h,3){
        int s=(g+1)^(h+1),j=3*g+h;
        a[h][j]++;a[g][j]++;
        if(s)a[s-1][j]--;
    }
    smith(2,3,9);
    FOR(i,9)FOR(j,27)a[i][j]=0;
    FOR(g,3)FOR(h,3)FOR(k,3){
        int s=(g+1)^(h+1),t=(h+1)^(k+1),j=9*g+3*h+k;
        a[3*h+k][j]++;a[3*g+h][j]--;
        if(s)a[3*(s-1)+k][j]--;
        if(t)a[3*g+t-1][j]++;
    }
    smith(3,9,27);
    FOR(i,4)FOR(j,4)a[i][j]=D[i][j];
    smith(4,4,4);
    send("Q25A");put(3);
    FOR(z,256){
        int ok=1;
        FOR(i,4){
            int t=0;FOR(j,4)t+=D[i][j]*((z>>(2*j))&3);
            if(t%4)ok=0;
        }
        if(ok)put(z);
    }
    send("\n");
}
static const int K[2][4][4]={
    {{-2,0,1,1},{0,-1,0,1},{1,0,1,-2},{1,1,-2,0}},
    {{-2,-2,2,2},{0,2,-1,-1},{1,-1,0,0},{1,1,-1,-1}}
};
static void bundles(void){
    int c[3][4];
    FOR(b,3){
        send("Q25A");put(4);put(b);
        FOR(i,4){
            int s=0;
            FOR(j,4)FOR(k,4)if(j!=i&&k!=i&&j!=k){
                if(b==2)s+=4;
                else FOR(u,4)FOR(v,u)s+=2*K[b][u][j]*K[b][v][k];
            }
            c[b][i]=s;put(s);
            if(b<2){
                int col=0,row=0;
                FOR(j,4){col+=K[b][j][i];row+=K[b][i][j];}
                if(col||row)bad=1;
            }else if(c[0][i]+c[1][i]!=s)bad=1;
        }
        FOR(i,4){
            int s=0;FOR(j,4)s+=D[i][j]*c[b][j];
            if(s%4)bad=1;
            put(s/4);
        }
        send("\n");
    }
}
void check_all(void){
    cube();lattice();bundles();
    send(bad?"Q25A fail 1\n":"Q25A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
