/* U32. Signed deck characters, supported arrows, slope witnesses,
   and admissible charge flows for one visible five-line bundle. */
static int fail;
static long syscall3(long sys,long a,const char *s,long n) {
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(sys),"D"(a),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static char line[180];
static int used;
static void start(const char *s) {
    used=0;
    while(*s)line[used++]=*s++;
}
static void put(int n) {
    char b[16];int t=0;
    line[used++]=' ';
    if(n<0){line[used++]='-';n=-n;}
    do{b[t++]=(char)('0'+n%10);n/=10;}while(n);
    while(t)line[used++]=b[--t];
}
static void finish(int dot) {
    if(dot){line[used++]=' ';line[used++]='.';}
    line[used++]='\n';
    for(int i=0;i<used;){
        long n=syscall3(1,1,line+i,used-i);
        if(n<=0){fail=1;break;}
        i+=(int)n;
    }
}
static const int degree[5][4]={
    {-1,-1,0,2},{-1,0,1,0},{0,0,1,-1},{0,2,-1,-1},{2,-1,-1,0}
};
/* Indices are zero based. Arrow order A,B,D,C,R is used in all bit masks. */
static const int source[5]={0,0,3,4,4}, target[5]={1,2,4,0,1};
static int characteristic[5][4],singlets[5][5];
static void test_line(int group,int i,int j){
    /* 0 = End, 1 = V, 2 = V*, 3 = wedge^2 V, 4 = its dual */
    int v[4],dims[4]={0,0,0,0};
    for(int a=0;a<4;a++){
        v[a]=degree[i][a];
        if(group==0)v[a]-=degree[j][a];
        if(group>2)v[a]+=degree[j][a];
        if(group==2||group==4)v[a]=-v[a];
    }
    for(int twist=0;twist<=1;twist++){
        int rad[4],grade=0,dim=1;
        for(int a=0;a<4;a++){
            int s=v[a]+1-2*twist;
            grade+=s<0;
            rad[a]=s<0?-s:s;
            dim*=rad[a];
        }
        if(!dim)continue;
        if(twist){
            if(grade<3)fail=1;
            continue;
        }
        if(grade==0){
            if(group||i!=j||dim!=1)fail=1;
            continue;
        }
        if(grade!=1)fail=1;
        /* Pair the signed monomial with its reversal. The unique
           negative factor contributes its top-cohomology orientation. */
        for(int m=0;m<dim;m++){
            int rest=m,sgn=grade;
            for(int a=0;a<4;a++){
                sgn+=rest%rad[a];
                rest/=rad[a];
            }
            int rev=dim-1-m;
            if(rev>m)dims[2*(sgn&1)]++;
            if(rev>=m)dims[2*(sgn&1)+1]++;
        }
    }
    for(int c=0;c<4;c++)characteristic[group][c]+=dims[c];
    if(!group)singlets[j][i]=dims[0];
}
static void characters(void){
    for(int i=0;i<5;i++){
        test_line(1,i,0);test_line(2,i,0);
        for(int j=0;j<5;j++){
            test_line(0,i,j);
            if(i<j){test_line(3,i,j);test_line(4,i,j);}
        }
    }
    for(int g=0;g<5;g++){
        start("U32 characters");put(g);
        for(int j=0;j<4;j++)put(characteristic[g][j]);
        finish(1);
    }
    int n=0;
    for(int i=0;i<5;i++)for(int j=0;j<5;j++)n+=singlets[i][j]>0;
    if(n!=5)fail=1;
    start("U32 arrows");
    for(int i=0;i<5;i++){
        int v=singlets[source[i]][target[i]];
        if(!v)fail=1;
        put(v);
    }
    finish(1);
}
/* J=1+t*(2,1,l,0), l=3 or 4. The boundary control l=0
   uses the linearized displacement for l=3. Tag 34 uses h=3*1-t*e3. */
static void slope(int l) {
    int d[4]={2,1,(l&&l!=34)?l:3,0},a[5],b[5];
    int total=0;
    start("U32 slopes");put(l);
    for(int i=0;i<5;i++){
        a[i]=b[i]=0;
        for(int k=0;k<4;k++)for(int j=0;j<4;j++)for(int u=j+1;u<4;u++)
            if(k!=j && k!=u){
                a[i]+=degree[i][k]*(d[j]+d[u]);
                if(l)b[i]+=degree[i][k]*d[j]*d[u];
            }
        if(l==34){a[i]=-degree[i][2]; b[i]=0;}
        put(a[i]);put(b[i]);
        int s=20*a[i]+b[i];if(s>0)total+=s;
    }
    if(total>=400)fail=1;
    put(total);finish(1);
    start("U32 supports");put(l);
    int pass=0;
    for(int mask=0;mask<32;mask++){
        int ok=1;
        for(int I=1;I<31;I++){
            int closed=1;
            for(int e=0;e<5;e++)
                if((mask&(1<<e))&&(I&(1<<source[e]))&&!(I&(1<<target[e])))closed=0;
            if(!closed)continue;
            int r=0,s=0;
            for(int i=0;i<5;i++)if(I&(1<<i)){r+=a[i];s+=b[i];}
            if(r>0||20*r+s>=0)ok=0;
        }
        if(ok){pass++;put(mask);}
    }
    if(pass!=(l?3:2))fail=1;
    finish(1);
}
static int equal(int *a,int *b){
    for(int i=0;i<5;i++)if(a[i]!=b[i])return 0;
    return 1;
}
static int configs[4],balance[5];
static void fill(int *goal,int i,int n) {
    if(i==5){
        if(equal(goal,balance))configs[n]++;
        return;
    }
    for(int r=0;r+n<=3;r++){
        balance[source[i]]-=r;balance[target[i]]+=r;
        fill(goal,i+1,n+r);
        balance[source[i]]+=r;balance[target[i]]-=r;
    }
}
static void charges(void){
    int ten[3]={0,3,4}, pair[4][2]={{1,2},{1,3},{2,4},{2,3}};
    for(int family=0;family<3;family++){
        for(int i=0;i<4;i++)configs[i]=0;
        int q[5];
        for(int z=0;z<(family==2?4:9);z++){
            for(int i=0;i<5;i++)q[i]=family==1?-1:0;
            if(family<2)q[ten[z/3]]++;
            if(family==0)q[ten[z%3]]++;
            else {
                int j=family==1?z%3:z;
                q[pair[j][0]]++;q[pair[j][1]]++;
            }
            q[2]+=family==1?1:-1;
            q[3]+=family==1?1:-1;
            fill(q,0,0);
        }
        start("U32 flows");put(family);
        for(int i=0;i<4;i++)put(configs[i]);
        finish(1);
    }
}
void check_all(void){
    characters();slope(34);slope(3);slope(4);slope(0);charges();
    start(fail?"U32 fail 1":"U32 fail 0");finish(0);
    syscall3(60,fail,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
