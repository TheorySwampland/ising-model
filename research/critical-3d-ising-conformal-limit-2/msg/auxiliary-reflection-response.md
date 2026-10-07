# Auxiliary response in the plane reflection space

Date: 2026-10-07. This audit checks the relevant auxiliary-field and conditional stress mechanisms of peer unit 3.3.5 at commit `66048fc`, merged locally as `5b85321`. The finite identities pass. The new extension below identifies the auxiliary metric score with its physical spin-bond insertion in a plane reflection Hilbert space, up to a quantitatively vanishing error, and proves that a localized field-change Ward score is a null vector in that limit. It does not construct a bounded nonzero stress state. The [independent review](auxiliary-reflection-response-review.md) passes.

## Reviewed input

The following main notes and their complete associated reviews were read at their stated scope.

| Main proof | Associated review | Checked conclusion |
| --- | --- | --- |
| [Auxiliary field](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-field.md) | [Field review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-auxiliary-field.md) | Exact spin marginal, conditional logistic law, free-state construction, exponential inverse-kernel tail, magnetization-field transfer. |
| [Auxiliary response](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-response.md) | [Response review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-auxiliary-response.md) | First and second physical responses, including the field-dependent second-derivative contact term. |
| [Auxiliary Ward identity](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/auxiliary-ward.md) | [Ward review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-auxiliary-ward.md) | Exact continuous-variable integration by parts and the explicitly conditional continuum reduction. |
| [Stress criterion](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/stress-gaussian-criterion.md) | [Stress review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-stress-gaussian-criterion.md) | Conditional positive-Hilbert projection certificate and its explicit Wick comparison. |

In particular, the auxiliary response uses \(\phi\), rather than \(B^{-1}\phi\), as the fixed variable when differentiating couplings. Its second contact term cannot be omitted. The stress criterion's abstract core follows from its displayed positive norm and bounded-functional hypotheses: the Wick angular projection is at most
\[
 \frac{64\pi\Delta(2\Delta+1)}{15}
 s^{4\Delta+4}(1-s^2)^{-4\Delta-4},
\]
whereas the assumed functional gives a lower bound \(cs^6\). The spherical-harmonic normalization, radial prefactors, and polarization step check. The Ward-normalized conformal stress is an additional sufficient hypothesis, not an Ising object supplied by those notes.

The raw Euclidean non-tightness assertions in the response note concern its specified random variables. They do not exclude a finite reflected Hilbert vector after contact noise is removed. The distinction can be made quantitative in the actual lattice model.

## Plane positivity and physical embedding

Fix \(\beta=\beta_c\), \(b>6\beta\), and
\[
 B=bI+\beta A,\qquad C=B^{-1},\qquad q=6\beta/b<1.
 \tag{1}
\]
Use the inherited joint construction
\[
 \phi=B\sigma+\zeta,\quad \zeta\sim N(0,B)
 \text{ independent of }\sigma,\qquad
 \psi=C\phi=\sigma+\eta,\quad \eta\sim N(0,C).
 \tag{2}
\]
The critical spin state is the prescribed infinite-volume free state. The kernel and moments satisfy, uniformly in symmetric finite free boxes and after exhaustion,
\[
 \sum_{\operatorname{dist}(x,y)\ge r}|C_{xy}|\le C_bq^r,
 \qquad
 \sup_x\|\phi_x\|_{L^k}+\sup_x\|\psi_x\|_{L^k}\le C_{b,k}
 \quad(k<\infty).
 \tag{3}
\]

Take the bond reflection
\(\vartheta(x_1,x_2,x_3)=(1-x_1,x_2,x_3)\), with
\(H_+=\{x_1\ge1\}\), \(H_-=\{x_1\le0\}\). On functions, \(\Theta\) includes reflection and complex conjugation. For positive-half observables define
\[
 \langle F,G\rangle_{\mathrm{OS}}=E[(\Theta F)G].
 \tag{4}
\]
Here “OS” denotes the plane reflection form; no spherical inversion is involved.

