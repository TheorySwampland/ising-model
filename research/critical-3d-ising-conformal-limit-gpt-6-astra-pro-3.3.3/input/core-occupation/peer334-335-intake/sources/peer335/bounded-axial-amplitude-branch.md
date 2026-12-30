# The bounded axial-amplitude branch of the actual critical Ising law

2026-10-09 UTC. Ising 3.3.5, scale continuation prepared during batch 23; adoption pending. Author manuscript by dcp_scale23, with root's proposal to use Duminil-Copin–Panis directly in the bounded-amplitude branch. A separate nonauthor review is required before adoption. This file is a scratch manuscript; no repository file or peer unit was changed by its author.

The original three-dimensional non-Gaussian conformal scaling-limit problem remains open. The main result below is conditional on a global bound for the actual axial amplitude. It does not assert that this branch is the one attained by the prescribed model.

The point of the result is its scale quantifier. A global upper bound for the actual amplitude already forces a global positive lower bound. Existing plane-contact, component-capacity and cubic-energy arguments can then be applied at every real width by checking their hypotheses again. This is not a claim that an earlier, arbitrarily chosen SQ subsequence itself becomes dense.

## 1. Fixed model, source and statement

Let \(G(x)=E_{\beta_c}^{\mathrm f}\sigma_0\sigma_x\) be the prescribed zero-field, unit-coupling, nearest-neighbor critical free state on \(\mathbb Z^3\). For integer \(n\ge0\), define
\[
 g(n)=G(ne_1),\qquad H(n)=(n+1)^{3/2}g(n),\qquad
 M(n)=\max_{0\le k\le n}H(k),
\]
\[
 A(n)=\sum_{k=0}^n(k+1)g(k)
     =\sum_{k=0}^n\frac{H(k)}{\sqrt{k+1}},
 \qquad Q(n)=\frac{A(n)}{\sqrt{n+1}} .
 \tag{DS1}
\]
Here \(Q(n)\) is deterministic axial history. It is neither a current law nor a Gaussian susceptibility. All sums observe the same infinite critical covariance.

For real \(R\ge1\), retain the original Gaussian definitions
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 F_R(i)=E[X_R\sigma_i],\quad
 \lambda_R=F_R(0),\quad V_R=EX_R^2,\quad W_R=\sum_xw_R(x),
\]
\[
 \mathcal B_R=\sum_xe^{-|x|_2^2/(4R^2)}G(x)^2,\qquad
 \delta_R=\frac{3V_R^2-EX_R^4}{2V_R^2}.
 \tag{DS2}
\]
The bubble in DS2 is Gaussian weighted; the unweighted box bubble will be written \(B_R^\square=\sum_{|x|_\infty\le R}G(x)^2\).

**Theorem.** There is a constant \(\kappa>0\), depending only on the fixed model, such that
\[
 \boxed{H(n)Q(n)\ge\kappa,\qquad
        \tfrac12H(n)\le Q(n)\le2M(n),\qquad n\ge0.}
 \tag{DS3}
\]
In particular \(H(n)M(n)\ge\kappa/2\).

Assume, for the remaining assertions in this section, that
\[
 M_*:=\sup_{n\ge0}H(n)<\infty.
 \tag{BH}
\]
Then
\[
 \boxed{\frac{\kappa}{2M_*}\le H(n)\le M_*\quad(n\ge0),\qquad
 c(1+|x|_\infty)^{-3/2}\le G(x)
       \le C(1+|x|_\infty)^{-3/2}.}
 \tag{DS4}
\]
All subsequent constants may depend on \(M_*\) and the fixed model. For every real \(R\ge1\),
\[
 \boxed{\lambda_R\asymp R^{3/2},\quad
 V_R\asymp R^{9/2},\quad
 B_R^\square\asymp\mathcal B_R\asymp\log(2+R).}
 \tag{DS5}
\]
This gives an all-real-width conditional Binder floor
\[
 \boxed{\delta_R\ge\frac{c}{[\log(2+R)]^3}\qquad(R\ge R_0),}
 \tag{DS6}
\]
with the more informative actual single-positive-component capacity chain in §5. The lower bound can tend to zero.

## 2. The native inequality and removal of the factor-four future

