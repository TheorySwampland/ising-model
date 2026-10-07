# Independent review of the block-amplitude and moment-transfer bridge

Review date: 2026-10-07. Reviewer: the scale-transfer research thread. Reviewed artifacts: [block-amplitude.md](block-amplitude.md) and [moment-transfer.md](moment-transfer.md). The bridge was first derived independently, then compared with both complete notes. Only this review file was added by the reviewer; neither source artifact, its index, nor an earlier batch file was edited.

## Verdict

Both notes pass mathematical review. The block note supplies unconditional local moment and bad-event budgets at the actual block-variance scale. The moment note establishes the stronger logical bridge

\[
\Phi_a\Rightarrow\Phi\text{ in }\mathcal S'
\quad\Longrightarrow\quad
\text{all fixed real Schwartz mixed moments converge}
\tag{0.1}
\]

for the stated zero-field ferromagnetic Ising field class. No additional critical two-point estimate, pure-power exponent, or envelope variance assumption is required once this field convergence is given.

The proof of (0.1) does not establish its hypothesis. It preserves the distinction between a full-sequence limit and a subsequential limit. It also leaves nondegeneracy, macroscopic non-Gaussianity, the pointwise Schwinger-function assertions, OS reconstruction, and conformal covariance unresolved.

Two scope clarifications were communicated during review and incorporated by the block-note author: all box variances are computed in one fixed translation-invariant state, and mixed-moment convergence is no longer described as an independent hypothesis after field law convergence. No correction to a displayed mathematical estimate was needed.

## 1. The centered block-pair amplitude

For nonnegative weighted spin sums \(M_1,M_2\), write \(V_i=\mathbb EM_i^2\) and \(C_{12}=\mathbb EM_1M_2\). Zero-field spin-flip symmetry gives zero individual means. Expanding the four-point function with nonnegative coefficients permits the pointwise Lebowitz bound to be summed:

\[
\mathbb E[M_1^2M_2^2]\le V_1V_2+2C_{12}^2.
\]

After subtracting the square of the pair mean,

\[
\|M_1M_2-C_{12}\|_2^2
\le V_1V_2+C_{12}^2\le2V_1V_2.
\tag{1.1}
\]

This does not require disjoint supports or independence. Repeated spin labels are covered by the same Ising inequality. The example \(M_1=M_2\), equal to a sum of \(N\) independent signs, gives the ratio \(2-2/N\); hence the general constant 2 cannot be reduced uniformly.

Conditional expectation is an \(L^p\) contraction on the original probability space. Thus passing from this centered pair to its conditional projection does not require a limit theorem for conditional kernels. The source note correctly takes finite-volume limits only for fixed finite-support observables and then applies conditional Jensen in the limiting state.

## 2. The legitimate route from GHS to high moments

For \(M=\sum_xw_x\sigma_x\), \(w_x\ge0\), define

\[
F(t)=\log\mathbb E e^{tM}.
\]

