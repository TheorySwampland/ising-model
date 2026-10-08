# A predictable vacuum-seed cost without component overcount

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. New contribution by branch_energy_audit, following root's request to examine redundancy in the stopping-core scalar cost. Root contributed the global first-moment uniform-integrability and countable-atom Fatou passage adopted in Section 5. The unchanged original CK conditional kernel is the input. The [complete non-author review](review-predictable-vacuum-seed-cost.md), [source index](../input/batch42-source-index.json) and [checks guide](../checks/README.md) record the separate reconstruction, source roles and publication checks. CK and CO are unchanged, and the original critical problem remains open.

Sequentially revealing complete residual vacuum components gives an explicit predictable cost \(\mathcal A\) with the EXACT first moment of the true mass \(M\), and with
\[
 {\mathbb E}(M-\mathcal A)^2\le2\Lambda\,{\mathbb E}M.
 \tag{VC1}
\]
The cost counts each newly discovered component only once. At criticality the known bounds \(\Lambda\le C_f\chi_R\), \({\mathbb E}M\le C_f\chi_R\) control this difference in \(L^2\) at the susceptibility scale. Consequently its second-moment budget is equivalent to the true conditional mass budget, rather than merely a sufficient union-bound budget. Neither budget is proved. A further exponential estimate shows that \(\mathcal A\) cannot substantially overestimate the realized mass. This gives a calibrated explicit replacement for the redundant seed sum, not a new lower mass quantile, native component theorem or collision-amplitude lower bound.

## 1. Deterministic finite graph and a complete-component filtration

Let \(H=(V,E)\) be any finite loopless free ferromagnetic graph with finite couplings and zero field. Let \(G_H\) be its original spin covariance matrix. Fix a nonnegative observer \(g\) and a deterministic set \(T\) of distinct geometric seed vertices. Sample two independent original vacuum currents on \(H\). Set
\[
 \begin{gathered}
 M_T=\sum_zg_z{\bf1}_{\{C_z\cap T\ne\varnothing\}},\qquad
 \Lambda=\|\operatorname{diag}(\sqrt g)G_H\operatorname{diag}(\sqrt g)\|,\\
 B_g^D(t)=\sum_{z\in V(D)}g_zG_D(t,z)^2,\qquad
 S_T=\sum_{t\in T}B_g^H(t).
 \end{gathered}
 \tag{VC2}
\]
Every component includes its physical root even if isolated. The observer is restricted to the indicated remaining graph in \(B_g^D\); no field is induced by a deleted vertex.

List \(T=\{t_1,\ldots,t_k\}\) in a fixed deterministic order. Let \(C^{(0)}=\varnothing\), and let \(\mathcal F_0\) contain this list. At step \(i\), all components previously revealed have union \(C^{(i-1)}\). If \(t_i\) already belongs to this union, set \(X_i=m_i=0\) and reveal nothing. Otherwise set
\[
 D_i=H[V\setminus C^{(i-1)}],\quad
 m_i=B_g^{D_i}(t_i),
\]
and reveal the COMPLETE component of \(t_i\) in the residual positive support, including its internal current record and zero crossing currents. Call its vertex set \(C_i\), put \(X_i=\sum_{z\in C_i}g_z\), and adjoin \(C_i\) to the revealed union. Let \(\mathcal F_i\) be the resulting filtration. On a skipped step take \(C_i=\varnothing\).

The law after a complete component record is revealed factors exactly. Every crossing count is zero in both currents; product current weights leave two fresh independent original vacuum currents on \(D_i\). Conditioning on the finite history of disjoint complete component records preserves this factorization by induction. No conditional FKG, independent approximation, or current-event monotonicity is involved. Summing internal count records gives the same residual law if one retains only the complete component vertex sets and their zero crossing counts.

The drift \(m_i\) is \(\mathcal F_{i-1}\)-measurable. Singleton switching on the fixed residual graph yields
\[
 {\mathbb E}[X_i\mid\mathcal F_{i-1}]=m_i,\qquad
 M_T=\sum_{i=1}^kX_i,\qquad
 \mathcal A_T:=\sum_{i=1}^k m_i.
 \tag{VC3}
\]
No component is counted twice; a later seed in an earlier component is skipped. The known seed set is retained exactly, and this exploration does not select a new seed law.

## 2. Single-component bound and the exact martingale identity

