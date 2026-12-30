# Directional bonds: the reflection norm, its spectral budget, and a slicing obstruction

**Batch-8 successor.** This batch-7 proof and its slicing obstruction remain valid. The now-available full HQ proof has since been independently reconstructed in [hq-audit.md](hq-audit.md). It gives the actual \(O(N)\) symmetric/midpoint and \(O(N^2)\) outgoing squared reflection-norm bounds. [bond-source-limit.md](bond-source-limit.md) adds source-convention covariance rates, exact compensated sources, and actual fixed-seed spectral bounds \(O(\epsilon^5)\) and \(O(\epsilon^4)\). The old unavailable-source and no-rate descriptions below are historical; the \(O(\epsilon^6)\) bounded-norm input remains unproved.

**Review status:** §§1–6 have passed the packet-transfer branch's full [independent review](review-bond-reflection.md), with an additional root review of the actual covariance-limit passage. The strictly positive ordinary contact coefficient is proved separately in [bond-contact.md](bond-contact.md); it does not imply a positive separated reflection norm.

2026-10-07, research batch 7. This is a second-moment investigation of the actual anisotropic bond insertion. It proves the qualitative actual-model improvement \(m(h_L)^2=o(L^3)\), supplies an exact positive-spectral formulation of the remaining bounded-norm estimate, and gives a counterexample to a proposed reflection-norm slicing argument. It does **not** establish an \(O(1)\) Ising norm or the required response estimate, and the Gaussian comparison field below is not an Ising counterexample.

## 1. Actual input and its reconstruction

We use time coordinate \(x_0\), reflection \(\theta(t,z)=(-t,z)\), and the critical free Ising state. Set

\[
B_i(x)=\sigma_x\sigma_{x+e_i},\qquad
d_{ij}(x)=B_i(x)-B_j(x),\qquad
D_{ij}(h)=\sum_xh_xd_{ij}(x).
\]

Cubic symmetry gives \(\mathbb E d_{ij}=0\). The source is the peer note [anisotropic-bond-variance.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-2/msg/anisotropic-bond-variance.md), read at the displayed pinned commit. Its theorem is

\[
 \operatorname{Var}D_{ij}(h)\le C_B\sum_x|h_x|^2,
 \qquad C_B=576M_{\rm line}<\infty,                       \tag{1.1}
\]

where \(M_{\rm line}=\max_{i\ne j}\sum_{k\in\mathbb Z}|\operatorname{Cov}(d_{ij}(0),d_{ij}(k(1,1,1)))|\). The following reconstructs all ingredients used here.

For \(q(x)=x_i-x_j\), let \(v=e_i-e_j\) and let \(\rho_{ij}\) exchange coordinates. The integer-plane reflection is \(\vartheta_cx=\rho_{ij}x+cv\), and

\[
 \vartheta_c d_{ij}(x)=-d_{ij}(\vartheta_cx).             \tag{1.2}
\]

Nearest-neighbor edges cannot jump over the plane \(q=c\). Conditioning on the plane gives reflection positivity in reflection-invariant finite free graphs; free exhaustion then passes each fixed finite observable to the critical free state.

Write each parity class as \(x=r+nv+z\), with \(r=0\) or \(e_i\), and \(q(z)=0\). For an arbitrary finite tangential list \(T\), let \(X_n=(d_{ij}(r+nv+z))_{z\in T}\), and \(C_n=\mathbb E[X_0X_n^\top]\). Translation, reflection, and ordinary covariance positivity imply

\[
C_n=C_n^\top=C_{-n},\quad C_0\succeq0,\quad
-C_0\preceq C_1\preceq C_0,\quad A_n:=-C_n\succeq0\quad(n\ge2).
\]

The last inequality uses (1.2) and the strict geometric buffer of the bond support from the midpoint plane; the threshold \(n\ge2\) matters. The variance of \(L^{-1/2}\sum_{j=1}^L X_j\), followed by \(L\to\infty\), gives

\[
 \sum_{n=2}^N A_n\preceq\tfrac12C_0+C_1\preceq\tfrac32C_0.
\]

Thus the Toeplitz Fourier density exists and satisfies

\[
 0\preceq\mathcal C(t)=C_0+2C_1\cos t-2\sum_{n\ge2}A_n\cos nt
 \preceq6C_0.
\]

Parseval applies to arbitrary coefficient vectors, not only reflection-invariant profiles. Summing the two parity classes and using \(\operatorname{Var}(U+V)\le2\operatorname{Var}U+2\operatorname{Var}V\) gives the **ordinary covariance** slicing estimate

