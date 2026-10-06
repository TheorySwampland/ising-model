# Independent review of the amplitude response drafts

Date: 2026-10-06. Reviewer: the law-shape branch, independently of the amplitude branch which wrote the drafts. The scope is the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\), together with the expressly stated finite-graph lemmas. No repository file was changed during this review.

## 1. Reviewed versions and decision

Both drafts were read in full. The revised pinning draft was read again after its improved separation estimate; the added Section 7 was then read in full at the final frozen version.

* batch11-amplitude-inverse-covariance.md: SHA256 79a6887cd06b3ef0c93d8fb9d3aae2d82e6d32df2564a393ba05fa76d0d5af58.
* batch11-amplitude-pinning-residual.md: SHA256 5f355f4955e602cdfcbe8b35321d2f2709e0eaead45c182e13920dc3e50cc626.

The final hash includes a citation-label correction from “Sections 4.1--4.6” to “Section 4, equations (4.1)--(4.6)”; this was checked separately and changes no mathematical assertion.

Decision: the deductions in these versions pass this independent review, conditional on the native inputs already proved and retained by this unit. This includes the finite inverse response, its scalar infinite-volume passage, the complete two-pin projection, its scale order and summability, the improved \(\alpha<3/4\) separation window, and the relative Gaussian pin-container tail.

One transcription error was found in an earlier version: (AP47) omitted the plus sign before \(\epsilon_N/4\). The author corrected it before the hash above was frozen. The correct identity is

\[
k_N-\kappa=(3-\kappa)-3R_N/B_N
-\frac14\partial_{\log N}\log B_N+\frac14\epsilon_N.
\]

No further correction is required by this review. No proof of a fixed pure-power amplitude, positive Binder limit, or full-sequence field limit is asserted.

## 2. Exact finite inverse response

The imported input is the unit's proved absolute-field Loewner theorem \(C_u\succeq C_v\) when \(v\ge |u|\). Its own-unit proof was read in full earlier in this batch. This review does not claim a fresh independent audit of every primary article underlying the retained inputs.

A finite Ising law with finite couplings and fields has full support; thus every nonzero linear spin function has positive variance and \(C_h\) is invertible. Fix \(a\), let \(p=(1+m_a)/2\), and let \(d=\mu^+-\mu^-\) denote the conditional mean difference. The conditional covariances \(C^\pm\), extended by zero at \(a\), and \(d\) are independent of \(h_a\). Total covariance gives

\[
C_h=pC^++(1-p)C^-+p(1-p)dd^{\mathsf T},\qquad
p'=\frac{1-m_a^2}{2},\qquad
C_he_a=\frac{1-m_a^2}{2}d.
\]

Using \(1-2p=-m_a\) gives exactly

\[
-\partial_{h_a}C_h
=\frac{1-m_a^2}{2}(C^--C^+)
+\frac{2m_a}{1-m_a^2}(C_he_a)(C_he_a)^{\mathsf T}.
\]

For \(h\ge0\), the conditional fields satisfy \(h_x+J_{xa}\ge |h_x-J_{xa}|\), so \(C^--C^+\succeq0\). Also \(m_a\ge0\). Congruence by \(C_h^{-1}\) proves (AI2), with exactly the claimed coefficient \(2m_a/(1-m_a^2)\). The one-site identity \(Q_{h_ae_a}=G^{-1}+\sinh^2(h_a)e_ae_a^{\mathsf T}\) independently checks that coefficient.

Integration along \(th\) is legitimate because all coordinates of \(h\) are nonnegative. No inverse is exchanged with an integral. The two optional bounds on the diagonal potential are separately valid: the exact one-site magnetization and FKG give \(\sinh^2h_a\); the covariance derivative gives concavity of \(m_a(th)\) and hence \(h_am_a(h)\).

## 3. Positive-source coefficient and resolvent

For \(f\ge0\), \((\log M_f)''(s)\le v=f^{\mathsf T}Gf\), so \(M_f(s)\le e^{vs^2/2}\). The explicit high-temperature parity expansion supplies nonnegative zero-field spin-product moments. Keeping the linear term of \(\mathbb E[\sigma_a\sinh(sY)]\) therefore proves

\[
m_a(sf)\ge \frac{s(Gf)_a}{M_f(s)}
\ge s e^{-vs^2/2}(Gf)_a.
\]

Integrating for \(z\ge0\), and using spin flip for \(z<0\), gives

