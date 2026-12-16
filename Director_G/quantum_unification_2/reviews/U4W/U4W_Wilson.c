/* U4W. E8 charges, character multiplicities and SU(5) Wilson projections. */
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

/* U4R k, ordinal, case, a,b,w, 12Y and four doubled visible columns. */
static const int input[6][46]={
    {80,44,24,141,133,227,6,6,-4,-4,-4,0,0,0,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,-1,-1,-1,-1,-1,3,7,3,1,1,1,1,1,3,-7,3},
    {101,59,24,141,133,227,6,6,-4,-4,-4,0,0,0,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,-1,-1,-1,-1,-1,3,7,3,1,1,1,1,1,3,-7,3},
    {111,67,25,133,127,151,0,6,6,-4,-4,-4,0,0,1,-1,-1,-1,-1,-1,-3,-1,-1,1,1,1,1,1,3,-3,-4,2,2,2,2,2,0,6,4,-2,-2,-2,-2,-2,0,6},
    {139,93,27,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,-1,-1,-1,-1,-3,7,-3,-1,1,1,1,1,3,-1,3,7},
    {160,108,27,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,-1,-1,-1,-1,-3,7,-3,-1,1,1,1,1,3,-1,3,7},
    {185,131,30,151,141,237,-6,-4,-4,-4,6,0,0,0,-1,1,1,1,1,1,3,-3,1,-1,-1,-1,-1,-1,-3,-1,2,-2,-2,-2,-2,-4,0,6,-2,2,2,2,2,4,0,6}
};
static int R[240][8],nr,trial[8];
static void roots(int k,int sum,int norm){
    if(k==8){
        if(norm==8&&sum%4==0){
            if(nr>=240){bad=1;return;}
            FOR(i,8)R[nr][i]=trial[i];
            nr++;
        }
        return;
    }
    for(int v=-2;v<=2;v++){
        if(norm+v*v>8||(k&&(v-trial[0])%2))continue;
        trial[k]=v;roots(k+1,sum+v,norm+v*v);
    }
}
static int pair(const int *x,const int *y){
    int n=0;FOR(i,8)n+=x[i]*y[i];
    if(n%4)bad=1;
    return n/4;
}
static int cmp(const int *a,const int *b){
    FOR(i,4)if(a[i]!=b[i])return a[i]-b[i];
    return 0;
}
static int degrees[5][10][4],size[5];
static const int labels[5][4]={{1,0,1,1},{0,1,0,-4},{0,0,0,6},
                                {0,1,0,2},{0,0,1,-3}};
static int extract(const int *t){
    int neutral=0;
    FOR(k,5)size[k]=0;
    FOR(j,nr){
        int *p=R[j],degree[4],n=0,tag[4];
        FOR(h,4){
            degree[h]=pair(p,t+14+8*h);
            n+=degree[h]!=0;
        }
        neutral+=!n;
        FOR(i,3)tag[i]=pair(p,R[t[3+i]-1]);
        tag[3]=pair(p,t+6);
        FOR(k,5)if(!cmp(tag,labels[k])){
            if(size[k]>=10){bad=1;return neutral;}
            int i=size[k]++;
            while(i&&cmp(degree,degrees[k][i-1])<0){
                FOR(h,4)degrees[k][i][h]=degrees[k][i-1][h];
                i--;
            }
            FOR(h,4)degrees[k][i][h]=degree[h];
        }
    }
    if(neutral!=20)bad=1;
    FOR(k,5){
        if(size[k]!=(k<3?5:10))bad=1;
        FOR(i,size[k]){
            if(i&&!cmp(degrees[k][i-1],degrees[k][i]))bad=1;
            if(cmp(degrees[k][i],degrees[k<3?0:3][i]))bad=1;
        }
    }
    return neutral;
}

