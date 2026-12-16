#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
#else
static long transfer(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=transfer(1,1,s,n); if(k<=0) return; s+=k; n-=(int)k;}
}
#endif


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("U25");out(line);used=0;
}




/* U25. Chern data upstairs, with ordinary slopes on the indicated ray. */
static const I D[9][4]={
 {1,0,0,-3},{0,-1,2,1},{0,0,-1,1},{1,-1,-3,3},
 {-1,0,3,0},{-1,2,-1,-2},{1,0,-1,-2},{-1,0,2,1},{0,0,-1,1}};
static const I Y[9]={-1,-1,5,-1,-1,-1,2,2,-4};
static int geometry(void){
    for(int t=0;t<2;t++){
        int a=t?6:0,b=t?9:6;
        I norm=0,idx=0;
        put(0);put(t);
        for(int i=a;i<b;i++){
            const I *k=D[i];
            if(3*(k[0]+k[1])+k[2]+k[3])return 1;
            norm+=Y[i]*Y[i];
            for(int j=0;j<4;j++){
                I v=1;
                for(int l=0;l<4;l++)if(l!=j)v*=k[l];
                idx+=v;
            }
        }
        put(norm);put(idx);
        for(int l=0;l<4;l++){
            I ch=0,sd=0,sy=0;
            for(int i=a;i<b;i++){
                sd+=D[i][l];sy+=Y[i]*D[i][l];
                for(int k=0;k<4;k++)if(k!=l)for(int j=0;j<4;j++)if(j!=l&&j!=k)
                    ch-=D[i][k]*D[i][j];
            }
            if(sd)return 1;
            put(sy);put(ch);
        }
        flush();
    }
    return 0;
}

/* Restrict the two root-frame calculations to a single simple coroot
   for each embedding. The A2 root uses the last two coordinates. */
static int indices(void){
    I c6=0,c3=0,xy=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)
        for(int a=-1;a<=1;a+=2)for(int b=-1;b<=1;b+=2){
            I x=a*((i==0)-(i==1))+b*((j==0)-(j==1));
            I y=a*(i==6)+b*(j==6)+b*(j==7);
            c6+=x*x;c3+=y*y;xy+=x*y;
        }
    for(int m=0;m<256;m++){
        int k=0;
        for(int i=0;i<8;i++)k+=(m>>i)&1;
        if(k%2)continue;
        I x=(m&1)-((m>>1)&1), y=((m>>6)&1)+((m>>7)&1)-1;
        c6+=x*x;c3+=y*y;xy+=x*y;
    }
    put(1);put(c6);put(c3);put(xy);flush();
    return c6!=120||c3!=120||xy;
}

static int bit(int m,int a,int b){
    return a&&b ? (m>>(3*(a-1)+b-1))&1 : 0;
}
static int bar(void){
    I count=0,sym=0,mask=0;
    for(int m=0;m<512;m++){
        int ok=1;
        for(int a=1;a<4;a++)for(int b=1;b<4;b++)for(int c=1;c<4;c++)
            if(bit(m,a,b)^bit(m,a^b,c)^bit(m,b,c)^bit(m,a,b^c))ok=0;
        if(ok){count++;if(bit(m,1,2)==bit(m,2,1))sym++;}
    }
    for(int i=0;i<16;i++){
        int v=0;
        for(int j=0;j<4;j++)v^=(i>>j)&1;
        if(!v)mask|=(I)1<<i;
    }
    put(2);put(count);put(sym);put(mask);flush();
    return count!=2*sym;
}

/* The sign convention includes the determinant on each P1 in H1.
   P and Q are normalized at the x exponent zero. The extension
   boundary bases are normalized on the first orbit representative. */
static int cup(int a,int b){
    int p=b,q=a,h=a^b;
    I v[12]={0};
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){
        int w=(1-(p>>1))^i,z=(1-(q>>1))^j;
        int u=i?((p&1)?1:-1):1;
        int t=j?((q&1)?1:-1):1;
        v[4*(i+j)+2*z+w]+=u*t;
    }
    int n=0,nonzero=0;
    put(3);put(a);put(b);
    for(int i=0;i<6;i++){
        int l=i/4,z=(i/2)%2,w=i%2;
        if(((l+z+w)&1)!=(h>>1))continue;
        if(v[i]!=((h&1)?-1:1)*v[11-i])return 1;
        I x=v[i]+((h&1)?-1:1)*v[11-i];
        n++;nonzero+=(x!=0);put(x);
    }
    flush();
    return n!=3||nonzero!=2;
}

static int scheme(void){
    /* Weights in the ordered basis w_e, w_p, with w_q=-w_e-w_p.
       Among the 3 targets use the new degrees first, retaining only
       terms not divisible by the product p*q. */
    for(int t=0;t<3;t++){
        int x=(t==0?-1:(t==1?0:1)),y=(t==0?0:(t==1?-1:1));
        int total=0,reduced=0,minD=50;
        for(int i=0;i<=32;i++)for(int j=0;j<=32-i;j++)for(int k=0;k<=32-i-j;k++)
            if(i-k==x&&j-k==y){
                total++;if(!j||!k)reduced++;
                if(i+j+k<minD)minD=i+j+k;
            }
        put(4);put(t);put(total);put(reduced);put(minD);flush();
        if(reduced!=(t==0?0:1)||minD!=2)return 1;
    }
    I flat=0,pOnly=0,qOnly=0,orig=0,open=0,closed=0;
    for(int e=0;e<78125;e++){
        int l=(e%5+2*(e/5)%5)%5;
        int projective=e;
        while(projective&&!(projective%5))projective/=5;
        if(projective%5==1){
            if(l)open++;else closed++;
        }
        for(int p=0;p<5;p++)for(int q=0;q<5;q++){
            if((p*q)%5||(p*l)%5||(q*l)%5)continue;
            flat++;
            if(p)pOnly++;else if(q)qOnly++;else orig++;
        }
    }
    put(5);put(flat);put(orig);put(pOnly);put(qOnly);put(open);put(closed);flush();
    return open!=15625||pOnly!=qOnly;
}

static int experiment(void){
    int bad=geometry()+indices()+bar();
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)bad+=cup(i,j);
    bad+=scheme();
    out(bad?"U25 fail 1\n":"U25 fail 0\n");
    return bad!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
