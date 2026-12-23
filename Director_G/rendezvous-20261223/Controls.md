# Tests of the hypotheses and the sharpness constructions

## A defective generator with five distinct reversals

An objection was that the coefficient of the fastest squared mode might have to be nonnegative. Another was that the five zeros might move out of any finite time window as the basis is adjusted. Here is a finite case from the Claude review, with the arithmetic checked independently in [controls.py](checks/controls.py).

Set $p=2^{24}$, $d=2^{20}$, and

$$
J=\begin{pmatrix}-2&1&0\\0&-2&0\\0&0&-2-\log 2\end{pmatrix},\quad
G=\begin{pmatrix}1&0&m\\0&1200&n\\m&n&1\end{pmatrix},\qquad
m=-\frac{d}{p-1},\quad n=\frac{8d+70pm}{p-1}.
$$

Take $S^TS=G$, $A=SJS^{-1}$, $u=(0,1,p)^T$, $v=(-70,1,-1)^T$ and $r_\pm=S(u\pm v)/(2p)$. The exact leading minors of $G$ are positive. Those of $GJ+J^TG-\operatorname{tr}(J)G$ are positive when $\log 2$ is replaced by either $1/2$ or 1. The matrix depends affinely on this parameter and the positive definite cone is convex. Integrating $1/x$ from 1 to 2 puts $\log 2$ strictly between these bounds. Thus this is an admissible unital qubit with a unique steady state. The code checks both initial radii.

The physical squared Bloch-radius difference, multiplied by $p^2e^{4t}$, is

$$ f(t)=t^2-70t+1200-2^{20}(t-8)2^{-t}-2^{24}4^{-t}. $$

The last coefficient is the product of two signed coordinates. It need not be positive. The factor $p^2e^{4t}$ is only for inspecting signs. It does not amplify the physical readout.

| Time | Value or sign of $f$ |
|---:|---:|
| 1 | $-523157$ |
| 6 | $+29488$ |
| 10 | $-1464$ |
| 20 | $+12320767/65536$ |
| 35 | negative |
| 50 | positive |

One sign change lies in each consecutive interval, and the six-dimensional bound makes them simple and exhaustive. In a subsequent challenge Claude incorrectly obtained a positive value at 1 by dropping $-2^{24}/4$. Feeding back the exact signs led to a retraction. The replay evaluates both propagated quadratic forms before comparing with the displayed expression.

## A single Jordan chain of length three

The centered polynomial $(s+4)(s+1)(s-2)(s-3)=s^4-15s^2+10s+24$ uses $s=t-5$. In the length-three construction of [the classification](Classification.md), take $L=16$, common rate 1 and $\epsilon=1/2048$. The replay checks both positivity conditions and verifies the degree-four identity at eleven integer arguments. The four ties are $1,4,7,8$. This example includes a negative quadratic coefficient while the Gram matrix is positive.

## A time-dependent counterexample to a stronger inference

If the generator is allowed to vary, even diagonal decay with strictly positive instantaneous noise rates permits infinitely many reversals. Consider a fixed Pauli basis with

$$
 A(t)=-\operatorname{diag}\left(2+\tfrac12\cos t,\ 2-\tfrac12\cos t,\ 2\right),\qquad d=0.
$$

Its Kossakowski matrix in our convention is $\operatorname{diag}(2-\cos t,2+\cos t,2)/4$. It is positive definite. The generators commute and share stationary state $I/2$. Every propagator from $s$ to $t\ge s$ is the exponential of an integral with nonnegative Pauli weights. In particular the evolution is completely positive and divisible. See the standard [time-local Pauli channel formulation](https://arxiv.org/abs/1803.09980).

For $r_+(0)=e_1$ and $r_-(0)=e^{-1/2}e_2$,

$$\log(D_+(t)/D_-(t))=\tfrac12-\sin t.$$

The crossings at $\pi/6+2\pi n$ and $5\pi/6+2\pi n$, $n\ge0$, are strict. Every instantaneous matrix is real symmetric. Consequently observing six order reversals would contradict the conjunction of the qubit, fixed real generator and observation assumptions. It would not by itself diagnose a complex mode, memory effects, or a failure of complete positivity.

## Dependence on the readout

For the unital examples the comparison also survives replacing trace distance by any strictly increasing function of the Bloch radius. In particular the eigenvalues $(1\pm|r|)/2$ give relative entropy to $I/2$ with derivative $\tfrac12\log((1+|r|)/(1-|r|))>0$ for $0<|r|<1$. This preserves the **order**. No numerical visibility bound for a different readout is inferred from that fact. For a general nonunital channel the target state supplies an additional direction.
