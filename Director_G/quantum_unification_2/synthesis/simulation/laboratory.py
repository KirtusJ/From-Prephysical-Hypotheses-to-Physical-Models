"""Build and use the serial four-spinor propagator from a private scratch folder.

No network, third-party Python package, prior data file or shell is required.
All native inputs are held fixed until solve() returns. Do not use one runtime
concurrently from multiple threads.
"""
from pathlib import Path
from math import cos, pi, fsum, sqrt, hypot, sinh, isfinite
import ctypes as C
import hashlib
import os
import shutil
import subprocess as sp
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from characters import require, spectra, measured, X, SWAP

FLAGS = ["-O3", "-std=c11", "-ffreestanding", "-fno-stack-protector",
         "-ffp-contract=off", "-fno-math-errno", "-Wall", "-Wextra", "-Werror"]
LEAN = Path.home()/".elan/toolchains/leanprover--lean4---v4.19.0/bin"
MASS, AMPLITUDE, TAU, DELTA = 1., 1., .5, .2
FREQS = tuple(range(-4, 5))


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def tool(name):
    folder = os.getenv("PULSE_LLVM")
    if folder:
        return Path(folder) / (name + (".exe" if os.name == "nt" else ""))
    if os.name == "nt" and (LEAN/(name+".exe")).is_file():
        return LEAN/(name+".exe")
    found = shutil.which(name)
    require(found, f"Install {name} or set PULSE_LLVM to its directory.")
    return Path(found)


def command(root, args):
    sp.run(args, cwd=root, timeout=90, check=True, stdin=sp.DEVNULL)


def build(root, wasm=False):
    root = Path(root).resolve()
    require(root.is_dir(), "missing build directory")
    cc = tool("clang")
    src = HERE/"pulse.c"
    if wasm:
        dll = root/"pulse.wasm"
        command(root, [cc, "--target=wasm32", *FLAGS, "-c", src, "-o", "pulse.wasm.o"])
        link = ([tool("lld"), "-flavor", "wasm"] if os.name == "nt" else [tool("wasm-ld")])
        command(root, [*link, "--no-entry", "--strip-all", "--export=schedule", "--export=solve",
                       "--export=parameters", "--export=result", "pulse.wasm.o", "-o", dll])
    elif os.name == "nt":
        dll = root/"pulse.dll"
        command(root, [cc, "--target=x86_64-w64-windows-gnu", *FLAGS, "-c", src, "-o", "pulse.obj"])
        command(root, [tool("lld"), "-flavor", "link", "/dll", "/noentry", "/nodefaultlib",
                       "/out:pulse.dll", "pulse.obj"])
    else:
        dll = root/"pulse.so"
        command(root, [cc, *FLAGS, "-fPIC", "-shared", src, "-o", dll, "-lm"])
    require(dll.is_file(), "build failed")
    return dll


class Engine:
    def __init__(self, path):
        self.lib = C.CDLL(str(Path(path).resolve()))
        f = self.lib
        f.schedule.argtypes = [C.c_double, C.c_double, C.c_int]
        f.parameters.restype = f.result.restype = C.POINTER(C.c_double)
        self.config = f.parameters()
        self.values = f.result()
        self.diagnostics = []
        self.plan = None

    def setup(self, n, T=16., tau=TAU):
        require(0 < n <= 16384 and int(n)==n, "step range")
        require(self.lib.schedule(tau, T, n) == 0, "time window")
        self.plan = (n,T,tau)
        self.diagnostics = []

    def mode(self, q, s, z, a=AMPLITUDE, d=DELTA, mass=MASS, shift=0., offset=0., nt=0):
        n, T, tau = self.plan
        for j, v in enumerate((mass,d,q*a,s,z,shift,offset,nt)):
            self.config[j] = v
        code = self.lib.solve()
        require(code==0, f"solver status {code} at {q,s,z,self.plan}")
        v = self.values[:6 + (nt+1 if nt else 0)]
        require(all(map(isfinite, v)) and v[4:6]==[tau,T], "nonfinite or wrong time grid")
        self.diagnostics.append((v[3],abs(v[1]-v[2])))
        return v[0] if not nt else (v[0], v[6:])

    def errors(self):
        return tuple(map(max, zip(*self.diagnostics)))


def exact(q, s, z, a=AMPLITUDE, d=DELTA, mass=MASS, tau=TAU):
    """Independent asymptotic solution. This expression never enters the integrator."""
    h, k = q*a, pi*tau
    r = hypot(mass*d,h)
    x = hypot(sqrt(s), z+2*h, mass*(1-d))
    y = hypot(sqrt(s), z, mass*(1+d))
    return (sinh(k*(r-.5*(x-y)))*sinh(k*(r+.5*(x-y)))) / (sinh(k*x)*sinh(k*y))


def nodes(order):
    """Nodes on [-1,1], weights sum to one (mean, not integral)."""
    require(2 <= order <= 128, "order")
    def leg(t):
        y, b = t, 1.
        for j in range(2,order+1):
            y, b = ((2*j-1)*t*y - (j-1)*b)/j, y
        return y, order*(b-t*y)/(1-t*t)
    grid=[]
    for i in range(order):
        t = -cos(pi*(i+.75)/(order+.5))
        for _ in range(13):
            y, dy = leg(t)
            t -= y/dy
        y, dy = leg(t)
        require(abs(y)<1e-12, "Legendre residual")
        grid.append((t, 1/((1-t*t)*dy*dy)))
    for j in range(2*order):
        target = 0. if j%2 else 1./(j+1)
        require(abs(fsum(w*t**j for t,w in grid)-target)<2e-14, "polynomial exactness")
    return grid


def bin_grid(order):
    g = nodes(order)
    return [(.1+.05*r, .1*z, w*v) for r,w in g for z,v in g]


def distribution(which, setting):
    """Mode factors count spin and average particles and antiparticles."""
    raw = measured(spectra()[which], setting)
    require(set(raw).issubset(set(FREQS)), "unrepresented charge")
    weights = [raw.get(abs(q),0)/(2 if q else 1) for q in FREQS]
    require(sum(weights)==90 and all(w.is_integer() for w in weights),"field list")
    return tuple(weights)


WEIGHTS = tuple(distribution(i, x) for x in (X,SWAP) for i in (0,1))


def evaluate(channels):
    require(len(channels)==9, "incomplete data")
    return tuple(fsum(a*b for a,b in zip(w,channels,strict=True)) for w in WEIGHTS)
