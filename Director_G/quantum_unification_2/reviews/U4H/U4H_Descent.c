/* U4H. Marked lines. ABI, field and Jacobian routines adapted from U4G. */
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

typedef unsigned char U;
enum { MAX=600 };
static int P;
/* Coefficients on representatives of simultaneous reversal, in
   lexicographic order with w fastest and even total exponent. */
static const int tab[4][21]={
    {5,2,0,4,7,0,0,0,0,4,1,0,2,2,0,0,0,0,0,0,0},
    {5,2,101,4,7,101,101,0,0,4,1,0,2,2,101,101,0,0,101,0,0},
    {2,3,0,5,7,0,0,0,0,11,13,0,17,19,0,0,0,0,0,0,0},
    {1,2,0,2,1,0,0,0,0,2,4,0,4,2,0,0,0,0,0,0,0}
};
static const int three[4]={27,9,3,1};
static int coef(int test,int k){
    if(k<0||k>80||k%2)return 0;
    return tab[test][(k<40?k:80-k)/2];
}
static int mod(int k){k%=P;return k<0?k+P:k;}
static U piv[MAX][MAX],row[MAX],table[127][127],inverse[127];
static void field(int prime){
    P=prime;
    FOR(i,P)FOR(j,P){table[i][j]=mod(i*j);if(table[i][j]==1)inverse[i]=j;}
}
static int width,rk;
static void init(int n){
    rk=0;width=n;FOR(i,n)piv[i][i]=0;
}
static void append(void){
    FOR(i,width){
        if(!row[i])continue;
        if(!piv[i][i]){
            const U *factor=table[inverse[row[i]]];
            for(int j=i;j<width;j++)piv[i][j]=factor[row[j]];
            rk++;
            return;
        }
        const U *factor=table[P-row[i]];
        for(int j=i;j<width;j++){
            int v=row[j]+factor[piv[i][j]];
            row[j]=v>=P?v-P:v;
        }
    }
}
/* Exact evaluation on the 16 endpoints and the two simultaneous swap loci. */
static void fixed(int test){
    send("U4H 0");put(test);
    FOR(phase,3){
        int count=0;I square=0;
        FOR(mask,16){
            int sum=0;
            for(int n=0;n<=80;n+=2){
                int v=coef(test,n),degree=0;
                FOR(j,4){
                    int k=(n/three[j])%3,b=(mask>>j)&1;
                    if(phase==0){if(k!=2*b)v=0;}
                    else if(k*b==1)v=-v;
                    degree+=k;
                }
                if(phase==2&&degree%4==2)v=-v;
                sum+=v;
            }
            if(!sum)count++;
            square+=(I)sum*sum;
        }
        put(count);put(square);if(count)bad=1;
    }
    send("\n");
}
static int labels[2401];
static void jacobian(int test){
    int n=0;
    FOR(i,1200)if(i%2){labels[i]=n;labels[2400-i]=n;n++;}
    init(n);if(n!=MAX)bad=1;
    int tested=0;
    FOR(i,4)FOR(a,5+(i==0))FOR(b,5+(i==1))FOR(c,5+(i==2))FOR(d,5+(i==3)){
        if((a+b+c+d)%2==0)continue;
        int base=343*a+49*b+7*c+d;
        tested++;
        if(rk==n)continue;
        FOR(j,n)row[j]=0;
        /* d/dx_{i,0} times a monomial of complementary multidegree,
           projected to odd sign and negative reversal. */
        for(int t=0;t<=80;t+=2){
            int value=coef(test,t)*(2-((t/three[i])%3));
            if(!value)continue;
            int out=base+343*(t/27)+49*(t/9%3)+7*(t/3%3)+t%3;
            if(out>2400||out%2==0){bad=1;continue;}
            int j=labels[out];
            row[j]=mod(row[j]+(out<1200?value:-value));
        }
        append();
    }
    send("U4H 1");put(test);put(P);put(n);put(tested);put(rk);send("\n");
    if(tested!=1500)bad=1;
    /* The third polynomial loses rank mod 103. Require an actual full
       minor at the alternate prime, and retain both results. */
    if(test==2&&P==103)return;
    if((rk==n)!=(test<3))bad=1;
}

