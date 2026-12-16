/* U15. Canonical SU(5) contractions and directed, one-loop comparisons. */
typedef long long I;
static int bad;
static long call(long id,long fd,const char *s,long n){
    long r;
    __asm__ volatile("syscall":"=a"(r):"a"(id),"D"(fd),"S"(s),"d"(n):"rcx","r11","memory");
    return r;
}
static void send(const char *s){
    long n=0;while(s[n])n++;
    while(n){
        long k=call(1,1,s,n);if(k<=0){bad=1;return;}
        s+=k;n-=k;
    }
}
static void put(I x){
    char b[24];int i=23;b[i]=0;int neg=x<0;
    if(neg)x=-x;
    do{b[--i]='0'+x%10;x/=10;}while(x);
    if(neg)b[--i]='-';
    b[--i]=' ';send(b+i);
}
#define FOR(i,n) for(int i=0;i<(n);i++)


/* The unnormalised matrix basis divides out m[a]=Tr(E[a]^dag E[a]).
   7200=2*lcm(1,2,6,12,20)^2 clears all denominators. */
static int E[24][5][5],m[24],pair[10][2],wedge[24][10][10];
static int cube[24][24][24],comm[24][24][5][5];
static int eps[10][10][5],down[10][5][5];
static int G[15],C[5][6];

static void basis(void){
    int i=0,p=0;
    FOR(a,5)FOR(b,5)if(a!=b){
        E[i][a][b]=1;
        m[i++]=1;
        if(a<b){pair[p][0]=a;pair[p++][1]=b;}
    }
    for(int k=1;k<5;k++){
        FOR(j,k)E[i][j][j]=1;
        E[i][k][k]=-k;
        m[i++]=k*(k+1);
    }
    if(i!=24||p!=10)bad=1;
    FOR(a,24)FOR(b,24)FOR(j,5)FOR(k,5){
        int r=0,s=0;
        FOR(l,5){
            r+=E[a][j][l]*E[b][l][k];
            s+=E[b][j][l]*E[a][l][k];
        }
        comm[a][b][j][k]=r-s;
        FOR(c,24)cube[a][b][c]+=(r+s)*E[c][k][j];
    }
    FOR(a,10){
        int i=pair[a][0],j=pair[a][1];
        down[a][i][j]=1; down[a][j][i]=-1;
        FOR(b,10){
            int k=pair[b][0],l=pair[b][1];
            FOR(c,24)
                wedge[c][a][b]=E[c][i][k]*(j==l)-E[c][j][k]*(i==l)
                              +E[c][j][l]*(i==k)-E[c][i][l]*(j==k);
            FOR(v,5){
                int list[]={i,j,k,l,v},s=1;
                FOR(z,5)FOR(h,z)s*=((list[z]>list[h])-(list[z]<list[h]));
                eps[a][b][v]=s;
            }
        }
    }
}

/* Entries of 1/2 YY* and of Casimirs, times 7200. */
static I gram(int q,int i,int j){
    I v=0;
    if(q==0){ /* adjoint cubic */
        FOR(a,24)FOR(b,24)
            v+=cube[i][a][b]*cube[j][a][b]*(3600/(m[a]*m[b]));
    }else if(q==1){ /* adjoint leg of Hbar Sigma H */
        FOR(a,5)FOR(b,5)v+=7200*E[i][a][b]*E[j][a][b];
    }else if(q==2||q==13){
        FOR(a,24)FOR(k,5)
            v+=(q==2?7200:3600)/m[a]*E[a][k][i]*E[a][k][j];
    }else if(q==3){
        FOR(a,24)FOR(k,5)v+=7200/m[a]*E[a][i][k]*E[a][j][k];
    }else if(q==4){
        FOR(a,10)FOR(b,10)v+=3600*eps[a][b][i]*eps[a][b][j];
    }else if(q==5){
        FOR(a,10)FOR(k,5)v+=7200*eps[i][a][k]*eps[j][a][k];
    }else if(q==6){
        FOR(a,5)FOR(b,5)v+=7200*down[i][a][b]*down[j][a][b];
    }else if(q==7){
        FOR(a,10)FOR(b,5)v+=7200*down[a][i][b]*down[a][j][b];
    }else if(q==8){
        FOR(a,10)FOR(b,5)v+=7200*down[a][b][i]*down[a][b][j];
    }else if(q==9){
        FOR(a,5)FOR(b,5)v+=7200*(a==b);
    }else if(q==10||q==11){
        FOR(k,5)v+=7200*(i==k)*(j==k);
    }else if(q==12){
        FOR(a,24)FOR(k,5)FOR(l,5)
            v+=3600/m[a]*comm[a][i][k][l]*comm[a][j][k][l];
    }else if(q==14){
        FOR(a,24)FOR(k,10)v+=3600/m[a]*wedge[a][k][i]*wedge[a][k][j];
    }else bad=1;
    return v;
}

