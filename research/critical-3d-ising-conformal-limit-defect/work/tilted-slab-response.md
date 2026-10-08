# Physical slab response at arbitrary softened amplitude

Research date: 2026-10-08. The complete physical slab has Fisher information \(O(h+\log N)\), uniformly along the entire admissible finite-segment path. This extends the central-plane theorem to growing slabs and gives local affinity, total variation, and relative-entropy bounds between arbitrary admissible amplitudes. The proof compares each actual boundary law with a shorter reflection-symmetric softened segment. A small projected density change at the remote end, combined with a uniform fourth moment of the finite source, controls the conditional boundary score.

All observations retain the physical spin orientations. Conditional half-line factorization is used only at finite transverse width, followed by finite-observation passage and slab exhaustion.

## Statement

Use the canonical straight critical twist state \(\mu_0\), with \(\beta=\beta_c\), \(K=K_{\rm IR}\), and folded rung variables \(\alpha_{q_k}=\sigma_{q_k}\tau_{q_k}\) at \(q_k=(0,1,k)\). Put

\[
E_k=2\beta\alpha_{q_k},\qquad
B_N=\sum_{k=-N}^{N}E_k,\qquad
d\mu_{N,\theta}=\frac{e^{\theta B_N}}{\mu_0(e^{\theta B_N})}\,d\mu_0,
\qquad 0\le\theta\le1.
\tag{1}
\]

The affected rung coupling is \(-\beta+2\beta\theta\). For integers \(N\ge1\) and \(0\le h<N\), let \(\mathscr S_h\) observe every physical spin in \(|z|\le h\), and let \(P_{N,h,\theta}\) be its law. Write

\[
m=2N+1,\qquad p=2h+1,\qquad n=N-h,\qquad
D=8\beta^2K^2,\qquad
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right).
\tag{2}
\]

With the finite model constant \(C_B\) constructed in (24), define

\[
W_{N,h}=
\begin{cases}
C_Ep+4D[1+\log(N+h)+\log(2n)]+2C_Bh,
&0\le h\le N/2,\\
C_Em,&N/2<h<N.
\end{cases}
\tag{3}
\]

In particular \(W_{N,h}\le C[h+\log(2N)]\) with a fixed finite constant \(C\).

**Theorem.** The score and Fisher information of the complete physical slab satisfy

\[
\ell_{N,h,\theta}
=\mathbb E_{\mu_{N,\theta}}[B_N\mid\mathscr S_h]
-\mu_{N,\theta}(B_N),\qquad
I_{N,h}(\theta)=\mathbb E_{\mu_{N,\theta}}\ell_{N,h,\theta}^2
\le W_{N,h},
\quad 0\le\theta\le1.
\tag{4}
\]

Consequently, for every \(s,t\in[0,1]\), with \(d=|t-s|\),

\[
\boxed{\quad
1-\mathcal A(P_{N,h,s},P_{N,h,t})\le\frac18W_{N,h}d^2,
\qquad
\operatorname{TV}(P_{N,h,s},P_{N,h,t})
\le\frac12\sqrt{W_{N,h}}\,d.
\quad}
\tag{5}
\]

For entropy assume \(0<d\le1/3\), and set

\[
\varepsilon=W_{N,h}d^2,\qquad A=2C_Emd^2.
\tag{6}
\]

If \(\varepsilon\le1/(4e)\), then

\[
\boxed{\quad
D(P_{N,h,t}\Vert P_{N,h,s})
+D(P_{N,h,s}\Vert P_{N,h,t})
\le\varepsilon\left[8+5A+4\log\frac1{4\varepsilon}\right].
\quad}
\tag{7}
\]

Both entropies vanish when \(d=0\). The bounds are uniform in the baseline amplitudes, including endpoints and nonzero interior amplitudes.

Thus, for any admissible sequences \(s_N,t_N\) and \(h_N<N\), total variation tends to zero and affinity tends to one if

\[
|t_N-s_N|^2[h_N+\log(2N)]\longrightarrow0.
\tag{8}
\]

Both relative entropies tend to zero under the sufficient condition

\[
N|t_N-s_N|^4[h_N+\log(2N)]\longrightarrow0.
\tag{9}
\]

