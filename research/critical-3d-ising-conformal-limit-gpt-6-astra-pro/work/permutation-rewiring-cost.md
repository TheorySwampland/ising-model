# Deterministic finite spin rearrangements: an original-law rewiring cost

**Unit:** Ising 3.3.1. **Sole author:** `/root/plane_core_successor`.
**Status:** PRC-v1 author candidate; no independent review or adoption is recorded here.
**Read-only source baseline:** `2357f8fbbbb5468d89aedec30daad9b3ff01d0c1`, 2026-10-13 UTC.

## 0. Result and exact target boundary

This note tests one particular proposed O5 comparison: approximate a spatial change by a deterministic finite permutation of the original spins and compare its **complete microscopic law** to the original critical law. It proves that any genuinely changed finite permutation has a uniformly positive full-law distance, and that changing many graph edges makes the Hellinger affinity exponentially small. The comparison uses the actual original critical free state, with no exponent, one-bump bound, scaling limit, CFT, stress tensor, or numerical critical-temperature input.

This is a method boundary, not a failure of rotation or conformal covariance. An explicit finite-cube quarter turn has area-order full-law separation while its entire interior marginal and its entire exterior marginal are each exactly unchanged. In particular the theorem does not give a lower bound for any coarse observation or Ward insertion. The original fixed-power, full-real-mesh field target is unchanged and O1–O5 remain open.

## 1. Actual spin permutation and its normalized density

Let \(E\) be the unoriented nearest-neighbor edge set of \(\mathbb Z^3\), let \(0<\beta<\infty\), and let \(\mu=\mu^f_\beta\) be the original zero-field free state. The intended application is exactly \(\beta=\beta_c\). Let \(\pi\) be a bijection of \(\mathbb Z^3\) that fixes all but finitely many vertices, and set

\[
(T_\pi\sigma)_x=\sigma_{\pi^{-1}x},\qquad
\nu_\pi=(T_\pi)_*\mu,\qquad E_\pi=\{\{\pi x,\pi y\}:\{x,y\}\in E\}.
\tag{PRC1}
\]

Both graphs have degree six. The support \(S=\{x:\pi x\ne x\}\) is finite and invariant under \(\pi\). Every changed edge has an endpoint in \(S\), and

\[
M_\pi:=|E\setminus E_\pi|=|E_\pi\setminus E|<\infty,\qquad
B_\pi(\sigma)=\beta\left(\sum_{e\in E_\pi\setminus E}\sigma_e-\sum_{e\in E\setminus E_\pi}\sigma_e\right).
\tag{PRC2}
\]

Here \(\sigma_{\{x,y\}}=\sigma_x\sigma_y\). The equality of the two cardinalities follows by applying \(\pi\) to the finite set of edges having an endpoint in \(S\); all other edges are fixed as a set.

The exact normalized density and response are

\[
\boxed{\quad \frac{d\nu_\pi}{d\mu}=e^{B_\pi},\qquad \mu e^{B_\pi}=1,\qquad
\mu[(e^{B_\pi}-1)F]=\mu[F\circ T_\pi-F].\quad}
\tag{PRC3}
\]

These identities include the normalizer; it is one because this is an actual change of variables, not an arbitrary coupling tilt. In a finite free box containing \(S\) and all its original neighbors, \(T_\pi\) permutes the whole configuration set. The transformed Hamiltonian is the same positive coupling \(\beta\) on \(E_\pi\), with change \(B_\pi\). Its partition function equals the original one by the bijection. At fixed \(\pi\), the change is a bounded cylinder function, so the finite identity passes to the specified free outer limit. Cylinder tests determine the measure identity, which then extends to bounded measurable tests and to integrable tests on the two sides. No uniqueness of an inhomogeneous state is assumed.

In particular \(\mu\) and \(\nu_\pi\) are mutually absolutely continuous and

\[
|B_\pi|\le2\beta M_\pi.
\tag{PRC4}
\]

The transformed graph may have long edges in the original coordinates. It is explicitly the image graph of the original one, not a replacement claim that these are original-coordinate NN interactions. Formula PRC3 and the Gibbs conditional laws on that precise graph are what will be used.

## 2. A uniform two-spin distinction

Consider any pair of selected vertices \(u,v\) joined by an edge of \(E\setminus E_\pi\). Condition on the spins outside the union of all selected pairs, and suppose no edge in \(E\cup E_\pi\) joins two different selected pairs. The two conditional probabilities on this pair then have the forms

