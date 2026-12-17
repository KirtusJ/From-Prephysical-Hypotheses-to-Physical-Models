/* Test the delivered solver in Node. No DOM, network or external library. */
"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const crypto=require("node:crypto");
const root=path.resolve(__dirname,"..");
const calculate=require(path.join(root,"web","solve.js"));
const ui=fs.readFileSync(path.join(root,"DiracSpectrum.html"),"utf8");
const data=JSON.parse(ui.match(/<script type="application\/json" id="payload">(.*?)<\/script>/s)[1]);
for(const k of ["lab.js","solve.js","lab.css"]){
  const contents=fs.readFileSync(path.join(root,"web",k),"utf8").replaceAll("\r\n","\n");
  assert(ui.replaceAll("\r\n","\n").includes(contents),k);
}
const wasm=Buffer.from(data.wasm,"base64");
const module0=new WebAssembly.Module(wasm);
assert.equal(WebAssembly.Module.imports(module0).length,0);
console.log("standalone WebAssembly SHA-256",crypto.createHash("sha256").update(wasm).digest("hex"));

// Out-projector comparison on every displayed node. This expression is not
// available inside the worker.
function occupation(z,s,q,p){
  const [m,A,tau,d]=p,h=q*A,k=Math.PI*tau;
  const x=Math.hypot(Math.sqrt(s),z+2*h,m*(1-d));
  const y=Math.hypot(Math.sqrt(s),z,m*(1+d));
  const r=Math.hypot(h,d*m);
  return (Math.cosh(2*k*r)-Math.cosh(k*(x-y)))/(2*Math.sinh(k*x)*Math.sinh(k*y));
}
const c=[6,4,12,12,22,12,12,4,6];
const i=[6,5,6,27,2,27,6,5,6];
assert.deepEqual(data.weights,[c,i,c,c]);

function totals(z,s,p){
  const values=c.map((_,j)=>occupation(z,s,j-4,p));
  return [c,i].map(line=>line.reduce((y,n,j)=>y+n*values[j],0));
}
const nominal=[1,1,.5,.2];
async function study(p,main){
  const r=await calculate({...data,p},()=>{});
  const {field,limits,G,bins}=r;
  const n=G.nx*G.ny;
  let err=0,control=0,midpoint=0,gridInf=0;
  const pos=(a,b,k)=>field[2*(n*G.end+b*G.nx+a)+k];
  for(let a=0;a<G.nx;a++){
    for(let b=0;b<G.ny;b++){
      const target=totals(a*.1,b*.05,p);
      for(let k=0;k<2;k++){
        err=Math.max(err,Math.abs(target[k]-pos(a,b,k)));
        if(main)control=Math.max(control,
          Math.abs(data.reference.field[2*(a+G.nx*b)+k]-pos(a,b,k)));
      }
      if(a+1<G.nx && b+1<G.ny){
        const check=totals((a+.5)*.1,(b+.5)*.05,p);
        for(let k=0;k<2;k++){
          const avg=(pos(a,b,k)+pos(a+1,b,k)+pos(a,b+1,k)+pos(a+1,b+1,k))/4;
          midpoint=Math.max(midpoint,Math.abs(avg-check[k]));
        }
      }
    }
  }
  const independently=[0,0];
  let off=0;
  for(const [x,u] of data.quad) for(const [z,v] of data.quad){
    off+=90*u*v*occupation(.1*z,.1+.05*x,0,p);
    const t=totals(.1*z,.1+.05*x,p);
    for(let j=0;j<2;j++)independently[j]+=u*v*t[j];
  }
  for(let j=0;j<2;j++)gridInf=Math.max(gridInf,Math.abs(independently[j]-bins[2*G.end+j]));
  gridInf=Math.max(gridInf,Math.abs(off-r.off[G.end]));
  assert.equal(r.off.length,G.end+1);
  if(p[1]===0)for(let j=0;j<r.off.length;j++)
    assert(Math.abs(r.off[j]-bins[2*j])<1e-10);
  if(main)for(let j=0;j<r.off.length;j++)
    control=Math.max(control,Math.abs(r.off[j]-data.reference.off[j]));
  if(main)for(let j=0;j<bins.length;j++)
    control=Math.max(control,Math.abs(bins[j]-data.reference.bins[j]));
  console.log("settings",p,"map",err,"bin",gridInf,"midpoints",midpoint,"native",main?control:"n/a");
  assert(err<.00002 && gridInf<1.e-7 && control<1.e-8);
  assert(r.count===21123 && r.gram<1e-9 && r.spin<1e-9 && limits.every(u=>u>=0));
  if(p[1]===0)assert(limits[0]<1e-10);
  if(p[1]===0 && p[3]===0)assert(Math.max(...bins)<1e-19);
}
(async()=>{
  for(const p of [nominal,[.75,1.35,.85,.4],[1.25,1.35,.25,0],[1,0,.5,.2],[1,0,.5,0]]){
    await study(p,p===nominal);
  }
  await assert.rejects(calculate({...data,p:[1,4,.5,.2]},()=>{}),/Parameter outside/);
  console.log("checked five scientific cases and invalid input");
})().catch(e=>{console.error(e);process.exitCode=1;});
