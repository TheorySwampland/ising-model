# Two-terminal cell forest: independent review of the original vacuum-loss theorem

2026-10-08 UTC, batch 15. Reviewer: fusion15; author: root. **Pass for TC1–TC12 in their stated finite class.** I read the full frozen author manuscript and complete exact checker, independently reconstructed both the current and spin reductions, the actual-remainder step, the coefficientwise domain comparison, and the averaged bubble bound. I did not participate in the formation of these proofs. I requested one wording correction about strict positivity; the author preserved v1 and made the unique v2 replacement described below.

The reviewed final author object is [two-terminal-cell-vacuum-loss-batch15.md](two-terminal-cell-vacuum-loss-batch15.md), v2, 15,538 UTF-8 bytes / 156 LF, SHA-256 c9a0e0aabc317fdbdd31081d191263d0990fdafea8d24d338b9e1d0b73a1de92, Git blob bdb1fdde41286bbc1d34773984cb91d9ef5df507. The proof has no infinite-volume or critical-amplitude conclusion.

## 1. Model and unchanged current experiment

The skeleton is a simple finite forest on the junctions. Each skeleton edge is replaced by a finite zero-field ferromagnetic cell meeting the rest of the graph only at its two distinct terminals. Cell interiors are mutually disjoint and carry no positive source. One-terminal decorations likewise have no interior source. Every source coefficient is nonnegative and is restricted without rescaling in an induced domain. Zero-source junctions and all cell vertices remain physical vertices.

The definitions TC1–TC2 agree with BA2 and TS2/TS5. In particular,
\[
\Gamma_z^A=E_A^{00}(V_A-V_{A\setminus C_z})^2
\]
is the expectation of a square under two original sourceless integer currents. The deleted component is the full positive-support union component, with an isolated root included. The new \(\Gamma\)'s appearing in \(\Psi_{A\setminus C_w}\) use fresh original currents on the actual induced complement. Neither a parity-only component nor a collision-conditioned law has been introduced.

For this definition and source comparison I fully read the fixed BA manuscript (227 LF, including its separately credited BC appendix), TS lines 1–110, and the full 106-LF FS manuscript. BA's numerical examples and BC's one coefficient are not premises of TC. I did not reread the BA review or the unread TS continuation, and do not claim a fresh independent audit of their complete dependency chains.

## 2. Both reductions are necessary and correct

For a cell with two retained terminals, sum the interior spins at prescribed terminal values. Spin flip makes the two same-sign boundary weights equal and the two opposite-sign weights equal. The resulting positive factor is \(c(1+u\sigma_a\sigma_b)\), with
\[
u=G_{\text{retained cell}}(a,b),\qquad 0\le u<1 .
\]
The lower inequality is GKS. The strict upper inequality uses finite couplings and positive spin atoms at the two different terminal sites; a disconnected retained cell has \(u=0\). A cell with one retained terminal contributes a constant independent of its sign. This proves the exact junction spin marginal and the unique-path product TC6. It would not by itself identify the law of vacuum components.

For that second assertion, restrict one globally sourceless integer current to every cell. Every internal vertex remains even. Each cell consequently has either empty boundary or both terminals as its boundary; a cell with one or no terminal must be sourceless. The cell boundary bits have even incidence at every junction. On a forest, the only even subgraph is empty: remove a leaf and continue in each remaining component. Thus every cell current is sourceless.

Conversely, any collection of sourceless cell currents is a valid global sourceless current. The edge factorial weights multiply, so their partition sum and probability law factor exactly. Repeat the argument for the second independent color. No current-count truncation or sign comparison is used.

The finite switching identity inside one cell gives
\[
P_{\text{cell}}^{00}(a\leftrightarrow b)=u^2.
\]
These hit events are independent over cells. Every connection between two junctions traverses their unique skeleton path. The junction component partition is therefore independent bond percolation on that forest, with parameters \(u_e^2\), exactly as in TC7. The square is essential; neither \(u_e\) nor the tangent of some further coupling can replace it.

Parallel edges, disconnected pieces inside a cell, zero couplings, and one-terminal decorations do not affect this argument. They change the cell partition sums while preserving the boundary-parity and interface statements.

## 3. Complete deletion leaves the correct fresh remainder

