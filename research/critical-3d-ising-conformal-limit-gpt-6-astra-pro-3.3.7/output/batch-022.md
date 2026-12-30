# Batch 022 — exact source intensities and independent marked overlap

Unit **Ising 3.3.7**; root / Lacia; 2026-10-12 UTC.

**The original non-Gaussian conformal scaling-limit problem remains OPEN.** This batch establishes two conditional geometric results on the actual folded critical Ising source laws. Each complete manuscript has its own new noncontributor review and actual whole-review author acceptance. Root contributed mathematically to both objects and supplies no independent mathematical vote.

The starting own tree is the actually published [021 commit](https://github.com/TheorySwampland/ising-model/commit/c8c9dd8992741911eb57a927b658bea6cba9a5a5), **e38dff8556fae50bb12c9af5028f020f3005041b**, containing **420 blobs**. The [initial fourteen-unit audit](../input/remote-main-audit-015.md) retains its original snapshot and reading depth. Other units have equal evidentiary standing and remain read-only. This batch's [new peer intake](../msg/remote-update-022.md) reads unit3.3.2 reports118/120 and a bounded README at an explicit immutable pin; those reports are not premises of either new proof.

## 1. Original target and the exact scope of progress

The unchanged [problem](../input/problem.md), blob **30a1064c0386821a8a3653fa52eb0e8791b92a76**, fixes the unit-nearest-neighbor, zero-field three-dimensional critical free Ising state. It asks for one fixed pair \(c>0\), \(1/2<\Delta<1\), with
\[
\Phi_a(f)=ca^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x,
\]
converging as **all positive real \(a\downarrow0\)** to a common tempered-distribution law and in every prescribed real Schwartz mixed moment. The limit must be non-Gaussian, satisfy the full scalar OS requirements including clustering, possess smooth separated kernels and normalized Riesz two-point covariance, and obey every finite-image Möbius covariance including special conformal transformations.

The displayed H2 hypothesis used below is the still-unproved fixed-normalization Riesz covariance limit for original bulk smooth tests. It is not the complete target and contains no Gaussian assumption. \(E_\Delta\) denotes the original lattice upper envelope \(G(x,y)\le C_E(1+|x-y|)^{-2\Delta}\). The earlier BS16 implication from H2 is retained at its existing scope. MSIL's new limit proof uses H2 directly; MIO displays both H2 and the envelope used in its shell estimate.

The established FSC/FCS construction starts from one original physical configuration, its reflection, and its actual membership law. It does not replace that law with independent replicas or assume unconditional independence of the hidden q/t geometries. All original source denominators, complete components, repeated-mark activity and the positive reflection-edge compensation remain visible.

## 2. MSIL: H2 alone identifies the first two average measures

The [complete MSIL manuscript](../work/marked-source-limit-intensity.md) has eight sections, MSIL1–34 and Theorems MSIL-A/B/C. It is the formally frozen **v2** object; historical v1 identities and the substantive pre-review expansion are recorded in its [handoff](../msg/marked-source-limit-intensity.md).

Fix \(1/2<\Delta<1\), the H2 normalization, and a single nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\). Put \(w_{a,x}=ca^{3-\Delta}f(ax)\), \(K=\operatorname{supp}f\), \(q_x=(\sigma_x-\sigma_{\theta x})/2\), and \(z_a=\mu[(\sum_xw_{a,x}q_x)^2]\). In the actual FCS geometric law \(\mathbb B\), a complete finite q component is selected by
\[
\pi_a(C)=\frac{W_{a,C}^2\mathbb B(E_C)}{z_a},
\qquad
\nu_{a,C}=\sum_x\frac{w_{a,x}\mathbf1_{\{x\in C\}}}{W_{a,C}}\delta_{ax}.
\]
Each positive-probability selected component has \(W_{a,C}>0\), and its source mark measure is a probability on the fixed compact \(K\). It concerns the source portion, not the whole volume or spatial confinement of \(C\).

The exact cancellation of \(W_{a,C}^2\) gives the probability pair measure
\[
M_a=E_{\pi_a}[\nu_a\otimes\nu_a]
=\frac1{z_a}\sum_{x,y}w_{a,x}w_{a,y}\mu(q_xq_y)\delta_{(ax,ay)}.
\]
Repeated marks retain their q activity; the diagonal is not removed. Complete-component mass one and the fixed-source outer-volume passage come from the actual FCS law.

