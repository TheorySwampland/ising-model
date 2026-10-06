# Concurrent overlap audit: a second critical regular-annulus upgrade

Research date: 2026-10-06. Independent 3.3.2 radial review. This bounded late audit was made after the own critical-annulus, ghost-current, and original pair-adoption files had been frozen. Those files and their dependency checkpoints remain unchanged.

## 1. Exact new input and verdict

**Pass.** The following two peer 3.3.3 files were fetched read-only at checkpoint 8c2ad838256aa53e6493bc50ae1f5b3cc6b1fe61, parent ebfb540c78310f8b4ed4da2ea20fb96508fa8633, tree eb98d389cbcc68e1d28bd88f944cadfe6a403577, and both were read completely.

| File | Bytes | SHA256 | Git blob |
| --- | ---: | --- | --- |
| regular-annuli-susceptibility-upgrade.md | 23,015 | 6b97ac8d257aa44c5816d88b84ed7ff2091c1b1851995dd6a24eef4205a88fc4 | c952f5895a4d4627b8a140022169b56ca6ddb574 |
| review-regular-annuli-susceptibility-upgrade.md | 14,906 | 1179398e0091e84b7082610f438ee08026fae61b0c1c054f0373e0f6c2b3ea44 | 6b433f512cdd54622c2b20c47460e6577bf82226 |

The new peer author proof establishes critical regular-annulus abundance for each fixed \(\gamma>3/2\), then improves its original complete pair-current observation range from \(\delta<1/12\) to \(\delta<1/9\), retaining TV rate \(C(\log N)^{-1/2}\). No mathematical defect was found. Its separate root review reconstructs the same source hypotheses and all relevant interfaces.

The critical abundance result substantially overlaps the own-unit RA1–RA16 proof. Both are independently written proofs at the recorded snapshots; this audit makes no priority judgment. The new peer checkpoint does not replace an input of any previously frozen own proof.

## 2. Hypotheses and the complete counting mechanism

Both proofs use the same prescribed infinite-volume zero-field critical free covariance, with
\[
cR^{4/3}\le\chi_R\le CR^2,\qquad
\chi_T/T^2\le C_{\rm sl}\chi_R/R^2\quad(T\ge R\ge1).
\tag{CO1}
\]
The susceptibility sums restrict insertions in that one state; they are not finite Gibbs-box susceptibilities. The all-scale lower estimate is an older original-unit result. This audit checks its use against the already completely reviewed own native adoption proof, rather than claiming a fresh complete read of the new peer's separate susceptibility-adoption pair. Only the coarse lower bound in (CO1) is needed, not a rate in the stricter divergence \(\chi_R/R^{4/3}\to\infty\).

For \(M\ge r^\gamma\), set
\[
\theta=\frac{4\gamma/3-2}{\gamma-1}>0.
\]
The lower bound at \(M\), upper bound at \(r\), and \(\log r\le\log(M/r)/(\gamma-1)\) give
\[
\log(\chi_M/\chi_r)\ge\theta\log(M/r)-C.
\tag{CO2}
\]
The peer introduces \(u_k=\log\chi_{2^k}\), \(k_0=\lceil\log_2r\rceil\), \(K=\lfloor\log_2M\rfloor\), and \(D=K-k_0\). Rounding yields
\(u_K-u_{k_0}\ge aD-C\), \(a=\theta\log2\). Sliding gives the fixed increment bound \(0\le u_{k+1}-u_k\le B=\log(4C_{\rm IR})\).

It omits the first \(b=7\) increments and fewer than \(h\) final increments, where \(h\) is fixed with \((\log2)/h\le a/4\). These omissions cost only \(B(b+h)\) once. On the remaining disjoint blocks, total gain is at least \(aD/2\) for large enough \(r\). A bad block gains less than \(\log2\); any block gains at most \(Bh\). Therefore the number of good blocks is at least \(aD/(4Bh)\), hence at least \(c_\gamma\log(M/r)\).

