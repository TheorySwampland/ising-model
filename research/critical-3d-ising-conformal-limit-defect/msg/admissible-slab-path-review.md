# Independent audit of the admissible slab path

Review date: 2026-10-08. **PASS for the finite-amplitude path and the explicit interfaces below**, supporting [finite-amplitude-slab-response.md](../work/finite-amplitude-slab-response.md). The completed canonical equations (1)–(24), (32), and all statement, rate, uniformity, and scope assertions were subsequently read and passed as recorded in the final section. The signed covariance input was read from the complete [signed energy product theorem](../work/signed-energy-product.md) and its [independent review](signed-energy-product-review.md). The two-boundary projection argument was checked against [slab-shape-response.md](../work/slab-shape-response.md) and [unit-shift-localization.md](../work/unit-shift-localization.md). This audit independently derives the constants, the actual coupling range, and the order of limits. It checks the interface to the separately reviewed entropy tail lemma; it does not claim an independent proof of that lemma here.

No script, numerical certificate, or new external result is used. No existing file or navigation entry was changed.

## Setup and quadratic bound

Write \(\beta=\beta_c\), \(K=K_{\rm IR}\), and

\[
a_k=\alpha_{q_k}-\mathbb E_0\alpha_{q_k},\qquad
B_A=2\beta\sum_{k\in A}a_k,
\qquad q_k=(0,1,k).
\tag{1}
\]

For any softened signed field with physical coupling magnitudes at most \(\beta\), the new coefficient-one product theorem and the critical propagator estimate give

\[
\operatorname{Var}_\kappa(\alpha_{q_k})\le1,
\qquad
\bigl|\operatorname{Cov}_\kappa(\alpha_{q_i},\alpha_{q_j})\bigr|
\le\frac{2K^2}{(i-j)^2}\quad(i\ne j).
\tag{2}
\]

Each off-diagonal covariance has two crossing propagator products. Every crossing distance is at least \(|i-j|\). Hence, for every finite subset \(A\subset\mathbb Z\),

\[
\operatorname{Var}_\kappa(B_A)\le C_E|A|,
\qquad
C_E=4\beta^2\left(1+4K^2\zeta(2)\right)
=4\beta^2\left(1+\frac{2\pi^2K^2}{3}\right).
\tag{3}
\]

The row sum is \(1+2\sum_{j\ge1}2K^2/j^2\). No association or covariance sign is needed for this bound.