For two original vacuum currents on any fixed finite graph \(D\), the credited three-point/two-visit bound is
\[
 \mathbb P_D^{00}(t,z,w\text{ in one component})
 \le2G_D(t,z)G_D(t,w)G_D(z,w).
\]
This includes repeated observer labels, using the exact singleton value on the diagonal. It is reconstructed from HP's two-observer hitting/prediction identity in CK16--CK17. Applying it to the mass of ONE root component gives
\[
 {\mathbb E}_D^{00}\left(\sum_{z\in C_t}g_z\right)^2
 \le2\Lambda_g(D)B_g^D(t),
 \qquad
 \Lambda_g(D)=\|\operatorname{diag}(\sqrt{g|_D})G_D
                   \operatorname{diag}(\sqrt{g|_D})\|.
 \tag{VC4}
\]
Indeed the left side is at most twice the quadratic form of the weighted covariance matrix at vector \(\sqrt{g_z}G_D(t,z)\). There is no different-component term for a single root.

Ordinary GKS under vertex deletion, with zero extension to \(V(H)\), and nonnegativity of the weighted matrix imply \(\Lambda_g(D_i)\le\Lambda\). For example, the top Rayleigh vector can be chosen nonnegative, and its quadratic form only increases when correlations and the vertex set are restored. The Gram argument in CK20 also gives \(B_g^{D_i}(t_i)\le\Lambda_g(D_i)\). Consequently, on every step,
\[
 0\le m_i\le\Lambda,\qquad
 {\mathbb E}[X_i^2\mid\mathcal F_{i-1}]\le2\Lambda m_i.
 \tag{VC5}
\]
These statements include skipped steps and \(g\equiv0\).

The centered increments \(X_i-m_i\) are martingale differences and are orthogonal in \(L^2\). Thus the following is an exact identity, followed by its bound:
\[
 \begin{split}
 {\mathbb E}(M_T-\mathcal A_T)^2
 &= {\mathbb E}\sum_i
       \left({\mathbb E}[X_i^2\mid\mathcal F_{i-1}]-m_i^2\right)\\
 &\le2\Lambda\,{\mathbb E}M_T-{\mathbb E}\sum_i m_i^2
 \le2\Lambda\,{\mathbb E}M_T,\qquad
 {\mathbb E}\mathcal A_T={\mathbb E}M_T.
 \end{split}
 \tag{VC6}
\]
Every sum is finite. This is not an assumption that an abstract deletion generator has nonnegative curvature, nor a sign assertion for the older averaged \(B\).

There is also a pathwise comparison with the old deterministic seed cost. Each nonzero drift is a restricted-domain singleton bubble at a seed used at most once. GKS and nonnegative observer coefficients give
\[
 0\le\mathcal A_T\le\sum_{t\in T}B_g^H(t)=S_T.
 \tag{VC7}
\]
Unlike the upper bound \({\mathbb E}M_T\le S_T\), equation (VC6) calibrates the new cost's first moment exactly.

Writing \(\mu_T={\mathbb E}M_T\), the \(L^2\) triangle and reverse triangle inequalities imply
\[
 \left|\sqrt{{\mathbb E}M_T^2}
       -\sqrt{{\mathbb E}\mathcal A_T^2}\right|
       \le\sqrt{2\Lambda\mu_T}.
 \tag{VC8}
\]
In particular
\({\mathbb E}\mathcal A_T^2\le2{\mathbb E}M_T^2+4\Lambda\mu_T\)
and
\({\mathbb E}M_T^2\le2{\mathbb E}\mathcal A_T^2+4\Lambda\mu_T\).
These are genuine finite inequalities; neither one alone establishes a useful scale bound if the other second moment is uncontrolled.

## 3. Exponential control of overestimation

Assume \(\Lambda>0\); if \(\Lambda=0\), the covariance diagonal implies \(g=0\) and every quantity vanishes. For \(0<s<1/\Lambda\), use \(e^{-sx}\le1-sx+s^2x^2/2\) for \(x\ge0\) and (VC5):
\[
 {\mathbb E}[e^{-sX_i}\mid\mathcal F_{i-1}]
 \le1-s(1-s\Lambda)m_i.
\]
Let \(c_s=s(1-s\Lambda)>0\). Since \(0\le c_s m_i\le1/4\) and \(e^y(1-y)\le1\) for \(y\ge0\),
\[
 {\mathbb E}[\exp(c_s m_i-sX_i)\mid\mathcal F_{i-1}]
 \le1.
\]
Multiplying the adapted factors gives a nonnegative supermartingale. At the finite terminal step,
\[
 {\mathbb E}\exp(c_s\mathcal A_T-sM_T)\le1.
 \tag{VC9}
\]
For every \(\varepsilon>0\), choose
\(s=\varepsilon/[(1+\varepsilon)\Lambda]\). Exponential Markov then gives
\[
 \mathbb P\left(
 \mathcal A_T\ge(1+\varepsilon)M_T+
       \frac{(1+\varepsilon)^2}{\varepsilon}\Lambda\,u
 \right)\le e^{-u},\qquad u\ge0.
 \tag{VC10}
\]
In particular
\(\mathbb P(\mathcal A_T\ge2M_T+4\Lambda u)\le e^{-u}\).
The estimate controls overestimation by the predictable cost. No positive exponential moment of \(M_T\), converse exponential tail, or lower tail for \(M_T\) is inferred.

