# Physical plane response along a tilted segment

Research date: 2026-10-08. This note proves a logarithmic Fisher bound for the **complete central physical plane**, uniformly over the admissible amplitude of a finite segment source. A mixed partition function also gives an exponential lower bound for the physical-plane affinity between any two admissible amplitudes. The exact mixed-partition identity is finite-width; its bound passes to the canonical complete-plane law. The subsequent [complete-slab theorem](tilted-slab-response.md) proves the corresponding uniform Fisher bound and extends the entropy window to arbitrary admissible baselines. The later [slab-affinity theorem](slab-affinity-response.md) also gives unrestricted quadratic logarithmic affinity control for a thicker slab. A stronger entropy window and positive entire-line overlap remain open.

The later [homogeneous finite-observation theorem](pinned-pattern-line-transfer.md) transfers this finite-segment input to the actual homogeneous line laws on any finite plane set of \(k\) spins. It proves logarithmic Fisher and affinity bounds, an \(O(k\log(k+1)|t-s|^2)\) two-sided entropy bound, and a growing radius \(n/\log(en)\) without a magnetization cutoff. Positive complete-plane overlap and logarithmic complete-slab reverse entropy remain open.

## Setting

Use the finite segment and folded rung notation of [the finite-amplitude theorem](finite-amplitude-slab-response.md). Explicitly, \(q_k=(0,1,k)\) and \(\alpha_{q_k}=\sigma_{q_k}\tau_{q_k}\) in the folded geometry. Write \(\beta=\beta_c\), \(K=K_{\rm IR}\), and

\[
E_k=2\beta\alpha_{q_k},\qquad
H_+=\sum_{k=1}^{N}E_k,\qquad
H_-=\sum_{k=1}^{N}E_{-k},\qquad
B=H_-+E_0+H_+.
\tag{1}
\]

Centering any of these sources changes only partition normalizations and not the conclusions. For \(0\le\theta\le1\), let \(\mu_\theta\) be the finite tilt proportional to \(e^{\theta B}\mu_0\). Every modified rung coupling is \(-\beta+2\beta\theta\), within the established dominated interval. Let \(P_\theta\) denote the marginal on all physical spins of \(z=0\).

The uniform signed energy estimate already proved in [signed-energy-product.md](signed-energy-product.md), with the rung geometry used in [finite-amplitude-slab-response.md, (10)](finite-amplitude-slab-response.md), gives

\[
|\operatorname{Cov}_{\kappa}(E_i,E_j)|
\le \frac{8\beta^2K^2}{|i-j|^2}\quad(i\ne j),
\qquad
\operatorname{Var}_{\kappa}(E_i)\le4\beta^2.
\tag{2}
\]

This holds in every deterministic inhomogeneous admissible background needed below, uniformly in the finite free volume and the transverse strip width. No tilted-state stationarity is used.

Define

\[
L_N=\beta^2\left[1+\frac{4\pi^2}{3}K^2+8K^2\log(2N)\right].
\tag{3}
\]

## Uniform central-plane Fisher bound

**Proposition.** The central-plane score and Fisher information satisfy, for every \(\theta\in[0,1]\),

\[
\ell_\theta
=\mathbb E_{\mu_\theta}[B\mid\mathscr P]
-\mathbb E_{\mu_\theta}B,
\qquad
I_N(\theta)=\mathbb E_{\mu_\theta}\ell_\theta^2
\le4L_N.
\tag{4}
\]

The endpoint derivatives can equivalently be taken from the interior. The finite-source density itself is differentiable beyond the interval; only the comparison estimate is restricted to admissible couplings.

**Proof on a finite transverse strip.** Remove the longitudinal free ends first, as in the existing physical-slice construction, and then apply the bounded finite tilt. The physical slice process need no longer be stationary. Its two open halves remain conditionally independent given \(X_0\), because the original nearest-neighbor transfer representation and the source both factor across that slice. Reflection in \(z=0\) remains a symmetry of the tilted law. Consequently

\[
g_\theta(X_0)
=\mathbb E_\theta[H_+\mid X_0]
=\mathbb E_\theta[H_-\mid X_0],
\]

\[
\operatorname{Var}_\theta g_\theta
=\operatorname{Cov}_\theta(H_+,H_-),
\qquad
\operatorname{Cov}_\theta(E_0,g_\theta)
=\operatorname{Cov}_\theta(E_0,H_+).
\tag{5}
\]

Thus there is the exact identity

