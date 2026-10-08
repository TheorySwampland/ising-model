# Exterior orientation in the tilted slab affinity

Research date: 2026-10-08. This is a finite-transverse-width identity for the extension of [tilted-plane-response.md](../work/tilted-plane-response.md). It isolates an additional physical affinity that vanishes from the problem at slab half-width zero. The subsequent [far-end comparison](tilted-slab-gluing.md), independently checked in [the variance review](tilted-slab-variance-review.md), controls its infinitesimal Fisher contribution. The unrestricted finite-amplitude affinity factor isolated here remains unresolved.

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

## Missing estimate

An estimate of the form

\[
-\log\mathcal A(Q_{s,t},Q_{t,s})
\le C(t-s)^2[h+\log(2N)]
\tag{7}
\]

uniformly in transverse width would complete a slab affinity extension. An \(O(h)\) bound would be stronger and would agree with the fact that this factor is one at \(h=0\). Neither bound is established here.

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

All identities above are finite-strip statements. If (7) were proved uniformly, the resulting unrestricted slab affinity inequality could pass by finite observed marginals and then exhaustion. The subsequent Fisher theorem already uses this order of limits, together with a canonical finite-source fourth moment, to close the infinitesimal bound in (6). No infinite-boundary Markov assertion is needed. No canonical file, navigation, or commit was changed by this investigation.
