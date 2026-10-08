# Sparse plane deletion: exact local response, remaining lower-budget gap

第62批经[完整非作者审稿](review-plane-deletion-local-response.md)采用。下文未审状态是原冻结阶段；正文保持，PS9?／PD19? 仍开放，root 保持作者侧身份。[来源、历史与准确域](../input/plane-response-source-audit.md)。

2026-10-08 UTC. Ising 3.3.3. Research checkpoint by review_native_initial_cost, after completion and freezing of the separate OI review; root contributed the weak reflected lower bound PS5b below. **These are new author contributions, not an independent PD review or a proved scale-first screen.** Current_six_degree_continuation independently reviews the unchanged PD v1.

The exploration isolates a positive local Ising quantity whose annealed lower bound would suffice to contract the PD remainder. No available input below supplies that lower bound. The exact derivative and local reduction are recorded to avoid losing the distinction between deletion and observation; they do not improve the established scale estimate.

## 1. Keep the actual mask and the original free domains

Use PD's nearest-neighbor critical lattice, reflection plane \(P\), positive half-space smear \(Z=Z_R=\sum_{x_1>0}c_x\sigma_x\), \(c_x\ge0\), and \(\sum c_x=W<\infty\) at each fixed \(R\). The reflected coefficients define \(\theta Z\). For a finite \(B\subset P\), write
\[
C(B)=G^{\mathrm f}_{\mathbb Z^3\setminus B}(Z,\theta Z),\qquad
\ell_i(B)=C(B)-C(B\cup\{i\}),\quad i\in P\setminus B.
\tag{PS1}
\]
All these are zero-field free states on the indicated induced graphs. In particular, they are not the original spin law conditioned on a pattern on \(B\). GKS gives \(0\le\ell_i(B)\le C(B)\le W^2\).

