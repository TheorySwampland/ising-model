# Batch 27: two-visit input audit and weighted occupied-branch calculation

Unit Ising 3.3.2. Audit date 2026-10-07 UTC. This investigator works read-only in the repository and writes only this scratch record and one exact peer-source copy. No repository, remote, forum, or other unit is changed.

This is an independent audit of retained inputs and of the proposed finite parity-Harris argument, with contributing deductions stated below. In particular the two-parity constant improvement and the localized-connection limit proof are contributions to the prospective batch; if incorporated, this record is not to be counted as an author-independent full review of the resulting batch manuscript. No frozen batch27 main manuscript was supplied or reviewed.

## 1. Read scope and attribution

I read the complete own native-path-capacity-anchor.md and review-native-path-capacity-root.md, including their entire finite proof, source-distance application, all limiting steps, conditional power assertion and capacity obstruction. I separately read weighted-clock-source-mass.md in full. For the present occupied-edge limit issue, I read source-component-branch-count.md §5 in full, its §6.1 in full and the surrounding §4 and §7 statements. The parity-count kernel was read in selected-vacuum-swap.md §9 (the rest of that file is not newly reviewed).

The primary [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) was reopened and read at Appendix A.1, the complete Lemma A.1 and its proof (A.1)–(A.3), and Appendix A.2, the complete Proposition A.3 and finite proof (A.10)–(A.16), together with the adjacent scope warning. This is the finite two-query theorem; the paper expressly says that this proof does not extend to a general k-step bound for k>2. Its dimension-four main theorem is not an input here.

The peer unit 3.3.1 source-cluster-collision.md was fetched read-only at actual published commit a00addecb1759c7468f0951746131ae2d949f92a, then read completely. Its §1 already states the same source-averaged two-visit bound, including the maximum negative correction and all repeated labels. Its §2 studies intersections of two independently augmented clusters, not the one-cluster weighted mass below. It explicitly distinguishes that four-current experiment from the physical fourth defect.

The following exact bytes identify the read versions. Hashing was restricted to the named permitted files.

| File | Bytes | Git blob | SHA-256 |
| --- | ---: | --- | --- |
| Own native-path-capacity-anchor.md | 27929 | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd | 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3 |
| Own review-native-path-capacity-root.md | 7743 | ea79b58abed9c26605c670271b0cca2ae01196f3 | 9b98928232920bd0a69b24692efc687292a166a250358abf173a5d6a5ef5f497 |
| Own weighted-clock-source-mass.md | 19452 | 00033e30d872de8bd93b3873be65ddfb92379d20 | 1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0 |
| Own source-component-branch-count.md | 22109 | 11e8ee9ddaf392f50a941578ab65c5f25ada32b5 | 8d8b55c2dc58ed024139a6fde7c8dda5c6e926387068d0ae9b00f1627d3a50be |
| Own selected-vacuum-swap.md, only §9 newly read | 32563 | a7b873611d51d627c1dc21c48bd053c1ac6be80e | 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |
| Peer 3.3.1 source-cluster-collision.md | 13963 | c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a | fc82269109b330b5b5397cbc8716d38c8ce81160a3db650a066e125abeb6f628 |

The exact peer copy is in scratch as batch27-peer-source-cluster-collision.md. Its complete-byte Git hash agrees with the fetch result. The own input hashes are local content identities; this audit does not independently claim a new remote-tree binding for all own files.

Scoped rg searches over the available local research materializations examined occupied/branch, parity/Harris, source-mass/second-moment, and the displayed weighted-mass notation. These found the existing warnings that induced branching does not mean occupied branching, the retained one- and two-visit results, and WC's first-moment estimate. I did not find the explicit one-component inequality E M_w(K)^2≤2||Gw||∞² or an occupied-branch moment comparison in those searches. This is a bounded text-search report, not an exhaustive remote or literature priority claim: some peer proof files were not in the local materialization, as the separately fetched collision file illustrates.

## 2. The old two-visit theorem is valid, including repeated labels