The primary input is Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, HTML equation (1.13). Its \(d=3,\beta=\beta_c\) form is
\[
 c_0\le g(n)\left[
 \chi_{4n}+n\sum_{k=0}^{4n}(k+2)g(k)\right],
 \qquad n\ge n_0,\qquad
 \chi_N=\sum_{|x|_\infty\le N}G(x).
 \tag{DS7}
\]
The fixed \(1/\beta_c\) is absorbed in \(c_0\). The sharp length satisfies \(L(\beta_c)=\infty\), so there is no finite upper restriction on \(n\). The same source states axial monotonicity and both MMS comparisons
\[
 g(|x|_1)\le G(x)\le g(|x|_\infty).
 \tag{DS8}
\]
This is a full-lattice statement, not a bound for correlations in an arbitrary deleted domain.

The maximum-norm shell at radius \(k\ge1\) has \(24k^2+2\) sites. Keeping the origin, DS8 gives
\[
 \chi_{4n}\le C\sum_{k=0}^{4n}(k+1)^2g(k)
              \le CnA(4n).
\]
Also \(\sum_{k\le4n}(k+2)g(k)\le2A(4n)\). Since \(g\) is decreasing,
\[
 A(n)\ge g(n)\frac{(n+1)(n+2)}2,\qquad
 A(4n)\le
 \frac{(4n+1)(4n+2)}{(n+1)(n+2)}A(n)\le16A(n).
 \tag{DS9}
\]
For the second inequality, bound only the terms with \(k>n\) by \(g(n)(k+1)\), and use the first inequality to pay that tail. Thus the bracket in DS7 is at most \(CnA(n)\). Consequently
\[
 c\le n g(n)A(n)\le(n+1)g(n)A(n)=H(n)Q(n)
 \qquad(n\ge n_0).
\]
All finitely many remaining products are strictly positive. For example, GKS along an axial path gives \(g(n)\ge(\tanh\beta_c)^n>0\). Decreasing the one fixed constant proves the first part of DS3 for every \(n\ge0\).

The lower bound on \(Q\) follows from DS9:
\[
 Q(n)\ge \frac{n+2}{2(n+1)}H(n)\ge\tfrac12H(n).
\]
The elementary sum \(\sum_{j=1}^{n+1}j^{-1/2}\le2\sqrt{n+1}\) gives \(Q(n)\le2M(n)\). This finishes DS3. In particular \(Q(n)\ge\sqrt{\kappa/2}\), but a uniform positive lower bound for \(H(n)\) does not follow from this alone because \(Q(n)\) can be large.

The factor-four compression is a fixed-factor radial comparison of the type already used in the original unit's susceptibility note. The decaying memory and inner-history mechanisms likewise have explicit precedents in 3.3.2 GM and 3.3.3 H, listed in §9. No new general memory method or logarithmic-bubble theorem is claimed here.

## 3. Consequences of a bounded amplitude

Under BH, DS3 gives \(H(n)\ge\kappa/(2M_*)\) without any extraction. Applying the two sides of DS8 to DS4 on the axis, and using \(|x|_1\le3|x|_\infty\), proves the full-lattice DS4, including the origin after constants are adjusted.

For \(\lambda_R\), summing the upper power envelope by maximum-norm shells gives \(CR^{3/2}\). For the lower bound restrict to \(R/2\le|x|_\infty\le R\), where the Gaussian is bounded below and the two-point function is at least \(cR^{-3/2}\); this contributes \(cR^{3/2}\). Bounded small real radii are absorbed in fixed constants. The original Gaussian comparison, proved in RC5, is
\[
 F_R(i)\le\lambda_R,\qquad F_R(i)\ge w_R(i)\lambda_R,\qquad
 \lambda_R\sum_iw_R(i)^2\le V_R\le\lambda_RW_R .
 \tag{DS10}
\]
Both Gaussian sums have order \(R^3\), hence \(V_R\asymp R^{9/2}\). For clarity, the lower convolution inequality is the exact evenness identity
\[
 F_R(i)=w_R(i)\sum_zG(z)w_R(z)
              \cosh(i\cdot z/R^2)\ge w_R(i)\lambda_R.
\]
The center maximum in DS10 uses the positive lattice spectral measure of the actual covariance and the nonnegative Fourier transform of the lattice Gaussian. These comparisons apply to the original infinite state; they are not transplanted to finite free boxes.

