# Removing the strength floor from the same-source Binder-sensitive cubic bound

2026-10-07 UTC. Ising 3.3.3. Author: audit_current_mixing. [Complete independent review](review-strength-uniform-binder-cubic.md) accepted FA1–FA8 without a mandatory mathematical or source correction. The original joint conformal-limit problem remains open.

The published factorial far-row estimate of Ising 3.3.1 does remove the lower strength restriction from BCU, while retaining its original Gaussian bulk source, its original rational Bernoulli mask, and its susceptibility record scales. This follows by combining the peer's new bad-mask estimate with the already proved, sharper good-mask regression calculation BCU20–BCU23. The factorial estimate by itself does not remove the different repeated-index term in the older, more general FC bound. No positive critical amplitude is obtained.

## 1. Fixed sources and complete reading record

The following files were fetched through the GitHub connector at the indicated fixed commits, read in full, and saved with exactly their remote Git-blob bytes. During frozen preparation their exact local copies and metadata were saved in sources/ beside the scratch author. The published [source manifest](../input/strength-uniform-cubic-source-manifest.json) identifies each immutable remote source and that historical cache.

| Source | Commit, blob and exact local identity | Inspection |
|---|---|---|
| Ising 3.3.1, research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/full-mask-far-row-factorial-budget.md | Commit 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735; blob 9697bc826cd3bc51b40f279da1c8e077bfb47168; 9,790 bytes / 277 lines; SHA256 f89e8d1899603dacf1f209f5ca1abf093f7c26bb6f2f57134346609193c4e196 | Complete FB1–FB14, countable passage, attribution and ordered limits. The factorial argument and its Ising application are independently reconstructed below. |
| Same unit, work/review-full-mask-far-row-factorial-budget.md | Same commit; blob 598be03f9ad443d352e9c6f6755f73c36b0c23da; 12,654 bytes / 168 lines; SHA256 40ba346801fa18ba77a5e0161c9a5aa67a2f708294cfa856ce5dadaf9cdbc09e | Complete review, including its exact upstream reading boundaries and its qualification concerning FC's good-mask repeated-index term. Acceptance is not used in place of the calculation. |
| Ising 3.3.3, research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/binder-sensitive-full-mask-cubic.md | Commit 995e3259167d8cbda3e8b6b28ae0d73178d0737a; blob fe18197ec4188a365584950d4d4101d1eaa21055; 20,540 bytes / 311 lines; SHA256 87bed7a10439cc52be6fe743a9c71caaa49107313a3eb27f0ea75d17fc6050c1 | Complete published BCU1–BCU24 and adoption record. Its exact good-mask derivation, collision terms and strength quantifiers were checked again. |

A byte comparison with the previously fully audited frozen BCU author, SHA256 b39847d0a30bb01438528c18f111c9203a26b0a357168937be67f38f652afa80, verifies that publication changed only the opening status and appended the adoption record. The mathematical text is unchanged. The previous full non-author audit is audit-mixing/binder-cubic-review/review-binder-sensitive-full-mask-cubic.md, SHA256 df59fad06f57f58699f718a1b3e05fc10a0e87706164c67ebf4ff8b46e352adb; it already reconstructed the record envelope, same-source interpolation, four-label minimum-spanning-tree estimate and all regression collisions.

This note does not claim a new full reading of every upstream primary theorem. BCU's existing primary-source audit for susceptibility growth, the four-point current inequality, Gaussian normalization and the finite highest-degree Schur estimate is retained. Its published proof has been read directly, rather than inferred from the prior acceptance label. The new input being reused is precisely peer FB1–FB13; the combination with BCU is the extension proved here.

Each newly created source cache initially acquired one extra terminal LF from the local patch writer. Only that new-cache byte was removed after checking that its removal exactly reproduced the connector's remote blob. Existing caches and frozen manuscripts were not changed. Exact repository paths, hashes and the BCU publication-only diff were preserved in the frozen scratch sources/manifest.json and sources/bcu-publication.diff; the published source audit and manifest retain their identities and reading scope.

