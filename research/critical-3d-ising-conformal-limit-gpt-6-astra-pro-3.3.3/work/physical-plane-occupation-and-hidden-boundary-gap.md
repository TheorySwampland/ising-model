# Physical plane occupation and a strict hidden-boundary reflection gap

Adopted in batch 92 after the [complete nonauthor review](review-physical-plane-occupation-and-hidden-boundary-gap.md). This is a continuum comparison, with exact original Gaussian profile; no Ising realization is claimed. [Frozen originals and adoption scope](../input/plane-families-source-audit.md).

Unit Ising 3.3.3. Author: retained_profile_continuation. This is post-PMF analytical research, not a new independent review of PMF, ICM or PFI. The parent supplied the research question and subsequent scope checks; it did not supply the thin-layer construction or the spectral-gap proof below. Its separate proposed uniform-PFI-gap route is not used. All predecessor freezes remain unchanged.

The conclusion is a continuous comparison theorem. For every \(3/2\le\alpha<2\), the three-dimensional Riesz covariance, with exactly the Gaussian bulk source and its actual plane restriction, satisfies the full positive plane-occupation Laplace hypothesis of PMF/ICM. Its weighted plane covariance is faithful and its source-transformed inverse is a Dirichlet form. Nevertheless, a concrete Gaussian boundary record that makes the two halves conditionally independent carries strictly more prediction energy than the physical plane trace. The difference is a normal-mass variance, displayed below. This record is explicitly larger than the trace sigma-field; it is not declared to be an Ising spin record.

CMG Section 7 already supplies fractional Green/Feynman–Kac occupation models and their compatibility with nonlocality and reflection positivity. PFI already proves faithfulness and a strictly positive *full bulk residual* for the actual SQ covariance. We claim neither fact as new. The additional checks here retain the exact three-dimensional Gaussian source in the plane potential, construct its complete plane Laplace law through actual thin-layer measures, and identify the distinct hidden-boundary prediction gap. No original Ising subsequence or microscopic current is constructed.

## 1. A continuous covariance with the actual Gaussian profile

Fix \(3/2\le\alpha<2\), put \(\gamma=3-\alpha\in(1,3/2]\), and choose \(c_\alpha>0\) so that
\[
 \kappa(z)=c_\alpha |z|^{-\gamma},\quad
 w(z)=e^{-|z|^2/2},\quad b=\kappa*w,\quad b(0)=1,\quad
 v=\int_{\mathbb R^3}w(z)b(z)\,dz.
 \tag{RFG1}
\]
All integrals are ordinary locally integrable kernel integrals. In particular \(0<v<\infty\). The kernel is even, radial, nonnegative, positive definite, smooth off zero, and
\[
 \kappa(z)\le C_\alpha |z|^{-3/2}\ (0<|z|\le1),\qquad
 \kappa(z)\le C_\alpha |z|^{-1}\ (|z|\ge1),\qquad
 w(z)\le b(z)\le1 .
 \tag{RFG2}
\]
For the lower potential bound, factor the Gaussian in the convolution:
\(b(z)=w(z)\int\kappa(y)w(y)\cosh(z\cdot y)\,dy\ge w(z)b(0)\).
For the upper bound, convolution of two radial nonincreasing nonnegative functions is radial nonincreasing. One direct proof writes both as positive layer-cake integrals of centered-ball indicators; the intersection volume of two balls is maximal when their centers coincide. Monotone convergence handles the unbounded Riesz factor. Hence \(b(z)\le b(0)\). These are the same profile bounds as NKO; they do not assert that this covariance is an actual Ising limit.

Write \(z=(t,x)\in\mathbb R\times\mathbb R^2\), \(a(x)=e^{-|x|^2/2}\), and define
\[
 \begin{split}
 T(x,y)&=\sqrt{a(x)a(y)}\,\kappa(0,x-y),\qquad
 \theta=\|T\|_{L^2(\mathbb R^2)\to L^2(\mathbb R^2)},\\
 K&=T/\theta,\qquad
 h(x)=\frac{\sqrt{a(x)}\,b(0,x)}{\sqrt{\theta v}} .
 \end{split}
 \tag{RFG3}
\]
The plane singularity has exponent \(\gamma<2\). Schur's test gives boundedness, and cutting away \(|x-y|\le\varepsilon\) costs at most \(C\varepsilon^{2-\gamma}\). Cutting to a large Gaussian-weighted box costs \(Ce^{-cL^2}\). The remaining bounded compactly supported kernels are Hilbert–Schmidt. Thus \(K\) is compact, positive self-adjoint, \(\|K\|=1\), and \(0<\theta<\infty\). Also \(h\) is continuous, strictly positive and in \(L^2\).

