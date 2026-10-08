# Stage note: the weak allocation channel

Unit: Ising 3.3.6. Date: 2026-10-09. Development stage frozen; complete nonparticipant review **PASS**.

The current derivations are preserved in [weak-allocation-observation.md](../work/weak-allocation-observation.md), (WA1)–(WA23), including (WA22a). The coordinator supplied the BSC seed and source-adapted normalization; the query-bridge contributor independently checked them and added the exact coordinate increment and the all-strength odd lower bound.

## Quantitative result retained

For independent channel outputs with mean \(\sqrt t\,u_iq_i\), define \(\mathcal D_I(t)=1-E(f_tg_t)\). The actual posterior is the original allocation law tilted only by finite linear fields, so FKG gives \(0\le\mathcal D_I(t)\le\delta\). Adding one channel coordinate has the exact nonnegative increment

\[
r_i E\left[
\frac{\operatorname{Cov}(f,q_i\mid\xi_{-i})
[-\operatorname{Cov}(g,q_i\mid\xi_{-i})]}
{1-r_i[E(q_i\mid\xi_{-i})]^2}
\right].
\]

The resulting derivative formula retains these genuine posterior covariances. It is not an empty-history replacement.

The proposed finite Taylor coefficients were reconstructed by the exact likelihood Fourier expansion. They are
\(A=\sum u_i^2s_i^2\) and
\(B=\sum_{i<j}u_i^2u_j^2(2c_{ij}s_is_j+\ell_{ij}^2)\), with
\(\mathcal D_I(t)=tA-t^2B+O_I(t^3)\).
Under \(\|D_ucD_u\|\le1\), \(B\le3A\), and the leading even-variance coefficient is at most \(2A\).

The stronger odd result does not require a Taylor remainder: the actual output covariance is \(\Sigma_t=I+t(D_ucD_u-D_u^2)\), and its covariance with the odd posterior is \(\sqrt t\,(u_is_i)_i\). Bessel/linear projection gives

\[
E d_t^2\ge t\,(u s)^T\Sigma_t^{-1}(u s)
\ge\frac{tA}{1+t}.
\]

Thus the central remaining target is a graph/window/source-independent bound
\(\operatorname{Var}m_t\le K_{\rm ev}t^2A\) at uniformly small positive \(t\). This has not been proved. The scalar \(K_{\rm ev}\) is distinct from the normalized covariance matrix.

## Source normalization retained

On the indices where \(s_i>0\), the coordinator's choice
\(u_i^2=s_i/(cs)_i\) is valid. The vector
\(z_i=\sqrt{s_i(cs)_i}\) is a positive eigenvector of \(D_ucD_u\) with eigenvalue one; conjugating by \(\operatorname{diag}z\) gives a stochastic matrix, and the operator norm is one. It gives

\[
A_{\rm ad}=\sum_i\frac{s_i^3}{(cs)_i}
\ge\frac{(\sum_i s_i^2)^2}{s^Tcs}
\ge\frac{\sum_i s_i^2}{\max_i\sum_jc_{ij}}.
\]

No optimality among diagonal normalizations is claimed. The resemblance to an augmented-current intersection denominator does not provide the missing reverse transfer to the physical deficit.

## Attempts that have not closed

The physical zero-field pairing recursion extends the two-bit estimate to
\(\operatorname{Cov}(X^2,\sigma_S)
\le2\sum_{i<j\in S}b_ib_jG_{S\setminus\{i,j\}}\).
It controls exact numerator coefficients but not their posterior denominator uniformly.

The odd coefficients also obey
\(E(dq_S)\le(\sum_{i\in S}\sqrt{s_i}G_{S\setminus\{i\}})^2\).
The coordinator and query contributor independently derived both all-order bounds before exchanging their final forms. This is development agreement, counted once, not an independent review.

Global color reversal gives the useful pointwise bound
\(Z_t(\xi)\ge\prod_i\sqrt{1-tu_i^2}\).
Its constant can deteriorate with \(\sum_i u_i^2\), which the operator hypothesis does not bound over growing windows. Replacing the inverse density by this bound does not yield the desired scale-independent estimate.

Monotonicity of \(\mathcal D_I\) does not control its third and higher derivatives. The finite second-order bound is not being extrapolated to a fixed positive strength. A conditional covariance comparison under the observed random allocation fields also remains unproved; the zero-field Wick recursion is not such a comparison.

The parallel Gaussian-observation development studies the analogous conditional third-cumulant control. Its random-field estimate is likewise a separate task and is not assumed here. No actual Ising counterexample to the uniform even-mode bound has yet been found. No broad scan or repetition of the closed tree-threshold calibration was used.

All identities have their fixed finite-window critical passage and fixed summable-source order stated in the main file. This stage record preserves the open quantitative step rather than claiming a macroscopic lower bound. The endpoint contributor's complete [nonparticipant review](weak-allocation-observation-review.md) passed without mathematical revision; the coordinator's prior read remains a joint-development check. Only review metadata was updated afterward. New attempts at the unresolved uniform bound will use a separate file.
