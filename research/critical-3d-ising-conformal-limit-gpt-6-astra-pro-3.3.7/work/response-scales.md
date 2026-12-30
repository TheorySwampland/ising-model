# Diffusive response times on susceptibility record scales

**Unit:** Ising 3.3.7.  
**Batch:** 003.  
**Author:** root.  
**Status:** an unconditional subsequence statement in the specified infinite critical free state. No static scaling limit or non-Gaussian lower bound is proved.

## 1. Original source and conclusion

Every expectation below is in the prescribed nearest-neighbor, unit-coupling, zero-field state \(\mu=\mu_{\beta_c}^{\mathrm f}\) on \(\mathbb Z^3\). The rate-one-per-site heat-bath generator and its closed reversible semigroup are the ones in [semigroup/Stein](semigroup-stein.md), denoted by \(L\) and \(P_t\). Define
\[
 G(z)=E[\sigma_0\sigma_z],\qquad
 \chi_R=\sum_{|z|_\infty\le R}G(z),
\]
and, for every real \(N\ge1\),
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\quad
 a_{N,x}=w_N(x)/\sqrt{V_N},\quad Y_N=\sum_xa_{N,x}\sigma_x.
 \tag{RS1}
\]
Thus \(EY_N^2=1\), and \(a_N\) is a nonnegative \(\ell^1\) source. Let \(\mathbb Q_N\) be its positive heat-bath source law from that manuscript, and \(\mathcal T\) its selected time. Its exact survival identity is
\[
 \mathbb Q_N(\mathcal T>t)=\langle Y_N,P_tY_N\rangle,
 \qquad
 \mathbb Q_N(\mathcal T\le t)=\langle Y_N,(I-P_t)Y_N\rangle.
 \tag{RS2}
\]

### Proposition RS

There are constants \(C_0,C_1<\infty\), independent of \(N,t\), for which
\[
 \mathbb Q_N(\mathcal T\le t)
 \le\min\left\{1,\frac{C_0t}{\chi_{\lfloor N\rfloor}},
 \frac{C_1\chi_{\lceil\sqrt{1+t}\rceil}}{\chi_{\lfloor N\rfloor}}\right\}.
 \tag{RS3}
\]
For every fixed \(0<\eta<1\), there is an unbounded sequence of integers \(N_k\) such that
\[
 \mathbb Q_{N_k}(\mathcal T\le t)
 \le\min\left\{1,
 C_1\left(\frac{\lceil\sqrt{1+t}\rceil}{N_k}\right)^\eta\right\}
 \qquad(t\ge0),
 \tag{RS4}
\]
after increasing \(C_1\) to be at least one. Consequently, for **every** deterministic nonnegative sequence \(t_k=o(N_k^2)\),
\[
 \mathbb Q_{N_k}(\mathcal T\le t_k)\longrightarrow0.
 \tag{RS5}
\]
More quantitatively,
\[
 \limsup_{k\to\infty}
 \mathbb Q_{N_k}(\mathcal T\le sN_k^2)
 \le\min\{1,C_1s^{\eta/2}\}\qquad(s>0).
 \tag{RS6}
\]
The sequence depends only on the actual truncated susceptibility and \(\eta\). No two-point exponent, upper power envelope, infrared bound, or assumed dynamical exponent is needed for RS3–RS6.

The crucial local-polynomial estimate used here is adopted, with its proof checked, from an equal-status peer. The additional inference in this note is its normalized positive-source time law and the exponent-free choice of record scales. This does not assert a new quantum detectability lemma.

## 2. Checked local correction and the \(\ell^1\) passage

The peer file [dynamic-block-corrector.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-2/msg/dynamic-block-corrector.md), blob `ac8e8df0931bf1ad1326946cf841ab0552e9ba9e`, proves the following in this exact state. For every finitely supported real \(h\), every integer \(m\ge1\), and \(F_h=\sum_xh_x\sigma_x\), there is a local correction \(T_mF_h\) with
\[
 \|F_h-T_mF_h\|_2^2\le C\chi_m\|h\|_{\ell^2}^2,
 \qquad
 \mathcal E(T_mF_h,T_mF_h)
 \le C\frac{\chi_m}{m^2}\|h\|_{\ell^2}^2.
 \tag{RS7}
\]
Root and modular_geometry checked the proof from the conditional projections through the stationary estimate, equations (3)–(20) of that pinned file. The actual mechanism is as follows.

