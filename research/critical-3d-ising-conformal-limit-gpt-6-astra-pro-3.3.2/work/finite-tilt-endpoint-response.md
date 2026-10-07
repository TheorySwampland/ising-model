# Complete real-tilt endpoint response

Research batch 18, 2026-10-07. Unit: Ising 3.3.2. Starting remote main: `f245ef496b4de1c8fba44871c6b1f1f2afa9163c`. The fixed pure-power, full-sequence, non-Gaussian conformal limit remains open. The result below extends the source-static centered endpoint bound to an operator containing the complete real positive tilt. It does not identify this operator with a transition between lattice scales.

## 1. Statement and exact source

Start with a finite free zero-field Ising ferromagnet with finite nonnegative pair couplings. Subsequently use the prescribed infinite critical free nearest-neighbor state on Z³. Let f be nonnegative and nonzero; in the infinite state assume f belongs to ℓ¹. Normalize by its actual zero-field variance, and set

\[
X=\sum_u f_u\sigma_u,\qquad E_0X^2=1,\qquad M(t)=E_0e^{tX},\qquad L(t)=\log M(t).
\tag{FT1}
\]

For real t, let m_t(u)=E_tσ_u and C_t(u,v)=Cov_t(σ_u,σ_v), where E_t uses exactly the density e^{tX}/M(t). Write G=C_0. The imported field theorem is the independently derived positive-field Loewner order, together with the separate entrywise DSS comparison:

\[
0\preceq C_t\preceq G,\qquad 0\le C_t(u,v)\le G(u,v),\qquad t\in\mathbb R.
\tag{FT2}
\]

Spin flip handles negative t. The first upper bound uses f≥0; it is not asserted for an arbitrary signed field. The entrywise lower bound is FKG. The Loewner upper bound follows from the arbitrary-signed-field Hessian and two-pin Schur argument in [fourth-cumulant-matrix-and-field-comparison.md](fourth-cumulant-matrix-and-field-comparison.md), Sections 1–3; its primary input is DSS Corollary 1.3. Section 8 below records the fresh reading and the exact deduction.

Define the original ordered-pair probability, root marginal and partner operator by

\[
\pi(u,v)=f_uf_vG(u,v),\qquad \nu(u)=f_u(Gf)_u,
\qquad (Kr)(u)=\sum_v\frac{f_vG(u,v)}{(Gf)_u}r(v).
\tag{FT3}
\]

Restrict endpoints to f_u>0, where (Gf)_u≥f_u>0. Repeated pair occurrences are included. For r∈L²(ν), the signed spin sum Y_r=Σ f_ur(u)σ_u is defined by finite truncation in spin L². As in the fully reconstructed endpoint proof,

\[
B_r:=E_0Y_r^2=\langle r,Kr\rangle_\nu\le A_r:=\|r\|_\nu^2,
\quad E_0XY_r=E_\nu r,
\quad \|Jr\|_\pi^2=2(A_r+B_r),
\tag{FT4}
\]

where Jr(u,v)=r(u)+r(v). In particular 0≤K≤I, K1=1, and J maps L²_0(ν) bijectively onto the closed centered additive pair space H. Let Q_0 be the projection onto L²_0(ν), and K_0 its restriction.

Define the actual tilted covariance operator by the bounded form

\[
\langle r,K_t s\rangle_\nu=\operatorname{Cov}_t(Y_r,Y_s).
\tag{FT5}
\]

For finite probes its endpoint kernel is f_v C_t(u,v)/(Gf)_u. This operator is self-adjoint, with 0≤K_t≤K. It is generally not a Markov operator: its row sum is (C_tf)_u/(Gf)_u. Its actual means are subtracted.

For z>0 define

\[
\mathsf A_z=K-\frac1z\int_0^zK_t\,dt,
\qquad b_f(z)=1-\frac1z\int_0^z\frac{dt}{M(t)},
\qquad b_*(z)=1-\frac1z\int_0^z e^{-t^2/2}\,dt.
\tag{FT6}
\]

The integral may be defined by its bounded bilinear forms. At each fixed ℓ¹ source, boundedness of X also gives operator-norm continuity in t on compact real intervals. Extend these quantities evenly in z, and set them to zero at z=0.

