"""The prespecified packet experiment for the Stepped Line candidate."""
import numpy as np


def velocity(k):
    return np.cos(k) / np.sqrt(1 + np.cos(k)**2)


def positive_band(wave, k):
    """Spectral projection for U(k)=diag(exp(-ik),exp(ik)) H."""
    angle = np.arcsin(np.sin(k) / np.sqrt(2))
    plus, minus = np.exp(-1j*angle), -np.exp(1j*angle)
    u0 = np.exp(-1j*k)*(wave[0]+wave[1])/np.sqrt(2)
    u1 = np.exp(1j*k)*(wave[0]-wave[1])/np.sqrt(2)
    return (np.array([u0,u1])-minus*wave)/(plus-minus)


def run_packet(n, curvature=0.25, phase_order=None, grid_factor=1, independent=False):
    eps = 1/n
    cutoff = int(np.ceil(14*np.sqrt(n)))
    size = grid_factor * 2**(2*(n+cutoff+4)-1).bit_length()
    x = np.arange(size)-size//2
    k = 2*np.pi*np.fft.fftfreq(size)
    seed = np.zeros((2,size),complex)
    seed[0] = np.exp(-eps*x*x/2 + 0.3j*x)
    prepared = np.fft.ifft(positive_band(np.fft.fft(seed),k),axis=-1)
    prepared /= np.linalg.norm(prepared)
    discarded = np.sum(np.abs(prepared[:,abs(x)>cutoff])**2)
    prepared[:,abs(x)>cutoff] = 0
    wave = prepared/np.linalg.norm(prepared)
    initial_wave = wave.copy()
    count = np.sum(abs(wave)**2,axis=0)
    q = eps*x
    phase = q + curvature*(1-np.cos(q))
    if phase_order:
        phase = (2*np.pi/phase_order)*np.rint(phase*phase_order/(2*np.pi))
    gain = np.exp(-1j*phase)
    ray, momentum = 0., 0.3
    max_norm_error = 0.
    for _ in range(n):
        a,b = wave*gain
        if independent:
            # Independently apply the full free symbol in Fourier space.
            fa,fb = np.fft.fft(a),np.fft.fft(b)
            wave = np.fft.ifft(np.array([np.exp(-1j*k)*(fa+fb),
                                         np.exp(1j*k)*(fa-fb)])/np.sqrt(2),axis=-1)
        else:
            wave = np.array([np.roll(a+b,1),np.roll(a-b,-1)])/np.sqrt(2)
        count = (np.roll(count,1)+np.roll(count,-1))/2
        momentum -= eps*(1+curvature*np.sin(ray))
        ray += eps*velocity(momentum)
        max_norm_error = max(max_norm_error,abs(np.vdot(wave,wave).real-1))
    square = np.sum(abs(wave)**2,axis=0)
    def leakage(state):
        transformed = np.fft.fft(state,norm="ortho")
        return float(np.linalg.norm(transformed-positive_band(transformed,k))**2)
    metrics = dict(steps=n,epsilon=eps,curvature=curvature,phase_order=phase_order,
                   grid=size,cutoff=cutoff,discarded_preparation_mass=float(discarded),
                   initial_band_leakage=leakage(initial_wave),final_band_leakage=leakage(wave),
                   max_norm_error=float(max_norm_error),count_norm_error=float(abs(count.sum()-1)),
                   ray=float(ray),square_mean=float(square@q),count_mean=float(count@q),
                   square_rms=float(np.sqrt(square@(q-ray)**2)),
                   count_rms=float(np.sqrt(count@(q-ray)**2)),tv=float(abs(square-count).sum()/2))
    if cutoff+n>=size//2 or max_norm_error>1e-11 or metrics["count_norm_error"]>1e-11:
        raise ArithmeticError(metrics)
    return metrics, square, count


def run():
    rows=[]
    for n in (16,32,64,128):
        curved,p,c = run_packet(n)
        linear,linear_square,_ = run_packet(n,0)
        reference,pr,cr = run_packet(n,grid_factor=2,independent=True)
        pad=(len(pr)-len(p))//2
        agreement=float(max(np.abs(pr-np.pad(p,pad)).sum(),np.abs(cr-np.pad(c,pad)).sum())/2)
        if agreement>1e-11:
            raise ArithmeticError((n,agreement,reference))
        rounded=[]
        for order in (64*n,64*n*n):
            _, rounded_p,_=run_packet(n,phase_order=order)
            tv=float(abs(p-rounded_p).sum()/2)
            bound=float(min(1,n*np.pi/order))
            if tv>bound+1e-12:
                raise ArithmeticError((n,order,tv,bound))
            rounded.append(dict(order=order,tv=tv,bound=bound))
        curvature_contrast=dict(square_tv=float(abs(p-linear_square).sum()/2),
                                mean_shift=curved["square_mean"]-linear["square_mean"],
                                ray_shift=curved["ray"]-linear["ray"])
        # Regression guard added after a zero-curvature mutation passed the
        # norm, agreement and count/square checks. This is a control check.
        if curved["curvature"] != 0.25 or linear["curvature"] != 0:
            raise ArithmeticError("gain settings differ from the agreed contract")
        if curvature_contrast["square_tv"] <= 1e-11:
            raise ArithmeticError("curved and linear square controls are numerically identical")
        rows.append(dict(curved=curved,linear=linear,curvature_contrast=curvature_contrast,
                         grid_and_step_tv=agreement,rounded=rounded))
    return rows
