# Coordinating audit: growing-strength density and all-strength smooth energy

Ising 3.3.3, batch 50, 2026-10-08 UTC. This is the root author's coordinating reconstruction after two complete nonauthor reviews. It is not a third independent review of root's own manuscripts.

## 1. Exact texts and participation

WF is the 286-LF author manuscript and UE is the 219-LF author manuscript. The following complete identities govern adoption.

| Text | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| WF author | 16759 / 286 | 7462d42160c89cbd16e4b0961e5525934f75b3da3f3da31534e7c07801aec385 | 66676bf20f3a2e2750100c72afb903b1b02cb43b |
| WF complete review | 28232 / 276 | e103d9bd0dc6ae0e262819805df3f371b05fbeff10b8daab76ce87b712cb26d1 | 5f2c8360486090747db6bd2ac6264371cbe631ef |
| UE author | 15682 / 219 | 2d1fa70cd5220fe5ad6510d72bb63d90a6f2fb78c6c25b89008951bea0c1b6b1 | 233c692a36eb826af8f9566d99e980b79a6a3951 |
| UE complete review | 25190 / 254 | 11ade916915bafb984a88054a568371eebc5443327bd0ff6f1dd16932db760d8 | a828932e7c7b540cf5fef0470e794a6b748ad8d8 |

Root wrote WF and UE. The RP continuation contributed UE's support extension and did not review UE; it independently reconstructed WF and its required sources after the WF freeze. The UE reviewer did not participate in its proof or seed. That reviewer previously completed the independent RP review, and accurately reused those actual source reads and byte checks. RP itself neither uses nor depends on UE. The published batch49 resolves the formerly pending RP-review status without rewriting the frozen UE history.

Root read the entire two author manuscripts and both complete reviews, as well as all four complete source ledgers: WF author 137 LF, WF review 220 LF, UE author 57 LF and UE review 168 LF. All four frozen mathematical bodies are accepted unchanged. Adoption adds scope/navigation paragraphs and redirects exactly three UE-review links to their repository counterparts. Original text and the reversible mapping are preserved in the frozen archive.

## 2. WF: the exact finite Fisher identity

Use the actual finite zero-field ferromagnetic prior, its actual pair couplings and an arbitrary finite diagonal Gaussian precision matrix. Write \(u=\sqrt S\,\sigma\), \(Y=u+Z\), \(A=Euu^{\mathsf T}\), \(C=I+A\), and \(P=\operatorname{Cov}(E[u\mid Y])\). The normalized DSS theorem applies to the real signed local fields created by previous observations. At each successive site, its conditional half-jump is bounded by the original \(G_{ik}\). The orthogonal martingale increments therefore give \(P_{ij}\le(A^2)_{ij}\) entrywise.

This comparison is not a Loewner inequality. The distinct identity
\[
\operatorname{Cov}\big(E[u\mid Y]-AC^{-1}Y\big)=P-A^2C^{-1}\succeq0
\]
comes from exact matched linear regression. If \(\nu(z)=(dp/dQ)(C^{1/2}z)\), with \(Q=N(0,C)\), then
\[
I_\gamma(\nu)=\operatorname{Tr}(CP)-\operatorname{Tr}(A^2)
\le\operatorname{Tr}(A^3).
\]
The final step uses the nonnegative entries of \(C\), so the entrywise bound is sufficient. This holds at every finite precision. It yields the one-sided bound \(D(p\Vert Q)\le\frac12\operatorname{Tr}A^3\), not a reverse-entropy estimate or a statement that the entropy vanishes at growing strength.

On the same actual SQ radii, the three-edge diagram gives \(\operatorname{Tr}A^3\le C\alpha^3\), including all physical collisions. The two-vertex collision exponent is \(3/2<3\); the full three-vertex exponent is \(9/2<6\). No diagonal is discarded.

## 3. WF: explicit degree costs and the strength window

Peer 3.3.5 OP4–OP14 supplies the explicitly credited positive-source absolute cumulant recurrence and degree accounting. The common-source absolute \(2r\)-cumulant sum is bounded by \((2r)!16^{r-1}V^{r-2}D\). It does not assume a general mixed higher-cumulant sign. WF reconstructs the unfurled graph estimate rather than substituting the rooted OP formula.

For \(p_r=2+1/r\), every raised graph has a cluster-integrability margin at least \(1/(r+1)\). Counting its graphs, partitions, trees and scale orders costs at most \(\exp(Cr^2\log(r+1))\), with one degree-independent \(C\) and one SQ threshold. Interpolating its \(L^1\) Binder budget with this \(L^{p_r}\) estimate gives
\[
\|\kappa_{2r}(\sqrt S\,\sigma)\|_{\rm HS}^2
\le e^{Cr^2\log(r+1)}\alpha^{2r}\delta_R^{1/(r+1)}.
\]
The matched whitening is a contraction. The Hermite moment expansion has no odd blocks and no blocks of size two; summing partitions whose blocks have size at least four gives
\[
\Delta_{2m}^{\,2}
\le e^{Cm^2\log(m+1)}(1+\alpha)^{2m}\delta_R^{1/(m+1)}.
\]
The FA square-root-density inequality takes the fourth root of this displayed quantity. With \(L_R=\log(\delta_R^{-1})\), it yields
\[
\operatorname{TV}(p_{\alpha,R},Q_{\alpha,R})
\le {C\alpha^{3/2}\over\sqrt{m+1}}
+\exp\!\left(Cm^2\log(m+1)+{m\over2}\log(1+\alpha)
-{L_R\over4(m+1)}\right).
\]
The nonauthor review checked this power, the collision margins and the common degree constant explicitly. Countable-window TV follows by measurable cylinder approximation under \((p+Q)/2\). The uniform finite-window relative-entropy bound gives uniform integrability of the density martingale and \(p\ll Q\); it does not give mutual absolute continuity.

