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
    out("U43");out(line);used=0;
}




/* Quadratic eigenletters a,b,c on x,y,z,w in normalized frames. */
static int g[81],k[81],r[81],s[81],p[81],edge[81],odd[81],mat[2][9][9];
static int err;
static int rotate(int a){return a<2?1-a:2;}
static I determinant(int side,int row,int used){
    if(row==9)return 1;
    int sign=1; I d=0;
    for(int j=0;j<9;j++)if(!(used&(1<<j))){
        if(mat[side][row][j])
            d+=sign*mat[side][row][j]*determinant(side,row+1,used|(1<<j));
        sign=-sign;
    }
    return d;
}
static I value(int h,int lambda,int a,int b){
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)
    for(int z=0;z<3;z++)for(int w=0;w<3;w++){
        int i=27*x+9*y+3*z+w;
        mat[h][3*x+(h?w:y)][h?3*y+z:3*z+w]=
            p[i]+a*edge[i]+b*odd[i]+(i==0?lambda:0);
    }
    return determinant(h,0,0);
}
static int experiment(void){
    int gamma=0,common=0,mixed=0,f1=0,f2=0,f3=0;
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)
    for(int z=0;z<3;z++)for(int w=0;w<3;w++){
        int i=27*x+9*y+3*z+w;
        r[i]=i+24*(z-x);
        s[i]=i+8*(w-y);
        g[i]=(x^rotate(y)^rotate(z)^w)==0;
        gamma+=g[i];
        if(x!=z&&y!=w&&x!=2&&y!=2&&z!=2&&w!=2){
            edge[i]=1;odd[i]=(x==y?1:-1);
        }
        if(x==0&&z==0&&y==1&&w==1)p[i]=2;
        if(x==1&&z==1&&y==0&&w==0)p[i]=3;
        if(x==1&&z==1&&y==1&&w==1)p[i]=5;
        if(x==2&&z==2&&y==2&&w==2)p[i]=7;
        if(x+z==1&&y==2&&w==2)p[i]=11;
        if(y+w==1&&x==2&&z==2)p[i]=13;
    }
    for(int i=0;i<81;i++){
        int j=r[i],l=s[i],m=s[j];
        k[i]=g[i]&&g[j]&&g[l]&&g[m];
        err+=(r[l]!=m||s[l]!=i||r[j]!=i);
        err+=(p[i]!=p[j]||p[i]!=p[l]||odd[i]!=-odd[j]||odd[i]!=-odd[l]);
        err+=((p[i]||edge[i])&&!k[i]);
        if(k[i]){
            common++;f1+=i==j;f2+=i==l;f3+=i==m;
            mixed+=i!=j&&i!=l;
            err+=(edge[i]!=(i!=j&&i!=l));
            put(0);put(i);put(j);put(l);put(m);put(p[i]);put(edge[i]);put(odd[i]);flush();
        }
    }
    err+=gamma!=21||common!=13||mixed!=4||common-f1-f2+f3!=4;
    put(1);put(gamma);put(common);put(f1);put(f2);put(f3);put(mixed);flush();

    I c0=value(0,1,0,0),c1=value(1,1,0,0);
    err+=!c0||!c1;
    for(int h=0;h<=2;h++)
    for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){
        I u=value(0,h,a,b),v=value(1,h,a,b);
        err+=30*u!=c0*(5*h-(a+b)*(a+b))*(6-(a-b)*(a-b));
        err+=30*v!=c1*(5*h-(a-b)*(a-b))*(6-(a+b)*(a+b));
        put(2);put(h);put(a);put(b);put(u);put(v);flush();
    }
    /* Status 0,1,2,3 denote a=0, b=0, c=0 with a/b=+1,-1.
       Payload lists the actual coordinate multiplicity of each base pattern. */
    int tot=0;
    for(int i=0;i<256;i++){
        int t[4],m=1;
        for(int j=0;j<4;j++){t[j]=(i>>(2*j))&3; if(t[j]<2)m*=2;}
        int zc=0,hit=0;
        int val[4][3]={{0,1,1},{1,0,1},{1,1,0},{-1,1,0}};
        int v[14]={0};
        for(int a=0;a<81;a++)if(p[a]){
            int r0=a,d=1;
            for(int j=3;j>=0;--j){d*=val[t[j]][r0%3];r0/=3;}
            v[p[a]]+=d;
        }
        for(int j=0;j<14;j++)if(v[j])hit=1;
        if(hit)continue;
        for(int a=0;a<81;a++)if(p[a]&&p[a]<=5){
            int r0=a,q=0;
            for(int j=3;j>=0;--j){q+=!val[t[j]][r0%3];r0/=3;}
            zc+=q==1;
        }
        err+=zc==0;
        put(3);put(i);put(m);put(zc);flush();tot+=m;
    }
    put(4);put(tot);flush();
    err+=tot!=96;
    if(err){out("U43 fail 1\n");return 1;}
    out("U43 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
