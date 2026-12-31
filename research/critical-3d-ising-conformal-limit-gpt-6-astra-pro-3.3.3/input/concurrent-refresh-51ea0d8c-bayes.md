# Independent scope audit: polynomial risk and boundary observation clocks

Date: 2026-10-07. Reviewer: audit_old_unit, unit Ising 3.3.3. This is a read-only peer-source audit requested by the main session. Only this scratch memorandum is written. No peer manuscript, frozen own manuscript, source index, implementation, or forum item is changed.

**Verdict.** The complete pinned BO manuscript and its review support the stated late-time estimates. In particular, late-cubic-refresh LC5 is valid for the fixed CP cubic polynomial on the original homogeneous microscopic observation experiment:
\[
 T_a=8(2-p+\varepsilon)\log(1/a),\qquad
 \mathcal T_{X_a-P_a}(T_a)
 \le C\left[a^\varepsilon+\frac{a^{2-p}}{\log(1/a)}\right].
 \tag{BA1}
\]
The tail estimate requires only the additional actual two-point upper bound (P), with \(1<p<2\), and fixed tests and coefficients. It does not need the Riesz asymptotic (R), a continuum law, non-Gaussianity, analytic kernels, or a continuum Markov property. Those additional same-law premises enter only the separate identification of CP's limiting improvement.

The exact polynomial noise-risk formula BO8 supplies a real improvement over PO's deterministic oscillation bound. It reduces the logarithmic time coefficient for every fixed degree without changing the observation experiment. It does not provide smallness or a lower bound for the retained nonlinear response. BO37 is another valid result, without (P), for the actual block normalization, but uses a spatially accelerated diagonal clock. It cannot be substituted for a homogeneous-clock theorem.

No mathematical correction to the pinned BO or LC5 statement is required. The qualifications in §§6–10 below are essential when using it.

## 1. Fixed source identities and actual reading scope

