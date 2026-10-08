# Tilted slab boundary comparison audit

Research date: 2026-10-08. This note independently audits the far-end comparison proposed by the research lead for extending [the tilted-plane theorem](../work/tilted-plane-response.md) to a complete physical slab. The argument passes: the actual tilted slab Fisher information is bounded by \(C[h+\log(2N)]\), uniformly in every admissible segment amplitude. The essential additional input is a fourth-moment bound in a finite softened segment. That bound follows from allocation stochastic order, the reviewed homogeneous energy fluctuation theorem, and an inward-tilt endpoint patch.

The result is a Fisher estimate and its resulting local distance bound. It does not prove the unrestricted exponential overlap bound or a stronger entropy estimate. The exterior-orientation factor in [tilted-slab-swap-factor.md](tilted-slab-swap-factor.md) remains relevant to the unrestricted affinity problem.

## Setting

Write

\[
E_k=2\beta\alpha_{q_k},\qquad \beta=\beta_c,
\qquad K=K_{\rm IR},\qquad D=8\beta^2K^2,
\qquad C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right).
\tag{1}
\]

For the uniform source on \([-N,N]\), let

\[
\mu_\theta\propto
\exp\left(\theta\sum_{k=-N}^{N}E_k\right)\mu_0,
\qquad 0\le\theta\le1.
\tag{2}
\]

Observe all physical spins in \([-h,h]\), where \(0\le h<N\), and write \(P_\theta\) for this complete slab law. Put

\[
p=2h+1,\qquad n=N-h,
\qquad B_c=\sum_{k=-h}^{h}E_k,
\qquad H_+=\sum_{k=h+1}^{N}E_k,
\qquad H_-=\sum_{k=-N}^{-h-1}E_k.
\tag{3}
\]

The established signed energy comparison gives

\[
|\operatorname{Cov}_\kappa(E_i,E_j)|\le D|i-j|^{-2}
\quad(i\ne j),
\qquad
\operatorname{Var}_\kappa\left(\sum_{j\in J}E_j\right)
\le C_E|J|
\tag{4}
\]

in every admissible deterministic coupling field needed below.

## A finite-segment fourth moment

This section is entirely canonical, after the full spatial limit. Shift longitudinal coordinates so that the short symmetric segment is \([-n,n]\). Let \(\nu_{\theta,n}\) soften precisely these rungs with amplitude \(\theta\), and let

\[
H=\sum_{i=1}^{n}E_i,
\qquad a_{\theta,n}=\nu_{\theta,n}(H).
\tag{5}
\]

Let \(\bar\mu_\theta\) be the homogeneous softened state, with amplitude \(\theta\) on the entire longitudinal line, and put \(\bar a_{\theta,n}=\bar\mu_\theta(H)\). The stochastic ordering proved for arbitrary site-dependent softened fields in [softened-energy-fluctuation.md, (11)–(13)](softened-energy-fluctuation.md) gives

\[
(H)_{\mu_0}\le_{\rm st}(H)_{\nu_{\theta,n}}
\le_{\rm st}(H)_{\bar\mu_\theta}.
\tag{6}
\]

These orders concern the physical rung energies, using the fixed direct fold through the seam. They do not order the complete physical spin laws.

First bound the mean deficit

\[
b_{\theta,n}=\bar a_{\theta,n}-a_{\theta,n}\ge0.
\tag{7}
\]

Raise the amplitude outside \([-n,n]\) from zero to \(\theta\), first on a finite exterior set. Its derivative against \(H\) is the physical energy covariance. Integrating (4) and then exhausting the exterior set gives

\[
\begin{aligned}
b_{\theta,n}
&\le D\theta
\sum_{i=1}^{n}\sum_{j\notin[-n,n]}|i-j|^{-2}\\
&\le D\theta(\mathfrak h_n+2)
\le D(3+\log n),
\qquad \mathfrak h_n=\sum_{r=1}^{n}r^{-1}.
\end{aligned}
\tag{8}
\]

