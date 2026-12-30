# A Gaussian window for the FK cancellation benchmark

**Unit:** Ising 3.3.7.  
**Batch:** 003.  
**Author:** root.  
**Status:** proved finite-model asymptotics; an obstruction to a graph-uniform inference, not a theorem about the prescribed three-dimensional scaling limit.

## 1. Purpose and exact model

The [cluster/Stein manuscript](cluster-stein.md) uses a Curie–Weiss family to test whether a large ordinary FK cluster forces a positive standardized fourth deficit. This note proves its magnetization input independently and gives its leading fourth deficit. All couplings below are genuine positive pair Ising couplings, but the graphs are complete and vary with the parameter. They are not the fixed nearest-neighbor cubic lattice of [the problem](../input/problem.md).

Fix
\[
 \frac13<\alpha<\frac12,\qquad
 \delta_n=n^{-\alpha},\qquad \beta_n=1-\delta_n,
 \qquad J_{ij}=\frac{\beta_n}{n}\quad(i\ne j).
 \tag{MC1}
\]
The spin measure has density proportional to
\(\exp(\sum_{i<j}J_{ij}\sigma_i\sigma_j)\), with zero external field. Put
\[
 M_n=\sum_{i=1}^n\sigma_i,\quad
 s_n=\sqrt{n/\delta_n},\quad X_n=M_n/s_n,
 \quad V_n=E M_n^2,\quad Y_n=M_n/\sqrt{V_n}.
 \tag{MC2}
\]
The two roles of the window in MC1 are distinct. The Gaussian calculation needs \(n\delta_n^2\to\infty\), here \(\alpha<1/2\). Conditional on a typical magnetization, the FK majority graph lies outside its random-graph critical window because \(\alpha>1/3\). The latter step and its primary random-graph input are proved and recorded in the companion manuscript.

### Proposition MC

For MC1–MC2, \(X_n\) and \(Y_n\) converge to a standard Gaussian in distribution and in every fixed absolute moment. More precisely, if
\[
 \eta_n=\frac1{n\delta_n^2}=n^{2\alpha-1},
\]
then
\[
 E X_n^2=1-\eta_n+o(\eta_n),\qquad
 E X_n^4=3-8\eta_n+o(\eta_n),
 \tag{MC3}
\]
and hence
\[
 V_n\sim n/\delta_n,\qquad
 D_n:=3-EY_n^4=2\eta_n+o(\eta_n)\longrightarrow0.
 \tag{MC4}
\]
For every fixed \(t\ge0\), the exponential moments \(E e^{t|X_n|}\) are bounded uniformly in all sufficiently large \(n\), and converge to the corresponding Gaussian moment. No claim about the Gaussian-threshold quadratic moment \(E e^{Y_n^2/2}\) follows from this assertion.

## 2. Exact weights and domination

The admissible magnetizations are \(m\in\{-n,-n+2,\ldots,n\}\). Removing the spin-independent factor \(e^{-\beta_n/2}\), their unnormalized weights are exactly
\[
 w_n(m)=\binom n{(n+m)/2}\exp\!\left(\frac{\beta_n m^2}{2n}\right).
 \tag{MC5}
\]
Define
\[
 I(u)=\frac{1+u}{2}\log(1+u)+\frac{1-u}{2}\log(1-u),
 \quad C_n=2^n\sqrt{\frac2{\pi n}},\quad u=m/n.
\]
The endpoint convention is \(0\log0=0\). Taylor expansion, or integration of \(I''(u)=(1-u^2)^{-1}\), gives
\[
 I(u)=\frac{u^2}{2}+\frac{u^4}{12}+\frac{u^6}{30}+\cdots,
 \qquad I(u)-u^2/2\ge u^4/12
 \quad (|u|\le1).
 \tag{MC6}
\]
Stirling's formula, with its uniform remainder when both factorial arguments are at least \(n/4\), gives
\[
 \frac{w_n(m)}{C_n}
 =(1-u^2)^{-1/2}(1+O(n^{-1}))
 \exp\!\left[-\frac{x^2}{2}-n\{I(u)-u^2/2\}\right],
 \quad x=m/s_n,
 \tag{MC7}
\]
uniformly on \(|m|\le n/2\). In particular the right side is bounded by \(C e^{-x^2/2}\), with an absolute constant for all sufficiently large \(n\).

On the remaining sites, the elementary binomial entropy bound
\(\binom n{(n+m)/2}\le2^n e^{-n I(u)}\) and MC6 imply
\[
 w_n(m)\le2^n e^{-n/192}\qquad (|m|>n/2).
 \tag{MC8}
\]
The discarded factor \(e^{-\delta_n m^2/(2n)}\) is at most one. Thus these at most \(n+1\) sites contribute an exponentially small amount even after multiplication by any fixed power of \(|m|/s_n\), or by \(e^{t|m|/s_n}\) for fixed \(t\). Here \(n/s_n=o(n)\).

For bounded \(x\), the correction in MC7 satisfies
\[
 n\{I(u)-u^2/2\}=\frac{x^4}{12n\delta_n^2}+o(1)\longrightarrow0,
\]
uniformly on compact sets. The magnetization mesh in the \(x\) coordinate is \(2/s_n\); its possible parity shift is immaterial. Dominated Riemann sums using MC7–MC8 prove
\[
 \frac{\sum_m w_n(m)}{C_n(s_n/2)}\longrightarrow\sqrt{2\pi},
 \qquad \sum_m w_n(m)\sim2^n\delta_n^{-1/2}.
 \tag{MC9}
\]
The same argument with \(x^k\), \(|x|^p\), or \(e^{t|x|}\) inserted proves the asserted Gaussian limits and uniform integrability. This is a direct calculation of the actual spin law, independent of a fourth-moment criterion.