If \(f_A(s)=\log\mathbb E_0e^{sB_A}\), the actual path changes its selected rungs from \(-\beta\) to \(-\beta+2\beta s\). Thus (3) controls \(f_A''(s)\) throughout \(0\le s\le1\). Centering gives \(f_A(0)=f_A'(0)=0\), so

\[
0\le f_A(s)\le\frac12C_E|A|s^2,
\qquad 0\le s\le1.
\tag{4}
\]

At each finite-volume or strip stage, centering uses that stage's unperturbed mean; it converges to (1). A fixed alternative centering changes only a linear term and never a covariance or normalized connected ratio.

## Reflected exterior source

Fix \(N\ge1\), \(0\le h<N\), and

\[
m=2N+1,\qquad p=2h+1,\qquad n=N-h.
\tag{5}
\]

Let \(P_0\) be the complete physical slab law for \(|z|\le h\). Let \(Q\) be its law under the source \(\theta B_{\rm out}\), where the exterior source contains the two blocks \(h+1,\ldots,N\) and \(-N,\ldots,-h-1\). Let \(P\) be its law under the full source \(\theta B_{[-N,N]}\). Throughout this section \(0\le\theta\le1\).

For either exterior block, reflect through its neighboring physical boundary plane. The original and reflected supports are disjoint. The two-parameter source \(sB_++tB_+^*\), \(0\le s,t\le\theta\), stays within the critical dominated coupling interval on every selected physical edge. Its mixed derivative is bounded by

\[
\left|\partial_s\partial_t
\log\mathbb E_0 e^{sB_++tB_+^*}\right|
\le8\beta^2K^2 S_n,
\qquad
S_n=\sum_{j,k=1}^n\frac1{(j+k)^2}\le\log(2n).
\tag{6}
\]

The last inequality follows by grouping according to \(j+k\), bounding the multiplicity by \(j+k-1\), and then using \(H_{2n}-1\le\log(2n)\). Integration over the square of side \(\theta\) gives

\[
0\le\Gamma_\pm(\theta)
\le g:=8\beta^2K^2\theta^2\log(2n).
\tag{7}
\]

Here the lower sign follows from allocation association, or from the physical reflection identity on a stationary strip. Centering cancels in \(\Gamma_\pm\).

On a finite transverse strip, let \(U,V\) be the two normalized conditional exterior weights at the physical boundary slices. They have mean one and

\[
\operatorname{Var}U,\operatorname{Var}V\le e^g-1.
\tag{8}
\]

The exterior slab density is \(UV/\mathbb E_0UV\). Same-sign allocation association gives \(\mathbb E_0UV\ge1\), even though neither boundary weight is asserted to be increasing in the physical spins. The elementary boundary-product lemma therefore gives

\[
\operatorname{TV}(Q,P_0)\le\sqrt{2(e^g-1)},
\qquad
1-\mathcal A(Q,P_0)\le\delta,
\qquad
\delta:=\min\{1,e^g-1\}.
\tag{9}
\]

For every \(g\ge0\),

\[
\delta\le(e-1)g.
\tag{10}
\]

For \(g\le1\), this is the chord bound for the convex exponential on \([0,1]\); for \(g\ge1\), it follows from \(\delta\le1\le(e-1)g\). Thus no extra smallness restriction is hidden in (10).

## Central source and full slab constant

Let \(B_c=B_{[-h,h]}\). Its support is observed, so \(dP/dQ=e^{\theta B_c}/Q(e^{\theta B_c})\). Keep the exterior amplitude fixed at \(\theta\), and define

\[
\psi(s)=\log Q(e^{sB_c}),
\qquad 0\le s\le\theta.
\tag{11}
\]

The center and exterior supports are disjoint. Every coupling along this path therefore has magnitude at most \(\beta_c\). By (3),

\[
\psi(0)=0,
\qquad 0\le\psi''(s)=\operatorname{Var}_{\theta B_{\rm out}+sB_c}(B_c)
\le C_Ep.
\tag{12}
\]

The midpoint convexity gap and the two entropy integrals give

\[
\begin{aligned}
-\log\mathcal A(P,Q)
&=\frac12\psi(\theta)-\psi(\theta/2)
\le\frac18C_Ep\theta^2,\\
D(P\Vert Q)
&=\int_0^\theta s\psi''(s)\,ds
\le\frac12C_Ep\theta^2,\\
D(Q\Vert P)
&=\int_0^\theta(\theta-s)\psi''(s)\,ds
\le\frac12C_Ep\theta^2.
\end{aligned}
\tag{13}
\]

The linear term \(\psi'(0)\) cancels in every expression. In particular,

\[
1-\mathcal A(P,Q)\le\frac18C_Ep\theta^2.
\tag{14}
\]

The Hellinger triangle inequality and \((\sqrt x+\sqrt y)^2\le2x+2y\) now give

\[
1-\mathcal A(P,P_0)
\le\left(\theta\sqrt{C_Ep/8}+\sqrt\delta\right)^2
\le\frac14C_Ep\theta^2+2\delta
\le\theta^2V,
\tag{15}
\]

where the audited constant is

\[
\boxed{\displaystyle
V=\frac12C_Ep
+16(e-1)\beta^2K^2\log(2n).}
\tag{16}
\]

In particular,

\[
\boxed{\quad
\operatorname{TV}(P,P_0)\le\theta\sqrt{2V},
\qquad 1-\mathcal A(P,P_0)\le\theta^2V,
\qquad 0\le\theta\le1.
\quad}
\tag{17}
\]

The total-variation inequality uses \(\operatorname{TV}^2\le1-\mathcal A^2\le2(1-\mathcal A)\). The right sides can of course be capped by one.

The central coefficient \(C_Ep/2\) in (16) is conservative for affinity and conveniently matches the Fisher estimate below. An independent check of the central connected ratio also gives

\[
0\le\Gamma_{\rm out,c}(\theta,s)
\le16\beta^2K^2\theta s\,H_{N+h},
\qquad 0\le\theta,s\le1.
\tag{18}
\]

Indeed, the two adjacent-interval sums are each at most \(\sum_{i=1}^{p}\sum_{j=1}^{n}(i+j-1)^{-2}\le H_{p+n-1}=H_{N+h}\). Equation (18) is valid but not needed in (14)–(17).

## Fisher information and entropy interface

Let \(\mathscr S_h\) be the complete physical slab sigma-field and

\[
\ell=\mathbb E_0[B_{[-N,N]}\mid\mathscr S_h],
\qquad I_{N,h}=\mathbb E_0\ell^2.
\tag{19}
\]

On each stationary strip, the projected score of either exterior block is its conditional expectation at the neighboring boundary slice. Its variance equals the covariance with its reflected score and is at most \(8\beta^2K^2\log(2n)\), by the zero-amplitude version of (6). The variance of the sum of both projected exterior scores is therefore at most \(32\beta^2K^2\log(2n)\). Applying \(\operatorname{Var}(X+Y)\le2\operatorname{Var}X+2\operatorname{Var}Y\) once more, together with (3), gives

\[
\boxed{\quad
I_{N,h}\le2C_Ep+64\beta^2K^2\log(2n)\le4V.
\quad}
\tag{20}
\]

This bound is uniform in the transverse width. It concerns the base Fisher information, and does not assert a uniform Fisher bound at every tilted slab law.

Now assume \(0\le\theta\le1/2\) and write \(R=dP/dP_0\). Define

\[
A=2C_Em\theta^2,
\qquad \varepsilon=4\theta^2V,
\qquad H=\mathbb E_0(\sqrt R-1)^2,
\qquad J=\theta^2\mathbb E_0\ell^2.
\tag{21}
\]

The audited interface is

\[
H\le\varepsilon/2\le\varepsilon,
\qquad J\le\varepsilon,
\qquad \mathbb E_0R^2\le e^A,
\qquad -\log R\le A/4-\theta\ell.
\tag{22}
\]

The first two claims are (15) and (20). Conditional Jensen gives

\[
\mathbb E_0R^2
\le\frac{\mathbb E_0e^{2\theta B_{[-N,N]}}}
{(\mathbb E_0e^{\theta B_{[-N,N]}})^2}
\le e^{2C_Em\theta^2}.
\tag{23}
\]

Here \(2\theta\le1\) is essential for applying (4) to the numerator; the denominator is at least one. Conditional Jensen in the opposite direction gives

\[
\log R
\ge\theta\ell-\log\mathbb E_0e^{\theta B_{[-N,N]}}
\ge\theta\ell-\tfrac12C_Em\theta^2.
\tag{24}
\]

Thus the entropy lemma's lower-tail parameter is exactly \(A/4\). The separately audited scalar tail lemma, applied when \(0<\varepsilon\le1/(4e)\), yields

\[
\boxed{\begin{aligned}
D(P\Vert P_0)
&\le\varepsilon\left[3+4A+4\log\frac1{4\varepsilon}\right],\\
D(P_0\Vert P)
&\le\varepsilon(5+A).
\end{aligned}}
\tag{25}
\]

At \(\theta=0\), both entropies are zero and (25) is understood by continuity. The growth of \(A\) is retained. Small \(\varepsilon\) alone does not establish either entropy limit from this interface.

Since \(V\) is comparable to \(p+\log(2N)\) up to fixed model constants, (17) gives slab invisibility whenever \(\theta^2[p+\log(2N)]\to0\). Both entropy bounds in (25) vanish under the sufficient condition

\[
m\theta^4[p+\log(2N)]\longrightarrow0.
\tag{26}
\]

Indeed, \(p+\log(2N)=O(m)\), so (26) also implies \(\varepsilon\to0\); moreover \(\varepsilon A\to0\) and \(\varepsilon\log(1/\varepsilon)\to0\). These are sufficient windows, not endpoint optimality claims.

## Limit and audit boundary

Apply the covariance theorem first in finite free physical boxes, where every source interpolation has zero external field and \(|\kappa_e|\le\beta_c\). Use boxes symmetric about the relevant reflection plane for the reflected-source moment. Send their longitudinal endpoints to infinity at fixed transverse width. The finite-state physical transfer chain is then stationary and reversible, and the exact boundary conditional-weight identity applies there.

Fix \(N,h,\theta\) and a finite observed spin set inside the slab before taking the transverse limit. Canonical signed uniqueness identifies the local Gibbs limit. Every source is bounded and depends on finitely many spins, so all fixed-source normalizers, tilted finite marginals, and the finite observed Fisher information pass to that limit. All constants above are independent of the strip width.

Finally exhaust the complete slab by finite observed sets. Conditional likelihood martingales converge in \(L^1\), their square roots converge in \(L^2\), and the bounded score projections converge in \(L^2\). This gives the complete-slab total variation, affinity, and Fisher bounds. Relative entropy passes by its increasing finite-sigma-field approximation, or directly through the full conditional density and (22). Only after these fixed-source limits may \(N,h,\theta\) vary in the asserted uniform estimates.

No infinite-boundary Markov identity, physical-spin monotonicity of a conditional weight, positive-field covariance estimate, signed-model propagator comparison, or same-rung doubled-source estimate beyond \(\theta\le1/2\) is used. All physical spin orientations remain observed. A fixed positive lattice amplitude with a segment touching the slab is outside the vanishing regimes above, and the argument does not identify the overlap of the two entire translated straight-line states.

## Final written-theorem review

The completed [canonical theorem](../work/finite-amplitude-slab-response.md) was read after its final path constant was installed. **PASS:** canonical equations (1)–(24) and (32) agree with the independent derivation above. The entropy lemma in canonical (25)–(31) belongs to the separate [entropy review](finite-strength-entropy-review.md); the present review checks its hypotheses and substitutions in (5)–(7), (21)–(24), and (32).

The specific checks are as follows.

* Canonical (1)–(4), (10)–(12): the two crossing propagator products give the off-diagonal factor \(2K_{\rm IR}^2\), and the two longitudinal directions give exactly the \(2\pi^2K_{\rm IR}^2/3\) row sum. The stated \(C_E\) and \(V_{N,h}\) are correct. Original-state centering is used only for the log-moment estimate beginning at that state; the subsequent central path explicitly allows a nonzero initial mean.
* Canonical (13)–(16): reflection creates disjoint source supports, the interpolation area is \(\theta^2\), and the reflected inverse-square sum is bounded by \(\log(2n)\). The normalized conditional weights and their product use the established physical projection theorem, including the same-sign association needed for its sharper affinity coefficient. The cap \(\min\{1,e^g-1\}\le(e-1)g\) is valid for all \(g\ge0\).
* Canonical (17)–(19): the central source is slab-measurable; its variance bound holds under the exterior-tilted state throughout the remaining path. The midpoint coefficient is \(1/8\), and the Hellinger triangle gives a central coefficient \(1/4\) before weakening it to \(1/2\) in \(V_{N,h}\). Both central entropy directions have coefficient \(1/2\).
* Canonical (20)–(24): each exterior projected-score variance has coefficient \(8\beta^2K_{\rm IR}^2\), the sum has coefficient \(32\), and combining with the center gives coefficient \(64\). Thus \(I_{N,h}\le4V_{N,h}\). The conditional second moment is valid exactly on \(2\theta\le1\), its exponent is \(A=2C_Em\theta^2\), and conditional Jensen gives the lower-likelihood parameter \(A/4\). The chosen \(\varepsilon\) safely bounds both the Hellinger square and \(J\).
* Canonical (8)–(9), (32): the sum of the two entropy bounds is exactly \(\varepsilon[8+5A+4\log(1/(4\varepsilon))]\). Since \(n=N-h\), the elementary estimate \(\log(2N)\le\log(2n)+h\) shows the asserted comparability of \(V_{N,h}\) with \(h+\log(2N)\), uniformly over the whole range. The entropy condition implies \(\varepsilon\to0\) as well as \(\varepsilon A\to0\), and consequently controls the logarithmic term. The interval-uniform conclusions follow by applying the same bounds to the endpoint amplitude once \(\varepsilon\le1/(4e)\).

The single-plane rates \(o((\log N)^{-1/2})\) for total variation and \(o((N\log N)^{-1/4})\) for both entropies follow exactly. The latter contains the previous \(O(\sqrt{\log N/N})\) entropy scale. The amplitude range is one-sided, no fixed positive amplitude is included in a vanishing claim, and neither a unit deformation through the slab nor a translated-line overlap is inferred.

The only requested editorial clarification was to state \(q_k=(0,1,k)\) explicitly beside canonical (1). The final statement now includes that coordinate and \(\alpha_{q_k}=\sigma_{q_k}\tau_{q_k}\); the inserted definition was reread and passes. It changes no bound. No canonical file was edited by this reviewer, and no correction remains outstanding.
