"""Build the opt-in Ethernet kernel from the PCP OS source. No system install."""
from pathlib import Path
import hashlib, io, json, os, shutil, subprocess as sp, tarfile, urllib.request, zipfile
HERE = Path(__file__).resolve().parent
WORK = HERE.parent
REV = "181b7fce1d4117778918cec441925fda9271fabf"
TARGET = "x86_64-unknown-none"
HOST = "x86_64-pc-windows-gnu"
STD = "rust-std-1.91.1-" + TARGET
URL = "https://static.rust-lang.org/dist/2025-11-10/" + STD + ".tar.xz"
PIN = "069edc1d99b45efd97f1d9746289667dc4dc38d8532da547bcc3d0d735420d16"
PARTS = ("Cargo.toml Cargo.lock vectors crates/pcpos-kernel/src crates/pcpos-kernel/Cargo.lock "
         "crates/pcpos-kernel/.cargo crates/pcpos-kernel/Cargo.toml crates/pcpos-kernel/tools/measure.py "
         "crates/pcpos-kernel/linker.ld crates/pcpos-core crates/pcpos-model-media").split()
def digest(p):
    with p.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()
def build(work=WORK, repo=None, rust=None):
    work=Path(work).resolve()
    repo=repo or work/"sol-store-1212"
    rust=rust or work/("sol-ship/rust/toolchains/1.91.1-"+HOST)
    stage=work/"gemini-kernel"
    stage.mkdir(exist_ok=True)
    if shutil.disk_usage(work).free<10.35*2**30:
        raise SystemExit("insufficient disk reserve for a fresh build")
    env={k:v for k,v in os.environ.items() if k.upper() in {
        "USERPROFILE","APPDATA","SYSTEMROOT","SYSTEMDRIVE","COMSPEC","WINDIR","HOMEDRIVE",
        "HOMEPATH","TEMP","TMP","LOCALAPPDATA","PROGRAMDATA","NUMBER_OF_PROCESSORS","PATH","PATHEXT"}}
    tools=rust/("lib/rustlib/"+HOST+"/bin")
    linker=tools/"rust-lld.exe"
    env.update(PATH=os.pathsep.join([str(rust/"bin"),str(tools),env["PATH"]]),
               CARGO_HOME=str(stage/"cargo"),CARGO_BUILD_JOBS="2",
               CARGO_TARGET_X86_64_UNKNOWN_NONE_LINKER=str(linker))
    def run(*args,cwd=stage):
        return sp.check_output(args,env=env,cwd=cwd,timeout=200).decode().strip()
    version=run(rust/"bin/rustc.exe","--version")
    if not version.startswith("rustc 1.91.1 "):
        raise SystemExit("unexpected host compiler")
    src=stage/"source"
    src.mkdir(exist_ok=True)
    archive=run("git","-C",str(repo),"-c","core.autocrlf=false","archive","-o",str(stage/"inputs.zip"),
                "--format=zip",REV+":PCP_OS_Rust",*PARTS)
    with zipfile.ZipFile(stage/"inputs.zip") as f:
        f.extractall(src)
    root=stage/"sysroot"
    if not (root/"rust-std.pin").exists() or (root/"rust-std.pin").read_text()!=PIN:
        print("Downloading the pinned bare metal target",flush=True)
        with urllib.request.urlopen(URL,timeout=60) as resp:
            blob=resp.read(45*1024*1024)
        if hashlib.sha256(blob).hexdigest()!=PIN: raise SystemExit("Rust target digest mismatch")
        with tarfile.open(fileobj=io.BytesIO(blob),mode="r:xz") as t:
            for m in t:
                rel=m.name.split("/",2)
                if len(rel)!=3 or rel[:2]!=[STD,"rust-std-"+TARGET] or not rel[2].startswith("lib/"):
                    continue
                if m.isfile():
                    t.extract(m.replace(name=rel[2]),root,filter="data")
        (root/"rust-std.pin").write_text(PIN)
    k=src/"crates/pcpos-kernel"
    # On x86-64 leaf 1 is available. Rust 1.91.1 still marks this intrinsic unsafe.
    # Only these two call sites differ from the pinned OS. No features or tests are weakened.
    compat={}
    for path in ("arch.rs","arch/elapsed.rs"):
        fn=k/"src"/path
        old=b"if core::arch::x86_64::__cpuid(1).edx & (1 << 16) == 0"
        new=b"if (unsafe { core::arch::x86_64::__cpuid(1) }).edx & (1 << 16) == 0"
        raw=fn.read_bytes()
        if raw.count(old)!=1: raise SystemExit("unexpected CPUID source")
        fn.write_bytes(raw.replace(old,new))
        compat[path]=digest(fn)
    handoff=HERE/"handoff.rs"
    driver=k/"src/dev/virtio_tx.rs"
    driver.write_bytes(driver.read_bytes()+b"\n"+handoff.read_bytes().replace(b"\r\n",b"\n"))
    boot=k/"src/main.rs"
    hook=b"    let bus = dev::bus_scan();"
    if boot.read_bytes().count(hook)!=1: raise SystemExit("unexpected driver discovery")
    boot.write_bytes(boot.read_bytes().replace(hook,hook+b"""
    #[cfg(feature = "guest-ethernet")]
    if failed == 0 && boot.exact_command_line().is_some_and(|s|
        s.split_ascii_whitespace().filter(|w| *w == "net_uefi=1").count() == 1) {
        match dev::virtio_tx::fixture_handoff(&bus) {
            Ok(status) => say!("PCP virtual Ethernet handoff OK: {}", status),
            Err(reason) => {
                say!("PCP virtual Ethernet handoff failed: {}", reason);
                arch::stop(false)
            }
        }
    }
"""))
    flags=["--sysroot="+str(root), "--remap-path-prefix="+str(stage)+"=pcpos",
           "--remap-path-prefix="+str(rust)+"=toolchain"]
    run(rust/"bin/cargo.exe","build","--locked","--release","--features","guest-ethernet,proposals",
        "--config","target."+TARGET+".rustflags="+json.dumps(flags),cwd=k)
    compiled=k/("target/"+TARGET+"/release/pcpos-kernel")
    out=stage/"ethernet.elf32"
    run(tools/"rust-objcopy.exe","-I","elf64-x86-64","-O","elf32-i386",compiled,out)
    import sys
    measured=run(sys.executable,"-IB","-X","utf8",k/"tools/measure.py",out)
    report=dict(revision=REV,compiler=version,target=TARGET,stdlib=PIN,inputs=digest(stage/"inputs.zip"),handoff=digest(handoff),
                measurement=measured,cpuid_compat=compat,image=digest(out),features=["guest-ethernet","proposals"])
    print(json.dumps(report,indent=2))
    (stage/"build.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")
if __name__=="__main__":
    import argparse
    a=argparse.ArgumentParser(description=__doc__)
    for field,d in (("work",WORK),("repo",None),("rust",None)):
        a.add_argument("--"+field,default=d,type=Path)
    build(**vars(a.parse_args()))