## 4. Independent random seeds and CK's actual finite record

All preceding assertions remain true if the seed set is sampled independently of the two vacuum currents and its complete realization is included in \(\mathcal F_0\). Prove them conditional on that set and then average. Its size is bounded by the finite available vertex set; skipped or absent seeds may equivalently be padded by zero steps.

Apply this to the exact finite CK kernel conditional on a positive-probability stopping record \(\alpha\). Its graph is the fixed edge-deleted \(H=\mathcal G\setminus F\), its compulsory seeds are \(A\), and its optional seeds are independent Bernoulli vertices in \(U\setminus A\) with probabilities \(\pi_u\). They are independent of the fresh residual double-vacuum total support conditional on \(\alpha\). After sampling them, run the complete-component exploration above in a fixed ambient seed order. Its union mass is exactly \(M_g(K)\). Denote its predictable cost by \(\mathcal A_g\), which now depends on \(\alpha\), the optional seeds, and the successively observed complete residual components.

This is an extension of the original CK conditional law, not a replacement of the original sourced current experiment. One can compute the seed set from the queried-zero-edge support decorations and the residual components from the total-current category record. The resulting cost does not require identifying the original two sourced colors as vacuum currents. A fresh \(00\) realization is used only for the exact conditional support law on which the finite proof is based.

With \(\mu_\alpha={\mathbb E}[M_g(K)\mid\alpha]\) and \(\Lambda_\alpha=\Lambda_g(H)\), we have
\[
 \boxed{
 {\mathbb E}[\mathcal A_g\mid\alpha]=\mu_\alpha,\qquad
 {\mathbb E}[(M_g(K)-\mathcal A_g)^2\mid\alpha]
      \le2\Lambda_\alpha\mu_\alpha.}
 \tag{VC11}
\]
Also (VC9)--(VC10) hold conditionally on \(\alpha\), with this \(\Lambda_\alpha\), whenever it is positive. The optional seeds may overlap in their vacuum components; those overlaps are precisely what the skip rule removes. No independence of the discovered components is asserted; their correct successive induced-complement laws are used.

As a finite calibration, take the same source and observer \(f=\mathbf1_a+\mathbf1_b\) on ANY finite graph, not merely the complete-graph sequence in CO. Then \(M_f(K)\le2\) and \(\Lambda_f(H)\le2\). Averaging (VC11) over the original record law and using \(M_f-\mathcal A_f\) as the error yields
\[
 {\mathbb E}\mathcal A_f^2
 \le2{\mathbb E}M_f(K)^2+
                4{\mathbb E}[\Lambda_\alpha\mu_\alpha]\le24.
 \tag{VC12}
\]
If the record carries the physical tuple \((a,a,b,b)\), then \(M_f=2\) deterministically. Conditional on that record,
\({\mathbb E}\mathcal A_f=2\) and
\({\mathbb E}\mathcal A_f^2\le4+2\Lambda_\alpha\cdot2\le12\).
Thus this calibrated cost does not suffer the divergent averaged redundancy exhibited by CO's \(\overline S_f\). This conclusion uses only the stated finite bounds, not an assumption about a typical complete-graph sample.

## 5. Fixed-R critical construction without an infinite exterior kernel

Use the prescribed critical free state, the original compact profile \(f_R(z)=f(z/R)\), and the original same-source collision-conditioned law of CK and WX. The observer is now \(g=f_R\). Fix a sufficiently large real \(R\) with \(f_R\not\equiv0\) first, and let \(W_R=\sum_zf_R(z)\). Outer free boxes eventually contain this entire finite source support.

CK supplies total-variation convergence of the complete finite marked component/category record together with its residue lift and stopping record. The optional seed set and the residual components meeting it are determined by that finite record: queried-zero-edge support decorations determine the activated seeds, and removing \(F\) from the total positive support reveals exactly the residual components reached from those seeds. Their union is \(K\). No such residual component reaches outside \(K\), since its edges are part of the original total support, and every edge crossing \(K\) has zero count. Thus the full sequential component exploration is recoverable from the actual complete category record, without original individual colors or a global infinite exterior-current sampling premise.

