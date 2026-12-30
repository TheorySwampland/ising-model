# Gaussian likelihood moments and a sharper SQ channel error

2026-10-08 UTC. Ising 3.3.3. Author: coordinator/root. The [full independent non-author review](../../../../../selected-physical-spins-gaussian/review/preparation/source/work/review-gaussian-likelihood-moment-budget.md) passed; root read the complete saved review and its source manifest. The [frozen archive](../../../../../gaussian-channel/frozen-manuscripts.json) preserves the exact reviewed author and review. All finite claims below are proved directly from the original normalized DSS external-field comparison; SQ consequences retain the existing actual spatial hypotheses. This is a density estimate for the full microscopic Gaussian record, not a Gaussian spin-prior theorem.

## 1. Finite likelihood and covariance-square budget

Let \(\mu_0\) be a finite zero-field ferromagnetic pair-Ising law with finite couplings, and let \(I\) be a finite observation set. Put \(G_{ij}=E_{\mu_0}\sigma_i\sigma_j\). For \(s_i\ge0\), write \(S=\operatorname{diag}s_i\), and observe
\[
Y_i=\sqrt{s_i}\sigma_i+Z_i,\qquad
A=S^{1/2}G_I S^{1/2},\qquad
\kappa=\|A\|<1,\qquad
T=\|A\|_{\mathrm{HS}}^2
 =\sum_{i,j}s_is_jG_{ij}^2.
\tag{GLM1}
\]
The noises are independent standard normals and are independent of spins. Zero-precision coordinates are omitted. Let \(\gamma_I\) be standard Gaussian noise law, and let \(p\) be the actual output law. Its likelihood relative to \(\gamma_I\), and its logarithm, are
\[
\ell(y)=\frac{dp}{d\gamma_I}(y)
 =E_{\mu_0}\exp\{\sum_i\sqrt{s_i}y_i\sigma_i-\tfrac12\sum_i s_i\},
\qquad f(y)=\log\ell(y).
\]
In particular \(E_\gamma\ell=1\), and \(f\) is even. At a fixed finite experiment, \(\nabla f\) is bounded, \(f\) grows at most linearly, and all powers of \(\ell\) or its inverse are Gaussian integrable. Constants from these elementary finite bounds are not used in the quantitative estimates.

DSS's original arbitrary-field covariance comparison, together with FKG, gives
\[
B(y):=\nabla^2 f(y)
 =S^{1/2}\operatorname{Cov}_{h=\sqrt S y}(\sigma_I)S^{1/2},
\quad
0\preceq B(y)\preceq \kappa I,\qquad
\|B(y)\|_{\mathrm{HS}}^2\le T.
\tag{GLM2}
\]
For the upper operator bound, covariance entries lie in \([0,G_{ij}]\), so a signed vector z satisfies \(z^TBz\le |z|^TA|z|\le\kappa\|z\|^2\). We do not claim the generally stronger Loewner inequality \(B\preceq A\). The Hilbert–Schmidt bound is entrywise and includes the diagonal.

## 2. A twice-used Poincaré inequality

For real \(t<1/\kappa\), let
\[
d\gamma_t=e^{tf-\phi(t)}d\gamma,\qquad
\phi(t)=\log E_\gamma e^{tf},\qquad
c_t=1-\kappa\max\{t,0\}>0.
\]
When \(\kappa=0\), every formula below has its continuous value and all precisions are zero. The negative logarithm of the Lebesgue density of \(\gamma_t\) has Hessian \(I-tB\succeq c_t I\). Hence
\[
\operatorname{Var}_{\gamma_t}h
 \le c_t^{-1}E_{\gamma_t}\|\nabla h\|^2.
\tag{GLM3}
\]

For completeness, this use can be justified without an imported dimension-dependent estimate. For a smooth potential \(U\) with \(cI\preceq\nabla^2U\) and bounded Hessian, the diffusion \(dY_u=-\nabla U(Y_u)\,du+\sqrt2\,dB_u\) has invariant density proportional to \(e^{-U}\). Its derivative flow contracts by \(e^{-cu}\), and thus
\(\|\nabla P_u h\|\le e^{-cu}P_u\|\nabla h\|\).
For a Lipschitz h, synchronous coupling with an invariant initial state proves \(P_u h\to Eh\) in L². The invariant semigroup identity
\[
\operatorname{Var}h=2\int_0^\infty E\|\nabla P_u h\|^2\,du
\]
and Jensen give GLM3. Smooth truncation extends the inequality to the functions used here. In this finite Ising application \(\nabla^2U=I-tB\) is bounded for each fixed t, and \(f,\partial_i f\) have the needed Lipschitz and integrability properties. The stationary moments needed for the coupling follow from strong convexity. No uniform bound on the number of observed sites is assumed in the proof or constant.

