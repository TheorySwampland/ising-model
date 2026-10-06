# Independent review of complete surplus-source separation

Research date: 2026-10-06. Reviewer: batch-14 source branch, independent of the radial author. The complete manuscript `batch14-radial-complete-source-separation.md` was read at 27442 bytes, SHA-256 `52f35479e684217b5fdd5e2bfe284c6adb93c7c798091df56dd97b8cffb721f3`, Git blob `88943b1c8af6720db554adff6dc7441f037b48b7`. All sections, equations (CS1)–(CS38), and scope statements are included in this review. The author manuscript and all preexisting own or peer files remain unchanged.

## Verdict

The complete all-order close-pair estimate, the sharper isolation estimate for the actual selected surplus occurrence, their weighted source changes, endpoint and adaptive scales, and their normalized full-record and radial-integrand consequences pass independent analytical reconstruction at the stated version. No correction to that manuscript was found. The conditional continuum-collision consequence correctly retains both extra assumptions and asserts only subsequential source-cloud geometry.

The new distinction between the total coefficient `K_m` and the actual selected-index coefficient `K_{m,I}` is necessary and correctly used. For all pairs, a removable covariance decoration retains surplus elsewhere and produces the `z²χ_R/χ_N` term without a Binder denominator. If the close pair contains the actual selected occurrence, this term disappears. Neither result selects a uniformly distributed replacement label or makes the two biased current colors independent.

This review accepts a new source-geometric truncation theorem and an absolutely summable change to the radial integrand. It does not establish a sign or convergent signed primitive on the remaining separated configurations. Fixed pure-power normalization, a positive limiting Binder defect, full joint field convergence and conformal covariance remain open.

## 1. Complete-record normalization and the two coefficients

At fixed finite graph and nonnegative source `f`, the even ordered-list ensemble gives `P=(p_1,…,p_m)` mass

\[
\frac{z^m\prod_i f(p_i)g_{A(P)}}{m!M_f(z)},
\quad A(P)=\mathop\triangle_i\{p_i\},
\]

then samples `μ_∅⊗μ_{A(P)}`. The list itself is not reduced modulo two. The current boundary component condition makes every marked component carry an even number of occurrences, including repeated occurrences at a site. Thus `c_i−2≥0`.

For the surplus-selected full record, counting measure in the selected index gives raw mass

\[
\frac{z^m}{m!W_f(z)}\prod_i f(p_i)\,
g_{A(P)}(c_I-2)\,
d(\mu_\varnothing\otimes\mu_{A(P)}),
\]

where

\[
W_f(z)=M_f(z)D_f(z),\qquad
D_f(z)=z^2v_f-zM_f'(z)/M_f(z),\qquad
v_f=\langle(f\cdot\sigma)^2\rangle.
\]

The scalar `M_f` and surplus expectation `D_f` both belong to this original denominator. Integrating currents and either retaining or summing the selected index gives, respectively,

\[
K_{m,i}(P)=g_{A(P)}E(c_i-2),
\qquad K_m(P)=\sum_iK_{m,i}(P).
\]

For the list-only `L_R`, the coefficient in its numerator is `K_m`. For `L_R^I`, it is `K_{m,I}` and the selected index must remain in the summation. Both vanish in the two-label sector; a fourfold repeated label still has total surplus eight, so it is not removed as a parity-empty list.

The ordinary switching identity gives

\[
g_A P(p_i\leftrightarrow p_j)
=G(p_i,p_j)g_{A\triangle\{p_i\}\triangle\{p_j\}}
\quad(i\ne j).
\]

For equal sites this is the identity `g_A=g_A`, with the self-connection automatic. Summing its connection indicators over the other indices gives `c_i−1`. Therefore (CS7), and the individual version in Section 8, have exactly the stated subtraction by `m g_P` or `g_P`. No factor of two or extra current partition appears.

## 2. The one-mark and covariance inequalities cover repeated sites

For an odd remaining occurrence list `C`, the component of a distinguished occurrence `u` has another occurrence. Its connection indicators therefore sum to at least one. Switching each of these possible partners proves

\[
g_{(u,C)}\le\sum_{j\in C}G(u,p_j)g_{C\setminus\{j\}}.
\]

Indices, rather than occupied sites, are selected. If another occurrence is at `u`, its own summand equals the moment on the left and already proves the inequality. This agrees with the current component argument and avoids any distinct-site premise.

For an even list `C`, first pair `x` in `(x,y,C)` and separate its possible partner `y`. Pair `y` in each remaining term. The result is