/* Quadratic rates on aligned rank one, times 25. Evaluate at the unit
   vectors and pair sums, then polarize. The other two Yukawa eigenvalues
   vanish. Their gauge multiplicities remain in the gauge row. */
static void quad_at(int leg[6][6],const int edge[5][3],int a,int b,int *out){
    int x[6]={0},p[6]={0},w[6]={0};
    static const int index2[]={10,1,1,3,1,0},mult[]={1,1,1,3,3,3};
    x[a]=1;
    x[b]=1;
    int A=x[5];
    FOR(i,6)FOR(j,5)p[i]+=leg[i][j]*x[j];
    FOR(i,6){
        int g=leg[i][5];
        w[i]=A*A*g*(g-15);
        FOR(j,5)if(leg[i][j]){
            int t=p[i]-2*A*g;
            FOR(r,3){
                int k=edge[j][r];
                t+=A*leg[k][5]-p[k];
            }
            w[i]+=t*x[j]*leg[i][j];
        }
    }
    FOR(j,5){
        out[j]=0;
        FOR(r,3)out[j]+=w[edge[j][r]];
    }
    int gauge=-6*G[12]*G[12]*A*A;
    FOR(i,6)
        gauge+=5*index2[i]*A*(A*mult[i]*(G[12]+leg[i][5])-p[i]);
    out[5]=gauge;
}
static void quadratic(int leg[6][6],const int edge[5][3]){
    int d[6][6],w[6];
    FOR(j,6)quad_at(leg,edge,j,j,d[j]);
    FOR(j,6)for(int k=j;k<6;k++){
        quad_at(leg,edge,j,k,w);
        send("U15 4");put(j);put(k);
        FOR(i,6)put(j==k?w[i]:w[i]-d[j][i]-d[k][i]);
        send("\n");
    }
}

static void contractions(void){
    static const int dimensions[]={24,24,5,5,5,10,10,5,5,1,5,5,24,5,10};
    FOR(q,15){
        int d=dimensions[q];
        I diagonal=0;
        FOR(i,d)FOR(j,d){
            I v=gram(q,i,j),den=1440*(d==24?m[i]:1);
            if(i==0&&j==0)G[q]=(int)(v/den);
            if(v!=(i==j?G[q]*den:0))bad=1;
            if(i==j)diagonal+=v;
        }
        send("U15 0");put(q);put(d);put(G[q]);put(diagonal);send("\n");
    }
    int leg[6][6]={
        {G[0],G[1],0,0,0,2*G[12]},
        {0,G[2],G[4],0,G[10],2*G[13]},
        {0,G[3],0,G[7],0,2*G[13]},
        {0,0,G[5],G[6],0,2*G[14]},
        {0,0,0,G[8],G[11],2*G[13]},
        {0,0,0,0,G[9],0}};
    static const int labels[5][3]={{0,0,0},{0,1,2},{3,3,1},{3,4,2},{4,5,1}};
    FOR(t,5){
        send("U15 1");put(t);
        FOR(j,6){
            FOR(r,3)C[t][j]+=leg[labels[t][r]][j];
            put(C[t][j]);
        }
        send("\n");
    }
    int b120=-3*24*G[12]+24*G[12]+2*5*G[13]+3*(10*G[14]+5*G[13]);
    send("U15 2");put(b120);send("\n");
    if(b120!=-360)bad=1;
    quadratic(leg,labels);
}

/* Bounds on squared couplings. One step ds=1/100000.
   Positive quantities are scaled by R. The integer matrix C holds 5 times
   the one-loop coefficients. fit=1 means an upper bound through every step,
   fit=0 means a lower bound until the first certified crossing. */
#define R 5000000LL
#define DN (100000LL*R)
#define B (5*DN)

