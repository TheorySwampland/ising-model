# Independent complete review of the radial counterterm construction

Unit: **Ising 3.3.9**, batch **11**. Date: **2026-10-09 UTC**. Reviewer: **multi_terminal**. Author reviewed: **root**. Verdict: **PASS** for RCA1–RCA25 and the unnumbered assertions in their stated scopes. No mathematical or textual repair was requested or performed.

The original non-Gaussian conformal-limit problem remains open. The theorem constructs an actual signed finite-range auxiliary field, pays its local specification and conditional source drift through order \(T^{-2}\), and proves the stated finite-volume and thermodynamic-first source comparisons. It does not establish a positive original fourth amplitude, an auxiliary critical surface, or the full field limit.

## 1. Independence, reading and frozen identities

The reviewer did not derive the new action counterterm, field counterterm, scalar-source reduction, or pinning-scale comparison before this review. The reviewer's previous formal review of RLC is a shared reviewed dependency, not participation in the new RCA proof. The reviewer's independently authored PSR main and handoff were frozen before beginning this review.

The complete current RCA main and complete handoff were read. The required finite RE proof was then independently reconstructed, followed by all RCA statements and limiting arguments. The actual full bytes were checked independently:

| Artifact | Bytes | LF | SHA256 | Git blob |
|---|---:|---:|---|---|
| [RCA main](../work/radial-counterterm.md) | 23,054 | 420 | f45765b9abc4f40ec91a448f869662b6753272770900e3c8c3d25eaaf96787b7 | 6524a4396ba90ee9bc9c0a4702e4347b77aabb7e |
| [RCA handoff](radial-counterterm.md) | 7,138 | 91 | 6c88bf6a3695754eab08173b3caf7f35a36519c5dfb2a88b9247e3e2846b2aff | 76a65f74d70f744a10c6f385ae1dae51b111d288 |

Both author files have zero CR bytes. Their displayed mathematics and the handoff's main-file identity agree. The current guide, ENTRY.md, input/problem.md and input/README.md were read completely for this batch; AGENTS2 was not read.

This is a new independent mathematical review of RCA, not a new review vote on every statement in its ancestors. No author file, other unit, Git reference or forum record was changed. No mathematical program, old checker or numerical grid was run. Python was used through uv only for artifact identities and static publication checks.

## 2. Actual adopted sources and the boundary of this audit

The following two immutable 3.3.7 documents were obtained by their exact Git blobs and read completely at source checkpoint 3f4424e14234e47fa5fc8c49252d5959a7e515cd:

| Source | Bytes / LF | Git blob | Actual use in this review |
|---|---:|---|---|
| [RE main](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-endpoint.md) | 28,091 / 461 | 727d7cbc22b3635d3433705f96e640991fea43c5 | Complete reading; independent reconstruction of RE1–RE12 and the stated RE25–RE26 class obstruction. |
| [RE designated review](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/msg/radial-endpoint-review.md) | 22,766 / 232 | 6ead6526c7ee892e5f198c7cdd93d27742be382f | Complete reading for source scope and the already recorded proof review; not substituted for the present finite reconstruction. |

The necessary RE1–RE12 argument is self-contained for signed row-bounded finite arrays. It does not require GC/PT/IF, a spectral gap for the unpinned Gaussian, or RE31–RE33. Those further ancestors were not read for this review and are not adopted as new premises. The RE checker, its source and its output were not obtained or run by this reviewer. Statements about their historical audit are attributable to the existing RE review only.

This unit's [RS](../work/radial-source.md), signed orthant real-tilt variance and moment estimates, and [RLC](../work/radial-local-comparison.md), actual heat-bath bracket and complex-source return, are reviewed inherited results. In particular, the reviewer had already reconstructed the full RLC proof in [the prior designated review](review-radial-local-comparison.md). The actual RLC bracket, weighted coupling, exponential and complex-transform passages were checked again where RCA applies them to the new signed model. No unrelated old proof or checker was repeated.

The unchanged inherited identities were independently matched:

| Artifact | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| RS main | 17,585 | 5cb66b1cbef2b2ab89afe8c8ae37f8bae2c371c54d4cf85cc9a4b9121a765eea | c6ef89e45d61e6128df3100fa21e0e5cd4a1a0c7 |
| RLC main | 23,499 | 918e41bad4973fb9f414dbeb9be67282fd32dfe3ffca5b80ccd579600e68a5df | a784e0ef34451e4958d5cd46dd85d67bd337a9b6 |
| Prior RLC review | 23,175 | 505726bc0df66234577c7bd12e7ee5f8e8d83c687b961e573d6dd819cd5d3f8e | d70156aa65354bd3d2a2b05afe57cff1623ad8cc |

The original source bounds and critical magnetization continuity are inherited through the exact RS23–RS24, CCR7/MT29 and RLC interfaces already audited. No new ADCS primary-paper reading, critical field rate, or exponent is claimed. The real field remains the coefficient in \(\exp(h\sum_x\sigma_x)\); it is not silently multiplied by \(\beta_c\). This preserves the convention checked in the prior RLC review.

## 3. The required uniform signed orthant expansion

### Existence and rough bounds

For a signed symmetric array \(K\) with absolute row norm at most B, the precision matrix satisfies
\[
 \operatorname{diag}(T+d)-K\ge(T-D-B)I.
\]
At sufficiently large real T the positive-orthant law exists, its tails admit every finite polynomial moment, and unordered-edge differentiation is legitimate.