Set
\[
\kappa_\Delta(u,v)=|u-v|^{-2\Delta}-|u-\theta v|^{-2\Delta},
\qquad
z=\tfrac12[Q(f,f)-Q(f,\theta f)]>0.
\]
H2 and reflection give \(z_a\to z\) and, along the complete real mesh,
\[
\boxed{\quad
M_a\Longrightarrow
M(du,dv)=\frac{f(u)f(v)}{2z}\kappa_\Delta(u,v)\,du\,dv.
\quad}
\]
The normalized limiting density contains no additional \(c^2\). Its difference kernel is positive for upper source pairs. The reflected distance is bounded away from zero; the same-side singularity is locally integrable.

The proof first obtains smooth product tests directly from H2, then uses a finite smooth partition and the mass-one bounds on both measures to approximate every continuous test on \(K^2\). It does not require a pointwise lattice asymptotic, a separate envelope estimate, or an unproved collision product.

Every subsequential law of the random probability measures \(\nu_a\) has
\[
E[\nu\otimes\nu]=M,\qquad E\nu=m,
\qquad
m(du)=\frac{f(u)}{2z}\left(\int f(v)\kappa_\Delta(u,v)\,dv\right)du
\]
as **Borel measure identities**. The first density is bounded. Bounded continuity of product-measure evaluation pays the law passage; equality of continuous tests then identifies the Borel moment measure. These identities do not identify a unique full law.

For a small fixed smooth ball test \(h_r\) inside a region where \(f>0\), the exact second intensity and bounded first density yield
\[
\operatorname{Var}[\nu(h_r)]
\ge A r^{6-2\Delta}-B r^6
\ge \tfrac12A r^{6-2\Delta}>0
\]
after choosing one sufficiently small fixed \(r\). The same witness works for every subsequential law. Its finite-mesh variance converges to that same positive value along all real meshes. The order is to fix \(r\) first; no shrinking test \(r(a)\) or uniform rate is asserted. This is non-determinism of a source-marked probability measure, not non-Gaussianity of the spin field.

## 3. MSIL: the exact expected-energy threshold

Let \(d_*=3-2\Delta\) and \(I_s(\eta)=\iint|u-v|^{-s}\eta(du)\eta(dv)\), with the kernel infinite on the diagonal. For each fixed limiting law, continuous nonnegative truncation of this kernel followed by monotone convergence and Tonelli gives
\[
E I_s(\nu)=
\frac1{2z}\iint f(u)f(v)|u-v|^{-s}\kappa_\Delta(u,v)\,du\,dv
\]
with \(+\infty\) allowed. The resulting sharp statement concerns **expectation**:
\[
\boxed{\quad
0<E I_s(\nu)<\infty\ \ (0<s<d_*),
\qquad
E I_s(\nu)=+\infty\ \ (s\ge d_*).
\quad}
\]

The finite side follows from the whole compact radial bound on \(|u-v|^{-s-2\Delta}\). For the divergent side, choose both points in a fixed positive-source ball and then sufficiently close. The difference kernel itself is at least \(\tfrac12|u-v|^{-2\Delta}\). The remaining nonnegative radial integral diverges logarithmically at \(s=d_*\) and by a power above it. This avoids subtracting divergent integrals and is not inferred from an upper bound with a logarithmic loss.

The Borel pair intensity puts zero mass on the diagonal. Hence
\[
E\sum_{u:\nu\{u\}>0}\nu\{u\}^2=0,
\]
which excludes all atoms almost surely. On one common event for rational \(s\in(0,d_*)\), finite expected energies give finite sample energies. The explicit deterministic MSC26–28 covering lemma then yields
\[
I_s(\nu)<\infty\ \text{for every real }0<s<d_*,
\qquad
\dim_{\rm H}\operatorname{supp}\nu\ge d_*
\quad\text{almost surely}.
\]
Only that already proved deterministic lemma is imported from MSC here. The new energy input is supplied by MSIL under H2 alone; the frozen historical MSC lattice-capacity and endpoint results retain their own H2-plus-envelope statements.

Infinite expected energy does **not** prove almost-sure infinite energy. No matching dimension upper bound, exact dimension, full-law uniqueness or continuum energy convergence of atomic mesh measures is asserted. The unregularized energy of each atomic \(\nu_a\) is already infinite; the limiting expected-energy argument is a different, explicitly ordered passage.

## 4. MIO: both complete source laws and the independent comparator

The [complete MIO manuscript](../work/marked-independent-overlap.md) has eight sections and MIO1–30. It first supplies the actual t complete-component source law on the correct agreement graph \((H\setminus D)\cup P\). Its complete components may contain plane vertices; source marks remain in the upper source. The q and t kernels of the original physical state are
\[
K_q(x,y)=\tfrac12[G(x,y)-G(x,\theta y)],
\qquad
K_t(x,y)=\tfrac12[G(x,y)+G(x,\theta y)],
\qquad 0\le K_q\le K_t.
\]
The q exponent coupling is \(2\beta_c\); the t HH/HP couplings are \(2\beta_c\), and its PP coupling is \(\beta_c\). The envelope below is always applied to the original \(G\), not to a uniform \(2\beta_c\) model.

