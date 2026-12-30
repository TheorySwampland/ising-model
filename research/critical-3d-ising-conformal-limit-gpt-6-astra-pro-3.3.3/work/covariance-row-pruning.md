# Covariance-row pruning of actual critical-plane observations

2026-10-07, Ising 3.3.3, root investigator. CR1–CR30 v2 passed a [complete non-author review](review-covariance-row-pruning.md). The root read all 407 author lines and all 510 review lines. The finite pruning mechanism below combines the original DSS pin inequality with a mask rule based on covariance row sums. Its critical application uses only already established exact-model correlation estimates. No power-law hypothesis (P), Riesz limit (R), field limit or Gaussianity is assumed.

## 1. Finite setting and a mask-dependent retained set

Let μ be a finite zero-field ferromagnetic pair Ising law at finite couplings. Let I be a finite potential observation set and G its spin covariance restricted to I. All spin patterns have positive probability. Let K be a deterministic symmetric nonnegative matrix on I with K_{ii}=1 and

\[
0\le G_{ij}\le K_{ij}.
\tag{CR1}
\]

Observe independent Bernoulli indicators ξ_i of probabilities π_i, independently of the spins, and write B={i:ξ_i=1}. For every potential site, before conditioning on its selection, define

\[
Y_i=\sum_{j\ne i}\xi_jK_{ij},\qquad
m_i=E_BY_i=\sum_{j\ne i}\pi_jK_{ij},\qquad
v_i=\operatorname{Var}_B(Y_i)
=\sum_{j\ne i}\pi_j(1-\pi_j)K_{ij}^2.
\tag{CR2}
\]

Fix 0<q<1 and assume m_i<q for all i. Put m=max_i m_i, v=max_i v_i, and δ=q−m>0. Retain exactly the selected sites with sufficiently small original off-diagonal row:

\[
T(B)=\{i\in B:Y_i\le q\},\qquad D(B)=B\setminus T(B).
\tag{CR3}
\]

No iterative resampling or redefinition of π occurs. The test Y_i uses the original full mask, excludes ξ_i, and is independent of ξ_i. In particular,

\[
P_B(i\in D)
=\pi_iP_B(Y_i>q)
\le\pi_i\,\frac{v_i}{(q-m_i)^2}.
\tag{CR4}
\]

The retained indicators need not be independent. No union bound over the number of possible rows is used.

## 2. Actual marginal contraction for every mask

The original Ding–Song–Sun theorem gives the normalized single-pin inequality

\[
0\le
\frac{E[\sigma_x\mid\mathcal P,\sigma_j=+1]
      -E[\sigma_x\mid\mathcal P,\sigma_j=-1]}2
\le G_{\mathrm{full}}(x,j)
\tag{CR5}
\]

after any pattern \(\mathcal P\) of previously fixed spins with arbitrary signs. It is Theorem 1.1 of [DSS, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), with a perturbation infinite only at j and an arbitrary background field encoding the other pins. FKG gives the lower sign; spin flip identifies the zero-background half jump with the original zero-field two-point function. This is also the finite input independently reconstructed in own TR1–TR9. The later withdrawn Appendix C alternative argument is not used.

For the actual spin marginal ν_T on T, with all unobserved spins integrated out, let c^T_{ij} be the supremum TV influence of changing j on the one-spin conditional distribution at i, with the other spins of T pinned. A binary TV distance is exactly half the magnetization jump. Hence, for i≠j,

\[
c^T_{ij}\le G_{ij}\le K_{ij},\qquad c^T_{ii}=0.
\tag{CR6}
\]

For every original mask and every retained i,

\[
\sum_{\substack{j\in T\\j\ne i}}K_{ij}
\le Y_i\le q.
\]

The majorant is symmetric, although c^T need not be. Consequently

\[
\boxed{\quad
\max_i\sum_jc^T_{ij}\le q,\qquad
\max_j\sum_ic^T_{ij}\le q .
\quad}
\tag{CR7}
\]

This holds on every mask, including the empty one, rather than only outside an exceptional mask event. The same bounds hold after pinning any further subset of T, using CR5 on the remaining indices.

There is also a uniform one-spin conditional probability bound. Zero-field spin flip gives m_i^T(−η)=−m_i^T(η). Changing η to −η one coordinate at a time and using CR7 gives |m_i^T(η)|≤q. Therefore all complete one-spin conditional probabilities, also after any additional pins within T, lie in

