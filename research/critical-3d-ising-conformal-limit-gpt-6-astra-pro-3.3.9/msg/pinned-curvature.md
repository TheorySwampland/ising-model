# Handoff: the full CCR4 / CCR9 pinned-curvature mechanism has a vanishing scale budget

**Unit:** Ising 3.3.9. **Batch:** 10. **Author:** multi_terminal. **Date:** 2026-10-09 UTC.

The main [pinned-curvature.md](../work/pinned-curvature.md) is complete and frozen for the separate root nonauthor review. No publication or modification of an earlier frozen file was made.

## 1. Frozen main

- Bytes: **28,142**.
- LF: **378**; CR: **0**.
- SHA256: **3c271bb8ccfa01ebc5bf9195ca2e789f9543ff536d0566d883bb753127964b0b**.
- Git blob: **a3882433170458bad7f7f5c117c96968dea6333e**.
- Unexpected control bytes: none in the author identity check.
- Assigned read-only peer checkpoint: **1b13e762a9e22e6ad3301324844fcd07a5fa73c1**.

The original [complete problem](../input/problem.md) remains unresolved. The mathematical change of research direction is precise: the previously unpaid CCR9 input cannot be positive at the original scale under its stated one-port decomposition and physical-source constraints.

## 2. Main result and the proof to audit

For any actual finite free zero-field pair ferromagnet, nonnegative source \(M\), and marked vertex \(u\), let
\[
 F=E(\sigma_uM),\quad V=EM^2,\quad
 b=-\kappa_3(M\mid\sigma_u=+),\quad c=V-F^2.
\]
The actual pin density is \(1+\sigma_u\), so
\(c=\operatorname{Var}(M\mid\sigma_u=+)\) and
\(b=3VF-E(\sigma_uM^3)-2F^3\).
GHS at the genuine induced nonnegative neighbor fields gives \(b\ge0\). Zero-field GKS gives
\[
 E(\sigma_uM^3)-FV
 =\sum_{a,b',c'}w_aw_{b'}w_{c'}\,
   \operatorname{Cov}(\sigma_u\sigma_a,\sigma_{b'}\sigma_{c'})
 \ge0.
\]
Repeated labels reduce to spin products or constants and remain covered. Hence PC3:
\[
 0\le b\le2F(V-F^2)=2Fc.
\]
No root-response division, no new higher-cumulant sign, and no unknown Binder input enters this bound.

For a fixed one-vertex branch decomposition, every branch \(B_j\) has its exact free marginal when the core changes. Branch source weights exclude the root, whose physical weight is assigned once to the core. Define
\(f_j=E_{B_j}(\sigma_{r_j}M_j)\),
\(c_j=\operatorname{Var}(M_j\mid r_j+)\),
\(b_j=-\kappa_3(M_j\mid r_j+)\), and
\(a_i=w_i+\sum_{j:r_j=i}f_j\).
The actual full root potential is
\[
 \mathsf F_\pm(i)=E_{H_\pm}(\sigma_iM)=F_{\Gamma_\pm,a}(i).
\]
This is proved by the actual conditional mean
\(E(M\mid\sigma_\Gamma)=\sum_i a_i\sigma_i\);
\(a\) is never substituted for a different physical source model.

The full nonlinear CCR4 correction is
\[
 \mathfrak B_H
 =\Delta D_H-\Delta D_\Gamma(a)
 =4\sum_jb_jd_{r_j}\ge0,\qquad
 d_i=\mathsf F_+(i)-\mathsf F_-(i)\ge0.
\]
PC6 keeps the exact all-real generating function with its even branch factors and nonlinear odd fields. The pinned fourth-cumulant sum cancels because branches are fixed; no sign of that sum is assumed.

By the free branch marginal, \(\mathsf F_-(r_j)\ge f_j\). Thus
\(f_jd_{r_j}\le f_j(\mathsf F_+(r_j)-f_j)\le\mathsf F_+(r_j)^2/4\).
PC9 is
\[
 \boxed{
 0\le\mathfrak B_H
 \le8\sum_jf_jc_jd_{r_j}
 \le2\sum_j\mathsf F_+(r_j)^2c_j.}
\]