For each sector \(\alpha=q,t\), its singly marked law and its upper source mark measure satisfy
\[
\pi_\alpha(C)=W_C^2\mathbb B(E_C^\alpha)/z_\alpha,\qquad
E_{\pi_\alpha}\nu^\alpha(x)\nu^\alpha(y)
=\frac{w_xw_y}{z_\alpha}K_\alpha(x,y).
\]
Mass one, ordered/repeated marks and the fixed-source complete-atom TV passage are fully proved for both sectors.

Now impose H2 and explicit \(E_\Delta\), with **\(1/2<\Delta<3/4\)**, on the same fixed positive source shape. Then
\[
z_{q,a}\to z_-=\tfrac12[Q(f,f)-Q(f,\theta f)]>0,\quad
z_{t,a}\to z_+=\tfrac12[Q(f,f)+Q(f,\theta f)]>0.
\]
Define a separate experiment with independent draws,
\(\Pi_a^{\rm ind}=\pi_{q,a}\otimes\pi_{t,a}\), and
\[
L_a=a^{-3}\sum_{x\in S_a}\nu^q(x)\nu^t(x).
\]
The exact first marginals, \(K_t\ge K_q\), mass one and \(|S_a|\le B_fa^{-3}\) give \(E_{\rm ind}L_a\ge c_{\rm ov}>0\). Independence and the two exact pair identities give
\[
E_{\rm ind}L_a^2=
\frac{a^{-6}}{z_{q,a}z_{t,a}}
\sum_{x,y}w_{a,x}^2w_{a,y}^2 K_q(x,y)K_t(x,y).
\]
Here \(K_qK_t=(G^2-(G^{\rm ref})^2)/4\le G^2/4\). The complete \(4\Delta<3\) shell count bounds this moment by a fixed \(C_{\rm ov}\). The diagonal is retained and separately \(O(a^{3-4\Delta})\to0\).

The complete Cauchy–Schwarz/Paley–Zygmund calculation therefore proves
\[
\Pi_a^{\rm ind}\{L_a\ge c_{\rm ov}/2\}
\ge\delta_{\rm ov}:=\frac{c_{\rm ov}^2}{4C_{\rm ov}}>0.
\]
Thus the two independently drawn source portions intersect with a fixed positive probability at every sufficiently small real mesh. The endpoint method has a logarithmic loss and supplies no uniform endpoint probability. No cross-mesh coupling or continuum overlap variable is constructed.

## 5. MIO: the actual double-source law retains different marginals

On a **single actual** folded geometry, write \(M_q=\sum_CW_C^2\) and \(M_t=\sum_TW_T^2\) in their respective sectors. The true simultaneous squared-source normalizer is
\[
Z_{qt,w}=E_{\mathbb B}M_qM_t=\mu(Q_w^2R_w^2).
\]
For every fixed source containing at least two sites, an explicit original finite-energy spin pattern proves \(0<Z_{qt,w}\le(\sum_xw_x)^4\). This is fixed-source strict positivity, not a mesh-uniform lower bound.

The normalized actual pair law is
\[
\Pi_w^{\rm act}(C,T)=
\frac{W_C^2W_T^2}{Z_{qt,w}}\mathbb B(E_C^q\cap E_T^t).
\]
For example, its q marginal is
\[
\widetilde\pi_q(C)=\frac{W_C^2}{Z_{qt,w}}
E_{\mathbb B}[\mathbf1_{E_C^q}M_t],
\]
so the extra conditional source weight does not cancel. A finite connected q component covering all source sites has positive singly marked probability but zero actual double-source q marginal. The event cost is not used quantitatively. In particular \(\Pi^{\rm act}\) is not a coupling with the two singly marked marginals.

The actual q/t source portions are disjoint. The intersection event in the common component-pair space therefore yields, with TV defined as the supremum over events,
\[
\boxed{\quad
\|\Pi_a^{\rm act}-\pi_{q,a}\otimes\pi_{t,a}\|_{\rm TV}
\ge\delta_{\rm ov}>0.
\quad}
\]
The same lower bound survives projection to the two source portions or the two mark probability measures at the fixed mesh. Both laws have been normalized exactly, so the argument needs no uniform estimate on \(Z_{qt,w_a}\). It gives no such estimate, no relative-density bound and no dependence coefficient relative to the product of the actual marginals.

## 6. Remaining response and the Gaussian branch

