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
    out("U4S");out(line);used=0;
}




/* Tensor and dual monomials in lexicographic order. Last index fastest. */
static const int degs[6][4]={
 {0,1,3,-6},{-2,0,3,3},{2,-1,-6,3},
 {0,2,-1,-5},{0,1,-4,1},{-2,2,2,-2}
};
static const int poly[16]={5,2,4,7,4,1,2,2,2,2,1,4,7,4,2,5};
struct vec { int v[2][4],c[2],odd; };
static int parity(int x){return x%2 ? -1:1;}

/* The single negative determinant on x changes the lifted involution. */
static int basis(int k,int cut,int h,struct vec *v){
    int r[4],n=1,q=0,nx=0;
    for(int i=0;i<4;i++){
        r[i]=degs[k][i]-cut*2;
        if(r[i]==-1)return 0;
        if(r[i]<0){q++;if(!i)nx=1;r[i]=-2-r[i];}
        n*=r[i]+1;
    }
    int count=0;
    for(int p=0;p<=(n-1)/2;p++){
        int a[4],s=q,m=p;
        for(int i=3;i>=0;i--){a[i]=m%(r[i]+1);s+=a[i];m/=r[i]+1;}
        int sg=parity(q+h);
        if(s%2!=h/2 || (p*2==n-1 && sg<0))continue;
        struct vec *t=v+count++;
        for(int i=0;i<4;i++){t->v[0][i]=a[i];t->v[1][i]=r[i]-a[i];}
        t->c[0]=1;
        t->c[1]=(p*2==n-1)?0:sg;
        t->odd=(a[0]+nx)%2;
    }
    return count;
}
static struct vec a[48],b[48],c[48],v[48];
/* Ambient trace and twice the two-boundary trace. Only P0 is used here. */
static int cup(struct vec *aa,struct vec *bb,struct vec *cc,int bd){
    int tr=0;
    for(int i=0;i<2;i++)for(int j=0;j<2;j++)for(int k=0;k<2;k++){
        const int *x=aa->v[i],*y=bb->v[j],*z=cc->v[k];
        int sgn=aa->c[i]*bb->c[j]*cc->c[k];
        if(!bd){
            if(x[1]==z[1] && x[2]+y[2]==z[2] && x[3]==y[3]+z[3])tr+=sgn;
            continue;
        }
        for(int t=0;t<16;t++){
            int rx=2*(t>>3),ry=2*((t>>2)&1),rz=2*((t>>1)&1),rw=2*(t&1);
            if(rx!=y[0] || rz+x[2]+y[2]!=z[2] || rw+y[3]+z[3]!=x[3])continue;
            if(x[1]+ry!=z[1]+1)continue;
            /* Chart 1 of gamma and chart 0 of beta, differential 1 - 0. */
            int g=(ry<=z[1]),f=(ry==2);
            tr+=2*sgn*poly[t]*(g-f);
        }
    }
    return tr;
}
static I mtx[7][10];
static I determinant(int mask,int row){
    if(!mask)return 1;
    I z=0;
    int s=1;
    for(int i=0;i<10;i++)if((mask>>i)&1){
        z+=s*mtx[row][i]*determinant(mask^(1<<i),row+1);
        s=-s;
    }
    return z;
}

static int experiment(void){
    for(int k=0;k<6;k++)for(int cut=0;cut<2;cut++)for(int h=0;h<4;h++){
        int n=basis(k,cut,h,v),o=0;
        for(int i=0;i<n;i++)o+=v[i].odd;
        put(0);put(k);put(cut);put(h);put(n-o);put(o);flush();
    }
    for(int f=0;f<4;f++)for(int g=0;g<4;g++){
        if(basis(0,0,f,a)!=10 || basis(1,0,g,b)!=4 ||
           basis(1,1,g,b+4)!=3 || basis(2,1,f^g,c)!=7 || b[6].odd)return 1;
        int x=0,y=0;
        for(int k=0;k<7;k++)for(int i=0;i<7;i++)for(int j=0;j<10;j++){
            int t=cup(a+j,b+i,c+k,i>=4);
            if(t){
                if(i==6)return 2;
                if(i<4)x++;else y++;
            }
            if(k==3)mtx[i][j]=t;
        }
        I d=determinant(63,0);
        if(!d)return 3;
        put(1);put(f);put(g);put(x);put(y);put(d);flush();
        for(int i=0;i<6;i++){
            put(2);put(f);put(g);put(i);
            for(int j=0;j<10;j++)put(mtx[i][j]);
            flush();
        }
        for(int j=6;j<10;j++){
            I z[10]={0};
            z[j]=d;
            for(int i=0;i<6;i++)z[i]=parity(i)*determinant((63-(1<<i))+(1<<j),0);
            for(int k=0;k<7;k++){
                I sum=0;
                for(int i=0;i<10;i++)sum+=mtx[k][i]*z[i];
                if(sum)return 4;
            }
            put(3);put(f);put(g);put(j);
            for(int i=0;i<6;i++)put(z[i]);
            flush();
        }
    }
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)
        mtx[i][j]=poly[8*(j/2)+2*i+(j%2)];
    I delta=determinant(15,0);
    if(delta!=432)return 5;
    put(4);put(delta);flush();
    out("U4S fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
