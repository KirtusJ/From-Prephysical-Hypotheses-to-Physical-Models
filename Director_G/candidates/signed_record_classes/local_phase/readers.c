/* PCP-OS x86-64, or compile with -DHOST on an ordinary C compiler. */
#ifdef HOST
#include <stdio.h>
static void out(const char *s) { fputs(s,stdout); }
static void number(unsigned n) { printf("%u",n); }
#else
static long syscall3(long n,long a,const char *s,long len) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(n),"D"(a),"S"(s),"d"(len):"rcx","r11","memory");
    return r;
}
static void out(const char *s) {
    int n=0;
    while(s[n]) ++n;
    while(n) {long k=syscall3(1,1,s,n); if(k<=0) return; s+=k; n-=k;}
}
static void number(unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]='0'+n%10; n/=10; } while(n);
    out(s+i);
}
#endif
static void field(unsigned n) {out(" ");number(n);}
/* Test real parity projectors on the computational basis representation
   of all eight tensor-eigenvectors. No individual sign is read by the protocol. */
static int pc(int x) {return (x&1)+((x>>1)&1)+((x>>2)&1);}
static int sign(int bit) {return bit ? -1 : 1;}
static void q(const int *v,int *z,int bit) {
    /* -J_0 J_bit, in little-endian order. */
    int m=(1<<bit)|1;
    for(int i=0;i<8;i++) z[i^m]=-sign(pc(i&m)&1)*v[i];
}
static void project(const int *v,int *z,int grade,int flip) {
    int a[8],b[8];
    q(v,a,1);
    for(int i=0;i<8;i++) b[i]=v[i]+sign(grade&1)*a[i];
    q(b,a,2);
    for(int i=0;i<8;i++) z[i]=(b[i]+sign(grade&2)*a[i])*sign(flip&i&1);
}
/* Return the minus bit of the output eigenvalue, or a negative error. */
static int act(int input,int rule) {
    int re[8],im[8],r[8],s[8],mass=0,res=-1;
    const int rr[4]={1,0,-1,0},ii[4]={0,-1,0,1};
    for(int i=0;i<8;i++) {
        int factor=sign(pc(input&i)&1);
        re[i]=rr[pc(i)]*factor;
        im[i]=ii[pc(i)]*factor;
    }
    for(int m=0;m<4;m++) {
        int norm=0;
        project(re,r,m,(rule>>m)&1);
        project(im,s,m,(rule>>m)&1);
        for(int i=0;i<8;i++) norm+=r[i]*r[i]+s[i]*s[i];
        mass+=norm;
        if(!norm) continue;
        if(norm!=128 || res!=-1) return -2;
        for(int b=0;b<2;b++) {
            int valid=1;
            for(int i=0;i<8;i++) {
                /* (J_0 z)_(i xor 1) = (-1)^i z_i */
                if(sign(i&1)*r[i]!=-sign(b)*s[i^1] ||
                   sign(i&1)*s[i]!= sign(b)*r[i^1]) valid=0;
            }
            if(valid) res=b;
        }
        if(res<0) return -3;
    }
    return mass==128 ? res : -4;
}

/* Base 10^4. Even 16*8000^64 fits in 64 limbs. */
#define LIMBS 64
typedef struct {unsigned v[LIMBS];} big;
static int addpow(big *a,unsigned x,unsigned k) {
    big z;
    for(int i=0;i<LIMBS;i++) z.v[i]=!i;
    for(unsigned j=0;j<k;j++) {
        unsigned carry=0;
        for(unsigned i=0;i<LIMBS;i++) {
            unsigned b=z.v[i]*x+carry;
            z.v[i]=b%10000;carry=b/10000;
        }
        if(carry) return 1;
    }
    unsigned carry=0;
    for(unsigned i=0;i<LIMBS;i++){
        unsigned b=a->v[i]+z.v[i]+carry;
        a->v[i]=b%10000;carry=b/10000;
    }
    return carry!=0;
}
static int cmp(const big *a,const big *b) {
    for(int i=LIMBS-1;i>=0;i--) if(a->v[i]!=b->v[i])
        return a->v[i]>b->v[i] ? 1:-1;
    return 0;
}
static void emit(const big *a) {
    int j=LIMBS-1;
    while(j && !a->v[j]) j--;
    field(a->v[j--]);
    for(;j>=0;j--) {
        unsigned v=a->v[j];
        if(v<1000) out("0");
        if(v<100) out("0");
        if(v<10) out("0");
        number(v);
    }
    out("\n");
}
static int run(void) {
    unsigned x[16][8];
    for(int rule=0;rule<16;rule++) {
        unsigned table=0;
        for(int y=0;y<8;y++) {
            int b=act(y,rule);
            if(b<0) return 10-b;
            table|=(unsigned)b<<y;
        }
        for(int j=0;j<4;j++) if(!(((table>>j)^(table>>(7-j)))&1)) return 21;
        out("RULE");field((unsigned)rule);field(table);
        for(int h=0;h<8;h++) {
            unsigned mass=0;
            for(int y=0;y<8;y++) if(!((table>>y)&1)) {
                unsigned w=1;
                for(int bit=1;bit<8;bit<<=1) w*=((h^y)&bit) ? 1:19;
                mass+=w;
            }
            if(mass>8000) return 22;
            x[rule][h]=mass;
            field(mass);
        }
        out("\n");
    }
    for(unsigned k=2;k<=64;k++) {
        big best;
        unsigned ties=0;
        for(unsigned i=0;i<LIMBS;i++) best.v[i]=0;
        for(unsigned rule=0;rule<16;rule++) {
            big score;
            for(int j=0;j<LIMBS;j++) score.v[j]=0;
            for(int h=0;h<8;h++)
                if(addpow(&score,x[rule][h],k) || addpow(&score,8000-x[rule][h],k)) return 23;
            int c=cmp(&score,&best);
            if(c>0) {
                for(int j=0;j<LIMBS;j++) best.v[j]=score.v[j];
                ties=0;
            }
            if(c>=0) ties|=1U<<rule;
        }
        out("GROUP");field(k);field(ties);emit(&best);
    }
    return 0;
}
#ifdef HOST
int main(void) { return run(); }
#else
void test(void) {int status=run(); syscall3(60,status,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call test\n ud2\n");
#endif
