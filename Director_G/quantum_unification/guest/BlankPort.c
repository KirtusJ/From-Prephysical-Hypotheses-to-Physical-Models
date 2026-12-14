/* The blank-output obstruction on X_3(4). All probability units are 1/24.
   Every signed Gaussian input is visited, with all disjoint mixer choices
   and four relative rotations. No floating point or random sampling. */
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
static void field(const char *name,unsigned n) {
    char s[12]; int i=11; s[i]=0;
    do { s[--i]=(char)('0'+n%10); n/=10; } while(n);
    out("Q1 ");out(name);out(" ");out(s+i);out("\n");
}
typedef struct {int a,b;} G;
typedef struct {G z[4];} State;
typedef struct {int p[4];} Prob;
static int failures;
static unsigned rows,padded,singles,doubles,excluded,worst,tight,hist[9],alternative;
static int mass(G a) {return a.a*a.a+a.b*a.b;}
static int absolute(int v) {return v>=0?v:-v;}
static G rotate(G z) {G r={-z.b,z.a}; return r;}
static int mix(State *s,int i,int j,int rotation) {
    G a=s->z[i],b=s->z[j];
    while(rotation--) b=rotate(b);
    G sum={a.a+b.a,a.b+b.b},diff={a.a-b.a,a.b-b.b};
    if((sum.a+sum.b)%2!=0) return 0; /* would leave X_3 */
    G u={(sum.a+sum.b)/2,(sum.b-sum.a)/2};
    G v={(diff.a+diff.b)/2,(diff.b-diff.a)/2};
    if(mass(u)+mass(v)!=mass(a)+mass(b)) ++failures;
    s->z[i]=u; s->z[j]=v;
    return 1;
}
static int three(int n) {
    if(!n) return 0;
    if(n==8) return 24;
    if(n==4) return 12;
    if(n==2) return 6;
    if(n==1||n==5) return 9;
    ++failures; return 0;
}
static Prob law(const State *s,int initial) {
    int blank=0,five=0,total=0,n[4]; Prob p;
    for(int i=0;i<4;i++) {
        n[i]=mass(s->z[i]); total+=n[i];
        blank|=(n[i]==0);five|=(n[i]==5);
    }
    if(total!=8) ++failures;
    if(initial) {rows++;padded+=blank;alternative+=five;}
    int t=0;
    for(int i=0;i<4;i++) {
        int a=n[i];
        p.p[i]=five ? (a==5 ? 9 : (blank ? (a==1 ? 9 : 3*a) : 5)) : 3*a;
        if(p.p[i]<0 || (a==0)!=(p.p[i]==0)) ++failures;
        t+=p.p[i];
        if(blank && p.p[i]!=three(a)) ++failures;
    }
    if(t!=24) ++failures;
    return p;
}
static void score(const Prob *p,const State *next,int i,int j,int l,int m,int twice) {
    Prob q=law(next,0);
    int d=p->p[i]+p->p[j]-q.p[i]-q.p[j];
    int e=p->p[l]-q.p[l],f=p->p[m]-q.p[m];
    if(d+e+f!=0) ++failures;
    int v=absolute(d)+(twice?absolute(e+f):absolute(e)+absolute(f));
    if(v%2) ++failures;
    unsigned t=(unsigned)(v/2);
    if(t>4) ++failures;
    if(t>worst) worst=t;
    if(t==4) tight++;
    if(t<=8) hist[t]++;
    if(twice) doubles++; else singles++;
}
static void exercise(const State *s) {
    Prob p=law(s,1);
    for(int i=0;i<4;i++) for(int j=i+1;j<4;j++) {
        int r[2],a=0;
        for(int k=0;k<4;k++) if(k!=i&&k!=j) r[a++]=k;
        for(int u=0;u<4;u++) {
            State t=*s;
            if(!mix(&t,i,j,u)) {excluded+=1+4*(i==0);continue;}
            score(&p,&t,i,j,r[0],r[1],0);
            if(i==0) for(int v=0;v<4;v++) {
                State w=t;
                if(mix(&w,r[0],r[1],v)) score(&p,&w,i,j,r[0],r[1],1);
                else excluded++;
            }
        }
    }
}
static void enumerate(State *x,int at,int sum) {
    if(at==4) {if(sum==8) exercise(x);return;}
    for(int a=-2;a<=2;a++)for(int b=-2;b<=2;b++) {
        G z={a,b};
        if(sum+mass(z)>8)continue;
        x->z[at]=z;
        enumerate(x,at+1,sum+mass(z));
    }
}
static int experiment(void) {
    State s;
    enumerate(&s,0,0);
    if(rows==0||worst!=4||!tight||rows*72!=singles+doubles+excluded) ++failures;
    field("rows",rows);field("padded",padded);field("five",alternative);
    field("single",singles);field("parallel",doubles);field("outside",excluded);
    field("worst_24",worst);field("tight",tight);
    for(int i=0;i<=4;i++){
        char key[]="count0";key[5]=(char)('0'+i);field(key,hist[i]);
    }
    field("fail",(unsigned)failures);
    return failures!=0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
