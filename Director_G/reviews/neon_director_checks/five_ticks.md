# Five free ticks for a first-tick mark on four vertices

Start at one sharply resolved vertex $x$. The fixed free step is $U=A/\sqrt2$, with four vertices, two nonzero entries in each column, fourth-root gains and $A^\dagger A=2I$. After one tick the walker occupies vertices $a,b$. A single vertex-controlled mark multiplies the $ab$ coherence by a complex overlap $g$ in the unit disk. Read just the launch vertex after each candidate free lag, using freshly prepared runs for each read. Five is the minimum uniform horizon for detecting every change $g\ne1$ in this experiment. A finite physical effect size follows once the strength of the mark is specified.

Define the Gaussian integer
\[
z_t=A_{ax}\overline{A_{bx}}(A^t)_{xa}\overline{(A^t)_{xb}} .
\]
The marked minus unmarked return difference is $2^{-t}\operatorname{Re}[(g-1)z_t]$. One real nonzero $z_t$ forces $g=1$ if the discrepancy vanishes. Two noncollinear $z_t$ also force $g=1$. When all coefficients so far are zero or lie on a single nonreal line, some $g\ne1$ in the disk leaves all those returns unchanged. For a nonreal representative $z$, take $g=\bar z/z$. A detection horizon refers to the full prefix of observation times.

Any two column supports must coincide or be disjoint, since overlap on one entry forbids orthogonality. Both complementary supports occur twice, by the row norms. The canonical row-pair partition has three choices. Assignment of two columns to the pair containing row zero has six. Each resulting two-by-two block has $4^3=64$ choices because its fourth entry is fixed by orthogonality. This gives $3\cdot6\cdot64^2=73{,}728$ distinct carriers and 294,912 launches. Independent implementations obtained the same horizon counts. The repository checker constructs the blocks directly and propagates integer real and imaginary parts.

| Shortest sufficient prefix of positive lags | Carrier/launch pairs |
|---:|---:|
| 1 | 49,152 |
| 2 | 122,880 |
| 3 | 61,440 |
| 4 | 36,864 |
| 5 | 24,576 |

An extremal matrix is
\[
A=\begin{pmatrix}1&0&1&0\\1&0&-1&0\\0&i&0&1\\0&-i&0&1\end{pmatrix}.
\]
Launch at vertex zero and copy which of the first two vertices is occupied into orthogonal pointer states, giving $g=0$. At free lags $0,1,2,3,4$ both runs have launch probability $1/2,1/4,1/4,1/8,1/8$. At lag five the unmarked probability is $1/16$ and the copied probability is $3/16$. A phase flip $g=-1$ gives $5/16$ at that lag. The full endpoint distribution can already distinguish this phase flip at lag two. This accounts for the difference from the full-vertex check in the Z5 G4 record. [Pinned challenger](https://github.com/KirtusJ/From-Prephysical-Hypotheses-to-Physical-Models/blob/4c81a9773558b00c09b987a7d9f22731d8647cc8/Director_Z/findings/Z6-12_fixed_walk_visibility/challenger/attempt1/chal2.py#L58-L59)

### Sensitivity

Across these five lags the largest absolute difference is always at least $(1-\operatorname{Re}g)/12$. For an orthogonal copy the sharp floor is $1/8$. To verify the first bound set $h=1-\operatorname{Re}g>0$, $s=\operatorname{Im}g/h$ and $(u_t,v_t)=2^{5-t}(\operatorname{Re}z_t,\operatorname{Im}z_t)$. The largest difference divided by $h$ is $\max_t|u_t+s v_t|/32$. Given a target $L$, each nonhorizontal line yields an interval of allowed $s$ from $|u_t+s v_t|\le L$. All intervals intersect exactly when every pair intersects. This puts the minimum of the maximum at the largest of the horizontal $|u_t|$ and the pair values $|u_t v_j-u_j v_t|/(|v_t|+|v_j|)$ for $v_t v_j\ne0$, before dividing by 32.

There are 42 distinct five-lag coefficient lists. The smallest coefficient is $1/12$. For the matrix above take $g=(1+3i)/10$. It attains the bound with largest difference $3/40$. This last sharpness statement allows any physical Gram overlap in the disk. The fully distinguishable pointer witness uses an ordinary controlled permutation. The probabilities are population predictions. A laboratory still needs precision adequate to resolve the predicted difference.

The executable compares the complete enumerated table with the literal table in Lean. Lean 4.19.0 verifies the uniform inequalities for every listed row and every disk overlap and checks equality cases. The finite enumeration and identification of the Gaussian coefficients with physical return probabilities are outside that formalization. Two other same-family reviewers obtained the horizon independently using separate integer recurrences. [Enumeration and physical witness](return_cutoff.py) · [Lean certificate](FiveTickReturn.lean) · [Director review](README.md)
