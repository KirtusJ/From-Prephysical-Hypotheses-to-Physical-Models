"""User-bound Windows DPAPI storage. No key arguments, no cookies, no console echo."""
import ctypes as c
from ctypes import wintypes as w
import os, re, tempfile
from pathlib import Path

class Failure(Exception):
    """Messages must be fixed by our code, never copied from the provider."""

def need(condition, message):
    if not condition: raise Failure(message)

def folder():
    need(os.name=="nt" and os.environ.get("LOCALAPPDATA"),"Windows user profile required")
    return Path(os.environ["LOCALAPPDATA"])/"PCP-OS"/"Gemini"

def target():
    return folder()/"credential.dpapi"

def valid(value):
    need(isinstance(value,str) and value.strip(),"The key field is empty. Nothing sent.")
    # Accept both standard and service-account authorization keys, including
    # dotted or padded tokens. Google decides which credential is valid.
    value=value.strip(" \t\r\n\ufeff\u200b\u2060")
    value=re.sub(r"(?i)^(?:(?:export\s+)?(?:GEMINI_API_KEY|GOOGLE_API_KEY)\s*=|x-goog-api-key\s*:)\s*","",value)
    if len(value)>1 and value[0]==value[-1] and value[0] in "'\"":
        value=value[1:-1].strip()
    need(16<=len(value)<=4096,"The key appears incomplete or too long. Copy the full key in AI Studio. Nothing sent.")
    need(not re.search(r"\s|[^\x21-\x7e]|[\"'<>]|://|\.{3,}",value),
         "Paste only the complete key. No spaces, shortened display or web address. Nothing sent.")
    return value

class Blob(c.Structure):
    _fields_=[("n",w.DWORD),("ptr",c.c_void_p)]

def protect(raw,*,decrypt=False):
    need(os.name=="nt" and 0<len(raw)<8192,"Invalid credential record")
    api=c.WinDLL("crypt32.dll",use_last_error=True,winmode=0x800)
    libc=c.WinDLL("kernel32.dll",use_last_error=True,winmode=0x800)
    free=libc.LocalFree
    free.argtypes=[c.c_void_p]
    free.restype=c.c_void_p
    fn=api.CryptUnprotectData if decrypt else api.CryptProtectData
    fn.argtypes=[c.POINTER(Blob),c.c_void_p,c.POINTER(Blob),c.c_void_p,c.c_void_p,w.DWORD,c.POINTER(Blob)]
    fn.restype=w.BOOL
    src=c.create_string_buffer(raw)
    src_blob=Blob(len(raw),c.addressof(src))
    out=Blob()
    try:
        # UI_FORBIDDEN; never set CRYPTPROTECT_LOCAL_MACHINE.
        ok=fn(c.byref(src_blob),None,None,None,None,1,c.byref(out))
        need(ok and out.ptr and 0<out.n<8192,"DPAPI refused this credential for the current Windows user")
        return c.string_at(out.ptr,out.n)
    finally:
        c.memset(c.addressof(src),0,c.sizeof(src))
        if out.ptr:
            c.memset(out.ptr,0,out.n)
            free(out.ptr)

def save(value,replace=False):
    path=target()
    if not replace: need(not path.exists(),"Credential exists. Choose explicit rotation.")
    data=valid(value).encode("ascii")
    blob=protect(data)
    need(protect(blob,decrypt=True)==data,"DPAPI self-check failed")
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        tmp=Path(f.name)
        f.write(blob)
        f.flush()
        os.fsync(f.fileno())
    try:
        if replace: tmp.replace(path)
        else: tmp.rename(path)  # On Windows this fails if an existing file wins a race.
    finally:
        if tmp.exists(): tmp.unlink()

def get():
    if target().is_file():
        with target().open("rb") as f: data=f.read(8192)
        return valid(protect(data,decrypt=True).decode("ascii"))
    return valid(os.environ.get("GEMINI_API_KEY",""))

def clean_env():
    # No API credential, cloud configuration or auth for other applications in child environments.
    keep="USERPROFILE APPDATA SYSTEMROOT SYSTEMDRIVE COMSPEC WINDIR HOMEDRIVE HOMEPATH TEMP TMP LOCALAPPDATA PROGRAMDATA NUMBER_OF_PROCESSORS PATH PATHEXT"
    return {k:v for k,v in os.environ.items() if k.upper() in keep.split()}
