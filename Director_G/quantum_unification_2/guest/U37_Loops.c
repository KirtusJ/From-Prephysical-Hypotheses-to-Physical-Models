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
    out("U37");out(line);used=0;
}




/* E8 coordinates of the four columns, with the visible and hidden
   factors listed consecutively. Weight vectors below are doubled. */
static const int col[3][2][4][8]={
 {{{-1,-1,0,0,2},{-1,0,0,2,-1},{0,1,1,-1,-1},{2,0,-1,-1,0}},
  {{0,0,1,1,2},{0,1,0,1,-2},{-1,1,-1,-2,1},{1,-2,0,0,-1}}},
 {{{-1,-1,0,0,2},{-1,-1,1,1,0},{0,2,-1,0,-1},{2,0,0,-1,-1}},
  {{0,0,1,1,2},{1,1,-1,-1,-2},{-1,0,-2,0,1},{0,-1,2,0,-1}}},
 {{{-1,-1,2},{-1,2,-1},{0,0,0},{2,-1,-1}},
  {{1,1,2},{-2,-1,1},{2,-2,-2},{-1,2,-1}}}};
static int roots[240][8],charge[3][496][4],perm[24][4],bad;
static int dot(const int *x,const int *y,int n){
    int s=0;
    for(int k=0;k<n;k++)s+=x[k]*y[k];
    return s;
}
static void setup(void){
    int l=0;
    for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){
        for(int u=-2;u<=2;u+=4)for(int v=-2;v<=2;v+=4){
            roots[l][i]=u;roots[l][j]=v;l++;
        }
    }
    for(int k=0;k<256;k++){
        int count=0;
        for(int j=0;j<8;j++)count+=(k>>j)&1;
        if(count%2)continue;
        for(int j=0;j<8;j++)roots[l][j]=((k>>j)&1)?1:-1;
        l++;
    }
    bad+=(l!=240);
    int n=0;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)for(int k=0;k<4;k++)
      if(i!=j && j!=k && i!=k){
        perm[n][0]=i;perm[n][1]=j;perm[n][2]=k;perm[n][3]=6-i-j-k;n++;
      }
    bad+=(n!=24);
    int second_bad=0,fourth_bad=0;
    for(int a=0;a<8;a++)for(int b=0;b<8;b++){
        int u=0;
        for(int k=0;k<240;k++)u+=roots[k][a]*roots[k][b];
        second_bad+=u!=240*(a==b);
        for(int c=0;c<8;c++)for(int d=0;d<8;d++){
            int z=0;
            for(int k=0;k<240;k++)
                z+=roots[k][a]*roots[k][b]*roots[k][c]*roots[k][d];
            fourth_bad+=z!=192*((a==b)*(c==d)+(a==c)*(b==d)+(a==d)*(b==c));
        }
    }
    put(1);put(l);put(n);put(second_bad);put(fourth_bad);flush();
    bad+=second_bad+fourth_bad;
    for(int a=0;a<3;a++){
        int total=0,mag=0,sq[2]={0,0};
        for(int i=0;i<4;i++)for(int j=0;j<4;j++){
            int sum=0;
            for(int f=0;f<2;f++){
                int x=dot(col[a][f][i],col[a][f][j],8);
                sq[f]+=x*x;sum+=x;
            }
            bad+=(sum!=16*(i==j)-4);
        }
        for(int j=0;j<480;j++){
            int zero=0;
            for(int i=0;i<4;i++){
                int t=dot(roots[j%240],col[a][j/240][i],8);
                bad+=(t%2!=0);zero+=t;
                charge[a][j][i]=t/2;
            }
            bad+=(zero!=0);
            int x=dot(charge[a][j],charge[a][j],4);
            total+=x;mag+=x*x;
        }
        put(2);put(a);put(sq[0]);put(sq[1]);put(total);put(mag);flush();
        for(int k=1;k<4;k++){
            int u[5]={0,0,0,0,0};
            for(int j=0;j<496;j++){
                int w=charge[a][j][0]+charge[a][j][k];
                int r=w<0?-w:w;
                if(r>4)bad++;else u[r]++;
            }
            put(3);put(a);put(k);for(int j=0;j<5;j++)put(u[j]);flush();
        }
    }
}

/* Histograms of phases for each of three markings up to permutation.
   The zero roots in the Cartan add 16 zero weights. */
