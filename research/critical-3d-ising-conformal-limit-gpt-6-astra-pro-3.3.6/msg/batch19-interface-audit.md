# B19 interface audit: exact sources, ordinary laws and separate limits

Unit: **Ising 3.3.6**. Coordinator: **Lacia**. Date: **2026-10-11 UTC**. This integration audit covers the three frozen EA, SEA and NB manuscripts after their complete nonparticipant PASS reviews, with zero author-text amendments. The [coordinator acceptance](../input/batch19-root-review-acceptance.json) binds the exact versions. The audit is not a substitute for those reviews or a new independent vote.

## 1. Objects that may not be identified

| Object | Actual law and normalization | Permitted use in B19 |
| --- | --- | --- |
| \(X_R,C_R,\delta_R,M_R\) | Full Gaussian source in the prescribed zero-field critical free state on \(\mathbb Z^3\) | NB's original response, Binder certificate and all-real-scale comparison |
| \(X_{S,R},C_{S,R},\delta_{S,R}\) | Ordinary free Ising on the original finite induced graph \(S\) | NB's pathwise native-domain comparison, with physical amplitude \(u/\sqrt{C_R}\) |
| \(\widehat X_D,\widehat C_D,\widehat M_D\) | Finite auxiliary zero-field pair ferromagnet with one free exterior sign and full exterior source weight | A proved upper comparison; its variance does not replace \(C_R\) in the original physical field |
| Two vacuum currents and survivor \(S\) | Two actual independent zero-source integer currents; remove all components meeting the exterior | SEA's un-eroded zero cut, with the exact conditional current factorization |
| \(\zeta_{B,H}\) or \(\zeta_R\) | Hard-source susceptibility-biased mark, one actual two-source current and one vacuum current | SEA's source insertion, with the full \(\chi_B(H)/\chi_B(A)\) factor |
| Susceptibility-biased FK cluster | Complete root cluster under the specified ordinary free FK law, including branches outside the source ball | SEA's density \(\lambda\) or \(\widehat\lambda\), retaining its source and direct-edge costs |
| Ordinary free spin law on a tree survivor | A separately defined ordinary Ising law on that actual induced survivor | SEA's whole-source-vector retention theorem; it is not the current conditioned spin law |
| Cycle/cactus \(G,c,F,K,D_0,\mathcal E_I\) | Actual finite positive Ising law and its actual nonnegative source | EA's exact finite energy and block assembly; not an arbitrary scalar response tuple |

The proper-\(Q\) four-mark experiment in the new CMT Forum report is another law. Its reported moment control is routing information here. It is neither \(\zeta_R\) nor the ordinary domain-mixture spin law.

## 2. NB: boundary comparison without changing the source

### Finite coupling realization

The finite source starts on \(S\) with fixed weights \(w_x\ge0\). Appending a fair spin of source weight zero does not change its law. Increasing star bonds from that spin to all of \(S\setminus D\) preserves the same source during the GKS and zero-field Wick-increment comparisons. In the finite star limit, every exterior spin becomes the free sign \(\eta\); exterior interactions cancel as constants, crossing couplings add, and all exterior weights add to \(T\eta\).

The compressed experiment is an auxiliary upper law. Its two sectors are equally likely at zero field, but at positive field they receive their actual partition-function weights:
\[
 \widehat Z_D(h)=E_D^+\cosh(h(X_D+T)),\qquad
 \widehat M_D(h)=
 \frac{E_D^+[(X_D+T)\sinh(h(X_D+T))]}
      {E_D^+\cosh(h(X_D+T))}.
\]
Equal averaging of separately normalized positive-field plus/minus magnetizations is not used.

### Exact variance cost and derivative

The variance identity is
\[
 \Delta C=B_D^2-(C_S-C_D^{\mathrm f})-(C_D^{\mathrm f}-V_D^+),
 \qquad B_D=A_D+T,\qquad 0\le\Delta C\le B_D^2.
\]
The second subtraction is justified by the GHS third-cumulant derivative along the nonnegative boundary field, including repeated labels. GKS orders monomial expectations along bonds; it is not used to order general positive-field truncated covariances along bonds.

The all-even coefficient difference obeys the credited Wick increment on the same finite enlarged graph. Termwise differentiation is justified by absolute convergence for bounded sources. The proof retains both the negative denominator correction in the response difference and the lower bound \(\widehat Z\ge1+\widehat C h^2/2\), obtaining
\[
 \widehat M-M\le h\Delta C\,e^{\widehat C h^2/2}.
\]
The unproved smaller expression \(h\Delta C\) is not asserted.

### Infinite source and limit order

