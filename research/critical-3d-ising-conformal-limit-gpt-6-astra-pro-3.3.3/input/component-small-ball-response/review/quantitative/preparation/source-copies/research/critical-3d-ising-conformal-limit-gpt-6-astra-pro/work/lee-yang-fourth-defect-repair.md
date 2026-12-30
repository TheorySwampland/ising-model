# An all-order fourth-defect repair from Lee--Yang factorization

Research date: 2026-10-06. The exact endpoint-tightness checker exposed a failure of the all-order formula imported literally from ADC, arXiv:1912.07973v4, (6.44), with an actual lower Ising moment on its right. This note records the precise obstruction and supplies the all-order source bound needed here without that formula. The separated four-current proof in `bubble-marginal-endpoint-gaussianity.md`, Sections 2--6, is unaffected; its subsequent all-moment deduction uses the replacement below.

The scope of the correction is important: this is a countercheck to using the displayed expression as an arbitrary-finite-graph, repeated-label inequality. It is not a counterexample to ADC's four-dimensional Gaussian limit theorem. No conclusion is drawn about an uninspected version or erratum. The ordinary Lee--Yang theorem and Gaussian/Wick domination are distinct valid inputs, reconstructed in the forms needed below.

[Source record](../../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/endpoint-tightness-gaussian-alternative.json) | [Exact checks](../../../../../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_endpoint_tightness_gaussian.py)

## 1. A literal formula that cannot be the required all-order bound

Write S_A=E product_(i in A) sigma_(x_i), W_A for its Gaussian Wick expression, and D_4=W_4-S_4. The expression in ADC (6.44), as rendered in the inspected v4 HTML and reproduced in extracted PDF text at printed page 42, is

\[
 0\le W_{2k}-S_{2k}
 \le\frac32\sum_{i<j<l<r}S_{\widehat{i,j,l,r}}D_4(x_i,x_j,x_l,x_r).
 \tag{1}
\]

For ten occurrences of ONE fair Ising spin, k=5, its left side is 9!!-1=944 and its right side is (3/2) binom(10,4) times 1 times 2, namely 630. Thus (1) does not hold with arbitrary repeated labels. This example applies to a single spin marginal of the actual zero-field lattice as well as to an isolated finite graph; no high-temperature approximation is involved.

Even excluding repetitions does not repair the asserted general-finite-graph version. Take a free path of ten vertices with every edge tangent t=255/256, and label all ten DISTINCT vertices. Each of the 945 Wick pairings contributes at least t^45, while S_10<=1. Also S_6<=1 and 0<=D_4<=2, so the right side of (1) is at most 630. But

\[
 W_{10}-S_{10}\ge945t^{45}-1
 \ge945(1-45/256)-1=199139/256>630.
 \tag{2}
\]

All couplings are finite and ferromagnetic. This second example is not the full critical lattice and is used only to distinguish the finite-graph assertion from a possible distinct-point restriction. The executable also evaluates this example exactly using the independent-edge representation on a free path.

The earlier checker did not test (1) at all orders. Its successful switching and low-order regressions do not validate this import. The present repair is mathematical, not a change of test tolerances or deletion of the failing witness.

## 2. Positive source lemma

Let X be a bounded symmetric real random variable whose entire moment-generating function has only imaginary zeros. Put v=E X^2 and d=3v^2-E X^4. The case v=0 is immediate. Ordinary weighted Lee--Yang gives these hypotheses for any nonzero finite nonnegative source in a finite zero-field pair ferromagnet. Newman--Wu, arXiv:1708.08820 / CMP 369 (2019), Section 1, explicitly states the nonnegative weighted Ising version. The project already reconstructs the paired product in `magnetic-saturation-mesoscopic-defect.md`, Section 2; it is credited rather than claimed new.

Boundedness makes L(z)=E e^(zX) an even entire function of exponential type. Pair its imaginary zeros in the Hadamard product. The paired genus-one exponentials cancel, and evenness eliminates the remaining linear exponential. The value L(0)=1 fixes the constant. Thus

\[
 L(z)=\prod_j(1+r_jz^2),\qquad r_j>0,\qquad
 \sum_jr_j=v/2,\qquad \sum_jr_j^2=d/12.
 \tag{3}
\]

There is no quadratic Gaussian factor for a bounded nonconstant X. Alternatively, writing L(z)=F(z^2) gives an entire F of order at most 1/2 and a genus-zero product. The product, its coefficients and its derivatives converge locally uniformly. These facts also follow from the standard Lee--Yang product; this application requires neither coupling monotonicity of d nor signs of general mixed cumulant derivatives.

For formal series with nonnegative coefficients write preceq for coefficientwise order. For every r>=0,

