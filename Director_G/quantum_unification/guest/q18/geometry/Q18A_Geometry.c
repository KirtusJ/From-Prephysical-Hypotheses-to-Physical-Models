/* Q18.A, PCP-OS. Coordinate Ricci, magnetic stress and divergence.
 * Coefficients are rational. Units 4 pi G = g = M = 1. */
typedef long long I;
typedef __int128 W;
typedef struct { I n,d; } R;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;
    while(s[n])++n;
    while(n>0){
        long k=call(1,1,s,n);
        if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(I x){
    char b[24]; int j=23; b[j]=0;
    int neg=x<0;if(neg)x=-x;
    do{b[--j]='0'+x%10;x/=10;}while(x);
    if(neg)b[--j]='-';
    b[--j]=' ';send(b+j);
}
static R r(I x){return (R){x,1};}
static R frac(W x,W y){
    const W top=(W)1<<61;
    if(!y||x>top||x< -top||y>top||y< -top){bad=1;return r(0);}
    if(y<0){x=-x;y=-y;}
    I a=(I)(x<0?-x:x), b=(I)y;
    while(b){I h=a%b;a=b;b=h;}
    return (R){(I)x/a,(I)y/a};
}
static R add(R x,R y){return frac((W)x.n*y.d+(W)y.n*x.d,(W)x.d*y.d);}
static R sub(R x,R y){y.n=-y.n;return add(x,y);}
static R mul(R x,R y){return frac((W)x.n*y.n,(W)x.d*y.d);}
static R inv(R x){return frac(x.d,x.n);}
static R sq(R x){return mul(x,x);}
static I scaled(R x,I s){x=mul(r(s),x);if(x.d!=1)bad=1;return x.n;}
#define ALL(i) for(int i=0;i<4;i++)
static R g[4],gi[4],dg[4][4],ddg[4][4][4],gam[4][4][4],der[4][4][4][4];
static R ric[4][4],field[4][4],up[4][4],stress[4][4];
static void metric(I s,I x,I y,int mode){
    ALL(i){
        int q=(i==1||i==2),v=q?1:0;
        I l=(mode==1&&!q)||(mode==2&&q)?-1:1;
        R t=frac(q?y:x,5),p=sub(r(1),mul(r(l),sq(t)));
        R d=mul(r(-2*l),t),dd=r(-2*l);
        if(i<2){
            p=inv(p);
            dd=mul(sq(p),sub(mul(r(2),mul(sq(d),p)),dd));
            d=mul(sq(p),sub(r(0),d));
        }
        R a=r(i==0?-s:s);
        g[i]=mul(a,p);gi[i]=inv(g[i]);
        ALL(j){
            dg[j][i]=j==v?mul(a,d):r(0);
            ALL(k)ddg[k][j][i]=(j==v&&k==v)?mul(a,dd):r(0);
        }
    }
}
static R connection_sum(R d[4][4],int a,int b,int c){
    R v=r(0);
    if(a==c)v=add(v,d[b][a]);
    if(a==b)v=add(v,d[c][a]);
    if(b==c)v=sub(v,d[a][b]);
    return v;
}
static void geometry(void){
    ALL(a)ALL(b)ALL(c){
        R t=mul(frac(1,2),gi[a]);
        gam[a][b][c]=mul(t,connection_sum(dg,a,b,c));
        ALL(k)der[k][a][b][c]=sub(mul(t,connection_sum(ddg[k],a,b,c)),
                                   mul(gam[a][b][c],mul(gi[a],dg[k][a])));
    }
    ALL(i)ALL(j){
        R z=r(0);
        ALL(a){
            z=add(z,sub(der[a][a][i][j],der[j][a][i][a]));
            ALL(b)z=add(z,sub(mul(gam[a][a][b],gam[b][i][j]),
                              mul(gam[a][j][b],gam[b][a][i])));
        }
        ric[i][j]=mul(gi[i],z);
    }
}
static R magnetic(I c,I y,I slope){
    R f=add(r(c),frac(slope*y,5)),norm=r(0);
    ALL(i)ALL(j){
        R t=mul(r((i==1&&j==2)-(i==2&&j==1)),f);
        field[i][j]=t;up[i][j]=mul(t,mul(gi[i],gi[j]));
        norm=add(norm,mul(t,up[i][j]));
    }
    R answer=r(0);
    ALL(j){
        R div=r(0);
        ALL(i){
            R t=mul(r(slope*(i==1&&j==2)),mul(gi[i],gi[j]));
            R logd=add(mul(gi[i],dg[i][i]),mul(gi[j],dg[i][j]));
            div=add(div,sub(t,mul(up[i][j],logd)));
            ALL(b)div=add(div,add(mul(gam[i][i][b],up[b][j]),mul(gam[j][i][b],up[i][b])));
            R z=i==j?mul(frac(-1,4),norm):r(0);
            ALL(k)z=add(z,mul(up[i][k],field[j][k]));
            stress[i][j]=mul(r(2),z);
        }
        if(j==2)answer=div;else if(div.n)bad=1;
    }
    return answer;
}
static void sample(int k,int x,int y,int mode){
    I s=k*k;
    metric(s,x,y,mode);geometry();
    R div=magnetic(k+(mode==3),y,mode==4),half=r(0);
    ALL(i)half=add(half,mul(frac(1,2),ric[i][i]));
    int ok=!div.n;
    ALL(i)ALL(j){
        if(i==j)ric[i][i]=sub(ric[i][i],half);
        if(i!=j&&(ric[i][j].n||stress[i][j].n))bad=1;
        if(sub(ric[i][j],stress[i][j]).n)ok=0;
    }
    if(ok!=(mode==0))bad=1;
    send("Q18A");put(k);put(x);put(y);put(mode);
    ALL(i)put(scaled(ric[i][i],s*s));
    ALL(i)put(scaled(stress[i][i],25*s*s));
    put(scaled(div,s*s));put(ok);send("\n");
}
void check_all(void){
    int ks[4]={-5,-2,2,5},xs[3]={-3,0,2},ys[3]={-4,0,3};
    ALL(i)for(int j=0;j<3;j++)for(int l=0;l<3;l++)for(int m=0;m<5;m++)
        sample(ks[i],xs[j],ys[l],m);
    send(bad?"Q18A fail 1\n":"Q18A fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
