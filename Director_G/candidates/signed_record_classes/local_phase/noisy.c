/* Optional -DHOST build. Use cursor.c from this directory. */
#define CURSOR_LIBRARY
#include "cursor.c"

/* Last station, sector-preserving readers, e = numerator / 50.
   0 = negative relative phase, 1 = record true sector on a private tag,
   2 = positive square root, 3 = least return at fixed scalar effects. */
static I snap[N];
static I isqrt_near(I x) {
    I r=0;
    for(I b=1LL<<28;b;b/=2) if((r+b)*(r+b)<=x) r+=b;
    return r+(x>r*r+r);
}
static void read_pair(int y,int num,int mode,int tag){
    I hi=isqrt_near(near(S*S*(50-num),50)),lo=isqrt_near(near(S*S*num,50));
    int bit=d/4;
    for(int r=0;r<n;r++) psi[r]=0;
    for(int s=-1;s<=1;s+=2){
        I a=y==s?hi:lo, b=y==s?lo:hi;
        I c=a,f=a,g=0;
        if(mode==0 && y!=s) c=f=-a;
        if(mode==1 && tag!=(s!=y)) c=f=0;
        if(mode==3){
            I t=a<b/2?a:b/2;
            if(!tag) c=-t;
            else {c=f=0;g=isqrt_near(a*a-t*t);}
        }
        for(int j=0;j<=m;j++) for(int i=0;i<bit;i++){
            int r=j*d+i;
            I u=snap[r]-s*snap[r+3*bit],v=snap[r+bit]+s*snap[r+2*bit];
            I U=near(c*u,2*S),V=near(f*v+g*u,2*S);
            psi[r]+=U;psi[r+3*bit]-=s*U;
            psi[r+bit]+=V;psi[r+2*bit]+=s*V;
        }
    }
}
static int run(void){
    k=2;m=3;d=64;n=d*(m+1);
    for(int j=1;j<=m;j++) h[j]=step(j*(m+1-j));
    for(int seed=0;seed<4;seed++) {
        int s=(seed&2)?-1:1;
        for(int tick=8;tick<=16;tick+=4) {
            for(int r=0;r<n;r++) psi[r]=0;
            if(seed&1) {psi[1]=S;psi[2]=s*S;}
            else {psi[0]=S;psi[3]=-s*S;}
            for(int i=0;i<tick;i++) advance();
            for(int r=0;r<n;r++) snap[r]=psi[r];
            const int errors[]={0,1,5,25};
            for(int t=0;t<4;t++) for(int mode=0;mode<4;mode++) {
                int num=errors[t];
                I norm=0,ok=0,sharp=0,again=0,echo=0;
                for(int y=-1;y<=1;y+=2) for(int tag=0;tag<=mode%2;tag++) {
                    read_pair(y,num,mode,tag);
                    for(int i=0;i<n;i++){
                        int a=d/4,b=d/2;
                        I p=near(psi[i]-y*z(i,a)*z(i,b)*psi[i^(a|b)],2);
                        if(y==s) ok+=psi[i]*psi[i];
                        sharp+=psi[i]*p;
                        again+=psi[i]*near((50-num)*p+num*(psi[i]-p),50);
                    }
                    for(int i=tick;i<48;i++) advance();
                    for(int i=0;i<n;i++) {
                        I p=psi[i]*psi[i];
                        norm+=p;
                        if(i<d) echo+=p;
                    }
                }
                out("NOISY");field(seed);field(tick);field(num);field(mode);
                ppm(norm);ppm(ok);ppm(sharp);ppm(again);ppm(echo);out("\n");
            }
        }
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