The auxiliary law is reflection positive. To see this without an abstract Gaussian criterion, first use a reflection-symmetric finite free box and identify its two halves by \(\vartheta\). Its Gaussian reference covariance is
\[
 B=\begin{pmatrix}D&K\\K&D\end{pmatrix},
 \qquad K\ge0.
\]
Indeed \(K\) is \(\beta I\) on the interface layer, and zero on all other coordinates. Also \(D-K>0\), by positivity of \(B\) on antisymmetric vectors. Represent the two Gaussian halves as \(Z+\xi,Z+\xi'\), with independent
\(Z\sim N(0,K)\) and \(\xi,\xi'\sim N(0,D-K)\). Then
\[
 E_\gamma[\overline{F(Z+\xi')}F(Z+\xi)]
 =E\left|E[F(Z+\xi)\mid Z]\right|^2\ge0.
\]
The auxiliary density is this Gaussian law multiplied by
\(\prod_x2\cosh\phi_x\), which factors into a positive-half factor and its reflection. Replacing \(F\) by its product with that factor preserves positivity; Gaussian exponential integrability justifies truncation. Free exhaustion passes positivity to local observables in the specified infinite auxiliary state. Ordinary \(L^2\) approximation then extends the form to the half-space observables used below.

There is also an exact physical Hilbert embedding. For a spin cylinder \(F\), put
\[
 \mathcal I F=E[F(\sigma)\mid\phi].
\]
This is a function of the same \(\phi\)-coordinates, by the conditional independent-spin law. If \(F,G\) are positive-half spin cylinders, their reflected and unreflected supports are disjoint. Conditional independence gives
\[
 \boxed{
 E_{\rm aux}[(\Theta\mathcal I F)\mathcal I G]
 =E_{\rm spin}[(\Theta F)G].
 }
 \tag{5}
\]
Thus \(\mathcal I\) extends to a linear isometry from the physical spin reflection space into the auxiliary reflection space. It is not asserted to preserve products within one half: repeated spin coordinates must still be reduced before applying the conditional map.

## Separated metric score

Let \(H\) be a real symmetric nearest-neighbor bond matrix with zero diagonal. Write
\[
 S_H=\tfrac12\sigma^{\mathsf T}H\sigma,\qquad
 Q_H=\tfrac12\bigl(\psi^{\mathsf T}H\psi-\operatorname{tr}(CH)\bigr).
 \tag{6}
\]
The inherited conditional Gaussian calculation gives
\[
 E[Q_H\mid\sigma]=S_H,
\]
and, for any such \(H,K\),
\[
 \boxed{
 \operatorname{Cov}_{\rm aux}(Q_H,Q_K)
 =\operatorname{Cov}_{\rm spin}(S_H,S_K)
 +E[\sigma^{\mathsf T}HCK\sigma]
 +\tfrac12\operatorname{tr}(CHCK).
 }
 \tag{7}
\]
It also gives
\(\operatorname{Cov}_{\rm aux}(Q_H,\mathcal IF)
=\operatorname{Cov}_{\rm spin}(S_H,F)\).
These are exact finite-volume identities and pass to the fixed-mesh free state using (3).

Suppose \(H,K\) have uniformly bounded entries, supports on at most \(Ca^{-3}\) sites each, and support distance \(d_a\). Since their vertex degrees are at most six, the row-tail estimate in (3) gives
\[
 \left|E[\sigma^{\mathsf T}HCK\sigma]\right|
 +\tfrac12|\operatorname{tr}(CHCK)|
 \le Ca^{-3}q^{d_a}.
 \tag{8}
\]
For the first term, \(H\sigma,K\sigma\) are uniformly bounded on their supports and the sum of cross-kernel entries is at most \(C|{\rm supp}(H)|q^{d_a}\). In the trace term both \(C\) factors connect the two supports; summing the bounded-degree bond indices gives an equally strong bound. At a fixed positive physical separation, (8) tends to zero faster than any mesh power. This is the precise disappearance of the auxiliary Gaussian noise in a separated two-point form.

A further cutoff is needed before calling \(Q_H\) a positive-half Hilbert vector: \(\psi=C\phi\) is not strictly local in \(\phi\). Take a family \(H_a\) supported on \(U_a\subset H_+\), with
\[
 |U_a|\le Ca^{-3},\quad
 \sup_e|(H_a)_e|\le C,\quad
 g_a:=\operatorname{dist}(U_a,H_-)\ge\delta/a,\qquad \delta>0.
 \tag{9}
\]
These are the bounded coefficients at the raw stress normalization. Define
\[
 \psi_x^+=\sum_{y\in H_+}C_{xy}\phi_y,\qquad
 Q_{H_a}^+
 =\tfrac12\bigl((\psi^+)^{\mathsf T}H_a\psi^+
                 -\operatorname{tr}(CH_a)\bigr).
 \tag{10}
\]
The sums converge in every finite \(L^k\). This is a positive-half observable, obtained as an \(L^2\) limit of cylinders. Equation (3), bounded degree, and Minkowski give
\[
 \|Q_{H_a}-Q_{H_a}^+\|_2\le Ca^{-3}q^{g_a},
 \qquad
 \|Q_{H_a}\|_2+\|Q_{H_a}^+\|_2+\|S_{H_a}\|_2\le Ca^{-3}.
 \tag{11}
\]
The deterministic trace in (10) is harmless because the next statement centers both scores by their own means.

Set
\[
 \widehat Q_a^+=Q_{H_a}^+-EQ_{H_a}^+,\qquad
 \widehat S_a=S_{H_a}-ES_{H_a}.
\]
Then the positive reflection norm obeys
\[
 \boxed{
 0\le
 \|\widehat Q_a^+-\mathcal I\widehat S_a\|_{\mathrm{OS}}^2
 \le Ca^{-6}q^{g_a}\longrightarrow0.
 }
 \tag{12}
\]
To prove this, first expand the reflected square with the untruncated centered \(Q_{H_a}\). Equation (7), the exact mixed-response identity, and (5) cancel all three physical spin covariances. Only the two separated Gaussian contractions in (7) remain. Their reflected supports have distance at least \(2g_a-1\), so (8) applies. Replacing either occurrence of \(Q\) by \(Q^+\), including the centering change, costs at most \(Ca^{-6}q^{g_a}\) by (11) and ordinary Cauchy–Schwarz. The resulting expression is nonnegative because every final observable is in the positive-half algebra.

In particular,
\[
 \left|
 \|\widehat Q_a^+\|_{\mathrm{OS}}^2
 -\|\widehat S_a\|_{\mathrm{OS,spin}}^2
 \right|\le Ca^{-6}q^{g_a}.
 \tag{13}
\]
For (13), use (7) directly and then (11); it is not inferred from (12) while silently assuming bounded norms. Equations (12)–(13) hold even if the two individual norm families diverge. They identify the surviving physical sector without claiming its boundedness.

## What remains in the spin norm

If, additionally,
\[
 G_c(z)\le C(1+|z|)^{-p},
\]
the Lebowitz inequality for two bonds gives
\[
 |\operatorname{Cov}_c(\sigma_u\sigma_v,\sigma_r\sigma_s)|
 \le G_c(u-r)G_c(v-s)+G_c(u-s)G_c(v-r).
\]
Every bond pair in the reflected norm of (9) is separated by order \(a^{-1}\). Counting its at most \(Ca^{-6}\) pairs therefore yields
\[
 \boxed{
 0\le\|\widehat S_a\|_{\mathrm{OS,spin}}^2
 \le Ca^{2p-6}.
 }
 \tag{14}
\]
Under the two-sided power hypothesis of the earlier energy regime \(1<p<3/2\), this is the squared susceptibility scale \(\chi_{1/a}^2\). It is not a uniform stress bound. It is also only an upper bound: its divergence proves neither divergence of the actual reflected norm nor nonexistence of a finite stress limit.

Signed tensor coefficients may cancel the leading scalar contribution, but the absolute estimate (14) does not prove such a cancellation. A usable finite stress functional still needs a bound on the actual reflected spin-bond tensor channel, or on a justified improved physical insertion, together with a nonzero Ward overlap. Removing the explicitly controlled Gaussian contact noise supplies neither missing estimate.

The subsequent [anisotropic bond theorem](anisotropic-bond-variance.md), dated 2026-10-07 and checked in its [independent review](anisotropic-bond-variance-review.md), improves this bound for the spatial two-direction insertion. Its diagonal-reflection argument proves \(\operatorname{Var}\sum_xh_x(B_i(x)-B_j(x))\le C\sum_xh_x^2\) in the actual critical infinite state, hence squared time-reflection norm at most \(Ca^{-3}\) for bounded coefficients in a fixed physical region. The midpoint coefficient correction obeys the same final bound. This is a bound on the signed physical observable, obtained through ordinary variance; it is still not a uniform separated norm or a lower bound on the mixed response. The covariance slicing inequality has not been proved after inserting an additional time reflection.

A further result of 2026-10-07, the [anisotropic contact theorem](anisotropic-contact-covariance.md#gradient-bound-and-physical-source), with [independent review](anisotropic-contact-covariance-review.md), now subtracts the leading covariance contact before applying the original time reflection. For the symmetrized trace-free bond vector \(Q\), it proves \(|\operatorname{Cov}(Q(h),Q(g))-\kappa\sum_xh_x^{\mathsf T}Pg_x|\le C\sqrt{\mathcal D(Ph)\mathcal D(Pg)}\), with \(P=I-\mathbf1\mathbf1^{\mathsf T}/3\) and \(\mathcal D\) the lattice gradient energy. Disjoint reflected anchor supports remove the contact exactly. The resulting squared norm is \(O(a^{-1})\) for a fixed smooth symmetric or midpoint spatial two-direction source at positive physical distance from the plane. The common-anchor outgoing source has the distinct proved bound \(O(a^{-2})\). This improvement uses axial and diagonal reflection spectra of the original covariance, not a repeated slicing inside the OS form. Neither a uniform norm nor a nonzero mixed response follows; the strictly positive ordinary contact coefficient itself contributes zero at the reflection gap.

## Field-change score is contact-null

The Ward note defines, for a finite matrix \(M\),
\[
 W_M=(M\phi)\cdot(C\phi-\tanh\phi)-\operatorname{tr}M,
 \qquad EW_M=0,
\]
and proves
\[
 E[W_MF]=E[(M\phi)\cdot\nabla_\phi F].
 \tag{15}
\]
Thus
\[
 \boxed{
 E[W_MF]=0
 \quad\text{if the }\phi\text{-support of }F
 \text{ misses every nonzero row of }M.
 }
 \tag{16}
\]
This exact statement first holds for smooth cylinders and extends by \(L^2\) approximation when appropriate. For a physical spin cylinder \(F(\sigma)\) with disjoint support, apply (16) to \(\mathcal IF\); joint conditioning gives \(E[W_MF(\sigma)]=0\) as well.

Equation (16) does not set the finite-mesh reflected norm of the untruncated \(W_M\) to zero. Its reflected copy still contains the nonlocal kernel \(C\). To make a genuine positive-half vector, suppose that all nonzero rows and columns of \(M_a\) lie in a set \(U_a\) satisfying the size and gap requirements of (9), and that
\[
 \sup_x\sum_y|(M_a)_{xy}|\le Ca^{-1}.
 \tag{17}
\]
This includes the compact geometric finite-difference generators in the peer Ward note. Define \(W_{M_a}^+\) by replacing \(C\phi\) in (15)'s score by \(\psi^+\), leaving the other terms unchanged. The row-tail estimate and local moment bounds give
\[
 \|W_{M_a}-W_{M_a}^+\|_2\le Ca^{-4}q^{g_a},
 \qquad
 \|W_{M_a}^+\|_2+\|W_{M_a}\|_2\le Ca^{-4}.
 \tag{18}
\]
Let \(V_a^+=W_{M_a}^+-EW_{M_a}^+\). Its reflected copy is negative-half measurable. Approximate that copy by negative-half cylinders in (16), to obtain \(E[W_{M_a}\Theta V_a^+]=0\) exactly. Since \(EW_{M_a}=0\), centering changes the first bound in (18) by at most a factor two. Consequently,
\[
 \boxed{
 0\le\|V_a^+\|_{\mathrm{OS}}^2
 =E[(\Theta V_a^+)(V_a^+-W_{M_a})]
 \le Ca^{-8}q^{g_a}\longrightarrow0.
 }
 \tag{19}
\]
This is a contact-null limit after explicit localization, with its mesh polynomial retained. It is not an exact finite-mesh nullity assertion for the quasi-local raw score.

For comparison, if \(M,N\) have disjoint row-and-column supports, direct differentiation of \(W_N\) in (15) gives the exact separated identity
\[
 E[W_MW_N]
 =\sum_{x\in{\rm supp}(M),\,y\in{\rm supp}(N)}
 C_{xy}\,E[(M\phi)_x(N\phi)_y].
 \tag{20}
\]
Under the support and row bounds above, its absolute value is at most
\(Ca^{-5}q^{\operatorname{dist}({\rm supp}(M),{\rm supp}(N))}\).
This explicitly exhibits the finite-mesh tail which (16) alone would miss.

The field-change Ward score therefore cannot itself supply the nonzero bounded functional required by the stress certificate on separated physical pair states. A nontrivial stress insertion would have to be extracted before the conserved-divergence/contact combination is taken. Equation (19) does not exclude such an extraction.

## Audit conclusion

The finite auxiliary representation and response identities remain valid. Their plane-positive reflection extension is useful: physical spin states embed isometrically, metric-score Gaussian noise vanishes quantitatively, and the localized field-change Ward score has a vanishing reflection norm. The remaining norm is the actual physical spin-bond tensor norm, for which (14) is insufficient.

The peer stress theorem remains a conditional continuum criterion. Plane reflection positivity established here does not imply positivity under spherical inversion. Nor does it construct a continuum stress, a nonzero normalized Ward overlap, a scalar scaling limit, or conformal covariance. No stress-based Gaussian exclusion for the specified Ising model follows from this audit.

Update, 2026-10-07: the subsequently reviewed [plane certificate](plane-os-adoption-review.md) at peer commit `9a6f54e` avoids the spherical-inversion premise altogether. Its finite smooth packet needs only the original plane form, scalar smeared moments, and quantitative bounds for actual positive-half candidates. The same review supplies a site-plane version of the physical embedding and the auxiliary cutoff argument. The remaining physical tensor norm and mixed response are still unproved; the contact-null conclusion above remains unchanged.

## Dated supplement: interior conditional update

Date: 2026-10-07. The finite-block DLR orthogonality used in the [local heat-bath force](dynamic-locality.md) has an exact consequence for the [plane response ratio](plane-os-adoption-review.md). This consequence concerns the physical spin state directly: an interior heat-bath correction cannot improve that ratio by reducing ordinary \(L^2\) fluctuations. The [independent supplement review](auxiliary-reflection-response-review.md#dated-supplement-interior-conditional-update) passes.

Use the site reflection \(\theta(x_0,x_1,x_2)=(-x_0,x_1,x_2)\), \(H_+=\{x_0>0\}\), and real finite spin cylinders. For a finite \(U\subset H_+\), let
\[
 \mathsf E_UF=E[F\mid\sigma_{U^c}].
\]
The nearest-neighbor DLR kernel makes this a cylinder depending on the old support outside \(U\) and the external vertex boundary \(\partial U\). Suppose both \(D\) and \(\mathsf E_UD\) are \(H_+\)-measurable; the explicit sufficient condition is
\(\operatorname{supp}D\cup U\cup\partial U\subset H_+\).
Reflection invariance gives \(\theta\mathsf E_U=\mathsf E_{\theta U}\theta\). Conditional-expectation self-adjointness and \(\mathsf E_{\theta U}P=P\), for every positive-half cylinder \(P\), yield
\[
 \boxed{
 (\mathsf E_UD,P)_\theta
 =E[(\mathsf E_{\theta U}\theta D)P]
 =E[(\theta D)\mathsf E_{\theta U}P]
 =(D,P)_\theta.
 }
 \tag{21}
\]
Taking \(P=D\) and \(P=\mathsf E_UD\) shows
\(\|\mathsf E_UD-D\|_\theta^2=0\).
The update preserves the mean, so this applies to centered observables as well. This proof uses finite-block conditional expectations in the specified Gibbs state; it does not assume conditional independence of infinite half-spaces.

Iterate (21) along a finite word of updates, requiring every intermediate cylinder support to remain in \(H_+\). Every such word acts as the identity in the physical reflection quotient. More generally, for a finite real linear combination of admissible words \(\mathsf T=\sum_wc_w\mathsf E_w\), put \(c=\sum_wc_w\). Then
\[
 \boxed{
 [\,\mathsf TD-E\mathsf TD\,]_\theta
 =c[\,D-ED\,]_\theta.
 }
 \tag{22}
\]
Thus, writing \(B_D=(D-ED,P-EP)_\theta\) and \(m_D^2=\|D-ED\|_\theta^2\),
\[
 B_{\mathsf TD}=cB_D,\qquad m_{\mathsf TD}^2=c^2m_D^2,\qquad
 \frac{|B_{\mathsf TD}|^2}{m_{\mathsf TD}^2}
 =\frac{|B_D|^2}{m_D^2}
 \quad(c\ne0,\ m_D^2>0).
 \tag{23}
\]
If \(c=0\), the corrected observable is a null vector and has zero mixed entry. If \(m_D^2=0\), the original mixed entry is already zero. Neither case licenses division.

For the [existing parity-layer corrector](dynamic-block-corrector.md), let \(\mathsf E,\mathsf O\) denote updates of the even and odd sublattices and set \(\mathsf A=\mathsf E\mathsf O\mathsf E\). On a cylinder, each layer reduces to finitely many effective updates and enlarges its dependency support by at most one lattice step. Consequently a polynomial \(p(\mathsf A)\) of degree at most \(m\) satisfies
\[
 \boxed{
 3m<g:=\operatorname{dist}(\operatorname{supp}D,H_+^c)
 \ \Longrightarrow\
 [\,p(\mathsf A)(D-ED)\,]_\theta
 =p(1)[\,D-ED\,]_\theta.
 }
 \tag{24}
\]
The inequality keeps every intermediate dependency cone strictly in the positive half. The inherited \(Q_m\) obeys \(Q_m(1)=1\), and its translation-covariant average \(\mathsf T_m\) has the same radius \(3m\), so both preserve the centered reflection vector exactly in this range. This algebraic conclusion applies to nonlinear cylinders too; it does not extend the earlier quantitative approximation bounds beyond their stated observable class.

In particular, applying these interior corrections to an \(E_g\) probe cannot improve its certificate ratio, even if an ordinary variance or Dirichlet-energy estimate improves. The result does not constrain a genuinely different signed bond profile, nor does it establish an estimate once the update dependency cone reaches the separator.

## Dated supplement: boundary conditional flux

Date: 2026-10-07. A heat-bath update on the reflection plane has an exact flux formula whose sign is not fixed. The following finite-cylinder construction proves both signs in the original critical cubic state. It tests a possible extension of the interior correction argument; it does not produce a new stress estimate. The [independent supplement review](auxiliary-reflection-response-review.md#dated-supplement-boundary-conditional-flux) passes.

Keep the site reflection and write \(\overline H_+=\{x_0\ge0\}\). Only in this supplement, the initial witness may depend on plane spins. For any real cylinder \(F\), define the raw centered reflected form
\[
 \mathcal R(F)=E[(\theta(F-EF))(F-EF)].
\]
For an \(\overline H_+\)-measurable cylinder this is nonnegative by the finite-plane conditioning proof and free exhaustion. For a general cylinder it need not be nonnegative.

Let \(x=\theta x\) lie on the plane and put
\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),
 \qquad v_x=1-m_x^2,\qquad
 \partial_xD=\frac{D(\sigma_x=1)-D(\sigma_x=-1)}2.
\]
The single-site conditional projection \(\mathsf E_x\) commutes with \(\theta\), preserves means, and satisfies
\((I-\mathsf E_x)D=(\sigma_x-m_x)\partial_xD\).
Its ordinary \(L^2\) self-adjointness and idempotence therefore give
\[
 \boxed{
 \begin{aligned}
 \mathcal F_x(D)
 &:=\mathcal R(D)-\mathcal R(\mathsf E_xD)\\
 &=E[\theta((I-\mathsf E_x)D)(I-\mathsf E_x)D]\\
 &=E[v_x(\theta\partial_xD)\partial_xD].
 \end{aligned}
 }
 \tag{25}
\]
The last equality conditions only on the other spins at one site. A strictly \(H_+\)-measurable \(D\) does not depend on \(\sigma_x\), so \(\mathsf E_xD=D\) and (25) is zero. Nonzero flux concerns the boundary-touching class. Its updated representative generally depends on both halves, so \(\mathcal R(\mathsf E_xD)\) is a raw form, not the squared norm of an admissible half-space state.

Here is an explicit native witness. Let \(e_0,e_1,e_2\) be the time and two spatial coordinate vectors, \(x=0\), \(a=e_0\), \(b=-e_0\), and define the external boundary of the three-vertex set \(\{a,0,b\}\) by
\[
 \begin{aligned}
 B_0&=\{e_1,-e_1,e_2,-e_2\},\\
 B_+&=\{2e_0,e_0+e_1,e_0-e_1,e_0+e_2,e_0-e_2\},\\
 B_-&=\theta B_+.
 \end{aligned}
\]
Choose the plane pattern \(\omega=(+,+,-,+)\) in the displayed order on \(B_0\). Let \(\Omega\) be the cylinder event with pattern \(\omega\) on \(B_0\) and all spins positive on \(B_+\cup B_-\). Its probability is positive. More explicitly, single-site finite energy gives
\[
 P(\Omega)\ge p_\beta^{14}>0,\qquad
 p_\beta=(1+e^{12\beta})^{-1},\qquad \beta=\beta_c.
 \tag{26}
\]
This follows by successively specifying the fourteen spins; the same lower conditional probability holds after averaging over any unspecified spins.

The finite-set DLR kernel, followed by the tower property, identifies the conditional law of
\(i=\sigma_a,j=\sigma_b,\xi=\sigma_0\), given \(\Omega\), as
\[
 P(i,j,\xi\mid\Omega)
 =Z_\Omega^{-1}
 \exp\{h(i+j)+\xi[H+\beta(i+j)]\},
 \qquad H=2\beta,\quad h=5\beta.
 \tag{27}
\]
Indeed the four specified plane neighbors supply \(H\); the five other neighbors of each end supply \(h\). The kernel depends on no exterior spin beyond \(B_0\cup B_+\cup B_-\). Thus (27) is valid in the prescribed infinite-volume state without any infinite-half-space Markov assertion.

For a real function \(f\) on \(\{+1,-1\}\), take the closed-half observable
\[
 D_0=\sigma_0 f(\sigma_a)
 \mathbf1_{\{\sigma_{B_0}=\omega\}}
 \mathbf1_{\{\sigma_{B_+}=+\}}.
\]
The product of its reflected and unreflected single-site derivatives is \(\mathbf1_\Omega f(i)f(j)\). Summing \(\xi\) in (25) by (27) gives the exact two-dimensional quadratic form
\[
 \boxed{
 \mathcal F_0(D_0)=\frac{2P(\Omega)}{Z_\Omega}\,f^{\mathsf T}Kf,
 \qquad
 K_{ij}=e^{h(i+j)}\operatorname{sech}[H+\beta(i+j)].
 }
 \tag{28}
\]
Order the entries by \(+1,-1\). The diagonal entries are positive, and
\[
 \boxed{
 \det K
 =\operatorname{sech}(H+2\beta)\operatorname{sech}(H-2\beta)
  -\operatorname{sech}^2H<0.
 }
 \tag{29}
\]
To check strictness, use
\(\cosh(H+2\beta)\cosh(H-2\beta)=\cosh^2H+\sinh^2(2\beta)\).
The factors \(e^{2h}\) and \(e^{-2h}\) cancel from the determinant.
Hence \(f=(1,0)\) gives positive flux. The choice
\(f=(\sqrt{K_{--}},-\sqrt{K_{++}})\) gives
\[
 f^{\mathsf T}Kf
 =2\sqrt{K_{++}K_{--}}
   \big(\sqrt{K_{++}K_{--}}-K_{+-}\big)<0.
\]
Both examples are bounded cylinders at the fixed \(\beta_c\). Their updated values contain
\(\tanh[H+\beta(\sigma_a+\sigma_b)]\) on the specified positive boundary pattern, and depend nontrivially on the negative-half spin \(\sigma_b\).

The witness can also retain global spin-flip evenness and the spatial-axis-exchange oddness relevant to the two-direction packet. Let \(\mathsf JF(\sigma)=F(-\sigma)\), and let \(\rho\) exchange \(e_1,e_2\). Set
\[
 \boxed{
 D_*=D_0+\mathsf JD_0-\rho D_0-\rho\mathsf JD_0,
 \qquad
 \mathsf JD_*=D_*,\quad \rho D_*=-D_*,
 \quad \mathcal F_0(D_*)=4\mathcal F_0(D_0).
 }
 \tag{30}
\]
The last equality has no omitted interference term. The four components require the pairwise distinct plane patterns \(\omega,-\omega,\rho\omega,-\rho\omega\). The derivative \(\partial_0\) does not alter these indicators, and reflection fixes every plane coordinate. Thus every cross term in (25) vanishes pointwise. The four diagonal terms agree because the critical free state and \(v_0\) are invariant under \(\mathsf J,\rho\), both of which commute with the reflection and the site update. Equation (30) therefore preserves either flux sign. These two symmetry properties do not by themselves identify a pure full-cubic \(E_g\) irreducible field.

Consequently the interior quotient identity has no universal extension as a decreasing raw reflected form for boundary-site heat-bath updates, even in this spin-flip-even, axis-exchange-odd class. This is not a violation of reflection positivity: the updated functions cross the plane. Nor is it an obstruction to the original critical limit or to a different positive-half tensor construction. It rules out this monotonicity shortcut without estimating the unresolved physical response ratio.
