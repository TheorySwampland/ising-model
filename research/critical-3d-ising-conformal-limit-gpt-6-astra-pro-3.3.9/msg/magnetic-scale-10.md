# Batch 10 magnetic-source handoff

**Unit:** Ising 3.3.9. **Branch:** patch_response. **Date:** 2026-10-09 UTC. **Status:** author proof complete; independent review pending. This handoff concerns only [work/magnetic-scale-10.md](../work/magnetic-scale-10.md). The older `work/magnetic-scale.md` was preserved. No prior manuscript, other unit, README, or repository metadata was edited, and nothing was published by this branch.

## 1. Frozen mathematical object and what it proves

At author handoff the mathematical manuscript has **24,059 bytes / 384 LF**, SHA256
`da9b0fb8d5d3b24b631ff8999ac02b56c591203ebde1bf9f92a325c2a9cc4445`,
Git blob `6ea0035516a3711a4d1861556b1c0709b2a3ad57`.

For the original critical source let \(A=\|w\|_\infty\), \(W=\sum w\), \(V=E M^2\), \(q=V/W^2\), and \(a=AW/V\). For each actual finite free patch with \(v_S/V=r\ge\eta>0\), its deficit is \(\delta_S=-\kappa_4(M_S)/(2v_S^2)\), and its own normalized positive zeros are \(\rho_j\). The zero probability measure is \(\mu_S=2\sum_j\rho_j^{-2}\delta_{\rho_j}\).

The note proves the following, with all fields evaluated in actual spin laws.

- **Optimized field certificate, MS10.15--MS10.17.** Set \(E(h)=a m_c(h)/h\) and \(u(h)=h\sqrt V/A\). For \(E(h)<\eta\), the common upper bound on \(\rho_{1,S}^2\) is \(\eta u(h)^2E(h)/(\eta-E(h))\); the deficit lower bound is three divided by that same quantity. One can take the infimum over the actual bare field \(h\).
- **Canonical crossover, MS10.20--MS10.25.** At the first \(h_\eta\) satisfying \(a m_c(h_\eta)/h_\eta=\eta/2\), set \(\Lambda_\eta=\eta Vh_\eta^2/A^2\). Then \(\rho_{1,S}^2\le\Lambda_\eta\), \(\delta_S\ge3/\Lambda_\eta\), and at least one quarter of \(\mu_S\) lies inside radius \(\sqrt{2\Lambda_\eta}\). For \(m_0=m_c(a)\le\eta/2\), \(\Lambda_\eta\le4m_0^2/(\eta q)\).
- **Complete zero-spectrum bound, MS10.26--MS10.28.** For every \(s>0\), \(\mu_S(\sqrt q\,\rho>s)\le\min\{1,2m_c(as/\sqrt\eta)/(s\sqrt\eta)\}\). If \(a\to0\), this gives uniform contraction in probability and every fixed fractional moment of order \(0<p<1\). The explicit moment bound is \([2^p\eta^{-p/2}m_0^p+2\eta^{-1+p/2}m_0^{1-p}]/(1-p)\).
- **Finite pair-Ising scope calibration, MS10.34--MS10.39.** Strong chains plus isolated spins have a common continuous real-response majorant, \(a_L\sim L^{-1}\), \(q_L\sim L^{-4}\), \(\delta_L\sim L^{-2}\), and Gaussian entire convergence. Their first normalized zero is asymptotic to \(\pi L/2\). The graph family is not the original cubic graph and its chain coupling is \(J_L=L^4\). This establishes a logical boundary of the scalar certificate; it is not a denial of original-model non-Gaussianity.

For fixed nonzero positive smooth compact sources on the original model, the retained \(V_N\asymp N^3\chi_N\), \(W_N\asymp N^3\), and susceptibility divergence give \(a_N\to0\). The new zero-spectrum conclusion therefore concerns all actual patches retaining a fixed variance fraction, at every large real source scale. It does not prove that an arbitrarily prescribed patch has that variance fraction.

The missing positive-amplitude input is still a bounded normalized crossover \(\Lambda_\eta(w_N)\), or the stronger optimized version. The genuine bare fields tend to zero, while their normalized amplitudes may diverge. The pure-power normalization, signed mixed moments, full-sequence field law, full OS conditions, and conformal covariance remain open.

## 2. Mathematical ancestry and novelty boundaries

The branch completely reread the unit's `ENTRY.md`, `input/problem.md`, `input/README.md`, and repository `AGENTS.md`; `AGENTS2` was not read. The parent confirmed the prior 174-file local snapshot against commit `98a59e3897681b1ced19ed2774e80101885e71e9`. The new read-only frontier was `1b13e762a9e22e6ad3301324844fcd07a5fa73c1`.