\[
 \operatorname{Var}D_{ij}(h)
 \le12\sum_c\operatorname{Var}D_{ij}(h\,1_{x_i-x_j=c}).    \tag{1.3}
\]

Use \(d_{12}=d_{10}-d_{20}\), then apply (1.3) to each summand. This gives coefficient \(288\) in front of two families of variances supported on intersections of two diagonal planes. Each intersection is a body-diagonal line. The critical infrared bound \(G(x)\le C/(1+|x|)\), together with the Lebowitz bond-covariance bound

\[
 |\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)|
 \le G(a-c)G(b-d)+G(a-d)G(b-c),
\]

gives summable \(O((1+|k|)^{-2})\) covariances on each such line. The line Schur bound and the two partitions yield \(2\cdot288M_{\rm line}\sum h^2\), proving (1.1).

For sources strictly in the positive time half-space,

\[
 0\le m(h)^2:=\mathbb E[(\theta D_{12}(h))D_{12}(h)]
 \le\operatorname{Var}D_{12}(h)\le C_B\sum h^2.           \tag{1.4}
\]

Consequently \(h_L(x)=h(x/L)\), for a fixed smooth compact profile supported in \(t>c>0\), has \(m(h_L)^2\le C_hL^3\). This is \(Ca^{-3}\) for \(a=L^{-1}\). Equation (1.3) cannot be inserted inside the reflection form. Section 4 proves this failure quantitatively, while retaining the entire directional-component symmetry pattern.

## 2. An exact positive spectral measure for the actual insertion

This section concerns the actual Ising state and does not use the comparison model.

### 2.1 Construction

In the time-reflection Hilbert space use the centered seed \(b=d_{12}(1,0,0)\). Positive integer time translation induces a self-adjoint contraction \(T\); tangential translations induce commuting unitaries \(U_z\). These statements can be checked directly before completion. Time reflection gives symmetry of \(T\). Repeated Cauchy–Schwarz, together with the translation-invariant ordinary \(L^2\) bound on every translate, gives the contraction property. Null vectors are preserved by the same argument. Tangential translations preserve the reflection form and have inverses.

Here \(T\ge0\) as well. Reflection through a time link plane is positive: in a finite box the crossing interaction is a product of kernels \(e^{\beta ab}\), \(a,b\in\{\pm1\}\), whose two eigenvalues are \(e^\beta\pm e^{-\beta}\ge0\). The factors within each half are absorbed in the corresponding observable, and free exhaustion preserves the inequality. In particular \(\langle F,TF\rangle_\theta\ge0\), since reflecting \(TF\) in the plane \(t=1/2\) gives \(\theta F\).

The commuting spectral theorem therefore supplies a finite positive measure \(\mu_B(dE,dp)\) on \([0,\infty]\times\mathbb T^2\), where \(T=e^{-E}\) and \(U_z=e^{ip\cdot z}\), such that

\[
 m(h)^2=\int\left|
       \sum_{t\ge1,z}h(t,z)e^{-(t-1)E}e^{ip\cdot z}
          \right|^2\,d\mu_B(E,p).                        \tag{2.1}
\]

The mass at \(E=\infty\) is understood as the \(T=0\) spectral subspace; it contributes only to the first time layer. It never contributes to \(h_L\) for large \(L\). The seed has zero mean, so no centering term has been suppressed. The measure is fixed once the actual critical state and insertion are fixed; it is not chosen anew at each scale.

Formula (2.1) can also be obtained from the positive Hankel moment matrices and the two-dimensional translation spectral theorem. It only encodes a two-point OS vector. No point-valued continuum energy field, continuum boundary trace, or rotational covariance of a bond field is assumed.

### 2.2 What the proved variance estimate buys

Let \(B_\delta(p_0)\) be a torus ball. Testing (2.1) on a rectangular source of time length \(R\), starting at time \(R\), and spatial side length \(S\), modulated by \(e^{-ip_0\cdot z}\), gives

\[
 \mu_B\{E\le c/R,\ p\in B_{c/S}(p_0)\}
 \le \frac{C}{RS^2}.                                   \tag{2.2}
\]