\[
\boxed{\quad
I_N(\theta)
=\operatorname{Var}_\theta E_0
+4\operatorname{Cov}_\theta(E_0,H_+)
+4\operatorname{Cov}_\theta(H_+,H_-).
\quad}
\tag{6}
\]

Apply (2), using

\[
\sum_{k=1}^{N}k^{-2}\le\pi^2/6,
\qquad
\sum_{j,k=1}^{N}(j+k)^{-2}\le\log(2N).
\]

The three terms of (6) are bounded above by \(4\beta^2\), \((16\pi^2/3)\beta^2K^2\), and \(32\beta^2K^2\log(2N)\), respectively. This is (4). In particular, the argument uses the actual tilted energy covariance rather than extrapolating the zero-amplitude spectral measure.

**Passage to the complete physical plane.** At fixed \(N,\theta\), first observe a finite set \(D\) of plane spins. Its Fisher information is at most the complete-strip quantity by conditional-expectation contraction. Its finite probability formula involves only \(D\) and the finite source; all probabilities converge under strip exhaustion, and finite energy keeps every observed configuration probability positive. It therefore inherits (4). Increasing \(D\) to the entire plane gives the stated Fisher information by \(L^2\) convergence of the bounded-source conditional expectations. No infinite-plane Markov property is assumed.

## Exact finite-amplitude affinity

For independent parameters \(s,t\in[0,1]\), set

\[
Z(s,t)=\mathbb E_0\exp\left[
sH_-+tH_++\frac{s+t}{2}E_0\right],
\qquad F(s,t)=\log Z(s,t).
\tag{7}
\]

The background in (7) is a literal admissible physical coupling field: the two open half-segments have amplitudes \(s,t\), and the central rung has amplitude \((s+t)/2\). Reflection gives \(F(s,t)=F(t,s)\).

**Proposition.** On every finite transverse strip, the complete physical central-plane laws obey the exact identity

\[
\boxed{\quad
\mathcal A(P_s,P_t)
=\frac{Z(s,t)}{\sqrt{Z(s,s)Z(t,t)}},
\quad}
\tag{8}
\]

Both on those strips and for the canonical complete-plane marginals,

\[
\boxed{\quad
-\log\mathcal A(P_s,P_t)
\le\frac12L_N(t-s)^2,
\qquad
\operatorname{TV}(P_s,P_t)
\le\sqrt{1-e^{-L_N(t-s)^2}}
\le\sqrt{L_N}\,|t-s|.
\quad}
\tag{9}
\]

**Proof.** On a finite strip let

\[
g_t(x)=\mathbb E_0[e^{tH_+}\mid X_0=x],
\qquad
u_t(x)=e^{tE_0(x)/2}g_t(x).
\]

Conditional independence and reflection under the unperturbed strip law give

\[
\frac{dP_t}{dP_0}(x)=\frac{u_t(x)^2}{Z(t,t)},
\qquad
\mathbb E_{P_0}u_su_t=Z(s,t).
\tag{10}
\]

This proves (8) on the strip. Moreover,

\[
F_{st}(s,t)
=\operatorname{Cov}_{s,t}
\left(H_-+\tfrac12E_0,H_++\tfrac12E_0\right).
\tag{11}
\]

The four terms of (11), bounded using (2), give \(|F_{st}(s,t)|\le L_N\). Symmetry and the two-dimensional fundamental theorem of calculus imply

\[
\begin{aligned}
-\log\mathcal A(P_s,P_t)
&=\tfrac12[F(s,s)+F(t,t)-2F(s,t)]\\
&=\frac12\int_s^t\int_s^t F_{uv}(u,v)\,du\,dv
\le\tfrac12L_N(t-s)^2.
\end{aligned}
\tag{12}
\]

The double oriented integral has the same nonnegative rectangle orientation when \(t<s\). Affinity is at most one independently of any pointwise sign assertion for (11). Finally \(\operatorname{TV}\le\sqrt{1-\mathcal A^2}\) proves (9).

To pass (9), first observe a finite set \(D\) of plane spins on each finite strip. Data processing increases affinity and decreases total variation, so (9) holds for this marginal with the same constant. At fixed source and amplitudes, local convergence passes its finitely many probabilities, including their bounded source tilts, to the canonical state. Finally increase \(D\) to the whole plane. Conditional likelihood martingales converge in \(L^1\), and their square roots converge in \(L^2\), proving the complete-plane bound.

Equality (8) is asserted only at finite transverse width. Finite observed affinities exceed the complete-strip affinity, so local convergence does not prove equality for the canonical complete-plane law. Such equality would require an additional conditional half-space factorization or convergence input; the [infinite-slice audit](../msg/slice-markov-review.md) records the existing limitation. Neither (4) nor (9) needs it.

