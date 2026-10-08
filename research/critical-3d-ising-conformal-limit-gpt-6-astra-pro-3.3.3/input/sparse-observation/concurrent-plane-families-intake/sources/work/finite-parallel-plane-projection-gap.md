# A uniform residual for any fixed finite family of parallel plane traces

Adopted in batch 92 after the [complete nonauthor FPG review](review-finite-parallel-plane-projection-gap.md) and the now completed [UPF prerequisite review](review-uniform-sq-plane-projection-gap.md). The earlier pending-review wording below remains historical. [Frozen chronology and scope](../input/plane-families-source-audit.md).

Unit Ising 3.3.3. Authors: coordinating root and retained_profile_continuation. Root proposed the finite-plane differential annihilator, its compact-parameter dual certificate, and the recovered-energy bound from any one plane. The continuation author reconstructed the joint trace space, supplied the explicit compactness and adjoint details including coinciding planes, and wrote this manuscript. This is a new author candidate, not an independent review.

At this freeze the preceding uniform-p0 manuscript UPF is an author-frozen candidate awaiting complete nonauthor review. We invoke its uniform positive spectral-box conclusion conditionally and identify its exact frozen object in the companion metadata. We do not revise UPF or treat it as already adopted. The new analytic implication proved below is independent of the status of that review.

## 1. Original covariance family and the finite-plane statement

Use the original NKO/SQ family \(\mathfrak K\), the original Gaussian \(w(t,x)=e^{-(t^2+|x|^2)/2}\), and the exact Bochner convention
\[
 \kappa(t,x)=\int_{\mathbb R\times\mathbb R^2}e^{i(qt+p\cdot x)}F(q,p)\,dq\,dp,
 \quad W(q,p)=(2\pi)^{3/2}e^{-(q^2+|p|^2)/2},
 \quad v=\int W^2F=\int w(\kappa*w).
 \tag{FPG1}
\]
These formulas are understood through the tempered covariance and its Gaussian tests; the density need not be globally integrable. The published NKO/PFI input is
\[
 0<v_-=\pi^{3/2}\le v\le v_+=(2\pi)^{3/2},\qquad
 b=\kappa*w,\quad w\le b\le1,\qquad
 \kappa(y)\le C\bigl(|y|^{-3/2}{\bf1}_{|y|\le1}
                  +|y|^{-1}{\bf1}_{|y|>1}\bigr),
 \tag{FPG2}
\]
with one common \(C\) for this fixed model and SQ family. From UPF1–11 we use common \(d,c,L>0\) such that, for each kernel, there is a center \((q_0,p_0)\), \(|(q_0,p_0)|\le L\), for which
\[
 I=(q_0-d,q_0+d),\qquad U=p_0+(-d,d)^2,\qquad
 F(q,p)\ge c\quad\text{on }I\times U .
 \tag{FPG3}
\]
Here \(p_0\) denotes only a box center, not PFI's scalar residual. The fixed original plane orientation is retained. All constants in FPG2–3 are independent of the extracted \(\kappa\).

Let \(M\ge1\) be a fixed integer, \(A\ge0\) a fixed finite position bound, and \(\mathbf s=(s_1,\ldots,s_M)\in[-A,A]^M\). Repeated positions are allowed. Let \(\Phi_\kappa\) denote the centered Gaussian realization of this covariance, or equivalently its real covariance Hilbert space. This auxiliary Gaussian realization does not assert that the original Ising scaling limit is Gaussian. Put \(X=\Phi_\kappa(w)\). Let \(\mathcal H_{\mathbf s}\) be the closed linear span of all plane variables \(\Phi_\kappa(s_j,f)\), for \(f\in\mathcal S(\mathbb R^2;\mathbb R)\) and \(j=1,\ldots,M\). Define
\[
 r_{\mathbf s}(\kappa)
 =\frac{\|X-\operatorname{Proj}_{\mathcal H_{\mathbf s}}X\|_2^2}{v}.
 \tag{FPG4}
\]
This is the complete Gaussian linear trace record: every plane Schwartz test is included before closure.

The new conclusion, conditional only on the stated uniform-box input, is
\[
 \epsilon_{M,A}\le r_{\mathbf s}(\kappa)\le1-\epsilon_{M,A}
 \quad\text{for all }\kappa\in\mathfrak K,\ 
                   \mathbf s\in[-A,A]^M,
 \qquad \epsilon_{M,A}>0.
 \tag{FPG5}
\]
No lower bound on the mutual separations is assumed. Neither \(M\) nor \(A\) is allowed to grow in this assertion. No Binder-defect collapse is used.

## 2. The joint plane traces and their exact spectral norm

