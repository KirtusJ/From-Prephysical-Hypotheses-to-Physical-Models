# FINDINGS (builder on Z5 "Gram Records", target D8)

## Control
A = H.diag(1,i) = [[1,i],[1,-i]]: fourth roots, 2 per row and column, A*A = 2I. YES (hand, NOTES.md; program P0 PASS).

## Gap in D8 as worded
D8's f=1 block "applies the instrument Sum_x |x><x| (x) C_x" has degree d_C on W x R, while every other block has
degree d*d_C; the text does not say what else acts at that tick. Two completions, both of degree d*d_C:
 (i)  B_k = (A (x) I_R) G (x) I_{R'}   (instrument, then the walk, in one tick), G = Sum_x |x><x| (x) C_x;
 (ii) B_k = G (x) I_{R'} (x) A_{W'}    (instrument alone on the walker; a padding copy W' carries degree d).
 f=0: C on R in place of G. Other blocks: A_W (x) I_R (x) C_{R'} [(x) I_{W'}].

## Theorem D8' (PROVED below; general N, d, d_C, |R|, any root-of-unity gains)
Hypotheses: A a class step on W (|W| = N, degree d); C and every C_x class steps on R of one degree d_C;
X = Sum_{c,f} |c+1 mod L, f><c, f| (x) B_c^f; start (clock 0, f, w0, r0, p0 [, w0']); 0 <= k <= L-1.
(1) X is a class step of degree d*d_C with gains of order dividing lcm(M_A, M_C).
(2) Let s(t) be the walker reduced state after t ticks, sigma_k = U^k|w0><w0|U^-k, Phi_1(s)_xy = s_xy <C_y r0, C_x r0>/d_C,
    Phi_0 = id. Then s(t) = U^t|w0><w0|U^-t for t <= k, and for k+1 <= t <= k+L:
    (i) s(t) = U^{t-k} Phi_f(sigma_k) U^{-(t-k)};  (ii) s(t) = U^{t-k-1} Phi_f(sigma_k) U^{-(t-k-1)}.
(3) Hence Wn ticks of U alone after the instrument tick are reproduced iff t = k+1+Wn <= k+L, i.e. it suffices that
    L >= max(k+1, Wn+1). For F3's window Wn = N(N-1)+1: L >= max(k+1, N(N-1)+2), weaker than D8's
    L >= k + N(N-1) + 2 for every k >= 1.

Proof.
(a) Tensor product of class steps P (deg p), Q (deg q): each entry is one product of roots (or 0), p*q non-zero per row
    and column, (P(x)Q)*(P(x)Q) = P*P (x) Q*Q = pq I. G: entry ((x,r),(x',r')) = delta_xx' C_x[r,r'], so d_C per row and
    column, G*G = Sum_x |x><x| (x) C_x*C_x = d_C I. (A(x)I)G: entry ((y,r),(x,r')) = A[y,x] C_x[r,r'] (one product),
    d*d_C per row (d x's, d_C r's) and per column, and G*(A*A(x)I)G = d G*G = d d_C I. So every block is a class step of
    degree d*d_C, in both readings and both flags.
(b) X = (S (x) I) B with S the clock shift (a permutation) and B the block-diagonal matrix of the B_c^f. Rows of X are
    rows of B permuted, columns of X are columns of B, X*X = B*S*S B = B*B = d d_C I. This proves (1).
(c) By induction, X^t |0,f> (x) phi = |t mod L, f> (x) B^f_{(t-1) mod L} ... B^f_0 phi. The block at clock state k occurs at
    the positions j in {0,...,t-1} with j = k mod L. With 0 <= k <= L-1 and t <= k+L this is j = k exactly when t >= k+1,
    and no j when t <= k.
(d) If Y on the non-walker factors satisfies Y*Y = sI, then Tr_O[(A(x)Y)Psi Psi*(A(x)Y)*] = A Tr_O[(I(x)Y*Y)Psi Psi*] A* =
    s A rho_W A* (cyclicity of the partial trace in O). Every block other than B_k has this form with A on W; in reading
    (ii) B_k has it with I on W (its A acts on W'). Normalising by d*d_C per tick gives U = A/sqrt(d).
(e) For t <= k only (d)-type blocks have acted on a product start, the register R has seen only I, so the joint state is
    U^k|w0> (x) |r0> (x) (padding). G maps Sum_x a_x|x>|r0> to Sum_x a_x |x> C_x|r0>, whose walker marginal is
    Sum a_x conj(a_y) <C_y r0, C_x r0> |x><y| = d_C Phi_1(sigma_k); for f=0, C|r0> does not depend on x, giving d_C sigma_k.
    In reading (i) U then acts in the same tick ((d) with Y = I on the rest). Then (c) and (d) give (2). (3) is (2) with
    t = k+1+Wn.  QED

## Predicates (d8_check.py, run1; d8_followup.py, followup1). Fourth-root gains, N in {2,4}, d in {1,2,4},
## |R| in {2,4}, d_C in {1,2,4}, L = max(k+1, N(N-1)+2), 75 cases, 63 qualifying (12 perturbed A fail H, skipped)
P0 control PASS. P1 class (both readings) 63/63 PASS. P2 reading (i), all t <= k+L, 63/63 PASS. P3 reading (ii) 63/63 PASS.
P4 FAIL as worded (13/63): it claimed the f=0 reference for t up to k+L+1; all 50 failures are reading (ii) at t = k+L+1
   only, where the f=0 block fires again and skips a second walker tick. Predicate over-claimed; kept.
P5 PASS: second firing at t = k+L+1 changes the state in 29/63.
P6 FAIL as worded (0/49): a firing at tick 1 on a sharp walker start is invisible (Phi of a diagonal state is itself),
   so the control was not forced. Follow-up P6b (L = k, check at t = k+1): differs in 10/16 PASS.
P7 (L = Wn, k = 1, last window state): differs in 15/16 PASS (window of D8' is not over-long by a tick).

## Not proved
Necessity of L >= k+1 (only P6b witnesses); padding to lcm(d, d_C) instead of d*d_C; F3 itself (used, not re-proved).
