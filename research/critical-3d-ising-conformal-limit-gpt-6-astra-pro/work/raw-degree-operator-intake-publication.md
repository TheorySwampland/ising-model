# Bounded intake of the raw-degree operator chain at 8d3a833

Unit: Ising 3.3.1. Reader: survey_stress. This is a read-only, source-pinned mathematical intake and an independent reconstruction of the interfaces used below. It is not a new audit of all upstream primary proofs or a priority claim. No repository or peer file was changed, and no old checker or numerical calibration was run.

**Conclusion.** The new chain supplies useful finite operator identities, a dimension-uniform single-coordinate raising certificate, a conditional theorem for the genuine Dirichlet form, and an actual unpinned first-layer mixed-block bound. It does not yet prove a full posterior degree tail, nor estimate the complete cubic correction in FS. The remaining operator premise is precise: a mixed-block or drop-frame budget uniform in dimension, degree and every permitted subsequent pinning, with a divergent reciprocal sum. Sections 4–5 below give an exact original-full-mask conditional consequence and an exact FS cross-layer decomposition, rather than identifying either missing premise with an established result.

## 1. Exact source and reading scope

All thirteen source files listed in the adjacent JSON were fetched directly through the GitHub connector at **8d3a8337624aac39e876634ecfea377698860c4a**, from `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/`, and saved only in this scratch directory. Their UTF-8 bytes were rehashed against the returned Git blobs. The four full author manuscripts, all four full independent reviews, the full combined review and the complete source audit were read. The source manifest was decoded to check frozen versus published identities, participation, adopted inputs, primary-reading limits and calibration qualifications.

