/* BH4V, Director Codex / Vertex. Vacuum axisymmetric BSSN.
   Physical Cartesian order x,z,y, with spin/reflection-odd fields zero.
   No file access, threads, callbacks, libc or memory ownership in this kernel. */
#if defined(_WIN32)
# define API __declspec(dllexport)
int _fltused=0;
#else
# define API
#endif
enum { GX=8,GZ,K,L,Q,NV };
typedef struct { double v[NV]; } Cell;
typedef struct {
    double ix, bx,bz, bxx,bzz; /* 1/x, dq/dx, dq/dz, second map derivatives */
    double w, fx,fz, fxx,fxz,fzz; /* psi_0^-4 and log psi_0 derivatives */
} Pre;
#define FOR(i) for(int i=0;i<3;i++)
#define GHOST 3
#define D(a,b) ((a)==(b))

static inline double d1(const Cell *f,int k,int s) {
    return f[-2*s].v[k]-f[2*s].v[k]+8*(f[s].v[k]-f[-s].v[k]);
}
static inline double d2(const Cell *f,int k,int s) {
    return 16*(f[-s].v[k]+f[s].v[k])-30*f[0].v[k]-f[-2*s].v[k]-f[2*s].v[k];
}
static inline double d6(const Cell *f,int k,int s) {
    return f[-3*s].v[k]+f[3*s].v[k]-6*(f[-2*s].v[k]+f[2*s].v[k])
         +15*(f[-s].v[k]+f[s].v[k])-20*f[0].v[k];
}

static inline void sym(double g[3][3],const double *v,double add) {
    g[0][0]=add+v[0]; g[1][1]=add+v[1]; g[2][2]=add+v[2];
    g[0][1]=g[1][0]=v[3];
    g[0][2]=g[2][0]=g[1][2]=g[2][1]=0;
}

/* Fixed zero shift preserves the puncture locations. The determinant
   and trace projections are algebraic constraints only. */
API int project(int n,Cell *u) {
    for(int i=GHOST;i<n-GHOST;i++)for(int j=GHOST;j<n-GHOST;j++){
        double *v=u[i*n+j].v;
        const double a=1+v[0],b=1+v[1],c=1+v[2],d=v[3],ab=a*b-d*d;
        const double det=ab*c;
        if(!(a>0 && b>0 && c>0 && det>0.9 && det<1.1 && v[Q]>-1 && v[L]>-1)) return i*n+j;
        const double tr=((b*v[4]+a*v[5]-2*d*v[7])/ab+v[6]/c)/3;
        double r=1;
        for(int m=0;m<5;m++)r=r*(4-det*r*r*r)/3;
        for(int m=0;m<4;m++){
            double gm=v[m]+(m!=3);
            v[4+m]-=tr*gm;
            v[m]+=gm*(r-1);
        }
    }
    return 0;
}

