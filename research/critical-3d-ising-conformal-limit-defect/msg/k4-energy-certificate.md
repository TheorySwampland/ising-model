# Exact signed energy comparison on K4

Research date: 2026-10-08. This note proves the signed energy product inequality for arbitrary finite real couplings on \(K_4\), including missing edges represented by zero coupling. A short two-spin reduction gives an analytic proof, and an independent exact integer polynomial certificate covers the entire continuous coupling domain. Neither argument relies on the earlier rational sample scan.

## Statement

Let \(\langle\cdot\rangle_\kappa\) be the zero-field Ising law on vertices \(0,1,2,3\), with exponent \(\sum_{i<j}\kappa_{ij}\sigma_i\sigma_j\). Write \(G_J(i,j)=\langle\sigma_i\sigma_j\rangle_J\) for the ferromagnetic comparison model. For every finite real \(\kappa\) and \(J_e\ge|\kappa_e|\),

\[
\boxed{
\left|\operatorname{Cov}_{\kappa}
(\sigma_0\sigma_1,\sigma_2\sigma_3)\right|
\le
G_J(0,2)G_J(1,3)+G_J(0,3)G_J(1,2).
}
\tag{1}
\]

It suffices to prove \(J=|\kappa|\), since ferromagnetic coupling monotonicity increases each nonnegative factor on the right. Relabeling the vertices proves all three disjoint-edge pairings; no equality of coupling magnitudes is assumed.

The [previous analytic argument](energy-product-analytic-review.md) handles every graph without a \(K_4\) minor. Equation (1) resolves the four-vertex \(K_4\) case itself. It does not establish the inequality on an arbitrary larger graph containing that minor.

## Analytic proof

Write the actual couplings in edge order \(01,02,03,12,13,23\) as \((\alpha,\beta,\gamma,\delta,\varepsilon,\varphi)\). Set \(A=\sigma_0\sigma_1\), \(B=\sigma_2\sigma_3\), and \(T=\sigma_0\sigma_2\). Summing over \(T\) gives the positive marginal weight

\[
w_{AB}=e^{\alpha A+\varphi B}
\cosh(\beta+\gamma B+\delta A+\varepsilon AB).
\tag{A1}
\]

Every positive weight on two signs has the form \(c\exp(hA+kB+KAB)\), where

\[
K=\frac14\log\frac{w_{++}w_{--}}{w_{+-}w_{-+}}.
\]

The terminal couplings \(\alpha,\varphi\) only change \(h,k\). The two-spin determinant formula yields

\[
|\operatorname{Cov}(A,B)|
=
\frac{2|\sinh(2K)|}
{\left[e^K\cosh(h+k)+e^{-K}\cosh(h-k)\right]^2}
\le\tanh|K|.
\tag{A2}
\]

The inequality uses \(\cosh(h\pm k)\ge1\), and therefore holds for all signs and magnitudes of \(h,k,K\).

To bound \(K\), define

\[
\begin{aligned}
L_1&=\cosh^2(|\beta|-|\varepsilon|),
&H_1&=\cosh^2(|\beta|+|\varepsilon|),\\
L_2&=\cosh^2(|\gamma|-|\delta|),
&H_2&=\cosh^2(|\gamma|+|\delta|).
\end{aligned}
\]

Thus \(H_i\ge L_i\ge1\). The hyperbolic product identity gives

\[
e^{4K}=
\frac{\cosh^2(\beta+\varepsilon)+
\cosh^2(\gamma+\delta)-1}
{\cosh^2(\beta-\varepsilon)+
\cosh^2(\gamma-\delta)-1}.
\tag{A3}
\]

Each numerator or denominator term selects one of the corresponding high and low values. Consequently, with \(r_i=H_i/L_i\ge1\),

\[
e^{4|K|}
\le \frac{H_1+H_2-1}{L_1+L_2-1}
\le r_1r_2.
\tag{A4}
\]

The second inequality follows from the exact nonnegative difference

\[
\begin{aligned}
&r_1r_2(L_1+L_2-1)-(H_1+H_2-1)\\
&\quad =
(r_1r_2-r_1)(L_1-1)
+(r_1r_2-r_2)(L_2-1)
+(r_1-1)(r_2-1)\ge0.
\end{aligned}
\]

Put \(b=|\tanh\beta|\), \(c=|\tanh\gamma|\), \(d=|\tanh\delta|\), \(e=|\tanh\varepsilon|\), and \(u=be\), \(v=cd\). Since

\[
\sqrt{r_1}=\frac{1+u}{1-u},
\qquad
\sqrt{r_2}=\frac{1+v}{1-v},
\]

equations (A2)–(A4) show

\[
|\operatorname{Cov}_\kappa(A,B)|
\le\tanh(\operatorname{atanh}u+\operatorname{atanh}v)
=\frac{be+cd}{1+bcde}.
\tag{A5}
\]

