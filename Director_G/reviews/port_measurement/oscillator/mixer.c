/* Freestanding PCP-OS Runge series for the constant resonant generator.
   The source and mixer tables come from mixer_input.py. */
static I hist[97][38], nx[97], nb[97], realpart[38][76], imagpart[38][76];
static I quant(I x){return (x+(1L<<17))>>18;}
static void step(I *v, int E, int n){
    I a[40],b[40],*s=a,*d=b,*tmp;
    for(int k=0;k<n;k++)s[k]=v[k];
    for(int j=1;j<=14;j++){
        int any=0;
        for(int k=0;k<n;k++){
            I l=k?mix[E][k-1]*s[k-1]:0;
            I r=k+1<n?mix[E][k]*s[k+1]:0;
            d[k]=((l-r+(1L<<22))>>23)/j;
            any|=d[k]!=0;v[k]+=d[k];
        }
        if(!any)break;
        tmp=s;s=d;d=tmp;
    }
}
static void chain(int E,int y,int part){
    int n=1+E/2;
    I v[40];int used=0;
    for(int k=0;k<n;k++){
        int t=E/2-k,i=2*k+E%2;
        I z=0;
        if(t<=4 && i<68){
            I r=psi[i][2*y],u=psi[i][2*y+1];
            z=part?(u*hr[t]+r*hi[t]):(r*hr[t]-u*hi[t]);
            z=(z*factor+(1L<<18))>>19;
        }
        v[k]=z;used|=z!=0;
    }
    if(!used)return;
    for(int frame=0;frame<=96;frame++){
        if(frame){step(v,E,n);step(v,E,n);}
        for(int k=0;k<n;k++){
            int t=E/2-k,i=2*k+E%2;
            I u=(v[k]+(1L<<14))>>15;
            I p=u*u;
            hist[frame][t]+=p;nx[frame]+=i*p;nb[frame]+=t*p;
        }
    }
    for(int k=0;k<n;k++){
        int t=E/2-k,i=2*k+E%2;
        if(part)imagpart[t][i]=quant(v[k]);else realpart[t][i]=quant(v[k]);
    }
}
void draw(void){
    I A=0,B=0;
    for(int y=0;y<48;y++){
        for(int E=0;E<76;E++)for(int p=0;p<2;p++)chain(E,y,p);
        for(int t=0;t<38;t++){
            I *r=realpart[t],*u=imagpart[t];
            for(int i=0;i<76-2*t;i++){
                B+=(r[i]*r[i]+u[i]*u[i])*resp[i]*(((y+i)%2)?-1:1);
                for(int j=i+1;j<76-2*t;j+=2)
                    A+=2*signop[i][j]*(u[i]*r[j]-r[i]*u[j]);
                r[i]=u[i]=0;
            }
        }
    }
    for(int j=0;j<=96;j++){
        emit("OCC ");num(j);emit(" ");num(nx[j]);emit(" ");num(nb[j]);
        for(int t=0;t<38;t++){emit(" ");num(hist[j][t]);}
        emit("\n");
    }
    emit("READ ");num(A);emit(" ");num(B);emit("\n");stop(0);
}