Indeed the summands have uniformly positive real part in this spectral rectangle, so their sum has modulus at least \(c'RS^2\). Its reflection norm is at most \(C_BRS^2\) by (1.1) and (1.4). Real and imaginary parts justify the same argument using real observables. Thus, in particular,

\[
 \mu_B\{E\le\varepsilon,\ |p|\le\varepsilon\}
 \le C\varepsilon^3.                                   \tag{2.3}
\]

This is a positive low-energy, low-momentum estimate. Its exponent is three, not six.

### 2.3 A quantitative spectral criterion and its converse

Write \(r(E,p)=\max(E,\operatorname{dist}_{\mathbb T^2}(p,0))\). Suppose, as an additional input, that for \(0<\varepsilon\le\varepsilon_0\)

\[
 \mu_B\{r\le\varepsilon\}\le C\varepsilon^\alpha.
                                                               \tag{2.4}
\]

Then every fixed \(h\in C_c^\infty(\{t>c>0\})\) satisfies

\[
 m(h_L)^2\le C_hL^{6-\alpha}.                            \tag{2.5}
\]

To prove this, summation by parts in the two spatial coordinates and the time buffer give, for every \(N\),

\[
 \left|\sum h(t/L,z/L)e^{-(t-1)E}e^{ip\cdot z}\right|
 \le C_{h,N}L^3e^{-cLE/2}(1+L|p|)^{-N}
 \le C'_{h,N}L^3(1+Lr)^{-N},                             \tag{2.6}
\]

for all sufficiently large \(L\). The \(E=\infty\) contribution is zero. Decompose into \(r\le L^{-1}\), the annuli \(2^j/L<r\le2^{j+1}/L\le\varepsilon_0\), and their complement. Equations (2.4) and (2.6), with \(2N>\alpha\), give a convergent sum \(C L^{6-\alpha}\sum_j2^{j(\alpha-2N)}\). The complementary contribution is \(O(L^{6-2N})\), since \(\mu_B\) is finite. This proves (2.5).

There is also a useful converse for any one nonzero nonnegative such \(h\). On \(E\le c_h/L\) and \(|p|\le c_h/L\), all spatial phases lie in a fixed acute sector, the time weights have a fixed positive lower bound, and the Riemann sum of \(h_L\) is at least \(c'_hL^3\). Hence

\[
 \mu_B\{r\le c_h/L\}\le C_hL^{-6}m(h_L)^2.              \tag{2.7}
\]

An all-large-\(L\) estimate (2.5) for this one positive profile therefore implies (2.4), with changed constants, by choosing \(L\asymp\varepsilon^{-1}\).

In particular, a uniform \(O(1)\) macroscopic reflection norm is equivalent, in this precise all-scale sense, to the **sixth-power** spectral bound (2.4). The established estimate is only the third-power bound (2.3). This equivalence is a diagnostic reformulation of the missing input, not a proof of the sixth-power bound. It also says nothing by itself about the mixed spin-pair response required in [smooth-packet.md](smooth-packet.md).

## 3. A full directional-symmetry comparison field

We now construct a different lattice field. Let \(\phi\) be the centered massless nearest-neighbor Gaussian free field on \(\mathbb Z^3\), with covariance

\[
 G(x)=\int_{[-\pi,\pi]^3}\frac{e^{ip\cdot x}}{\lambda_0(p)+\lambda_1(p)+\lambda_2(p)}\frac{dp}{(2\pi)^3},
 \qquad\lambda_i(p)=2(1-\cos p_i).
\]

The integral is finite at \(x=0\) in dimension three. Define the symmetric directional second differences

\[
 E_i(x)=\Delta_i\phi(x)=\phi(x+e_i)+\phi(x-e_i)-2\phi(x),
 \qquad a_{ij}=E_i-E_j.
\]

This is not an Ising bond construction. It does, however, satisfy all of the following second-moment properties used in a proposed RP/spectral norm upgrade:

1. Translation and the full cubic group act with the directional labels: coordinate reflections fix \(E_i\), coordinate permutations permute the \(E_i\), and \(a_{ij}\) changes sign when \(i,j\) are exchanged. Also \(a_{01}+a_{12}+a_{20}=0\).
2. The underlying field is reflection positive at all native coordinate and diagonal planes. For diagonal site planes, conditioning on the plane separates the nearest-neighbor Gaussian action into reflected halves. The identical argument applies to coordinate site planes. Start with a positive mass in finite free volume to avoid its constant zero mode, then take the infinite-volume and zero-mass limits in dimension three. Coordinate link-plane positivity follows either from the positive cross-interaction exponential or from the displayed positive time spectral kernel below. Passing local observables through these forms retains their actual transformation law and finite support buffer.
3. For every finitely supported \(h\),

\[
 \operatorname{Var}\sum_xh_xa_{ij}(x)
 =\int|\widehat h(p)|^2
 \frac{(\lambda_i(p)-\lambda_j(p))^2}{\lambda_0(p)+\lambda_1(p)+\lambda_2(p)}\frac{dp}{(2\pi)^3}
 \le12\sum_x|h_x|^2.                                    \tag{3.1}
\]

4. All directional-component covariances, and hence all \(a_{ij}\) covariances, obey \(C(1+|x|)^{-5}\). In particular they obey the weaker \(C(1+|x|)^{-2}\) infrared-product envelope and have finite \(M_{\rm line}\).

For completeness, the decay assertion follows directly from the Fourier symbols. Each \(\lambda_i\lambda_j/(\sum\lambda)\) is smooth off zero and obeys \(|\partial^\gamma b(p)|\le C_\gamma|p|^{2-|\gamma|}\) near zero. A smooth dyadic annulus of radius \(2^{-j}\) has Fourier coefficient bounded by

\[
 C_N2^{-5j}(1+2^{-j}|x|)^{-N}.
\]

This is obtained by rescaling the annulus and integrating by parts. Summing \(j\ge0\), with \(N>5\), gives \(C(1+|x|)^{-5}\); the part supported away from zero decays faster than every power. The same argument covers all cross-components. Thus the decay and the variance bound require no continuum asymptotic assertion.

The bounded-multiplier, parity, all-native-RP, algebraic-component, and infrared-envelope inputs therefore hold simultaneously in this model. The Ising spin-product identities, its random-current structure, and its relation to the order-parameter field have not been retained. No conclusion about the actual Ising model follows merely by transferring this example. In particular \(\Delta_i\phi\) is odd under the Gaussian field's sign flip, whereas an Ising bond is even. The comparison has the spin-two *descendant* dimension \(5/2\); a primary spin-two unitarity bound does not exclude such a descendant. Whether actual even-sector/composite constraints exclude a comparable contribution is additional Ising information, not a consequence of these two-point bounds.

## 4. Exact reflection norm and failure of double slicing

Let \(A(h)=\sum h_xa_{12}(x)\), and let all its time coordinates be positive. For \(p=(p_1,p_2)\in\mathbb T^2\), set

\[
 \Lambda(p)=\lambda_1(p)+\lambda_2(p),\qquad
 \omega(p)=\operatorname{arcosh}(1+\Lambda(p)/2).
\]

Integrating the \(p_0\) variable gives the exact time covariance

\[
 \widehat G(t,p)=\frac{e^{-\omega(p)|t|}}{2\sinh\omega(p)}.
\]

Consequently the actual time-reflection norm is

\[
 m_G(h)^2=
 \int_{\mathbb T^2}\frac{(\lambda_1(p)-\lambda_2(p))^2}{2\sinh\omega(p)}
 \left|\sum_{t,z}h(t,z)e^{-t\omega(p)}e^{ip\cdot z}\right|^2
 \frac{dp}{(2\pi)^2}.                                  \tag{4.1}
\]

Everything on the right is nonnegative. The zero-momentum singularity is integrable; the ratio is \(O(|p|^3)\).

### Theorem 1: linear divergence at fixed macroscopic separation

For every nonzero nonnegative \(h\in C_c^\infty(\{t>c>0\})\), put \(h_L(t,z)=h(t/L,z/L)\). Then

\[
 \lim_{L\to\infty}L^{-1}m_G(h_L)^2=c_h>0,               \tag{4.2}
\]

where

\[
 c_h=\int_{\mathbb R^2}\frac{(k_1^2-k_2^2)^2}{2|k|}
 \left|\int_{\mathbb R_+\times\mathbb R^2}
 h(t,z)e^{-|k|t}e^{ik\cdot z}\,dt\,dz\right|^2
 \frac{dk}{(2\pi)^2}.                                  \tag{4.3}
\]

**Proof.** Substitute \(p=k/L\) in (4.1). Then \(L\omega(k/L)\to|k|\), \(L^2\lambda_i(k/L)\to k_i^2\), and \(L^{-3}\) times the source sum converges to the integral in (4.3). The two-dimensional measure contributes \(L^{-2}\), the spectral weight contributes \(L^{-3}\), and the squared source contributes \(L^6\), leaving \(L\).

Uniformly on the Brillouin zone, \(\omega(p)\ge c_0|p|\), and the spectral weight is at most \(C|p|^3\). The source sum is at most \(C_hL^3e^{-cL\omega(p)}\). After rescaling these bounds give the integrable dominating function \(C|k|^3e^{-c'|k|}\), proving convergence. The inner integral in (4.3) is continuous at \(k=0\) and is strictly positive there. On a small open set avoiding the two lines \(k_1=\pm k_2\), its modulus stays positive and the prefactor is positive. Thus \(c_h>0\). \(\square\)

In the spectral language of §2, this example has

\[
 \mu_G\{E\le\varepsilon,|p|\le\varepsilon\}\asymp\varepsilon^5.
\]

Indeed its measure lies on \(E=\omega(p)\asymp|p|\), with density proportional near zero to \((p_1^2-p_2^2)^2/|p|\); the seed time shift contributes only \(e^{-2\omega(p)}\). This fifth-power mass gives exactly \(L^{6-5}=L\).

### Theorem 2: ordinary diagonal slicing cannot be used in the reflection form

Set \(h_L^{(q)}(x)=h_L(x)1_{x_1-x_2=q}\). In the same model,

\[
 \sum_{q\in\mathbb Z}m_G(h_L^{(q)})^2=O_h(1),\qquad
 m_G(h_L)^2\sim c_hL.                                  \tag{4.4}
\]

Therefore there is no finite constant \(C\), independent of profile and scale, such that

\[
 m_G(h)^2\le C\sum_qm_G(h\,1_{x_1-x_2=q})^2.            \tag{4.5}
\]

**Proof.** On a fixed slice the support contains \(O_h(L^2)\) points: \(O(L)\) time layers and \(O(L)\) tangential spatial points. Each time is at least \(cL\). Therefore its source sum in (4.1) has modulus at most \(C_hL^2e^{-cL\omega(p)}\). The spectral weight is at most \(C|p|^3\), so

\[
 m_G(h_L^{(q)})^2
 \le C_hL^4\int_{\mathbb T^2}|p|^3e^{-c'L|p|}\,dp
 \le C'_hL^{-1}.
\]

Only \(O_h(L)\) slices meet the support, proving the first assertion. Theorem 1 supplies the second and contradicts (4.5) for every fixed \(C\). \(\square\)

The comparison field itself satisfies the peer's ordinary slicing argument: its diagonal reflection is odd, its support has a fixed microscopic width, its Toeplitz variance matrices are positive, and its line covariances are summable. Thus (4.4) is precisely an obstruction to adding a second reflection to that argument, not a defect in the ordinary slicing theorem. Coherence between the slices contributes a factor growing at least linearly in \(L\).

## 5. Harmonic extension and what optimization can change

For the Gaussian model, conditioning on the whole plane \(t=0\) gives the harmonic-extension multiplier \(e^{-t\omega(p)}\). Hence (4.1) is also the ordinary variance of the exact conditional mean \(\mathbb E[A(h)\mid\phi|_{t=0}]\). Its boundary covariance multiplier is \(1/(2\sinh\omega(p))\). The boundary charge of \(A(h)\) is

\[
 (\lambda_2(p)-\lambda_1(p))\sum_{t,z}h(t,z)e^{-t\omega(p)}e^{ip\cdot z}.
\]

This computes the harmonic-extension optimization exactly. Among all square-integrable observables having this conditional mean, the minimum ordinary variance is the variance of that conditional mean itself, namely \(m_G(h)^2\sim c_hL\). It is attained by the plane-measurable conditional mean. Imposing additional support restrictions can only increase this infimum. Thus allowing the exact resolvent or harmonic extension cannot turn this example's norm into \(O(1)\) while preserving the same reflection vector.

For actual Ising insertions, optimization may still be useful if it selects a different reflection vector with a better response-to-norm ratio. The finite-dimensional Gram optimization already recorded in [smooth-packet.md](smooth-packet.md) addresses exactly that possibility. Merely replacing an insertion by another representative of the same conditional projection does not alter its OS norm or its OS pairing with a spin-pair packet.

## 6. A qualitative improvement for the actual bond norm

The complete directional transformation law gives more than the single odd-reflection estimate:

\[
 \boxed{\quad m(h_L)^2=o(L^3)\quad}                      \tag{6.1}
\]

for every fixed smooth compact \(h\) with a positive time gap. This gives no rate, no \(O(1)\) bound, and no mixed-response lower bound. This section uses the coordinate-cone theorem proved in [rotation-audit.md, §3](rotation-audit.md), applied to an auxiliary Gaussian field constructed from a covariance limit. It does **not** assume that the spin-field rotation theorem already applies to bonds. The uniformly mollified spectral construction below incorporates an independent suggestion from the root researcher.

### 6.1 An abstract covariance lemma

Let \(\mathcal E=(\mathcal E_0,\mathcal E_1,\mathcal E_2)\) be a centered stationary vector random distribution in three dimensions with covariance form bounded on \(L^2(\mathbb R^3;\mathbb R^3)\):

\[
 0\le\mathbb E\mathcal E(f)^2\le C\|f\|_2^2.             \tag{6.2}
\]

Assume its covariance is cubic invariant with directional labels: coordinate reflections fix each component, permutations permute components, and native diagonal reflections act by the corresponding permutation. Assume the covariance reflection form is positive with these labels at every native plane. Then the self-covariance of \(\mathcal E_i-\mathcal E_j\) is supported at the origin. By (6.2) it is a constant multiple of \(\delta_0\).

Only the covariance matters. Replace \(\mathcal E\), if necessary, by the centered Gaussian field with this covariance. Its characteristic functional exists by the positive continuous covariance form. Covariance RP implies full polynomial Gaussian RP: after extracting the within-half Gaussian factors, the cross exponential is the exponential of a positive cross-covariance kernel; every term of its power series is a positive Gram tensor power. Equivalently, Wick contraction gives the same positivity on the Gaussian polynomial algebra. Thus the full finite-orbit coordinate-cone proof in rotation-audit §3 applies. In each coordinate OS space,

\[
 H\ge|P_j|\quad\text{for both tangential components }j.  \tag{6.3}
\]

That proof retains the permutation matrices at diagonal reflections; a negative reflection eigenvalue of \(\mathcal E_i-\mathcal E_j\) does not require or justify scalar positive RP in that direction.

Here is a point-kernel construction from (6.2) and (6.3), without a point-field assumption. Take a nonnegative radial smooth mollifier \(\rho_\epsilon\) supported in the \(\epsilon\)-ball and of integral one. For a scalar component \(Y\) even under coordinate reflections, put \(r_\epsilon=2\epsilon\) and use the OS seed \(Y_\epsilon(r_\epsilon e_0)\). It has a finite positive joint spectral measure \(\nu_\epsilon(dE,dp)\), supported in the cone (6.3), and

\[
 K_{Y,\epsilon}(2r_\epsilon+t,z)
   =\int e^{-tE+ip\cdot z}\,d\nu_\epsilon(E,p),
 \qquad t\ge0.                                         \tag{6.4}
\]

For each \(R>0\), time-average the seed translations with \(f_R(t)=R\,1_{[1/R,2/R]}(t)\), and average tangential translations with \(g_R(z)=R^2g(Rz)\). Choose a smooth nonnegative compact \(g\) of integral one and sufficiently small support that \(|\widehat g(p)|\ge c>0\) on \(|p|\le\sqrt2\). The averaged OS norm is at most its ordinary variance. By (6.2), translation invariance, and the \(L^2\) contraction of convolution with \(\rho_\epsilon\), it is at most

\[
 C\|f_R\otimes g_R\|_2^2\le C'R^3.
\]

On \(E\le R\), the time multiplier is at least \(e^{-2}\). The cone gives \(|p|\le\sqrt2 R\), where the spatial multiplier is at least \(c\). Therefore

\[
 \nu_\epsilon\{E\le R\}\le C''R^3
 \quad\text{for every }R>0,\text{ uniformly in }\epsilon. \tag{6.5}
\]

This includes the low-energy endpoint: there is no mass at \(E=0\). Vague compactness on the cone yields a limiting positive measure \(\nu\); (6.5) and an exponential tail estimate permit passage of all positive-time Laplace transforms and their derivatives. Since the left side of (6.4), including its vanishing shift \(2r_\epsilon\), converges to the original covariance in distributions, it follows that for \(t>0\) that covariance has the representative

\[
 K_Y(t,z)=\int e^{-tE+ip\cdot z}\,d\nu(E,p),\qquad
 |K_Y(t,z)|\le C'''t^{-3}.                               \tag{6.6}
\]

The measure has polynomial growth by (6.5), so its transform converges locally uniformly at positive time; the distributional identification excludes any omitted term there. Its cone support gives holomorphy when

\[
 \Re z^0-|\Im z^1|-|\Im z^2|>0,
\]

with bound \(C(\Re z^0-|\Im z^1|-|\Im z^2|)^{-3}\). Repeat in all coordinate directions. The representatives agree on real overlaps because they are the same covariance distribution, giving a unique real-analytic kernel away from the origin.

Now take \(Y=\mathcal E_i-\mathcal E_j\). Rotation by \(\pi/2\) in the \(i,j\) plane sends \(Y\) to \(-Y\), so its self-covariance has angular period \(\pi/2\) in that plane. The complex-angle argument of rotation-audit §4 applies to (6.6): on each real angular patch select a positive coordinate-time component. At complex angular height \(b\), its tube margin is at least \(c_xe^{-|b|}\), while the third coordinate stays real. The analytic angular functions glue on overlaps and obey

\[
 |K_Y(R_{\alpha+ib}x)|\le C_xe^{3|b|}.
\]

Every nonconstant angular Fourier mode has frequency at least four. Moving its contour to imaginary height of the appropriate sign, and using \(3<4\), kills that mode. Thus \(K_Y\) is invariant under all rotations in the \(i,j\) plane. Points whose projection onto this plane is zero follow by continuity away from the origin.

This gives rotational invariance of the full covariance distribution as well. Its difference from its rotation is supported at zero and still has a bounded Fourier multiplier by (6.2), hence equals \(c_R\delta_0\). Pairing with a radial compact smooth test whose value at zero is nonzero gives \(c_R=0\). This step does not assume local integrability of the preliminary \(O(|x|^{-3})\) bound.

Coordinate RP for scalar \(Y\), conjugated by this covariance rotation, now gives a **positive** scalar RP form at the diagonal plane with normal \(e_i-e_j\). The native directional reflection sends \(Y\) to \(-Y\), so native RP gives the **negative** of the identical scalar form as positive. The form is therefore zero. Polarization and approximation to two points with a fixed positive plane gap imply \(K_Y(x)=0\) for \(x\cdot(e_i-e_j)>0\); reflection and continuity give zero at every \(x\ne0\). A distribution supported at the origin is a finite sum of derivatives of \(\delta_0\), and the bounded \(L^2\) Fourier multiplier permits only a constant multiplier. This proves the lemma.

### 6.2 Applying the lemma to actual bond covariance limits

Set

\[
 b_i(x)=B_i(x)-\tfrac13\sum_{j=0}^2B_j(x).
\]

These variables have mean zero, sum to zero, and each is a linear combination of two \(d_{ij}\)'s. The peer bound gives a common \(L^2\)-operator covariance bound for the vector cell fields

\[
 Y_{L,i}(f)=L^{-3/2}\sum_x\overline f_L(x)b_i(x),\qquad
 \overline f_L(x)=L^3\int_{x/L+[0,L^{-1})^3}f(u)\,du.     \tag{6.7}
\]

Indeed \(\sum_x|\overline f_L(x)|^2\le L^3\|f\|_2^2\). Bounded positive covariance operators on separable \(L^2\) have subsequential weak-operator limits. Their covariance distributions satisfy (6.2). Lattice translations approximating each fixed continuum translation and \(L^2\) continuity of translated tests give full translation invariance of every limit.

A forward bond acquires a one-site endpoint shift under a coordinate reflection. This error cannot be discarded by asserting a uniform covariance-operator bound for individual \(B_i\)'s, which has not been proved. Instead, for symmetry checking, use

\[
 \widetilde B_i(x)=\tfrac12[B_i(x)+B_i(x-e_i)].
\]

These symmetric stencils transform exactly as directional diagonal components under the native reflection group. For each fixed smooth compact test, subtracting the smeared \(B_i\) and \(\widetilde B_i\) sums gives coefficients \(O(L^{-1})\) on \(O(L^3)\) sites. The unsigned infrared-product envelope gives

\[
\begin{split}
 &\operatorname{Var}\left[
 L^{-3/2}\sum_x\overline f_L(x)(B_i(x)-\widetilde B_i(x))
 \right]\\
 &\qquad\le C_fL^{-3}L^{-2}
       \sum_{x,y\in O(L)\text{ box}}(1+|x-y|)^{-2}
 \le C'_fL^{-1}\longrightarrow0.                        \tag{6.8}
\end{split}
\]

The same holds for the trace subtraction. Coordinate reflections also shift the anchoring convention for cells by \(O(L^{-1})\); the finite-\(L\) covariance bound controls this error in the test functions. Hence every covariance limit has the exact directional transformation law of the lemma. For a compact test strictly on one side of a native plane, all symmetric-stencil supports lie on that side for large \(L\). Lattice RP and (6.8) pass native matrix covariance RP to the limit. All hypotheses are thus validated without imposing bond-field rotations in advance.

The lemma makes every limiting difference covariance a contact term. The fixed \(h\) and its time reflection have disjoint supports, so their limiting covariance is zero. Every subsequence has a further covariance subsequence with this property; the conclusion holds along the full sequence. Replacing cell averages by point samples changes the normalized \(d_{12}\) sum by \(O(L^{-1})\) in ordinary \(L^2\), directly from (1.1). This proves (6.1).

The result is compatible with the Hessian-GFF example, where \(m_G(h_L)^2\asymp L=o(L^3)\). The compactness proof supplies no polynomial saving. It neither reaches exponent six in §2 nor guarantees that the response-to-norm ratio beats a Wick budget.

For the actual common-anchor measure of §2, applying (2.7) to one nonzero nonnegative profile also gives

\[
 \mu_B\{E\le\varepsilon,\ |p|\le\varepsilon\}
        =o(\varepsilon^3)\qquad(\varepsilon\downarrow0).
                                                               \tag{6.9a}
\]

No estimate \(O(\varepsilon^{3+\delta})\) with a fixed \(\delta>0\) follows from this compactness argument.

### 6.3 Source conventions and the size of their errors

For a fixed \(C_c^2\) profile with positive time gap, distinguish

\[
\begin{aligned}
 A_L^{\rm anchor}
   &=\sum_x h(x/L)[B_1(x)-B_2(x)],\\
 A_L^{\rm sym}
   &=\sum_x h(x/L)[\widetilde B_1(x)-\widetilde B_2(x)],\\
 A_L^{\rm mid}
   &=\sum_x\{h((x+e_1/2)/L)B_1(x)
                   -h((x+e_2/2)/L)B_2(x)\}.
\end{aligned}
\]

The unsigned infrared-product envelope and the same \(O(L^4)\) double sum as in (6.8) imply

\[
 \operatorname{Var}(A_L^{\rm sym}-A_L^{\rm anchor})
 +\operatorname{Var}(A_L^{\rm mid}-A_L^{\rm anchor})
 \le C_hL^2.                                           \tag{6.9}
\]

In contrast, shifting the index in \(A_L^{\rm sym}\) makes its \(B_i(x)\) coefficient \(\tfrac12[h(x/L)+h((x+e_i)/L)]\). Its difference from the midpoint coefficient is \(O(L^{-2})\), so

\[
 \operatorname{Var}(A_L^{\rm sym}-A_L^{\rm mid})
 \le C_h.                                             \tag{6.10}
\]

The same upper bounds hold for reflection norms. Thus all three conventions inherit the proved \(o(L^3)\) bound for smooth \(h\). If a later independent proof gives an \(O(L)\) squared reflection norm for the symmetric convention, (6.10) transfers it to the midpoint convention, while (6.9) alone transfers only an \(O(L^2)\) bound to the common-anchor convention. It would be incorrect to label those stronger rates interchangeable. For nonsymmetric \(h\), all these statements use centered covariances; the convention-dependent scalar means are subtracted.

## 7. Conclusions, scope, and retained failed routes

- The peer \(C_BL^3\) bound is valid and has been reconstructed above. It is a variance estimate followed by Cauchy–Schwarz, not a sliced reflection-norm estimate. Section 6 improves the actual fixed-profile norm to \(o(L^3)\), using full directional covariance symmetry and the native spectral cone.
- The actual insertion has the fixed positive joint spectral representation (2.1). Its established low-energy mass bound is \(o(\varepsilon^3)\), without a power-saving rate. A sixth-power estimate is sufficient, and for one positive smooth macroscopic profile is necessary, for an all-scale \(O(1)\) norm. The sixth-power estimate remains unproved.
- All-native RP, the complete directional-label symmetry, \(d_{01}+d_{12}+d_{20}=0\), a uniform ordinary \(\ell^2\) bound, and an infrared-product envelope do not by themselves prove \(O(1)\): the lattice Hessian-GFF comparison has every one of these second-moment properties but has norm \(\asymp L\).
- Inserting an additional reflection into diagonal slicing is false in this same comparison class; the loss is quantified in (4.4). This is stronger than observing that the original proof does not justify the operation.
- Exact harmonic extension does not remove the comparison model's divergence. For the actual model, a successful argument must use additional Ising structure, a sharper bound on the actual spectral measure, or a genuinely different insertion with quantitatively favorable mixed response.

The little-\(o\) improvement in §6 does not supply a rate or exclude divergence of order \(L\), as the comparison demonstrates. None of these statements establishes a response exceeding the finite smooth Wick budget. The bounded-norm and positive-response estimates remain logically separate missing inputs.

The derivations of §§2–5 are self-contained apart from elementary spectral/Parseval facts. Section 6 additionally invokes the audited finite-orbit coordinate-cone theorem and reconstructs its bond-covariance and point-kernel hypotheses. The adopted Ising variance input is pinned in §1; its critical infrared and Lebowitz sources are retained in the peer note. The actual packet interface and normalization-invariant strictness criterion are in this unit's [smooth-packet.md](smooth-packet.md). The existing full-rotation result in [rotation-audit.md](rotation-audit.md) concerns the spin scaling limits and is not silently applied to a new bond field.
