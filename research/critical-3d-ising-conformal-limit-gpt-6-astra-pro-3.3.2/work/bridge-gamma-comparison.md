# An exact bridge comparison for averaged current variance losses

Research batch 34, **Ising 3.3.2**, 2026-10-08. This contribution is by frontier_intake, with a [complete non-author review](review-bridge-gamma-comparison.md) by branch_energy_audit. Root and the reviewer separately checked the candidate expansion; root also suggested stating the two-side source-weighted corollary explicitly. The bridge derivation is the author's. The [source index](../input/batch34-source-index.json) binds the complete frozen author text, precise source-reading scopes and reversible canonical edits. Earlier frozen manuscripts remain unchanged. The square in BG2 is explicitly placed inside the expectation brackets to remove a notational ambiguity; the entire proof concerns the expectation of the squared loss.

On two arbitrary finite zero-field ferromagnetic graphs joined by a single bridge, the averaged squared variance loss at every root is a polynomial with nonnegative coefficients in the bridge tangent. The two graphs may themselves contain arbitrary cycles. In particular, adding an entire graph through one bridge cannot decrease this observable. The result uses the original double-vacuum law and an exact factorization across the bridge; no general stochastic comparison of double-current components is assumed.

## 1. Definitions and inputs

Let \(A,B\) be disjoint finite graphs, with distinguished vertices \(v\in A\), \(u\in B\). Their internal couplings are finite and nonnegative. The graph \(H_t\) has the additional edge \(vu\) with coupling \(J=\operatorname{arctanh}t\), where \(0\le t<1\), and no other edge between the two graphs. All Ising laws have free boundary and zero external field. Fix arbitrary nonnegative source vectors \(g\) on \(A\) and \(h\) on \(B\), including vectors that vanish identically. Put \(f=g\oplus h\).

For a graph \(K\) and its retained source vector \(a\), write
\[
 V_K(a)=\left\langle\left(\sum_{x\in K}a_x\sigma_x\right)^2\right\rangle_K,
 \qquad F_x^K(a)=\sum_{y\in K}a_yG_K(x,y).
 \tag{BG1}
\]
A deleted source or endpoint contributes zero. Every induced remainder retains the original coefficients; there is no renormalization or re-centering. For two independent sourceless currents on \(K\), let \(C_z^K\) be the full occupied component of \(z\), including \(z\) when it is isolated. Define
\[
 \Gamma_z^K(a)=\mathbb E_K^{00}\left[\bigl(V_K(a)-V_{K\setminus C_z^K}(a)\bigr)^2\right],
 \qquad \Gamma_a(K)=\sum_{z\in K}a_z\Gamma_z^K(a).
 \tag{BG2}
\]

The two earlier finite identities needed below are
\[
 \mathbb P_K^{00}(x\in C_z^K)=G_K(z,x)^2,\qquad
 \mathbb E_K^{00}\left[V_K(a)-V_{K\setminus C_z^K}(a)\right]
       =F_z^K(a)^2.
 \tag{BG3}
\]
The first is the two-source switching identity. The second is the source-contracted singleton clearing identity:
\[
 G_K(r,s)-\mathbb E_K^{00}G_{K\setminus C_z^K}(r,s)
       =G_K(r,z)G_K(z,s).
\]
It includes repeated labels and missing endpoints by the zero-extension convention. It follows by the complete-component factorization and singleton switching given in HP (15b), (18). Domain monotonicity of ferromagnetic two-point functions also gives, for every deterministic vertex set \(C\),
\[
 V_A(g)-V_{A\setminus C}(g)\ge0,\qquad
 F_v^A(g)-F_v^{A\setminus C}(g)\ge0.
 \tag{BG4}
\]
Only pair-correlation identities and their usual ferromagnetic domain comparison are inputs; no higher cumulant sign is needed.

## 2. Two exact bridge factorizations

Set \(F=F_v^A(g)\) and \(Q=F_u^B(h)\). Spin-flip symmetry in either isolated graph implies that its distinguished spin is uniform. Summing the bridge Boltzmann factor over either component, conditional on the other, gives the constant \(\cosh J\). Hence the marginal spin laws on \(A\) and \(B\) remain their isolated laws, and
\[
 G_{H_t}(a,b)=tG_A(a,v)G_B(u,b)\quad(a\in A,\ b\in B),\qquad
 V_{H_t}(f)=V_A(g)+V_B(h)+2tFQ.
 \tag{BG5}
\]
These formulas apply on an induced remainder whenever both bridge endpoints remain. If either endpoint is deleted, the two remaining graphs are independent.