Since \(f\) and \(\gamma_t\) are even, \(E_{\gamma_t}\partial_i f=0\). Apply GLM3 first to each \(\partial_i f\), sum i and use GLM2:
\[
E_{\gamma_t}\|\nabla f\|^2
 \le c_t^{-1}E_{\gamma_t}\|\nabla^2 f\|_{\mathrm{HS}}^2
 \le T/c_t.
\]
Apply it a second time to f. Differentiating the finite integral then gives
\[
0\le\phi''(t)=\operatorname{Var}_{\gamma_t}f
 \le T/c_t^2.
\tag{GLM4}
\]
The evenness is substantive: without it the first Poincaré step retains the square of the mean gradient.

## 3. Inverse moments, positive moments and both entropies

The exact normalizations are \(\phi(0)=\phi(1)=0\). Define
\[
J(\kappa)=\int_0^1\frac{1-u}{(1-\kappa u)^2}\,du
 =\frac{-\log(1-\kappa)-\kappa}{\kappa^2},
\qquad J(0)=\tfrac12.
\]
Taylor's formula on [0,1] gives
\[
-TJ(\kappa)\le\phi'(0)
 =-\int_0^1(1-u)\phi''(u)\,du\le0.
\]
For every \(r\ge0\), GLM4 on the negative interval has \(c_t=1\). Another Taylor expansion, now from 0 to \(-r\), proves
\[
\boxed{\quad
E_\gamma\ell^{-r}
 \le\exp\{T[rJ(\kappa)+r^2/2]\}.
\quad}
\tag{GLM5}
\]
There is no restriction \(r\kappa<1\) on this inverse moment. A coarser useful form replaces \(J(\kappa)\) by \(1/[2(1-\kappa)^2]\).

For every \(q\ge1\) with \(q\kappa<1\), the normalization at both 0 and 1 gives
\[
\phi(q)
 =(q-1)\int_0^1u\phi''(u)\,du
   +\int_1^q(q-u)\phi''(u)\,du
 \le\frac{Tq(q-1)}{2(1-q\kappa)^2}.
\]
Thus
\[
\boxed{\quad
E_\gamma\ell^q
 \le\exp\!\left\{\frac{Tq(q-1)}{2(1-q\kappa)^2}\right\}.
\quad}
\tag{GLM6}
\]
For \(0\le q\le1\), \(E_\gamma\ell^q\le1\) by concavity. GLM6 is an explicit uniform bound in the stated range, not a claim that higher positive moments fail to exist at finite dimension.

The two relative entropies also obey
\[
\begin{split}
D(\gamma\Vert p)&=-\phi'(0)\le TJ(\kappa),\\
D(p\Vert\gamma)&=\phi'(1)
 =\int_0^1u\phi''(u)\,du
 \le T\int_0^1\frac{u}{(1-\kappa u)^2}\,du
 \le \frac{T}{2(1-\kappa)^2}.
\end{split}
\tag{GLM7}
\]
The first reference law is the pure output noise law, not a putative Gaussian law of the Ising spins. These estimates avoid the generally much larger trace \(\sum_i s_i\); their cost is the covariance-square quantity T.

## 4. Infinite critical state and complete countable record

The finite inequalities first pass through free outer exhaustion with I and its precision vector fixed. The output likelihood is a finite mixture determined by a finite spin marginal. Its derivatives and pointwise limit are explicit finite sums. Uniform \(\kappa,T\) bounds follow from the prescribed infinite covariance's entrywise domination of finite-free covariances, using absolute vectors for the operator bound. Fatou passes GLM5–6. The limiting finite-window output law is already normalized by the exact mixture formula, so no unproved normalization survives this limit.

Now work in that prescribed infinite state. Suppose a countable observation family has \(\sum_i s_i<\infty\), and all finite restrictions satisfy \(\kappa_I\le\bar\kappa<1\), \(T_I\le\bar T<\infty\). Couple all standard Gaussian coordinates under the countable product reference law \(\gamma\). The finite-window likelihoods \(\ell_I\) form a nonnegative mean-one martingale. Choose \(q>1\) with \(q\bar\kappa<1\); GLM6 supplies uniform Lq control. They therefore converge in L¹ and almost surely to a mean-one \(\ell\), and the probability law \(\ell\,d\gamma\) has exactly the Gaussian-channel finite-dimensional marginals.