The conditions also give uniform conclusions over all pairs with \(|t-s|\le b_N\), when \(b_N\) satisfies the corresponding condition. At one plane the respective windows are \(d=o((\log N)^{-1/2})\) and \(d=o((N\log N)^{-1/4})\). The entropy result extends the previous endpoint window to arbitrary baselines; it does not remove the factor \(N\).

## Uniform energy input

The [signed energy product theorem](signed-energy-product.md) gives, in every admissible deterministic coupling field used below,

\[
|\operatorname{Cov}_{\kappa}(E_i,E_j)|\le D|i-j|^{-2}
\quad(i\ne j),\qquad
\operatorname{Var}_{\kappa}E_i\le4\beta^2,\qquad
\operatorname{Var}_{\kappa}\left(\sum_{j\in J}E_j\right)\le C_E|J|.
\tag{10}
\]

The absolute covariance row sum is at most \(C_E\), including when \(J\) is a subset of a larger softened segment. These estimates hold uniformly at finite transverse width and for the canonical limits. They require neither longitudinal stationarity of the modified state nor covariance monotonicity.

The [homogeneous energy fluctuation theorem](softened-pressure-regularity.md), with its [detailed proof](../msg/softened-energy-fluctuation.md), supplies uniform fourth moments at all homogeneous softened amplitudes and a fixed endpoint exponential moment. The next step transfers precisely the needed part of that input to an inhomogeneous finite segment.

## Fourth moment of a finite softened segment

This step is in the canonical full spatial state. Let \(\nu_{\theta,n}\) soften exactly \([-n,n]\) with amplitude \(\theta\), and let \(\bar\mu_\theta\) soften the entire longitudinal line. For

\[
H=\sum_{i=1}^{n}E_i,\qquad
a_{\theta,n}=\nu_{\theta,n}(H),\qquad
\bar a_{\theta,n}=\bar\mu_\theta(H),
\tag{11}
\]

allocation stochastic order in the fixed direct fold gives

\[
(H)_{\mu_0}\le_{\rm st}(H)_{\nu_{\theta,n}}
\le_{\rm st}(H)_{\bar\mu_\theta}.
\tag{12}
\]

This is an order for physical rung energies. It does not order the full physical spin laws.

To compare means, raise the amplitude outside \([-n,n]\) from zero to \(\theta\), first on a finite exterior set. The derivative of the expectation of \(H\) is its covariance with the exterior source. Equation (10), followed by exterior exhaustion and uniqueness, yields

\[
\begin{aligned}
0\le b_{\theta,n}
&:=\bar a_{\theta,n}-a_{\theta,n}\\
&\le D\theta\sum_{i=1}^{n}\sum_{j\notin[-n,n]}|i-j|^{-2}\\
&\le D\theta(\mathfrak h_n+2)\le D(3+\log n),
\qquad \mathfrak h_n=\sum_{j=1}^{n}j^{-1}.
\end{aligned}
\tag{13}
\]

The right exterior contributes at most \(\mathfrak h_n+1\), because its sum is \(\mathfrak h_n+n\sum_{r>n}r^{-2}\). The left exterior contributes at most \(\sum_{i=1}^{n}(n+i)^{-1}\le1\). Only the fixed finite source \(H\) is passed to the infinite exterior limit.

The established homogeneous theorem makes the following constants finite:

\[
M_4^{\rm hom}
=\sup_{n\ge1,\,0\le\theta\le1}
n^{-2}\bar\mu_\theta[(H-\bar a_{\theta,n})^4]<\infty,
\qquad
M_-=\sup_{n\ge1}\mu_0
\exp\left[-\frac{H-\mu_0H}{\sqrt n}\right]<\infty.
\tag{14}
\]

Uniform fourth-moment convergence handles all sufficiently large \(n\) in the first constant, and the endpoint determinant envelope handles the second at its fixed energy-normalized parameter \(-1\). The finitely many smaller lengths are bounded directly. Also \(M_-\ge1\).

By the increasing test function \(x\mapsto(x-a_{\theta,n})_+^4\), (12) gives

\[
\begin{aligned}
\nu_{\theta,n}(H-a_{\theta,n})_+^4
&\le 8\bar\mu_\theta(H-\bar a_{\theta,n})_+^4+8b_{\theta,n}^4\\
&\le (8M_4^{\rm hom}+648D^4)n^2.
\end{aligned}
\tag{15}
\]

