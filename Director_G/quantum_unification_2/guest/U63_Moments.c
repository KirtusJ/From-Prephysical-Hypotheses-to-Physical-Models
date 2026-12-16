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
    out("U63");out(line);used=0;
}




/* Independent modular check of projected spectra and core discriminants.
   Rows of constraints are inverted simultaneously.  The characteristic
   polynomial gives a Sylvester determinant, without a moment determinant. */
#define P 65521
typedef I Mat[16][16];
static Mat proj,mass,t,a,c;
static I eqs[6][16], invg[6][12], syl[11][11];
static const int visible[4][8]={
    {0,0,2,0,-2},{0,0,0,2,-2},
    {1,1,-1,-1,1,1,1,1},{1,1,-1,-1,-1,-1,-1,-1}
};
static const int hid[11][8]={
    {0,0,2,2},{-2,0,0,0,-2},{0,-2,0,0,2},
    {-1,-1,1,-1,1,-1,-1,-1},{1,1,-1,1,1,-1,-1,-1},{-1,-1,1,1,1,1,1,1},
    {-1,-1,1,-1,1,-1,1,1},{1,1,-1,1,1,-1,1,1},{-1,-1,1,1,1,1,-1,-1},
    {-1,-1,1,1,1,-1,-1,1},{-1,-1,1,1,1,-1,1,-1}
};
static const int flux[4][16]={
    {-1,-1,0,0,2,0,0,0,0,0,1,1,2},
    {-1,-1,1,1,0,0,0,0,1,1,-1,-1,-2},
    {0,2,-1,0,-1,0,0,0,-1,0,-2,0,1},
    {2,0,0,-1,-1,0,0,0,0,-1,2,0,-1}
};
static int bad;
static I mod(I x){x%=P;return x<0?x+P:x;}
static I inv(I x){
    I y=1;
    if(!x)bad++;
    for(int n=P-2;n;n>>=1){if(n&1)y=mod(y*x);x=mod(x*x);}
    return y;
}

static void product(Mat x,Mat y,Mat z){
    for(int i=0;i<16;i++)for(int j=0;j<16;j++){
        I s=0;
        for(int k=0;k<16;k++)s+=x[i][k]*y[k][j];
        z[i][j]=mod(s);
    }
}
static void projection(int law){
    int n=2;
    for(int i=0;i<16;i++){
        eqs[0][i]=(i<8)?visible[3][i]:0;
        eqs[1][i]=(i<8)?0:hid[0][i-8];
    }
    if(law==1||law==2)for(int j=0;j<3;j++){
        for(int i=0;i<16;i++)eqs[n][i]=flux[j][i];
        n++;
    }
    if(law>=2){
        for(int i=0;i<16;i++)eqs[n][i]=flux[1][i]*(i<8?1:-1);
        n++;
    }
    for(int j=0;j<n;j++)for(int k=0;k<n;k++){
        I d=0;
        for(int i=0;i<16;i++)d+=eqs[j][i]*eqs[k][i];
        invg[j][k]=mod(d);invg[j][k+n]=(j==k);
    }
    for(int j=0;j<n;j++){
        I s=inv(invg[j][j]);
        for(int k=0;k<2*n;k++)invg[j][k]=mod(invg[j][k]*s);
        for(int l=0;l<n;l++)if(l!=j){
            s=invg[l][j];
            for(int k=0;k<2*n;k++)invg[l][k]=mod(invg[l][k]-s*invg[j][k]);
        }
    }
    for(int i=0;i<16;i++)for(int j=0;j<16;j++){
        I g=(i==j);
        for(int k=0;k<n;k++)for(int l=0;l<n;l++)
            g-=eqs[k][i]*invg[k][n+l]*eqs[l][j];
        proj[i][j]=mod(g);
    }
    product(proj,proj,a);
    for(int i=0;i<16;i++)for(int j=0;j<16;j++)
        if(a[i][j]!=proj[i][j] || a[i][j]!=proj[j][i])bad++;
}
static void construct(I h,I r){
    I x=mod(h*(1-r)*inv(2)), y=mod(h-x);
    I v[3]={1,1,3},g[11]={0,h,h,x,y,1,y,x,1,1-h,1-h};
    for(int i=0;i<8;i++)for(int j=0;j<8;j++){
        I p=0,q=0;
        for(int k=0;k<3;k++)p+=v[k]*visible[k][i]*visible[k][j];
        for(int k=1;k<11;k++)q+=g[k]*hid[k][i]*hid[k][j];
        mass[i][j]=mod(p*inv(4));mass[8+i][8+j]=mod(q*inv(4));
        mass[i][8+j]=mass[8+j][i]=0;
    }
    product(proj,mass,a);product(a,proj,t);
}
static I disc(I *trace,int n){
    I poly[7];poly[0]=1;
    for(int i=1;i<=n;i++){
        I z=0;
        for(int j=1;j<=i;j++)z-=poly[i-j]*trace[j];
        poly[i]=mod(mod(z)*inv(i));
    }
    int d=2*n-1;
    for(int i=0;i<d;i++)for(int j=0;j<d;j++)syl[i][j]=0;
    for(int i=0;i<n-1;i++)for(int j=0;j<=n;j++)syl[i][j+i]=poly[j];
    for(int i=0;i<n;i++)for(int j=0;j<n;j++)
        syl[n-1+i][j+i]=mod((n-j)*poly[j]);
    I result=(n*(n-1)/2)%2?-1:1;
    for(int i=0;i<d;i++){
        int k=i;
        while(k<d&&!syl[k][i])k++;
        if(k==d)return 0;
        if(k!=i){
            result=-result;
            for(int j=i;j<d;j++){
                I y=syl[k][j];syl[k][j]=syl[i][j];syl[i][j]=y;
            }
        }
        result=mod(result*syl[i][i]);I h=inv(syl[i][i]);
        for(int r=i+1;r<d;r++){
            I y=mod(h*syl[r][i]);
            for(int j=i;j<d;j++)syl[r][j]=mod(syl[r][j]-y*syl[i][j]);
        }
    }
    return result;
}
static int experiment(void){
    for(int law=0;law<4;law++){
        projection(law);
        int n=(law%2)?6:5;
        for(int cnt=0;cnt<=n*(n-1)+3;cnt++){
            int idx=cnt>n*(n-1)?n*(n-1)-cnt:cnt;
            I h=idx,r=0;
            if(idx<0){
                h=idx==-1?inv(2):idx==-2?inv(3):mod(inv(3)*2);
                r=idx==-3?-inv(2):1;
            }
            construct(h,r);
            I ps[7],minus=1,plus=1,u=2,v=9;
            put(law);put(idx);
            for(int i=0;i<16;i++)for(int j=0;j<16;j++)a[i][j]=t[i][j];
            for(int i=1;i<=n;i++){
                I s=0;
                for(int j=0;j<16;j++)s+=a[j][j];
                if(i<=4)put(mod(s+4));
                minus=mod(minus*(1-h));plus=mod(plus*(1+h));
                ps[i]=mod(s-minus-plus-(law==0||law==3)-(law==0?v:0));
                I w=mod(9*v-12*u);u=v;v=w;
                if(i<n){
                    product(a,t,c);
                    for(int j=0;j<16;j++)for(int k=0;k<16;k++)a[j][k]=c[j][k];
                }
            }
            put(idx<0?0:disc(ps,n));flush();
        }
    }
    if(bad){out("U63 fail 1\n");return 1;}
    out("U63 fail 0\n");return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
