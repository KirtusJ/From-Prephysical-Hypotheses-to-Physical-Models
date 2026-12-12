# When many surviving records suppress a phase

**G6 candidate ontology — givens and stipulations, partial v0.1.** A finite observer who loses access to many records can see the same statistics as an unread mixture. How fast that happens depends on correlations *between* the records. The comparison below adds calibrated coherent preparations, local readers and the quantum probability rule to the candidate. It tests one identification of signed marks with a physical memory. It leaves the single outcome, the preparation law, the observer's physical access and the persistence of the marks as inputs.

## A quantitative criterion available to a finite observer

Prepare a balanced superposition of paths with pure conditional record states. Keep the pointer and an accessible subsystem, and let \(L\) denote the remaining record. Against the corresponding incoherent mixture, the trace distance on the retained degrees of freedom is exactly \(F(\rho_L^+,\rho_L^-)/2\), using root fidelity. Indeed the difference consists of off-diagonal blocks \(T/2,T^\dagger/2\), where \(T=\mathrm{Tr}_L|E_+\rangle\langle E_-|\). The singular values of \(T/2\) occur twice. Maximizing the overlap over an accessible relative-arm unitary gives \(\|T\|_1=F\) by Uhlmann's theorem. This also gives the largest recoverable fringe amplitude \(F\). Discrimination against the mixture and discrimination of opposite phases have different factors of two. [Specified access and sharpness](access.md) · [Watrous, Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/)

Suppose the lost records admit a common read whose real statistic \(M\) has means \(m_\pm\) and standard deviations \(\sigma_\pm\) on the two sharp preparations. Write \(B=\sum_x\sqrt{P_+(x)P_-(x)}\). A measurement can increase root fidelity, so \(F\le B\). For \(\Delta=|m_+-m_-|>0\),
\[
B \le \frac{\sigma_++\sigma_-}{\sqrt{\Delta^2+(\sigma_++\sigma_-)^2}} .
\]
To see this, use the real unit vectors \(v_\pm(x)=\sqrt{P_\pm(x)}\). In \(\Delta B\), insert and subtract \(\langle v_+|M|v_-\rangle\). The vector \((M-m_+)v_+\) is orthogonal to \(v_+\). Its inner product with \(v_-\) has magnitude at most \(\sigma_+\sqrt{1-B^2}\). The other term obeys the analogous bound. Squaring and rearranging gives the formula. This is Nishiyama's sharp moment inequality for the Hellinger distance. A fixed nonzero separation and vanishing average-read variances imply that every measurement on the retained systems approaches its mixture statistics. The equality for trace distance here concerns a balanced preparation and includes the retained path. [Nishiyama, Theorem 1](https://arxiv.org/pdf/2010.13548#page=2)

For conditionally independent binary readers, each correct with probability \(3/4\), the full product read gives \(B=(\sqrt3/2)^n\). Pairwise independence gives the same individual accuracy and the same variance \(3/(4n)\) for the sample mean of the signs. It implies only the moment ceiling \(B\le\sqrt{3/(n+3)}\) by this argument. If every output repeats one common noisy bit, \(B=\sqrt3/2\) for every \(n\). These overlaps can all be realized as physical overlaps in the finite pure-branch comparison by using positive square-root amplitudes in an orthonormal read basis. Coherent access to additional copies of the preparation seed changes which degrees of freedom are lost.

## A pairwise-independent counterexample with sharp asymptotic rate

Let \(n\) be divisible by four. Draw \(R=1/2+2/n\) with probability \(\beta=3n/[8(n+2)]\) and \(R=1/2\) otherwise. Independently draw a sign with mean \(+\eta\) or \(-\eta\) on the two branches, where \(\eta=(1/2)/\mathbb E R=(2n+4)/(2n+7)\). Draw uniformly among the words with signed sample mean equal to that sign times \(R\). Those words exist on the binary grid, including at \(n=4\).

The first two moments of the sample mean are \(\pm1/2\) and \(1/4+3/(4n)\). By exchangeability every reader is correct with probability \(3/4\) and every pair of reader signs has product expectation \(1/4\), which gives their exact conditional independence. Reflection interchanges equally large word layers on the two branches. Summing their overlaps gives
\[
B=\sqrt{1-\eta^2}=\frac{\sqrt{12n+33}}{2n+7}\sim\sqrt{3/n}.
\]
Thus *every* one- and two-reader calibration can agree with the exponential product model while retaining the full leading coefficient allowed by the moment bound. Each finite panel defines its own exchangeable preparation.

A second example uses a single consistent classical process across panel sizes. Take independent uniform \(U,V_1,V_2,\ldots\) in the four-element field. For each finite-support label \(i\) let the detector error be \([U+i\cdot V=0]\). Any two distinct affine forms are jointly uniform, so distinct errors are pairwise independent at error probability \(1/4\). On the \(n=4^d\) labels in the first \(d\) coordinates a nonconstant affine form has exactly \(n/4\) zeros. If the restricted slope vanishes, the error word is constant. Only the two constant words belong to both branch supports after flipping the input sign. Their probabilities are \(3/(4n)\) and \(1/(4n)\), interchanged between branches. Hence \(B=\sqrt3/(2n)\) at these horizons. This gives polynomial overlap for a nested sequence of *classical* record laws. Lifting each finite panel to square-root amplitudes establishes finite physical examples; coherent consistency across all horizons requires specifying the dynamics and the seed. [Exact check of both constructions](check_moments.py)

## What physical records can establish

* [Four coherently marked paths](four_paths/README.md) gives the exact return under a measurement and classical feedback, then compares it with reversing the joint writer. The marker can be fully accessible in both experiments.

* [Access and reversal](access.md) gives a four-setting discrimination experiment. An inaccessible orthogonal mark can make every recoverable fringe vanish without changing any of the sharp input counts.
* [Geometry of compatible readers](geometry.md) checks the rectangular Shor code and gives the full decoder for every authorized subset. Riedel's crossed families already show why the number of fragments cannot by itself select a unique recorded quantity. [Riedel, Appendix C](https://arxiv.org/pdf/1608.05377)
* [Photonic measurements](optics.md) uses the 160 printed entries in Chen and colleagues' supplement. At low pump power, 302 of 312 accepted computational-basis trials gave four equal bits, while four separate settings supported a global coherence of 0.9171. Sample selection, coherent access and elapsed retention time are distinct experimental conditions. [Chen et al., Supplementary Table S1](https://arxiv.org/abs/2606.26910v3)

The concrete discriminator is a joint calibration of the lost fragments together with a controlled, all-launch partial reversal. A pair-calibrated product prediction can be rejected through the aggregate phase dependence. Agreement over one finite preparation and access interval does not establish permanent selection of a single outcome. The working candidate remains partial.