The essential allocation is
\[
 \mathcal C:=\sum_jc_j
 =V_H-V_\Gamma(a)\ge0,\qquad
 \mathcal C\le\sum_jV_{B_j}(M_j)\le V_H.
\]
The equality is the law of total variance: conditional branches are independent and their variances do not depend on the root signs. The last inequality also follows directly by expanding the variance of the actual nonnegative physical source and retaining the mutually disjoint branch source terms. It is not a sum of full-source variances at different roots.

With \(0\le u_N\le f(x/N)\), all retained \(J_e\in[0,\beta_c]\), and
\(\Phi_N=\sup_xF_N(x)\), the existing original spin comparisons give
\[
 \mathsf F_+(r_j)\le\Phi_N\le C_f\chi_{\lceil N\rceil},
 \qquad\mathcal C\le V_N,\qquad
 V_N\asymp_fN^3\chi_{\lceil N\rceil}.
\]
Consequently the main PC14 theorem is
\[
 \boxed{
 0\le\frac{\mathfrak B_H}{V_N^2}
 \le\frac{2\Phi_N^2}{V_N}\frac{\mathcal C}{V_N}
 \le C_f\frac{\chi_{\lceil N\rceil}}{N^3}
 \le C_f/N.}
\]

The bound is uniform over arbitrary finite outer depth, arbitrary core size, all internal cycles, any branch/root counts, source restrictions, and all sufficiently large **real** \(N\). Roots need not lie in the source support. The branch decomposition, its coefficients and the source are fixed during the core change. Monotone stages telescope with the same \(b_j\).

## 3. Independent finite strictness and sharpness

PC4 keeps a genuine explicit lower contribution:
\[
 b\ge2\sum_{x\ne u}w_x^3G(u,x)[1-G(u,x)^2].
\]
Thus \(b>0\) exactly when an unpinned positive source weight belongs to the positive-coupling component of the pin. If no such weight exists, the pinned source is a constant plus an independent spin-flip-symmetric free source and its third cumulant is zero. In the original degree-six graph a path to \(x\) gives the explicit lower term
\(2w_x^3[1-\tanh(6\beta_c)^2]\prod_{e\in P}\tanh J_e\).

The finite constant two in PC9 is sharp. Take a leaf source \(\alpha\) joined to core root \(r\) by transmission \(t\), and a core source \(\beta\) at \(z\) while the \(rz\) transmission changes from zero to \(s\). Then
\(f=\alpha t\), \(c=\alpha^2(1-t^2)\), \(b=2fc\), \(d_r=s\beta\).
Choosing \(s\beta=\alpha t\) gives
\[
 \mathfrak B_H=2\mathsf F_+(r)^2c
              =8\alpha^4t^2(1-t^2).
\]
This is an analytic three-spin example, not a growing-smooth-source counterexample or proof that the \(N^{-1}\) upper rate is sharp.

## 4. Exact consequence for CCR9

For a bridge branch \(C_j\) joined to the core by transmission \(t_j\), the actual exterior-root pin density on \(C_j\) is \(1+t_j\sigma_{u_j}\). Hence
\[
 b_j=2t_j(1-t_j^2)F_j^3+t_jX_j,\qquad
 X_j=-\kappa_{3,C_j\mid u_j+}(M_j)\ge0.
\]
Therefore
\[
 \mathfrak B_H=Q_H+V_N^2\mathcal A_N,\qquad
 0\le\mathcal A_N\le C_f\chi_{\lceil N\rceil}/N^3\le C_f/N.
\]
The previous cubic-only CCR8 budget has become a budget for the **entire** remaining CCR9 curvature. No stronger pointwise pin estimate can overcome this fixed allocation.

The lower transfer \(K_N\ge\mathcal A_N\) remains true. It gives no upper bound on \(K_N\). The unbounded term in the exact identity is the core's own \(\Delta D_\Gamma(a)\); absolute branch fourth cumulants also have not been dropped.

## 5. Repeated source allocation has a measurable necessary cost