For the right exterior, the double sum is \(\mathfrak h_n+n\sum_{r>n}r^{-2}\le\mathfrak h_n+1\). For the left exterior, \(\sum_{i=1}^{n}\sum_{r\ge n+1+i}r^{-2}\le\sum_{i=1}^{n}(n+i)^{-1}\le1\). All interpolating states remain admissible. The infinite exterior limit is identified by the established uniqueness theorem; only the expectation of the fixed finite source \(H\) is passed to that limit.

The reviewed homogeneous fluctuation theorem implies the finite constants

\[
M_4^{\rm hom}
=\sup_{n\ge1,\,0\le\theta\le1}
\frac{\bar\mu_\theta[(H-\bar a_{\theta,n})^4]}{n^2}
<\infty,
\tag{9}
\]

\[
M_-=
\sup_{n\ge1}\mu_0
\exp\left[-\frac{H-\mu_0H}{\sqrt n}\right]
<\infty.
\tag{10}
\]

Equation (9) follows from the uniform fourth-moment convergence for large \(n\), with the bounded finite source handling the finitely many remaining lengths. Equation (10) follows from the endpoint determinant envelope at the fixed energy-normalized Laplace parameter \(-1\), equivalently the parameter \(-2\beta\) for the normalized sum of \(\alpha\)'s; again finitely many small lengths are bounded directly. In particular \(M_-\ge1\) by Jensen.

The positive fourth moment is controlled by (6) and the increasing test function \(x\mapsto(x-a_{\theta,n})_+^4\):

\[
\begin{aligned}
\nu_{\theta,n}(H-a_{\theta,n})_+^4
&\le\bar\mu_\theta(H-a_{\theta,n})_+^4\\
&\le8\bar\mu_\theta(H-\bar a_{\theta,n})_+^4
+8b_{\theta,n}^4\\
&\le(8M_4^{\rm hom}+648D^4)n^2.
\end{aligned}
\tag{11}
\]

Here \((3+\log n)^4\le81n^2\) for \(n\ge1\): the function \((3+x)^4e^{-2x}\) decreases for \(x\ge0\).

For the negative tail, if \(\theta\ge n^{-1/2}\), the finite tilt

\[
\exp[-u(H-a_{\theta,n})/\sqrt n],\qquad 0\le u\le1,
\]

only decreases the amplitude on the right half of the softened segment from \(\theta\) to \(\theta-u/\sqrt n\). This is admissible. Applying (4) to its second logarithmic derivative yields

\[
\nu_{\theta,n}
\exp\left[-\frac{H-a_{\theta,n}}{\sqrt n}\right]
\le e^{C_E/2}.
\tag{12}
\]

The threshold is \(n^{-1/2}\) because \(H\) already includes \(2\beta\). For a Laplace parameter \(\lambda\) multiplying the normalized sum of raw rung variables \(\alpha\), the corresponding threshold is \(|\lambda|/(2\beta\sqrt n)\).

If \(0\le\theta<n^{-1/2}\), interpolate the entire short segment from amplitude zero. The absolute covariance row sum (4) gives

\[
0\le a_{\theta,n}-\mu_0H\le C_E\theta n\le C_E\sqrt n.
\tag{13}
\]

Stochastic order for the decreasing exponential now gives

\[
\begin{aligned}
\nu_{\theta,n}
\exp\left[-\frac{H-a_{\theta,n}}{\sqrt n}\right]
&\le
\exp\left[\frac{a_{\theta,n}-\mu_0H}{\sqrt n}\right]
\mu_0\exp\left[-\frac{H-\mu_0H}{\sqrt n}\right]\\
&\le e^{C_E}M_-.
\end{aligned}
\tag{14}
\]

This also bounds the right side of (12). Since \(x^4\le24e^x\) for \(x\ge0\),

\[
\nu_{\theta,n}(H-a_{\theta,n})_-^4
\le24e^{C_E}M_-n^2.
\tag{15}
\]

Combining the two tails proves

\[
\boxed{\quad
\nu_{\theta,n}(H-a_{\theta,n})^4\le Mn^2,
\quad
M=8M_4^{\rm hom}+648D^4+24e^{C_E}M_-<\infty.
\quad}
\tag{16}
\]

The constant is independent of \(n\) and \(\theta\). No fourth-moment claim is made uniformly over finite transverse width at this point; none is needed below.

## A small projected density at the far end