\[
\alpha_v(z)=\frac2v(1-e^{-vz^2/2}),\qquad
C_{zf}\preceq(G^{-1}+\alpha_v(z)D_f)^{-1}.
\]

Here \(D_f=\operatorname{diag}(f_a(Gf)_a)\). The PSD matrix \(D_f^{1/2}GD_f^{1/2}\) has trace exactly \(v\), because \(G_{aa}=1\), so it is bounded above by \(vI\). The resolvent identity consequently gives the coefficient \(\alpha_v/(1+v\alpha_v)\) in (AI20)--(AI21). It requires no inverse of \(D_f\), so zero source coordinates are harmless.

The variance on the left includes its actual tilted mean. Its expansion is \(-z^2\kappa_4(Z,Z,Y,Y)/2+O(z^4)\), which checks the fourth-curvature factor. At native variance \(v=1\), the coefficient is exactly

\[
\zeta(z)=\frac{2(1-e^{-z^2/2})}{3-2e^{-z^2/2}}
\ge c\min(z^2,1).
\]

This estimate is on the entire real axis. No imaginary-field sign is inferred.

## 4. Two-pin identity and its complete projection

Expanding \(\mathbf1_{\{\sigma_a=s,\sigma_b=t\}}=(1+s\sigma_a)(1+t\sigma_b)/4\) verifies the conditional means and second moments in (AP13)--(AP14). Subtracting the conditional mean squares gives

\[
\begin{aligned}
&\frac{1-g^2}{2}
\bigl[\operatorname{Var}(Z\mid+-)-\operatorname{Var}(Z\mid++)\bigr]\\
&\quad=g\mathbb EZ^2+2s_as_b-\mathbb E[Z^2\sigma_a\sigma_b]
-\frac{2g}{1-g^2}(s_a^2+s_b^2-2gs_as_b).
\end{aligned}
\]

Thus \(T^{ab}=P^{ab}+R^{ab}\) with the stated formulas. The residual is nonnegative by the conditional fields \(J_{\cdot a}-J_{\cdot b}\) and \(J_{\cdot a}+J_{\cdot b}\), and the absolute-field comparison. Pinned coordinates of \(Z\) are constants under each conditioning and do not enter either variance.

The marked block of \(D^{ab}\) is \(2g\begin{psmallmatrix}1&g\\g&1\end{psmallmatrix}\), and its marked rows contract with \(r\) to \(2g(s_a,s_b)^{\mathsf T}\). Its Schur projection is exactly (AP10). Repeated marks satisfy \(T^{aa}=P^{aa}=2s_a^2\), \(R^{aa}=0\). Distinct coupling components give zero by factorization. The exceptional cases are handled without singular divisions.

Summing the elementary quadratic bounds proves \(2S_N\le P_N\le4S_N/(1-g_*)\), including the repeated-mark coefficient.

## 5. Infinite volume and native scale bounds

The single-site DLR equation gives \(G_{ab}\le g_*=\tanh(6\beta_c)<1\) for distinct pins, uniformly in finite free boxes. Both conditioning probabilities are at least \((1-g_*)/4\), so their denominators remain controlled in the free-state limit.

At fixed real \(N\), all Gaussian sources and gradients are in \(\ell^1\); their spin sums and their exponentials at each fixed real \(z\) have deterministic finite bounds. Free-box local convergence and source truncation pass all moments, tilted means, and conditional variances used here. Retaining finitely many nonnegative summands on the inverse-estimate right side, and then increasing that set, passes the full series by monotone convergence. No inverse of an infinite critical covariance operator is defined.

Reflection under \(zf_N\) makes each \(\mathbb E_{zf_N}Z_{i,N}\) vanish. Hence \(Q_N(z)\) is exactly the sum of tilted gradient variances.

The positive Fourier transform of the lattice Gaussian gives \((G*w_L)(a)\le(G*w_L)(0)\), retaining every Poisson index. Together with the Gaussian gradient envelope this yields \(\sup_a |(Gr_{i,N})_a|\le Cb_N\chi_{\lfloor N\rfloor}\), and therefore \(S_N\lesssim\chi_N/N^3\).

For the lower bound, a discarded gradient tail of \(L^2\) norm at most \(\sqrt{v_0}/2\) has pairing with \(Z_{i,N}\) at most half its variance, since \(\operatorname{Var}Z_{i,N}\ge v_0\). The retained pairing in (AP32) is thus correct. The two weight lower bounds on a fixed macroscopic ball and weighted Cauchy--Schwarz give \(S_N\gtrsim\chi_N/N^3\). All scale inputs retain their proved all-real-scale quantifiers.