/* Sorted degrees with chi_Y=3 and projected markings in case order. */
static const int degree[22][4]={
    {-10,-2,3,3},
    {-8,-2,2,6},
    {-7,-3,4,4},
    {-7,-2,0,1},
    {-7,-2,2,5},
    {-6,-2,2,4},
    {-5,-2,2,3},
    {-5,-1,0,2},
    {-4,-3,0,1},
    {-4,-2,1,1},
    {-4,-2,2,2},
    {-4,0,0,10},
    {-3,-3,2,4},
    {-3,-2,1,2},
    {-3,0,0,9},
    {-2,-2,0,2},
    {-2,-2,1,5},
    {-2,-1,-1,2},
    {-2,-1,0,3},
    {-2,0,0,8},
    {-1,-1,0,4},
    {-1,0,0,7},
};
static const char marks[]=
    "QRRQHRQJRQJRQRRQRHQRGGRQRRQRHQRQJRQJRQRRQHQGGGUGGUGGHGGQGGJG"
    "GJGGHGQGRGRUGRHGRRURGRRGQRGRHGVVKVKFVHKVIKVKNVKRVKNVKGHKFIKF"
    "KNFKRFKNFKGFQQJQQJQQJQQJQUUQUUQUUQUUUUQUUQUUQUUQMSSMSSMSSMSS"
    "SSSSSSSSSSSSSSSSSMSSSSSMSSSSSSSSMSSMMSSMSSSSSSSSSSSSSMSSSSSM"
    "MSSMSSMSSMSSMSSMSSMSSMSSMSSMSSMSSMSSSSMSMSSSMSMSSMSSSMSSMSMS"
    "SSMSSMMSSMSSMSSMSSMSSMSSMSSMSSMSSMSSMSSMSSSSMSSMSSMSSMSSMSSM"
    "SSMSSMSSMMSS";

