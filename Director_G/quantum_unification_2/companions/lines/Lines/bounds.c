/* Test of a reduced alternating charge lattice (root and matter
   screening stripped off). Units in this file are residues, not masses. */
#define MAXN 12
#define MAXR 40
typedef unsigned char U;
typedef struct { int p, a, em, mm, pm, r2, ngen, orbit; U has[MAXN*MAXN]; } L;
static L lines[MAXR];
static int mod(int a,int n) { return a<0 ? (n-1-((-a-1)%n)) : a%n; }
static int norm(int a,int n) { return (a>n-a)?n-a:a; }
static int same(const U *x,const U *y,int n) {
    for(int i=0;i<n*n;i++) if(x[i]!=y[i])return 0;
    return 1;
}
static int sweep(int n) {
    if(n<2||n>MAXN)return 20;
    int nsub=0;
    /* Two-generator HNF candidates. Pure electric step p, minimal
       positive projected magnetic step n/p, lift (a,n/p). */
    for(int p=1;p<=n;p++) if(n%p==0) for(int a=0;a<p;a++){
        if(nsub==MAXR)return 21;
        L *l=&lines[nsub++];
        l->p=p;l->a=a;l->em=n;l->mm=n;l->pm=n;l->r2=2*n*n;
        l->ngen=0;l->orbit=nsub-1;
        int k=0;
        for(int m=0;m<n;m++)for(int e=0;e<n;e++){
            int ok=m%(n/p)==0 && mod(e-a*(m/(n/p)),p)==0;
            l->has[e+n*m]=(U)ok;
            if(!ok)continue;
            k++;
            if(m==0 && e>0 && e<l->em)l->em=e;
            if(m>0&&m<l->mm)l->mm=m;
            if(m>0&&e==0&&m<l->pm)l->pm=m;
            int r=norm(e,n),s=norm(m,n);r=r*r+s*s;
            if(r>0&&r<l->r2)l->r2=r;
        }
        if(k!=n || l->em!=p || l->mm!=n/p)return 22;
        /* Verify self-annihilation against every test residue. */
        for(int i=0;i<n*n;i++){
            int in=1;
            for(int j=0;j<n*n&&in;j++)if(l->has[j]&&
                ((i%n)*(j/n)-(j%n)*(i/n))%n!=0)in=0;
            if(in!=l->has[i])return 23;
        }
    }

    /* Exhaust every pair of mutually local labels, including rank-two
       subgroups without any generator of exact order n. */
    int small=0,full=0;
    for(int i=0;i<n*n;i++)for(int j=0;j<n*n;j++) {
        if(((i%n)*(j/n)-(j%n)*(i/n))%n)continue;
        U b[MAXN*MAXN];
        for(int k=0;k<n*n;k++)b[k]=0;
        int size=0;
        for(int x=0;x<n;x++)for(int y=0;y<n;y++){
            int e=(x*(i%n)+y*(j%n))%n;
            int m=(x*(i/n)+y*(j/n))%n;
            if(!b[e+n*m]){b[e+n*m]=1;size++;}
        }
        int supersets=0;
        for(int k=0;k<nsub;k++)if(lines[k].has[i]&&lines[k].has[j]){
            supersets++;
            if(size==n){
                if(!same(b,lines[k].has,n))return 24;
                lines[k].ngen++;
            }
        }
        if(!supersets || size>n || (size==n && supersets!=1))return 25;
        if(size<n)small++;else full++;
    }

    /* Marked shear orbits, allowing all e -> e + h m. */
    int orbits=0;
    for(int k=0;k<nsub;k++){
        L *l=&lines[k];
        if(l->ngen<1)return 26;
        for(int h=0;h<n;h++){
            U shifted[MAXN*MAXN];
            for(int m=0;m<n;m++)for(int e=0;e<n;e++)
                shifted[(e+h*m)%n+n*m]=l->has[e+n*m];
            int found=0;
            for(int j=0;j<nsub;j++)if(same(shifted,lines[j].has,n)){
                if(l->p!=lines[j].p)return 27;
                if(l->orbit>j)l->orbit=j;
                found++;
            }
            if(found!=1)return 28;
        }
        orbits+=l->orbit==k;
    }
    put(n);put(nsub);put(orbits);put(small);put(full);flush();
    for(int k=0;k<nsub;k++){
        L *l=&lines[k];
        put(n);put(l->p);put(l->a);put(l->em);put(l->mm);put(l->pm);
        put(l->r2);put(l->ngen);put(l->orbit);put(n/l->p);put(l->p);
        if(n==6){
            I mask=0;
            for(int i=0;i<n*n;i++)if(l->has[i])mask+=((I)1)<<i;
            put(mask);
        }
        flush();
    }
    return 0;
}
