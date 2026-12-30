# Mixed cavity response at the original fourth-deficit scale

Unit: **Ising 3.3.6**. Research increment: **B41 candidate**, 2026-10-13. Author: Lacia. **Author-checked derivation; independent review pending.** This publication preserves the completed B41 candidate; it is not an adoption as independently reviewed work. The complete original critical non-Gaussian conformal-limit problem remains open.

The starting snapshot is main `1b726e87feb0cf8c3c62e7b1fb2874d9e1ce5d7b`. The specific open interface is OHT20 in [the saved cavity checkpoint](batch40-high-load-tail/checkpoint-02-cavity-direction-and-geometric-cost.md): controlling a mixed source/cut cumulant and replacing a fixed-root Taylor remainder by a uniform finite-field estimate. That checkpoint is research history outside B40's adopted OHT1–11. This increment derives its own mixed-field result; it does not retroactively certify that checkpoint or any pending NS/BG manuscript.

## 1. Result and notation

On a finite free zero-field ferromagnetic Ising graph, write
\[
 M_a=\sum_xa_x\sigma_x,\qquad
 K(a,b,c,d)=-\operatorname{cum}(M_a,M_b,M_c,M_d).
 \tag{MC1}
\]
Sources in an argument of the form \(K(a,b,c,d)\) are deterministic. Unless explicitly stated otherwise they have nonnegative real coefficients. Repeated physical sites are included by multilinearity. The cumulant is the actual normalized fourth cumulant, without a source-current change of law. The same K notation is used for the associated spin sums; for example, K_H(M_H,T,T,T) is minus their joint cumulant.

Two conclusions will be proved:
\[
 0\le K(a,b,c,d)
 \le\bigl[K(a,a,a,a)K(b,b,b,b)K(c,c,c,c)K(d,d,d,d)\bigr]^{1/4},
 \tag{MC2}
\]
and, for two possibly different sources \(M=M_a\), \(T=M_b\),
\[
 m(t)=\frac{\langle M e^{tT}\rangle_0}{\langle e^{tT}\rangle_0},\quad
 B=\langle MT\rangle_0,\quad K_{13}=K(a,b,b,b),
\]
\[
 \boxed{\quad
 \frac{tB}{1+t^2K_{13}/(6B)}\le m(t)\le tB,\qquad
 0\le tB-m(t)\le\frac{t^3K_{13}}6,
 \quad t\ge0,\quad B>0.\quad}
 \tag{MC3}
\]
The derivative also satisfies
\[
 \boxed{\quad 0\le B-m'(t)\le\frac{t^2K_{13}}2.\quad}
 \tag{MC4}
\]
When \(B=0\), \(m=K_{13}=0\); MC3 is interpreted without its division by B. These are all-amplitude bounds, not formal series assertions.

In the prescribed critical cubic model, let
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 M_R=\sum_x w_R(x)\sigma_x,\quad V_R=\langle M_R^2\rangle,
 \quad \delta_R=\frac{3V_R^2-\langle M_R^4\rangle}{2V_R^2}.
 \tag{MC5}
\]
The notation V_R is the same full-source variance called C_R in MR. Every real \(R\ge1\) is allowed. For any finite removed set K, take the actual zero-field free state on \(H=\mathbb Z^3\setminus K\). Let \(M_H=\sum_{x\in H}w_R(x)\sigma_x\), and let T be any nonnegative finitely supported spin source on H. Put
\[
 Q=\langle T^2\rangle_H,\quad
 r=\frac{\langle M_HT\rangle_H}{\sqrt{V_RQ}},\qquad
 \widehat m_H(s)=\frac{\langle M_H e^{sT/\sqrt Q}\rangle_H}
  {\sqrt{V_R}\langle e^{sT/\sqrt Q}\rangle_H}.
 \tag{MC6}
\]
If \(Q>0\), then \(0\le r\le1\) and
\[
 \boxed{\quad
 0\le sr-\widehat m_H(s)\le\frac{s^3}{3}\delta_R^{1/4},\qquad
 0\le r-\widehat m_H'(s)\le s^2\delta_R^{1/4},\qquad s\ge0.
 \quad}
 \tag{MC7}
\]
The constants are independent of K, T, its support size, its multiplicities, and R. The normalization \(V_R\) is the original full-state Gaussian-source variance. The field normalization \(Q\) is the true variance of T in the hole state, not an assertion that Q is bounded. MC7 is the new application to OHT20.

