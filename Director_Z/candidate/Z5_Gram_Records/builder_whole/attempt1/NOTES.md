# NOTES (builder, Z5 Gram Records, whole case 1)

## CONTROL (answered first)
H = [[1,1],[1,-1]], D = diag(1,i). A = H.D = [[1*1, 1*i],[1*1, -1*i]] = [[1, i],[1, -i]].
Entries 1, i, 1, -i: all fourth roots of unity; each row and column has exactly 2 non-zero entries.
A* = [[1,1],[-i, i]].
(A*A)_11 = |1|^2+|1|^2 = 2; (A*A)_12 = conj(1)*i + conj(1)*(-i) = 0; (A*A)_21 = conj(0)=0; (A*A)_22 = |i|^2+|-i|^2 = 2.
So A*A = 2I. Answer: YES. (Also checked by the program, predicate P0.)

## Choice
Target (a): D8 for general N, d, d_C, with padding. Read of D8: instrument block at clock state k,
other blocks A (x) degree-d_C padding; D8 states L >= k + N(N-1) + 2 and "an argument ... not yet computed".
Observation before computing: D8's instrument block as worded (instrument only, f=1) has degree d_C while the
other blocks have degree d*d_C; the text does not say whether the walk also acts at the instrument tick.
Two readings, both padded to degree d*d_C:
 (i)  block_k = (A (x) I_R) . Sum_x |x><x| (x) C_x  (x) I_{R'}       [instrument then U in one tick]
 (ii) block_k = Sum_x |x><x| (x) C_x (x) A on a padding copy W'       [instrument alone on the walker]
Conjectured weakening: L >= max(k+1, Wn+1) suffices, Wn = number of U-alone ticks wanted after the instrument.
