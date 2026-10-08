# Independent review of the nonlinear loop contact and finite obstructions

Date: 2026-10-09. Reviewer: /root/weyl_contact.
Author reviewed: /root/exchange_stress.
Read in full: [nonlinear-loop-contact.md](nonlinear-loop-contact.md), N1–N19. Subsequently read back the added N11a together with N10–N11; its unconditional characteristic-source statement is also approved below.

**Disposition: the stated contact expansion and both finite obstruction mechanisms are correct.** The amplitude-dependent residual is aligned with the preceding exact tensor convention. The conclusion remains about the precise finite mechanisms tested; it neither disproves macroscopic Ward cancellation nor establishes its amplitude.

No third-batch enumeration was repeated. For the genuinely new three-defect witness, the reviewer independently generated its ten anchors, spin patterns, external fields and integer exponent differences from the three coordinates, without importing the author's checker or its table. This exactly reproduced the table and the all-β Laurent polynomial. All other checks below are analytic reconstructions.

## 1. Amplitude convention and the rotation-orbit kernel

The third-batch identity is D_a=−T_a^0(e^a). Therefore A_a−Z D_a=A_a+Z T_a^0(e^a). The previously proposed calibrated residual N_a−(1−Z)T_a^0(e) equals this expression plus (1−Z)[T_a^0(e^a)−T_a^0(e)], which is N3 with its sign. Finite Z preserves the known O(sqrt(a)) replacement bound; the external field product still costs its L² norm.

The C_4 orbits of four binary core spins have sizes 1,1,2,4,4,4. Both total core spin and internal square energy are constant on each orbit. Conditioning on the exterior and on this orbit is therefore legitimate: its remaining probabilities are proportional to exp(βA·s) over that fixed finite set. The two constant orbits and the alternating orbit obey S=D=0. None of this conditioning pretends that the exterior A entries are independent or continuously distributed.

The forward density uses the inverse spin rotation. Inside any fixed orbit it remains a bijection, so its conditional total mass is one; the same holds in reverse. Thus ΠS=0. With C=ΠD, K^Z=S−Z(D−C) is conditionally centered. The orbit heat-bath kernel is a genuine stochastic kernel reversible for that conditional law. For two conditionally independent samples, the covariance polarization gives N7 exactly, including the factor 1/2.

## 2. The derivative of C includes the explicit derivative of D

Keep the orbit fixed while analytically extending the finite formula in the four real variables A_k. This is a derivative of a specified finite partition function, not a derivative of exterior Ising spins or of the orbit label.

Conditional RN change of variables gives
Π(Sσ_k)=m_{k−1}−m_{k+1}=ell_k.
Since
D=βΣ_jA_j(σ_{j+1}−σ_{j−1}), differentiation has two terms:
$$
\partial_{A_k}C
=\beta\,\Pi(\sigma_{k+1}-\sigma_{k-1})
+\beta\,\operatorname{Cov}_{\nu}(D,\sigma_k)
=\beta[-\ell_k+\operatorname{Cov}_{\nu}(D,\sigma_k)].
$$
Therefore
$$
\Pi(K^Z\sigma_k)
=\ell_k-Z\operatorname{Cov}_{\nu}(D,\sigma_k)
=(1-Z)\ell_k-\frac Z\beta\partial_{A_k}C .
$$
This independently establishes N8, including both β factors. Treating D as independent of A in this calculation would be wrong; the manuscript correctly includes its explicit derivative.

Because Σ_kσ_k is fixed on the orbit, Σ_kB_k^Z=Π(K^ZΣ_kσ_k)=0. For s^{(r)}=T^rs and E_r=βA·s^{(r)}, the two energy increments are E_{r−1}−E_r and E_{r+1}−E_r. Thus D(s^{(r)})=E_{r−1}−E_{r+1}, proving N9 with the displayed cyclic direction. Repeated orbit representatives, if used uniformly for a smaller orbit, cancel their common multiplicity.

## 3. All overlapping conservative contacts beyond first order are paid