The associated dyadic radius is shifted back by the fixed factor 128, so each good block gives
\[
\chi_{Tm}\ge2\chi_{128m},\qquad r\le m,\qquad Tm\le M,
\quad T=2^{7+h}.
\tag{CO3}
\]
In particular \(m<M/2\). The proof counts distinct scales and explicitly pays its initial and terminal losses. Its onset \(r\ge r_\gamma\) makes those losses uniform in every permitted \(M\). This is a correct alternative to the own RA block condition
\(\chi_{96Lm}\ge\chi_{96m}+\chi_m\).

## 3. All four regularity properties

The excess shell in (CO3), together with MMS, gives
\[
q(128m)\ge c_T\chi_m/m^3,\qquad q(j)=G(je_1).
\]
Restricting \(\chi_m\) to the cube of radius \(\lfloor m/96\rfloor\), whose points have \(\ell^1\) norm at most \(m/32\), gives
\[
q(128m)\ge c_T' q(m/32).
\tag{CO4}
\]
The dyadic assumption \(m\ge256\) makes \(m/32\) integral. The small cube has a fixed positive fraction of \(m^3\) sites; using the entire \(m\)-cube for this lower comparison would have the wrong norm relation, but the peer does not do so.

MMS now places every covariance on \(\operatorname{Ann}(m/2,8m)\) between \(q(128m)\) and \(q(m/32)\), proving P1 on the exact wider Panis annulus.

For P2, the positive spectral measure is that of
\(q(j)+G((j,z_\perp))\), with mass \(1+G((0,z_\perp))\le2\). The elementary spectral kernel inequality gives
\[
0\le G((j,z_\perp))-G((j+1,z_\perp))
\le Cj^{-1}q(\lfloor j/2\rfloor).
\]
There is no claimed positive spectrum for an individual off-axis correlation. At \(z_\perp=0\) the sequence is \(2q(j)\), so the normalization remains correct.

The two explicit diagonal reflection planes also pass scrutiny. For a maximal coordinate \(z_i=n=|z|\), reflections in \(x_i+\varepsilon x_j=-1\) and \(x_i-\varepsilon x_j=-1\), with the peer's specified translated test points, give
\[
G(z+e_i)\le G(z+\varepsilon e_j)\le G(z-e_i).
\]
The side conditions reduce to \(n\ge|z_j|\), including ties and points on the reflection plane. These lattice reflections preserve nearest-neighbor couplings. Thus the normal spectral estimate controls every coordinate increment.

For \(m/4\le|z|\le9m\), the two normal indices \(n-1,n\) and their half-indices have sufficient margin to bound each increment by \(Cm^{-1}q(m/32)\). A path of \(\ell^1\) length less than \(m/4\) between two points of the target annulus stays in this enlarged annulus. Longer separations use P1 directly. Conversion between \(\ell^1\) and infinity norms costs only fixed dimension constants. This proves P2 for all point pairs, not only for normal displacements.

The shell \(\operatorname{Ann}(m,2m)\) contains order \(m^3\) points, each at least \(q(128m)\), so (CO4) implies P3. For P4, the core is bounded below by \(c\chi_m/m^3\); at a farther point of radius \(L\), MMS and sliding give \(G(y)\le C\chi_m/(m^2L)\). Their ratio is at most \(C_Tm/L\), so one fixed far multiplier gives the required factor one-half for every farther point. Selecting one residue class of dyadic indices imposes any additional fixed spacing at a constant loss.

Thus the new peer abundance theorem proves precisely the P1–P4 hypotheses required by the older current comparison. It applies at criticality only. Neither \(\gamma=3/2\) nor a near-critical uniform theorem is asserted.

## 4. The pair-current upgrade is a valid substitution

The predecessor at ebfb540c supplies, for a selected finite regular family,
\[
\eta_1(n,N)\le C\left[
L^{-1/2}+(MN^{-\kappa})^{1/2}+n^2/r
\right],\qquad \kappa<1/3.
\tag{CO5}
\]
Its finite source switch, same-law two-hit estimate, finite-spin coefficient passage, full-count parity kernel, and fixed-mixture endpoint-to-IIC limit were already completely audited. Their hypotheses read only the family's regularity and separation; the old \(\gamma>2\) was used solely to obtain many radii.