\[
g_{(x,y,C)}-G(x,y)g_C
\le\sum_{a\ne b\in C}G(x,p_a)G(y,p_b)g_{C\setminus\{a,b\}}.
\]

Its lower bound zero follows from GKS applied to the two even spin products. Repeated sites or overlapping products do not alter the GKS statement. In particular `x=y` makes the covariance zero. These two inequalities prove (CS8)–(CS9) on exactly the required finite-graph domain.

## 3. The total-surplus deletion identity

Write `P=(x,y,B)` with `|B|=r=m−2`. In `K_m`, split the ordered pair sum into the two orientations of `(x,y)`, the pairs joining one of these marks to a remaining index, and the pairs entirely in `B`. Subtract `G(x,y)K_r(B)`.

The first and subtraction terms containing `G(x,y)g_B` have coefficient `2+r=m`. Consequently the result contains

\[
-m\,[g_{(x,y,B)}-G(x,y)g_B],
\]

exactly as in (CS10). This sign is negative and can be discarded by GKS. The two crossing sums each carry factor two from their orientation. Applying the one-mark inequality to their other distinguished mark gives two copies of the same ordered double sum, after exchanging dummy indices. Their total coefficient is four. In the remaining covariance sum, applying (CS9) selects two new indices outside the first ordered pair, so all four selected indices are distinct. This gives precisely

\[
\begin{aligned}
K_m(x,y,B)\le{}&G(x,y)K_r(B)
+4\sum_{a\ne b\in B}G(x,p_a)G(y,p_b)g_{B\setminus\{a,b\}}\\
&+\sum_{a,b,c,d\in B\ {\rm distinct}}
G(p_a,p_b)G(x,p_c)G(y,p_d)
g_{B\setminus\{a,b,c,d\}}.
\end{aligned}
\]

The statement is entirely about positive coefficients. It has not estimated `K_r` by `r²g_B`. Keeping this coefficient supplies the subsequent normalization cancellation.

At `m=4`, the first and final terms vanish. The remaining total-surplus coefficient is four times the two crossed products. This is consistent with `K_4=4(-κ_4)` and with the earlier four-label crossed-pair estimate. The manuscript correctly credits that endpoint mechanism as prior work.

## 4. Taylor factorials and the surviving variance

For the symmetric near kernel `b`, summing its ordered pairs selects `m(m−1)` choices in a permutation-symmetric full list. Thus the remaining list has factorial `1/r!`, with `r=m−2`, while the selected pair contributes `z²f_xf_yb(x,y)`.

The first deletion term sums to `G(x,y)W_f(z)`. The zero and two-order coefficients of `W_f` vanish, so extending the even `r`-sum to zero changes nothing. The ordered double selection in the second term gives

\[
\frac{r(r-1)}{r!}=\frac1{(r-2)!},
\quad z^2\ell_x\ell_yM_f(z),
\quad \ell=Gf.
\]

The ordered quadruple selection gives `1/(r−4)!` and

\[
z^4\Bigl(\sum_{a,b}f_af_bG(a,b)\Bigr)\ell_x\ell_yM_f(z)
=z^4v_f\ell_x\ell_yM_f(z).
\]

The covariance factor is the actual `v_f`; it does not equal one after widening the source. Combining all three terms gives the reviewed identity bound

\[
W_f E_{\mathcal R_{f,z}}L_b
\le z^2A_b(f)W_f
+z^4(4+z^2v_f)M_f C_b(f).
\]

Dividing by `W_f=M_fD_f` yields (CS16). The term `z²A_b(f)` has no `B_f^{-1}`. It is valid because the numerator contains the actual smaller-list surplus, not because a covariance decoration is probabilistically independent of the other marks.

## 5. Why the actual selected occurrence has the sharper estimate

With the selected index fixed at `x`, ordinary switching gives

\[
K_{m,1}(x,y,B)
=G(x,y)g_B+\sum_{a\in B}G(x,p_a)g_{(y,B\setminus\{a\})}
-g_{(x,y,B)}.
\]

The first and final terms sum to a nonpositive quantity by GKS. Pair `y` in the remaining sum to obtain the single ordered-double bound (CS33), with coefficient one. There is no `G(x,y)K_r(B)` term because the removed occurrence `x` is the one whose surplus is being measured.

The numerator for `L_b^I` sums

\[
\sum_i K_{m,i}(P)\sum_{j\ne i}b(p_i,p_j).
\]

Selecting these two ordered indices contributes the same `m(m−1)/m!`. The remaining two selected indices in (CS33) give `z²ℓ_xℓ_yM_f`. Consequently