\[
\boxed{\left[(1-q)/2,\,(1+q)/2\right].}
\tag{CR8}
\]

No pair-interaction Hamiltonian for ν_T is asserted. Neither CR7 nor CR8 claims that ν_T is close to product measure.

## 3. Full posterior loss and its exact covariance budget

Take a real spin-linear source X=Σ_x w_xσ_x on the original finite graph and put

\[
X_{\mathrm{abs}}=\sum_x|w_x|\sigma_x,\qquad
F_i^{\mathrm{abs}}=E[X_{\mathrm{abs}}\sigma_i],\qquad
S_X=\sum_i\pi_i(F_i^{\mathrm{abs}})^2.
\tag{CR9}
\]

For nonnegative w, X_abs=X. Applying CR5 term by term bounds the half jump of the conditional mean of X by F_i^{abs}, uniformly after arbitrary previous pins. For a conditional spin of variance ν_i≤1, the squared martingale increment is ν_i times that half jump squared. Thus for every deterministic T⊂B,

\[
E_\mu|E[X\mid\sigma_B]-E[X\mid\sigma_T]|^2
\le\sum_{i\in B\setminus T}(F_i^{\mathrm{abs}})^2.
\tag{CR10}
\]

Indeed, reveal B\T after T in a deterministic order and add the orthogonal L² martingale increments. This uses the normalized pin inequality and never divides by a possibly small conditional variance.

Since B and T(B) are functions of a spin-independent mask, conditioning additionally on the full mask does not change the spin conditional law given σ_T. In particular,
\(E[X\mid B,\sigma_T]=E[X\mid T,\sigma_T]\).
Write M_B and M_T for these actual posterior means on the joint experiment. Averaging CR10 and then CR4 gives

\[
\boxed{\quad
E_BE_\mu|M_B-M_T|^2
\le\sum_i\pi_i(F_i^{\mathrm{abs}})^2
        \frac{v_i}{(q-m_i)^2}
\le\frac{v}{\delta^2}S_X .
\quad}
\tag{CR11}
\]

Starting the same revelation from no observations gives \(E_BE_\mu M_B^2\le S_X\), since X is centered. For the retained marginal's rate-one-per-site heat-bath Dirichlet form,

\[
E_B\mathcal E_{\nu_T}(M_T,M_T)
=E_B\sum_{i\in T}E_{\nu_T}
      \operatorname{Var}_{\nu_T}(M_T\mid\sigma_{T\setminus i})
\le S_X.
\tag{CR12}
\]

No spectral-gap theorem is needed for this energy bound.

The budget S_X has a useful dimension-free covariance estimate. Let Π=diag(π_i). Covariance Cauchy–Schwarz for X_abs and any linear combination of the observed spins gives the genuine Loewner inequality

\[
F^{\mathrm{abs}}(F^{\mathrm{abs}})^{\mathsf T}
\preceq \operatorname{Var}(X_{\mathrm{abs}})\,G.
\]

Multiplying by Π^{1/2} and taking operator norms yields

\[
\boxed{\quad
S_X\le \operatorname{Var}(X_{\mathrm{abs}})
       \|\Pi^{1/2}G\Pi^{1/2}\|_{\mathrm{op}} .
\quad}
\tag{CR13}
\]

The left matrix has rank one, whose operator norm is exactly S_X. Taking a trace instead would give a much weaker dimension-dependent bound. This step uses the actual joint covariance, not an entrywise-to-Loewner inference.

## 4. Deleted linear records: a direct second-moment estimate

For deterministic real coefficients a_i, set R_D=Σ_{i∈D}a_iσ_i. Conditional on the mask, \(2|a_ia_j|\le a_i^2+a_j^2\), symmetry, CR1, and D⊂B imply

\[
E_\mu R_D^2
\le\sum_{i\in D}a_i^2
       \left(1+\sum_{\substack{j\in B\\j\ne i}}K_{ij}\right)
=\sum_i a_i^2\xi_i\mathbf1_{\{Y_i>q\}}(1+Y_i).
\tag{CR14}
\]

On Y_i>q, the centered variable is at least q−m_i. Thus