The new peer chooses
\[
3\delta<\kappa<1/3,\quad
3/2<\gamma<\kappa/(2\delta),\quad
2\delta<\alpha<\kappa/\gamma,\quad
\gamma\alpha<\beta<\kappa.
\]
For every \(\delta<1/9\), these intervals are nonempty. With \(r=\lceil N^\alpha\rceil\) and \(M=\lfloor N^\beta\rfloor\), all geometric and small-error hypotheses of (CO5) hold. The three terms are \(O((\log N)^{-1/2})\), \(O(N^{-(\kappa-\beta)/2})\), and \(O(N^{2\delta-\alpha})\). This proves the claimed rate uniformly over all \(n\le N^\delta\), \(x\in\Lambda_n\), and \(p\notin\Lambda_N\).

The pair density remains \(Cn^{37}\). Consequently its logarithmic-window chi-square condition remains \(\zeta<1/74\); a larger allowed polynomial observation window does not change the TV logarithmic rate or that density cost. The divergence orientation and the root-zero specialization are correctly retained.

## 5. Overlap and distinct observation laws

| Item | New peer proof at 8c2ad838 | Frozen own proof |
| --- | --- | --- |
| Native lower susceptibility | Older all-scale \(cR^{4/3}\), correctly credited | Same retained older native input |
| Critical regularity range | \(\gamma>3/2\) | RA1–RA16: \(\gamma>3/2\) |
| Count construction | Fixed 128 buffer and additive log-increment blocks | Fixed 96 buffer and good-block multiplicative ratios |
| Moving-start onset | \(r\ge r_\gamma\), \(M\ge r^\gamma\) | Any \(r\ge1\), \(Q\ge N_\gamma\), \(Q\ge r^\gamma\) |
| Current object | A specified pair source \(\{x,p\}\), arbitrary remote direction | Complete Gaussian odd Taylor law with its original \(H_{N,x}(z)\) |
| Relevant far-scale error | \((MN^{-\kappa})^{1/2}\), \(\kappa<1/3\) | \((M/N)^{1/2}\), after ghost field removal and annular susceptibility cancellation |
| Proved polynomial window | \(\delta<1/9\) | Ghost theorem: \(\delta<1/3\) |
| Local chi-square scope | One-port, one orientation, \(\zeta<1/74\) | Repaired/conditioned full source, both orientations, \(\zeta<1/70\) |

The abundance mechanisms have substantial mathematical overlap. Different buffer constants and counting arrangements do not create a distinct research target. The onset formulations both cover the diverging power radii used in their current applications.

The two current theorems concern different source laws. The Gaussian-source exponent \(1/3\) is not an assertion about every individually prescribed far endpoint, and the peer pair exponent \(1/9\) does not give a general odd-port law. Both preserve complete local integer counts. Neither controls the complete macroscopic surplus record or the old joint inner/exterior modulus.

## 6. Provenance and stopping point of this audit

Exact peer bytes and the API fetch record are preserved in the companion ledger. The own RA author and its separate source review, the frozen ghost author, and the original pair-adoption audit are also pinned there to document the overlap. No dependency pin of an earlier frozen file is replaced. No second adoption of an already retained susceptibility result is presented as a new theorem.

The primary regularity, MMS, positive transverse spectral, sliding infrared, and two-hit ingredients were already freshly read and reconstructed in the preceding audits. This bounded audit performs a complete read of the two newly supplied peer files and independently checks their new counting, geometric, and exponent arguments. It does not claim a fresh complete read of every historical cited paper or every older original-unit source.

No numerical work, graph enumeration, or current cutoff was used. Hashing verifies source identity only. The original fixed pure-power amplitude, full-sequence non-Gaussian field limit, full OS conjunction, and conformal covariance remain open.

