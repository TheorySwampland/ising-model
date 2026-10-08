# Homogeneous line response on finite physical observations

Research date: 2026-10-08. This note proves logarithmic Fisher and affinity bounds for the actual homogeneous softened-line family on any finite set of physical plane spins. A sequential pinning estimate gives a polynomial cost in the observation cardinality and an inverse-distance error for truncating the line source. It transfers finite-segment estimates to the actual homogeneous laws without a free-cylinder boundary comparison or an assumed rate for critical boundary magnetization.

The pinning estimate uses the established normalized signed energy product comparison on a finite graph with an auxiliary ghost spin. Positive-field covariance bounds are applied only to its ferromagnetic reference. The source does not estimate an inverse transfer boundary weight or replace a transported conditional susceptibility by its matching-law expectation.

## Statement

Let \(\mu_\theta\), \(0\le\theta\le1\), be the canonical straight-twist state with homogeneous softened row coupling \(-\beta+2\beta\theta\), where \(\beta=\beta_c\). Use a common fixed gauge and coordinates in which the changed row consists of bonds

\[
e_j=\{x_j,y_j\},\qquad x_j=(0,0,j),\quad y_j=(1,0,j),
\qquad X_j=\sigma_{x_j}\sigma_{y_j},\qquad E_j=2\beta X_j.
\]

All off-row couplings retain the straight background. Let \(D\subset\{z=0\}\) be a nonempty finite set of \(k\) physical spins, and write \(P_\theta^D=\mu_\theta|_D\). Its transverse location and diameter are unrestricted. Define

\[
c_0=1-\tanh(6\beta)>0,\qquad
C_k=\frac{2K^2(k^3-k)}{3c_0},\qquad
B_k=4\beta C_k=\frac{8\beta K^2(k^3-k)}{3c_0},
\qquad K=K_{\rm IR}\ge1,
\tag{1}
\]

\[
L_N=\beta^2\left[1+\frac{4\pi^2}{3}K^2+8K^2\log(2N)\right],
\qquad
N_k=\max\{1,\lceil B_k\rceil\},
\qquad
\mathcal I_k=(2\sqrt{L_{N_k}}+1)^2.
\tag{2}
\]

In particular \(\mathcal I_k=O_{\beta,K}(\log(k+1))\). Every finite-pattern probability is continuously differentiable along the homogeneous path, with one-sided derivatives at its endpoints. Its actual observed Fisher information obeys

\[
\boxed{\quad
I_D(\theta)=\sum_{\xi\in\{-1,1\}^D}
P_\theta^D(\xi)
\left(\partial_\theta\log P_\theta^D(\xi)\right)^2
\le\mathcal I_k,
\qquad 0\le\theta\le1.
\quad}
\tag{3}
\]

For \(s,t\in[0,1]\), put \(d=|t-s|\). With unnormalized squared Hellinger distance \(H^2(P,Q)=\sum_\xi(\sqrt{P(\xi)}-\sqrt{Q(\xi)})^2\), affinity \(\mathcal A(P,Q)=\sum_\xi\sqrt{P(\xi)Q(\xi)}\), and Jeffreys divergence \(J(P,Q)=D(P\Vert Q)+D(Q\Vert P)\),

\[
\boxed{\quad
H^2(P_s^D,P_t^D)\le\frac14\mathcal I_kd^2,
\qquad
-\log\mathcal A(P_s^D,P_t^D)\le\frac14\mathcal I_kd^2,
\quad}
\tag{4}
\]

\[
\boxed{\quad
J(P_s^D,P_t^D)\le(1+3\beta k)\mathcal I_kd^2
\le C_{\beta,K}k\log(k+1)d^2.
\quad}
\tag{5}
\]

The affinity conclusion holds at every admissible strength. A separate direct consequence below retains the explicit full-strength power \(k^{-12\beta^2K^2}\). These are statements about actual homogeneous infinite-line states restricted to \(D\), not stationary free-cylinder slice laws.

## Positive reference with pins

Work first on a finite free physical subgraph of the cubic lattice, whose degree is at most six. Its actual couplings satisfy \(|\kappa_e|\le\beta\); its ferromagnetic physical reference has couplings \(\beta\) on every physical edge. Write \(G_0(x,y)\) for that reference's zero-field two-point function. Ferromagnetic domain monotonicity gives \(G_0(x,y)\le G_c(x,y)\).

