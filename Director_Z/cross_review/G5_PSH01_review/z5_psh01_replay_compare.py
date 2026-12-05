import sys,os,re,json
src,rep=sys.argv[1],sys.argv[2]
num=re.compile(r'[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?')
for line in open(os.path.join(rep,'status.txt')):
    if ' DIFF ' not in line: continue
    b=line.split()[0]; o=line.split('out=')[1].split()[0]
    a=open(os.path.join(src,o),'rb').read(); c=open(os.path.join(rep,b,o),'rb').read()
    an=a.replace(b'\r\n',b'\n'); cn=c.replace(b'\r\n',b'\n')
    if an==cn: print(o,"IDENTICAL after line-ending normalisation (saved has CRLF: %s)"%(b'\r\n' in a)); continue
    ta=an.decode(); tc=cn.decode()
    sa=num.split(ta); sc=num.split(tc); na=num.findall(ta); nc=num.findall(tc)
    if sa!=sc or len(na)!=len(nc): print(o,"STRUCTURE DIFFERS",len(na),len(nc)); continue
    worst=0; wabs=0; nd=0; ex=None
    for x,y in zip(na,nc):
        if x!=y:
            nd+=1; fx,fy=float(x),float(y); d=abs(fx-fy); r=d/max(abs(fx),abs(fy),1e-300)
            if d>wabs: wabs=d; ex=(x,y)
            worst=max(worst,min(r,d) if max(abs(fx),abs(fy))<1e-6 else r)
    print(o,"numbers",len(na),"differ",nd,"max_abs_diff %.3g"%wabs,"max_rel(or abs if tiny) %.3g"%worst,ex)
