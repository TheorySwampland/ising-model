# Cylinder comparison on growing physical observations

Research date: 2026-10-08. This note converts the existing common-mixture coupling into a two-sided relative-entropy comparison between an interior observation of a free cylinder and the corresponding canonical state. Combining that comparison with the logarithmic cylinder fidelity susceptibility gives an explicit growing-observation continuity theorem for the actual infinite-line softened family.

The comparison uses Hamming transport, not a triangle inequality for relative entropy. It does not transfer the polynomial finite-cylinder unit-shift affinity bound to arbitrary growing restrictions of the canonical slice.

The later [quadratic cylinder transfer](quadratic-cylinder-transfer.md) preserves the linear boundary error while making the amplitude term quadratic. At amplitude separation at most \(1/n\), it permits every geometric radius cap \(n^\gamma\), \(\gamma<1\), and the concrete cap \(n/\log(en)\), with the same \(m_c(n)^{-1/4}\) cutoff. The actual observation radius remains limited by that magnetization modulus.

For finite plane observations of the homogeneous canonical family, the subsequent [pinned-pattern transfer](pinned-pattern-line-transfer.md) supersedes that magnetization cutoff: it gives radius \(\lfloor n/\log(en)\rfloor\) and two-sided entropy \(O(1/\log(en))\) at amplitude separation at most \(1/n\). Its direct longitudinal comparison also proves polynomial fixed-strength affinity on every finite plane observation set. Positive complete-plane overlap and logarithmic complete-slab reverse entropy remain open.

## Local agreement and Hamming transport

Let two zero-field nearest-neighbor Gibbs laws on the cubic lattice have couplings of magnitude at most \(\beta=\beta_c\), and suppose their specifications agree on a finite region \(U\), including every interaction that touches \(U\). One law may be a free-cylinder law, extended by independent spins outside the cylinder and zero couplings there. Let \(D\subset U\) be a finite observed spin set, with \(k=|D|\), and let \(P_D,Q_D\) be the two marginal laws.

For configurations on \(D\), use the ordinary Hamming distance

\[
d_D(\sigma,\tau)=\#\{x\in D:\sigma_x\ne\tau_x\},
\qquad
W_{1,D}(P,Q)=\inf_{\Gamma\in\operatorname{Cpl}(P,Q)}
\mathbb E_\Gamma d_D.
\tag{1}
\]

