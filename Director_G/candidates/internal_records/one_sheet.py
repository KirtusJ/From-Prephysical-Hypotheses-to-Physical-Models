"""Instrument the current atlas.c in memory. Emit a small standalone C check
on stdout or compare the PCP-OS log passed as the sole argument."""
from pathlib import Path
import sys

def variant():
    src = Path(__file__).with_name("atlas.c").read_text()
    src = src[:src.index("/* Retain each result.")] + src[src.index("static int run(void){"):]
    edits = [
        ('if(c>count||c<n/p)return 36;', '''if(c>count||c<n/p)return 36;
    if(*last!=0||p!=1||m!=1||c!=4)return 71;
    if(t<=3){
      int selected=0;
      for(int h=0;h<4;h++)if(chosen(&b[anchors[h]]))selected|=1<<h;
      field(selected);
    }'''),
        ('detail(word,last,masks[0]);',''),
        ('int masks[4],last;\n          rc=experiment', '''out("EARLY");field(word);
          int masks[4],last;
          rc=experiment'''),
        ('if(last>peak)peak=last;', '''field(masks[0]);out("\\n");
          if(last>peak)peak=last;'''),
        ('      for(int sample=0;', '      return 0;\n      for(int sample=0;')
    ]
    for old,new in edits:
        if src.count(old)!=1:
            raise ValueError(old)
        src=src.replace(old,new)
    return src

def verify(log):
    rows = [tuple(map(int,l.split()[1:])) for l in Path(log).read_text().splitlines()
            if l.startswith("EARLY ")]
    if len(rows)!=16:raise ValueError('missing cases')
    for i,(word,a,b,c,final) in enumerate(rows):
        if word!=i or c!=final or not c or (i and (a or b)) or (not i and (a,b,c)!=(15,15,15)):
            raise ValueError(rows[i])
    print("PASS all 15 nonempty anchor patterns first show the correct winners at tick 3")
if __name__=='__main__':
    if len(sys.argv)>1:verify(sys.argv[1])
    else:sys.stdout.write(variant())
