# Passing the zero-field eighth bound to the complete original source at every real scale

Ising 3.3.5, 2026-10-12 UTC. Sole author: /root (Lacia). Candidate **FZ-author-v1**. This is a new passage proof, separate from the frozen EH eighth-tensor manuscript. No finite-volume or observation-cutoff normalization is introduced. It is to receive a complete independent nonauthor review before adoption.

## 1. Countable statement

Let \(\mathcal V\) be a countable locally finite graph with finite nonnegative pair couplings. Let \(\mu_0\) be the zero-field free state obtained as the local limit of genuine finite induced free-volume laws along an increasing exhaustion \(\Lambda_n\). The local moment limit and zero-field ferromagnetic domain comparison are explicit premises. They hold for the prescribed critical free state of the original problem.

Keep fixed nonnegative sequences \(w,q\) satisfying
\[
W:=\sum_iw_i<\infty,\qquad S:=\sum_iq_i<\infty.
\tag{FZ1}
\]
Define the full bounded source and the full observation coordinates
\[
X=\sum_iw_i\sigma_i,\qquad s_i=\sqrt{q_i}\sigma_i,\qquad
F_i=E_0[X\sigma_i],\qquad A_{ij}=E_0[s_is_j].
\tag{FZ2}
\]
The source series converges absolutely for every spin configuration. The covariance kernel \(A\) is a positive semidefinite trace-class operator on \(\ell^2(\mathcal V)\): its diagonal sum is \(S\), and it is the covariance of the \(\ell^2\)-valued random vector \(s\), which has deterministic squared norm \(S\). For a nonnegative constant \(\alpha\), assume
\[
q_iF_i\le\alpha w_i,\qquad \rho=\|A\|_{\rm op}<\infty.
\tag{FZ3}
\]
All cumulants below are those of this same \(\mu_0,X,s\). All tensor sums use the full countable set of ordered observed occurrences, including every repetition. Zero-rate entries simply vanish.

Write
\[
a=-\kappa_{4,0}(X,s^3),\quad B=\kappa_{6,0}(X,s^5),\quad
C=-\kappa_{8,0}(X,s^7),\quad T_0=\|a\|_{\rm HS}^2,
\]
\[
P=-\kappa_{4,0}(s^4),\qquad Q=\kappa_{6,0}(s^6),\qquad
\mathcal J=\langle Q,a\otimes a\rangle.
\tag{FZ4}
\]
The particular slot arrangement of \(a\otimes a\) is the same balanced \(3+3\) contraction as EH equation E3. It is not an arbitrary operator bound for \(Q\).

Assuming the exact finite statements of the frozen EH manuscript, this note proves their full countable versions:
\[
\|P:\ell^2\to(\ell^2)^{\otimes3}\|_{\rm op},
\quad
\|P:(\ell^2)^{\otimes2}\to(\ell^2)^{\otimes2}\|_{\rm op}
\le2\rho^2,
\tag{FZ5}
\]
\[
\|B\|_{\rm HS}^2\le(28\alpha^2+36\rho^2)T_0,\qquad
0\le\mathcal J\le8(\alpha^3+\rho^3)T_0,
\tag{FZ6}
\]
and, with \(D=28\alpha^2+36\rho^2\),
\[
\boxed{\begin{aligned}
\|C\|_{\rm HS}^2\le{}&
\big[(44\alpha^2+100\rho^2)D
+640\rho^3\sqrt D\\
&\qquad+960\alpha^4+640\alpha\rho^3+2560\rho^4\big]T_0\\
\le{}&18496\max(\alpha,\rho)^4T_0.
\end{aligned}}
\tag{FZ7}
\]
All tensors in FZ4 are genuinely in their indicated Hilbert tensor spaces. The inequalities cover \(T_0=0\) without division. The numerical constant in FZ7 is inherited from EH; this passage proof does not claim a second independent derivation of its finite contraction algebra.

## 2. Genuine free-volume approximation preserves the original rates

