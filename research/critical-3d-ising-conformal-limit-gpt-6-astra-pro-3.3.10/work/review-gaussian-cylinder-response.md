# Independent review of the complete Gaussian cylinder remainder

Unit **Ising 3.3.10**, batch 08. Reviewer: /root/conditional_ward.
Author reviewed: root / Lacia. Date: 2026-10-09.
Manuscript: [gaussian-cylinder-response.md](gaussian-cylinder-response.md),
GC1–GC26 and every unnumbered proof, source and scope paragraph.

**Verdict: PASS.** No mathematical correction was required.
One scope clarification was requested and read back: \(Z_a\) is
deterministic and real, as in CW, so the displayed \(R^2\) is its
ordinary conditional variance. The author added that sentence.

This is a complete nonauthor derivation review, not a blind review.
Root shared the candidate covariance-interpolation route before writing
the proof; the reviewer shared the independently differentiated actual
Hessian and the possibility of retaining the GS lower projection after
subtracting degree zero and one. Root then supplied the complete proof,
including its finite Gaussian space, endpoint justification, conditional
upper bound and preserved heat smoothing. The review reconstructs those
arguments directly and does not use CG's separate characteristic
remainder estimate as a premise for GC.

## 1. The projection is in the correct Gaussian space

The prescribed critical free NN spin state, fixed
\(\lambda>6\beta_c\), infinite inverse \(C=B^{-1}\), corrected
\(K=M-\kappa D\), and same-tensor trace subtraction \(L\) are retained.
The proof never substitutes a finite-box inverse or a different
auxiliary equilibrium.

After conditioning on all original spins, \(J\) is a function of a
finite collection of Gaussian linear forms even though each
\(\psi_x=(C\phi)_x\) uses an infinite convolution.
The spans of the finitely many coefficient vectors are finite
dimensional in the covariance Hilbert space. Adding the finitely many
test sources preserves that property. An orthonormal basis eliminates
any redundant listed forms, so positive-definite finite Gaussian
density calculations are legitimate for \(t<1\).

For every deterministic \(h\in\ell^2\),
\[
 E_\xi[J\,\xi(h)]
 = E_\xi[\nabla_\phi J]^TBh
 = E_\xi[(\ell^T\xi)\xi(h)] .
\]
Thus the first projection is \(\ell^T\xi\), not
\((B\ell)^T\xi\), and GC6 removes exactly all conditional degree-zero
and degree-one components. Infinite-coordinate representations cause
no domain problem: all relevant coefficient vectors are in \(\ell^2\)
and the finite Gaussian forms have all moments.

The coefficients may depend on the entire original spin; fixing those
spins before every estimate is what permits arbitrary bounded
original-spin records afterward. It does not permit Gaussian-dependent
records.

## 2. Two covariance derivatives, including the endpoint