The plane trace exists because the common singularity exponent \(3/2\) is below the plane dimension two. More explicitly, use \(\eta\in C_c^\infty(\mathbb R)\), nonnegative of mass one, and its scaled normal mollifier \(\eta_\varepsilon(t)=\varepsilon^{-1}\eta(t/\varepsilon)\) and tests \(\eta_\varepsilon(t-s)f(x)\). Their Fourier transforms in the plus-sign convention are
\[
 e^{iqs}\widehat\eta(\varepsilon q)\widehat f(p),
 \qquad
 \widehat f(p)=\int e^{ip\cdot x}f(x)\,dx,\qquad
 |\widehat\eta|\le1.
 \tag{FPG6}
\]
PFI7–8 give a locally integrable plane spectral fiber \(m(p)=\int F(q,p)\,dq\), with polynomial growth of its ball masses. Thus \(\int m(p)|\widehat f(p)|^2dp<\infty\) for Schwartz \(f\). Dominated convergence shows that these slabs converge in the covariance Hilbert norm to a plane variable with spectral coefficient \(e^{iqs}\widehat f(p)\). For finitely many planes, summing these convergent vectors gives the joint trace. The real-space limit has covariance \(\kappa(s_i-s_j,x-y)\): the bound by an integrable tangential \(|x-y|^{-3/2}\) singularity and Schwartz decay also gives the corresponding direct limit.

Consequently every finite real plane linear combination \(Y=\sum_j\Phi_\kappa(s_j,f_j)\), after grouping terms on the same labelled plane, satisfies
\[
 \|X-Y\|_2^2
 =\int F(q,p)
       \left|W(q,p)-\sum_{j=1}^M e^{iqs_j}\widehat f_j(p)\right|^2\,dq\,dp.
 \tag{FPG7}
\]
The use of complex coefficients in the lower bound below enlarges the admissible finite-dimensional approximation space, so it is valid for the real Gaussian span. We do not need a full-fiber inverse matrix, a Moore–Penrose formula, or a direct-integral characterization of the closed plane span.

## 3. Uniform annihilator certificate, including coincident positions

Write \(g(q)=e^{-q^2/2}\), and choose once and for all a nonnegative nonzero \(\chi\in C_c^\infty((-d,d))\) which is positive on an open interval. For \(\mathbf s\in[-A,A]^M\) set
\[
 P_{\mathbf s}=\prod_{j=1}^M(\partial_q-i s_j),\qquad
 G_{\mathbf s}=P_{\mathbf s}g,\qquad
 \chi_{q_0}(q)=\chi(q-q_0),\qquad
 \psi_{\mathbf s,q_0}=P_{\mathbf s}^{*}
                         (\chi_{q_0}G_{\mathbf s}).
 \tag{FPG8}
\]
The adjoint is the ordinary complex \(L^2(dq)\) formal adjoint:
\(P_{\mathbf s}^{*}=\prod_j(-\partial_q+i s_j)\).
All boundary terms vanish because \(\chi_{q_0}\) is compactly supported inside \(I\).

For any \(\mathbf z\in\mathbb C^M\), the function
\(u(q)=\sum_j z_j e^{iqs_j}\) is annihilated by \(P_{\mathbf s}\). This remains true when positions coincide: the product has the required factor for every exponential, with any additional multiplicity harmless. With inner product linear in the first argument, integration by parts gives
\[
 N(\mathbf s,q_0):=\int\chi_{q_0}|G_{\mathbf s}|^2\,dq
 =\langle P_{\mathbf s}(g-u),\chi_{q_0}G_{\mathbf s}\rangle
 =\langle g-u,\psi_{\mathbf s,q_0}\rangle .
 \tag{FPG9}
\]
The rightmost pairing is over \(I\), since the dual test is supported there.

