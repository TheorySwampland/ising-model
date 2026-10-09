# Contact Hodge representative

Unit: Ising 3.3.7. Batch: 005. Author: lattice_ward.

Status: independently reviewed PASS; see [contact-hodge-review.md](../msg/contact-hodge-review.md). This note constructs a nonlocal representation of the already proved Ward contact score. It does not construct a local stress tensor or settle any missing part of the original spin-field limit.

## 1. Input and convention

Let \(\mu=\mu_{\beta_c}^{\rm f}\) be the exact state in the [problem](../input/problem.md), and use the score
\[
 \rho_j(x)=
 \frac{\sigma_x-m_x}{1-m_x^2}\,
 \frac{\sigma_{x+e_j}-\sigma_{x-e_j}}2,\qquad j=1,2,3.
 \tag{CH1}
\]
The adopted results are LW16--LW30 of [lattice-ward.md](lattice-ward.md), independently reviewed by effective_memory. Its mathematical freeze is SHA256 b7f4ce9fd884c37f6df0d2bd09548b72aaeaaa3dcd3a456ecdcbd5c26a183dc3. Root's later status/link-only version is SHA256 3056b83ac51ba4ca4ee4c056cf628d5e028c6f564e21f62b554f3096a129bbb8; reversing that status edit recovers the reviewed freeze. No new unreviewed theorem is imported.

In particular \(E\rho_j=0\), its cross-covariance
\(C_{j\ell}(z)=E[\rho_j(0)\rho_\ell(z)]\) vanishes for \(|z|_1>1\), and
\[
 \kappa_\rho\sum_xh_x^2
 \le E\left(\sum_xh_x\rho_j(x)\right)^2
 \le 7v_*^{-1}\sum_xh_x^2
 \tag{CH2}
\]
for finite real \(h\). The finite Fourier matrix
\[
 P_{j\ell}(k)=\sum_zC_{j\ell}(z)e^{-ik\cdot z},
 \qquad k\in[-\pi,\pi]^3,
 \tag{CH3}
\]
is continuous and Hermitian nonnegative. Each diagonal \(P_j=P_{jj}\) satisfies \(\kappa_\rho\le P_j\le7/v_*\). Moreover
\[
 P_{j\ell}(0)=\lambda_\rho\delta_{j\ell},\qquad\lambda_\rho>0.
 \tag{CH4}
\]
For example the pointwise bound \(P_j\ge\kappa_\rho\) follows from CH2 by Fourier localization; equivalently the nonnegative quadratic form with symbol \(P_j-\kappa_\rho\) implies that continuous symbol is nonnegative. Thus no unproved density statement is hidden in CH3.

Let \(U_zF(\sigma)=F(\tau_z\sigma)\), with \(U_z\rho_j(0)=\rho_j(z)\). These are commuting unitaries on the complexification of \(L^2(\mu;\mathbb R)\), with joint spectral resolution
\[
 U_z=\int e^{ik\cdot z}\,\mathsf P(dk).
\]
The inner product is conjugate-linear in its first entry. In particular
\[
 \langle\rho_j,\mathsf P(dk)\rho_\ell\rangle
       =P_{j\ell}(k)\frac{dk}{(2\pi)^3}.
 \tag{CH5}
\]
One can see this without identifying a pointwise Fourier transform of a spin sample: every finite polynomial \(\sum_xh_xU_x\rho_j\) has squared norm \(\int|\sum_xh_xe^{ikx}|^2P_j(k)\,dk/(2\pi)^3\), and completion gives the cyclic spectral representation.

Define the bounded spatial divergence
\[
 D:L^2(\mu)^3\longrightarrow L^2(\mu),\qquad
 DK=\sum_i(U_{e_i}-I)K_i.
\]
Then
\[
 D^*F=((U_{-e_i}-I)F)_i,\qquad
 \mathsf E=DD^*=\sum_i(2-U_{e_i}-U_{-e_i}),
 \tag{CH6}
\]
with symbol \(\varepsilon(k)=2\sum_i(1-\cos k_i)\). This is a Laplacian of spatial translations. It is not the heat-bath generator or a Poisson inverse for the physical dynamics.