## 6. Summable projection and near-pin separations

The retained bounds \(\chi_N\le CN^2\) and \(N^{3/4}\log(2+N)B_N\to\infty\) give

\[
\frac{P_N}{B_N}\lesssim\frac1{NB_N}
=o\!\left(N^{-1/4}\log(2+N)\right).
\]

This and the exponential heat remainder divided by \(B_N\) are integrable against \(dN/N\). Hence the normalized flow error in (AP7) is genuinely \(L^1\), and the long-time mean interval \([1/6,49/144]\) remains unchanged after \(P_N\) is removed.

For the improved separation estimate, \(D^{ab}_{xx}=2G_{xa}G_{xb}\) and PSD imply

\[
|D^{ab}_{xy}|\le2\sqrt{G_{xa}G_{xb}G_{ya}G_{yb}},
\qquad
T^{ab}(r)\le2(G|r|)_a(G|r|)_b.
\]

Thus each native residual is bounded by \(C\chi_N/N^3\), uniformly in both pins. Also \(\sum_a f_N(a)f_N(a+z)\lesssim\chi_N^{-1}\). Counting displacement vectors proves

\[
R_N^{\le L}\le C(1+L)^3/N^3.
\]

For \(L=N^\alpha\), division by \(B_N\) gives exponent \(3\alpha-9/4\); logarithmic-scale integrability therefore holds for every \(\alpha<3/4\). The strict endpoint is needed by this estimate.

For the adaptive radius in (AP45a), the Binder lower bound gives \(L_N\to\infty\), so \(1+L_N\le2L_N\) eventually. The resulting \([\log(2+N)]^{-1-\delta}\) bound is integrable. No monotonicity of the adaptive radius is needed.

## 7. Positive-source Hölder and relative pin-container tails

The newly added four-source Hölder argument is valid using only the PSD forms with two positive marked sources. With the notation of (AT3),

\[
A^2\le BC,\qquad B^2\le FA,\qquad C^2\le AH
\]

imply \(A^2\le FH\), treating \(A=0\) separately. Two further PSD Cauchy--Schwarz inequalities give \(|\mathcal T(f,g,h,k)|\le Q(f)Q(g)Q(h)Q(k)\) for nonnegative sources.

Monotonicity of \(Q\) follows by differentiating its fourth power. This avoids a division by \(Q\) at a possible zero. Its convolution contraction passes to countable mixtures by the explicitly retained \(\ell^1\) continuity. The PSD seminorm triangle inequality for \(r=r_+-r_-\), followed by positive-cone monotonicity, gives

\[
\mathcal T(r,r,g,h)\le4Q(|r|)^2Q(g)Q(h).
\]

The factor four is correct and uses no entrywise ordering for signed sources.

Completing the square in the lattice Gaussian convolution gives exactly (AT7). The centered theta sum is bounded above and below by constants times \(N^3\), uniformly in its real center and in \(N\ge1\). Hence \(Q(w_{\sqrt2N})\le C Q(w_N)\). The Gaussian envelopes then yield

\[
Q(|r_{i,N}|)\le CB_N^{1/4},\qquad
Q(f_N^{\mathrm{out}(R)})\le Ce^{-R^2/4}B_N^{1/4}.
\]

These estimates prove the pointwise upper bound \(d_N\le CB_N\), and a union bound over the two marked locations proves

\[
R_N^{\mathrm{out}(R)}/B_N\le Ce^{-R^2/4}.
\]

The fixed-\(R\) bound makes the tail's long-time mean uniformly small; it does not assert an integrable error at fixed \(R\). The growing cutoff in (AT11) changes this bound to \(C[\log(3+N)]^{-1-\delta}\), which is integrable against \(dN/N\). The frozen draft distinguishes these two consequences correctly.

## 8. Remaining scope

The finite real-tilt inequality quantifies the projection quantity \(S_N\), whose ratio to \(B_N\) is integrable. The positive residual retains the nonintegrable part of the critical response and a uniformly bounded normalized value. The new localization identifies where that residual can be restricted without losing its budget.

None of these estimates centers its logarithmic-scale drift, gives a positive Binder limit, or proves convergence of all source shapes. The drafts retain these separate obligations. This review used exact algebra and the retained native hypotheses, not numerical exploration.
