/* The sole dynamics here is the compiled four-spinor solver.
 * Input, output and UI use one reference mass, including when m varies.
 * All states are local to this run. No network or shared memory. */
"use strict";

const pulseGrid = Object.freeze({
  nx:51, ny:41, dz:0.1, ds:0.05, trace:256, end:257, half:16,
  binSteps:4096, mapSteps:1024
});
const allowed = [[.75,1.25],[0,1.35],[.25,.85],[0,.4]];

async function calculate(experiment, status){
  const {p,wasm,weights,quad}=experiment;
  function check(flag,s){ if(!flag) throw new Error(s); }
  check(p.length===4 && p.every((v,i)=>Number.isFinite(v) && v>=allowed[i][0] &&
          v<=allowed[i][1]),"Parameter outside the displayed ranges");
  const [m,A,tau,d]=p;
  const buf=Uint8Array.from(atob(wasm),v=>v.charCodeAt(0));
  const {instance} = await WebAssembly.instantiate(buf,{});
  const core=instance.exports;
  const G=pulseGrid, frames=G.end+1, cells=G.nx*G.ny;
  const args=new Float64Array(core.memory.buffer,core.parameters(),8);
  const obs=new Float64Array(core.memory.buffer,core.result(),6+G.trace+1);
  const field=new Float64Array(cells*2*frames);
  const limits=[0,0,0];
  check(weights.length===4 && weights.every(v=>v.length===9 &&
          v.reduce((a,b)=>a+b,0)===90 && v.every((n,i)=>n===v[8-i])) &&
          weights[0].every((v,i)=>v===weights[2][i] && v===weights[3][i]),
          "Invalid material list");
  check(quad.length===16, "Quadrature");
  let gram=0, spin=0, count=0;
  args.set([m,d,0,0,0,0,0,G.trace]);

  function mode(s,z,j){
    args[2]=A*(j-4); args[3]=s; args[4]=z;
    const code=core.solve();
    check(!code,"Propagation stopped at status "+code);
    count++;
    gram=Math.max(gram,obs[3]);
    spin=Math.max(spin,Math.abs(obs[1]-obs[2]));
  }

  function setup(n){
    check(core.schedule(tau,G.half,n)===0,"Time window");
  }

  setup(G.binSteps);
  function bin(scale){
    const bins=new Float64Array(2*frames), charges=new Float64Array(9);
    const off=new Float64Array(frames);
    for (let i=0; i<quad.length; i++){
      const [r,u]=quad[i];
      for(const [l,v] of quad){
        for(let j=0; j<9; j++){
          mode((.1+.05*r)*scale*scale,.1*l*scale,j);
          const a=weights[0][j], b=weights[1][j];
          charges[j]+=u*v*obs[0];
          for(let t=0; t<frames; t++){
            const contribution=u*v*obs[t===G.end ? 0 : 6+t];
            bins[2*t]   += a*contribution;
            bins[2*t+1] += b*contribution;
            // Every component is neutral under the zero generator.
            if(j===4) off[t]+=90*contribution;
          }
        }
      }
      status(scale===1?"Integrating comoving bin":"Integrating physical bin",
            Math.round((scale===1?0:22)+(i+1)*22/quad.length));
    }
    check(bins.every(x=>x>=0 && x<=90+1e-8),"Nonphysical detector mean");
    for(let j=0; j<2; j++){
      const test=charges.reduce((y,v,i)=>y+v*weights[j][i],0);
      check(Math.abs(test-bins[2*G.end+j])<1e-10,"Component sum");
    }
    check(off.every(x=>x>=0 && x<=90+1e-8) && Math.abs(off[G.end]-90*charges[4])<1e-10,
          "Field-off control");
    return {bins,charges,off};
  }
  const fixed=bin(1);
  const localScale=(1+d)/1.2;
  const physical=localScale===1?null:bin(localScale);
  const {bins,charges,off}=fixed;

  // Both distributions are even in z by paired charges. Do not fold the
  // q loop itself. The map is a separate mesh, never used to obtain the bin.
  setup(G.mapSteps);
  const pair=new Float64Array(frames*2);
  for(let iy=0; iy<G.ny; iy++){
    for(let iz=0; iz<G.nx; iz++){
      pair.fill(0);
      for(let j=0; j<9; j++){
        mode(G.ds*iy,G.dz*iz,j);
        const a=weights[0][j], b=weights[1][j];
        for(let t=0; t<frames; t++){
          const n=obs[t===G.end ? 0 : 6+t];
          pair[t*2]   += a*n;
          pair[t*2+1] += b*n;
        }
      }
      const index=iy*G.nx+iz;
      for(let t=0; t<frames; t++){
        const dst=2*(t*cells+index);
        const c=pair[t*2],i=pair[t*2+1];
        field[dst]=c; field[dst+1]=i;
        limits[0]=Math.max(limits[0],Math.abs(i-c));
        limits[1]=Math.max(limits[1],c);
        limits[2]=Math.max(limits[2],i);
      }
    }
    status("Evolving momentum grid",44+Math.round((iy+1)*56/G.ny));
  }
  check(count===9*(cells+(physical?2:1)*16*16) && gram<1e-9 && spin<1e-9,
        "Count or normalization");
  check(limits.every(Number.isFinite) && bins.every(x=>x>=0 && x<=90+1e-8),
        "Nonphysical result");
  if(p.every((x,i)=>x===[1,1,.5,.2][i])){
    check(Math.abs(off[G.end]-.14411301)<1e-7 &&
          Math.abs(bins[2*G.end]-7.28358882)<1e-7 &&
          Math.abs(bins[2*G.end+1]-9.04140135)<1e-7,
          "Reference bin disagreement");
  }
  return {field,bins,off,charges,physical,limits,G,p,gram,spin,count};
}

if(typeof WorkerGlobalScope!="undefined" && self instanceof WorkerGlobalScope){
  self.onmessage=async ev=>{
    try{
      const result=await calculate(ev.data,(step,percent)=>self.postMessage({step,percent}));
      self.postMessage({result},[result.field.buffer,result.bins.buffer,result.off.buffer,result.charges.buffer,
            ...(result.physical?Object.values(result.physical).map(a=>a.buffer):[])]);
    }catch(error){ self.postMessage({error:String(error)}); }
  };
}else if(typeof module!=="undefined" && module.exports){
  module.exports=calculate;
}
