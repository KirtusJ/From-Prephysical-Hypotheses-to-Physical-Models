/* Q45. Search the two-level law, integrate the copied-field equations
 * and enumerate the finite-register vote. No floating-point library. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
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
    out("Q16B");out(line);used=0;
}


static int bad;


#define Q (1LL<<45)
#define PI 110534964875444LL
typedef __int128 W;

static I mul(I x,I y){
    W a=(W)x*y;
    W b=a<0?-((-a+Q/2)>>45):((a+Q/2)>>45);
    if(b>9223372036854775807LL || b< -9223372036854775807LL){bad=1;return 0;}
    return (I)b;
}
static I posdiv(I x,I d) {
    if(x<0 || d<=0){bad=1;return 0;}
    return (x+d/2)/d;
}
static I decay(I v){
    /* exp(-v), 0 <= v <= 33 */
    if(v<0||v>33*Q){bad=1;return 0;}
    I x=posdiv(v,64),s=Q;
    for(int j=14;j>=1;j--)s=Q-posdiv(mul(s,x),j);
    for(int j=1;j<=6;j++)s=mul(s,s);
    return s;
}

static I ratio(I x,I d){
    /* 0<=x<=d, returns round(Q*x/d) without 128-bit division. */
    if(x<0||d<=0||x>d||d>64*Q){bad=1;return 0;}
    if(x==d)return Q;
    I q=0;
    for(int i=0;i<45;i++){x*=2;q*=2;if(x>=d){q++;x-=d;}}
    return q+(2*x>=d);
}
static I scale(I x,I power){
    if(x<0)return -scale(-x,power);
    if(x>512*Q||power<1||power>100000000){bad=1;return 0;}
    return (I)(((W)x*power+Q/2)>>45);
}
static I sine(I t){
    if(t<0 || t>PI){bad=1;return 0;}
    if(2*t>PI)t=PI-t;
    I z=mul(t,t),v=Q;
    for(int i=11;i>=1;i--)v=Q-posdiv(mul(v,z),(2*i)*(2*i+1));
    return mul(v,t);
}
static I score(I x,I a,int theta){
    I p=ratio(a,x);
    I s=sine(posdiv(theta*(Q-decay(x)),2));
    return 4*mul(mul(p,Q-p),mul(s,s));
}
static void law(int a32,int theta){
    I a=a32*(Q/32);
    I l=2*a, h=30*Q;
    if(theta*Q>PI){
        I x=0;
        for(int i=0;i<50;i++){
            I q=(x+h)/2;
            if(theta*(Q-decay(q))<PI)x=q;else h=q;
        }
    }
    int ok=l>=h;
    I best=h;
    if(!ok){
        /* Direct ternary maximization of contrast squared. */
        for(int i=0;i<52;i++){
            I j=(h-l)/3;
            if(score(l+j,a,theta)<score(h-j,a,theta))l+=j;else h-=j;
        }
        best=(l+h)/2;
    }
    I p=ok?Q/2:ratio(a,best);
    I sc=ok?Q:score(best,a,theta);
    if(mul(best,p)>a+32 || p>Q/2 || best<=0 || sc<0 || sc>Q+64)bad=1;
    put(1);put(a32);put(theta);put(ok);put(scale(best,1000));
    put(scale(p,1000));put(scale(sc,100000000));flush();
}

/* State: p=exp(it), j=exp(it)*v_rot, h=third component.
 * p'=ip, j'=i(z-k)j-ik p, h'=iz j, 0<=t<=2pi. */
