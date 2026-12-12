#define render previous_wall_plot
#include "wall_twist_guest.c"
#undef render

static void evolve(V *a,int n,int steps){
    V b[MAX];
    for(int k=0;k<steps;k++){
        tick(a,b,n,0);
        for(int j=0;j<n;j++)a[j]=b[j];
    }
}
static val near_probability(V *u,V *v,int n,int steps,int dephased){
    val aa=0,bb=0,ab=0,pu=0,pv=0,pc=0;
    for(int j=0;j<n;j++){aa+=dot(u[j],u[j])/ONE;bb+=dot(v[j],v[j])/ONE;ab+=dot(u[j],v[j])/ONE;}
    for(int input=0;input<(dephased?n:1);input++){
        V a[MAX],b[MAX];
        for(int j=0;j<n;j++){
            a[j]=(!dephased||j==input)?u[j]:(V){0,0};
            b[j]=(!dephased||j==input)?v[j]:(V){0,0};
        }
        evolve(a,n,steps);evolve(b,n,steps);
        for(int j=0;j<n;j++)if(j==0||j==n-1||j==n/2||j==n/2-1){
            pu+=dot(a[j],a[j])/ONE;pv+=dot(b[j],b[j])/ONE;pc+=dot(a[j],b[j])/ONE;
        }
    }
    return 10000*(bb*pu+aa*pv-2*ab*pc)/(2*(aa*bb-ab*ab));
}
void render(void){
    const int n=20, times[]={0,1,2,4,8};
    V u[MAX],v[MAX];
    for(int j=0;j<n;j++){u[j]=(V){0,0};v[j]=(V){0,0};}
    u[0].a=ONE;v[n/2-1].b=ONE;filter(u,n);filter(v,n);
    out("<svg xmlns='http://www.w3.org/2000/svg' width='695' height='330' viewBox='0 0 695 330'>\n");
    out("<rect width='695' height='330' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='25' y='32' font-size='22'>Native evolution exposes lost intersite coherence</text>\n");
    out("<text x='25' y='61'>Probability on the four sites adjoining the two interfaces (width 20)</text>\n");
    out("<text x='80' y='91' fill='#146b86'>Interface pair mixture</text><text x='340' y='91' fill='#ad5324'>Site-dephased preparation</text>\n");
    out("<path d='M65 110V250H650' fill='none' stroke='#456'/><text x='42' y='117'>1</text><text x='42' y='254'>0</text>\n");
    for(int j=0;j<5;j++){
        for(int m=0;m<2;m++){
            val p=near_probability(u,v,n,times[j],m);
            if(p<0||p>10000)syscall3(60,1,0,0);
            int h=(int)((140*p+5000)/10000);
            out("<rect x='");number(90+116*j+34*m);out("' y='");number(250-h);
            out("' width='28' height='");number(h);out(m?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
        }
        out("<text y='275' x='");number(116+116*j);out("'>");number(times[j]);out("</text>\n");
    }
    out("<text x='270' y='306'>Native walk ticks</text></g>\n</svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