Squaring DS4 and summing shells up to \(R\) gives \(B_R^\square\asymp\log(2+R)\). The Gaussian bubble has the same lower bound by restriction to the box. Its tail is bounded by
\[
 C\sum_{k>R}\frac{e^{-k^2/(4R^2)}}{k+1}\le C,
\]
after a change of constants between the Euclidean and maximum norms. This proves DS5. The logarithmic lower bound is conditional here through DS4; an unconditional logarithmic lower bound was already proved by peer333's Hardy argument and retains that credit.

There is also a uniform conditional near-critical consequence. For \(\beta\in[\beta_c/2,\beta_c]\), monotonicity in coupling gives \(G_\beta(x)\le G_{\beta_c}(x)\le C(1+|x|_\infty)^{-3/2}\). Apply primary Theorem 1.3 at every \(n_0\le n\le L(\beta)\). Its denominator is at most \(CM_*n^{3/2}\), so
\[
 G_\beta(ne_1)\ge c(n+1)^{-3/2},
 \qquad 0\le n\le L(\beta).
 \tag{DS11}
\]
Small \(n\) are covered uniformly by the path bound with \(\beta_c/2\). In particular \(G_\beta(x)\asymp(1+|x|_\infty)^{-3/2}\) whenever \(|x|_1\le L(\beta)\), and \(\chi_n(\beta)\asymp n^{3/2}\) for \(1\le n\le L(\beta)\): use the lower estimate on the \(\ell^1\) ball of radius \(n\), contained in the box. These are consequences of BH; no temperature exponent or asymptotic amplitude is inferred.

## 4. Every real scale satisfies the spatial hypotheses

Let \(m_*=\kappa/(2M_*)\). Under BH every integer \(n\) satisfies
\[
 H(n)\ge m_*,\qquad
 H(k)\le(M_*/m_*)H(n)\quad(0\le k\le n).
 \tag{DS12}
\]
Thus the numerical hypotheses used in the earlier RC/SQ proofs hold at every radius, with a new fixed constant. Given a real \(R\ge1\), one can use \(n=\lceil16R\rceil\) in their local envelopes: \(2R\le n\) and \(n+1\asymp R\) are the only geometric comparisons needed. It would be incorrect to conclude that a previously fixed SQ list, or its original threshold and subsequence, has acquired new members.

Here are explicit all-real-scale versions of the spatial conclusions, so no generic claim about every SQ theorem is needed.

First, in the peer333 plane setup put
\[
 A_R^\pm=\pm3Re_1+[-R,R]^3,\quad
 \Pi_R=\{0\}\times[-R,R]^2,\quad
 M_R^{\rm pl}=|C_x\cap\Pi_R|,
\]
where endpoints and plane sites are lattice points, \(x\in A_R^+\), \(y\in A_R^-\), and \(C_x\) is the original sourced-plus-vacuum positive component. DS4 gives, uniformly over these endpoints and plane sites, \(G(x-z),G(y-z),G(x-y)\asymp R^{-3/2}\). The exact one-hit and two-hit inputs SQ16 consequently give
\[
 E M_R^{\rm pl}\asymp R^{1/2},\qquad
 E(M_R^{\rm pl})^2
 \le CR^{-3/2}|\Pi_R|
       \sum_{\substack{z_1=0\\|z|_\infty\le2R}}G(z)
 \le CR .
\]
The last plane sum is at most \(C\sqrt R\). Paley–Zygmund therefore proves
\[
 \boxed{P(M_R^{\rm pl}\ge c\sqrt R)\ge p>0}
 \tag{DS13}
\]
for every sufficiently large real \(R\), uniformly in the endpoint pair and hence in every deterministic original endpoint mixture. The current identities and the fixed-scale free-exhaustion passage are the already established SQ ones; no uniform outer-box threshold as \(R\) grows is assumed.