typedef struct { I a[6]; } Vec;
static Vec slope(Vec x,I z,int k,I step){
    Vec d;
    for(int i=0;i<2;i++){
        I sign=i==0?-1:1;
        I p=x.a[1-i], q=x.a[3-i];
        d.a[i]=sign*mul(step,p);
        d.a[i+2]=sign*mul(step,mul(z-k*Q,q)-k*p);
        d.a[i+4]=sign*mul(step,mul(z,q));
    }
    return d;
}
static Vec add(Vec v,Vec d,int scale0){
    for(int i=0;i<6;i++)v.a[i]+=d.a[i]/scale0;
    return v;
}
static void trajectory(int k,int z4){
    const int n=4096;
    I z=z4*(Q/4), step=posdiv(2*PI,n);
    Vec s={{Q,0,0,0,0,0}};
    for(int j=0;j<n;j++){
        Vec a=slope(s,z,k,step);
        Vec b=slope(add(s,a,2),z,k,step);
        Vec c=slope(add(s,b,2),z,k,step);
        Vec d=slope(add(s,c,1),z,k,step);
        for(int i=0;i<6;i++){
            s.a[i]+=(a.a[i]+2*b.a[i]+2*c.a[i]+d.a[i])/6;
            if(s.a[i]>256*Q||s.a[i]<-256*Q){bad=1;return;}
        }
    }
    if(s.a[0]<Q-100000||s.a[0]>Q+100000||s.a[1]<-100000||s.a[1]>100000)bad=1;
    put(2);put(k);put(z4);put(scale(s.a[4]-s.a[2],1000000));
    put(scale(s.a[5]-s.a[3],1000000));flush();
}
static I root01(I x){
    I l=0,h=Q;
    for(int n=0;n<45;n++){
        I j=(h+l)/2;
        if(mul(j,j)<x)l=j;else h=j;
    }
    return h;
}
static I cosine(I u){
    if(2*u<=PI) return sine(PI/2-u);
    return -sine(u-PI/2);
}
static void three(int n){
    /* delta=w=1/4; h=1/16, gamma=11/16; cost cap 9/16. */
    I t=posdiv(PI*(16+n)*267,64*256);
    I x=root01(15*(Q/32)),y=Q/4;
    I c[3]={x,y,x}, m[3][3]={{0,0,0},{0,0,0},{0,0,0}};
    m[0][1]=m[1][2]=Q/4; m[0][2]=root01(7*(Q/8));
    if(Q-267*(Q/1024)<decay(9*Q/16))bad=1;
    I gain=0;
    for(int a=0;a<3;a++){
        I y0=a*t/2;
        I vr=mul(c[a],cosine(y0)),vi=mul(c[a],sine(y0));
        for(int b=a+1;b<3;b++){
            I y1=b*t/2;
            I wr=mul(c[b],cosine(y1)),wi=mul(c[b],sine(y1));
            gain+=2*mul(m[a][b],mul(vr,wi)-mul(vi,wr));
        }
    }
    if(gain<=root01(Q/2)||gain>Q)bad=1;
    put(4);put(n);put(scale(gain,10000000));flush();
}
static void votes(void){
    /* z=2pi*|y-1/2|, with |y-1/2| between 1/8 and 3/8. */
    if(decay(9*Q/2)>=27*(Q/2048))bad=1;
    for(int i=0;i<=32;i++){
        I d=sine(posdiv(PI*(16+i),64));
        I p=posdiv(Q+d,2),tot=0,win=0;
        for(int j=0;j<8;j++){
            int good=0;I mass=Q;
            for(int u=0;u<3;u++){
                int v=(j>>u)&1;good+=v;
                mass=mul(mass,v?p:Q-p);
            }
            tot+=mass;if(good>=2)win+=mass;
        }
        if(tot<Q-32||tot>Q+32||win<p-32)bad=1;
        put(3);put(i);put(scale(d,10000000));put(scale(2*win-Q,10000000));flush();
    }
}
static int experiment(void){
    const int theta[]={1,3,5,9};
    const int freqs[]={-8,-4,0,2,4,5,8,12};
    for(int a=1;a<=64;a*=4)for(int i=0;i<4;i++)law(a,theta[i]);
    for(int k=-2;k<=2;k+=4)for(int i=0;i<8;i++)trajectory(k,freqs[i]);
    votes();
    for(int n=0;n<=32;n++)three(n);
    if(bad){out("Q16B fail 1\n");return 1;}
    out("Q16B fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