## 2. Original objects and strengthened statement

Use the prescribed infinite-volume critical free, zero-field nearest-neighbor Ising state on \(\mathbb Z^3\), with its covariance \(G(x-y)\). For real \(N\ge1\), define exactly
\[
 w_x=e^{-|x|_2^2/(2N^2)},\qquad W=\sum_xw_x,\qquad
 X=\sum_xw_x\sigma_x,\qquad
 \lambda=E[X\sigma_0],\qquad V=EX^2,
\]
\[
 \pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda},
 \qquad \delta_N=\frac{-\kappa_4(X)}{2V^2}.
 \tag{FA1}
\]
The bits selecting \(B\) are independent with these exact \(\pi_x\), independently of the spins. All absence flags are known. Conditional on \(B\), let \(P_{d,B}\) be the actual spin-\(L^2\) projection onto all raw monomials of degree at most \(d\), with repeated spin powers reduced by \(\sigma_x^2=1\). Set
\[
 \Delta_B=\|P_{3,B}X\|_2^2-\|P_{1,B}X\|_2^2,
 \qquad \Delta_{N,\alpha}=E_B\Delta_B.
 \tag{FA2}
\]
This permits every measurable mask-dependent coefficient, not just sampled smooth coefficients. Since \(\sum_x\pi_x\le\alpha W/\lambda<\infty\), the full mask is finite almost surely; \(0\le\Delta_B\le V\).

Let \(\mathcal R\) be exactly BCU's deterministic unbounded set of strict integer record indices for \(\chi_n/n^{4/3}\), where \(\chi_n=\sum_{|x|_\infty\le n}G(x)\), with a fixed initial segment removed. The proven actual strict susceptibility growth makes this record set unbounded.

**Strength-uniform extension of BCU.** There exist \(C,\alpha_0>0\) and \(N_0<\infty\), depending only on the fixed model, such that
\[
 \boxed{\quad
 0\le\frac{\Delta_{N,\alpha}}{\alpha^3V}
 \le C\bigl(\delta_N^{8/13}+N^{-1/2}\bigr),
 \qquad N\in\mathcal R,\quad N\ge N_0,\quad
 0<\alpha\le\alpha_0 .
 \quad}
 \tag{FA3}
\]
Both constants and the threshold are independent of \(\alpha\). Thus strengths may decrease arbitrarily rapidly along the records; there is no residual condition such as \(\alpha\ge N/\lambda\). The record restriction itself remains unchanged.

The input to this extension is the actual established all-real-scale package
\[
 W\asymp N^3,\quad cN^{4/3}\le\lambda\le CN^2,\quad
 F_z:=(G*w)(z)\le\lambda,\quad V\asymp W\lambda,
\]
\[
 G(x)\le K/(1+|x|_\infty)\ (x\ne0),\quad
 G(x-y)\le1-\eta\ (x\ne y),\quad
 \eta=\tfrac12\operatorname{sech}^2(6\beta_c)>0.
 \tag{FA4}
\]
The proof uses BCU's spatial record envelope in addition to FA4. It does not assume a critical power law, a fixed-power field limit, or any new exponent. In particular its exponent \(5/3\) is the already established record envelope, not an asserted physical decay exponent.

## 3. Independent reconstruction of the peer's factorial estimate

