"""Adverse fixtures use no cloud credential and make no external network calls."""
from pathlib import Path
import os, sys, json, secrets, tempfile
from unittest.mock import patch
import bridge, vault, wire, provider as api
from vault import need,Failure

def run_unit():
    checks=[]
    def fail(name,call):
        try: call()
        except Failure:
            checks.append(name)
            return
        raise Failure("Accepted invalid fixture "+name)
    with tempfile.TemporaryDirectory() as tmp, patch.object(vault,"folder",return_value=Path(tmp)):
        a=secrets.token_urlsafe(32)
        b=secrets.token_urlsafe(32)
        vault.save(a)
        need(vault.get()==a and a.encode() not in vault.target().read_bytes(),"Windows storage")
        fail("implicit-replacement",lambda:vault.save(b))
        vault.save(b,replace=True)
        need(vault.get()==b,"replacement")
        enc=bytearray(vault.target().read_bytes());enc[-1]^=1
        fail("altered-credential",lambda:vault.protect(bytes(enc),decrypt=True))
        with patch.dict(os.environ,{"GEMINI_API_KEY":b,"GOOGLE_API_KEY":a}):
            need(a not in vault.clean_env().values() and b not in vault.clean_env().values(),"credential inheritance")
    auth="AQ."+secrets.token_urlsafe(192)+"=="
    for wrapped in [auth, "   "+auth+"\r\n", 'GEMINI_API_KEY="'+auth+'"', "x-goog-api-key: "+auth, "\ufeff"+auth]:
        need(vault.valid(wrapped)==auth,"input normalization failed")
    fail("clipboard-empty",lambda:vault.valid(""))
    fail("url",lambda:vault.valid("https://aistudio.google.com/api-keys"))
    fail("header-injection",lambda:vault.valid(auth+"\r\ninvalid: header"))
    fail("sensitive-text",lambda:api.plain(auth,900))
    checks+=["auth-token","wrapper","DPAPI","replace","child-env"]
    for size in (1,3,14,1023,1024):
        x=secrets.token_bytes(size)
        z=secrets.token_bytes(16)
        body=wire.body(z,1,0,size,0,x)
        p=wire.ipframe(body,1,from_guest=True)
        m=wire.unframe(p)
        wire.verify(m,z,1,0,size,0,x)
        for off,typ in [(0,"mac"),(22,"ip-checksum"),(40,"udp-checksum"),(-1,"data")]:
            bad=bytearray(p);bad[off]^=1
            fail(typ+"-"+str(size),lambda:wire.unframe(bad))
        fail("stale-"+str(size),lambda:wire.verify(m,secrets.token_bytes(16),1,0,size,0,x))
        fail("order-"+str(size),lambda:wire.verify(m,z,1,1,size,0,x))
        fail("substitute-"+str(size),lambda:wire.verify(m,z,1,0,size,0,x+b"!"))
    def content(s): return {"type":"model_output","content":[{"type":"text","text":s}]}
    valid={"model":api.MODEL,"status":"completed","steps":[{"type":"thought"},content("δ ≠ 0")],
           "usage":{"total_tokens":42,"raw":"must not appear"}}
    need(api.parse(valid)=="δ ≠ 0" and api.usage(valid)=={"total_tokens":42},"parse")
    for key,value in [("status","incomplete"),("model","other"),("steps",[{"type":"function_call"}]),
                      ("steps",[content("bad\x1b[0m")]),("steps",[content("X"*(api.MAX_ANSWER+1))])]:
        fail("provider-"+key,lambda:api.parse({**valid,key:value}))
    fail("key-pattern",lambda:api.plain("AIza"+"_"*35,100))
    fail("empty",lambda:api.plain("  ",10))
    fail("overspend",lambda:api.options("low",8193))
    with patch.object(api,"get",return_value=a),patch.object(api,"send",return_value=valid) as call,patch.object(api,"audit") as receipt:
        result,log=api.live("Arithmetic fixture","guest","low",512)
        need(result=="δ ≠ 0" and call.call_count==1 and call.call_args.args[1]=={
             "model":api.MODEL,"input":"Arithmetic fixture","generation_config":{"max_output_tokens":512,"thinking_level":"low"},"store":False},
             "wrong request")
        need(receipt.call_count==1 and all(x not in json.dumps(log) for x in (a,"Arithmetic fixture","must not appear")),"data in audit record")
        call.side_effect=Failure("provider down")
        fail("provider-offline",lambda:api.live("Synthetic","parent"))
        need(call.call_count==2,"an unauthorized retry was attempted")
    end="Research ended DONE: exit 0"
    record=end+" after 3 s; 278 frames given back\n"
    for i in range(len(record)):
        need(not bridge.progress(record[:i],end),"accepted a partial terminal line")
    need(bridge.progress(record,end),"missed a full terminal line")
    fail("bad-exit",lambda:bridge.progress(record.replace("DONE: exit 0","FAILED: exit 1"),end))
    checks.append("all-serial-splits")
    return checks+["single-exchange","plain-text","usage-only"]

def verify(work):
    checks=run_unit()
    print("Local checks passed",len(checks),flush=True)
    deny=lambda _: (_ for _ in ()).throw(Failure("Resolver called by a negative control"))
    for mode in ("grant","udp","nonce","crc"):
        _,rec=bridge.run(work,"Never call an external model",deny,adverse=mode)
        need(rec=={"rejected":mode,"model_calls":0},"wrong rejection")
        print(json.dumps(rec),flush=True)
    s="数学∫λ\n"
    def cut(n):
        k=n//len(s.encode())
        return s*k+"."*(n-len(s.encode())*k)
    msg,answer=cut(api.MAX_INPUT),cut(api.MAX_ANSWER)
    invocations=[]
    def echo(s):
        need(s==msg and not invocations,"unexpected invocation")
        invocations.append(1)
        return answer,dict(scope="test-only")
    got,log=bridge.run(work,msg,echo)
    need(got==answer and len(invocations)==1,"maximum-size exchange failed")
    need(log["ethernet"]["frames_from_guest"]==log["ethernet"]["frames_to_guest"]==81,"frame accounting")
    print(json.dumps(log),flush=True)
    print("Verified. All model responses were local fixtures.",flush=True)
