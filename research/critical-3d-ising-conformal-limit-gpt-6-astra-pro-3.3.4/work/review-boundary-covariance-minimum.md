# Independent review of the boundary covariance minimum

2026-10-08 UTC, batch 12. Reviewer: root, not the author of the candidate. **Verdict: PASS for BC1–BC38 with exactly the hypotheses and limits stated below.** The full [candidate proof](boundary-covariance-minimum.md), its complete exact checker and its complete result were read. Root independently reconstructed the agreement allocation, the partition-set comparison, the mixed/all-positive FK ratio and the actual-boundary consequences. No assumption that a continuum stress tensor or a critical exponent exists is used.

## 1. Exact binding and scope

The reviewed artifacts are:

| Artifact | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| work/boundary-covariance-minimum.md | 23740 | ad8dbc54f98d13e15ee43c22ecceaa72921e89114fba126dda1224c46feb46aa | 1891777ef354c4a444e888a54468d2317ee91234 |
| check/boundary_covariance_minimum.py | 10545 | cb285272688dd3b783da77a6ef0c1d8b05de1f652fb183568ac9d93d4c20c7f6 | f02f760d37cb107cf9a184e6cab766bf709f1549 |
| check/boundary_covariance_minimum_result.json | 3464 | 31846748ec980a4f9f83d98253d7488eabdf24d1548b140707ca36cc7c46b7e2 | 2c3acdc8880f025ca7be9d9c98e398530eb7bbdd |

The main theorem is an entrywise covariance comparison on an arbitrary finite two-body ferromagnet, at fixed couplings and fixed pin locations:
\[
 \operatorname{Cov}_{+}(\sigma_x,\sigma_y)
 \le\operatorname{Cov}_{\tau}(\sigma_x,\sigma_y).
\]
The free zero-field upper bound is inherited from the explicitly identified DSS theorem. The equivalent absolute-field lower comparison, all-source-positive two-port consequence and the general-boundary budgets are included in this review.

The old [two-port note](boundary-quadratic.md) was read at the relevant original definitions and BC's derivation was checked afresh rather than inferred from its earlier partial theorem. That old file remains unchanged: its 23245-byte identity has SHA-256 aa2c5820972f4e88abd2dea85e50105047ea1941643b93c27ae0bb9cdba82124 and Git blob 680d75e9ec0f6112f7c2bdabb0d48bf55a497f6a. Its historical three-degree qualification is superseded only where this new finite proof applies.

## 2. The allocation is for two samples at one fixed boundary

For two independent samples with the same fixed boundary, write
\(s=(\sigma+\sigma')/2\) and \(q=(\sigma-\sigma')/2\).
For each free vertex, exactly one of \(s,q\) is nonzero. Every boundary spin is in the agreement sector. The edge energy satisfies
\[
 J_{ij}(\sigma_i\sigma_j+\sigma'_i\sigma'_j)
 =2J_{ij}(s_i s_j+q_iq_j).
\]
Thus cross-sector edges have physical weight one. Given the agreement set \(A\), the agreement spins have pins \(\tau\), the disagreement spins have no field, and both systems have doubled couplings on their respective induced graphs.

The map between the two replicas and this allocation is one-to-one. Accordingly the exact allocation weight is
\[
 Z_A^\tau Z_{D\setminus A}^0.
\]
There is no missing multiplicity or boundary-density quotient in this formula. Edges inside the pinned set are included and give a sign-dependent constant factor; it cancels only where a ratio or normalized law actually allows it to cancel.

The covariance identity is also exact:
\[
 \operatorname{Cov}_{\tau}(\sigma_x,\sigma_y)
 =2E_{\pi^\tau}
       \left[\mathbf1_{\{x,y\notin A\}}G_{D\setminus A,2J}^0(x,y)\right].
\]
For a repeated query \(x=y\), this is \(2P_{\pi^\tau}(x\notin A)=1-(E_\tau\sigma_x)^2\). If a queried vertex is pinned the formula is zero. The observable \(F_{xy}(A)\) is decreasing because enlarging \(A\) shrinks the disagreement graph and free ferromagnetic correlations decrease.

This fixed-boundary construction does not encounter the reciprocal partition factor in an unfixed actual-boundary replica. BC correctly distinguishes these two operations.

## 3. Independent check of the allocation FKG condition

The proof through positive insertion ratios is valid. For a partition function \(L(A)\) with fixed nonnegative fields and pair couplings, adding \(i\) produces
\[
 L(A\cup\{i\})/L(A)
 =E_A\,2\cosh(h_i+\sum_{j\in A}K_{ij}\sigma_j).
\]
Expansion in \(\tanh K_{ij}\) has nonnegative coefficients; odd subsets carry the additional nonnegative factor \(\tanh h_i\). Every spin-product expectation in that expansion is nonnegative by GKS. Adding vertices with their fixed nonnegative fields and then adding nonnegative couplings increases the old moments by GKS. It also contributes only nonnegative additional terms and factors at least one. Hence the insertion ratio is increasing with the previously present set.

