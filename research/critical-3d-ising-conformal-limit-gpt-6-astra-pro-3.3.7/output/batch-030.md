# Batch 030 — a fixed physical plane bond has strictly positive response

2026-10-12 UTC. Unit **Ising 3.3.7**. Scientific report of the complete SPB030 result, after the author's actual reception of its new independent review. This report does not record a batch publication, a future root adoption or a new mathematical review vote.

## 1. Outcome and original target

For the original undiluted critical nearest-neighbor Ising state on \(\mathbb Z^3\), one preassigned plane bond detects **every deterministic nonzero nonnegative summable upper-half source**. The response is strictly positive, with an explicit sum of positive diagonal contributions. The witness is a bounded positive-coefficient even polynomial depending on just the two endpoint spins. No H2, \(E_\Delta\), Gaussian-branch hypothesis G or asymptotic correlation estimate is used in this theorem. [SPB, SPB1–22][SPB]

This is an original-law strictness result. The displayed guarantee does not stay of order one for sources separated from the plane by a fixed physical height as the mesh tends to zero. Its decay is the cost of the particular certificate, not an upper bound on the actual response. The missing macroscopic amplitude remains a separate problem. [SPB, SPB23–24][SPB]

The original research target is still to construct fixed \(c>0\) and \(\Delta\in(1/2,1)\) for which
\[
\Phi_a(f)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}f(ax)\sigma_x
\]
converges, along **all positive real meshes**, to one non-Gaussian tempered-field law, together with every mixed moment for real Schwartz tests. The target also includes unit Riesz two-point normalization, the full scalar OS package including clustering, smooth separated Schwinger kernels, and full finite-image Möbius/SCT covariance. These conjunction requirements remain **OPEN**; SPB does not assert any of them. [SPB, Section 9][SPB]

## 2. Exact original observable and quantitative theorem

Write \(\mu=\mu_{\beta_c}^{\mathrm f}\), with zero field and exponent \(\beta_c\sigma_u\sigma_v\) per unordered nearest-neighbor edge. Set \(H=\{x_1>0\}\), \(P=\{x_1=0\}\), \(\theta(x_1,z)=(-x_1,z)\), \(\mathcal B=\sigma(\sigma_i:i\in P)\), and \(\pi=\mu|_{\mathcal B}\). The conditional field is the **entire actual microscopic plane**.

Fix an arbitrary but thereafter preassigned plane edge \(e=\{i,j\}\), where \(i=(0,i')\), \(j=(0,j')\), and \(|i'-j'|_1=1\). Its witness is
\[
W_e=\frac{1+\sigma_i\sigma_j}{2}
    =\mathbf1_{\{\sigma_i=\sigma_j\}}\in[0,1].
\tag{BR1}
\]
It is globally spin-flip even and has nonnegative coefficients in its even-spin expansion. Coordinatewise spin monotonicity is not asserted or needed.

