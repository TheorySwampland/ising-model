# Review of source-strength continuation

Date: 2026-10-06. This is an independent review of [source-strength-continuation.md](source-strength-continuation.md), including the complete version written after the initial algebra checks. The unit entry and input documents were read in full earlier in this task. Old units remain read only. No commit was made by this review.

## Verdict

The continuation theorem passes this review under its explicit hypotheses: bounded covariance operator norm, matched density and source-mark \(W^{1,p}\) bounds at each fixed finite strength, source fourth moments, and true linear-predictor fourth moments. An original-source mean-square linearity anchor on an open positive-strength interval then extends to every fixed finite strength.

The proof does not assume that the complete likelihood converges, does not discard the score correction, and proves strong residual convergence. It uses a strength interval, or an anchor set with an interior accumulation point, rather than a single weak-strength anchor.

The smoothing exponent was tightened during review: the actual written proof chooses smoothing for the smaller interpolated anchor exponent \(r>1\), not merely the terminal exponent \(p>r\). With that correction, no unresolved mathematical error was found in the reviewed argument.

## Degradation and residual identity

At terminal strength \(B\), set \(K=BC_N\), \(R=I+K\), and let \(d\) be the terminal whitened linear coefficient. For relative strength \(0<s\le1\),

\[
T_s=\sqrt s\,(I+K)^{1/2}(I+sK)^{-1/2},
\qquad a_s=T_sd.
\]

Gaussian channel degradation gives noise covariance

\[
I-T_s^2=(1-s)(I+sK)^{-1}.
\]

Because \(T_s\) is real symmetric, its Gaussian Mehler channel is reversible with respect to standard Gaussian measure. Thus it acts on both the likelihood and the unchanged source-marked likelihood:

\[
h_s=\Gamma(T_s)h,\qquad g_s=\Gamma(T_s)g.
\]

For any real symmetric contraction \(T\), Gaussian integration by parts gives

\[
\Gamma(T)[(d\cdot z)h]
=(Td\cdot z)\Gamma(T)h
+((I-T^2)d)\cdot\Gamma(T)\nabla h.
\]

Consequently

\[
b_s=\Gamma(T_s)\left[b_1+((I-T_s^2)d)\cdot\nabla h\right].
\]

The extra score term is real and is retained in the main proof. The equality \(b_s=\Gamma(T_s)b_1\) would generally be false.

For scalar smoothing, the exact product rule is

\[
P_\rho[(a\cdot z)f]
=\rho(a\cdot z)P_\rho f
+\frac{1-\rho^2}{\rho}\,a\cdot\nabla P_\rho f.
\]

The factor \((1-\rho^2)/\rho\) and its sign in the proposed \(F_N\) formula are correct. Setting \(h_0=P_\eta h\), \(g_0=P_\eta g\), and \(\rho=\eta\theta\) gives exactly

\[
\begin{aligned}
P_\rho b_s={}&\Gamma(\theta T_s)g_0
-\rho(a_s\cdot z)\Gamma(\theta T_s)h_0\\
&-\frac{1-\rho^2}{\rho}
a_s\cdot\nabla\Gamma(\theta T_s)h_0.
\end{aligned}
\]

All these identities are valid for the finite experiments. Their use does not require a Gibbs interpretation of a projected observation.

## Anchor and smoothing exponent

The source residual satisfies the exact identity

\[
\|b_{N,\alpha}\|_{L^1(\gamma)}
=E_{P_{N,\alpha}}|e_{N,\alpha}|.
\]

Thus the assumed mean-square source anchor gives residual convergence in \(L^1\). From the terminal matched \(L^p\) bounds, real Mehler contraction, bounded \(|a_s|\), Gaussian moments, and Hölder, the residuals are uniformly bounded in every \(L^q\) with \(1<q<p\), uniformly over \(0<s\le1\). Interpolation gives strong \(L^r\) convergence on the anchor interval for \(1<r<q\).

Choosing \(\eta^2\le r-1\), followed by any spare \(0<\theta<1\), is sufficient for both operations:

* \(P_\eta\) maps the terminal \(L^p\) density and mark into uniformly bounded \(L^2\) families.
* \(P_\rho\), with \(\rho=\eta\theta\), maps the vanishing anchor \(L^r\) residual into a vanishing \(L^2\) residual.

Choosing only \(\eta^2\le p-1\) without a further condition on \(\rho\) would not prove the second step. The final written proof avoids this issue.

## Uniform complex domain

The eigenvalues of \(T_s\) are

\[
t_\lambda(s)=
\sqrt{\frac{s(1+\lambda)}{1+s\lambda}},
\qquad 0\le\lambda\le\kappa_B.
\]

For a compact real interval \([\varepsilon,1]\), the denominators stay away from zero, and the square-root branch positive on the real interval extends analytically to a common complex neighborhood. At real \(s\), \(|t_\lambda(s)|\le1\). The spare factor \(\theta<1\) and compactness of \([\varepsilon,1]\times[0,\kappa_B]\) therefore give a connected complex tube \(\Omega\) and a number \(\tau<1\) such that