The following own frozen manuscripts were completely read for this batch: [real-response](../work/real-response.md) and [magnetic-scale](../work/magnetic-scale.md). The first already contains the exact Jensen lower-response inequality, the finite-plus boundary upper response, its optimization, and the original-source variance comparison. The second already amplifies the deficit on many real scales by a boundary input at a fixed fraction of source size. No old fixed-field or Jensen statement is presented as new.

Current-frontier peer intake:

| Object | Pinned identity | Actual read and adoption scope |
|---|---|---|
| 3.3.6 `work/batch15-spatial-magnetic-response.md` | blob `656b67288e43c8fc86d6941276f735e669c8e25b`; fetched body 398 LF | Complete body read. MR8's finite disk contraction / Hadamard proof, MR9--MR14's actual response, and MR19--MR23's continuity amplification were reconstructed. Its homogeneous comparison strategy and \(\delta/q\to\infty\) are credited. No random-current domain estimate is needed or newly adopted here. |
| 3.3.8 `work/query-zero-batch-09.md` | blob `044bf913d7da7efe31a1dfdc7714e93795da2da9`; fetched body 451 LF | Complete body read. Fixed-count importance queries preserve Lee--Yang by the actual Jensen polynomial, and the extra variance contributes a known atom at inverse-zero coordinate zero. Poissonization fails that preservation. No original positive root mass or original-law amplitude follows. The present proof uses none of its sampling lemmas. |
| 3.3.8 `work/pressure-mellin-flow-batch-06.md` | blob `77c831bb8a33bcf4a4d6a37f3a83c39eb78daa0e`; fetched body 773 LF | Read all of Sections 3, 5, and 7: PL13--PL19, PL27--PL29, and PL33--PL38, including the displayed proofs. The finite fractional-zero Mellin identity is credited, not claimed as new. The center-averaged shape theorem and local thermodynamic theorem in the other sections were not independently read or adopted. |

All three URLs use the fixed frontier and the exact unit paths displayed in the mathematical manuscript. The blob identities above are the parent-supplied pinned GitHub identities, not newly claimed independent local hashes of raw downloads. The source texts were retrieved through the GitHub connector and read without writing into another unit. The separate PL review was located by the parent but was not substituted for its proof.

The parent independently covered 3.3.7 `work/radial-phase.md`; this branch did not duplicate that read. Its `gaussian-wells.md` was not required by the chosen proof and was not adopted. No implication is inferred from either title.

The precise new interface is the actual \(m_c(h)/h\) crossover and uniform zero-measure bounds for variance-retaining finite patches. The full fractional-zero sums already occur in PL15, and the fourth-deficit amplification already occurs in B15 MR. The proof here needs neither a thermodynamic Mellin integral nor a limiting interchange in a joint field/volume regime. In fact its two tail endpoints are paid directly by \(m_c\le1\) and the fixed range \(0<p<1\).

## 3. Primary source intake and rejected extensions

### ADCS: qualitative original critical continuity, adopted in its stated scope

