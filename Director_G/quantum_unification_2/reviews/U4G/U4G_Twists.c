/* U4G. Character blocks, Jacobian test and fixed-point sums over four inputs. */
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
enum { P=103,MAX=600 };
/* Coefficients on representatives of simultaneous reversal, in
   lexicographic order with w fastest and even total exponent. */
static const int tab[4][21]={
    {5,2,0,4,7,0,0,0,0,4,1,0,2,2,0,0,0,0,0,0,0},
    {5,2,101,4,7,101,101,0,0,4,1,0,2,2,101,101,0,0,101,0,0},
    {1,3,1,8,7,1,2,3,2,2,8,4,4,2,5,5,6,15,1,2,7},
    {1,2,0,2,1,0,0,0,0,2,4,0,4,2,0,0,0,0,0,0,0}
};
static const int three[4]={27,9,3,1};
static int coef(int test,int k){
    if(k<0||k>80||k%2)return 0;
    return tab[test][(k<40?k:80-k)/2];
}
static int mod(int k){k%=P;return k<0?k+P:k;}
static U piv[MAX][MAX],row[MAX],table[P][P],inverse[P];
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
    send("U4G 0");put(test);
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
    send("U4G 1");put(test);put(n);put(tested);put(rk);send("\n");
    if(tested!=1500||(rk==n)!=(test<3))bad=1;
}
static int entry(int test,int x,int y,int z,int w,int a,int b,int i,int j){
    if(a<0||a>2||b<0||b>2||j<0||j>2)return 0;
    return coef(test,three[x]*a+three[y]*i+three[z]*j+three[w]*b);
}
static void block(int test,int y,int z,int ch){
    int x=-1,w=-1;
    FOR(i,4)if(i!=y&&i!=z){if(x<0)x=i;else w=i;}
    init(36);
    int c=0,swap=(ch&1)?-1:1;
    I sum=0,square=0;
    /* source exponent of x is 0. Its swap has exponent 1.
       Target exponent of x is 0 or 1 on this half-basis. */
    FOR(b,2)FOR(i,3)FOR(j,11){
        if((b+i+j)%2!=ch/2)continue;
        int r=0;
        FOR(a,2)FOR(d,4)FOR(k,9){
            if((a+d+k)%2!=ch/2)continue;
            int v=entry(test,x,y,z,w,a,d-b,i,j-k)
                +swap*entry(test,x,y,z,w,a-1,d-1+b,2-i,10-j-k);
            row[r]=mod(v);
            sum+=(I)(r+1)*(c+1)*v;square+=(I)v*v;
            r++;
        }
        if(r!=36)bad=1;
        append();c++;
    }
    send("U4G 2");put(test);put(y);put(z);put(ch);put(c);put(width);put(rk);
    put(c-rk);put(width-rk);put(sum);put(square);send("\n");
    if(c!=33||rk>33)bad=1;
}
static void split(int shifted,int ch){
    /* A negative factor contributes the determinant, and the number of
       negative factors in each of the two ambient grades is odd. */
    int m=2+2*shifted,n=10-2*shifted,dim=0;
    FOR(i,m+1)FOR(j,n+1){
        if((i+j+1)%2!=ch/2)continue;
        int cmp=2*((n+1)*i+j)-((m+1)*(n+1)-1);
        if(cmp<0||(cmp==0&&(ch&1)))dim++;
    }
    send("U4G 3");put(shifted);put(ch);put(dim);send("\n");
}
void check_all(void){
    FOR(i,P)FOR(j,P){table[i][j]=mod(i*j);if(table[i][j]==1)inverse[i]=j;}
    FOR(t,4){fixed(t);jacobian(t);}
    FOR(t,3)FOR(i,4)FOR(j,4)if(i!=j)FOR(c,4)block(t,i,j,c);
    FOR(t,2)FOR(c,4)split(t,c);
    send(bad?"U4G fail 1\n":"U4G fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