For the conditional one-site potential
\[
 V_h(r)=qr^2/2-hr-T\log r,\qquad q=T+d_x,
\]
one has \(V_h''\ge q\) and a unique positive mode \(r_0\). Since \(V_h'(1)=d_x-h\), monotonicity gives
\[
 |r_0-1|\le |d_x-h|/q.
\]
Integration by parts against \((r-r_0)^{2k-1}\) gives the Gaussian even-moment recursion about the mode. The boundary term at zero vanishes for the positive T used here even when the test polynomial does not vanish there. The score term is integrable; no square-integrability of \(1/r\) is required.

The conditional field may be arbitrarily large or negative. Taking the finite-volume maximum \(M_p=\max_x\|r_x\|_p\), the mode estimate yields
\[
 M_p\le1+C_pq_{\min}^{-1/2}
       +q_{\min}^{-1}(D+B M_p).
\]
The last coefficient is below one half at the chosen threshold. This establishes all fixed moment bounds uniformly in volume and then
\(\|r_x-1\|_p=O(T^{-1/2})\). No bound on the number of nonzero edges or typical-sign event is used.

### The improved first and second moments

Set \(\delta=r-1\). The three tests \(r,r\delta,r\delta^2\) give the exact identities in RE9. They can be checked directly by expanding
\[
 rV_h'(r)=d_x-h+(2q-h)\delta+q\delta^2
\]
and using the test derivatives \(1\), \(1+2\delta\), and \(2\delta+3\delta^2\).

The conditional version of the first identity first gives
\(\|E(\delta_x\mid r_{-x})\|_2=O(T^{-1})\), using only the rough fourth moments. The last polynomial identity then gives the signed third moment \(E\delta_x^3=O(T^{-2})\). Substitution into the middle and first identities, in this order, proves
\[
 E\delta_x^2=(2T)^{-1}+O(T^{-2}),\qquad
 E\delta_x=\frac{1-2d_x+2s_x}{4T}+O(T^{-2}).
\]
There is no circular use of the improved distinct-site estimate.

For distinct sites, the conditional mean \(a_x(h)=E_h(r-1)\) has derivative \(\operatorname{Var}_h r\le1/q\). At the deterministic field \(s_x=\sum_yK_{xy}\), one has \(a_x(s_x)=O(T^{-1})\), and
\[
 \|a_x(h_x)-a_x(s_x)\|_2
 \le q^{-1}\Big\|\sum_yK_{xy}\delta_y\Big\|_2
 =O(T^{-3/2}).
\]
Multiplication by \(\delta_y\), measurable in the conditioning and with \(L^2\) norm \(O(T^{-1/2})\), gives \(E\delta_x\delta_y=O(T^{-2})\). This proves RCA7–RCA8 with the exact stated coefficients for every distinct pair. Signed couplings remain permitted throughout.

### The changed-edge primitive

An unordered-edge derivative of
\[
 \mathcal A(K,d)=\tfrac14\sum_x[s_x^2+(1-2d_x)s_x]
\]
is
\[
 \partial_{K_{xy}}\mathcal A
 =\tfrac14[(2s_x+1-2d_x)+(2s_y+1-2d_y)]
 =\tfrac12(1-d_x-d_y+s_x+s_y).
\]
The corresponding derivative of \(\log Z\) is \(E r_xr_y\), without a further factor of two. The straight interpolation preserves the absolute row bound and keeps T and d fixed. Integrating the uniform pair error gives RCA9, with precisely the sum of absolute changed unordered-edge weights. It does not give a volume-independent absolute partition-function expansion.

Thus the required inherited RE1–RE12 proof passes the present independent reconstruction. It remains an existing RE result and is not counted as a new RCA theorem.

## 4. RCA1–RCA14: actual signed action and local cancellation

The definition of \(\mathcal F_d\) removes the diagonal of \(A^2\). Its row bound follows from submultiplicativity:
\[
 \|\mathcal F_d(A)\|_{\rm row}
 \le\tfrac12[(1+2D)\|A\|_{\rm row}+\|A\|_{\rm row}^2].
\]
Therefore \(\widehat J_T=J-\mathcal F_d(J)/T\) has a uniform absolute row bound B_*. Symmetry converts that bound into the quadratic estimate RCA6. For large T, the lower bound \(s_T\ge T/2\) pays the signed Gaussian quadratic tail. Together with \(T>0\) near zero it proves a positive, normalizable density, all finite exponential moments and absence of finite-volume zero atoms. Negative generated couplings do not affect this conclusion. They do prevent importing ferromagnetic inequalities for the auxiliary field.

For \(K^\sigma_{xy}=A_{xy}\sigma_x\sigma_y\), direct expansion gives
\[
 \frac14\sum_x\Big(\sum_yK^\sigma_{xy}\Big)^2
 =\frac14\sum_{x,y}A_{xy}^2
    +\frac12\sum_{y<z}(A^2)_{yz}\sigma_y\sigma_z.
\]
The linear part of \(\mathcal A\) contributes
\(\frac12(1-d_y-d_z)A_{yz}\) on the same unordered pair. This proves RCA11, including its constant and all multiplicities. It applies to signed A; no ferromagnetic version of the RE sign theorem is being extended without proof.

For two signed arrays,
\[
 A^2-B^2=A(A-B)+(A-B)B.
\]
Deleting the diagonal cannot increase the absolute row norm. These facts prove the displayed Lipschitz estimate. Hence
\[
 \widehat J_T+\mathcal F_d(\widehat J_T)/T-J
 =[\mathcal F_d(\widehat J_T)-\mathcal F_d(J)]/T
 =O_{\rm row}(T^{-2}).
\]
No matrix inverse, global smallness proportional to volume, or critical tuning is assumed.

A single sign flip at x changes only its incident orthant edges, with total absolute change at most \(2B_*\). RCA9 therefore contributes \(O(T^{-2})\) to that log ratio. The difference between the effective pair energy and the target energy contributes at most twice its row discrepancy, also \(O(T^{-2})\). Writing the exact finite density ratio as \(e^{R_T}\) gives RCA13. Dividing the single-spin log ratio by two yields RCA14 with the stated half-log-odds convention and \(|a_{T,x}|\le\varepsilon_T\).

The bound is uniform in every complete conditioning sign and finite containing graph. It is a bound on local increments of \(R_T\), not on its full-volume oscillation or normalization. The target specification is still J≥0; the signed auxiliary array is never substituted as the attractive comparison system.

## 5. RCA15–RCA18: actual source drift and conditional noise

Multiplying the orthant mean expansion by the conditioning signs gives
\[
 E(\phi\mid S=\sigma)
 =[I+C_d(\widehat J_T)/T]\sigma+e_T(\sigma),
 \qquad \|e_T\|_\infty\le C/T^2.
\]
The off-diagonal factor is correct:
\(\sigma_x\sum_yK^\sigma_{xy}=\sum_y\widehat J_{xy}\sigma_y\).
Also \(C_d(\widehat J_T)-C_d(J)=(\widehat J_T-J)/2\). Thus
\[
 [I-C_d(J)/T][I+C_d(\widehat J_T)/T]-I
 =O_{\rm row}(T^{-2}).
\]
The bounded row norm of the filter preserves the \(O(T^{-2})\) remainder, proving RCA15.

For any real source w, including signed w,
\[
 M_\Psi=(\Theta_Tw)\cdot\phi.
\]
Conditioning on S turns this into a linear radius observable with coefficient vector
\(\operatorname{diag}(S)\Theta_Tw\). Its squared Euclidean norm is exactly
\(\|\Theta_Tw\|_2^2\), independently of S. The real-tilt variance bound RCA10 therefore applies even when some of these coefficients or tilt coordinates are negative. It yields the centered conditional MGF in RCA16.

Symmetry and the absolute row bound imply
\(\|\Theta_T\|_{2\to2}\le1+C/T\), so the noise proxy is \(CQ/T\). The drift bound uses \(W=\sum|w_x|\), with no support-size or containing-volume factor hidden in C.

For normalized centered noise \(\xi\) and conditional displacement \(\delta(S)\),
\[
 X_\Psi-X=\xi+\delta(S),\quad E(\xi\mid S)=0,\quad
 |\delta|\le a,\quad E(\xi^2\mid S)\le b.
\]
The cross term vanishes after conditioning, giving \(E(X_\Psi-X)^2\le a^2+b\), exactly RCA18. The fixed \(L^p\) bound follows from the centered conditional sub-Gaussian tail. Cancellation has removed the first deterministic drift, not the variance-order \(T^{-1}\) random radius fluctuation.

## 6. RCA19–RCA20: comparison of actual normalized laws

For an arbitrary real sign tilt \(\zeta\), the actual sign conditional field equals
\[
 \sum_yJ_{xy}\eta_y+\zeta_x+a_{T,x}(\eta).
\]
If a lower Ising configuration is below the sign configuration, positivity of J and \(|a|\le\varepsilon_T\) imply that the lower heat-bath probability at field \(\zeta-\varepsilon_T\) is no greater than the sign probability. The same comparison holds above at \(\zeta+\varepsilon_T\). No monotonicity of \(a_{T,x}\) in its argument is needed.

Updating the same site using the same uniform variable preserves the required orders. A stationary limit of finite-state Cesaro averages exists, and each strictly positive marginal heat-bath chain has its stated law as unique stationary distribution. At zero sign tilt this gives the four-process coupling with both S and the zero-field target spin configuration between the two Ising bounds.

For w≥0, the pointwise source discrepancy is at most the weighted plus-minus disagreement. Global spin reversal then gives
\[
 E|X-Y|\le
 \frac{E(M_{\sigma^+}-M_{\sigma^-})}{\sqrt V}=2\alpha.
\]
There is no assertion of small total variation of the full volume.

GHS is used only in the original Ising model at the positive field
\(\varepsilon_T\mathbf1+t w/\sqrt V\), \(t\ge0\). Integrating its actual variance bound gives the upper Ising MGF. The stochastic bracket transfers that bound to S for positive t; zero-field sign symmetry gives negative t. Conditional centering and RCA16 then give the continuous MGF bound. This proves all three statements in RCA20.

The sign tilt in RCA19 and the physical continuous tilt are different laws. A physical tilt by \(hM_\Psi\) is the linear continuous field \(h\Theta_Tw\), and its sign marginal generally contains the full conditional radial exponential integral. RCA does not identify it with a sign tilt \(\zeta=h w\). Its physical real-field responses are recovered from its own entire MGF below. This distinction is essential because \(\Theta_Tw\) can have negative coordinates even for w≥0.

## 7. RCA21: complex constants, responses and mixed sources

### Centered radius error

The first complex remainder can be independently bounded using the real-tilt variance inequality. Conditionally on S, let \(\xi\) have mean zero and real-tilt variance at most b. If \(K(s)=\log E(e^{s\xi}\mid S)\), then
\[
 |K'(s)|\le b|s|,\quad K''(s)\le b,\quad K(s)\le bs^2/2.
\]
Consequently
\[
 E(\xi^2e^{s\xi}\mid S)
 \le(b+b^2s^2)e^{bs^2/2}.
\]
Taylor's exact integral remainder and
\((1+x)e^{-x/2}\le2\), \(x\ge0\), therefore give, for \(|z|\le R\),
\[
 |E(e^{z\xi}\mid S)-1|
 \le\tfrac12R^2E(\xi^2e^{R|\xi|}\mid S)
 \le2R^2b\,e^{R^2b}.
\]
This verifies the stated constant without an assumed Gaussian law for the radius error. For b=0 the centered noise vanishes and the same conclusion is immediate.

The displacement of the conditional mean contributes at most \(Ra e^{Ra}\). Multiplication by the MGF envelope in RCA20 gives the first line of RCA21; its displayed prefactor is at least as large as the one needed for this conditional calculation.

### Sign-to-target error

On the actual four-process coupling put \(D_0=|X-Y|\) and \(U=|X|+|Y|\). The mean-value estimate and weighted Cauchy–Schwarz give
\[
 |L_X(z)-L_Y(z)|
 \le R(ED_0)^{1/2}
       (ED_0e^{2RU})^{1/2}
 \le R\sqrt{2\alpha}\,
       (Ee^{(2R+1)U})^{1/2}.
\]
Here \(D_0\le U\le e^U\). For q≥0, the real MGF bounds imply
\[
 Ee^{qU}\le
 [Ee^{2q|X|}\,Ee^{2q|Y|}]^{1/2}
 \le2e^{\alpha q+2vq^2}.
\]
Substituting \(q=2R+1\) gives exactly the second line of RCA21:
\[
 2R\sqrt\alpha\,
 e^{\alpha(2R+1)/2+v(2R+1)^2}.
\]
This calculation is valid without independence on the coupling. When \(\alpha=0\), the \(L^1\) bound already makes X=Y almost surely.

The exact conditional radii must be sampled on the S coordinate of that coupling. Doing so preserves both the actual continuous law and every Ising marginal. RCA explicitly performs this step.

### Consequences and limits of the complex assertion

For v≤1 and a,b,alpha≤1, both lines are bounded by
\[
 C(1+R^2)(a+b+\sqrt\alpha)e^{4R^2+5R+2}.
\]
The exponent follows by expanding \((2R+1)^2\); the radius terms have smaller exponents. Thus \(R_N^2=o(\log(1/e_N))\), with \(e_N\to0\), is indeed sufficient, including all polynomial prefactors.

Local uniform entire comparison gives all fixed moments by Cauchy's formula. For the actual real pressures, Cauchy is applied to the entire MGFs and their derivatives; division is performed only on the real axis, where global symmetry and Jensen give \(L(t)\ge1\). This pays pressure, magnetization, susceptibility and magnetic entropy. It neither differentiates a stochastic-order inequality nor assumes a zero-free complex disk for the logarithm.

For finitely many real sources, the specified common nonnegative envelope controls every weighted sign discrepancy. Splitting each real source into positive and negative parts and using the established RLC Hölder argument supplies the required exponential bounds; the variance proxy may acquire the fixed envelope/Hölder constants. RCA16 applies directly to their signed continuous coefficients. Multivariate Cauchy then gives all fixed mixed moments in the common normalization. No infinite-dimensional Schwartz tightness or full field construction follows from this finite-list statement.

## 8. RCA22–RCA23: original quantifiers and the square-root comparison

For induced finite H, the target uses only the retained original nearest-neighbor edges at \(\beta_c\), while the auxiliary diagonal remains \(6\beta_c\) at every site. The counterterm square is calculated on that finite H. These two boundary conventions are correctly distinguished.

For every sufficiently large real N, with \(n=\lceil N\rceil\), the fixed smooth positive source has
\[
 W_N,Q_N\asymp_f N^3,\qquad
 V_N\asymp_f N^3\chi_n.
\]
The finite target variance is at most \(V_N\) by adding nonnegative edges and vertices to the prescribed free-state limit. At a positive field the same finite-volume monotonicity bounds each target magnetization by \(m_c(\varepsilon_T)\). Consequently
\[
 a_N\le C_f\mathcal R_N/T_N^2,\quad
 b_N\le C_f/(T_N\chi_n),\quad
 \alpha_N\le C_f\mathcal R_Nm_c(C_{\beta_c}/T_N^2)
\]
with no H-dependent cost, exactly RCA23.

The choice \(T_n\ge n^4\), increasing and above the fixed finite-model threshold, with \(m_c(C/T_n^2)\le n^{-8}\), exists by qualitative continuity. Since \(\mathcal R_N\le C N^{3/2}\), every error tends to zero with \(T_N=T_{\lceil N\rceil}\). This works for all real N, not just a selected mesh subsequence. It asserts no polynomial upper bound on the necessary \(T_n\).

If \(S_N\to\infty\) is an old admissible RLC pinning strength, choosing a fixed c with \(C_{\beta_c}/c^2\le C_0\) and \(T_N=c\sqrt{S_N}\) gives
\[
 \mathcal R_N/T_N^2=c^{-2}\mathcal R_N/S_N,\qquad
 m_c(C_{\beta_c}/T_N^2)\le m_c(C_0/S_N).
\]
The new noise proxy tends to zero because \(S_N\to\infty\) and \(\chi_n\ge1\). This proves the square-root comparison for the explicitly altered action and field. It is not an improvement of the unmodified auxiliary family.

For a finite H these bounds compare the auxiliary law to the finite free Ising target in that H, with the infinite critical source variance used as a reference. They do not remove the critical boundary effect of an arbitrary sequence of minimally containing volumes. Section 8 of RCA pays return to the prescribed infinite critical free target by taking its thermodynamic limit first. No stronger finite-boundary claim is used in this review.

## 9. RCA24–RCA25: retained diagonal and the scalar source

With \(L_H=6I-A_H\) and \(d=6\beta_c\),
\[
 C_d(J)=\tfrac14I-\tfrac{\beta_c}{2}L_H.
\]
This proves RCA24 exactly, including boundary sites.

Put \(c_T=1-1/(4T)\). Expanding the conditional mean directly gives
\[
 c_T E(\phi\mid S)-S
 =-\frac{\beta_c}{2T}L_HS+O_\infty(T^{-2}).
\]
The \(O(T^{-1})\) difference between \(\widehat J_T\) and J contributes only at \(O(T^{-2})\) here. Pairing with the source and using symmetry of \(L_H\) yields
\[
 |E(M_{\rm sc}\mid S)-M_S|
 \le CW_N/T^2+\frac{\beta_c}{2T}\|L_Hw_N\|_1.
\]

The full lattice source is zero outside H. Therefore \(L_Hw_N\) is the restriction of \(L_{\rm lat}w_N\), even if H has an irregular boundary or holes where the source is zero. Each centered second difference is \(O_f(N^{-2})\), and only \(O_f(N^3)\) lattice sites in the enlarged support contribute. Thus \(\|L_Hw_N\|_1\le C_fN\). After division by \(\sqrt{V_N}\), the additional drift is
\(C_f/[T_N\sqrt{N\chi_n}]\), proving RCA25. The scalar conditional noise has coefficient vector \(c_Tw_N\) and the same stated order.

This additional term vanishes for any sequence above the fixed positive threshold; the full approximation still requires the other errors to vanish. Since \(c_{T_N}\to1\), comparison at \(z/c_{T_N}\) and uniform exponential moments return the raw continuous source on every fixed disk. For a growing disk, adding \(T_N^{-1}\) to the sufficient error pays the change of argument by Cauchy bounds. The original Ising source and its required pure-power normalization have not been changed.

## 10. Fixed T before the thermodynamic limit

### Local stabilization and tightness

For every fixed sufficiently large T, the finite \(\widehat J_{T,H}\) has a uniform finite range and absolute row bound. A fixed region and all paths of length at most two touching it eventually lie in an exhausting H. Consequently every interaction entering its finite-set conditional kernel stabilizes to the stated signed range-two infinite array. Exact principal-restriction consistency at every finite boundary is unnecessary and is not asserted.

Uniform conditional unfiltered means and the real-tilt variance bound give every fixed coordinate exponential moment of \(\phi\), uniformly in H. For example, conditioned on S the absolute conditional mean of \(\phi_x\) is bounded, and the centered coordinate has a uniform sub-Gaussian proxy. This argument uses neither an inverse of \(\Theta_T\) nor positivity of \(\widehat J_T\). Together with the finite spin coordinates it gives local tightness of the actual joint coupling.

### No atom at zero and actual sign identification

For the one-site conditional field
\[
 \ell_x=\sum_y(\widehat J_{T,H})_{xy}\phi_y,
\]
weighted Cauchy–Schwarz and the absolute row bound give
\(E|\ell_x|^2\le C_T\), without an independence or correlation-sign assumption.

On \(|\ell_x|\le L\), the conditional normalizing integral has a positive lower bound uniform in the field: one may integrate over \(1\le z\le2\). The small-ball numerator is at most a constant times \(\eta^{T+1}\). Outside this event, Markov's inequality costs \(C_T/L^2\). Thus
\[
 P_H(|\phi_x|<\eta)
 \le C_{T,L}\eta^{T+1}+C_T/L^2.
\]
For a weak limit this upper bound passes using the **open** interval \((-\eta,\eta)\) and Portmanteau. Sending \(\eta\downarrow0\), then \(L\uparrow\infty\), gives zero mass at \(\phi_x=0\).

This order is sufficient at each fixed T; no bound uniform as T diverges is needed in this part. The sign map is continuous off zero, so the coupled limiting spin S is still the actual sign of \(\phi\). It is not an independently chosen spin with merely matching marginals.

### DLR passage and the prescribed marginal

After local stabilization, a fixed finite conditional density has the same internal interaction and a linear field depending on finitely many exterior coordinates. On compact exterior sets the coercive quadratic estimate gives an integrable Gaussian majorant times the fixed polynomial weight. The normalizing integral is positive and continuous. Therefore its conditional expectation of every bounded continuous cylinder is a bounded continuous function of the relevant exterior coordinates.

The finite DLR identity consequently passes under local weak convergence against bounded continuous exterior cylinders. The usual monotone-class extension gives the measurable DLR identity for the explicit signed auxiliary interaction. This uses local stabilization, not any claimed ferromagnetic ordering or uniqueness for the continuous model.

The zero-field target spin marginal is the finite free Ising law on H and converges to the prescribed critical free state. Uniform exponential moments justify passing each fixed finite source transform and moment comparison to the joint limit. The field filter itself stabilizes on every fixed source support. In this order the reference variance is exactly the target variance, so v=1.

One may now select the sequence \(T_N\) and apply the already uniform source estimates. The conclusion concerns limits of these actual finite constructions. It does not prove uniqueness of the auxiliary Gibbs state or extend the comparison to every Gibbs measure for its signed interaction.

## 11. Class obstruction, attribution and final scope

The axial distance-two pair has \((J^2)_{xz}=\beta_c^2\) when its unique intermediate site is present. Its first effective coefficient is therefore \(\beta_c^2/(2T)\), and RCA inserts the negative compensation \(-\beta_c^2/(2T)\). A face diagonal counts its two actual common neighbors. These factors are consistent with the general unordered-pair calculation.

The inherited RE25–RE26 obstruction was checked directly in its stated class. An \(O(T^{-1})\) change of nearest-neighbor edges affects that generated coefficient only at order \(T^{-2}\), and bounded diagonal changes do not create a direct distance-two term. Flipping the distant spin changes full conditional log-odds by four times the pair coefficient. A nearest-neighbor specification gives the same conditional probability in the two environments, so it cannot approximate both through \(o(T^{-1})\). This is a conditional-specification obstruction, not an unconditional critical-amplitude lower bound.

The source and handoff accurately attribute the first uniform radial interaction and this obstruction to the existing RE theorem. The new construction leaves the nearest-neighbor-only class through a concrete signed range-two action. Coercivity pays its positive probability density; comparison with the original attractive target pays its source return. Neither restores ferromagnetic auxiliary couplings. No radial GHS, matching Lee–Yang, reflection positivity, Gaussian-start critical interpolation or auxiliary critical surface is imported.

**Final disposition: PASS.** All RCA1–RCA25, the scalar/raw-source consequences, the all-real and containing-volume quantifiers, and the thermodynamic-first passage are supported by the stated proofs and inherited interfaces. No correction was required. The original positive fourth amplitude, bounded normalized zero, quantitative magnetic crossover, fixed pure-power normalization, full real-mesh field and moment limit, OS/clustering, separated smoothness and Möbius covariance remain unpaid. Any zero-transfer application still needs its actual contour and a minimum-modulus margin for the displayed complex error.

This review was analytical. It did not run a new mathematical script or repeat a historical experiment. Its only authored repository artifact is this review note.