The baseline source in N10 depends only on the exterior and total core spin, hence is measurable for the conditioned orbit kernel. Its difference from the original field is bounded deterministically by C|b_a|a, because all four sample points are within O(a) of the physical plaquette center. Consequently its fixed moments are controlled by the original moments and |b_a|a≤1.

Expanding the product into baseline and difference terms, the zero-difference term is killed by ΠK^Z=0. In a one-difference term, conditional averaging gives precisely
b_aΣ_k[f(ap_k)−f(ac_p)]B_{p,k}^Z.
Terms with k≥2 differences have size at most C(|b_a|a)^k times the controlled moments of unchanged baseline fields.

Replacing each baseline field in the one-difference term by its original field creates at least one further factor O(|b_a|a). Since B_k^Z is uniformly bounded for fixed β,Z, this replacement has the same quadratic cost. Summation over O(a^{-3}) weighted plaquettes and multiplication by 1/(2a²) gives O(b_a²a^{-3}). This proves the remainder and all source-overlap quantifiers in N11.

The C term is not inadvertently changed to a different test product; it comes directly from N^Z=K^Z−ZC and remains paired with F_a. The four exact sampling differences are also retained. The assertion that their common reference value may be changed uses Σ_kB_k^Z=0; it does not justify deleting their first-order jet. No unstated Taylor or volume estimate is used.

### 3.1 Added characteristic-source version N11a

This narrow addition was read after the main review. For real f, write Ψ=barΨ+δΨ using N10. The baseline barΨ is orbit-measurable and its phase has modulus one. Conditional centering therefore kills the constant term in
exp(iδΨ)=1+iδΨ+O(|δΨ|²). Conditional averaging of the linear term gives exactly
$$
i b_a\sum_k[f(ap_k)-f(ac_p)]
\langle B_{p,k}^Z e^{i\overline\Psi_{a,p}(f)}\rangle.
$$
Thus the factor is i b_a, with the same sign as the positive exponential.

To replace the baseline phase by the actual phase, use
|exp(i barΨ)−exp(iΨ)|≤|δΨ|≤C_f|b_a|a.
The preceding sample-difference coefficient already contributes O(|b_a|a), and B^Z is uniformly bounded for fixed β,Z. Both this replacement and the exponential Taylor remainder cost O(b_a²a²) per plaquette. After O(a^{-3}) plaquettes and the 1/(2a²) normalization, the total is O(b_a²a^{-3}). The −ZC term is retained exactly with the actual phase throughout.

All multipliers here have modulus one, so no field moment premise M enters. A finite joint source exp(iΣ_rt_rΨ_a(f_r)) is exactly exp(iΨ_a(Σ_rt_rf_r)); for fixed real t_r the combined test is real Schwartz and the same proof applies, with its corresponding test-dependent constant. No unbounded-parameter uniformity or vanishing of the two remaining main terms is asserted. N11a is correct as written; no check was rerun for this addition.

## 4. Two realizable shells require different amplitude calibrations

On the orbit with one negative core spin, let its position be r. At A=(m,0,0,0), the four probabilities are proportional to (u,1,1,1), u=exp(−2βm). The D values are (0,−2βm,0,2βm), so C=0.

The means are m_k=1−2p_k, giving ell_1=2(1−u)/(3+u). Also E[Dσ_1]=4βm/(3+u). Therefore
$$
B_1^Z=\frac{2(1-u)-4Z\beta m}{3+u},
\qquad B_3^Z=-B_1^Z,\quad B_0^Z=B_2^Z=0,
$$
exactly N12. The affine first-coordinate values on the square are proportional to (0,1,1,0), so the first jet is aB_1^Z; the second-coordinate values give its negative. Thus this witness tests an actual smooth first jet, not an arbitrary discontinuous four-site test.