\[
 0\preceq e^{rs}-(1+rs)\preceq\frac{r^2s^2}{2}e^{rs},
\]

because 1/j!<=1/[2(j-2)!] for j>=2. Telescoping a finite product and using 1+rs preceq e^(rs), then passing coefficientwise to (3), yields

\[
 \boxed{0\preceq e^{vz^2/2}-L(z)
 \preceq\frac d{24}z^4e^{vz^2/2}.}
 \tag{4}
\]

Consequently, for every k>=2,

\[
 \boxed{0\le(2k-1)!!v^k-E X^{2k}
 \le {2k\choose4}(2k-5)!!\,d\,v^{k-2}.}
 \tag{5}
\]

The remaining moment in this proved inequality is Gaussian/Wick, not the smaller actual Ising moment. For every complex z,

\[
 \boxed{|E e^{zX}-e^{vz^2/2}|
 \le\frac d{24}|z|^4e^{v|z|^2/2}.}
 \tag{6}
\]

The constant 1/24 in this source inequality cannot be lowered: at z tending to zero with d>0, the first nonzero difference coefficient is exactly d/24. The repaired inequality also holds for a Lee--Yang variable with an allowed nonnegative Gaussian factor by multiplying (4) by that factor, although the bounded case suffices here.

## 3. Signed probes: only ordinary coefficientwise Wick domination is needed

For completeness, the Gaussian domination W_{2k}(x_1,...,x_{2k})>=S_{2k}(x_1,...,x_{2k}) follows from the usual switching identity, not from the upper half of (1). Let A be the parity set of the labelled occurrences, and decompose two currents with sources A and empty by the full component of the first labelled vertex. Switching the first mark with each other mark gives

\[
 \sum_{j=2}^{2k}G(x_1,x_j)S_{\widehat{1,j}}
 =Z^{-2}\sum_{\partial n_1=A,\,\partial n_2=\varnothing}
 w(n_1)w(n_2)(m_C-1),
\]

where m_C is the number of labelled occurrences in that component, including repetitions. Parity makes m_C even, and m_C>=2 since the first mark lies there. Hence the right side is at least S_{2k}. Induction on k, using G>=0, proves ordinary Wick domination. The switching assertion remains valid when source occurrences coincide; marks are retained even when their parity sources cancel.

Now let M_h be a nonnegative source envelope, and let real or complex coefficient vectors f_i obey |f_i(x)|<=a_i h(x). Expanding the nonnegative kernel W_{2k}-S_{2k} gives

\[
 \left|\operatorname{Wick}_{2k}(f_1,\ldots,f_{2k})
       -E\prod_i M_{f_i}\right|
 \le\left(\prod_i a_i\right)
       \left[(2k-1)!!v_h^k-E M_h^{2k}\right].
 \tag{7}
\]

Apply (5) to the positive envelope. This supplies every fixed signed mixed-moment estimate required by the endpoint argument, with no quantitative pointwise form of (1). For a single real signed f dominated by a h, summing (7) with (5) gives

\[
 |E e^{zM_f}-e^{z^2E M_f^2/2}|
 \le\frac{d_h}{24}a^4|z|^4e^{a^2v_h|z|^2/2}.
 \tag{8}
\]

The signed source itself is not asserted to have Lee--Yang zeros or nonnegative fourth deficit.

At a fixed summable nonnegative source in the infinite free state, first approximate by finite sources and finite outer boxes. Their bounded source sums have a common exponential-type bound. Finite spin convergence and the uniform bound give locally uniform convergence of the MGFs; Hurwitz preserves zero-freeness in the two open half-planes. Alternatively pass the coefficient inequalities directly by dominated convergence. Thus (4)--(8) hold for the polynomial envelopes used in the accompanying Schwartz estimates.

## 4. Corrected dependency scope

Sections 2--6 of `bubble-marginal-endpoint-gaussianity.md` establish a separated fourth-defect estimate using finite switching, visits, backbones, a constrained switch and multiscale geometry. They do not use (1). In Section 7, replace the previous all-order use of ADC (6.44) by (5) and (7). If d_h/v_h^2 tends to zero, then every normalized even moment tends to its Gaussian value with the explicit factor in (5), and signed mixed moments follow from (7). The endpoint Gaussianity and non-Gaussian target exclusion are thereby restored with a corrected dependency, subject to the same self-review boundary for the multiscale proof.

The historical uncorrected package remains available as evidence of the error. The new package explicitly amends its all-order input and preserves the exact failing witnesses in the checker. Other project notes that invoke a literal (6.44) need a claim-level audit before applying it beyond its actually verified scope. They are not globally marked false: many conclusions may use only ordinary Wick domination, a fixed low order, or the valid Lee--Yang implication. The read-only predecessor units are not edited here.