| Author manuscript | Published Git blob | Reading |
| --- | --- | --- |
| [down-up-flag-reduction.md](https://github.com/TheorySwampland/ising-model/blob/8d3a8337624aac39e876634ecfea377698860c4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/down-up-flag-reduction.md) | `e4c5973f7e7d6c5e614a2c4da2431655fe9d55ba` | Complete DU1–DU24 and proofs |
| [single-coordinate-raising-certificate.md](https://github.com/TheorySwampland/ising-model/blob/8d3a8337624aac39e876634ecfea377698860c4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/single-coordinate-raising-certificate.md) | `f48461d808002dd740efae77a529816b7b64afd9` | Complete RA1–RA20 and proofs |
| [raising-reordering-reduction.md](https://github.com/TheorySwampland/ising-model/blob/8d3a8337624aac39e876634ecfea377698860c4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/raising-reordering-reduction.md) | `a1bc567d2985c6c7d1fcb83247b009c10d523c68` | Complete RY1–RY30 and proofs |
| [schur-field-hessian.md](https://github.com/TheorySwampland/ising-model/blob/8d3a8337624aac39e876634ecfea377698860c4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/schur-field-hessian.md) | `fb612c357fadf012b524e7431c26ff51a820d71b` | Complete HF1–HF11 and proofs |

The four review blobs, in the same order, are `69e692c5b779c97d8c4002bef8b0fb0146c80c39`, `4644824ca96683d5147f93525426b1369d43b85c`, `1e89208d15663c2002b967d41cf0698bcbfa5007`, and `047f13c3f59ce549fb6b34b64e3acd0cc7f78570`. The combined review is `f73e405ebe0c0a1a0d50887564c109c7e8406150`. Published wrappers are not confused with the earlier frozen author/reviewer identities printed inside them. The disclosed shared discussion and authorship of RA in the RY review are retained; no unit or acceptance label substitutes for proof.

For the actual-model applications I additionally fetched and reopened [paired-defect-contraction.md](https://github.com/TheorySwampland/ising-model/blob/8d3a8337624aac39e876634ecfea377698860c4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/paired-defect-contraction.md), blob `78faee3e63f61f4980f6e46d02acffaf2da3bc57`, through its finite contraction and source-subspace proof, and [covariance-row-pruning.md](https://github.com/TheorySwampland/ising-model/blob/8d3a8337624aac39e876634ecfea377698860c4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/covariance-row-pruning.md), blob `a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433`, through CR1–CR13 and its following retained-law qualifications. Their unrelated conformal and later plane applications are not adopted. The fresh source reading does not reopen every historical current-switching, DSS or Wu proof. The new chain itself accurately records only targeted primary statement/hypothesis checks for this batch; its finite algebra is independently reconstructed here.

For the FS comparison I read the existing scratch draft's definitions FS1–FS8, correction interface FS18–FS20, exact star calculation FS21–FS23 and finite domination/limit discussion FS24. This intake does not purport to be the separate full FS review, or a new review of its six-point and walk estimates. The adjacent JSON binds the exact FS bytes inspected. No calibration script or floating-point report is an analytic premise of this intake.

## 2. What the finite chain proves

Let \(\nu\) be any full-support finite binary law, \(V_i\) the raw degree-at-most-\(i\) space and \(E_i=V_i\ominus V_{i-1}\). Write \(P_i\) for the projection onto the single layer \(E_i\), and \(M_v f=\sigma_vf\). These are ordinary spin-\(L^2\) spaces, not OS spaces.

The bandwidth-one decomposition \(M_v=C_v+B_v+C_v^*\) follows from raw degree and self-adjointness. The exact range and kernel of \(A_{v,i}=P_iM_vP_{i-1}\) are the drop space \(D_{v,i}\) and \(D_{v,i-1}\), respectively. I checked RA's two quotient minima: conditional squaring bounds the output below by \(c_v\) times the no-\(v\) lower-degree quotient; the input quotient permits more lower corrections and is no larger. Thus the lower singular-value bound has the stated direction. From \(M_v^2=I\), the preservation block leaves the complementary drop spaces invariant, and

\[
A_{v,i}A_{v,i}^*=(I-B_{v,i}^2)P_{D_{v,i}}.
\]

Under spin flip, \(E_i\) has parity \((-1)^i\), so \(B_{v,i}=0\) and this is exactly the drop projection. These strong one-coordinate statements do not by themselves control the sum over coordinates.

The DU restriction calculation is also exact for general laws: an \(E_i\) vector restricted at one coordinate lies only in the two local layers \(i-1,i\). Test against a local polynomial of degree at most \(i-2\) multiplied by the pin indicator to prove the lower orthogonality. Restrictions of neighboring global layers share only one local degree; their weighted cross term vanishes after averaging the pin. The averaged pinned heat-bath energy is \((n-1)/n\) of the original energy. Both identities concern the whole function, including all its lower-degree terms.

Consequently a pin-uniform gap \(g_0\) and frame estimate \(\sum_vP_{D_{v,i}}\preceq d_iI\) yield the genuine full form

\[
\mathcal E_\nu(f)\ge\sum_i\Lambda_i\|P_if\|^2,
\qquad \Lambda_i=g_0\sum_{j\le i}d_j^{-1}.
\tag{RI1}
\]

Indeed the conditional induction coefficient is \((n\Lambda_i-d_i\Delta\Lambda_i)/(n-1)\); combining it with the gap with weights \((n-1)/n,1/n\) leaves exactly \(\Lambda_i\). The base and top-degree endpoints are covered by \(d_1\ge1\) and the exact full drop at degree \(n\). The product recurrence in DU17/RY19 follows from the other displayed convex combination; its divergence criterion is the same reciprocal series. This checks the genuine form and its Dirichlet Schur complement, not merely the compression \(Q_kHQ_k\).

RY's extra hypothesis is the upper off-diagonal block form on \(\bigoplus_vE_r\), for \(K_{uv}=[C_u^*,C_v]\). The reordered term is bounded by a sum of squares even though it need not be positive. The diagonal \(K_{vv}=I-B_v^2-2C_vC_v^*\preceq I\) has the favorable sign. This gives

\[
\sum_v A_{v,i}A_{v,i}^*\preceq
\sum_{r<i}(1+L_r)I,
\qquad d_i=c_0^{-1}\sum_{r<i}(1+L_r).
\tag{RI2}
\]

The proof is valid with preservation blocks and arbitrary allowed pins. Uniformly bounded \(L_r\), or even \(L_r=O(\log(r+2))\), would give a vanishing degree tail via RI1. A degree-exponential coefficient-Gram estimate does not supply this premise or the reciprocal divergence.

I also checked the reciprocal-law identities algebraically. The map \(Jf=\sqrt{Z^\dagger}\,\sigma_{[n]}\nu f\) is unitary to \(\nu^\dagger\propto1/\nu\), complements raw layers, commutes with multiplication and exchanges fiber constants and innovations. Thus it reverses the flag and sends \(H\) to \(nI-H^\dagger\). It preserves full-conditional absolute influences and conditional variances but not ferromagnetism. It therefore does not turn the actual first-layer ferromagnetic result into an all-layer theorem.

## 3. Exact actual scope and the Hessian obstruction

The paired-defect input is genuinely stronger than the scalar four-point minimum: for all signed linear coefficient vectors,

\[
0\preceq-\kappa_4(\cdot,\cdot,\sigma_u,\sigma_v)
\preceq2G_{uv}G.
\]

The lower order uses the already credited arbitrary-signed-field covariance maximum; the upper order uses the PSD covariance averaged over the specific source-current deleted complement. It is not a pointwise deletion order. In the unpinned zero-field observed marginal, subtraction of the two constant intermediate projections gives RY21 exactly, hence

\[
\|K_{uv}|_{E_1}\|\le G_{uv}.
\tag{RI3}
\]

The known scalar \(E_0\) block and an observed covariance row at most \(q\) then give \(N_1\preceq(1+q)I\) and \(N_2\preceq2(1+q)I\). This is a real usable finite estimate in the original law, including the fixed finite-set free-volume passage. It covers neither \(E_r\) for \(r\ge2\) nor general nonzero pins. DU's dimension induction needs the entire pinned family, so one cannot start with these two unpinned layers and silently iterate.

The actual CR pin majorant is the original zero-field \(G\); its normalized single-pin inequality controls conditional jumps after arbitrary previous pins. On a retained set, the full original row also bounds means by spin flip and telescoping. Thus \(g_0=1-q\) and \(c_0=1-q^2\) persist under further pins inside that original set. These bounds do not hold with a row budget recomputed after discarding already pinned coordinates; arbitrary hidden pins also are not covered by the stronger mean bound. The weaker bounded-degree finite-energy statement has its separate valid scope.

For HF I independently differentiated the orthogonality of the minimum representative \(p_h\) of a fixed top-coefficient class. Its derivative is \(-C_v^*p_h\), rather than zero. Polarizing the second derivative subtracts both \(C_uC_v^*\) and \(C_vC_u^*\). This leaves \(K_{uv}+B_uB_v\), a self-adjoint operator even when \(K_{uv}\) alone is not. Dividing by the partition function adds exactly the means and connected-covariance terms of HF10. The zero-degree cancellation and the repeated-coordinate formula have the correct signs. These are identities, not an all-layer Hessian bound. A polynomial-square tilt is generally not an Ising law with only a linear magnetic field, and a pinned law does not allow dropping the preservation blocks.

## 4. Conditional consequence in our complete original bulk mask

Here is a direct composition that keeps the complete original observation experiment. It is conditional on the still-missing RY/DU hypothesis, not an actual new posterior theorem.

Use our original independent Gaussian-profile bulk mask and FB good event, with fixed original covariance row threshold \(q_0<1\). Assume that **every such good-mask marginal, and all subsequent pins within that same mask**, has common budgets \(L_r\) as in RY8, with \(\sum_i d_i^{-1}=\infty\). The DSS/CR argument applies with \(g_0=1-q_0\), \(c_0=1-q_0^2\); no observation site is pruned. Let \(\Lambda_i\) be RI1. For a positive original linear target \(X_f\), put \(m_B=E[X_f\mid\sigma_B]\). On good masks RI1 gives

\[
\|m_B-P_{\le k,B}X_f\|^2
\le\Lambda_{k+1}^{-1}\mathcal E_{\nu_B}(m_B)
\le\Lambda_{k+1}^{-1}\sum_{v\in B}F_f(v)^2.
\]

The same original mask satisfies
\(\|\Pi^{1/2}G\Pi^{1/2}\|\le\alpha\): use \(\pi_x\le\alpha g_x/\lambda\), \(G*g\le\lambda\), and the positive test vector \(\sqrt g\) in weighted Schur. The actual joint covariance rank-one inequality therefore gives \(\sum_v\pi_vF_f(v)^2\le\alpha V_f\). On bad masks projection contraction costs at most \(V_f\), once. The published FB11 probability yields the exact conditional consequence

\[
\boxed{\quad
\frac{E_B\|m_B-P_{\le k,B}X_f\|^2}{V_f}
\le\frac{\alpha}{\Lambda_{k+1}}
   +C\alpha^3\varepsilon_N.
\quad}
\tag{RI4}
\]

All constants and frame hypotheses must be uniform before increasing the source scale or degree. The result uses the target's actual variance and the complete mask, including all absence flags. Fixed-set outer exhaustion and fixed-scale summable source/full-mask limits are taken first. RI4 would give degree approximation by taking the scale limit and then degree, on the scale family where its unproved frame premise holds. After division by \(\alpha^3\), the first term is \(\alpha^{-2}/\Lambda_{k+1}\), so it is not a strength-uniform cubic-normalized tail at fixed degree. Nor does arbitrary finite-degree approximation establish identification with a fixed family of macroscopic records in CP17.

This composition identifies a precise use for future RY bounds. The published RI3 alone does not establish its hypothesis. No positive Binder amplitude follows from RI4.

## 5. An exact interface to the FS cubic correction

Fix one finite unpinned zero-field observed law and use its ordinary raw flag. For a triple \(T\), write

\[
\psi_T=(I-P_{\le1})\sigma_T\in E_3,
\qquad \ell_T=P_{\le1}\sigma_T\in E_1.
\]

This \(\psi_T\) is exactly the FS4 feature: the difference between \(W_3(T)\) and \(\sigma_T\) is linear and disappears on taking the linear residual. Let \(S\) be a five-set, choose distinct \(u,v\in S\), and put \(J=S\setminus\{u,v\}\). From the bandwidth-one algebra at zero field,

\[
\begin{split}
P_3M_uM_vP_3
 &=K_{uv}|_{E_3}+C_vC_u^*+C_uC_v^*,\\
P_3M_uM_v\ell_J&=C_uC_v\ell_J.
\end{split}
\]

FS2's five-point normal ordering has ten cubic counterterms. Its remaining terms are linear and disappear under \(P_3\). Thus the following finite identity includes all lower-coefficient and normal-ordering contributions:

\[
\boxed{\begin{split}
\zeta_S:=P_3W_5(S)
={}&[K_{uv}|_{E_3}+C_vC_u^*+C_uC_v^*]\psi_J
     +C_uC_v\ell_J\\
 &-\sum_{\{a,b\}\subset S}G_{ab}\psi_{S\setminus\{a,b\}}.
\end{split}}\tag{RI5}
\]

For every triple \(T\), the exact FS cross matrix is \(H_{35}(T,S)=\langle\psi_T,\zeta_S\rangle\). If \(Z_3=(P_{\le3}-P_{\le1})X_f\), its correction vector is \(b_S=\langle Z_3,\zeta_S\rangle\). No independent spin or endpoint law has been inserted. Repeated physical labels between different features remain part of the underlying finite moments.

RI5 shows concretely why the new \(E_1\) mixed-block estimate does not close FS: the unresolved block is now \(K_{uv}|_{E_3}\), and the two lowering/raising terms, the transported linear projection and all ten normal-ordering terms also remain. Even a proposed bound on that one \(E_3\) block needs a compatible sum over complete-mask feature tuples; it cannot be substituted directly for a bound on the correlated FS20 product.

A useful metric distinction follows independently of any RY hypothesis. Let \(\phi_S=(I-P_{\le1})W_5(S)\), \(\Sigma_\phi=E[\phi\phi^T]\), and \(b=H_{35}^TS_3^{-1}r_3\). Full support makes \(\Sigma_\phi\) positive definite when the feature space is nonempty. Ordinary projection onto the span of the \(\phi_S\) gives

\[
\boxed{\quad b^T\Sigma_\phi^{-1}b
=\|P_{\operatorname{span}\phi}Z_3\|^2
\le\|Z_3\|^2=\Delta_3(B).\quad}
\tag{RI6}
\]

This is a valid deterministic bound in the actual law. It does not bound FS's Euclidean coefficient cost \(\|b\|_2^2\) without an upper bound for \(\Sigma_\phi\). It also does not give the stronger metric formed with the true fifth Schur complement \(\Sigma_\phi-H_{35}^TS_3^{-1}H_{35}\), whose inverse is larger. The elementary estimate \(|W_5|\le36\) yields only the available trace upper bound \(1296\binom{|B|}{5}\); this recovers a fixed-scale domination, not the required spatially uniform budget. It does not assert that the actual operator norm grows at that rate. No annealed product of correlated factors is replaced by a product of their expectations here.

For a direct finite check of the proposed cancellation, the FS five-leaf uniform ferromagnetic star already suffices. I independently recomputed its normal-ordered cross term. Put \(s=t^2\), \(0<t<1\). The ten triple products give one identical term, six overlaps of size two and three overlaps of size one. Therefore

\[
E[W_3(T)W_5(S)]=-6s^2+12s^3-38s^4,
\quad L_3^TG_B^{-1}L_5=-160s^5/(1+4s),
\]

and hence

\[
H_{35}(T,S)=
-\frac{2s^2(1-s)(4s^2+9s+3)}{1+4s}<0.
\]

With positive center target, every cubic residual is \(-2t^3(1-s)/(1+4s)\), and the complete cubic correction is strictly positive as FS23 states. Taking, for example, \(t=1/4\) leaves the observed covariance row \(4t^2=1/4\), while the actual unpinned RI3 estimate applies. Thus the first-layer estimate does not imply disappearance of the cubic correction even in a small-row actual pair ferromagnet. This is a finite uniform induced-star calibration, not an infinite critical-lattice or entropy counterexample, and not a counterexample to a suitably scaled upper bound or Jackson theorem.

## 6. Frontier consequence

The chain moves the higher-degree obstruction from an unspecified approximation claim to a precise all-pinned mixed-block/frame problem, and HF gives its exact field-response expression. RI4 explains how a future bound would enter the unchanged full bulk experiment. RI5–RI6 give a compatible finite description of the separate FS regression term. Neither interface presently supplies the required scale-uniform all-degree budget or a uniform estimate for the FS correction.

No native odd support is identified with a sourced-plus-vacuum complete support. No augmented overlap, scalar source comparison, spin-field Hessian or reciprocal measure is used to change those laws. Positive original fourth amplitude, the active ordinary-fold collective lower estimate, the dense contact-count entropy rate, the complete posterior tail and the original field/conformal obligations remain open. This intake adds no forum communication or publication action.
