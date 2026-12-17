"use strict";
(()=>{
const $=s=>document.getElementById(s);
const sources=JSON.parse($("payload").textContent);
const controls=["mass","amp","duration","depth"].map($);
const home=[1,1,.5,.2], CENTRE=128, FIRST=96,LAST=160,OUT=257;
const labels=["I − C","C","I"];
const acolors=["#e5f9ff","#8ddae8","#4199bb","#205374","#102333",
               "#84433a","#d37842","#f5b961","#fff1b2"];
const bcolors=["#102333","#164460","#096783","#15959d","#40b8a8",
               "#95cf97","#d6e392","#ffe89e","#fffbdb"];
const rgb=arr=>arr.map(a=>[1,3,5].map(n=>parseInt(a.slice(n,n+2),16)));
const ramps=[rgb(acolors),rgb(bcolors)];
const view={data:sources.reference, frame:OUT, angle:0, layer:0, playing:0,
            runtime:null, last:null, URL:null, seq:0, rect:null, chart:null};
const pstrings=x=>[x[0],x[1],x[2],x[3]].map(a=>Number(a).toFixed(3));
const params=()=>controls.map(x=>Number(x.value));
const same=(a,b)=>a.every((v,i)=>v===b[i]);
const num=(x,k=4,sign=false)=>{
  let v=Math.abs(x)<.5*10**(-k)?0:x;
  return (v<0?"−":(sign && v>0)?"+":"")+Math.abs(v).toFixed(k);
};
const at=t=>t===OUT?"out":(t-CENTRE)/8;
const cleaned=x=>x.toLocaleString("en-US");
view.physical=false;
function choice(local=view.physical){return (local&&view.data.physical)||view.data;}
function setWindow(local){
  view.physical=!!local;
  mark("windowMode",Number(view.physical));
  render();
}
for(const el of $("windowMode").children)
  el.onclick=()=>setWindow(Number(el.dataset.v));
const outPair=t=>{
  const a=choice().bins;
  return [a[2*t],a[2*t+1-view.angle]];
};
const diff=(c,i)=>view.layer?(view.layer===1?c:i):i-c;
function context(el){
  const ratio=Math.max(1,Math.min(2.75,window.devicePixelRatio||1));
  const W=el.clientWidth,H=el.clientHeight;
  if(W===0 || H===0) return;
  const px=Math.round(W*ratio),py=Math.round(H*ratio);
  if(el.width!==px || el.height!==py){el.width=px;el.height=py;}
  const g=el.getContext("2d");
  g.setTransform(px/W,0,0,py/H,0,0);
  g.clearRect(0,0,W,H);
  g.textBaseline="middle";g.font=(W<470?"11":"13")+"px 'Segoe UI',system-ui,sans-serif";
  g.lineJoin="round";g.lineCap="round";
  return {g,W,H,ratio};
}
function line(g,x,y,a,b,ink,w=1){
  g.strokeStyle=ink;g.lineWidth=w;g.beginPath();
  g.moveTo(x,y);g.lineTo(a,b);g.stroke();
}
function label(g,x,y,t,color,align="center"){
  g.fillStyle=color;g.textAlign=align;g.fillText(t,x,y);
}
function tidy(m){
  if(m<1e-9)return 1;
  const e=10**Math.floor(Math.log10(m));
  return Math.ceil(m/(e*.25))*e*.25;
}
function ceiling(){
  const b=view.data.limits;
  // Both absolute layers share a scale, as do X and its swap. Keep it
  // fixed throughout playback and leave the difference scale symmetric.
  return tidy(view.layer?Math.max(b[1],b[2]):b[0]);
}
function pairAt(ix,iy,t=view.frame){
  const {G,field,preview}=view.data;
  const z=(preview?0:t*G.nx*G.ny)+iy*G.nx+ix;
  return [field[2*z], field[2*z+1-view.angle]];
}
const back=document.createElement("canvas");
function texture(width,height,max){
  const {G}=view.data, N=G.nx, M=G.ny;
  const W=Math.max(2,Math.min(2048,Math.round(width)));
  const H=Math.max(2,Math.min(900,Math.round(height)));
  if(back.width!==W || back.height!==H){back.width=W;back.height=H;}
  const c=back.getContext("2d",{alpha:false});
  const image=c.createImageData(W,H);
  const grad=ramps[view.layer?1:0];
  const palette=new Uint32Array(4097);
  const chan=new Uint8Array(palette.buffer);
  for(let k=0;k<=4096;k++){
    const u=k*(grad.length-1)/4096,i=Math.min(Math.floor(u),grad.length-2),v=u-i;
    for(let j=0;j<3;j++)chan[4*k+j]=Math.round((1-v)*grad[i][j]+v*grad[i+1][j]);
    chan[4*k+3]=255;
  }
  const flat=new Uint32Array(image.data.buffer);
  const grid=new Float64Array(N*M);
  for(let j=0;j<M;j++)for(let i=0;i<N;i++)grid[j*N+i]=diff(...pairAt(i,j));
  const rows=new Float64Array(W*M);
  for(let i=0;i<W;i++){
    const u=Math.abs(2*i/(W-1)-1)*(N-1);
    const a=Math.min(Math.floor(u),N-2),v=u-a;
    for(let j=0;j<M;j++)rows[j*W+i]=(1-v)*grid[j*N+a]+v*grid[j*N+a+1];
  }
  const m=view.layer?4096/max:2048/max,b=view.layer?0:2048;
  for(let j=0;j<H;j++){
    const u=(1-j/(H-1))*(M-1);
    const a=Math.min(Math.floor(u),M-2),v=u-a;
    for(let i=0;i<W;i++){
      const f=(1-v)*rows[a*W+i]+v*rows[(a+1)*W+i];
      flat[j*W+i]=palette[Math.min(4096,Math.max(0,Math.round(b+m*f)))];
    }
  }
  c.putImageData(image,0,0);return back;
}
function map(){
  const cn=context($("plane"));
  if(!cn)return;
  const {g,W,H,ratio}=cn;
  const small=W<470,left=small?43:61,top=14,bottom=H-(small?40:49),right=W-12;
  const w=right-left,h=bottom-top;
  const max=ceiling(),alpha="#c6d8dc";
  view.rect={left,w,h,bottom};
  const Y=y=>bottom-h*y/2,X=x=>left+w*(x+5)/10;
  g.drawImage(texture(w*ratio,h*ratio,max),left,top,w,h);
  for(let j=0;j<=4;j++){
    const y=Y(j/2);
    label(g,left-9,y,(j/2).toFixed(1),alpha,"right");
    line(g,left-4,y,left,y,alpha);
  }
  g.save();g.translate(small?7:12,(top+bottom)/2);g.rotate(-Math.PI/2);
  label(g,0,0,small?"s  =  p⊥² / m₀²":"Transverse   s  =  p⊥² / m₀²",alpha);
  g.restore();
  for(const i of (small?[-5,-3,-1,0,1,3,5]:[-5,-4,-3,-2,-1,0,1,2,3,4,5])){
    label(g,X(i),bottom+(small?13:15),num(i,0),alpha);
    line(g,X(i),bottom,X(i),bottom+4,alpha);
  }
  label(g,X(0),H-(small?6:9),"Longitudinal   z  =  p∥ / m₀",alpha);
  g.lineWidth=.8;g.strokeStyle="#d6eee74d";g.strokeRect(left,top,w,h);
  const l=view.physical?(1+view.data.p[3])/1.2:1;
  const cx=X(-.1*l),cy=Y(.15*l*l),dx=X(.1*l)-cx,dy=Y(.05*l*l)-cy;
  g.lineWidth=3.5;g.strokeStyle="#0c1a27c9";g.strokeRect(cx,cy,dx,dy);
  g.lineWidth=1.6;g.strokeStyle="white";g.strokeRect(cx,cy,dx,dy);
  $("plane").setAttribute("aria-label",labels[view.layer]+" occupation. Longitudinal momentum varies from −5 to 5. Transverse momentum squared varies from 0 to 2.");
  const concise=v=>v<.001?v.toExponential(1):Number(v.toPrecision(4)).toString();
  $("lowLabel").textContent=view.layer?"0":"−"+concise(max);
  $("highLabel").textContent=(view.layer?"":"+")+concise(max);
  $("scale").classList.toggle("mid",!view.layer);
  $("scale").style.background="linear-gradient(to right,"+(view.layer?bcolors:acolors).join(",")+")";
}
function hover(e){
  const tip=$("tip"),r=view.rect;
  if(!r || view.playing){tip.hidden=true;return;}
  const box=$("plane").getBoundingClientRect();
  const x=e.clientX-box.left,y=e.clientY-box.top;
  const f=(x-r.left)/r.w,k=(r.bottom-y)/r.h;
  if(f<0||f>1||k<0||k>1){tip.hidden=true;return;}
  const {G}=view.data;
  let i=Math.round((2*f-1)*(G.nx-1)),j=Math.round(k*(G.ny-1));
  const [c,b]=pairAt(Math.abs(i),j);
  tip.textContent="Nearest grid point\nz  "+num(i*G.dz,1)+"    s  "+num(j*G.ds,2)+
    "\nC  "+num(c)+"    I  "+num(b)+"\nI − C  "+num(b-c,5,true);
  tip.hidden=false;
  tip.style.left=Math.max(0,Math.min(box.width-tip.offsetWidth,x>box.width*.56?x-tip.offsetWidth-12:x+12))+"px";
  tip.style.top=Math.max(0,Math.min(box.height-tip.offsetHeight,y-tip.offsetHeight-16))+"px";
}
function profile(){
  const cn=context($("profile"));
  if(!cn)return;
  const {g,W,H}=cn,small=W<500;
  const left=small?33:42,right=W-15,bottom=H-(small?37:36),top=12;
  const ticks=4,w=right-left,h=bottom-top;
  const height=Math.max(...view.data.bins,...choice(true).bins);
  const step=height<1e-7 ? .25:height/4;
  const base=10**Math.floor(Math.log10(step));
  const unit=[1,1.5,2,2.5,3,4,5,6,8,10].find(v=>v*base>=step)*base;
  const max=4*unit;
  const X=t=>left+(t-FIRST)/(LAST-FIRST)*w;
  const Y=v=>bottom-v/max*h;
  view.chart={left,right};
  const ink="#526269";
  for(let i=0;i<=ticks;i++){
    const u=i*max/ticks;
    line(g,left,Y(u),right,Y(u),"#ccd6d0");
    label(g,left-7,Y(u),u>0 && u<.001?u.toExponential(1):Number(u.toPrecision(3)).toString(),ink,"right");
  }
  for(let i=0;i<=8;i+=small?2:1){
    const t=FIRST+i*8;
    label(g,X(t),bottom+12,num(i-4,0),ink);
  }
  label(g,X(CENTRE),H-8,"Conformal time   η / τ",ink);
  g.save();g.setLineDash([2,3]);
  line(g,X(CENTRE),top,X(CENTRE),bottom,"#aabbb7");
  g.restore();
  for(let t=0;t<2;t++){
    g.save();g.beginPath();
    for(let i=FIRST;i<=LAST;i++){
      const v=outPair(i)[t];
      if(i===FIRST)g.moveTo(X(i),Y(v));
      else g.lineTo(X(i),Y(v));
    }
    g.strokeStyle=t?"#b23f20":"#006d72";g.lineWidth=t?2:2.5;
    if(t)g.setLineDash([6,5]);
    g.stroke();g.restore();
  }
  if(view.frame!==OUT){
    const v=X(view.frame);
    line(g,v,top,v,bottom,"#263e49",1.2);
    const pair=outPair(view.frame);
    pair.forEach((u,j)=>{
      g.fillStyle=j?"#b23f20":"#006d72";
      g.beginPath();g.arc(v,Y(u),j?3.7:4.6,0,2*Math.PI);
      g.fill();g.strokeStyle="#fff";g.lineWidth=1.3;g.stroke();
    });
  }
}
function render(){
  const out=view.frame===OUT;
  const [c,i]=outPair(view.frame);
  const mode=view.physical?"physical":"comoving";
  $("seriesLabel").textContent="Fixed "+mode+" bin · Instantaneous energy basis";
  $("kind").textContent=(out?"Outgoing":"Instantaneous")+" occupation  ·  "+(view.angle?"X′":"X");
  $("resultTitle").textContent=out?"Outgoing bin mean":"Instantaneous bin mean";
  $("outC").textContent=num(c);$("outI").textContent=num(i);$("diff").textContent=num(i-c,4,true);
  $("time").value=out?LAST:view.frame;
  $("time").setAttribute("aria-valuetext",out?"Out state":num(at(view.frame),3));
  $("clock").textContent=out?"Out":num(at(view.frame),3,true);
  $("tip").hidden=true;
  $("final").disabled=out;
  map();profile();
}
function stop(){
  if(view.playing)clearInterval(view.playing);
  view.playing=0;
  $("play").setAttribute("aria-label","Play the pulse");
  $("play").querySelector("path").setAttribute("d","M4 2l10 6-10 6z");
}
function to(t){
  if(t!==OUT && view.data.preview)return;
  stop();view.frame=t;render();
}
$("play").onclick=()=>{
  if(view.playing){stop();return;}
  if(view.frame>=LAST)view.frame=FIRST;
  $("play").setAttribute("aria-label","Pause");
  $("play").querySelector("path").setAttribute("d","M3 2h4v12H3zM10 2h4v12h-4z");
  render();
  view.playing=setInterval(()=>{
    if(view.frame>=LAST)to(OUT);
    else{view.frame++;render();}
  },105);
};
$("final").onclick=()=>to(OUT);
$("time").oninput=e=>to(Number(e.target.value));
function seek(e){
  if(view.data.preview)return;
  const {left,right}=view.chart,x=e.clientX-$("profile").getBoundingClientRect().left;
  to(Math.round(FIRST+(LAST-FIRST)*Math.max(0,Math.min(1,(x-left)/(right-left)))));
}
$("profile").onpointerdown=e=>{e.currentTarget.setPointerCapture(e.pointerId);seek(e);};
$("profile").onpointermove=e=>{if(e.currentTarget.hasPointerCapture(e.pointerId))seek(e);};
$("plane").onpointermove=hover;
$("plane").onpointerdown=hover;
$("plane").onpointerleave=()=>{$("tip").hidden=true;};

function select(box,v){
  for(const el of $(box).children)el.setAttribute("aria-pressed",String(Number(el.dataset.v)===v));
  if(box==="direction"){
    view.angle=v;
    $("generator").textContent=v?"X′ = diag(1, 1, 0, −3, 1)":"X = diag(1, 1, 1, −3, 0)";
  }else view.layer=v;
}
for (let k of ["layer","direction"])for(const el of $(k).children){
  el.onclick=()=>{select(k,Number(el.dataset.v));render();};
}

function info(){
  const d=view.data,p=pstrings(d.p);
  const detail="Displayed run with m/m₀ = "+p[0]+", A/m₀ = "+p[1]+", τm₀ = "+p[2]+" and d = "+p[3]+". ";
  $("numbers").textContent=detail+(d.preview?
    "Precomputed outgoing grid and mean history. Playback becomes available after the first solve.":
    cleaned(d.count)+" signed modes evolved. Largest sampled Gram error "+
    d.gram.toExponential(3)+". Largest final spin difference "+d.spin.toExponential(3)+".");
}
function update(){
  for(const el of controls){
    const lbl=el.previousElementSibling.querySelector("output");
    lbl.textContent=Number(el.value).toFixed(3);
  }
  const pending=!!view.runtime;
  const changed=!same(params(),view.data.p);
  const active=pending && same(view.last,params());
  $("play").disabled=$("time").disabled=!!view.data.preview;
  $("run").disabled=active;
  $("run").textContent=pending?(active?"Computing…":"Restart with changes"):"Run simulation";
  $("status").classList.toggle("changed",changed&&!active);
  $("status").textContent=changed&&!active?
    "Changes pending. Plots show the last result.":
    pending?(view.data.preview?"Reference visible · ":"Last result · ")+view.message:
    view.data.preview?"Reference snapshot":cleaned(view.data.count)+" modes evolved locally";
  info();
}
function finish(){
  if(view.runtime)view.runtime.terminate();
  if(view.URL)URL.revokeObjectURL(view.URL);
  view.runtime=null;view.URL=null;
  document.querySelector(".progress>div").style.width="0";
  $("run").removeAttribute("aria-busy");
}
function start(p){
  stop();finish();const ticket=++view.seq;
  $("error").hidden=true;
  const fail=msg=>{
    if(ticket!==view.seq)return;
    finish();update();$("error").textContent=msg+" Display unchanged.";$("error").hidden=false;
  };
  try{
    view.URL=URL.createObjectURL(new Blob([$("worker").textContent],{type:"text/javascript"}));
    view.runtime=new Worker(view.URL);
    view.last=p;view.message="Starting";
    view.runtime.onerror=e=>fail(e.message||"Cannot launch local solver.");
    view.runtime.onmessage=e=>{
      if(ticket!==view.seq)return;
      const data=e.data;
      if(data.error){fail(data.error);return;}
      if(data.result){
        const d=data.result;
        if(!same(d.p,p)){fail("Response parameters differ.");return;}
        if(same(p,home)){
          const snapshot=sources.reference;
          let err=0;
          for(let j=0;j<snapshot.off.length;j++)err=Math.max(err,Math.abs(d.off[j]-snapshot.off[j]));
          const end=d.field.length-snapshot.field.length;
          for(let j=0;j<snapshot.bins.length;j++)err=Math.max(err,Math.abs(d.bins[j]-snapshot.bins[j]));
          for(let j=0;j<snapshot.field.length;j++)err=Math.max(err,Math.abs(d.field[j+end]-snapshot.field[j]));
          if(!(err<1.e-8)){fail("Browser and native reference disagree.");return;}
        }
        finish();view.data=d;view.frame=OUT;stop();update();render();
        if($("pair").open)updatePair();
        return;
      }
      view.message=data.step+" "+data.percent+"%";
      document.querySelector(".progress>div").style.width=data.percent+"%";
      update();
    };
    $("run").setAttribute("aria-busy","true");
    update();
    view.runtime.postMessage({p,quad:sources.quad,weights:sources.weights,wasm:sources.wasm});
  }catch(e){fail(String(e));}
}
for(const el of controls)el.oninput=update;
$("sliders").onsubmit=e=>{e.preventDefault();start(params());};
$("restore").onclick=()=>{
  controls.forEach((el,i)=>el.value=home[i]);
  view.physical=false;mark("windowMode",0);
  select("layer",0);select("direction",0);to(OUT);
  if(view.runtime||view.data.preview||!same(home,view.data.p))start(home);
  else update();
};
$("download").onclick=()=>{
  const d=view.data;
  const head=["m","A","tau","d","row","generator","eta_over_tau","z","s","C","I","I_minus_C","coordinates"].join(",");
  const table=[head];
  function add(type,t,z,s,angle,c,i,coord="comoving"){
    const j=angle===1?c:i;
    table.push([...d.p,type,angle===1?"Xprime":"X",at(t),z,s,c,j,j-c,coord].join(","));
  }
  for(const local of [false,true]){
    const r=choice(local),coord=local?"physical":"comoving";
    for(let angle=0;angle<=1;angle++)
      for(let t=0;t<=OUT;t++)add("bin",t,"","",angle,r.bins[t*2],r.bins[t*2+1],coord);
    for(let t=0;t<=OUT;t++)
      table.push([d.p[0],0,d.p[2],d.p[3],"bin","off",at(t),"","",r.off[t],r.off[t],0,coord].join(","));
  }
  for(let i=0;i<d.G.ny;i++)for(let j=1-d.G.nx;j<d.G.nx;j++){
    add("grid",view.frame,(j*d.G.dz).toFixed(1),(i*d.G.ds).toFixed(2),view.angle,
        ...pairAt(Math.abs(j),i));
  }
  const url=URL.createObjectURL(new Blob([table.join("\r\n")+"\r\n"],{type:"text/csv"}));
  const a=document.createElement("a");
  a.href=url;a.download="dirac-"+(view.angle?"swap":"X")+"-"+at(view.frame)+".csv";
  document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),15000);
};
sources.weights.forEach((v,i)=>{
  const tr=document.createElement("tr");
  for(const [k,t] of [["th",["C on X","I on X","C on X′","I on X′"][i]],
                       ...v.slice(4).map((x,j)=>["td",j?2*x:x])]){
    const cell=document.createElement(k);cell.textContent=t;
    if(k==="th")cell.scope="row";tr.appendChild(cell);
  }
  $("table").appendChild(tr);
});
function mark(box,v){
  for(const el of $(box).children)
    el.setAttribute("aria-pressed",String(Number(el.dataset.v)===v));
}
function choose(n){
  mark("testChoice",n);
  $("two").hidden=n!==1;
  $("three").hidden=n!==0;
}
function calibrated(p){
  return p.every((v,j)=>Math.abs(v-home[j])<=[.005,.01,.005,.005][j]+1e-14);
}
function showMargin(change){
  view.change=change;
  mark("errors",change);
  const f=change*.02, t=choice(), c=t.bins[2*OUT], i=t.bins[2*OUT+1];
  const c1=c*(1+f),i1=i*(1+f),s=c*(1-f),z=t.off[OUT]*(1-f);
  const beta=view.physical ? .125 : .111;
  $("coef").textContent=beta.toFixed(3);
  $("frameUsed").textContent=view.physical?"Fixed physical bin":"Fixed comoving bin";
  const ceiling=(51/49)*(1.073*s+beta*z);
  for(const [id,value] of Object.entries({c1,i1,c2:s,i2:s,c0:z,i0:z,mc:c1-ceiling,mi:i1-ceiling}))
    $(id).textContent=num(value,5,id[0]==="m");
  $("err1").textContent=num(100*f,0,true)+"%";
  $("err2").textContent=$("err0").textContent=num(-100*f,0,true)+"%";
  $("decision").textContent=calibrated(view.data.p)?
    "Within calibration. I violates the bound and C satisfies it. The margin for I stays above "+(view.physical?"0.009":"0.023")+" per unit gain even with independent changes between shots in the stated ranges.":
    "Outside calibration. These figures illustrate the formula only. No exclusion follows.";
}
for(const el of $("testChoice").children)el.onclick=()=>choose(Number(el.dataset.v));
for(const el of $("errors").children)el.onclick=()=>showMargin(Number(el.dataset.v));
function updatePair(){
  showMargin(view.change);
  const data=view.data,p=data.p;
  const c=choice().bins[OUT*2],i=choice().bins[OUT*2+1];
  const ok=c>1e-9;
  for(const [j,v] of Object.entries({cx:c,cs:c,ix:i,is:c}))$(j).textContent=num(v,5);
  $("cr").textContent=ok?"1.00000":"—";
  $("ir").textContent=ok?num(i/c,5):"—";
  $("bandTable").hidden=!ok;
  if(ok){
    for(const [j,v] of Object.entries({cl:49/51,ch:51/49,il:49*i/(51*c),ih:51*i/(49*c)}))
      $(j).textContent=num(v,5);
  }
  const [m,A,tau,d]=pstrings(p);
  $("pairParams").textContent=(view.physical?"Fixed physical bin. ":"Fixed comoving bin. ")+"Displayed m/m₀ = "+m+", A/m₀ = "+A+", τm₀ = "+tau+" and d = "+d+".";
  const certified=calibrated(p);
  $("scope").textContent=!ok?"The denominator is numerically negligible. A ratio is not reported.":
    certified?"These settings are inside the checked region. Only I exceeds 10/9 in this two-list test.":
    "Outside the checked region. "+(i/c*49/51>10/9?
        "The rule still separates the displayed predictions at this single calibration.":
        "The rule fails to separate the displayed predictions at this error allowance.");
}
function showPair(){
  stop();choose(0);view.change=0;updatePair();
  $("pair").showModal(); $("pair").scrollTop=0;
}
$("closePair").onclick=()=>$("pair").close();
$("pairTest").onclick=showPair;
function about(bottom){
  stop();$("about").showModal();
  if(bottom){
    $("checks").focus({preventScroll:true});$("about").scrollTop=$("about").scrollHeight;
  }else $("about").scrollTop=0;
}
$("help").onclick=()=>about(false);
$("inspect").onclick=()=>about(true);
$("close").onclick=()=>$("about").close();
window.addEventListener("resize",render);
document.addEventListener("visibilitychange",()=>{if(document.hidden)stop();});
document.addEventListener("keydown",e=>{
  if(e.key==="Escape")stop();
});
render();update();start(home);
})();