For a finite set \(A\) of vertices, add a free ghost spin \(\sigma_g\) with positive couplings \(H\) to every vertex of \(A\). Conditioning the ghost to plus identifies its physical marginal with nonnegative fields \(H\mathbf1_A\). Let \(m_H(x)\) and \(\operatorname{Cov}_H\) be its physical magnetization and truncated covariance. The nonnegative-field GHS inequality implies

\[
0\le\operatorname{Cov}_H(\sigma_x,\sigma_a)\le G_0(x,a),
\qquad
0\le m_H(x)\le S_A(x):=\sum_{b\in A}G_0(x,b).
\tag{6}
\]

The first inequality follows by increasing the nonnegative fields from zero: their derivatives are nonpositive third cumulants. The second does not integrate a constant covariance bound up to an infinite field. Instead increase the fields to hard plus pins by ferromagnetic monotonicity and add those pins one at a time. Adding a plus pin at \(b\) changes the magnetization at \(x\) by
\(\operatorname{Cov}_{\rm previous}(\sigma_x,\sigma_b)/(1+m_{\rm previous}(b))\), which is at most \(G_0(x,b)\); previous plus pins have nonnegative magnetization. Finite-field approximation gives the same covariance comparison under those hard pins. Summation proves the second inequality in (6).

Only this standard positive-field consequence of GHS is used. Its finite-graph nonnegative-field form is already an input of [fourth-monotone-response.md](../work/fourth-monotone-response.md); a primary formulation is [Lebowitz, *GHS and other Inequalities*, equation (1.8)](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). No GHS inequality is applied to a signed physical state.

Let \(G_J\) be the zero-field two-point function on the augmented ferromagnetic graph. Conditioning the ghost and using spin-flip symmetry gives

\[
G_J(x,g)=m_H(x)\le S_A(x),
\qquad
G_J(x,a)=\operatorname{Cov}_H(\sigma_x,\sigma_a)+m_H(x)m_H(a)
\le G_0(x,a)+S_A(x).
\tag{7}
\]

The last step uses \(m_H(a)\le1\).

## Sequential signed pinning

Now impose any desired signs \(\tau_b\in\{-1,1\}\) on the actual vertices \(b\in A\). At finite \(H\), represent the associated fields by signed ghost couplings \(H\tau_b\sigma_b\sigma_g\). The change of variables \(\eta_x=\sigma_x\sigma_g\) identifies the augmented zero-field model with the physical signed model having fields \(H\tau_b\) on \(A\), together with an independent fair ghost. Even physical bond energies are unchanged by that variable change. Sending \(H\to\infty\) gives the original physical model conditioned on the prescribed signs in \(A\).

For a further unpinned vertex \(a\notin A\), the exact binary conditioning identity is

\[
\mathbb E[X\mid\eta_a=\tau]-\mathbb EX
=\frac{\tau\operatorname{Cov}(X,\eta_a)}{1+\tau\mathbb E\eta_a},
\qquad
1+\tau\mathbb E\eta_a\ge c_0,
\tag{8}
\]

where \(X=\sigma_x\sigma_y\) is an even physical bond observable. The denominator bound is uniform in all preceding signed pins and in \(H\): vertex \(a\) has no ghost edge, so its one-site physical conditional field has magnitude at most \(6\beta\), and averaging gives \(|\mathbb E\eta_a|\le\tanh(6\beta)\).

The covariance in (8) equals the augmented zero-field covariance of \(\sigma_x\sigma_y\) and \(\sigma_a\sigma_g\). Apply the established [signed energy product bound](../work/signed-energy-product.md) on that finite augmented graph, comparing the signed ghost couplings with their positive absolute values. Equations (7)–(8) give

\[
\left|\mathbb E[X\mid\eta_a=\tau]-\mathbb EX\right|
\le\frac1{c_0}
\left[
G_0(x,a)S_A(y)+S_A(x)G_0(y,a)+2S_A(x)S_A(y)
\right].
\tag{9}
\]

The auxiliary ghost couplings need not be critically bounded: the signed product theorem permits arbitrary finite comparison couplings on a finite graph. Critical domination is used only for the physical propagators after (7). All bounds in (9) are independent of \(H\), so they pass to the hard-pin limit.

Enumerate the \(k\) observed vertices of \(D\) and add their prescribed signs successively. For the remote row bond \(e_j\), \(j\ne0\), all propagators from its endpoints to \(D\) are at most \(K/|j|\). At the step with \(r\) previous pins, (9) is at most \(2r(r+1)K^2/(c_0j^2)\). Thus

