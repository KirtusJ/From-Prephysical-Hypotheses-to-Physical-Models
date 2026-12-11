#define render previous_wall_plot
#include "wall_twist_guest.c"
#undef render

static val mag(val x){return x>=0?x:-x;}
static val isqrt(val x){
    val lo=0,hi=ONE+1;
    while(hi-lo>1){val m=(hi+lo)/2;if(m*m<=x)lo=m;else hi=m;}
    return lo;
}
/* The oriented two-plane area is unchanged by a real basis change once
   divided by the square root of the Gram determinant. */
static void contrasts(int n,val *onsite,val *linked){
    V u[MAX],v[MAX];
    for(int j=0;j<n;j++){u[j]=(V){0,0};v[j]=(V){0,0};}
    u[0].a=ONE;v[n/2-1].b=ONE;filter(u,n);filter(v,n);
    val a=0,b=0,c=0,local=0;
    for(int j=0;j<n;j++){
        a+=dot(u[j],u[j])/ONE;b+=dot(u[j],v[j])/ONE;c+=dot(v[j],v[j])/ONE;
        local+=mag(u[j].a*v[j].b-v[j].a*u[j].b);
    }
    val denom=isqrt(a*c-b*b);
    if(!denom)syscall3(60,1,0,0);
    *onsite=local/denom;
    *linked=mag(u[0].a*v[n/2-1].b-v[0].a*u[n/2-1].b)/denom;
}
void render(void){
    int widths[]={8,12,16,20};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='680' height='330' viewBox='0 0 680 330'>\n");
    out("<rect width='680' height='330' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='25' y='32' font-size='22'>Where the eigenphase sign can be read</text>\n");
    out("<text x='25' y='61'>Total variation distance between the two outcome distributions</text>\n");
    out("<text x='75' y='91' fill='#146b86'>Best site-first read</text><text x='330' y='91' fill='#ad5324'>Two routed rails</text>\n");
    out("<path d='M65 100V250H640' fill='none' stroke='#456'/><text x='28' y='109'>0.6</text><text x='42' y='254'>0</text>\n");
    for(int j=0;j<4;j++){
        val local,linked;contrasts(widths[j],&local,&linked);
        for(int m=0;m<2;m++){
            int h=(int)(((m?linked:local)*250+ONE-1)/ONE);
            out("<rect x='");number(99+140*j+36*m);out("' y='");number(250-h);
            out("' width='30' height='");number(h);out(m?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
        }
        out("<text y='275' x='");number(125+140*j);out("'>");number(widths[j]);out("</text>\n");
    }
    out("<text x='172' y='307'>Number of transverse lattice sites</text></g>\n</svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