Let the deterministic \(q_i\) and original independent flags be exactly PD13, with \(\sum_iq_i<\infty\), \(\pi_i(\alpha)=\alpha q_i/(1+\alpha q_i)\). Let \(B_\alpha^{(i)}\) contain the flags at every plane site except \(i\), with their original probabilities. Thus it excludes \(i\) without conditioning or reweighting the other flags. For \(\alpha\ge0\), with a right derivative at zero,
\[
-\mathcal D_q'(\alpha;Z)
=\sum_{i\in P}\frac{q_i}{(1+\alpha q_i)^2}\,
  E\ell_i(B_\alpha^{(i)}).
\tag{PS2}
\]
This is the product-measure derivative, not a current insertion identity. It is immediate for finitely many flags by conditioning on all flags except \(i\). Here is a fixed-scale justification for the full plane. Restrict to increasing finite windows \(I_n\); the probability of any flag outside \(I_n\) is at most \(\alpha\sum_{i\notin I_n}q_i\). The functions \(C\) and their differences are bounded by \(W^2\), and \(\sum_i|\pi_i'|\le\sum_iq_i\). Hence both the finite-window functions and derivatives converge uniformly on every compact \(\alpha\)-interval. The omitted derivative terms cost at most \(W^2\sum_{i\notin I_n}q_i\); the changed expectations in the retained terms cost at most \(2W^2\alpha(\sum_iq_i)(\sum_{i\notin I_n}q_i)\). This proves PS2 and continuous differentiability. Zero \(q_i\)'s contribute nothing. The constants need not be uniform in \(R\).

## 2. An exact local even response with its normalizer

Fix \(B\subset P\setminus\{i\}\), and put \(U=\mathbb Z^3\setminus(B\cup\{i\})\). Under the actual free state on \(U\), set
\[
H_i(\sigma)=\beta_c\sum_{\substack{j\sim i\\j\notin B}}\sigma_j,
\qquad Y=Z\,\theta Z.
\]
Summing the spin at \(i\) in a finite free box multiplies the remaining spin weight by \(2\cosh H_i\). The factor \(2\) cancels on normalization, so
\[
\boxed{\quad
\ell_i(B)=
\frac{\operatorname{Cov}^{\mathrm f}_{U}(Y,\cosh H_i)}
     {E^{\mathrm f}_{U}\cosh H_i}.
\quad}
\tag{PS3}
\]
This formula retains the free-domain partition normalization. To pass it to the infinite graph, first keep a finite target: all terms are local expectations, and the denominator is at least one. Free-box limits preserve the exact bounded local tilt. Then truncate \(Z\) and use \(|Z|\le W\), obtaining uniform convergence of \(Y\). Thus no infinite-current event, uniqueness rate, or exchange with \(R\to\infty\) enters PS3.

Let \(N_i=\{j:j\sim i,\ j\notin B\}\) and \(d_i=|N_i|\le6\). With \(t=\tanh\beta_c\), the exact spin polynomial is
\[
\cosh H_i=(\cosh\beta_c)^{d_i}
\sum_{\substack{A\subset N_i\\ |A|\ {\rm even}}}t^{|A|}\sigma_A .
\tag{PS4}
\]
Each covariance \(\operatorname{Cov}_U(Y,\sigma_A)\) is nonnegative: expand the positive-coefficient \(Z\theta Z\) into spin monomials and use the zero-field second GKS inequality, with parity cancellation if physical labels repeat. The normal neighbors \(a=i+e_1\), \(b=i-e_1\) are never deleted, since \(B\subset P\). Retaining the \(A=\{a,b\}\) term and using \(E_U\cosh H_i\le\cosh(6\beta_c)\) gives the scale-independent local inequality
\[
\boxed{\quad
\ell_i(B)\ge
k_\beta\,\operatorname{Cov}^{\mathrm f}_{U}
           (Z\theta Z,\sigma_{i+e_1}\sigma_{i-e_1}),
\qquad k_\beta=\frac{\tanh^2\beta_c}{\cosh(6\beta_c)}>0 .
\quad}
\tag{PS5}
\]
The factor \((\cosh\beta_c)^{d_i}\ge1\) was discarded only in this lower bound. The local observable is a product of two physical spins at distance two; it is not an original nearest-neighbor energy edge. The covariance is in the free graph after precisely \(B\cup\{i\}\) has been removed. This is the useful concrete local interface obtained here.

Root proposed a weaker, directly reflected lower bound, independently checked here from the finite four-point identity. In this reflection-invariant \(U\), put \(u=G_U(Z,\sigma_a)\), \(v=G_U(Z,\sigma_b)\). The four-point switching identity with the cross pairing gives, after positive-source summation, \(0\le K_4(Z,\theta Z,\sigma_a,\sigma_b)\le2v^2\). It includes coincidences of a target label with \(a\) or \(b\). Therefore
\[
\operatorname{Cov}_U(Z\theta Z,\sigma_a\sigma_b)
=u^2+v^2-K_4(Z,\theta Z,\sigma_a,\sigma_b)
\ge u^2-v^2\ge0.
\tag{PS5b}
\]
For the last sign, in a finite symmetric free box condition on the entire remaining separating plane. The two halves are independent reflections, and FKG in each half with its actual signed fields gives \(u-v=E\operatorname{Cov}(Z,\sigma_a\mid\sigma_{P\setminus(B\cup\{i\})})\ge0\). Pass the resulting numerical inequality through free boxes and summable target truncation. An unproved infinite-plane conditional equality is unnecessary for this step.

## 3. Where the Gaussian rank-one shortcut loses a term

In the free state on \(\mathbb Z^3\setminus B\), let \(F_B(i)=E[Z\sigma_i]\). Reflection fixes \(B\) and \(i\), so \(E[\theta Z\sigma_i]=F_B(i)\). Spin-flip symmetry gives the exact conditional covariance
\[
\operatorname{Cov}(Z,\theta Z\mid\sigma_i)
=C(B)-F_B(i)^2 .
\]
DSS, applied after the pin, compares this conditional covariance to \(C(B\cup\{i\})\). Consequently
\[
\ell_i(B)=F_B(i)^2-S_i(B),\qquad
S_i(B):=C(B\cup\{i\})-C(B)+F_B(i)^2\ge0.
\tag{PS6}
\]
The entrywise comparison is summed only with nonnegative target coefficients. PS6 is PD20 with its discarded term displayed. It does not give a lower bound on \(\ell_i\), or a bound \(S_i\le(1-c)F_B(i)^2\).

A four-vertex example rules out such a universal positive factor even for finite reflected ferromagnets of bounded degree. Take \(D=\{x\}\), \(\theta D=\{y\}\), \(P=\{p,i\}\), edges \(xp,yp\) with coupling \(J>0\), and the pendant edge \(pi\) with coupling \(K>0\). Reflection exchanges \(x,y\) and fixes \(p,i\). Put \(Z=\sigma_x\), \(t_J=\tanh J\), \(t_K=\tanh K\). The tree product formula, obtained by independent edge-spin products, gives
\[
C(\varnothing)=C(\{i\})=t_J^2,\qquad
F_{\varnothing}(i)^2=t_J^2t_K^2>0,\qquad
\ell_i(\varnothing)=0 .
\tag{PS7}
\]
Deleting a free pendant spin only removes a constant partition factor, whereas observing that spin provides information about \(p\). Thus all of the rank-one term is the DSS slack here. This graph is **not** the critical cubic lattice and is **not** a counterexample to PD19?. It shows why finite GKS, DSS, bounded degree and reflection alone cannot justify reversing PD20.

Weakening the incident couplings also retains this issue. If those couplings are \(s\beta_c\), \(0\le s\le1\), direct finite-volume differentiation gives
\[
\frac{d}{ds}G_s(Z,\theta Z)=
\beta_c\sum_{j\in N_i}
\big\{F_s^Z(i)F_s^{\theta Z}(j)+F_s^Z(j)F_s^{\theta Z}(i)
      -K_{4,s}(Z,\theta Z,\sigma_i,\sigma_j)\big\}.
\tag{PS8}
\]
Here \(F_s^Z(u)=E_s[Z\sigma_u]\) and \(K_{4,s}=-\kappa_{4,s}\). The derivative is nonnegative by GKS; the fourth-deficit term has a minus sign. Integrating from \(s=0\) to \(1\) gives the same \(\ell_i(B)\). The \(s=0\) spin is isolated, so it contributes only its canceled factor two. Bounded finite local tilts and target truncation pass this identity at fixed \(R\). Discarding \(K_{4,s}\) gives an upper bound on the response, not the required lower bound.

## 4. The remaining scale estimate and the stopping point

Combining PS2 and PS5 yields a genuine positive local lower bound for \(-\mathcal D_q'\), but it is not a closed estimate. In the precise plane calibration \(q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G}\), one would still need a quantitative lower budget for
\[
\sum_{i\in P}\frac{q_{R,i}}{(1+\alpha q_{R,i})^2}
E\,\operatorname{Cov}^{\mathrm f}_{\mathbb Z^3\setminus
 (B_\alpha^{(i)}\cup\{i\})}
       (Z_R\theta Z_R,\sigma_{i+e_1}\sigma_{i-e_1})
\tag{PS9?}
\]
under these same random holes and targets. For example, a uniform positive multiple of \(\mathcal D_R(\alpha)^2\) would close a differential inequality and imply an \(O(\alpha^{-1})\) tail. Such a lower bound is **not proved here**, is not supplied by the empty-domain SQ covariance norm, and is not a consequence of PS6. This example of a sufficient estimate is only a precise identification of the missing work.

The exact same-SQ facts \(\lambda_R^{\rm pl,G}\asymp\lambda_R/R\), \(q_R^*\to0\), and \(\sum_iq_{R,i}<\infty\) justify the original calibration and the fixed-\(R\) passages. They do not control the mixed bulk/two-local-spin fourth deficit in the weakened or randomly deleted domains. Nor does hypothetical Binder vanishing of the original smooth bulk source automatically control this microscopic pair in these altered laws. No such transfer is assumed.

The weakness of PS5b can be seen already in the unmodified translation-invariant graph, before any holes. For a smooth positive half-space source \(c_x=f(x/R)/\sqrt{V_R}\), with \(f\) compactly supported strictly inside the half-space, move the difference \(F_Z(i+e_1)-F_Z(i-e_1)\) onto the source by an integer translation. Its coefficients satisfy \(|c_{x+2e_1}-c_x|\le C R^{-1}w_R(x)/\sqrt{V_R}\), for a fixed source-dependent constant and all large \(R\). The usual original Gaussian convolution bound then gives
\[
0\le u_0-v_0\le\frac{C\lambda_R}{R\sqrt{V_R}},\qquad
u_0+v_0\le\frac{C\lambda_R}{\sqrt{V_R}},\qquad
\sum_{i\in P}q_{R,i}(u_0^2-v_0^2)\le \frac CR.
\tag{PS10}
\]
The final inequality uses \(V_R\asymp R^3\lambda_R\) and \(\sum_iq_{R,i}\asymp R^3/\lambda_R\). Here \(u_0,v_0\) are explicitly in the graph with no deleted vertex. PS5b itself uses \(U\), which already lacks \(i\) even at zero mask dose; these are different domains. The following finite cavity argument pays for that difference, instead of identifying the two graphs.

More generally let \(H=\mathbb Z^3\setminus B\), \(i\notin B\), \(U=H\setminus\{i\}\), and \(a=i+e_1\). In a finite symmetric box condition on the remaining plane \(\tau\). The \(U\) halves are independent. If \(m=E_{\mathrm{half},\tau}\sigma_a\) and \(c_0=\operatorname{Cov}_{\mathrm{half},\tau}(Z,\sigma_a)\ge0\), restoring \(\sigma_i=s\) adds just the field \(s\beta_c\) at \(a\) in each half. Direct binary reweighting yields
\[
c_s=\frac{\operatorname{sech}^2\beta_c}
           {(1+s\tanh\beta_c\,m)^2}\,c_0
\in[e^{-2\beta_c},e^{2\beta_c}]c_0 .
\]
The remaining-plane law is reweighted by
\(r(\tau)=\sum_{s=\pm1}e^{sH_{\parallel}(\tau)}
(E_{\mathrm{half},\tau}e^{s\beta_c\sigma_a})^2\).
Since \(|H_\parallel|\le4\beta_c\), \(2e^{-6\beta_c}\le r\le2e^{6\beta_c}\), so its normalized density relative to the \(U\) plane law lies in \([e^{-12\beta_c},e^{12\beta_c}]\). The two conditional-reflection formulas and \(c_0\ge0\) give, with \(d_H=u_H-v_H\), \(d_U=u_U-v_U\),
\[
0\le d_U\le e^{14\beta_c}d_H,\qquad
u_U+v_U\le u_H+v_H .
\tag{PS11}
\]
The second inequality is ordinary zero-field GKS. The first passes through finite free boxes and summable target truncation; no uniform mixing time is used. Combining PS10–PS11 at \(B=\varnothing\) proves that the sum of the **actual** PS5b lower terms at zero mask dose satisfies
\[
\sum_{i\in P}q_{R,i}
 \big(u_{\mathbb Z^3\setminus\{i\}}^2
     -v_{\mathbb Z^3\setminus\{i\}}^2\big)\le C/R.
\tag{PS12}
\]
This makes the weakness of this particular lower bound precise. PS12 is not an upper bound on PS9? or on the true zero-dose deletion derivative: the local covariance in PS5 can be larger than \(u^2-v^2\). It gives no \(\alpha>0\) estimate and does not refute either conditional or unconditional PD19?.

Retained_profile_continuation's targeted handoff reports that the newly read peer plane/slab fluctuation results concern conditional variances of finite straight-defect row energies and their specified mixed-source transport. This branch did not re-fetch or independently read those four peer files; the report is contextual only. It supplies no claim about PS9?. The distinction between a distance-two physical spin product in an induced free domain and a conditional row susceptibility is material.

**Stopping conclusion:** PS2–PS5b give an exact local response and positive local reductions; PS6–PS8 identify the missing direction, and PS10–PS12 quantify the weakness of the reflected potential bound while retaining the deleted domain. No noncircular scale-uniform lower budget has been obtained. PD19?, the actual \(R\)-first hard/noisy recovery, the native record interface, and the original conformal-limit problem remain open. This checkpoint is not promoted to a claimed recovery theorem.

## Reading and provenance

- PD v1 was read completely (234 LF), together with its 192-LF source ledger and complete freeze. Its original mathematical text and frozen metadata were not changed. Its finite/infinite reflection theorem remains under a separate complete nonauthor review; this branch does not sign that review.
- QT was read here only at LF230–374: the latter covariance/trace discussion, plane norm proof, calibration and information-budget scope. The full QT proof and review were not newly audited by this reader. Its estimate interfaces are used only as recorded in PD.
- DSS's finite comparison is a retained established primary input: this reader previously read rendered LF35–81 and115–267 of arXiv:2107.09243v3 during LQ, including the finite Theorem 1.1/Lemma 2.1 proof and the first Corollary 1.3 proof. This branch did not newly retrieve that paper or claim a whole-paper audit. GKS is the same established zero-field correlation-inequality input already used in PD.
- The all-physical-label finite switching identity used in PS5b was previously fully reconstructed in this reader's frozen LQ and OI reviews, including coincident labels. Its source and exact retained scope are bound separately; no new full primary switching-paper read is claimed here.
- The identities and inequalities above are derived from finite spin algebra, GKS, the stated DSS input and the retained finite switching identity; no Gaussian covariance identity or numerical experiment replaces those derivations. Root's PS5b contribution is author-side. Exact local source bytes and actual reading scopes are in the adjacent ledger. This new checkpoint has not received independent review.
