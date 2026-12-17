/* Local integration test. Fresh headless browser, local release file only. */
const {pathToFileURL}=require("node:url");
const path=require("node:path");
const fs=require("node:fs");
const assert=require("node:assert/strict");
const pw=require(process.env.PULSE_TEST_DRIVER||'playwright-core');
const [input,out,quick]=process.argv.slice(2);
const output=file=>path.join(out,file);
const pause=ms=>new Promise(res=>setTimeout(res,ms));

async function verify(){
  fs.mkdirSync(out,{recursive:true});
  const browser=await pw.chromium.launch({executablePath:process.env.PULSE_TEST_BROWSER,
    headless:true, args:["--disable-gpu","--disable-sync","--disable-background-networking"]});
  try {
    const ctx=await browser.newContext({acceptDownloads:true,
      viewport:{width:1366,height:768},deviceScaleFactor:1,locale:"en-US",
      colorScheme:"light",reducedMotion:"reduce"});
    await ctx.setOffline(true);
    const page=await ctx.newPage();
    const errors=[],web=[];
    page.on("pageerror",error=>errors.push(error.message));
    page.on("console",m=>{if(m.type()==="error")errors.push(m.text());});
    page.on("request",r=>{if(/^https?:/i.test(r.url()))web.push(r.url());});
    page.setDefaultTimeout(30000);
    const outputOf=id=>page.locator("#"+id).textContent();
    const click=s=>page.locator(s).click();
    async function shot(name,width,height){
      await page.setViewportSize({width,height});await pause(200);
      await page.screenshot({path:output(name+".png"),fullPage:true,animations:"disabled"});
      const dims=await page.evaluate(()=>({
        page:[document.body.scrollWidth,document.body.scrollHeight],
        bad:[...document.querySelectorAll("button,label,output,p")].filter(e=>
            e.clientWidth>0 && e.scrollWidth>e.clientWidth+1).map(e=>e.id||e.textContent.slice(0,22)),
      }));
      console.log(name,dims);
      assert(dims.page[0]<=width+1);
      assert.deepEqual(dims.bad,[]);
    }
    async function settled(){
      await page.waitForFunction(()=>!document.querySelector("#run").hasAttribute("aria-busy"),
          null,{timeout:60000});
      const s=await outputOf("status");
      console.log(s, await outputOf("outC"),await outputOf("outI"));
      assert.match(s,/(21,123|23,427) modes/);
      assert.equal(await outputOf("error"),"");
    }
    await page.goto(pathToFileURL(path.resolve(input)).href);
    console.log(browser.version());
    await shot("standard",1366,768);
    await settled();
    assert.equal(await outputOf("diff"),"+1.7578");
    await click("#pairTest");
    assert.equal(await outputOf("ir"),(9.0414013471165/7.2835888211324).toFixed(5));
    assert((await outputOf("scope")).includes("inside"));
    assert.equal(await outputOf("i0"),"0.14411");
    assert.equal(await outputOf("mi"),"+0.89047");
    assert.match(await outputOf("decision"),/Within calibration/);
    await shot("pair",1366,768);
    for(let m of [-1,1]){
      await click("#errors button[data-v='"+m+"']");
      const test=(x,m)=>x*(1+m*.02)-51/49*(1-.02*m)*(1.073*7.2835888211324+.111*.14411301);
      for(const [id,x] of [["mi",9.0414013471165],["mc",7.2835888211324]]){
        const actual=Number((await outputOf(id)).replace("−","-"));
        assert(Math.abs(actual-test(x,m))<5.1e-6,[actual,test(x,m)]);
      }
      if(m<0)await shot("smallPair",320,700);
    }
    await click("#testChoice button[data-v='1']");
    assert(await page.locator("#two").isVisible());
    await shot("ratio",1366,768);

    await click("#closePair");
    await shot("desktop",1536,940);
    await shot("portrait",390,844);
    await shot("small",320,720);
    await shot("tablet",900,960);
    await shot("compact",1024,768);
    await click("#play");
    await page.waitForFunction(()=>document.querySelector("#time").valueAsNumber>99 &&
      document.querySelector("#time").valueAsNumber<160);
    await page.keyboard.press("Escape");
    await page.locator("#time").fill("128");
    await shot("pulse",1280,800);
    await click("#direction button[data-v='1']");
    assert.equal(await outputOf("diff"),"0.0000");
    await click("#final");
    assert.equal(await outputOf("outI"),"7.2836");
    await click("#layer button[data-v='2']");
    await shot("exchange",1280,800);
    await click("#help");
    await shot("read",1280,800);
    await page.keyboard.press("Escape");
    if(!quick){
      const downloaded=page.waitForEvent("download");
      await click("#download");
      const doc=await downloaded;
      const raw=fs.readFileSync(await doc.path(),"utf8").trim().split(/\r?\n/);
      assert.equal(raw.length,5690);
      assert.equal(raw[0],"m,A,tau,d,row,generator,eta_over_tau,z,s,C,I,I_minus_C,coordinates");
      const rows=raw.slice(1).map(z=>z.split(","));
      assert.equal(rows.filter(a=>a[4]==="bin").length,1548);
      assert.equal(rows.filter(a=>a[4]==="grid").length,4141);
      let Y=rows.filter(a=>a[4]==="bin" && a[6]==="out");
      assert.equal(Y.length,6);
      for(let j=0;j<3;j++){
        assert.equal(Y[j][12],"comoving");assert.equal(Y[j+3][12],"physical");
        assert.deepEqual(Y[j].slice(0,12),Y[j+3].slice(0,12));
      }
      assert.equal(Y[2][5],"off");
      assert(Math.abs(+Y[2][9]-.14411301)<1e-8 && Y[2][9]===Y[2][10]);
      assert.equal(Y[0][5],"X");
      assert.equal(Y[1][5],"Xprime");
      assert(Math.abs(+Y[0][9]-7.28358882)<1e-8 && Math.abs(+Y[0][10]-9.04140135)<1e-8);
      assert.equal(Y[0][9],Y[1][10]);
      for(const row of rows){
        assert.equal(row.length,13);
        assert.deepEqual(row.slice(0,4),["1",row[5]==="off"?"0":"1","0.5","0.2"]);
        const [c,i,g]=row.slice(9,12).map(Number);
        assert(i>=0 && i<=90 && c>=0 && c<=90 && i-c===g);
        if(row[5]==="Xprime")assert.equal(i,c);
        if(row[4]==="grid"){
          assert.equal(row[5],"Xprime");
          assert.equal(row[6],"out");
          assert(Math.abs(+row[7])<=5 && +row[8]>=0 && +row[8]<=2);
        }
      }
      assert.equal(new Set(rows.map(r=>r.slice(4,9).join(",")+r[12])).size,5689);
      console.log("download rows",raw.length-1);
      const input=(id,v)=>page.locator("#"+id).fill(v);
      await click("#direction button[data-v='0']");
      await input("mass","1.005");await input("amp",".99");
      await input("duration",".505");await input("depth",".205");
      await click("#run");await settled();
      assert.equal(await outputOf("outI"),"8.7690");
      await click("#windowMode button[data-v='1']");
      assert.equal(await outputOf("outI"),"8.7630");
      await click("#pairTest");
      assert.match(await outputOf("decision"),/0\.009/);
      assert.equal(await outputOf("coef"),"0.125");
      await shot("physical",1280,800);
      await click("#closePair");
      await click("#windowMode button[data-v='0']");
      assert.equal(await outputOf("outI"),"8.7690");
      await click("#restore");
      await settled();
      await click("#direction button[data-v='1']");
      await input("amp","0");
      assert.match(await outputOf("status"),/Changes pending/);
      assert.equal(await outputOf("outI"),"7.2836");
      await input("depth","0");
      await click("#run");
      await settled();
      assert.equal(await outputOf("outI"),"0.0000");
      await click("#pairTest");
      assert.equal(await outputOf("ir"),"—");
      assert.equal(await outputOf("mi"),"0.00000");
      assert.match(await outputOf("decision"),/Outside calibration/);
      await click("#closePair");
      await click("#direction button[data-v='0']");
      assert.equal(await outputOf("outC"),"0.0000");
      await input("mass","1.25");
      await input("depth","0.4");
      await input("duration","0.85");
      await input("amp","1.35");
      await click("#run");
      await settled();
      await shot("stress",1280,800);
      await click("#pairTest");
      assert.match(await outputOf("scope"),/Outside/);
      assert.match(await outputOf("decision"),/Outside calibration/);
      await click("#closePair");
      await click("#restore");
      await settled();
      assert.equal(await outputOf("diff"),"+1.7578");
    }
    assert.deepEqual(errors,[]);
    assert.deepEqual(web,[]);
    console.log("Offline interactions passed.");
  } finally {await browser.close();}
}
verify().catch(e=>{console.error(e);process.exitCode=1;});
