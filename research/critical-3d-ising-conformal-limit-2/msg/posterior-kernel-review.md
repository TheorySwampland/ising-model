# Review of the covariance compactness obstruction

Date: 2026-10-06. Independent review of the final signed-cross-term construction in [posterior-kernel-compactness.md](posterior-kernel-compactness.md), equations (1)–(15). The review includes the mean MMSE lower bound, cubic envelope, fixed source, conditional realization, and arbitrarily small fixed operator norm. No numerical enumeration or commit was made.

**Verdict: pass.** The construction satisfies all the listed snapshot constraints and retains both a random Hilbert–Schmidt tail and a fixed-source spatial tail. It is a counterexample to the proposed implication from those constraints. Its conditional realization uses a different observation record and is not a counterexample for the Ising prior, an additive independent Gaussian channel, or the original Gaussian-branch spatial criterion.

## Normalization and positivity

Lebesgue measure on \([0,1]^2\) has total mass one, so \(\|\mathbf1\|_2=1\) and \(P_0=\mathbf1\otimes\mathbf1\) is the stated orthogonal projection. The functions \(r_k\) are mean zero, mutually orthonormal, and take values in \(\{-1,1\}\) almost everywhere. Hence \(\Pi_n\) has rank \(n\), is orthogonal to \(P_0\), and its kernel has absolute value at most \(n\).

The identities

\[
q=c+\delta,\qquad q^2-c=b,\qquad
a=\theta=h=b/2,\qquad n\lambda_n=b
\]

hold for the displayed constants. The nonzero block of \(D_{n,J,S}\) is

\[
\begin{pmatrix}\delta&hS\\hS&a\end{pmatrix}.
\]

Its determinant is \(a(\delta-a)>0\), so \(D\succeq0\). The pointwise lower margins in the note are

\[
D(x,y)\ge\delta-a-2h=\frac{29}{160}>0,\qquad
\Delta(x,y)\ge c-b-a-2h=\frac3{160}>0.
\]

Together with \(K=D+\Delta\), these prove both \(0\le D\le K\) and \(0\le\Delta\le K\) entrywise. The Loewner assertion \(\Delta\preceq K\) follows separately from \(D\succeq0\). The note does not infer \(\Delta\succeq0\); indeed \(\langle r_J,\Delta r_J\rangle=\lambda_n-a<0\) for \(n>2\). The cross term makes this a quadratic-form check, rather than an eigenvector assertion, as the final text correctly states.

## Mean MMSE and cubic envelope

Averaging over the independent symmetric sign removes the cross term, and averaging over \(J\) gives

\[
M_n=cP_0+\frac{\theta}{n}\Pi_n,\qquad
\mathbb E D=\delta P_0+\frac an\Pi_n.
\]

Thus \(0\preceq M_n\preceq K_n\). Spectral calculus gives

\[
K_n^2(I+K_n)^{-1}
=cP_0+\frac{b^2}{n(n+b)}\Pi_n.
\]

The coefficient difference is \((\theta-b^2/(n+b))/n>0\): with \(\theta=b/2\), this is equivalent to \(n>b\), which holds for every \(n\ge1\). The required Gaussian MMSE lower bound is therefore retained without imposing equality.

The pointwise upper estimate is independent of that Loewner calculation. Since \(b^2/n^2-\theta/n<0\), the bound \(S_n(x,y)\le n\) gives

\[
(K_n^2-M_n)(x,y)
\ge b-\theta+\frac{b^2}{n}
=\frac b2+\frac{b^2}{n}>0.
\]

This verifies equation (8) with its stated direction. The entrywise inequalities \(0\le\Delta\le K\) imply \(\Delta^2\le K\Delta\) as scalar kernel values; expectation proves equation (2). Its right side is uniformly bounded by

\[
(q+b)(q^2+b^2).
\]

Uniform integrability follows on the finite measure space. Integrating the symmetric kernel products gives \(\operatorname{tr}(K_nM_n)\) and \(\operatorname{tr}K_n^3\), respectively, proving equation (9). This step does not confuse entrywise squaring with operator composition.

The scalar Fisher expression is also exact:

\[
\operatorname{tr}\!\left[(I+K_n)(M_n-M_n^{\mathrm G})\right]
=\theta(1+\lambda_n)-n\lambda_n^2
=\theta-\frac{ab}{n}>0.
\]

The note correctly calls this an operator expression rather than Fisher information for its constructed record.

## Compact kernel and persistent spatial tail

The \(n\) small eigenvalues of \(K_n-qP_0\) all equal \(b/n\). This proves the Hilbert–Schmidt and Schatten-three limits in equation (11). The almost-everywhere kernel limit also holds: the products \(r_k(x)r_k(y)\) are independent symmetric signs under product Lebesgue measure, and their moving-block average follows from the strong law for the initial partial sums.

For \(n\ge m\), every \(r_k\) used in the construction has zero average on each dyadic square of side \(2^{-m}\). Thus \(Q_m\) removes the constant mode and preserves those \(r_k\). Both cross terms disappear under two-sided compression, leaving

\[
Q_m\Delta Q_m=\lambda_n\Pi_n-a\,r_J\otimes r_J.
\]