static int hist[72][8];
static void read(int q,int b,int c,int d){
    int w[4]={0,b,c,d};
    for(int k=0;k<72;k++){
        for(int j=0;j<8;j++)hist[k][j]=0;
        for(int n=0;n<496;n++){
            int v=0;
            for(int i=1;i<4;i++)v+=w[i]*charge[k/24][n][perm[k%24][i]];
            v=v%q;if(v<0)v+=q;
            hist[k][v]++;
        }
    }
}
static void single(void){
    for(int q=2;q<=7;q++){
        int count=0,collide=0;
        for(int i=0;i<q;i++)for(int j=i;j<q;j++)for(int k=j;k<q;k++){
            read(q,i,j,k);
            int ok=0;
            for(int a=0;a<24;a++)for(int b=24;b<48;b++){
                int t=0;
                for(int x=0;x<q;x++)t+=hist[a][x]!=hist[b][x];
                if(!t)ok++;
            }
            count++;collide+=(ok!=0);
        }
        put(4);put(q);put(count);put(collide);flush();bad+=count!=collide;
    }
}
static int abs_i(int v){return v<0?-v:v;}
/* Sign of a+b sqrt(2), including equality. */
static int sgn(int a,int b){
    if(a<0 || (a==0 && b<0))return -sgn(-a,-b);
    if(a==0)return b!=0;
    return (b<0 && 2*b*b>a*a)?-1:1;
}
static void eighth(void){
    read(8,1,3,6);
    int a[72],b[72];
    for(int k=0;k<72;k++){
        a[k]=hist[k][0]-hist[k][4];b[k]=hist[k][1]-hist[k][3];
        for(int j=1;j<=3;j++)bad+=hist[k][j]!=hist[k][8-j];
    }
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
        int lo=2000,lb=0;
        for(int p=24*i;p<24*i+24;p++)for(int z=24*j;z<24*j+24;z++){
            int x=a[p]-a[z],y=b[p]-b[z];
            if(sgn(x,y)<0){x=-x;y=-y;}
            if(sgn(x-lo,y-lb)<0){lo=x;lb=y;}
        }
        put(5);put(i);put(j);put(lo);put(lb);flush();
        bad+=sgn(lo,lb)<=0;
    }
}
static int data[64][72];
/* For all first settings, test whether each readout cell can
   be resolved by choosing a second setting after seeing the first. */
static void adaptive(int q){
    int n=q*q*q,feas=0,best=0,alias=0;
    for(int i=0;i<n;i++){
        read(q,i%q,i/q%q,i/q/q);
        for(int k=0;k<72;k++){
            int *u=hist[k];
            data[i][k]=(q==2 ? u[0]-u[1] : q==3 ? u[0]-u[1] : u[0]-u[2]);
        }
    }
    for(int p=24;p<48;p++){
        int ok=1;
        for(int i=0;i<n;i++)if(data[i][p]!=data[i][0])ok=0;
        alias+=ok;
    }
    for(int i=0;i<n;i++){
        int can=1;
        for(int k=0;k<72;k++){
            int duplicate=0;
            for(int r=0;r<k;r++)if(data[i][r]==data[i][k])duplicate=1;
            if(duplicate)continue;
            int good=0;
            for(int j=0;j<n;j++){
                int resolves=1;
                for(int a=0;a<48 && resolves;a++){
                    if(data[i][a]!=data[i][k])continue;
                    for(int b=24*(1+a/24);b<72;b++)
                        if(data[i][b]==data[i][a] && data[j][b]==data[j][a]){
                            resolves=0;break;
                        }
                }
                if(resolves){good=1;break;}
            }
            if(!good){can=0;break;}
        }
        feas+=can;
        for(int j=0;j<i;j++){
            int lo=2000;
            for(int a=0;a<48 && lo>best;a++)for(int b=24*(1+a/24);b<72;b++){
                int v=abs_i(data[i][a]-data[i][b]),w=abs_i(data[j][a]-data[j][b]);
                int t=v>w?v:w;
                if(t<lo)lo=t;
            }
            if(lo>best)best=lo;
        }
    }
    put(6);put(q);put(n);put(alias);put(feas);put(best);flush();
}

/* Fixed ternary adverse value for every first word. Duplicate
   parameterizations from the 24 markings are deliberately counted. */
