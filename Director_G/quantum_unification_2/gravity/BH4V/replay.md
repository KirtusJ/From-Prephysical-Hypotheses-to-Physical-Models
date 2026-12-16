# Replaying BH4V

### Portable review

Run `python -IBO -X utf8 verify.py` with Python 3.10+ and the files in this directory. This needs only the standard library. It checks archived numerical relationships, 320 independent expansion and area inputs, adverse mutations of geometry and signs, and a SHA-256 receipt for the sources and tables, treating CRLF as LF. It cannot establish the numerical trajectory from the tables alone. **geometry.md** specifies a second verification interface.

### Regeneration on one CPU thread

The host reference used CPython 3.14.7, NumPy 2.5.5, SciPy 1.18.1 and Zig 0.13.0 on x86-64 Windows. Run serially in a fresh writable copy of these sources. Direct temporary and compiler caches to suitable scratch before building. About 0.5 GB of uncompressed trajectory storage is needed separately. Full regeneration is computationally more expensive than the archival verification.

```powershell
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
$env:MKL_NUM_THREADS="1"
$env:NUMEXPR_NUM_THREADS="1"

zig cc -c -fno-stack-check -ffreestanding -fno-stack-protector -O3 -ffp-contract=off rhs.c -o core.obj
zig lld-link /dll /noentry /nodefaultlib /out:core.dll core.obj
```

The original host core.dll digest was c7236bdec02a6f9c2a07dcadcf0119f4027538c6936df1b98ba6b92e6d38e70b. No binary is needed in the source archive. A POSIX build with `cc -shared -fPIC -O3 -ffp-contract=off rhs.c -o core.so` is a plausible port, untested here.

```powershell
New-Item -ItemType Directory -Path raw,results
python -IBO -X utf8 series.py raw/r32 32
python -IBO -X utf8 series.py raw/r64 64
python -IBO -X utf8 series.py raw/r128 128 --movie
python -IBO -X utf8 record.py raw results
python -IBO -X utf8 audit.py raw results
python -IBO -X utf8 display.py raw results
python -IBO -X utf8 stability.py raw results
python -IBO -X utf8 stress.py raw results
python -IBO -X utf8 controls.py raw results
python -IBO -X utf8 refine.py results
python -IBO -X utf8 verify.py results
```

Use an empty output area. The scripts create new files exclusively. Stop on the first error. Violation of a monitored gauge or metric inequality aborts the corresponding run. The two extra control scripts regenerate independent evolutions. In the exploratory session the isolated-hole curvature values were regenerated after correction of a diagnostic and the final sensitivity witness was reseeded with the reference outer surface. The commands above express the corrected run. The last verification compares numerical checks on the new output. It does not require byte-identical results across compilers or arithmetic libraries. The dense and sparse arrays have internal SHA-256 records in the raw manifests, and the archived reference digests are in **movie.csv** and **states.csv**.

### Input contract for a slice display

* **movie.csv** rows identify 179 exact metric samples at \(t=\mathrm{step512}/512\). **horizons.csv** contains the 179 upper meridians and 139 common outer meridians. **display.csv** gives the numerical cut, sample extrema, and sampled separation diagnostics. No extrapolation across a missing surface or between times is defined. In particular \(t_*\) is estimated by separate solves and has no movie frame.
* Each **raw/r128/fields/NNNN.npy** is little-endian float32, shape (224,224,9), C order, `NNNN` the step padded to 4 digits. Load with `allow_pickle=False`. First two indices are \(x,z\), both nonnegative at centers \(\sinh((i+1/2)/128)\). For signed coordinates reflect both axes, flipping only \(g_{xz}\) under either reflection. Values in order are \(g_{xx},g_{zz},g_{yy},g_{xz},\chi,\alpha,K,E^2,B^2\). The first four are conformal. Compute the physical three-metric as \(g/\chi\), \(g^{(4)}_{tt}=-\alpha^2\), zero shift. Use the fields as slice diagnostics. No causal propagation from a source to an observer is present in this interface.
* Display only \(|x|,|z|\le1.95\) with \(\rho_p=\sqrt{x^2+(|z|-1/2)^2}\ge.18+.12\operatorname{clip}(t-1,0,1)\). Apply the cut before setting extrema. This is numerical quality control. The masked radius has no horizon interpretation. If resampling spatially, use an axis-reflected stencil and avoid treating excluded points as physical data.
* With polar angle from +z, \(x=R\sin\theta,\ z=z_c+R\cos\theta\). For upper \(z_c=.5,\ \ln R=\sum_{j=0}^{63} c_j\cos(j\theta)\). Reflect \(z\mapsto -z\) for the lower surface. For common \(z_c=0,\ \ln R=\sum_j c_j\cos(2j\theta)\). **north** and **south** are absolute coordinate \(z\) at the poles, **equatorial** is the radius at \(\theta=\pi/2\). The coordinate area of the drawing has no role in \(\mathcal A\) or \(M_{\rm irr}=\sqrt{\mathcal A/(16\pi)}\).
* The 77 raw double-precision cropped **states** files are for independent diagnostics, in the evolved order listed in [method.md](method.md). A **state** digest is present only at its actual time. Raw arrays are regenerated from source as needed. Published numerical checks do not require the original trajectory storage.