static I up(I a,I b){return a/b+(a%b>0);}
static I rate(int i,const I *x,I g){
    I v=-C[i][5]*g;
    FOR(k,5)v+=C[i][k]*x[k];
    return v;
}
/* Arbitrary-flavor lower bound on y'/y at y=i/100. Scale 157*10^7. */
static I floor2(I i){
    I t=350000LL*(92625-116*i);
    return 157*(1094000*i-108600000-416*i*i)+(t<0?t:0);
}
static void universal(void){
    I sum=0,tail=0;
    for(I i=380;i<1257;i++){
        I a=floor2(i),b=floor2(i+1);
        if(a<=0||b<=0){bad=1;return;}
        I q=up(1570000000000000000LL,i*(a<b?a:b));
        sum+=q;
        if(i>=400)tail+=q;
    }
    if(sum>=30260000)bad=1;
    send("U15 5");put(sum);put(tail);send("\n");
}
static int id;
static void run(int s,int h,int g2,int matter,int steps,int fit,int large){
    static const int seed[][3]={{0,0,0},{600,150,1000},{500,100,250}};
    I A=5LL*g2,x[5]={s,h,seed[matter][0],seed[matter][1],seed[matter][2]};
    I peak[5],cut=large?24*R:(fit?62831800:62832000);
    FOR(i,5)peak[i]=x[i]=5*x[i]*x[i];
    int count=0,hit=0;
    FOR(j,steps){
        I p=3*(j+fit)*A;
        I g=A-(fit?up(p*A,DN+p):p*A/(DN+p));
        I w[5],q=0;
        if(fit)FOR(i,5){
            I row=rate(i,x,0);
            if(row>q)q=row;
        }
        FOR(i,5){
            w[i]=fit?x[i]+up(x[i]*q,B-q):x[i]-up(x[i]*C[i][5]*g,B);
            if(w[i]<0||w[i]>25*R)bad=1;
        }
        FOR(i,5){
            I a=rate(i,w,g);
            if(a<=-B||a>=B){bad=1;return;}
            x[i]+=fit?up(x[i]*a,B-a):-up(-x[i]*a,B);
            if(x[i]<0||x[i]>25*R)bad=1;
            if(x[i]>peak[i])peak[i]=x[i];
            if(x[i]>=cut)hit=1;
        }
        count++;
        if(hit)break;
    }
    if(hit==fit)bad=1;
    send("U15 3");put(id++);put(count);put(1-hit);
    FOR(i,5)put(peak[i]);
    send("\n");
}
static void tests(void){
    /* For each s: h brackets at M_V/10^16 = 0.8 then 2.2,
       first zero matter, then the norm box. Zero left ends are skipped. */
    static const int boundary[6][9]={
        {100,1525,1530,1475,1480,1715,1720,1675,1680},
        {700,1490,1495,1440,1445,1685,1690,1645,1650},
        {1000,1440,1445,1395,1400,1645,1650,1605,1610},
        {1200,1385,1395,1340,1350,1605,1610,1565,1575},
        {1400,1170,1180,1145,1155,1545,1550,1510,1515},
        {1500,0,100,0,100,1500,1505,1465,1470}};
    FOR(i,6)FOR(j,4){
        int k=j<2?4307:3026,s=boundary[i][0],h=boundary[i][1+j*2];
        if(h)run(s,h,490000,j%2,k+1,1,0);
        run(s,boundary[i][2+j*2],490000,j%2,k,0,0);
    }
    static const int upperg[]={1798000,1818000,1912000};
    static const int lowersteps[]={3026,3200,3400};
    FOR(i,10)FOR(j,3)
        run(1300+20*i,1996-4*i,upperg[j],0,lowersteps[j],0,0);
    run(1250,1250,422500,1,4308,1,0);
    run(700,1100,490000,1,4308,1,0);
    run(100,2000,1690000,1,3027,1,0);
    run(100,2000,1525225,0,3027,1,0);
    run(1500,2000,1768900,0,3027,1,1);
    run(1500,1100,490000,0,4024,0,0);
    run(100,2000,490000,0,1700,1,0);
    /* Slower gauge and longer time upper comparison at two loops. */
    run(1200,1200,307000,1,4481,1,0);
}
void check_all(void){
    basis();
    contractions();
    if(!bad)tests();
    if(!bad)universal();
    send(bad?"U15 fail 1\n":"U15 fail 0\n");
    call(60,bad,0,0);
    for(;;){}
}
__asm__(".global _start\n_start:\n andq $-16,%rsp\n call check_all\n ud2\n");
