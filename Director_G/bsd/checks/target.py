"""Compare the three serialized declaration interfaces. No proof-term or kernel check."""
from bisect import bisect_left
from compression import zstd
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import argparse
import json
import tempfile
from export_index import TARGETS, KEYS, index, hits

def inspect(index_data,fp):
    chunks=index_data["blocks"]
    tops=[[c[i] for c in chunks] for i in range(3)]
    @lru_cache(32)
    def block(i):
        a,n=chunks[i][3:]
        fp.seek(a)
        return zstd.decompress(fp.read(n))
    @lru_cache(None)
    def get(k,n):
        i=bisect_left(tops[k],n)
        for line in hits(block(i),KEYS[k]+str(n).encode()):
            d=json.loads(line)
            if d.get(("in","il","ie")[k])==n:return d
        raise ValueError((k,n))
    @lru_cache(None)
    def name(n):
        if n==0:return ()
        d=get(0,n)
        if "str" in d:
            x=d["str"]
            return name(x["pre"])+(x['str'],)
        x=d["num"]
        return name(x["pre"])+(x['i'],)
    def pretty(n):
        return ".".join(map(str,name(n)))
    @lru_cache(None)
    def level(n):
        if n==0:return ("zero",)
        d=get(1,n)
        if "param" in d:return ("param",name(d["param"]))
        if "succ" in d:return ("succ",level(d["succ"]))
        for k in ("imax","max"):
            if k in d:return (k,*(level(v) for v in d[k]))
        raise ValueError(d)
    @lru_cache(None)
    def expr(n):
        d=get(2,n)
        # Omit local binder names only, the variables themselves have de Bruijn indices.
        if "bvar" in d:return ("bvar",d["bvar"])
        if "sort" in d:return ("sort",level(d["sort"]))
        if "const" in d:
            c=d["const"]
            return ("const",name(c["name"]),tuple(level(v) for v in c["us"]))
        if "app" in d:
            a=d["app"]
            return ("app",expr(a["fn"]),expr(a["arg"]))
        for k in ("forallE","lam"):
            if k in d:
                a=d[k]
                return (k,a["binderInfo"],expr(a["type"]),expr(a["body"]))
        if "proj" in d:
            x=d["proj"]
            return ("proj",name(x["typeName"]),x["idx"],expr(x["struct"]))
        if "letE" in d:
            x=d["letE"]
            return ("letE",x["nondep"],expr(x["type"]),expr(x["value"]),expr(x["body"]))
        for k in ("natVal","strVal"):
            if k in d:return (k,d[k])
        raise ValueError(d)
    defs={}
    for kind,item in index_data["decls"]:
        ident=pretty(item["name"])
        if ident not in TARGETS:continue
        if ident in defs:raise ValueError("duplicate")
        term=(kind,name(item["name"]),tuple(name(n) for n in item["levelParams"]),
              expr(item["type"]),expr(item["value"]) if kind=="def" else None)
        defs[ident]=term
    if set(defs)!=set(TARGETS):raise ValueError("target list")
    return defs,sorted(pretty(n) for n in index_data['axioms'])

def compare(first,second):
    a,aa=first
    b,ba=second
    expected=['Classical.choice','Quot.sound','propext']
    if aa!=expected+['sorryAx'] or ba!=expected:raise ValueError("axiom record list")
    if a!=b:raise ValueError("different serialized declarations")
    if [b[k][0] for k in TARGETS]!=["def","def","thm"]:raise ValueError("kind")
    def digest(tree):
        return sha256(json.dumps(tree,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    return dict(challenge_axiom_records=aa,solution_axiom_records=ba,
                target_type=b[TARGETS[-1]][3],normalized_sha256={key:digest(b[key]) for key in TARGETS})

def replay(base):
    def go(label):
        with tempfile.TemporaryFile(dir=base) as f:
            idx=index(base,label,f)
            if idx["meta"]["format"]["version"]!="3.1.0" or idx["meta"]["lean"]["version"]!="4.34.1":
                raise ValueError("export versions")
            return inspect(idx,f)
    return compare(go("challenge"),go("solution"))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("root",type=Path)
    print(json.dumps(replay(p.parse_args().root),indent=2))
