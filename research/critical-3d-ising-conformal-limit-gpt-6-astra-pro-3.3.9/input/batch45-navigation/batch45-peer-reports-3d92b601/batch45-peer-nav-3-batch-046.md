# Batch 046 — a uniform vacuum-intersection modulus is equivalent to a linear bound

**Unit:** Ising 3.3.7. **Date:** 2026-10-13 UTC. **Original target:** OPEN.

This batch contains one new mathematical object, VMA046. It proves an equivalence between uniform existence questions for four vacuum currents on all finite simple graphs, and an exact amplification of any hypothetical unbounded-ratio family. The complete object passed one new noncontributor review without required changes or a revision round. Both authors actually read and accepted that review. This report does not record publication or future report reception.

## 1. The proved reduction and the question left open

On a finite zero-field free Ising graph with distinct terminals \(a,c\) and finite nonnegative interactions \(J_e\), let \(r=G(a,c)\). Take four independent sourceless currents at those same interactions, and set
\[
 A=\mathbf P\{\mathcal C_{n_1+n_2}(a)\cap
                    \mathcal C_{n_3+n_4}(c)\ne\varnothing\}.
\]
Root clusters include their roots. The relevant classes are all finite simple graphs with arbitrary finite interactions, and, separately, the class with a fixed cap \(0\le J_e\le B\), \(B>0\). Graph size and degree are unrestricted.

On either class, the following are equivalent:

1. A uniform vanishing modulus \(A\le\eta(r)\), where \(\eta(r)\to0\) as \(r\downarrow0\), exists.
2. A uniform threshold \(r\le\varepsilon\Rightarrow A\le1/2\) exists.
3. A uniform finite constant \(C\) with \(A\le Cr\) exists.
4. Some uniform positive-power estimate \(A\le C_0r^\theta\), \(\theta>0\), exists.

No monotonicity of \(\eta\) is assumed. If a threshold is available, reduce it to \(\varepsilon\le1/2\), and also \(\varepsilon\le B\) in the capped class. The explicit consequence is
\[
 \boxed{A\le (4/\varepsilon)r.}
\]
Thus seeking a weaker positive power does not bypass the existence question on these full graph classes. The theorem does not supply a working threshold, prove existence of a linear constant, establish the proposed envelope \(1-(1-r)^4\), or disprove any of them.

## 2. Why the parallel formula is a genuine current-law identity

Use the actual finite current weights
\[
 w_J(n)=\prod_e J_e^{n_e}/n_e!,\qquad
 Z^D=\sum_{\partial n=D}w_J(n),\qquad
 r=Z^{ac}/Z^\varnothing .
\]
Here \(1\le Z^\varnothing<\infty\), \(0\le r<1\), and the positive-edge graph connects \(a,c\) exactly when \(r>0\). Hence \(r=0\) implies \(A=0\) by deterministic separation of their root clusters. If \(r>0\), a doubled positive path in one color gives \(A>0\); all four currents being zero gives \(A<1\). These facts pay every later division and logarithm.

Take arbitrary two-terminal blocks with disjoint interiors and shared terminals. A restriction of a global vacuum current to a block has sources either empty or \(ac\). The number of \(ac\)-labeled blocks must be even. Consequently
\[
 Z^\varnothing=\Bigl(\prod_iZ_i^\varnothing\Bigr)d,\quad
 Z^{ac}=\Bigl(\prod_iZ_i^\varnothing\Bigr)o,\quad
 d=\sum_{|I|\ {\rm even}}\prod_{i\in I}r_i,\quad
 o=\sum_{|I|\ {\rm odd}}\prod_{i\in I}r_i .
\]
The true even-label probability is \(d^{-1}\prod_{i\in I}r_i\), and \(d\ge1\). Positive-mass labels give independent block currents with the specified original source laws. Zero-correlation blocks create no undefined normalized source law.

Any nonempty label in any one of the four colors forces a terminal crossing, hence an intersection of the two root clusters. Disjointness therefore forces four empty labels, of probability exactly \(d^{-4}\). In that conditioning all block/color currents are independent vacua.