For each fixed finite complete record, its revealed vertex unions and queried edge set are fixed. Every drift is the ordinary free two-point bubble on the remaining graph, with those finite edges and vertices deleted. As the outer box grows, these covariances converge to the corresponding prescribed free infinite-lattice covariances. The observer has fixed finite support, the seed order is the fixed ambient order, and the number of steps on this record is finite. Consequently the finite-box cost \(\mathcal A_{R,n}\) converges pointwise on every record to a well-defined \(\mathcal A_R\).

Pointwise coefficient convergence and record total variation alone do not justify convergence of unbounded expectations. The following bound supplies exactly the needed integrability. In every finite outer box containing the source support, the initial edge-deleted graph \(H\) retains all observer vertices, so
\(\Lambda_\alpha\le\operatorname{tr}(\operatorname{diag}(\sqrt{f_R})G_H\operatorname{diag}(\sqrt{f_R}))=W_R\), and \(M_{f_R}\le W_R\). Conditional (VC11), followed by averaging and \((x+y)^2\le2x^2+2y^2\), gives the uniform fixed-\(R\) estimate
\[
 {\mathbb E}\mathcal A_{R,n}^2
 \le2{\mathbb E}M_{R,n}^2+
           4{\mathbb E}[\Lambda_{\alpha,n}\mu_{\alpha,n}]
 \le6W_R^2.
\]
It follows that the first powers of these costs are uniformly integrable. More explicitly, truncate the countable record space to a finite family. On that family the probabilities and all cost coefficients converge. The contribution outside it is at most \(\sqrt6 W_R\) times the square root of its probability, by Cauchy--Schwarz. Total variation makes those tail probabilities uniformly small. Countable-atom Fatou first gives the same \(6W_R^2\) bound for the limiting cost, so the identical tail control applies to it. This proves convergence of the FIRST expectations and
\({\mathbb E}\mathcal A_R=\lim_n{\mathbb E}\mathcal A_{R,n}
=\lim_n{\mathbb E}M_{R,n}={\mathbb E}M_{f_R}\).
It does not claim uniform integrability of the squared costs.