\[
\boxed{\quad
\left|\mathbb E_\kappa[X_j\mid\sigma_D=\xi]
-\mathbb E_\kappa X_j\right|
\le\frac{2K^2}{c_0j^2}\sum_{r=0}^{k-1}r(r+1)
=\frac{C_k}{j^2},
\quad j\ne0.
\quad}
\tag{10}
\]

In particular the first pin has zero effect on an even observable, as required by zero-field spin-flip symmetry. At \(k=1\), \(C_k=B_k=0\), and all observed one-spin laws are the same fair law.

Pass (10) from finite free physical graphs to any canonical critically dominated signed background. Finite energy gives a uniform positive lower bound for every fixed observed atom, so conditional expectations pass through local convergence. The estimate remains uniform in the pattern, the transverse position of \(D\), and the background.

## Remote profile and log-density tail

Suppose two admissible backgrounds differ only at row indices \(|j|>N\), with actual coupling increments \(a_j\). For finitely many changes, differentiate the logarithm of an observed atom probability along their linear interpolation. Its derivative is the sum of \(a_j\) times the conditional mean-minus-mean in (10). Consequently

\[
\boxed{\quad
\max_{\xi\in\{-1,1\}^D}
\left|\log\frac{P_1^D(\xi)}{P_0^D(\xi)}\right|
\le C_k\sum_{|j|>N}\frac{|a_j|}{j^2}.
\quad}
\tag{11}
\]

For infinitely many changes, truncate the changed indices. They are uniformly bounded by \(2\beta\), the right side is summable, and local stability identifies the actual canonical limiting atom probabilities. Their finite-energy lower bounds permit passage of the logarithms. This proves (11) for the infinite remote profile. No full-configuration density for that infinite change is asserted.

For the homogeneous baseline \(\mu_s\), let \(\nu_{s\to t,N}\) be the actual finite-segment law

\[
\frac{d\nu_{s\to t,N}}{d\mu_s}
=\frac{\exp[(t-s)\sum_{j=-N}^NE_j]}
{\mu_s\exp[(t-s)\sum_{j=-N}^NE_j]}.
\]

Its row amplitude is \(t\) on the segment and \(s\) outside. The homogeneous target \(\mu_t\) differs only outside the segment, by coupling increments of magnitude \(2\beta d\). Since \(\sum_{j>N}j^{-2}\le N^{-1}\), (11) gives

\[
\boxed{\quad
\max_\xi\left|
\log\frac{P_t^D(\xi)}{\nu_{s\to t,N}^D(\xi)}
\right|
\le\frac{B_kd}{N}.
\quad}
\tag{12}
\]

This is longitudinal source truncation in the actual canonical model, not replacement by a free transverse cylinder.

## Finite segment in a homogeneous baseline

The mixed-partition proof of [tilted-plane-response.md](../work/tilted-plane-response.md) applies with \(\mu_s\) as its baseline. Here is the required interface. At finite free transverse width, the homogeneous softened baseline is longitudinally reflection symmetric and has the usual nearest-neighbor physical transfer representation. With
\(H_-=\sum_{j=-N}^{-1}E_j\) and \(H_+=\sum_{j=1}^NE_j\), define

\[
Z_s(u,v)=\mu_s\exp\left[(u-s)H_-+(v-s)H_+
+\left(\frac{u+v}{2}-s\right)E_0\right],
\qquad F_s(u,v)=\log Z_s(u,v).
\tag{13}
\]

Take \(u,v\) between \(s\) and \(t\). Every actual row coupling in (13) is admissible, even when \(t<s\). Conditional independence of the two open half-lines given the finite physical central slice gives the same mixed-partition affinity identity as before. Moreover
\(\partial_u\partial_vF_s=\operatorname{Cov}(H_-+E_0/2,H_++E_0/2)\), whose absolute value is at most \(L_N\) by the signed energy product theorem and the same inverse-square sums. Reflection gives \(F_s(u,v)=F_s(v,u)\). Integrating the mixed derivative over the parameter square proves

\[
\boxed{\quad
-\log\mathcal A(\mu_s|_{z=0},\nu_{s\to t,N}|_{z=0})
\le\tfrac12L_Nd^2,
\qquad
I^{\rm plane}_{s\to u,N}\le4L_N.
\quad}
\tag{14}
\]

The Fisher bound uses the exact finite-width identity
\(I=\operatorname{Var}E_0+4\operatorname{Cov}(E_0,H_+)+4\operatorname{Cov}(H_-,H_+)\), again in the actual reflected finite-segment law. Its terms are bounded by \(4\beta^2\), \((16\pi^2/3)\beta^2K^2\), and \(32\beta^2K^2\log(2N)\). These are the constants in \(4L_N\).