Multiplying insertion-ratio comparisons along a common order of \(A\setminus C\) gives
\[
 L(A)L(C)\le L(A\cup C)L(A\cap C).
\]
The positive pinned boundary becomes fixed nonnegative fields in the agreement graph, so this applies to \(Z_A^+\). It also applies to the zero-field partition on the complement. Complementation reverses inclusion but exchanges the two union/intersection arguments together, preserving this lattice inequality. Their product therefore satisfies FKG.

As a separate consistency check, one can embed all free vertices from the beginning and turn induced edges on from zero. Log-partition supermodularity follows from nonnegative covariances of the ferromagnetic interaction monomials; induced edge sets obey the needed intersection relation and the union inclusion. The insertion proof in the main is more explicit and needs no additional input.

## 4. The FK compatibility event retains real edges

This is the main logical point of the review. At doubled coupling,
\[
 e^{2J_e s_i s_j}
 =e^{-2J_e}\bigl(1+(e^{4J_e}-1)\mathbf1_{s_i=s_j}\bigr).
\]
For a chosen real-edge configuration, each component not touching a pin has two sign choices; a component touching pins has one choice exactly when all its pinned signs agree. The common physical edge prefactors cancel between the mixed and all-positive partition functions on the same induced graph. Thus
\[
 R_\tau(A)=Z_A^\tau/Z_A^+
\]
is precisely the compatibility probability under the all-positive FK law with weight \(2^{k_0}\).

All pins can be wired together to compute this weight: when pins exist, that changes the cluster count from \(k_0\) to \(k_0+1\), a configuration-independent factor. But the compatibility event is evaluated in the original real-edge graph. The manuscript keeps this distinction correctly. In particular, an edge between two oppositely pinned boundary vertices is a genuine incompatible real edge even though its endpoints are already wired for the cluster weight.

For \(A\subset A'\), put both models on the same full vertex set, with the same wired pins and zero parameters on inactive edges. Isolated inactive vertices contribute constants. The FK single-edge probabilities are \(p\) or \(p/(2-p)\), depending on connectivity through the other edges and the wiring. Both increase with the parameter and the other edges. An order-preserving finite heat-bath coupling gives stochastic monotonicity as induced edges are opened. Compatibility is a decreasing real-edge event, so \(R_\tau(A')\le R_\tau(A)\).

This comparison works with adjacent pins, disconnected graphs and zero couplings. For finite couplings the empty real-edge configuration has positive weight, so \(E_{\pi^+}R_\tau>0\). For an empty pinned set the ratio is one. These cases require no exceptional division.

## 5. The comparison and its field version

The two allocation laws have density ratio \(R_\tau\), up to normalization. Both \(R_\tau\) and \(F_{xy}\) decrease under the FKG law \(\pi^+\). Therefore
\[
 \operatorname{Cov}_{\tau}(\sigma_x,\sigma_y)
 -\operatorname{Cov}_{+}(\sigma_x,\sigma_y)
 =\frac{\operatorname{Cov}_{\pi^+}(R_\tau,F_{xy})}
        {E_{\pi^+}R_\tau}\ge0.
\]
The direction is correct. It does not require an ordering between two mixed external fields.

Attaching a separate pinned leaf of coupling \(|h_i|\) to each vertex represents the field \(h_i\) exactly. Changing all these pin signs to positive gives \(|h|\), so the same proof gives
\[
 \operatorname{Cov}_{|h|}(\sigma_x,\sigma_y)
 \le\operatorname{Cov}_{h}(\sigma_x,\sigma_y).
\]
The zero-field upper comparison in BC21 is DSS Corollary 1.3, not a derivative of this lower bound. The finite-field and pinned-field statements pass to infinite prescribed fields by finite-state limits.

These are entrywise statements. Multiplication by two nonnegative weight lists is legitimate; replacing them by an arbitrary signed vector or asserting Loewner order is not justified. The manuscript explicitly retains this boundary.

## 6. Two-port and many-component consequences

For two boundary spins \(U,V\), spin-flip symmetry and monotonicity give
\[
 m_i=a_iU+b_iV,\quad a_i,b_i\ge0,\qquad
 H=h_0+eUV,\quad m_1m_2=y_0+\ell UV.
\]
All expectations still use the original zero-field model's actual boundary law. GKS gives \(e\ge0\). The new covariance minimum gives
\[
 2(e-\ell)=c_{++}-c_{+-}\le0.
\]
It follows that
\[
 \operatorname{Var}H
 =e^2(1-(EUV)^2)
 \le\ell^2(1-(EUV)^2)
 =\operatorname{Var}(m_1m_2).
\]
The original Lebowitz inequality can now be applied because both \(m_i\) are nonnegative linear combinations of original boundary spins, giving BC27. Finite positive-temperature couplings ensure \(|EUV|<1\); disconnected or zero-response cases cause no difficulty.

If each internal connected component touches at most two pins, conditional independence permits the same coefficient comparison component by component. Contributions from different internal components are identical in \(H\) and \(m_1m_2\), and are nonnegative quadratic coefficients. Contributions from a single two-port component obey \(0\le e_{bc}\le\ell_{bc}\). The actual covariance matrix of boundary pair products is entrywise nonnegative by GKS, even when the pairs share labels. Therefore the coefficientwise comparison implies BC30. No two-body Hamiltonian for the boundary marginal is asserted.

