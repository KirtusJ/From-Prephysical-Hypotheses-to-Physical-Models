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
    out("U34");out(line);used=0;
}




/* U34. Doubled roots in R^8 throughout. No library or external inputs.
   Columns, displacement and weights (without the common scale) are integral. */
static const int H[2][4][5]={
    {{0,0,1,1,2},{0,1,0,1,-2},{-1,1,-1,-2,1},{1,-2,0,0,-1}},
    {{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}}
};
static const int V[2][5][4]={
    {{-1,-1,0,2},{-1,0,1,0},{0,0,1,-1},{0,2,-1,-1},{2,-1,-1,0}},
    {{-1,-1,0,2},{-1,-1,2,0},{0,1,-1,0},{0,1,0,-1},{2,0,-1,-1}}
};
static const int X[2][4]={{0,0,-1,0},{1,-2,0,0}};
static const int arrows[2][4]={{12,13,45,51},{14,23,53,54}};
static const int mag[2][4]={{1,1,1,2},{1,1,1,1}};
static const int r[3][5][8]={
   {{-2,2},{0,0,-2,0,-2},{1,-1,-1,-1,1,1,1,-1},{1,-1,1,-1,1,-1,-1,1}},
   {{-2,2},{1,-1,-1,-1,-1,-1,1,-1},{1,-1,-1,-1,1,1,-1,1},{1,-1,1,-1,1,-1,1,-1}},
   {{-2,0,0,0,-2},{-1,-1,-1,-1,-1,-1,1,1},{1,-1,-1,-1,-1,1,-1,-1},
    {1,1,-1,-1,1,1,1,1},{1,1,1,1,-1,-1,-1,-1}}
};
static const int swap[3][8]={{0,1,-1,1,0,-1,1,1},{0,0,0,0,0,1,-1,0},{0,0,0,0,0,1,-1,0}};
static const int wt[3][5]={{3,1,2,2},{3,1,2,1},{3,3,3,5,5}};
static const int boost[3][5]={{3,1,2,2},{3,1,2,1},{1,1,1,2,2}};
static const int height[3][8]={{-1,1,-3,-5,1,-1,-1,1},{-5,5,-9,-21,9,-3,3,-3},{3,5,-3,-3,-7,-1,1,1}};
static const int scale[3]={1,5,2};
static int rt[240][8],count;
static volatile int sel[240];
static int bad;
static void check(int v){if(!v)bad++;}
static int dot(const int *x,const int *y){
    int q=0;
    for(int j=0;j<8;j++)q+=x[j]*y[j];
    return q;
}
static void collect(void){
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)
    for(int a=-2;a<=2;a+=4)for(int b=-2;b<=2;b+=4){
        rt[count][i]=a;rt[count][j]=b;count++;
    }
    for(int i=0;i<256;i++){
        int sum=0,u[8];
        for(int k=0;k<8;k++){u[k]=1-2*((i>>k)&1);sum+=u[k];}
        if(sum%4==0){
            for(int k=0;k<8;k++)rt[count][k]=u[k];
            count++;
        }
    }
    check(count==240);
}
static I det(I M[6][6],int n,int bits){
    if(!n)return 1;
    int s=n%2?1:-1;
    I d=0;
    for(int i=0;i<6;i++)if(bits&(1<<i)){
        if(M[n-1][i])d+=s*M[n-1][i]*det(M,n-1,bits^(1<<i));
        s=-s;
    }
    return d;
}
static I gram(int m,int n,const int *v){
    I p[6][6];
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        const int *a=v && i==n-1?v:r[m][i];
        const int *b=v && j==n-1?v:r[m][j];
        check(dot(a,b)%4==0);p[i][j]=dot(a,b)/4;
    }
    return det(p,n,(1<<n)-1);
}

