# The original actual fourth-tensor bound on the cyclic-hub family

2026-10-12 UTC. Ising 3.3.5. Author: /root (Lacia). Candidate label: CHU-author-v1. This is a separate application of the previously adopted finite cactus theorem to the exact CHD family, together with an explicit explanation of why the original deletion marks do not transfer through its latent-tree representation. It is not a new proof of the cactus theorem and does not alter the frozen CHD manuscript. This complete candidate requires its own complete independent nonauthor review.

## 1. Statement in the unchanged CHD experiment

Take exactly the finite graph, couplings, full source and prescribed rates of CHD-author-v1: N ordinary leaves joined to vertex 0, the triangle on 0,1,2, all edge couplings J=(log 3)/2, all source weights w_i=1, and
\[
N\ge2,\qquad q_i=q_N=\frac6{3N+14},\qquad
s_i=\sqrt{q_N}\sigma_i,\qquad
X_N=\sum_i\sigma_i.
\tag{CHU1}
\]
Every original vertex is observed. In the actual experiment,
\[
O_i(t)=t\sqrt{q_N}\sigma_i+B_i(t),\qquad
h_i(t)=\sqrt{q_N}O_i(t),
\]
where the Brownian noises are independent of each other and of the original spin sample. Let \(P_{N,t}\) be this actual endpoint law, also used by CHD.

For any deterministic vector \(a=(a_i)_{i\in\Lambda_N}\) with \(0\le a_i\le1\), write \(X_a=\sum_i a_i\sigma_i\) and define
\[
\mathcal E_N(t;a)
=E_{P_{N,t}}\sum_{i,j,k\in\Lambda_N}
 |\kappa_{4,h(t)}(X_a,s_i,s_j,s_k)|^2,\qquad
T_{0,N}=\sum_{i,j,k}
 |\kappa_{4,0}(X_N,s_i,s_j,s_k)|^2.
\tag{CHU2}
\]
All triples are ordered and all repeated physical indices are included. The subordinate source selects an observable; it changes neither the prior, the original rate, nor the actual record.

**Proposition.** For every \(N\ge2\), every finite \(t\ge0\), and every such deterministic \(a\),
\[
\boxed{\qquad
\mathcal E_N(t;a)\le(1+6\sqrt t)^2T_{0,N}.
\qquad}
\tag{CHU3}
\]
Here \(T_{0,N}\ge4q_N>0\). Thus for each fixed finite t the ratio is bounded uniformly over all N and all indicated subordinate sources, even though the connected graph size and hub degree grow.

If \(V_N=E_0X_N^2\) and \(J_{3,N}=T_{0,N}/(6V_N)\), then \(V_N>0\) and division by the unchanged original \(6V_N\) yields
\[
\frac{\mathcal E_N(t;a)}{6V_N}
\le(1+6\sqrt t)^2J_{3,N}.
\tag{CHU4}
\]
No latent-source variance replaces this original denominator.

The quantitative bound is an application of the already adopted CA5, not a new all-graph estimate. Combining this proposition with the separately reviewed CHD conclusions shows that the fixed-pair obstructions occur in a family on which the original actual relative fourth upper is valid with an N-independent coefficient.

## 2. Complete check of the inherited cactus theorem's hypotheses

The only cycle block of this graph is the triangle on 0,1,2. Every edge from the hub to an ordinary leaf is a bridge. The graph is a finite connected simple cactus with finite ferromagnetic couplings and zero initial field, as required in CA1.

Since every q_i is strictly positive, the original observation support is all physical vertices. Its minimal block–vertex incidence subtree therefore contains every physical vertex and every block. The unique cycle has exactly three retained physical ports; bridges have two. Thus CA2 is satisfied for every N, not merely for a fixed observation truncation. The retained set R equals the whole original vertex set. The original-source projection P of CA11 consequently acts as the identity on all original coefficients.

CHD's explicit row sums are
\[
F_0=\frac N2+\frac73,\qquad
F_1=F_2=\frac N3+\frac73,\qquad
F_r=\frac N4+\frac{23}{12}
\]
for ordinary leaves r. Their maximum is \(F_0=(3N+14)/6\), so the rate in CHU1 is exactly the original \(q_N=1/\max_iF_i\), and \(q_NF_i\le1=w_i\) at every original vertex. This verifies CA3 without retuning any rate.

