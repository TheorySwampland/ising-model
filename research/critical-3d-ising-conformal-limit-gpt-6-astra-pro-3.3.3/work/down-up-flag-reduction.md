# A conditional-expectation flag reduction for raw polynomial tails

2026-10-07. Ising 3.3.3, research note by audit_old_unit, with complete independent review passed. The elementary finite-dimensional statements below are proved here. The uniform projection-frame estimate isolated in DU14 is **an additional, unproved hypothesis for the actual retained Ising marginal**. Consequently this note does not establish the desired actual raw-degree tail or peer CP17. The original joint problem remains open; publication changes only status and provenance.

The adjacent-layer restriction observation was proposed independently by audit_native_reflection during its primary-literature investigation and checked here. The frame formulation was also obtained by both agents. The full-form induction from that frame estimate, including the power weights, is the present finite-Hilbert calculation. No primary-paper theorem is asserted to supply DU14.

## 1. Spaces, energy, and the hypothesis actually available

Let ν have full support on {−1,+1}^n. Write V_i for the real span of square-free monomials of degree at most i, with V_−1={0}; set V_i=V_n if i≥n. All orthogonality below is in L²(ν). Define
\[
 E_i=V_i\cap V_{i-1}^{\perp},\qquad
 f=\sum_{i=0}^n f_i,\quad f_i\in E_i,\qquad
 Q_k=I-P_{V_k}.
 \tag{DU1}
\]
Full support ensures that these raw polynomial spaces have their ordinary cube dimensions. In particular E_0 consists of constants. Define the rate-one-per-site heat-bath form and positive generator by
\[
 \mathcal E_\nu(f)=\sum_{v=1}^n E_\nu\operatorname{Var}_\nu(f\mid\sigma_{-v})
 =\langle f,H_\nu f\rangle_\nu.
 \tag{DU2}
\]
Assume the class of measures under consideration is closed under conditioning on any coordinate values, and every member satisfies
\[
 \mathcal E_\nu(f)\ge g_0\operatorname{Var}_\nu(f),\qquad g_0>0.
 \tag{DU3}
\]
The retained Ising class supplies DU3 with g_0=1−q from its all-pinned Dobrushin majorant. Section 2 uses this first-order input alone. Section 4 explicitly adds DU14; no polynomial invariance of H is assumed anywhere.

For the actual positive spin-linear source X, its retained posterior g=E[X|σ_T] has a deterministic half-oscillation envelope
\[
 |\partial_v g|\le F_v,\qquad F_v=E[X\sigma_v]\ge0,
 \qquad \mathcal E_\nu(g)\le\sum_{v\in T}F_v^2.
 \tag{DU4}
\]
The same last inequality holds for any real function with half-oscillation bounded by F_v. Signed original spin-linear sources use the positive absolute-source envelope instead; replacing Var(X_abs) by Var(X) is not justified. A coordinatewise Lipschitz function of finitely many original linear targets has the corresponding sum of their absolute envelopes. No positivity is needed in the Hilbert-space statements.

## 2. Down-up operators: exact range, but only a dimension-dependent bound

For 0≤k≤n let
\[
 T_k=\binom nk^{-1}\sum_{|A|=k}E_\nu[\,\cdot\mid\sigma_A].
 \tag{DU5}
\]
Every summand is an orthogonal projection. Hence T_k is positive, self-adjoint and a contraction. Moreover
\[
 \langle f,T_kf\rangle
 =\binom nk^{-1}\sum_{|A|=k}\|E[f\mid\sigma_A]\|_2^2,
 \qquad
 \ker T_k=V_k^\perp,\quad \operatorname{ran}T_k=V_k.
 \tag{DU6}
\]
Indeed the functions of at most k coordinates span V_k; orthogonality to each conditional-expectation range is equivalent to orthogonality to that span. The range assertion then follows from finite-dimensional self-adjointness. In particular Q_kT_k=T_kQ_k=0.

