# Covariance matching removes one spectral power

Date: 2026-10-06. Author: Lacia, scale/conformal route, with independent matched-Sobolev and geometric review. This is a bounded investigation of natural plane readouts of the exact critical free Ising state. No original target obligation is completed.

## Finding

Matching the complete Gaussian reference covariance does bypass the divergent Hilbert–Schmidt budget in a substantive range. For every finite coordinatewise readout of a zero-field pair ferromagnet, with hidden spins retained, let

\[
X=A\sigma_I,\quad A=\operatorname{diag}(a_i),\ a_i\ge0,
\qquad K=\mathbb E XX^{\mathsf T}=AGA,
\]
\[
Y_t=\sqrt t X+Z,\quad R_t=I+tK,\quad
P_t=\mathcal L(Y_t),\quad Q_t=N(0,R_t).
\tag{1}
\]

Write \(h_t\) for the likelihood relative to \(Q_t\), expressed in the whitened coordinate \(z=R_t^{-1/2}Y_t\), and \(J_t=\mathbb E_{P_t}|\nabla_z\log h_t|^2\). Then

\[
\boxed{J_t\le t^3\operatorname{tr}K^3,
\qquad H(P_t\mid Q_t)\le\frac{t^3}{6}\operatorname{tr}K^3.}
\tag{2}
\]

Consequently bounded \(\|K\|\) and \(\operatorname{tr}K^3\) give uniform positive Rényi and marked Gaussian \(W^{1,p}\) bounds at each finite strength. On a fixed plane patch with natural precision \(s_a=\alpha c^2a^{2-2\Delta}\), the covariance envelope \(G(x)\le C(1+|x|)^{-2\Delta}\) implies these budgets are bounded for

\[
\frac12<\Delta<\frac23,
\tag{3}
\]

even though \(\operatorname{tr}K_a^2\to\infty\). The derivation and constants are in [the matched-Sobolev audit](matched-sobolev-audit.md). This is a finite-strength estimate for the actual correlated Ising law; it is not inferred from independent spins.

The subsequent [matched-Hessian theorem](wick-hessian-control.md) now proves strong spatial \(L^2\) convergence to zero of every fixed **unmarked** covariance-Wick degree under the Gaussian positive-envelope moment hypothesis in the plane range (3). It excludes pair-diagonal concentration using the actual likelihood Hessian and score entropy. The cubic Sobolev budget and OU argument below then supply complete matched likelihood convergence. The fourth- and sixth-degree estimates retained here are earlier individual-degree results, not the endpoint of current control. An all-degree marked-tensor theorem is not claimed.

The [spatial source criterion](matched-tensor-control.md) and [source-strength continuation](source-strength-continuation.md) give another sufficient route for the original source alone: a spatial modulus for its actual posterior covariance profile on a small-strength interval would imply its prediction theorem at every fixed strength in (3). That spatial modulus remains unproved. The newer [auxiliary bulk-record theorem](source-filtering-anchor.md) instead applies the unmarked Hessian result to a combined diagonal plane/bulk experiment and proves the unchanged source's prediction theorem directly at every fixed strength under the Gaussian branch. Uniform microscopic boundary saturation remains a separate open step.

## Existing work and provenance