Use the genuine finite free law \(\mu_n\) on \(\Lambda_n\). Its source is the restriction
\[
X_n=\sum_{x\in\Lambda_n}w_x\sigma_x,
\]
and its observed spins are \(s_i=\sqrt{q_i}\sigma_i\), \(i\in\Lambda_n\), with the exact same original \(q_i\). No \(\lambda_n\), finite-box susceptibility, or replacement source is used.

For \(i\in\Lambda_n\), ferromagnetic zero-field comparison and nonnegative weights give
\[
F_i^{(n)}
=\sum_{x\in\Lambda_n}w_x E_{\mu_n}\sigma_x\sigma_i
\le \sum_{x\in\mathcal V}w_x E_0\sigma_x\sigma_i
=F_i.
\]
Therefore
\[
q_iF_i^{(n)}\le\alpha w_i.
\tag{FZ8}
\]
The finite covariance matrix \(A_n\), extended by zero outside \(\Lambda_n\), is positive semidefinite and entrywise satisfies \(0\le A_n\le A\). For every finitely supported real vector \(v\),
\[
v^{\mathsf T}A_nv
\le |v|^{\mathsf T}A_n|v|
\le |v|^{\mathsf T}A|v|
\le\rho\|v\|^2.
\]
Thus
\[
\rho_n:=\|A_n\|_{\rm op}\le\rho.
\tag{FZ9}
\]
This argument uses entrywise order together with the separate positive semidefiniteness of covariance matrices. It does not infer the generally false Loewner order \(A_n\preceq A\) from entrywise order.

The finite EH theorem now applies to \((\mu_n,X_n,q|_{\Lambda_n})\), with unchanged adaptation constant \(\alpha\) and \(\rho_n\le\rho\). All coefficients of the finite estimates are nonnegative and monotone in \(\rho_n\), so \(\rho\) may be substituted on their right sides. No full infinite Gibbs law was replaced by a finite marginal law; \(\mu_n\) is explicitly a genuine free-volume approximation.

## 3. Tensor convergence, with deterministic summable majorants

For \(r\ge1\), put
\[
c_r=\sum_{\pi\in\mathcal P_r}(|\pi|-1)!,
\]
where \(\mathcal P_r\) denotes partitions of \(r\) labelled occurrences. The moment-partition formula gives for bounded random variables
\[
|\kappa(Y_1,\ldots,Y_r)|\le c_r\prod_{j=1}^r\|Y_j\|_\infty.
\tag{FZ10}
\]
No independence, sign, or absence of repeated physical labels is needed for this bound. For every \(n\) and each tuple of \(m\) labels,
\[
|\kappa_{m+1,\mu_n}(X_n,s_{i_1},\ldots,s_{i_m})|
\le c_{m+1}W\prod_{\ell=1}^m\sqrt{q_{i_\ell}},
\tag{FZ11}
\]
with the left tensor extended by zero if a label lies outside \(\Lambda_n\). The corresponding infinite cumulant obeys the same bound. For pure-spin cumulants, the analogous bound is
\[
|\kappa_{m,\mu_n}(s_{i_1},\ldots,s_{i_m})|
\le c_m\prod_{\ell=1}^m\sqrt{q_{i_\ell}}.
\tag{FZ12}
\]

We first verify pointwise convergence despite the full source. Fix the observation labels and a finite source set \(K\) containing them. For all sufficiently large \(n\), the cumulant with local source \(X_K\) converges by local moment convergence and the finite moment-partition polynomial. By multilinearity and FZ10,
\[
|\kappa_{m+1,\mu_n}(X_n-X_K,s_{i_1},\ldots,s_{i_m})|
\le c_{m+1}\Big(\sum_{x\notin K}w_x\Big)
       \prod_{\ell=1}^m\sqrt{q_{i_\ell}}.
\]
The same tail estimate holds for \(X-X_K\) under \(\mu_0\). Let \(n\to\infty\) at fixed \(K\), then let \(K\) increase. This proves pointwise convergence to the full-source tensor. Pure-spin pointwise convergence is immediate from local moment convergence.

