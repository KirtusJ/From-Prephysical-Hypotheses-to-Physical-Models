/* Optional -DHOST build. Use cursor.c from this directory. */
#define CURSOR_LIBRARY
#include "cursor.c"

/* Unconditional last-pair read followed by continuing to angle pi.
   Matrix columns for e_s and f_s are c e_s + x e_(-s), f_s.
   The final adverse instrument exchanges e_s and f_s. */
static I snap[N];
static I isqrt_near(I x) {
    I r=0;
    for(I b=1LL<<28;b;b/=2) if((r+b)*(r+b)<=x) r+=b;
    return r+(x>r*r+r);
}
static void read_pair(int sign,int test) {
    const I ratios[]={0,S/4,S/2,S,0,-S};
    I x=ratios[test],c=isqrt_near(S*S-x*x);
    int bit=d/4;
    for(int b=0;b<=m;b++) for(int i=0;i<bit;i++){
        int r=b*d+i;
        I u=snap[r]-sign*snap[r+3*bit],v=snap[r+bit]+sign*snap[r+2*bit];
        if(test==4){I t=u;u=v;v=t;}
        psi[r]=near((c+x)*u,2*S);
        psi[r+3*bit]=sign*near((x-c)*u,2*S);
        psi[r+bit]=near(v,2);
        psi[r+2*bit]=sign*near(v,2);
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
            for(int test=0;test<6;test++) {
                I norm=0,ok=0,again=0,echo=0,right=0;
                for(int sign=-1;sign<=1;sign+=2) {
                    read_pair(sign,test);
                    for(int i=0;i<n;i++){
                        I p=psi[i]*psi[i];
                        if(sign==s) ok+=p;
                        int a=d/4,b=d/2;
                        again+=psi[i]*near(psi[i]-sign*z(i,a)*z(i,b)*psi[i^(a|b)],2);
                    }
                    for(int i=tick;i<48;i++) advance();
                    for(int i=0;i<n;i++) {
                        I p=psi[i]*psi[i];
                        norm+=p;
                        if(i<d) {echo+=p;if(sign==s) right+=p;}
                    }
                }
                out("ECHO");field(seed);field(tick);field(test);
                ppm(norm);ppm(ok);ppm(again);ppm(echo);ppm(right);out("\n");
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
