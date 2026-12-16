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
    out("U36");out(line);used=0;
}




/* Frame 0 radial, 1 Reeb, 2..5 horizontal (orthonormal for curvature).
   R_ijij is positive on a positively curved sphere. */
typedef __int128 wide;
static int eps(int i,int j){
    return i>=2 && (i^1)==j ? (i%2 ? -1 : 1) : 0;
}
static int curvature(int i,int j,int k,int l){
    if(i<2||j<2||k<2||l<2)return 0;
    int e=(i==k && j==l)-(i==l && j==k);
    return (6*(i/2==j/2)-1)*e-2*eps(i,j)*eps(k,l)
             -eps(i,k)*eps(j,l)+eps(i,l)*eps(j,k);
}
static int from_curvature(void){
    int R[6][6],norm=0,diag=0,cubic=0,idx=0;
    for(int i=2;i<6;i++)for(int j=i+1;j<6;j++){
        int y=0;put(1);put(idx);
        for(int k=2;k<6;k++)for(int l=k+1;l<6;l++){
            int z=curvature(i,j,k,l);R[idx][y++]=z;norm+=z*z;put(z);
        }
        flush();idx++;
    }
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        int r=0;
        for(int k=0;k<6;k++){
            r+=curvature(k,i,k,j);
            cubic+=R[i][j]*R[j][k]*R[k][i];
        }
        diag+=r*r;
    }
    put(2);put(diag);put(norm);put(4*norm);put(cubic);flush();
    return diag || norm!=24 || cubic!=48;
}

/* Contact forms at two north poles. Horizontal coordinate covectors
   now have squared norm 6. All two-forms multiplied by 18. */
typedef int form[6][6];
static void write_term(form a,int i,int j,int n){a[i][j]=n;a[j][i]=-n;}
static I dot(form a,form b){
    int s=0;
    for(int i=0;i<6;i++)for(int j=i+1;j<6;j++)
        s+=a[i][j]*b[i][j]*(i<2?1:6)*(j<2?1:6);
    return s;
}
static int character(int m){
    if(m==0)return -1;
    if(m==1)return 1;
    return (m%2)?-1:1;
}
static int modes(void){
    int bad=0;
    form f[14],J;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        J[i][j]=0;
        for(int k=0;k<14;k++)f[k][i][j]=0;
    }
    write_term(J,0,1,-6);write_term(J,2,3,1);write_term(J,4,5,1);
    for(int k=0;k<14;k++){
        int m=k%7, w=k<7?2:-4;
        if(!m){
            write_term(f[k],0,1,18*w);
            write_term(f[k],2,3,-6);write_term(f[k],4,5,-6);
            continue;
        }
        int a=2+2*((m-1)/3),b=6-a;
        if(m%3==0){
            write_term(f[k],0,1,6*w);
            write_term(f[k],a,a+1,4);write_term(f[k],b,b+1,-2);
        }else{
            int t=(m-1)%3;
            write_term(f[k],0,a+1-t,(t?3:-3)*w);
            write_term(f[k],a+t,1,6);
        }
    }
    for(int k=0;k<14;k++){
        form d;
        for(int i=0;i<6;i++)for(int j=0;j<6;j++)
            d[i][j]=f[k][i][j]-character(i)*character(j)*f[k][i^1][j^1];
        put(3);put(k);put(dot(f[k],J));put(dot(d,d));
        for(int j=0;j<8;j++)put(dot(f[k],f[j]));
        flush();
        bad+=(dot(d,d)!=0)!=(k>7 && (k-7)%3!=0);
        bad+=(dot(f[k],J)!=0)!=(k==0 || (k>7 && (k-7)%3==0));
    }
    return bad;
}

static wide cubic(I v,I d){
    wide x=v,y=d;
    return 2*x*x*x + 24*x*y*y - 63*y*y*y;
}
static int experiment(void){
    int bad=from_curvature();
    bad+=modes();
    I d=1000000000000LL,left=d,right=2*d;
    while(left+1<right){
        I m=left+(right-left)/2;
        if(cubic(m,d)<0)left=m;else right=m;
    }
    put(4);put(d);put(left);put(right);put(2*left-3*d);put(2*right-3*d);put(3*d);flush();
    bad+=cubic(left,d)>=0 || cubic(right,d)<=0;
    if(bad){out("U36 fail 1\n");return 1;}
    out("U36 fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