static inline void reflect(Cell *dst,const Cell *src,int index) {
    for(int k=0;k<NV;k++)
        dst->v[k]=((k==3||k==7||k==index)?-1:1)*src->v[k];
}
API void rhs(int n,double ih,double ko,Cell *u,const Pre *background,Cell *out,int diagnostics) {
    for(int i=0;i<GHOST;i++)for(int j=GHOST;j<n;j++)
        reflect(u+i*n+j,u+(2*GHOST-1-i)*n+j,GX);
    for(int j=0;j<GHOST;j++)for(int i=0;i<n;i++)
        reflect(u+i*n+j,u+i*n+2*GHOST-1-j,GZ);
    const double f1=ih/12, f2=ih*ih/12;
    for(int r=GHOST;r<n-GHOST;r++)for(int s=GHOST;s<n-GHOST;s++){
        const int idx=r*n+s;
        const Cell *p=u+idx;
        const Pre b=background[idx];
        const double *v=p->v;
        double *rhs=out[idx].v;
        const double invx=b.ix, alpha=1+v[L], q=1+v[Q], chi=b.w*q, trace=v[K];
        double dx[NV],dz[NV],xx[NV],xz[NV],zz[NV],yy[NV];
        for(int k=0;k<NV;k++){
            dx[k]=b.bx*f1*d1(p,k,n);
            dz[k]=b.bz*f1*d1(p,k,1);
            if(k<4 || k==Q || k==L) {
                xx[k]=b.bx*b.bx*f2*d2(p,k,n)+b.bxx*f1*d1(p,k,n);
                zz[k]=b.bz*b.bz*f2*d2(p,k,1)+b.bzz*f1*d1(p,k,1);
                xz[k]=b.bx*b.bz*f1*f1*(d1(p-2*n,k,1)-d1(p+2*n,k,1)+8*(d1(p+n,k,1)-d1(p-n,k,1)));
                yy[k]=dx[k]*invx;
            }
        }
        /* Rotate the xz-plane stencil into the ignorable y direction. */
        yy[0]-=2*(v[0]-v[2])*invx*invx;
        yy[2]+=2*(v[0]-v[2])*invx*invx;
        yy[3]-=v[3]*invx*invx;
        double g[3][3], inv[3][3], A[3][3], dg[3][3][3];
        sym(g,v,1); sym(A,v+4,0);
        const double idet=1/(g[0][0]*g[1][1]-v[3]*v[3]);
        inv[0][0]=g[1][1]*idet; inv[1][1]=g[0][0]*idet;
        inv[0][1]=inv[1][0]=-v[3]*idet; inv[2][2]=1/g[2][2];
        inv[0][2]=inv[2][0]=inv[1][2]=inv[2][1]=0;
        sym(dg[0],dx,0);sym(dg[1],dz,0);
        FOR(i) FOR(j) dg[2][i][j]=0;
        dg[2][0][2]=dg[2][2][0]=(v[0]-v[2])*invx;
        dg[2][1][2]=dg[2][2][1]=v[3]*invx;
        double df[3]={b.fx-dx[Q]/(4*q), b.fz-dz[Q]/(4*q),0};
        double ddf[3][3]={
         {b.fxx-(xx[Q]-dx[Q]*dx[Q]/q)/(4*q), b.fxz-(xz[Q]-dx[Q]*dz[Q]/q)/(4*q),0},
         {b.fxz-(xz[Q]-dx[Q]*dz[Q]/q)/(4*q), b.fzz-(zz[Q]-dz[Q]*dz[Q]/q)/(4*q),0},
         {0,0,df[0]*invx}};
        double da[3]={dx[L],dz[L],0};
        double dda[3][3]={{xx[L],xz[L],0},{xz[L],zz[L],0},{0,0,yy[L]}};
        double dk[3]={dx[K],dz[K],0};
        double Gamma[3]={v[GX],v[GZ],0};
        double dG[3][3]={{dx[GX],dx[GZ],0},{dz[GX],dz[GZ],0},{0,0,v[GX]*invx}};

        /* Christoffels, lower and upper first index. */
        double C[3][3][3],H[3][3][3],mixed[3][3],up[3][3],sq[3][3];
        FOR(i) FOR(j) FOR(k) C[i][j][k]=0.5*(dg[j][i][k]+dg[k][i][j]-dg[i][j][k]);
        FOR(i) FOR(j) FOR(k) {
            H[i][j][k]=0;
            FOR(l) H[i][j][k]+=inv[i][l]*C[l][j][k];
        }
        FOR(i) FOR(j) {
            mixed[i][j]=0;
            FOR(k) mixed[i][j]+=inv[i][k]*A[k][j];
        }
        double A2=0,lapF=0,F2=0,FA=0;
        FOR(i) FOR(j) {
            up[i][j]=0; sq[i][j]=0;
            FOR(k) {
                up[i][j]+=mixed[i][k]*inv[k][j];
                sq[i][j]+=A[i][k]*mixed[k][j];
                ddf[i][j]-=H[k][i][j]*df[k];
                dda[i][j]-=H[k][i][j]*da[k];
            }
            A2+=A[i][j]*up[i][j];
            lapF+=inv[i][j]*ddf[i][j];
            F2+=inv[i][j]*df[i]*df[j];
            FA+=inv[i][j]*df[i]*da[j];
        }

        double X[4],ricci[4],trX=0,lapA=0;
        for(int m=0;m<4;m++) {
            int i=m==3?0:m, j=m==3?1:m;
            double R=-0.5*(inv[0][0]*xx[m]+inv[1][1]*zz[m]+inv[2][2]*yy[m]+2*inv[0][1]*xz[m]);
            FOR(k) {
                R+=0.5*(g[k][i]*dG[j][k]+g[k][j]*dG[i][k]+Gamma[k]*(C[i][j][k]+C[j][i][k]));
                FOR(l) FOR(t) R+=inv[l][t]*(H[k][l][i]*C[j][k][t]+H[k][l][j]*C[i][k][t]+H[k][i][l]*C[k][j][t]);
            }
            R+=-2*(ddf[i][j]+g[i][j]*lapF)+4*(df[i]*df[j]-g[i][j]*F2);
            ricci[m]=R;
            double aa=dda[i][j]-2*(df[i]*da[j]+df[j]*da[i]-g[i][j]*FA);
            X[m]=chi*(alpha*R-aa);
            double w=(i==j?1:2)*inv[i][j];
            lapA+=w*aa;
            trX+=w*X[m];
        }
        if(diagnostics) {
            /* Electric Weyl from the vacuum Hamiltonian split. Remove
               the numerical trace and retain it as diagnostic zero. */
            double CE[3][3],eup[3][3],hcon=0,E2=0;
            sym(CE,ricci,0);
            FOR(i) FOR(j) {
                CE[i][j]=chi*CE[i][j]+trace*A[i][j]/3-sq[i][j]+2*trace*trace*g[i][j]/9;
                hcon+=inv[i][j]*CE[i][j];
            }
            FOR(i) FOR(j) {
                eup[i][j]=-D(i,j)*hcon/3;
                FOR(k) eup[i][j]+=inv[i][k]*CE[k][j];
            }
            FOR(i) FOR(j) E2+=eup[i][j]*eup[j][i];
            /* Magnetic Weyl from the curl of physical extrinsic curvature.
               Store the symmetric part, plus non-symmetry as a diagnostic. */
            double dA[3][3][3],grad[3]={0,0,0};
            sym(dA[0],dx+4,0); sym(dA[1],dz+4,0);
            FOR(i) FOR(j) dA[2][i][j]=0;
            dA[2][0][2]=dA[2][2][0]=(v[4]-v[6])*invx;
            dA[2][1][2]=dA[2][2][1]=v[7]*invx;
            FOR(i) FOR(j) grad[i]+=inv[i][j]*df[j];
            FOR(k) FOR(l) FOR(j) {
                double w=g[l][j]*dk[k]/3-2*(df[l]*A[k][j]+df[j]*A[k][l]);
                FOR(m) w+=2*grad[m]*(g[k][l]*A[m][j]+g[k][j]*A[l][m])
                      -H[m][k][l]*A[m][j]-H[m][k][j]*A[l][m];
                dA[k][l][j]+=w;
            }
            double V[3][3],B[3][3],W[3][3],B2=0,asym=0;
            FOR(i) FOR(j) {
                V[i][j]=0;
                FOR(m) {
                    int k=(m+1)%3,l=(m+2)%3;
                    V[i][j]+=g[i][m]*(dA[k][l][j]-dA[l][k][j]);
                }
            }
            FOR(i) FOR(j) {
                B[i][j]=0; W[i][j]=0;
                FOR(k) {
                    B[i][j]+=inv[i][k]*(V[k][j]+V[j][k])/2;
                    W[i][j]+=inv[i][k]*(V[k][j]-V[j][k])/2;
                }
            }
            FOR(i) FOR(j) {
                B2+=B[i][j]*B[j][i];
                asym-=W[i][j]*W[j][i];
            }
            double det=g[2][2]/idet;
            rhs[0]=hcon; rhs[1]=E2; rhs[2]=chi*B2/det;
            rhs[3]=chi*asym/det; rhs[4]=A2+trace*trace/3;
            continue;
        }
        for(int m=0;m<4;m++){
            int i=m==3?0:m, j=m==3?1:m;
            rhs[m]=-2*alpha*v[4+m];
            rhs[m+4]=X[m]-trX*g[i][j]/3+alpha*(trace*v[m+4]-2*sq[i][j]);
        }
        for(int i=0;i<2;i++){
            double gg=0;
            FOR(j) {
                gg+=-2*up[i][j]*da[j]+alpha*(12*up[i][j]*df[j]-(4./3.)*inv[i][j]*dk[j]);
                FOR(k) gg+=2*alpha*H[i][j][k]*up[j][k];
            }
            rhs[GX+i]=gg;
        }
        rhs[K]=-chi*lapA+alpha*(A2+trace*trace/3);
        rhs[L]=-2*alpha*trace;
        rhs[Q]=(2./3.)*alpha*trace*q;
        for(int k=0;k<NV;k++)rhs[k]+=ko*ih*(d6(p,k,1)+d6(p,k,n))/64;
    }
}
