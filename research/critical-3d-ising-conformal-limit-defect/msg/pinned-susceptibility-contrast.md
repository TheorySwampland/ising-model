# Conditional susceptibility contrast under finite pinning

Research date: 2026-10-08. This note bounds the absolute sum of the change in the row covariance matrix caused by fixing any finite physical observation in a plane. The bound is uniform in the row-source length and retains the actual conditional covariance. It gives continuously twice differentiable homogeneous pattern probabilities and controls the conditional-susceptibility transport term in finite-observation entropy.

The observation cardinality enters polynomially. The theorem does not prove a logarithmic reverse-entropy bound on a complete infinite plane or slab, and its cubic entropy remainder is not a uniform improvement at fixed strength as the observation grows.

## Statement and constant

Use the raw row energies

\[
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
h(i)=(1+|i|)^{-1},\qquad
B=\max\{1,2K_{\rm IR}\},\qquad
q=\|h\|_2=\sqrt{\pi^2/3-1}.
\tag{1}
\]

The physical zero-field coupling field \(\kappa\) is arbitrary with \(|\kappa_e|\le\beta=\beta_c\). Let \(D\subset\{z=0\}\) contain \(k\ge1\) physical spins, and let \(\xi\) be any pattern on \(D\). Define

\[
\Delta_\kappa^\xi(i,j)
=\operatorname{Cov}_{\mu_\kappa}(X_i,X_j\mid\sigma_D=\xi)
-\operatorname{Cov}_{\mu_\kappa}(X_i,X_j).
\tag{2}
\]