static void adverse3(void){
    int witness[4]={496,10,19,28},count[4]={0,0,0,0},worst[4]={2000,2000,2000,2000};
    for(int i=0;i<27;i++){
        int m[3]={1,0,0};m[i%3]++;m[i/3%3]++;m[i/9]++;
        int label=3;
        for(int j=0;j<3;j++){
            if(m[j]==4)label=0;
            if(m[j]==3)label=1;
            if(m[j]==2 && (m[(j+1)%3]==2 || m[(j+2)%3]==2))label=2;
        }
        count[label]++;
        for(int j=0;j<27;j++){
            int total=0;
            for(int a=0;a<48;a++)if(data[i][a]==witness[label]){
                for(int b=24*(1+a/24);b<72;b++)
                    if(data[i][b]==data[i][a] && data[j][b]==data[j][a])total++;
            }
            if(total<worst[label])worst[label]=total;
        }
    }
    for(int k=0;k<4;k++){
        put(7);put(k);put(count[k]);put(witness[k]);put(worst[k]);flush();
        bad+=!worst[k];
    }
}
static void flat(void){
    const int twist[3][8]={
        {0,0,0,0,0,0,1,1},{0,0,0,0,0,1,-1},{0,1,-1,1,0,-1,1,1}};
    for(int i=0;i<3;i++){
        int k=i/2,count=0,signed_count=0,missed=0;
        for(int j=0;j<496;j++){
            int t=0,u=0;
            for(int s=0;s<4;s++){
                t+=charge[k][j][s]!=0;
                u+=charge[k][j][s]%3!=0;
            }
            if(t){missed+=u==0;continue;}
            count++;
            int idx=(j<240)?0:(i==1?2:1);
            int p=j<480?dot(roots[j%240],twist[idx],8):0;
            bad+=p%2!=0;
            signed_count+=p%4?-1:1;
        }
        put(8);put(i);put(count);put(signed_count);put(missed);flush();bad+=missed;
    }
}


/* A noncollision at a primitive q-th root in F_p certifies a
   noncollision in characteristic zero by the cyclotomic polynomial.
   The long-range argument uses phi(q)^2 >= q/2 and a Laurent width. */
static int totient(int n){
    int x=n;
    for(int p=2;p<=n;p++)if(n%p==0){
        x-=x/p;
        do{n/=p;}while(n%p==0);
    }
    return x;
}
static int prime(int n){
    for(int k=2;k*k<=n;k++)if(n%k==0)return 0;
    return n>=2;
}
static int power(int x,int e,int p){
    I a=1,z=x;
    while(e){
        if(e%2)a=a*z%p;
        z=z*z%p;e/=2;
    }
    return (int)a;
}
static int primitive(int q,int p){
    for(int v=2;v<p;v++){
        int r=power(v,(p-1)/q,p),x=1,j=0;
        do{x=(int)((I)x*r%p);j++;}while(j<q && x!=1);
        if(x==1 && j==q)return r;
    }
    return 0;
}
static int freq[72][496];
static int words(int q){
    const int small[4]={0,1,3,6},nine[4]={0,2,4,6},ten[4]={0,1,4,7},twelve[4]={0,2,5,9};
    const int *w=q==9?nine:q==10?ten:q==12?twelve:small;
    int m=0;
    for(int k=0;k<72;k++){
        for(int i=0;i<496;i++){
            int x=0;
            for(int j=0;j<4;j++)
                x+=w[j]*charge[k/24][i][perm[k%24][j]];
            freq[k][i]=x;
            if(abs_i(x)>m)m=abs_i(x);
        }
    }
    return m;
}
static int separates(int q,int p,int r){
    int pw[200],y[72];
    pw[0]=1;
    for(int i=1;i<q;i++)pw[i]=(int)((I)pw[i-1]*r%p);
    for(int k=0;k<72;k++){
        int s=0;
        for(int j=0;j<496;j++){
            int t=freq[k][j]%q;if(t<0)t+=q;
            s+=pw[t];if(s>=p)s-=p;
        }
        y[k]=s;
        for(int a=0;a<(k/24)*24;a++)if(s==y[a])return 0;
    }
    return 1;
}
static void extended(void){
    int count=0,m=words(8);
    if(m!=23){bad++;return;}
    for(int q=8;q<=8*m*m;q++){
        int t=totient(q);
        if(t>2*m)continue;
        if(q>=200){bad++;continue;}
        int w=words(q),done=0;
        for(int p=((100000+q-1)/q)*q+1;p<1000000;p+=q){
            if(!prime(p))continue;
            int r=primitive(q,p);
            if(!r || !separates(q,p,r))continue;
            put(9);put(q);put(t);put(w);put(p);put(r);flush();
            count++;done=1;break;
        }
        bad+=!done;
    }
    put(10);put(m);put(8*m*m);put(count);flush();bad+=count!=83;
}
static int experiment(void){
    setup();single();eighth();
    adaptive(2);adaptive(3);adverse3();adaptive(4);flat();extended();
    if(bad){out("U37 fail 1\n");return 1;}
    out("U37 fail 0\n");
    return 0;
}
#ifdef HOST
int main(void){return experiment();}
#else
void check_all(void){int e=experiment();transfer(60,e,0,0);for(;;){}}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
#endif