M. Aizenman, H. Duminil-Copin, V. Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, CMP 334 (2015), 719--742. [Author PDF](https://www.unige.ch/~duminil/publi/Ising3d.pdf), dated February 20, 2014 in the retrieved 33-page version; [arXiv:1311.1937](https://arxiv.org/abs/1311.1937).

Read the introductory model conventions, equation (1.3), Theorem 1.2, the reflection-positive application, and Corollaries 1.4--1.5, through PDF page 9. The adopted input is the established nearest-neighbor \(\mathbb Z^3\) continuity theorem and the decreasing-field identification of the plus state. Their Gibbs field is multiplied by \(\beta\), unlike MS10.1. The 33-page proof was not completely re-audited in this batch. No finite-volume one-arm rate, Hölder exponent, or power upper bound for \(m_c(h)\) is supplied by this adoption.

### Camia--El Dakkak--Peccati 2025: higher-dimensional input is conditional

F. Camia, O. El Dakkak, G. Peccati, *Power-law correction in the probability density function of the critical Ising magnetization*, Mathematical Physics, Analysis and Geometry 28, article 22 (2025), published August 6, 2025. [Original article](https://link.springer.com/article/10.1007/s11040-025-09517-z).

Read the author and publication metadata, abstract and introductory scope, all of Sections 5--6, and the displayed beginning of Section 7 through the magnetization bounds and Lemma 7.1's statement. Section 5's periodic result assumes hypothesis H for a two-dimensional scaling limit. Section 6 assumes higher-dimensional scaling and a field equation of state; it does not prove the required original three-dimensional upper modulus. Its cited two-dimensional predecessors are not interchangeable with the three-dimensional target. No theorem from this source is used in MS10-A or MS10-B.

An early progress message mistakenly attached the names Camia--Jiang--Newman to this 2025 paper; checking the original author list corrected this before handoff. Those names belong to cited predecessors. The mathematical manuscript does not contain that misattribution.

### Hutchcroft 2020: an actual quantitative theorem, with a missing graph hypothesis

T. Hutchcroft, *Continuity of the Ising phase transition on nonamenable groups*, [arXiv:2007.15625v1](https://arxiv.org/pdf/2007.15625), July 30, 2020; retrieved PDF 61 pages.

Read the introductory scope, weighted-graph and field definitions, Theorems 1.3--1.4, and the adjacent amenable-graph comparison. These give quantitative magnetization continuity on connected, transitive, unimodular **nonamenable** weighted graphs. The standard cubic graph is amenable. This hypothesis is not removed by having an infrared bound or positive nearest-neighbor coupling. The proof was not read in full, and its Hölder upper bound is not imported for \(\mathbb Z^3\).

### Search decisions and retained non-results

Targeted searches for a rigorous three-dimensional upper bound or modulus for critical \(m(h)\) returned the preceding sources, two-dimensional equation-of-state results, numerical critical-isotherm work, and the already audited Aizenman--Fernández high-dimensional chain. The latter was not re-read without new evidence; the old [real-response](../work/real-response.md) already records its missing three-dimensional upper-bound premise. The previously audited BCS 2026 and Newman normalization issues were not reopened.

A Duminil-Copin--Tassion sharpness paper was located at metadata level only; no field inequality was adopted from that metadata. Likewise, numerical estimates or a statement about a mean-field critical isotherm were not converted into an upper modulus. These decisions establish only that **the sources actually read in this branch have not paid the needed input**; they do not assert a comprehensive nonexistence theorem for every possible literature bound.

## 4. Independent-review targets

The following checks matter for adoption.

1. In MS10.9 the common-denominator zero coefficient is \(\lambda=r/\rho^2\), while \(\mu_S=2\sum\rho^{-2}\delta_\rho\) uses the patch's own variance. Verify every factor of \(r\), especially the reciprocal pair of bounds in MS10.15 and the monotonicity in \(r\) used for MS10.16.
2. Verify the homogeneous comparison as a genuine finite-source spin response before all limiting passages. Positive spectator-weight approximation handles zero weights; \(\ell^1\) tails keep a fixed entire exponential type. No limiting Gaussian factor is excluded without this fixed-source bound.
3. Reconstruct MS10.19 from finite susceptibilities and check that MS10.20 is a positive bare-field crossing. Check the quarter-mass bound with \(R^2=2\eta u^2\), and distinguish it from the upper bound on just the first zero.
4. For MS10.26 use \(u=R/\sqrt r\), not \(u=R\). Verify the explicit small- and large-tail integrals in MS10.28. The endpoint range is exactly \(0<p<1\); there is no claimed endpoint extension.
5. The calibration is a genuine finite pair-Ising graph at each \(L\), but \(J_L=L^4\) changes with \(L\). Check the independent-bond coupling, its exponentially small error after normalization, the actual response upper bound by the locked model, and the single-chain Rouché argument for first-zero scale. Its field majorant is an averaged total-response bound, not a pointwise bound at each vertex.

No exploratory numerical program was run for these results, and no old probe was rerun. All new steps are exact inequalities, tail integration, or an explicit finite-chain coupling. The author has checked the algebra and limit order, but this handoff is not an independent review.

## 5. Concrete continuation

The new field coordinate makes a possible input directly testable: control \(m_c(h)/h\) when it first reaches a fixed multiple of \(V/(AW)\), and compare that **bare** field to \(A/\sqrt V\). The fixed-field condition MS10.31 is sufficient, while the one-value replacement \(m_c(AW/V)\) generally loses scale even under hypothetical matching powers. Further source work should therefore target the original small-field curve in that joint regime, or an independent bound on the optimized crossover, rather than rechecking finite Lee--Yang factorization.

For the parent's radial-local comparison, qualitative \(m_c(h)\to0\) remains usable for a nonexplicit diagonal field schedule. This branch has not obtained a proven three-dimensional upper power allowing that schedule to be declared polynomial, and has not derived a radial comparison by differentiating a pressure bound. Any new local comparison must retain its own actual sign-law hypotheses and denominator.