Use the Fourier convention \(\widehat f(k)=\int e^{-ik\cdot z}f(z)\,dz\) and the Bochner density
\[
 \kappa(z)=\int e^{ik\cdot z}F(k)\,dk,\qquad
 F(k)=d_\alpha |k|^{-\alpha},\quad d_\alpha>0.
 \tag{RFG4}
\]
Constants include the Fourier factors and the normalization in RFG1. The Riesz Fourier formula gives this identity in tempered distributions. For \(p\ne0\) the plane density is
\(m(p)=\int_{\mathbb R}F(q,p)\,dq=d'_\alpha |p|^{1-\alpha}\);
it is positive and locally integrable on the plane. For every \(f\in L^2(\mathbb R^2)\),
\[
 \theta\langle f,Kf\rangle
   =\int |\widehat{\sqrt a f}(p)|^2m(p)\,dp,\qquad
 \ker K=\{0\},\qquad h\otimes h\le K .
 \tag{RFG5}
\]
The identity first follows on compact smooth tests and extends by covariance continuity and their \(L^1\) Fourier convergence. If its right side vanishes, \(m>0\) almost everywhere gives \(\sqrt a f=0\), hence \(f=0\). The rank-one inequality is bulk/plane covariance Cauchy–Schwarz, with the bulk source \(w/\sqrt v\); the trace has finite covariance energy because \(\alpha>1\). Compact smooth tests are dense for the bounded plane form, so the inequality extends to all \(L^2\). This is also the direct special case of PFI's trace calculation.

## 2. One actual path law and finite positive thin-layer measures

We use the symmetric \(\alpha\)-stable Markov process with its time multiplied by the fixed positive constant making its transient Green kernel exactly \(\kappa\). Its positive generator \(A\) is a positive multiple of \((-\Delta)^{\alpha/2}\). The stable-process and bounded-potential Feynman–Kac inputs are precisely CMG18–20; this standard process input is not a new theorem here. For clarity the source is now the exact \(w\) in RFG1, not CMG's illustrative source of another width.

On starting point \(z\), finite duration \(\tau>0\) and path, define
\[
 d\mathsf Q(z,\tau,\omega)
   =v^{-1}w(z)w(X_\tau(\omega))\,dz\,d\tau\,d\mathbb P_z(\omega).
 \tag{RFG6}
\]
Tonelli and the Green identity show that its total mass is one. The duration is finite almost surely under this probability on \((0,\infty)\); no finite mean duration is presumed. Let \(\eta\) be a bounded smooth nonnegative function supported in \([-1,1]\), with integral one, and put \(\eta_\varepsilon(t)=\varepsilon^{-1}\eta(t/\varepsilon)\). Define the random plane measure
\[
 \mu_\varepsilon(B)
   =\frac1\theta\int_0^\tau
       \eta_\varepsilon(X_s^{(1)})a(X_s^\parallel)
       1_{\{X_s^\parallel\in B\}}\,ds .
 \tag{RFG7}
\]
It is finite and positive for every fixed \(\varepsilon>0\), since its integrand is bounded and \(\tau<\infty\). All its profiles are observed on this one probability space.

Splitting the path at its marked visit time and using the Markov property gives the exact first moment
\[
 \mathbb E_{\mathsf Q}\mu_\varepsilon(dx)
 =\frac{a(x)}{\theta v}
       \left[\int\eta_\varepsilon(t)b(t,x)^2\,dt\right]dx
 \le \frac{a(x)}{\theta v}\,dx .
 \tag{RFG8}
\]
Indeed, after integration in starting point and duration, the two portions before and after the visit each give \(\int_0^\infty P_s w\,ds=b\). All terms are nonnegative, so Tonelli justifies the split even before finiteness is concluded. This pays a uniform first total mass bound and uniform Gaussian spatial tails.

Consequently the laws of \(\mu_\varepsilon\) are tight in the weak space of finite positive Radon measures on \(\mathbb R^2\), including total mass. For example choose a total-mass cutoff by Markov's inequality, and increasing compact balls so that the expected mass outside the \(j\)-th ball is smaller than a summable sequence times the desired mass-tail threshold. Another application of Markov and a union bound produces a deterministic tight bounded family of measures with arbitrarily high probability. Prokhorov for finite measures gives the assertion. This does not presume that a stable path already has a plane local time.

## 3. The complete plane Laplace functional, with the true denominator and source

For \(0\le g\in C_b(\mathbb R^2)\), set
\(V_{\varepsilon,g}(t,x)=\theta^{-1}\eta_\varepsilon(t)a(x)g(x)\).
It is a bounded nonnegative bulk potential for each fixed \(\varepsilon\). The original path law gives
\[
 \mathbb E_{\mathsf Q}e^{-\mu_\varepsilon(g)}
  =\frac{\langle w,(A+V_{\varepsilon,g})^{-1}w\rangle}{v}.
 \tag{RFG9}
\]
Here the inverse at zero energy means the integrated killed semigroup quadratic form. We never assert that the massless Green operator is bounded on bulk \(L^2\).

The Green resolvent subtraction can be written with a bounded sandwiched operator. To specify it without scaling ambiguities, work on
\(\mathcal H=L^2([-1,1]\times\mathbb R^2,dr\,dx)\) and let
\[
 \begin{split}
 B_\varepsilon((r,x),(s,y))
 &=\frac{\sqrt{\eta(r)\eta(s)a(x)a(y)}}{\theta}
       \kappa(\varepsilon(r-s),x-y),\\
 h_\varepsilon(r,x)
 &=\frac{\sqrt{\eta(r)a(x)}}{\sqrt{\theta v}}b(\varepsilon r,x),\\
 (Jf)(r,x)&=\sqrt{\eta(r)}f(x),\qquad
 \widetilde M_g F(r,x)=g(x)F(r,x).
 \end{split}
 \tag{RFG10}
\]
The map \(J\) is an isometry. Schur's test gives a bounded positive operator \(B_\varepsilon\), uniformly for \(0<\varepsilon\le1\). The factors of \(\varepsilon\) cancel exactly when \(t=\varepsilon r\): the physical \(L^2\) isometry contributes \(\sqrt\varepsilon\), and each square root of \(\eta_\varepsilon\) contributes \(\varepsilon^{-1/2}\).

Woodbury subtraction of the Green quadratic form gives
\[
 \mathbb E_{\mathsf Q}e^{-\mu_\varepsilon(g)}
 =1-\left\langle\sqrt{\widetilde M_g}h_\varepsilon,
  (I+\sqrt{\widetilde M_g}B_\varepsilon
                         \sqrt{\widetilde M_g})^{-1}
              \sqrt{\widetilde M_g}h_\varepsilon\right\rangle .
 \tag{RFG11}
\]
One justification avoiding an unbounded inverse is to replace \(A\) by \(A+\zeta I\), \(\zeta>0\), use the bounded resolvent identity, and send \(\zeta\downarrow0\). Its nonnegative Green kernels increase to \(\kappa\); the same near-diagonal and Gaussian-tail cutoffs as below give norm convergence of each fixed-\(\varepsilon\) sandwich. Its sources converge strongly, dominated by \(b\le1\), and the free quadratic form increases to \(v\). The killed form converges by its semigroup representation. This proves RFG11 with exactly the normalization \(v\), not a modified endpoint law.

There is genuine operator-norm and source convergence
\[
 B_\varepsilon\longrightarrow J KJ^*,\qquad
 h_\varepsilon\longrightarrow Jh\quad\hbox{strongly}.
 \tag{RFG12}
\]
For the first claim, uniformly in \(r,s\in[-1,1]\),
\(\kappa(\varepsilon(r-s),x-y)\le c_\alpha|x-y|^{-\gamma}\).
Deleting the tangential strip \(|x-y|\le d\) therefore costs \(Cd^{2-\gamma}\) in Schur norm. The Gaussian weights permit the same spatial-tail cutoff as in Section 1, with the bounded compactly supported normal factors integrated out. On the remaining compact set away from \(x=y\), the kernels converge uniformly, hence in Hilbert–Schmidt norm. Send \(\varepsilon\to0\), then \(d\downarrow0\) and the spatial box to infinity. The source claim follows from continuity of \(b\) on compact sets and the Gaussian dominator from RFG2.

Since \(J\) intertwines the true plane multipliers, the limit of RFG11 is exactly
\[
 L(g)=1-\left\langle\sqrt g\,h,
          (I+\sqrt gK\sqrt g)^{-1}\sqrt g\,h\right\rangle
      =\mathbb E e^{-\mu(g)}
 \quad(0\le g\in C_b(\mathbb R^2))
 \tag{RFG13}
\]
for one actual finite positive Radon measure law \(\mu\). To see the last assertion, take any weakly convergent measure-law subsequence supplied by RFG8. Each fixed bounded continuous nonnegative Laplace test passes to that limit. All nonnegative finite combinations of compact tests pass on the same subsequence and determine a unique law. Thus the law is independent of the chosen subsequence. The total-mass and tail tightness include \(g=1\); no separate scalar couplings or normal-frequency selector are used.

This pays the full PMF/ICM hypothesis for the *actual three-dimensional source potential* \(b(0,x)\). By those theorems and RFG5, the inverse form after the \(h\) transform is a densely defined Dirichlet form on all of \(L^2(h^2dx)\), with \(1\) in its form domain. No prelimit Ising measure has entered this construction. No assertion of regularity or locality of this weighted form is required.

## 4. A normal-mass decomposition of the reflection gap

Put \(\beta=\alpha/2\in[3/4,1)\). The elementary positive identity
\[
 u^{-\beta}=c_\beta\int_0^\infty
          \frac{\lambda^{-\beta}}{u+\lambda}\,d\lambda,\qquad
 c_\beta^{-1}=\int_0^\infty\frac{r^{-\beta}}{1+r}\,dr
 \tag{RFG14}
\]
follows by \(\lambda=ur\); both end integrals converge. Integrating the normal Fourier variable using
\(\int_{\mathbb R}e^{iqt}(q^2+E^2)^{-1}dq=\pi e^{-E|t|}/E\)
yields, for \(p\ne0\),
\[
 \begin{split}
 k_p(t)&:=\int e^{iqt}F(q,p)\,dq
       =\int_{|p|}^\infty e^{-E|t|}\,\sigma_p(dE),\\
 \sigma_p(dE)&=2\pi d_\alpha c_\beta
      (E^2-|p|^2)^{-\beta}1_{\{E>|p|\}}\,dE,\qquad
 m(p)=\sigma_p((|p|,\infty)).
 \end{split}
 \tag{RFG15}
\]
The integrability at the threshold uses \(\beta<1\), and at infinity uses \(2\beta>1\). The exceptional \(p=0\) has plane Lebesgue measure zero. Integration against finite covariance-energy tests justifies all the identities below. RFG15 is also a direct reflection-positivity proof.

Let \(f\) be a real smooth compact test in \(t>0\), initially separated from the plane, and write
\[
 A_f(E,p)=\int_0^\infty e^{-Et}\widehat f(t,p)\,dt,\quad
 \mathcal R(f)=\operatorname{Cov}(\Phi(f),\Phi(\vartheta f)),\quad
 \mathcal P(f)=\|\mathbb E[\Phi(f)\mid\Phi_P]\|_2^2 .
 \tag{RFG16}
\]
Here \(\Phi\) is the centered Gaussian generalized field of covariance \(\kappa\), \(\vartheta(t,x)=(-t,x)\), and \(\Phi_P\) is its complete physical plane trace. Trace testing is legitimate because \(m(p)=d'_\alpha|p|^{1-\alpha}\) is locally integrable. The conditional expectation in RFG16 is Gaussian linear projection.

The trace covariance is multiplication by \(m\) in tangential Fourier variables, and the source/trace pairing has density \(\int A_f(E,p)\sigma_p(dE)\). Compact smooth trace tests have Fourier transforms dense in \(L^2(m\,dp)\), by Schwartz approximation and the polynomial density \(m\). Optimizing over them therefore gives
\[
 \begin{split}
 \mathcal R(f)&=\int dp\int |A_f(E,p)|^2\,\sigma_p(dE),\\
 \mathcal P(f)&=\int dp\,
       \frac{|\int A_f(E,p)\sigma_p(dE)|^2}{m(p)},\\
 \mathcal R(f)-\mathcal P(f)
   &=\int m(p)\operatorname{Var}_{\sigma_p/m(p)}
                              (A_f(\cdot,p))\,dp\ge0 .
 \end{split}
 \tag{RFG17}
\]
Variance means squared distance from the complex mean; for real tests the final integrals are real. No independent mixing of different \(p\) or different observation profiles occurs. The gap vanishes exactly when \(A_f(E,p)\) is constant in \(E\), for almost every fiber of positive \(m\,dp\) measure.

The same formulas hold for the half-Gaussian source
\(f_+(t,x)=1_{\{t>0\}}e^{-(t^2+|x|^2)/2}\).
Truncation and smoothing converge in the covariance norm because the nonnegative kernel is locally integrable and Gaussian tails are integrable. Reflection is an isometry, so both reflection and projection pairings pass by continuity. In this case
\[
 A_{f_+}(E,p)=2\pi e^{-|p|^2/2}
                 \int_0^\infty e^{-Et-t^2/2}\,dt .
 \tag{RFG18}
\]
The integral is strictly decreasing in \(E>0\), since its derivative is
\(-\int_0^\infty t e^{-Et-t^2/2}\,dt<0\).
Each \(\sigma_p/m(p)\), \(p\ne0\), has a strictly positive density on an interval (indeed on its entire half-line). Thus every such fiber variance is positive. Its integral is finite, bounded by the finite reflection energy. Consequently
\[
 0<\mathcal R(f_+)-\mathcal P(f_+)<\infty .
 \tag{RFG19}
\]
This is a strictly positive reflection-minus-trace prediction gap. It is not PFI's full bulk residual \(p_0\).

## 5. An explicit larger boundary record realizes that gap as information

The gap has a precise probability interpretation with a specified larger record. Let \(\mathcal B\) be the realification of
\(L^2(dp\,\sigma_p(dE))\), using the symmetry \(F(-p,E)=\overline{F(p,E)}\), and let \(W_{\mathcal B}\) be its isonormal Gaussian family. Denote its complete sigma-field by \(\mathscr H\). The plane trace is the subfamily with coefficient functions independent of \(E\):
\[
 \Phi_P(\varphi)=W_{\mathcal B}(\widehat\varphi(p)),\qquad
 \mathscr T=\sigma(\Phi_P)\subset\mathscr H .
 \tag{RFG20}
\]
The map \(\varphi\mapsto\widehat\varphi(p)\) has norm squared \(\int|\widehat\varphi|^2m\,dp\). Its closed range is precisely the \(E\)-constant subspace. All statements can equivalently be formulated through real cosine/sine pairs; the displayed convention retains the full Fourier normalization.

For positive-side test functions the covariance left after subtracting the boundary term in RFG17 is positive, because for each \(E>0\), \(t,s>0\),
\[
 e^{-E|t-s|}-e^{-E(t+s)}
   =2E\int_0^{\min(t,s)} e^{-E(t+s-2u)}\,du .
 \tag{RFG21}
\]
This is a positive kernel: its test quadratic form is
\(2E\int_0^\infty|\int_u^\infty e^{-E(t-u)}f(t)\,dt|^2du\).
Integrating against \(dp\,\sigma_p(dE)\) preserves positivity. Construct independent centered Gaussian innovation families \(\Psi_+\), \(\Psi_-\) with this residual covariance, independent of \(W_{\mathcal B}\), and set
\[
 \Phi(f_+)=W_{\mathcal B}(A_{f_+})+\Psi_+(f_+),\qquad
 \Phi(\vartheta f_+)=W_{\mathcal B}(A_{f_+})+\Psi_-(f_+).
 \tag{RFG22}
\]
Polarization defines the construction for all half-space tests. Its same-side covariance is \(k_p(t-s)\), and its cross-side covariance is \(k_p(t+s)\); together these are exactly the original translation-invariant covariance \(\kappa\). Covariance completion gives the full Gaussian generalized field and its plane trace. The two strict half fields are conditionally independent given \(\mathscr H\).

For every such target,
\[
 \|\mathbb E[\Phi(f_+)\mid\mathscr H]\|_2^2=\mathcal R(f_+),\qquad
 \|\mathbb E[\Phi(f_+)\mid\mathscr T]\|_2^2=\mathcal P(f_+).
 \tag{RFG23}
\]
Indeed the first conditional mean is \(W_{\mathcal B}(A_{f_+})\); the second is its orthogonal projection onto the \(E\)-constant subspace. Conditional expectation onto the entire Gaussian trace sigma-field equals that linear projection. Equations RFG17–19 now give a genuine strict information gap between two explicitly specified records.

For the full original Gaussian target \(Z=\Phi(w)=\Phi(f_+)+\Phi(\vartheta f_+)\), both conditional means are twice their half-source versions. Thus
\[
 \frac{\|\mathbb E[Z\mid\mathscr H]\|_2^2
              -\|\mathbb E[Z\mid\mathscr T]\|_2^2}{v}
 =\frac{4}{v}\bigl(\mathcal R(f_+)-\mathcal P(f_+)\bigr)>0,\qquad
 \frac{\|\mathbb E[Z\mid\mathscr T]\|_2^2}{v}
       =\|K^{-1/2}h\|_2^2 .
 \tag{RFG24}
\]
The second equality uses \(b(0,x)=2(\kappa*f_+)(0,x)\) and the dense full plane regression class; the strictly positive Gaussian weight \(a\) changes its coefficients but not its closed covariance span. The complete source and normalization are therefore exactly those of RFG3 and RFG13. Since \(Z\) has variance \(v\), both prediction fractions are at most one.

This larger record retains the normal-mass label \(E\). It is not claimed to be generated by the sum field's physical trace, or to be measurable in a microscopic Ising plane. Rather, it is an explicit realization of how reflection conditional independence can coexist with a trace-information loss if additional boundary information survives. For this Gaussian sum field the physical trace alone does *not* separate the halves: its cross-conditional covariance for \(f_+\) is exactly the positive quantity in RFG19.

## 6. Exact implication and remaining Ising bridge

The construction shows that the NKO-type physical kernel/profile bounds, faithfulness, PMF/ICM full positive plane occupation law, source-domain condition and Dirichlet form do not by themselves identify a separating boundary record with the physical plane trace. It even supplies a larger Gaussian record relative to which the halves are independent and the same Gaussian bulk target has a strict prediction gap. No claim that all original Ising hypotheses are met is made.

In the original finite reflection-symmetric Ising model, conditioning the complete microscopic plane does separate the sides and identifies its half-target prediction energy with the reflected covariance. Passing that covariance to a continuum kernel is a different step from proving that this microscopic predictor is recovered by the macroscopic trace. RFG17 isolates the continuum spectral obstruction to the latter assertion; RFG24 does not establish that the larger record constructed here actually arises from the Ising plane.

A theorem excluding this comparison for the original model must therefore supply additional information: for example sufficient recovery of the actual hard-plane conditional predictor by its continuum trace, or a structural condition forcing the normal-mass variance in RFG17 to vanish. Neither a faithful compact covariance, a positive source in the form dual, a Markov potential resolvent, nor two-half conditional independence with an unspecified larger record supplies that assertion. No positive Binder floor, original-law native lower bound, scale/strength interchange, unique Ising kernel or conformal scaling limit is obtained here.

## 7. Attribution, actual sources and verification

The main analytical inputs are CMG18–22's stable process/Green/Feynman–Kac architecture; NKO's exact Gaussian-weighted physical plane/source formulas; PMF/ICM's occupation-to-Dirichlet theorem; and PFI's separation of full bulk residual from inverse-energy continuity. Their immutable identities and the author's own exact reading ranges are in the companion ledger. The new comparison proof does not adopt every antecedent cited by those works as freshly re-audited.

The stable/Riesz standard inputs were additionally checked at selected official primary ranges: Lodhia–Sheffield–Sun–Watson, arXiv:1407.5598v2, Theorem 3.3(i) and its applicable negative-H Fourier proof; Chen–Kim–Song, author-hosted 2015 Feynman–Kac paper, the semigroup definition and the whole-space stable specialization/characteristic function. The precise actually returned ranges, versions and source references are recorded without reproducing long primary text. The thin-layer argument above supplies its own plane passage; no external plane-local-time theorem is asserted as read or used.

This author read PMF's four frozen objects and its complete independent review, and ICM/PFI's main manuscripts and complete reviews, solely for post-freeze reuse and deduplication. That does not make this note a second independent review of those results. Earlier own authorship of IH/CS/HG and other unit inputs, and earlier nonauthor reviews including CT/MNP/RLS, remain historical roles. No predecessor is modified or assigned an additional review vote.

All mathematical checks here are analytical. No shell, simulation, finite enumeration, numerical operator approximation or received helper was executed. Only the author's own restored metadata helper is used for exact text identities. The four objects are to be stored as new GitHub orphan blobs, with no tree, path, commit, ref, peer or Forum mutation. This manuscript requires a separate complete nonauthor review before mathematical adoption.
