# Independent review of the fixed longitudinal filter theorem

Research date: 2026-10-08. Reviewed [longitudinal-filter-obstruction.md](../work/longitudinal-filter-obstruction.md) in full, focusing on the moving test, the mesh exponent, arbitrary deterministic centering, and the ordinary-random-distribution scope. The [all-order moment estimate](../work/line-moment-bound.md) was read for the required uniform test seminorm; its earlier folded-moment proof and the earlier central limit theorem were taken as the separately audited dependencies and were not rerun.

**Verdict: the stated filter theorem and its scope are correct.** No correction is required.

## Moving test

The moment theorem yields, for every finite \(p\), a constant independent of the test and mesh such that

\[
\|Y_a(f)\|_{L^p}\le C_p M_f,\qquad
M_f=\sup_x(1+|x|)|f(x)|,\quad 0<a\le1.
\]

This follows by choosing an even moment at least \(p\), applying the finite-weight estimate to the \(\ell^2\) weights \(\sqrt a f(ak)\), and using \(a\sum_k|f(ak)|^2\le3M_f^2\). The constant therefore applies to \(H_a-H\), not merely to each fixed test separately.

For the fixed finite support of \(b\), the cancellations \(\mu_\ell=0\) for \(\ell<m\) and the integral Taylor remainder give

\[
H_a(x)=a^{-m}\sum_jb_jh(x-aj)
=\frac{(-1)^m\mu_m}{m!}h^{(m)}(x)+R_a(x),
\qquad M_{R_a}=O(a).
\]

The finite shifts are uniformly bounded for \(a\le1\), so the weight at \(x\) is bounded by a fixed multiple of the weight at every remainder point. The same argument after differentiation and with arbitrary polynomial weights gives the claimed Schwartz convergence. Consequently \(Y_a(H_a)-Y_a(H)\to0\) in every finite \(L^p\). This justifies Slutsky and, by telescoping products plus Hölder, the transfer of every finite mixed moment to the moving test. Pointwise convergence for fixed tests would have been insufficient, but the proof uses the stronger estimate correctly.

## Mesh exponent

The exact reindexing is

\[
\begin{aligned}
D_{a,b}(h)
&=a^{-1}\sum_\ell\sum_jb_jh(a\ell-aj)V(\ell)\\
&=a^{m-1}\sum_\ell H_a(a\ell)V(\ell)
=a^{m-3/2}Y_a(H_a).
\end{aligned}
\]

Thus \(a^{3/2-m}D_{a,b}\) has the asserted derivative-of-white-noise limit. The sign \((-1)^m\), the coefficient \(\mu_m/m!\), and the covariance coefficient \(\chi_V\mu_m^2/(m!)^2\) are correct. For any nonzero Schwartz test, the \(m\)-th derivative is nonzero, since the only Schwartz polynomial is zero.

The dimensions \(m+1/2\) are also consistent: a lattice field of dimension \(\Delta\) is smeared with \(a^{1-\Delta}\sum_k\), and the fluctuation balance here requires \(\Delta=m+1/2\). The displacement normalization uses \(\Delta=2\), which no nonnegative integer \(m\) realizes.

## Tightness and centering

For \(m=0,1\), the exponent \(\varepsilon_a=a^{3/2-m}\) is positive and tends to zero. The rescaled variable \(Z_a=\varepsilon_a D_{a,b}(h)\) converges to a nondegenerate continuous Gaussian. Uniform small-interval probabilities then vanish. The proof of this fact via compactness of possible interval centers and Portmanteau is valid: centers escaping a compact set have small mass by tightness, and centers converging along a subsequence would otherwise create an atom of the limiting law.

For every deterministic real \(c_a\) and every finite \(M\),

\[
\mathbb P(|D_{a,b}(h)-c_a|\le M)
\le\sup_x\mathbb P(|Z_a-x|\le M\varepsilon_a)\longrightarrow0.
\]

This proves more than a divergent variance and correctly rules out arbitrary deterministic recentering. The chosen fixed nonzero compactly supported smooth test then excludes tightness in either ordinary \(\mathcal D'\) or \(\mathcal S'\), since evaluation at that test is continuous.

For \(m\ge2\), \(a^{m-3/2}\to0\), while \(Y_a(H_a)\) is uniformly bounded in every finite \(L^p\). The claimed \(O(a^{m-3/2})\) convergence follows. The statement only claims convergence at finite families of tests and does not silently invoke distribution-space tightness. Deterministic centering can at most create a deterministic limit if its own finite-test values converge; it cannot restore nondegenerate random fluctuations.

## Scope

The proof covers one fixed component and one nonzero, mesh-independent, finitely supported real longitudinal filter. The listed exclusions matter: a coefficient depending on the mesh, transverse mixing, nonlinear changes of the observable, or subtraction of contact terms in a Schwinger functional lies outside the theorem. Within the stated class the obstruction to an ordinary nondegenerate displacement random distribution is complete. It does not constrain the original bulk-field problem.

## Review of the component-mixing addendum

The subsequently added section “Mixing both components,” equations (13)–(17), was separately reviewed. **It is correct and extends the obstruction to fixed finite matrix filters without assuming a joint Gaussian limit.** In this extension, mixing the two vector components at the same transverse location is included; shifting the microscopic observable to additional transverse locations remains outside the result.

For a scalar-output filter with coefficient vectors \(b_j\in\mathbb R^2\), each component has vanishing moments below the common first nonzero vector moment. The moving-test proof therefore applies separately to both tests, including when one component of the leading moment is zero. The triangle inequality and componentwise moment estimates give uniform second and fourth moments for their sum. The exact identity \(\mathbb E[V_x(k)V_y(\ell)]=0\), identified by transverse reflection in [vector-response.md](../work/vector-response.md), removes all cross terms. Scalar covariance convergence then gives precisely

\[
\operatorname{Var}(Z_a)\longrightarrow
\chi_V\frac{|\boldsymbol\mu_m|^2}{(m!)^2}\|h^{(m)}\|_2^2>0.
\]

This is a covariance calculation and does not require joint Gaussianity. For an independent copy \(Z_a'\), the difference has second moment bounded below and fourth moment bounded above. Applying Paley–Zygmund to its square gives constants \(r,\delta>0\) such that \(\mathbb P(|Z_a-Z_a'|>r)\ge\delta\) for all small mesh. Because \(\varepsilon_a(D_{a,b}-D_{a,b}')=Z_a-Z_a'\), every fixed interval radius \(M\) and every deterministic center satisfy

\[
\liminf_{a\downarrow0}\mathbb P(|D_{a,b}(h)-c_a|>M)\ge\delta/2
\]

when \(m\le1\). The two-copy union bound is valid uniformly in the centering. This lower escape probability suffices for non-tightness. The addendum correctly avoids the stronger scalar conclusion that bounded-interval probabilities tend to zero.

For \(m\ge2\), the same positive power \(a^{m-3/2}\) multiplies a uniformly bounded finite-\(L^p\) sum, so the finite-test zero limit remains valid. Rowwise application to any fixed finite matrix filter is legitimate: one row with \(m\le1\) prevents tightness of the vector output; if every nonzero row has \(m\ge2\), every output row vanishes at finite tests. A zero row is identically zero. No joint-limit assumption or new distribution-space tightness claim is introduced.
