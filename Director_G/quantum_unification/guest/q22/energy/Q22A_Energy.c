/* Q22.A. Metric differentiation of the action in a null frame. */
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
/* Coordinates u,v,x,y.  U0..U3, then F01,F02,F03,F12,F13,F23. */
static I X[10][4][4],H[4][4][4][4],Y[10][4][4];
static I entry(int j,int i,int p){
    return ((j+3)*(p+2)*(i+1)+i*i+7*p+3*j+p*p+(j/11)*(i+2*p+3))%11-5;
}
static void data(int j){
    FOR(i,10){
        I v[6];
        FOR(p,6)v[p]=j<48?entry(j,i,p):0;
        if(j>=36&&j<48){
            if(j%4!=1)v[0]=v[5]=0;
            if(j%4==1||j%4==3)v[1]=v[2]=0;
            if(j%4==1||j%4==2)v[3]=v[4]=0;
        }
        if(j>=48&&j<60){
            I n=16*(j-47);
            v[0]=12*((i==2)+(i==3)-(i==4));
            v[1]=n*(2*(i==0)-(i==7)-(i==8));
            v[3]=n*(2*(i==1)+(i==5)+(i==6));
        }
        if(j>=60){
            I r=2*(j-59);
            if(i==0){v[0]=r;v[1]=1;v[3]=-r*r/2;}
            if(i==1){v[5]=r;v[2]=1;v[4]=r*r/2;}
            if(i==4)v[4]=j%2;
        }
        int l=0;
        FOR(a,4)for(int b=a+1;b<4;b++){
            X[i][a][b]=v[l++]; X[i][b][a]=-X[i][a][b];
        }
    }
    FOR(i,4)FOR(a,4)FOR(b,4)FOR(c,4){
        I z=0;
        if(j<36&&a!=b&&a!=c&&b!=c){
            z=entry(j,i,6+(6-a-b-c));
            if(((a>b)+(a>c)+(b>c))%2)z=-z;
        }
        H[i][a][b][c]=z;
    }
}
/* Twice L by homogeneous sector. Polynomial continuation permits r=0.
   Contravariant metric g^uv=-r, g^uu=s, g^xx=g^yy=1. */
static void action(I r,I s,I *out){
    I g[4][4]={{s,-r,0,0},{-r,0,0,0},{0,0,1,0},{0,0,0,1}};
    FOR(i,4)out[i]=0;
    FOR(i,10)FOR(a,4)for(int b=a+1;b<4;b++){
        I z=0;
        FOR(c,4)FOR(d,4)z+=g[a][c]*g[b][d]*X[i][c][d];
        Y[i][a][b]=z;
    }
    FOR(i,10)FOR(j,10){
        I z=0,p=0;
        FOR(a,4)for(int b=a+1;b<4;b++){
            z+=X[i][a][b]*Y[j][a][b];
            FOR(c,4)for(int d=c+1;d<4;d++)if(c!=a&&c!=b&&d!=a&&d!=b){
                p+=((a+b)%2?1:-1)*X[i][a][b]*X[j][c][d];
            }
        }
        if(i==j)out[0]-=z;
        out[2]+=2*(z*z+r*r*p*p);
    }
    int f=4;
    FOR(i,4)for(int j=i+1;j<4;j++){
        FOR(a,4)for(int b=a+1;b<4;b++){
            I z=0;
            FOR(c,4)FOR(d,4)
                z+=g[c][d]*(X[i][a][c]*X[j][b][d]-X[i][b][c]*X[j][a][d]);
            out[1]-=2*Y[f][a][b]*z;
        }
        f++;
    }
    FOR(i,4)FOR(a,4)for(int b=a+1;b<4;b++)for(int c=b+1;c<4;c++){
        I z=0;
        FOR(d,4)FOR(e,4)FOR(h,4)z+=g[a][d]*g[b][e]*g[c][h]*H[i][d][e][h];
        out[3]-=H[i][a][b][c]*z;
    }
}
static void sample(int j){
    I initial[4],f[4],h[4],y[4],z[4];
    data(j);
    action(1,0,initial);
    send("Q22A");put(j);put(initial[2]/2);
    FOR(i,2){
        action(2-i,i,f);action(i,-i,h);
        action(3-2*i,2*i,y);action(2*i-1,-2*i,z);
        FOR(l,4){
            I num=8*(f[l]-h[l])-(y[l]-z[l]);
            if(num%12)bad=1;
            I val=i?-2*(num/12):num/12-initial[l];
            if((l==0||l==3)&&val<0)bad=1;
            put(val);
        }
    }
    send("\n");
}
void check_all(void){
    FOR(j,76)sample(j);
    send(bad?"Q22A fail 1\n":"Q22A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
