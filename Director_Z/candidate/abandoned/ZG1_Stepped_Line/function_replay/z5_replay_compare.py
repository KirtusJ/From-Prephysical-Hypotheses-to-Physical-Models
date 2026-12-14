import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2]))
ints=fl=0;worst=(0,None);bad=[]
def walk(x,y,p):
    global ints,fl,worst
    if type(x)!=type(y) and not (isinstance(x,(int,float)) and isinstance(y,(int,float))): bad.append((p,'type'));return
    if isinstance(x,dict):
        if x.keys()!=y.keys(): bad.append((p,'keys'));return
        for k in x: walk(x[k],y[k],p+'/'+k)
    elif isinstance(x,list):
        if len(x)!=len(y): bad.append((p,'len'));return
        for i,(u,v) in enumerate(zip(x,y)): walk(u,v,p+'/%d'%i)
    elif isinstance(x,bool) or isinstance(x,str) or x is None:
        if x!=y: bad.append((p,x,y))
    elif isinstance(x,int) and isinstance(y,int):
        ints+=1
        if x!=y: bad.append((p,x,y))
    else:
        fl+=1
        if x!=y:
            d=abs(x-y); 
            if d>worst[0]: worst=(d,p,x,y)
walk(a,b,'')
print('ints compared',ints,'floats',fl,'non-float mismatches',bad[:5],'worst float abs diff',worst)
print('exact rows identical:',a['exact']==b['exact'])