PC17--PC19 allow any finite collection of separate one-port comparisons, with nonnegative coefficients \(\theta_k\). If their actual branch source profiles satisfy
\[
 \sum_{k,j}\theta_kv_{k,j}(x)v_{k,j}(y)
 \le L_Nw_N(x)w_N(y)\quad\hbox{for all }x,y,
\]
then
\[
 \frac{\sum_k\theta_k\mathfrak B_{H_k}}{V_N^2}
 \le C_fL_N\chi_{\lceil N\rceil}/N^3.
\]
A single physical source partition or a convex combination has \(L_N\le1\). A nonnegative sum of size at least \(\varepsilon V_N^2\) would require
\(L_N\ge c_f\varepsilon N^3/\chi_{\lceil N\rceil}\ge c_f'\varepsilon N\).
This is a source-coefficient condition, not a condition on an unknown Binder ratio.

This is only a numerical upper bound on the sum. It does not prove that overlapping corrections can be summed as lower certificates for the original fourth deficit. A valid lower allocation is still required separately.

## 6. Peer source intake and actual adoption boundary

All four assigned peer objects were read completely. Their saved byte identities match the fetched Git blobs.

| Peer object | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| PN native-root law | 21,391 / 235 | 07f7f11063e5ceb962ee2c4088ea374d5b7fbb37aa4607b08314ef8a15f338c0 | f55948285b9d7fb6a81a44286c1e596763a02534 |
| PG existing GHS scope | 11,423 / 103 | abf154d8a273ac71569b0c60c05b137c2e1d5f91a0d127483be8410a82fbbf6f | c5006e1a6b8233ba3c421ae549727f2d6ee1cea0 |
| PD deletion loss | 25,457 / 285 | f0b70e98927889ea15db2255fcf18dbd65e1f4ecbf2aba9b2805a64745fbec8c | 67dbf5bb08c8f1d19bfa6acbc07e938842478168 |
| PD complete review | 27,120 / 266 | 75890377856de94c7baa0c867476d907daf0e7add106c20578b92bb1cc572b09 | 6461bfe6ab8f8871e189649a38962686ab8f0815 |

The whole-reading scope is 889 LF, including the peer review. It is source/use reading, not an additional peer proof-review vote.

PN distinguishes the actual positive-pin FK marginal from the marked root density \(T_x/F_x\); its signed susceptibility cancellation and reverse weight were retained. PG verifies that actual plus pinning removes the conditional positive part only after expectation and has an existing GHS/source-star origin. PD's auxiliary target pair is independent of the original sourced-plus-vacuum record; its root cannot be identified with the original component's first endpoint. Its normalized connection-loss kernel keeps the full original record, whereas using the actual exterior vacuum has the explicit \(V/W^2\) cost. Those finite normalizations and displayed decompositions were checked for the comparison.

The peer's positive whole-source root mean remains unpaid and is not excluded by PC14. It gives the same full source to every root, so \(\sum_jV_j\le V_N\) is unavailable. Its root prior also restricts to positive source weight, whereas our attachment roots can carry no physical source.

No F/ST/SCC/ADS primary or ancestor completion proof was newly read here. Their infinite current/FK results are not premises of PC1--PC19. The new theorem uses finite GKS/GHS spin statements and the already reviewed original two-point and fixed-source free-exhaustion interfaces only. No fresh primary-GHS review is claimed from reading PG's source ledger.

## 7. Scope, preserved work and next unexcluded question

The initial priority was to seek an actual positive pin input for CCR9. The outcome is a proved original-scale impossibility for that particular transfer mechanism, together with an explicit source-reuse cost. The three-bridge and original-\(\beta_c\) eight-bridge failures remain in force; no arbitrary multi-edge strong increment inequality was assumed.

A branch meeting the core at two or more distinct sites need not have a fixed free marginal when the core changes. Its conditional partition can depend on the relative endpoint signs, its conditional variance need not be constant, and mixed-sign pin sectors need not satisfy the one-positive-pin contraction. These are real missing steps, not an automatic extension of PC14. A cactus or uniformly small-rank completed graph is separately already excluded by CCR10--CCR15, so a useful next trial must retain a source-relevant interacting core or establish a new source allocation.

AGENTS.md, ENTRY.md, input/problem.md and input/README.md were fully reread. AGENTS2.md was not read. The complete CCR main and its existing root review were reread; MT29--MT31 and the all-vertex proof and FT Sections 1--2 were reread in the exact adopted scopes. A guessed block-scale filename was absent and the actual boundary-scale name was then located; this was only navigation.

No mathematical program, enumeration, simulation or old test was run. All new derivations and the finite sharpness example are analytic. Python was used through uv only for metadata identities. Cached read-only peer contents were saved outside their unit directories.

File ownership respected: only work/pinned-curvature.md and this new msg/pinned-curvature.md were written in the unit. No README, old draft, other unit, shared rule, git branch or remote ref was changed. The complete conformal-limit target remains open. The root nonauthor review is the next adoption gate.