For a finite standard Gaussian pair \((z,z')\) with cross covariance
\(tI\), the Fourier transform of its density is
\[
 \exp\{-\tfrac12(|k|^2+|k'|^2+2t\,k\cdot k')\}.
\]
Differentiating in \(t\) multiplies it by \(-k\cdot k'\).
This is also the Fourier multiplier of
\(\sum_j\partial_{z_j}\partial_{z'_j}\).
Consequently one cross-covariance derivative differentiates each of
the two factors once, with coefficient one. In particular there is no
\(1/2\), since the two symmetric off-diagonal covariance entries change
together.

For the present source form, contraction with the original covariance
is \(B(Cf)=f\). Two applications therefore give precisely
\[
 {\cal H}''(t)=b_a^2\sum_{p,q}
 E[(D_{f_p^a}D_{f_q^a}J)(\xi)
                    F_{pq}(X+W(\xi_t))].
\]
Only two derivatives of \(F\) are required. A bounded \(C^2\) function
and its first two derivatives may first be mollified; convergence on
compact sets, uniform derivative bounds and Gaussian tails justify
the passage to the stated class. Polynomial growth of \(J\) and its
derivatives is sufficient.

At \(t=0\), independence gives
\({\cal H}(0)=J_0 E F(X+W)\).
The first derivative is
\[
 b_a\sum_p(\ell^Tf_p^a)\,E F_p(X+W),
\]
which is the exact pairing of \(P_1J\) with \(F(Y)\), by one Gaussian
integration by parts. Subtracting these two terms is therefore the
correct projection subtraction.

The degeneracy at \(t=1\) is treated properly. The explicit coupling
\(\xi_t=t\xi+\sqrt{1-t^2}\xi'\) has a continuous limit in every
relevant finite Gaussian form. Bounded \(F\) and integrable \(J\)
give convergence of \({\cal H}(t)\). The actual Hessian estimate is
uniform in \(t\), so Taylor's integral formula can first be applied on
\([0,s]\), then passed to \(s\uparrow1\). No inverse of a singular
joint covariance and no endpoint density derivative is used.

This proves GC12 directly, including its weight \(1-t\) and the
eventual factor \(\int_0^1(1-t)\,dt=1/2\).

## 3. Actual Hessian and the \(a^{-4}\) mass

Direct differentiation of the quadratic term gives
\(D_fD_g\mathcal Q_L=f^TCLCg\).
For the complete score the derivative is
\[
\begin{split}
 D_fD_g\mathcal A_K={}&
 (Cf)^TKg+(Cg)^TKf\\
 &-\sum_x\tanh''(\phi_x)f_xg_x(K\phi)_x\\
 &-\sum_x\tanh'(\phi_x)
                       \{f_x(Kg)_x+g_x(Kf)_x\}.
\end{split}
\]
Both quadratic cross terms survive for a general compressible \(K\).
Neither trace constant contributes a derivative.

The pointwise Gaussian mean is bounded uniformly over the complete
spin configuration:
\[
 E_\xi|\phi_y|\le\lambda+6\beta+\sqrt\lambda .
\]
Bounded tanh derivatives, the summable rows of \(C\), and
\(\|f\|_\infty\|g\|_\infty\) therefore give the coefficient-mass estimate
GC15. This estimate does not require smoothness of a source array,
its spatial extent, spin correlations or (M).

The actual \(K\) has fixed row and column degree, \(O(a^{-1})\) edge
entries, \(O(1)\) diagonal entries and \(O(a^{-3})\) active sites.
Its coefficient mass is \(O(a^{-4})\). In \(L=[M,B]-H_\omega\), the
constant-flow \(a^{-1}\) terms cancel, leaving finite-range \(O(1)\)
entries, so its mass is \(O(a^{-3})\). The Hilbert–Schmidt squares are
respectively \(O(a^{-5})\) and \(O(a^{-3})\).

Substituting these facts into GC12 proves GC17 uniformly after fixing
the spin. The bound is
\[
 C b_a^2a^{-4}\sum_{p,q}
   \|f_p\|_\infty\|f_q\|_\infty\|F_{pq}\|_\infty .
\]
For the required normalization the power is \(a^{2-2\Delta}\), which
vanishes for every fixed \(\Delta<1\). The lower bound
\(\Delta>1/2\) is part of the original target but is not needed by this
particular noise estimate. The extension to uniformly bounded
mesh-dependent \(\ell^1\) source arrays is legitimate at each mesh;
it makes no convergence statement about their physical spin fields.

## 4. The conditional variance lower and upper bounds

For the lower bound, the reviewer rechecked the already fully read GS
ordered-pair argument in the new conditioning. Given
\(\mathcal B=(\sigma,\zeta)\), the subtracted
\(J_0+\ell^T\xi\) is affine in the independent \(G\) variables.
Each GS direction \(R_{A_x}(G_x)G_y\) has total \(G\)-degree at least
three. The subtraction is therefore orthogonal to the entire GS
family, including reversed ordered pairs. The full new remainder has
the same projection \(\mathcal P_M\).

Averaging its norm over \(\zeta\) uses the old compact-mean lower bound
\(q_*>0\), uniform in \(\sigma\). This proves GC20. It is not an
identification of projections in the two distinct Gaussian
conditionings.

For the upper bound, the actual gradients in GC21 were differentiated
independently. Each of their four matrix forms is bounded as follows:
\(CK\phi\) uses the \(\ell^2\) operator norm of \(C\) and fixed row
degree of \(K\); \(K^T(\psi-\tanh\phi)\) uses fixed column degree;
the pointwise tanh derivative is at most one; and \(CL\psi\) uses
the fixed range of \(L\). Uniform one-site conditional second moments
then give GC22. No ordinary spin stress covariance is needed.

Applying the first covariance derivative to \(J\) with itself yields
\[
 \operatorname{Var}_\xi J
 =\int_0^1 E[(\nabla J)(\xi)^TB(\nabla J)(\xi_t)]\,dt
 \le\|B\|E_\xi\|\nabla J\|_2^2 .
\]
The first equality follows from the same finite Gaussian density
argument, and the inequality uses the identical two Gaussian
marginals and Cauchy–Schwarz. Orthogonal projection gives
\(E_\xi R^2\le\operatorname{Var}_\xi J\).
Together with the nonzero-\(v\) Riemann-sum lower bound, this establishes
the full conditional \(a^{-5}\) statement of GC24.

This upper bound is stronger in its conditioning than the preceding
unconditional GS upper bound and is proved here on its own terms.

## 5. Heat smoothing and the physical boundary

The covariance \(Q\) of the finitely many \(W\) sources is nonnegative
and may be singular. The heat average \(\mathsf P_QF\) still makes sense
without any inverse. The zero projection contributes
\(J_0\mathsf P_QF\); the first contributes exactly
\[
 b_a\sum_p J_1(f_p^a)\mathsf P_QF_p .
\]
Thus GC26 retains the correct smoothing and first-degree response.
The proof does not multiply a crude \(Q\to0\) bound by an uncontrolled
raw \(J_0\) or \(J_1\).

The tested high-degree component can have a vanishing weak response
and divergent ordinary variance simultaneously. This does not prove
Gaussianity of the physical spin field, a physical stress
counterterm, weak vanishing of the low-degree component, a common
nonzero \(Z_T\), or the signed SCT connecting-region estimate.
The original field-existence, normalization, moments, non-Gaussianity,
OS and complete Möbius requirements remain unchanged.

## 6. Independent source check and read scope

The reviewer read GC1–GC26 in full and reconstructed every estimate.
The complete own-unit CW and GS manuscripts had been read for CG;
their actual matrices and the GS projection were checked again only
where the new GC proof uses them. No numerical checker was run.

For the classical covariance formula, the reviewer independently opened
the [publisher version](https://link.springer.com/article/10.1007/s10959-020-01017-w)
of Felix Voigtlaender's *A General Version of Price's Theorem* and read
Theorem 1, Corollary 1 with its proof, and the complete Fourier proof
in §4. The publisher confirms volume 34, pages 1474–1485 (2021).
Its off-diagonal covariance derivative has coefficient one, whereas
diagonal variance derivatives carry a factor \(1/2\), consistent with
GC10. The required smooth finite-dimensional case was also proved
directly above. No broader distribution-valued theorem is imposed on
the Ising field.

The initial DOI redirect open failed; the direct publisher URL
succeeded. No claim is made to have read the older Price, McMahon or
textbook sources cited by that article. This review is complete for
the actual GC manuscript and has no dependency on an unreviewed
external stress or conformal-invariance assertion.
