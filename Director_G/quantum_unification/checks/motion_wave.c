/* Numerical stress test only. Integrate the circular scalar equations with
 * independently evolved logarithmic width and two moving material walls.
 * A smooth sample starts at eta=-1/4. The unperturbed empty encounter is at 0.
 * Usage: motion_wave N k profile [trace_stride]. Energy = 2^-k, b=R*=1. */
#if __has_include(<stdio.h>) && __has_include(<math.h>)
#include <stdio.h>
#include <math.h>
#include <stdlib.h>
#else
int printf(const char *,...);
int atoi(const char *);
double sqrt(double), log(double), exp(double), fabs(double), asinh(double);
void exit(int);
#endif

#define MAXN 2048
#define OUT 0.20
typedef struct {
    double a,logl,wa,wb,t,ia,ib;
    double p[MAXN+1],m[MAXN+1];
} State;
static State current,temp,k[4];
static double delta,eps;
static int N;
typedef struct {double l,dl,U,W,C,V,Dop;} Wall;
static double sq(double x){return x*x;}
static void need(int ok){
    if(!ok){printf("invalid branch, grid, or value\n");exit(2);}
}
static Wall wall(double r,double w,int s,double d){
    double mass=(s<0?.10:.15);
    double l=mass*(r+1/r),dl=mass*(1-1/sq(r));
    double u=sqrt(d*d+w*w),v=u+s*l;
    need(r>0&&d>0&&v>fabs(w));
    return (Wall){l,dl,u,v,sqrt(v*v-w*w),w/v,(v-s*w)/(v+s*w)};
}
/* Exact lossless vacuum kinematics at the encounter. */
static double outside(double c,double w,double l){
    double u=sqrt(c*c+w*w)-l;
    need(u>fabs(w));
    return sqrt(u*u-w*w);
}
static void vacuum(double *r,double *w,int s,double d,double length){
    double h=length/1024;
    for(int i=0;i<1024;i++){
        double r0=*r,w0=*w,x=0,y=0,rx=0,wx=0;
        for(int j=0;j<4;j++){
            double r=r0+x,w=w0+y;
            Wall m=wall(r,w,s,d);
            double v=m.V,f=-m.U*m.dl/m.l;
            x=h*(j<2?.5:1)*v; y=h*(j<2?.5:1)*f;
            rx+=(j==0||j==3?1:2)*v;wx+=(j==0||j==3?1:2)*f;
        }
        *r=r0+h*rx/6; *w=w0+h*wx/6;
    }
}
/* Fifth order upwind-biased interior derivative, fourth order closures.
 * Argument i counts grid nodes along the characteristic direction.
 * p is always at the evaluation point, including for negative stride. */
static double slope(const double *p,int j,int i){
    if(i==1)return (-3*p[-j]-10*p[0]+18*p[j]-6*p[2*j]+p[3*j])/12;
    if(i==2)return (p[-2*j]-8*p[-j]+8*p[j]-p[2*j])/12;
    if(i==N-1)return (3*p[j]+10*p[0]-18*p[-j]+6*p[-2*j]-p[-3*j])/12;
    if(i==N)return (25*p[0]-48*p[-j]+36*p[-2*j]-16*p[-3*j]+3*p[-4*j])/12;
    return (-2*p[-3*j]+15*p[-2*j]-60*p[-j]+20*p[0]+30*p[j]-3*p[2*j])/60;
}

