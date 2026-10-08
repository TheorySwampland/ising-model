# A reconstruction of the sliding susceptibility input

Ising 3.3.9, batch 3. Date: 2026-10-09, Asia/Shanghai. Author: the independently assigned magnetic-intake reviewer. This note arose from the directed review of [boundary-scale.md](../work/boundary-scale.md). It repairs the bookkeeping in an adopted primary-source argument; it supplies no critical exponent or positive fourth amplitude. The root independently reconstructed the same cutoff and change-of-variable calculation before this written version was completed.

## 1. Exact claim and source scope

The required statement is that, for the original nearest-neighbor Ising model on \(\mathbb Z^3\) at its fixed \(\beta_c\), there is a finite constant \(C\) such that
\[
\frac{\chi_L}{L^2}\le C\frac{\chi_\ell}{\ell^2},
\qquad L\ge\ell\ge1,
\qquad
\chi_r=\sum_{\|x\|_\infty\le r}G(x).
\tag{IR1}
\]
Integer radii suffice for every use in the boundary manuscript. The real source scale there is handled by \(n=\lceil N\rceil\); no assertion about a subsequence is involved.

The primary source is Aizenman--Duminil-Copin, [arXiv:1912.07973v4, Section 5.3](https://arxiv.org/html/1912.07973v4), also available as the [versioned PDF](https://arxiv.org/pdf/1912.07973v4). Theorem 5.6, equation (5.24), states the required sliding estimate in every dimension \(d>2\), including criticality. Its use in dimension three is within the theorem's stated scope. The relevant spectral statements and the complete proof of that theorem were read.

There are literal issues in the displayed proof that should not be silently copied. The Fourier normalization in (5.30) suppresses a Gaussian scale factor; the cutoff in (5.31)--(5.33) is larger than needed for a safe application of the low-frequency comparison; and (5.35), as displayed in both the HTML and extracted PDF text, retains the Fourier-integral power \((\ell/L)^{d-2}\) after returning to a spatial susceptibility. The correct spatial power is \((L/\ell)^2\). The additive Gaussian integral must also retain its factor \(\ell^{-d}\).

The following reconstruction uses the same stated spectral inputs, a smaller cutoff, and the exact Poisson normalization. It proves precisely the critical Ising version needed here. It does not claim that the printed proof passes word for word.

## 2. Inputs used below

Temporarily fix
\[
\beta_c/2\le\beta<\beta_c.
\]
Write \(G_\beta(x)\) for the zero-field infinite free two-point function and
\[
H_\beta(p)=\sum_{x\in\mathbb Z^3}G_\beta(x)e^{ip\cdot x},
\qquad B=[-\pi,\pi]^3.
\]
Below criticality this transform is well-defined by the usual summability in the disordered state, as in the source's Proposition 5.2. The source's Proposition 5.4, its spectral representation (5.18), and Corollary 5.5 provide the following facts:

- \(H_\beta\ge0\), is even in each coordinate, is invariant under coordinate permutations, and decreases when any \(|p_j|\) increases in \([0,\pi]\).
- \(r^2H_\beta(r,0,0)\) is nondecreasing for \(0\le r\le\pi\).
- On the restricted region \(\|q\|_1\le\pi/4\),
  \[
  H_\beta(\|q\|_1,0,0)
  \le H_\beta(q)+C_0/\beta.
  \tag{IR2}
  \]

This region lies inside the domain stated in Corollary 5.5. It also keeps every accumulated coordinate sum in its diagonal comparison away from the periodic edge of the Brillouin zone. No assertion about that comparison at a coordinate sum exceeding \(\pi\) is needed.

For the passage between a Gaussian spatial average and a cube sum, use the real-space MMS consequence from Proposition 5.1:
\[
G_\beta(u)\ge G_\beta(x)
\quad\text{when }\|x\|_\infty\ge3\|u\|_\infty.
\tag{IR3}
\]
All constants used below are uniform in this fixed interval of \(\beta\).

## 3. Spatial smoothing and exact Fourier scale

Define
\[
\widetilde\chi_L(\beta)
=\sum_{x\in\mathbb Z^3}
 e^{-\|x\|_2^2/L^2}G_\beta(x).
\]
For \(L\ge1\),
\[
c\,\chi_L(\beta)\le\widetilde\chi_L(\beta)
\le C\,\chi_L(\beta).
\tag{IR4}
\]
For the lower bound the Gaussian weight is at least \(e^{-3}\) on \(\Lambda_L\). For the upper bound, let \(m=\lfloor L/3\rfloor\). At \(\|x\|_\infty>L\), IR3 and the volume of \(\Lambda_m\) give
\[
G_\beta(x)\le
\frac{\chi_m(\beta)}{|\Lambda_m|}
\le C L^{-3}\chi_L(\beta).
\]
The small cases \(1\le L<3\) satisfy the same bound after increasing \(C\), since \(\Lambda_0=\{0\}\). The total Gaussian mass is \(O(L^3)\), so the exterior contribution is \(O(\chi_L)\), while the interior contribution is at most \(\chi_L\).

Set
\[
I_L(\beta)=
\int_B e^{-L^2\|p\|_2^2/4}H_\beta(p)\,dp.
\]
Poisson summation with the above Fourier convention gives the exact identity
\[
\widetilde\chi_L(\beta)
=\frac{\pi^{3/2}L^3}{(2\pi)^3}
\int_B H_\beta(p)
\sum_{k\in\mathbb Z^3}
e^{-L^2\|p+2\pi k\|_2^2/4}\,dp.
\tag{IR5}
\]
For \(p\in B\) and \(L\ge1\), the Gaussian periodization lies between one and a fixed finite multiple of its \(k=0\) term. At a boundary point there may be more than one nearest translate, but their number is bounded and the other translates have a uniformly summable tail. Positivity of \(H_\beta\) therefore yields
\[
c L^3 I_L(\beta)\le\widetilde\chi_L(\beta)
\le C L^3 I_L(\beta).
\tag{IR6}
\]
The factor \(1/4\) in the exponent is retained throughout. Pointwise comparison with the different Gaussian \(e^{-L^2\|p\|_2^2}\) is not asserted.

## 4. The cutoff covers a fixed fraction of the integral

Let
\[
\alpha=L/\ell\ge1,\qquad a=\pi/12,\qquad
A=[-a/\alpha,a/\alpha]^3.
\]
The coordinate monotonicity of \(H_\beta\) implies
\[
I_L(\beta)
\le C_a\int_A
e^{-L^2\|p\|_2^2/4}H_\beta(p)\,dp.
\tag{IR7}
\]
Here is the mass comparison explicitly. Fix the other two coordinates and put \(b=a/\alpha\). The nonnegative function \(r\mapsto H_\beta(p_1,\ldots,r,\ldots,p_3)\) decreases in \(|r|\). Its average on \([-b,b]\) under the weight \(e^{-L^2r^2/4}\) is therefore at least its average on \([-\pi,\pi]\). Consequently the restricted integral in that coordinate is at least the full integral times the Gaussian mass fraction
\[
\frac{\int_{-b}^{b}e^{-L^2r^2/4}\,dr}
     {\int_{-\pi}^{\pi}e^{-L^2r^2/4}\,dr}
\ge
\frac{\int_{-a}^{a}e^{-u^2/4}\,du}
     {\int_{\mathbb R}e^{-u^2/4}\,du}
=:\eta_a>0.
\]
The inequality uses \(Lb=a\ell\ge a\). Apply this successively to the three coordinates to obtain IR7 with \(C_a=\eta_a^{-3}\). No smallness of an unweighted tail and no regular-scale choice is required.

## 5. Spectral comparison and the two Fourier factors

For \(p\in A\), set \(q=\alpha p\). Then
\[
\|q\|_\infty\le a,\qquad
\|q\|_1\le3a=\pi/4.
\]
If \(p\ne0\), let \(r=\|p\|_\infty\) and \(s=\|q\|_1\). They satisfy
\[
0<r\le s\le\pi/4,\qquad s/r\le3\alpha.
\]
The first two spectral facts and IR2 give
\[
\begin{aligned}
H_\beta(p)
&\le H_\beta(r,0,0)\\
&\le (s/r)^2H_\beta(s,0,0)\\
&\le9\alpha^2\{H_\beta(q)+C_0/\beta\}.
\end{aligned}
\tag{IR8}
\]
The value at \(p=0\) follows by continuity below criticality and is immaterial to the integral.

Combine IR7 with IR8 and change variables \(q=\alpha p\). The Jacobian contributes \(\alpha^{-3}\); the spectral comparison contributes \(\alpha^2\). Enlarge the nonnegative integrals to obtain
\[
\begin{aligned}
I_L(\beta)
&\le C\alpha^{-1}
\left\{
\int_{[-a,a]^3}e^{-\ell^2\|q\|_2^2/4}H_\beta(q)\,dq
+\frac{C_0}{\beta}
\int_{[-a,a]^3}e^{-\ell^2\|q\|_2^2/4}\,dq
\right\}\\
&\le C\frac{\ell}{L}
\left\{I_\ell(\beta)+\frac{C}{\beta\ell^3}\right\}.
\end{aligned}
\tag{IR9}
\]
The additive integral is \(O(\ell^{-3})\), not merely \(O(1)\).

Using IR6 at both scales, multiply IR9 by \(L^3\) and replace \(\ell^3 I_\ell\) by a comparable \(\widetilde\chi_\ell\):
\[
\boxed{
\widetilde\chi_L(\beta)
\le C\left(\frac L\ell\right)^2
\left\{\widetilde\chi_\ell(\beta)+\frac C\beta\right\}.
}
\tag{IR10}
\]
Thus the Fourier-integral factor \(\ell/L\) has become the spatial factor \((L/\ell)^2\). In dimension \(d\), the same bookkeeping is \((\ell/L)^{d-2}\) before multiplication by \(L^d\), followed by \((L/\ell)^2\) after division by \(\ell^d\).

For Ising spins, \(G_\beta(0)=1\), so \(\widetilde\chi_\ell(\beta)\ge1\). On the fixed interval \(\beta\ge\beta_c/2\), the braces in IR10 are bounded by a fixed multiple of \(\widetilde\chi_\ell(\beta)\). Equations IR4 and IR10 therefore prove
\[
\frac{\chi_L(\beta)}{L^2}
\le C_{\beta_c}\frac{\chi_\ell(\beta)}{\ell^2},
\qquad
\beta_c/2\le\beta<\beta_c.
\tag{IR11}
\]
There is no need to prove a statement uniform down to \(\beta=0\), or for arbitrary unbounded single-site laws, for this unit's application.

## 6. Passage to the prescribed critical free state

For each fixed pair of sites, finite free Ising correlations increase with the graph and with \(\beta\). Their finite-graph dependence on \(\beta\) is continuous. Consequently
\[
\begin{aligned}
G_{\beta_c}^{\mathrm f}(x)
&=\sup_H G_{H,\beta_c}^{\mathrm f}(0,x)\\
&=\sup_H\sup_{\beta<\beta_c}G_{H,\beta}^{\mathrm f}(0,x)\\
&=\sup_{\beta<\beta_c}\sup_HG_{H,\beta}^{\mathrm f}(0,x)
=\lim_{\beta\uparrow\beta_c}G_\beta^{\mathrm f}(x).
\end{aligned}
\tag{IR12}
\]
The exhaustion is by finite free graphs containing both sites. This is the original free-state order of limits. Alternatively, the critical continuity already audited in the unit and cited in the source gives the same extension.

Fix \(L,\ell\) in IR11 and take \(\beta\uparrow\beta_c\). Each susceptibility is a finite sum, and the constant is uniform over the indicated interval. This proves IR1 for every pair \(L\ge\ell\ge1\). The pair of radii is arbitrary; no moving-scale limit is taken inside the subcritical proof.

## 7. Review status and exact use

The root checked the same reconstruction independently: coordinatewise cutoff coverage, the safe \(\ell^1\) frequency range, the Gaussian factor \(1/4\), the \(L^3/\ell^3\) normalization, absorption using \(G_\beta(0)=1\), and the critical free-state extension. The final written text is supplied for that directed check. This is an ordinary analytic verification, not proof-assistant certification.

The only downstream use is the susceptibility inequality IR1 and its combination with the inner-cube MMS average in BS17. This note does not repair or use the source's separate annular display (5.36), and it does not strengthen IR1 into a pure-power asymptotic.
