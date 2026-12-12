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
void render(void){
    int turns[]={0,1,2},cs[]={1,0,-1},sn[]={0,1,0};
    out("<svg xmlns='http://www.w3.org/2000/svg' width='675' height='335' viewBox='0 0 675 335'>\n");
    out("<rect width='675' height='335' fill='white'/><g font-family='sans-serif' fill='#203443'>\n");
    out("<text x='24' y='32' font-size='21'>Node phase is visible against a coherent input reference</text>\n");
    out("<text x='24' y='62'>Output port 1 probability; equal amplitudes on input ports 2 and 3</text>\n");
    out("<text x='85' y='90' fill='#146b86'>T</text><text x='170' y='90' fill='#ad5324'>D T D</text><text x='320' y='90'>Dashed: incoherent control</text>\n");
    out("<path d='M68 105V250H627' fill='none' stroke='#52616a'/><text x='36' y='112'>1</text><text x='36' y='255'>0</text>\n");
    for(int j=0;j<3;j++){
        for(int flip=0;flip<2;flip++){
            int k=turns[j], sign=1-2*flip;
            int re=2+2*sign*cs[k], im=2*sign*sn[k];
            int h=(re*re+im*im)*144/18;
            out("<rect x='");number(110+j*177+42*flip);out("' y='");number(250-h);
            out("' width='34' height='");number(h);out(flip?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");
            if(!h){out("<circle cy='250' r='3' cx='");number(127+j*177+42*flip);out(flip?"' fill='#ad5324'/>\n":"' fill='#146b86'/>\n");}
        }
        out("<text y='277' x='");number(136+177*j);out("'>");out(j==0?"0":j==1?"pi/2":"pi");out("</text>\n");
    }
    out("<path d='M68 186H627' fill='none' stroke='#34404a' stroke-dasharray='6 4'/>\n");
    out("<text x='204' y='311'>Input phase relative to calibrated contact</text></g>\n</svg>\n");
    syscall3(60,0,0,0);for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call render\n ud2\n");