Return to the original longitudinal coordinates and work on a finite transverse strip. Let \(\nu_\theta\) denote the bounded tilt of the original stationary strip state on

\[
[2h-N,N]=[h-n,h+n]
\tag{17}
\]

with amplitude \(\theta\). It is reflection symmetric around \(h\). The actual state \(\mu_\theta\) adds exactly the far-left source

\[
A=\sum_{k=-N}^{2h-N-1}E_k.
\tag{18}
\]

Its \(2h\) rungs lie at distance at least \(n+1\) from \(z=h\). Let \(A^*\) be its reflection about this plane. Both supports are outside the shortened softened segment, where the initial amplitude is zero. Thus adding amplitudes \(u,v\in[0,\theta]\) on \(A,A^*\) remains admissible.

Write

\[
R=\frac{d(\mu_\theta|_{X_h})}{d(\nu_\theta|_{X_h})}
=\frac{\mathbb E_{\nu_\theta}[e^{\theta A}\mid X_h]}
{\nu_\theta(e^{\theta A})}.
\tag{19}
\]

Reflection symmetry and conditional independence of the open halves imply the exact identity

\[
\mathbb E_{\nu_\theta}R^2
=\frac{\nu_\theta(e^{\theta A+\theta A^*})}
{\nu_\theta(e^{\theta A})^2}
=e^\Gamma.
\tag{20}
\]

The mixed logarithmic derivative of the numerator family is \(\operatorname{Cov}(A,A^*)\). There are \(4h^2\) source pairs, each separated by at least \(2(n+1)\). Integrating (4) over \([0,\theta]^2\) therefore gives

\[
0\le\Gamma\le
D\theta^2\frac{h^2}{(n+1)^2},
\qquad
\chi^2(\mu_\theta|_{X_h}\Vert\nu_\theta|_{X_h})
\le\exp\left(D\theta^2\frac{h^2}{(n+1)^2}\right)-1.
\tag{21}
\]

The nonnegativity also follows directly from (20). The equality and estimate are finite-strip statements; there is no infinite-plane conditional factorization in this proof.

## The boundary variance

On the same strip set

\[
g_\theta(X_h)=\mathbb E_{\mu_\theta}[H_+\mid X_h]
=\mathbb E_{\nu_\theta}[H_+\mid X_h],
\qquad a=\nu_\theta(H_+).
\tag{22}
\]

The equality holds because the changed source \(A\) lies strictly in the other open half-line. Reflection in the shortened state gives

\[
\operatorname{Var}_{\nu_\theta}g_\theta
=\operatorname{Cov}_{\nu_\theta}(H_+,H_+\circ\vartheta_h)
\le D\log(2n).
\tag{23}
\]

Use the value \(a\), rather than the actual-state mean, in the variance infimum. Cauchy–Schwarz and conditional Jensen give

\[
\begin{aligned}
\operatorname{Var}_{\mu_\theta}g_\theta
&\le\mathbb E_{\nu_\theta}R(g_\theta-a)^2\\
&\le\operatorname{Var}_{\nu_\theta}g_\theta
+\sqrt{\mathbb E_{\nu_\theta}(R-1)^2}
\sqrt{\mathbb E_{\nu_\theta}(g_\theta-a)^4}\\
&\le D\log(2n)
+\sqrt{e^{D\theta^2h^2/(n+1)^2}-1}
\sqrt{\nu_\theta(H_+-a)^4}.
\end{aligned}
\tag{24}
\]

The last fourth moment is of a fixed finite source, with its own mean in the short-segment strip law. If \(h\le N/2\), then \(h\le n\), and

\[
\sqrt{e^{D\theta^2h^2/(n+1)^2}-1}
\le\sqrt{De^D}\,\theta\frac{h}{n+1}.
\tag{25}
\]

In taking the transverse-width limit of (24), the final finite-source fourth moment converges to the canonical moment in (16). Its limiting square root is at most \(\sqrt M\,n\). Consequently the boundary-variance contribution inherited by every finite observed marginal is at most

\[
D\log(2n)+C_B\theta h,
\qquad C_B=\sqrt{De^DM}.
\tag{26}
\]

Equation (26) is used only through the finite-observation passage below. It is not an assertion that the finite-strip conditional boundary functions themselves converge in a prescribed norm on the full infinite plane.