## 3. First correction and the normalized deficit

The leading correction in MC3 must be computed before replacing the variance by its asymptotic equivalent. Write
\[
 \zeta_n=(n\delta_n)^{-1},\qquad
 \theta_n=(n^2\delta_n^3)^{-1}.
\]
On \(|u|\le1/2\), the series in MC6 has a remainder bounded by \(C u^6\). Consequently
\[
 0\le n\{I(u)-u^2/2\}-\eta_nx^4/12\le C\theta_n x^6.
\]
The inequalities \(|e^{-A}-e^{-B}|\le |A-B|\) for \(A,B\ge0\), and \(|e^{-B}-1+B|\le B^2/2\), show that MC7 differs from
\[
 e^{-x^2/2}\left(1-\frac{\eta_n x^4}{12}\right)
 \tag{MC10}
\]
by an error whose absolute value is at most
\[
 C e^{-x^2/2}
 \left(\zeta_n x^2+n^{-1}+\theta_n x^6+\eta_n^2 x^8\right).
 \tag{MC11}
\]
In this estimate the prefactor in MC7 is uniformly bounded, and its difference from one is \(O(u^2+n^{-1})\). Each term in MC11, after multiplication by any fixed polynomial and summation with the mesh factor, is \(o(\eta_n)\):
\[
 \zeta_n/\eta_n=\delta_n\to0,\quad
 (n\eta_n)^{-1}=\delta_n^2\to0,\quad
 \theta_n/\eta_n=(n\delta_n)^{-1}\to0,\quad \eta_n\to0.
\]
The mesh error for a fixed Gaussian-weighted polynomial is \(O(s_n^{-1})\), by the elementary Riemann-sum estimate using the integral of its absolute derivative. It is also \(o(\eta_n)\), since
\[
 s_n^{-1}/\eta_n=n^{(1-5\alpha)/2}\longrightarrow0
 \quad\text{for the window MC1}.
\]
The far tail MC8 and the Gaussian tail outside \(|x|\le n/(2s_n)\) are negligible at this order. Therefore, writing \(Z\) for a standard Gaussian,
\[
 E X_n^k
 =\frac{E Z^k-(\eta_n/12)E Z^{k+4}+o(\eta_n)}
        {1-(\eta_n/12)E Z^4+o(\eta_n)}
 \tag{MC12}
\]
for every fixed nonnegative integer \(k\). Taking \(k=2,4\) gives MC3 because the relevant Gaussian moments are \(1,3,15,105\). Finally
\[
 EY_n^4=\frac{3-8\eta_n+o(\eta_n)}{(1-\eta_n+o(\eta_n))^2}
        =3-2\eta_n+o(\eta_n).
\]
This proves MC4 and Proposition MC.

## 4. What this supplies to the FK calculation

For the uniform normalized source, each vertex coefficient is
\(a_i=V_n^{-1/2}\to0\). If \(W_C=|C|/\sqrt{V_n}\) are the ordinary Edwards–Sokal FK cluster masses, put \(S_2=\sum_C W_C^2\) and \(S_4=\sum_C W_C^4\). Independently coloring the clusters gives the exact statements
\[
 ES_2=1,\qquad
 E S_2^k\le E Y_n^{2k},\qquad
 D_n=2ES_4-3\operatorname{Var}(S_2).
 \tag{MC13}
\]
The middle inequality is conditional Jensen, applied to \((Y_n^2)^k\). Proposition MC therefore supplies uniformly bounded moments of every fixed order for \(S_2\). This is the uniform-integrability input needed to transfer a high-probability giant-size theorem; no unproved FK moment estimate is inserted.

The companion [cluster/Stein proof](cluster-stein.md) completes the inference
\[
 ES_4\longrightarrow3,\qquad \operatorname{Var}(S_2)\longrightarrow2,
 \quad D_n\longrightarrow0,
\]
and identifies the non-Gaussian FK endpoint Palm law whose uniform cluster chord nevertheless has a Gaussian limit. That inference additionally uses a precise Erdős–Rényi giant theorem. MC13 by itself does not prove it.

## 5. Provenance and limitations

Curie–Weiss Gaussian limits are classical; no novelty is claimed for this general mechanism. Before using the example, root checked the definitions and the Gaussian argument in Section 4 of the equal-status unit Ising 3.3.5, [mean-field-native-mass-gap.md](https://github.com/TheorySwampland/ising-model/blob/dcf15c53ab9b5da2c509c1e71ac56d37c896b5ef/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/mean-field-native-mass-gap.md), blob `256e5d1b548e9b562d443330f314ee0646072369`. Its coupling is specified by \(\tanh K_n=(1-\varepsilon_n)/n\), and its Gaussian regime is \(n\varepsilon_n^2\to\infty\). It uses the Hubbard Gaussian mixture and studies native/current components. Its stronger observation-process condition \(n\varepsilon_n^3\to\infty\) does not hold in our window \(\alpha>1/3\). Those process or current-component conclusions are not imported here.

This note gives a separate binomial proof for the exact coupling MC1, including the first normalized fourth-deficit correction. The new use in this batch concerns ordinary FK clusters and their zero-bias Palm law; the related current construction in the peer unit is credited rather than conflated with it. No peer file was modified, and no literature-wide priority claim is made.

The example rules out a proposed bound asserted for all finite ferromagnetic pair Ising models if that bound forces a positive fourth deficit merely from a positive ordinary FK fourth mass. It does not disprove a bound using the fixed cubic geometry, critical spatial input, or additional control of \(\operatorname{Var}(S_2)\). All requirements of the original three-dimensional conformal-limit problem remain outstanding.