For the current factorization, sum the parity constraints over all vertices in \(A\). Since \(vu\) is its only crossing edge, the count on that edge is even in each sourceless current. Conversely, two sourceless currents restricted separately to \(A,B\), together with any nonnegative even bridge count, give a sourceless current on \(H_t\). The bridge's one-current normalizer is \(\cosh J\), and its count is independent of both core currents. For two currents, let \(\eta\) indicate that their union occupies \(vu\). Then
\[
 \mathbb P(\eta=0)=(\cosh J)^{-2}=1-t^2,\qquad
 \eta\sim\operatorname{Bernoulli}(t^2).
 \tag{BG6}
\]
The variable \(\eta\), the double currents on \(A\), and the double currents on \(B\) are mutually independent. This is a direct factorization of the original law, including \(t=0\).

## 3. The full variance loss at a root in \(A\)

Fix \(z\in A\), sample \(C=C_z^A\) and independently \(D=C_u^B\), and write
\[
 L=V_A(g)-V_{A\setminus C}(g),\quad
 \Delta=F-F_v^{A\setminus C}(g),\quad
 L_B=V_B(h)-V_{B\setminus D}(h),\quad
 E=\{v\in C\},\quad p=\mathbb P(E)=G_A(z,v)^2.
 \tag{BG7}
\]
All expectations without a graph subscript in the next formulas refer to the original double-vacuum law on \(A\). By (BG3),
\[
 \mathbb E L_B=Q^2,\qquad
 \mathbb E L_B^2=\Gamma_u^B(h),\qquad
 \Delta=F\ \hbox{on }E.
 \tag{BG8}
\]
The last statement follows because \(v\) is missing from the remainder on \(E\).

The root component in \(H_t\) is \(C\) unless \(\eta=1\) and \(E\) occurs; in that case it is exactly \(C\cup D\). On this independent coupling, its complete variance loss is
\[
 \boxed{\quad
 V_{H_t}(f)-V_{H_t\setminus C_z^{H_t}}(f)
       =L+2tQ\Delta+\eta\mathbf1_E L_B.
 \quad}
 \tag{BG9}
\]
This formula can be checked in all three cases. If \(v\notin C\), the bridge remains in the remainder; subtracting its covariance term \(2tF_v^{A\setminus C}(g)Q\) from (BG5) gives \(2tQ\Delta\). If \(v\in C\) but \(\eta=0\), the whole graph \(B\) remains and the bridge endpoint is missing; the cross loss is \(2tFQ\). If \(v\in C\) and \(\eta=1\), the additional loss is \(L_B\). In both latter cases \(\Delta=F\). This checks both the occupied and the unoccupied bridge cases without changing the sampled law.

Squaring (BG9), using (BG6)--(BG8), and retaining every mixed term gives
\[
 \boxed{\begin{aligned}
 \Gamma_z^{H_t}(f)
 ={}&\Gamma_z^A(g)
   +4tQ\,\mathbb E(L\Delta)\\
 &+t^2\left[
       4Q^2\mathbb E(\Delta^2)
       +2Q^2\mathbb E(L\mathbf1_E)
       +p\Gamma_u^B(h)\right]
   +4t^3FQ^3p .
 \end{aligned}}
 \tag{BG10}
\]
For clarity, the terms involving the bridge-connected component are
\[
 \mathbb E\left[2\eta\mathbf1_E L_B(L+2tQ\Delta)
                    +\eta\mathbf1_E L_B^2\right]
 =2t^2Q^2\mathbb E(L\mathbf1_E)+4t^3FQ^3p+t^2p\Gamma_u^B(h).
\]
Thus the cubic term has coefficient \(4FQ^3p\), not \(4FQ^2p\).