## 2. The exact input behind the mixed inequality

The external input is Ding–Song–Sun, [Corollary 1.3, equation (1.4), fixed arXiv v2](https://arxiv.org/html/2107.09243v2): on each finite ferromagnetic Ising graph and at every real, possibly mixed-sign, field g,
\[
 \operatorname{Cov}_g(\sigma_i,\sigma_j)\le\langle\sigma_i\sigma_j\rangle_0.
 \tag{MC8}
\]
Only this finite statement is used. No high-temperature mixing estimate, infinite susceptibility normalization, or concavity at a nonzero field is imported. The paper explicitly warns that the stronger global concavity statement fails.

For fixed i,j and an arbitrary signed real vector u, consider the field \(g=tu\). The left side of MC8 is analytic and has a maximum at \(t=0\). Its second derivative there is the fourth cumulant:
\[
 \sum_{k,l}u_ku_l\operatorname{cum}_0(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\le0.
\]
Hence, for each fixed i,j, the matrix
\[
 \bigl[-\operatorname{cum}_0(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\bigr]_{k,l}
\]
is positive semidefinite. Multiplying by \(a_i b_j\ge0\) and summing proves that \(K(a,b,\cdot,\cdot)\) is a positive-semidefinite bilinear form for each nonnegative a,b. Consequently
\[
 |K(a,b,c,d)|^2\le K(a,b,c,c)K(a,b,d,d)
 \tag{MC9}
\]
for arbitrary signed c,d. This is a fixed-pair slice statement. It is not a claim that the fourth tensor, flattened on arbitrary signed pair arrays, is positive semidefinite.

For two nonnegative sources a,b abbreviate
\[
 A=K(a^4),\ B_1=K(a^3,b),\ C=K(a^2,b^2),\
 D=K(a,b^3),\ E=K(b^4).
\]
The conventional notation \(K(a^4)\) means four arguments equal to a. MC9 in the three slices (a,a), (a,b), and (b,b) gives respectively
\[
 B_1^2\le AC,\qquad C^2\le B_1D,\qquad D^2\le CE.
\]
Here \(C\ge0\). If \(C>0\), combining the inequalities gives
\(C^4\le B_1^2D^2\le AC^2E\), so \(C\le\sqrt{AE}\). If C is zero, this conclusion is immediate and the other two inequalities force \(B_1=D=0\). Thus
\[
 K(a^2,b^2)\le\sqrt{K(a^4)K(b^4)},\qquad
 |K(a,b^3)|\le K(a^4)^{1/4}K(b^4)^{3/4}.
 \tag{MC10}
\]
All zero diagonal cases are included in this argument.

For four nonnegative sources, apply MC9 first in the (a,b) slice. Its first diagonal factor is \(K(a,b,c,c)=K(c,c,a,b)\); applying MC9 in the (c,c) slice and then MC10 bounds it by
\[
 K(c^4)^{1/2}[K(a^4)K(b^4)]^{1/4}.
\]
Use the analogous bound with d for the second diagonal factor. Taking the square root yields the absolute-value bound in MC2. Nonnegativity for four nonnegative sources follows from the entrywise zero-field fourth-Ursell sign. The finite clock proof of that sign and of the required raw coupling order is reconstructed in Section 7 below with its original Defect attribution.

## 3. A marked magnetization is positive-real

This step treats different detector and field sources. Applying the diagonal product for \(\log\langle e^{tT}\rangle\) and replacing its derivative by a detector M would not justify it.

First recall the finite multivariate Lee–Yang nonvanishing property. A short disk-contraction derivation is included to specify precisely the real-weight scope, following the classical Lee–Yang/Asano argument also reconstructed in [MR Lemma 2.1](batch15-spatial-magnetic-response.md).

If \(F(z_1,z_2)=a+bz_1+cz_2+dz_1z_2\) has no zero in the open bidisk, then, for \(|z_1|<1\),
\(|a+bz_1|\ge|c+dz_1|\). Integrating the squared inequality on \(|z_1|=\rho\), and doing the same with the two variables interchanged, gives
\[
 |a|^2+\rho^2|b|^2\ge|c|^2+\rho^2|d|^2,\qquad
 |a|^2+\rho^2|c|^2\ge|b|^2+\rho^2|d|^2.
\]
Letting \(\rho\uparrow1\) after addition gives \(|a|\ge|d|\), with \(a\ne0\). The contracted polynomial \(a+dz\) is therefore nonvanishing in the disk. Additional variables can be fixed in their disks throughout this argument.

For an edge coupling J≥0, its incidence-variable factor is
\[
 1+q(z_1+z_2)+z_1z_2,\qquad q=e^{-2J}\in(0,1].
\]
It is bidisk-nonvanishing because
\(|1+qz|^2-|q+z|^2=(1-q^2)(1-|z|^2)\ge0\), while \(1+qz\ne0\). Take one such factor per edge, with distinct incidence variables. Repeatedly contract all incidence variables at each vertex. An isolated vertex contributes \(1+z_i\). The resulting multiaffine fugacity polynomial, up to a positive scalar, is
\[
 P(\boldsymbol z)=\sum_\sigma e^{\sum J_{ij}\sigma_i\sigma_j}
                          \prod_{i:\sigma_i=-1}z_i,
\]
and it is nonvanishing when all \(|z_i|<1\). Substituting \(z_i=e^{-2h_i}\) proves nonvanishing for \(\Re h_i>0\).

Fix all such fields except \(h_i\). Write \(P=A_i+B_i z_i\). Disk nonvanishing includes \(z_i=0\), so \(A_i\ne0\), and it forces \(|B_i/A_i|\le1\). Therefore
\[
 \langle\sigma_i\rangle_{\boldsymbol h}
 =\frac{1-(B_i/A_i)e^{-2h_i}}{1+(B_i/A_i)e^{-2h_i}},\qquad
 \Re\langle\sigma_i\rangle_{\boldsymbol h}>0.
 \tag{MC11}
\]
The displayed half-plane conclusion is just
\(\Re[(1-z)/(1+z)]=(1-|z|^2)/|1+z|^2>0\) for \(|z|<1\).

If every field-source coefficient \(b_i>0\), put \(h_i=zb_i\). For \(\Re z>0\), nonnegative summation of MC11 shows that the marked response m(z) is holomorphic and has nonnegative real part. Zero coefficients of b are permitted by replacing \(b_i\) by \(b_i+\varepsilon\). On compact subsets, the finite numerator and denominator converge locally uniformly as \(\varepsilon\downarrow0\). The limiting denominator is not identically zero, since it is strictly positive on the positive real axis. Hurwitz's theorem thus makes it zero-free on the open right half-plane, and the marked responses converge there locally uniformly. Their real parts remain nonnegative.

Spin reversal makes m odd and m(0)=0, and reality of the coefficients gives \(m(\overline z)=\overline{m(z)}\). The response is analytic in a neighborhood of zero. These conclusions include source coordinates equal to zero and detectors with support different from the field support.

## 4. The positive measure and its normalization

Use the classical one-variable Herglotz–Nevanlinna representation and uniqueness, in the form recalled in [Nedic, equation (1.1) and Theorem 2.3 at n=1](https://arxiv.org/html/2102.08031v1). Absorb the convention's factor \(1/\pi\) into the positive measure.

The function \(\mathfrak h(\zeta)=i m(-i\zeta)\) is holomorphic on the upper half-plane with nonnegative imaginary part. Thus
\[
 \mathfrak h(\zeta)=\alpha+b_0\zeta+
 \int_{\mathbb R}\left(\frac1{x-\zeta}-\frac{x}{1+x^2}\right)d\nu(x),
 \quad \alpha\in\mathbb R,\ b_0\ge0,\ \nu\ge0,
 \quad\int\frac{d\nu(x)}{1+x^2}<\infty.
\]
Reality of m gives \(\mathfrak h(-\overline\zeta)=-\overline{\mathfrak h(\zeta)}\). Uniqueness, applied to the reflected measure, forces \(\alpha=0\) and ν even. At \(\zeta=it\), \(t>0\), its imaginary part therefore gives
\[
 \frac{m(t)}t=b_0+\int_{\mathbb R}\frac{d\nu(x)}{x^2+t^2}.
\]
Since \(m(t)/t\to m'(0)=B<\infty\), monotone convergence shows that \(\nu(\{0\})=0\) and
\(b_0+\int_{x\ne0}x^{-2}d\nu=B\). Define a finite positive measure μ on \([0,\infty)\) by adding mass \(b_0\) at zero and pushing \(x^{-2}d\nu(x)\) forward under \(x\mapsto x^{-2}\). This yields the marked Stieltjes representation
\[
 \boxed{\qquad
 m(t)=t\int_{[0,\infty)}\frac{d\mu(r)}{1+t^2r},\qquad
 \mu([0,\infty))=B.
 \qquad}
 \tag{MC12}
\]
Keeping the possible atom at zero avoids a hidden finite-volume assumption when passing to limits. In a finite model it is zero because m is bounded on the positive axis. Its value is irrelevant to the inequalities.

The exact difference quotient is
\[
 \frac{B-m(t)/t}{t^2}=\int\frac{r}{1+t^2r}\,d\mu(r).
\]
On the other hand the genuine fixed-model Taylor expansion is
\(m(t)=Bt-K_{13}t^3/6+O(t^5)\). Monotone convergence in the last integral proves
\[
 \boxed{\qquad \int r\,d\mu(r)=K_{13}/6.\qquad}
 \tag{MC13}
\]
The expansion is used only to identify one moment at a fixed model, before any varying geometry or scale is introduced. MC12–13 then control every positive t. No bound on a scale-dependent Taylor remainder is assumed.

When desired, repeating the exact finite geometric-series identity in MC12 identifies higher moments from the higher odd Taylor coefficients. The nonnegative Hankel matrices tested in the accompanying calibration come from those moments. No higher moment is required for MC3–7.

## 5. All-amplitude mean and covariance control

If B>0, Jensen's inequality for the convex function \(r\mapsto(1+t^2r)^{-1}\), applied to \(\mu/B\), gives the lower bound in MC3. Its upper bound follows by replacing the denominator in MC12 by one. Furthermore,
\[
 tB-m(t)=t^3\int\frac{r}{1+t^2r}\,d\mu(r)
               \le t^3K_{13}/6.
\]
If B=0, the positive measure μ vanishes; this proves the stated zero case without division by B.

Differentiation of MC12 at each positive t is justified by the finite mass of μ, because
\(|(1-t^2r)/(1+t^2r)^2|\le1\). Thus
\[
 B-m'(t)
 =\int\frac{t^2r(3+t^2r)}{(1+t^2r)^2}\,d\mu(r).
\]
The integrand is nonnegative and at most \(3t^2r\), proving MC4 using MC13. At zero the result follows by continuity. The physical derivative is \(m'(t)=\operatorname{Cov}_{tT}(M,T)\ge0\) by ferromagnetic association and the nonnegative source coefficients. The argument does not differentiate an unrelated upper bound for m; it differentiates the exact positive-measure formula.

## 6. Free-hole passage and the original deficit

For a fixed finite K, exhaust H by finite induced sets, always using their free zero-field Ising laws at the original coupling \(\beta_c\). Start with fixed finite supports for M and T. The finite free correlation limits identify every needed moment. They also identify the tilted quantities because T is bounded: its exponential, and its products with finitely supported spin observables, are bounded cylinder functions for each fixed real t.

Next restore the full nonnegative Gaussian detector on H. Its omitted \(\ell^1\) tail bounds the omitted spin sum uniformly. Consequently all moments of fixed order, the tilted mean, and its derivative converge. This passage has no conditional current probability, doubled-coupling uniqueness premise, or exchange of a supremum over holes with a volume limit. The inequalities are proved for each hole with the same constants, and only then stated for all holes.

The raw four-point order credited to Defect and reconstructed in Section 7 gives
\[
 0\le K_H(w_H^4)\le K_{\mathbb Z^3}(w_R^4)=2\delta_R V_R^2.
 \tag{MC14}
\]
Indeed each hole fourth-Ursell deficit is bounded by the full-state one at the same four positions. All weights are nonnegative, and the full sum includes all positions in the hole sum. At fixed R the sums are absolutely convergent because the source is summable and spins are bounded.

For the finite nonnegative T, the fourth-Ursell sign and \(\langle T^4\rangle_H\ge\langle T^2\rangle_H^2\) give
\[
 0\le K_H(T^4)=3Q^2-\langle T^4\rangle_H\le2Q^2.
\]
Applying MC2 yields the three uniform mixed-source bounds
\[
 \begin{split}
 K_H(M_H,M_H,M_H,T)&\le2\delta_R^{3/4}V_R^{3/2}Q^{1/2},\\
 K_H(M_H,M_H,T,T)&\le2\delta_R^{1/2}V_RQ,\\
 K_H(M_H,T,T,T)&\le2\delta_R^{1/4}\sqrt{V_R}\,Q^{3/2}.
 \end{split}
 \tag{MC15}
\]
The bounds refer to the actual normalized hole spin law. The large cut-variance factor is explicit, not discarded.

Cauchy–Schwarz and positive-source GKS volume order give
\(\langle M_HT\rangle_H^2\le\langle M_H^2\rangle_H Q\le V_RQ\). Substitute \(t=s/\sqrt Q\) in MC3–4 and divide by \(\sqrt{V_R}\), respectively \(\sqrt{V_RQ}\). MC15 proves MC7. When Q=0, T is identically zero in this nonnegative-source setting and its mean and mixed cumulants are zero; define the normalized response and r to be zero rather than taking a reciprocal of Q.

For r>0 the rational lower bound also has the original-unit form
\[
 \boxed{\qquad
 \widehat m_H(s)\ge\frac{sr}{1+s^2\delta_R^{1/4}/(3r)}.
 \qquad}
 \tag{MC16}
\]
A sharper expression retains \(K_H(M_H,T,T,T)/(\sqrt{V_R}Q^{3/2})\) in place of \(2\delta_R^{1/4}\). MC16 is useful when the overlap r is bounded below. It asserts no such bound for the actual random cut.

## 7. Credited finite proof of raw fourth order

This section checks the operative dependency, not a new claim of priority. The exact source is Defect [signed-energy-product.md, equations (2)–(16)](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), with its [complete source review](https://github.com/TheorySwampland/ising-model/blob/b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md). The unit's [CKI audit](../msg/batch12-clock-source-audit.md) already adopts the same finite result. Signed infinite-volume uniqueness and later current-phase applications are unnecessary here.

For two independent replicas at finite couplings L, set
\[
 z_x=e^{i\theta_x}=e^{-i\pi/4}(\sigma_x+i\tau_x)/\sqrt2.
\]
The angles lie in the four-state group and satisfy
\(\sigma_x\sigma_y+\tau_x\tau_y=2\cos(\theta_x-\theta_y)\). For a charge q let \(f_q(\theta)=\cos(q\cdot\theta)\).

For independent uniform four-state configurations θ,φ, lift to \(a,b\in(\mathbb Z/8\mathbb Z)^V\) with equal coordinate parities and put \(\theta=\pi(a+b)/4\), \(\phi=\pi(a-b)/4\). There are 32 allowed lifts per vertex and two lifts per ordered angle pair. A product of m character sums/differences with r differences has expectation
\[
 \frac{2^m(-1)^r}{32^{|V|}}
 \sum_{p\in\{0,1\}^V}
 \left(\sum_{a\equiv p\ (2)}
    \prod_{\text{sum}}\cos(\pi q\cdot a/4)
    \prod_{\text{difference}}\sin(\pi q\cdot a/4)\right)^2.
\]
For odd r, inversion a↦−a within each parity class makes each inner sum zero. For even r the expression is nonnegative. This proves the finite positivity needed below, including repeated charge vectors.

If \(J\ge|L|\), the two-clock exponent is the nonnegative combination
\[
 2\sum_eJ_e g_e(\theta)+2\sum_eL_e g_e(\phi)
 =\sum_e(J_e+L_e)(g_e(\theta)+g_e(\phi))
  +\sum_e(J_e-L_e)(g_e(\theta)-g_e(\phi)).
\]
Expanding its exponential with one target sum or difference inserted has nonnegative integrated terms. Absolute convergence holds on the finite spin space. Dividing by the actual positive mixed partition product gives
\(|\langle f_q\rangle_L^{\rm clk}|\le\langle f_q\rangle_J^{\rm clk}\). Finally direct replica expansion yields
\[
 \langle\cos(\theta_1+\theta_2+\theta_3+\theta_4)\rangle_L^{\rm clk}
 =-\tfrac12 U_{4,L}(1,2,3,4).
\]
It follows that \(|U_{4,L}|\le-U_{4,J}\). For \(0\le L\le J\), this includes both the fourth sign and raw monotonicity. Deleting couplings to vertices outside a finite induced domain is a special case. Pass first through fixed-position free-volume limits, then summable positive source sums, to obtain MC14. This proof retains both partition normalizers and handles repeated sites as repeated formal arguments.

## 8. The true cut and what the new bound does not remove

For the actual finite current root K, keep every physical cut edge and set
\[
 T_K=\sum_{e\in\partial_E K}\sigma_{u_e},\quad
 Q_H(K)=\langle T_K^2\rangle_H,\quad
 \lambda_R=\sum_z w_R(z)G_c(0,z),\quad
 a_R(K)=\lambda_R^{-1}\langle M_HT_K\rangle_H.
\]
An exterior endpoint incident to several cut edges appears with that multiplicity. This T is exactly within MC6. In particular
\[
 r_K=\frac{\lambda_Ra_R(K)}{\sqrt{V_RQ_H(K)}}.
 \tag{MC17}
\]
The saved physical cavity notation is
\[
 m_K(t)=\frac{\langle M_H e^{t\beta_cT_K}\rangle_H}
                   {\langle e^{t\beta_cT_K}\rangle_H}.
\]
Taking \(s=t\beta_c\sqrt{Q_H(K)}\) in the proved estimates gives
\[
 \begin{split}
 0\le t\beta_c\lambda_Ra_R(K)-m_K(t)
   &\le\frac{t^3\beta_c^3}{3}\delta_R^{1/4}\sqrt{V_R}\,Q_H(K)^{3/2},\\
 0\le\beta_c\lambda_Ra_R(K)-m_K'(t)
   &\le t^2\beta_c^3\delta_R^{1/4}\sqrt{V_R}\,Q_H(K)^{3/2}.
 \end{split}
 \tag{MC18}
\]
These estimates hold for every t≥0 and every finite root, so they pay both the mixed-cumulant comparison and the finite-field remainder at the cut-variance normalization. They do not bound \(Q_H(K)\), do not identify spin pinning with conditioning on a complete current record, and do not give uniform control at the physical pinning value t=1 when Q grows.

Under a hypothetical sequence \(\delta_R\to0\), for every fixed S<∞,
\[
 \sup_{K\ {\rm finite}}\sup_{0\le s\le S}
  |\widehat m_{H,K}(s)-sr_K|\le S^3\delta_R^{1/4}/3\longrightarrow0,
 \tag{MC19}
\]
with an analogous derivative bound \(S^2\delta_R^{1/4}\). The same absolute mean estimate holds on a growing interval provided \(S_R^3\delta_R^{1/4}\to0\). No existence of such a collapse sequence is asserted. For an arbitrary nonnegative weight Y on the unchanged original record law, with finite expectation, the pointwise result gives
\[
 E\{Y[sr_K-\widehat m_{H,K}(s)]\}
 \le\frac{s^3}{3}\delta_R^{1/4}EY.
 \tag{MC20}
\]
This needs no conditional moment bound and no newly normalized selected measure. It is an inequality for the deterministic cavity functional evaluated at K, not an identification of that functional with a particular observer in the original experiment.

Conversely, any actual positive mean gap \(D_K(s)=sr_K-\widehat m_{H,K}(s)\), s>0, gives
\[
 \delta_R\ge\left(\frac{3D_K(s)}{s^3}\right)^4.
 \tag{MC21}
\]
For r_K>0 the rational form gives another certificate,
\[
 \delta_R\ge\left[
   \frac{3r_K}{s^2}\left(\frac{sr_K}{\widehat m_{H,K}(s)}-1\right)
 \right]^4.
 \tag{MC22}
\]
The mean in this denominator is positive by MC3. A positive scale-uniform value of either certificate would require a separately proved nonlinear cavity gap in the actual critical geometry. This work supplies no such value. In particular, the positive coalescence floor, selected high-load tightness or non-tightness, pure-power normalization, full-mesh convergence and full conformal covariance remain outside its conclusions.

## 9. Scope check and verification

Nonnegative detector and field coefficients are essential to the stated argument. On one edge with \(\tanh J=9/10\), the signed source \(T=\sigma_1-\sigma_2\) has \(\langle T^2\rangle=1/5\), \(\langle T^4\rangle=4/5\), and \(\kappa_4(T)=17/25>0\). Thus no extension of MC2 as a positive fourth-deficit inequality to arbitrary signed sources is implicit. This is a finite-source boundary example, not a statement against the original Schwartz-field target.

The exponent 1/4 in a uniform absolute response bound cannot in general be improved over all finite free ferromagnets. For integer k≥1, take independent spins \(\sigma_0,\ldots,\sigma_{k^4}\), \(M=k^{-1}\sigma_0+k^{-2}\sum_{i=1}^{k^4}\sigma_i\), and \(T=\sigma_0\). Then \(V=1+k^{-2}\), \(\delta=2/[k^4(1+k^{-2})^2]\), and the normalized gap at a fixed s>0 is
\((s-\tanh s)/(k\sqrt V)\). It has order \(\delta^{1/4}\), so an exponent α>1/4 with a graph-independent constant is impossible in that finite class. This does not establish sharpness for the prescribed cubic Gaussian source or its current-root cuts.

The [checker](../check/batch41_mixed_cavity_check.py) and [saved result](../check/batch41-mixed-cavity-check.json) make six deterministic finite-model calibrations, with exact rational zero-field moments. They check 1,536 nonnegative-source Hölder inequalities, 900 principal minors of the specified source-slice matrices, and 84 Hankel principal minors for marked-response series coefficients. They additionally check the original-normalizer transfer on a cube with a connected three-site hole, retaining repeated cut endpoints, and the signed-source example above. Positive- and complex-field values are 80-digit numerical diagnostics, not interval certificates. Neither finite enumeration nor these diagnostics proves the general theorem or any critical scaling assertion.

The author reconstructed the dependency interfaces and rechecked every displayed argument. There has been no new independent nonauthor review, and no PASS label from an older source is assigned to this increment. The complete source/reading and execution scope is in [the intake](../input/batch41-intake.md). At the original freeze, repository publication was blocked by the then-available read-only actions and command-line DNS failure. The current continuation has recovered GitHub write actions and is publishing this candidate with its review status unchanged; see the batch report for the publication boundary.