To obtain the canonical inequalities in (14), first restrict to finitely many observed plane spins, pass the fixed bounded source and probabilities through transverse exhaustion, and then exhaust the observed plane. The Fisher passage uses bounded-source conditional expectations. The affinity passage uses monotonicity under restriction and its finite-observation limit. Only the finite-width identity used conditional half-line factorization; no such identity is asserted on an infinite plane.

Restrict the first bound in (14) to \(D\), and use (12) multiplicatively in the affinity integral. Exactly one endpoint density is replaced, so

\[
\boxed{\quad
-\log\mathcal A(P_s^D,P_t^D)
\le\frac12L_Nd^2+\frac{B_kd}{2N},
\qquad N\ge1.
\quad}
\tag{15}
\]

For example, \(N=\max\{1,\lceil B_k/d\rceil\}\) for \(d>0\) gives an entirely explicit bound \(O_{\beta,K}(d^2[1+\log((k+1)/d)])\); \(k=1\) is trivial. The Fisher argument next removes the \(\log(1/d)\) from the final theorem.

## Actual homogeneous score and Fisher information

For a fixed homogeneous amplitude \(\theta\), define its finite-source observed score

\[
\ell_{\theta,N}(\xi)=2\beta\sum_{j=-N}^N
\left[\mathbb E_{\mu_\theta}(X_j\mid\sigma_D=\xi)
-\mathbb E_{\mu_\theta}X_j\right].
\]

This is the derivative at zero of the observed finite-segment perturbation in its matching homogeneous baseline. Equation (10) makes the corresponding full-row series absolutely and uniformly convergent. Denote its sum by \(\ell_\theta(\xi)\). Then

\[
\|\ell_\theta-\ell_{\theta,N}\|_\infty\le\frac{B_k}{N},
\qquad
\|\ell_{\theta,N}\|_{L^2(P_\theta^D)}\le2\sqrt{L_N}.
\tag{16}
\]

The second assertion is the Fisher part of (14), at the matching amplitude \(u=\theta\) with baseline \(s=\theta\), followed by restriction to \(D\).

The series is the actual homogeneous score, not merely a formal response. To see this, compare \(P_{\theta+v}^D\) with \(\nu_{\theta\to\theta+v,N}^D\). Equation (12) bounds the difference of their logarithms by \(B_k|v|/N\). At fixed \(N\), divide by \(v\) and let \(v\to0\) inside the admissible interval. The finite-source quotient tends to \(\ell_{\theta,N}\). Its distance from the uniformly convergent series is at most \(B_k/N\). Sending \(N\to\infty\) proves \(\partial_\theta\log P_\theta^D=\ell_\theta\). Local canonical stability and finite energy make each finite partial sum continuous in \(\theta\); the uniform tail in (16) makes the limiting derivative continuous as well.

Using \(N=N_k\), the triangle inequality in \(L^2(P_\theta^D)\) yields

\[
\|\ell_\theta\|_2
\le2\sqrt{L_{N_k}}+\frac{B_k}{N_k}
\le2\sqrt{L_{N_k}}+1.
\tag{17}
\]

This proves (3). The ceiling convention also covers \(B_k<1\), and \(B_1=0\) causes no division by zero. Since \(N_k\le1+B_k=O_{\beta,K}((k+1)^3)\), (2) has the stated logarithmic growth.

## Affinity and entropy along the homogeneous path

Differentiate the square roots of the finitely many positive atom probabilities. Their squared Euclidean derivative norm is \(I_D(\theta)/4\). Integrating and applying (3) proves the Hellinger bound in (4).

For the logarithmic affinity, put \(F_k=\mathcal I_k/4\), so \(F_k\ge L_{N_k}\). If \(F_kd^2\le1\), the Hellinger bound gives \(H^2\le F_kd^2\le1\), and
\(-\log\mathcal A=-\log(1-H^2/2)\le H^2\le F_kd^2\).
If \(F_kd^2>1\), use (15) at \(N_k\):

\[
-\log\mathcal A(P_s^D,P_t^D)
\le\tfrac12L_{N_k}d^2+\tfrac12d
\le\tfrac12F_kd^2+\tfrac12
\le F_kd^2.
\tag{18}
\]

This proves the affinity bound for all admissible amplitudes, including the intermediate and full-strength regimes.