Let \(Z=\sum_j a_j\xi_j\), with independent Bernoulli bits of probabilities \(p_j\), nonnegative weights \(a_j\le1/s\), \(EZ\le\alpha\), \(sh\ge3\), and \(0<\alpha\le h/[2(e-1)]\). For a finite set write
\[
 b_j=e^{sa_j}-1,\qquad
 H_2=\prod_j(1+\xi_jb_j)-1-\sum_j\xi_jb_j
 =\sum_{|J|\ge2}\prod_{j\in J}\xi_jb_j .
\]
Every term on the right has distinct indices and is nonnegative. Convexity on \([0,1]\) gives
\[
 \sum_j\xi_jb_j\le(e-1)sZ,\qquad
 A:=\sum_jp_jb_j\le(e-1)s\alpha.
\]
For \(x\ge3\), \(1+(e-1)x\le e^x/2\); hence on \(Z\ge h\), \(H_2\ge e^{sZ}/2\). Independence, the product bound and the exponential series yield
\[
 EH_2=\prod_j(1+p_jb_j)-1-A
 \le e^A-1-A\le A^2e^A/2.
\]
Consequently
\[
 P(Z\ge h)\le A^2e^{A-sh}
 \le(e-1)^2s^2\alpha^2 e^{-sh/2}.
 \tag{FA5}
\]
The ordinary centered exponential would retain a one-index term; it cannot be substituted for this factorial remainder.

For countably many indices, \(EZ<\infty\) makes \(Z<\infty\) almost surely. The finite subset expansions defining \(H_2\) increase, while \(A<\infty\) and \(\sum_j\xi_jb_j\le(e-1)sZ<\infty\). Monotone convergence therefore gives the same expectation bound and exactly the same limiting expression. The threshold estimate is applied directly to that limiting expression, avoiding any strict-versus-nonstrict threshold passage. A finite expected number of selected indices is not needed for this abstract lemma.

Apply it at
\[
 L=\lceil N^{1/12}\rceil,\quad h=\eta/4,\quad
 s=L/C_0,\quad C_0\ge K,\quad q_0=1-\eta/2
\]
to
\[
 Z_z=\sum_{|x-z|_\infty>L}\xi_xG(x-z).
\]
The far weights are at most \(C_0/L=1/s\), and \(EZ_z\le\alpha\) follows from the exact mask bound \(\pi_x\le\alpha w_x/\lambda\) and \(F_z\le\lambda\). Choose the common fixed \(\alpha_0\le\eta/[16(e-1)]\). The condition \(sh\ge3\) then holds for all real \(N\) beyond a threshold independent of \(\alpha\). The root bit does not enter \(Z_z\), so
\[
 P(Z_z>h\mid \xi_z=1)\le C\alpha^2L^2e^{-cL}.
\]

The original full-mask good event is
\[
 \mathsf G=\left\{\sup_{z\in B}\sum_{x\in B\setminus\{z\}}G(x-z)\le q_0\right\}.
\]
The empty mask is declared good. No selected site is deleted or forced. Write \(m=\sum_z\pi_z\le\alpha W/\lambda\). Counting a selected root and two distinct selected neighbors within \(L\) costs at most
\(Cm(\alpha L^3/\lambda)^2\).
Outside that local failure, at most one near neighbor contributes, and its covariance is at most \(1-\eta\). If also \(Z_z\le\eta/4\) for every selected root, the total row is at most \(1-3\eta/4<q_0\). The far union bound retains the independent root inclusion probability:
\[
 \boxed{\quad
 P(\mathsf G^c)\le
 C\alpha^3\left(\frac{WL^6}{\lambda^3}
       +\frac{WL^2}{\lambda}e^{-cL}\right)
 =:C\alpha^3\varepsilon_N,\qquad
 \varepsilon_N\le C\left(N^{-1/2}
             +N^{11/6}e^{-cN^{1/12}}\right).
 \quad}
 \tag{FA6}
\]
This holds for the full mask and all finite observation restrictions with the same parameters. In particular
\(\sup_{0<\alpha\le\alpha_0}P(\mathsf G^c)/\alpha^3\to0\)
on the entire real-\(N\) tail. No lower bound on \(\alpha\) was used.

## 4. Why BCU's good-mask estimate has no strength floor