The function \(G_{\mathbf s}\) equals \(g\) times a polynomial of degree exactly \(M\) with leading coefficient \((-1)^M\). To see this directly, applying \(\partial_q-i s\) to \(gQ\) replaces \(Q\) by \(Q'-qQ-isQ\); starting from \(Q=1\), each application raises the degree by one and changes the leading coefficient's sign. Thus this polynomial cannot vanish on any open interval, for any \(\mathbf s\), including repeated positions.

It follows that \(N(\mathbf s,q_0)>0\) for every parameter. All coefficients and all derivatives in FPG8 depend continuously on \(\mathbf s\); translation of the fixed bump depends continuously on \(q_0\). Their supports lie in one compact \(q\)-interval when \(|q_0|\le L\). Therefore, on the compact parameter set \([-A,A]^M\times[-L,L]\),
\[
 n_{M,A}:=\min N(\mathbf s,q_0)>0,\qquad
 B_{M,A}:=\max\|\psi_{\mathbf s,q_0}\|_2^2<\infty .
 \tag{FPG10}
\]
Also \(B_{M,A}>0\): FPG9 with \(u=0\) would contradict \(N>0\) if the dual vanished. No conditioning number for a nearly colliding exponential basis enters.

Cauchy–Schwarz in FPG9 proves the uniform approximation bound
\[
 \inf_{\mathbf z\in\mathbb C^M}
      \int_I\left|g(q)-\sum_jz_j e^{iqs_j}\right|^2dq
 \ \ge\ \frac{n_{M,A}^2}{B_{M,A}}
 =:\zeta_{M,A}>0 .
 \tag{FPG11}
\]
The constants also depend on the already fixed common \(d,L,\chi\). Their notation suppresses only those fixed family constants.

## 4. Complete-trace residual and its recovered side

For \(p\in U\), put
\(a_p=(2\pi)^{3/2}e^{-|p|^2/2}\).
Then \(W(q,p)=a_p g(q)\) and
\[
 a_p\ge a_*:=(2\pi)^{3/2}e^{-(L+\sqrt2d)^2/2}>0.
\]
Applying FPG11 to the coefficients \(\widehat f_j(p)/a_p\), then restricting FPG7 to the positive box FPG3, gives
\[
 \|X-Y\|_2^2
 \ge c\int_U a_p^2\zeta_{M,A}\,dp
 \ge c\,|U|\,a_*^2\zeta_{M,A},
 \qquad
 r_{\mathbf s}(\kappa)\ge
 \frac{c|U|a_*^2\zeta_{M,A}}{v_+}
 =:\epsilon^{\rm loss}_{M,A}>0.
 \tag{FPG12}
\]
This was proved for every finite plane combination, with the same lower bound. The distance to their Hilbert closure is the infimum of exactly those distances, so the bound survives the complete record. This passage uses only Hilbert-space density and no additional interchange of physical scales, record truncations, or inverse operators.

For the upper residual bound, write \(a(x)=e^{-|x|^2/2}\) on the plane. The original unnormalized plane operator \(T=\sqrt a\,\kappa_P\,\sqrt a\) has one common Schur bound \(\|T\|\le\Theta<\infty\), from FPG2. Select any listed plane \(s=s_j\) and its single Schwartz test \(a^2\), writing \(Z=\Phi_\kappa(s,a^2)\). The original source potential bound gives
\[
 \operatorname{Cov}(X,Z)=\int a(x)^2b(s,x)\,dx
 \ge e^{-A^2/2}\int a^3
 =e^{-A^2/2}\frac{2\pi}{3},\qquad
 \operatorname{Var}(Z)
 =\langle a^{3/2},Ta^{3/2}\rangle
 \le\Theta\frac{2\pi}{3}.
 \tag{FPG13}
\]
The covariance is positive, so this test has nonzero variance. Projection onto this one variable is contained in the complete record, and hence
\[
 1-r_{\mathbf s}(\kappa)
 \ge\frac{\operatorname{Cov}(X,Z)^2}{v\,\operatorname{Var}(Z)}
 \ge\frac{e^{-A^2}(2\pi/3)}{v_+\Theta}
 =:\epsilon^{\rm rec}_A>0 .
 \tag{FPG14}
\]
Taking \(\epsilon_{M,A}=\min(\epsilon^{\rm loss}_{M,A},
\epsilon^{\rm rec}_A,1/4)\) proves FPG5.

## 5. Quantifiers, dependencies and the original gap

All plane positions are deterministic parameters of the extracted continuum covariance. The bound is uniform over them and over the actual SQ kernel family, for each fixed \(M,A\). It includes repeated planes, positions converging toward each other, and an arbitrary number of Schwartz tests on each of the \(M\) planes. There is no claimed useful quantitative dependence on \(M,A\), no claim for \(M\to\infty\), and no claim for planes at unbounded positions. Arbitrary changing orientations are outside this statement.

The proof has no defect-zero assumption and no random-current law. It neither replaces a microscopic hard plane by its continuum trace nor rules out hidden boundary information. A positive residual from a fixed finite number of continuum Gaussian traces is compatible with recovery from increasingly many layers. It does not imply a positive native-information floor or a non-Gaussian Ising limit.

The only new uniform spectral input is the exact UPF author freeze identified in the metadata; UPF itself builds on published NKO, PFI and the base arbitrary-tangent spectral comparison. PFI's actual trace convention and complete-record meaning are retained here. The annihilator implication FPG8–12 and the one-test recovered bound FPG13–14 are fully proved in this manuscript. No finite-plane pseudoinverse, separation estimate, or unproved continuity of optimal inverse energies is invoked.

Root supplied the new finite-plane annihilator framework and the one-plane recovered-side route; both are author contributions. The continuation author completed and checked the details. A complete independent nonauthor review is still required, and UPF's pending review remains a separate prerequisite for adoption. All earlier frozen manuscripts and peer paths remain unchanged.