For \(t>0\), put \(Y_i(t)=O_i(t)/\sqrt t\). It has exactly the CA4 channel law
\[
Y_i(t)=\sqrt t\,s_i+Z_i,\qquad
h_i(t)=\sqrt{tq_N}\,Y_i(t).
\]
At t=0 the field is zero and the direct endpoint convention applies. Multilinearity of a cumulant gives
\[
|\kappa_{4,h}(X_a,s_i,s_j,s_k)|^2
=q_N^3|\kappa_{4,h}(X_a,\sigma_i,\sigma_j,\sigma_k)|^2.
\]
Therefore both sides of CHU3 are precisely the unnormalized quantities in CA5 for this original graph, source, rates and actual output. Applying CA5 once proves CHU3 for every finite t. Its constant is independent of degrees and size; no rate, spectral or small-time premise beyond the stated CA tensor theorem is added.

For positivity of the denominator, \(\sigma_0^2=1\) and spin-flip symmetry imply
\[
\kappa_{4,0}(X_N,\sigma_0,\sigma_0,\sigma_0)=-2F_0.
\]
Consequently the retained ordered diagonal contributes
\(4q_N^3F_0^2=4q_N\), proving \(T_{0,N}\ge4q_N>0\). Nonnegative correlations and their unit diagonals also give \(V_N\ge N+3>0\). Dividing the unnormalized inequality by the same original \(6V_N\) proves CHU4. This uses no normalized auxiliary variance.

The same interpretation holds for the complete finite Brownian record up to t. Conditional on a spin, the endpoint likelihood is \(\exp\{O_t\cdot s-t\|s\|^2/2\}\). The norm \(\|s\|^2=q_N(N+3)\) is deterministic. Subtracting the linear interpolation to the endpoint leaves a Brownian bridge independent of both the endpoint noise and the spin. Hence the endpoint is sufficient for the complete record. This changes no actual expectation in CHU2; it is a finite-model fact, not an infinite-volume passage.

## 3. Explicit full-law tree representation

For clarity, the CA construction can be written explicitly here. Replace the three triangle edges by a new latent center z joined to 0,1,2, with each new transmission
\[
\eta=\sqrt{\frac23},\qquad K=\operatorname{atanh}\eta<\infty.
\tag{CHU5}
\]
Retain every ordinary edge 0–r with its original J. The resulting augmented graph is a finite tree. Give z zero source weight and zero observation rate; keep all original physical source coefficients and rates unchanged.

The original isolated triangle has all three pair correlations \(2/3\). Its zero-field law is therefore
\[
\frac18\left(1+\frac23\sigma_0\sigma_1
+\frac23\sigma_1\sigma_2+\frac23\sigma_2\sigma_0\right).
\]
Indeed global spin flip removes odd Fourier coefficients, and the remaining coefficients on three binary variables are exactly these pair correlations and the constant term. Summing a fair center with three transmissions \(\eta\) gives the same law:
\[
\frac1{16}\sum_{\zeta=\pm1}
 \prod_{i=0}^2(1+\eta\zeta\sigma_i)
=\frac18\left(1+\frac23\sum_{0\le i<j\le2}\sigma_i\sigma_j\right).
\tag{CHU6}
\]
The corresponding unnormalized boundary weights differ only by a positive constant independent of the physical spins. Multiplying by all the unchanged leaf edge factors and summing the center therefore preserves the entire original physical prior, not only its pair correlations.

Tilting by any real fields on the original physical vertices preserves this marginal identity because the latent field is zero and the tilt depends only on the physical spins. Sampling those same spins and using the same Brownian noises preserves the complete original actual record. In particular the source, its original variance, all physical initial and posterior cumulants, and the ordered tensor in CHU2 coincide.

At physical vertices the tree has the same \(F_i\), so adaptation remains \(q_NF_i\le1\). At z it is \(0\le0\). Every tensor term involving z has zero observation weight. These facts describe the exact finite representation underlying this CA5 application. No additional quantitative input or independent new TP review is asserted by spelling it out.

## 4. The original deletion mark and likelihood are not preserved

Equality of the complete physical spin law does not identify the operation of deleting a physical vertex in two different interaction graphs. This distinction can be computed exactly for CHD's offending original component \(C=\{0\}\).

