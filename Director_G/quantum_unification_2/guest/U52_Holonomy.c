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
    out("U52");out(line);used=0;
}




/* Independent enumeration for Holonomy.md. Coordinates are doubled.
   Build E8 by its two families, close by root strings, use ambient traces. */
static const int X[11][8]={
 {0,0,2,2},{-2,0,0,0,-2},{0,-2,0,0,2},
 {-1,-1,1,-1,1,-1,-1,-1},{1,1,-1,1,1,-1,-1,-1},{-1,-1,1,1,1,1,1,1},
 {-1,-1,1,-1,1,-1,1,1},{1,1,-1,1,1,-1,1,1},{-1,-1,1,1,1,1,-1,-1},
 {-1,-1,1,1,1,-1,-1,1},{-1,-1,1,1,1,-1,1,-1}
};
static const int D[4][8]={{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}};
static const int H[8]={-2,0,-1,1,1,-1,0,0};
static int error,nroot,all[240][8],comp[240][240],order[240],active[240],count;

static int ip(const int *v,const int *w){
    int a=0;for(int k=0;k<8;k++)a+=v[k]*w[k];return a;
}
static int slot(const int *v){
    for(int i=0;i<nroot;i++)if(ip(v,all[i])==8)return i;
    ++error;return 0;
}
static void fill(void){
    for(int i=0;i<8;i++)for(int j=0;j<i;j++)
        for(int s=-2;s<=2;s+=4)for(int t=-2;t<=2;t+=4){
            all[nroot][i]=s;all[nroot][j]=t;nroot++;
        }
    for(int z=0;z<128;z++){
        int p=1;
        for(int i=0;i<7;i++){int t=(z>>i)&1?-1:1;p*=t;all[nroot][i]=t;}
        all[nroot++][7]=p;
    }
    if(nroot!=240)++error;
    for(int i=0;i<240;i++){
        if(ip(all[i],all[i])!=8 || slot(all[i])!=i)++error;
        for(int j=0;j<240;j++){
            comp[i][j]=-1;
            if(ip(all[i],all[j])==-4){
                int z[8];
                for(int k=0;k<8;k++)z[k]=all[i][k]+all[j][k];
                comp[i][j]=slot(z);
            }
        }
    }
}
static void reset(void){count=0;for(int i=0;i<240;i++)active[i]=0;}
static void use(int r){if(r>=0 && !active[r]){active[r]=1;order[count++]=r;}}
static void insert(const int *r,int sign){
    int v[8];
    for(int k=0;k<8;k++)v[k]=sign*r[k];
    if(ip(v,v)!=8)++error;
    use(slot(v));
}
static void close_set(int trace){
    int prev=0;
    while(prev<count){
        if(trace)put(count);
        int end=count;
        for(int i=prev;i<end;i++)for(int j=0;j<i;j++)use(comp[order[i]][order[j]]);
        prev=end;
    }
}

static int twist(const int *z){return ((z[5]-z[6])/2+4)%2;}
static int degree(const int *z,int i){return ip(z,D[i])/2;}
static int height(const int *z){return ip(z,H)/2;}
static int same(const int *z,const int *w){
    for(int i=0;i<4;i++)if(degree(z,i)!=degree(w,i))return 0;
    return twist(z)==twist(w);
}
/* Character average on the ambient product. The three nonidentity
   traces vanish for an odd degree in any coordinate. */
static int ambient(const int *z,int s,int low,int cohom){
    int a=1,b=1,n=0;
    for(int i=0;i<4;i++){
        int d=degree(z,i)*s-2*low;
        if(d%2)b=0;
        if(d<0){n++;a*=-1-d;}else a*=1+d;
    }
    if(n!=cohom)return 0;
    a+=b*(twist(z)?-1:3)*(n%2?-1:1);
    if(a<0||a%4)++error;
    return a/4;
}
static int first(const int *z,int s){
    int c=ambient(z,s,1,2);
    if(ambient(z,s,1,1) || (c && ambient(z,s,0,2)))++error;
    return ambient(z,s,0,1)+c;
}
static void types(void){
    int flat=0;
    for(int i=0;i<240;i++){
        int a=twist(all[i]);
        for(int k=0;k<4;k++)a|=degree(all[i],k);
        if(!a){if(!all[i][5]||!all[i][6])++error;flat++;}
    }
    if(flat!=4)++error;
    for(int i=0;i<=10;i++){
        const int *r=X[i];int n=0,minor=0;
        put(0);put(i);
        for(int k=0;k<4;k++){
            int d=degree(r,k);
            put(d);
            if(degree(X[0],k)*degree(r,0)!=degree(X[0],0)*d)minor=1;
        }
        if(i && (!minor||first(r,-1)))++error;
        put(twist(r));put(i?first(r,1):-1);put(height(r));
        put((r[5]+r[6])/2);put((r[5]-r[6])/2);
        for(int k=0;k<240;k++)n+=same(r,all[k]);
        put(n);flush();
    }
}

