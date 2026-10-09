# Handoff: covariance matchings, current migration and internal port pairings

Unit **Ising 3.3.7**, batch **008**. Author: **matching_currents008**. Date **2026-10-09 UTC**.

**Status:** the author has a complete manuscript WC1–WC45 and one supplementary exact checker run. **Independent mathematical review is pending.** The checker PASS is not a proof-review verdict. The full original target remains OPEN.

## 1. Frozen author artifacts

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| [Proof](../work/matching-currents.md) | 40,667 | 4aa47b1448b42dc996e40695e2fa35e24a07cbd50fc5b9c19983d7ee7a7e8e5b | 5e6ed169f313c247fddfea9dc572405d68e18bda |
| [Checker](../check/matching_currents.py) | 14,462 | 8df52fc22f75e593b7e68a18304ee6faed5ca5b34dc4727f04fe90467b3bfbd1 | 5269e38996a534d499b537c6f2f429cdd806d670 |
| [Saved output](../check/matching_currents.json) | 1,313 | b7adf0dc7db69f03ebbb2ddb9539165246c5f291b5ee3e8371abbbeec9a29e58 | ec0f16d72cc1f0a3c9b4d94b7725c6b57effa92f |

This handoff has no self-hash. Its exact identity can be bound by the independent review or the batch manifest. All equation tags WC1–WC45 were checked to be consecutive; no unexpected control characters occur. The original draft used MC, then changed to WC before freezing because the parallel massive-curvature manuscript already uses MC.

No old file, shared README/manifest, other unit, Git reference or forum entry was modified. No old checker was executed. Only these four new author files were created.

## 2. Principal results and model boundaries

The starting finite law is exactly the original-coupling GC or PT radial law at \(t=2n\), with
\[
 Q_H=\beta_c(L_{\rm lat})_{HH},\quad d=6\beta_c,\quad
 A_t=\operatorname{diag}q-J,\quad C=A_t^{-1}.
\]
The Gaussian reference \(C\) is dense. It is not the actual pinned covariance. Same-site edges join different labeled copies and are retained.

**Exact folding, WC4–WC7.** With off-site matching multiplicities \(m\), monomer histogram \(u\), degree \(d_m(x)\), \(K_{xy}=tC_{xy}/\sqrt{C_{xx}C_{yy}}\) and
\(\alpha_x=\sqrt t(Cb)_x/\sqrt{C_{xx}}\), the matching sum divided by the independent within-site perfect-matching factor is
\[
 \sum_{d_m+u\ {\rm even}}
 \prod_{x<y}\frac{K_{xy}^{m_{xy}}}{m_{xy}!}
 \prod_x\frac{(z\alpha_x)^{u_x}}{u_x!}
      \frac{(n)_{(d_m(x)+u_x)/2}}{n^{(d_m(x)+u_x)/2}}.
\]
The vertex factor is zero above copy capacity. Its exact multiplicity is proved by assigning labeled half-edges and summing internal pairs; the local penalty satisfies
\(1-f_n(r)\le r(r-2)/(4t)\) on even degrees.

**Source-free and two-marked current TV, WC16 and WC18.**
\[
 \|\text{folded matching current}-\text{original current}\|_{\rm TV}
 \le\min\{1,C_\beta|H|/t\}.
\]
The two-marked version is uniform in every nonzero nonnegative source \(b\). Marked source weights are explicitly ordered:
\(b_{x_1}b_{x_2}w_J(m)/[\mathcal Z(J)V_H^{\rm I}(b)]\)
with source \(\{x_1\}\triangle\{x_2\}\). Coincident marks have empty source. No division by a rare fixed-source correlation is used.

**Alternating paths and local uniform pairings, WC21–WC27.**
\[
 \frac{a_1^2-2a_0a_2}{a_1^2}
 =P(\text{both alternating monomer paths are red-blue}).
\]
The complement has a weight-preserving two-to-one switching map to an ordered perfect/four-monomer pair. Shared monomer copy labels are length-zero crossed paths.

Conditional on disjoint external copy-label sets of sizes \(r,s\), \(D=r+s=2m\), \(N=t-D\), a specified pairing with \(c\) mixed-color port pairs has exactly
\[
 N![z^{N-c}](1-z^2)^{-m-1/2}
\]
realizations. This is a complete labeled counting proof, including two-edge alternating cycles. The induced law is within \(CD^2/t\) of uniform pairing. Red/blue port-label collisions cost \(rs/t\).

A uniform pairing does not identify every port in one connected block. The four-port example has crossed probability \(2(t-4)/[3(t-3)]\), tending to \(2/3\).

