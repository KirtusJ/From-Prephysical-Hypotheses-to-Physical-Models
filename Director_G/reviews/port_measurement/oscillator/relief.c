/* Signed probability relief. Native reconstruction on a 512 x 512 mesh.
   Fixed point in the guest. Full 3840 x 2160 canvas in four viewports. */
typedef struct {int elev;Pixel rgb;} Sample;
static Sample mesh[N*N];
static int cut(int a,int lo,int hi){return a<lo?lo:a>hi?hi:a;}
static int ab(int a){return a<0?-a:a;}
static Pixel mix(Pixel a,Pixel b,int t){
  unsigned u=256-t;
  return ((((a&0xff00ff)*u+(b&0xff00ff)*t)>>8)&0xff00ff)|
    ((((a&0xff00)*u+(b&0xff00)*t)>>8)&0xff00);
}
static Pixel tint(Pixel p,int l){
  return (cut(((p>>16)*l)>>8,0,255)<<16)|
     (cut((((p>>8)&255)*l)>>8,0,255)<<8)|cut(((p&255)*l)>>8,0,255);
}
static void surface(int frame){
 I sum=0,zsum=0;
 for(int k=0;k<N*N;k++){
    Z a=wave[k],b=wave[N*N-1-k];
    I s=mass(a)+mass(b),z=2*((I)a.r*b.r+(I)a.i*b.i);
    sum+=s;zsum+=z;
    int v=cut((s+268435456)>>29,0,100000);
    int h=heights[v];
    int sign=s?cut(128+(128*z)/s,0,256):128;
    mesh[k]=(Sample){h,colors[sign]};
 }
 emit("FIELD ");num(frame);emit(" ");num(sum);emit(" ");num(zsum);emit("\n");
 for(int k=2*N+2;k<N*N-2*N-2;k++){
    int h=mesh[k].elev;
    if(!h)continue;
    int dx=cut((mesh[k+2].elev-mesh[k-2].elev)/2,-96,96);
    int dy=cut((mesh[k+2*N].elev-mesh[k-2*N].elev)/2,-96,96);
    int light=lights[(dy+96)*193+dx+96];
    Pixel lit=tint(mesh[k].rgb,light);

    mesh[k].rgb=lit;
 }
}
static void raster(void){
  for(int j=0;j<1080;j++)fill(0,j,1920,1,sky[oy+j]);
  for(int i=0;i<N-1;i++){
    int col=132+i*7-ox;
    if(col>=1920||col+6<0)continue;
    int vx=col+ox-1920;
    for(int sub=0;sub<7;sub++){
       int x=col+sub;if(x<0||x>=1920)continue;
       int u=(sub*256+3)/7;
       int offset=635-oy+(vx+sub)/30;
       int gx=ab(vx+sub)%320;
       int band=gx<=1||gx>=319?126:gx%80==0?44:0;
       int last=0,exists=0;
       Pixel prior=0;
       for(int j=0;j<N;j++){
          int idx=j*N+i;
          Sample a=mesh[idx],b=mesh[idx+1];
          int h=(a.elev*(256-u)+b.elev*u+128)>>8;
          int base=offset+(j*5)/2;
          int y=base-h;
          int gy=ab(7*(2*j-511))%640;
          int line=gy<7||gy>=633?124:(gy%160<7?47:0);
          int fade=cut(256-ab(2*j-511)/2,0,256);
          fade=fade*(1792-ab(vx+sub))/1792;
          int strength=(band>line?band:line)*fade/256;
          Pixel floor=mix(sky[cut(base+oy,0,2159)],0x41667e,cut(strength+fade/4,0,256));
          Pixel c=floor;
          if(h){
             Pixel body=mix(a.rgb,b.rgb,u);
             body=mix(body,0xf1fafc,strength/3);
             c=mix(floor,body,cut(h*3,0,256));
          }
          /* Traverse from far to near. Only front-facing spans cover earlier rays. */
          if(exists && last<=y && y>=0 && last<1080){
             int length=y-last;
             if(!length)buf[y*width+x]=c;
             else for(int row=last<0?0:last;row<=y&&row<1080;row++){
               buf[row*width+x]=mix(prior,c,((row-last)*256)/length);
             }
          }
          last=y;prior=c;exists=1;
       }
    }
  }
}
void draw(void){
  start(1920,1080);scale=2;
  I kb=sc(2,(I)"/dev/kbd",0x800,0,0,0,0);
  if(kb<0)stop(6);
  const Z *all=(const Z*)(fields+N*NX);
  for(int k=0;k<FRAMES;k++){
     int frame=which[k];
     synth(all+k*NX*NY);
     surface(frame);
     for(int j=0;j<4;j++){
       ox=1920*(j%2);oy=1080*(j/2);
       raster();labels();stamp(frame);
       flip(frame*4+j,kb);
     }
  }
  stop(0);
}
