/* Q20.A. Differentiate the homogeneous component action before reducing
 * the internal and spatial matrices. Units a=N=1 at the sample. */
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
#define COLOR(i) for(int i=0;i<3;i++)
#define SPACE(i) for(int i=0;i<4;i++)
static I w,x,y,u,v,g,m;
static I av[4][3][3],bv[4][4][3],ev[4][3][3],db[4][4][3];
static int eta(int a){return a?1:-1;}
static int eps(int a,int b,int c){return (b-a)*(c-a)*(c-b)/2;}
static I hpart(int a,int b,int c,int i){
    I r=a==0?db[b][c][i]:0;
    COLOR(j)r+=g*av[a][i][j]*bv[b][c][j];
    return r;
}
static I lag(int block,int row,int col,I step){
    I q[6][3][3],tune[3]={0,0,0};
    I diag[6]={w,u,x,y,v,0};
    for(int l=0;l<6;l++)COLOR(i)COLOR(j)
        q[l][i][j]=diag[l]*(i==j)+step*(l==block&&i==row&&j==col);
    SPACE(a)COLOR(i)COLOR(j){
        I a0=0,at=0;
        COLOR(k){
            a0-=eps(k,i,j)*q[a?0:5][a?a-1:0][k];
            if(a)at-=eps(k,i,j)*q[1][a-1][k];
        }
        av[a][i][j]=a0;ev[a][i][j]=at;
    }
    SPACE(a)SPACE(b)COLOR(i){
        I z=0,d=0;
        if(a==0&&b)z=q[2][b-1][i];
        if(a&&b==0)z=-q[2][a-1][i];
        if(a&&b)COLOR(k){
            z+=eps(a-1,b-1,k)*q[3][k][i];
            d+=eps(a-1,b-1,k)*q[4][k][i];
        }
        bv[a][b][i]=z;db[a][b][i]=d;
    }
    I twice=0;
    SPACE(a)for(int b=a+1;b<4;b++){
        COLOR(i){
            twice-=m*eta(a)*eta(b)*bv[a][b][i]*bv[a][b][i];
            for(int j=i+1;j<3;j++){
                I f=(a==0)*ev[b][i][j],c=0;
                COLOR(k)f+=g*(av[a][i][k]*av[b][k][j]-av[b][i][k]*av[a][k][j]);
                SPACE(k)c+=eta(k)*(bv[a][k][i]*bv[b][k][j]-bv[b][k][i]*bv[a][k][j]);
                I z=f+g*c;
                twice-=eta(a)*eta(b)*z*z;
                tune[i]+=eta(a)*eta(b)*f*bv[a][b][j];
                tune[j]-=eta(a)*eta(b)*f*bv[a][b][i];
            }
            for(int c=b+1;c<4;c++){
                I z=hpart(a,b,c,i)+hpart(b,c,a,i)+hpart(c,a,b,i);
                twice-=eta(a)*eta(b)*eta(c)*z*z;
            }
        }
    }
    I total=m*twice;
    COLOR(i){
        if(step==0&&tune[i])bad=1;
        total+=g*g*tune[i]*tune[i];
    }
    return total;
}
static I derivative(int block,int row,int col){
    I q=8*(lag(block,row,col,1)-lag(block,row,col,-1))
        -(lag(block,row,col,2)-lag(block,row,col,-2));
    if(q%(24*m))bad=1;
    return q/(24*m);
}
static I fixed(I offset){
    I dx=x,du=u,dv=v;
    x+=offset;u+=2*g*y*offset;v+=2*g*w*offset;
    I z=derivative(2,0,0);
    x=dx;u=du;v=dv;
    return z;
}
static void sample(int kind){
    I base=lag(-1,0,0,0);
    if(base%(3*m))bad=1;
    send("Q20A");put(kind);put(g);put(m);put(w);put(x);put(y);put(u);put(v);
    put(base/(3*m));
    for(int l=0;l<5;l++){
        I z=derivative(l,0,0);put(z);
        COLOR(i)COLOR(j)if(derivative(l,i,j)!=(i==j?z:0))bad=1;
    }
    COLOR(i)if(derivative(5,0,i))bad=1;
    I q=8*(fixed(1)-fixed(-1))-(fixed(2)-fixed(-2));
    if(q%12)bad=1;
    put(q/12);
    if(kind&&(fixed(0)||q))bad=1;
    send("\n");
}
void check_all(void){
    for(int j=0;j<48&&!bad;j++){
        g=1+j%2;m=2+j%5;
        w=j%7-3;x=(j/3)%5-2;y=(j/5)%5-2;
        u=(j*7)%11-5;v=(j*3)%7-3;
        sample(0);
    }
    for(int k=1;k<=5&&!bad;k++)for(int j=-1;j<=1;j+=2){
        g=1;w=k*k*k;x=j*k;y=0;m=2*(w*w+3*x*x);
        u=1;v=2*j+2*w*x;
        sample(1);
    }
    send(bad?"Q20A fail 1\n":"Q20A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