The [common-mixture exploration](thermodynamic-limit.md#common-mixture-bound) supplies a coupling that agrees simultaneously at every vertex outside the upper wired boundary cluster. Its disagreement probability at a particular vertex \(x\) is therefore at most the critical wired connection probability from \(x\) to \(\partial U\), equal to the critical plus magnetization \(m_U^+(x)\). Consequently

\[
\boxed{\quad
W_{1,D}(P_D,Q_D)\le\sum_{x\in D}m_U^+(x).
\quad}
\tag{2}
\]

This uses the joint coupling on the entire unexplored region, not just the total variation bound for the whole set \(D\). To compare Gibbs laws, first condition each law on its boundary spins around \(U\), use that coupling for the two finite conditional kernels, and then average the boundary samples. The upper wired exploration has the same law for every pair of boundary values, so its vertex-wise bound survives this averaging.

Let

\[
m_c(b)=\langle\sigma_0\rangle^+_{B_b(0),\beta_c},
\]

where \(B_b(x)\) is the lattice \(\ell^1\) ball. If \(B_b(x)\subset U\) for every \(x\in D\), domain monotonicity of the comparison magnetization gives

\[
W_{1,D}(P_D,Q_D)\le k\,m_c(b).
\tag{3}
\]

The established critical uniqueness result gives \(m_c(b)\downarrow0\). No decay exponent is used below.

## Finite energy converts transport to entropy

Every one-site conditional field has magnitude at most \(6\beta\). Therefore its conditional odds are between \(e^{-12\beta}\) and \(e^{12\beta}\). Conditioning on only a subset of the other spins preserves the corresponding probability interval by the tower property. In particular, every finite marginal has full support and, for a configuration \(\sigma\) and one-spin flip \(\sigma^x\),

\[
\left|\log\frac{P_D(\sigma^x)}{P_D(\sigma)}\right|
\le12\beta.
\tag{4}
\]

The same estimate applies to a free cylinder, where the degree is at most six, and to \(Q_D\). Thus \(f=\log(P_D/Q_D)\) is \(24\beta\)-Lipschitz for the Hamming distance. For any coupling of the two marginals,

\[
\begin{aligned}
J(P_D,Q_D)
&:=D(P_D\Vert Q_D)+D(Q_D\Vert P_D)\\
&=P_D(f)-Q_D(f)
\le24\beta\,\mathbb E d_D.
\end{aligned}
\tag{5}
\]

Taking the coupling infimum proves the general finite-energy comparison

\[
\boxed{\quad
J(P_D,Q_D)\le24\beta W_{1,D}(P_D,Q_D).
\quad}
\tag{6}
\]

Combining (2)–(3) with (6) gives the quantitative local-agreement theorem

\[
\boxed{\quad
D(P_D\Vert Q_D)+D(Q_D\Vert P_D)
\le24\beta\sum_{x\in D}m_U^+(x)
\le24\beta k\,m_c(b).
\quad}
\tag{7}
\]

Both directed entropies are nonnegative, so the same right side bounds each one separately. There is no exponential penalty in the number of observed spins and no entropy-continuity logarithm. The cancellation of the two entropy terms in the Jeffreys divergence is what permits the direct Lipschitz argument.

## Cylinder and canonical slice

Let \(\mu_\theta\), \(0\le\theta\le1\), be the actual canonical state with homogeneous softened row coupling \(\beta(2\theta-1)\). For a compatible finite transverse set \(W\), let \(\pi_{\theta,W}=\psi_{\theta,W}^2\) be the stationary physical slice law in the free infinite cylinder \(W\times\mathbb Z\). For \(D\subset W\times\{0\}\), write \(\mu_\theta^D\) and \(\pi_{\theta,W}^D\) for the corresponding finite marginals.

Suppose a finite \(U\) contains all balls \(B_b(x)\), \(x\in D\), and that \(U\cup\partial U\subset W\times\mathbb Z\). The canonical and cylinder specifications then agree throughout the required neighborhood. The preceding theorem gives uniformly in \(\theta\)

\[
\boxed{\quad
J(\mu_\theta^D,\pi_{\theta,W}^D)
\le24\beta k\,m_c(b).
\quad}
\tag{8}
\]

This is a comparison of growing interior observations when \(k\,m_c(b)\to0\), rather than only a fixed-observable local limit.

The established [physical cylinder fidelity susceptibility](../msg/cylinder-perron-affinity.md#softened-physical-fidelity-susceptibility) supplies

\[
\sup_{0\le\theta\le1}\|\partial_\theta\psi_{\theta,W}\|_2^2
\le\mathcal F_W,
\qquad
\mathcal F_W=
\beta^2\left[1+8K^2\left(\mathfrak h_{L_W-1}+\frac{28}{9}\right)\right],
\tag{9}
\]

\[
K=K_{\rm IR}\ge1,\qquad
L_W=\lceil2K|W|\rceil,\qquad
\mathfrak h_j=\sum_{a=1}^{j}a^{-1}.
\]

Hence, for \(d=|t-s|\), the physical full-slice total variation bound and its restriction are

\[
\operatorname{TV}(\pi_{s,W}^D,\pi_{t,W}^D)
\le\operatorname{TV}(\pi_{s,W},\pi_{t,W})
\le\|\psi_{s,W}-\psi_{t,W}\|_2
\le d\sqrt{\mathcal F_W}.
\tag{10}
\]

The Perron vectors are chosen positive and normalized, so their Euclidean distance is the square-root-density distance. The norm integral in (10) is valid along the entire admissible scalar path, including one-sided endpoint derivatives.

A maximal coupling on the finite spin space gives
\(W_{1,D}(P,Q)\le k\operatorname{TV}(P,Q)\). Glue the two outer common-mixture couplings to such a middle coupling and apply the Hamming triangle inequality. This gives

\[
W_{1,D}(\mu_s^D,\mu_t^D)
\le k\left[2m_c(b)+d\sqrt{\mathcal F_W}\right].
\tag{11}
\]

Each canonical endpoint law has the finite-energy property used in (6). Therefore

\[
\boxed{\quad
D(\mu_s^D\Vert\mu_t^D)+D(\mu_t^D\Vert\mu_s^D)
\le24\beta k
\left[2m_c(b)+|t-s|\sqrt{\mathcal F_W}\right].
\quad}
\tag{12}
\]

The triangle operation occurred in the genuine transport distance \(W_{1,D}\), not in relative entropy. Equation (12) concerns the actual infinite-line family; no global exponential density between \(\mu_s\) and \(\mu_t\) is assumed.

## An explicit growing observation

Use the compatible rectangles

\[
W_R=\{-R,\ldots,R+2\}\times\{-R-1,\ldots,R+2\}.
\tag{13}
\]

Fix any \(0<\gamma<1/2\). For integers \(n\ge1\), choose

\[
R_n=4n,\qquad b_n=n,\qquad
r_n=\left\lfloor
\min\{n^\gamma,m_c(n)^{-1/4}\}
\right\rfloor,
\qquad D_n=W_{r_n}\times\{0\}.
\tag{14}
\]

The finite-box plus magnetization is positive, and it tends to zero. Thus \(r_n\to\infty\). Also \(r_n\le n\), so the radius-\(n\) neighborhood of \(D_n\), together with its boundary, lies inside \(W_{4n}\times\mathbb Z\): its transverse enlargement is at most \(r_n+n+1\le2n+1\le4n\). All buffer hypotheses above hold.

Since \(r_n\ge1\), the observation cardinality satisfies

\[
k_n=|D_n|=(2r_n+3)(2r_n+4)
\le30r_n^2
\le30\min\{n^{2\gamma},m_c(n)^{-1/2}\}.
\tag{15}
\]

Consequently the growing observation has a uniform two-sided cylinder approximation:

\[
\boxed{\quad
\sup_{\theta\in[0,1]}
J(\mu_\theta^{D_n},\pi_{\theta,W_{4n}}^{D_n})
\le720\beta\sqrt{m_c(n)}\longrightarrow0.
\quad}
\tag{16}
\]

For arbitrary admissible sequences \(s_n,t_n\) with \(|t_n-s_n|\le n^{-1}\), (12) gives

\[
\boxed{\quad
J(\mu_{s_n}^{D_n},\mu_{t_n}^{D_n})
\le1440\beta\sqrt{m_c(n)}
+720\beta n^{2\gamma-1}\sqrt{\mathcal F_{W_{4n}}}.
\quad}
\tag{17}
\]

Here \(|W_{4n}|=(8n+3)(8n+4)\le132n^2\), so \(L_{W_{4n}}\le396Kn^2\). The explicit expression (9) therefore gives \(\mathcal F_{W_{4n}}=O_{\beta,K}(\log(2n))\). Thus

\[
\boxed{\quad
\sup_{\substack{s,t\in[0,1]\\|t-s|\le1/n}}
J(\mu_s^{D_n},\mu_t^{D_n})
\le C_{\beta,K}
\left[\sqrt{m_c(n)}
+n^{2\gamma-1}\sqrt{\log(2n)}\right]
\longrightarrow0.
\quad}
\tag{18}
\]

Both directed relative entropies therefore vanish on this explicit growing sequence of complete physical spin observations, uniformly over the baseline amplitudes. For the concrete choice \(\gamma=1/4\), the second error is \(n^{-1/2}\sqrt{\log(2n)}\). The first error uses only the established critical modulus, with no presumed power law.

## Scope and review

The construction gives a genuine growing-set relative-entropy approximation of the cylinder by the canonical state, and a growing-set two-sided entropy continuity result for the infinite homogeneous softened family. The observation radius is specified by (14), rather than chosen through an unverified comparison between a polynomial affinity and an unknown magnetization rate.

It does not assert that the full free-cylinder slice law is close to the canonical restriction on the entire cylinder cross-section, where there is no buffer. It does not transfer a fixed unit-amplitude polynomial affinity bound to arbitrary growing canonical observations, prove a positive complete-plane overlap, or determine the infinite-width Perron atom. The small amplitude separation in (18) and the interior observation are part of the statement.

The [source derivation](../msg/cylinder-canonical-comparison.md) records the joint coupling, finite-energy entropy comparison, and explicit polynomial-cylinder sequence. The coordinating slab author independently read and reconstructed all eighteen equations, including the buffer geometry and the growing-observation constants. The independent [actual-file review](../msg/cylinder-observation-transfer-review.md) passed all eighteen equations in the source and canonical versions, including the simultaneous coupling, Jeffreys conversion, transport triangle, and growing-observation limit. The prior common-mixture and cylinder susceptibility proofs were used as established inputs without rerunning them. No numerical scan or infinite-plane factorization is used.