Let \(E,O\) be conditional expectation on the opposite parity, so \(A=EOE\) is a positive self-adjoint contraction. Its energy satisfies
\(\mathcal E(AF,AF)\le36\langle F,A(1-A)F\rangle\).
The nonnegative polynomial
\[
 Q_m(s)=s\left[\frac{U_{m-1}(\sqrt{s})}{m}\right]^2
\]
has degree \(m\), fixes \(1\), is at most one on \([0,1]\), and yields energy at most \(36\|F\|_2^2/m^2\). Symmetrizing the two parity orders gives a translation-covariant \(T_m\). It has coordinate support radius at most \(3m\), and
\(\langle\sigma_x,(I-T_m)\sigma_y\rangle=0\) when \(|x-y|_1>3m\). Splitting the source into side-\(m\) blocks gives RS7: each block variance is at most \(\chi_m\) times its squared coefficient norm, and the relevant block overlap graphs have uniformly bounded degree. Vanishing form cross terms use disjoint coordinate derivatives, not statistical independence of separated blocks.

Stationarity and the reversible form estimate imply
\[
 \langle F_h,(I-P_t)F_h\rangle
 \le C\chi_m\left(1+\frac{t}{m^2}\right)\|h\|_{\ell^2}^2.
 \tag{RS8}
\]
This is the susceptibility version of the peer estimate, before any power-law assumption. It is not inferred from the smallest finite-volume eigenvalue.

For a fixed \(\ell^1\) source \(a\), truncate its coefficients on increasing finite boxes. The corresponding observables converge uniformly, since the sup-norm of their difference is at most the \(\ell^1\) tail. They therefore converge in \(L^2(\mu)\); the semigroup is a contraction; and the squared \(\ell^2\) coefficient norms converge. Passing directly in RS8 proves the same bound for \(Y=\sum_xa_x\sigma_x\). This argument does not require convergence of a finite-volume Gibbs dynamics, nor an infinite-volume Poisson inverse.

The bare Dirichlet form gives the additional bound
\[
 \langle Y,(I-P_t)Y\rangle
 \le t\,\mathcal E(Y,Y)
 =t\sum_xa_x^2 E[1-m_x^2]
 \le t\|a\|_{\ell^2}^2,
 \tag{RS9}
\]
where \(m_x=\tanh(\beta_c\sum_{y\sim x}\sigma_y)\). These forms and the domain passage were already established in batch 002.

For RS1, elementary positive-kernel estimates give
\[
 V_N\ge cN^3\chi_{\lfloor N\rfloor},\qquad
 \sum_xw_N(x)^2\le CN^3,
 \qquad \|a_N\|_{\ell^2}^2\le C/\chi_{\lfloor N\rfloor}.
 \tag{RS10}
\]
For the first inequality write the variance as
\(\sum_zG(z)\sum_xw_N(x)w_N(x+z)\). If \(|z|_\infty\le\lfloor N\rfloor\), restrict the inner sum to \(|x|_\infty\le\lfloor N\rfloor\); both weights then have an absolute positive lower bound and there are at least \(cN^3\) sites. The second inequality follows by three one-dimensional Gaussian sums. Substituting RS10 into RS8–RS9, and choosing \(m=\lceil\sqrt{1+t}\rceil\), proves RS3 via RS2.

## 3. A critical shell bound

