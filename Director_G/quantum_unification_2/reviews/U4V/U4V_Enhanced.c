/* U4V. Canonical hypercharge on enhanced E8 flux centralizers.
   Inputs are the U4R row, k, placement, case, A1+A4 flag, color and weak
   root indices, doubled 6Y and four doubled visible columns. */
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
static const int data[36][48]={
    {1,24,9,7,0,227,151,133,-4,-4,-4,6,6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,10,0,2,0,0,0,0,0,-4,0,4},
    {2,24,9,7,0,227,151,133,-4,-4,-4,-6,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,10,0,2,0,0,0,0,0,-4,0,4},
    {3,25,9,7,0,151,227,140,4,4,4,-6,6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,10,0,2,0,0,0,0,0,-4,0,4},
    {4,25,9,7,0,151,227,140,4,4,4,6,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,10,0,2,0,0,0,0,0,-4,0,4},
    {5,28,11,8,0,151,141,163,3,5,5,5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,0,4,0,0,0,0,0,4,6,-4,6},
    {6,28,11,8,0,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,0,4,0,0,0,0,0,4,6,-4,6},
    {7,29,11,8,0,141,151,170,-3,-5,-5,-5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,0,4,0,0,0,0,0,4,6,-4,6},
    {8,29,11,8,0,141,151,170,-9,1,1,1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,0,4,0,0,0,0,0,4,6,-4,6},
    {9,77,43,24,0,151,141,163,3,5,5,5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {10,77,43,24,0,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {11,78,43,24,0,141,151,170,-3,-5,-5,-5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {12,78,43,24,0,141,151,170,-9,1,1,1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {14,82,45,24,1,151,194,162,-10,0,0,2,2,2,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,-2,-2,2,6,4,0,0,0,2,2,4,-6,2},
    {15,84,46,24,0,151,141,163,3,5,5,5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,2,-4,2,0,0,0,0,0,-6,0,4,-2,0,0,0,0,0,6,-4,2},
    {16,84,46,24,0,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,2,-4,2,0,0,0,0,0,-6,0,4,-2,0,0,0,0,0,6,-4,2},
    {17,85,46,24,0,141,151,170,-3,-5,-5,-5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,2,-4,2,0,0,0,0,0,-6,0,4,-2,0,0,0,0,0,6,-4,2},
    {18,85,46,24,0,141,151,170,-9,1,1,1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,2,-4,2,0,0,0,0,0,-6,0,4,-2,0,0,0,0,0,6,-4,2},
    {19,98,58,24,0,151,141,163,3,5,5,5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {20,98,58,24,0,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {21,99,58,24,0,141,151,170,-3,-5,-5,-5,-3,-3,-3,3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {22,99,58,24,0,141,151,170,-9,1,1,1,3,3,3,-3,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,0,-4,2,6,4,0,0,0,0,4,4,-6,2},
    {24,103,60,24,1,151,194,162,-10,0,0,2,2,2,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,-4,2,-2,0,0,0,-2,-2,2,6,4,0,0,0,2,2,4,-6,2},
    {26,136,92,27,0,227,151,133,-4,-4,-4,6,6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {27,136,92,27,0,227,151,133,-4,-4,-4,-6,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {28,137,92,27,0,151,227,140,4,4,4,-6,6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {29,137,92,27,0,151,227,140,4,4,4,6,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {31,141,94,27,1,141,151,237,6,4,4,4,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,1,-1,-1,-1,-1,7,-3,-1,-1,1,1,1,1,-1,3,7},
    {32,143,95,27,0,151,141,163,3,5,5,5,-3,-3,-3,3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,-2,6,-4,0,0,0,0,0,2,0,4,6},
    {33,143,95,27,0,151,141,163,9,-1,-1,-1,3,3,3,-3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,-2,6,-4,0,0,0,0,0,2,0,4,6},
    {34,144,95,27,0,141,151,170,-3,-5,-5,-5,-3,-3,-3,3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,-2,6,-4,0,0,0,0,0,2,0,4,6},
    {35,144,95,27,0,141,151,170,-9,1,1,1,3,3,3,-3,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,-2,6,-4,0,0,0,0,0,2,0,4,6},
    {36,157,107,27,0,227,151,133,-4,-4,-4,6,6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {37,157,107,27,0,227,151,133,-4,-4,-4,-6,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {38,158,107,27,0,151,227,140,4,4,4,-6,6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {39,158,107,27,0,151,227,140,4,4,4,6,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,0,0,0,0,0,8,-2,-2,0,0,0,0,0,-2,2,8},
    {41,162,109,27,1,141,151,237,6,4,4,4,-6,0,0,0,0,0,0,0,0,-4,2,-2,0,0,0,0,0,2,-2,0,1,-1,-1,-1,-1,7,-3,-1,-1,1,1,1,1,-1,3,7},
};

/* All E8 coordinates are doubled. A parity mask records a torus involution
   as a sum of the simple coroots below, reduced modulo twice the lattice. */
static const int simple[8][8]={
    {1,-1,-1,-1,-1,-1,-1,1},
    {2,2,0,0,0,0,0,0},
    {-2,2,0,0,0,0,0,0},
    {0,-2,2,0,0,0,0,0},
    {0,0,-2,2,0,0,0,0},
    {0,0,0,-2,2,0,0,0},
    {0,0,0,0,-2,2,0,0},
    {0,0,0,0,0,-2,2,0}
};
static int root[240][8],nroot;
static unsigned char parity[256][240];
static int dot(const int *p,const int *q){
    int t=0;
    for(int i=0;i<8;i++)t+=p[i]*q[i];
    if(t%4)fail=1;
    return t/4;
}
static int cmp(const int *p,const int *q,int n){
    for(int i=0;i<n;i++)if(p[i]!=q[i])return p[i]-q[i];
    return 0;
}
static void enumerate(int *p,int j,int norm,int sum){
    if(j==8){
        if(norm||sum%4)return;
        if(nroot==240){fail=1;return;}
        for(int i=0;i<8;i++)root[nroot][i]=p[i];
        nroot++;
        return;
    }
    for(int x=-2;x<=2;x++)if(x*x<=norm&&(!j||(x-p[0])%2==0)){
        p[j]=x;
        enumerate(p,j+1,norm-x*x,sum+x);
    }
}
static int find_root(const int *p){
    for(int i=0;i<240;i++)if(!cmp(p,root[i],8))return i;
    fail=1;
    return 0;
}
static void init(void){
    int p[8];
    enumerate(p,0,8,0);
    if(nroot!=240)fail=1;
    for(int m=0;m<256;m++){
        for(int i=0;i<8;i++){
            p[i]=0;
            for(int j=0;j<8;j++)if((m>>j)&1)p[i]+=simple[j][i];
        }
        for(int r=0;r<240;r++)parity[m][r]=dot(root[r],p)&1;
    }
}
static void begin(const char *label,int row){append("U4V ");append(label);put(row);}
static void end(void){append(" .");flush();}

/* Direct monomial orbits. For a negative factor use dual monomials and the
   determinant character. The second ambient group is shifted by one. */
static void cohom(const int *d,int *out){
    int q0=-1;
    for(int i=0;i<8;i++)out[i]=0;
    for(int shift=0;shift<=1;shift++){
        int base[4],size=1,q=0;
        for(int j=0;j<4;j++){
            int t=d[j]+1-2*shift;
            if(t<0){t=-t;q++;}
            base[j]=t;
            size*=t;
        }
        if(!size)continue;
        if(!shift)q0=q;
        else if(q0==q)fail=1;
        if(q-shift<1||q-shift>2)continue;
        int off=4*(q-shift-1);
        for(int i=0;i<size-i;i++){
            int t=i,h=q;
            for(int j=0;j<4;j++){
                h+=t%base[j];
                t/=base[j];
            }
            int code=(h&1)+2*(q&1);
            out[off+code]++;
            if(i<size-1-i)out[off+(code^2)]++;
        }
    }
}
static int deg[240][4],multiplicity[240][8],ten[5],sector[240];
static int gauge[40],gsize,sm[35],smcount;
static int signs[256][10],seen[256];
static int a,b,p,w,top,rep,helper;
static int neutral_count;
static int gauge_id(int r,const int *z){
    int x=dot(root[r],root[a]),y=dot(root[r],root[b]);
    int s=dot(root[r],root[w]),t=dot(root[r],z);
    if(x==1&&y==0&&s==1&&t==1)return 0;
    if(x==0&&y==1&&s==0&&t==-4)return 1;
    if(x==0&&y==0&&s==0&&t==6)return 2;
    if(x==0&&y==1&&s==0&&t==2)return 3;
    if(x==0&&y==0&&s==1&&t==-3)return 4;
    return -1;
}
static int sums(const int *d){return d[0]+d[1]+d[2]+d[3];}
static int zero(const int *d){return !(d[0]|d[1]|d[2]|d[3]);}
static int prepare(const int *data){
    const int *z=data+8;
    int bridge[8],nr=0,exc=0;
    a=data[5]-1;b=data[6]-1;w=data[7]-1;
    for(int i=0;i<8;i++){
        int t=-z[i]-2*root[a][i]-4*root[b][i]-3*root[w][i];
        if(t%6)fail=1;
        bridge[i]=t/6;
    }
    p=find_root(bridge);
    gsize=0;smcount=0;neutral_count=0;
    for(int r=0;r<240;r++){
        for(int i=0;i<4;i++)deg[r][i]=dot(root[r],data+16+8*i);
        if(sums(deg[r])%2)fail=1;
        if(zero(deg[r])){
            if(gsize==40)fail=1;
            else gauge[gsize++]=r;
            if(!dot(root[r],z))neutral_count++;
        }
        sector[r]=gauge_id(r,z);
        if(sector[r]>=0){
            if(smcount==35)fail=1;
            else sm[smcount++]=r;
            cohom(deg[r],multiplicity[r]);
        }
        if(!dot(root[r],root[a])&&dot(root[r],root[b])==1&&
           !dot(root[r],root[p])&&!dot(root[r],root[w])){
            if(nr==5){fail=1;continue;}
            int pos=nr++;
            while(pos>0&&cmp(deg[r],deg[ten[pos-1]],4)<0){
                ten[pos]=ten[pos-1];pos--;
            }
            ten[pos]=r;
        }
    }
    if(smcount!=35||nr!=5){fail=1;return 0;}
    top=-1;rep=-1;helper=-1;
    for(int i=0;i<5;i++){
        int r=ten[i];
        if(zero(deg[r]))top=i;
        if(sums(multiplicity[r]+4))exc++;
        for(int j=i+1;j<5;j++)if(!cmp(deg[r],deg[ten[j]],4)){top=i;rep=j;}
    }
    if(top<0||data[4]!=(rep!=-1))fail=1;
    for(int i=0;i<5;i++)
        if(i!=top&&i!=rep&&!sums(multiplicity[ten[i]]+4)){helper=i;break;}
    if(helper==-1)fail=1;
    if(rep!=-1){
        int t[8],other=0;
        for(int i=0;i<8;i++)t[i]=root[ten[top]][i]-root[ten[rep]][i];
        for(int r=0;r<240;r++)
            if(dot(root[r],root[a])==1&&!dot(root[r],root[b])&&
               dot(root[r],t)==1&&dot(root[r],z)==1){
                int m[8];cohom(deg[r],m);other++;
                if(sums(m)||sums(m+4))fail=1;
            }
        if(other!=2)fail=1;
    }
    return data[4]?2:!exc;
}

static void lines(int row){
    for(int off=0;off<2;off++)for(int i=0;i<5;i++)
        for(int j=i+off;j<(off?5:i+1);j++){
            int d[4],u[8];
            for(int k=0;k<4;k++)d[k]=deg[ten[i]][k]+off*deg[ten[j]][k];
            cohom(d,u);
            begin("line",row);put((1<<i)|(1<<j));
            for(int k=0;k<4;k++)put(d[k]);
            for(int k=0;k<8;k++)put(u[k]);
            end();
        }
}
/* Recover the two determinant-one five-tuples from actual E8 parities. */
static void signs_of_lifts(void){
    for(int i=0;i<256;i++)seen[i]=0;
    for(int m=0;m<256;m++){
        int *s=signs[m];
        s[0]=0;
        s[1]=s[0]^parity[m][a];
        s[2]=s[1]^parity[m][b];
        s[3]=s[2]^parity[m][p];
        s[4]=s[3]^parity[m][w];
        int g=s[0]^s[1]^s[2]^s[3]^s[4],u=0;
        for(int j=0;j<5;j++)s[j]^=g;
        for(int i=0;i<5;i++)u^=(s[5+i]=parity[m][ten[i]]^s[0]^s[1]);
        if(u)fail=1;
        int key=0;
        for(int j=0;j<4;j++)key|=(s[j]<<j)|(s[5+j]<<(4+j));
        if(seen[key]++)fail=1;
    }
}
static int net_pairs(const unsigned char *l,const unsigned char *r,int *anti){
    int net[5]={0,0,0,0,0};
    for(int i=0;i<5;i++)anti[i]=0;
    for(int i=0;i<smcount;i++){
        int k=sm[i],g=sector[k],t=l[k]+2*r[k];
        net[g]+=multiplicity[k][t]-multiplicity[k][4+t];
        anti[g]+=multiplicity[k][4+t];
    }
    int key=0;
    for(int i=0;i<5;i++){
        if(net[i]!=3||anti[i]>7){fail=1;return 0;}
        key|=anti[i]<<(3*i);
    }
    return key;
}
static int surviving(const unsigned char *l,const unsigned char *r){
    int nr=0;
    for(int i=0;i<gsize;i++)nr+=!(l[gauge[i]]|r[gauge[i]]);
    return nr;
}
static void bump(int *keys,int *bins,int *size,int k,int weight){
    int i=0;
    while(i<*size&&keys[i]<k)i++;
    if(i==*size||keys[i]!=k){
        if(*size==16){fail=1;return;}
        for(int j=*size;j>i;j--){keys[j]=keys[j-1];bins[j]=bins[j-1];}
        keys[i]=k;bins[i]=0;(*size)++;
    }
    bins[i]+=weight;
}
/* Restrict the 256 two-torsion points to the negative gauge roots. Count roots
   surviving each ordered pair and nonorthogonal unordered negative pairs. */
static void structures(int row){
    int distinct=0;
    int reps[32],freq[32],keys[16],bins[16],size=0;
    for(int m=0;m<256;m++){
        int bits=0;
        for(int j=0;j<gsize/2;j++)if(!parity[m][gauge[j]])bits|=1<<j;
        int i=0;
        while(i<distinct && reps[i]!=bits)i++;
        if(i==distinct){
            if(distinct==32){fail=1;return;}
            reps[i]=bits;freq[i]=0;distinct++;
        }
        freq[i]++;
    }
    if(distinct!=32)fail=1;
    for(int l=0;l<distinct;l++)for(int r=0;r<distinct;r++){
        int both=reps[l]&reps[r],q=0,e=0;
        for(int i=0;i<gsize/2;i++)if((both>>i)&1){
            q++;
            for(int j=0;j<i;j++)if((both>>j)&1)
                e+=dot(root[gauge[i]],root[gauge[j]])!=0;
        }
        bump(keys,bins,&size,q*256+e,freq[l]*freq[r]);
    }
    begin("structure",row);
    for(int i=0;i<size;i++){put(keys[i]/256);put(keys[i]%256);put(bins[i]);}
    end();
}
static void scan(const int *data,int kind){
    int row=data[0],groups[5]={0,0,0,0,0};
    int faithful=0,orbits=0,alternative=0;
    signs_of_lifts();
    int keys[16],hist[16],size=0;
    for(int d=0;d<256;d++)for(int j=0;j<256;j++){
        int s[10];
        for(int i=0;i<10;i++)s[i]=signs[d][i]+2*signs[j][i];
        if(s[0]<=s[1]&&s[1]<=s[2]&&s[3]<=s[4]&&
           (rep==-1||s[5+top]<=s[5+rep]))orbits++;
        if(s[0]!=s[1]||s[1]!=s[2])continue;
        if(s[3]!=s[4]){
            if(rep!=-1&&s[5+top]==s[5+rep]&&s[0]!=s[3]&&s[0]!=s[4]){
                if(surviving(parity[d],parity[j])!=8)fail=1;
                alternative++;
            }
            continue;
        }
        int nr=surviving(parity[d],parity[j]);
        int code=-1;
        if(nr==gsize)code=0;
        else if(nr==20)code=(parity[d][p]|parity[j][p])?3:1;
        else if(nr==(kind==2?10:16))code=2;
        else if(nr==8)code=kind==2?3:4;
        if(code==-1){fail=1;continue;}
        groups[code]++;
        if(nr==8){
            int anti[5];
            faithful+=d&&j&&d!=j;
            bump(keys,hist,&size,net_pairs(parity[d],parity[j],anti),1);
        }
    }
    begin("basis",row);
    for(int i=1;i<=3;i++)put(data[i]);
    put(kind);put(gsize);put(neutral_count);put(orbits);put(alternative);end();
    structures(row);
    lines(row);
    begin("gauge",row);
    for(int i=0;i<5;i++)put(groups[i]);
    put(faithful);end();
    for(int i=0;i<size;i++){
        begin("pairs",row);put(keys[i]);put(hist[i]);end();
    }
}
static void witness(int row){
    int y[8],anti[5];
    unsigned char d[240],j[240];
    for(int i=0;i<8;i++)y[i]=root[ten[top]][i]-root[ten[helper]][i];
    int z=find_root(y);
    for(int i=0;i<240;i++){
        d[i]=dot(root[i],root[w])&1;
        j[i]=dot(root[i],y)&1;
    }
    if(surviving(d,j)!=8)fail=1;
    net_pairs(d,j,anti);
    begin("witness",row);put(w+1);put(z+1);
    for(int i=0;i<5;i++)put(anti[i]);
    end();
}
void check_all(void){
    init();
    for(int i=0;i<36&&!fail;i++){
        int kind=prepare(data[i]);
        if(!fail){scan(data[i],kind);witness(data[i][0]);}
    }
    append(fail?"U4V fail 1":"U4V fail 0");flush();
    transfer(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