\[
\sup_N\sup_{s\in\Omega}\|\theta T_s\|\le\tau.
\]

Each matrix is diagonalizable by a real orthogonal matrix, even when \(s\) is complex. Its complex operator norm is the maximum modulus of these scalar eigenvalues. There is no hidden dimension factor. Moreover \(|a_s|\le\|T_s\||d|\) is uniformly bounded, since \(|d|^2\le EU_N^2\).

## Holomorphic operator bound

On Hermite degree \(n\), second quantization acts by the symmetric tensor power \((\theta T_s)^{\otimes n}\), with norm at most \(\tau^n\). A Gaussian gradient contributes a factor \(\sqrt n\). Multiplication by \(a_s\cdot z\) is the sum of the creation and annihilation maps between adjacent degrees, with factors bounded by \(|a_s|\sqrt{n+1}\).

Therefore the three operators in the smoothed residual formula are uniformly bounded on \(L^2\). Their tails after chaos degree \(m\) tend to zero in operator norm, bounded by a constant times

\[
\sup_{n>m}\sqrt{n+1}\,\tau^n.
\]

For multiplication, adjacent-degree overlaps require only a fixed numerical factor, not the observation dimension. The same estimate applies on compact subsets of the common complex tube. Each truncated operator is holomorphic there, so operator-norm convergence proves holomorphy of the full operators and uniform \(L^2\) bounds for \(F_N(s)\).

This justifies the complex continuation without any complex-parameter \(L^p\) Mehler theorem and without extra unsmoothed derivatives.

## Strong norm propagation

The main note's varying norming-functional argument is valid and is stronger than testing against a fixed family of linear functionals.

If \(\|F_N(s_*)\|_2\) did not tend to zero, choose a subsequence and norm-one complex functionals \(L_N\) with \(|L_NF_N(s_*)|\) bounded below. The scalar functions \(L_NF_N(s)\) are uniformly bounded and holomorphic on the common connected domain. Montel's theorem gives a locally uniformly convergent subsequence. The anchor gives its limit zero on a nondegenerate interval, hence zero everywhere by the identity theorem. This contradicts the bound at \(s_*\).

The argument remains valid for varying finite-dimensional Gaussian Hilbert spaces. It requires neither a compact embedding of Gaussian chaos nor norm convergence of the covariance operators. It proves \(\|F_N(s_*)\|_2\to0\), rather than merely weak convergence.

## Removal of smoothing

At the fixed target strength, let \(p_*>1\) be its available matched Sobolev exponent, and choose \(1<v<\min\{p_*,2\}\). The product rule

\[
\nabla(\ell h)=d h+\ell\nabla h
\]

and Hölder show that \(b=g-\ell h\) is uniformly bounded in \(W^{1,v}\). Every Gaussian moment of \(\ell=d\cdot z\) is bounded uniformly because \(|d|^2\le EU_N^2\). The loss from \(p_*\) to \(v\) is sufficient; no second derivative is needed.

The strong smoothed \(L^2\) limit is also a strong \(L^v\) limit. Embed the finite Gaussian spaces cylindrically in a common isonormal space and apply the inherited backward Sobolev lemma. Its zero-anchor conclusion is zero by OU injectivity. The result is \(\|b_{N,\alpha_*}\|_{L^v}\to0\).

This step uses the inherited lemma within its already stated hypotheses; the full external analytic-semigroup proof was not redundantly recertified here.

## Return to the true law

The exact \(L^1\) identity immediately gives

\[
E_{P_{N,\alpha_*}}|e_{N,\alpha_*}|
=\|b_{N,\alpha_*}\|_1\longrightarrow0.
\]

Posterior Jensen bounds the true fourth moment of the conditional source mean by \(EU_N^4\). Together with the assumed, independently available linear-predictor fourth moment, it gives a uniform fourth moment for \(e_{N,\alpha_*}\). Interpolation then yields

\[
E e_{N,\alpha_*}^2
\le(E|e_{N,\alpha_*}|)^{2/3}
(E e_{N,\alpha_*}^4)^{1/3}\longrightarrow0.
\]

There is no inverse-likelihood integrability step and no need for \(h_{N,\alpha_*}\to1\).

## Scope

The target strength and a compact subinterval of the anchor interval can always be placed below one larger finite terminal strength \(B\). Thus the proof covers every fixed positive strength while allowing all exponents and constants to depend on \(B\) or on the target. It supplies no uniform estimate as strength tends to infinity and no limit exchange with the lattice mesh.

For natural plane readouts, the presently proved operator and Schatten-three budgets give the Sobolev hypotheses only in the stated sufficient range \(1/2<\Delta<2/3\). The direct small-strength spatial criterion itself has the wider range \(1/2<\Delta<1\); this continuation argument does not remove its additional budget requirement.

The spatial translation modulus remains a hypothesis. If it is available separately at every strength in an open interval, the continuation theorem removes the further all-strength source-posterior gap in that conditional program. It does not prove the modulus or microscopic boundary saturation.