Let H be finite, with positive finite Ising edge couplings on a connected component, nonnegative nonzero endpoint source w, covariance G, F=Gw and V=wᵀGw. Q_w samples ordered marks a,b with probability w_aw_bG_ab/V, then independent full integer currents with sources a△b and the empty set. K is the complete positive-support component of the marked root a. The diagonal a=b keeps its marked root. These are the augmented laws of WC; the symbol Q_w in §1 of the old capacity note denotes a different, native odd-component law, so its notation must not be carried over without clarification.

The retained augmented identities are
\[
Q_w(z\in K)=F_z^2/V,\qquad
Q_w(z,u\in K)
\le\frac{2G_{zu}F_zF_u-G_{zu}^2\max(F_z^2,F_u^2)}{V}
\le\frac{2G_{zu}F_zF_u}{V}.
\tag{Q1}
\]

For fixed marks, switching at z gives the prefactor G_az G_zb/G_ab times a connection under sources az,zb. Explore the complete component C_u of u under the double-vacuum reference law, on z outside C_u. The respective exterior record-density ratios are αγ, α and γ, where
\[
\alpha=G_{H\setminus C_u}(a,z)/G_H(a,z),\qquad
\gamma=G_{H\setminus C_u}(z,b)/G_H(z,b).
\]
Zero extension at a removed marked endpoint and GKS give 0≤α,γ≤1. Thus αγ≥α+γ−1 gives the required connection upper bound with the double-vacuum connection subtracted. Its probability is G_zu². Original-source smearing yields Q1. The intermediate ratios need only be used when their denominators are positive; disconnected or zero-coupling cases follow by working in the relevant positive-coupling components or finite continuity.

If z=u the nonconnection event is empty and the bound with subtraction is exact. If a=z or b=z the relevant canceled switched pair gives ratio one on the nonconnection event. If a=b≠z the ratios agree, but generally are not one. This last distinction is already explicit in the frozen own proof and review. There is no missing distinctness condition.

## 3. A deterministic observer does not replace the endpoint source

For any nonnegative deterministic observer f on H define
\[
M_f(K)=\sum_z f_z\,1_{\{z\in K\}}.
\]
All expectations in this section remain under Q_w. Expanding the square over all ordered pairs, including z=u, and using Q1 gives
\[
E_{Q_w}M_f=\frac1V\sum_z f_zF_z^2,\qquad
E_{Q_w}M_f^2
\le\frac2V\sum_{z,u}f_zF_zG_{zu}f_uF_u
=\frac2V\langle fF,G(fF)\rangle.
\tag{Q2}
\]
There is no replacement of F or V by Gf or fᵀGf. This distinction remains essential when f=w1_D observes only a cube while the full Gaussian w chooses the endpoints.

Put λ=||F||∞. Entrywise nonnegativity gives, for f=w,
\[
E M_w^2\le\frac{2\lambda^2}{V}\,w^\mathsf TGw
=2\lambda^2.
\tag{Q3}
\]
The exact first moment and weighted Cauchy–Schwarz give
\[
\frac VW\le E M_w\le\lambda,\qquad W=\sum_z w_z.
\tag{Q4}
\]
Q3 is an immediate deterministic contraction of the already proved two-query bound, not a new visitation theorem. WC19–WC20 already supply the original-source lower tail and the first moment. Q3 strengthens their upper probability tail from C/R to C/R² at the susceptibility scale, and gives uniform integrability of the normalized first powers. It does not by itself give uniform integrability of the second powers.

## 4. The proposed vacuum-parity comparison passes

Assume the graph is simple and every vertex in supp f has at least three available incident edges of coupling β>0. Fix a deterministic three-edge star T_z at each such vertex. Define
\[
L_f(K)=\sum_z f_z\,1_{\{z\in K,\ d_{\mathrm{supp}(n_1+n_2)}(z)\ge3\}}.
\]
This is degree in the occupied union support, not degree in the ambient graph induced by K, and not degree in the first current's odd-edge graph.