For entropy, partial one-site conditioning preserves the finite-energy probability interval \([p_*,1-p_*]\), where \(p_*=(1+e^{12\beta})^{-1}\). Revealing the \(k\) observed spins successively gives \(p_*^k\le P_\theta^D(\xi)\le(1-p_*)^k\), hence \(|\log(P_t^D/P_s^D)|\le12\beta k\). For any two positive numbers, the quotient of their Jeffreys integrand by their squared square-root difference is \(|z|\coth(|z|/4)\), with \(z\) their log ratio. It is at most \(|z|+4\). Therefore

\[
J(P_s^D,P_t^D)
\le(4+12\beta k)H^2(P_s^D,P_t^D)
\le(1+3\beta k)\mathcal I_kd^2.
\tag{19}
\]

This proves (5). The use of finite energy here is a logarithmic density bound; no exponentially small atom lower bound is inserted into the response estimate.

## Fixed strength and growing observation

The raw transfer inequality retains a sharper explicit full-strength power. Put \(b_0=8\beta K^2/(3c_0)\). Since \(N_k\le1+B_k\le(1+b_0)k^3\), (15) with \(d=1\) implies

\[
\boxed{\quad
\mathcal A(P_0^D,P_1^D)
\ge c_{\beta,K}\,k^{-12\beta^2K^2},
\qquad
c_{\beta,K}=
\exp\!\left[-\frac12-
\frac{\beta^2}{2}\left(1+\frac{4\pi^2}{3}K^2
+8K^2\log[2(1+b_0)]\right)\right]>0.
\quad}
\tag{20}
\]

This is an actual canonical finite-observation affinity bound. The displayed power is an upper-control exponent from the estimates, not an identified critical exponent.

For a concrete growing observation, let \(\ell_n=1+\log n\), \(r_n=\lfloor n/\ell_n\rfloor\), and use

\[
D_n=\{-r_n,\ldots,r_n+2\}
\times\{-r_n-1,\ldots,r_n+2\}\times\{0\}.
\]

Then \(1\le r_n\le n\), \(k_n=|D_n|\le30n^2/\ell_n^2\), and \(\mathcal I_{k_n}\le C_{\beta,K}\ell_n\). Consequently

\[
\boxed{\quad
\sup_{\substack{s,t\in[0,1]\\|t-s|\le1/n}}
J(P_s^{D_n},P_t^{D_n})
\le\frac{C_{\beta,K}}{\ell_n}\longrightarrow0.
\quad}
\tag{21}
\]

There is no magnetization cutoff in \(r_n\). More generally, (5) gives vanishing two-sided entropy for any plane observations of cardinality \(k_n\) and amplitudes satisfying \(k_n\log(k_n+1)|t_n-s_n|^2\to0\).

## Scope and review

The polynomial affinity and logarithmic Fisher estimates concern every finite physical observation set in one plane. They do not assert positive overlap or mutual absolute continuity on the complete infinite plane at full strength. The sublinear error (12) is a source-truncation estimate in a fixed canonical spatial model; no free-cylinder full-slice law is substituted for a canonical restriction.

The complete-slab finite-segment reverse entropy target \(O((t-s)^2[h+\log N])\) remains separate. Its inverse transfer boundary weight and transported conditional susceptibility are not estimated here. No global exponential density is assumed for a homogeneous infinite-row change.

The coordinating lattice-response author proposed the ghost-pinning mechanism and derived the sharper pin sum and fixed-strength affinity transfer. The present branch independently checked the ghost conditioning, positive-reference bounds, finite-energy denominator, and finite-segment interface, and developed the homogeneous score-series consequence concurrently with that author. The `conditional_color_lift` reviewer separately reconstructed the pinning and transfer mechanism and checked the primary GHS interface before this source was written. The subsequent [independent actual-file review](pinned-pattern-line-transfer-review.md) passed all twenty-one equations in this source and the canonical version without correction. The existing signed energy product, critical canonical stability, and finite-segment plane proofs are used as established inputs. Only this message note was written; no canonical file, navigation file, numerical scan, or commit was changed.

## Canonical promotion check

The promoted [canonical finite-observation theorem](../work/pinned-pattern-line-transfer.md) was read in full and compared with this source. All twenty-one equations, the pinning and positive-reference hypotheses, normalized likelihood-tail estimate, homogeneous difference-quotient argument, constants and ceiling conventions, all-strength bounds, growing-observation rate, and scope agree. The three changed dependency links point to the same established inputs; the remaining difference is the source and review paragraph. No mathematical or editorial correction was needed.

This is the author's equivalence check of the promoted text. The separate [independent actual-file audit](pinned-pattern-line-transfer-review.md) subsequently passed the complete source and canonical theorem, including all twenty-one equations, with no correction.
