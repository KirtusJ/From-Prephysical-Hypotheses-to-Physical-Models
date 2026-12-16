/* Q27.B. Threefold graded pieces, two nonzero arrows and E8 root moments.
 * Characters are ordered ++,-+,+-,-- (sign, swap). */
typedef long long I;
static int fail;
static long transfer(long sys,long a,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[960];
static int used;
static void append(const char *s){while(*s)line[used++]=*s++;}
static void put(I x){
    char buf[24];int i=0;
    line[used++]=' ';
    if(x<0){line[used++]='-';x=-x;}
    do{buf[i++]=(char)('0'+x%10);x/=10;}while(x);
    while(i)line[used++]=buf[--i];
}
static void flush(void){
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=transfer(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
    used=0;
}
static const int lines[4][3]={{0,0,0},{-2,1,1},{0,1,-1},{2,-2,0}};
static const int twist[4]={0,0,1,1};
static int dims[3][2][4];
static void grade(int i,int j){
    int dim=1,k[3],len[3],q=0,t=twist[i]^twist[j];
    append("Q27B graded");put(i);put(j);
    for(int a=0;a<3;a++){
        k[a]=lines[i][a]-lines[j][a];
        put(k[a]);
        len[a]=(k[a]<0?-k[a]-1:k[a]+1);
        dim*=len[a];
        q+=(k[a]<=-2);
    }
    put(t);put(dim?q:-1);put(dim);
    int tr[4]={0,0,0,0};
    for(int m=0;m<dim;m++){
        int n=m,y=t;
        for(int a=0;a<3;a++){
            int l=n%len[a];n/=len[a];
            y+=k[a]<0?-1-l:l;
        }
        int s=y%2?-1:1,w=(q+t)%2?-1:1;
        tr[0]++;tr[1]+=s;
        if(2*m==dim-1){tr[2]+=w;tr[3]+=s*w;}
    }
    for(int h=1;h<4;h++)put(tr[h]);
    for(int c=0;c<4;c++){
        int u=(c&1)?-1:1,v=(c&2)?-1:1;
        int x=dim+u*tr[1]+v*tr[2]+u*v*tr[3];
        if(x<0||x%4||(dim&&q>=2))fail=1;
        put(x/4);
        if(dim&&q<2)dims[j==0?0:i==0?1:2][q][c]+=x/4;
    }
    flush();
}
static const int G[3]={1,0,1},H[3]={1,0,-1},K[3]={0,1,0};
static int beta[2][2][3],cup[2][2][5],edge[2][2][5];
static int na,nb;
static void arrows(void){
    append("Q27B arrows");
    for(int k=0;k<3;k++){
        put(G[k]);na+=G[k]*G[k];
        if(G[k]!=G[2-k]||((k%2)&&G[k]))fail=1;
        beta[0][1][k]=G[k]+2*H[k];beta[1][0][k]=-G[k]+2*H[k];
        beta[0][0][k]=3*K[k];beta[1][1][k]=-3*K[k];
    }
    for(int e=0;e<2;e++)for(int r=0;r<2;r++)for(int k=0;k<3;k++){
        int a=beta[e][r][k];put(a);nb+=a*a;
        if(a!=-beta[1-e][1-r][2-k]||((e+r+k)%2==0&&a))fail=1;
        for(int m=0;m<3;m++)cup[e][1-r][k+m]+=a*G[m];
    }
    flush();
    /* Fourth-factor denominators are x for s=0, y for s=1.
     * d(total) on the degree-one third factor contributes a minus. */
    for(int e=0;e<2;e++)for(int s=0;s<2;s++)for(int k=0;k<5;k++)
        edge[e][s][k]=(s?1:-1)*cup[e][s][k];
    for(int e=0;e<2;e++)for(int s=0;s<2;s++){
        append("Q27B edge");put(e);put(s);
        for(int k=0;k<5;k++)put(cup[e][s][k]);
        for(int k=0;k<5;k++){
            int x=edge[e][s][k];put(x);
            if(cup[e][s][k]+(s?-x:x))fail=1;
            if(x!=edge[1-e][1-s][4-k]||((e+s+k)%2&&x))fail=1;
        }
        flush();
    }
}
static void filter(int a,int b){
    /* Basis (1,-1,0), (0,1,-1) for the traceless diagonals. */
    int f=na*a*a,g=nb*b*b;
    int aa=4*f+g,ab=-2*(f+g),bb=f+4*g;
    int rank=(aa*bb>ab*ab)?2:(aa+bb>0);
    append("Q27B filtered");put(a);put(b);put(aa);put(ab);put(bb);put(rank);
    put(dims[2][0][0]-1-rank);
    for(int k=0;k<3;k++)for(int c=0;c<4;c++){
        int n=dims[k][1][c]-(k==2&&c==0?rank:0);
        if(n<0)fail=1;
        put(n);
    }
    flush();
}
static int roots[6][27][6],sizes[6],ne,ns;
static void classify(const int *x){
    if(x[5]==x[6]&&x[6]==x[7]){ne++;return;}
    int q=-x[5]-x[6]-x[7];
    if(q==0){ns++;return;}
    int i=0;
    for(;i<3;i++)if(x[5+(i+1)%3]==x[5+(i+2)%3])break;
    if(i==3){fail=1;return;}
    int diff=x[5+i]-x[5+(i+1)%3];
    if(diff!=2&&diff!=-2){fail=1;return;}
    int j=2*i+(diff<0),n=sizes[j]++;
    if(n>=27){fail=1;return;}
    for(int a=0;a<5;a++)roots[j][n][a]=x[a];
    roots[j][n][5]=q;
}
static void moments(int tag,int omit){
    int n=0,charge[3]={0},lin[6]={0};
    volatile int cubic[6][6][6];
    for(int a=0;a<6;a++)for(int b=a;b<6;b++)for(int c=b;c<6;c++)
        cubic[a][b][c]=0;
    for(int i=0;i<27;i++){
        int *w=roots[tag][i],q=(tag%2?-1:1)*w[5];
        if(q==omit)continue;
        if(q==1)charge[0]++;else if(q==-2)charge[1]++;
        else if(q==4)charge[2]++;else fail=1;
        n++;
        for(int a=0;a<6;a++){
            lin[a]+=w[a];
            for(int b=a;b<6;b++)for(int c=b;c<6;c++)
                cubic[a][b][c]+=w[a]*w[b]*w[c];
        }
    }
    append("Q27B moments");put(tag);put(omit);put(n);
    for(int i=0;i<3;i++)put(charge[i]);
    int diag=0;
    for(int a=0;a<6;a++){
        put(lin[a]);diag+=(lin[a]!=0);
    }
    for(int a=0;a<6;a++)for(int b=a;b<6;b++)for(int c=b;c<6;c++){
        int m=cubic[a][b][c];put(m);diag+=(m!=0);
    }
    if((diag==0)!=(omit==0))fail=1;
    flush();
}
static void e8(void){
    int x[8]={0};
    for(int i=0;i<8;i++)for(int j=0;j<i;j++)
    for(int a=-2;a<=2;a+=4)for(int b=-2;b<=2;b+=4){
        x[i]=a;x[j]=b;classify(x);x[i]=x[j]=0;
    }
    for(int m=0;m<256;m++){
        int parity=1;
        for(int i=0;i<8;i++){
            x[i]=((m>>i)&1)?-1:1;parity*=x[i];
        }
        if(parity>0)classify(x);
    }
    append("Q27B roots");put(ne);put(ns);
    for(int i=0;i<6;i++){put(sizes[i]);if(sizes[i]!=27)fail=1;}
    flush();
    for(int i=0;i<6;i++)moments(i,0);
    moments(0,1);moments(0,-2);moments(0,4);
}
void check_all(void){
    for(int i=0;i<=3;i++)for(int j=0;j<=3;j++)if(i+j)grade(i,j);
    arrows();
    for(int a=0;a<3;a++)for(int b=0;b<3;b++)filter(a,b);
    e8();
    append(fail ? "Q27B fail 1":"Q27B fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