Its squared Hilbert–Schmidt norm is

\[
n\lambda_n^2+a^2-2a\lambda_n=a^2,
\]

because \(2a=b\). This is exact for every outcome. The full remainder \(\Delta-P_m\Delta P_m\) additionally contains the two cross terms and has squared norm \(a^2+2h^2\); the note claims the two-sided compressed value, so no term is omitted from its equation (12).

For any fixed finite-rank projection \(P\) containing \(\mathbf1\), Bessel's inequality implies \(\sup_{k\ge n}\|Pr_k\|_2\to0\). Together with \(\|\lambda_n\Pi_n\|_{\mathrm{HS}}\to0\), this proves the same limiting compressed norm \(a^2\). Finite changes of the spatial approximation therefore do not remove the example.

## Conditional realization and fixed source

The construction of \(m_n,\xi_n,X_n,V_n\) is a valid joint probability law. Conditional on \((J,S)\), take \(m_n\) and \(\xi_n\) independent with the stated Gaussian covariances. Then conditioning on \(V_n=(m_n,J,S)\) fixes the mean \(m_n\) and leaves covariance \(D_{n,J,S}\). The law of total covariance gives \(\operatorname{Cov}(X_n)=M_n+\mathbb E D=K_n\), with the original normalization.

Given \((J,S)\), any finite vector of linear fields of \(X_n\) is centered Gaussian, with covariance obtained from \(M_n+D_{n,J,S}\). For fixed \(f,g\in L^2\), its \(\Pi_n\) contribution is bounded by

\[
\frac{\theta}{n}\|f\|_2\|g\|_2,
\]

and the remaining nonconstant contributions tend to zero uniformly in \(J,S\), since the Rademacher coefficients of each fixed function tend to zero. The conditional covariance matrices consequently converge uniformly to the displayed rank-one covariance. Gaussian moment formulas justify all claimed fixed joint moment limits, including repeated fields.

The constant component of \(\xi_n\) has variance \(\delta\), independently of the labels, and is independent of the constant component of \(m_n\), of variance \(c\). Therefore \(U_n=\langle X_n,\mathbf1\rangle\) is exactly \(N(0,q)\). Nevertheless

\[
\operatorname{Cov}(U_n,X_n\mid V_n)=D\mathbf1
=\delta\mathbf1+hS r_J,
\qquad
\mathbb E\|Q_mD\mathbf1\|_2^2=h^2.
\]

This proves equation (15). A uniform expected spatial translation modulus would force these dyadic approximation errors to vanish by averaging within each square, so the stated modulus obstruction follows as well. The separate observation that source explained variance equals \(c\) is correct; the example does not demonstrate failed source prediction.

## Small operator norm and scope

For \(0<q\le1/4\), the replacement \(b=qc=q^3/(1+q)\) and \(a=\theta=h=b/2\) preserves all calculations. In particular,

\[
\delta a-h^2>0,\qquad
D\ge\delta-\frac{3b}{2}>0,\qquad
\Delta\ge c\left(1-\frac{5q}{2}\right)>0,
\]

and \(\|K_n\|=q\). Since \(b<1\), the mean MMSE and entrywise upper checks remain valid for every \(n\ge1\). The tails \(a^2\) and \(h^2\) are nonzero for each fixed \(q\), but vanish when \(q\downarrow0\); the note states this order of limits correctly.

The covariance normalization verified here is that of the stated \(L^2\) Gaussian-mixture construction. No unit Ising-spin marginal or critical power-law covariance is asserted. The record \(V_n\) directly reveals auxiliary variables and is not the record \(X_n+Z\) with independent standard Gaussian noise.

The final paragraph proving incompatibility with an additive independent Gaussian channel is also correct. Suppose that a channel \(Y=X+Z\), with prior covariance \(K_n\), had these conditional covariance snapshots and the unchanged source \(U=\langle X,\mathbf1\rangle\). The optimal linear predictor is

\[
L(Y)=\left\langle (I+K_n)^{-1}K_n\mathbf1,Y\right\rangle
=\delta\langle Y,\mathbf1\rangle,
\qquad \operatorname{Var}L(Y)=c.
\]

The prescribed source reduction gives \(\operatorname{Var}(\mathbb E[U\mid Y])=c\) as well. Orthogonality of conditional expectation yields

\[
\mathbb E\left|\mathbb E[U\mid Y]-L(Y)\right|^2
=\operatorname{Var}(\mathbb E[U\mid Y])-\operatorname{Var}L(Y)=0.
\]

Gaussian convolution has a strictly positive smooth output density in this finite-dimensional space. Differentiating the conditional mean, using its standard Gaussian-channel identity, therefore gives

\[
\operatorname{Cov}(U,X\mid Y)
=\nabla_Y\mathbb E[U\mid Y]
=\delta\mathbf1
\]

almost surely. This contradicts the nonzero term \(hS r_J\). Thus the failure is stronger than a missing realization: the final cross-term snapshots are incompatible with that channel. They isolate a channel identity omitted from the proposed algebraic shortcut, while leaving the actual Ising spatial criterion open. The final scope statements are accurate. No substantive correction is required.