Second, retain the original full Gaussian sourced-plus-vacuum law \(\mathcal Q_R\), its complete positive component \(C\), and
\[
 \mu_R(i)=\frac{w_R(i)}{\lambda_R}
       \mathbf1_{\{i\in C,\ |i|_\infty\le R\}}.
\]
RC4–7 already give \(E\mu_R(\mathbb Z^3)\ge a>0\) and \(E\mu_R(\mathbb Z^3)^2\le2\) at every real \(R\). For the regular kernel \(k_s(i,j)=(1+|i-j|_\infty)^{-s}\), DS4 and the original two-visit bound give
\[
 E\left[R^s\sum_{i,j}\mu_R(i)\mu_R(j)k_s(i,j)\right]
 \le C R^{s-3/2}\sum_{r=0}^{\lfloor2R\rfloor}(r+1)^{1/2-s}.
 \tag{DS14}
\]
The diagonal is retained. Repeating RC's explicit trial-measure and Markov argument yields
\[
 \mathcal Q_R\{\operatorname{Cap}_s(C\cap[-R,R]^3)\ge c_sR^s\}\ge p,
 \quad 0<s<3/2,
\]
\[
 \mathcal Q_R\{\operatorname{Cap}_{3/2}(C\cap[-R,R]^3)
       \ge cR^{3/2}/\log(2+R)\}\ge p.
 \tag{DS15}
\]
The capacity has exactly RC12's regular discrete kernel; its proof and covering-number consequence retain RC priority. The constants can depend on the fixed \(s\), with no uniform assertion as \(s\uparrow3/2\).

For the actual source kernel \(K_R^F(i,j)=V_RG(i-j)/(F_R(i)F_R(j))\), RC19's exact cancellation and DS5 give expected occupation energy at most \(C\log(2+R)\). The same trial proves
\[
 \mathcal Q_R\{\operatorname{Cap}_R^F(C\cap[-R,R]^3)
          \ge c/\log(2+R)\}\ge p.
 \tag{DS16}
\]
These all-real-width statements still concern the complete augmented component \(C\). Its inclusion of the native odd component supplies no lower bound for the latter's capacity.

## 5. The single-current Binder and cubic-energy consequences

Let \(T\) be the marked complete positive component of one original sourced current, with ordered Gaussian source-pair probabilities \(w_aw_bG(a-b)/V_R\). Its law is unchanged and no second vacuum is part of its definition. The already published all-real-scale theorem SPC4 is
\[
 \frac{c\lambda_R^2}{R^3\mathcal B_R^3}
 \le E_{\rm first}\operatorname{Cap}_R^F(T)
 \le \frac{E_{\rm first}E_\sigma(E_\sigma[X_R\mid\sigma_T]^2)}{V_R}
 \le2\delta_R-\delta_R^2\le2\delta_R.
\]
The inner spin law is independent of the first-current record. Inserting DS5 proves
\[
 \boxed{\frac{c}{[\log(2+R)]^3}
 \le E_{\rm first}\operatorname{Cap}_R^F(T)
 \le \frac{E_{\rm first}E_\sigma(E_\sigma[X_R\mid\sigma_T]^2)}{V_R}
 \le2\delta_R-\delta_R^2 .}
 \tag{DS17}
\]
This proves DS6. SPC already noted its logarithmic floor on a bounded-amplitude SQ branch. The addition here is that BH verifies the required normalizer and bubble estimates on every real width. Neither the capacity mechanism nor the power three is new.