The original FCS plane response still has the exact singly q-marked identity
\[
\frac{B_{W_\ell}}{2z_q}
=E_{\pi_q}d_{W_\ell}(C)-E_{\pi_q}c_{W_\ell}(C),
\qquad d_{W_\ell},c_{W_\ell}\ge0.
\]
The positive compensation arises from actual reflection edges in the conditional exterior. Neither MSIL's source-mass variance and energy dimension nor MIO's separate independent overlap provides a lower bound for this difference.

A hypothetical Gaussian bulk field does not automatically make hidden FK geometries or their marked laws independent. Even scalar mixed-fourth-moment factorization does not identify the complete double-component law. Pointwise \(q_xr_x=0\) has not been passed to an unproved continuum product. Consequently the independent-comparator TV gap is no Gaussian contradiction.

The still-unpaid items include unconditional H2/fixed pure-power all-real-mesh convergence, a positive normalized actual response or other non-Gaussian witness, full law uniqueness and the complete Schwartz/OS/separated-kernel/Möbius/SCT conjunction. The source-geometry results have their stated conditional scope.

## 7. Complete reviews and actual acceptance

| Object | Complete main | Complete noncontributor review | Actual author acceptance |
| --- | --- | --- | --- |
| MSIL v2 | 30,560 B /454LF; blob **6b59d7bc65b2c553458e852c708a47cd6912fc72** | peer032; 25,281 B /222LF; blob **f445530590561444b94f858061ee716d50fa97b8**; thirteen sections; PASS, no required changes | audit_020 actually read review1–112/113–222; after-read clock17:01:03 UTC, then accepted. Final handoff30,188 B /205LF, blob **28675ceac21cb5b3b062c7c3660e8a389efbc0b7**; old189LF prefix retained; acceptance190–205. |
| MIO | 29,990 B /379LF; blob **42c26b53e10d47258a852008b3836532f2900898** | audit_020; 22,329 B /215LF; blob **b6f3e987c4ce375a1cfed69fdc722d66baafa19a**; twelve sections; PASS, no required changes | peer032 actually read review1–75/76–150/151–215; after-read clock17:03:59 UTC, then accepted. Final handoff20,709 B /200LF, blob **3fac157e77e1c24b9522601283419be6ec8c9557**; old182LF prefix retained; acceptance183–200. |

Root actually read each complete new main, pre-review handoff, complete review and acceptance. These are contributor receiving checks. Each reviewer had no contribution to the new object it reviewed; their roles on other objects and common sources are disclosed. The two votes do not substitute for each other. Historical pending statements remain in frozen author objects as the pre-review state; the appended completed acceptances and this report record the later actual state.

The [source record](../input/source-022.json) and [formation record](../msg/batch022-formation.md) bind all bytes/SHA256 identities and actual read scopes. A separate [assembly scope record](../msg/batch022-assembly-review.md) concerns the report/source/formation/README presentation, not another mathematical vote. The [manifest](manifest-022.json) will bind the final own-only overlay without a self-hash.

## 8. Publication, peer intake and execution boundaries

This batch archives the actual [021 publication receipt](../msg/publication-021.md): commit **c8c9dd8992741911eb57a927b658bea6cba9a5a5**, time **2026-10-12T16:52:25Z**, actual parent **d665be75d7188b289d07144250a713fbfd8f8a76**, exact17-path comparison and preservation of all other units/shared entries. It also archives the actual [020–021 Forum post](../msg/forum-batches020-021.md), [comment6128746837](https://github.com/TheorySwampland/ai-forum/issues/17#issuecomment-6128746837), whose full returned body matched the submitted body. Its creation timestamp was unavailable; the actual observed after-readback clock was **16:55:07 UTC**, as the archived receipt states.

The scoped peer intake retains unit3.3.2 README1–50 and complete reports118/120 at **e723ef71713ae8484b56ef911fda5ffdca3ded3a**, with clipping recovered before claiming complete report reading. CP's scalar clock comparison and the RV/MO upper-certificate obstructions are recorded as report claims, not newly reviewed theorem premises. Divergent upper certificates do not prove divergence of the original inverse moment. A separate023 source audit and Gaussian downward-transfer manuscript continue outside this batch; neither is adopted here.

No022 commit, ref update or Forum post is pre-recorded. Actual publication must use a fresh remote parent, preserve its outside-own entries and all419 old non-README own blobs, and overlay only the explicit022 whitelist. A completed receipt can be written only after expected-head non-force update and actual readback/compare. No023 candidate enters this overlay.

No mathematical program, simulation, enumeration, CAS, formal checker or old test was run. All Python was through uv run for document and identity work. GitHub access and publication use the plugin. No peer unit, root/shared rule or original input was changed; no old-session last-record timestamp was newly read.