For m=2 and 4, cancellation requires respectively
ρ_m=(1−exp(−2βm))/(2βm). Their difference is
(1−exp(−4β))²/(8β)>0. Writing q=exp(−4β), the smaller response prefactor is 8β/(3+q). Multiplying it by half the separation of the two required calibrations gives exactly
d_β=(1−q)²/[2(3+q)].
The two shells are realizable by distinct groups of four exterior spins. Specifying one core configuration as well costs twenty specified spins, so finite energy gives probability at least p_β^{20}. The L² lower bound is therefore d_βp_β^{10}, uniformly in Z. The choice of which of the two fixed events supplies the bound may depend on Z, which is harmless.

This excludes a shellwise elimination of all first jets by one amplitude. It does not exclude cancellation after macroscopic summation, between the C and B terms, or after allowing additional operators.

## 5. The three-defect polynomial and all finite-support divergences

For the defect set {(0,0,0),(0,1,0),(1,0,1)}, the only possibly nonzero 12-plaquettes have a defect among their four core sites. The first two defects supply six anchors in the third-coordinate-zero plane; the last defect supplies four further anchors in the third-coordinate-one plane. Every other plaquette has constant positive core spins and hence Δ^+=Δ^−=0 regardless of its shell.

The independent coordinate calculation reproduced all ten rows. Among them, only four rows have n_+≠n_−:
$$
(0,-2),\quad(0,2),\quad(0,2),\quad(2,0).
$$
Thus with t=e^{2β} their S contributions sum to
(1−t^{-2})+(1−t²)+(1−t²)+(t²−1)
=2−t²−t^{-2}=−4sinh²(2β).
Their differences sum to zero, so ΣD=0. This is an integer exponent calculation valid for every β>0. It does not extrapolate from a numerical coupling.

For a translation-covariant finite-support divergence Σ_i[q_i(x)−q_i(x−e_i)], subtract its value on the all-positive configuration. A finite defect set changes only finitely many translated local functions, so the divergence sum telescopes to zero. The sum of N_x^Z is instead the nonzero polynomial above, independently of Z. Therefore the claimed exact representation cannot hold for any finite support. An equality only μ-a.s. would still be an equality on every relevant finite spin pattern, since finite energy gives each pattern positive probability. It therefore cannot evade the same argument.

The translation-covariant local representation is part of this theorem's hypothesis. It is not a statement about arbitrary nonlocal solutions or coordinate-dependent primitives.

## 6. Fixed-radius L² lower bound

For supports of q_i in B_R, R≥2, q_i(x−e_i) is supported in x+B_{R+1}. The twenty-point N stencil is also inside this box, so the full residual r_x depends only on x+B_{R+1}. Its value on the positive configuration is zero, including the divergence constants.

If the defect configuration changes r_x, then x+B_{R+1} meets the three defects, all of which lie in [0,1]^3. The possible anchors are therefore contained in [−R−1,R+2]^3, with at most (2R+4)³ points. Their residual sum is still −4sinh²(2β), because the primitive contribution telescopes. One of these residual values has magnitude at least 4sinh²(2β)/(2R+4)³.

After translation this is a fixed pattern for r_0 on B_{R+1}, which contains (2R+3)³ sites. Its probability is at least p_β^{(2R+3)³}; taking the square root gives exactly N19. No bound on coefficients or on ||q_i||∞ was used, so the lower bound is uniform over every finite local function with that fixed support and over all Z.

The fast deterioration with R is material. This excludes arbitrarily good ordinary L² approximation within a fixed finite radius, but does not exclude growing supports, contact-assisted representations, or vanishing in the fixed-field mixed topology.

## 7. Free-state passage and disposition

All orbit identities are finite kernels inside sufficiently large free boxes. The prescribed free limit preserves their bounded local terms. At fixed a, compact h leaves finitely many plaquettes and Schwartz source tails have deterministic absolutely summable bounds, so removing source truncations is legitimate. The polynomial a→0 estimate N11 uses the original field-moment premise M; the added characteristic version N11a does not.

No revision is required for N1–N19 in the stated scope. The remaining task is the joint macroscopic control of the explicit C and first-jet B terms, with a single calibrated amplitude and any further contact operators specified. Neither finite obstruction is a counterexample to the full Ising conformal-limit target.