**Quantified original normalized fourth endpoint, WC1–WC2.**
\[
 \left|\frac{a_1^2-2a_0a_2}{a_1^2}
       -\frac23P_J^{b,b}(\mathcal C_4)\right|
 \le\min\{1,C_\beta |H|/t\},
\]
\[
 |D_{t,H}(b)-D_H^{\rm I}(b)|
 \le3\min\{1,C_\beta |H|/t\}.
\]
The \(2/3\) uses the contracted positive-source law and color-blind routing. Conditional on an uncolored total current and four labeled terminal occurrences, incidence equations over \(\mathbb F_2\) count equally many edge colorings for every admissible two-red assignment. If all four marks are in one component, all three unordered color partitions are uniform; if they split \(2+2\), only the component partition is feasible. This is proved with a spanning forest, including parallel edges and coincidences.

This recovers the classical identity \(D_H^{\rm I}=2P_J^{b,b}(\mathcal C_4)\) after the exact finite hard endpoint. It does not prove a critical connection lower bound.

**Exact physical-edge walk lift, WC29–WC33.** Every covariance matching edge is independently replaced by its Neumann nearest-neighbor walk, and an independent rooted oriented loop soup with intensity \(\prod T_e/(2\ell)\) is added. The sum of actual edge traversals has the exact radial-current law
\[
 \mathbf1_{\partial k=0}\prod_e J_e^{k_e}/k_e!
       \prod_xE_{\rho_{t,q_x}}r^{d_k(x)}.
\]
These local factors are rising moments, unlike the folded falling penalties. The complete finite PGF proof keeps the determinant factor; it uses neither a heuristic conditioning nor a replacement of dense covariance weights by nearest-neighbor weights.

**Uniform local lift cost, WC34–WC39.**
\[
 \|\operatorname{Law}(m|_S)-\operatorname{Law}(k|_S)\|_{\rm TV}
 \le\min\{1,C_\beta|S|/t\}
\]
for all off-site edges incident to fixed \(S\), uniformly in the containing graph. The key estimate is
\(E_\nu r_x^{-2}\le q_x/(t-1)\), with the other signed fields conditioned first and the remaining sign summed. It bounds a specified copy-edge probability divided by its covariance weight. Summing marked walk visits then controls every length-at-least-two walk touching \(S\) by \(C|S|/t\); soup visits cost \(C|S|/t^2\).

**Actual free critical current cylinder limit, WC40–WC44.** The local radial-current PGF is the pinned expectation of a finite original-edge energy deformation. Uniform integrability is proved using
\[
 M_p\le
 \frac{2^p((t+1)/2)_p}{(t-A-B)^p}
\]
and its exponential-square consequence. Combined with the approved GC/PT radius and sign-cylinder estimates, this proves finite-edge current TV convergence along every joint \(t\to\infty,H\uparrow\mathbb Z^3\), with no rate relation. The folded perfect-matching current has the same local limit along even \(t\). No theorem about an infinite-volume four-source connectivity event is claimed. WC45 retains the ordered finite-volume scalar connectivity limit.

## 3. Proof-review points worth checking closely

The following are the nontrivial places for a nonauthor audit.

1. The exact factorial in WC6: cross-edge permutations divide once, monomer permutations divide at each site, and same-site pairings contribute \(2^{\ell_x}\ell_x!\). The source changes from \(Cb\) to \(\alpha\) only after normalization.
2. The acceptance-TV inequality in WC11 has no \(1/EF\) loss. Its proof is the pointwise common-mass inequality \(\min(F/EF,1)\ge F\).
3. The actual covariance estimates use \(T=q^{-1/2}Jq^{-1/2}\), \(S=(I-T)^{-1}\), \(S_{xx}=1+O(t^{-2})\), and retain \(t/\sqrt{q_xq_y}\) in the one-step term. The \(\alpha\) matrix has bounded row and column sums.
4. The positive-source ghost field is \(h=V_{\rm pinned}^{-1/2}\). The full RM MGF gives a uniform lower bound on the event \(U=2\); this is distinct from conditioning a prescribed pair of remote sites. The original marked-current degree moment bound similarly uses the true original positive-source variance.
5. The alternating-path complement is exactly two-to-one, including duplicate original sites and shared red/blue monomer copy labels.
6. WC23 is a count conditional on disjoint external label sets. A cross-color path has odd internal size; a same-color path has even internal size. The cycle generating function includes a double edge at size two. Copy-label collision probability is paid separately before applying the uniform-pairing bound.
7. WC27 is an averaged contracted identity. Fixed colored current configurations need not have crossed routing probability \(2/3\). The number of edge-color solutions is \(2^{M-|H|+c(m)}\), and source-color admissibility is componentwise parity.
8. The local walk lift includes the independent determinant loops. The rooted definition avoids an incorrect multiplicity for periodic closed walks.
9. WC36 conditions signed real fields then sums the remaining sign, giving an increasing \(\cosh\) tilt and decreasing \(r^{-2}\). It does not condition all signs first.
10. The energy PGF in WC42 is unbounded before radii are frozen. WC43–WC44 explicitly prove uniform integrability, so the fixed spin-cylinder convergence is not being applied to an unbounded radial observable.
11. The critical-scale lower bound in WC45 remains unproved. Local current convergence does not imply convergence of global four-source connectivity events. The report must retain the finite-volume ordering for that scalar quantity.

