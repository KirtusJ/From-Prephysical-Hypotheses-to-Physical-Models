"""Scan of challenge-status sentences in Director_Z/findings/Z6-0*/README.md and the map Z5-04.
Predicates (fixed before first run):
 S1 For each Z6 README, list lines (outside ~~struck~~ spans) that say the finding is unchallenged:
    regex  r"self-checked only|challenger is owed|not yet challenged|has not been done; a challenger"
 S2 For each Z6 README, list lines that say it was challenged: regex r"[Cc]hallenged once".
 S3 A README is FLAGGED if S1 and S2 both have hits (internal contradiction of status, unless the S1 line is
    dated earlier; that is not decided by the program, only reported).
 S4 Map Z5-04 table row "Records and measurement": FLAG if it says "Z6-04, working, self-checked" while the
    Z6-04 README contains "Challenged once".
 Control C0: a synthetic text "self-checked only ... Challenged once" must be FLAGGED; "~~self-checked only~~ Challenged once" must not.
Result file opened with mode 'x'. No arithmetic.
"""
import re,sys,glob,json
root=sys.argv[1]; out=sys.argv[2]
U=re.compile(r"self-checked only|challenger is owed|not yet challenged|has not been done; a challenger")
C=re.compile(r"[Cc]hallenged once")
def unstruck(s): return re.sub(r"~~.*?~~","",s)
def scan(text):
    u=[];c=[]
    for i,l in enumerate(text.splitlines(),1):
        l2=unstruck(l)
        if U.search(l2): u.append((i,U.search(l2).group(0)))
        if C.search(l2): c.append((i,C.search(l2).group(0)))
    return u,c,bool(u and c)
res={"C0_flag":scan("self-checked only\nChallenged once")[2],"C0_noflag":not scan("~~self-checked only~~ Challenged once")[2]}
for f in sorted(glob.glob(root+"/Director_Z/findings/Z6-0*/README.md")):
    u,c,fl=scan(open(f).read()); res[f.split("findings/")[1]]={"S1":u,"S2":c,"S3_flag":fl}
m=open(root+"/Director_Z/findings/Z5-04_where_the_ontology_stands/README.md").read().splitlines()
row=[(i,l) for i,l in enumerate(m,1) if l.startswith("| Records and measurement")]
z4=open(root+"/Director_Z/findings/Z6-04_record_erased_inside_carrier/README.md").read()
res["S4"]={"row_line":row[0][0],"says_self_checked":"Z6-04, working, self-checked" in row[0][1],"z604_challenged":"Challenged once" in z4}
res["S4_flag"]=res["S4"]["says_self_checked"] and res["S4"]["z604_challenged"]
with open(out,"x") as fh: json.dump(res,fh,indent=1)
print(json.dumps(res,indent=1))