**Theorem.** The operator A_z is positive semidefinite and has nonnegative entries. On centered endpoint scores,

\[
0\le\langle r,\mathsf A_zr\rangle_\nu\le b_f(z)B_r,
\qquad 0\le b_f(z)\le b_*(z)<1.
\tag{FT7}
\]

Define the pair-space compression T_z through its precise form

\[
\langle Jr,T_zJs\rangle_\pi=2\langle r,\mathsf A_zs\rangle_\nu,
\qquad r,s\in L²_0(\nu).
\tag{FT8}
\]

Then

\[
\boxed{0\le T_z\le\tfrac12 b_f(z)I\le\tfrac12 b_*(z)I,
\qquad \|(I-T_z)^{-1}\|\le\frac1{1-b_*(z)/2}<2.}
\tag{FT9}
\]

This holds for the entire real tilt and retains M(t), every Taylor order, and every repeated source occurrence. It is not a replacement of the earlier physical four-mark contact kernel by one selected higher-order current sector.

## 2. A tilted covariance lower bound from spin-flip symmetry

First consider any real spin-flip odd Y with finite second moment. Let (X₁,Y₁),(X₂,Y₂) be independent copies under the original zero-field law. The ordinary two-copy variance identity and simultaneous spin flip give

\[
\operatorname{Var}_tY
=\frac{E_0[(Y_1-Y_2)^2\cosh(t(X_1+X_2))]}{2M(t)^2}
\ge\frac{\operatorname{Var}_0Y}{M(t)^2}.
\tag{FT10}
\]

No ferromagnetism is used for this lower bound. In conjunction with FT2 and M(t)≤e^{t²/2}, it proves

\[
M(t)^{-2}G\preceq C_t\preceq G,
\qquad e^{-t^2}G\preceq C_t.
\tag{FT11}
\]

These are quadratic-form inequalities; no inverse of the infinite-volume covariance is introduced.

A stronger lower bound holds in precisely the centered score directions E_0XY=0. Set c=cosh(tX), s=sinh(tX), B=E_0Y² and H_t(Y)=E_0[Y²(c−1)]. Spin flip implies E_0Y e^{tX}=E_0Ys and E_0Y²e^{tX}=E_0Y²c. The centering removes the linear term:

\[
E_0Ys=E_0[Y(s-tX)].
\]

For every real u,

\[
|\sinh u-u|\le\cosh u-1.
\tag{FT12}
\]

For u≥0 this follows from e^{−u}+u−1≥0; parity handles u≤0. Weighted Cauchy–Schwarz, with the zero ratio defined as zero where c−1=0, therefore gives

\[
(E_0Ys)^2
\le H_t(Y)E_0\frac{(s-tX)^2}{c-1}
\le H_t(Y)(M(t)-1).
\tag{FT13}
\]

Consequently

\[
\boxed{
\operatorname{Var}_tY
=\frac{B+H_t(Y)}{M(t)}-\frac{(E_0Ys)^2}{M(t)^2}
\ge\frac B{M(t)}+\frac{H_t(Y)}{M(t)^2}.}
\tag{FT14}
\]

The actual tilted mean need not vanish. Dropping it without FT13 would not prove FT14. The proof applies to every signed centered linear spin direction, and by polarization supplies a lower quadratic-form bound on that whole subspace. It applies more generally to odd Y orthogonal to X; the upper bound in FT2 is only being used for linear Y here.

The sub-Gaussian bound used in FT7 and FT11 follows directly by integrating L''(t)=Var_tX≤1 with L(0)=L'(0)=0. No Lee–Yang factorization is needed for the main theorem.

## 3. Complete operator bound and its exact positive gap

FT2 and FT5 give 0≤A_z≤K. Entrywise nonnegativity of G−C_t separately gives the nonnegative endpoint entries of A_z. Integrating FT14 gives, for centered r,

\[
\langle r,\mathsf A_zr\rangle_\nu
\le b_f(z)B_r-\mathcal E_z(r),
\quad
\mathcal E_z(r)=\frac1z\int_0^z
\frac{E_0[Y_r^2(\cosh(tX)-1)]}{M(t)^2}\,dt\ge0.
\tag{FT15}
\]