Condition on ordered source marks a,b, the full first current n_1, and the entire edge parity of the independent vacuum n_2. The remaining counts of n_2 are independent over edges. At a parity-even edge the chance of a positive count is p_β=1−sech β; an odd edge is certainly occupied. This follows by summing the complete count weights β^m/m!, with even normalizer cosh β and odd normalizer sinh β. No multiplicity truncation is involved.

For any ordered k-tuple z_1,…,z_k, the event A that all queries connect to the marked root is increasing in these independent even-edge occupancy indicators. The event E that every edge of the union of the chosen stars is occupied is also increasing. There are at most 3k required edges, even if queries or stars repeat. Conditional Harris therefore gives
\[
P(A\cap E\mid a,b,n_1,\operatorname{parity}n_2)
\ge p_\beta^{3k}P(A\mid a,b,n_1,\operatorname{parity}n_2).
\]
On A∩E all queried vertices are occupied branch vertices. Averaging the conditioning and expanding the nonnegative weighted powers yields, for every integer k≥1,
\[
p_\beta^{3k} E M_f^k\le E L_f^k\le E M_f^k.
\tag{Q5}
\]
The upper inequality is pointwise. Neither part is a random-walk-type upper bound for k visits. The FKG statement used here is only Harris association for a conditional independent Bernoulli product, not association of unconditioned random currents.

## 5. Optional two-parity improvement

For an unconditional result under Q_w, one can obtain a larger constant by conditioning on the marks and both parity configurations, leaving both currents' even counts unobserved. Conditional on the parities, all edge counts of each current are independent, and the currents remain conditionally independent. Whenever both edge parities are even, the union edge is absent with probability sech²β. If either parity is odd it is present automatically. Thus the uncertain union edges form independent Bernoulli indicators with parameter
\[
\widehat p_\beta=1-\operatorname{sech}^2\beta=\tanh^2\beta.
\]
The identical Harris proof gives
\[
\widehat p_\beta^{3k} E M_f^k\le E L_f^k\le E M_f^k.
\tag{Q6}
\]
This improves Q5 but does not preserve its stronger conditioning on the complete first-current record. The original source law and parity boundaries remain unchanged in both arguments. For varying edge couplings, use the product of the relevant edge lower probabilities or a positive lower bound over the prescribed stars; a uniform β-free positive constant is not asserted.

## 6. Infinite-volume passage can be local at the inequality step

The prospective theorem concerns the actual infinite finite-pair current laws retained by WC and the screen construction, then their original summable endpoint mixture.

For the Harris comparison one need not condition on an infinite parity configuration or pass a nonlocal event using only local convergence. First fix marks and a finite ordered query tuple. Let A_R require paths from the root to all queries using only edges internal to Λ_R; take R large enough to include the marks, queries and chosen star collars. A_R and its intersection with the star event depend on finitely many integer counts. The finite-graph Harris proof works for this same A_R in every containing outer graph H. At fixed R, take the retained finite-count limit H↑Z³. Then A_R increases to the full connection event as R↑∞, so ordinary monotone convergence gives the claimed comparison in the prescribed infinite current law. Repeated marks create no exception.

The two-visit upper bound passes by the same localization in one direction: in finite H, P_H(A_R)≤P_H(all queries in the full root component), which is bounded by the finite spin expression. Fix R, take H↑Z³ and pass its deterministic coefficients; then R↑∞. The exact one-visit identity needed for Q2's first moment is the retained complete-component identity, passed by the screen and complete-record procedure of WC §4 and BN §5.

For any fixed finite tuple, average the resulting finite-pair inequalities with the original full endpoint weights w_aw_bG_ab/V. Nonnegative summation justifies this directly; alternatively use the source-cutoff total variation bound BN21 with the same probability kernel. Finally sum over observer tuples by Tonelli. Thus Q2, Q5 and Q6 hold for arbitrary nonnegative observers as extended inequalities; use increasing finite observer supports if any sum is infinite. For a summable Gaussian observer M_w≤W is bounded at each fixed N, so all its finite positive powers are finite without invoking unweighted component-moment integrability.