Local disjointness in every block is equivalent to global disjointness: it already excludes every block terminal crossing, and a simple path cannot switch interiors before its first visit to the opposite terminal. The global roots therefore cannot acquire an extra intersection through another block. This proves, without any restriction on the block interiors,
\[
 1-\widetilde A=d^{-4}\prod_i(1-A_i).
\]
For \(m\) identical copies,
\[
 d_m=\frac{(1+r)^m+(1-r)^m}{2},\qquad
 R_m=\tanh(m\operatorname{atanh}r),\qquad
 1-A_m=d_m^{-4}(1-A)^m .
\]
The old SPR041 parallel identity receives explicit credit; the main supplies its entire proof for general blocks. No old series-parallel verdict is extended by assertion. In particular the copied vacuum blocks are not treated as unconditionally independent: the source-label denominator remains present.

## 3. Simple graphs, interaction caps and the threshold argument

When copies of an originally simple graph are joined, only direct terminal edges can become parallel. Merge these into one edge. For each color the exact identity
\[
 \sum_{n_1+\cdots+n_m=N}\prod_i\frac{J_i^{n_i}}{n_i!}
 =\frac{(\sum_iJ_i)^N}{N!}
\]
preserves the current normalizer and endpoint parity. Applying it separately to four independent colors preserves their independence, all support connectivity and the root-cluster intersection event. This is a deterministic exact current pushforward, not a stochastic comparison with FK.

The merged graph is simple and every interaction is finite. To retain a cap \(B\), remove the original direct edge, if present, and call the remaining correlation \(r_0\ge0\). Its exact spin tilt gives
\[
 r=\frac{r_0+t}{1+tr_0}\ge t=\tanh J_{\rm dir},\qquad
 J_{\rm dir}\le\operatorname{atanh}r\le2r\quad(r\le1/2).
\]
Only the merged direct interaction can increase, and it is at most \(2mr\). All other edges keep their original values. Capped closure is asserted only for the selected replication factors below.

Suppose \(r\le\varepsilon\Rightarrow A\le1/2\). For \(0<r\le\varepsilon/4\), select
\[
 m=\left\lfloor\frac{\varepsilon}{2r}\right\rfloor,\qquad
 m\ge\frac{\varepsilon}{4r},\qquad
 R_m\le2mr\le\varepsilon .
\]
The merged interaction is at most \(\varepsilon\le B\) in the capped case. The threshold applies to this actual new graph, so \(A_m\le1/2\). The complete parallel identity yields
\[
 (1-A)^m=d_m^4(1-A_m)\ge1/2,\qquad
 mA\le m[-\log(1-A)]\le\log2 .
\]
Thus \(A\le4(\log2)r/\varepsilon\). For \(r>\varepsilon/4\), use \(A\le1<4r/\varepsilon\); for \(r=0\), use \(A=0\). This proves the stated uniform linear constant. A vanishing modulus supplies a sufficiently small threshold, and a linear bound supplies both a vanishing modulus and a positive-power estimate. Every positive-power estimate tends to zero. All four implications are therefore complete.

## 4. Conditional amplification of a genuinely bad ratio

If a sequence has \(A_k/r_k\to\infty\), then \(r_k\to0\) because \(A_k\le1\). Take
\[
 m_k=\lceil1/A_k\rceil,\qquad
 1\le m_kA_k\le1+A_k,\qquad
 m_kr_k\le r_k/A_k+r_k\to0 .
\]
The exact parallel construction followed by merging gives finite simple graphs with
\[
 R_k\le2m_kr_k\to0,\qquad
 \widetilde A_k\ge1-(1-A_k)^{m_k}\ge1-e^{-1}.
\]
The only increased interaction tends to zero, so any original fixed cap \(B>0\) is retained eventually.

If \(A_k\) does not tend to zero, an appropriate subsequence was already a counterexample to a vanishing modulus. The ceiling construction works regardless. If \(A_k\to0\), then \(m_kA_k\to1\), \(m_kA_k^2\to0\), and the explicit logarithmic remainder gives \(m_k\log(1-A_k)\to-1\). Meanwhile \(m_kr_k\to0\) gives both \((1\pm r_k)^{m_k}\to1\), hence \(d_{m_k}\to1\). Therefore the fully normalized probability has the exact limit
\[
 \widetilde A_k\to1-e^{-1}.
\]
This pays rather than discards the odd-block normalization. No initial unbounded-ratio sequence is found in this batch, and no hypothetical fixed-total-current color-fiber failure is substituted for an actual probability counterexample.