Here \((3+\log n)^4\le81n^2\): the function \((3+x)^4e^{-2x}\) decreases on \(x\ge0\).

For the negative tail, if \(\theta\ge n^{-1/2}\), tilting by \(\exp[-uH/\sqrt n]\), \(0\le u\le1\), decreases only the amplitude of the right half of the segment. Every intermediate coupling remains admissible. Equation (10) bounds the second logarithmic derivative by \(C_E\), hence

\[
\nu_{\theta,n}\exp\left[-\frac{H-a_{\theta,n}}{\sqrt n}\right]
\le e^{C_E/2}.
\tag{16}
\]

The threshold is \(n^{-1/2}\) because \(H\) includes \(2\beta\). If \(\theta<n^{-1/2}\), interpolate the entire short segment from amplitude zero. The absolute covariance row sum gives \(0\le a_{\theta,n}-\mu_0H\le C_E\theta n\le C_E\sqrt n\). Applying (12) to the decreasing exponential then yields

\[
\nu_{\theta,n}\exp\left[-\frac{H-a_{\theta,n}}{\sqrt n}\right]
\le e^{C_E}M_-.
\tag{17}
\]

This also bounds (16). Since \(x^4\le24e^x\) for \(x\ge0\), (15)–(17) prove

\[
\boxed{\quad
\nu_{\theta,n}[(H-a_{\theta,n})^4]\le Mn^2,\qquad
M=8M_4^{\rm hom}+648D^4+24e^{C_E}M_-<\infty.
\quad}
\tag{18}
\]

No uniform finite-width fourth-moment assertion has been introduced. The canonical bound (18) is sufficient for the limit passage below.

## Comparison at the remote end

Work now at finite transverse width, after removing the longitudinal free ends. For the actual state \(\mu_{N,\theta}\), write

\[
B_c=\sum_{k=-h}^{h}E_k,\qquad
H_+=\sum_{k=h+1}^{N}E_k,\qquad
H_-=\sum_{k=-N}^{-h-1}E_k.
\tag{19}
\]

At the right boundary \(z=h\), use the reference law \(\nu_\theta\) that softens only \([2h-N,N]=[h-n,h+n]\). This law is reflection symmetric around \(h\). The actual law adds the far-left source

\[
A_{\rm far}=\sum_{k=-N}^{2h-N-1}E_k.
\tag{20}
\]

Its \(2h\) rungs lie at distance at least \(n+1\) from the boundary. Let \(A_{\rm far}^*\) be its reflection through \(z=h\). Both supports lie outside the shortened segment, at initial amplitude zero. Independent added amplitudes in \([0,\theta]\) on these two supports therefore remain admissible.

Let \(X_h\) denote the complete finite physical slice at the boundary. Reflection and conditional independence of the two open half-lines give, for the projected density \(R_h\),

\[
R_h=
\frac{d(\mu_{N,\theta}|_{X_h})}{d(\nu_\theta|_{X_h})}
=\frac{\mathbb E_{\nu_\theta}[e^{\theta A_{\rm far}}\mid X_h]}
{\nu_\theta(e^{\theta A_{\rm far}})},\qquad
\nu_\theta(R_h^2)=
\frac{\nu_\theta(e^{\theta A_{\rm far}+\theta A_{\rm far}^*})}
{\nu_\theta(e^{\theta A_{\rm far}})^2}
=e^\Gamma.
\tag{21}
\]

The mixed logarithmic derivative is \(\operatorname{Cov}(A_{\rm far},A_{\rm far}^*)\). There are \(4h^2\) source pairs with separation at least \(2(n+1)\), so (10) gives

\[
0\le\Gamma\le D\theta^2\frac{h^2}{(n+1)^2},\qquad
\chi^2(\mu_{N,\theta}|_{X_h}\Vert\nu_\theta|_{X_h})
\le e^{D\theta^2h^2/(n+1)^2}-1.
\tag{22}
\]

The lower bound on \(\Gamma\) also follows directly from (21). This exact projected-density identity is used only on the finite strip.

The conditional exterior score is the same function under both laws:

\[
g_\theta(X_h)=\mathbb E_{\mu_{N,\theta}}[H_+\mid X_h]
=\mathbb E_{\nu_\theta}[H_+\mid X_h].
\]

Indeed, the additional source lies entirely in the other open half-line. With \(a=\nu_\theta(H_+)\), reflection in the short reference law gives

\[
\operatorname{Var}_{\nu_\theta}g_\theta
=\operatorname{Cov}_{\nu_\theta}(H_+,H_+\circ\vartheta_h)
\le D\sum_{i,j=1}^{n}(i+j)^{-2}\le D\log(2n).
\]

Use \(a\) in the actual-law variance infimum, then Cauchy–Schwarz and conditional Jensen:

\[
\begin{aligned}
\operatorname{Var}_{\mu_{N,\theta}}g_\theta
&\le \nu_\theta[R_h(g_\theta-a)^2]\\
&\le D\log(2n)
+\sqrt{e^{D\theta^2h^2/(n+1)^2}-1}\,
\sqrt{\nu_\theta[(H_+-a)^4]}.
\end{aligned}
\tag{23}
\]

For \(h\le N/2\), one has \(h\le n\). Thus the square-root exponential factor is at most \(\sqrt{De^D}\,\theta h/(n+1)\). At fixed \(N,h,\theta\), the finite-source fourth moment in (23) converges under transverse exhaustion to (18), after translating the boundary to zero. Consequently its limiting contribution to the boundary variance is at most

\[
D\log(2n)+C_B\theta h,\qquad C_B=\sqrt{De^DM}.
\tag{24}
\]

This statement is used through finite-observation passage. It does not assert convergence of the conditional boundary functions on the entire infinite plane.

## Fisher estimate and spatial limit

On a finite strip, conditioning on the full slab separates its two exterior half-lines. Reflection at zero exchanges the two boundary scores. Therefore

\[
\mathbb E_{\mu_{N,\theta}}[B_N\mid\mathscr S_h]
=B_c+g_{+,\theta}(X_h)+g_{-,\theta}(X_{-h}),
\tag{25}
\]

and its variance is exactly

\[
\begin{aligned}
I_{N,h}^{\rm strip}(\theta)
={}&\operatorname{Var}B_c
+4\operatorname{Cov}(B_c,H_+)\\
&+2\operatorname{Var}g_{+,\theta}(X_h)
+2\operatorname{Cov}(H_+,H_-).
\end{aligned}
\tag{26}
\]

All covariances in (26) are under the actual tilted strip law. In particular, the last identity uses conditional independence given the slab, and does not replace the actual law by the shorter reference.

The remaining terms are bounded directly by physical energy covariances:

\[
\operatorname{Var}B_c\le C_Ep,\qquad
|\operatorname{Cov}(B_c,H_+)|
\le D\sum_{a=0}^{p-1}\sum_{j=1}^{n}(a+j)^{-2}
\le D[1+\log(N+h)],
\tag{27}
\]

\[
|\operatorname{Cov}(H_+,H_-)|
\le D\sum_{i,j=1}^{n}(2h+i+j)^{-2}
\le D\log(2n).
\tag{28}
\]

For the central-exterior sum, at most \(r\) pairs have distance \(r\), and its largest distance is \(p+n-1=N+h\).

Fix a finite set of observed slab spins. Its Fisher information is at most (26) by conditional-expectation contraction. Insert (23), (27), and (28), then take the transverse-width limit. The observed probabilities and their derivatives converge, because the source is finite and bounded; finite energy keeps every observed configuration probability positive. The finite-source fourth moment converges to (18). Thus every finite observed marginal inherits, for \(h\le N/2\),

\[
I_{N,h}(\theta)
\le C_Ep+4D[1+\log(N+h)+\log(2n)]+2C_B\theta h.
\tag{29}
\]

Increase the observed sets to the entire physical slab. The bounded-source conditional expectations converge in \(L^2\), so the same bound holds for its Fisher information. The order of limits avoids both an infinite-plane Markov assumption and any need for a fourth-moment estimate uniform in transverse width.

If \(h>N/2\), the full-source variance already gives

\[
I_{N,h}(\theta)\le\operatorname{Var}_{\mu_{N,\theta}}B_N
\le C_Em\le C_E(4h+1).
\tag{30}
\]