## 2. Exact nonlocal current and the minimum property

**Theorem 1.** For each score component \(j\), the real current vector
\[
 J_{\cdot j}=\lim_{\delta\downarrow0}
             D^*(\mathsf E+\delta I)^{-1}\rho_j
       \quad\text{in }L^2(\mu)^3
 \tag{CH7}
\]
exists and satisfies
\[
 DJ_{\cdot j}=\rho_j,\qquad
 \sum_i\|J_{ij}\|_2^2
      =\int_{[-\pi,\pi]^3}\frac{P_j(k)}{\varepsilon(k)}
                    \frac{dk}{(2\pi)^3}<\infty.
 \tag{CH8}
\]
It is the unique minimum-\(L^2\)-norm solution among all \(K\in L^2(\mu)^3\) satisfying \(DK=\rho_j\). Every solution has the exact orthogonal decomposition
\[
 K=J_{\cdot j}+K^\perp,\quad DK^\perp=0,\qquad
 \|K\|_{L^2(\mu)^3}^2
  =\|J_{\cdot j}\|_{L^2(\mu)^3}^2+\|K^\perp\|_{L^2(\mu)^3}^2.
 \tag{CH9}
\]

**Proof.** The regularized multiplier for its \(i\)-th component is
\[
 m_i^{(\delta)}(k)=\frac{e^{-ik_i}-1}{\varepsilon(k)+\delta}.
\]
Since \(\sum_i|e^{-ik_i}-1|^2=\varepsilon(k)\), the limiting squared multiplier summed over \(i\) is \(1/\varepsilon(k)\). The density \(P_j\) is bounded. On the Brillouin zone \(\varepsilon(k)\ge c|k|^2\), so \(P_j/\varepsilon\) is integrable in dimension three. Dominated convergence gives an \(L^2(\mu)^3\) limit of the regularizations and the norm formula.

The score spectral measure has a bounded density by CH5, and thus has no atom at \(k=0\). Since this is the only zero of \(\varepsilon\),
\[
 DJ_{\cdot j}^{(\delta)}
   =\mathsf E(\mathsf E+\delta I)^{-1}\rho_j
       \longrightarrow\rho_j\quad\text{in }L^2.
\]
The boundedness of \(D\) permits the limit in CH7. All regularizations are real operators applied to a real field, so their limit is real. Translations give the same divergence identity at every site. Countability of the lattice permits versions for which all these identities hold simultaneously \(\mu\)-almost surely.

If \(DK^\perp=0\), then
\[
 \langle D^*(\mathsf E+\delta I)^{-1}\rho_j,K^\perp\rangle
 =\langle(\mathsf E+\delta I)^{-1}\rho_j,DK^\perp\rangle=0.
\]
Pass to the limit. Thus \(J_{\cdot j}\) is orthogonal to \(\ker D\), and any other solution differs from it by an element of that kernel. This proves CH9 and uniqueness. \(\square\)

Theorem 2 of the Ward note excludes a solution whose three components are all fixed finite-spin local functions. The present solution is therefore a genuinely nonlocal representative. Its existence does not contradict the local no-go: the current is an \(L^2(\mu)\) limit depending on arbitrarily distant spins, not an identity of finite local functions on every configuration.

The formal notation \(D^*\mathsf E^{-1}\rho_j\) refers precisely to CH7. It does not assert that \(\mathsf E^{-1}\rho_j\) itself belongs to \(L^2\); in fact its squared norm would involve \(\int P_j/\varepsilon^2\), which diverges at zero in three dimensions by \(P_j\ge\kappa_\rho\).

## 3. The unavoidable longitudinal spectrum

