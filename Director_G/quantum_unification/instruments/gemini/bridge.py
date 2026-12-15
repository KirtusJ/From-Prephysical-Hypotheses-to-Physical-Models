"""Build a measured PCP-OS client and verify its bidirectional virtual Ethernet path."""
import hashlib, os, re, secrets, shutil, socket, subprocess as sp, tempfile, time, warnings
from pathlib import Path
from vault import Failure, need,clean_env
from provider import MAX_INPUT,MAX_ANSWER,plain
from wire import Peer
HERE=Path(__file__).resolve().parent
BASE="3bb422053c4a5265e5bfdc8e191d8080234c77220bbfa1936af13b2ee599cf65"
LAYOUT="9237f5eac7b83a99fb2d20fe7becb4d7e960effc92959cd98bc493efc181443b"
KERNEL="21eab034adc30a089538ebb4f35c5b2301eb0a21711813e7529015957f966306"
MEASURE="8337c67cc9b1b9b1177cca6b2b808a3850bd9b45b4c7490f08a904d60d693d8e"
def digest(path):
    with path.open("rb") as f: return hashlib.file_digest(f,"sha256").hexdigest()
def compile_client(t,vm,q,session,compiler):
    content=""
    for key,vec in [("nonce",session),("question",q)]:
        content+="static const u8 "+key+"[]={"+",".join(map(str,vec))+"};\n"
    (t/"task.h").write_text(content,encoding="ascii")
    src=HERE/"guest.c"
    elf=t/"client.elf"
    for args in [[compiler/"clang.exe","--target=x86_64-unknown-none-elf","-ffreestanding","-fno-stack-protector",
                  "-fno-pic","-mno-red-zone","-mcmodel=large","-mno-sse","-mno-sse2","-Wall","-Wextra",
                  "-Werror","-Os","-I.", "-c",src,"-o","client.o"],
                 [compiler/"lld.exe","-flavor","gnu","-m","elf_x86_64","-T",vm/"guest.ld","client.o","-o",elf]]:
        sp.run(args,check=True,cwd=t,timeout=25,env=clean_env(),stdin=sp.DEVNULL)
    return elf

def disk(t,vm,kernel,elf,pin):
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore",message="pkg_resources is deprecated.*")
        from pyfatfs.PyFatFS import PyFatFS
    image=t/"private.raw"
    shutil.copyfile(vm/"pcp-research.raw",image)
    shutil.copyfile(vm/"firmware/edk2-i386-vars.fd",t/"vars.fd")
    with PyFatFS(str(image),offset=2048*512,preserve_case=True) as fs:
        names={p.upper():p for p in fs.walk.files()}
        grub=names["/EFI/BOOT/GRUB.CFG"]
        old=fs.readtext(grub)
        need("auto=WalkCheck" in old and "/PCPOS/NET.ELF" not in names and "/PCPOS/NETKERN.ELF" not in names,"Base configuration changed")
        line=f"multiboot /PCPOS/NETKERN.ELF image={MEASURE} edition=enterprise auto=Research then=menu net_uefi=1"
        if pin: line+=" net_image="+pin
        need(len(line)<250,"Loader line too long")
        fs.writebytes("/PCPOS/NETKERN.ELF",kernel.read_bytes())
        fs.writebytes("/PCPOS/NET.ELF",elf.read_bytes())
        fs.writebytes(grub,(line+"\nmodule /PCPOS/NET.ELF Research\nboot\n").encode("ascii"))
        need(hashlib.sha256(fs.readbytes("/PCPOS/NETKERN.ELF")).hexdigest()==KERNEL
             and hashlib.sha256(fs.readbytes("/PCPOS/NET.ELF")).hexdigest()==digest(elf),"Guest image readback failed")

def launch(t,work,port,err):
    fw=work/"vm/firmware"
    qemu=work/"tools/qemu/qemu-system-x86_64.exe"
    stream=f"stream,id=link,server=off,addr.type=inet,addr.host=127.0.0.1,addr.port={port}"
    args=[qemu,"-name","PCP-OS Gemini","-L",fw,"-machine","q35","-accel","tcg",
          "-cpu","max","-smp","1","-m","256","-drive","if=pflash,unit=0,format=raw,readonly=on,file="+str(fw/"edk2-x86_64-code.fd"),
          "-drive","if=pflash,unit=1,format=raw,file=vars.fd","-drive","if=ide,media=disk,format=raw,snapshot=on,file=private.raw",
          "-boot","order=c","-netdev",stream,"-device","virtio-net-pci,netdev=link,disable-modern=on,vectors=0,mac=02:00:00:00:00:01,romfile=",
          "-no-reboot","-display","none","-vga","none","-device","VGA,xres=1920,yres=1080",
          "-monitor","none","-serial","file:serial.log"]
    return sp.Popen(args,cwd=t,stdin=sp.DEVNULL,stdout=err,stderr=err,env=clean_env(),
                    creationflags=getattr(sp,"CREATE_NO_WINDOW",0))