Squaring FZ11 and summing over all ordered tuples gives
\[
\sum_{i_1,\ldots,i_m}
c_{m+1}^2W^2\prod_{\ell=1}^m q_{i_\ell}
=c_{m+1}^2W^2S^m<\infty.
\tag{FZ13}
\]
The square of the difference of finite and infinite tensors is bounded by four times this same summable array. Dominated convergence therefore yields Hilbert–Schmidt norm convergence
\[
a_n\to a,\qquad B_n\to B,\qquad C_n\to C.
\tag{FZ14}
\]
Likewise FZ12 yields \(P_n\to P\) in the fourth Hilbert tensor space and \(Q_n\to Q\) in the sixth. These conclusions do not discard off-diagonal or repeated entries.

All relevant finite statements can now be passed. In particular \(T_{0,n}\to T_0\), \(\|B_n\|\to\|B\|\), and \(\|C_n\|\to\|C\|\). Since
\[
\|a_n\otimes a_n-a\otimes a\|
\le(\|a_n\|+\|a\|)\|a_n-a\|\to0,
\]
and \(Q_n\to Q\) in the same sixth tensor space,
\[
\langle Q_n,a_n\otimes a_n\rangle\to\mathcal J.
\tag{FZ15}
\]
Each flattening of \(P_n-P\) has operator norm at most its Hilbert–Schmidt norm. The finite flattening bounds thus pass to FZ5. Passing the finite sixth bound, source-specific sixth contraction and eighth estimate proves FZ6–FZ7. This is an actual norm passage; a mere lower-semicontinuity statement is not used to identify the right side.

For completeness, the zero-field signs of \(a,B,C,P,Q\) also pass pointwise from the finite laws. The Hilbert inner product defining \(\mathcal J\) is absolutely convergent by Cauchy–Schwarz. Nothing in this argument requires a universal norm bound for every pure sixth flattening.

## 4. Application to every original real scale

For the original model, take exactly the prescribed critical free state, one fixed real \(R\ge1\), and the already calibrated Gaussian source
\[
w_i(R)=e^{-|i|^2/(2R^2)},\qquad
X_R=\sum_iw_i(R)\sigma_i,\qquad
\lambda_R=(G*w(R))_0,\qquad q_i(R)=w_i(R)/\lambda_R.
\tag{FZ16}
\]
The inherited Gaussian-source calibration is \(F_i(R)\le\lambda_R\), as stated in the adopted complete-record manuscript CI1. It implies \(q_iF_i\le w_i\). The sums of \(w,q,\sqrt q\) are finite for each such \(R\), and \(\lambda_R>0\) since the \(i=0\) summand gives at least one.

Here \(\rho\le1\) can also be seen directly without changing the rates. With the strictly positive Schur weight \(v_i=\sqrt{q_i}\),
\[
\sum_j A_{ij}v_j
=\sqrt{q_i}\sum_jG_{ij}q_j
=\sqrt{q_i}F_i/\lambda_R\le v_i.
\]
For a finitely supported real vector \(x\), the elementary inequality
\[
|x_i x_j|
\le\tfrac12\big(x_i^2v_j/v_i+x_j^2v_i/v_j\big)
\]
and symmetry give \(|x|^{\mathsf T}A|x|\le\sum_i x_i^2\). Hence \(0\preceq A\preceq I\) as an operator. The same original infinite calibration is used for every free-volume approximant in section 2.

FZ7 therefore proves, for every original real \(R\ge1\),
\[
\boxed{
\|\kappa_{8,0}(X_R,s_R^7)\|_{\rm HS}^2
\le18496\,T_0(R),\qquad
T_0(R)=\|\kappa_{4,0}(X_R,s_R^3)\|_{\rm HS}^2
       =6V_RJ_3(R).
}
\tag{FZ17}
\]
The last equality uses the original normalization of \(J_3\) already stated in CI2. No scale subsequence or adjustment to the source/rates is taken. The coefficient \(18496\) is independent of \(R\). We do not claim that its finite-class equality case is attained by the fixed three-dimensional model.