Here the first term is covariance in the actual conditional probability law. Put \(c_0=1-\tanh(6\beta)>0\). Retain the constants of the established [inherited third-response estimate](weighted-row-analytic-response.md#inherited-third-cumulant-estimate):

\[
\rho_b=(8qb)^{-1},\qquad
L_b=\frac{13}{\rho_b}(8b^2)^{4/5},\qquad
T_3(b)=\frac{4\sqrt5\,L_b}{1-2^{-1/10}},\qquad
C_3(b)=9L_b+T_3(b),\qquad b\ge1.
\tag{3}
\]

For integers \(r\ge1\), set

\[
b_r=2B(1+2r),\qquad c_r=rB,\qquad
S_r=2B[3+2\log c_r]+8c_r,
\]

\[
\mathcal C_k=
\sum_{r=1}^{k-1}
\left[\frac{C_3(b_r)}{c_0}+\frac{S_r^2}{c_0^2}\right],
\qquad M_k=(2\beta)^2\mathcal C_k.
\tag{4}
\]

Empty sums are zero. These constants satisfy \(\mathcal C_k=O_{\beta,K}(k^{18/5})\). The theorem is

\[
\boxed{\quad
\sup_{\kappa,\xi}\sum_{i,j\in\mathbb Z}
|\Delta_\kappa^\xi(i,j)|\le\mathcal C_k.
\quad}
\tag{5}
\]

The supremum is over the stated admissible physical backgrounds and all patterns on the fixed observation set. The bound is independent of its transverse location and diameter. It holds in finite free physical volumes, with only present row indices included, and in the canonical full-lattice state.

For every integer \(R\ge1\), the proof also gives the uniform absolute tail

\[
\begin{aligned}
\sum_{\max\{|i|,|j|\}>R}|\Delta_\kappa^\xi(i,j)|
&\le\mathcal T_k(R),\\
\mathcal T_k(R)
&=\frac{R^{-1/10}}{c_0}\sum_{r=1}^{k-1}T_3(b_r)
+\frac{8}{c_0^2(R+1)}
\sum_{r=1}^{k-1}S_rc_r(B+c_r)
\longrightarrow0.
\end{aligned}
\tag{6}
\]

## Reference kernel for a new pin

Start in a finite free physical graph. Suppose \(A\subset D\) contains \(r\) preceding pins. As in [pinned-pattern-line-transfer.md](../work/pinned-pattern-line-transfer.md), realize their signs using a free ghost spin \(g\) and signed couplings \(H\tau_b\) to \(b\in A\). Its positive comparison uses physical couplings \(\beta\) and ghost couplings \(H\). The next pin is at \(a\in D\setminus A\); the probe \(Y=\sigma_a\sigma_g\) initially has zero interaction coupling.

The positive-field comparison already established in the pinning theorem gives, for either endpoint of row bond \(i\),

\[
m_H(x_i^\alpha)\le a_i:=\min\{1,rB h(i)\},
\]

\[
\begin{aligned}
G_J(x_i^\alpha,x_j^\gamma)
&\le B h(i-j)+a_i a_j,\\
G_J(x_i^\alpha,a)&\le B h(i)+a_i,\qquad
G_J(x_i^\alpha,g)\le a_i.
\end{aligned}
\tag{7}
\]

The first line uses the positive-field truncated covariance bound and retains both magnetization factors. For \(r\ge1\),

\[
a_i a_j\le2rB h(i-j).
\tag{8}
\]

Indeed choose the larger of \(|i|,|j|\). Its \(h\)-value is at most \(2h(i-j)\), and the product is bounded by the corresponding \(a\)-value.

Insert the probe \((a,g)\) at label zero, relabel the original physical indices by \(\iota(i)=i\) for \(i<0\) and \(\iota(i)=i+1\) for \(i\ge0\). Distances between two physical labels grow by at most one. Also \(h(i)\le2h(\iota(i))\). Equations (7)–(8) therefore bound every pair of endpoints in this selected-edge family by

\[
G_J(z_p^\alpha,z_q^\gamma)\le b_r h(p-q).
\tag{9}
\]

The two endpoints of the new probe share label zero. If \(a\) is an endpoint of the physical row bond at height zero, endpoint repetition across labels zero and one is harmless: \(b_r\ge2\) already bounds their correlation one by \(b_rh(1)\).

The inherited third-response proof requires an indexed family of distinct selected edges and the endpoint bound (9). Its outward-reference differential inequality, score-variance estimate, complex normalization, and dyadic sum use no further geometric property of those edges. In particular, the normalized signed energy comparison permits repeated endpoint vertices and zero interaction couplings. Thus the established input-form argument applies to this augmented family, including its zero-coupling probe. No complex or dyadic proof is rerun here.

Consequently, uniformly in \(H\),

\[
\sum_{i,j}|\operatorname{cum}(X_i,X_j,Y)|\le C_3(b_r),
\qquad
\sum_{\max\{|i|,|j|\}>R}|\operatorname{cum}(X_i,X_j,Y)|
\le T_3(b_r)R^{-1/10}.
\tag{10}
\]

The indices on the left are the original physical ones. A physical index with absolute value greater than \(R\) has its new label at distance greater than \(R\) from the ghost probe, so the inherited anchored tail applies.

## Exact covariance update

For any binary variable \(Y\), any two observables \(X_i,X_j\), and \(c=1+\tau\mathbb EY>0\), direct conditioning gives

\[
\boxed{\quad
\operatorname{Cov}(X_i,X_j\mid Y=\tau)
-\operatorname{Cov}(X_i,X_j)
=\frac{\tau}{c}\operatorname{cum}(X_i,X_j,Y)
-\frac{\operatorname{Cov}(X_i,Y)\operatorname{Cov}(X_j,Y)}{c^2}.
\quad}
\tag{11}
\]

The product term is retained. In the signed ghost model, the new physical vertex has no ghost interaction before conditioning, so its local physical field is bounded by \(6\beta\). Hence \(c\ge c_0\), uniformly in all preceding pins and in \(H\).

The signed energy product theorem and (7) imply

\[
|\operatorname{Cov}(X_i,Y)|\le2B h(i)a_i+2a_i^2.
\tag{12}
\]

For \(c_r=rB\ge1\), monotonicity and an integral bound on the decreasing summands give

\[
\sum_i a_i^2\le4c_r,\qquad
\sum_i h(i)a_i\le3+2\log c_r.
\]

Thus the covariance vector in (12) has \(\ell^1\) norm at most \(S_r\). Its tail is at most

\[
\sum_{|i|>R}|\operatorname{Cov}(X_i,Y)|
\le\frac{4c_r(B+c_r)}{R+1},
\tag{13}
\]

because \(a_i\le c_rh(i)\) and \(\sum_{|i|>R}h(i)^2\le2/(R+1)\). Therefore the absolute product sum outside the square \([-R,R]^2\) is at most \(8S_rc_r(B+c_r)/(R+1)\).

Apply (10)–(13) at each successive pin. When \(r=0\), the ghost is independent and fair, so its anchored cumulant and covariance vector vanish; the first pin leaves all even moments unchanged. At \(r\ge1\), (11) costs at most the corresponding summand in (4), with the tail summand in (6). Sending \(H\to\infty\) at each finite-volume step gives the actual signed hard pins. All estimates are uniform in \(H\). Telescoping the conditional covariance changes proves (5)–(6) in finite volume.

For the canonical passage, each finite set of conditional moments converges because the observed pattern has a positive finite-energy probability. Pass any finite collection of row pairs through free-volume exhaustion, then exhaust the pairs. The uniform absolute-tail estimate survives the same passage. No Gibbs uniqueness statement with an infinite pinned plane is needed.

## Actual conditional susceptibility

For a finite real coefficient sequence \(v\), (5) gives the general contrast bound

\[
\left|
\operatorname{Var}_{\mu_\kappa}\!\left(\sum_i v_iX_i\mid\sigma_D=\xi\right)
-\operatorname{Var}_{\mu_\kappa}\!\left(\sum_i v_iX_i\right)
\right|
\le\mathcal C_k\|v\|_\infty^2.
\tag{14}
\]

In particular, let \(B_N=2\beta\sum_{i=-N}^NX_i\), and let \(P=\mu_\kappa|_D\). Define the actual conditional susceptibility

\[
U_N(\xi)=\operatorname{Var}_{\mu_\kappa}(B_N\mid\sigma_D=\xi).
\]

Then

\[
\boxed{\quad
\sup_\xi|U_N(\xi)-\operatorname{Var}_{\mu_\kappa}(B_N)|\le M_k,
\qquad
|Q(U_N)-P(U_N)|\le2M_k\operatorname{TV}(Q,P)
\quad}
\tag{15}
\]

for every probability law \(Q\) on the observed patterns. The second bound subtracts the same deterministic unconditional variance before comparing the laws; its remaining function has oscillation at most \(2M_k\). No matching-law replacement is made. In particular it remains valid when \(Q\) is an endpoint observation law at a different source amplitude.

The unconditional variance and conditional variance may both grow linearly in \(N\). Their difference in (15), including every specified pattern, has a bound independent of \(N\).

## Twice differentiable homogeneous pattern law

Let \(P_\theta^D\) be the actual homogeneous softened-line observation from [pinned-pattern-line-transfer.md](../work/pinned-pattern-line-transfer.md). Its continuously differentiable logarithmic atom probabilities were already established there. They are in fact continuously twice differentiable, with

\[
\boxed{\quad
\partial_\theta^2\log P_\theta^D(\xi)
=(2\beta)^2\sum_{i,j\in\mathbb Z}\Delta_\theta^\xi(i,j),
\qquad
\left|\partial_\theta^2\log P_\theta^D(\xi)\right|\le M_k.
\quad}
\tag{16}
\]

The sum is absolutely convergent, with the uniform tail (6); it is not a subtraction of two infinite variances. Derivatives at zero and one are taken from the admissible side.

To justify (16), let \(f_N(\theta,\xi)\) be the log atom probability under the finite source of amplitude \(\theta\) on \([-N,N]\), with the original straight background outside. Finite-source differentiation gives

\[
\partial_\theta^2f_N(\theta,\xi)
=(2\beta)^2\sum_{|i|,|j|\le N}
\Delta_{N,\theta}^\xi(i,j).
\tag{17}
\]

For any fixed row square, local stability and finite energy pass its finitely many conditional covariance differences to their homogeneous values, uniformly over \(\theta\in[0,1]\). Uniformity also follows directly from compactness of that parameter interval and uniqueness for locally convergent critically dominated fields. The common tail (6) then makes (17) converge uniformly to the right side of (16). Its limit is continuous by the same finite-square approximation.

The previously proved atom likelihood comparison gives uniform convergence of \(f_N\) to \(\log P_\theta^D\). At \(\theta=0\), the finite-source first derivatives converge to the homogeneous score by its established uniform row tail. Integrating (17) once and then twice therefore identifies the limiting first and second derivatives. This is an integrated passage through actual finite-source identities, not differentiation of a Fisher upper bound.

## Matching finite-observation Fisher bound

Write \(\mathcal I_k\), \(N_k\), and \(L_N\) for the explicit constants of the pinning theorem. Its same bound \(\mathcal I_k=O_{\beta,K}(\log(k+1))\) also holds for observing \(D\) under the reflected finite-segment family at every source length:

\[
I_{N,D}(\theta)\le\mathcal I_k,
\qquad N\ge1,\quad0\le\theta\le1.
\tag{18}
\]

Indeed truncate the varied score at \(m=\min\{N,N_k\}\) while retaining the actual background with its full finite plateau. That background is still reflection symmetric about \(z=0\). On a finite transverse strip its two open halves are conditionally independent given the central physical slice; therefore the established reflected-score Fisher identity bounds the inner score by \(4L_m\). The covariance comparison used in that identity is uniform in the actual admissible background and requires no longitudinal stationarity. The usual finite-observation passage gives the corresponding canonical bound.

If \(N\le N_k\), this is the whole score. If \(N>N_k\), the pinning mean estimate bounds the remaining conditional score uniformly by \(B_k/N_k\le1\). The same \(L^2\) triangle inequality as in the homogeneous theorem proves (18). This statement concerns a finite physical observation \(D\); it does not replace the complete-plane bound by a cardinality-independent constant.

## Transported entropy remainder

Let \(P_{N,\theta}^D\) be the finite-observation law of this reflected finite-segment family. For \(s<t\), put \(d=t-s\), and let \(U_{N,u}\) be the conditional susceptibility computed in the actual full state at amplitude \(u\). The exact conditional exponential identity gives

\[
\begin{aligned}
D(P_{N,t}^D\Vert P_{N,s}^D)
&=\int_s^t(u-s)I_{N,D}(u)\,du+\mathcal R_t,\\
D(P_{N,s}^D\Vert P_{N,t}^D)
&=\int_s^t(t-u)I_{N,D}(u)\,du+\mathcal R_s,
\end{aligned}
\tag{19}
\]

where, for example,

\[
\mathcal R_t=
\int_s^t(u-s)
\big[P_{N,u}^D(U_{N,u})-P_{N,t}^D(U_{N,u})\big]du.
\]

The analogous reverse remainder has weight \(t-u\) and transports to \(P_{N,s}^D\). Equations (15) and (18) give

\[
\operatorname{TV}(P_{N,t}^D,P_{N,u}^D)
\le\tfrac12\sqrt{\mathcal I_k}|t-u|,
\qquad
\boxed{\quad
|\mathcal R_t|,\ |\mathcal R_s|
\le\frac{M_k\sqrt{\mathcal I_k}}6\,d^3.
\quad}
\tag{20}
\]

Here \(\int_s^t(u-s)(t-u)\,du=d^3/6\). In particular,

\[
\boxed{\quad
J(P_{N,s}^D,P_{N,t}^D)
\le\mathcal I_kd^2+
\frac{M_k\sqrt{\mathcal I_k}}3\,d^3,
\qquad N\ge1.
\quad}
\tag{21}
\]

The same absolute remainder statement and upper bound hold for the actual homogeneous laws \(P_s^D,P_t^D\). They follow either by the uniform finite-pattern passage above or directly from the continuously twice differentiable log probabilities in (16). In the direct proof the transported function is \(\partial_u^2\log P_u^D\), whose matching mean equals \(-I_D(u)\); no infinite full-row conditional variance is defined.

The cubic term has a polynomial observation-size cost. Equations (19)–(21) quantify the genuine conditional-susceptibility transport on finite observations and improve the leading small-amplitude coefficient when that remainder is negligible. They do not imply \(O(d^2\log k)\) entropy uniformly at fixed strength or the desired complete-slab bound \(O(d^2[h+\log N])\).

## Scope and review

The new inputs are the augmented selected-edge reference kernel, the exact binary covariance update with its product term, and the summable compensation of conditional row covariances. The previous ghost-pinning, inherited third-response, critical canonical stability, and reflected finite-source Fisher results are used at their stated interfaces. The proof uses no positivity of a signed three-energy cumulant, no new infinite enhanced-line state, and no substitution of a transported fluctuation by a matching-law one.

The coordinating lattice-response author suggested the inherited-third route and independently identified the matching finite-observation Fisher refinement and the entropy remainder. The present branch checked the selected-edge relabelling, endpoint overlap, zero-coupling probe, covariance-vector sum, absolute tail, and integrated homogeneous passage. The [independent actual-file review](pinned-susceptibility-contrast-review.md) passed all twenty-one equations, constants, inherited interfaces, limit orders, and scope statements without correction. Only this message note was written; no navigation file, canonical file, old proof rerun, numerical scan, or commit was changed.

## Canonical promotion check

The source author read the complete promoted [canonical theorem](../work/pinned-susceptibility-contrast.md) and compared it with this reviewed source. All twenty-one equations, hypotheses, constants, inherited interfaces, proof steps, and scope statements are unchanged. The only promotion changes are three dependency-link locations and the final review-attribution paragraph. Author equivalence status: passed without correction. The separate [independent canonical actual-file review](pinned-susceptibility-contrast-review.md#canonical-actual-file-review) also passed without correction. This check appended only the present backlink and status; it made no canonical edit, repeated proof check, numerical scan, navigation change, or commit.
