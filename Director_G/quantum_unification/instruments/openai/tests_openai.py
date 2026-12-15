"""Offline parser, policy, ledger, request and readback tests. No account needed."""
import json
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import openai_pcp as app
import responses as api
import source
from shared import Failure, need, vault, MAX_ANSWER, MAX_INPUT

DUMMY = "sk-" + "synthetic_" * 4
tally = {}

def check(group, condition):
    need(condition, "Test failed in " + group)
    tally[group] = tally.get(group, 0) + 1

def reject(group, fun, *args):
    try:
        fun(*args)
    except Failure as exc:
        check(group, DUMMY not in str(exc))
        return
    raise RuntimeError("Accepted invalid fixture in " + group)

def doc(**change):
    return dict({"object": "response", "model": api.DEFAULT, "status": "completed",
         "usage": {"input_tokens": 12, "output_tokens": 14, "total_tokens": 26},
         "output": [{"type": "reasoning", "summary": ["discard"]},
                    {"type": "message", "role": "assistant", "status": "completed",
                     "content": [{"type": "output_text", "text": "δ = 1"}]}]}, **change)

def config(tmp):
    entry = source.NAME+"="+DUMMY
    for s in [entry, "export "+entry, source.NAME+"='"+DUMMY+"'  # test",
              "X=1\n"+source.NAME+' = "'+DUMMY+'"\n']:
        check("literal", source.from_text(s) == DUMMY)
    for s in ["", entry+"\n"+entry, entry+' ;run', source.NAME+"=$VAR",
              source.NAME+"=short", "X"+entry, source.NAME+"=bad value", entry+"'", entry+"+1"]:
        reject("literal", source.from_text, s)
    with patch.object(source, "profile", return_value=tmp/"profile"), \
         patch.dict(os.environ, {source.NAME: DUMMY+"2"}):
        check("reference", source.get() == DUMMY+"2")
        p = tmp/".env.local"
        p.write_text(entry, encoding="utf-8-sig")
        source.link(p)
        saved = (tmp/"profile"/"source.json").read_text(encoding="utf8")
        check("reference", DUMMY not in saved and json.loads(saved) == {"file": str(p)})
        check("reference", source.get() == DUMMY)
        p.write_text(entry+"1", encoding="utf8")
        check("reference", source.get() == DUMMY+"1")
        p.write_text("broken", encoding="utf8")
        reject("reference", source.get)
        reject("reference", source.link, tmp/"other")
        p.write_bytes(b"x"*(source.LIMIT+1))
        reject("reference", source.read_source, p)
        check("reference", source.NAME not in vault.clean_env())