The majorants in FZ13 depend on \(W_R,S_R\), which may grow with \(R\). They are used separately at each fixed real \(R\) to pass the finite inequalities. Because the inequalities' coefficients do not depend on these majorants, the resulting family statement FZ17 has the same constant for every \(R\). This does not amount to interchanging an \(R\to\infty\) limit with an observation cutoff, nor to a uniform positive-time Taylor bound.

One can retain any nonnegative source \(Y=\sum_i v_i\sigma_i\) with \(v_i\le w_i(R)\), keeping the original \(q_R\) and original \(T_0(X_R)\): pure zero-field eighth signs and multilinearity give
\[
0\le-\kappa_{8,0}(Y,s_R^7)\le-\kappa_{8,0}(X_R,s_R^7)
\]
entrywise. This source-family consequence uses the original source on the right and does not assume that the smaller source has a new adaptation.

## 5. What the passage does and does not establish

The proved passage concerns the full zero-field tensor at all original real scales. It does not differentiate any limiting positive-time energy, transport the eighth tensor under mixed posterior fields, or control the actual Gram likelihood mass or moving deletion Hessian. The observation coordinates are the complete original coordinates, but FZ17 is a statement at observation time zero.

The companion single-spin calculation shows that ordinary time-Taylor radius may be zero even in one fixed finite model; FZ17 does not override that limitation. The already paid original relative lower direction is not reopened. The uniform fixed-small-positive-time original relative fourth upper, non-Gaussianity of the required scaling limit, full-scale uniqueness, and the original conformal assertions remain unproved here.

## 6. Exact inputs, authorship and execution scope

The root repository instructions and original own-unit problem were previously read in full; root reread the entire local AGENTS.md during this continuation and did not revisit AGENTS2.md. All newly written material for this candidate is in scratch. No existing frozen proof or peer unit is modified.

- The exact finite dependency is the full frozen zero_field_hierarchy_research/zero-field-eighth-tensor.md, SHA256 4c0c774435c52fea4ba395f43b58e69c9639867e08aeb82aff9c6a5dd547ad79, 21,914 bytes / 486 LF, coauthored by root and advance_zero_field_hierarchy. Root read the actual whole body in two uninterrupted ranges, 1–245 and 246–486. Its finite theorem must itself have a complete nonauthor PASS before adoption; this source status is pending at the preparation of FZ.
- Root also read the complete companion single-spin-energy-zero-radius.md, SHA256 e1a06221aa7752708704abb50fcf24344bc7bafc26698753f2f03aa0c6fb4e19, 10,760 bytes / 288 LF, and the exact shared freeze. That calculation is used only to delimit the Taylor claim; it is not a premise for the norm-passage proof.
- The previously adopted complete work/complete-record-initial-curvature-v3.md, SHA256 9bcd8a15a5aad03b09c89a0d86f6b96ed8d93350ef1462f4e62d6e669dd0efb6, and its complete independent review were read earlier. During this preparation root reread lines 1–130, including CI1–CI10 and the beginning of the countable passage. Only the original real-\(R\) calibration/normalization, the genuine free-volume approximation convention and the written elementary moment-partition bound are inherited. This is not a new audit of all Gaussian calibration ancestors.
- Root reread work/posterior-martingale-budget.md lines 1–150 while considering a distinct positive-time route. No new assertion from that inspection is a mathematical premise of FZ.
- CJN's finite zero-field signs and coupling monotonicity are used only through the explicit EH dependency. The local-limit passage itself uses no new primary-paper theorem beyond the stated free-state/domain-comparison premises. No claim is made of a fresh full audit of CJN's proof.

All assertions in FZ are proved analytically above from the precise stated dependencies. No simulation, symbolic computation, numerical quadrature, or numerical tensor test is used. Python through uv run is reserved for file identity and freeze metadata. Root is an author and supplies no independent review vote. The separate freeze will bind the actual body before independent review.