The current's diagonal spectral densities and their trace are
\[
 \langle J_{ij},\mathsf P(dk)J_{ij}\rangle
   =\frac{|e^{-ik_i}-1|^2}{\varepsilon(k)^2}
             P_j(k)\frac{dk}{(2\pi)^3},
 \qquad
 \sum_i d\nu_{J_{ij}}=\frac{P_j(k)}{\varepsilon(k)}
                     \frac{dk}{(2\pi)^3}.
 \tag{CH10}
\]
For completeness the mixed \(i,\ell\) density is
\(\overline{m_i(k)}m_\ell(k)P_j(k)\), where
\(m_i(k)=(e^{-ik_i}-1)/\varepsilon(k)\) for \(k\ne0\).

For every other solution \(K\), minimum cost holds on each spectral set, not only after integrating over the whole torus:
\[
 \sum_i d\nu_{K_i}
   =\frac{P_j(k)}{\varepsilon(k)}\frac{dk}{(2\pi)^3}
      +\sum_i d\nu_{K_i-J_{ij}}.
 \tag{CH11}
\]
Indeed every common spectral projection commutes with \(D,D^*\) and \(\mathsf E\). It preserves both the kernel and the closure of the range of \(D^*\), so the orthogonality in CH9 remains true after applying any such projection. The squared-norm identity on every Borel set is CH11.

By CH4 and \(\varepsilon(k)=|k|^2+O(|k|^4)\), the minimal trace density is asymptotic to \(\lambda_\rho/|k|^2\) at zero. More quantitatively, for a Euclidean momentum ball \(B_r\) with \(r\downarrow0\),
\[
 \sum_i\|\mathsf P(B_r)K_i\|_2^2
 \ge \frac{\lambda_\rho}{2\pi^2}r+o(r),
 \tag{CH12}
\]
with equality for the minimum current. The constant follows from
\(\int_{|k|\le r}|k|^{-2}\,dk/(2\pi)^3=r/(2\pi^2)\).

In particular no solution can have absolutely summable spatial autocovariance for all three current components. First subtract the three means of such a candidate \(K\); constants have zero divergence, so the centered current still solves the same equation. Summability would then give bounded continuous spectral densities, whose mass on \(B_r\) is \(O(r^3)\), contradicting CH12. This observation is weaker than the finite-local no-go: a local observable in a critical state need not have summable covariance. The local obstruction is still the separately proved Walsh argument.

## 4. Extension of the Ward source theorem to square-summable coefficients

The Hodge kernel is not Schwartz and is not assumed to be absolutely summable. A useful precise replacement is the following extension of the already reviewed diffuse-source result.

For real \(h=(h_x^j)\in\ell^2(\mathbb Z^3;\mathbb R^3)\), the sum
\[
 W(h)=\sum_{x,j}h_x^j\rho_j(x)
 \tag{CH13}
\]
is defined by finite truncation in \(L^2\). Existence follows from the bounded matrix density in CH3. It satisfies the same subGaussian estimate as LW27:
\[
 E e^{tW(h)}
 \le\exp\left(t^2v_*^{-2}
                    \sum_x\Big(\sum_j|h_x^j|\Big)^2\right),
 \quad t\in\mathbb R.
 \tag{CH14}
\]
To justify this extension, apply LW27 to finite truncations, extract an almost-sure convergent subsequence from their \(L^2\) convergence, and use Fatou. The estimate also applies to a difference of two coefficient sequences. It therefore gives
\[
 \|W(h)-W(\widetilde h)\|_{L^p}
       \le C_{p,\beta}\|h-\widetilde h\|_{\ell^2}
       \quad(1\le p<\infty).
 \tag{CH15}
\]

Consequently the Ward Gaussian and slow-source factorization statements remain true for \(\ell^2\) coefficient families satisfying
\[
 \sup_a\|h_a\|_2<\infty,\qquad
 \sup_{x,j}|h_{a,x}^j|\longrightarrow0,\qquad
 EW(h_a)^2\longrightarrow V.
 \tag{CH16}
\]
One rigorous reduction is to choose for each \(a\) a finite truncation with \(\ell^2\) error at most \(a\). Its maximum cannot increase. The variance changes by \(o(1)\), so the reviewed finite-source CLT applies to the truncations; CH15 transfers the laws and all moments to the original family. The same truncation and the characteristic-function Lipschitz bound transfer LW29 when finitely many slow linear spin sources remain \(\ell^1\) at every fixed \(a\), as required there, and their coefficient \(\ell^2\) norms tend to zero. Only the Ward/Hodge source class has been extended to \(\ell^2\); no corresponding extension of an arbitrary spin sum is asserted. No uniform spatial cutoff, unproved decay rate, or new conditional-CLT theorem is assumed.