For the actual source-contracted fourth tensor set
\[
 U_X(i,j,k)=-\kappa_4(X_R,\sigma_i,\sigma_j,\sigma_k)\ge0,\qquad
 J_3(R)=\frac1{6\lambda_R^3V_R}
       \sum_{i,j,k}w_iw_jw_k U_X(i,j,k)^2 .
\]
All ordered labels, including repetitions, are kept. Let \(\nu_R(i)=w_i/W_R\), \(r_R=V_R/(\lambda_RW_R)\), and \(Z_R=W_RU_X/\lambda_R^2\). Then
\[
 J_3=(6r_R)^{-1}\int Z_R^2\,d\nu_R^3,\qquad
 \int Z_R\,d\nu_R^3=2r_R^2\delta_R,\qquad c\le r_R\le1.
\]
The inherited fourth-current minimum and \(F_i\le\lambda_R\) imply
\[
 Z_R(i,j,k)\le\frac{2W_R}{\lambda_R}
                  \min\{G(i-j),G(i-k),G(j-k)\}
 \le C\max\{1,[R/(1+\operatorname{diam}_\infty\{i,j,k\})]^{3/2}\}.
\]
Here DS4–5 verify TE2's envelope at every real \(R\). For \(t\) above a fixed constant, the event \(Z_R>t\) puts both other labels in a ball of radius \(CRt^{-2/3}\) around the first. Each ball has \(\nu_R\)-mass at most \(Ct^{-2}\); below lattice radius one the event is empty. Thus \(\nu_R^3(Z_R>t)\le C\min(1,t^{-4})\). Layer cake, splitting at \(t\asymp\delta_R^{-1/3}\) and keeping the endpoint term, gives
\[
 \boxed{\frac23r_R^3\delta_R^2\le J_3(R)\le C\delta_R^{2/3}
               \quad\text{for every real }R\ge1.}
 \tag{DS18}
\]
The lower estimate is Jensen applied to the displayed first moment. The weak-\(L^4\) argument and exponent \(2/3\) are peer333 SB and own TE inputs, explicitly reproduced to verify the new scale range.

For the original single-replica Gaussian record \(Y_i(t)=\sqrt{tw_i/\lambda_R}\sigma_i+Z_i\), denote its complete prediction energy minus its exact linear projection by \(N(R,t)=P_G(R,t)-P_{\rm lin}(R,t)\). Published FD1 and DS18 imply
\[
 0\le\frac{N(R,t)}{t^3V_R}\le C\delta_R^{2/3}+2t,\qquad R\ge1,\ t>0.
 \tag{DS19}
\]
Under BH, any actual sequence \(R_j\to\infty\) with \(\delta_{R_j}\to0\), and any \(t_j\downarrow0\), therefore has \(N(R_j,t_j)/(t_j^3V_{R_j})\to0\). No SQ-intersection step is needed in this conditional branch. This does not imply collapse of the full posterior excess at a fixed positive \(t\).

## 6. Nonzero subsequential fields at the endpoint, conditional on BH