\[
\begin{aligned}
E_B[(1+Y_i)\mathbf1_{\{Y_i>q\}}]
&=(1+m_i)P(Y_i>q)
  +E[(Y_i-m_i)\mathbf1_{\{Y_i>q\}}]\\
&\le v_i\left[\frac{1+m_i}{(q-m_i)^2}
               +\frac1{q-m_i}\right]\\
&=\frac{(1+q)v_i}{(q-m_i)^2}.
\end{aligned}
\tag{CR15}
\]

The second term uses \(x\mathbf1_{\{x>d\}}\le x^2/d\) for d>0. Independence of ξ_i and Y_i therefore gives

\[
\boxed{\quad
E_BE_\mu R_D^2
\le(1+q)\sum_i a_i^2\pi_i
            \frac{v_i}{(q-m_i)^2}
\le\frac{(1+q)v}{\delta^2}\sum_i\pi_i a_i^2.
\quad}
\tag{CR16}
\]

The proof also gives the last bound with \(\sum_i\pi_i a_i^2\) replaced by \(A^2\sum_i\pi_i\) when the possibly mask-dependent coefficients merely satisfy |a_i|≤A. It does not assume the deleted indicators independent or require a moment of the maximum original covariance row.

## 5. Actual critical plane and the observation scale

Now use the prescribed zero-field unit-coupling nearest-neighbor critical free state on Z³. Write G_∞ for its two-point function, and G_H for correlations in any containing finite free outer box. Ferromagnetic monotonicity gives \(0\le G_H(x,y)\le G_\infty(x-y)\).

Fix nonzero nonnegative \(\rho\in C_c^\infty(\mathbb R^2)\). For every sufficiently large real N, define

\[
I_N=\{z\in\mathbb Z^2:\rho(z/N)>0\},\qquad
\rho_{N,z}=\rho(z/N),\qquad
K_{N,zw}=G_\infty((0,z-w)),
\]
\[
\lambda_N=\|\rho_N^{1/2}K_N\rho_N^{1/2}\|_{\mathrm{op}},
\qquad
\epsilon_N=\frac{\log(2+N)}{\lambda_N}.
\tag{CR17}
\]

The lower cutoff ensures that a positive patch of ρ meets the lattice. The normalization λ_N is computed from the infinite critical covariance on the finite observation window, and is common to all outer boxes H. It is not a fixed pure-power normalization.

The exact-model inputs are the three-dimensional infrared bound and the already proved all-scale susceptibility refinement

\[
G_\infty(x)\le C/(1+|x|_\infty),\qquad
\chi_R=\sum_{|x|_\infty\le R}G_\infty(x),\qquad
\frac{\chi_R}{R^{4/3}}\longrightarrow\infty .
\tag{CR18}
\]

The second input is the original unit's [susceptibility-growth-refinement.md at f245ef49](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md), Git blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b. It combines the critical reflected lower bound with the sliding infrared inequality, without a field limit or power-law premise. The growth statement is credited to that source, not claimed as a new result here.

For clarity the window argument, also used in peer SO11–SO13, is reproduced. Choose a square on which ρ≥ρ_*>0. For large real N it contains a lattice square Q of side ℓ with ℓ comparable to N. Put Y_Q=Σ_{z∈Q}σ_(0,z). The Rayleigh quotient gives

\[
\operatorname{Var}_\infty(Y_Q)\le
\lambda_N |Q|/\rho_* .
\tag{CR19}
\]

For any integer normal displacement t and tangential displacement u, translation invariance and Cauchy–Schwarz give

\[
\operatorname{Cov}_\infty(Y_Q,Y_{Q+(t,u)})
\le \operatorname{Var}_\infty(Y_Q).
\]

The left side equals \(\sum_r a_Q(r-u)G_\infty((t,r))\), where a_Q is the overlap count. For |r−u|_∞≤ℓ/2, \(a_Q(r-u)\ge c|Q|\), with harmless integer rounding. All summands are nonnegative. Covering any planar window of side O(N) with a fixed number of such translated smaller squares proves, uniformly in t and the window center,

\[
\sum_{r\text{ in that window}}G_\infty((t,r))
\le C_\rho\lambda_N .
\tag{CR20}
\]