The root entry and both input documents were read in full. All old units were read only. The old [covariance-matched reference note](https://github.com/TheorySwampland/ising-model/blob/4d2fa58b608b6e7172f8bcff68783c5971e24c5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/covariance-matched-observation-reference.md) already contains the exact replica formula, the first fourth-cumulant coefficient, and the independent-sign calibration \(\log R(s)=s^4/6+O(s^5)\). These are credited rather than presented as new results. Its same-replica negative-coupling example prevents applying DSS directly to the auxiliary matched replica measure.

The [all-strength posterior proof](https://github.com/TheorySwampland/ising-model/blob/4d2fa58b608b6e7172f8bcff68783c5971e24c5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/all-strength-gaussian-posterior.md) supplies the original output transport and backward OU lemma. The [rooted six-point bound](https://github.com/TheorySwampland/ising-model/blob/4d2fa58b608b6e7172f8bcff68783c5971e24c5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/quintic-rooted-spatial-control.md) supplies the finite current inequality used below, including repeated labels and its separate Shlosman sign input. These locators pin the inherited dependencies; this note does not independently recertify their entire proofs. No CJN coupling monotonicity is used.

The [boundary-information note](boundary-information.md) proves that bounded raw HS budget cannot carry order-one information about the separated bulk source. The present matched estimate changes the reference budget; it does not remove that result or prove uniform saturation of microscopic boundary information.

## The cancellation behind the cubic bound

Let \(D_t=\operatorname{Cov}(X\mid Y_t)\), \(m_t=\mathbb E[X\mid Y_t]\), \(M_t=\mathbb E m_tm_t^{\mathsf T}\), and \(B_t=K(I+tK)^{-1}\). Along the equivalent Brownian observation, the finite Bayesian quotient gives

\[
M_t=\int_0^t\mathbb E D_u^2\,du,
\qquad \mathbb E D_t=K-M_t.
\tag{4}
\]

DSS and association, applied to the original ferromagnet in the actual observation's signed site fields, give \(0\le(D_u)_{ij}\le K_{ij}\) entrywise. Thus \(M_t\le tK^2\) entrywise. No Loewner comparison with \(K\) is asserted.

Whitening gives the exact identities

\[
\nabla_z\log h_t=\sqrt t R_t^{1/2}m_t-tKz,
\qquad
J_t=t\operatorname{tr}\{R_t(B_t-\mathbb E D_t)\}
=t\operatorname{tr}(R_tM_t)-t^2\operatorname{tr}K^2.
\tag{5}
\]

The entries of \(R_t\) are nonnegative. Applying the entrywise bound to the first term and retaining the second term cancels the entire quadratic budget, proving \(J_t\le t^3\operatorname{tr}K^3\). Likewise

\[
\frac{d}{dt}H(P_t\mid Q_t)
=\frac12\operatorname{tr}(B_t-\mathbb E D_t)
\le\frac{t^2}{2}\operatorname{tr}(K^3R_t^{-1})
\le\frac{t^2}{2}\operatorname{tr}K^3,
\]

which integrates to (2). The nonlinear MMSE deficit \(B_t-\mathbb E D_t\) is positive semidefinite by projection on the full output versus its linear span.

The reference change does not create a new Ising posterior: whitening is an invertible transformation of the original diagonal Gaussian experiment. The posterior remains the original ferromagnet with signed site fields. This is why DSS is legitimate here, unlike on the auxiliary replica integral.

For the plane, put \(p=2\Delta\). The covariance step kernel is bounded by \(C(|z-w|+a)^{-p}\), hence by \(C|z-w|^{-p}\) almost everywhere on a bounded patch. With \(g(z)=C|z|^{-p}\mathbf1_{|z|\le R}\),

\[
\operatorname{tr}K_a^3\le C_D\int(g*g)(z)g(z)\,dz
\le C_D\|g\|_{3/2}^3<\infty\quad(p<4/3).
\tag{6}
\]

Young and Hölder prove the second inequality. The row bound gives bounded operator norm. Every diagonal cell remains included. The restriction \(p<4/3\) is a sufficient range for this cubic estimate, not a proved necessity for matched approximation.

## Exact covariance-Wick coefficient

For clarity take \(t=1\), write \(R=I+K\), and put

\[
W=R^{-1/2}X,\qquad B=\mathbb E WW^{\mathsf T}=R^{-1/2}KR^{-1/2}.
\]

Define the symmetric tensors \(T_n\) by

\[
F(v):=\mathbb E\exp\{v\cdot W-\tfrac12v^{\mathsf T}Bv\}
=\sum_{n\ge0}\frac1{n!}T_n:v^{\otimes n}.
\tag{7}
\]

This is an entire finite-dimensional generating function. With standard Gaussian Hermite tensors \(H_n\), the matched likelihood has the exact \(L^2\) expansion

\[
h(z)=\sum_{n\ge0}\frac1{n!}T_n:H_n(z),\qquad
\chi^2(P\mid Q)=\sum_{n\ge4}\frac{\|T_n\|_F^2}{n!}.
\tag{8}
\]

Here \(T_0=1\), \(T_1=T_2=T_3=0\), and only even degrees survive. The coefficients are obtained by integrating the Hermite generating identity against the law of \(R^{-1/2}Y\). Finite Gaussian mixtures have finite matched \(\chi^2\): completing the square leaves the positive precision \(2I-R^{-1}\). This justifies the full Hilbert-space expansion; it is not merely a Taylor germ.

The first tensors are \(T_4=\kappa_4(W^{\otimes4})\), \(T_6=\kappa_6(W^{\otimes6})\), whereas \(T_8\) also contains the products of two fourth cumulants. Bounding their defining signed sums by the raw Wick moment bound would restore the divergent pair-covariance factors.

## A source-specific sufficient remainder

Let \(U\) be the unchanged centered odd bulk source, let \(c=\mathbb E[UX]\), and put \(d=R^{-1/2}c\). Its optimal linear predictor is \(\ell(z)=d\cdot z\). Define

\[
\mathbb E[Ue^{v\cdot W-v^{\mathsf T}Bv/2}]
=\sum_{n\ge0}\frac1{n!}T_n^U:v^{\otimes n},
\]

and let \(g=h\mathbb E[U\mid Y]\) be its marked density relative to the whitened matched reference. The exact Hermite coefficients of the posterior numerator \(g-\ell h\) are

\[
\boxed{C_n=T_n^U-n\operatorname{Sym}(d\otimes T_{n-1})
-d\mathbin{\lrcorner}T_{n+1}.}
\tag{9}
\]

The symmetrization is the average over positions of the distinguished index. This follows from multiplication of a Gaussian Hermite tensor by \(d\cdot z\). Every even coefficient vanishes, as does \(C_1\). In particular

\[
C_3=\kappa_4(U-d\cdot W,W,W,W),\qquad
C_5=\kappa_6(U-d\cdot W,W,W,W,W,W).
\tag{10}
\]

The correction in (10) is a coefficient identity for the residual of the original source; the target is not replaced.

The full sufficient remainder is the convergent, exactly source-weighted quantity

\[
\mathcal R_U:=\|g-\ell h\|_{L^2(\gamma)}^2
=\sum_{n\ge3}\frac{\|C_n\|_F^2}{n!}.
\tag{11}
\]

If \(\|K\|\), \(\mathbb E U^4\), and \(\mathbb E U^2\) are uniformly bounded, then

\[
\boxed{\mathcal R_U\longrightarrow0
\quad\Longrightarrow\quad
\mathbb E|\mathbb E[U\mid Y]-\ell(R^{-1/2}Y)|^2\longrightarrow0.}
\tag{12}
\]

There is a concrete bound of order \(\mathcal R_U^{1/3}\) when \(\mathcal R_U\le1\). On \(\{h\ge\varepsilon\}\), the explained residual is at most \(\mathcal R_U/\varepsilon\). On \(\{h<\varepsilon\}\), its true probability is at most \(\varepsilon\). Posterior Jensen bounds the fourth moment of \(\mathbb E[U\mid Y]\) by \(\mathbb E U^4\). The output log-Sobolev constant is at most \(e^{\|K\|}\), and whitening has norm at most one; therefore the linear \(\ell\), with \(|d|^2\le\mathbb E U^2\), has a uniformly bounded fourth moment under the true output. Cauchy–Schwarz bounds the remaining error by \(C\sqrt\varepsilon\). Choose \(\varepsilon=\mathcal R_U^{2/3}\). This proof needs neither a pointwise lower bound on \(h\) nor matched density convergence itself.

Equation (11) is an exact sufficient remainder rather than a proved small Ising remainder. Truncating it at \(C_3\) or \(C_5\) is not justified.

## How fixed-degree control would close the matched tail

The following conditional bridge removes a misleading factorial issue. Embed the finite observation coordinates into a common isonormal Gaussian space. Suppose a sequence has bounded operator and Schatten-three budgets, uniformly bounded source fourth moment, and for every fixed degree

\[
\|T_{N,n}\|_F\to0\quad(n\ge4),
\qquad
\|T^U_{N,n}\|_F\to0\quad(n\ge3).
\tag{13}
\]

These are strong tensor norms, including every microscopic coordinate and repeated-index cell, not tests against a fixed finite list of functions. The degree-one marked coefficient equals \(d_N\) exactly.

Then \(h_N\to1\) and \(g_N-\ell_N\to0\) strongly in some \(L^p(\gamma)\), \(p>1\), and the unchanged source's full nonlinear prediction excess tends to zero. To prove this, use the uniform marked \(W^{1,p}\) bounds from (2). Gaussian hypercontractivity supplies a fixed OU smoothing that maps the uniformly \(L^p\) family into a uniformly \(L^2\) family. It follows directly from Gaussian log-Sobolev by differentiating \(\|P_t f\|_{q(t)}\), \(q(t)=1+(p-1)e^{2t}\). Apply an additional fixed OU smoothing: its tail above Hermite degree \(m\) is bounded by \(e^{-t(m+1)}\) times that uniform \(L^2\) norm. The finitely many lower degrees vanish by (13). This gives a genuine strong smoothed anchor. The inherited backward Sobolev lemma removes the smoothing.

For the mark, apply the same argument to \(g_N-\ell_N\), whose \(W^{1,p}\) norm is uniformly bounded and whose low-degree coefficients vanish by (13). Finally \(h_N\to1\) and \(g_N-\ell_N\to0\) imply posterior convergence in reference probability; the positive Rényi bound transfers this to true probability. Uniform posterior fourth moments and the uniform linear-predictor fourth moment give mean-square convergence by truncation.

Thus an all-order cumulant majorant with controlled factorial constants is unnecessary once (2) and **every fixed-degree strong spatial norm** are available. A bound on finitely many degrees still does not imply (13). A bounded Sobolev norm alone also does not exclude a nonzero fixed-degree tensor moving into unresolved spatial modes.

## Fourth and sixth degree on a plane

Assume a plane covariance upper envelope with \(p=2\Delta\), and assume additionally that the positive plane-envelope fourth and sixth cumulants tend to zero at their natural trace normalization. A Gaussian joint bulk/trace moment limit would provide these scalar hypotheses, but no such limit is established here. Explicitly, on a fixed patch let \(i_a(z)=(0,\lfloor z/a\rfloor)\) and define \(\mathcal U_{n,a}(z_1,\ldots,z_n)=c^n a^{-n\Delta}\kappa_n(\sigma_{i_a(z_1)},\ldots,\sigma_{i_a(z_n)})\) for \(n=4,6\). Entrywise signs turn the scalar hypotheses into \(L^1\) convergence of these kernels. At natural readout precision, the unwhitened signal cumulant's squared Frobenius norm is exactly \(\alpha^n\|\mathcal U_{n,a}\|_2^2\). All lattice cells are retained.

For four points, the current minimum-pair bound and their MST lengths \(l_1\le l_2\le l_3\) give

\[
|\mathcal U_{4,a}|\le C(l_2l_3)^{-p}.
\tag{14}
\]

On a plane the squared mass on \(l_2\le\varepsilon\) is at most \(C\varepsilon^{6-4p}\), for \(1<p<3/2\). This is the dimensional adaptation of the inherited quartic estimate. Splitting at \(l_2=\varepsilon\) and using the small \(L^1\) mass elsewhere proves strong \(L^2\) convergence to zero. Whitening contracts tensor Hilbert norms, so it also proves \(\|T_{a,4}\|_F\to0\).

A sixth-degree strengthening uses the inherited root-excluded bound, valid for every labelled root \(r\):

\[
0\le U_6(L)\le
\sum_{\{i,j\}\subset L\setminus\{r\}}G_{ij}[-U_4(L\setminus\{i,j\})].
\tag{15}
\]

Choose \(r\) as an endpoint of the globally closest pair among six points, and order their five MST lengths as \(l_1\le\cdots\le l_5\). Each pair distance \(d\) in (15) is at least \(l_2\). If \(b_1\le b_2\le b_3\) are the remaining quartet's MST lengths, one of its pairings has product at least \(b_2b_3\). The disjoint pair and quartet tree form a four-edge forest. Kruskal rank comparison makes its ordered edge lengths dominate \(l_1,\ldots,l_4\). Deleting \(b_1\) leaves three lengths dominating \(l_2,l_3,l_4\): if \(b_1\le d\), the deleted edge is smallest; otherwise the retained smallest edge is \(d\ge l_2\). Hence

\[
\boxed{|\mathcal U_{6,a}|\le C(l_2l_3l_4)^{-p}.}
\tag{16}
\]

Here \(l_j\) are the MST lengths of the continuum integration variables \(z_i\), not their rounded lattice centers. The step covariance is bounded by \(C(|z_i-z_j|+a)^{-p}\), by elementary comparison with the rounded center distance. Apply the geometry to these continuum distances plus \(a\); adding the same cutoff preserves all edge orders and the cut comparisons. This gives the sharper bound \(C\prod_{j=2}^4(l_j+a)^{-p}\), and hence (16) almost everywhere. Repeated lattice labels are therefore included. If instead one defines the collision cutoff using center MST lengths, the uniform near-collision estimate has \(\varepsilon+a\) in place of \(\varepsilon\); taking \(a\downarrow0\) at fixed \(\varepsilon\) gives the same conclusion.

In tree displacement coordinates on the plane, integrate \(r_1\) and \(r_5\) first. The squared mass on \(l_2\le\varepsilon\) is bounded by

\[
C\int_0^\varepsilon r_2^{3-2p}
  \int_{r_2}^{C_D}r_3^{1-2p}
  \int_{r_3}^{C_D}r_4^{1-2p}\,dr_4\,dr_3\,dr_2
\le C'\varepsilon^{8-6p},\qquad1<p<4/3.
\tag{17}
\]

The finite collection of labelled tree and edge-order choices contributes only a constant. Off this shrinking set, one factor in \(|\mathcal U_{6,a}|^2\) is bounded by \(C\varepsilon^{-3p}\), while the other has vanishing \(L^1\) mass. This proves strong \(L^2\) convergence of the sixth cumulant step kernel and hence of \(T_{a,6}\) throughout (3). Its exponent range is sufficient for this envelope, not a claimed sharp six-point threshold.

## Exact repetition and the former degree-eight gap

There is an all-degree algebraic cancellation at exact repeated sites. For the unwhitened spin covariance-Wick generating function

\[
\mathcal F(v)=e^{-v^{\mathsf T}Gv/2}\mathbb E e^{v\cdot\sigma},
\]

the identity \(\sigma_i^2=G_{ii}=1\) gives

\[
\partial_i^2\mathcal F+2(Gv)_i\partial_i\mathcal F+(Gv)_i^2\mathcal F=0.
\]

If \(\mathcal W_n\) denotes its degree-\(n\) tensor and \(J\) is a labelled list of \(n-2\) occurrences, coefficient comparison gives

\[
\mathcal W_n(i,i,J)
=-2\sum_{j\in J}G_{ij}\mathcal W_{n-2}(i,J\setminus j)
-\sum_{j\ne k\in J}G_{ij}G_{ik}\mathcal W_{n-4}(J\setminus\{j,k\}).
\tag{18}
\]

For degree six the second term vanishes, so there is no surviving isolated factor \(G_{ii}U_4(J)\). This explains why preserving the covariance subtraction matters. Equation (18) is restricted to exact repeated physical sites; it does not by itself give a uniform estimate over near-collision configurations.

At degree eight the matched tensor contains both \(U_8\) and products of \(U_4\), with different signs. The root-excluded sixth-order estimate does not automatically generalize to an absolute bound for this whole tensor. Replacing its cancellations by the raw hierarchy generates products containing an unconstrained covariance pair, whose squared plane integral diverges for \(p>1\). No vanishing rate compensating for that factor was obtained by this individual-cumulant argument. The later [matched-Hessian theorem](wick-hessian-control.md) bypasses this gap: it controls the full covariance-Wick tensor through a pair-localized derivative of the actual matched likelihood, at every fixed unmarked degree.

The [matched source posterior theorem](source-filtering-anchor.md) now holds at every fixed patch and finite strength under the stated Gaussian branch in (3). It leaves the boundary-information note's separate uniform microscopic-saturation requirement. Neither the cubic bound nor that conditional posterior result closes the final locality transfer, non-Gaussianity, normalization, or higher conformal covariance.

## Review

The cubic matched Fisher/entropy bound, the Rényi and marked Sobolev transfer, and the matched-anchor continuation have a complete independent written review recorded in [matched-sobolev-audit.md](matched-sobolev-audit.md). The combined note's exact marked-Hermite coefficients, source-remainder truncation, and fixed-degree/OU implication also passed an independent full read, including the cancellation in \(C_5\) and the \(\mathcal R_U^{1/3}\) estimate. The six-point MST geometry and plane integral have a separate independent derivation check; its lattice-center cutoff qualification is retained above. The research lead independently checked the main identities as well. The later all-degree and original-source theorems have their own independent reviews linked in their notes. None of these checks establishes microscopic saturation or constitutes a new review of every inherited full proof.