## Slab Fisher estimate and passage

On every finite strip the score projection is

\[
\mathbb E_{\mu_\theta}[B_c+H_++H_-\mid\mathscr S_h]
=B_c+g_\theta(X_h)+g_\theta(X_{-h}).
\tag{27}
\]

Reflection at zero remains a symmetry of the actual state. Conditional independence across the slab and measurability of \(B_c\) imply the exact variance expansion

\[
\begin{aligned}
I_{N,h}(\theta)
={}&\operatorname{Var}_{\mu_\theta}B_c
+4\operatorname{Cov}_{\mu_\theta}(B_c,H_+)\\
&+2\operatorname{Var}_{\mu_\theta}g_\theta(X_h)
+2\operatorname{Cov}_{\mu_\theta}(H_+,H_-).
\end{aligned}
\tag{28}
\]

The physical cross covariances satisfy

\[
|\operatorname{Cov}_{\mu_\theta}(B_c,H_+)|
\le D\sum_{a=0}^{p-1}\sum_{j=1}^{n}(a+j)^{-2}
\le D[1+\log(N+h)],
\tag{29}
\]

\[
|\operatorname{Cov}_{\mu_\theta}(H_+,H_-)|
\le D\sum_{i,j=1}^{n}(2h+i+j)^{-2}
\le D\log(2n).
\tag{30}
\]

For (29), the number of pairs at distance \(r\) is at most \(r\), and \(p+n-1=N+h\). The central variance is at most \(C_Ep\).

Fix \(N,h,\theta\), and observe a finite subset of physical slab spins. Its Fisher information is bounded by the complete-strip expression (28). Insert (24), (29), and (30), and then let the transverse width increase. The observed probabilities and their derivatives converge because the source is finite and bounded; finite energy keeps each observed spin configuration probability positive. The fourth moment in (24) converges as described above. Thus every finite observed marginal inherits, for \(h\le N/2\),

\[
I_{N,h}(\theta)
\le C_Ep
+4D[1+\log(N+h)+\log(2n)]
+2C_B\theta h.
\tag{31}
\]

Increasing the observation to the complete physical slab proves the same bound by \(L^2\) martingale convergence of the bounded-source conditional expectations. This order of limits requires no fourth-moment estimate uniform in transverse width.

For \(h>N/2\), conditional-expectation contraction and (4) give directly

\[
I_{N,h}(\theta)\le C_E(2N+1)\le C_E(4h+1).
\tag{32}
\]

Equations (31) and (32) prove the audited conclusion

\[
\boxed{\quad
I_{N,h}(\theta)\le C[h+\log(2N)],
\qquad 0\le\theta\le1,\quad0\le h<N,
\quad}
\tag{33}
\]

where \(C\) depends only on the fixed critical model constants and the reviewed homogeneous fluctuation envelope.

For completeness, the square-root likelihood derivative has \(L^2\) norm \(\sqrt{I_{N,h}(\theta)}/2\). Integrating along the amplitude interval therefore gives

\[
1-\mathcal A(P_s,P_t)
\le\frac C8(t-s)^2[h+\log(2N)],
\qquad
\operatorname{TV}(P_s,P_t)
\le\frac{\sqrt C}{2}|t-s|\sqrt{h+\log(2N)}.
\tag{34}
\]

These estimates hold between arbitrary admissible amplitudes. They prove uniform complete-slab indistinguishability when \((t-s)^2[h+\log(2N)]\to0\). A small-distance logarithmic affinity estimate also follows when the right side of the affinity-deficit bound is bounded away from one. The Fisher estimate alone does not give an unrestricted quadratic bound on \(-\log\mathcal A\), nor either relative entropy bound.

## Review result

The proposed comparison passes. The checks include the exact far-end source location, its reflected admissibility, the factor \(D\) in the chi-square exponent, the fourth-moment centering, both stochastic-order directions, the energy normalization in the endpoint threshold, the mean-deficit summation, and the finite-observation passage that avoids a uniform finite-width moment claim.

The proof imports the already reviewed signed energy product estimate and the homogeneous fluctuation/endpoint envelope; it does not repeat those earlier tests. No numerical or symbolic rerun was used, and no canonical file, navigation file, or commit was changed by this audit.