In particular, summing t from −⌊N⌋ to ⌊N⌋ gives \(\chi_{\lfloor N\rfloor}\le C_\rho N\lambda_N\). A direct infrared Schur sum gives λ_N≤C_ρN. Hence

\[
\boxed{\quad
c_\rho\frac{\chi_{\lfloor N\rfloor}}N
\le\lambda_N\le C_\rho N,\qquad
\frac{\lambda_N}{N^{1/3}}\longrightarrow\infty,\qquad
\epsilon_N=o\!\left(\frac{\log(2+N)}{N^{1/3}}\right)\longrightarrow0 .
\quad}
\tag{CR21}
\]

All limits cover real N→∞. No regular-scale subsequence is selected. The direct window proof avoids assuming pointwise coordinate monotonicity beyond the actual inputs.

## 6. Unconditional critical application of row pruning

For fixed α>0, take any original independent mask satisfying

\[
0\le\pi_{N,z}\le\alpha\rho_{N,z}/\lambda_N .
\tag{CR22}
\]

Both \(\pi=s/(1+s)\) and \(\pi=1-e^{-s}\), with \(s=\alpha\rho_{N,z}/\lambda_N\), satisfy this condition. These two experiments are distinct; no formula for one is substituted for the other.

Use K_N from CR17 in the row rule CR2–CR3. CR20 and the planar infrared square sum give constants C_ρ,C'_ρ independent of α,N,H such that

\[
m\le C_\rho\alpha,\qquad
v\le C'_\rho\alpha
\frac{\log(2+N)}{\lambda_N}
=C'_\rho\alpha\epsilon_N .
\tag{CR23}
\]

Indeed the second sum is bounded by
\((\alpha\|\rho\|_\infty/\lambda_N)
\sum_{1\le |r|_\infty\le C_\rho N}C^2/(1+|r|_\infty)^2\);
the two-dimensional shell count is 8k. The diagonal is excluded.

There is also the exact covariance operator budget

\[
\|\Pi^{1/2}G_{H,I_N}\Pi^{1/2}\|_{\mathrm{op}}\le\alpha .
\tag{CR24}
\]

To verify it, first compare finite and infinite weighted operator norms using their nonnegative entries: for any vector u, the finite quadratic form is at most the infinite form at |u|. This proves a norm comparison, not a Loewner comparison. Then write Π^{1/2}=Dρ_N^{1/2}, with \(\|D\|\le\sqrt{\alpha/\lambda_N}\), and use the definition of λ_N.

Choose q=1/2 and α_0>0 so that C_ρα_0≤1/4. For every fixed 0<α≤α_0, every sufficiently large real N, and every finite outer box H containing I_N and a real finite spin-linear target X, CR7–CR13 imply

\[
\boxed{
\begin{gathered}
\text{every retained mask has influence rows and columns at most }1/2,\\
\text{all complete one-spin conditional probabilities lie in }[1/4,3/4],\\
E_BE_H|M_B-M_T|^2
\le C_\rho\alpha^2\epsilon_N\,\operatorname{Var}_H(X_{\mathrm{abs}}),\\
E_BE_HM_B^2\le\alpha\operatorname{Var}_H(X_{\mathrm{abs}}),\qquad
E_B\mathcal E_{\nu_{T,H}}(M_T,M_T)
\le\alpha\operatorname{Var}_H(X_{\mathrm{abs}}).
\end{gathered}}
\tag{CR25}
\]

The same mask rule controls every outer box, and its influence bound has no bad-mask exception. In contrast to the earlier geometric TR argument, no bulk/plane separation or power exponent is needed for CR25. The price is the covariance-adapted observation scale λ_N and the row-based rule; no geometric separation of the retained set is claimed.

For a nonzero nonnegative finitely supported source profile w_N, one may normalize X_N by its actual infinite-state standard deviation. Then \(\operatorname{Var}_H(X_N)\le1\) for every outer box, and the posterior loss in CR25 tends to zero along all real N. This is an actual variance normalization. It does not establish the fixed normalization cN^{-(3-\Delta)} required in the original problem.

## 7. All fixed record moments survive

Set j_N=√λ_N/N. Take deterministic record coefficients satisfying \(|a_{N,z}|\le A j_N\), uniformly in z,N,H, and let R_B=Σ_{z∈B}a_{N,z}σ_(0,z). The profile count \(\sum_z\rho_{N,z}\le C_\rho N^2\) gives