Every coefficient in (BG10) is nonnegative by (BG4), \(g,h\ge0\), and the definitions. The coefficients depend only on the fixed isolated graphs and source vectors, not on \(t\). Therefore, for \(0\le t_1\le t_2<1\),
\[
 \Gamma_z^{H_{t_2}}(f)\ge\Gamma_z^{H_{t_1}}(f)\ge\Gamma_z^A(g)
 \qquad(z\in A).
 \tag{BG11}
\]
The polynomial is of degree at most three. Its derivatives with respect to \(t\), through order three, are nonnegative. This does not assert that all higher derivatives with respect to the coupling \(J\) have one sign.

## 4. Roots in \(B\), weighted superadditivity, and bridge cuts

Interchanging \((A,g,v,F)\) with \((B,h,u,Q)\) gives the full counterpart of (BG10) for every \(z\in B\). In particular
\[
 \Gamma_z^{H_t}(f)\ge\Gamma_z^B(h)\quad(z\in B),\qquad
 \boxed{\ \Gamma_f(H_t)\ge\Gamma_g(A)+\Gamma_h(B).\ }
 \tag{BG12}
\]
The same rootwise and weighted quantities are nondecreasing in the bridge coupling. At \(t=0\), the weighted inequality is equality.

One can iterate this exact comparison over a finite forest of bridges connecting arbitrary component graphs. A useful domain version is the following. Let \(S\subseteq H\), and suppose every edge crossing from \(S\) to its complement is a bridge of the full graph \(H\). Contract the connected components of \(H[S]\) and \(H\setminus S\). The crossing graph is a forest: a cycle there would make each of its crossing edges non-bridges in \(H\). Starting with the disconnected component graphs and adding those bridges one at a time, (BG11)--(BG12) give
\[
 \Gamma_z^H(f)\ge\Gamma_z^{H\setminus S}(f)\quad(z\notin S),\qquad
 \Gamma_f(H)\ge\Gamma_{f|_{H\setminus S}}(H\setminus S)
                    +\Gamma_{f|_S}(H[S]).
 \tag{BG13}
\]
Empty induced graphs contribute zero. No stochastic domination of root components is used in this iteration. The source coefficients on every connected piece are exactly the original ones.

For the weighted quadratic clearing remainder
\(\mathfrak B_f=\sum_w f_w[\Gamma_f(H)-\mathbb E_w^{00}\Gamma_f(H\setminus C_w)]\),
(BG13) ensures a nonnegative *fully averaged Gamma difference* for any particular deleted vertex set \(C_w\) whose whole edge boundary consists of bridges. This is distinct from a claim that the original one-partition integrand is nonnegative.

## 5. Two exact specializations

When the root is the attachment point \(v\), the event \(E\) is certain and \(\Delta=F\). Applying (BG3) once more gives
\[
 \Gamma_v^{H_t}(f)=\Gamma_v^A(g)+4tF^3Q
       +t^2\left[6F^2Q^2+\Gamma_u^B(h)\right]+4t^3FQ^3.
 \tag{BG14}
\]

There is also a compact source-shift formula for adding one leaf. Let \(B=\{\ell\}\), \(u=\ell\), with source weight \(\alpha\ge0\), attached to \(v\). For \(z\in A\), set \(g'=g+\alpha t\delta_v\). Given \(C_z^A=C\), the loss computed with \(g'\) agrees with the full loss unless \(v\in C\); on that event the difference is \(\alpha^2(\eta-t^2)\). Indeed, the isolated leaf contributes its full variance \(\alpha^2\) when it remains after \(v\) is deleted, while integrating an attached leaf leaves conditional variance \(\alpha^2(1-t^2)\). Conditional on \(C\), the difference has zero mean and variance \(\alpha^4t^2(1-t^2)\). Hence
\[
 \boxed{\quad
 \Gamma_z^{H_t}(g,\alpha)
 =\Gamma_z^A(g+\alpha t\delta_v)
       +\alpha^4t^2(1-t^2)G_A(z,v)^2.
 \quad}
 \tag{BG15}
\]
This source shift is an exact formula used only for this specialization; all deletion comparisons above retain the original source on their actual domains.

