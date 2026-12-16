"""Replay U76R without any AI provider. Optional --cc switches on the C check."""
import argparse
import copy
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess as sp
import tempfile

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent
ROLES={"neon-parent":("gemini-4-neon",15),"neon-guest":("gemini-4-neon",16),
       "fable":("claude-fable-5-2",16),"opus":("claude-opus-5-5",10)}
def need(test,cause):
    if not test:raise ValueError(cause)
def digest(raw):
    return sha256(raw).hexdigest()


def compute(lines):
    bank={}
    for row in lines:
        kind,reg,*terms=row.split()
        need(kind=="EVAL" and re.fullmatch("[A-Z]",reg) and reg not in bank,"assignment")
        stack=[]
        for t in terms:
            if t in bank:
                v=bank[t]
            elif re.fullmatch(r"-?[0-9]{1,10}",t):
                v=Fraction(int(t))
            elif t in ("neg","abs","sq"):
                x=stack.pop()
                v={"neg":-x,"abs":abs(x),"sq":x**2}[t]
            else:
                y=stack.pop()
                x=stack.pop()
                if t=="+":v=x+y
                elif t=="-":v=x-y
                elif t=="*":v=x*y
                elif t=="/":v=x/y
                elif t=="eq":v=Fraction(x==y)
                elif t=="lt":v=Fraction(x<y)
                else:raise ValueError("operation")
            need(abs(v.numerator)<=10**9 and v.denominator<=10**9 and len(stack)<32,"bounds")
            stack.append(v)
        need(len(stack)==1 and len(terms)<=72,"arity")
        bank[reg]=stack[0]
    return [f"{k}={v.numerator}/{v.denominator}" for k,v in bank.items()]


def replay(rows):
    need(rows.keys()==ROLES.keys(),"seats")
    for key in ("program","serial","math"):
        need(len({item["pins"][key] for item in rows.values()})==4,"reused "+key)
    for who,(model,n) in ROLES.items():
        item=rows[who]
        p=item["pins"]
        need(item["model"]==model and p["lab"]==digest((HERE/"lab.c").read_bytes()),"model or C")
        need(all(p[k] is True for k in ("reaped","scratch_reclaimed","base_unchanged")),"cleanup")
        calc=compute(item["instructions"])
        need(len(calc)==n and calc==item["outputs"],"arithmetic")
        need(digest(("\n".join(calc)+"\n").encode())==p["math"],"result digest")
        a=item["serial_excerpt"]
        need(re.fullmatch(r"starting Research \(\d+ bytes, SHA-256 "+p["program"]+r"\)",a[0]),"executable")
        need(a[1:-2]==["GUEST ETHERNET OPEN","GUEST ARP OK","LAB READY","LAB CALCULATION"]+
             calc+["LAB REVIEW RETURNED","LAB CLEAN EXIT"],"serial receipt")
        freed=re.search(r"(\d+) frames given back, (\d+) free before and (\d+) after",a[-2])
        need(a[-2].startswith("Research ended DONE: exit 0 ") and freed and freed[2]==freed[3]
             and int(freed[1])==p["frames"]>0 and a[-1].startswith("desktop: 1920x1080"),"termination")
    need(digest((json.dumps(rows,indent=2)+"\n").encode())==
         "90083144ddb8900a03c6fdbc28201396e856c2491f9d6cf3b84fb8048b46fb1f","record changed")


def proof():
    js=(ROOT/"lean/U76R.json").read_bytes()
    j=json.loads(js)
    p=j["proofs"]["GaugeVacuum"]
    src=(ROOT/"lean/GaugeVacuum.lean").read_bytes()
    need(p["sha256"]==digest(src) and j["total"]==len(p["axioms"])==26,"Lean coverage")
    need(set(p["axioms"])=={"GaugeVacuum."+k for k in re.findall(r"^#print axioms (\w+)",src.decode(),re.M)}
         and all(set(v)<={"propext","Quot.sound","Classical.choice"} for v in p["axioms"].values()),"axioms")
    need(digest(js)=="2007a8517c8b1601a4dba434367b0aaa4619b1187ebd0bd0633af1aae6c59349","Lean record")


def controls(rows):
    count=0
    for who,one in rows.items():
        for i in range(len(one["outputs"])):
            bad=copy.deepcopy(rows)
            x=bad[who]
            x["outputs"][i]=x["outputs"][i].split("=")[0]+"=135791/277"
            x["serial_excerpt"][5+i]=x["outputs"][i]
            x["pins"]["math"]=digest(("\n".join(x["outputs"])+"\n").encode())
            try:replay(bad)
            except ValueError as err:
                need(str(err)=="arithmetic","wrong adverse guard")
                count+=1
            else: raise RuntimeError("accepted substituted reading")
    return count


def c_source():
    # The same routines from the guest, replacing only Ethernet and process I/O.
    c=(HERE/"lab.c").read_text(encoding="ascii")
    need(c.count("void run(void)")==c.count('#include "transport.h"')==1,"C boundaries")
    body=c.split('#include "transport.h"')[1].split("void run(void)")[0]
    return r"""
#include <stdio.h>
#include <stdlib.h>
typedef unsigned char u8;
typedef unsigned int u32;
static u8 answer[4097];
static void check(int ok,const char *message){if(!ok){fputs(message,stderr);exit(3);}}
""" + body + r"""
int main(void) {
    u32 n=(u32)fread(answer,1,sizeof answer,stdin);
    program(n);
    return fwrite(results,1,used,stdout)==used?0:2;
}
"""


def check_c(cc,rows):
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)
        src=d/"arithmetic.c"
        exe=d/"arithmetic.exe"
        src.write_text(c_source(),encoding="ascii")
        sp.run([*cc,"-std=c11","-O2","-Wall","-Wextra","-Werror",str(src),"-o",str(exe)],check=True)
        for row in rows.values():
            p=sp.run([str(exe)],input="\n".join(row["instructions"])+"\n",capture_output=True,text=True,timeout=8)
            need(p.returncode==0 and p.stdout.splitlines()==row["outputs"],"host C")
        for batch in ("","EVAL R 0 0 /","EVAL A 2\nEVAL A 3","EVAL X Y",
                      "EVAL A 1000000001","EVAL A -1000000000 sq","EVAL A 1 2",
                      "EVAL A 1 +","EVAL A 2 unknown","EVAL A "+"1 "*32+"1",
                      "EVAL A 1 "+"neg "*71+"neg","Z"*4097):
            p=sp.run([str(exe)],input=batch+"\n",capture_output=True,text=True,timeout=8)
            need(p.returncode==3 and "LAB REJECTED PROGRAM" in p.stderr,"C accepted bad batch")
        print("Host C matched the four batches and rejected 12 invalid programs.")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--cc",nargs=argparse.REMAINDER)
    args=p.parse_args()
    rows=json.loads((HERE/"readings.json").read_bytes())
    replay(rows)
    proof()
    n=controls(rows)
    print("Four batches, 57 readings,",n,"rejected changes, 26 archived Lean results checked.")
    if args.cc:check_c(args.cc,rows)