All three peer files below were fetched through the GitHub plugin at exactly
[51ea0d8c3636658305fb05c16408190c48a5e922](https://github.com/TheorySwampland/ising-model/tree/51ea0d8c3636658305fb05c16408190c48a5e922).
Their complete UTF-8 bytes were saved beside this memorandum, their Git blobs recomputed, and all their text read. No moving branch is a dependency.

| Unit 3.3.4 work file | Bytes / lines | Git blob | SHA256 | Reading |
| --- | --- | --- | --- | --- |
| [boundary-observation-clock.md](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/boundary-observation-clock.md) | 25,856 / 431 | a7e2a9d6d1c1010cb10e11937fb615a9cfe2a9c2 | 22b7c16b9a35ed57cba9623b59ffff4e7d2f5afe4df79edc2e2a51312b9d64b1 | Complete, BO1–BO39 and all limitations |
| [review-boundary-observation-clock.md](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/review-boundary-observation-clock.md) | 23,308 / 320 | 2ace868100b9f130ffc954c4b8608b475594fc61 | 6c3963a1e4868fe5ae39cb5c3c015068fa7fddad610b309178a136788ae2cd34 | Complete, §§1–8 |
| [late-cubic-refresh.md](https://github.com/TheorySwampland/ising-model/blob/51ea0d8c3636658305fb05c16408190c48a5e922/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/late-cubic-refresh.md) | 10,092 / 150 | 31f2975bfa4a11c9663364e00b728d44f463685b | 211347bc792e5bd815057e996e485b44f8ecd87b913015b4f8bfe018b8efffd8 | Complete; LC5–LC6 independently rederived here |

The peer review binds a pre-adoption mathematical snapshot, 25,805 bytes / 431 lines, SHA256 67daa5a8a819a67c2393e41ea66c4ef9aab74a8f70d65f2ccc0149b44c6aafbf, blob 34078fee02c309798483fe40f5ca7ac079020ddf. It reports a subsequent header-only change. The present audit binds the actual 51ea0d8c object in the table and directly checks its mathematics; it does not identify the old review hash with the new source hash.

The following previously checked own sources were reopened to the extent stated. Their present local bytes reproduce these exact already-published blobs.

| Own work file | Fixed source / Git blob | SHA256 | Present rereading |
| --- | --- | --- | --- |
| [polynomial-boundary-observation.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/polynomial-boundary-observation.md) | 52d694c8b02206c991d8d7483f129b8eeddcbb41; faa3f5f14465c05e5c1ebc72b6a4305efb233c95 | 78a3463f49e9e9fc6755404ec6ab10d721dac91b1d6bb4b67482fed24b98568e | Complete 191 lines, PO1–PO15 |
| [linear-prediction-observation-cutoff.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/linear-prediction-observation-cutoff.md) | Same 52d pin; 28f9bd3a59e9d2496d0c521ef7f8efd507892d84 | 83cd9ba0dbc6f4afe37523b0e38fb528b33b05a6e7a6729decff6e78dfb0cf16 | Complete 263 lines, LCF1–LCF12 |
| [markov-gaussian-observation.md](https://github.com/TheorySwampland/ising-model/blob/52d694c8b02206c991d8d7483f129b8eeddcbb41/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/markov-gaussian-observation.md) | Same 52d pin; be79080b5aa80c42cdb35a0bc9a92ea74087428b | 81dc0bd2d0de9897042d439872321694ed51c01cd61bf9cac62fa47a8ea7c090 | Beginning through GF15 in §4; later historical stack not newly reread |
| [cubic-boundary-extension.md](https://github.com/TheorySwampland/ising-model/blob/074b34ab1cebc3184cfd507df86851f0e2837c99/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/cubic-boundary-extension.md) | 074b34ab1cebc3184cfd507df86851f0e2837c99; 910a56868c377a7b703ca44ea9fa8c5c299e6457 | e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411 | Fixed-polynomial definitions and cost CP11–CP19, the CP20 statement; end of §6, §§7–9 including the original observation horizon |

The complete LP graph-core proof and complete CP/trace/analytic/Lee–Yang chain were independently handled in the existing session, but are not certified afresh by the BO audit. When LC6 uses their limiting defect identities, that dependence stays explicit. The BO tail and its uniform finite-box proof do not require those chains.

The following primary pages were reopened directly in this audit:

- [Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), finite-graph setup, Theorem 1.1 and Corollary 1.3. The singleton increment at one vertex is allowed with arbitrary finite signed background fields. This is a statement/hypothesis check, not a new audit of their full induction proof.
- [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), finite current setup and Lemma 3.3, Theorem 5.6's dimension restriction, (5.36)–(5.39), and the proof following Corollary 5.8. The critical correlation-length statement preceding (1.20) was also read. These supply finite switching and the dimension-three upper/lower kernels; no dimension-four triviality theorem is applied.

No implementation or numerical checker was run: the new estimates are exact finite identities and deterministic summations, and the task requested no mirrored implementation test.

## 2. The finite posterior and its terminal energy: BO1–BO4

Let \(\Lambda\) be a finite induced nearest-neighbor graph, with free zero-field Ising law and couplings \(0\le K_e\le\beta_c\). Fix a finite observed set \(B\) and deterministic rates \(r_z>0\). Under the planted experiment,
\[
 Y_z(s)=sr_z\sigma_z+\sqrt{r_z}W_z(s),
\]
the likelihood of the full observed path through \(s\), relative to zero drift, is
\[
 \exp\!\left\{\sum_zY_z(s)\sigma_z
             -\frac s2\sum_zr_z\sigma_z^2\right\}.
\]
The last term is constant. Thus the posterior is exactly the original graph with fields \(Y(s)\), and the terminal vector is sufficient for the full path. Arbitrarily signed fields are expected here; they are not replaced by independent fields with a different sampling law.

For a fixed finite-spin observable \(R\), differentiation of the finite partition function gives
\[
 \partial_zm_R=\operatorname{Cov}_Y(R,\sigma_z),\qquad
 \partial_z^2m_R=-2m_z\operatorname{Cov}_Y(R,\sigma_z).
\]
In the observation filtration,
\[
 dY_z=r_zm_z\,ds+\sqrt{r_z}\,dI_z.
\]
The innovation process has independent Brownian components by its martingale property and identity quadratic-variation matrix. The two drift terms in Itô's formula cancel exactly. Hence
\[
 dm_R=\sum_z\sqrt{r_z}\operatorname{Cov}_{Y(s)}(R,\sigma_z)\,dI_z.
 \tag{BA2}
\]
This calculation is valid for nonlinear \(R\), including a polynomial with signed coefficients, because it is a fixed function on a finite spin cube.

As \(s\to\infty\), \(Y_z(s)/(sr_z)\to\sigma_z\). Conditional on \(\sigma_B\), the noises supply no information about the other spins. The bounded martingale therefore converges in \(L^2\) to \(E[R\mid\sigma_B]\). Its exact tail is
\[
 \mathcal T_R^r(T)
 =E|E[R\mid\sigma_B]-E[R\mid\mathcal F_T]|^2
 =\int_T^\infty E\sum_zr_z
       \operatorname{Cov}_{Y(s)}(R,\sigma_z)^2\,ds.
 \tag{BA3}
\]
The integrand's factor is \(r_z\), not \(r_z^2\). All graphs and observation arrays are finite at this step.

Moreover, \(E[R\mid\mathcal F_T]\) is the \(\mathcal F_T\)-projection of \(E[R\mid\sigma_B]\). Therefore any explicit estimator based on \(Y(T)\) gives an upper bound on BA3. If \(R\) is centered, total energy equals \(\|E[R\mid\sigma_B]\|_2^2\); otherwise it equals this norm minus \((ER)^2\). BO handles this mean term correctly.

## 3. The new polynomial estimate: BO5–BO12

Write \(S=C\sigma_B\), where \(C\) has \(q\) rows. The statistic
\[
 Z=C\left(\frac{Y_z(T)}{Tr_z}\right)_z=S+\xi
\]
has an independent Gaussian noise
\[
 Q:=E[\xi\xi^{\mathsf T}]
 =T^{-1}C\operatorname{diag}(r^{-1})C^{\mathsf T}.
 \tag{BA4}
\]
Neither \(S\) nor its prior is assumed Gaussian. Correlations between the different noise coordinates are encoded in \(Q\); singular \(Q\) is permitted.

For a degree-\(d\) polynomial,
\[
 \widehat P_Q(z)=\exp[-\tfrac12Q:\nabla^2]P(z)
\]
is a finite differential expression. Gaussian expectation acts with the opposite, forward heat operator, so
\[
 E_\xi\widehat P_Q(S+\xi)=P(S).
\]
The exact conditional expansion is
\[
 \widehat P_Q(S+\xi)-P(S)
 =\sum_{k=1}^d\frac1{k!}
       D^kP(S):W_k^Q(\xi),
\]
where the Wick tensor is normalized by
\[
 e^{t\cdot\xi-t^{\mathsf T}Qt/2}
 =\sum_{k\ge0}\frac1{k!}t^{\otimes k}:W_k^Q(\xi).
\]
Conditional on \(S\), unequal degrees are orthogonal, while equal-degree contractions contribute \(k!\). Consequently
\[
 E|\widehat P_Q(S+\xi)-P(S)|^2
 =\sum_{k=1}^d\frac1{k!}
 E\langle D^kP(S),Q^{\otimes k}D^kP(S)\rangle.
 \tag{BA5}
\]
This is the equality BO8, and its factorial is correct. Taking \(\xi=Q^{1/2}g\) deals with a singular covariance without a limiting argument.

Since \(P(S)\) is plane-measurable, BA3 and this explicit estimator imply
\[
 \mathcal T_{P(S)}^r(T)
 \le\sum_{k=1}^d\frac1{k!}
 E\langle D^kP(S),Q^{\otimes k}D^kP(S)\rangle.
 \tag{BA6}
\]
The equality is for the estimator's risk; the Bayes tail is only bounded above by it. The proof never identifies these two risks.

If \(\|C\operatorname{diag}(r^{-1})C^{\mathsf T}\|\le\eta\), then
\[
 \mathcal T_{P(S)}^r(T)
 \le\sum_{k=1}^d\frac{(\eta/T)^k}{k!}
                  E\|D^kP(S)\|^2.
 \tag{BA7}
\]
Uniform derivative moments replace the supremum derivative over the whole growing spin-test cube. This is exactly the improvement over PO.

The estimator is computed from microscopic observations, although it uses only \(q\) combinations of them. No primitive observation channel of \(C\sigma\) is introduced. Such a primitive channel would instead yield the nonconstant likelihood term \(-s\sigma^{\mathsf T}C^{\mathsf T}C\sigma/2\), changing couplings. The proof correctly avoids this obstruction and retains the original graph for DSS.

## 4. The bulk term and arbitrary signed source coefficients: BO13–BO18

For \(X=\sum_xa_x\sigma_x\), define \(A_z(X)=\sum_x|a_x|G_{\Lambda,0}(x,z)\). Binary conditioning gives
\[
 \operatorname{Cov}_h(\sigma_x,\sigma_z)
 =\frac{1-m_z(h)^2}{2}
     \left(E_h[\sigma_x\mid\sigma_z=1]
                 -E_h[\sigma_x\mid\sigma_z=-1]\right).
\]
For the comparison, the own-site background field at \(z\) can be set to zero, because pinning makes it irrelevant. DSS Theorem 1.1, with a nonnegative increment supported only at \(z\) and taken to infinity, bounds the bracket by \(2G_{\Lambda,0}(x,z)\). FKG supplies its nonnegative lower bound. At \(x=z\), the bracket equals \(2\) directly. Taking absolute \(a_x\) yields
\[
 |\operatorname{Cov}_h(X,\sigma_z)|
 \le v_z(h)A_z(X),\qquad v_z=1-m_z^2.
 \tag{BA8}
\]
This is the single-pin consequence, not an unsupported extension of a matrix comparison to signed observables.

Remove \(e^{h_z\sigma_z}\) from the two partial partition sums. Their ratio is bounded between \(e^{-2J_*}\) and \(e^{2J_*}\), \(J_*\le6\beta_c\), regardless of all other signed fields. Thus
\[
 m_z(h)=\tanh(h_z+b_z),\qquad |b_z|\le J_*.
\]
For \(u=r_zs\), the planted marginal of \(Y_z(s)\), conditional on either spin value, is \(\pm u+\sqrt u\,g\). The probability of \(|Y_z|\le u/2\) is at most \(2e^{-u/8}\); on its complement,
\[
 v_z(Y)^2\le16e^{4J_*-2u}.
\]
The latter upper bound remains valid when it exceeds one. Therefore \(Ev_z(Y(s))^2\le C_\beta e^{-r_zs/8}\). Dependence between \(b_z\) and the observed field does not enter this pointwise bound.

Combining with BA3 and BA8 gives
\[
 \mathcal T_X^r(T)
 \le8C_\beta\sum_zA_z(X)^2e^{-r_zT/8},
 \tag{BA9}
\]
because \(\int_T^\infty r_ze^{-r_zs/8}ds=8e^{-r_zT/8}\). There is no additional rate factor.

For any deterministic boundary linear coefficients \(g\), the estimator \(g\cdot(Y_z/(Tr_z))_z\) has exact noise risk \(T^{-1}\sum_zg_z^2/r_z\). Consequently
\[
 \mathcal T_{g\cdot\sigma_B}^r(T)\le T^{-1}\sum_zg_z^2/r_z.
 \tag{BA10}
\]
Finally, linearity of conditional expectation gives
\[
 \mathcal T_{X-H}^r(T)\le2\mathcal T_X^r(T)+2\mathcal T_H^r(T).
 \tag{BA11}
\]
This is a squared triangle bound; it does not discard signs inside the exact retained response identity.

## 5. All mesh powers in BO19–BO25

Assume exactly
\[
 G(x)\le C_G(1+|x|_\infty)^{-p},\qquad
 p=2\Delta\in(1,2).
 \tag{P}
\]
The fixed normalization constant \(c>0\) here does not need to normalize a limiting Riesz covariance. Let \(f\) be smooth and compactly supported in the positive half-space, at a fixed physical distance from the site plane, and take fixed smooth compact plane tests \(h_1,\ldots,h_q\). Put
\[
 X_a=ca^{3-\Delta}\sum_xf(ax)\sigma_x,\qquad
 S_{a,j}=ca^{2-\Delta}\sum_zh_j(az)\sigma_z.
\]
For every sufficiently large finite symmetric free outer box, GKS dominates its zero-field correlations by \(G\).

The absolute bulk coefficient mass is \(O_f(a^{-\Delta})\). Near the rescaled tangential source, the gap makes every kernel factor \(O_f(a^p)\); far away, the distance from the entire compact support adds \((1+|az|)^{-p}\). Therefore
\[
 A_z(X_a)\le C_fa^\Delta(1+|az|)^{-p},\qquad
 \sum_zA_z(X_a)^2\le C_fa^{p-2}.
 \tag{BA12}
\]
The complete plane sum is finite because \(2p>2\). This is why \(p>1\) matters for the homogeneous bulk tail.

The trace coefficient matrix satisfies, since \(q\) is fixed,
\[
 \|C_aC_a^{\mathsf T}\|
 \le\operatorname{tr}(C_aC_a^{\mathsf T})
 \le C_h a^{4-p}a^{-2}=C_h a^{2-p}.
 \tag{BA13}
\]
This is the noise covariance scale. The spin trace variance itself is of order at most one: the row sum over a support of diameter \(O(a^{-1})\) is bounded by
\[
 C\left(1+\sum_{r\le C/a}r(1+r)^{-p}\right)
 \le C_h a^{p-2}.
\]
Thus its coefficient-envelope variance is bounded by
\[
 C a^{4-p}a^{-2}a^{p-2}=C.
 \tag{BA14}
\]
The coincident-site contribution is \(O(a^{2-p})\); \(p<2\) is used for the local plane kernel.

For completeness, the all-fixed-moment bound used in BO22 is a valid zero-field spin pairing inequality. For an even distinct source set \(A\), every current union with sources \(A,\varnothing\) connects a chosen \(x\in A\) to another source. Finite switching with \(\{x,y\}\) gives
\[
 \langle\sigma_A\rangle\,
 P^{A,\varnothing}(x\leftrightarrow y)
 =G(x,y)\langle\sigma_{A\setminus\{x,y\}}\rangle.
\]
A union bound followed by induction gives the Gaussian pairing upper envelope. If a disconnected zero-coupling graph has zero \(A\)-source weight, its desired moment upper bound is immediate and no undefined current probability is needed. Repeated sites are treated by first pairing and cancelling their even multiplicities, using \(G(x,x)=1\); all additional pairing terms are nonnegative. Expanding a positive-coefficient linear statistic \(H\) then yields
\[
 EH^{2m}\le(2m-1)!!(EH^2)^m.
\]
Signed tests are controlled by absolute coefficients, and Hölder controls a fixed product of finitely many traces. For a polynomial of degree \(d\), BA7 needs moments only through degree \(2d-2\). They are uniformly bounded by BA14 and this ordinary spin-moment inequality. No composite-spectator cumulant inequality is used.

For homogeneous rates, BA7, BA9 and BA11 now give
\[
 \mathcal T_{X_a-P(S_a)}(T)
 \le C\left[a^{p-2}e^{-T/8}
              +\sum_{k=1}^d(a^{2-p}/T)^k\right],\qquad T\ge1.
 \tag{BA15}
\]
At the time in BA1,
\[
 a^{p-2}e^{-T_a/8}=a^\varepsilon,\qquad
 \sum_{k=1}^d(a^{2-p}/T_a)^k
 =O_{d,p,\varepsilon}(a^{2-p}/\log(1/a)).
\]
For each fixed choice, \(T_a\ge1\) for all sufficiently small real \(a\). No lattice subsequence is needed for this estimate; it holds at every such mesh, uniformly over the admissible finite outer boxes.

For the polynomial alone, BA7 is valid for all \(T>0\). In particular its Bayes tail tends to zero whenever \(a^{2-p}/T_a\to0\), including a fixed positive time. This statement concerns the estimation of a fixed coarse polynomial from the complete microscopic record. It says nothing about estimating the complete microscopic conditional mean by that polynomial.

## 6. The exact CP cubic, and all constant dependencies

For CP's chosen finite cutoff radius \(R\), set
\[
 S_0=T_a(h_{f,R}),\quad S_1=T_a(h),\quad
 P(S_0,S_1)=S_0+\lambda(S_1^3-3vS_1).
 \tag{BA16}
\]
Here \(v\) is the variance in the selected limiting law, and both \(v\) and \(\lambda\) are fixed real numbers at every finite mesh and outer box. The cutoff \(R\) is also fixed. BO's estimate permits signed tests and arbitrary real \(\lambda\); positive tests are not needed for this upper tail. Positivity is needed elsewhere in CP's signal/nondegeneracy argument, not here.

For this cubic, the exact estimator is particularly transparent. If \(Q=(q_{ij})_{i,j=0,1}\) is BA4, then
\[
 \widehat P_Q(Z_0,Z_1)
 =Z_0+\lambda[Z_1^3-3(v+q_{11})Z_1].
\]
Its independent noise risk, before any mesh limit, is
\[
 \begin{split}
 E|\widehat P_Q(S+\xi)-P(S)|^2
 ={}&q_{00}
    +6\lambda q_{01}(ES_1^2-v)
    +9\lambda^2q_{11}E(S_1^2-v)^2\\
   &+18\lambda^2q_{11}^2ES_1^2
    +6\lambda^2q_{11}^3 .
 \end{split}
 \tag{BA17}
\]
This follows from \(D P=(1,3\lambda(S_1^2-v))\), \(D^2_{11}P=6\lambda S_1\), and \(D^3_{111}P=6\lambda\).

BA17 explicitly checks two possible pitfalls. First, the noise coordinates may be correlated, so the \(q_{01}\) term cannot be dropped. Second, the fixed CP variance \(v\) need not equal \(ES_1^2\) at finite mesh; no premature Wick or cumulant cancellation is made. The complete right side is nonnegative by BA5. Bounding it by the tensor norm and the uniformly bounded second/fourth spin moments gives
\[
 \mathcal T_{P_a}(T)
 \le C_{h_{f,R},h,v,\lambda}
   \left[\frac{a^{2-p}}T+
         \left(\frac{a^{2-p}}T\right)^2+
         \left(\frac{a^{2-p}}T\right)^3\right],
\]
as required by LC5. A sixth trace moment is needed in CP's complete polynomial cost, but not to bound this cubic's noise risk.

The constants in BA1 depend on \(\beta_c,p,C_G,c,\varepsilon\), the fixed number of tests and polynomial degree, their coefficient vector, the tests' fixed support geometry and sizes, and the bulk test's fixed gap. For CP they can in particular depend on \(R,v,\lambda\), and on the chosen law through these selections. They are independent of the lattice mesh and of the finite outer radius once supports fit.

The proof is also uniform over a bounded coefficient set at fixed degree, fixed number of coordinates, and fixed tests: the finitely many derivative-moment bounds are then uniform. This observation matches PO's bounded-coefficient qualification. It does not permit unbounded minimizing coefficients, a growing number of tests, a degree tending to infinity, or a cutoff \(R=R(a)\) without additional estimates. In particular, an \(L^2\) limiting regression coefficient cannot simply be evaluated on the lattice or treated as a fixed compact smooth test.

The minimal quantitative interface is narrower than all of (P): a uniform bulk square budget BA12, a trace noise-Gram bound BA13, and bounded fixed derivative moments suffice, together with the finite Ising pin/tail estimate for \(X_a\). The source proves these from (P). No claim is made here to establish that weaker interface unconditionally for the actual model.

## 7. Compatibility with PO and the exact LC6 ordered limit

PO11 used the deterministic bound
\[
 K^{\rm osc}(X_a-P_a)\le C a^{(2-d)p-2}.
\]
PO12 therefore required
\[
 T_{a,d}^{\rm PO}=8[2+(d-2)p+\varepsilon]\log(1/a)
\]
to obtain a pure \(O(a^\varepsilon)\) tail. BO instead bounds the actual mean-square noise of a polynomial estimator, and needs no deterministic derivative supremum over the spin cube.

For \(d\ge1\),
\[
 T_{a,d}^{\rm PO}-T_a^{\rm BO}
 =8(d-1)p\log(1/a).
\]
The times agree for a linear polynomial. For the cubic they are respectively
\(8(2+p+\varepsilon)\log(1/a)\) and
\(8(2-p+\varepsilon)\log(1/a)\); the difference is \(16p\log(1/a)\). The old theorem remains correct. Tail energy is nonnegative and decreases with time, and the two different upper bounds may coexist.

The error rates must remain distinct. BO gives
\[
 O(a^\varepsilon+a^{2-p}/\log(1/a)).
\]
It is \(O(a^\varepsilon)\) when \(0<\varepsilon\le2-p\), but that simplification is not valid for arbitrary \(\varepsilon>2-p\). Thus the improvement is a smaller sufficient time with a stated vanishing two-term error, not an arbitrary pure-power error at that shorter time.

For a finite symmetric free box with full site plane \(B_M\), let \(m_{a,M}=E[X_a\mid\sigma_{B_M}]\). The exact reflection Markov identity is
\[
 D_{P,a,M}:=E|m_{a,M}-P_a|^2
 =E[X_a\theta X_a]-2E[X_aP_a]+EP_a^2.
 \tag{BA18}
\]
At fixed \(a\), the three right-side observables have finite supports. Free outer-volume convergence therefore gives a limit for \(D_{P,a,M}\). For a nonodd polynomial the squared mean must be retained:
\[
 D_{P,a,M}=I_{P,a,M}(T)+(E[X_a-P_a])^2
                  +\mathcal T_{X_a-P_a}(T).
\]
For CP's odd cubic the mean vanishes. Uniform BA1 gives the same liminf/limsup enclosure as PO15, with its error replaced by BA1. This does not require convergence of the finite-time observation process or interchange of a time integral and an outer limit.

The full finite-plane optimal linear predictor \(L_{a,M}\) has
\(\|g_{a,M}\|_{\ell^2}^2\le C_f\) by checkerboard coercivity and the bounded bulk or reflected variance. Hence on the *same homogeneous experiment* and the *same time*,
\[
 \mathcal T_{X_a-L_{a,M}}(T_a)
 \le C_f[a^\varepsilon+1/\log(1/a)].
 \tag{BA19}
\]
This is precisely the already-established LCF mechanism; no positivity of optimal coefficients is needed.

Writing \(D_L,I_L\) and \(D_P,I_P\) for the two centered complete and retained energies, the finite identity is
\[
 (I_L-I_P)-(D_L-D_P)
 =\mathcal T_{X_a-P_a}(T_a)
                  -\mathcal T_{X_a-L_{a,M}}(T_a).
 \tag{BA20}
\]
Its sign and orientation agree with LC6. The absolute error is bounded by the sum of BA1 and BA19, uniformly in \(M\).

Under the *separate* existing LP/CP premises, the fixed-\(a\) complete differences have outer limits, and along the selected same-law mesh sequence these limits tend to
\(\mathcal I_{f,h,R}=b_{f,h,R}^2/S_h-\epsilon_{f,R}^2\), for the selected coefficient \(\lambda=b_{f,h,R}/S_h\). BA20 then gives
\[
 \lim_{a\downarrow0}\liminf_{M\to\infty}(I_L-I_P)
 =
 \lim_{a\downarrow0}\limsup_{M\to\infty}(I_L-I_P)
 =\mathcal I_{f,h,R}.
 \tag{BA21}
\]
The finite difference is taken before either limit. No subtraction of unrelated limsup values is justified or used.

The order is: select the same-law subsequence and fixed CP data; take finite outer boxes to infinity at each fixed mesh; then let the mesh tend to zero along that subsequence. If testing a sequence of fixed polynomials or cutoffs, its complexity index is taken last. The constants may depend on that last index, as in PO15. No diagonal choice of growing complexity is supplied.

LC1's qualitative non-Gaussian/cubic equivalence and the inherited CP value of \(\mathcal I_{f,h,R}\) remain separate from the BO proof. LC5 neither assumes nor proves their signal is nonzero. Also, no pointwise sign for the difference of the two squared response integrands follows from BA20 or BA21.

## 8. The separate actual block-normalized spatial clock: BO27–BO39

This part of the complete BO manuscript was also checked; it is not an input to LC5.

Let \(N\ge2\) be real, \(L=\lfloor N\rfloor\), and use the existing unit convention
\[
 \Gamma_L^2
 =E_\infty\left(\sum_{x\in\{0,\ldots,L-1\}^3}\sigma_x\right)^2.
\]
The actual critical spatial infrared estimate and Corollary 5.8 give
\[
 \frac{c}{(1+|x|_\infty)^2}\le G(x)
 \le\frac{C}{1+|x|_\infty}.
\]
Here the lower bound uses \(\xi(\beta_c)=\infty\), and the nearest-neighbor dimension-three model satisfies the cited dimension restrictions. These are not assumptions on a conjectured exponent. Restricting the first block point to a central subcube and summing displacements of size a fixed fraction of \(L\) gives the lower bound; summing all displacements gives the upper bound:
\[
 cL^4\le\Gamma_L^2\le CL^5.
 \tag{BA22}
\]
For bounded \(L\), the positive diagonal covers the constants. The central-point construction is valid for the specified one-sided \(L\)-block.

For arbitrary deterministic coefficients \(g\) on a finite observed plane, conditioning on one parity of the *entire graph* makes the other parity spins independent with variances at least \(\operatorname{sech}^2(6\beta_c)\). The conditional variance of the boundary linear combination gives each parity's coefficient-square lower bound. Reversing parity and taking the larger bound yields
\[
 C_{B_M}\succeq\eta I,\qquad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{BA23}
\]
Conditioning only on half of the plane would not supply that proof. No such weakening is made in BO.

For \(X_{N,M}=\Gamma_L^{-1}\sum_x f(x/N)\sigma_x\), a fixed number of translates of the \(L\)-block covers the compact source, since \(N/L\le2\). Replace signed coefficients by absolute coefficients inside the nonnegative covariance sum, dominate by the infinite state, and apply the \(L^2\) triangle inequality to the covering block sums. This proves \(EX_{N,M}^2\le C_f\). It is a covariance comparison, not a false pointwise comparison of signed block magnetizations.

Thus the complete finite-plane linear predictor satisfies
\[
 \|g_{N,M}\|_2^2\le\eta^{-1}EL_{N,M}^2
                    \le\eta^{-1}EX_{N,M}^2\le C_f.
 \tag{BA24}
\]
Its coefficients may vary with both \(N\) and \(M\); no convergence is inferred.

The spatial rates are fixed before choosing the outer box:
\[
 r_{N,z}=1+\log(1+|z|_\infty/N)\ge1.
\]
Each finite experiment has finitely many finite rates. The proof does not construct an infinite-plane posterior or require a uniform upper bound on those rates. The source gap and the infrared kernel give
\[
 A_z(X_{N,M})
 \le C_f\frac{N^2}{\Gamma_L}(1+|z|_\infty/N)^{-1}.
\]
For \(T\ge8\),
\[
 \begin{split}
 \sum_{z\in B_M}A_z^2e^{-r_{N,z}T/8}
 &\le C_f\frac{N^4}{\Gamma_L^2}e^{-T/8}
       \sum_{z\in\mathbb Z^2}(1+|z|_\infty/N)^{-2-T/8}\\
 &\le C_f\frac{N^6}{\Gamma_L^2}e^{-T/8}
 \le C_fN^2e^{-T/8}.
 \end{split}
 \tag{BA25}
\]
The plane exponent is at least three. Inside radius \(N\) there are \(O(N^2)\) sites; outside, the bound is \(CN^3\sum_{j>N}j^{-2}=O(N^2)\). This holds for real \(N\ge2\), not merely integers. The final inequality uses \(L\ge N/2\) and BA22.

BA10, \(r_{N,z}\ge1\), and BA24 yield \(\mathcal T_L^r(T)\le C_f/T\). Consequently, for
\[
 D_{N,M}=\|E[X_{N,M}\mid\sigma_{B_M}]-L_{N,M}\|_2^2,
\]
the exact finite observation energy satisfies
\[
 0\le D_{N,M}-I^r_{N,M}(T)
 \le C_f[N^2e^{-T/8}+T^{-1}].
 \tag{BA26}
\]
Both residual terms are odd, so no mean term is omitted. At
\(T_N=8(2+\varepsilon)\log(e+N)\ge8\),
\[
 0\le D_{N,M}-I^r_{N,M}(T_N)
 \le C_{f,\varepsilon}
       [N^{-\varepsilon}+1/\log(e+N)],
 \tag{BA27}
\]
uniformly for all real \(N\ge2\) and all sufficiently large finite symmetric free boxes.

The finite Markov identity gives
\(D_{N,M}=E[X_{N,M}\theta X_{N,M}]-EL_{N,M}^2\).
The first term has an outer-volume limit at fixed \(N\); an unconditional limit of the complete optimal linear term is not proved here. Coercivity alone does not supply it. At the infrared endpoint, the bulk-to-plane covariance need not be in \(\ell^2\), and entrywise GKS monotonicity is not a positive-semidefinite ordering of covariance inverses.

Accordingly BO39 only takes limsup throughout, or liminf throughout, in the pointwise-in-\(M\) enclosure \(D_{N,M}-e_N\le I^r_{N,M}\le D_{N,M}\). Both are correct without an outer limit. BA27 provides no positive lower budget for \(D_{N,M}\).

## 9. New input, weaker hypotheses, and the unresolved boundary target

The following distinctions should be preserved in any adoption record.

| Statement | Required input | What is newly available | What remains unproved |
| --- | --- | --- | --- |
| BO8 / BA5 | Finite planted prior, independent diagonal Gaussian observations, fixed polynomial | Exact polynomial estimation risk, including correlated or singular noise coordinates | No Ising correlation statement is obtained solely from this identity |
| BO25 / LC5 | Actual (P), \(1<p<2\); fixed compact tests, bulk gap and polynomial coefficients | Smaller sufficient homogeneous observation horizon, independent of fixed degree | (P) itself at the needed \(p>1\), retained nonlinear response, growing-complexity control |
| LC6 | BO25 and existing LCF; separately LP/CP's same-law limiting defects for the final value | Same shorter interval represents the already-certified cubic improvement through ordered differences | Nonzero actual cubic signal and hidden-energy extinction |
| BO37 | Actual infrared bound and block-variance floor; finite energy; specified spatial rates | Uniform finite-box cutoff for the block-normalized complete linear residual, all real scales | Corresponding unconditional homogeneous-clock cutoff; outer optimal-plane limit; positive residual budget |

The fixed-polynomial BO cutoff is therefore usable under weaker hypotheses than the complete CP equivalence: no Riesz asymptotic, field law, analyticity, all-order limiting moments, or non-Gaussianity premise is needed for the finite uniform tail. In particular, the estimate could hold in a Gaussian limiting branch just as well. For the prescribed model, (P) with \(p>1\) is still an additional unproved assumption in this source record, so LC5 is not an unconditional resolution of the physical critical problem.

The spatial clock helps with a different obstruction. At \(p=1\), the homogeneous bulk square envelope has a logarithmic far-plane divergence. BO33 removes it by assigning faster observation rates to distant sites. The conditional mean at infinite observation time is still the complete microscopic boundary mean, but the finite-time experiment and its retained energy are different. One cannot use BO37 to claim that the old homogeneous-clock integrals satisfy the same unconditional estimate.

Finally, the observation time \(T\) here is an auxiliary statistical time. It is neither the heat time in gaussian-linear-heat nor a physical relaxation time of the Ising model. The polynomial estimator's heat-operator notation also refers only to Gaussian noise deconvolution on a finite-dimensional test vector.

## 10. Final adoption boundary

This audit accepts BO1–BO39 at their exact stated scope and validates LC5–LC6's use for each fixed CP cubic. It records a quantitative improvement to the observation interface and a separate unconditional spatial-clock cutoff. It does not claim a fresh proof of the historical CP/LP/trace/rotation/Lee–Yang stacks.

A small omitted tail leaves the retained interval unresolved. In particular it does not yield a nonzero same-law fourth cumulant, a strict macroscopic nonlinear prediction gain, approximation of the microscopic conditional mean by the continuum trace algebra, or vanishing of the hidden term in CP28. It does not settle the original fixed-power, full-sequence, non-Gaussian conformal-limit objective.

The existing longer PO and CP statements remain mathematically valid and need not be rewritten. A later own-unit use can cite the pinned BO improvement with its explicit fixed-data condition and two-term error. The original manuscripts and the earlier six-file latest51 audit remain untouched.


## Publication adoption and reading record

The root read all 499 lines of the frozen source memo. Its exact prepublication identity is SHA256 6d48120019389d85230004d6fe9377fa609bafe29b8f8df90e8fda081f66f6d0, Git blob 64d97bb660f911cb1f12c32338a55ccfd4b40269. All preceding mathematical text is preserved; only the explicitly listed problem-link relocation, if applicable, and this adoption note differ. Scratch paths in the historical text identify the investigated byte objects, not permission to edit another unit. Fixed repository commits and blobs remain the source references.

BO 全部新证明、独审和晚到 cubic 来源；明确 fixed-degree clock、原 Gaussian source 的 inhomogeneous clock 与各自量词。

Fixed source boundary: https://github.com/TheorySwampland/ising-model/tree/51ea0d8c3636658305fb05c16408190c48a5e922 . Later peer changes are not silently folded into this frozen reading.