## 5. Sources, authors and the one complete review

The proof uses finite current expansions, parity handshaking, the multinomial identity, an exact one-edge spin tilt and elementary real inequalities, all supplied in the main. No external new theorem is imported. The direct source is [SPR041](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/series-parallel-current-reverse-modulus.md), 21,703 B /337 LF, blob **bc76ec3d01d0689bdb8b4fa58a651eb5efa188fd**.

Peer032 freshly read SPR LF1–160/160–215 and checked its complete identity. Root separately reported a fresh LF1–230 read and source identities followed by clock04:33:35; its source-leaf section was not freshly read in full. Older full SPR author/reviewer reads remain history, not a new vote. Detailed SHA256 values and actor-specific scopes are preserved in the [handoff](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/vacuum-intersection-modulus-amplification.md).

Root contributed the research question, threshold checks, exact simple-graph realization and scope/cap checks. Peer032 derived the equivalence and amplification, completed the general-block proof and cap arithmetic, and wrote the candidate. Both are mathematical contributors. The later additive parallel-coordinate observation was left outside this frozen object.

| Frozen object | Bytes / LF | Git blob |
|---|---:|---|
| [Main](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/vacuum-intersection-modulus-amplification.md) | 17,813 /244 | f8a28be26bffa3e3bd95096540b1530b13bff19b |
| [Sole complete review](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/review-vacuum-intersection-modulus-amplification.md) | 18,181 /143 | 6e393b7caf9dae7050ac4cf1ee49caa7eff5649f |
| [Accepted handoff](../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/vacuum-intersection-modulus-amplification.md) | 12,940 /93 | 0700c6154256467230ddf0d0775fce88b336a2f8 |

Audit_response reviewed the complete seven-section main, both theorems, VMA1–26, all unnumbered proofs and all81 submitted handoff lines. Its verdict is **scoped PASS, zero mandatory mathematics/source changes, no R1**. Its final saved-review reading1–90/91–143 and three metadata checks preceded the separate clock **04:42:24 UTC**. Its old SPR review and general-current exploratory roles are explicitly disclosed; this is one new review of the entire VMA object, not an inherited vote.

Peer032 actually read the complete review1–90/91–143, checked three identities and obtained separate clock **04:43:01 UTC**, then accepted without reservation. Root separately reported the same full-review and identity procedure followed by **04:43:10 UTC**, also accepting without reservation. Only real acceptance lines82–93 were appended after the exact original10,462 B/81 LF prefix. Their saved readback and main/review/final/prefix identities preceded peer032's separate clock **04:43:56 UTC**. The reviewer and root then each reported an actual whole-appendix read and identity/prefix confirmation, followed by their separate clocks **04:44:32 UTC** and **04:44:59 UTC**, respectively. Main and review remain unchanged. These author receptions and bounded confirmations do not add independent votes.

## 6. Relation to the original problem

Parallel replication can increase terminal degree without bound; merging may alter edge interactions. The theorem therefore makes no closure claim for bounded degree, homogeneous assignments or the original nearest-neighbor \(\mathbb Z^3\) graph. It does not rule out a geometry-specific modulus there. It concerns four vacuum currents, not arbitrary four-endpoint source priors or the original FCS distribution of holes and rungs.

The result changes the general finite-graph research question by showing that a merely vanishing uniform modulus would already force linear control. It does not prove the control, produce its counterexample, establish a physical deletion-minus-compensation floor, or exclude a Gaussian branch. Fixed normalization, all-real-mesh field and Schwartz mixed-moment convergence, non-Gaussianity, OS/clustering/regularity and full conformal covariance remain unproved. The original problem is **OPEN**.

All mathematics was performed by hand. Document tools and uv-run Python were used only for text, bytes and metadata. This report adds no new theorem beyond the reviewed object and records no future root reading or publication.