static int degree(int k,const int *v,int *l){
    int nz=0;
    for(int i=0;i<4;i++){
        int s=0;
        for(int j=0;j<5;j++)s+=v[j]*H[k][i][j];
        check(!(s%2));
        l[i]=s/2;nz+=(l[i]!=0);
    }
    return nz;
}
static int first(const int *l,int parity){
    int a=1,b=1,c=1,d=1,neg=0;
    for(int i=0;i<4;i++){
        int t=l[i],u=t>=0?t+1:-t-1;
        if(!u)return 0;
        neg+=t<0;
        a*=u;
        b*=(t<0?-1:1)*(u%2);
        c*=(t<0?-1:1)*(u%2);
        d*=(u%2)*(t%4? -1:1)*(t<0?-1:1);
    }
    if(neg!=1)return 0;
    check((a+b+parity*(c+d))%4==0);
    return (a+b+parity*(c+d))/4;
}
static int second(const int *l){
    int b=0;
    for(int i=0;i<4;i++){
        if(l[i]==-1)return 0;
        b+=l[i]<0;
    }
    return b==2;
}
static void grow(void){
    int again=1;
    while(again){
        again=0;
        for(int i=0;i<count;i++)if(sel[i])
        for(int j=0;j<i;j++)if(sel[j] && dot(rt[i],rt[j])==-4){
            int index=-1;
            for(int k=0;k<count;k++)
                if(dot(rt[k],rt[i])+dot(rt[k],rt[j])==8){index=k;break;}
            if(index<0){bad++;return;}
            if(!sel[index]){sel[index]=1;again=1;}
        }
    }
}
static void slopes(int m){
    int k=m==2,n=4+k;
    for(int i=0;i<8;i++){
        int x=0,y=0,z=0;
        if(i<5){
            for(int j=0;j<4;j++){
                int a=arrows[k][j];
                x+=X[k][j]*V[k][i][j]+mag[k][j]*((i+1==a%10)-(i+1==a/10));
                y+=2*X[k][j]*H[k][j][i];
            }
            z=-2*H[k][2-k][i];
        }
        for(int j=0;j<n;j++){
            y+=wt[m][j]*r[m][j][i];
            z+=boost[m][j]*r[m][j][i];
        }
        check(x==0 && y==0 && z==0);
    }
    int all=0;
    for(int j=0;j<4;j++)for(int i=0;i<5;i++)all+=V[k][i][j]*V[k][i][j];
    for(int j=0;j<4;j++){
        int v=all-12;
        for(int i=0;i<5;i++)v-=2*V[k][i][j]*V[k][i][j];
        check(v==-2+4*(j==2-k));
    }
}

static int experiment(void){
    collect();
    for(int m=0;m<3;m++){
        int k=m==2,n=4+k;
        int l[4],seln=0,max=0,active=0,cold=0,ambiguity=0,rr=0,fail=0;
        for(int i=0;i<count;i++)sel[i]=0;
        slopes(m);
        for(int j=0;j<n;j++){
            const int *a=r[m][j];
            int p=dot(a,swap[m]),found=0;
            check(p%2==0 && dot(a,height[m])==4*scale[m]);
            for(int i=0;i<count;i++)if(dot(a,rt[i])==8){sel[i]=1;found++;}
            check(found==1);
            check(degree(k,a,l)>0);
            int d=first(l,p%4?-1:1);
            check(d>0);
            put(1);put(m);put(j);
            for(int h=0;h<4;h++)put(l[h]);
            put(p%4!=0);put(d);put(wt[m][j]);put(boost[m][j]);flush();
            for(int i=0;i<j;i++)rr+=(dot(a,r[m][i])==-4);
        }
        grow();
        for(int i=0;i<count;i++){
            int nz=degree(k,rt[i],l),in=gram(m,n+1,rt[i])==0;
            if(in){active++;cold+=!nz;}
            if(sel[i]){
                int h=dot(rt[i],height[m]);
                check(in && h>0 && h%(4*scale[m])==0);
                h/=4*scale[m];
                if(h>max)max=h;
                seln++;fail+=second(l);
            }
            if(!nz && dot(rt[i],swap[m])%4==0)ambiguity++;
        }
        check(gram(m,n,0)>0 && rr>0 && cold==0 && fail==0);
        put(2);put(m);put(gram(m,n,0));put(rr);put(seln);put(max);put(fail);
        put(active);put(cold);put(ambiguity);flush();
    }
    if(bad){out("U34 fail 1\n");return 1;}
    out("U34 fail 0\n");
    return 0;
}

#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