\[
W_f E_{\mathcal R_{f,z}}L_b^I
\le z^4M_f C_b(f),
\quad
E_{\mathcal R_{f,z}}L_b^I\le z^4C_b(f)/D_f.
\]

This independently verifies the loss of both the covariance-decoration term and its factor `z²χ_R/χ_N`. It uses the original biased selected index. A new uniformly chosen occurrence would have a different coefficient and could not be substituted in this proof.

## 6. Gaussian estimates and the complete exponential weight

For `u=b_Nw_{cN}` with `c=1` or `sqrt(2)`, completing the square gives `sum_x u_xu_{x+d}≤Cb_N²N³`. The already retained same-state variance comparison `V_N≍N³χ_N` yields `A_R(u)≤Cχ_R/χ_N`.

The covariance has a nonnegative spectral measure, and the Fourier series of the lattice Gaussian is strictly positive. Thus the absolute Fourier integral for `Gw_{cN}` is bounded by its value at the origin. Gaussian shells and the fixed all-ratio susceptibility comparison bound that value by `Cχ_N`. Hence

\[
0\le\mu_u(x)=u_x(Gu)_x\le CN^{-3},
\qquad \sum_x\mu_u(x)=v_u\le C.
\]

Taking a near ball of `O((1+R)³)` sites around each `x` proves `C_R(u)≤C(1+R)³/N³`. This also covers `R=0`, so repeated labels are controlled rather than omitted.

The full-list exponential factor changes the source exactly:

\[
f_N(x)e^{|x|^2/(4N^2)}=g_N(x)=b_Nw_{\sqrt2N}(x),
\quad s=e^\theta z.
\]

The complete current-and-index coefficient does not depend on `f`. Thus the weighted expectation equals its unnormalized numerator at `(g_N,s)` divided by the original `W_{f_N}(z)`. The common amplitude `b_N` is preserved. The full-list tail proof gives `v_g≤D²` and `B_g≤D⁴B_N`, using one positive Gaussian convolution, covariance norm contraction, and the positive-source fourth-root inequality.

The scalar product estimates with each source's own variance yield

\[
W_g(s)\le e^{v_gs^2/2}s^4B_g/6,
\quad
W_f(z)\ge z^4B_N/[6(1+z^2/2)].
\]

Therefore `W_g(e^θz)/W_f(z)≤C_{Z,θ}`, uniformly as `z↓0`. The first term in the total-pair estimate costs `C_{Z,θ}z²χ_R/χ_N`, and the second costs `C_{Z,θ}(1+R)³/(N³B_N)`. The selected-index bound has only the latter term. The factors `e^{4θ}`, the true widened variance and the original Binder denominator are all accounted for. At zero tilt only the positive quartic coefficient survives, so the decoration term disappears as stated.

## 7. Infinite-state construction and summation order

All deletion inequalities first hold on finite connected zero-field ferromagnetic graphs. Their coefficients are finite spin expressions, so they pass to the prescribed critical free state at each fixed finite list. Their identification with current coefficients uses the existing fixed-source critical-current construction and finite marked components; no new uniform-in-order current theorem is asserted.

At fixed real `N,z`, truncate the Gaussian source while leaving `b_N` unchanged. The unnormalized positive sums for `W_f`, and for the weighted close-pair numerator, increase with the cutoff. Their scalar expressions converge by `ℓ¹` convergence of the bounded spin sum and its MGF derivatives. The covariance sums converge by Tonelli. Thus the finite upper bounds establish integrability of the full count observable rather than assuming the needed uniform integrability in advance. The source cutoff and critical-volume construction precede all growing radii and small-tilt limits.

Strict positivity of `W_f(z)` follows already from the fourfold repeated-site terms for any nonzero positive source. No division is made by a possibly zero Binder quantity at finite native scale. The actual source is Gaussian and summable at each fixed width, so all conditions of this passage are met.

## 8. Power, logarithmic, and adaptive radii

The proof uses the native lower growth bounds only in the following explicit form for sufficiently large real `N`:

\[
\chi_N\ge N^{4/3},\qquad
B_N^{-1}\le N^{3/4}\log(2+N),
\]

with harmless constants. These follow from the stated strict ratios, without assigning them a rate. Since `χ_R≤C(1+R)²`, the full-pair weighted event at `R=N^α` is bounded by

\[
C_{Z,\theta,\alpha}
[N^{2\alpha-4/3}+N^{3\alpha-9/4}\log(2+N)].
\]

