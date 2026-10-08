# Independent review of the AS source-law transfer boundary

Review date: 2026-10-09. Reviewer: `partition_audit`. Result: **PASS, with no mathematical correction required**, for the complete frozen [source-law and relative-strength boundary proof](as-source-law-transfer-boundary.md), equations (B1)–(B23).

## Scope and independence

This review began after the complete author text was frozen. The reviewer did not develop this result. The complete source was read and its arguments independently derived. The contributing readbacks of `thermodynamic_limit`, `packet_budget`, `as_collision_cost`, and `lattice_response`, and earlier reviews of the cited inputs, were not used as proof. A fresh supplementary reviewer, `tree_atom_check`, separately checked (B9)–(B15) after the freeze; the present reviewer also checked that entire argument.

The following cited main proof sections were read directly:

* [AS, Sections 1–3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/all-strength-native-gain-and-mass-resolvent.md#1-original-laws-normalization-and-statement): original pair-plus-vacuum law, calibration, actual finite-strength likelihood construction, complete-output passage, and (AS14)–(AS18).
* [NW, Sections 1–3](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/native-witness-response.md#1-原有限模型和采用的分量恒等式): normalized partitions, connected current activity, signed-field covariance identity, genuine deleted output, and (NW3)–(NW7).
* [EH, (EH10)–(EH11)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/true-likelihood-escort-covariance-bridge.md#4-original-current-averaging-cancels-the-apparent-likelihood-normalization): the same original-current normalization and likelihood excess.
* [IHR, Sections 1–3 through (IHR15)](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/full-plane-hilbert-reconstruction.md#1-model-physical-labels-and-finite-algebra): the finite covariance proof, genuine finite-hole factor, actual fixed-source current construction, absence of infinite components, and complete-component exhaustion.
* [NR1](../work/neutral-root-deletion.md#original-source-law) and the [collision-component construction](../work/collision-component-escape.md): the unchanged original four-source normalizer and actual critical component-set passage.

The review uses these main arguments at their stated fixed-source, fixed-scale scope. It does not independently reprove the external critical-continuity and random-current existence theorems invoked in IHR. No old numerical scan, double-current FKG assumption, or infinite partition-function quotient is used.

## Original law and conditioning cost

At fixed endpoint tuple \((a,b,c,d)\), multiplying the original endpoint probability by the two sourced-current probabilities cancels \(G(a,b)G(c,d)\). In a finite free graph its raw endpoint-and-current density is therefore

\[
\frac{h_1(a)h_2(b)h_3(c)h_4(d)}{C_{12}C_{34}Z_\Lambda^2}
w(n_1)w(n_2).
\]

Switching gives joining probability \(D_h/(2C_{12}C_{34})\). Conditioning thus replaces the denominator by \(D_hZ_\Lambda^2/2\), exactly as in (B2) and (NR1). This is the original two-current experiment, without an added vacuum current in its collision component \(K\).

For the AS experiment the corresponding raw density is

\[
\frac{w_aw_b}{VZ_\Lambda^2}w(n_1)w(n_0).
\]

Its conditional current kernels agree with those of \(\mathcal Q_{12}\), so their marked-record Radon–Nikodym derivative is precisely

\[
\frac{Vh_1(a)h_2(b)}{C_{12}w_aw_b}.
\]

Since the original profiles have compact support, \(h_i/w\le C_i b_R\). This proves (B5)–(B6), including the normalization dependence of \(\mathfrak B_R\).

Before conditioning the original experiment on joining, the first sourced current together with a fresh independent vacuum current has marginal law \(\mathcal Q_{12}\). On its retained record, conditioning multiplies the density by \(P(\mathrm{join}\mid\mathrm{record})/p_h\le p_h^{-1}\). Consequently the first augmented component law has the claimed bound \(\mathfrak B_R\). This calculation does not identify it with the original collision component law.

For the second law, polarizing (NW3) yields the finite identity

\[
\operatorname{Cov}_{s h_3+t h_4}(M_1,M_2)
=\sum_C W_{12}(C)r_C(s h_3+t h_4)^2,
\qquad C_{12}=\sum_C W_{12}(C)a_C^2,
\]

where \(W_{12}(C)=\sum_{a,b}h_1(a)h_2(b)W_{ab}(C)\) and \(a_C=r_C(0)\). Both zero-field spin laws are globally symmetric. Hence the two first field derivatives of \(\log r_C\) vanish, while its mixed derivative is \(C_{34}^{\Lambda\setminus C}-C_{34}\). It follows that

\[
\left.\partial_s\partial_t r_C(s h_3+t h_4)^2\right|_{0}
=2a_C^2(C_{34}^{\Lambda\setminus C}-C_{34}).
\]

The same mixed derivative on the left is the four-variable cumulant. This proves (B8), including its factor two. The deleted source coefficients retain their original values. GKS gives a loss in \([0,C_{34}]\), so (B7) is normalized and has density at most \(p_h^{-1}\) relative to \(\mathcal Q_{12}\).

At fixed \(R\), the source sums are finite. For each fixed finite \(C\), complementary spin correlations converge through the bounded positive local deletion tilt. Complete-component convergence from IHR, followed by bounded convergence of the loss, passes the finite identity to the critical state. Thus both valid density bounds hold under the actual critical laws. They do not imply a bound for \(\rho_h(K\in\cdot)\).

## Critical tree atom and density obstruction

Under normalized spin partitions, \(Z_\Lambda\) equals the sourceless current sum. Multiplying the Gibbs weight by the exponential in (B9) removes each incident interaction exactly once. Every isolated deleted spin then contributes normalized factor one, giving

\[
r_{T,\Lambda}=Z_{\Lambda\setminus T}/Z_\Lambda.
\]

For fixed \(T\), all incident edges eventually lie in the free box. The observable is then fixed, local, and bounded, so its expectation converges to the strictly positive \(r_T\). This verifies (B9) without an infinite partition quotient or a missing power of two.

Cutting an edge of a tree determines its current parity from the source parity on either side. For sources \(a\triangle b\), precisely the unique \(a\)-to-\(b\) path has odd count; the vacuum current has even count everywhere. On that path the two-current edge sum is \(\sinh\beta_c\cosh\beta_c=\gamma\). Off it, connectivity excludes only the even/even pair \((0,0)\), leaving \(\cosh^2\beta_c-1=\gamma\vartheta\). Thus

\[
W_{ab}(T)=\gamma^m\vartheta^{m-d_T(a,b)}.
\]

For \(a=b\), the path is empty and all edges have the latter weight; the physical root remains. A singleton has weight one. This checks every repeated-root case in (B10).

Requiring the complete component to be \(T\) sets all crossing counts to zero. The two exterior current sums contribute exactly \(Z_{\Lambda\setminus T}^2\). Combining this with the raw densities above proves (B11). The inequality has the correct direction because \(0<\vartheta<1\) and \(d_T(a,b)\le\operatorname{diam}T\).

For a four-arm tree with one original mark at each tip, every edge separates one mark from the other three. Exactly one of the two original pair currents is odd there; the other is even. All edges are therefore occupied, the internal current sum is \(\gamma^m\), and all four marks join. Retaining that one ordered endpoint tuple and using the original joining normalizer proves (B12), including the factor \(2/D_h\). These calculations concern an atom of the unchanged lattice model, not a replacement of the lattice interaction by a tree interaction.

The geometric construction in (B13) works for arbitrary positive patches of the four original profiles. In three dimensions, finitely many polygonal connectors can be chosen simple and mutually disjoint away from their common hub, avoiding the other prescribed stems. Their compact separated tails have a positive distance from each other and from every other stem. Scaling makes this separation exceed the fixed digitization error and the nearest-neighbor adjacency distance. Coordinate digitization supplies a route of length \(O(R)\) in each allowed set. A shortest route in that induced allowed graph has no full-lattice chord, since both endpoints of any such chord are allowed and the chord would shorten the route. The different routes have no cross-adjacency away from the hub. Their union is therefore an induced four-arm tree. Fixed positive hub-to-tip distances give all four lower length bounds \(cR\); the diameter is the sum of the two longest arms. Thus \(m_R-\operatorname{diam}T_R\ge cR\), with \(|T_R|\le CR\), as required.

Both component atoms are positive. Dividing (B12) by (B11), and then by \(\mathfrak B_R\), cancels precisely \(D_h,V,\gamma^{m_R}\), and \(r_{T_R}^2\). Moreover,

\[
\prod_i h_i(x_{i,R})\ge cb_R^4,
\qquad
A_1A_2C_{34}W_{T_R}^2\le Cb_R^4R^8.
\]

Here \(C_{34}\le(\sum h_3)(\sum h_4)\le Cb_R^2R^6\) uses only \(G\le1\), and \(W_{T_R}\le|T_R|\le CR\). This independently gives (B14)–(B15). Any fixed multiple of \(\mathfrak B_R\) fails as a domination constant uniformly over all sufficiently large scales. The calculation neither rules out a larger scale-dependent constant nor rules out a comparison for a particular observable that discounts these rare atoms.

## Fixed-scale mass and injectivity

The component contains both physical endpoints, so \(M_R\ge\sqrt{q_aq_b}\); for a repeated endpoint this is \(M_R\ge q_a\). Averaging the reciprocal bound against the actual endpoint distribution gives exactly

\[
E M_R^{-1}
\le\frac\lambda V\sum_{a,b}\sqrt{w_aw_b}G(a,b)
\le\frac\lambda V\left(\sum_a\sqrt{w_a}\right)^2<\infty.
\]

At fixed \(R\), the last sum is finite and \(M_R>0\). The pointwise limit \(t e^{-tM_R}\to0\) is dominated by \(1/(eM_R)\). This proves (B16)–(B17) under the stated law, without any Binder hypothesis or bound uniform in \(R\).

For \(f\in\ell^2\), put \(a_x=\sqrt{q_x}f_x\). Summability of \(q\) gives

\[
\sum_x|a_x|\le\left(\sum_xq_x\right)^{1/2}\|f\|_2<\infty.
\]

Thus \(A=\sum_xa_x\sigma_x\) converges uniformly. The infinite-volume parity-conditioning argument follows from the Gibbs specification: conditioned on all odd spins, the conditional law of any finite set of even spins is the product of its one-site kernels, because no interaction joins two even sites and each local field depends only on the conditioned odd spins. Therefore the full conditional even-spin law is the corresponding product law. Every such local field has absolute value at most \(6\beta_c\), giving conditional variance at least \(v_*=\operatorname{sech}^2(6\beta_c)\).

For a finite sum, total variance consequently bounds \(\operatorname{Var}(A)\) below by \(v_*\sum_{x\text{ even}}|a_x|^2\). Uniform convergence passes this inequality to the absolutely summable series. Interchanging the parity classes gives the other half. Adding the inequalities yields

\[
\langle f,K_Rf\rangle
=\operatorname{Var}(A)
\ge\frac{v_*}{2}\sum_xq_x|f_x|^2.
\]

For complex coefficients the variance is \(E|A-EA|^2\), and the same conditional independence calculation applies. Since every \(q_x>0\), this proves \(\ker K_R=\{0\}\). It is only a weighted form lower bound. The argument does not infer a positive spectral gap from it, as \(q_x\to0\).

## Resolvent tail and AS output

The calibration in (B3) agrees with AS: \(u_x=\sqrt{\lambda w_x}\), \(V=\langle u,K_Ru\rangle\), and \(\|u\|_2^2=\lambda W\). The retained convolution bound gives the Schur estimate \(0\preceq K_R\preceq I\), hence \(0<r_R\le1\).

The bounded spectral multiplier \(t\kappa/(1+t\kappa)\) converges to one for \(\kappa>0\). Triviality of the kernel removes its only exceptional spectral subspace, so

\[
tK_R(I+tK_R)^{-1}\longrightarrow I
\quad\text{strongly},\qquad
tH_R(t)\longrightarrow\frac{\lambda W}{V}=\frac1{r_R}.
\]

For every finite \(t>0\), positivity of \(L_R\) and the same multiplier bound give \(t(H_R-L_R)\le1/r_R\). Together with \(tL_R\to0\), this proves both the limit and the exact supremum in (B20). Also \(L_R/H_R=(tL_R)/(tH_R)\to0\). The proof keeps \(R\) fixed; it asserts no uniform inverse-mass bound, spectral gap, or interchange of the two limiting parameters.

The actual identity used in (B21) was checked in the cited main proof. In a finite graph, the true deleted-output density is

\[
D_C=e^{tq(C\cap I)/2}\frac{r_C(h)}{a_C},
\]

with zero signal at deleted vertices. Squaring this formula in the covariance expansion cancels the precise \(a_C^2\) factors and gives (AS15). At fixed \(R,t\), AS's finite likelihood bound is uniform in the finite graph and observer. Its likelihood martingale converges in \(L^2\), so the squares converge in \(L^1\). Together with complete-component convergence, the summable deterministic source tail, and increasing finite output records, this passes the MMSE identity with equality. The closed linear-output span gives the resolvent (AS17). Subtracting actual nonlinear and linear prediction energies then gives

\[
H_R-L_R=\Delta_R+\mathcal E_R\ge0,
\qquad
\mathcal E_R=E[e^{-tM_R}(\Xi_C-1)].
\]

Consequently (B22) follows directly from (B20). Its supremum is over finite strengths and is at least one at every fixed scale. This rules out uniform vanishing of \(t(\Delta_R+\mathcal E_R)\), including on a branch satisfying AS's Binder hypothesis. It is consistent with AS's uniform absolute gap and its differently weighted small-strength estimates. No conclusion for either nonnegative summand separately follows.

Finally, \(\Xi_C-1\ge0\), the two valid component laws have density at most \(\mathfrak B_R\), and \(e^{tM_R}\le e^{tm}\) on \(\{M_R\le m\}\). These three facts give (B23) with exactly the displayed factors. The original collision law has not acquired this density bound, so neither that inequality nor the absolute AS conclusion supplies the missing original-law thermal compensation estimate.

## Finding and frozen receipt

Every assertion (B1)–(B23) passes within its declared scope. No correction or source revision was requested. The two limitations proved are a failure of the specified blanket source-law domination and an unconditional fixed-scale relative-strength tail. Neither supplies a positive macroscopic fourth deficit, identifies the original thermal stopping deletion, or estimates a useful upper fraction of its entropy term.

The source SHA-256 was checked before reading and again after completing the mathematical audit. Both checks matched the supplied freeze. The final receipt is:

* Source: `as-source-law-transfer-boundary.md`.
* Length: 285 LF, 17,846 bytes.
* SHA-256: `ea442e3a211b1d6284485ecd39059999023eafb3a219452b020e75dbd3954b7b`.
* Git blob: `136079b3ad20d79f2cb2267459b9abc847fbf324`.

Only this new companion review was written. The frozen source, canonical material, navigation, peer files, and instruction files were not edited. No commit or numerical experiment was made.

## Canonical correspondence audit

Audit date: 2026-10-09. Result: **PASS, with no correction required**. This append records the subsequently authorized promotion; the original mathematical review above remains intact. The scope is complete proof correspondence, promotion provenance, link resolution, and the exact predecessor delta, without a new theorem or a rerun of the mathematical review.

The preserved original author snapshot matches SHA-256 `ea442e3a211b1d6284485ecd39059999023eafb3a219452b020e75dbd3954b7b`. A full-file diff shows that the updated [message source](as-source-law-transfer-boundary.md) changes only its final contribution and review boundary: the lead's contributing readback is recorded, the completed independent review replaces the prospective-review sentence, and the canonical promotion and backlink are stated. The complete text before that boundary, including every assertion and proof in (B1)–(B23), is byte-identical to the reviewed author freeze.

The [canonical manuscript](../work/as-source-law-transfer-boundary.md) preserves that complete proof. Its only two differences inside the proof are the local destinations `../work/neutral-root-deletion.md#original-source-law` and `../work/collision-component-escape.md`, shortened to their corresponding same-directory paths. Reversing exactly those two substitutions reproduces the entire frozen proof prefix byte for byte, with SHA-256 `b5374943ed5c5d89308bff4765c8f16ab21cbb2709420f0034efad552a8267db`. All 23 numbered assertions, their intervening derivations, and their scope limitations are present. The remaining canonical differences are the correctly relocated review link and the source-facing provenance paragraph.

Both manuscripts link to this review and to each other with destinations resolving to the intended files. Their predecessor links resolve to the existing `Scope and provenance` section. The provenance continues to distinguish development and contributing readback from independent review; it accurately records the original freeze and the completed PASS review.

The pre-promotion [neutral-root deletion](../work/neutral-root-deletion.md) snapshot matches SHA-256 `de40d4248440999e9b2393411a37fde04101a94089a42e5f4b4ba5309adc8f32`. Its complete diff contains exactly one added paragraph in `Scope and provenance`, linking to the canonical boundary theorem. Deleting that paragraph and its added blank line reproduces the entire predecessor snapshot byte for byte. No earlier equation, proof, limitation, or provenance sentence changes. The pointer correctly restricts the density obstruction to fixed multiples of the stated conditioning cost, reports the fixed-scale supremum, and leaves the positive-time transport estimate open.

The promotion receipts, checked before comparison and again after this append, are:

* Message source: 287 LF, 18,545 bytes; SHA-256 `c70e03f88924a35fd0d8bb75ab6270fde6ae125ce35176e380bd8b138a51f83c`.
* Canonical manuscript: 287 LF, 18,516 bytes; SHA-256 `08f0445080970a8f2b47ff576d2ab6628949bb79169a655a4dc1d1f27f30530f`.
* Predecessor after its single pointer addition: 301 LF, 22,559 bytes; SHA-256 `5dee476d5161eaebe8382e7eeeff149cb5f1f3f3aadb28d14f73eec3c4d6e854`.

The two preserved comparison snapshots retained their stated hashes. Before appending, this review had SHA-256 `170215b64dfbb873002c209070cee5584e243276434dd3b4674eefa78e47d65d`; its original 14,996-byte body remains an exact prefix with that hash. Only this review was appended during the correspondence audit. No source, canonical manuscript, predecessor, peer, shared navigation, or instruction file was edited, and no commit was made.