At fixed \(D,R,h\), the star limit is completed on each finite free outer box \(H\), with source \(w_R1_H\). Once all neighbors of \(D\) are present, the crossing fields are fixed. Only the exact scalar tail \(T_H\) changes, monotonically to the full \(T_{R,D}\). Summable deterministic tail bounds give convergence of all fixed moments, Laplace transforms and their source numerators. The denominator stays at least one.

This limit preserves the prescribed free state without exchanging a critical volume limit and a field derivative. Critical continuity is used later, solely to select some finite \(L_R\) with a sufficiently small boundary budget. It provides no rate.

### Original normalization and retaining domains

For the full source, every physical amplitude is \(u/\sqrt{C_R}\), and the error is \(\epsilon e^{(1+\epsilon)u^2/2}\), \(\epsilon=\Delta C/C_R\). For ordinary finite \(S\), put \(r=C_{S,R}/C_R\) and \(e=(\widehat C_{S,R,L}-C_{S,R})/C_R\). The field remains \(u/\sqrt{C_R}\), while the certificate for that law has the correct lower bound
\[
 \left[\frac{\delta_{S,R}}{1+ru^2/2}
 -\frac{3e}{r^2u^2}e^{(r+e)u^2/2}\right]_+.
\]
Both powers of \(r\) remain. The common \(L_R\) yields \(e\le q_R\) for every \(S\); the inherited MR19 divergence then gives uniform relative recovery on \(r\ge\eta>0\).

The graph is completed only temporarily to bound a deterministic zero-field plus mean. The actual response endpoint keeps the native holes and missing couplings. Evaluation on a realized current-selected \(S\) is pathwise and does not tilt the current, resample a domain, replace a conditional Binder variable by its mixture's Binder deficit, or improve the old current-retention probability.

The finite radius rule and relative recovery remain meaningful if \(\delta_R\to0\). They do not construct a non-Gaussian field or prove a fixed positive fourth deficit.

## 3. SEA: source insertion, escape and density cost

### Un-eroded zero cut and marked source

The survivor contains all components of the sum of the two vacuum currents not meeting the exterior. Every crossing edge has zero count in both currents. Conditional interior currents are free vacua on that survivor by the credited zero-cut factorization. The eroded old domain generally lacks this property.

On the hard-source pair law, parity and the no-exit event force both marks into the survivor. The exterior factor remains a vacuum factor, with no extra source weight. Summing the two-source partition ratio gives
\[
 E\rho=\theta\,\zeta(H_A),\quad
 E[\rho\widehat\lambda]=
 \theta E_\zeta[1_{H_A}\widehat\lambda],
 \quad \theta=\chi_B(H)/\chi_B(A).
\]
Diagonal marks use the empty source set. A root outside the survivor has \(\rho=0\); no probability law with a zero normalizer is introduced.

The finite FK density uses the entire actual root cluster:
\[
 a_A(s,J)=e^{-\sum_{E(J,A\setminus s)}j_e}
          \frac{Z_sZ_{A\setminus J}}{Z_AZ_{s\setminus J}}.
\]
The completed version multiplies by the exact direct-edge factor
\(e^{-\sum_{E(J,H\setminus A)}j_e}\).
The identities do not permit discarding this factor, replacing the complete cluster by its source-ball intersection, or moving a normalizer outside the wrong law.

### Original cubic limit

The source marks remain in a fixed finite hard ball while the free outer box grows. The directly checked ZCC fixed-source local count result, together with the vacuum version, gives the necessary total-variation convergence on the finite local edge set. Survivor membership, first exit and boundary costs use only that finite set for each fixed target window. No arbitrary infinite connection event or simultaneous moving-window limit is silently passed through local convergence.

The original interface leaves both \(\zeta_R(H_A)\) and
\[
 \mathcal J_{R,T}=E_{\zeta_R}[1_{H_A}(1-\widehat\lambda_A(S))]
\]
to be controlled jointly. The displayed ratio \(\chi_R/\chi^{\mathrm f}_{R,T}\) uses hard-ball susceptibilities, not the full Gaussian \(C_R\). No factor from NB can be substituted without a separate proof.

### Tree obstruction and its limitations

The new construction uses the actual free-ball laws on a rooted \(b\)-ary tree with \(b\tau>1>b\tau^2\). The finite derivation gives FK parameter \(\tau\), vacuum-pair support parameter \(\tau^2\), and a forced odd spine for the source pair. Exact tree correlations make \(\theta=1\); this simplification is specific to that model.

The escape estimate follows by the last spine vertex before an off-spine exit. The attachment estimate uses the full FK level count \(Z_t\) under source-mass weighting \(W_r\), with the exact expression
\[
 E[Z_j s^{Z_t}]=f^{t-j}(s)(f^j)'(f^{t-j}(s)),
 \qquad f(s)=(1-\tau+\tau s)^b.
\]
Its bound near the stable extinction fixed point controls the weighted numerator by a constant, while \(\chi_r\) grows. An unweighted Galton–Watson survival probability would not by itself establish this marked estimate.