In the original graph, deleting 0 leaves the edge 1–2 with transmission \(1/2\). In the augmented tree, deleting the same physical vertex while keeping the new center leaves the path 1–z–2 with correlation \(\eta^2=2/3\). All ordinary leaves are isolated in both deleted graphs.

The full physical correlation between 1 and 2 is \(2/3\) in both original and augmented full models. Thus the physical (1,2) entry of the initial weighted deletion matrix is
\[
(B_C^{\rm original})_{12}
=q_N\left(\frac23-\frac12\right)=\frac{q_N}{6},
\qquad
(B_C^{\rm augmented})_{12}
=q_N\left(\frac23-\frac23\right)=0.
\tag{CHU7}
\]
No PSD order or higher-cumulant comparison is used in this calculation.

Likewise let \(\zeta_\Lambda(h)\) be their common full physical MGF, and give the latent vertex zero field. The original complement MGF has the pair factor
\(\cosh h_1\cosh h_2+\frac12\sinh h_1\sinh h_2\);
the augmented complement has instead the coefficient \(2/3\). Each has the same product of \(\cosh h_r\) over ordinary leaves. Therefore, for the deletion likelihoods defined with each graph's own induced complement,
\[
R_C^{\rm augmented}(h)-R_C^{\rm original}(h)
=\frac{\frac16\sinh h_1\sinh h_2
        \prod_{r\in\mathcal O_N}\cosh h_r}
       {\zeta_\Lambda(h)}.
\tag{CHU8}
\]
It is nonzero whenever \(h_1h_2\ne0\). For opposite signs it is negative; no pointwise ordering is inferred. The original repeated-root current distribution and its Gram weights also cannot be substituted by the augmented tree's merely from full-law equality: the fixed matrices and complement likelihoods in those representations already differ as CHU7–CHU8 show.

This is why the inherited cactus theorem can pay the original actual fourth tensor here without proving a transfer of the original fixed-current-mark likelihood mass or the original MC9 remainder. The tensor theorem operates on equality of the full physical posterior law. It does not declare the two graph deletion operations to be equal.

## 5. Relation to the separately reviewed CHD obstruction and limits

For each fixed \(0<t<1/4\), CHD proves that on this same family the admissible original singleton deletion has \(M_N=q_N\to0\), \(\tau_N\to1/4\), a same-pair self-score expectation tending to \(\gamma_t>0\), and a pair likelihood mass tending to a number strictly larger than one. Those original quantities are unchanged here. Their offending original Gram atom has exponentially small weighted contribution, as CHD20 states.

CHU3 simultaneously proves the N-independent original actual fourth upper on this family. The assertions concern different mathematical objects and coexist. This strengthens the scope statement from “the bad atom does not prove an original-average counterexample” to “the entire original actual tensor on this family has the stated uniform upper by an existing theorem.”

Nothing here proves general marked-cluster stochastic domination, general MC9, a comparison of moving and fixed deletion Hessians, or any assertion that their original Gram masses agree after introducing the center. It does not transfer the family into the bounded-degree three-dimensional model. The ordinary leaf count and hub degree grow, while the only cycle remains a three-port cactus block. A fully observed four-cycle and the multiple-cycle blocks of the cubic lattice remain outside this CA argument. No sequence of these graphs is identified with the original real-R or lattice-mesh sequence.

The imported quantitative theorem is CA5 at its exact previously adopted identity, with its existing complete CA review and explicitly inherited TP5 ancestry. Root has freshly read all 413 LF of the canonical CA body and all 278 LF of its complete canonical review, as well as the exact TP statement in LF 1–100. The TP main/review were fetched for identity and interface checks; no fresh complete TP body or review reading is claimed. Root's old authorship of TP and coauthorship of CA does not create an independent review vote here.

Root also freshly read the entire CHD body (556 LF), source (119 LF), freeze (64 LF), complete independent review (290 LF), and separate author reception (62 LF). Their exact current statements are reused only with those stated source and geometry boundaries. No source from another unit or new primary paper is a premise of this candidate.

All derivations here are analytic. No mathematical program, simulation, quadrature, symbolic checker or new numerical proof test was run. File and hash operations are metadata only. This separate body, source ledger and freeze are new scratch artifacts; all prior frozen mathematical files and canonical repository items remain unchanged. A new complete nonauthor review must assess every claim above before adoption. The original non-Gaussian conformal scaling-limit goal remains **OPEN**.