## Final canonical review

The complete canonical [tilted slab theorem](../work/tilted-slab-response.md), all equations (1)–(36), and its [handoff](tilted-slab-response.md) were read independently after the theorem was written. The final mathematical review passes, including the arbitrary-baseline entropy extension. The only requested correction was an equation reference: the statement now points to canonical (24), where \(C_B\) is defined. No mathematical correction was needed.

* Canonical (1)–(10) use the actual finite-source tilt, the correct energy normalization, and the established absolute covariance row sum. The piecewise \(W_{N,h}\) is finite and bounded by \(C[h+\log(2N)]\) over the full stated integer range, including \(h=0\) and \(N=1\). The score is centered in its actual tilted law. The Hellinger and total variation constants are respectively \(1/8\) and \(1/2\).
* Canonical (11)–(18) preserve the stochastic order only for rung energies. The exterior mean deficit is at most \(D\theta(\mathfrak h_n+2)\), the positive fourth-moment constant is \(8M_4^{\rm hom}+648D^4\), and the negative-tail constant is \(24e^{C_E}M_-\). The inward-tilt threshold \(\theta\ge n^{-1/2}\) correctly uses \(H=\sum E_i\). The endpoint comparison covers its complement, and all finite-source means are centered in the indicated state.
* Canonical (19)–(24) remove exactly \(2h\) far-left rungs, each at distance at least \(n+1\) from the right slab boundary. Their reflections are disjoint and begin at zero amplitude in the short reference. The normalized projected second moment has exponent at most \(D\theta^2h^2/(n+1)^2\). Cauchy–Schwarz uses that projected density and conditional Jensen uses the fourth moment of the fixed right source. For \(h\le n\), the resulting correction is bounded by \(C_B\theta h\), with \(C_B=\sqrt{De^DM}\).
* Canonical (25)–(31) keep the exact variance expansion in the actual strip law. The central/exterior and exterior/exterior distances, their coefficients, and the harmonic sum are correct. The proof first bounds each finite observed marginal, then passes the finite-source fourth moment through transverse exhaustion, and only then exhausts the observed slab. Thus it needs neither a uniform finite-width fourth moment nor conditional factorization across an infinite plane. The \(h>N/2\) case follows from full-source variance. Square-root likelihood differentiation and the integrated Hilbert-space norm give (5) with the stated constants.
* Canonical (32)–(36) are valid for either sign of \(\delta=b-a\). For \(d\le1/3\), at least one doubled endpoint \(2b-a\) stays admissible; both finite interpolation intervals consequently remain within the dominated range. Centering in \(\mu_{N,a}\) gives \(M_a(\delta)\ge1\), \(\log M_a(\delta)\le A/4\), and \(\mathbb E R^2\le e^A\). Conditional Jensen yields \(-\log R\le A/4-\delta\ell_{N,h,a}\). The score term satisfies \(J\le\varepsilon\), while the squared Hellinger distance satisfies the stronger \(\mathfrak h\le\varepsilon/4\). The existing tail lemma requires only the common weaker bound by \(\varepsilon\), and its proof uses \(|\delta|\) through Cauchy–Schwarz, so a negative orientation introduces no change. Adding the two entropy bounds gives exactly \(\varepsilon[8+5A+4\log(1/(4\varepsilon))]\), independent of the chosen orientation.

The asymptotic statements also pass. The entropy hypothesis \(Nd^4[h+\log(2N)]\to0\), together with \(h+\log(2N)=O(N)\), implies \(\varepsilon\to0\), \(\varepsilon A\to0\), and eventually \(d\le1/3\). The term \(\varepsilon\log(1/\varepsilon)\) then vanishes. All estimates are uniform in the baseline amplitudes; the same reasoning applies over the stated amplitude-difference intervals.

The canonical scope is accurate: the entropy result extends the existing window to arbitrary baselines and retains its factor \(N\). The thicker-slab unrestricted exponential affinity, fixed unit-amplitude long-segment overlap, and Perron overlap remain unresolved. The linked inputs and handoff agree with the final theorem. This final review introduced no new branch, rerun, canonical edit, navigation edit, or commit.