In particular, the all-amplitude finite-strip formula, and its canonical bound, strengthen the plane affinity estimate to a logarithmic bound on \(-\log\mathcal A\), uniformly between arbitrary admissible endpoints. Equivalently, the Rényi divergence of order one half satisfies \(D_{1/2}(P_s\Vert P_t)=-2\log\mathcal A(P_s,P_t)\le L_N(t-s)^2\).

For the literal unit-strength shift of the length-\(2N+1\) segment through the observed plane, take \(s=0,t=1\):

\[
\boxed{\quad
\mathcal A(P_0,P_1)
\ge
\exp\!\left[-\frac{\beta^2}{2}
\left(1+\frac{4\pi^2}{3}K^2\right)\right]
(2N)^{-4\beta^2K^2}.
\quad}
\tag{12a}
\]

Thus the affinity of these complete physical-plane marginals cannot vanish faster than this power of segment length. The lower bound still tends to zero, so it does not prove a nonzero overlap of the two entire translated straight-line states.

## The additional complete-slab step

Let \(0<h<N\), and observe the full physical slab \([-h,h]\). In the tilted strip, the projected score has the exact form

\[
\mathbb E_\theta[B\mid X_{[-h,h]}]
=B_c+g_{+,\theta}(X_h)+g_{-,\theta}(X_{-h}),
\tag{13}
\]

where \(B_c=\sum_{k=-h}^{h}E_k\) and \(g_{+,\theta}\) is the conditional mean of the positive exterior source. The two exterior half-lines are conditionally independent given the slab. Reflection at zero exchanges the two boundary functions, but does **not** identify the conditional mean of a source reflected through \(z=h\) with \(g_{+,\theta}\).

Indeed, viewed from \(z=h\), the tilted source extends \(N-h\) sites toward the positive end and \(N+h\) sites toward the negative end. The additional \(2h\) softened rungs on the latter side change its conditional half-line distribution. Therefore the step

\[
\operatorname{Var}_\theta g_{+,\theta}(X_h)
\stackrel{?}=\operatorname{Cov}_\theta(H_+,H_+\circ\vartheta_h)
\tag{14}
\]

is not an established identity in this background. It was valid for the unperturbed stationary strip in the existing slab theorem; transplanting it to the tilted slab would be an error.

Equation (2) bounds the central variance by \(C_E(2h+1)\), with the existing \(C_E\), and bounds cross covariances of distinct physical source blocks. It does not alone bound the two individual variances of the conditional boundary functions in (13). The subsequent [slab proof](tilted-slab-response.md) compares each boundary law with a shorter reflection-symmetric softened segment. Its remote-end projected density estimate and a canonical fourth moment supply the additional variance control, proving \(I_{N,h}(\theta)\le C[h+\log(2N)]\) for all admissible amplitudes. This does not validate (14) in the original asymmetric background.

## Entropy scope

Neither a uniform Fisher bound nor the affinity estimate (9) alone bounds either relative entropy by \(O((t-s)^2\log N)\). The observed plane family is a marginal exponential tilt, rather than an exponential family with a fixed plane-measurable sufficient statistic. In particular, relative entropy is not the integral of \((t-s)I_N(t)\) along this projected family.

The known source-range and full-density moment estimates remain of order \(N\) in the source size. Combining those estimates with (9) by the existing likelihood-tail argument retains an \(N\theta^4\log N\) sufficient entropy condition at the base endpoint; the present investigation has not removed that factor. The exact mixed-partition calculation controls the Hellinger exponent because the square roots pair one physical half from each parameter. Higher density moments or logarithmic likelihoods do not have this same two-half representation without additional work.

## Dependency and review

The task baseline was `fcbc54b1158766e99e813e2e27d6570357ec0639`. The signed energy product estimate, admissible tilted-state passage, and existing physical-slice approximation were used as established inputs; their earlier verifications were not repeated. The root agent independently read and reconstructed the finite-strip score identity, constants, mixed-source central overlap, rectangle identity, and canonical inequality-only limit passage, and approved them. The further independent [written-file review](../msg/tilted-plane-fisher-review.md) passed the all-amplitude Fisher and mixed-affinity formulas, their constants, the inhomogeneous admissibility, and the finite-observation/full-plane passage. The [original handoff](../msg/tilted-slab-fisher.md) records the slab and entropy limitations at that stage; the new slab theorem resolves its Fisher question while retaining the entropy length factor. No continuum displacement matching or bulk conformal result follows from this fixed-lattice plane estimate.