Apply DU3 conditionally on σ_A and average. The remaining one-site conditional variance is exactly the original variance given all other coordinates. Each site is absent from a uniform k-set with probability (n−k)/n, so
\[
 \langle f,(I-T_k)f\rangle
 \le\frac{n-k}{n g_0}\mathcal E_\nu(f),\qquad
 \|Q_kf\|_2^2
 \le\frac{n-k}{n g_0}\mathcal E_\nu(f).
 \tag{DU7}
\]
For the second inequality, Q_k is an eigenspace of I−T_k with eigenvalue one, and 0≤I−T_k≤I. Equivalently one may use
||Q_kf||≤||(I−T_k)f|| and (I−T_k)²≤I−T_k. DU7 is a genuine full-form bound, not a compressed-generator assertion. For fixed k and n→∞ it gives no vanishing coefficient.

A useful envelope version follows by retaining a deterministic k-set A:
\[
 \operatorname{dist}_{L^2(\nu)}(g,V_k)^2
 \le \frac1{g_0}\min_{|A|=k}\sum_{v\notin A}F_v^2.
 \tag{DU8}
\]
Here E[g|σ_A] is itself a polynomial of degree at most k. If, as an extra hypothesis, the sorted envelope has a uniform ℓ^r bound ||F||_r≤B for some 0<r<2, then
\[
 \operatorname{dist}(g,V_k)^2
 \le \frac{B^2}{g_0}\frac{r}{2-r}\,k^{\,1-2/r},\qquad k\ge1.
 \tag{DU9}
\]
This uses F_(j)≤B j^−1/r and the integral bound for the tail of Σj^−2/r. Actual smooth macroscopic source envelopes can be spread over arbitrarily many sites. The extra uniform ℓ^r budget in DU9 is not established for them and does not follow from their ℓ² budget.

## 3. One-coordinate restriction has exactly two possible degrees

Fix a coordinate v and a value s. Let ν_{v,s} be the conditional law on the other n−1 coordinates, with local raw layers E_r^{v,s}. If f_i∈E_i, then
\[
 f_i|_{\sigma_v=s}\in E_{i-1}^{v,s}\oplus E_i^{v,s}.
 \tag{DU10}
\]
For i=0 only the constant layer remains; for i=n the local E_n layer is zero. The upper-degree assertion follows by substituting σ_v=s into a polynomial. For the lower orthogonality, if h is a polynomial in the remaining coordinates of degree at most i−2, then
\[
 E_\nu[f_i h\,\mathbf1_{\{\sigma_v=s\}}]=0,
\]
because h times the indicator (1+sσ_v)/2 has global raw degree at most i−1. Dividing by the positive probability of the pin gives the required conditional orthogonality. This argument holds for each v,s individually, not only after averaging.

Define the mean amount that drops one degree by
\[
 D_i^\nu(f_i)=\frac1n\sum_v E_{\sigma_v}
 \big\|P_{E_{i-1}^{v,\sigma_v}}(f_i|_{\sigma_v})\big\|_{\nu_{v,\sigma_v}}^2,
 \qquad 1\le i\le n.
 \tag{DU11}
\]
It lies in [0,||f_i||²]; in particular D_n^\nu(f_n)=||f_n||².

Let 0=λ_0≤λ_1≤λ_2≤⋯ be any fixed sequence, write Δλ_i=λ_i−λ_{i-1}, and let Λ_local multiply local raw layer r by λ_r. Then the following identity is exact:
\[
 \frac1n\sum_v E_{\sigma_v}
 \langle f|_{\sigma_v},\Lambda_{\rm local}f|_{\sigma_v}\rangle
 =
 \sum_{i=1}^n
 \left[\lambda_i\|f_i\|_2^2-\Delta\lambda_i D_i^\nu(f_i)\right].
 \tag{DU12}
\]
To check cross terms, restrictions of layers i,j have no common local degree if |i−j|≥2. If j=i+1 their only common local degree is i. Their Λ_local cross term is thus λ_i times their ordinary conditional inner product. Averaging over σ_v turns the latter into ⟨f_i,f_{i+1}⟩=0, for each fixed v. Constants are covered by λ_0=0. The diagonal term is DU10 and Pythagoras. At i=n one may still use the artificial symbol λ_n because D_n=||f_n||² cancels it, leaving λ_{n-1}||f_n||². No local layer n is introduced.

