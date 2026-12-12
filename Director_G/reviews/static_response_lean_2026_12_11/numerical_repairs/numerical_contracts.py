"""Frequency evidence for finite encoded matrices; no floating eigengap certification.

An exact diagonal matrix of binary64 entries admits an exact rational gap
calculation. A dense floating eigensolver gap is only an estimate. An external
certificate is caller-supplied evidence, conditional until its proof is checked
by the consuming workflow; this module checks identity and numeric shape only.
All response/moment computations in the calling replay remain approximate.
"""
from dataclasses import dataclass
from fractions import Fraction
import hashlib, math
import numpy as np

def model_fingerprint(H, ports):
    digest=hashlib.sha256()
    for matrix in [H,*ports]:
        a=np.ascontiguousarray(matrix,dtype=np.complex128)
        digest.update(str(a.shape).encode('ascii'));digest.update(a.tobytes())
    return digest.hexdigest()

@dataclass(frozen=True)
class FrequencyCertificate:
    """An externally asserted bound tied to canonical contiguous complex128 bytes.

    The fingerprint is of the encoded mathematical arrays, not raw caller bytes
    or serialization layout. This record is not a checked proof or authenticated attestation.
    A bare float is deliberately not accepted as a certificate.
    """
    lower_bound: Fraction
    model_sha256: str
    source: str

def positive_gap_check(eigenvalues):
    differences=np.asarray(eigenvalues)-eigenvalues[0]
    if len(differences)<2 or not np.isfinite(differences).all() or np.any(differences[1:]<=0):
        raise FloatingPointError('Ground/excited gaps are not resolved as positive. Increase precision or provide an appropriate verified calculation; do not infer degeneracy or a certified floor from this failure.')

def downward_float(value):
    """Round a positive exact rational downward to a finite positive binary64."""
    value=Fraction(value)
    if value<=0:raise ValueError('Frequency lower bound must be positive.')
    number=float(value)
    if not math.isfinite(number) or number<=0:
        raise FloatingPointError('Frequency bound is outside the supported positive finite binary64 range.')
    if Fraction.from_float(number)>value:number=math.nextafter(number,0.)
    if number<=0:raise FloatingPointError('No positive binary64 lower bound is available.')
    assert Fraction.from_float(number)<=value
    return number

def select_frequency(H,eigenvalues,ports,certificate=None):
    positive_gap_check(eigenvalues)
    estimated_gap=float(eigenvalues[1]-eigenvalues[0])
    fingerprint=model_fingerprint(H,ports)
    common={'model_sha256':fingerprint,'eigensolver_gap_estimate':estimated_gap,
        'response_evaluation':'floating-point approximation; frequency evidence does not enclose the response/moments'}
    if certificate is not None:
        if not isinstance(certificate,FrequencyCertificate):
            raise TypeError('certified_w_min now requires FrequencyCertificate, not a bare numerical value.')
        if not isinstance(certificate.lower_bound,(int,Fraction)) or isinstance(certificate.lower_bound,bool):
            raise TypeError('Certificate bound must be an exact int/Fraction.')
        if certificate.model_sha256!=fingerprint:raise ValueError('Certificate does not match this Hamiltonian and port input.')
        if not isinstance(certificate.source,str) or not certificate.source.strip():raise ValueError('Certificate evidence source is required.')
        bound=Fraction(certificate.lower_bound);number=downward_float(bound)
        return number,{**common,'kind':'conditional_external_bound','exact_asserted_bound':str(bound),
            'certificate_source':certificate.source,'verification':'identity and numeric shape checked; external proof NOT verified by this module'}
    array=np.asarray(H)
    if np.isfinite(array).all() and np.count_nonzero(array-np.diag(np.diag(array)))==0 and np.count_nonzero(np.imag(np.diag(array)))==0:
        levels=sorted(Fraction.from_float(float(x.real)) for x in np.diag(array))
        gap=levels[1]-levels[0]
        if gap<=0:raise ValueError('The exact diagonal input does not have a unique ground state.')
        number=downward_float(gap)
        return number,{**common,'kind':'exact_encoded_diagonal_bound','exact_full_gap':str(gap),
            'verification':'complete finite diagonal input checked with exact rational arithmetic',
            'scope':'the finite encoded matrix; no claim about unknown physical inputs or omitted levels'}
    return estimated_gap,{**common,'kind':'estimated_full_gap','verification':'no certified enclosure supplied or computed'}