All terms are finite at a fixed ℓ¹ source. Since J*J=2(I+K), the coordinate form of FT8 is

\[
J^{-1}T_zJ=(I+K_0)^{-1}Q_0\mathsf A_z|_{L²_0(\nu)}.
\tag{FT16}
\]

The order of factors is part of the formula; they need not commute. Self-adjointness is in the actual pair metric, or equivalently in the representation obtained by placing (I+K_0)^{-1/2} on both sides of the centered A_z. From FT4 and FT15,

\[
\boxed{
\frac{b_f(z)}2\|Jr\|_\pi^2-\langle Jr,T_zJr\rangle_\pi
\ge b_f(z)(A_r-B_r)+2\mathcal E_z(r).}
\tag{FT17}
\]

This proves FT9 and displays the two positive losses. The first is the original pair Dirichlet form, A_r−B_r=(1/2)Σπ(u,v)(r(u)−r(v))². The second is a real tilted spin moment. Neither is an integral over observation scales.

For the actual Gaussian f_N>0, G(u,v)>0 makes the first term strictly positive for any nonzero centered r and z≠0. At each fixed N the operator K is also Hilbert–Schmidt. Indeed its kernel relative to ν is G(u,v)/[(Gf)_u(Gf)_v], so

\[
\|K\|_{\rm HS}^2
\le\left(\sum_u\frac{f_u}{(Gf)_u}\right)^2<\infty.
\tag{FT18}
\]

To verify the last assertion, fix the origin and use (Gf)_u≥f_0G(u,0)≥f_0[tanh(β_c)]^{|u|_1}; the Gaussian f_u has a summable ratio to this exponential lower bound. The path lower bound follows by GKS comparison with the single nearest-neighbor path. The A_z kernel is dominated by the K kernel, hence is Hilbert–Schmidt as well. Thus the positive compact T_z attains any nonzero norm at an eigenvector, and FT17 proves ||T_z||<b_f(z)/2 at each fixed actual N,z≠0. There is no scale-uniform improvement asserted. Generic ℓ¹ sources need not give compact K.

## 4. Exact calibration and the fourth-order limit

For two independent spins take X=(σ₁+σ₂)/√2 and Y=(σ₁−σ₂)/√2. Then E_0X²=E_0Y²=1, E_0XY=0 and XY=0 identically. Hence H_t(Y)=0 and

\[
M(t)=\cosh^2(t/\sqrt2),\qquad
\operatorname{Var}_tY=M(t)^{-1}.
\tag{FT19}
\]

On the one-dimensional centered endpoint space K_0=I. Both terms on the right side of FT17 vanish, so

\[
\|T_z\|=\frac12\left(1-\frac{\sqrt2}{z}\tanh(z/\sqrt2)\right)
=\frac12b_f(z).
\tag{FT20}
\]

The actual-M coefficient is therefore sharp in the finite-ferromagnet class. It is not a critical cubic model example.

Let D_f(r,s)=−κ₄(X,X,Y_r,Y_s). At any fixed source, Taylor differentiation of the actual tilted covariance gives

\[
K_t=K-\tfrac12t^2D_f+O_f(t^4),\qquad
\mathsf A_z=\tfrac16z^2D_f+O_f(z^4).
\tag{FT21}
\]

These are bounded-form expansions at fixed f; bounded X controls the derivatives on L²(ν). Therefore T_z=(z²/6)T_f+O_f(z⁴), where T_f is precisely the earlier physical centered four-point compression. Also b_f(z)=z²/6+O(z⁴), and

\[
\mathcal E_z(r)=\tfrac16z^2E_0[X^2Y_r^2]+O_f(z^4)\|r\|_\nu^2.
\]

Dividing FT17 by z²/6 and taking z→0 recovers the earlier exact upper gap (A_r−B_r)+2E_0X²Y_r². Thus the constants agree with the old 1/2 theorem. The new statement is its complete real-tilt extension, with the resummed covariance operator explicitly distinguished from the four-mark current operator.

## 5. The complete response and original scale derivative

Differentiating the actual magnetization gives m_t'=C_tf, with m_0=0. The row sum and scalar mass of A_z are therefore exact:

\[
d_z(u):=(\mathsf A_z1)(u)=1-\frac{m_z(u)}{z(Gf)_u},
\qquad q_f(z):=E_\nu d_z=1-\frac{L'(z)}z.
\tag{FT22}
\]

All ordered even and odd Taylor occurrences have already been summed in m_z and M(z). Positive-field linear-response comparison and the positive Taylor lower term give 0≤d_z≤1−1/M(z); no fixed source order has been substituted. The scalar q_f is the actual complete surplus mass divided by z² in the earlier notation D(z)=z²−zL'(z). It is not the four-point δ_f.

For an ℓ¹-differentiable variance-one positive-source path f_τ with derivative f_τ'=a_τf_τ, assume also a_τ∈L²(ν_τ). Differentiating its variance then gives E_νa_τ=0. This score-domain assumption is needed for the Hilbert-space estimate FT24; absolute summability of f_τ' alone would not imply it. Direct differentiation yields

\[
\boxed{
\partial_\tau L_{f_\tau}(z)
=zE_zY_{a_\tau}
=-z^2\langle a_\tau,\mathsf A_z1\rangle_\nu.}
\tag{FT23}
\]

This holds in particular for the original Gaussian source f_N=e^{−|u|²/(2N²)}/√V_N with τ=log N and a_N(u)=|u|²/N²−(1/2)∂_τlog V_N. The definition uses the exact Gaussian variance at each N. The scalar identity is already present as PR20–PR22 in [positive-tilt-radial-response.md](positive-tilt-radial-response.md). FT23 re-expresses that existing flow through the new positive operator A_z; it is not a newly closed scale equation.

Cauchy–Schwarz for the positive operator A_z, followed by FT15, gives

\[
\boxed{
|\partial_\tau L_{f_\tau}(z)|^2
\le z^4q_f(z)\langle a_\tau,\mathsf A_za_\tau\rangle_\nu
\le z^4q_f(z)\big[b_f(z)\operatorname{Var}_0Y_{a_\tau}-\mathcal E_z(a_\tau)\big].}
\tag{FT24}
\]

The bracket is nonnegative by FT15. The original Gaussian path has a scale-uniform bound on Var_0Y_{a_N} by Gaussian broadening and the retained all-ratio variance estimate; the direct proof is in [deterministic-scale-interface.md](deterministic-scale-interface.md), DI2–DI5 and DI23. Thus FT24 controls the entire resummed drift by one actual non-Gaussian surplus. It supplies a magnitude estimate with no dissipative sign in τ.

For comparison with the old fourth defect B_f=3−E_0X⁴, the previously proved scalar Lee–Yang representation gives a precise mass bound. Write M(z)=exp(gz²/2)∏_j(1+λ_jz²), with λ_j≥0, g+2Σλ_j=1 and B_f=12Σλ_j². Differentiation of the absolutely convergent real-axis sum yields

\[
q_f(z)=2z^2\sum_j\frac{\lambda_j^2}{1+\lambda_jz^2},
\qquad
\frac{B_fz^2}{6(1+z^2\sqrt{B_f/12})}
\le q_f(z)\le\frac{B_fz^2}{6}.
\tag{FT25}
\]

This optional consequence uses the retained Lee–Yang factorization and its closure proof, not an all-order signed cumulant inequality. The main lower covariance, compression and flow identities do not depend on it. FT25 distinguishes a bound on q_f from an assertion that B_f stays bounded below as N increases.

## 6. Infinite-state and completed-domain passage

For a fixed source and scale, use finite free boxes and finite source truncations. All finite scalar and quadratic-form identities above apply. If the original infinite-state normalization is retained, the finite source variance is v_Λ, not one. Equivalently apply the finite theorem to f_Λ/√v_Λ and the tilt parameter z√v_Λ; this is exactly the original field zf_Λ. The probability marginal is f_Λ(G_Λf_Λ)/v_Λ. As the free box and source cutoff are removed, v_Λ→1. No finite random-domain variance is substituted.

For a finite probe r, center it under that actual finite marginal before applying the centered theorem. Its centering converges to E_νr; if r is centered in the infinite state, the correction tends to zero. Local free-state convergence and deterministic ℓ¹ tails pass all source moments, exponential tilts, and their denominators at fixed z and scale. Integration in t over a bounded interval is dominated by the fixed-source exponential bound. This proves FT7–FT25 first for finite probes.

For general r∈L²(ν), FT4 defines Y_r in spin L². At fixed f,z the tilted density is bounded by exp(|z| ||f||₁)/M(z), so the tilted L² limit and its mean exist. More usefully, FT2 gives Var_tY_r≤B_r and integration of Cov_t(X,Y_r) gives |E_tY_r|≤|t|√B_r. Hence E_tY_r²≤(1+t²)B_r, uniformly in source scale for bounded t. This extends every covariance form. FT14 follows by finite probe approximation because X is bounded at each fixed source; FT15 then passes to the time integral. Boundedness of A_z and J extends the operator identities to the complete spaces. The Gaussian scale score has every required polynomial Gaussian moment and belongs to this centered domain.

None of these passages differentiates a moving infinite-dimensional resolvent in observation scale. The fixed-source t derivative and the scalar Gaussian τ derivative have separately stated justifications.

## 7. What remains after the complete tilt is included

The former 1/2 contraction concerned the first nonzero four-point response. FT9 gives a positive bounded compression for the whole real tilt, and FT23 identifies its actual forcing in the full scalar MGF equation. This removes the need to guess signs for individual higher signed spectator coefficients in this particular resummed response.

It does not turn T_z into a renormalization map. Its defining bilinear form compares signed source responses at one lattice scale. For a fixed z, full scalar convergence still requires the tail-Cauchy estimate

\[
\lim_{T\to\infty}\sup_{T_2\ge T_1\ge T}
\left|\int_{T_1}^{T_2}
\langle a_{e^\tau},\mathsf A_{e^\tau,z}1\rangle_{\nu_{e^\tau}}\,d\tau\right|=0.
\tag{FT26}
\]

The positive compression and FT24 do not prove FT26. The actual pair measure, source profile, covariance operator and forcing all change with N. A bounded static inverse alone supplies no telescoping identity for this integral.

The separate fixed-amplitude requirement remains convergence, for one proved Δσ, of

\[
\log V_{e^\tau}-(6-2\Delta_\sigma)\tau.
\tag{FT27}
\]

Variance-normalized response operators erase a common scalar rescaling of the unnormalized source, so their bounds cannot by themselves identify FT27. Non-Gaussianity, all determining Schwartz cylinders, and special conformal covariance remain additional original obligations.

## 8. Proof and source record

The complete own-unit centered-endpoint proof, endpoint-resolvent supplement and inverse-covariance real-tilt proof were read, together with the source/profile definitions, PR20–PR22 and the relevant deterministic Gaussian source bounds. The signed-field Hessian and full two-pin Schur computation were reconstructed directly: DSS makes Cov_{tr}(σ_a,σ_b) maximal at zero for every signed r, yielding −κ₄(σ_a,σ_b,M_r,M_r)≥0. The exact two-pin Schur complement is (1−G_ab²)(C⁻−C⁺)/2. Adjoining two ferromagnetically coupled marked spins with couplings (H±h)/2 proves C_h⪰C_H for H≥|h|, hence FT2 for the positive ray. No entrywise-to-Loewner conversion is assumed.

Primary DSS source: [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1, Lemma 2.1 and Corollary 1.3. The fresh source reading checks its vertex/increment induction, FKG coefficients and rational two-parameter lemma; only the finite covariance comparison is imported. Its high-temperature spatial-mixing corollary is not used at criticality. The scalar Lee–Yang representation in FT25 retains its separately identified factorization dependency in [lee-yang-coordinates.md](lee-yang-coordinates.md); FT10–FT24 require no such factorization.

Root derived the replica lower bound and integrated endpoint operator, and re-expressed the existing scalar scale forcing through that operator. The independent source-audit branch reconstructed them and supplied the sharper centered lower bound FT12–FT14, its positive gap, sharp calibration and compactness check. A separate final-file review records the exact text inspected. Analytical proofs, exact finite calibration and file identity checks have distinct scopes. No finite simulation is evidence for an infinite-volume critical exponent or conformal theorem.
