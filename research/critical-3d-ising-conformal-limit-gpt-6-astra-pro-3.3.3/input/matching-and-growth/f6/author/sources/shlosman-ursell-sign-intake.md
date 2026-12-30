# Classical sixth-Ursell sign: primary-proof intake and scope

Unit: Ising 3.3.6. Date: 2026-10-09, Asia/Shanghai. Intake and algebraic reconstruction: energy contributor. **Complete nonparticipant review: PASS**, in [sixth-ursell-sign-independent-review.md](sixth-ursell-sign-independent-review.md). This is verification of a classical theorem, not a new sign theorem.

## 1. Acquisition status and the input actually adopted

The requested S. B. Shlosman paper, *Signs of the Ising model Ursell functions*, Comm. Math. Phys. **102** (1986), 679–686, has DOI [10.1007/BF01221652](https://doi.org/10.1007/BF01221652) and [Euclid identifier 1104114545](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-102/issue-4/Signs-of-the-Ising-model-Ursell-functions/cmp/1104114545.pdf). Its original publisher abstract states the alternating sign formula \((-1)^{k+1}U_{2k}\ge0\). **The original proof was not acquired or verified in this intake.** Euclid returned a security-check iframe; Springer returned a subscription preview; the ADS and Mathdoc alternatives did not yield the paper. The later Shlosman paper at [Math-Net dan8262](https://www.mathnet.ru/rus/dan8262), Dokl. AN SSSR **292** (1987), 1074–1077, was identified, but its PDF was not acquired. Neither inaccessible proof is used below.

A sufficient earlier primary proof was acquired instead:

> G. S. Sylvester, *Representations and inequalities for Ising model Ursell functions*, Comm. Math. Phys. **42** (1975), 209–220, DOI [10.1007/BF01608973](https://doi.org/10.1007/BF01608973).

The [author's public upload](https://www.researchgate.net/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions) supplies the [complete 12-page PDF](https://www.researchgate.net/profile/Garrett-Sylvester/publication/38328356_Representations_and_inequalities_for_Ising_model_Ursell_functions/links/55140fa40cf283ee0834a2ad/Representations-and-inequalities-for-Ising-model-Ursell-functions.pdf). The PDF was downloaded normally, without an account or access workaround. Its SHA256 is `3cc877d1aa35c785d55b68d43bc078dc4be9acc95f16e80ab80389c624fac1a8`; the local audit copy is `/workspace/scratch/5886dd6d978d/sylvester1975.pdf`.

Read scope: the model and cumulant definitions in §1; the complete replica-representation argument in §2; all of Theorem 3.1 and its proof in §3, including the strictness paragraph. Printed pp. 212–215 were also inspected as rendered PDF images to resolve OCR-damaged formulas. The theorem covers finite zero-field pair-interaction ferromagnets and orders 2, 4, 6. Its sixth-order conclusion follows from nonnegative Taylor coefficients of \(Z^3U_6\). No claim about monotonicity of the normalized cumulant \(U_4\) follows from this input. The proof through the non-strict sixth-order sign is reconstructed explicitly below; the strictness claim and the subsequent general-order Corollary 3.3 are not needed as inputs.

## 2. Exact convention and replica identity

Let V be finite, E a set of unordered distinct-vertex pairs, and

\[
\mu_J(\sigma)=Z(J)^{-1}
\exp\!\left(\sum_{xy\in E}J_{xy}\sigma_x\sigma_y\right),
\qquad J_{xy}\ge0.
\tag{SI1}
\]

Zero couplings and disconnected graphs are allowed. There is no external field or pinned spin. Absorb inverse temperature into J. Ursell functions are ordinary joint cumulants; their arguments are formal positions, so physical sites may repeat.

Take three independent copies \(\sigma^{(0)},\sigma^{(1)},\sigma^{(2)}\) of (SI1), set \(\omega=e^{i\pi/3}\), and define

\[
t_x^\alpha=\sum_{r=0}^2\omega^{\alpha r}\sigma_x^{(r)},
\qquad \alpha\in\{1,3,5\}.
\tag{SI2}
\]

The simultaneous transformation of the three complete configurations

\[
(\sigma^{(0)},\sigma^{(1)},\sigma^{(2)})
\longmapsto(-\sigma^{(2)},\sigma^{(0)},\sigma^{(1)})
\tag{SI3}
\]

preserves their law and multiplies \(t_x^\alpha\) by \(\omega^\alpha\). Thus the expectation of any product of k variables \(t^1\), with \(1\le k\le5\), vanishes. Cumulant multilinearity and independence of the replicas give, for every six-position tuple \(x_1,\ldots,x_6\),

\[
\begin{aligned}
\operatorname{cum}(t_{x_1}^1,\ldots,t_{x_6}^1)
 &=\sum_{r=0}^2\omega^{6r}
 U_6(\sigma_{x_1},\ldots,\sigma_{x_6})\\
 &=3U_6(\sigma_{x_1},\ldots,\sigma_{x_6}),\\
U_6(\sigma_{x_1},\ldots,\sigma_{x_6})
 &=\frac13 E_{\mu_J^{\otimes3}}\prod_{a=1}^6t_{x_a}^1.
\end{aligned}
\tag{SI4}
\]

For the second equality in the final line, every nontrivial partition contains only blocks of size below six, whose product expectations vanish by (SI3). This also explains the factor \(1/3\) in Sylvester's (2.5), specialized to n=6.

Orthogonality of the three odd Fourier modes gives

\[
\sum_{r=0}^2\sigma_x^{(r)}\sigma_y^{(r)}
=\frac13\sum_{\alpha\in\{1,3,5\}}t_x^\alpha t_y^{6-\alpha}.
\tag{SI5}
\]

Let \(\operatorname{Tr}\) mean the unweighted sum over all \(2^{3|V|}\) replica configurations. Equations (SI4)–(SI5) yield the exact entire-function identity

\[
Z(J)^3 U_6(\sigma_{x_1},\ldots,\sigma_{x_6})
=\frac13\operatorname{Tr}\!\left[
 \prod_{a=1}^6t_{x_a}^1
 \exp\!\left(\frac13\sum_{xy\in E}J_{xy}
 \sum_{\alpha\in\{1,3,5\}}t_x^\alpha t_y^{6-\alpha}\right)
\right].
\tag{SI6}
\]

The three replicas here are only an algebraic device for a single-spin cumulant. They do not replace or enlarge the original two-replica source law of the unit.

## 3. Complete local sign check and coefficient positivity

For one site's replica values \((a,b,c)\in\{-1,1\}^3\),

\[
t^1=a+\omega b+\omega^2c,
\qquad t^3=a-b+c,
\qquad t^5=\overline{t^1}.
\tag{SI7}
\]

The following four rows and their simultaneous negatives are all eight states:

| \((a,b,c)\) | \(t^1\) | \(t^3\) | \((t^1)^6\) | \((t^1)^3t^3\) |
|---|---:|---:|---:|---:|
| \((1,1,1)\) | \(2\omega\) | 1 | 64 | −8 |
| \((1,1,-1)\) | 2 | −1 | 64 | −8 |
| \((1,-1,1)\) | 0 | 3 | 0 | 0 |
| \((1,-1,-1)\) | \(2\overline\omega\) | 1 | 64 | −8 |

The last two columns are invariant under simultaneous negation. In particular the second inequality below has the **nonpositive** sign, as visually verified in the original p. 214:

\[
(t^1)^6\ge0,\qquad (t^1)^3t^3\le0.
\tag{SI8}
\]

For a monomial \((t^1)^p(t^3)^q(t^5)^r\), its local uniform trace is zero unless

\[
p+3q+5r\equiv0\pmod6.
\tag{SI9}
\]

Indeed the local version of (SI3) is a permutation of the eight uniform states. Under (SI9), remove pairs \(t^1t^5=|t^1|^2\ge0\) and pairs \((t^3)^2\ge0\). The remainder contains at most one \(t^3\) and only one of \(t^1,t^5\). With no \(t^3\), the remaining exponent is a multiple of six. With one \(t^3\), it is three modulo six. Equation (SI8), or its conjugate, then proves the pointwise real inequality

\[
(-1)^q(t^1)^p(t^3)^q(t^5)^r\ge0
\quad\hbox{whenever (SI9) holds}.
\tag{SI10}
\]

Now differentiate (SI6) at J=0 in an arbitrary list of edges \(e_1,\ldots,e_m\), repetitions allowed. Write \(e_b=(y_b,z_b)\) with any fixed orientation. The derivative is

\[
3^{-m-1}\sum_{\alpha_1,\ldots,\alpha_m\in\{1,3,5\}}
\operatorname{Tr}\!\left[
\prod_{a=1}^6t_{x_a}^1
\prod_{b=1}^m t_{y_b}^{\alpha_b}t_{z_b}^{6-\alpha_b}
\right].
\tag{SI11}
\]

Each summand factors into local uniform traces. If any site violates (SI9), the summand vanishes. Otherwise its sign is the product of the signs in (SI10). The six argument factors have charge 1; an edge contributes charge 3 twice or not at all. Thus the total number of charge-3 factors is even, and every summand of (SI11) is nonnegative.

The trace in (SI6) is a finite sum of exponentials. Its Taylor expansion is absolutely convergent for every finite J. Consequently all coefficients of \(Z^3U_6\) at J=0 are nonnegative, and, because \(Z(J)>0\) at real J,

\[
\boxed{\quad
U_6(\sigma_{x_1},\ldots,\sigma_{x_6})\ge0
\quad\text{for every finite (SI1) and every six-position tuple.}\quad}
\tag{SI12}
\]

This checks the non-strict n=6 part of Sylvester's Theorem 3.1 through its full coefficient argument. No coupling monotonicity theorem for the normalized cumulant has been invoked.

## 4. Repeated labels, smearing, and the prescribed critical limit

Nothing in (SI2)–(SI11) requires distinct physical arguments. When several \(x_a\) coincide, the local monomial simply contains several charge-1 factors. Multilinearity uses formal positions, the rotation identity is unchanged, and the total charge-3 count remains even. Thus (SI12) already includes every repeated-label pattern. There is no removal of even multiplicities and no identification of a six-position cumulant with a lower-order cumulant. No clone construction or infinite-coupling limit is necessary.

For \(X=\sum_x w_x\sigma_x\) with finite nonnegative weights,

\[
U_6(X,X,\sigma_i,\sigma_j,\sigma_k,\sigma_l)
=\sum_{x,y}w_xw_y
U_6(\sigma_x,\sigma_y,\sigma_i,\sigma_j,\sigma_k,\sigma_l)
\ge0.
\tag{SI13}
\]

The same reasoning permits separate nonnegative finite smearing in any of the six positions. Signed smearing is not included.

For the actual critical free state on \(\mathbb Z^3\), first fix all six sites and pass from finite zero-field free boxes. Every joint cumulant is a finite polynomial in bounded spin moments, so local weak convergence passes (SI12). Fixed finite smearing then passes (SI13). For a fixed \(w\ge0\) in \(\ell^1\), source truncations converge uniformly since \(|\sigma_x|=1\). Their moments and six-position cumulants converge; hence (SI13) holds for the bounded source \(X\). The same passage works with six fixed summable nonnegative sources. These are fixed-source statements, with no assertion about a scale-dependent remainder, an arbitrary infinite Gibbs state, or a nonzero-field posterior.

## 5. Interface to the thermal decomposition and remaining gap

The verified input is exactly S6, equation (TD12), in [the thermal decomposition](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/source-cumulant-thermal-decomposition.md). The original normalization \(C=\langle X^2\rangle\), the original allocation law, and the observation admissibility \(M\preceq I\) are untouched. Combining S6 with that manuscript's separately reviewed algebra gives its entrywise negative-part bound

\[
\boxed{\quad \|L_-\|_{\rm HS}^2\le2304A.\quad}
\tag{SI14}
\]

Precisely, its \(L=P+R\), \(P\ge0\), \(-R\le2S\), and \(\|S\|_{\rm HS}\le24\sqrt A\) give \(L_-\le2S\). This paragraph identifies the dependency being repaired; it is not an additional independent-review vote on the whole thermal manuscript. Its finite-window/fixed-\(\ell^1\) critical passage remains as stated there.

The additional statement M4, \(D_XU_4\le0\), is **not** established by this intake. Accordingly neither the full bound \(\|L\|_{\rm HS}^2\le2304A\) nor \(V_m''''(0)\le2496A\) is restored unconditionally here. The nonnegative coefficients of \(Z^3U_6\) do not provide normalized fourth-cumulant monotonicity.

The CJN auxiliary-lemma obstruction is not rechecked in this task. Its scope is a failure of Proposition 2, equation (43), in the cited proof, not a counterexample to the main monotonicity theorem. The [unit's source audit](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/source-cumulant-thermal-decomposition-review.md) and [independent obstruction review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/cjn-proposition2-independent-review.md) preserve the actual certificate and the subsequently identified prior source. None of that restricted lemma is used in (SI1)–(SI13).

## 6. Evidence classification and review handoff

| Item | Status |
|---|---|
| Shlosman 1986 full alternating-sign theorem | Original abstract inspected; original proof unavailable here; not the proof adopted |
| Shlosman 1987 alternate paper | Primary bibliographic record inspected; PDF unavailable; not adopted |
| Sylvester 1975 Theorem 3.1, non-strict sixth-order assertion | Complete relevant primary proof read, equations visually checked, and (SI1)–(SI12) independently reconstructed |
| Repeated positions | Directly retained in the reconstructed proof, not assumed from a distinct-site quotation |
| Nonnegative smearing and fixed critical/free-state passage | Explicit finite-sum and bounded-limit arguments in §4 |
| Thermal negative-part estimate | S6 premise supplied; use the thermal manuscript's own full review for its tensor algebra |
| Thermal M4 and full initial tensor bound | Still unadopted/conditional |

This intake was developed by the energy contributor. The query contributor completed the full nonparticipant primary-proof and intake [review](sixth-ursell-sign-independent-review.md), with PASS on SI1–13 and the expressly limited SI14 dependency statement; the reviewer had not seen the reconstruction before independently reading Sylvester. The review discloses the reviewer's development role in the separate thermal manuscript and does not count another independent-review vote on that manuscript. No numerical scan or model enumeration was used: the eight-state local calculation in §3 is exact and exhaustive.

The initial mathematical freeze was `6810afe2ad6e1f1ac986c524386c76f5afe0b48f543eab8d44fbaaeb5207e1fc`. A single §1 terminology clarification, replacing “unnormalized” by the intended normalized-cumulant wording, produced the reviewed mathematical freeze `6b9fd40748bf6daca74c27bc4c87758bcbd0563ee3e7a5fa579c3d0efc203ef7`. SI1–14 and every mathematical argument remained unchanged. The subsequent changes are solely the header and this review-status metadata.