Let \(K=C_z\cap L\) be the junctions in a realized full component. If both terminals of a cell survive, that component cannot have visited any interior vertex of the cell: its first entrance would have occurred through a deleted terminal. An internal component meeting neither terminal is unreachable from the junction root. Therefore every cell with two surviving terminals remains physically intact relative to the starting induced graph \(H[A]\), with the same terminal correlation.

A partly erased cell incident to a deleted terminal has at most one surviving junction. Its remaining connected pieces have zero, or one, junction and no other source. Zero-field spin flip makes each such decoration a constant after summation. It cannot induce a field on the surviving terminal.

This proves TC8 for each complete component record, before averaging. Fresh vacuum currents on that actual complement again factor over its retained cells and decorations. Hence the same quotient reduction is valid for the covariance, all junction-rooted \(\Gamma\)'s, \(\Psi\), and the fully averaged \(\mathfrak B\).

The argument also applies when the starting domain \(A\) has already removed interior cell vertices or junctions. First form its actual retained cells, then reduce. No replacement of the complement by an untouched ambient law occurs.

## 4. Coefficientwise comparison and the bubble factor

On the quotient forest the realized loss is
\[
\Delta_z=\sum_{a,b}f_af_b
\left(\prod_{e\in[a,b]}u_e\right)
\mathbf1\{[a,b]\cap K_z\ne\varnothing\}.
\tag{TR1}
\]
The path includes its endpoints; for \(a=b\) it is the single vertex \(a\). Pairs in different deterministic tree components have correlation zero. When two surviving endpoints have a path avoiding \(K_z\), their correlation is unchanged in the complement. In every other nonzero case it is removed completely. This proves TC9, including its diagonal terms and the two ordered copies of an off-diagonal term.

For an induced restriction, GKS in each cell gives \(u_e(A)\le u_e(H)\). Couple the independent bonds by common uniforms, treating missing quotient edges as always closed. The smaller root cluster is contained in the larger one. Any path surviving the smaller graph is the identical skeleton path in the larger graph; both its product of \(u\)'s and its intersection indicator in TR1 increase. Missing endpoints or roots contribute zero.

Consequently every coefficient of the smaller loss polynomial is bounded by its counterpart in the larger loss polynomial on this coupling. Both polynomials have nonnegative coefficients. Multiplication preserves that order, so squaring and averaging proves TC3 coefficientwise. This is a graph-law comparison in this particular architecture, obtained from explicit independent bonds. It does not use FKG for double currents on arbitrary graphs.

For a component \(C_w\) drawn in \(A\), apply TC3 to its realized induced complement:
\[
\Gamma_z^{A\setminus C_w}
\le \mathbf1_{\{z\notin C_w\}}\Gamma_z^A .
\tag{TR2}
\]
The source-independent current law permits coefficientwise averaging. Subtracting inside TC2, multiplying by \(f_zf_w\), and using
\(P_A^{00}(z\in C_w)=G_A(z,w)^2\), gives
\[
\mathfrak B_f(A)\ge
\sum_{z,w}f_zf_wG_A(z,w)^2\Gamma_z^A
\ge\sum_zf_z^2\Gamma_z^A
\ge\sum_zf_z^6 .
\tag{TR3}
\]
The diagonal step uses \(G_A(z,z)=1\). Since the root is always deleted, TR1 contains \(f_z^2\); thus \(\Gamma_z^A\ge f_z^4\). The first two excesses in TR3 are coefficientwise nonnegative, as asserted. In fact the last comparison can also be checked coefficientwise, although that stronger wording is not needed.

The numerical order for powers \(p>0\) follows from the same coupled nonnegative losses. A polynomial coefficient assertion is meaningful here for positive integer \(p\), which is the limitation retained by the author.

## 5. The positive-current bypass example

On the four-cycle \(a,x,b,y,a\) with tangent \(1/2\), the exact two-point functions are
\[
G_H(a,b)=8/17,\qquad G_H(x,a)=G_H(x,b)=10/17.
\]
On \(A=H\setminus\{y\}\), they are \(1/4,1/2,1/2\). With \(f_a=f_b=1,f_x=\epsilon,f_y=0\), direct variance subtraction after deleting the singleton \(x\) gives
\[
\Delta_H=\epsilon^2+\frac{40}{17}\epsilon+\frac{15}{34},
\quad
\Delta_A=\epsilon^2+2\epsilon+\frac12,
\quad
\Delta_H-\Delta_A=\frac{6\epsilon-1}{17}.
\tag{TR4}
\]
At \(\epsilon=1/12\), the difference is \(-1/34\). This singleton record has positive probability in both genuine double-vacuum models: its probabilities are \(144/289\) in the full cycle and \(9/16\) on the path. They follow either by setting all incident integer counts to zero and summing the remainder, or from the exact connected-activity formula.

