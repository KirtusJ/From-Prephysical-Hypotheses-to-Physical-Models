"""Index the pinned serialized Lean exports for inspection. No declarations are executed.

Create a local disposable block cache for seeking without a 9 GB uncompressed file.
The input digests must agree with the pinned pair in exports.py.
"""
from compression import zstd
from hashlib import sha256
import json
import re
from exports import PINS, stream

TARGETS=("HasseWeil.HasMeromorphicContinuation",
         "WeierstrassCurve.Affine.NumberField.WeakBSD",
         "WeierstrassCurve.Affine.Rat.weakBSD")
SUFFIX=[b'"str":"'+s.rsplit('.',1)[1].encode()+b'"' for s in TARGETS]
KEYS=[b'"in":',b'"il":',b'"ie":']
DECLS=(b'{"thm":',b'{"def":',b'{"opaque":',b'{"axiom":')

def hits(chunk, needle):
    start=0
    while (i:=chunk.find(needle,start))>=0:
        l=chunk.rfind(b"\n",0,i)+1
        r=chunk.index(b"\n",i)
        yield chunk[l:r]
        start=r+1

def index(base,label,fp):
    size,csha,usha=PINS[label]
    src=base/("BSD-"+label+".ndjson.zst")
    with src.open("rb") as f:
        if stream(f,size)!=(size,csha): raise ValueError("compressed input")
    digest=sha256()
    ends=[-1,-1,-1]
    idx=[]
    names=set()
    decls=[]
    axioms=[]
    total=0
    with zstd.open(src,"rb") as f:
        while data:=f.read(524288):
            if not data.endswith(b"\n"):data+=f.readline()
            if not data.endswith(b"\n"):raise ValueError("missing newline")
            digest.update(data)
            total+=len(data)
            if total>10_000_000_000:raise ValueError("expanded size")
            if not idx:
                meta=json.loads(data[:data.index(b"\n")])['meta']
            for j,key in enumerate(KEYS):
                loc=data.rfind(key)
                if loc<0: continue
                end=int(re.match(rb"[0-9]+",data[loc+len(key):loc+len(key)+20])[0])
                if end<ends[j]: raise ValueError("index order")
                ends[j]=end
            for key in SUFFIX:
                for line in hits(data,key):
                    item=json.loads(line)
                    if "in" in item:names.add(item["in"])
            for line in hits(data,b'{"axiom":'):
                if line.startswith(b'{"axiom":'):
                    axioms.append(json.loads(line)["axiom"]["name"])
            for n in names:
                for line in hits(data,b'"name":%d,'%n):
                    if line.startswith(DECLS):
                        kind,item=next(iter(json.loads(line).items()))
                        if item['name']==n:decls.append([kind,item])
            a=fp.tell()
            blob=zstd.compress(data,level=1)
            fp.write(blob)
            idx.append([*ends,a,len(blob)])
    if digest.hexdigest()!=usha: raise ValueError("expanded input")
    fp.flush()
    return dict(label=label,meta=meta,ends=ends,blocks=idx,decls=decls,axioms=axioms)
