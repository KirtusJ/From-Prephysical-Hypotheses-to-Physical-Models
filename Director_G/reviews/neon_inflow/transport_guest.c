#define render earlier_wall_plot
#include "wall_twist_guest.c"
#undef render
#include "preparation.h"
#define NX 192
#define NS 20
static V state[NX][NS],stage[NX][NS];
static void longitudinal(void){
    for(int x=0;x<NX;x++)for(int s=0;s<NS;s++){
        V a=rotv(state[x][s],500000,866025);
        V b=rotv(state[(x+NX-1)%NX][s],500000,866025);
        long p=(a.a+a.b)/2, m=(b.a-b.b)/2;
        stage[x][s]=rotv((V){p+m,p-m},500000,-866025);
    }
    for(int x=0;x<NX;x++)for(int s=0;s<NS;s++){
        V a=stage[x][s], b=stage[(x+1)%NX][s];
        long m=(a.a-a.b)/2, p=(b.a+b.b)/2;
        state[x][s]=(V){p+m,p-m};
    }
}
static int centroid(void){
    val norm=0,first=0;
    for(int x=0;x<NX;x++)for(int s=0;s<NS;s++){
        val prob=dot(state[x][s],state[x][s])/1000;
        norm+=prob;first+=(x-NX/2)*prob;
    }
    return (int)(1000*first/norm);
}
static void simulate(int mode,int *means){
    for(int x=0;x<NX;x++)for(int s=0;s<NS;s++)
        state[x][s]=(V){(val)prep[mode][2*s]*env[x]/10000000,(val)prep[mode][2*s+1]*env[x]/10000000};
    for(int t=0;t<=32;t++){
        if(t%8==0) means[t/8]=centroid();
        if(t==32)break;
        longitudinal();
        for(int x=0;x<NX;x++){V after[NS];tick(state[x],after,NS,0);for(int s=0;s<NS;s++)state[x][s]=after[s];}
    }
}
void render(void){
    int a[5],b[5];simulate(0,a);simulate(1,b);
    if(a[4]<13700||a[4]>13950||b[4]>-13700||b[4]<-13950)syscall3(60,1,0,0);
    out("<svg xmlns='http://www.w3.org/2000/svg' width='700' height='345' viewBox='0 0 700 345'>\n");
    out("<rect width='700' height='345' fill='white'/><g font-family='sans-serif' fill='#203443'>");
    out("<text x='24' y='30' font-size='22'>Longitudinal displacement distinguishes wall preparations</text>");
    out("<text x='24' y='57'>Mean displacement in lattice sites; width 20, real Gaussian input</text>");
    out("<path d='M65 82V274M65 178H636' stroke='#456' fill='none'/>");
    out("<text x='27' y='93'>+14</text><text x='41' y='184'>0</text><text x='24' y='269'>-14</text>");
    for(int mode=0;mode<2;mode++){
        out("<polyline fill='none' stroke-width='3' stroke='");out(mode?"#ad5324":"#146b86");out("' points='");
        for(int j=0;j<5;j++){number(80+133*j);out(",");number(178-(mode?b[j]:a[j])*6/1000);out(" ");}out("'/>");
    }
    for(int j=0;j<5;j++){out("<text x='");number(76+133*j);out("' y='294'>");number(8*j);out("</text>");}
    out("<text x='277' y='327'>Unmodified walk ticks</text></g>\n</svg>\n");
    out("ABS_DISPLACEMENT_MILLI ");number(a[4]);out(" ");number(-b[4]);out("\n");
    syscall3(60,0,0,0);for(;;){}
}