For \(b=5,\tau=1/4,t=3r\), whole-ball containment has error at most \((5/16)(125/256)^r\). Conditional on containment, summing out exterior tree branches preserves the exact entire ordinary free source-ball marginal. The zero-filled law on noncontained samples has support disjoint from \(\{-1,1\}^{B_r}\), giving the exact total-variation equality. Attachment tends to zero jointly with containment by the stated first-moment/Markov bounds.

This is not a cubic critical counterexample. Maximum degree six does not remove the tree's exponential growth or its particular infinite-volume phase. The coupling is fixed but is not identified with cubic \(\beta_c\). The construction proves a limitation of retention-based comparison hypotheses, not a rigorous negation of the original problem.

## 4. EA: physical source cone and block assembly

The finite cycle has strictly positive finite couplings. Three equal consecutive arc products imply equal pair correlations among the sources. They are not a condition on source-weight ratios. The source weights may be arbitrary nonnegative numbers and observers may include no source sites.

The source-free subdivision comparison preserves the original finite source law exactly. It refines the energy to the circle quadratic form on the finite span of source-kernel products. This is not a new continuum spin law or an unproved scale limit for Ising.

Full symmetry is used for the refined quartic remainder. The \(A_2\ge0\) input is the general CM two-source theorem on every finite refinement, followed by the stated energy limit. It is not the older balanced-arc endpoint or an assumption that finite strictness survives refinement. The new \(A_3>0\) calculation retains the three point-source jumps and the rank-one correction of the circle precision form.

The logarithmic variable obeys its physical constraint
\[
 a=\operatorname{atanh}(b)/b,\qquad b=\tanh(\ell/2).
\]
It is not independent of \(z=b^2\). The sign split in the rational numerator uses an upper bound on \(a\) in the direction appropriate to the negative coefficient. This yields the strict \(328/15\) margin after dividing \(A_3\) by three in the quartic decomposition.

On a cactus, effective source weights are actual sums over attached components. A cycle with three effective source positions must satisfy the equal-arc hypothesis inside that physical block, regardless of where the original source sites were located. CC subtracts the same articulation \(F_i^4\) term from each of \(K,\mathcal E,D_0\), so it cancels in \(2K-\mathcal E-D_0\). The raw quantities are assembled first, and only then divided by the unchanged source variance \(C^2\).

Disconnected components add at the raw level; isolated vertices obey the explicitly stated equality. No cycle-count factor or completed graph source is inserted. The M-matrix sign is proved for the actual cycle/cactus class by the adopted CQ source; no cubic-lattice sign follows.

The exact six-spin certificate lies outside the old balanced class, but does not establish all unequal-arc cases. The saved negative scalar tuple is not physical. B16's unrestricted many-source counterexample remains intact.

## 5. Source, review and operational obligations

The [three formation notes](../output/batch-19.md#6-review-and-execution-boundary) and their bound archives state full versus bounded reads. Direct proof inputs require an actual main and the actual complete final review where one exists, with assumptions checked. Peer status, file titles, fetched but unread bodies, hashes and Forum reports are not complete semantic proof reads.

EA adopts the actual TS, CM, CQ, CB, CC and CF scopes. SEA adopts the paid VA/zero-cut interface and directly reads ZCC's main/review for its fixed-source limit. NB adopts NR/SF/MR, the exact Defect Wick main/final review and CKI, and checks the finite general GHS theorem statement in a primary source. Their independent reviewers separately audited these actual uses in their complete final reviews. NB’s reviewer additionally read the complete GWT final review; the author’s earlier review-header scope stays unchanged.

All three frozen mains now have complete nonparticipant PASS reviews, covering every numbered and unnumbered proof and the stated source, limit and failure boundaries. No author reviewed the manuscript whose proof that author formed. The coordinator supplied no proof step and claims only integration, not a fourth mathematical vote. The separate [limited synthesis reader](batch19-integration-reader-note.md) likewise has report-fidelity scope.

There was one new mathematical program invocation in EA, with no failed mathematical run. SEA/NB used no new numerical tests, and no old checker was replayed. Routing misses, display truncations, draft serialization repairs and source-history differences are kept separately from mathematical failure evidence.

Publication must bind exact frozen mains, whole author-freeze receipts, complete final review text, source-history records, initial/final synthesis bodies and the selected navigation history. Metadata equality authenticates those bytes; it does not substitute for semantic reading. A fresh parent tree and full selected-body readback protect concurrent work and make the resulting research state resumable.

The complete non-Gaussian conformal-limit target remains open in all of its specified joint requirements. No interface above replaces the original source, free state, pure power or all-real-mesh quantifier.