The sharper spectral estimate from CK23 holds uniformly already in the finite outer boxes: covariance restriction and weighted Schur compare every residual graph to the full critical two-point function. Thus
\(\Lambda_{\alpha,n}\le L_R=C_f\chi_R\) for a fixed positive \(C_f\), independently of the record and the box. The retained WX upper first moment is
\(\mu_R={\mathbb E}_{\widehat Q_R}M_{f_R}(K)\le C_f'\chi_R\).
Apply countable-atom Fatou to the nonnegative squared difference; its pointwise coefficient limit exists on every finite record. Finite (VC11) and bounded-record convergence of \(M_{R,n}\) yield
\[
 \boxed{
 {\mathbb E}\mathcal A_R=\mu_R,\qquad
 {\mathbb E}(M_{f_R}-\mathcal A_R)^2
 \le\liminf_n{\mathbb E}(M_{R,n}-\mathcal A_{R,n})^2
 \le2L_R\mu_R\le C_f''\chi_R^2.}
 \tag{VC13}
\]
Under WX's positive-core hypotheses, its total-odd lower mean also gives \(\mu_R\ge c_f\chi_R\), so the predictable cost's exact first moment has susceptibility order. No square-moment scale bound is inferred from this first moment.

Likewise, the finite exponential proof may use the deterministic upper bound \(L_R\) throughout. With \(s=1/(2L_R)\), first average its conditional bound over records, then use nonnegative countable-atom Fatou on the exponential, rather than assert exponential uniform integrability. This proves
\[
 {\mathbb E}\exp\left(\frac{\mathcal A_R}{4L_R}
                        -\frac{M_{f_R}}{2L_R}\right)\le1,\qquad
 \widehat Q_R(\mathcal A_R\ge2M_{f_R}+4L_Ru)\le e^{-u}.
 \tag{VC14}
\]
All limits above hold at fixed \(R\), and only afterward may \(R\) grow. The construction never assumes an infinite conditional exterior vacuum law. Its finite complete-component disintegration is used where proved, and its record-function consequences pass by the specified bounds.

## 6. The remaining second-moment target and its scope

The \(L^2\) reverse triangle inequality and (VC13) prove
\[
 \left|\|\mathcal A_R\|_2-\|M_{f_R}\|_2\right|\le C_f\chi_R.
 \tag{VC15}
\]
Consequently
\[
 \boxed{
 \sup_{R\ge R_0}\frac{{\mathbb E}_{\widehat Q_R}M_{f_R}(K)^2}{\chi_R^2}
 <\infty
 \quad\Longleftrightarrow\quad
 \sup_{R\ge R_0}\frac{{\mathbb E}_{\widehat Q_R}\mathcal A_R^2}{\chi_R^2}
 <\infty .
 \qquad\text{Both remain OPEN.}}
 \tag{VC16}
\]
An analogous equivalence holds on any fixed deterministic sequence of scales. The cost uses sequential ordinary two-point bubbles on true induced complements, skips previously discovered components, has the exact known first moment, and passes the finite calibration (VC12). Those are the gains over the raw \(\overline S\) budget. The equivalence alone is not a solution or an independent estimate of either second moment. A proof must still control fluctuations of these successive covariance costs under the actual original law.

The previously established WX total-odd mean and the pointwise bound \(O_R\le M_{f_R}\) imply that a future proof of either side of (VC16) would give a positive conditional lower quantile of total-odd susceptibility mass by Paley--Zygmund. That implication retains \(\delta_R=D_R/(2V_R^2)\) upon unconditioning. Nothing here proves a native first-current energy event, a collision/Binder lower amplitude, or a conformal scaling limit.

## 7. Sources, authorship and frozen-draft status

The exact CK input is its author blob **dda72f757a2659023f0577d434d61e2b2ad7109c**, 35,246 bytes / 352 LF, SHA-256 **d177f6690c0438cdd74edbb6798217af034a755069ddae588fbfda182eaf0ec5**. The writer authored and read it completely. CK16--CK20 provide the credited original-vacuum two-visit and Gram/spectral facts; CK11--CK14 provide the finite record disintegration and correct total-current categories; CK23 and its exact source ledger provide the fixed-scale covariance/potential framework. CK's peer source-reading scope is unchanged, not promoted to a new full review here.

For completeness, the HP finite source used behind the two-visit bound is Git blob **3c3876178ed92e47961d7ee0aaa6c2ab057ca9da**, 23,256 bytes / 474 LF, SHA-256 **d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc**. Its complete finite convention, signed-field component identity and hitting/prediction variance identity through line 194 were freshly read during CK assembly and retained for this continuation. No arbitrary-current-event comparison has been added to that input.

The exact WX input is **b3b0120663fcc0d70052790356d7f9bb1b4e3ac7**, 27,236 bytes / 323 LF, SHA-256 **cbf77fe9b5b1392e13342a50b785a726e5b3918e23a41dbe5aa2d7d2982f46b2**, actually published at **994eb50d57209c2b8093683e36805397c82ae1a6**. The writer previously completed its full non-author review and freshly read its Sections 1, 6, 7 and 8 during CK assembly. Only its already proved first-moment bounds and original-law/limit conventions are used here, with their retained source depth. No new WQ or MQ result is a premise.

CO is an optional comparison, not a proof input: actual author blob **74607dce4fb2567706733220a5ce37b2b4ddc3cd**, 15,239 bytes / 192 LF, SHA-256 **b347d0a6582e0cfdcdc9ac80ad2457278211ccd51a7575c621565a8b36e33e80**. The writer authored and read that complete exact finite-graph example. Formula (VC12) is self-contained and valid on any finite graph independently of its concentration proof.

The sequential compensator, finite martingale identity and exponential overestimation bound are this writer's new derivation. Root requested a less redundant actual-law cost and contributed the global uniform-integrability/countable-atom Fatou construction in Section 5; this is mathematical contribution, not independent review. Frontier_intake checked the already derived finite single-root variance argument, the entrywise/Rayleigh spectral comparison rather than Loewner monotonicity, and the initial-seed filtration; that preliminary reconstruction is disclosed separately from its later complete review. At the original author freeze full review was pending and no numerical test, current truncation, simulation, repository or local-file edit, Forum action, or remote write had been performed for this manuscript. Its full raw was subsequently preserved exactly as actual Git blob 0cae2515bd9cec11c3df74c44e2af7a3590f8b74 (20,779 bytes /240 LF; SHA-256 0060911e7ed7d50b7b30233a9c0977fadc8f28979d796a388c92f2a06f41839c). This canonical version changes only the opening role/navigation paragraph and this history paragraph. All 21 complete mathematical displays, all VC1--VC16 tags and every proof step remain unchanged; the exact reversible binding preserves both texts. Actual publication and full committed readback are separate later records. Neither critical second-moment budget nor the original problem is solved.
