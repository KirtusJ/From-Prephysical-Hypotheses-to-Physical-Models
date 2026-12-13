/* Native fixed-point replay of the reference autocorrelation and the
   forward occupancy law. Dark flags are added last. Scale 2^30. */
static I mag(I x){return x<0?-x:x;}
static I prod(I x,I y){return (x*y+(1L<<29))>>30;}
void draw(void){
    I a=0,b=0,rx=0,ry=0;
    for(int j=0;j<22;j++){
        rx+=prod(sr[j+1],sr[j])+prod(si[j+1],si[j]);
        ry+=prod(sr[j+1],si[j])-prod(si[j+1],sr[j]);
    }
    for(int k=1;k<23;k+=2){
        I c=0;
        for(int j=k;j<23;j++)c+=prod(signal[j],signal[j-k]);
        a+=prod(c,Xk[k]);b+=prod(c,Yk[k]);
    }
    I C=prod(rx,a)+prod(ry,b);
    emit("QUAD ");num(C);emit("\n");
    for(int M=1;M<48;M++){
        I p[48],w[48];
        for(int j=0;j<48;j++)p[j]=w[j]=0;
        p[0]=1L<<30;
        for(int n=0;n<76;n++){
            for(int j=0;j<=M;j++)w[j]+=prod(p[j],weights[n]);
            for(int j=M;j>0;j--)p[j]=(j*p[j]+(M-j+1)*p[j-1]+M/2)/M;
            p[0]=0;
        }
        /* Each occupied count j leaves M-j opportunities for a dark click.
           Process j in descending order, so new outcomes are not processed twice. */
        for(int j=M-1;j>=0;j--){
            I v[48];for(int i=0;i<=M;i++)v[i]=0;v[j]=w[j];
            for(int h=j;h<M;h++){
                for(int i=h+1;i>j;i--)v[i]=(99*v[i]+v[i-1])/100;
                v[j]=99*v[j]/100;
            }
            w[j]=v[j];for(int i=j+1;i<=M;i++)w[i]+=v[i];
        }
        I T=0;for(int j=0;j<=M;j++)T+=mag(w[j]);
        emit("BANK ");num(M);emit(" ");num(T);
        if(M==7)for(int j=0;j<=M;j++){emit(" ");num(w[j]);}
        emit("\n");
    }
    stop(0);
}