Fatou and GLM5 give
\[
E_\gamma\ell^{-r}
 \le \exp\{\bar T[rJ(\bar\kappa)+r^2/2]\}<\infty
 \quad(r>0).
\tag{GLM8}
\]
Thus \(\ell>0\) almost surely and the complete output law is mutually absolutely continuous with the countable product Gaussian reference. GLM6 also passes for every allowed fixed q. No assertion that the noise sequence belongs to \(\ell^2\) is made. The summable precision holds for the original fixed-width Gaussian bulk mask; no deletion or compression of its coordinates is used.

The full relative entropy bounds follow as limits of the finite marginal entropies, or by uniform integrability using the positive and inverse moments just proved. At a fixed \(\bar\kappa<1\), choose slightly larger positive exponents below \(1/\bar\kappa\) and any fixed inverse exponent to control \(\ell\log\ell\) and \(\log\ell\). This also justifies identifying the full entropy integrals, rather than only their lower-semicontinuous upper bounds.

## 5. Sharper covariance-square budget on the original SQ scales

Retain the original critical Gaussian profile
\[
w_i=e^{-|i|^2/(2R^2)},\quad W=\sum_iw_i,\quad
\lambda=\sum_iw_iG(0,i),\quad
s_i=\alpha w_i/\lambda.
\]
The previously published SQ/SB estimates, on the same radii \(R=\lfloor n/16\rfloor\), give
\[
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\qquad
G(i,j)\le C(\lambda/W)\,k_R(i,j),
\]
\[
k_R(i,j)=\max\{1,[R/(1+|i-j|_\infty)]^{3/2}\},
\qquad \mu_i=w_i/W,\quad
\mu(B_\infty(z,u))\le C(u/R)^3\quad(u\ge1).
\]
The Gaussian convolution bound gives \(\|S^{1/2}GS^{1/2}\|\le\alpha\).

For every center i, split distances into the unit ball, dyadic annuli up to R, and the complement. On each annulus, \(k_R^2\le CR^3/u^3\) while its \(\mu\)-mass is at most \(Cu^3/R^3\); hence each annulus costs a constant. The innermost atom has mass at most \(CR^{-3}\) and kernel square at most \(CR^3\). The complement costs at most one. Consequently
\[
\sup_i\int k_R(i,j)^2\,d\mu(j)\le C(1+\log R),
\]
\[
\boxed{\quad
\sup_i\sum_jw_jG(i,j)^2
 \le C\frac{\lambda^2}{W}(1+\log R).
\quad}
\tag{GLM9}
\]
This includes the diagonal and all centers in the Gaussian tail. It is an endpoint square budget and retains its logarithm.

Write \(L_R=1+\log R\). Combining GLM9 with the separately proved infrared square bound \(CR\) gives
\[
\boxed{\quad
T=\left(\frac\alpha\lambda\right)^2
       \sum_{i,j}w_iw_jG(i,j)^2
 \le C\alpha^2 L_R,
\qquad
\sup_i\sum_j\pi_jG(i,j)^2
 \le C\alpha\min\{R/\lambda,\lambda L_R/W\},
\quad}
\tag{GLM10}
\]
where the original rational probabilities are
\(\pi_i=s_i/(1+s_i)\le s_i\).
The second estimate includes its own-site term, and therefore bounds both \(\pi_*=\sup_i\pi_i\) and the off-diagonal \(\beta_2\). Since
\[
\min\{R/\lambda,\lambda L_R/W\}
 \le\sqrt{RL_R/W}\le C\sqrt{L_R}/R,
\]
there is also the universal SQ bound \(C\alpha\sqrt{L_R}/R\). No new growth theorem for \(\lambda\) is asserted.

## 6. Consequence for complete erasure/Gaussian posterior energies