At \(t\ge0\), the field \(tw\) is pointwise nonnegative. GHS gives \(F'''(t)\le0\), including repeated indices, so \(F''(t)\le F''(0)=V\). With \(F(0)=F'(0)=0\), integration proves

\[
\mathbb E e^{tM}\le e^{t^2V/2}.
\tag{2.1}
\]

Spin-flip symmetry supplies the statement for negative \(t\). The finite-graph, nonuniform-field GHS hypotheses were checked directly in Camia--Garban--Newman, [arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5). The alternative proof using Ding--Song--Sun's componentwise covariance comparison is also valid because all factors \(w_xw_y\) are nonnegative. No dimension-specific part of the cited planar paper is used.

Both notes then take the correct next step: Chernoff followed by a tail integral, giving

\[
\mathbb E|M|^p
\le p\int_0^\infty 2r^{p-1}e^{-r^2/(2V)}\,dr
=2(2V)^{p/2}\Gamma(1+p/2).
\tag{2.2}
\]

They do not infer Gaussian moment coefficients by comparing Taylor coefficients in the pointwise inequality (2.1). Such an inference would not be justified. In particular, the sharper fourth-moment bound \(\mathbb EM^4\le3V^2\) is separately derived from Lebowitz, not from a coefficient comparison in (2.1).

Hölder and Minkowski now give, for \(p\ge1\),

\[
\begin{aligned}
\|M_1M_2-C_{12}\|_p
&\le\|M_1\|_{2p}\|M_2\|_{2p}+C_{12}\\
&\le\left(1+2[2\Gamma(p+1)]^{1/p}\right)\sqrt{V_1V_2}.
\end{aligned}
\tag{2.3}
\]

The displayed constant \(D_p\) in the block note is therefore correct. The stronger (1.1) is appropriately retained for \(p=2\).

For \(u=\mathbb E[M_1M_2-C_{12}\mid\mathcal F]\), a bad event of probability at most \(\varepsilon\), and \(p>2\), the resulting budget is exactly

\[
\mathbb E[u^2\mathbf1_{\mathcal B}]
\le D_p^2V_1V_2\varepsilon^{1-2/p}.
\tag{2.4}
\]

This argument applies under the actual boundary marginal, even when the observed boundary has mixed signs. GHS was applied in the original zero-field state along a positive source ray; it was not reapplied to that mixed-sign conditional state.

## 3. Box tiling and the remote denominator

Let \(g_L\) be the variance of the normalized average in an \(L\)-box, with every \(L\) evaluated in the same translation-invariant infinite-volume state. For \(N=m^d\) translated subboxes,

\[
X_{mL}=N^{-1}\sum_{j=1}^N X_L^{(j)}.
\]

Nonnegative covariances yield \(g_{mL}\ge N^{-1}g_L\), while the \(L^2\) triangle inequality gives \(g_{mL}\le g_L\). Hence

\[
m^{-d}g_L\le g_{mL}\le g_L.
\tag{3.1}
\]

This is an integer-multiple comparison, not a proof of monotonicity for every ordered pair of side lengths. It would not follow as written if \(g_L\) and \(g_{mL}\) were computed in two different finite free-box measures.

Dividing (2.4) by \(g_R^2\), for \(R=mL\), costs at most \(m^{2d}\), giving precisely the block note's tail budget. Its dependence on fixed \(m\), and the growth when \(m=b^n\) with \(n\to\infty\), are explicitly preserved.

The covariance of two pairs supported in separated domains equals the expectation of their two conditional projections because the finite-range Markov property makes each projection measurable outside the other domain. Cauchy--Schwarz then gives the asserted numerator bound. Dividing by

\[
W=C_{13}C_{24}+C_{14}C_{23}
\]

still requires a lower bound for that remote cross-correlation quantity. In the normalized notation of the block note,

\[
\frac{\operatorname{Cov}(M_1M_2,M_3M_4)}W
\le\frac{\sqrt{q_{12}q_{34}}}{\omega_W}
\]

is correct. No local variance bound supplies a positive uniform lower bound on \(\omega_W\). The source note retains this missing input.

Sharp box averages are only lattice calibration observables here. Their convergence does not automatically follow from \(\mathcal S'\) convergence, whose direct evaluation maps use Schwartz functions. The source note correctly reserves smooth weights for a continuum witness and retains any needed shape comparison constant.

## 4. Signed coefficients and the infinite Schwartz sum

The signed-source comparison is justified at the level of spin correlations:

\[
\mathbb E\left(\sum_xv_x\sigma_x\right)^{2k}
\le\mathbb E\left(\sum_x|v_x|\sigma_x\right)^{2k}.
\tag{4.1}
\]

Every untruncated spin correlation in the expansion is nonnegative by GKS. This supplies a valid coefficient comparison between these two specific Ising sums, distinct from the prohibited inference about Gaussian coefficients discussed above. Their odd moments vanish, so their absolutely convergent exponential series give the stated moment-generating-function comparison.

The envelope variable \(Y=\sum|v_x|\sigma_x\) is not a pointwise upper bound for \(|\sum v_x\sigma_x|\); no such incorrect assertion is used. Its variance is a proxy established through (4.1). Replacing that proxy by the signed variable's actual variance is disproved by the two-spin example:

\[
\kappa_4(\sigma_1-\sigma_2)=4(1-\rho)(3\rho-1)>0
\quad\text{when }\rho>1/3.
\]

The extensions to infinite volume and infinite support are valid in the stated order:

1. Fix a finite support and pass finite free-volume inequalities to the infinite free state using bounded cylinder observables.
2. Fix the lattice spacing \(a\). Schwartz decay makes \(s_a\sum_x|f(ax)|\) finite, so support truncations converge uniformly over spin configurations. All fixed moments and real exponential moments therefore pass to the full sum.

The deterministic domination in the second step may depend on \(a\). The notes do not mistake it for a bound uniform as \(a\downarrow0\).

The optional \(L^2\) extension in the moment note is also correct. The nonnegative absolute energy condition \(\sum_{x,y}u_xu_yG_{xy}<\infty\) controls every omitted tail and makes the finite sums \(L^2\)-Cauchy. Almost-sure convergence along a subsequence and Fatou give the limiting exponential bound; the bound at \(2t\) gives uniform integrability and hence convergence of the exponential moments. A merely conditionally finite signed quadratic form is not substituted for this hypothesis.

## 5. The smooth envelope is available

For a finite Schwartz family \(f_i\), choose a nonnegative compact smooth bump \(\chi\) which is at least one on the centered unit cube. Put

\[
c_z=\sup_{x\in z+[-1/2,1/2]^d}\sum_i|f_i(x)|,
\qquad
g(x)=\sum_{z\in\mathbb Z^d}c_z\chi(x-z).
\]

The sum is locally finite and dominates \(\sum_i|f_i|\) pointwise. The coefficients decay faster than every power, and each derivative has uniformly bounded overlap of translated bump supports. Thus \(g\in\mathcal S\) and \(g\ge0\). The proof works also for noncompact Schwartz functions. It avoids the false substitutions of a nonsmooth absolute value or a predetermined Gaussian envelope.

This construction is the reason the law convergence hypothesis can test the required envelope itself. A signed probe converging in law, without information about such an envelope, would not suffice.

## 6. Tightness forces the envelope variance to be bounded

For a nonnegative source \(Y_a=\Phi_a(g)\), the weighted Lebowitz bound gives

\[
\mathbb EY_a^4\le3V_a^2,
\qquad V_a=\mathbb EY_a^2.
\]

If \(V_a>0\), Paley--Zygmund applied to \(Y_a^2\) yields

\[
\mathbb P\left(|Y_a|\ge\sqrt{V_a/2}\right)\ge\frac1{12}.
\tag{6.1}
\]

Suppose the real laws of \(Y_a\) are tight on the index range under consideration. Choose \(R\) with \(\sup_a\mathbb P(|Y_a|>R)<1/12\). If any \(V_a>2R^2\), (6.1) contradicts that choice. Thus \(\sup_aV_a\le2R^2\). The zero-variance case is immediate. For a convergent family indexed by \(a\downarrow0\), only all sufficiently small \(a\) need to be considered.

This step uses neither a critical exponent nor an independently established two-point asymptotic. For \(\mathcal S'\) law convergence, the continuous evaluation map at the fixed nonnegative \(g\) provides the required real weak convergence and tightness. No infinite-dimensional tightness criterion or converse implication is being assumed.

The signed counterexample in Section 7 of the moment note checks correctly: with \(\rho_n=1-n^{-2}\), the variable \(n^2(\sigma_1-\sigma_2)\) is nonzero with probability \(1/(2n^2)\) but has variance \(2n^2\). Its positive envelope is not tight. This verifies that the envelope and positivity qualifications in (6.1) are substantive.

## 7. Uniform integrability and the exact convergence quantifier

With the envelope variance bounded by \(K\), the finite-dimensional exponential bound in the moment note is correct:

\[
\mathbb E\exp\left(\sum_i t_i\Phi_a(f_i)\right)
\le\exp\left(\tfrac12K\|t\|_\infty^2\right).
\tag{7.1}
\]

Indeed, \(|\sum_i t_if_i|\le\|t\|_\infty g\). There is no missing factor depending on the number of probes: that number has already entered the selected envelope \(g\).

For a monomial of total degree \(q\ge1\), Hölder bounds its second absolute moment by the corresponding \(2q\)-th coordinate moments. The latter are uniformly bounded by the tail integral (2.2). This supplies uniform integrability for every fixed monomial. Finite-dimensional weak convergence follows from continuous evaluation of \(\Phi_a\); bounded continuous truncations of the monomial converge in expectation, and uniform integrability removes the truncation. Portmanteau supplies the finite corresponding moments of the limiting vector. The same reasoning with (7.1) at \(2t\) proves convergence of each finite-dimensional real moment-generating function.

The envelope and the numerical bounds are allowed to depend on the finite test family and the requested degree. The theorem does not claim a single bound uniform over all of \(\mathcal S\). Its proof applies separately to every such family, exactly matching the universal moment quantifiers in the original problem.

If the field converges only along a subsequence, these moment conclusions hold along that same subsequence. If the full family converges as \(a\downarrow0\), the moment conclusions are full-sequence conclusions. Neither argument upgrades subsequential convergence to uniqueness.

## 8. Consequence for the original research target

The mixed-moment requirement is a logical consequence of field law convergence for this particular Ising class. It therefore need not be carried as an additional unproved hypothesis in a future construction of the prescribed field limit.

Transferring a normalized negative fourth cumulant to a non-Gaussian limiting probe still requires a nonzero limiting variance. If that variance is positive, automatic second- and fourth-moment convergence makes the transfer immediate. If the limiting variance is zero, the probe is identically zero and a positive normalized finite-lattice deficit does not imply a non-Gaussian limit. Both notes retain that distinction.

The review verifies finite-graph inequalities, their controlled infinite-support extension, and a conditional probability theorem. It does not verify a critical scaling limit by finite enumeration, does not introduce a selected \(\Delta_\sigma\), and does not establish the still-missing macroscopic response or cross-correlation estimates. There is no unrecorded mathematical issue from this review.
