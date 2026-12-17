/* Direct mode evolution in conformal time. C11, freestanding.
 *
 * Two occupied negative-energy columns of a four-component Dirac field
 * are advanced in a fixed spin basis. The answer uses the asymptotic
 * positive-energy projector. No analytic occupation formula enters.
 *
 * External callers must provide the indicated buffer lengths.
 * This serial kernel is not reentrant. Build without fast math or FMA.
 */
#if defined(_WIN32)
#define API __declspec(dllexport)
int _fltused = 0;
#else
#define API
#endif

#define CAP 16384
#define SAMPLES 257
#define NSUM 6
#define ARGS 8
static double early[CAP], late[CAP], edge[CAP+1];
static double in[ARGS], out[NSUM + SAMPLES];
static int nsteps;
static double halfstep, halfwidth, duration;

API double *parameters(void) { return in; }
API double *result(void) { return out; }
static double mag(double x) { return x < 0.0 ? -x : x; }
static double sq(double x) { return x*x; }
static double largest(double x, double y) { return x > y ? x : y; }
static double root(double x) { return __builtin_sqrt(x); }

/* |u| <= 24. Scale the exponential to [-3/8,0], then square seven times. */
static double shape(double u) {
    double x = -mag(u)/64.0, a = 1.0;
    for (int j=16; j; --j) a = 1.0 + x*a/j;
    for (int j=0; j<7; ++j) a *= a;
    return (u < 0 ? a-1.0 : 1.0-a)/(1.0+a);
}

/* tau is the duration scale, T is the half-window in units of tau.
 * Two exponentials per fourth-order commutator-free step. With h the
 * width of a step, combine its two Gauss nodes into early and late
 * Hamiltonians, each acting for h/2. The early one acts first. */
API int schedule(double tau, double T, int n) {
    nsteps = 0;
    if (!(tau > 0 && tau <= 16 && T >= 2 && T <= 24 && n >= 8 && n <= CAP)) return 1;
    double h = 2*T/n, b = root(3.0)/6.0;
    duration = tau;
    halfwidth = T;
    halfstep = h*tau/2.0;
    for (int i=0; i<n; ++i) {
        double center = -T + (i+0.5)*h;
        double a = shape(center-b*h), c = shape(center+b*h);
        early[i] = 0.5*(a+c) + 2*b*(a-c);
        late[i]  = 0.5*(a+c) - 2*b*(a-c);
        edge[i] = shape(-T + i*h);
    }
    edge[n] = shape(T);
    nsteps = n;
    return 0;
}

typedef struct { double r[4], i[4]; } Spinor;

static void incoming(Spinor *a, Spinor *b, double x, double z, double m) {
    double e = root(sq(x)+sq(z)+sq(m));
    double n = root((e+m)/(2*e)), f = -n/(e+m);
    a->r[0]=f*z; a->r[1]=f*x;    a->r[2]=n; a->r[3]=0;
    b->r[0]=f*x; b->r[1]=-f*z;   b->r[2]=0; b->r[3]=n;
    for (int j=0;j<4;++j) { a->i[j]=0; b->i[j]=0; }
}

static void apply_h(double *v, const double *w, double x, double z, double m) {
    v[0] = m*w[0] + z*w[2] + x*w[3];
    v[1] = m*w[1] + x*w[2] - z*w[3];
    v[2] = z*w[0] + x*w[1] - m*w[2];
    v[3] = x*w[0] - z*w[1] - m*w[3];
}

static void column(Spinor *v, double co, double si, double x, double z, double m) {
    double hr[4], hi[4];
    apply_h(hr, v->r, x, z, m);
    apply_h(hi, v->i, x, z, m);
    for (int j=0;j<4;++j) {
        v->r[j] = co*v->r[j] + si*hi[j];
        v->i[j] = co*v->i[j] - si*hr[j];
    }
}

/* H^2 = E^2 I. Horner expansions through degree 16 in the angle.
 * Reject angles above 1/2 radian instead of extrapolating. */
static int rotate(Spinor *a, Spinor *b, double x, double z, double m) {
    double u = -sq(halfstep)*(sq(x)+sq(z)+sq(m));
    if (!(u >= -0.25 && u <= 0)) return 1;
    double co=1.0, si=1.0;
    for (int j=16; j>0; j-=2) {
        co=1.0+u*co/(j*(j-1));
        si=1.0+u*si/(j*(j+1));
    }
    column(a,co,halfstep*si,x,z,m);
    column(b,co,halfstep*si,x,z,m);
    return 0;
}