/* Only disjoint ambient grades occur on the selected inputs. */
typedef struct {int h[2][4];} Coh;
static Coh H[15];
static int left[15],right[15];
static int cohomology(const int *d,Coh *out){
    int grades[2]={-1,-1};
    FOR(s,2)FOR(i,4)out->h[s][i]=0;
    FOR(s,2){
        int q=0,n=1,m[4];
        FOR(i,4){
            int u=d[i]-2*s;
            q+=u<0;m[i]=u<0?-1-u:u+1;n*=m[i];
        }
        if(!n)continue;
        if(q-s<1||q-s>2||(s&&q==grades[0])){bad=1;return -1;}
        grades[s]=q;
        FOR(a,n){
            int rev=n-1-a;
            if(rev<a)continue;
            int b=a,z=q;
            FOR(i,4){z+=b%m[i];b/=m[i];}
            FOR(j,2)if(a<rev||j==q%2)out->h[q-s-1][2*(z%2)+j]++;
        }
    }
    int a=1,b=1;
    FOR(i,4){a*=d[i]+1;b*=d[i]-1;}
    FOR(j,4)if(4*(out->h[1][j]-out->h[0][j])!=a-b)bad=1;
    return (a-b)/4;
}
static void line(int k,int row,int i,int j,const int *d){
    left[row]=i;right[row]=j;
    int sum=0;FOR(h,4)sum+=d[h];
    if(sum%2)bad=1;
    int chi=cohomology(d,&H[row]);
    send("U4W 1");put(k);put(i+1);put(j+1);
    FOR(h,4)put(d[h]);put(chi);
    FOR(s,2)FOR(h,4)put(H[row].h[s][h]);
    send("\n");
}

static void wilson(int k,int eta){
    int hist[4]={0,0,0,0},d=-1,l=-1,min=999,ideal=0;
    FOR(code,256){
        int x[5]={0,0,0,0,0},a=code;
        FOR(i,4){x[i]=a%4;x[4]^=x[i];a/=4;}
        /* Q, u^c (=e^c), d^c, L. */
        int total[4][2]={{0}};
        FOR(i,15){
            int twist=x[left[i]];
            if(i>=5)twist^=x[right[i]];
            FOR(s,2){
                total[i<5?0:3][s]+=H[i].h[s][twist^eta];
                total[i<5?1:2][s]+=H[i].h[s][twist];
            }
        }
        FOR(i,4)if(total[i][0]-total[i][1]!=3)bad=1;
        int nq=total[0][1],nu=total[1][1],nd=total[2][1],nl=total[3][1];
        if(nq>1||nu>1){bad=1;return;}
        hist[2*nq+nu]++;
        if(code&&(d!=nd||l!=nl))bad=1;
        d=nd;l=nl;
        if(nq+nu+d<min)min=nq+nu+d;
        ideal+=!nq&&!nu&&!nd&&nl==1;
    }
    if(ideal||d!=l||d<3||(eta&&min<4))bad=1;
    send("U4W 2");put(k);put(eta);
    FOR(i,4)put(hist[i]);put(d);put(l);put(min);put(ideal);send("\n");
}
static void placement(const int *t){
    int k=t[0],n=extract(t);
    send("U4W 0");put(k);put(t[1]);put(t[2]);put(n);
    FOR(i,5)put(size[i]);send("\n");
    FOR(h,4){
        int s=0;FOR(i,5)s+=degrees[0][i][h];
        if(s)bad=1;
    }
    FOR(i,5)line(k,i,i,-1,degrees[0][i]);
    int row=5;
    FOR(i,5)for(int j=i+1;j<5;j++){
        int d[4],hits=0;
        FOR(h,4)d[h]=degrees[0][i][h]+degrees[0][j][h];
        FOR(b,10)hits+=!cmp(d,degrees[3][b]);
        if(hits!=1)bad=1;
        line(k,row++,i,j,d);
    }
    FOR(eta,4)wilson(k,eta);
}
void check_all(void){
    roots(0,0,0);
    if(nr!=240)bad=1;
    FOR(k,6)placement(input[k]);
    /* Positive control: the exceptional degree placed in a five instead. */
    int test[4]={0,0,2,-2};Coh p;
    if(cohomology(test,&p))bad=1;
    send("U4W 3");put(nr);
    FOR(s,2)FOR(i,4){
        if(p.h[s][i]!=(i!=0))bad=1;
        put(p.h[s][i]);
    }
    send("\n");
    send(bad?"U4W fail 1\n":"U4W fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