The corresponding energy identity is
\[
 \frac1n\sum_v E_{\sigma_v}
 \mathcal E_{\nu_{v,\sigma_v}}(f|_{\sigma_v})
 =\frac{n-1}{n}\mathcal E_\nu(f).
 \tag{DU13}
\]
Each original one-site variance appears for exactly n−1 choices of v. This identity does not say that H preserves any V_i.

## 4. The precise projection-frame hypothesis and a full-form induction

Here is the extra condition that is not proved for the actual retained model. Assume, uniformly in dimension, the measure, and every pinning, that a constant C≥1 satisfies
\[
 \boxed{\quad D_i^\nu(f_i)\le\frac{Ci}{n}\|f_i\|_2^2
 \quad (f_i\in E_i,\ 1\le i\le n).\quad}
 \tag{DU14}
\]
When Ci≥n the estimate is automatic, but its small-degree regime is substantive. Together DU3 and DU14 imply an actual approximation theorem.

First take λ_i=(g_0/C)Σ_{r=1}^i1/r. Then, for every ν in the class,
\[
 \boxed{\quad
 \mathcal E_\nu(f)\ge
 \sum_{i=1}^n\lambda_i\|f_i\|_2^2,\qquad
 \|Q_kf\|_2^2\le
 \frac{C}{g_0\sum_{r=1}^{k+1}1/r}\mathcal E_\nu(f).
 \quad}
 \tag{DU15}
\]
The tail bound is understood as zero if k≥n.

Proof: for n=1, λ_1=g_0/C≤g_0 and DU3 suffices. Induct on n. Apply the full-form induction hypothesis to every pinned law on n−1 coordinates, then use DU12–14:
\[
 \mathcal E_\nu(f)\ge
 \sum_{i=1}^n
 \frac{n\lambda_i-Ci\Delta\lambda_i}{n-1}\|f_i\|_2^2.
 \tag{DU16}
\]
This is a bound on the energy of f, including all of its lower-degree parts. Combine it with DU3, with weights (n−1)/n and 1/n respectively. The resulting coefficient is
\[
 \lambda_i-\frac{Ci}{n}\Delta\lambda_i+\frac{g_0}{n}
 =\lambda_i.
\]
The equality is the definition of λ_i. This proves the full form and then the tail by monotonicity of λ_i. In particular no use is made of an invalid implication from a lower bound on Q_kH Q_k.

There is also a power version. Fix 0<a<1, let b=1−a, and define
\[
 \lambda_0=0,\qquad
 Ci(\lambda_i-\lambda_{i-1})=b\lambda_i+a g_0,
 \qquad
 \lambda_i=\frac{a g_0}{b}
 \left(\prod_{r=1}^i\frac{Cr}{Cr-b}-1\right).
 \tag{DU17}
\]
Every denominator is positive because C≥1 and b<1. The sequence is increasing, and λ_1=a g_0/(C−1+a)≤g_0. The same induction gives
\[
 \mathcal E_\nu(f)\ge\sum_i\lambda_i\|f_i\|_2^2,\qquad
 \|Q_kf\|_2^2\le \lambda_{k+1}^{-1}\mathcal E_\nu(f).
 \tag{DU18}
\]
Indeed combine DU16 and DU3 with weights (n−1)/(n−1+a) and a/(n−1+a). Its i-th coefficient is
\[
 \frac{n\lambda_i-Ci\Delta\lambda_i+a g_0}{n-1+a}
 =\lambda_i.
\]
The product in DU17 is
\[
 \frac{\Gamma(i+1)\Gamma(1-b/C)}{\Gamma(i+1-b/C)}
 \sim \Gamma(1-b/C)i^{b/C}.
 \tag{DU19}
\]
Alternatively its divergence and power order follow by summing
−log(1−b/(Cr))=b/(Cr)+O(r^−2). Thus a fixed a gives a dimension-independent tail of order (k+1)^−b/C, **conditional on DU14**. Choosing a=1/2 avoids any endpoint limit. The harmonic proof is included separately because its weights and induction are particularly transparent.

For comparison, if the only available frame bound is nD_i≤B_i||f_i||², one can run the harmonic proof with Δλ_i=g_0/B_i (taking B_1≥1). It gives a vanishing tail only when Σ_i B_i^−1 diverges. Bounds of the form B_i≤i C_0^i with C_0>1 do not supply that divergence. This explains why the previously proved exponential top-degree coefficient coercivity, combined only with crude upper bounds, has not closed this route.