Both terms are logarithmically integrable for `α<2/3`. At `α=2/3`, the first term tends to zero by the strict susceptibility ratio, while its logarithmic integral is unproved; the second has negative power `−1/4`. This verifies the manuscript's distinction between endpoint vanishing and integrability.

At `R=N^{2/3}/log(2+N)^γ`, the first integrand is at most `C log(2+N)^{-2γ}`. It is logarithmically integrable exactly under the stated sufficient condition `γ>1/2`; the second retains the negative power `N^{-1/4}`. For the full-pair adaptive radius

\[
R_N=\min\{\sqrt{\chi_N}/\log(2+N)^\gamma,
\ N B_N^{1/3}/\log(2+N)^\delta\},
\]

the two terms are bounded by `C log^{-2γ}` and `C log^{-3δ}`. Both entries in the minimum diverge by the native lower bounds, even with the displayed logarithms, and `R_N/N→0` follows from `χ_N≤CN²` or `B_N≤2`. Thus the adaptive radius really is mesoscopic. No monotonicity or derivative of that radius is needed.

For the selected occurrence, only the second original term remains. Its power range is `α<3/4`; the displayed logarithmic endpoint has majorant `C log(2+N)^{1−3γ}`, hence sufficient condition `γ>2/3`. The adaptive selected radius `NB_N^{1/3}/log(2+N)^δ` has majorant `C log^{-3δ}` and diverges while remaining below `N`. The difference between these ranges and the all-pair range is justified by the distinct coefficients proved above.

## 9. Conditioning, full records, and the radial replacement

Let `E` be the bad event, `p=P(E)`, and `Q=P(·|E^c)`. On `E`, `P−Q` is positive; on `E^c`, it is negative with magnitude `p/(1−p)` times the original measure. Therefore for any nonnegative record weight `H`,

\[
\int H|dP-dQ|=E_P[H;E]+\frac{p}{1-p}E_P[H;E^c].
\]

This is a variation-measure norm, not the convention `TV=(1/2)∫|dP−dQ|`. The manuscript uses the formula correctly. Its weighted bad-event bound tends to zero in every claimed integrable regime, so `p≤1/2` eventually, uniformly over the specified positive tilts. The old joint cloud-and-order exponential estimate bounds `EH` uniformly. Since `H≥1`, the two terms have the same integrable majorant.

All labels, both complete currents and the selected index remain in this conditional probability. A bounded current-record observable, even one depending on all current edges, is controlled by the variation formula. Fixed polynomials in the cloud radius and source order are bounded by a constant times the permitted exponential weight. No conditional independence or local-current approximation is inserted.

For completeness, the bound `0≤k_N≤3` follows directly from the retained Gaussian variance formulas. Real-space Gaussian coefficients increase with `N`, so `V_N` increases. Its positive Fourier representation makes `V_N/N^6` a Laplace transform of a positive measure in `N²`, hence decreasing. Therefore `0≤(1/2)∂_{log N}log V_N≤3`.

The native radial flow is the exact prior identity

\[
\partial_{\log N}\log M_N(z)
=-D_f(z)[E_{\mathcal R_{N,z}}q_N(p_I)-k_N].
\]

The weighted record comparison controls the difference of the two radial expectations. Multiplying by `D_f(z)≤z⁴B_N/6` yields precisely an integrable error, with the sharper displayed bound

\[
C_Zz^4[B_Nz^2\chi_{N^\alpha}/\chi_N+N^{3\alpha-3}].
\]

This is an integrand replacement, and the proof does not differentiate the moving conditioning event. The same argument applies to the logarithmic and adaptive radii, and to the larger selected-occurrence radii. It supplies no sign for the remaining centered expectation.

## 10. Conditional Gaussian regular variation and absence of collisions

This paragraph of the manuscript assumes both `V_{λN}/V_N→λ^{3+a}` for every fixed `λ>0`, with `a>0`, and an eventual positive lower bound `B_N≥b_*`. Neither is a conclusion of the separation theorem.

Exact square completion and uniform all-index Poisson summation give

\[
V_N=\pi^{3/2}N^3H_N[1+O(e^{-cN^2})],
\quad H_N=\sum_xG(x)e^{-|x|^2/(4N^2)}.
\]

Thus `H_{εN}/H_N→ε^a`. The same-state shell comparison `H_N≍χ_N` has constants independent of scale, so it gives only the required

\[
\limsup_{N\to\infty}\chi_{\varepsilon N}/\chi_N\le C\varepsilon^a.
\]

An exact box-susceptibility ratio limit is neither needed nor asserted. Applying the weighted close-pair bound then gives `C_{Z,θ}(Z²ε^a+ε³/b_*)`, which tends to zero as `ε↓0`.

