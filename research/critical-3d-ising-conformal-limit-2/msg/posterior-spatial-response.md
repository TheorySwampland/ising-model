# Cavity response of the original Ising source

Date: 2026-10-06. The root entry and input documents were read in full earlier in this task. This follow-up targets the actual spatial modulus in [the source posterior criterion](matched-tensor-control.md), after [source-strength continuation](source-strength-continuation.md) removed its separate interval-to-finite-strength gap. Old units remain read only. No commit is made by this route.

## Result

There is a native, vanishing estimate for the effect of each endpoint's own observation. Write the actual posterior covariance as

\[
\operatorname{Cov}(U_a,\sigma_i\mid Y)
=(1-m_i(Y)^2)A_i(Y_{-i}),
\qquad m_i(Y)=\mathbb E[\sigma_i\mid Y],
\tag{1}
\]

where \(A_i\) is half the difference between the source means with spin \(i\) pinned to \(+1\) and \(-1\). The DSS boundary-influence theorem bounds \(|A_i|\) by the zero-field source/spin covariance envelope. The true output log-Sobolev inequality and the square-summable plane covariance give \(\mathbb E m_i^4=O(s_a^2)\). Consequently the expected squared spatial \(L^2\) difference between the normalized posterior profile and the normalized \(A_i\)-profile is \(O(s_a^2)\to0\).

This is an exact-model estimate for the original source and the complete posterior; it has no Hermite-degree truncation and does not assume Gaussianity of the limiting field. Under the covariance power envelope stated below, its plane rate holds throughout \(1/2<\Delta<1\) at each fixed finite strength. It removes the direct dependence of the \(i\)-th profile value on its own output coordinate.

It does **not** prove the required same-output spatial modulus. The remaining profile depends on every other observation. The exact offsite update introduces a mixed third posterior cumulant. The current native estimate for that cumulant is too large for deleting a neighborhood of fixed physical radius. Moreover, a field-free cavity retains an arbitrary random boundary law, so the zero-field MMS gradient estimate cannot then be applied to its conditional source response. These are two distinct unresolved steps; the diagonal-removal estimate does not bridge either one.

The later [single-field response bound](posterior-connected-response.md) supplies the desired connected geometric factor when only one site is observed. Its proof does not survive the simultaneous fields of the plane record. The separate [covariance-kernel example](posterior-kernel-compactness.md) shows why compact deterministic covariance and the available snapshot inequalities alone cannot provide the missing modulus; that example deliberately uses a different observation experiment.

## Actual finite experiment

Work first with a finite marginal of the infinite critical free state, retaining all hidden spins. Let

\[
Y_j=\sqrt{s_j}\,\sigma_j+Z_j,
\qquad K_{jk}=\sqrt{s_js_k}\,G(j,k),
\qquad \kappa=\|K\|,
\]

where \(s_j\ge0\), and let \(U=\sum_x b_x\sigma_x\) be the unchanged centered source. Define

\[
F_i=\sum_x|b_x|G(x,i),\qquad
B_i=\sum_j s_jG(i,j)^2.
\tag{2}
\]

The observation's quadratic spin penalty is constant, so the actual posterior is the same ferromagnet in the signed site fields \(\sqrt{s_j}Y_j\). DSS gives the deterministic bounds

\[
|\operatorname{Cov}(U,\sigma_i\mid Y)|\le F_i,
\qquad
0\le\operatorname{Cov}(\sigma_i,\sigma_j\mid Y)\le G(i,j).
\tag{3}
\]