## 5. Equivalent frame formulation; what remains unproved

For a fixed i,v, let W_{v,i} be the functions whose restriction to either value of σ_v has local raw degree at most i−1. Algebraically,
\[
 W_{v,i}
 =V_{i-1}+\sigma_v V_{i-1}
 \subset V_i,\qquad
 D_{v,i}=W_{v,i}\cap V_{i-1}^{\perp}\subset E_i.
 \tag{DU20}
\]
Terms in the second summand containing σ_v reduce to lower degree, so the formula is valid with global V_{i-1}. Equivalently W_{v,i} is generated by V_{i-1} and the degree-i monomials whose support contains v. Fiberwise conditional orthogonal projection onto local V_{i-1} is exactly the global orthogonal projection onto W_{v,i}, because the two pin fibers have disjoint support. For f_i∈E_i, DU10 removes the local layers below i−1, while global orthogonality removes V_{i-1}. Hence
\[
 nD_i^\nu(f_i)=\sum_v\|P_{D_{v,i}}f_i\|_2^2,\qquad
 \text{DU14}\ \Longleftrightarrow
 \sum_vP_{D_{v,i}}\preceq Ci\,I_{E_i}.
 \tag{DU21}
\]
This is a bound on projections inside the degree-i Schur quotient. It is not the bound on a covariance matrix of the original spins, except when i=1. Pairwise pin correlations cannot simply be substituted for angles between these quotient subspaces.

There is a concrete matrix version. Let K_i be the positive definite Gram matrix of all degree-i monomials after their orthogonal projection off V_{i-1}, and let J_v select the coordinates indexed by supports containing v. An isometry from coefficient space to E_i identifies the frame in DU21 with
\[
 K_i^{1/2}
 \left[\sum_v J_v(J_v^*K_iJ_v)^{-1}J_v^*\right]K_i^{1/2}.
 \tag{DU21a}
\]
This follows by writing the orthogonal projection onto the column space of K_i^{1/2}J_v. Each coefficient belongs to exactly i blocks. The trace of the frame is therefore i dim(E_i), but this average-eigenvalue fact supplies no dimension-uniform upper bound on its largest eigenvalue. DU21a isolates the additional overlapping-block stability that would be needed from the actual model; it is not supplied by invertibility of K_i alone.

For a product measure, its centered-product orthogonal monomials show that each degree-i basis vector belongs to exactly i of the D_{v,i}. Consequently Σ_vP_{D_{v,i}}=iI and DU14 holds with C=1. At the opposite top endpoint, i=n, each D_{v,n}=E_n and the sum is nI for every full-support measure.

The i=1 layer is also controlled from the already available gap. Set z_v=(σ_v−Eσ_v)/sqrt(Var σ_v). Then D_{v,1}=span(z_v); the nonzero spectrum of Σ_vP_{D_{v,1}} is the spectrum of the normalized covariance matrix of the z_v. For a real vector t, DU3 gives
\[
 \operatorname{Var}\!\left(\sum_vt_vz_v\right)
 \le g_0^{-1}\sum_v t_v^2
 \frac{E\operatorname{Var}(\sigma_v\mid\sigma_{-v})}
      {\operatorname{Var}(\sigma_v)}
 \le g_0^{-1}\sum_vt_v^2.
 \tag{DU22}
\]
Thus the first-layer frame bound holds with C=g_0^−1. This calculation neither proves nor iterates to the higher-layer bound in DU14. The actual all-pinned row/column condition and finite energy have not yet been shown here to imply a fixed C for all i.

The true energy-tail statement can also be expressed without a flag number operator. On mean-zero L², H is positive definite by DU3. For fixed k, the statement ||Q_kf||²≤ε⟨f,Hf⟩ for all f is equivalent to
\[
 Q_kH^{-1}Q_k\preceq\varepsilon I_{V_k^\perp}.
 \tag{DU23}
\]
Writing P for the mean-zero part of V_k, the inverse on the left is the inverse of
H_QQ−H_QP H_PP^−1H_PQ. Thus DU15/18 control the genuine Dirichlet Schur complement, including elimination of low-degree coefficients. The coefficient Gram Schur bound of the earlier all-degree-top-Schur note is a different operator.