For any deterministic nonnegative summable spin-linear target X, let \(V=EX^2\), and let \(P_E,P_G\) be the complete posterior energies under the original independent erasures and their matched sitewise Gaussian channels. The EG finite theorem, separately reviewed, gives
\[
|P_E-P_G|
 \le2\max\{\pi_*,\beta_2\}\,\|\sqrt\Pi G\sqrt\Pi\|\,V.
\]
This finite replacement mechanism uses original DSS for arbitrary fields and signed pins; every Gaussian coordinate remains available. In this Gaussian profile \(\|\sqrt\Pi G\sqrt\Pi\|\le\alpha\). Thus GLM10 improves its SQ calibration to
\[
\boxed{\quad
|P_E-P_G|
 \le C\alpha^2V\min\{R/\lambda,\lambda L_R/W\}
 \le C\alpha^2V\,\frac{\sqrt{L_R}}{R}.
\quad}
\tag{GLM11}
\]
The sharpened EG negative side also still gives
\(P_E-P_G\ge-C\alpha^2V/\lambda\).
The displayed cubic-normalized absolute upper bound tends to zero whenever
\(\alpha R/\sqrt{L_R}\to\infty\).
This is a sufficient schedule condition for that bound, not a necessary condition on the actual energy difference. For arbitrarily smaller strengths, GLM11 remains true but that normalized error need not be small on the strength of this estimate alone.

The full finite-window/outer/source/countable-window passages are those proved in EG. The new spatial row estimate is used only in the prescribed infinite state, after finite-box passages, and only on its original SQ sequence.

## 7. A compatible mesoscopic strength and the remaining task

On SQ, choose for example
\[
\alpha_R=b/\sqrt{1+\log R}\qquad(b>0\text{ fixed}).
\tag{GLM12}
\]
On a scale tail, \(\kappa\le\alpha_R<1\), \(T\le Cb^2\), and all fixed inverse moments of the complete likelihood are uniformly bounded. For every fixed q, the positive q moment is also uniformly bounded once \(q\alpha_R<1\). Meanwhile GLM11 divided by \(\alpha_R^3V\) is \(O_b(L_R/R)\to0\).

More generally the two useful schedule conditions are
\(\alpha_R^2L_R=O(1)\) and \(\alpha_R R/\sqrt{L_R}\to\infty\), with a common strength bound below one. If a sequence satisfies \(T_R\to0\), GLM5–7 make the output likelihood approach the pure-noise reference in the indicated moment/entropy senses; this is an output marginal statement, not a scaled assertion about the target posterior.

The likelihood lower-tail control can enter Hölder estimates of
\[
P_G-q_{\rm lin}
 =\int\frac{|n(y)-\ell(y)b\!\cdot\!y|^2}{\ell(y)}\,d\gamma(y),
\]
where \(n(y)=E[X\,L_\sigma(y)]\) and \(b\!\cdot\!y\) is the full Gaussian linear optimizer. This identity retains the complete denominator. It does not itself bound the numerator's unbounded Hermite-degree tail. Fixed-degree cumulant estimates, a finite Gaussian spectator calculation, or strong log-concavity alone do not justify interchanging that tail with the scale limit. That summability step remains to be proved.

Neither GLM nor EG constructs a coupling of the two posterior random variables, identifies the complete posterior law, proves CP17, supplies positive Binder amplitude, or settles fixed-power full-field or special conformal convergence. The original problem remains open.

## 8. Source scope

The only non-elementary finite Ising input is the original Ding–Song–Sun external-field comparison, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1/(1.3), with the normalized pin consequence already fully derived in CR and freshly reconstructed in EG. The conditional covariance step also follows directly from its finite-field derivative form. Root directly reopened the setup, theorem, Corollary 1.3 and the needed normalized single-pin calculation; this is not a new whole-paper proof audit. FKG is used in its ordinary finite ferromagnetic real-field range.

SQ and Gaussian normalization retain their published identities in [square-root-plane-contacts.md](../../../../../../work/square-root-plane-contacts.md), [square-root-scale-binder-cubic.md](../../../../../../work/square-root-scale-binder-cubic.md) and [gaussian-heat-scale-bridge.md](../../../../../../work/gaussian-heat-scale-bridge.md), with the exact primary/review scopes of batches 40 and 41. This proof rederives the square-kernel logarithm rather than assuming an endpoint energy estimate without the log. EG's main finite channel theorem is a separate native/reflection author result, including the explicitly credited mixing-review sharpening.

The newly read peer defect line-response-continuity manuscript at29b0c25b concerns signed bond-row coupling likelihoods. Its main337lines were read as background; it is not an input to this magnetic Gaussian-observation calculation and its upstream proofs were not newly adopted here. No claim of independent priority over all literature is made.