Equations (29)–(30) prove (3)–(4). Endpoint scores have their one-sided admissible interpretation; the finite bounded density itself is differentiable on a larger real interval.

## Distance between arbitrary amplitudes

At fixed \(N,h\), dominate all slab laws by \(P_{N,h,0}\). Their densities and inverse densities are bounded on any compact amplitude interval. Differentiation of the finite bounded source gives

\[
\left\|\partial_\theta
\sqrt{\frac{dP_{N,h,\theta}}{dP_{N,h,0}}}\right\|_2^2
=\frac14I_{N,h}(\theta)\le\frac14W_{N,h}.
\tag{31}
\]

The Hilbert-space triangle inequality integrated from \(s\) to \(t\) gives
\(\|\sqrt{p_t}-\sqrt{p_s}\|_2\le d\sqrt{W_{N,h}}/2\). Since its square is \(2(1-\mathcal A)\), the first bound in (5) follows. The inequality \(\operatorname{TV}\le\sqrt{1-\mathcal A^2}\) gives the second.

This proves a local distance estimate from the uniform actual-state Fisher information. It does not convert that estimate into an unrestricted bound on \(-\log\mathcal A\).

## Entropy from an admissible orientation

For \(d=|t-s|\le1/3\), at least one of \(2t-s\) and \(2s-t\) lies in \([0,1]\). Indeed, if \(s<t\) and both failed, then \(2t-s>1\) and \(2s-t<0\), whose difference implies \(3(t-s)>1\). Choose an orientation \(a,b\) of the pair so that \(2b-a\in[0,1]\), and write \(\delta=b-a\), which can have either sign.

Center the full source in its chosen initial state:

\[
\widetilde B=B_N-\mu_{N,a}(B_N),\qquad
M_a(u)=\mu_{N,a}(e^{u\widetilde B}),\qquad
R=\frac{dP_{N,h,b}}{dP_{N,h,a}}
=\frac{\mathbb E_{\mu_{N,a}}[e^{\delta\widetilde B}\mid\mathscr S_h]}
{M_a(\delta)}.
\tag{32}
\]

The intervals from \(0\) to \(\delta\) and \(2\delta\) correspond to admissible segment amplitudes. The variance bound (10) therefore gives

\[
\log M_a(\delta)\le\frac12C_Em\delta^2=\frac A4,\qquad
\mathbb E_{P_{N,h,a}}R^2
\le\frac{M_a(2\delta)}{M_a(\delta)^2}\le e^A,
\tag{33}
\]

using \(M_a(\delta)\ge1\). Conditional Jensen yields

\[
-\log R\le\frac A4-\delta\ell_{N,h,a},\qquad
J:=\delta^2\mathbb E\ell_{N,h,a}^2\le\varepsilon,\qquad
\mathfrak h:=\mathbb E(\sqrt R-1)^2\le\frac14\varepsilon.
\tag{34}
\]

The final inequality is (5). The weaker common bound \(\mathfrak h,J\le\varepsilon\) is convenient.

The previously proved and independently reviewed [likelihood-tail lemma](finite-amplitude-slab-response.md) states that, when \(\mathbb ER=1\), \(\mathbb ER^2\le e^A\), \(-\log R\le B-\delta\ell\), and \(\mathfrak h,J\le\varepsilon\le1/(4e)\),

\[
D(RP\Vert P)\le
\varepsilon\left[3+4A+4\log\frac1{4\varepsilon}\right],
\qquad
D(P\Vert RP)\le\varepsilon(5+4B).
\tag{35}
\]

Its proof uses the small new-law mass of \(R\ge4\) and the small base-law mass of \(R<1/4\), together with the two centered entropy integrands. It does not require the second moment itself to tend to one. Apply it to (33)–(34) with \(B=A/4\), then add the two bounds. This proves (7), independently of the chosen orientation.

For (9), \(W_{N,h}=O(h+\log(2N))\) gives

\[
\varepsilon A=O\!\left(Nd^4[h+\log(2N)]\right).
\tag{36}
\]

Because \(h+\log(2N)=O(N)\), the condition in (9) also implies \(\varepsilon\to0\), and hence \(\varepsilon\log(1/\varepsilon)\to0\). It forces \(d\to0\), so the auxiliary condition \(d\le1/3\) eventually holds. This establishes both entropy limits uniformly over admissible baseline amplitudes.