## 5. Gaussian Hodge limit with the non-Schwartz tail controlled

For real Schwartz tests \(g_{ij}\), define
\[
 \mathcal J_a(g)=a^{5/2}\sum_{x,i,j}g_{ij}(ax)\,U_xJ_{ij}.
 \tag{CH17}
\]
At each fixed \(a>0\), this is an absolutely convergent series in \(L^2(\mu)\), because the test coefficients are in \(\ell^1\) and each \(J_{ij}\) is in \(L^2\).

Use \(\widehat g(p)=\int_{\mathbb R^3}e^{ip\cdot u}g(u)\,du\). Poisson summation gives
\[
 G_{a,ij}(k):=a^{5/2}\sum_xg_{ij}(ax)e^{ikx}
     =a^{-1/2}\sum_{n\in\mathbb Z^3}
             \widehat g_{ij}((k+2\pi n)/a).
 \tag{CH18}
\]
Let
\[
 F_{a,j}(k)=\sum_i m_i(k)G_{a,ij}(k),\qquad
 m_i(k)=\frac{e^{-ik_i}-1}{\varepsilon(k)}.
 \tag{CH19}
\]
Set its value at zero arbitrarily; this is a Lebesgue null set. By Fourier-Plancherel there is an \(\ell^2\) coefficient vector \(h_a\) with \(\widehat h_{a,j}=F_{a,j}\), and
\[
 \mathcal J_a(g)=W(h_a)\quad\text{in }L^2.
 \tag{CH20}
\]
For justification, finite trigonometric polynomials approximate each \(F_{a,j}\) in \(L^2(dk)\); the bounded density CH3 transfers that approximation to the score space. On the other hand a finite truncation of the \(\ell^1\) sum in CH17 approximates \(G_{a,ij}\) uniformly, and \(m_i\in L^2(dk)\), giving the same limit. The coefficients are real since \(F_{a,j}(-k)=\overline{F_{a,j}(k)}\).

Here is explicit control of the aliases and the low-frequency singularity. On the torus,
\[
 |m_i(k)|\le C|k|^{-1}.
\]
For any \(M>3\), the nonzero aliases in CH18 satisfy
\[
 \sup_{k\in[-\pi,\pi]^3}
 \sum_{n\ne0}|\widehat g_{ij}((k+2\pi n)/a)|
       \le C_{g,M}a^M,\qquad0<a\le1.
 \tag{CH21}
\]
Indeed \(|k+2\pi n|\ge c|n|\) for \(n\ne0\), and the Schwartz Fourier bound is summable over \(n\). Thus the alias contribution to \(F_a\) tends to zero in both \(L^1\) and \(L^2\).

The principal term obeys
\[
 \|F_a\|_{L^2(dk)}\le C_g,\qquad
 \|F_a\|_{L^1(dk)}\le C_g a^{3/2}.
 \tag{CH22}
\]
The first bound follows by \(k=ap\) from
\(a^{-1}\int |k|^{-2}|\widehat g(k/a)|^2\,dk\);
the second from
\(a^{-1/2}\int |k|^{-1}|\widehat g(k/a)|\,dk\).
The required integrals at \(p=0\) are finite in dimension three, and Schwartz decay controls large \(p\). Equation CH21 gives smaller errors in both bounds. Therefore
\[
 \|h_a\|_{\ell^2}\le C_g,\qquad
 \|h_a\|_{\ell^\infty}\le C_g a^{3/2}.
 \tag{CH23}
\]

