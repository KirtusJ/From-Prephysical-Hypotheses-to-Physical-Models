# Q13.A · What can stress correlations reveal about scalar fields?

[Read the 32-page study](output/pdf/Q13%20-%20What%20can%20stress%20correlations%20reveal%20about%20scalar%20fields.pdf) · [Source](Stress.tex) · [Assumptions](math/noisemodel.tex) · [Verification limits](math/noisereview.tex)

The [earlier scalar examples](math/fieldnotes.tex) give three preparations on the same classical spacetime. Stress correlations separated them under one common choice of the quantum background. That left open whether an unknown choice could absorb the difference.

**Within the model, it cannot.** The three preparations have analytic mean data. The full order-two stress measurement fixes those mean gradients up to a common orthogonal transformation, even against smooth competitors with different centered covariances. The two-point function of a single stress component would give less information. This is an inverse problem on a prescribed spacetime, with no claim that a gravity detector supplies the stipulated data.

## Results

* Take finitely many free real canonically normalized massless minimally coupled fields in four spacetime dimensions, with smooth means and independent copies of one unknown Gaussian Hadamard background. The [short-distance angular scan](math/noiseangle.tex) counts the copies, including any that are undisplaced, and determines the local gradient Gram. The [analytic result](math/noiseanalytic.tex) only needs the stated jet condition on one side of the comparison.
* For smooth means, use connected stress correlations of all finite orders at mutually distinct points of one connected spacelike Cauchy slice. They determine both the gradients up to one common orthogonal transformation and the mixed derivatives of the centered covariance. On a compact slice a finite order depending on the target suffices. The [remaining ambiguity](math/noisechain.tex) includes additive constants and allowed changes in zero-mode statistics.
* For spatially homogeneous fluctuations with energy at most $E$ per field on a fixed flat torus, the worst required order is comparable to $1+\min(E^{1/4},1/T)$ with time window $|t|<T$. At $T=0$ keep the central slice alone. The [energy bound](math/noiseenergy.tex) uses homogeneity, the [nearly null chain](math/noisetime.tex) does not. A [finite-range state](math/noiserange.tex) and two [localized means](math/noiselow.tex) supply the matching obstruction. The cap refers to excitation energy, with the spatially constant momentum included.

## Why the extra observation helps

Two sites can return the same connected correlation for different reasons. In the [finite example on the cover](math/noiseroots.tex) both readings equal 6 with the stated normalization. A nearby third point gives 2 versus 18. Place it by locating the first zero of a measured angular trace. A purely temporal slot does not supply that scan. Tilted spacelike slots do.

The limit supplies one repeated coefficient without measuring an operator at a coincident pair. [Two determinant tables](math/noisewick.tex) then separate by an [induction on finite sets](lean/NoiseDecode.lean). The Lean result assumes the formal polynomial data and the diagonal implications. The passage from observations to those data and from the tables to the field are analytical arguments.

The [offline PCP-OS guest](guest/Q13_Chains.c) enumerates labelled connected contributions. The [host inverse](guest/check_chains.py) uses determinants and a [second comparator](checks/gaussian_chains.py) computes ordinary moments on positive definite completions. They share host resources. The [numbers](checks/chains.json) test finite identities.

## What this leaves open

The same separated data admit a classical Gaussian comparison. They do not identify a quantum origin. The mathematical count of points in one exact correlation gives no sufficient laboratory precision. The measurement assumptions are much stronger than knowing a mean metric. An apparatus, its calibration, the dynamics connecting stress to the observed geometry and the record of the observation remain to be supplied.

The next question is whether a budget independent of the particular state still controls the required order when homogeneity is removed.
