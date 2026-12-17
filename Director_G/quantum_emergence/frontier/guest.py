"""Replay one network-free PCP-OS application from the research disk.

The emulator, firmware, compiler and verifier belong to the host. This is an
additional execution check, not a second physical or numerical experiment.
From a Windows host in the research lab use
    python -IBO frontier/guest.py --work PATH_TO_WORK --out NEW_FOLDER
"""
import argparse, hashlib, json, os, re, shutil, subprocess, tempfile, time, uuid
from pathlib import Path
from pyfatfs.PyFatFS import PyFatFS
here=Path(__file__).resolve().parent
default=Path.cwd()/'work'
def need(b,info):
    if not b: raise RuntimeError(info)
def digest(path):
    with path.open('rb') as f: return hashlib.file_digest(f,'sha256').hexdigest()
def cli():
    ap=argparse.ArgumentParser()
    ap.add_argument("--accel",choices=["whpx","tcg"],default="whpx")
    ap.add_argument("--work",type=Path,default=default,help="PCP-OS research installation, containing vm and tools")
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--bin",type=Path,default=Path.home()/".elan/toolchains/leanprover--lean4---v4.19.0/bin")
    a=ap.parse_args()
    label="LP"
    src=here/'guest.c'
    kernel=here/'depth.c'
    header=here/'wide.h'
    out=a.out.resolve()
    out.mkdir(exist_ok=False,parents=True)
    work=a.work.resolve()
    vm=work/'vm'
    qemu=work/'tools/qemu/qemu-system-x86_64.exe'
    clang,lld=a.bin/'clang.exe',a.bin/'lld.exe'
    base=vm/'pcp-research.raw'
    cfg=vm/'guest.ld'
    fw=vm/'firmware'
    vars0,rom=fw/'edk2-i386-vars.fd',fw/'edk2-x86_64-code.fd'
    pinned={'disk':'3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65',
            'kernel':'52f8ab52fbb216fc765c845988a827635b3a1e351de36345b2e39ef0df485550',
            'layout':'9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b'}
    need(shutil.disk_usage(work).free>10.38*2**30+base.stat().st_size+20*2**20,'check drive headroom before transient guest')
    facts={n:digest(p) for n,p in dict(source=src,solver=kernel,header=header,loader=Path(__file__),emulator=qemu,compiler=clang,linker=lld,
                                   disk=base,layout=cfg,code=rom,variables=vars0).items()}
    need(facts['disk']==pinned['disk'] and facts['layout']==pinned['layout'],'unrecognized input')
    with tempfile.TemporaryDirectory(dir=work,prefix='frontier-') as tmp:
        t=Path(tmp)
        obj,elf=t/'check.o',t/'check.elf'
        subprocess.run([clang,'--target=x86_64-unknown-none-elf','-ffreestanding','-fno-stack-protector',
                 '-fno-pic','-mno-red-zone','-mcmodel=large','-msse2','-ffp-contract=off','-fno-math-errno','-Wall','-Wextra',
                 '-Werror','-O3','-std=c11','-c',src,'-o',obj],check=True,cwd=t,timeout=60)
        subprocess.run([lld,'-flavor','gnu','-m','elf_x86_64','-T',cfg,obj,'-o',elf],check=True,cwd=t,timeout=25)
        facts['elf']=digest(elf)
        disk=t/'q1.raw'
        shutil.copyfile(base,disk)
        shutil.copyfile(vars0,t/'vars.fd')
        with PyFatFS(str(disk),offset=2048*512,preserve_case=True) as fs:
            names={p.upper():p for p in fs.walk.files()}
            grub=names['/EFI/BOOT/GRUB.CFG']
            command=fs.readbytes(grub).decode()
            need(command.count('auto=WalkCheck')==1 and command.count('WALK.ELF WalkCheck')==1,'grub mismatch')
            need('/PCPOS/Q1.ELF' not in names,'application path already used')
            program=command.replace('auto=WalkCheck','auto=Research').replace('WALK.ELF WalkCheck','Q1.ELF Research')
            fs.writebytes(grub,program.encode())
            fs.writebytes('/PCPOS/Q1.ELF',elf.read_bytes())
        args=[qemu,'-name',label,'-uuid',str(uuid.uuid4()),'-L',fw,'-machine','pc','-accel',a.accel,
              '-smp','1','-m','256','-drive',f'if=pflash,unit=0,format=raw,readonly=on,file={rom}',
              '-drive','if=pflash,unit=1,format=raw,file=vars.fd','-drive','if=ide,media=disk,format=raw,snapshot=on,file=q1.raw',
              '-boot','order=c','-nic','none','-no-reboot','-display','none','-vga','none','-device','VGA,xres=1920,yres=1080',
              '-monitor','none','-serial','file:serial.log']
        serial=t/'serial.log'
        limit=time.monotonic()+280
        with (t/'qemu.log').open('wb') as err:
            proc=subprocess.Popen(args,cwd=t,stdin=subprocess.DEVNULL,stdout=err,stderr=err,
                        creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
            try:
                while True:
                    s=serial.read_text(encoding='utf8',errors='replace') if serial.exists() else ''
                    if 'Research ended DONE: exit 0' in s: break
                    if (time.monotonic()>limit or proc.poll() is not None or 'ended FAULT' in s or
                        'KERNEL STOPPED:' in s or 'Research ended DONE: exit ' in s):
                        raise RuntimeError(s[-1300:]+(t/'qemu.log').read_text(errors='replace')[-500:])
                    time.sleep(.15)
            finally:
                if proc.poll() is None: proc.terminate()
                try: proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill(); proc.wait(timeout=5)
        need(pinned['kernel']+' (measured; equal' in s,'kernel receipt absent')
        facts['kernel']=pinned['kernel']
        need(re.search(r"starting Research \(\d+ bytes, SHA-256 "+facts['elf'],s),'ELF receipt absent')
        need('ended FAULT' not in s and 'KERNEL STOPPED:' not in s,'fault')
        need(s.count("Research ended ")==1 and
             re.search(r'Research ended DONE: exit 0 after \d+ s;',s),'ambiguous termination')
        payload=[r for r in s.splitlines() if r.startswith(label+" ")]
        need(len(payload)>1 and payload[-1]==label+' fail 0',payload[-20:])
        need(digest(base)==pinned['disk'] and digest(src)==facts['source'],'input changed')
        facts['serial']=digest(serial)
        facts['application']='LP'
        facts['platform']=f'x86_64, pc, {a.accel}, 1 CPU, 256 MiB, UEFI, offline'
        need(digest(kernel)==facts['solver'] and digest(header)==facts['header'],'solver changed')
        facts['qemu_reaped']=proc.poll() is not None
        facts['payload']=payload
        shutil.copyfile(serial,out/'depth.serial')
        (out/'depth.json').write_text(json.dumps(facts,indent=2)+'\n',encoding='utf8',newline='\n')
        print('kernel',facts['kernel'],'elf',facts['elf'])
        print('\n'.join(s for s in payload if s.startswith("LP 2 O ") or s.startswith("LP 40 O ") or "fail" in s))
    print('verified PCP-OS serial exit, private emulator reaped, scratch reclaimed')
if __name__=='__main__':cli()
