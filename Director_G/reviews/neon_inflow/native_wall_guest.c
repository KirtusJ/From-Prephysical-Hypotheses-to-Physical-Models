/* Reuse the zero-mode filter. Its entry stub calls this file's render. */
#define render previous_wall_plot
#include "wall_twist_guest.c"
#undef render

static val positive(int n,int opposite) {
    V u[MAX],v[MAX];
    for(int j=0;j<n;j++){u[j]=(V){0,0};v[j]=(V){0,0};}
    u[0].a=ONE; v[n/2-1].b=ONE;
    filter(u,n);filter(v,n);
    val aa=0,ab=0,bb=0,pu=0,pc=0,pv=0;
    for(int j=0;j<n;j++){
        int f=!opposite || j<n/4 || j>=n-n/4 ? 1:-1;
        aa+=dot(u[j],u[j])/ONE;ab+=dot(u[j],v[j])/ONE;bb+=dot(v[j],v[j])/ONE;
        V a=rotv(u[j],866025,500000),b=rotv(v[j],866025,500000);
        val ax=a.a+f*a.b,bx=b.a+f*b.b;
        pu+=ax*ax/(2*ONE);pc+=ax*bx/(2*ONE);pv+=bx*bx/(2*ONE);
    }
    val det=aa*bb-ab*ab;
    return det>0?10000*(bb*pu+aa*pv-2*ab*pc)/(2*det):-1;
}
void render(void){
    int widths[]={8,12,20,32};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='665' height='330' viewBox='0 0 665 330'>\n");
    out("<rect width='665' height='330' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='25' y='33' font-size='22'>Reading the wall current with one coin rotation</text>\n");
    out("<text x='25' y='65'>Probability of a positive signed rail count</text>\n");
    out("<text x='75' y='90' fill='#146b86'>Uniform sign</text><text x='290' y='90' fill='#ad5324'>Opposite wall signs</text>\n");
    out("<path d='M65 110V250H620' fill='none' stroke='#456'/><text x='42' y='117'>1</text><text x='42' y='254'>0</text>\n");
    for(int j=0;j<4;j++){
        for(int m=0;m<2;m++){
            val p=positive(widths[j],m);
            if(p<0||p>10000)syscall3(60,1,0,0);
            int h=(int)((140*p+5000)/10000);
            out("<rect x='");number(99+138*j+36*m);out("' y='");number(250-h);
            out("' width='30' height='");number(h);out(m?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
        }
        out("<text y='275' x='");number(125+138*j);out("'>");number(widths[j]);out("</text>\n");
    }
    out("<text x='172' y='307'>Number of transverse lattice sites</text></g>\n</svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