def progress(s,flag):
    need("ended FAULT" not in s and "KERNEL STOPPED:" not in s,"Guest reported a fault")
    # Serial writes may stop anywhere, even mid-word. A partial terminal
    # line does not establish success or failure.
    lines=s[:s.rfind("\n")+1].splitlines()
    if any(line==flag or (flag.startswith("Research ended ") and line.startswith(flag+" after "))
           for line in lines): return True
    if any(line.startswith("Research ended ") for line in lines):
        raise Failure("Guest ended before receipt of "+flag.split(":")[0]+".")
    return False

def wait_log(t,proc,flag,seconds=90):
    until=time.monotonic()+seconds
    while True:
        p=t/"serial.log"
        s=p.read_text(encoding="utf8",errors="replace") if p.exists() else ""
        if progress(s,flag): return s
        need(time.monotonic()<until and proc.poll() is None,"Missing guest receipt for "+flag.split(":")[0])
        time.sleep(.06)

def stop(proc):
    if proc.poll() is None: proc.terminate()
    try: proc.wait(timeout=5)
    except sp.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=5)

def run(work,prompt,resolve,*,adverse=None,diagnostic=False,compiler=None):
    need(adverse in [None,"grant","udp","nonce","crc"],"Unknown fixture")
    work=work.resolve()
    vm=work/"vm"
    base=vm/"pcp-research.raw"
    kernel=work/"gemini-kernel/ethernet.elf32"
    need(shutil.disk_usage(work).free>10.2*2**30,"Disk reserve required before transient guest")
    need(digest(base)==BASE and digest(vm/"guest.ld")==LAYOUT and digest(kernel)==KERNEL,
         "Unexpected image or linker layout. Check the kernel build receipt.")
    compiler=compiler or Path.home()/".elan/toolchains/leanprover--lean4---v4.19.0/bin"
    session=secrets.token_bytes(16)
    raw=plain(prompt,MAX_INPUT).encode("utf8")
    with tempfile.TemporaryDirectory(dir=work,prefix="gemini-guest-") as tmp:
        t=Path(tmp)
        elf=compile_client(t,vm,raw,session,compiler)
        sha=digest(elf)
        pin=sha if adverse!="grant" else ("1" if sha[0]=="0" else "0")+sha[1:]
        disk(t,vm,kernel,elf,pin)
        with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock, (t/"qemu.log").open("wb") as err:
            sock.bind(("127.0.0.1",0))
            sock.listen(1)
            sock.settimeout(12)
            proc=launch(t,work,sock.getsockname()[1],err)
            try:
                c,addr=sock.accept()
                with c:
                    sock.close()
                    need(addr[0]=="127.0.0.1","Virtual cable must be local")
                    expected="GUEST NO ETHERNET GRANT" if adverse=="grant" else "GUEST ETHERNET OPEN"
                    s=wait_log(t,proc,expected)
                    need("PCP virtual Ethernet handoff OK" in s and MEASURE+" (measured; equal" in s and
                         re.search(r"starting Research \(\d+ bytes, SHA-256 "+sha,s),"Guest measurement failed")
                    peer=Peer(c,session)
                    if adverse=="grant":
                        wait_log(t,proc,"Research ended FAILED: exit 3",8)
                        return None,dict(rejected=adverse,model_calls=0)
                    peer.arp()
                    sent=peer.collect(1,raw).decode("utf8")
                    wait_log(t,proc,"GUEST REQUEST ACKNOWLEDGED",8)
                    need(sent==prompt,"Unapproved prompt")
                    if adverse:
                        peer.answer(b"corruption test",adverse)
                        flag={"udp":"UDP","crc":"CRC","nonce":"SESSION"}[adverse]
                        s=wait_log(t,proc,"Research ended FAILED: exit 1",8)
                        need("GUEST "+flag+" REJECTED" in s and "GUEST VERIFIED" not in s,
                             "Adverse packet accepted or failed for an unrelated reason")
                        return None,dict(rejected=adverse,model_calls=0)
                    answer,meta=resolve(sent)
                    data=plain(answer,MAX_ANSWER).encode("utf8")
                    peer.answer(data)
                    readback=peer.collect(5,data)
                    s=wait_log(t,proc,"Research ended DONE: exit 0",12)
                    need("GUEST VERIFIED ETHERNET ROUND TRIP" in s and "GUEST RESPONSE VALIDATED" in s,
                         "Missing readback receipt")
                    freed=re.search(r"(\d+) frames given back, (\d+) free before and (\d+) after",s)
                    need(freed and freed[2]==freed[3] and int(freed[1])>0,"Guest frame-count check failed")
                    meta=dict(meta,ethernet={"driver":"virtio-net-pci","path":"ARP + IPv4 + UDP","uefi":True,"frames_reclaimed":int(freed[1]),
                              "boot_frames_ignored":peer.boot_frames,"frames_from_guest":peer.rx-peer.boot_frames,"frames_to_guest":peer.tx,
                              "bytes_from_guest":len(raw),"reply_bytes":len(data),"readback":readback==data,
                              "kernel":MEASURE,"program":sha})
            finally:
                stop(proc)
                if diagnostic and adverse is None:
                    for name in ["serial.log","qemu.log"]:
                        p=t/name
                        if p.exists(): print(p.read_text(encoding="utf8",errors="replace")[-1600:])
        need(digest(base)==BASE and digest(kernel)==KERNEL,"Base changed during the run")
        return readback.decode("utf8"),meta