The third positive source is an interior point of the two-terminal cycle representation. Thus it violates the source architecture of the theorem. The example refutes the proposed pathwise loss comparison in a graph with a bypass. It does not refute the averaged \(\Gamma\) comparison or averaged \(\mathfrak B\) positivity on that graph. The stated TS result already covers positivity of \(\mathfrak B\) for this three-source model.

## 6. Exact execution and the one wording correction

I read the complete 9,559-byte checker, SHA-256 89b74c4625c95a1f54d13c92d349f3fabb6129ec2bf6c993b8ed28247d415d5f. Its high-temperature formula sums all integer counts:
\[
Z_0(S)^2=\frac{I_0(S)^2}{(q^2-p^2)^{|E(S)|}}
\]
when the common tangent is \(p/q\). Its connected-activity recurrence partitions pairs of sourceless currents by the complete component of a fixed root. Crossing counts are zero, with weight one; the complementary factor is the full original vacuum partition sum. I independently reconstructed this recurrence from that partition, rather than interpreting the code as a count cutoff.

The second computation uses independent quotient bonds and their genuine surviving forest covariance. These two routes agree for three prescribed fixtures with five positive source locations, across 384 induced domains. The checks include 960 rooted junction-partition equalities, 4,801 actual complement-variance equalities, 960 \(\Gamma\) equalities, 2,880 covariance equalities, and 384 equalities each for \(\Psi\) and \(\mathfrak B\). All 384 stronger bubble bounds and 960 full-domain \(\Gamma\) comparisons pass. The original kernel normalization/pair identities number 7,360.

I ran the unchanged checker once with uv run. The resulting 5,375 bytes match the author's saved JSON byte for byte, SHA-256 4bfb459dbebc5a2ed6aff2c85ed9320f7ec1f5dd40a0ba500b7b2be602b4b497. These fixtures calibrate the reduction and formulas; the proof for arbitrary cells and any number of junction sources is §§2–4 above.

The original v1 wording after TC4 said that the last bound was strict for a nonzero source. A literal strict-inequality reading would be false on an edgeless forest, where \(\mathfrak B=\sum_zf_z^6\). I requested the exact replacement: “The final lower bound is strictly positive for a nonzero source.” The author made only that replacement. I checked that the retained 15,520-byte v1, SHA-256 347286bf4f787ab04892f72761ddbf32768440fb20f000c90feee6c7280e7f79, becomes the reviewed v2 under this one substitution. No displayed formula or proof step changed.

## 7. Limits of the result and review

The original critical full Gaussian source is positive on all lattice sites. In general it cannot be confined to junctions of a two-terminal cell forest. Neither the original NS stopping record nor its random deleted graph has been shown to have this architecture. TR3 therefore remains a finite class result. Even on an edgeless forest with \(m\) unit sources, \(V=m\) and \(\mathfrak B=m\); the normalized ratio \(\mathfrak B/V^3=m^{-2}\) tends to zero.

For the short plane-channel qualification at the end of TC, I reopened QT lines 1–135 and 245–374, including QT2, QT10 and QT29–35. They give \(\lambda_R^{\rm pl}\asymp\lambda_R/R\), with \(\lambda_R\ge cR^{3/2}\). At fixed plane strength, the maximal individual precision is therefore \(O(R^{-1/2})\), and the weighted row sum is bounded by the plane Schur estimate. Squaring QT10 and summing over a compact plane window gives only an allowed \(O(R)\) bound for the squared-covariance trace after division by \((\lambda_R^{\rm pl})^2\). This is a limitation of that envelope, not a lower bound on the actual trace and not a counterexample to plane recovery.

The complete bulk-profile output-TV proof chain was not reread here and is not used in TC's finite theorem. No new plane sufficiency, conditional-law convergence, critical average, or uniform Binder amplitude follows from this review. The original non-Gaussian Möbius-covariant scaling-limit problem remains open.