This section uses the published BCU proof, not a subtraction of its old final bad-event upper bound. On a good mask, let \(b=G_B^{-1}F_B\), \(Y=X-\sum_{\ell\in B}b_\ell\sigma_\ell\), \(U(x_1,x_2,x_3,x_4)=-\kappa_4(\sigma_{x_1},\sigma_{x_2},\sigma_{x_3},\sigma_{x_4})\), and \(U_X(i,j,k)=\sum_xw_xU(x,i,j,k)\). BCU18 gives \(|b_\ell|\le\lambda/(1-q_0)\). For each distinct unordered triple \(S=\{i,j,k\}\),
\[
 E[Y\sigma_S]=-U_X(i,j,k)+\sum_{\ell\in B}b_\ell U(\ell,i,j,k).
\]
The actual complete cubic Schur complement is bounded below by a model constant independent of \(B\). After this deterministic good-mask estimate, enlarge only the resulting nonnegative sums; do not assign independent probabilities to repeated labels.

The four contributions from BCU20–BCU23 are as follows:

| Term | Valid annealed good-mask contribution |
|---|---|
| Original source \(U_X(S)\) | \(C\alpha^3V\delta_N^{8/13}\) |
| Square of the mean over regression indices outside \(S\) | \(C\alpha^5V\delta_N^{8/13}\) |
| Repeated outside regression index \(\ell=\ell'\notin S\) | \(C\alpha^4\lambda^2\) |
| Regression index already in \(S\) | \(C\alpha^3WN^2/\lambda\) |

Here the same-source square estimate is
\(\sum_{ijk}w_iw_jw_k U_X(i,j,k)^2\le CW\lambda^4\delta_N^{8/13}\).
The four-point square estimate retaining all labels is
\(\sum_{\ell ijk}w_\ell w_iw_jw_kU(\ell,i,j,k)^2\le C\lambda^4\).
Both are BCU record-scale estimates, independently checked in the original full audit and read again here. The exact outside second moment uses
\[
 E\left(\sum_{\ell\notin S}\xi_\ell U(\ell,S)\right)^2
 =\left(\sum_{\ell\notin S}\pi_\ell U(\ell,S)\right)^2
  +\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)U(\ell,S)^2 .
\]
It retains a single \(\pi_\ell\) for the repeated outside index. The inside contribution uses the exact binary-spin identity \(U(i,i,j,k)=2G(i-j)G(i-k)\) and the actual weighted-bubble bound \(\sup_i\sum_jw_jG(i-j)^2\le CN\); no second observation probability is charged at a feature site.

Every step in that calculation uses only positivity, \(\pi_x\le\alpha w_x/\lambda\), the fixed row threshold, and the BCU record bounds. None uses \(\alpha\ge N/\lambda\). Dividing the displayed contributions by \(\alpha^3V\), with \(V\asymp W\lambda\), gives
\[
 \frac{E_B[1_{\mathsf G}\Delta_B]}{\alpha^3V}
 \le C\left[(1+\alpha^2)\delta_N^{8/13}
       +\alpha\frac{\lambda}{W}
       +\left(\frac N\lambda\right)^2\right].
 \tag{FA7}
\]
This verifies the crucial scope of the imported good-mask inequality.

On bad masks simply use \(\Delta_B\le V\), so FA6 and FA7 give the explicit strength-uniform replacement of BCU24:
\[
 \boxed{\quad
 \frac{\Delta_{N,\alpha}}{\alpha^3V}
 \le C\left[
 (1+\alpha^2)\delta_N^{8/13}
 +\alpha\frac{\lambda}{W}
 +\left(\frac N\lambda\right)^2
 +\frac{WL^6}{\lambda^3}
 +\frac{WL^2}{\lambda}e^{-cL}
 \right],
 \quad N\in\mathcal R,\quad 0<\alpha\le\alpha_0 .
 \quad}
 \tag{FA8}
\]
One common large-\(N\) threshold suffices. For every strength in that interval, FA4 yields respectively
\[
 \alpha\lambda/W\le C N^{-1},\qquad
 (N/\lambda)^2\le C N^{-2/3},\qquad
 WL^6/\lambda^3\le C N^{-1/2},\qquad
 WL^2e^{-cL}/\lambda\le C N^{11/6}e^{-cN^{1/12}}.
\]
The exponential term is at most \(C N^{-1/2}\) on a fixed tail. This proves FA3.