## 6. Actual-model implication and precise stopping point

For every retained mask, DU3 and DU4 are available. DU7–9 are therefore presently usable with their stated dimension or envelope restrictions. If DU14 is proved uniformly for this actual family, DU18 would give
\[
 E_B\operatorname{dist}_{L^2(\nu_{T(B)})}
       (E[X\mid\sigma_{T(B)}],V_k)^2
 \le \lambda_{k+1}^{-1}
       E_B\sum_{v\in T(B)}F_v^2
 \le \lambda_{k+1}^{-1}
       \sum_v\pi_vF_v^2.
 \tag{DU24}
\]
The envelope budget is bounded by α Var(X) in the corresponding positive-target spectral normalization. This would be uniform before the outer-volume and scaling limits and hence compatible with taking degree last. The present note has **not** proved its extra hypothesis DU14. Nor would raw-degree control alone identify the retained polynomial with a fixed finite collection of declared macroscopic noisy records; that subsequent density/observation step of CP17 remains separate.

No claim is made here that the heat-bath generator preserves raw degree, that compressed coercivity proves approximation, that the complete posterior is Gaussian, or that the original fourth amplitude, fixed-power limit, or special conformal covariance has been settled.

## 7. Source and reading record

1. Own CR at commit 039ece10, exact cached file ../posterior-pruning-review/covariance-row-pruning-at-039ece10.md: blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433, SHA256 d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07. CR1–13 were read again for this note. CR5 is the original normalized DSS input; the withdrawn alternative proof is not used. CR6–8 supply the actual all-pinned contraction/finite energy, CR9–13 the absolute-source and annealed energy budgets.
2. The first-order gap is the already audited Wu/Dobrushin interface recorded in source-obstruction-memo.md, RJ4; that frozen note is 16,415 bytes, SHA256 87511e0bfd61ef8c46656cb9383f517cbfba55c369fce2d0231c170a52d6cdf4. This investigation did not independently reread the whole primary paper. DU3 is explicitly isolated as a hypothesis of every finite theorem here.
3. Own all-degree-top-Schur author file ../../audit-native/raw-degree-tail-probe/all-degree-top-schur.md: SHA256 f5398c45eea1f6d8f7669d1740f8c6f1a83ca3ab24c0bfa31d1f484ef87d4b0e, blob 7401b9a60b0c5752251e0273a97fe477082bd493. It was fully independently reviewed in review-all-degree-top-schur.md, SHA256 cc7f9c26bd2e4b4e46af460aac48646977b9a52125ade86e84993aad12d54884. Its complete coefficient Schur lower bound is not asserted to imply DU14.
4. The peer CP17 target and its fixed-source provenance are recorded in the frozen source-obstruction-memo.md, Sections 1–2. No new peer theorem is imported here.
5. The finite restriction/frame discussions with audit_native_reflection are credited at the start. Its ongoing primary search and numerical calibration are not premises of any proof in this note. The inequalities DU10–23 are checked algebraically here, with DU14 kept explicit.

All arguments in this note concern finite systems. No interchange of dimension, pinning, outer volume, scale, degree or small observation strength is used to manufacture the missing uniform estimate.


## Adoption record

The frozen author is 16,999 bytes / 260 lines, SHA256 2fc9b243cfc7900d93db0b1e60638f74b79b3a639e10a83a64bff87c7cc2a8a5, Git blob 27bf161e1f034decd3925161021e6002cad9a15a. [Complete review](review-down-up-flag-reduction.md) and [root chain review](review-raw-degree-operator-chain.md) are attached. Adoption changes only opening status and this provenance record; all displayed mathematical statements, proofs, hypotheses and limits are unchanged. No mandatory mathematical correction was found.

The [source audit](../input/raw-degree-operator-source-audit.md) and [manifest](../input/raw-degree-operator-source-manifest.json) record exact author/reviewer identities, participation and actual reading scope. All-layer/all-allowed-pinning frame control, a full posterior tail, CP17 and the original non-Gaussian conformal limit remain open.