The old three-degree elimination condition is absent from this proof. This certifies its removal for the stated two-port class, including arbitrarily high-degree or multiply connected interiors. It does not turn an ordinary macroscopic cubic boundary into a two-port boundary.

## 7. General-boundary loss and variance bounds

For nonnegative source sums let
\(p=m_1^+m_2^+\) and \(D_+=c_0-c_+\).
DSS gives \(D_+\ge0\), while positive-field GKS gives
\(E_+[M_1M_2]\ge c_0\), so \(D_+\le p\).
Together with the proved minimum and FKG boundary monotonicity this yields
\[
 0\le d(\tau)=c_0-c(\tau)\le D_+\le p,
 \qquad |m_i(\tau)|\le m_i^+.
\]
The quantities on the right are deterministic for the fixed interior and boundary couplings.

The range in BC35 follows by adding \(c(\tau)\) and \(m_1(\tau)m_2(\tau)\).
Writing \(\Delta=EH-c_0\ge0\), the elementary variance bound for a variable in an interval gives
\[
 Q\le(p-\Delta)(p+D_++\Delta)
 =p(p+D_+)-D_+\Delta-\Delta^2
 \le p(p+D_+)\le2p^2.
\]
The mean lies in the stated interval, ensuring \(p-\Delta\ge0\).
No assertion that \(m_1m_2\) is nonnegative for every boundary is needed.

Finally, \(0\le d\le D_+\) gives
\(\operatorname{Var}d\le\delta(D_+-\delta)\), with \(\delta=Ed\).
The exact identity \(H-EH=(m_1m_2-E m_1m_2)-(d-\delta)\) and the \(L^2\) triangle inequality give BC38. The relation \(\delta=E m_1m_2-\Delta\) checks its last upper bound.

The new bound uses maximal positive-boundary responses, not only their actual explained variances. Since \(r_i\le(m_i^+)^2\), one cannot replace the latter by \(r_i\) in an upper estimate. The manuscript does not do so.

## 8. Independent exact rerun

The complete driver was read before execution. Root copied it without changing a byte to a separate scratch directory and executed the copy with \(uv\ run\ python\). The original driver and original result were not overwritten.

The run passed all 15,898 rational assertions. The output JSON was exactly byte-for-byte identical to the original 3464-byte result, with SHA-256 31846748ec980a4f9f83d98253d7488eabdf24d1548b140707ca36cc7c46b7e2. The result's embedded driver hash equals the reviewed driver hash above.

The arithmetic conventions were checked independently: \(r=e^{2J}\), ordinary normalized spin weights may use \(r^{\mathbf1_{\sigma_i=\sigma_j}}\), but allocation partition weights use the physical doubled factor \(r^{\sigma_i\sigma_j}\). The FK expansion correctly uses \(r^2-1\). This prevents dropping allocation-dependent physical constants. The real-edge components are counted before boundary wiring in the compatibility check.

The dense seven-vertex graph checks the covariance and two-port conclusion beyond the old elimination class. Its \(2^{21}\) full edge enumeration is deliberately not performed; the 128 direct FK-ratio and replica-allocation checks belong to the smaller stated cases. The report and counts correctly reflect this scope. No additional random search or enlarged test suite was needed after the exact rerun.

Finite checks corroborate the identities and implementation conventions; the universal result is the analytic argument reviewed above.

## 9. Sources, limits and adoption decision

Root independently reopened and read the complete six-page extracted text of Lebowitz's *GHS and other inequalities* in the [author archive](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf), including the allocation and partition-set lemma (2.6)–(2.15). Some PDF text extraction is imperfect, so the displayed argument was rederived directly; no screenshot inspection is claimed. The author's institutional [bibliographic record](https://www.researchwithrutgers.com/en/publications/ghs-and-other-inequalities/) independently confirms the title, pages and DOI. Direct DOI retrieval was inaccessible in the web tool, but the author-hosted paper was accessible.

Root also reopened [DSS v3](https://arxiv.org/html/2107.09243v3) and checked the finite model, Corollary 1.3 and the mixed-ray warnings in the introduction. This is a theorem-statement and application check, not a fresh audit of DSS's entire proof. The candidate's explicit FK expansion and monotone finite coupling were checked without importing a further theorem label.

For the critical application, the interior and its finite boundary remain fixed before the surrounding free-volume limit. Their conditional kernel is a fixed finite function of the boundary spins, so local moment convergence suffices. No infinite conditional allocation, variable boundary limit or continuum covariance is required.

**Adopt:** BC1–BC38 in their stated finite or fixed-interior exhaustion scope; the unrestricted-interior two-port quadratic theorem; the deterministic positive-boundary loss budget.

**Still open:** a corresponding actual-variance bound for arbitrary many-port boundaries, a scale-uniform bound on the maximal positive responses, a strict original four-point amplitude, the even spectral improvement and the full original scaling-limit conjunction. This review does not turn an entrywise covariance comparison into a signed stress-norm estimate or a Loewner comparison.

