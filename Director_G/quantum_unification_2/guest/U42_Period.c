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
    out("U42");out(line);used=0;
}




/* Dual contractions for the B system. Roots have doubled coordinates. */
static const int v[2][4][5]={
 {{-1,-1,0,0,2},{-1,-1,1,1,0},{0,2,-1,0,-1},{2,0,0,-1,-1}},
 {{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}}};
static int counts[2][2][2],errors,total,all[8];
static void root(void){
    ++total;
    for(int a=0;a<2;++a){
        int neg=0,pos=0,q[4];
        for(int j=0;j<4;j++){
            int h=0;
            for(int k=0;k<5;k++)h+=v[a][j][k]*all[k];
            if(h%2)errors++;
            q[j]=h/2;
            neg+=q[j]<=-2;
            pos+=q[j]>=2;
        }
        if(neg!=2||pos!=2)continue;
        int twist=a?(all[5]-all[6]):(all[6]+all[7]);
        int swap=(twist%4)!=0;
        if(twist%2)errors++;
        if(q[0]!=q[a?3:1] || q[0]!=-q[2] || q[0]!=-q[a?1:3] || q[0]*q[0]!=4)errors++;
        counts[a][q[0]>0][swap]++;
        put(0);put(a);put(swap);
        for(int j=0;j<8;++j)put(all[j]);
        for(int j=0;j<4;++j)put(q[j]);
        flush();
    }
}
static void trace_roots(int j,int budget,int sum,int even){
    if(j==8){
        if(budget==0 && sum%4==0)root();
        return;
    }
    for(int k=(even?-2:-1); k<=2; k+=2){
        if(budget>=k*k){ all[j]=k;trace_roots(j+1,budget-k*k,sum+k,even); }
    }
}
static int g(int i,int a,int b){return ((a^b)==i)?1-2*a:0;}
static int mat[2][9][9],base[4][81];
static I det(int r,int i,int mask,int omit){
    if(i==9)return mask==0;
    if(i==omit)return det(r,i+1,mask,omit);
    I ans=0;
    int sign=1;
    for(int j=0;j<9;++j)if(mask&(1<<j)){
        if(mat[r][i][j])ans+=sign*mat[r][i][j]*det(r,i+1,mask^(1<<j),omit);
        sign=-sign;
    }
    return ans;
}
static int experiment(void){
    trace_roots(0,8,0,1);
    trace_roots(0,8,0,0);
    if(total!=240)errors++;
    for(int i=0;i<2;i++)
        if(counts[0][i][0]!=3||counts[0][i][1]!=2||counts[1][i][0]!=1||counts[1][i][1])errors++;
    for(int m=0;m<2;m++)for(int n=0;n<2;n++){
        put(1);put(m);put(n);
        for(int a=0;a<2;a++)for(int b=0;b<2;b++){
            int p=0;
            for(int i=0;i<16;i++){
                int x=i>>3,y=(i>>2)&1,z=(i>>1)&1,w=i&1;
                p+=g(a,x,y)*g(b,z,w)*g(m,x,w)*g(n,y,z);
            }
            put(p);
            errors+=p!=((a^b^m^n)?0:2-4*n);
        }
        flush();
    }
    int cnt=0,hist[15]={0};
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)for(int w=0;w<3;w++){
        if((x^y^z^w)||(x==0&&y==1)||(z==1&&w==0)||(x==0&&w==0)||(y==1&&z==1))continue;
        base[0][cnt]=x;base[1][cnt]=y;base[2][cnt]=z;base[3][cnt]=w;
        cnt++;
        int coeff=1+(1<<(cnt-1));
        mat[0][3*x+y][3*z+w]=coeff;
        mat[1][3*x+w][3*y+z]=coeff;
        put(2);put(x);put(y);put(z);put(w);put(coeff);flush();
    }
    if(cnt!=14)return 3;
    for(int i=0;i<81;i++){
        int keep=0;
        for(int j=0;j<cnt;j++){
            int ok=1,a=i;
            for(int k=0;k<4;k++){
                if(a%3==base[k][j])ok=0;
                a/=3;
            }
            keep+=ok;
        }
        hist[keep]++;
    }
    put(3);
    for(int i=0;i<=14;i++)put(hist[i]);
    flush();
    errors+=hist[0]!=0;
    I d=det(0,0,511^8,1),e=det(1,0,511^16,0);
    errors+=!d||!e;
    put(4);put(d);put(e);flush();
    if(errors){out("U42 fail 1\n");return 1;}
    out("U42 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