def contents():
    for prompt in [DUMMY, "Key "+DUMMY, "Bearer "+"x"*15, "AIza"+"x"*40,
                   "\x1b[2J", "x\u202ez", "", " ", "π"*(MAX_INPUT//2+1)]:
        reject("prompt", api.plain, prompt, MAX_INPUT)
    check("prompt", len(api.plain("π"*(MAX_INPUT//2), MAX_INPUT).encode()) == MAX_INPUT)
    for bad in [("", "low", 1000), (api.DEFAULT,"invalid", 300), (api.DEFAULT, "low", 127),
                (api.DEFAULT, "high", 8193), (api.DEFAULT, "low", True)]:
        reject("bounds", api.options, *bad)
    for m in api.RATES:
        for effort in api.LEVELS:
            r = api.request("input", m, effort, 1024)
            check("request", r["model"] == m and r["input"] == "input" and not r["tools"]
                  and r["tool_choice"] == "none" and r["store"] is False and r["service_tier"] == "default"
                  and r["reasoning"] == {"effort": effort} and r["max_output_tokens"] == 1024)
    check("answer", api.validate(doc(), api.DEFAULT) == "δ = 1")
    check("answer", api.validate(doc(model=api.DEFAULT+"-2026-12-10"), api.DEFAULT) == "δ = 1")
    for change in [dict(object="response.event"), dict(status="failed"), dict(status="incomplete"),
                   dict(error={"message": DUMMY}), dict(incomplete_details={"reason": "max_output_tokens"}),
                   dict(model="another"), dict(model=api.DEFAULT+"-next"), dict(output=[]),
                   dict(output=[{"type": "function_call"}]), dict(output=[None]), dict(store=True),
                   dict(background=True), dict(output=[{"type":"reasoning"}])]:
        reject("answer", api.validate, doc(**change), api.DEFAULT)
    for bad in [dict(role="user"),dict(status="incomplete"),dict(content=[]), dict(content=[None]),
                dict(content=[{"type":"refusal","refusal":"no"}]), dict(content=[{"type":"output_text","text":DUMMY}]),
                dict(content=[{"type":"output_text","text":"q"*(MAX_ANSWER+1)}])]:
        data = doc()
        data["output"][-1].update(bad)
        reject("answer", api.validate, data, api.DEFAULT)
    for u in [None, {}, dict(input_tokens=1,output_tokens=1,total_tokens=1),
              dict(input_tokens=True,output_tokens=2,total_tokens=3)]:
        check("counts", api.usage(doc(usage=u)) == {})

def network(tmp):
    body = api.request("test", api.DEFAULT, "low", 512)
    with patch.object(api.http.client, "HTTPSConnection") as connect, \
         patch.object(source, "get", return_value=DUMMY), \
         patch.object(source, "profile", return_value=tmp/"log"), \
         patch.dict(os.environ, {"SSLKEYLOGFILE":""}):
        for change in [{"tools": [{"type":"web_search"}]}, {"store":True}, {"stream":True},
                       {"previous_response_id":"old"}, {"input": DUMMY}]:
            reject("transport", api.send, DUMMY, {**body, **change})
        with patch.dict(os.environ, {"SSLKEYLOGFILE":"test"}):
            reject("transport", api.send, DUMMY)
        check("transport", not connect.called)
        conn = connect.return_value
        reply = conn.getresponse.return_value
        reply.status = 200
        reply.read.return_value = json.dumps(doc()).encode()
        text, meta = api.live("test", "parent", api.DEFAULT, "low", 512)
        args, kw = conn.request.call_args
        check("transport", text=="δ = 1" and args==("POST","/v1/responses")
              and connect.call_args.args == ("api.openai.com",)
              and kw["headers"]["Authorization"]=="Bearer "+DUMMY and json.loads(kw["body"])==body)
        check("transport", meta["success"] and meta["usage"]["total_tokens"] == 26)
        check("transport", DUMMY not in (tmp/"log"/"usage.jsonl").read_text())
        reply.read.return_value = json.dumps({"data":[{"id":api.DEFAULT},{"id":"ignored"}]}).encode()
        check("transport", api.catalog()==[api.DEFAULT] and conn.request.call_args.args==("GET","/v1/models"))
        for status, data in [(200,b"broken"),(200,b"0"*(api.CAP+1)),(200,DUMMY.encode()),
                (301,b"move"), (307,b"move"), (401,b"unauthorized"),(429,b"quota"),(503,b"retry")]:
            reply.status=status
            reply.read.return_value=data
            old=conn.request.call_count
            reject("failure", api.live, "test","parent",api.DEFAULT,"low",512)
            check("failure", conn.request.call_count==old+1)
        reply.status=200
        reply.read.return_value=json.dumps(doc(status="incomplete")).encode()
        reject("failure", api.live, "test","parent",api.DEFAULT,"low",512)
        row=api.tally()[api.DEFAULT]
        check("counts", row["attempts"]==10 and row["completed"]==1 and row["missing_usage"]==8
              and row["input_tokens"]==24 and row["output_tokens"]==28 and row["estimated_usd"]==0.000328)

def transport(tmp):
    with patch.object(source, "get", return_value=DUMMY), \
         patch.object(api, "live", return_value=("return", {})) as paid, \
         patch.object(app.bridge, "run") as guest:
        held=[]
        args=("test","guest",api.DEFAULT,"low",512,True,tmp,held)
        guest.side_effect=lambda work, q, resolve: resolve(q+"!")
        reject("guest", app.dispatch, *args)
        check("guest", not paid.called)
        def duplicate(work, q, resolve):
            resolve(q)
            resolve(q)
        guest.side_effect=duplicate
        reject("guest", app.dispatch, *args)
        check("guest", paid.call_count==1 and held==["return"])
        def missing(work, q, resolve):
            return resolve(q)[0], {}
        guest.side_effect=missing
        held.clear()
        reject("guest", app.dispatch, *args)
        def mismatch(work, q, resolve):
            return resolve(q)[0]+"!", {"ethernet":{"readback":True}}
        guest.side_effect=mismatch
        held.clear()
        reject("guest", app.dispatch, *args)
        held.clear()
        check("guest", app.dispatch("x","parent",api.DEFAULT,"low",512,False,tmp,held)[0]=="Offline echo • x"
              and paid.call_count==3)

if __name__=="__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        config(root)
        contents()
        network(root)
        transport(root)
    print("PASS", sum(tally.values()), json.dumps(tally,sort_keys=True))