Define
\[
 \mathcal L_j(p)=-i\sum_i
                  \frac{p_i}{|p|^2}\widehat g_{ij}(p).
\]
Then
\[
 E\mathcal J_a(g)^2\longrightarrow
 V(g):=\lambda_\rho\int_{\mathbb R^3}
                 \sum_j|\mathcal L_j(p)|^2\frac{dp}{(2\pi)^3}.
 \tag{CH24}
\]
In fact \(a\,m_i(ap)\to-ip_i/|p|^2\), and \(P(ap)\to\lambda_\rho I\). After rescaling the principal term of the variance integral, the integrand is bounded by
\(C|p|^{-2}\sum_{ij}|\widehat g_{ij}(p)|^2\), an integrable function. Extend it by zero outside the expanding rescaled torus and use dominated convergence. The aliases vanish by CH21--CH22 and the boundedness of \(P\).

Equations CH16, CH20, CH23 and CH24 prove
\[
 \boxed{\mathcal J_a(g)\Longrightarrow N(0,V(g)).}
 \tag{CH25}
\]
Real linear combinations give joint convergence for every finite family of Schwartz tests of the current. Equation CH14 supplies uniform exponential tails and therefore convergence of all their mixed moments. \(V(g)\) is allowed to vanish, for example for a divergence-free test column.

The limiting Gaussian functional is the Hodge image
\[
 \mathcal J_{ij}=-\partial_i(-\Delta)^{-1}\mathcal W_j,
 \tag{CH26}
\]
where the \(\mathcal W_j\) are independent white noises of intensity \(\lambda_\rho\). This notation is defined through Schwartz testing: \(\mathcal J_{ij}(g)=\mathcal W_j(\partial_i(-\Delta)^{-1}g)\). That test is generally not Schwartz but belongs to \(L^2(\mathbb R^3)\), as the integrability in CH24 proves, so the white-noise evaluation is well-defined.

The sign and power in CH26 agree with the exact lattice divergence. With
\(D_{i,-}^ag(u)=[g(u)-g(u-ae_i)]/a\),
\[
 a^{3/2}\sum_xg(ax)\rho_j(x)
  =-\sum_i a^{5/2}\sum_x(D_{i,-}^ag)(ax)\,U_xJ_{ij}.
 \tag{CH27}
\]
In the continuum this is \(\sum_i\partial_i\mathcal J_{ij}=\mathcal W_j\), because \(-\sum_i\partial_i^2(-\Delta)^{-1}=I\). Convergence of \(D_{i,-}^ag\) to \(\partial_i g\) in Schwartz seminorms, and the uniform bounds CH22--CH24, justify this consistency check at the test level.

By the extended slow-source factorization, every limiting finite vector of target spin fields is independent of this Gaussian current vector. The deterministic target coefficients obey the required vanishing \(\ell^2\) norm for \(\Delta<3/2\). As with the Ward source statement, no spin convergence or bound on its variance is thereby proved; mixed moments with spin limits additionally require their uniform integrability.

## 6. Scope and source record

This note proves an exact minimum-norm nonlocal solution of a spatial divergence equation and a Gaussian limit of that representation for all finite Schwartz test families, with all mixed moments. It does not claim strong-\(\mathcal S'\) convergence, construct a local stress tensor, or identify a new physical field of the Ising conformal theory.

The static construction deliberately distinguishes \(D^*\mathsf E^{-1}\rho\), which exists in \(L^2\) in dimension three, from the scalar potential \(\mathsf E^{-1}\rho\), which does not. The trace spectral cost is unavoidable in the class of translation-covariant \(L^2(\mu)\) currents on this probability space. Enlarging the class by auxiliary randomness is not needed or asserted.

The sole nontrivial Ising inputs are the already independently reviewed Ward covariance, positivity, conditional-centering limit, and parity exponential bound. The rest is proved here by bounded-operator Hilbert-space orthogonality, translation spectral calculus, Fourier-Plancherel, Poisson summation, and explicit integrability estimates. No additional peer theorem or external continuum CFT premise is adopted. No numerical test was run; the issue is analytic and the existing Ward finite algebra was not repeated.