This estimate is uniform in the two terminal couplings, even when they are arbitrarily large or frustrated.

Now delete the terminal edges \(01,23\) from the positive reference model and denote its correlations by \(G_0\). The remaining graph is a four-cycle, with high-temperature partition polynomial \(1+bcde\). Its four cross correlations give

\[
\begin{aligned}
&G_0(0,2)G_0(1,3)+G_0(0,3)G_0(1,2)\\
&\quad =
\frac{(b+cde)(e+bcd)+(c+bde)(d+bce)}
{(1+bcde)^2}\\
&\quad =
\frac{be+cd}{1+bcde}
+
\frac{cd(b^2+e^2)+be(c^2+d^2)}{(1+bcde)^2}\\
&\quad\ge\frac{be+cd}{1+bcde}.
\end{aligned}
\tag{A6}
\]

Restoring the two nonnegative terminal couplings increases every ferromagnetic correlation. Equations (A5)–(A6) prove (1) for \(J=|\kappa|\), and increasing the comparison couplings proves the general statement. All denominators stay positive at zero couplings, so no separate limiting argument is necessary. \(\square\)

## Source polynomial

Order the six edges as

\[
E=(01,02,03,12,13,23),
\qquad
t_e=|\tanh\kappa_e|\in[0,1),
\qquad
s_e\in\{-1,+1\}.
\]

A zero coupling may be assigned either sign. For a vertex subset \(A\), put

\[
N_A^s(t)=
\sum_{\substack{H\subseteq E\\\partial H=A}}
\prod_{e\in H}s_et_e,
\qquad Z_s=N_\varnothing^s.
\tag{2}
\]

Here \(\partial H\) is the set of odd-degree vertices. Every even-source polynomial in (2) has eight multilinear terms. Expanding the edge factors gives

\[
\langle\sigma_A\rangle_\kappa=\frac{N_A^s}{Z_s},
\qquad
Z_s=2^{-4}\sum_{\sigma\in\{\pm1\}^4}
\prod_{e=ij}(1+s_et_e\sigma_i\sigma_j)>0.
\tag{3}
\]

Every factor in the displayed spin sum is strictly positive for \(t_e<1\), proving denominator positivity even in frustrated classes. Define

\[
\begin{aligned}
C_s&=N_{0123}^s Z_s-N_{01}^sN_{23}^s,\\
D_+&=N_{02}^+N_{13}^++N_{03}^+N_{12}^+,\\
P_{s,\epsilon}&=D_+ Z_s^2+\epsilon C_s Z_+^2,
\qquad \epsilon\in\{-1,+1\}.
\end{aligned}
\tag{4}
\]

The two inequalities \(P_{s,-1}\ge0\) and \(P_{s,+1}\ge0\) are exactly (1) at \(J=|\kappa|\): divide by the positive product \(Z_s^2Z_+^2\).

A spin gauge multiplies \(C_s\) by \(g_0g_1g_2g_3\), preserving its absolute value. Taking \(g_0=1\) and \(g_i=s_{0i}\) fixes the three star signs to \(+1\). The magnitudes, and therefore the positive reference model, stay unchanged. Thus all sign assignments are covered by

\[
s=(1,1,1,s_{12},s_{13},s_{23}),
\tag{5}
\]

with eight choices of the last three signs. This includes zero edges directly; assigning a sign to such an edge has no effect on any term that survives at \(t_e=0\).

## Coefficient certificate

Each \(N_A^s\) has degree at most one in each edge variable. Consequently \(C_s\) and \(D_+\) have degree at most two, and each polynomial \(P_{s,\epsilon}\) has degree at most four in each variable. Set

\[
Q_{s,\epsilon}(u)=
\prod_{i=1}^6(1+u_i)^4\,
P_{s,\epsilon}\!\left(
\frac{u_1}{1+u_1},\ldots,\frac{u_6}{1+u_6}
\right).
\tag{6}
\]

This is a polynomial. The substitution maps \([0,\infty)^6\) bijectively onto \([0,1)^6\), and its multiplier is positive. For \(P(t)=\sum_\alpha p_\alpha t^\alpha\), the coefficient of \(u^\gamma\) is explicitly

\[
q_\gamma=
\sum_{\alpha\le\gamma}
p_\alpha\prod_{i=1}^6
\binom{4-\alpha_i}{\gamma_i-\alpha_i},
\qquad
\gamma\in\{0,\ldots,4\}^6.
\tag{7}
\]

The retained [exact checker](../work/k4-energy-certificate.py) constructs (2) by enumerating the 64 edge subsets, computes (4) using sparse integer polynomial arithmetic, and applies (7) coordinate by coordinate. Every coefficient of every \(Q_{s,\epsilon}\) is nonnegative. The exact result is:

| \((s_{12},s_{13},s_{23})\) | Nonzero coefficients of \(Q_{s,-1}\) | Nonzero coefficients of \(Q_{s,+1}\) | Negative coefficient count, either sign |
| --- | ---: | ---: | ---: |
| \((+,+,+)\) | 14909 | 15072 | 0 |
| \((+,+,-)\) | 13747 | 14014 | 0 |
| \((+,-,+)\) | 13881 | 13867 | 0 |
| \((+,-,-)\) | 13867 | 13881 | 0 |
| \((-,+,+)\) | 13881 | 13867 | 0 |
| \((-,+,-)\) | 13867 | 13881 | 0 |
| \((-,-,+)\) | 14014 | 13747 | 0 |
| \((-,-,-)\) | 13342 | 13021 | 0 |

In all 16 cases the smallest nonzero coefficient is \(2\), and the degree in every variable is \(4\). All other coefficients in the \(5^6=15625\) monomial basis are zero. The [compact certificate summary](../work/k4-energy-certificate.json) records the edge order, source masks, sign patterns, degree, counts, coefficient minimum, and SHA-256 hash of each sorted transformed coefficient list.

Since every \(u_i\ge0\), coefficient nonnegativity proves \(Q_{s,\epsilon}(u)\ge0\). Dividing by the positive multiplier in (6) proves \(P_{s,\epsilon}(t)\ge0\) for every permitted magnitude. Equations (3)–(5) then prove (1). This is a finite algebraic proof checked by exact arithmetic, rather than a finite set of sampled inequalities.

## Independent covariance factorization

There is a short independent check on the most cancellation-sensitive polynomial in (4). Use signed tangent variables

\[
(a,b,c,d,e,f)=
(\tanh\kappa_{01},\tanh\kappa_{02},\tanh\kappa_{03},
\tanh\kappa_{12},\tanh\kappa_{13},\tanh\kappa_{23}).
\]

Then the covariance numerator equals

\[
\boxed{
C=(1-a^2)(1-f^2)
\left[
be(1-c^2)(1-d^2)
+cd(1-b^2)(1-e^2)
\right].
}
\tag{8}
\]

For a direct derivation, set \(A=\sigma_0\sigma_1\), \(B=\sigma_2\sigma_3\), and \(T=\sigma_0\sigma_2\). With the corresponding actual couplings denoted by \((\alpha,\beta,\gamma,\delta,\varepsilon,\varphi)\), summing over \(T\) gives the unnormalized two-spin weight

\[
w_{AB}=
e^{\alpha A+\varphi B}
\cosh(\beta+\gamma B+\delta A+\varepsilon AB).
\]

Writing \(L=\sum_{A,B}w_{AB}\), the two-spin determinant formula gives

\[
\operatorname{Cov}_\kappa(A,B)
=\frac{4(w_{++}w_{--}-w_{+-}w_{-+})}{L^2}
=\frac{4\left[
\sinh(2\beta)\sinh(2\varepsilon)
+\sinh(2\gamma)\sinh(2\delta)
\right]}{L^2}.
\tag{9}
\]

Indeed, the terminal factors \(e^{\alpha A+\varphi B}\) cancel in both determinant products, and the remaining identity follows from the product formula for two hyperbolic cosines. Converting (9) to tangent variables proves (8). The checker verifies exact equality between (8) and the independently enumerated source numerator in every gauge class; each side has 32 nonzero monomials.

## Reproduction and scope

From the repository root, execute:

~~~sh
uv run research/critical-3d-ising-conformal-limit-defect/work/k4-energy-certificate.py
~~~

Only Python's standard library is required. The checker recomputes the exact certificate, asserts nonnegative transformed coefficients and the independent factorization, writes the adjacent JSON summary, and reports completion. The optional argument `--output <path>` selects a different summary path. The source-mask correspondence is \(0=\varnothing\), \(15=0123\), \(3=01\), \(12=23\), \(5=02\), \(10=13\), \(9=03\), and \(6=12\), where a vertex subset is encoded by the bit mask \(\sum_{i\in A}2^i\).

Independent algebra reviews checked the source masks, signed covariance numerator, positive denominator argument, degree-four multiplier, binomial transformation, gauge reduction, and vertex relabeling. The analytic proof was derived separately and reviewed through its two-spin determinant, odds-ratio comparison, and positive-reference four-cycle identity. The archived script was executed once after retention; all 16 coefficient hashes matched the original exact output. The earlier rational magnitude scan and unrelated finite-graph checks were not repeated.

The result concerns four zero-field spins with pair interactions. Summing hidden spins out of a larger graph can create a four-spin interaction, so that reduction does not place its terminal marginal within the proved class. The general signed-graph product inequality and its proposed uniform critical-lattice application remain unresolved.