## 4. Exact checker and actual run

The checker was parsed as Python without execution, then executed **once**:
2026-10-09T07:55:03.210171+00:00, Python 3.12.14.

The saved result is PASS, using only standard-library rational arithmetic:

- 58 folded-weight identities, in 7 finite cases;
- 6 full alternating-path gap sums;
- 203 exact internal-port counts, in 23 cases;
- 4 exact four-port crossed probabilities;
- 8,814 parity-coloring fiber identities;
- 1,469 admissible terminal-color counts and 3,507 \(2/3\) identities;
- 35 formal coefficients through degree six for walk-plus-loop PGFs against direct native-current enumeration, in 5 cases;
- 4 explicit detections that omitting the loop factor changes a coefficient.

The extra counters check parity/capacity, two terminal path components, local port components and total counts. The checker contains small abstract graphs as well as retained-diagonal rational nearest-neighbor examples. It is not a numerical scan of the actual critical coupling. No finite test is presented as proof of a uniform bound, infinite-volume statement or critical amplitude.

No old checker was executed, and the new checker has not been rerun.

## 5. Sources actually read and adopted

The inherited file identities were recomputed:

| Dependency | SHA256 |
|---|---|
| Complete RM proof | 772e0fb3e78e72922dd18bc6b5acc5f015441a81171786049ecdf6dac53f98d5 |
| Complete RM review | 11dbdb9de3a07171d380c1fcf807c30d1216ce3dcbe6182f301eba6ddd03b8b9 |
| GC proof, actual Sections 2 and 7–8 | 43dc04db079e75efec5b650263ba970f3f70178b025bfbf1ab06766f58e8e846 |
| Complete PT proof | dae4248120f2ef5bbc0553c2fb57427dcc4308c39c03e2d694222116e617ce0d |
| Complete PT review | f185df11b33dd7b073313d6883d4d3bb49146f6f325da95b1b3a899581650354 |

The complete own task inputs and repository guide were read. AGENTS2 was not read. No other unit's result is a premise of WC1–WC45.

Primary source retrieval was performed after the finite combinatorial and walk-lift mechanisms had been independently derived:

- Lawler, *Loop measures and random currents*, author-hosted 23-page manuscript at https://www.math.uchicago.edu/~lawler/loop16.pdf . Actual retrieved scope: full Sections 2.1–2.3, plus Section 4.1 including the complete Lemma 4.1 parity proof. Session references: turn237view0 and turn238view3. The long current-loop combinatorial proof in Section 3 was not adopted or claimed as read; the new lift has its own PGF proof.
- Lupu–Werner, arXiv:1511.05524v1 at https://arxiv.org/pdf/1511.05524 . Actual main Sections 1 and 2 were read completely, through their end before the references: turn238view0 and turn239view0–turn239view2. Its fair-coloring characterization sentence and square/radius notation are not adopted. The manuscript uses the explicit normalized current convention WC8.

The source papers give classical provenance. No claim of a new general Ising switching lemma or loop-soup/Gaussian isomorphism is made. Search snippets, secondary pages, or statements from an unread original reference are not premises. Critical continuity is used through the already reviewed local GC/PT theorem, without claiming a fresh reading of the full historical critical-continuity proof.

## 6. Contributions, failed shortcuts and continuation

The author developed the folding, positive-source ghost conditioning, alternating-path gap, internal-port EGF, contracted \(2/3\) factor, inverse-moment local lift control and local current limit. Root independently suggested an alternative fixed-source comparison using \(\coth J_e\) source flips along original paths; that alternative is not used. Root independently proposed the folded-first/walk-resolution endpoint strategy while the author was deriving the same mechanism; this narrow parallel contribution is disclosed. No contributor is counted as an independent reviewer of these results.

Retained failures:

- Dense covariance edges cannot be treated as physical bonds before the walk lift.
- A hard-pinned site has a uniform routing pairing; its ports are not all joined.
- A fixed colored current does not itself yield the universal \(2/3\) routing probability.
- An \(e^{C d^2/t}\) bound on rising factors is not integrable under a Poisson-type tail at fixed \(t\).
- Disappearance of long covariance edges does not prove macroscopic current intersection.
- Signed sources are outside the new uniform source comparison.
- A fixed-cylinder current limit does not prove a macroscopic connection lower bound or justify exchanging all pinning/volume/real-scale limits.

The concrete remaining issue is the ordered original critical connection probability in WC45. The new result removes ambiguity about which current geometry the integer copy model approaches and pays the normalized finite-source fourth-deficit endpoint with \(C|H|/t\). It does not supply the new spatial lower bound needed for non-Gaussianity, nor any missing fixed-power normalization, all-mesh limit, OS/clustering, separated-kernel regularity or complete Möbius covariance.