The peer correctly retains the older FC limitation: its general positive-target bound still contains \(\alpha^2N/\lambda\), originating in a coarser good-mask response enlargement. FA3 does not delete that term from FC. It uses the different same-Gaussian-target calculation BCU20–BCU23, in which the outside repeated index costs \(\alpha^4\lambda^2\) and the inside term costs \(\alpha^3WN^2/\lambda\). The peer's full FB theorem and its review are therefore consistent with this extension.

## 5. Limit order, attribution, and remaining obligations

All covariances, source moments, \(\lambda\), \(\pi\), and the good event are those of the prescribed original infinite free state. At fixed \(N,\alpha\) and finite observation/source supports, the finite spin identities and nonsingular Gram projections pass through the free outer-box limit. The Gaussian source cutoff is then removed by its deterministic summable tail and projection contraction. No finite-box susceptibility lower bound or translation-invariant finite-box covariance is inserted.

Under one full mask at these fixed parameters, increasing observation windows eventually contain its whole finite realized selected set. The complete polynomial spaces and good indicators then agree exactly, while all projection gains lie between zero and \(V\). Dominated convergence passes FA7–FA8 to the full mask. Every finite restriction uses the same original probabilities; no covariance-threshold continuity is needed. Only after that construction does \(N\) vary along the records, with any chosen \(\alpha_N\in(0,\alpha_0]\). No rate uniform in the free-box limit and no interchange of \(\alpha\downarrow0\) with that limit is asserted.

The new factorial input and its all-real strength-uniform bad-mask estimate belong to Ising 3.3.1. BCU's Gaussian source, Schur comparison, record-envelope geometry, same-source positive-tensor interpolation and refined regression-collision budgets retain their earlier attribution. The sole new combination here removes the observation-strength floor from BCU.

In particular, on these records, \(\delta_{N_j}\to0\) forces \(\Delta_{N_j,\alpha_j}/(\alpha_j^3V_{N_j})\to0\) for every allowed positive strength sequence, even below the old floor. A separately established positive lower bound for this normalized complete cubic gain on the same records would force a positive fourth-deficit lower bound there. No such lower bound is supplied.

The tail lemma is valid on all large real scales, but the Binder-sensitive extension is still a record-scale statement for the same Gaussian source. It does not establish an all-real Binder-sensitive bound, guarantee intersection with a prescribed Gaussianizing subsequence, cover an arbitrary different positive target at cubic order uniformly in all strengths, control the complete nonlinear posterior, or prove a non-Gaussian conformal scaling limit. Those original obligations remain open.



## Adoption record

The unchanged frozen author is 15,933 bytes / 211 lines, SHA256 1a73639aaa38e07d79a1f6fa18a1f58366df1a799824e7c73087c070b0121d03, Git blob 1addca65fd23b6675731b0f8ba7598402c1b319d. The complete independent root review is 11,260 bytes / 109 lines, SHA256 79590328ec497d4e41a8484071c4688de977c7767d23706f57b13eae0fa342e1, Git blob 77f22602d0977982e73a1019b6ce404b674ffd6f. No required mathematical correction was found. Root read the complete author and both complete peer factorial texts, directly rechecked all of BCU18–BCU23, and read back the complete independent review.

Adoption changes only publication status, disambiguates historical scratch cache locations, and adds this provenance record. FA1–FA8, their proofs, all strength and scale quantifiers, and the ordered limits are unchanged. The [source audit](../input/strength-uniform-cubic-source-audit.md) distinguishes the peer factorial input, the previously published same-source BCU proof, and the new combination; the [manifest](../input/strength-uniform-cubic-source-manifest.json) records exact bytes and actual reading scope.