\[
\sum_z\pi_{N,z}a_{N,z}^2\le C_\rho A^2\alpha.
\]

The direct deleted-record inequality CR16 therefore gives

\[
\boxed{\quad E_BE_H|R_B-R_T|^2
\le C_{\rho,A}\alpha^2\epsilon_N\longrightarrow0.\quad}
\tag{CR26}
\]

Here R_T keeps the same coefficients a_{N,z}. In particular the original inclusion weights are not replaced by new inverse probabilities for the dependent retained mask.

Every fixed even moment of R_B is uniformly bounded. A short proof avoids any moment estimate for the maximum untrimmed row. Conditional on the spins, decompose

\[
R_B=\sum_z a_z\pi_z\sigma_z+
     \sum_z a_z(\xi_z-\pi_z)\sigma_z=:S+U.
\tag{CR27}
\]

The absolute coefficients of S are bounded by
\(A j_N(\alpha/\lambda_N)\rho_N\).
Using the weighted covariance norm at most λ_N gives

\[
E_H S_{\mathrm{abs}}^2
\le A^2j_N^2\frac{\alpha^2}{\lambda_N^2}
       \lambda_N\sum_z\rho_{N,z}
\le C_{\rho,A}\alpha^2 .
\]

The actual zero-field Ising Wick upper bound then gives uniformly bounded \(E_H|S|^{2k}\) for each fixed k.

Conditional on the spin configuration, the summands of U are independent and centered. Their summed variance is at most \(C_{\rho,A}\alpha\), and their maximum absolute value is at most \(A j_N\le C_{\rho,A}N^{-1/2}\), by CR21. Expanding a 2k-th moment, any index occurring exactly once contributes zero. For a block of multiplicity r≥2 its absolute moment is at most the block variance times \((A j_N)^{r-2}\). Summing the finitely many set partitions yields

\[
E_B[|U|^{2k}\mid\sigma]
\le C_k\sum_{\ell=1}^k
   (C_{\rho,A}\alpha)^\ell
   (A j_N)^{2k-2\ell}
\le C_{k,\rho,A,\alpha}.
\tag{CR28}
\]

Consequently
\(\sup_{N,H}E_BE_H|R_B|^{2k}<\infty\)
over sufficiently large N, at each fixed α.

The same bounds hold for the deleted record R_D. For each fixed mask, expand its even moment, take absolute coefficients, and use nonnegativity of every even Ising spin moment:

\[
E_H|R_D|^{2k}
\le A^{2k}E_H\left|j_N\sum_{z\in B}\sigma_z\right|^{2k}.
\tag{CR29}
\]

The right side has the uniform bound just proved. Interpolation with CR26 proves that R_B−R_T tends to zero in every finite L^r, uniformly in H. Fixed products follow by telescoping and Hölder. Joint target or body observables may be included whenever their required fixed moments are uniformly bounded; normalized nonnegative linear sources have those bounds by the same actual Wick estimate.

For the two masks displayed after CR22, the standard unbiased observation of the normalized signal has, after multiplying by α, coefficients

\[
a_{N,z}=\frac{\alpha}{N\sqrt{\lambda_N}}\,
           \frac{\rho_{N,z}h(z/N)}{\pi_{N,z}}
=j_N h(z/N)\frac{s_{N,z}}{\pi_{N,z}} .
\tag{CR30}
\]

On the support of ρ the last ratio equals 1+s for the rational mask, and s/(1−e^{-s}) for the exponential mask. It is uniformly bounded for fixed α and large N. Thus CR26–CR29 apply to any finite fixed list of these records and all fixed polynomial moments. Terms with ρ=0 are omitted.

## 8. Volume passage, source attribution, and remaining degree gap

At each fixed real N the observation set is finite. For a finite source, all its joint spin probabilities converge under free-box exhaustion. Finite energy at finite β_c keeps each finite pattern probability positive, so each conditional mean and each finite posterior norm has its ordinary outer limit. Since there are finitely many masks, averaging commutes with this fixed-N passage. The infinite-covariance mask rule is unchanged throughout. CR25–CR29 were already uniform in the outer box, so N→∞ may then follow through every real scale.

