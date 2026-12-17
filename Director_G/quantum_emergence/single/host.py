"""Optionally rebuild the native table builder on a Windows x64 host using Lean's LLVM binaries."""
from pathlib import Path
import argparse,subprocess as sp,ctypes,os,tempfile,sys

def main():
    if os.name!='nt' or ctypes.sizeof(ctypes.c_void_p)!=8:
        raise RuntimeError('Needs Windows x64. The certificate checker is portable.')
    ap=argparse.ArgumentParser()
    ap.add_argument('--bin',type=Path,default=Path.home()/'.elan/toolchains/leanprover--lean4---v4.19.0/bin')
    args=ap.parse_args()
    import _ctypes
    code=Path(__file__).resolve().parent
    ref=(code/'native.txt').read_bytes()
    with tempfile.TemporaryDirectory(prefix='check-lists-') as t:
        obj=Path(t)/'host.obj'
        dll=Path(t)/'host.dll'
        sp.run([args.bin/'clang.exe','-target','x86_64-pc-windows-msvc','-ffreestanding',
            '-fno-stack-protector','-std=c11','-O2','-Wall','-Wextra','-Werror',
            '-c',code/'host.c','-o',obj],cwd=t,check=True,timeout=90)
        sp.run([args.bin/'lld.exe','-flavor','link','/dll','/noentry','/nodefaultlib',
            f'/out:{dll}',obj],cwd=t,check=True,timeout=45)
        d=ctypes.CDLL(str(dll))
        try:
            d.host.argtypes=[ctypes.c_char_p,ctypes.c_int]
            d.host.restype=ctypes.c_int
            out=ctypes.create_string_buffer(len(ref)+1)
            rc=d.host(out,len(out))
            if rc!=0 or out.raw!=ref+b'\0':
                raise RuntimeError('Host C result differs or length mismatch')
        finally:
            _ctypes.FreeLibrary(d._handle)
    print(len(ref),'bytes agree with PCP-OS output')
if __name__=='__main__':main()