/* Store magnitudes of the two positive spin projections of one column. */
static void project(const Spinor *a, double x, double z, double m, double *p) {
    double e = root(sq(x)+sq(z)+sq(m)), n = (e+m)/(2*e);
    double h = 1.0/(e+m);
    p[0] = n*(sq(a->r[0]+h*(z*a->r[2]+x*a->r[3]))+
              sq(a->i[0]+h*(z*a->i[2]+x*a->i[3])));
    p[1] = n*(sq(a->r[1]+h*(x*a->r[2]-z*a->r[3]))+
              sq(a->i[1]+h*(x*a->i[2]-z*a->i[3])));
}

static double measure(const Spinor *a, const Spinor *b, double x, double z, double m,
                      double *spin) {
    double p[2], r[2];
    project(a,x,z,m,p);
    project(b,x,z,m,r);
    spin[0]=p[0]+r[0];
    spin[1]=p[1]+r[1];
    return 0.5*(spin[0]+spin[1]);
}

static double defect(const Spinor *a, const Spinor *b) {
    double aa=0.,bb=0.,re=0.,im=0.;
    for (int i=0;i<4;++i) {
        aa += sq(a->r[i])+sq(a->i[i]);
        bb += sq(b->r[i])+sq(b->i[i]);
        re += a->r[i]*b->r[i]+a->i[i]*b->i[i];
        im += a->r[i]*b->i[i]-a->i[i]*b->r[i];
    }
    return largest(largest(mag(aa-1.),mag(bb-1.)),root(re*re+im*im));
}

/* Arguments: M, d, Q=qA, s, z (outgoing kinetic), canonical offset,
 * gauge offset, samples-1 (zero omits the instantaneous trace).
 * A gauge shift must move the two offsets together. A deliberate offset
 * mismatch is retained solely as a falsification control.
 * Results: per-spin mean, up, down, max Gram defect, tau, T,
 * then instantaneous positive-energy occupations on an evenly spaced
 * time grid. The final trace entry uses the endpoint field at finite T,
 * whereas result[0] uses the out projector at +infinity. */
API int solve(void) {
    double m=in[0], d=in[1], q=in[2], u=in[3], z=in[4];
    if (!nsteps || !(m>0 && m<=100 && mag(d)<1 && mag(q)<=100 &&
          u>=0 && u<=1e4 && mag(z)<=100 && mag(in[5])<=100 &&
          mag(in[6])<=100 && in[7]>=0 && in[7]<SAMPLES)) return 2;
    int nt=(int)in[7];
    if (nt!=in[7] || (nt && nsteps%nt)) return 3;
    int stride=nt ? nsteps/nt : nsteps;
    double x=root(u), canonical=z+q+in[5], offset=in[6], err=0.;
    Spinor a, b;
    incoming(&a,&b,x,canonical-(-q+offset),m*(1.-d));
    for (int j=0; j<=nsteps; ++j) {
        if (j%64==0 || j==nsteps) err=largest(err,defect(&a,&b));
        if (nt && j%stride==0) {
            double v[2];
            out[NSUM+j/stride]=measure(&a,&b,x,canonical-(q*edge[j]+offset),
                                        m*(1.+d*edge[j]),v);
        }
        if (j==nsteps) break;
        if (rotate(&a,&b,x,canonical-(q*early[j]+offset),m*(1.+d*early[j]))) return 4;
        if (rotate(&a,&b,x,canonical-(q*late[j]+offset), m*(1.+d*late[j]))) return 4;
    }
    out[0]=measure(&a,&b,x,canonical-(q+offset),m*(1.+d),out+1);
    out[3]=err;
    out[4]=duration;
    out[5]=halfwidth;
    if (!(err<1e-8 && mag(out[1]-out[2])<1e-8)) return 5;
    for (int j=0; j<(nt ? NSUM+nt+1 : NSUM); ++j)
        if (j!=4 && j!=5 && !(out[j]>=0. && out[j]<=1.+1e-8)) return 6;
    return 0;
}
