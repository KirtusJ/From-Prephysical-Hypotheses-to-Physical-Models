"""Package verified guest frames. H.264 is for viewing only."""
from pathlib import Path as P
import json,hashlib,shutil,sys
import imageio_ffmpeg as video
import numpy as np
from PIL import Image
from evolve import check
out=P(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
checks=json.loads(P('verification.json').read_text())
reports={}
films=[(2,'active','Coupled'),(0,'control','Control')]
if P('paircheck.json').exists():
    check(json.loads(P('paircheck.json').read_text())['frames']==161,'paircheck')
    films.append((2,'paired/frames','Two-settings'))
for g,folder,name in films:
    check(checks[str(g)]['panels_checked']==322,'check all panels before encoding')
    src=P(folder)
    def frame(i):
        with Image.open(src/f'{i:03}.png') as im:return np.array(im.convert('RGB'))
    movie=out/(name+'.mp4')
    writer=video.write_frames(str(movie),(1280,720),fps=16,codec='libx264',
        quality=None,output_params=['-crf','14','-preset','medium','-movflags','+faststart','-threads','4'])
    writer.send(None)
    for i in range(161):writer.send(frame(i).tobytes())
    writer.close()
    reader=video.read_frames(str(movie))
    info=next(reader)
    check(info['size']==(1280,720) and info['fps']==16.,'video format')
    mae=[]
    for i,data in enumerate(reader):
        decoded=np.frombuffer(data,dtype='uint8').reshape(720,1280,3)
        mae.append(float(abs(decoded.astype('int16')-frame(i)).mean()))
    check(len(mae)==161 and max(mae)<5,'decoding')
    reports[name]=dict(frames=len(mae),fps=16,worst_mean_abs_channel_error=max(mae),
                       sha256=hashlib.sha256(movie.read_bytes()).hexdigest())
    print(reports[name],flush=True)
    if name!='Two-settings':shutil.copyfile(src/'080.png',out/(name+'-midpoint.png'))
(out/'encoding.json').write_text(json.dumps(reports,indent=2)+'\n')
