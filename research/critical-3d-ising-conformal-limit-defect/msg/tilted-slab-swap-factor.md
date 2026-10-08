# Exterior orientation in the tilted slab affinity

Research date: 2026-10-08. This finite-transverse-width identity isolates the exterior-orientation contribution to the physical slab affinity. The subsequent [far-end comparison](tilted-slab-gluing.md) controls its infinitesimal Fisher contribution. The later [uniform-width refinement of the slab-affinity theorem](../work/slab-affinity-response.md#uniform-width-and-exterior-swap) now also controls the unrestricted finite-amplitude factor itself. The earlier missing estimate is therefore closed, with exact factorization at finite width and an inequality for the canonical complete slab.

## Exact factorization

Use \(E_k=2\beta_c\alpha_{q_k}\), \(0\le h<N\), \(n=N-h\), \(p=2h+1\), and

\[
B_c=\sum_{k=-h}^{h}E_k,\qquad
H_- =\sum_{k=-N}^{-h-1}E_k,\qquad
H_+ =\sum_{k=h+1}^{N}E_k.
\]

Let \(P_s\) denote the complete physical slab law under the uniform finite-segment amplitude \(s\in[0,1]\). For two amplitudes \(s,t\), put \(m=(s+t)/2\) and define the physical mixed-source partition ratio

\[
Z(s,t)=\mathbb E_0 e^{sH_-+tH_++mB_c}.
\tag{1}
\]

Let \(Q_{s,t}\) be the complete slab marginal of the same mixed-source model. Every coupling is admissible. Reflection about zero exchanges \(Q_{s,t}\) and \(Q_{t,s}\), and their full partition ratios are equal.

On a finite transverse strip, write a slab spin configuration as \(y\), its boundary slices as \(x_-,x_+\), and its internal unnormalized Gibbs weight as \(w_s(y)\). Let \(a_s(x)\) denote its positive exterior half-line weight, with the exterior source of length \(n\) and amplitude \(s\). Reflection makes the same function applicable at the two boundaries. Source couplings are linear, so \(\sqrt{w_s(y)w_t(y)}=w_m(y)\). The unnormalized slab weights are therefore

\[
P_s(y)\propto w_s(y)a_s(x_-)a_s(x_+),
\qquad
Q_{s,t}(y)\propto w_m(y)a_s(x_-)a_t(x_+).
\]

Taking square roots and summing proves the exact factorization

\[
\boxed{\quad
\mathcal A(P_s,P_t)
=\frac{Z(s,t)}{\sqrt{Z(s,s)Z(t,t)}}
\mathcal A(Q_{s,t},Q_{t,s}).
\quad}
\tag{2}
\]

The second factor is the affinity for distinguishing which exterior half has which amplitude, using the observed central slab. At \(h=0\), both boundary variables are the same slice, the products \(a_s(x)a_t(x)\) agree pointwise, and this factor is exactly one. Equation (2) then reduces to the proved plane identity.

## Controlled first factor

Write \(F=\log Z\). Its mixed derivative is an ordinary physical covariance in the admissible mixed background:

\[
F_{st}(s,t)
=\operatorname{Cov}_{s,t}
\left(H_-+\frac12B_c,H_++\frac12B_c\right).
\tag{3}
\]

Let \(K=K_{\rm IR}\) and let \(C_E=4\beta_c^2[1+2\pi^2K^2/3]\) be the established energy row-sum constant. The signed energy product bound gives

\[
|F_{st}(s,t)|\le L_{N,h},
\qquad
L_{N,h}=\frac14C_Ep
+8\beta_c^2K^2\left[1+\log(N+h)+\log(2n)\right].
\tag{4}
\]

Indeed, the central variance contributes at most \(C_Ep/4\). Each central/exterior covariance is bounded by

\[
8\beta_c^2K^2
\sum_{i=1}^{p}\sum_{j=1}^{n}(i+j-1)^{-2}
\le8\beta_c^2K^2 H_{p+n-1}
\le8\beta_c^2K^2[1+\log(N+h)].
\]

Their coefficients are one half each. The exterior/exterior term is at most \(8\beta_c^2K^2\log(2n)\), since its source separation is \(2h+i+j\ge i+j\). Reflection makes \(F(s,t)=F(t,s)\), and the rectangular integration used for the plane proves

\[
\frac{Z(s,t)}{\sqrt{Z(s,s)Z(t,t)}}
\ge e^{-L_{N,h}(t-s)^2/2}.
\tag{5}
\]

Thus the first factor already has the desired \(O(h+\log N)\) exponent. It does not lower-bound the total affinity without control of the second factor of (2).

## Fisher form of the same correction

At a common amplitude \(\theta\), let \(g_\pm\) be the conditional means of \(H_\pm\) given their respective boundary slices in the actual uniformly tilted finite-segment strip. Conditioning on the slab gives

\[
\mathbb E_\theta[B_c+H_-+H_+\mid\mathscr S_h]
=B_c+g_-(X_{-h})+g_+(X_h).
\]

The exterior halves are conditionally independent given the slab, so
\(\operatorname{Cov}_\theta(H_-,H_+)=\operatorname{Cov}_\theta(g_-,g_+)\). The central source is slab-measurable. Expanding the variance therefore gives the exact identity

\[
\boxed{\quad
I_{N,h}(\theta)
=4F_{st}(\theta,\theta)
+\operatorname{Var}_\theta\!\left[
g_+(X_h)-g_-(X_{-h})\right].
\quad}
\tag{6}
\]

The first term is bounded above by \(4L_{N,h}\). The second is precisely the Fisher correction from resolving the orientation of the exterior source. It is zero at \(h=0\). For a nonzero slab it is a projected **longitudinally odd** source, rather than another same-sign mirrored covariance. This is the infinitesimal form of the second factor in (2). Its size is now controlled by the subsequent [far-end comparison](tilted-slab-gluing.md): each individual boundary-score variance is at most \(D\log(2n)+C_B\theta h\) when \(h\le N/2\), and the full-source bound handles thicker slabs. Thus this Fisher correction is no longer an unresolved obstruction.

## Finite-amplitude closure

The subsequently proved estimate is

\[
-\log\mathcal A(Q_{s,t},Q_{t,s})
\le C(t-s)^2[h+\log(2N)]
\tag{7}
\]

uniformly in transverse width, and also for the canonical complete-slab laws of the two mixed sources. This is [slab-affinity-response.md, (36)](../work/slab-affinity-response.md#uniform-width-and-exterior-swap). An \(O(h)\) bound without the logarithmic term would be stronger; no such strengthening is claimed. At \(h=0\), the finite-strip factor is exactly one.

The added input is the [signed-row fourth-moment bound](../work/signed-spatial-third-response.md#uniform-score-moment), equation (13c), which holds in arbitrary critically dominated inhomogeneous backgrounds already at finite width. Inserting it into the existing far-end variance comparison makes the full slab Fisher bound uniform in width. The pressure-cancellation affinity proof can consequently perform its final small-distance absorption before the transverse limit, giving a uniform finite-strip bound on \(-\log\mathcal A(P_s,P_t)\).

Writing \(\Xi=[\log Z(s,s)+\log Z(t,t)]/2-\log Z(s,t)\), the mixed-covariance estimate above gives \(|\Xi|\le L_{N,h}(t-s)^2/2\). The exact factorization then gives

\[
-\log\mathcal A(Q_{s,t},Q_{t,s})
=-\log\mathcal A(P_s,P_t)-\Xi,
\]

which proves (7) without assuming a sign for \(\Xi\). This is a finite-strength consequence of the pressure comparison and the newly uniform strip moment input, rather than an inference from Fisher information alone.

The exact slab log likelihood ratio is a boundary difference:

\[
\log\frac{dQ_{s,t}}{dQ_{t,s}}(y)
=r_{s,t}(x_-)-r_{s,t}(x_+),
\qquad
r_{s,t}(x)=\log\frac{a_s(x)}{a_t(x)}.
\tag{8}
\]

This is a difference between two actual conditional half-line free energies. Its pointwise range bound remains proportional to \(N-h\); it is not the sum of only the central \(2h+1\) rung energies. Thus treating (7) as a bounded central perturbation is not justified.

Equivalently, the raw mixed partition expression is an **upper** bound on the slab affinity: the missing factor in (2) is at most one. Arithmetic-geometric mean therefore cannot supply the missing lower bound. The identity records exactly the correction behind that direction issue.

All exact factorization identities above remain finite-strip statements. The now uniform bound (7) passes to the canonical mixed-source laws by finite observed marginals, local convergence of their bounded source tilts, and exhaustion of the slab. Equality of the canonical affinities in (2) is not needed or asserted. No infinite-boundary Markov assertion is used. The earlier pointwise-range obstacle explains why treating (8) as a local central tilt would still be incorrect; the later proof bypasses that shortcut.

## Uniform-moment interface check

The actual new interfaces were checked without rerunning the underlying signed-row theorem. Its source uses raw bond products, so applying (13c) to the present \(E_j=2\beta\alpha_{q_j}\) gives exactly \(M_*=48e^{1/16}(2\beta/\rho)^4\) in [tilted-slab-response.md, (37)](../work/tilted-slab-response.md#uniform-finite-width-refinement). The fourth moment applies to the inhomogeneous short symmetric reference itself, before any transverse limit. Hence the same variance transfer has \(\widehat C_B=\sqrt{De^DM_*}\), giving the asserted uniform strip Fisher estimate (38).

The affinity refinement (34) substitutes this \(\widehat W_{N,h}\) into the already checked regime split. Equations (35)–(36) then use the correct factorization sign and preserve the finite-width-equality/canonical-inequality distinction. These interfaces pass. This update changes no canonical file, navigation, or commit.