static void reflect(State *z,Wall a,Wall b){
    z->m[0]=-a.Dop*z->p[0];
    z->p[N]=-b.Dop*z->m[N];
}
static void rhs(State *z,State *y){
    double L=exp(z->logl),A=z->a,B=A+L;
    Wall a=wall(A,z->wa,-1,1), b=wall(B,z->wb,1,delta);
    reflect(z,a,b);
    double v=b.V-a.V;
    y->t=L; y->a=L*a.V; y->logl=v;
    y->ia=A*eps/L*a.Dop*sq(z->p[0]);
    y->ib=B*eps/L*b.Dop*sq(z->m[N]);
    y->wa=a.U/a.l*(-sq(a.C)*y->ia/a.W-L*a.dl);
    y->wb=b.U/b.l*( sq(b.C)*y->ib/b.W-L*b.dl);
    for(int i=0;i<=N;i++){
        double x=(double)i/N,V=a.V+x*v,r=A+x*L;
        double f=L*(z->p[i]-z->m[i])/(2*r);
        y->p[i]=(i==N)?0:v*z->p[i]+f-N*(1+V)*slope(z->p+i,-1,N-i);
        y->m[i]=(i==0)?0:v*z->m[i]+f-N*(1-V)*slope(z->m+i, 1,i);
    }
}
static void adv(State *y,const State *z,double h,const State *r){
#define TMP(f) y->f=z->f+h*r->f
    TMP(t);TMP(a);TMP(logl);TMP(wa);TMP(wb);TMP(ia);TMP(ib);
    for(int i=0;i<=N;i++){TMP(p[i]);TMP(m[i]);}
#undef TMP
}
static void step(double h){
    State *z=&current;
    rhs(z,k);
    adv(&temp,z,h/2,k);rhs(&temp,k+1);
    adv(&temp,z,h/2,k+1);rhs(&temp,k+2);
    adv(&temp,z,h,k+2);rhs(&temp,k+3);
#define UP(f) z->f+=h*(k[0].f+2*(k[1].f+k[2].f)+k[3].f)/6
    UP(t);UP(a);UP(logl);UP(wa);UP(wb);UP(ia);UP(ib);
    for(int i=0;i<=N;i++){UP(p[i]);UP(m[i]);}
#undef UP
}
static double profile(double x,int n){
    if(x==0||x==1)return 0;
    double y=x*(1-x),v=exp(4-1/y);
    return n==0?v:v*(x-.31)*6;
}
static int weight(int i){return (i==0||i==N)?1:(i%2?4:2);}
static void init(int exponent,int n){
    State *z=&current;
    eps=1;
    for(int i=0;i<exponent;i++)eps/=2;
    double A=1,B=1,U=.24,V=-.27;
    double C=wall(A,U,-1,1).C,d=outside(C,V,.30);
    vacuum(&A,&U,-1,1,-.25);vacuum(&B,&V,1,d,-.25);
    double L=B-A;
    z->a=A;z->logl=log(L);z->wa=U;z->wb=V;z->t=-.25;
    delta=outside(wall(A,U,-1,1).C*exp(-eps),V,.15*(B+1/B));
    double e=0;
    for(int i=0;i<=N;i++){
        double x=(double)i/N;
        z->p[i]=profile(x,n);
        e+=weight(i)*(A+x*L)*sq(z->p[i]);
    }
    double scale=sqrt(3.0*N*L/e);
    for(int i=0;i<=N;i++)z->m[i]=(z->p[i]*=scale);
}

static State saved;
static double maxerr,maxtrace,Lmin=10,tmin,Emax,PmaxA,PmaxB;
static double high(double a,double b){return a>b?a:b;}
static void monitor(int trace){
    State *z=&current;
    double L=exp(z->logl),A=z->a,B=A+L;
    Wall a=wall(A,z->wa,-1,1), b=wall(B,z->wb,1,delta);
    reflect(z,a,b);
    double E=0,v=0;
    for(int i=0;i<=N;i++){
        double x=(double)i/N;
        E+=weight(i)*(A+x*L)*(sq(z->p[i])+sq(z->m[i]));
        v+=weight(i)*(z->p[i]-z->m[i]);
    }
    E*=eps/(6.0*N*L); v/=6.0*N;
    double err=fabs(log(a.C/b.C)-E);
    need(E>=0&&E<5&&fabs(v)<1&&err<1);
    maxerr=high(maxerr,err);
    maxtrace=high(maxtrace,fabs(v));
    Emax=high(Emax,E);
    double fa=A*eps/sq(L)*a.Dop*sq(z->p[0]),fb=B*eps/sq(L)*b.Dop*sq(z->m[N]);
    PmaxA=high(PmaxA,fa);PmaxB=high(PmaxB,fb);
    if(L<Lmin){Lmin=L;tmin=z->t;}
    if(trace)printf("Z %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g %.12g\n",
        z->t,L,A,a.V,b.V,E,z->ia,z->ib,fa,fb,err);
}
int main(int argc,char **argv){
    need(argc==4||argc==5);
    N=atoi(argv[1]);
    int exponent=atoi(argv[2]),n=atoi(argv[3]),stride=argc==5?atoi(argv[4]):0;
    need(N>=16&&N<=MAXN&&N%2==0&&(n==0||n==1)&&exponent>=5&&exponent<=28&&stride>=0);
    init(exponent,n);
    double h=.25/N;
    int j=0;
    while(current.t<OUT){
        monitor(stride&&j%stride==0);
        double rem=OUT-current.t;
        if(rem<1.1*h*exp(current.logl)){
            saved=current;
            double l=0,r=h;
            step(h);
            if(current.t>=OUT){
                for(int m=0;m<45;m++){
                    double mid=.5*(l+r);
                    current=saved; step(mid);
                    if(current.t>=OUT)r=mid;else l=mid;
                }
                break;
            }
        }else step(h);
        need(++j<1000*N);
    }
    monitor(stride>0);
    need(fabs(current.t-OUT)<1e-12);
    printf("W %d %d %d %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g %.13g\n",
           N,exponent,n,delta,Lmin/eps,tmin,Emax,eps*PmaxA,eps*PmaxB,current.ia,current.ib,
           current.a,current.a+exp(current.logl),current.wa,current.wb,maxerr,maxtrace);
    return 0;
}