typedef struct{
    int g,n,m[4],digit[300][4],sign[300],dim[4];
} Space;
static Space src,dst;
static int admissible(const Space *s,int i,int ch){
    if(s->sign[i]!=ch/2)return 0;
    if(2*i+1==s->n)return (ch&1)==(s->g&1);
    return 2*i+1<s->n;
}
static void layout(const int *k,int shift,Space *s){
    s->n=1;s->g=0;
    FOR(i,4){
        int x=k[i]-shift;
        if(x<0){s->m[i]=-2-x;s->g++;}
        else s->m[i]=x;
        s->n*=1+s->m[i];
        s->dim[i]=0;
    }
    if(!s->n){s->g=-1;return;}
    if(s->n>300){bad=1;s->n=0;return;}
    FOR(i,s->n){
        int loc=i,d=s->g;
        for(int j=3;j>=0;j--){
            s->digit[i][j]=loc%(s->m[j]+1);
            d+=s->digit[i][j];loc/=s->m[j]+1;
        }
        s->sign[i]=d&1;
        FOR(ch,4)if(admissible(s,i,ch))s->dim[ch]++;
    }
}
static int more(int *k){
    int i=2,j=3;
    while(i>=0&&k[i]>=k[i+1])i--;
    if(i<0)return 0;
    while(k[j]<=k[i])j--;
    int tmp=k[i];k[i]=k[j];k[j]=tmp;
    for(j=3,++i;i<j;j--,i++){tmp=k[i];k[i]=k[j];k[j]=tmp;}
    return 1;
}
typedef struct{int n,low,high,total,rank;I hash;} Stat;
static void mix(Stat *s,int x){s->hash=(s->hash*257+x+500)%1000000007;}
static int index3[300][300];
static void indices(const int *k){
    FOR(i,dst.n)FOR(j,src.n){
        int t=0;
        FOR(d,4){
            int e=dst.digit[i][d]-src.digit[j][d];
            if(k[d]<0)e=-e;
            if(e<0||e>2){t=-1;break;}
            t=3*t+e;
        }
        index3[i][j]=t;
    }
}
static void block(Stat *s,int test,const int *k,int ch){
    init(dst.dim[ch]);
    FOR(i,4)mix(s,k[i]);
    int cols=0,beta=1-2*(ch&1);
    FOR(j,src.n)if(admissible(&src,j,ch)){
        int n=0;
        FOR(i,dst.n)if(admissible(&dst,i,ch)){
            int v=coef(test,index3[i][j])+beta*coef(test,index3[i][src.n-1-j]);
            row[n++]=mod(v);
            mix(s,v);
        }
        if(n!=width)bad=1;
        append();cols++;
    }
    if(cols!=src.dim[ch])bad=1;
    int h=cols-rk;
    if(!s->n||h<s->low)s->low=h;
    if(!s->n||h>s->high)s->high=h;
    s->n++;s->total+=h;s->rank+=rk;
    mix(s,rk);
}
static int extra[22],variable[22];
static void one(int d){
    int k[4],count=0;
    FOR(i,4)k[i]=degree[d][i];
    Stat z[3][4];
    FOR(t,3)FOR(i,4)z[t][i]=(Stat){0,0,0,0,0,0};
    do{
        layout(k,2,&src);layout(k,0,&dst);
        count++;
        if(src.g!=2||dst.g!=2)continue;
        variable[d]=1;
        indices(k);
        FOR(t,3)FOR(i,4)block(&z[t][i],t,k,i);
    }while(more(k));
    send("U4H 2");put(d+1);FOR(i,4)put(degree[d][i]);put(count);
    put(src.g);put(dst.g);FOR(i,4)put(src.dim[i]);FOR(i,4)put(dst.dim[i]);
    FOR(i,4){
        int h=dst.g==1?dst.dim[i]:0;
        int r=variable[d]?src.dim[i]:0;
        int c=(dst.g==2?dst.dim[i]-r:0)+(src.g==3?src.dim[i]:0);
        put(h);put(c);
        if(c-h!=3)bad=1;
        if((!i||h<extra[d])&&!variable[d])extra[d]=h;
    }
    send("\n");
    if(!variable[d])return;
    FOR(t,3)FOR(i,4){
        Stat *s=&z[t][i];
        if(s->n!=count||(t==1&&s->high)||(t==2&&s->low!=s->high))bad=1;
        if(t==2&&(!i||s->low<extra[d]))extra[d]=s->low;
        send("U4H 3");put(d+1);put(t);put(i);put(s->n);put(s->low);put(s->high);
        put(s->total);put(s->rank);put(s->hash);send("\n");
    }
}
static void marked(void){
    static int totals[40],counts[4];
    if(sizeof(marks)!=3*124+1)bad=1;
    FOR(i,124){
        int n=0,e=0;
        FOR(j,3){
            int d=marks[3*i+j]-'A';
            if(d<0||d>=22){bad=1;return;}
            n+=variable[d];e+=extra[d];
            if(!variable[d]&&extra[d])bad=1;
        }
        if(e>=40){bad=1;return;}
        counts[n]++;totals[e]++;
    }
    send("U4H 4");FOR(i,4)put(counts[i]);send("\n");
    FOR(i,40)if(totals[i]){send("U4H 5");put(i);put(totals[i]);send("\n");}
}
void check_all(void){
    field(103);
    FOR(t,4){fixed(t);jacobian(t);}
    field(127);jacobian(2);
    field(103);
    FOR(d,22)one(d);
    marked();
    send(bad?"U4H fail 1\n":"U4H fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
