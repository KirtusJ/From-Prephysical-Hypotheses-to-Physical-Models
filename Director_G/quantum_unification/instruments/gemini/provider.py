"""A single authenticated Gemini HTTPS exchange, no redirects, tools or retries."""
import http.client, json, ssl, re, sys, time, os, socket, datetime, unicodedata
from pathlib import Path
from vault import get,valid,need,Failure,folder

ORIGIN="generativelanguage.googleapis.com"
MODEL="gemini-4-neon"
REVISION="2026-05-20"
MAX_INPUT=16384
MAX_ANSWER=32768
MAX_TOKENS=8192
CAP=2*1024*1024

def plain(s,limit):
    need(isinstance(s,str) and s.strip() and len(s.encode("utf-8"))<=limit,"Text outside the allowed byte range")
    need(all(c in "\n\t\r" or unicodedata.category(c) not in ("Cc","Cs")
             and ord(c) not in range(0x202a,0x202f) and ord(c) not in range(0x2066,0x206a) for c in s),
         "Rejected control sequence in text")
    need(not re.search(r"AIza[A-Za-z0-9_-]{30,}|AQ\.[^\s]{15,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:x-goog-api-key|GEMINI_API_KEY)\s*[:=]\s*\S{12,}",s,re.I),
         "Credential-like content blocked")
    return s

def problem(code):
    return {400:"API rejected request or credential",401:"Authentication required",
            403:"API access refused. Check key restrictions and billing",
            404:"Model or API operation unavailable",429:"Rate limit or quota reached",
            500:"Provider error",503:"Service unavailable",504:"Provider timed out"}.get(code,"Unexpected HTTP status")

def send(key,body=None):
    # Only allow the model catalog and the pinned text operation.
    key=valid(key)
    hdr={"x-goog-api-key":key,"Accept":"application/json","User-Agent":"PCPOS-GeminiResearch/1"}
    if body is None:
        method,path,encoded="GET","/v1beta/models?pageSize=1000",None
    else:
        hdr.update({"Api-Revision":REVISION,"Content-Type":"application/json"})
        method,path="POST","/v1beta/interactions"
        encoded=json.dumps(body,ensure_ascii=False,separators=(",",":")).encode("utf8")
        need(key.encode("ascii") not in encoded,"Credential in request refused")
    need(not os.environ.get("SSLKEYLOGFILE"),"Disable TLS key logging before live use")
    ctx=ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.load_default_certs()
    conn=http.client.HTTPSConnection(ORIGIN,timeout=min(360,90+body["generation_config"]["max_output_tokens"]//24) if body else 20,context=ctx)
    try:
        conn.request(method,path,body=encoded,headers=hdr)
        reply=conn.getresponse()
        if reply.status!=200:
            raise Failure(f"HTTP {reply.status}. "+problem(reply.status))
        raw=reply.read(CAP+1)
        need(len(raw)<=CAP and key.encode("ascii") not in raw,"Oversize or sensitive response blocked")
        value=json.loads(raw)
        need(isinstance(value,dict),"Invalid provider document")
        return value
    except (http.client.HTTPException,OSError,ValueError,RecursionError):
        raise Failure("Gemini transport or JSON failed. Check connectivity. No automatic retry.") from None
    finally:
        conn.close()

def catalog(key):
    items=send(key).get("models",[])
    need(isinstance(items,list) and items,"Model catalog unavailable")
    return sorted(set(i["name"][7:] for i in items if isinstance(i,dict)
                     and re.fullmatch(r"models/gemini-[a-z0-9.:-]+",str(i.get("name","")))))

def options(level,limit):
    need(level in ("low","medium","high") and type(limit) is int and 128<=limit<=MAX_TOKENS,
         "Unsupported reasoning level or output limit")
    return dict(max_output_tokens=limit,thinking_level=level)

def parse(res):
    if res.get("status")!="completed":
        tally=usage(res)
        if res.get("status")=="incomplete" and tally.get("total_thought_tokens",0)>0 and not tally.get("total_output_tokens",0):
            raise Failure("Gemini reported reasoning tokens but no completed answer. Lower the reasoning level or raise the token limit. No retry.")
        raise Failure("Gemini did not complete the interaction. No partial answer accepted.")
    need(res.get("model")==MODEL,"Provider model differed from request")
    steps=res.get("steps",[])
    need(isinstance(steps,list) and steps,"Missing model output")
    text=[]
    for s in steps:
        need(isinstance(s,dict) and s.get("type") in {"thought","model_output"},"Unexpected response step")
        if s["type"]!="model_output": continue
        for block in s.get("content",[]):
            need(isinstance(block,dict) and block.get("type")=="text" and isinstance(block.get("text"),str),
                 "Only plain text responses supported")
            text.append(block["text"])
    return plain("\n".join(text),MAX_ANSWER)

def usage(res):
    u=res.get("usage")
    keys=("total_tokens","total_input_tokens","total_output_tokens","total_thought_tokens","total_cached_tokens")
    if not isinstance(u,dict): return {}
    return {k:u[k] for k in keys if type(u.get(k)) is int and 0<=u[k]<=2**30}

def audit(meta):
    root=folder()
    root.mkdir(parents=True,exist_ok=True)
    path=root/"usage.jsonl"
    row={"utc":datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),**meta}
    with path.open("a",encoding="utf-8") as f: f.write(json.dumps(row,separators=(",",":"))+"\n")

def tally():
    path=folder()/"usage.jsonl"
    calls=ok=unknown=inputs=outputs=0
    if path.is_file():
        with path.open(encoding="utf8") as log:
            for row in log:
                item=json.loads(row)
                if not isinstance(item,dict) or item.get("model")!=MODEL: continue
                calls+=1
                ok+=int(item.get("success") is True)
                u=usage(item)
                if "total_input_tokens" not in u or "total_tokens" not in u:
                    unknown+=1
                    continue
                p=u["total_input_tokens"]
                inputs+=p
                outputs+=max(0,u["total_tokens"]-p)
    return dict(model=MODEL,attempts=calls,completed=ok,missing_usage=unknown,input_tokens=inputs,
                remaining_tokens_including_reasoning=outputs,
                estimate_usd_on_reported_calls=round((3*inputs+15*outputs)/1_000_000,6))

def live(prompt,source,level="low",limit=1024):
    need(source in ("guest","parent"),"Unknown source")
    p=plain(prompt,MAX_INPUT)
    cfg=options(level,limit)
    request={"model":MODEL,"input":p,"store":False,"generation_config":cfg}
    key=get()
    need(key not in p,"Sensitive input blocked")
    stats={"source":source,"model":MODEL,"level":level,"cap":limit,"input_bytes":len(p.encode())}
    began=time.monotonic()
    reply={}
    ok=False
    try:
        reply=send(key,request)
        result=parse(reply)
        ok=True
    finally:
        status=reply.get("status")
        stats.update(success=ok,usage=usage(reply),ms=int((time.monotonic()-began)*1000),
                     status=status if status in ("completed","incomplete","failed","cancelled") else "unconfirmed")
        audit(stats)
    return result,stats
