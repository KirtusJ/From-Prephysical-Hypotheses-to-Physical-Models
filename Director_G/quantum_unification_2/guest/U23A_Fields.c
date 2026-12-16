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
    out("U23A");out(line);used=0;
}




/* Integer E8 roots in doubled coordinates. The sixth coordinate is N,
   the fifth is R. No weight table is needed to draw the brackets. */
static int r[240][8],grade[240],charge[240],color[240],weak[240],nroot;
static int hist[13][13],top[240];

static int rootAdd(int a,int b){
    int z=0;
    for(int i=0;i<8;i++)z+=r[a][i]*r[b][i];
    if(z!=-4)return -1;
    for(int k=0;k<240;k++){
        int i;
        for(i=0;i<8;i++)if(r[a][i]+r[b][i]!=r[k][i])break;
        if(i==8)return k;
    }
    return -2;
}

static int roots(void){
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)
        for(int a=-2;a<=2;a+=4)for(int b=-2;b<=2;b+=4){
            r[nroot][i]=a;r[nroot++][j]=b;
        }
    for(int m=0;m<256;m++){
        int neg=0;
        for(int i=0;i<8;i++)neg+=(m>>i)&1;
        if(neg%2)continue;
        for(int i=0;i<8;i++)r[nroot][i]=1-2*((m>>i)&1);
        nroot++;
    }
    if(nroot!=240)return 1;
    for(int i=0;i<240;i++){
        int a=0;
        for(int j=0;j<6;j++)a+=r[i][j];
        grade[i]=(6*r[i][5]-a)/2;
        charge[i]=(a-6*r[i][4])/2;
        color[i]=(r[i][6]+r[i][7]!=0||a+r[i][6]+r[i][7]!=0);
        weak[i]=(r[i][6]!=r[i][7]);
        if(grade[i]<-6||grade[i]>6||charge[i]<-6||charge[i]>6)return 1;
        hist[grade[i]+6][charge[i]+6]++;
        if(grade[i]==6&&(weak[i]||color[i]))return 1;
    }
    for(int a=0;a<=6;a++){
        int nc=0,nw=0;
        put(a);
        for(int b=0;b<=12;b++){
            put(hist[a+6][b]);
            if(hist[a+6][b]!=hist[6-a][12-b])return 1;
        }
        for(int i=0;i<240;i++)if(grade[i]==a){nc+=color[i];nw+=weak[i];}
        put(nc);put(nw);flush();
    }
    int all=0,H=0,touch=0,contr=0;
    for(int i=0;i<240;i++)for(int j=0;j<240;j++){
        int k=rootAdd(i,j);
        if(k==-2)return 1;
        if(k<0)continue;
        if(grade[k]!=grade[i]+grade[j]||charge[k]!=charge[i]+charge[j])return 1;
        all++;
        if(grade[i]>=3&&grade[j]>=3){
            H++;top[k]++;
            if(grade[k]!=6||grade[i]!=3||grade[j]!=3)return 1;
        }
        if(grade[i]>=4&&grade[j]>=3)touch++;
        if(grade[i]==4&&grade[j]==2)contr++;
    }
    put(7);put(all);put(H);put(touch);put(contr);
    for(int i=0;i<240;i++)if(grade[i]==6)put(top[i]);
    flush();
    if(!H||touch||!contr)return 1;
    return 0;
}

/* Twelve Hermitian generators. Real and imaginary entries in each
   occupied column are integral. Different columns belong to distinct
   multiplets, orthonormal in the invariant harmonic metric. */
static I gram[12][12],mu[12];
static void vector(int p,int group,int component,int charge6){
    volatile int v[12][6];
    for(int i=0;i<12;i++)for(int j=0;j<6;j++)v[i][j]=0;
    int n=group<0?1:(group==0?3:2);
    int t=group;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
        if(component==j)v[t][i]=1;
        if(component==i)v[t][j]=1;
        if(component==j)v[t+1][i+3]=-1;
        if(component==i)v[t+1][j+3]=1;
        t+=2;
    }
    for(int i=0;i<n-1;i++){
        if(component==i)v[t][component]=1;
        if(component==i+1)v[t][component]=-1;
        t++;
    }
    v[11][component]=charge6;
    for(int i=0;i<12;i++){
        mu[i]+=p*v[i][component];
        for(int j=0;j<12;j++)for(int k=0;k<6;k++)gram[i][j]+=p*v[i][k]*v[j][k];
    }
}

static I residue(I v){v%=1009;return v<0?v+1009:v;}
static int moment(int mode){
    for(int i=0;i<12;i++){
        for(int j=0;j<12;j++)gram[i][j]=0;
        mu[i]=0;
    }
    if(mode&1)vector(1,8,1,3);
    if(mode&2)vector(1,8,0,-3);
    if(mode&4)vector(1,8,1,-3);
    if(mode&8)vector(1,-1,0,6);
    /* For color use generators of the conjugate fundamental
       themselves as a choice of coordinates on the gauge algebra. */
    if(mode&16)vector(1,0,0,-4);
    if(mode&32)vector(1,0,1,2);
    if(mode&64)vector(1,0,2,2);
    I norm=0,trace=0,sq=0;
    for(int i=0;i<12;i++){
        norm+=mu[i]*mu[i];trace+=gram[i][i];
        for(int j=0;j<12;j++)sq+=gram[i][j]*gram[i][j];
    }
    int rank=0;
    I det=1;
    for(int col=0;col<12;col++){
        int pivot=rank;
        while(pivot<12&&!residue(gram[pivot][col]))pivot++;
        if(pivot==12)continue;
        if(pivot!=rank){
            for(int j=0;j<12;j++){I t=gram[pivot][j];gram[pivot][j]=gram[rank][j];gram[rank][j]=t;}
            det=-det;
        }
        I x=residue(gram[rank][col]);
        det=residue(det*x);
        I u=1;
        while(u<1009&&residue(u*x)!=1)u++;
        if(u==1009)return 1;
        for(int i=rank+1;i<12;i++){
            I a=residue(gram[i][col]*u);
            for(int j=col;j<12;j++)gram[i][j]=residue(gram[i][j]-a*gram[rank][j]);
        }
        ++rank;
    }
    put(8);put(mode);put(norm);put(trace);put(sq);put(rank);put(rank==12?det:0);flush();
    if(mode==3&&(rank!=3||norm))return 1;
    if(mode==126&&(rank!=12||norm))return 1;
    if(mode==1&&(!norm||rank!=3))return 1;
    return 0;
}

static int experiment(void){
    int bad=roots();
    for(int k=0;k<128;k++)bad+=moment(k);
    out(bad?"U23A fail 1\n":"U23A fail 0\n");
    return bad!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