\[
p(s,t)=\frac{e^{\beta st+hs+kt}}{Z},\qquad
q(s,t)=\frac{e^{h's+k't}}{Z'},\qquad s,t\in\{-1,1\},
\tag{PRC5}
\]

where \(|h|,|k|,|h'|,|k'|\le6\beta\). The second law is a product because \(\{u,v\}\notin E_\pi\); conditioning retains its actual external fields. There is no replacement of those fields by zero or by their mean.

Set the explicit constants

\[
\epsilon_\beta=\tfrac14e^{-26\beta},\qquad
d_\beta=\epsilon_\beta^2(e^{4\beta}-1),\qquad
\rho_\beta=\sqrt{1-d_\beta^2/4}\in(0,1).
\tag{PRC6}
\]

Indeed the exponent in the first law has absolute value at most \(13\beta\), so each of its four probabilities is at least \(\epsilon_\beta\). Its exact odds ratio yields

\[
p_{++}p_{--}-p_{+-}p_{-+}
 =p_{+-}p_{-+}(e^{4\beta}-1)\ge d_\beta>0,
\qquad q_{++}q_{--}-q_{+-}q_{-+}=0.
\tag{PRC7}
\]

The determinant is Lipschitz with constant one for the \(\ell^1\) distance on the four probabilities: expand each of the two product differences, and bound each remaining probability by one. Thus \(\|p-q\|_{\rm TV}\ge d_\beta/2\), where TV is half the \(\ell^1\) distance. If \(A(p,q)=\sum\sqrt{pq}\), Cauchy–Schwarz gives

\[
\|p-q\|_{\rm TV}
\le\tfrac12\left[\sum(\sqrt p-\sqrt q)^2\sum(\sqrt p+\sqrt q)^2\right]^{1/2}
=\sqrt{1-A(p,q)^2}.
\tag{PRC8}
\]

Consequently \(A(p,q)\le\rho_\beta\), uniformly in every external spin pattern. The constants are legal: \(0<d_\beta<e^{-48\beta}/16<1\). This proof needs no lower bound on the changed-law external-field probabilities and no correlation inequality.

## 3. Many conditional witnesses and the full-law estimate

Let \(H=(\mathbb Z^3,E\cup E_\pi)\); its maximum degree is at most \(D=12\). There is an induced matching of lost edges with size

\[
m\ge M_\pi/[2D(D+1)]=M_\pi/312.
\tag{PRC9}
\]

Here induced means that the selected edges have disjoint endpoints and no \(H\)-edge joins endpoints of two different selected pairs. To prove the bound, select one still available lost edge \(\{u,v\}\), then discard every remaining lost edge having an endpoint in \(N_H[u]\cup N_H[v]\). That set has at most \(2(D+1)\) vertices, incident to at most \(2D(D+1)\) candidate edges. Repeat until none remain. Each step removes at most 312 candidates and enforces exactly the claimed separation. This is a finite combinatorial proof, not an enumeration or executed algorithm.

Let \(V\) be the \(2m\) selected vertices and condition on the complete exterior record \(\sigma_{V^c}\). Under \(\mu\), the conditional law on \(V\) is the product of the actual \(p\)-laws in PRC5. Under \(\nu_\pi\), it is the product of the actual \(q\)-laws. This follows from the two precise Gibbs specifications: no interaction joins different selected pairs in either graph. It does not assert any unconditional independence of these pairs.

Write \(\mathfrak a(\mu,\nu)=\int\sqrt{d\mu\,d\nu}\). Disintegrate over \(V^c\), using \(\mu_{V^c}+\nu_{V^c}\) as a dominating exterior measure. The two exterior marginals are equivalent by PRC3, and their conditional laws have the displayed Gibbs versions. Conditional affinity factors over the pairs. The uniform bound PRC8 therefore gives

\[
\mathfrak a(\mu,\nu_\pi)
\le\rho_\beta^m\,\mathfrak a(\mu_{V^c},(\nu_\pi)_{V^c})
\le\rho_\beta^m.
\tag{PRC10}
\]

This calculation retains the actual, generally different exterior laws. Their affinity is bounded by one, not replaced by equality of those laws.

Put \(c_\beta=-\log\rho_\beta/312>0\). PRC3–4 also imply \(\mathfrak a=\mu e^{B_\pi/2}\ge e^{-\beta M_\pi}\). The result is

\[
\boxed{e^{-\beta M_\pi}\le\mathfrak a(\mu,\nu_\pi)\le e^{-c_\beta M_\pi},
\qquad \|\mu-\nu_\pi\|_{\rm TV}\ge1-e^{-c_\beta M_\pi}.}
\tag{PRC11}
\]

For the TV step, \(1-\|\mu-\nu\|_{\rm TV}=\int\min(d\mu,d\nu)\le\mathfrak a(\mu,\nu)\). At \(M_\pi=0\), all three relevant quantities have their exact equality values \(\mathfrak a=1\), TV=0, and the entropies below equal zero.

Both relative-entropy directions satisfy

\[
\boxed{2c_\beta M_\pi\le\min\{D(\mu\Vert\nu_\pi),D(\nu_\pi\Vert\mu)\}
\le\max\{D(\mu\Vert\nu_\pi),D(\nu_\pi\Vert\mu)\}\le2\beta M_\pi.}
\tag{PRC12}
\]

No ordering between the two divergences is asserted. To check the lower bound, Jensen gives \(\log\mathfrak a=\log\mu e^{B_\pi/2}\ge\mu B_\pi/2=-D(\mu\Vert\nu_\pi)/2\); repeat with the laws reversed. Use PRC11. The upper bound follows from \(|B_\pi|\le2\beta M_\pi\) and the exact log-density. All logarithms are natural and all divergences are finite at each fixed permutation.

The exact forward entropy can alternatively be recorded without estimating a correlation difference:

\[
D(\mu\Vert\nu_\pi)
=\beta\left[M_\pi G(e_1)-\sum_{\{u,v\}\in E_\pi\setminus E}G(v-u)\right].
\tag{PRC13}
\]

Here \(G(z)=\mu(\sigma_0\sigma_z)\), and only the original translation/cubic symmetries enter. No termwise monotonicity in the geometric distance is asserted. PRC12 proves a bound on this aggregate using the local conditional argument instead.

In particular, along any sequence of deterministic finite permutations, full-law TV convergence to zero forces \(M_\pi=0\) eventually. In fact a finite-support graph automorphism of the cubic lattice is the identity. For a vertex \(x\), choose \(L\) so large that \(\pm Le_i\) are fixed and are beyond every coordinate of both \(x\) and \(\pi x\). A graph automorphism preserves graph distances. The difference between its distances to \(-Le_i\) and \(+Le_i\) is \(2x_i\), and also \(2(\pi x)_i\); hence every coordinate is fixed. Thus TV convergence to zero in this particular deterministic-permutation class requires the identity permutation eventually.

## 4. Exact area example with unchanged interior and exterior marginals

For an integer \(R\ge1\), let \(C_R=[-R,R]^3\cap\mathbb Z^3\) and define

\[
\pi_R(x_1,x_2,x_3)=(-x_2,x_1,x_3)\quad(x\in C_R),\qquad
\pi_R(x)=x\quad(x\notin C_R).
\tag{PRC14}
\]

It is a genuine finite permutation. Interior edges are preserved as a set by the quarter turn and exterior edges are fixed. There are \(6(2R+1)^2\) crossing edges. An outside endpoint of such an edge has exactly one neighbor in \(C_R\). The edge therefore remains an original NN edge under the permutation precisely when its inside endpoint is fixed by the quarter turn. The fixed axis meets the cube boundary at \((0,0,\pm R)\), giving exactly two retained crossing edges. Hence

\[
M_{\pi_R}=6(2R+1)^2-2.
\tag{PRC15}
\]

PRC11–12 prove area-order bounds on minus log affinity and on both full-spin entropies, and \(\|\mu-\nu_{\pi_R}\|_{\rm TV}\to1\).

Nevertheless the complete interior marginal is exactly unchanged:

\[
(\nu_{\pi_R})_{C_R}=\mu_{C_R},\qquad
(\nu_{\pi_R})_{C_R^c}=\mu_{C_R^c}.
\tag{PRC16}
\]

The second equality is pointwise because the permutation fixes the exterior. For the first, any observable depending only on \(C_R\) transforms exactly as it would under the global lattice quarter turn. The original free state is invariant under that global turn: invariant centered free cubes pass this symmetry to the specified free limit. Thus all bounded interior observables have the same expectations. This is an unconditional marginal statement, not equality of the interior conditional laws given the exterior, and not equality of mixed inside/outside observations.

For any real physical mesh \(a>0\), any deterministic normalization \(b_a\), and any finite family of compact probes whose nonzero lattice samples all lie in \(C_R\), the joint laws of \(b_a\sum_x f(ax)\sigma_x\) under these two states are therefore equal. This includes the prescribed \(b_a=c a^{3-\Delta}\) without asserting existence or correctness of \(c,\Delta\). It also includes arbitrary bounded functions of these vectors. The example gives no field convergence and says nothing comparable for arbitrary noncubic rotations. It shows inside the actual model why a full-spin separation estimate cannot be pushed down to a field-observation separation estimate.

## 5. Relation to the existing Ward work and exact remaining gap

The following are prior results, not new results of PRC.

* Unit 3.3.10 BW1–30 already gives exact finite NN metric Hessians, finite-parameter tensor response formulas, and a two-leg stability budget for a bounded total coupling change. Its raw dense signed Ward response remains unpaid. Its full main and full review were read.
* Unit 3.3.7 LW1–35 already derives the corrected local contact score, a controlled original pure-power Boolean remainder, and the non-tight raw contact sector. No new single-spin contact identity is claimed here. Its full main and full review were read.
* Unit 3.3.10 E4–28 already gives the adjacent exchange and oriented plaquette RN identities with their controlled source action. PRC3 is the general elementary permutation change-of-variables fact behind these prior local formulas, not a new Ward identity. The exchange main and complete review were read.
* Unit 3.3.10 G1–30 pays local geometric calibration errors and proves a finite-box density obstruction for SCT permutations. Its \(O(a)\) full-law estimate changes each existing coupling by \(O(a^4)\). PRC instead changes the actual edge set with fixed coupling \(\beta\), and does not contradict that estimate. The geometric main and complete review were read.
* The existing original-unit TA1–11 proves planar signed-twist affinity separation using deletion free energy and a prism input. PRC does not reprove its signed-twist result or use its prism/infrared estimate. The present positive-graph rewiring estimate uses uniform conditional pair distinctions and an induced matching. Both TA main and its complete review were read; the older prism primary chain is not inherited.
* Unit 3.3.3 MD1–24 already keeps actual local records and normalizers in downward-defect transport and explains why full microscopic records cannot be discarded. Its main and complete review were read. Its quantitative transport premises are not used in PRC.
* The base unit's projected-Ward manuscript was read in full as a scope comparison: projection can remove the large raw score norm while leaving the symmetry response unproved. No new audit of its all-order rotation ancestors or separate review chain is claimed here. Likewise the SCT-flux main and complete review were read for the existing conditional shell boundary, without adopting a stress-existence premise.

The new bounded candidate is PRC5–16 for deterministic finite positive-edge rewiring of the original spin law. It excludes full microscopic TV closeness as an intermediate criterion for nontrivial deterministic finite permutations. It does **not** exclude comparison after a fixed observation, random mixtures of permutations, finite coupling changes of vanishing amplitude, a correct coarse-graining construction, or a correctly calibrated stress/Ward argument. Mixture averaging need not preserve any of the lower bounds proved for an individual permutation.

In particular, PRC supplies no source-dependent angular cancellation, no common nonzero stress normalization, no trace/virial estimate, and no vanishing signed SCT shell. The existing local identities plus the present rewiring bound do not make those quantities vanish. A route continuing from local rearrangements must control the actual transformed **observations** or their signed insertions; it cannot obtain that control by asserting convergence of the complete spin laws in the deterministic-permutation class considered here. This is a specific original-model obstruction to that comparison, not an abstract sufficient criterion and not a resolution of O5.

## 6. Proof and source administration

All new derivations above were done by hand. No mathematical program, CAS, simulation, enumeration, source checker, or received helper was executed or used as evidence. Source copies were fetched through read-only GitHub and verified bytewise. Exact source identities, full versus bounded reading domains, historical/primary boundaries, and the current-main navigation limitations are recorded in the separate personal ledger. The root supplied only the target, source-scope constraints and task order; no new formula or repair was supplied by root or another agent. No unfrozen proof was sent to a potential reviewer.

Every finite permutation is handled first at a fixed finite support, then in the specified infinite free state, and only then along a growing family. The direct conditional proof also holds on the infinite configuration space because it conditions on a finite selected set with its complete exterior retained. There is no growing-support exchange of a free outer limit, no zero-coupling modification of the original state inside PRC5, and no new critical hypothesis. Independent complete review is still required before this candidate is adopted.