The joint exponential order/cloud bound makes the projected ordered cloud tight on the countable disjoint union of finite-dimensional spaces. Given a finite order cutoff, the spatial exponential bound puts all marks in a compact ball with high probability; the order cutoff itself has uniformly small tail. On this topology the event of some pair distance strictly less than `ε` is open. Portmanteau bounds its probability under a subsequential limit by the liminf of its approximating probabilities, which is at most the stated limsup bound for the closed-radius event. Decreasing `ε` to zero excludes coincident positions. This concerns the projected cloud only and makes no assertion about rescaling complete currents or uniqueness of any cloud limit.

## 11. Independent reading and source boundaries

The following own-unit inputs were freshly read completely for this review or already completely read earlier in this same source branch: `even-taylor-surplus-radial-flow.md`, `full-source-gaussian-center.md`, `full-list-gaussian-tail.md`, `uniform-four-label-endpoint.md`, `weighted-radial-moment-growth.md`, `review-susceptibility-growth-adoption.md`, and `review-concurrent-path-and-spectral-batch9.md`. Their full proofs were compared with the exact hypotheses used here. The selected sections of `positive-tilt-source-multiplicity.md`, lines 358–462, and `positive-tilt-radial-response.md`, lines 30–180, were read for the Gaussian normalization and convolution; `gaussian-radius-memory.md`, lines 1–200 including the whole Section 2, was read for square completion, all-index Poisson terms, and the spectral representation. These are section readings, not full reread claims for those longer files.

The complete author input manifest was read. The relevant file bytes were independently checked against the unchanged own-unit baseline at commit `9996b6f663059cc14f1e9d1d6adf0dee2839449c`, whose own content is the batch-13 state `838bf2522e1695c77efdb9f81b54dd37334822e6`. Exact SHA-256, Git blobs, byte lengths and scopes are in this review's companion JSON.

The strict radial-growth proof derives its Binder lower rate from the earlier native-capacity theorem and its already audited prescribed-state input. That older capacity theorem and the external critical-current existence theorem were not freshly reaudited in their entirety for this review. The manuscript does not claim otherwise. The new all-order combinatorics, source normalization, weighted bounds and large-scale implications were independently proved above; no claimed numerical checker or scaling experiment was used as evidence.

## 12. A further integrand-only deduction for the companion manuscript

The reviewer also derived a useful consequence from the accepted selected-occurrence bound, and communicated it to the root investigator and radial author. It is not an alteration of the reviewed manuscript or an extension of its normalized-conditioning claim.

Let `E_d={L_d^I>0}` and `a_N=q_N(p_I)−k_N`. Since `|a_N|≤Q_N+3≤C e^{Q_N/4}`, the selected-occurrence estimate gives

\[
E_{\mathcal R_{N,z}}[|a_N|;E_d]
\le C_Z(1+d)^3/(N^3B_N).
\]

Multiplication by the actual radial prefactor cancels the Binder denominator:

\[
\boxed{
\left|D_f(z)E_{\mathcal R_{N,z}}[a_N;E_d]\right|
\le C_Zz^4(1+d)^3/N^3.
}
\]

Root supplied an even more direct proof, which was independently checked: multiply (CS35) by `D_f=W_f/M_f` before applying any Binder estimate. The exact original `W_f` then cancels and gives

\[
D_f(z)E_{\mathcal R_{N,z}}
\left[e^{\theta m+Q_N/4}L_d^I\right]
\le e^{4\theta}z^4\frac{M_g(e^\theta z)}{M_f(z)}C_d(g)
\le C_{Z,\theta}z^4(1+d)^3/N^3.
\]

This version requires neither a lower nor an upper estimate for `B_N`; `M_f≥1`, the widened-source Gaussian MGF upper bound, and the already proved `C_d(g)` estimate suffice.

Consequently the discarded signed part of the radial integrand has a finite logarithmic absolute integral for every `d=N^α` with `α<1`, or `d=N/log(2+N)^γ` with `γ>1/3`. This is a far **subprobability** truncation with the original `W_f` normalizer. It needs no claim that `P(E_d)→0`, and no division by the far-event probability. The normalized record-conditioning ranges in the reviewed manuscript therefore remain exactly as stated. The radial author independently confirmed the original deduction, and root is incorporating the raw-normalizer proof with the new local-density application in a separate companion manuscript.

Formatting revision after the root's complete read: replaced an unintended carriage-return byte in the ordered-quadruple distinctness annotation by the intended literal backslash. The mathematical statement and frozen radial author file are unchanged.