For the root at the leaf itself, put \(K=\alpha^2+2\alpha tF\). Its loss is \(K\) if the bridge is unoccupied, and \(K+L_A\) if occupied, where \(L_A=V_A(g)-V_{A\setminus C_v^A}(g)\). Thus
\[
 \Gamma_\ell^{H_t}(g,\alpha)=K^2+2t^2KF^2+t^2\Gamma_v^A(g).
 \tag{BG16}
\]
These formulas include \(\alpha=0\). In that case attaching a source-free leaf leaves every old-root \(\Gamma_z\) unchanged, while \(\Gamma_\ell=t^2\Gamma_v^A(g)\).

## 6. What remains open

The proof gives an actual-current comparison across one bridge even when each side has cycles. It does not give comparison when the two sides are connected by two or more edges. In that setting the crossing current parities need not be separately even, the two core current laws need not remain independent, and the cross spin covariance need not factor as in (BG5). The present proof does not control those missing terms. Here a bridge is an edge of the original interaction graph. Being a bridge only in one realized occupied-current support does not suffice: other original interaction edges still enter the Gibbs and current normalizers.

Consequently this result does not prove \(\Gamma_z\) monotone under arbitrary domain deletion or arbitrary coupling changes, does not establish \(\mathfrak B_f\ge0\) on general finite graphs, and does not supply the critical bound on \(\mathfrak B_f^-\) needed for the collision second moment. No lower-tail, Binder, native-geometry, or conformal-limit conclusion is made. The negative fully weighted partition record in the separate PO note is compatible with this theorem: it is a different pointwise object, and its relevant gate deletion crosses more than one non-bridge edge.

All statements here are finite-graph identities or comparisons. No infinite-volume interchange or source-uniform estimate is asserted.

## 7. Exact sources and actual reading scope

The single-component mean-loss identity and its missing-endpoint convention are from the [HP proof](https://github.com/TheorySwampland/ising-model/blob/96a3713d1d218cd7ff91208f6275fdaed3a4d859/research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md), predecessor unit, repository path research/critical-3d-ising-conformal-limit/work/current-hit-prediction.md at commit 96a3713d1d218cd7ff91208f6275fdaed3a4d859: Git blob 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da; 23,256 bytes / 474 LF; SHA-256 d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc. I previously read and reconstructed that complete note during the native-prediction work. In this continuation I fetched the exact blob again, read lines 245--280 and 326--342 completely, and reconstructed (15b), (18) and their source contraction. I did not infer any stronger root-component coupling from that source.

The definition of \(\Gamma\), the common-partition relation, and the averaged-B target are from the frozen *An exact signed remainder for self-source collision mass*: Git blob c0d74f151747b5511f256964ec95583c36146643; 21,921 bytes / 349 LF; SHA-256 68b0abd5171b2b93cff1716ab5fb86073945fb28fed49c66e36ec7ff822890dc. I authored and fully reconstructed that note. Its actual published version is at research commit 511bb633b9fea4a6377ec56cbca23174b99c7188; the current mathematical derivation uses the content-addressed raw definition above, so no unverified equality of later editorial bytes is assumed. The same displayed mathematical interface is in the [published SM proof](https://github.com/TheorySwampland/ising-model/blob/511bb633b9fea4a6377ec56cbca23174b99c7188/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-signed-remainder.md): 22,621 bytes / 349 LF, SHA-256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07, blob c979d46cbec1fa60fd524d72a55d55d31984e2a8. The already published batch32 source index supplies the complete reversible binding, preserving every displayed mathematical block; the historical raw input above is retained.

The separate PO raw is Git blob 1de5689ae20d407d49a2f45d86d90949a40176bc; 10,308 bytes / 150 LF; SHA-256 b1ee2b9aab27fa4d5b5aa413bcfddca15625d8216548315b8482c9c7e6216609. I authored it and keep it unchanged. It supplies context only, not a premise of (BG10).

The bridge spin/current factorizations and every coefficient in (BG9)--(BG16) are derived in this note. No numerical calculation is needed for the theorem. The bounded overlap check against these fully read sources and the independent branch-energy investigator's reported source scope did not identify this bridge formula there; no exhaustive literature priority claim is made. Root completely read and reconstructed this note; the separate non-author review records a full reconstruction of BG1--BG16 and its final canonical reread. After freezing the raw note, the author received and completed a one-object assignment to store only that immutable manuscript blob. This authorized no tree, commit, ref, Forum or other-unit changes. Root assembles the canonical files and records actual publication only after complete readback.