static int hits;
static void word(const int *r,int id,int dim,int start,int *digits,int pos,int left){
    if(!left){
        int m=0;
        for(int k=0;k<8;k++){
            int d=r[k];
            for(int j=0;j<pos;j++)d-=X[digits[j]][k];
            if(k==2)m=d;
            if(k==3 && m!=d)return;
            if(k!=2 && k!=3 && d)return;
        }
        if(m%2)++error;
        put(2);put(id);put(dim);put(m/2);
        for(int j=0;j<pos;j++)put(digits[j]);
        flush();hits++;return;
    }
    if(pos>=3){++error;return;}
    for(int i=start;i<=10;i++)if(height(X[i])<=left){
        digits[pos]=i;word(r,id,dim,i,digits,pos+1,left-height(X[i]));
    }
}
static void obstruction(void){
    int hist[4]={0},ids[11],nd=0,total=0,dirs[3];
    for(int i=0;i<11;i++)ids[i]=-1;
    reset();
    for(int j=0;j<11;j++)insert(X[j],1);
    insert(X[0],-1);close_set(0);
    for(int k=0;k<count;k++){
        const int *r=all[order[k]];int h=height(r);
        if(h<0||h>3){++error;continue;}
        hist[h]++;
        if(!h)continue;
        int dim=first(r,-1);if(!dim)continue;
        int id=-1;
        if(r[0]==-2 && r[2]==-2)id=0;
        for(int i=1;i<=10;i++){
            int ok=1;
            for(int j=0;j<8;j++)if(r[j]+X[0][j]!=X[i][j])ok=0;
            if(ok)id=i;
        }
        if(id<0){++error;continue;}
        ids[id]=order[k];nd++;total+=dim;
    }
    put(1);put(count);for(int i=0;i<4;i++)put(hist[i]);put(nd);put(total);flush();
    for(int i=0;i<=10;i++)if(ids[i]>=0){
        const int *z=all[ids[i]];word(z,i,first(z,-1),1,dirs,0,height(z));
    }
    if(hits!=6||count!=27||nd!=5||total!=7)++error;
}
/* Laplace expansion on unused columns. */
static int det(const int *basis,int row,int mask){
    if(!mask)return 1;
    int s=1,v=0;
    for(int i=0;i<8;i++)if(mask&(1<<i)){
        int x=X[basis[row]][i];
        if(x)v+=s*x*det(basis,row+1,mask^(1<<i));
        s=-s;
    }
    return v;
}
static void generate(int last){
    int b[8]={0,1,2,5,8,9,10,last};
    for(int skip=-1;skip<8;skip++){
        reset();
        for(int i=0;i<8;i++)if(i!=skip){insert(X[b[i]],1);insert(X[b[i]],-1);}
        if(skip<0){
            put(3);put(last);put(det(b,0,255));close_set(1);flush();
            if(count!=240)++error;
            put(4);put(last);
        }else{
            close_set(0);put(count);
            if(count==240)++error;
        }
    }
    flush();
}
static void balance(void){
    int total=0,miss=0,ends=0,tie=0;
    for(int p=2;p<=6;p++)for(int e=2;e<=6;e++)
        for(int q=1;q<p&&q<e;q++)for(int r=0;r<=8;r++){
            int a=(e-q)*(8-r),b=(e-q)*r,wrong=0;
            for(int k=0;k<8;k++){
                int y=16*(D[0][k]*p+D[1][k]*(p+e))+
                    8*((p-q)*(X[1][k]+X[2][k])+e*(X[5][k]+X[8][k])+
                       q*(X[9][k]+X[10][k]))+
                    a*(X[3][k]+X[7][k])+b*(X[4][k]+X[6][k]);
                if(y!=8*q*X[0][k])++error;
                if(y)wrong=1;
            }
            total++;miss+=wrong;ends+=(!a||!b);tie+=a==b;
        }
    put(5);put(total);put(miss);put(ends);put(tie);flush();
}
static int experiment(void){
    fill();types();obstruction();generate(4);generate(7);balance();
    if(error){out("U52 fail 1\n");return 1;}
    out("U52 fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