## Scope and review

The [central-plane theorem](tilted-plane-response.md) gives a stronger unrestricted logarithmic affinity bound when \(h=0\). For a thicker slab, the exact finite-strip decomposition in [the swap-factor note](../msg/tilted-slab-swap-factor.md) contains an additional exterior-orientation affinity. The present variance comparison controls its infinitesimal score contribution and proves (4). The subsequent [finite-amplitude slab theorem](slab-affinity-response.md) completes the unrestricted bound \(-\log\mathcal A\le C(t-s)^2[h+\log(2N)]\), using a transfer comparison and cancellation of the central linear term by the physical pressure.

Neither (5), (7), nor the subsequent finite-amplitude bound proves a positive unit-amplitude overlap in the long-segment limit, a width-uniform Perron overlap, or the vector inverse-gap moment. The relative-entropy window (9) still contains the factor \(N\). The old boundary-reflection identity in the actual asymmetric half-segment is still invalid. The shorter symmetric reference and its remote-end density comparison are the additional steps that repair the Fisher argument.

The independent [boundary comparison audit and final canonical review](../msg/tilted-slab-gluing.md) passed all (1)–(36), including the fourth-moment endpoint patch, reflected source location and admissibility, projected chi-square identity, variance transfer, Fisher constants, finite-observation passage, and arbitrary-baseline entropy extension. A second independent [variance review](../msg/tilted-slab-variance-review.md) and [entropy review](../msg/tilted-slab-entropy-review.md) passed those mechanisms and their final canonical interfaces. The research lead also read and reconstructed the complete proof. The sole editorial correction, the reference to the definition of \(C_B\), was incorporated. No earlier verification was rerun for this continuation.

## Uniform finite-width refinement

The subsequent [signed-row score moment bound](signed-spatial-third-response.md#uniform-score-moment), equation (13c), supplies a fourth moment already uniform in finite free boxes, transverse strips, and arbitrary critically dominated inhomogeneous signed backgrounds. In its notation put

\[
q=\sqrt{\pi^2/3-1},\qquad B_{\rm ref}=\max\{1,2K\},
\qquad \rho=(8qB_{\rm ref})^{-1},\qquad
M_*=48e^{1/16}(2\beta/\rho)^4.
\]

For the physical energy source \(H=\sum_{j\in J}E_j\), with \(|J|=n\), that result gives

\[
\mathbb E_\kappa|H-\mathbb E_\kappa H|^4\le M_*n^2,
\qquad
\widehat C_B=\sqrt{De^D M_*}.
\tag{37}
\]

This is an additional input, stronger than the canonical fourth-moment lemma (18). Its proof uses outward real coupling references only in finite volumes; passing a fixed bounded source to a strip does not construct an enhanced infinite-line Gibbs state.

Define \(\widehat W_{N,h}\) by (3), replacing \(C_B\) with \(\widehat C_B\). Insert (37) directly in the finite-strip variance comparison (23). For \(h\le N/2\), its square-root remainder is at most \(\widehat C_B\theta h\), uniformly before the transverse limit. The exact variance expansion (26) and estimates (27)–(28) then apply unchanged; (30) handles the thicker slabs. Hence

\[
\boxed{\quad
I^{\rm strip}_{N,h}(\theta)\le\widehat W_{N,h}
\le \widehat C_W[h+\log(2N)],
\quad 0\le\theta\le1,
\quad}
\tag{38}
\]

with a constant independent of transverse width. The same bound holds canonically. This refines the original proof's order-of-limits precaution: finite-width moment control is now supplied by a separate established theorem, rather than assumed in (23). No earlier conditional-independence or score calculation is changed.

The [finite-amplitude slab theorem](slab-affinity-response.md#uniform-width-and-exterior-swap) uses this refinement to make its quadratic logarithmic affinity bound uniform at finite width and to control the exact exterior-swap factor.

The independent [uniform-width interface review](../msg/slab-affinity-reference.md#uniform-width-interface-review) and [moment interface check](../msg/tilted-slab-swap-factor.md#uniform-moment-interface-check) passed the actual new equations (37)–(38), including the published moment normalization and its application to the inhomogeneous reference strip. The research lead also reconstructed this refinement.