An absolutely summable nonnegative source can also be handled at a fixed N by first truncating it, using its L² convergence and conditional-expectation contraction. This does not authorize varying-degree, varying-intensity or infinite-plane limits without another estimate.

The finite normalized pin-removal input is original DSS and own TR1–TR9, frozen author blob 21baddce4f0f620eb4f27846fa2a6cbf25c699dc and complete review blob 507177f128f6a95d5426eff19ef321276e50e69d. The covariance window normalization and window argument are independently reconstructed from unit 3.3.4 [SO11–SO13 at 7836e751](https://github.com/TheorySwampland/ising-model/blob/7836e7516166b4fda2a4a293a7bea261830cfa1e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/sparse-observation-equivalence.md), blob ce911f807040958e116d17113ce1d529c4325006. The original all-scale χ refinement is the fixed source in CR18; none of these inherited results is re-entered as newly proved here.

The route to CR21 was noticed during parallel source comparison. Unit 2's independently checked all-scale directional logarithmic bound at b26971f2, [axial-logarithmic-growth.md](https://github.com/TheorySwampland/ising-model/blob/b26971f2a0304ebd52324a9b2f9514b03d0babca/research/critical-3d-ising-conformal-limit-2/msg/axial-logarithmic-growth.md), blob 0a0d1e4c64b273769ea159a0fe6bb0673b133044, already implies the weaker λ_N/(log N)²→∞ by the planar shell sum. The native-reflection investigator then identified the stronger earlier χ refinement. The concurrently prepared all-scale sparse/Gaussian comparison gives a separate use of this source bridge. The new proof here is the row-based retained set and its exact target and record budgets.

Nothing in CR25 identifies a heat-bath spectral cutoff with spin-polynomial degree. The finite cautions TP1–TP8 and TR28–TR29 rule out that identification, while leaving possible quantitative approximation theorems open. A small full-posterior deletion loss does not by itself control the loss of a complete fixed-degree optimum. The retained marginal can still contain information inaccessible to every fixed finite record list.

This theorem supplies an actual full-posterior reduction with vanishing error and a uniformly contracting retained marginal, at small fixed covariance-adapted intensity. It establishes neither a positive original fourth amplitude, a full posterior scaling limit, saturation as α→∞, the original fixed-power full law, nor special conformal covariance.


## Publication, concurrent source and byte record

The mathematical text above is the accepted v2 object, SHA256 6e788c770248f1b241dffccde882720d4b02c6911fed091da19cf2ea09f66248, Git blob 39ffec9b426bb299bf6cd22eb36d647a6d739ebd. Only the opening review status changed and this note was appended. The complete review gives the preserved v1 identity and its exact single repair: the probability statement CR8 explicitly limits additional pins to those **within T**. Hidden external pins retain DSS influence control but need not retain the same probability interval.

The finite source is now published as [TR](sparse-pin-trimming.md), with its [full review](review-sparse-pin-trimming.md); the separate [TP caution](trim-polynomial-caution.md) retains its finite fifth-degree target scope. Frozen input identities in §8 refer to the exact reviewed prepublication objects.

During the final review, unit 3.3.2 independently published [AL1–AL32 at 76bb137f](https://github.com/TheorySwampland/ising-model/blob/76bb137fbaa4b37527ad948e6eb10d8d02e0b08a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/all-scale-linear-observation.md), blob 102fe470303792220415117903743aed5a73e852. The root then read its complete 420-line main text and complete 170-line review; a separate investigator is reconstructing that source. AL combines the same inherited susceptibility and SO normalization and also proves a simultaneous weak-strength cubic comparison. The separately planned comparison mentioned in §8 was therefore redirected to source intake; it is not claimed as a new theorem here. CR's new mechanism is the covariance-row retained set and its full-posterior and record budgets. AL is not a proof dependency of CR1–CR30.

The strict susceptibility input retains original-unit authorship. Its exact remote bytes are 6,506 bytes, SHA256 2067e547a26e054abc41b6d012f55eefd3288b7fd3d45e988b224ecb6e41181b, blob 291f4e8547cb2201c2b0be9a8de993ea032d4d8b at f245ef496b4de1c8fba44871c6b1f1f2afa9163c. An older scratch transport copy had one extra terminal LF; removing that byte from a new root copy recovered the exact remote object. No peer or historical cache was edited, and no mathematical source difference occurred.