For deterministic \(0\le w\in\ell^1(H)\), \(w\ne0\), define
\[
U_w=\sum_{x\in H}w_x\sigma_x,\qquad
v_w=\operatorname{Var}_\mu(U_w\mid\mathcal B),\qquad
B_e(w)=-\operatorname{Cov}_\pi(v_w,W_e).
\tag{BR2}
\]
The sum for \(U_w\) converges uniformly and is bounded by \(S_w=\sum_xw_x\). For \(x=(L,z)\in H\), put
\[
n_e(x)=2L+|z-i'|_1+|z-j'|_1,\quad
\epsilon_c=(1+e^{12\beta_c})^{-1},\quad t_c=\tanh(2\beta_c),\quad
b_e(x)=\epsilon_c^{\,n_e(x)+2}t_c^{\,n_e(x)}.
\tag{BR3}
\]
Then the main theorem is
\[
\boxed{\displaystyle B_e(w)\ge\mathcal L_w(e):=\sum_{x\in H}w_x^2b_e(x)>0.}
\tag{BR4}
\]
The same fixed edge works for every such source. Neither its location nor the coefficients are chosen after observing the spins. For \(x=(L,i')\), the single-site bound is \(\epsilon_c^{2L+3}t_c^{2L+1}\). Signed sources are outside this theorem. [SPB, SPB1–6][SPB]

## 3. Finite duplicate law and the single-difference identity

Take two independent samples \(\sigma,\sigma'\) from one finite free zero-field ferromagnet \(\mu_{\Lambda,J}\), and set \(\tau_v=\sigma_v\sigma'_v\). With the ordinary unnormalized partition function \(Z_\Lambda\), the exact marginal and conditional law are
\[
Z_\Lambda(\tau)=\sum_\sigma
 \exp\!\left(\sum_{\{u,v\}}J_{uv}(1+\tau_u\tau_v)\sigma_u\sigma_v\right),
\quad
\rho_\Lambda(\tau)=\frac{Z_\Lambda(\tau)}{Z_\Lambda^2},
\quad
\mu^\tau=\mu_{\Lambda,J(1+\tau_u\tau_v)}.
\tag{BR5}
\]
The map \((\sigma,\sigma')\leftrightarrow(\sigma,\tau)\) is a bijection, so \(\sum_\tau Z_\Lambda(\tau)=Z_\Lambda^2\). The conditional couplings are \(0\) or \(2J_{uv}\).

For finite vertex sets \(A,B\), repeated physical labels are reduced using \(\sigma_v^2=1\). A **single** difference gives
\[
\operatorname{Cov}_{\mu_{\Lambda,J}}(\sigma_A,\sigma_B)
=E_{\mu_{\Lambda,J}^{\otimes2}}\!\left[\sigma_A(\sigma_B-\sigma'_B)\right]
=E_{\rho_\Lambda}\!\left[(1-\tau_B)\mu^\tau(\sigma_{A\triangle B})\right].
\tag{BR6}
\]
There is no extra factor \(1/2\). Expanding each finite ferromagnetic edge factor as \(\cosh J(1+\sigma_u\sigma_v\tanh J)\) proves that all zero-field spin monomial expectations are nonnegative. Thus every integrand in BR6 is nonnegative. BR6 in turn proves the needed covariance inequality, and differentiation in an edge coupling proves the edge-deletion comparison used below. The argument is not circular. [SPB, SPB7–8][SPB]

The auxiliary product field \(\tau\) here is not the physical folded disagreement set of CC/FCS. No replacement of their actual source or mixing laws is made.

## 4. One finite-energy cost per vertex and two disjoint paths

For a finite free nearest-neighbor graph of maximum degree six at uniform \(\beta>0\),
\[
\mu_{\Lambda,\beta}(\sigma_v=s\mid\sigma_{\Lambda\setminus\{v\}})
=\left[1+\exp\!\left(-2s\beta\sum_{u\sim v}\sigma_u\right)\right]^{-1}
\ge\epsilon_\beta:=(1+e^{12\beta})^{-1}.
\tag{BR7}
\]
The tower property preserves this bound under partial conditioning. Sequentially specifying spins on \(N\) distinct vertices therefore gives a pattern-probability lower bound \(\epsilon_\beta^N\).

Given the **entire** independent second sample \(\sigma'\), a prescribed pattern \(\tau|_S=\eta\) means only \(\sigma_v=\eta_v\sigma'_v\) for \(v\in S\). The first sample still has its original law. Integrating this one-sample bound yields
\[
\rho_\Lambda(\tau|_S=\eta)\ge\epsilon_\beta^{|S|}.
\tag{BR8}
\]
There is no second pattern cost, no iid assumption on \(\tau\), and no doubled-temperature finite-energy substitution. [SPB, SPB9–10][SPB]

Let four distinct endpoints \(a,b,i,j\) be joined by two simple vertex-disjoint paths \(P_+:a\to i\), \(P_-:b\to j\) of lengths \(\ell_+,\ell_-\). Specify \(\tau=+1\) on the first path and \(\tau=-1\) on the second. There are \(N=\ell_++\ell_-+2\) distinct prescribed vertices, \(\tau_i\tau_j=-1\), and every retained path edge has conditional coupling \(2\beta\).

For each such \(\tau\), delete all other edges by the proved ferromagnetic comparison. The two remaining free chains are independent. On one chain, changing variables to its first spin and successive edge products gives independent edge products of mean \(\tanh(2\beta)\). Consequently the four-endpoint expectation is at least \(\tanh(2\beta)^{\ell_++\ell_-}\).

In BR6 the retained event has multiplier two and all discarded contributions are nonnegative. Hence
\[
\operatorname{Cov}_{\mu_{\Lambda,\beta}}
 (\sigma_a\sigma_b,\sigma_i\sigma_j)
\ge2\epsilon_\beta^{\,\ell_++\ell_-+2}
       \tanh(2\beta)^{\,\ell_++\ell_-}>0.
\tag{BR9}
\]
This is a bound under the exact original finite spin law. It has no selected-path normalization to suppress. [SPB, SPB11–13][SPB]

## 5. Fixed paths, the critical free limit and original plane identification

For \(x=(L,z)\), choose the upper path horizontally at height \(L\) from \(z\) to \(i'\), then vertically to \(i\). Choose the lower path horizontally at height \(-L\) from \(z\) to \(j'\), then vertically to \(j\). Shortest coordinate-ordered tangential routes are simple. Their interiors are in opposite open half-spaces and their plane endpoints differ, so they are vertex-disjoint even when their planar projections overlap.

The total path length is exactly \(n_e(x)\). First fix \(x,e\) and these paths; then take symmetric free boxes containing them to infinity at \(\beta_c\). All spin moments in BR9 are fixed cylinder moments. The canonical free passage gives
\[
\operatorname{Cov}_\mu(\sigma_x\sigma_{\theta x},\sigma_i\sigma_j)\ge2b_e(x).
\tag{BR10}
\]
An infinite-volume construction of the auxiliary \(\tau\)-conditioned model at doubled coupling is unnecessary. Growing paths are not interchanged with the volume limit. [SPB, SPB14–15][SPB]

The old IF theorem supplies conditional independence and identical reflected laws of the two original half-spaces given **all** of \(\mathcal B\). Writing \(m_x=E_\mu(\sigma_x\mid\mathcal B)\), this gives
\[
E_\mu(\sigma_x\sigma_{\theta x}\mid\mathcal B)=m_x^2,\qquad
v_x=\operatorname{Var}(\sigma_x\mid\mathcal B)=1-m_x^2.
\tag{BR11}
\]
Therefore
\[
-\operatorname{Cov}_\pi(v_x,W_e)
=\frac12\operatorname{Cov}_\mu(\sigma_x\sigma_{\theta x},\sigma_i\sigma_j)
\ge b_e(x).
\tag{BR12}
\]
The half comes only from \(W_e\) and cancels the two in BR10. This step uses the original IF result, not an assumption that arbitrary infinite reflected halves automatically factor. [SPB, SPB16–17][SPB]; [IF, Section 2][IF]

## 6. Why all diagonal terms can be retained

Set \(c_{xy}=\operatorname{Cov}_\mu(\sigma_x,\sigma_y\mid\mathcal B)\) and \(a_e(x,y)=-\operatorname{Cov}_\pi(c_{xy},W_e)\). The inherited CC theorem gives
\[
a_e(x,y)\ge0\qquad(x,y\in H).
\tag{BR13}
\]
This is an **entrywise** statement. Positive semidefiniteness of the source-index response matrix alone would not justify discarding off-diagonal entries.

CC proves this sign through the actual physical fold: the finite domain law is proportional to \(Z_q(D)Z_t((H_\Lambda\setminus D)\cup P_\Lambda)\), with plane edges counted once. A partition-function lattice inequality gives FKG; the conditional \(q\) source-pair observable increases with \(D\), whereas the conditional even plane monomial decreases. Sector independence, then fixed-cylinder passage and IF, identify the resulting sign with the original conditional covariance. That mechanism, including repeated labels, is inherited and credited to CC. [CC, CC3 and CC14–16][CC]; [SPB, SPB18][SPB]

For finite \(F\subset H\),
\[
B_e(w\mathbf1_F)=\sum_{x,y\in F}w_xw_y a_e(x,y)
\ge\sum_{x\in F}w_x^2 a_e(x,x)
\ge\sum_{x\in F}w_x^2b_e(x).
\tag{BR14}
\]
Only off-diagonal terms of this **same response** are discarded. This does not sum unrelated variance lower bounds or overlapping full-complement conditional energies.

The countable family of conditional covariance bounds has a common full-measure event, on which \(|c_{xy}|\le1\). The coarse bound \(|a_e(x,y)|\le2\) makes the double series absolutely convergent, bounded in absolute sum by \(2S_w^2\). If \(F_n\uparrow H\) and \(r_n=\sum_{x\notin F_n}w_x\), then
\[
\|U_w-U_{w\mathbf1_{F_n}}\|_\infty\le r_n,\qquad
\|v_w-v_{w\mathbf1_{F_n}}\|_\infty\le4S_wr_n.
\tag{BR15}
\]
The conditional second-moment term and the squared conditional-mean term each have error at most \(2S_wr_n\). Thus the true responses converge to the absolutely convergent double series independently of exhaustion. The nonnegative diagonal partial sums increase to BR4, which is finite since \(b_e(x)\le1\) and \(\sum_xw_x^2\le S_w^2\), and strictly positive since some \(w_x>0\). This pays the full fixed-\(\ell^1\) theorem. [SPB, SPB19–20][SPB]

## 7. Actual source-law and Bayes consequences

Strict response first implies \(Z_w:=E_\pi v_w>0\): if this expectation vanished, the nonnegative \(v_w\) would vanish almost surely and the response would be zero. The normalizer is therefore paid before any density is introduced.

Let \(Q_w=(U_w-\theta U_w)/2\) and \(z_w=E_\mu Q_w^2\). The bounded \(\ell^1\) approximation and IF give \(E(Q_w^2\mid\mathcal B)=v_w/2\), so \(z_w=Z_w/2>0\). The actual full-spin tilt \(d\mu_w=(Q_w^2/z_w)d\mu\) has plane marginal
\[
\frac{d\pi_w}{d\pi}=\frac{v_w}{Z_w},\qquad
B_e(w)=Z_w[\pi(W_e)-\pi_w(W_e)].
\tag{BR16}
\]
This restates the inherited FCS/PSB identity in the bounded summable-source scope; it is not a hidden-set or independent-current density.

Using TV convention \(\|\pi_w-\pi\|_{\rm TV}=\sup_A|\pi_w(A)-\pi(A)|\), the witness is itself an indicator. Covariance Cauchy–Schwarz and \(\operatorname{Var}(W_e)\le1/4\) then give
\[
\|\pi_w-\pi\|_{\rm TV}\ge\frac{\mathcal L_w(e)}{Z_w}>0,\qquad
\operatorname{Var}_\pi(v_w)\ge4\mathcal L_w(e)^2>0.
\tag{BR17}
\]
There is no additional factor two in TV. These are finite, fixed-source statements. They do not assert a uniform lower bound on \(Z_w\), TV or normalized fluctuations in a scaling family. No transfer of the positive-even cone to a generally nonlocal optimal Bayes threshold is required. [SPB, SPB21–22][SPB]

## 8. The exact scale cost and the remaining original response gap

Let \(\lambda_c=-\log(\epsilon_ct_c)>0\), so \(b_e(x)=\epsilon_c^2e^{-\lambda_cn_e(x)}\). For the candidate physical weights \(w_{a,x}=ca^{3-\Delta}f(ax)\), take fixed \(c>0\), \(\Delta\in(1/2,1)\), and nonzero \(0\le f\in C_c^\infty(H)\) with distance at least \(h>0\) from \(P\). Then \(L=x_1\ge h/a\) on the source support and
\[
0<\mathcal L_a(e)
\le\epsilon_c^2 e^{-2\lambda_ch/a}\sum_xw_{a,x}^2
=O_f\!\left(a^{3-2\Delta}e^{-2\lambda_ch/a}\right)\longrightarrow0.
\tag{BR18}
\]
Compact smooth Riemann sums give the uniform bound for all sufficiently small positive real \(a\). A positive source ball contains mesh points at every sufficiently fine real mesh, so the strict sign is not restricted to a selected subsequence.

The two valid inequalities are \(B_e(w_a)\ge\mathcal L_a(e)\) and the upper bound **on \(\mathcal L_a(e)\)** in BR18. They imply neither an exponential upper bound on \(B_e(w_a)\) nor that the actual response tends to zero. They also do not turn positivity at every mesh into a uniform macroscopic response or a Gaussian contradiction.

FCS's actual compensated response still has a deletion contribution and a reflection-edge repair contribution. Both are nonnegative in its stated cone, and the repair cannot be dropped when seeking a lower bound. The finite nonnegative covariance certificate above does not identify a positive lower bound for the full compensated macroscopic average. The original Gaussian-branch exclusion would still need a nonvanishing normalized fluctuation or response floor, beyond the guarantee paid here. [SPB, SPB23–24 and Section 9][SPB]; [FCS, response interface][FCS]

## 9. Proof ownership, actual source depth and complete review

The contributors are **root and audit_response**. Root proposed the two-path duplicate-spin certificate, its constants and the single-spin response identification. Audit_response checked that proof, supplied paths for every preassigned edge and upper vertex, and paid the full \(\ell^1\) diagonal sum, source-law consequences and scale cost. Neither contributor provides an independent vote.

The finite duplication/GKS method is classical, and CC's entrywise sign and IF's whole-plane conditional product are inherited inputs. The bounded source comparison did not establish worldwide or whole-repository priority. The adopted result is the explicitly proved original-state strict bound in BR4. The separate LS route assessment, external dilution results, SAC intake and literature screening are not SPB proof premises.

| Source | Actual retained reading and use |
|---|---|
| CC, main blob 0f31bc91afb452a16bf23c863f7caef3dbb7d0ac | Author actually read LF1–205, including the complete necessary physical-fold/FKG/CC14–16 proof, and LF369–475 for attribution and scope. Not described as a new reading of all 475 LF. |
| IF, main blob aa38b75deb4bfb22ef40f08631ab311bac009acb | All 159 LF actually read through the GitHub plugin at fixed commit fb22c4ebe822a3ba4c148fbdf56de3b2516a333e during the preceding preparation. Original Section 2 and inherited IHR ownership are retained. |
| [Grimmett, arXiv:0901.1625v2](https://arxiv.org/pdf/0901.1625v2) | Original model/statements extracted LF44–202 and complete required proof LF227–380 actually read during IDU preparation; SPB supplies its finite zero-field argument in full. |
| [Friedli–Velenik, author Ising chapter](https://www.unige.ch/math/folks/velenik/smbook/Ising_Model.pdf) | General-interaction model, Theorem 3.49 and complete proof extracted LF4922–5176 actually read previously. No full-book or PDF-pixel reading is claimed. |
| PO / FCS / PSB | Actual bounded reads PO LF1–185, FCS LF225–338, and PSB LF17–63 plus 176–199. Their earlier authorship and the distinction between matrix order, entrywise signs and compensated physical response are disclosed. |

Reading the own-unit proofs or their ledgers does not create a new complete direct reading of every classical ancestor. The unsuccessful Kelly–Sherman retrieval remains unsuccessful; no missing PDF pixels or byte identities are invented. The review independently states its own exact direct-source read domain. [SPB, Section 8][SPB]; [Handoff, Section 4][Handoff]; [Review, Section 2][Review]

Peer032 supplied **one new complete noncontributor review**, covering all SPB1–24, every unnumbered proof and all 84 LF of the original handoff. Its final disposition is **PASS, no required changes**, with no revision round. Prior project roles are disclosed and the review is not called blind. Audit_response then actually read the entire final 232 LF in ranges 1–90, 91–180 and 181–232, recomputed identities and obtained the separate clock **21:55:24 UTC** before accepting without reservations. The appended acceptance LF85–96 was actually read back, followed by metadata and the separate clock **21:56:22 UTC**. [Review, Sections 1 and 13][Review]; [Handoff, Section 8][Handoff]

| Frozen scientific object | Exact identity |
|---|---|
| SPB main, 21,439 B / 255 LF | Git blob 186009d35da8017fa6f219a4d8ed55508e6dc164; SHA256 9e7452f5eed2fb4509d26622e1247870213ebfa1d64d414334a48502930a1258. |
| Final review, 23,432 B / 232 LF | Git blob 31e248fa88561f4e6409736f07e5d0cc7257c909; SHA256 592f2e4cbf2e08b65290dba0d75f4072fe137fe826324e225abf85d7ef410f5e. Reviewer final readback clock: 21:52:05 UTC. |
| Accepted handoff, 17,730 B / 96 LF | Git blob 6198c61d0faa4625ab422aa0e1cce5835babfd83; SHA256 2b1e1a0e8922481d9ee8c67c68aab9e8ce1a4ee9afa50caac6625811f87ba37f. |
| Exact historical handoff prefix, 14,810 B / 84 LF | Git blob 4449c2dc9dff2d680fcf8a22a5d3e5a236a5ae5f; SHA256 6800dc3a6aadda6b11ebca62d80d1ae84ff34c3e868a02ce846beee8703bc3c3. Preserved byte-for-byte. |

The main and review stayed unchanged through author reception. No mathematical program, simulation, enumeration, CAS or old checker was used. The report records the completed proof and reception only; batch commit identities, publication receipts, Forum records, final file counts and root assembly actions belong to separate administrative records.

[SPB]: ../work/strict-plane-bond-response.md
[Review]: ../work/review-strict-plane-bond-response.md
[Handoff]: ../msg/strict-plane-bond-response.md
[CC]: ../work/conditional-cumulant.md
[IF]: ../work/information-flow.md
[FCS]: ../work/folded-cluster-source-law.md
