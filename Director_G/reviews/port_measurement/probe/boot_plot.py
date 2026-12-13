"""Local Windows adapter for a disposable PCP-OS guest. Run in scene directory."""
from pathlib import Path as P
import sys,tempfile,uuid,socket,subprocess,shutil,time,json,re,hashlib
from PIL import Image
here=P.cwd()
workspace=P(sys.argv[1]).resolve()
sys.path.insert(0,str(workspace/"work/pcp-directors"))
import supervise as sv
out=here/'capture';out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory(dir=workspace/"work") as work:
    root=P(work);sv.HERE=root
    shutil.copyfile('scene.c',root/'research_guest.c')
    disk,elf=sv.build(root)
    cfg=json.loads((sv.VM/'current.json').read_bytes())['command']
    with socket.socket() as s:
        s.bind(('127.0.0.1',0));port=s.getsockname()[1]
    uid=str(uuid.uuid4())
    for k,v in [('-display','none'),('-name','Research plot'),('-uuid',uid),
                ('-qmp',f'tcp:127.0.0.1:{port},server=on,wait=off'),
                ('-device','VGA,vgamem_mb=128,xres=1920,yres=1080')]:
        cfg[cfg.index(k)+1]=v
    cfg=[a.replace(str(sv.VM/'pcp-research.raw'),str(disk)) for a in cfg]
    shutil.copy(sv.VM/'firmware/edk2-i386-vars.fd',root/'vars.fd')
    state=dict(port=port,uuid=uid)
    with (root/'err').open('wb') as log:
        proc=subprocess.Popen(cfg,cwd=root,creationflags=subprocess.CREATE_NO_WINDOW,stdout=log,stderr=log)
        try:
            deadline=time.monotonic()+150
            shots=[]
            while time.monotonic()<deadline:
                ln=root/'serial.log'
                text=ln.read_text(errors='replace') if ln.is_file() else ''
                hits=re.findall(r'PRESENT (\d+)\s',text)
                if len(hits)>len(shots):
                    if len(hits)!=len(shots)+1:raise RuntimeError('missed a frame')
                    time.sleep(.15)
                    shot='sample'+hits[-1]+'.ppm'
                    sv.qmp(state,'screendump',dict(filename=shot))
                    shots.append(shot)
                if 'Research ended' in text or proc.poll() is not None:break
                time.sleep(.04)
            print(text[text.find('MODE '):][:520],(root/'err').read_text()[-330:])
            if 'Research ended DONE: exit 0' not in text or not shots or elf not in text or sv.MEASURE['kernel']+' (measured; equal' not in text:
                raise RuntimeError(text[-680:])
            shutil.copyfile(ln,out/'serial.log')
            for shot in shots:
                with Image.open(root/shot) as im:
                    print(shot,im.size)
                    im.save(out/(P(shot).stem+'.png'))
            (out/'identity.json').write_text(json.dumps(dict(kernel=sv.MEASURE['kernel'],elf=elf,source=sv.digest(here/'scene.c'),frames=len(shots)),indent=2))
        finally:
            if proc.poll() is None:proc.terminate()
            proc.wait()
