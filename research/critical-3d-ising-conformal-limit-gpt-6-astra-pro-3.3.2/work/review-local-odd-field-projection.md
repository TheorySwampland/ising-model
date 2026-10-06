# Independent review of fixed microscopic amplitudes and logarithmic translations

Reviewer: full-sequence research agent. Date: 2026-10-06. Reviewed scratch draft: local-odd-field-projection.md, including the subsequently added two-odd-group factorization (4.5). Repository sources were read at f0b3f4bdf6165b10c6b543626709258e0f2dc13d; no existing unit was edited.

## Verdict

The main conclusions are correct. One explicit finite-volume constant clarification was requested and has now been incorporated in the source draft, as recorded below. The local odd-source amplitudes, arbitrary-direction unit-shift ratio, marked-edge Poisson law with its exact total variation coefficient, finite positive bond-defect amplitude, logarithmic displacement window, and quantitative extraction of the current-mixing obstruction all follow with the stated scope. None proves the fixed pure-power or full-field scaling target.

The added two-odd-group factorization is also correct. The final written Section 10 was subsequently read and passed: its residual-field statement holds in every finite \(L^p\), with all mixed moments, and in law in strong \(\mathcal S'\). The normalization comparison for any \(L(F)\ne0\) is correct, including its sign.

## Clarification requested and incorporated: finite-box constants before uniform integrability

The draft defines

\[
c_F=\min_{B\subset V(F),\,|B|\ \mathrm{even}}g(B)>0
\]

using infinite-volume correlations, then describes the displayed bounds as the same uniform bounds in finite free boxes. The exact constant \(c_F\) is not automatically a finite-box lower bound: finite free correlations satisfy \(g_\Lambda(B)\le g(B)\).

The repair is elementary and does not change any final statement. Choose connecting paths for every even \(B\subset V(F)\), and one finite box \(\Lambda_0\) containing all these paths. Define

\[
\widetilde c_F=\min_{B\subset V(F),\,|B|\ \mathrm{even}}
(\tanh\beta_c)^{L_B}>0.
\]

For every free box \(\Lambda\supset\Lambda_0\), GKS and the path comparison give \(g_\Lambda(B)\ge\widetilde c_F\). Thus the finite-volume factorial and exponential bounds hold with \(\widetilde c_F^{-1}\), uniformly also in the remote source \(x\), once the box contains \(x\). These bounds justify the infinite-volume current factorial identity and uniform integrability. After that passage, infinite-volume GKS gives the sharper displayed constant \(c_F^{-1}\).

Equivalently, the author may use \(\widetilde c_F\) throughout. The distinction should be stated before applying weak convergence to unbounded current observables.

The source draft now explicitly inserts the positive path bounds for the preliminary finite-box passage, and only defines the sharper infinite-volume \(c_F\) after that passage. This resolves the requested correction.

## 1. Primary current theorem and exact state

The reviewer read Panis [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), including:

* Equations (2.6)–(2.7) and the subsequent paragraph define the infinite-volume current measures as limits of finite free current measures.
* Theorem 2.4 applies in \(d\ge3\), at \(\beta=\beta_c\), to fixed inner windows, arbitrary sufficiently distant endpoints, and arbitrary events supported outside the sufficiently large outer box.
* Equation (2.9) is the uniform endpoint replacement statement.
* Theorem 3.1, with \(s=t=1\), gives the precise single-current IIC used in the draft, independently of the manner in which its distant endpoint tends to infinity.
* The source's discussion immediately after Theorem 2.4 explicitly distinguishes the qualitative \(d=3\) extension from the quantitative higher-dimensional estimate.
* Proposition 3.2 has the stronger \(d\ge4\) restriction and is not needed for any reviewed theorem.

Therefore the native state and endpoint quantifiers are correct. In particular, no statement about the convergence of nonlocal connectivity events was substituted for local current convergence.

## 2. Factorial moments and unbounded local observables

On a finite graph, multiplication by \(\prod_e(n_e)_{k_e}\) changes

\[
\prod_e\frac{\beta_c^{n_e}}{n_e!}
\quad\text{to}\quad
\beta_c^{|k|}
\prod_e\frac{\beta_c^{n_e-k_e}}{(n_e-k_e)!}.
\]

The boundary is toggled by \(B(k)\), giving

\[
\mathbf E^{0x}\prod_e(n_e)_{k_e}
=\beta_c^{|k|}
\frac{g(\{0,x\}\triangle B(k))}{G(x)}.
\]

There is no extra factorial or partition factor. Both inequalities

\[
g(B)\le \frac{g(S\triangle B)}{g(S)}\le g(B)^{-1}
\]

follow from GKS2, applied once to \((S,B)\) and once to \((S\triangle B,B)\). They remain true if the sets overlap, since the spin product is indexed by symmetric difference.

The factorial expansion of \(e^{\theta n}=(1+e^\theta-1)^n\), with nonnegative terms, gives exactly

\[
\mathbf E^{0x}e^{\sum_e\theta_en_e}
\le c_F^{-1}
\exp\left[\beta_c\sum_e(e^{\theta_e}-1)\right].
\]

With the finite-volume repair above, passage to the infinite current is justified. Uniform integrability of a fixed exponential follows by applying the same bound at twice its positive exponent; uniform integrability is not inferred merely from an \(L^1\) bound. Polynomial moments follow as well.

## 3. Odd-source amplitudes and translation character

For fixed odd \(A\), \(A\triangle\{0\}\) is even and is the boundary of a finite integer edge vector built from paired paths. The current factorial identity represents

\[
\frac{\langle\sigma_A\sigma_x\rangle}{G(x)}
\]

as a fixed local current polynomial times \(\beta_c^{-|k|}\). IIC convergence and exponential uniform integrability give a finite limit. GKS supplies its positive lower bound and finite upper bound. No scaling exponent or directional regularity enters.

For single spins, the limits \(r_v=\lim G(x-v)/G(x)\) exist along all distant endpoints. Then

\[
r_{v+w}=r_vr_w,\qquad r_{-v}=r_v
\]

by insertion of the intermediate denominator and lattice inversion symmetry. Positivity forces \(r_v=1\). The proof uses the all-endpoint quantifier essentially and avoids the suspect printed relative coefficient in ADC equation (5.45).

The translation invariance of the amplitude functional \(L\) follows by translating the whole spin correlation and inserting the ratio \(G(x-v)/G(x)\to1\). The functional is not claimed to be a positive probability state on arbitrary local functions, which is correct.

## 4. Two fixed odd groups

The added claim

\[
\frac{\langle F\,\tau_xH\rangle}{G(x)}
\to L(F)L(H)
\]

is valid for fixed local odd observables. For monomials \(A,B\), the two factorial-polynomial supports are disjoint at sufficiently large \(|x|\), and the source toggle is exactly

\[
\{0,x\}\triangle(A\triangle\{0\})
\triangle((x+B)\triangle\{x\})=A\triangle(x+B).
\]

Panis (2.8) is uniform over arbitrary outer events, hence can be applied to the fixed-size window translated to the remote endpoint. Truncate the two nonnegative current polynomials at a fixed level and integrate event indicators; their bounded covariance tends to zero. The truncations can be removed uniformly because the parity boundary of any factorial multiindex on the disjoint windows splits into two even sets. GKS and translation invariance give

\[
g(B_1\cup(x+B_2))\ge g(B_1)g(B_2)
\]

with a strictly positive lower constant independent of \(x\). The same factorial calculation gives uniform joint exponential moments. This controls product tails, not just separate marginal moments.

The second window, shifted by \(-x\), has source current \(\mathbf P^{0,-x}\); the full IIC endpoint limit applies. This proves factorization without using Proposition 3.2 or a growing observation window.

## 5. Marked-edge Poisson law

For \(e=\{0,v\}\), toggling an odd number of edge units replaces sources \(\{0,x\}\) by \(\{v,x\}\); even toggles leave the source set unchanged. Thus

\[
\mathbf E^{0x}z^{n_e}
=\cosh(\beta_c(z-1))
+\frac{G(x-v)}{G(x)}\sinh(\beta_c(z-1)).
\]

The entire generating series is legitimate by the exponential bounds. When the ratio tends to one, the pgf becomes \(e^{\beta_c(z-1)}\), giving Poisson mean \(\beta_c\), not \(\tanh\beta_c\) or \(2\beta_c\).

The signed coefficient error is \((r_x(v)-1)\sinh(\beta_c(z-1))\). Its even coefficients have absolute sum \(\sinh\beta_c\cosh\beta_c\), and its odd coefficients have the same absolute sum. Halving the total yields exactly

\[
d_{\rm TV}
=\sinh\beta_c\cosh\beta_c\,|r_x(v)-1|.
\]

Only the one-edge marginal is asserted. Independent incident Poisson edges would be incompatible with the odd source parity; the draft explicitly avoids that mistake.

## 6. Finite positive bond perturbations

The exact ratio is

\[
\frac{G_J(0,x)}{G(x)}
=\frac{\mathbf E^{0x}R_J}{\mathbf E^\varnothing R_J},
\qquad R_J=\prod_{e\in F}(J_e/\beta_c)^{n_e}.
\]

The sourceless denominator is essential and is included. It is the ratio of spin partition functions. Finite spin reweighting is bounded, so the modified free-state correlation is indeed the local Gibbs reweighting of the original infinite-volume free state.

Positive factors above one are controlled by exponential current moments; factors at most one are bounded. The numerator passes through IIC convergence, and all \(J_e>0\) make the limiting \(R_J\) strictly positive on every finite count configuration. Both expectations are finite and positive. A cut with zero couplings can yield a zero amplitude, so the stated positivity restriction is necessary.

For one marked edge, \(s=J_e-\beta_c\), the formula

\[
\frac{\cosh s+r_x(v)\sinh s}{\cosh s+G(v)\sinh s}
\]

agrees with the direct expansion of \(e^{s\sigma_0\sigma_v}\). Its numerator tends to \(e^s\); the denominator is strictly positive. The exact error stated in the draft has the correct denominator and sign.

## 7. Gradient and logarithmic shift dependencies

The reviewer fetched and read the actual baseline proof of two-point-regularity.md. Its positive transverse spectral measure is for \(q(j)+G((j,x_\perp))\), which is justified by the transverse test \((\delta_0+\delta_{x_\perp})/\sqrt2\). It does not assume that an unsymmetrized off-axis matrix element itself has a positive spectral measure. The diagonal MMS reflection brackets were checked explicitly: the planes \(y_1+y_i=n+x_i\) and \(y_1-y_i=n-x_i\) map the indicated neighboring sites correctly and preserve the required same-side relation with the origin.

Thus

\[
|G(x\pm e_i)-G(x)|\le \frac{16}{|x|_\infty}
q(\lfloor|x|_\infty/4\rfloor)
\]

is valid. The primary scopes were checked against ADC [arXiv:1912.07973v4, Proposition 5.3 and Theorem 5.6](https://arxiv.org/html/1912.07973v4), including its extension to the critical point.

The reviewer also read axial-logarithmic-growth.md in full. Its proof of \(N^2q(N)/\log N\to\infty\) is sound:

* The DCP lower inequality is all-scale at criticality: [arXiv:2404.05700v2, Theorem 1.3](https://arxiv.org/html/2404.05700v2), together with \(L(\beta_c)=\infty\) after Definition 1.1.
* The sliding infrared bound gives the dichotomy \(\chi_N/N^2\to0\) or positive lower limit.
* In the positive lower-limit case, a fixed large annulus gives \(q(N)\ge c/N\).
* In the zero-limit case, the native transfer measure has \(M(s)=o(s)\).
* Splitting its Laplace integral at \((\log N)/(2N)\), a hypothetical bound \(N^2q(N)\le K\log N\) implies \(H_{4N}=o(N/\log N)\), contradicting \(q(N)NH_{4N}\ge c\).

With that dependency established, a path of length \(|h|_1\le R/2\) remains at distance at least \(R/2\), so the additive gradient telescopes to \(C|h|_1/R^2\). Dividing by \(G(x)\ge q(3R)\) proves the uniform logarithmic window and the \(o(1/\log|x|)\) single-edge errors. There is no hidden all-scale exponent assumption.

## 8. Current mixing budget

The reviewer checked Panis Section 5, especially Definitions 5.2 and 5.5, Lemma 5.4, and equations (5.13)–(5.30).

Under the stated admissible endpoint conditions:

* The backbone entrance sum is bounded by \(Cr^2/m\): boundary cardinality \(O(r^2)\), infrared factor \(O(1/m)\), and the admissible endpoint ratio.
* After deleting the explored backbone, the remaining current is sourceless on the reduced graph. Bernoulli sprinkling and FK monotonicity bound its inner loop crossing by \(A(n,r)\).
* The outer source-current crossing is at most an FK outer crossing conditioned on source connection. Its conditioning denominator is at least \(q(6M)\), giving \(A(M,N)/q(6M)\).
* Sourceless crossings are bounded by the same unconditioned FK events.
* The concentration cost is \(C_s/\sqrt K\), with the source's scale separation hypotheses satisfied by the draft's stronger displayed assumptions.

The printed Panis equality in (5.25) need only be a domination for the un-sprinkled current; the draft correctly uses the inequality. The dependence on endpoint weights for complete mixing is acknowledged rather than omitted.

If all radii are proportional to \(n\), \(r^2/m\) grows at least linearly in \(n\). This is an obstruction to that estimate, not a contradiction to possible mixing. The proposed susceptibility denominator would require a lower bound after backbone deletions. Griffiths gives the opposite upper comparison, exactly as stated.

## 9. Review of the proposed residual-field consequence

Suppose \(F\) is real-valued, fixed, local, and odd. Put

\[
R_x=\tau_xF-L(F)\sigma_x.
\]

The two-group factorization and one-source amplitudes imply, uniformly as \(|x|\to\infty\),

\[
K_R(x):=\mathbb E[R_0R_x]=o(G(x)).
\]

For the actual variance normalizer \(b_a=V_\psi(a)^{-1/2}\),

\[
\operatorname{Var}\left(b_a\sum_xR_xf(ax)\right)
\le \varepsilon\,\mathbb E X_a(|f|)^2
+C_{\varepsilon,F,f}\,b_a^2a^{-3}.
\]

The far part uses \(|K_R(z)|\le\varepsilon G(z)\); the finitely many short displacements use Cauchy–Schwarz for the deterministic lattice test coefficients. Since \(b_a^2a^{-3}\asymp\chi_{\lfloor1/a\rfloor}^{-1}\to0\), first take \(a\downarrow0\) and then \(\varepsilon\downarrow0\). This proves full-scale \(L^2\) vanishing for every Schwartz probe, without any field-limit assumption.

There is a direct all-moment improvement. If each \(A_i\) is fixed and odd, put \(B_i=A_i\triangle\{0\}\). Repeated GKS2 toggling gives, even if the translated supports overlap,

\[
0\le
\left\langle\prod_{i=1}^{2m}\sigma_{x_i+A_i}\right\rangle
\le
\left[\prod_{i=1}^{2m}g(B_i)^{-1}\right]
\left\langle\prod_{i=1}^{2m}\sigma_{x_i}\right\rangle.
\]

At each toggle, GKS says \(g(S)g(x_i+B_i)\le g(S\triangle(x_i+B_i))\), and translation invariance makes the denominator \(g(B_i)>0\). Expand a fixed local odd observable in odd monomials and take absolute coefficients. The ordinary Ising pairing bound then yields

\[
\mathbb E\left|b_a\sum_xR_xf(ax)\right|^{2m}
\le C_R^{2m}(2m-1)!!
\left[\mathbb E X_a(|f|)^2\right]^m.
\]

Uniform moments of higher order, together with \(L^2\to0\), give \(L^p\to0\) for every finite \(p\). Hölder gives vanishing of all fixed mixed residual moments. This strengthens the valid residual theorem while preserving the actual microscopic and full-scale scope.

The final written proof uses the still simpler lower bound \(V_\psi(N)\ge cN^3\chi_{\lfloor N/4\rfloor}\), sufficient to kill the finite-displacement contribution for all positive real \(N\to\infty\). The Gaussian moment envelopes, strong-dual convergence, and own-variance normalization argument in its Section 10 were checked directly. The core target quantifies real Schwartz tests; if complex tests are included by convention, split into real and imaginary parts or apply the same absolute-coefficient expansion to the mixed product defining \(|Y|^{2m}\).

The residual argument still does not identify the normalization amplitude or select a unique scaling law for the spin itself.

## Integration record

The reviewed mathematical text was integrated as [local-odd-field-projection.md](local-odd-field-projection.md). Its title and opening summary were updated to expose the final field theorem, and source paths were converted to pinned links. No displayed mathematical assertion was changed during integration.