Fix \(c_{\rm norm}>0\), and write
\[
 \Phi_a(f)=c_{\rm norm}a^{9/4}\sum_x\sigma_xf(ax),
 \qquad0<a\le1 .
 \tag{DS20}
\]
DS4 and the already proved power-tightness equivalence show that this full family is tight in strong \(\mathcal S'\). Conversely endpoint tightness implies the upper half of DS4 by that same equivalence, and hence BH by restriction to the axis. Thus BH is exactly the missing endpoint tightness condition, expressed through the actual axial amplitude.

DS4 also shows that every subsequential endpoint field is nonzero. Here are the details needed to avoid substituting moment convergence for mere weak convergence. For any fixed real Schwartz \(f\), choose a nonnegative smooth Schwartz envelope \(h\ge|f|\). Nonnegative even spin correlations and the positive-source fourth-moment bound give
\[
 E|\Phi_a(f)|^4\le E\Phi_a(h)^4
       \le3(E\Phi_a(h)^2)^2\le C_h .
\]
The last bound follows from the power-tightness proof's uniform two-point estimate. Second moments and mixed second moments therefore pass along a weakly convergent subsequence.

On every compact set away from \(u=v\), the two sides of DS4 compare the sampled kernel \(a^{-3/2}G(x-y)\), at \(u=ax,v=ay\), with \(|u-v|_2^{-3/2}\) by common positive constants. Riemann sums, followed by approximation with finite sums of product tests, pass these bounds to the limiting second-moment distribution. The upper Riesz bound from power-tightness excludes a diagonal contact measure; deleting a shrinking diagonal neighborhood and then using monotone convergence supplies the lower bound. Consequently every such limit has
\[
 c|u-v|_2^{-3/2}\,du\,dv
 \le S_2(du,dv)\le
 C|u-v|_2^{-3/2}\,du\,dv .
 \tag{DS21}
\]
The kernel is locally integrable in six variables. In particular a nonzero nonnegative smooth probe has positive variance, so none of these subsequential laws is the zero law.

This also identifies the only potentially nonzero fixed-power normalization within BH. If \(\Delta<3/4\), its field is \(a^{3/4-\Delta}\Phi_a\) and converges to zero: the uniform negative-Hermite-norm second-moment bound in power-tightness makes this convergence explicit. If \(\Delta>3/4\), a fixed nonnegative probe has diverging variance and its fourth moment is at most three times the squared variance, so Paley–Zygmund rules out tightness. At \(\Delta=3/4\), DS20–21 give tightness and nonzero subsequences.

The inequalities in DS21 do not identify one Riesz amplitude, rotations, homogeneity, a unique all-mesh law, non-Gaussianity, smooth off-diagonal higher kernels, or special conformal covariance. No selection of one of these subsequences is asserted to solve the original problem.

## 7. What the history bound really controls without BH

For arbitrary integers \(0\le m<n\), DS1 gives the exact split
\[
 Q(n)=\sqrt{\frac{m+1}{n+1}}Q(m)
       +\frac1{\sqrt{n+1}}
          \sum_{k=m+1}^n\frac{H(k)}{\sqrt{k+1}}.
 \tag{DS22}
\]
Fix \(0<\eta\) with \(2\eta^2\le\kappa/2\). If \(H(k)\le\eta\) for every \(m<k\le n\), then the second term is at most \(2\eta\). Applying DS3 at \(n\) gives
\[
 \kappa\le\eta\left[
      \sqrt{\frac{m+1}{n+1}}Q(m)+2\eta\right],
\]
and hence
\[
 \boxed{\frac{n+1}{m+1}
       \le\left(\frac{2\eta Q(m)}{\kappa}\right)^2
       \le\left(\frac{4\eta M(m)}{\kappa}\right)^2.}
 \tag{DS23}
\]
The actual infrared bound \(g(k)\le C/(k+1)\) also gives \(M(m)\le C\sqrt{m+1}\), and therefore
\[
 n+1\le C_\eta(m+1)^2
 \tag{DS24}
\]
for any such interval entirely below the fixed small amplitude threshold. This is an explicit gap bound for absolute low amplitudes with its starting history retained. It is consistent with peer333 H18's inner-history budget and peer332 GM's exponential-memory mechanism, not a replacement for their stronger recurrence conclusions.

An SQ condition in the unbounded branch controls the whole earlier maximum relative to the selected value, and can use strict running records. A radius with \(H(n)\ge\eta\) need not be an SQ radius when \(M(n)\) is large. DS23 does not bound gaps between successive running records or between an already chosen sparse SQ subsequence. It also contains no Binder defect.

In particular it supplies no proof of either sufficient condition from GW15 for an arbitrary bad sequence \(\delta_{R_j}\to0\):
\[
 \log(1/\delta_{R_j})-7\log(R_j/s_j)\to\infty
 \quad(s_j\le R_j),
\qquad
 \log(1/\delta_{R_j})(R_j/s_j)^2\to\infty
 \quad(s_j\ge R_j),
\]
with \(s_j\) on the unchanged original SQ list and \(s_j\to\infty\). No nonimplication theorem for all actual Ising constraints is inferred from the lack of such a derivation. The unbounded branch's SQ-intersection question remains open here.

## 8. Constraint on comparison constructions

An auxiliary covariance with positivity, reflection positivity and some spectral inequalities is not thereby known to satisfy DS7. The conditional conclusions above apply to the prescribed Ising state through its native DCP input. A purported comparison showing that all known two-point constraints allow SQ gaps must separately check DS7 and the stronger already published logarithmic bubble bound \(B_R^\square\ge c\log(2+R)\).

In particular a comparison whose accumulated bubble is only \(O(\log\log R)\) cannot meet that known package, even if a background repairs the classical pointwise lower bound \(G(x)\ge c(1+|x|)^{-2}\). This is a screening criterion, not an assertion about the final mathematical status of another still-developing scratch construction. No spectral construction or independent scalar fourth-defect surrogate is used as a premise in DS1–24.

## 9. Source, overlap and reading scope

The repository source pin is the already published batch-22 commit 076dc7125d129100a4a32d8e0ea3400a5c3e0c6c. All peer files below were fetched read-only at that immutable commit. Complete UTF-8 copies and byte, LF, SHA256 and Git-blob identities are in the accompanying scratch source inventory. Own files were checked against the batch-22 complete owned-tree manifest. An earlier review is evidence about its historical object, not a new review vote for this manuscript.

| Source | Actual reading and use in this author task |
|---|---|
| [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), 10 January 2025 | HTML model/free-state prescription, MMS footnote, Definition 1.1 and \(L(\beta_c)=\infty\), Theorems 1.2–1.3 statements and the complete displayed derivation of 1.3, Theorem 1.8 proof and Remark 1.9. Corresponding rendered ranges 33–141 and 215–254 were directly read. The complete current proof in §2 and the Griffiths–Simon extension were not freshly read. Technical external claims here use this primary source. |
| 3.3.2, [Gaussian radius memory](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/gaussian-radius-memory.md) and [review](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-gaussian-radius-memory.md) | Both complete, 471 and 298 LF. Credited smaller-Gaussian-width exponential memory, recurrence and regular-variation endpoint results; overlap/source clarification, not a premise substituting for DS7. The review's positive quadratic transfer argument avoids assuming a positive off-axis entry measure in the primary gradient shorthand. No fresh audit of its other ancestors is claimed. |
| Original unit, [susceptibility bound](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md) and [growth refinement](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) | Both complete, 202 and 162 LF. Credited fixed-factor radial comparison, interpolation, all-scale \(N^{4/3}\) lower bound and its strict refinement. Their comparison family and precise limits were read. |
| Original unit, [conditional boundary magnetization](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit/work/boundary-magnetization-bound.md) | Only LF140–210 and targeted hits. Its stronger-covariance conditional susceptibility interpolation, including the endpoint exponent, was checked for overlap. Its magnetic and boundary-response proofs are not adopted here or claimed freshly reviewed. |
| 3.3.3, [critical bubble Hardy growth](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-bubble-hardy-growth.md) and [review](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-critical-bubble-hardy-growth.md) | Both complete, 264 and 374 LF. Credited unconditional logarithmic bubble and annular inner-history budget. The review discloses earlier author-side collaboration; it is not recast as an external blind review. |
| 3.3.3, [square-root plane contacts](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-plane-contacts.md) | Complete, 245 LF. Its bounded/unbounded SQ selection, plane geometry, one/two-hit identities and fixed-scale passage are the adopted geometric input. Its companion review and ADC primary appendix were not freshly read in this task. |
| Own [original-component-riesz-capacity.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/original-component-riesz-capacity.md) | Complete, 251 LF. RC1–21 and fixed-scale passage; DS14–16 retain its trial-measure mechanism and current law. |
| Own [power-tightness.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/power-tightness.md) | Complete, 246 LF. Exact fixed-power tightness equivalence, uniform negative-Hermite-norm bound and two-point Riesz domination; the earlier moment, OS and clustering ancestors were not freshly reviewed. |
| Own exponent-obstruction.md | LF1–83 and 135–230. Model, MMS/bubble scope, endpoint restriction and precise source numbering. |
| Own [single-positive-component-capacity.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/single-positive-component-capacity.md) | LF1–115 and theorem SPC4–6 in particular. The all-real-width theorem is adopted as already published; its remaining proof and review were not freshly reconstructed here. |
| Own [three-pin-response.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/three-pin-response.md) | LF1–288. The source normalization, finite regression context, exact squared tensor and weak-\(L^4\) proof through TE22 were read. DS18 reproduces only the SB/TE envelope and interpolation argument needed for its new scale range; the later localization sections were not freshly read. |
| Own finite-strength-deletion-energy.md | LF1–95, especially the adopted all-real FD1. The new DS19 deduction uses its published bound, without claiming a fresh complete review of FD. |
| Own growing-scale-defect-propagation.md | LF385–470 and 590–710, plus targeted hits. GW15's sufficient gap conditions and the distinction between selected sets are preserved. The scalar comparison construction is not a premise. |

The repository keyword screen was confined to locally materialized Markdown and the specifically fetched peer files above. It is not evidence of absence in every remote file or in the literature. The closest existing methods and their credits are stated explicitly.

No mathematical checker, current enumeration, numerical simulation or fitted critical exponent was used. File-copy, hash and source-scope programs are provenance operations only. This manuscript proves DS1–24 analytically and leaves the unconditional truth of BH, the unbounded branch's scale intersection, a positive limiting Binder amplitude and the full original field/conformal problem unresolved.