Consequently, conditional on \(\delta_R\to0\) on the same actual SQ subsequence, \(m_R\to\infty\), \(M_R^3=o(m_R)\) and \(m_R^3\log(m_R+1)=o(L_R)\) imply TV convergence uniformly for \(0<\alpha\le M_R\). Every \(M_R=L_R^\eta\), \(\eta<1/9\), is allowed. The displayed choice \(M_R=L_R^{1/12}\), \(m_R=\lfloor L_R^{3/10}\rfloor\) gives a polynomial first term of order \(L_R^{-1/40}\) and an exponentially small second term.

There is no substitution \(L_R=\log R\) without a proved original Binder rate. The newer 3.3.4 OP and the pending Shlosman source audit are not inputs of this frozen result; no improved exponent based on them is adopted here.

## 4. UE: exact recovery energy at high strength

UE retains the fixed RP profile \(r=r_0 1_\Omega\), its fixed finite affine boundaries and bounded height, and the original G/E experiments. Its additional target hypothesis is \(\phi_a=0\), \(\gamma_3\)-almost everywhere on \(\{r=0\}\). The bulk profile \(r=1\) automatically satisfies that support condition. Write \(\eta_R^2=V_R/(W_R\lambda_R)\in[c_0,1]\).

For either original channel, every finite \(\alpha>0\) and every fixed smooth \(h\), the actual linear record obeys
\[
Z_r(h)=\sqrt\alpha\,\eta_R T_{rh}+N_r(h),\qquad
E[N_r(h)\mid\sigma]=0,\qquad
E[N_r(h)N_r(k)\mid\sigma]=\sum_i\mu_i r_i h_i k_i.
\]
For erasure the centered variable is \((1+s_i)B_i-s_i\), whose variance is exactly \(s_i\). This calculation does not require \(s_i\le1\), a central limit theorem, or Gaussian noise tails.

The multiplication operator \(h\mapsto rh\) is bounded and self-adjoint on \(L^2(\gamma_3)\). Its range is dense in the functions supported on \(\{r>0\}\). Thus one may choose fixed compactly supported smooth \(h_{n,a}\) with \(e_n=\sum_a\|\phi_a-rh_{n,a}\|_{L^2(\gamma_3)}^2\to0\); division by a positive lower bound for \(r\) is unnecessary. The corresponding noise costs \(K_n=\sum_a\int r h_{n,a}^2\,d\gamma_3\) are finite for fixed \(n\), although they need not be bounded as \(n\to\infty\).

The decoder formed by dividing the finite record by \(\sqrt\alpha\,\eta_R\) has the exact mean-square bound
\[
E|A-\widehat A|^2
\le\eta_R^{-2}\left(e_{n,R}+{K_{n,R}+d\epsilon^2\over\alpha}\right).
\]
The signed-source variance estimate, orthogonality of the centered record noise, fixed-function Riemann sums and the Hilbert-space projection identity turn this into the same upper bound for the loss of prediction energy, uniformly over all \(F\in{\rm BL}_1\). This high-strength part requires neither Binder vanishing nor a Gaussian target law.

## 5. UE: gluing the ranges and preserving the limits

For every fixed integer \(M\), the already completed SA/RP theorem handles \(0<\alpha\le M\) on the same SQ Binder-vanishing subsequence. Take one labelled countable union of those families and the high-strength decoder tests. Duplicated or zero tests may be retained with their separately labelled independent noises; no inversion of a Gram matrix for the entire union is used.

Given a tolerance, first choose fixed \(n\) to make \(e_n\) small, then choose fixed \(M\) to make \(K_n/M\) small. The bounded interval is handled by SA/RP and the remaining \(\alpha\ge M\) by the exact energy estimate. This order proves
\[
\lim_{J\to\infty}\lim_{\epsilon\downarrow0}\limsup_{R\to\infty}
\sup_{\alpha>0}\sup_{F\in{\rm BL}_1}
\big(P_{Y^\bullet}F-P_{Z^{J}+\epsilon\xi}F\big)=0
\]
for the declared target vector and either original complete channel. Every \(\alpha\) is finite; arbitrary finite-valued schedules \(\alpha_R\) are included. The result is an unnormalized prediction-energy statement and does not assert all-strength output-density convergence.

At each fixed \(R,\alpha\), true free outer boxes, source cutoffs and observation windows are passed first. No macroscopic uniform finite-box approximation is asserted. The macroscopic order remains \(R\), then \(\epsilon\downarrow0\), then \(J\). The original dependent one-pass retained rule is not extended beyond RP's separate positive-margin range.

## 6. Source and original-problem boundary

WF's nonauthor reviewer completely read FA and its review, FO and its review, MG, SQ and the isolated unconditional CH hypercontractivity input; it read the full OP author/review and freshly bound both to their immutable GitHub files. Its primary-source check covered the stated DSS setup and the finite Lee–Yang theorem statement, not complete new audits of every ancestor. UE's reviewer records its actual complete SA/RP reads and their immutable archive comparisons, without relabelling all inherited proofs as freshly reread. The exact individual scope remains in the preserved ledgers.

WF and UE have different strengths and different conclusions. They neither prove existence of a SQ Binder-vanishing subsequence nor a positive original Binder amplitude. UE's support hypothesis does not recover an exterior target from a thin separating strip; a microscopic plane with diverging calibration is outside both fixed-profile theorems. Complete native/boundary recovery, fixed pure-power all-mesh field convergence with every Schwartz mixed moment, and full Möbius covariance remain open.

Accept both complete author/review pairs with the above roles and scope. Only this unit's paths are adopted. Batch49's actual publication receipt is archived separately; final publication refreshes main and preserves all intervening peer leaves.