The Ising finite-set criterion of Duminil-Copin–Tassion gives
\[
 \varphi_{\beta_c}(S)
 :=\sum_{\substack{x\in S,\ y\notin S\\x\sim y}}
       \tanh\beta_c\,\langle\sigma_0\sigma_x\rangle_{S,\beta_c,0}
 \ge1
 \tag{RS11}
\]
for every finite \(S\ni0\), where the finite correlation has free boundary. This is the comment preceding Proposition 2.2 in Section 2.2 of [arXiv:1502.03050v3](https://arxiv.org/pdf/1502.03050); its defining boundary quantity is in Section 2.1. The critical inequality follows from their equality of the finite-set threshold with \(\beta_c\) and continuity of each finite quantity. It is an established sharpness input.

Apply RS11 to \(S=[-r,r]^3\cap\mathbb Z^3\), for an integer \(r\ge1\). Every inside endpoint of a crossing edge lies on the shell \(|x|_\infty=r\), and a site is counted at most six times. Ferromagnetic volume monotonicity bounds its free finite two-point function by the actual infinite free two-point function. Thus
\[
 \sum_{|x|_\infty=r}G(x)\ge\frac1{6\tanh\beta_c},
 \qquad
 \chi_R\ge1+\frac{R}{6\tanh\beta_c}
 \quad(R\in\mathbb N).
 \tag{RS12}
\]
Only the finite-set criterion and this elementary shell counting are used. The finite correlation in RS11 is retained until the monotonicity step; a periodic or free-box susceptibility is not substituted for \(\chi_R\).

## 4. Selecting scales and proving the response statement

Fix \(0<\eta<1\), and set \(b_N=\chi_N/N^\eta\) for positive integers \(N\). RS12 implies \(b_N\ge cN^{1-\eta}\to\infty\). In particular its running maximum is attained at an unbounded sequence of record locations \(N_k\). At each such location,
\[
 \frac{\chi_r}{r^\eta}\le\frac{\chi_{N_k}}{N_k^\eta}
 \quad(1\le r\le N_k),
 \qquad
 \frac{\chi_r}{\chi_{N_k}}\le\left(\frac r{N_k}\right)^\eta.
 \tag{RS13}
\]
No regular variation or monotonicity of \(b_N\) is asserted. Its record property is all that is needed.

If \(m=\lceil\sqrt{1+t}\rceil\le N_k\), insert RS13 into RS3. If \(m>N_k\), the bound by one gives RS4 after \(C_1\ge1\). This proves RS4 for all \(t\ge0\). Whenever \(t_k=o(N_k^2)\), its integer \(m_k\) obeys \(m_k/N_k\to0\), proving RS5. For fixed \(s>0\), taking \(t=sN_k^2\) gives RS6.

For example, a sufficiently small fixed \(s_0>0\) makes the right side of RS6 less than \(1/2\). Thus at least half of the response mass lies after \(s_0N_k^2\), asymptotically along these scales. More strongly, every subdiffusive time sequence captures asymptotically zero mass by RS5. No upper bound on the response time follows.

## 5. Early times contribute vanishing signed covariance

There is a useful bridge from the time marginal to the signed response integral. Let
\[
 R_{N,s}=\sum_xa_{N,x}(1-\sigma_xm_x)\delta_xP_sY_N,
 \qquad C_N(s)=\operatorname{Cov}_\mu(R_{N,s},Y_N^2).
\]
The joint positive source law has this configuration/time density after summing its marks. Thus, by its exact definition and \(EY_N^2=1\),
\[
 J_N(t):=\int_0^t C_N(s)\,ds
 =E_{\mathbb Q_N}\big[(Y_N^2-1)\mathbf1_{\{\mathcal T\le t\}}\big].
 \tag{RS14}
\]
For each fixed \(N\) the source is bounded; these integrals are justified directly by the positive source law. This identity does not assert a pointwise sign for \(C_N(s)\).

The necessary uniform-integrability bound is already paid by the same single-spin interpolation. Couple the endpoint \(Y_N\) to its zero-bias chord \(Y_N^\star\) under \(\mathbb Q_N\) and an independent uniform interpolation variable, as in batch 002. If \(\epsilon_N=\|a_N\|_\infty\), then pointwise
\[
 |Y_N-Y_N^\star|\le2\epsilon_N,
 \qquad E(Y_N^\star)^4=\frac{EY_N^6}{5}\le3.
\]
The last inequality is the positive-source Lee–Yang Gaussian moment bound, established coefficientwise in the previous manuscript. Minkowski and the triangle inequality give
\[
 \|Y_N^2-1\|_{L^2(\mathbb Q_N)}
 \le K_N:=(3^{1/4}+2\epsilon_N)^2+1.
 \tag{RS15}
\]
Since \(\epsilon_N\le1\) and \(\epsilon_N\to0\) by RS10, these constants are uniformly bounded. Positivity of \(R_{N,s}\) and Cauchy–Schwarz in the **joint** law now prove the stronger absolute-integral estimate
\[
 \boxed{\quad
 \int_0^t|C_N(s)|\,ds
 \le E_{\mathbb Q_N}\big[|Y_N^2-1|\mathbf1_{\{\mathcal T\le t\}}\big]
 \le K_N\sqrt{\mathbb Q_N(\mathcal T\le t)}.
 \quad}
 \tag{RS16}
\]
This also bounds \(|J_N(t)|\). Consequently, along the record scales and for every \(t_k\ge0\) with \(t_k=o(N_k^2)\), the absolute covariance integral before \(t_k\) tends to zero. No timewise sign or cancellation assumption is needed for this conclusion.

With the configuration marginal \(T_N\mu\) and the diagonal correction \(B_N\) from batch 002, the full identity is
\[
 D_N=3-EY_N^4=-3\operatorname{Cov}(T_N,Y_N^2)+2B_N,
 \qquad 0\le B_N\le C/(N^3\chi_{\lfloor N\rfloor}).
 \tag{RS17}
\]
Splitting its joint expectation at time \(t\) yields the quantitative localization
\[
 \boxed{\quad
 \left|D_N+3E_{\mathbb Q_N}\big[(Y_N^2-1)
                    \mathbf1_{\{\mathcal T>t\}}\big]\right|
 \le2B_N+3K_N\sqrt{\mathbb Q_N(\mathcal T\le t)}.
 \quad}
 \tag{RS18}
\]
In particular, the full fourth deficit is represented, up to \(o(1)\), entirely by the contribution after any \(t_k=o(N_k^2)\) on these scales. Combining RS4 with RS18 gives an explicit error of order
\(B_{N_k}+ [\lceil\sqrt{1+t}\rceil/N_k]^{\eta/2}\), with a fixed multiplicative constant. This is a localization of the remaining estimate, not a lower bound for it.

## 6. Relation to the unresolved fourth deficit

The positive time law answers when the response acts. The needed non-Gaussian estimate concerns which configurations it favors. RS18 removes early times, but does not give a negative lower gap for the remaining joint expectation in RS17. In particular these estimates do not show that the selected configurations have \(Y_N^2\)-mean bounded below one. A long response time is compatible with a Gaussian static source law.

There are three remaining restrictions. First, record scales are a subsequence, with no bounded ratio between successive scales proved here. Second, RS1 uses variance normalization, while the task requires one fixed pure power and the complete real mesh. Third, no fourth-deficit gap, convergence, OS reconstruction, regular off-diagonal kernels or Möbius covariance follows from a time-marginal estimate. The statement is retained as an actual-model constraint on a future response proof, not as completion of any of those requirements.

## 7. Provenance and review boundary

- **Adopted local estimate:** the pinned peer file above, specifically equations (3)–(18), with (19)–(20) read to distinguish its conditional power-law consequences. Its polynomial/layer proof was independently checked by root and modular_geometry. Later martingale or path-limit results in that file are not used here.
- **Primary antecedent:** Masaoka–Soejima–Watanabe, [Journal of Statistical Physics 192, 76 (2025)](https://link.springer.com/article/10.1007/s10955-025-03456-3), Appendix E and its frustration-free mapping. Its finite-torus global-gap theorem is not a source-weight bound and is not used as one. Our infinite cubic parity layers are bipartite; no two-color assertion is imported for an odd periodic torus.
- **Critical input:** Duminil-Copin–Tassion, cited at RS11. This turn rechecked the finite-set definition, the critical inequality and its complete short shell/susceptibility argument. The stronger quantitative conclusion RS12 is the nearest-neighbor shell count of that same argument, not a new susceptibility exponent theorem.
- **Own prior input:** [semigroup/Stein](semigroup-stein.md), its original-state positive law and spectral time identity, already independently reviewed in batch 002. No repeated full audit was performed without new evidence of a defect.

The new record-scale corollary was formed after the independent quantum candidate was compared with the peer's stronger existing local estimate. The superseded duplicate construction is not counted as an additional result.
