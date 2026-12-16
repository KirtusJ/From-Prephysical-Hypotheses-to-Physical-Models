/* Q20.D. Quadratic response of the stipulated two-form model at an event.
   Proper orthonormal spatial chart a=l=g=1, m=37. Background B^1_12=y
   and H^1_012=v. Values and first jets of all charged and gauge components
   depend only on t,x. Index contractions precede any polarization split.
   The parameter q multiplies only the quartic C^2. */
#ifdef HOST
int printf(const char *,...);
static void out(const char *s) { printf("%s",s); }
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


typedef long long I;
static char line[2600];
static int used;
static void put(I v){
    char a[25];
    int n=0;
    line[used++]=' ';
    if(v<0){line[used++]='-'; v=-v;}
    do{a[n++]=(char)('0'+v%10);v/=10;}while(v);
    while(n)line[used++]=a[--n];
}
static void flush(void){
    line[used++]='\n';line[used]=0;
    out("Q20D");out(line);used=0;
}





typedef struct { I a[4]; I b[4][4]; } Value;
typedef struct { Value j[3]; } Jet;
static I sig(int i){return i==0?-1:1;}
static I db(Jet *p,int i,int j,int k){return i<2?p->j[i+1].b[j][k]:0;}
static I da(Jet *p,int i,int j){return i<2?p->j[i+1].a[j]:0;}
static int bad;
static I lag(Jet *p, I y, I v, I q){
    I c1[4][4]={{0}},total=0,fb=0;
    c1[1][2]=y;c1[2][1]=-y;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        I f=da(p,i,j)-da(p,j,i);
        I c=0,m=37,b=p->j[0].b[i][j];
        for(int k=0;k<4;k++)
            c+=sig(k)*(c1[i][k]*p->j[0].b[j][k]-c1[j][k]*p->j[0].b[i][k]);
        fb+=sig(i)*sig(j)*f*c1[i][j];
        total-=6*m*sig(i)*sig(j)*(f*f+2*f*c+q*c*c+m*b*b);
        for(int k=0;k<4;k++){
            I h=db(p,i,j,k)+db(p,j,k,i)+db(p,k,i,j)
                -p->j[0].a[i]*c1[j][k]-p->j[0].a[j]*c1[k][i]-p->j[0].a[k]*c1[i][j];
            I h0=(i==0?c1[j][k]:0)+(j==0?c1[k][i]:0)+(k==0?c1[i][j]:0);
            I ah=p->j[0].a[i]*p->j[0].b[j][k]+p->j[0].a[j]*p->j[0].b[k][i]+p->j[0].a[k]*p->j[0].b[i][j];
            I vh=0;
            if(i!=j&&j!=k&&i!=k&&i+j+k==3)vh=((i-j)*(j-k)*(k-i)/2)*v;
            if(v==y&&vh!=h0)bad=1;
            total-=2*m*sig(i)*sig(j)*sig(k)*(h*h+2*vh*ah);
        }
    }
    return total+3*fb*fb; /* 24m times quadratic density */
}
/* Coordinate order a_0,...,a_3,b_01,b_02,b_03,b_12,b_13,b_23 */
static void adjust(Jet *p,int n,I step){
    Value *r=p->j+n/10;
    int i=n%10;
    if(i<4) r->a[i]+=step;
    else{
        int s[6]={0,0,0,1,1,2},t[6]={1,2,3,2,3,3};
        r->b[s[i-4]][t[i-4]]+=step;
        r->b[t[i-4]][s[i-4]]-=step;
    }
}
static I coeff(int seed,int n){
    int slot=n%10;
    int block=(slot==0||slot==1||slot==5||slot==7)?0:
              (slot==6||slot==8)?1:(slot==2||slot==4)?2:3;
    if(seed<4 && seed!=block)return 0;
    return (seed*11+5*n+3*n*n+(seed+1)*n*n*n)%19-9;
}
static int experiment(void){
    for(int q=-1;q<=2;q++)for(int y=-2;y<=2;y++)
    for(int seed=0;seed<7;seed++){
        Jet p;
        for(int j=0;j<3;j++) for(int i=0;i<4;i++){
            p.j[j].a[i]=0;
            for(int r=0;r<4;r++)p.j[j].b[i][r]=0;
        }
        for(int n=0;n<30;n++)adjust(&p,n,coeff(seed,n));
        I v=(seed==4)?y:((seed*7+y+5)%5-2);
        I f=lag(&p,y,v,q);
        put(q);put(y);put(v);put(seed);put(f);
        I dot=0;
        for(int n=0;n<30;n++){
            adjust(&p,n,1);
            I r=lag(&p,y,v,q);
            adjust(&p,n,-2);
            I s=lag(&p,y,v,q);
            adjust(&p,n,1);
            if((r-s)%2!=0)return 1;
            I grad=(r-s)/2;
            put(grad);dot+=grad*coeff(seed,n);
        }
        if(dot!=2*f||bad)return 1;
        flush();
    }
    out("Q20D fail 0\n");return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