A complete occupied-edge record passage is also available through the retained screen, but a vertex-set-only record is insufficient to distinguish occupied from merely ambient induced degrees. The local proof above avoids that ambiguity.

## 7. Gaussian consequences, localized observers and remaining gap

For the original full Gaussian w_N(x)=exp(−|x|²/(2N²)), every real N≥1, retain λ_N=F_N(0)=||Gw_N||∞≈χ_floor(N), V_N≈N³χ_floor(N), and W_N≈N³. These comparisons are already in WC17 and its sources; they assume no exponent or selected radius. I additionally read the paragraph before H33 in true-deletion-horizon.md: its maximum-at-zero assertion uses the positive covariance Fourier measure and the positive Fourier transform of the lattice Gaussian. Q3 gives
\[
\sup_{N\ge1}E_{Q_N}\left(M_{w_N}/\chi_{\lfloor N\rfloor}\right)^2<\infty.
\tag{Q7}
\]
The same bound holds with L in place of M or with observer w_N1_D. With p equal to either valid constant from Q5 or Q6,
\[
E L_{w_N}\ge p^3 V_N/W_N,\qquad E L_{w_N}^2\le2\lambda_N^2.
\]
These produce a positive-probability lower bound at the susceptibility scale by Paley–Zygmund.

For each fixed r>0, use the observer f_N=w_N1_{\Lambda_{rN}} but keep Q_N, F_N and V_N unchanged. The Gaussian symmetry identity gives F_N(z)≥w_N(z)λ_N: expand w_N(z−y)=w_N(z)w_N(y)exp(z·y/N²), pair y with −y, and use cosh≥1 and G(y)=G(−y)≥0. All sums are absolutely convergent at fixed N. On Λ_rN the source is bounded below by exp(−3r²/2), and for sufficiently large real N its vertex count is at least c_rN³. Consequently
\[
E M_{f_N}=\frac1{V_N}\sum_{z\in\Lambda_{rN}}w_N(z)F_N(z)^2
\ge c_r\chi_{\lfloor N\rfloor}.
\]
Together with Q5 or Q6 and E L_f²≤2λ_N², this proves the existence of c_r,c'_r>0 and N_0(r) such that
\[
Q_N\!\left(L_{w_N1_{\Lambda_{rN}}}\ge c_r\chi_{\lfloor N\rfloor}\right)
\ge c'_r\qquad(N\ge N_0(r),\ N\text{ real}).
\tag{Q8}
\]
Constants may depend on r. This is no uniform statement as r↓0, no assertion that every prescribed box is hit with probability tending to one, and no localization of every occupied branch. Since w_N≤1, the unweighted occupied-branch count in that box also exceeds the same threshold on this event.

Finally Q5 at k=1 for observers 1_ΛR, followed by R↑∞, gives E b_occ≥p³E|K|. BN §6.1 already proves E|K|=∞ at each fixed N using the exact occupation identity and the critical bubble divergence. Thus the total occupied-union branch count also has infinite mean at each fixed N, although it is almost surely finite under the retained component law. The Gaussian weighted first and second moments remain finite. This extends BN's induced-count observation; it does not decide scale-dependent upper-tail tightness.

None of Q2–Q8 places these branches in the native odd first-current component, bounds native capacity from below, controls a surviving-pair covariance drop, or pays the accepted dense-pair interaction cost. The elementary augmentation alone can create occupied branches. A proof of original non-Gaussianity or the full conformal scaling limit is not supplied by these one-component results.

## 8. Decision and verification scope

The old two-visit input, its repeated-label accounting, the deterministic weighted second-moment contraction, the proposed conditional vacuum-parity argument and the stated local limit construction pass this audit. The two-parity improvement is a separately disclosed contribution. The all-real-N conclusions use the retained Gaussian comparisons with their original assumptions. No mathematical enumeration, simulation, fitted exponent, numerical critical temperature, or new code test was run; the only computation identified file bytes.