The stronger boundary-influence form will be used next. [Ding–Song–Sun, Theorem 1.1](https://arxiv.org/abs/2107.09243) bounds the change in a spin mean between ordered pinned boundary conditions by its zero-external-field value. With just spin \(i\) designated as boundary, spin-flip symmetry of the original free state identifies half that zero-field difference with \(G(x,i)\). Thus for every realization of the other observation fields,

\[
\frac12\left|
\mathbb E[U\mid\sigma_i=+1,Y_{-i}]
-\mathbb E[U\mid\sigma_i=-1,Y_{-i}]
\right|\le F_i.
\tag{4}
\]

For signed source coefficients, sum the corresponding spin bounds with \(|b_x|\). Finite free-box approximation passes the bound to the stated marginal before the observation and source supports grow.

## Exact removal of the own-channel factor

Set the quantity on the left side of (4), without the absolute value, equal to \(A_i(Y_{-i})\). Conditional on \(\sigma_i\), the likelihood of \(Y_i\) is independent of every remaining variable. Hence the two conditional source means in its definition are unchanged if \(Y_i\) is also supplied.

For any binary variable \(S\), conditional mean \(m=\mathbb E S\), and any integrable \(U\), direct expansion over \(S=\pm1\) gives

\[
\operatorname{Cov}(U,S)
=\frac{1-m^2}{2}\bigl(\mathbb E[U\mid S=+1]-\mathbb E[U\mid S=-1]\bigr).
\]

This proves (1) exactly and, by (4), gives

\[
|\operatorname{Cov}(U,\sigma_i\mid Y)-A_i(Y_{-i})|
\le F_i\,m_i(Y)^2.
\tag{5}
\]

The important bound is on \(A_i\) itself. Dividing the central covariance bound in (3) by \(1-m_i^2\) would not give a uniform estimate; the separate boundary-influence theorem supplies it.

The posterior derivative formula and (3) imply

\[
\partial_{Y_j}m_i
=\sqrt{s_j}\operatorname{Cov}(\sigma_i,\sigma_j\mid Y),
\qquad |\nabla_Ym_i|^2\le B_i.
\tag{6}
\]

The true output has log-Sobolev constant at most \(e^\kappa\), by the [native observation transport argument](https://github.com/TheorySwampland/ising-model/blob/4d2fa58b608b6e7172f8bcff68783c5971e24c5b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/gaussian-observation-transport.md). Since \(\mathbb E m_i=\mathbb E\sigma_i=0\), the usual log-Sobolev exponential-moment argument makes \(m_i\) sub-Gaussian with variance proxy \(e^\kappa B_i\). Integrating the resulting two-sided tail gives the convenient bound

\[
\mathbb E m_i^4\le16e^{2\kappa}B_i^2.
\]

Together with (5), this yields the finite native estimate

\[
\boxed{
\mathbb E\left|\operatorname{Cov}(U,\sigma_i\mid Y)-A_i(Y_{-i})\right|^2
\le16e^{2\kappa}F_i^2B_i^2.}
\tag{7}
\]

No small-operator-norm condition is needed for this step. The constant is finite at every fixed \(\kappa\).

## Plane normalization

Let \(p=2\Delta\in(1,2)\), use the natural precision

\[
s_a=\alpha c^2a^{2-p},
\qquad
U_a=c a^{3-\Delta}\sum_x f(ax)\sigma_x,
\]

and assume the covariance power envelope already available under the hypothetical pure-power branch. The source is compactly supported at positive distance from the observed plane patch \(D\). Then, uniformly over plane endpoints,

\[
F_{a,i}\le C_f a^\Delta,
\qquad
B_{a,i}=s_a\sum_{j\in I_a}G(i,j)^2\le C s_a,
\qquad
\|K_a\|\le C_D\alpha.
\tag{8}
\]

The middle estimate uses \(2p>2\), the square-summability threshold on a two-dimensional plane.

On the plane cell containing endpoint \(i\), define

\[
V_a(z,Y)=\sqrt\alpha c a^{-\Delta}
\operatorname{Cov}(U_a,\sigma_i\mid Y),
\qquad
\widetilde V_a(z,Y)=\sqrt\alpha c a^{-\Delta}A_i(Y_{-i}).
\]

Sum (7) with the cell area \(a^2\), retaining every observed cell. Equations (8) give

\[
\boxed{
\mathbb E\|V_a-\widetilde V_a\|_{L^2(D)}^2
\le C_{f,D,\alpha}s_a^2
\longrightarrow0.}
\tag{9}
\]

This is a comparison of two profiles on the same original output realization. Each coordinate of \(\widetilde V_a\) uses its own cavity; it is not a posterior obtained by deleting every observation from one common experiment. The estimate therefore does not erase the dependence on other microscopic outputs.

The covariance profile of the actual experiment with channel \(i\) removed is also within the bound's order: apply the same binary identity and fourth-moment estimate to the cavity magnetization \(\mathbb E[\sigma_i\mid Y_{-i}]\). This gives an expected squared normalized error of order \(s_a^2\) between that profile and \(V_a\) as well.

## The exact offsite response

The problem changes when the additional observation is at \(j\ne i\). Let a current posterior be tilted by \(e^{H\sigma_j}\), put

\[
t=\tanh H,\qquad \lambda=\frac{t}{1+m_jt},
\]

and denote its covariances by \(C\), and its centered third cumulant by \(T\). Since \(\mathbb E'F=\mathbb EF+\lambda\operatorname{Cov}(F,\sigma_j)\), direct expansion gives

\[
\boxed{
C'_{Ui}=C_{Ui}+\lambda T_{Uij}-\lambda^2 C_{Uj}C_{ij}.}
\tag{10}
\]

At \(j=i\), the identity \(\sigma_i^2=1\) collapses the third cumulant to \(-2m_i C_{Ui}\), recovering (1). For distinct endpoints, there is no such reduction.

The same issue appears without a finite-tilt denominator in Brownian filtering. Keep all observations outside a set \(W\) fixed and reveal the channels in \(W\) over precision time \(0\le t\le s_a\). With innovation Brownian motions \(\widehat B_j\),

\[
dC_{Ui}(t)
=\sum_{j\in W}T_{Uij}(t)\,d\widehat B_j(t)
-\sum_{j\in W}C_{Uj}(t)C_{ij}(t)\,dt.
\tag{11}
\]

This formula is for the actual posterior fields; it does not invoke a replica measure or a signed spatial projection.

If \(W\) is a plane neighborhood of physical radius \(r\) around \(i\), (3) and source separation control the drift before the \(a^{-\Delta}\) profile normalization by

\[
s_a\sum_{j\in W}F_{a,j}G(i,j)
\le C\alpha a^\Delta r^{2-p}
\tag{12}
\]

for \(r\ge a\). This part has the correct vanishing physical-radius behavior.

The martingale quadratic variation instead contains

\[
\int_0^{s_a}\sum_{j\in W}\mathbb E|T_{Uij}(t)|^2\,dt.
\tag{13}
\]

Association gives a useful graph-general bound for three individual spins in arbitrary signed fields:

\[
|\kappa_h(\sigma_x,\sigma_i,\sigma_j)|
\le2\min\{\operatorname{Cov}_h(\sigma_x,\sigma_i),
\operatorname{Cov}_h(\sigma_x,\sigma_j),
\operatorname{Cov}_h(\sigma_i,\sigma_j)\}.
\tag{14}
\]

To verify it, condition on the third spin, with mean \(m\), probabilities \(p_\pm=(1\pm m)/2\), conditional covariance \(q_\pm\ge0\) of the other two spins, and their half-influences \(b_x,b_i\ge0\). FKG holds for both pinned laws. Total covariance and total cumulance give

\[
\operatorname{Cov}_h(\sigma_x,\sigma_i)
=p_+q_++p_-q_-+(1-m^2)b_xb_i,
\]
\[
\kappa_h(\sigma_x,\sigma_i,\sigma_j)
=\frac{1-m^2}{2}(q_+-q_-)-2m(1-m^2)b_xb_i.
\]

The absolute value of each term in the second line is at most twice its corresponding nonnegative contribution in the first. Permuting the labels proves (14); repeated labels also obey it by the binary identity. Contracting the source and applying DSS consequently gives \(|T_{Uij}|\le2\min(F_i,F_j)\), including a signed source through its coefficient envelope.

Despite this stronger minimum bound, after normalization (14) bounds (13) only by

\[
C\alpha^2r^2a^{-p}.
\tag{15}
\]

At fixed physical \(r>0\), this diverges as \(a\downarrow0\). Thus the existing scalar covariance envelopes do not control the required cavity martingale. They do justify deleting a lattice neighborhood of radius \(R(a)\) with \(s_aR(a)^2\to0\), but its physical radius tends to zero and that statement alone provides no modulus at fixed continuum separations.

## Why an empty local field region is still insufficient

Even if observations inside a physical cavity \(B\) could be removed at negligible normalized cost, its interior law has the random boundary inherited from the exterior. For interior endpoints \(i,k\), the DLR identity gives

\[
C_{Ui}^{\mathrm{out}}-C_{Uk}^{\mathrm{out}}
=\operatorname{Cov}\left(
U,\,m_i^B(\sigma_{\partial B})-m_k^B(\sigma_{\partial B})
\mid Y_{\mathrm{out}}\right),
\tag{16}
\]

where \(m_i^B\) is the zero-interior-field spin mean for its specified boundary. The source lies outside the cavity. The exterior posterior supplies no reflection invariance for this boundary law. Consequently the translation-invariant zero-field MMS gradient theorem does not apply to (16). The current envelope gives only a normalized \(O(1)\) bound on this difference.

The investigations of a stronger three-point estimate and a boundary-uniform interior regularity estimate did not establish either one for the actual critical cubic lattice. No finite-graph diagnostic or tree calculation is used as a substitute. The Gaussian bulk moment hypothesis has not yet supplied the missing control of these random-field quantities.

## Status

Equation (9) is the actual vanishing advance: direct onsite posterior noise can be removed from the response profile uniformly in lattice scale. Equations (10)–(16) identify why this does not yet prove the same-output spatial compactness condition. This follow-up neither proves that condition nor replaces it by a newly asserted conditional criterion. The previously established source-strength continuation remains available once an interval of genuine spatial anchors is obtained; microscopic boundary saturation remains separate.

The [independent full review](posterior-spatial-review.md) passed the pinned-response bound, own-channel estimate, fourth-moment constant, plane normalization, exact offsite identities, minimum-pair third-cumulant bound, and stated cavity limitations. Its requested covariance-envelope scope clarification is incorporated above. The coordinator also independently read the consolidated proof. Merged scratch and unused diagnostic notes were removed; this note and its review are the retained record. No commit is made by this route.
