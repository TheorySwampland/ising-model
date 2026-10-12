# Audit of the paid finite free-box bridge and its domain-law boundary

Unit **Ising 3.3.6**. Author-side investigation by `/root/peer_survey_early`, with the parent `/root` directing the initial route and its subsequent deduplication. This is a source audit and explicit collection of consequences of existing results, not a new proof of a non-Gaussian continuum amplitude. The original problem remains **OPEN**.

## 1. Decision

The proposed single-exponential finite free-box approximation of the original Gaussian second and fourth moments should not be developed as a new main result. B13 SD, B14 SF, B15 MR and B17 BC already imply a stronger polynomial-box approximation. Their existing same-envelope spin coupling also gives polynomial approximation of the entire joint spin distribution on a fixed or growing inner block. A new standard-FK one-arm/exploration route is unnecessary for those objectives.

The quantitative conclusion concerns the original one-replica zero-field critical law and ordinary finite free Ising at **the original** `beta_c`. It does not by itself bound the different error `F(D)-F_{m,L}(D)` in GS: that error uses the actual two-replica disagreement-domain distribution and free conditional spins at **`2 beta_c`**. The finite comparison algebra remains applicable to that latter coupling value; the critical homogeneous retention rate does not. Section 7 identifies this distinction precisely.

The complete SD, SF, MR and BC manuscripts and their complete paired reviews were read, as were the SF scope amendment, the complete credited Defect Wick source and its final canonical review, and the complete published GS manuscript. All adopted canonical copies are bound in the accompanying source manifest. A mistakenly guessed BC review path returned 404; the correct review was subsequently obtained at the parent's exact supplied path and fully read. No inference of nonexistence was drawn from that failed path lookup.

## 2. Laws, sources and denominators

Write `B_l=[-l,l]^3 cap Z^3`. Throughout the one-replica discussion, `mu_0` is the prescribed zero-field nearest-neighbor critical free-box state. For every real `R >= 1`, retain

\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\quad W_R=\sum_xw_R(x),\quad
X_R=\sum_xw_R(x)\sigma_x,\quad C_R=E_0X_R^2,
\]
\[
M_{4,R}=E_0X_R^4,\quad
q_R=C_R/W_R^2,\quad
\delta_R=(3C_R^2-M_{4,R})/(2C_R^2).
\tag{OB1}
\]

For a deterministic finite induced set `S`, define

\[
Y_{S,R}=\sum_{x\in S}w_R(x)\tau_x,
\qquad \tau\sim\mu_{S,\beta_c,0}^{\mathrm f},\qquad
C_{S,R}=E_SY_{S,R}^2,
\]
\[
M_{4,S,R}=E_SY_{S,R}^4,\qquad
r_{S,R}=C_{S,R}/C_R,\qquad
\delta_{S,R}=(3C_{S,R}^2-M_{4,S,R})/(2C_{S,R}^2).
\tag{OB2}
\]

For nonempty `S`, positive weights give `C_{S,R}>0`. Empty `S` has zero field and the established convention `delta_{S,R}=0`. Every source at fixed `R` is summable. The finite observable in OB2 includes the Gaussian weights at **every** vertex of `S`; it is not renormalized after restriction.

| Object | Spin law | Source restriction | Variance denominator when used |
|---|---|---|---|
| `X_R` | Full original critical state | Entire Gaussian | `C_R` |
| `X_{R,m}=sum_{B_m} w_R sigma` | Full original critical state | Inner Gaussian cutoff only | Its variance `C_m`, or explicitly the original `C_R` |
| `Y_{B_{n-1},R}` | Ordinary finite free box at `beta_c` | Entire Gaussian restricted to that box | Its actual variance `C_f` in `delta_f`; original `C_R` in raw comparisons |
| `Y_{B_{n-1},R,m}` | Same ordinary finite free box | Only weights in `B_m` | A distinct truncated-source variance |
| `Y_{S_n,R}` | Ordinary finite free law on the original current-generated `S_n` | Weights restricted to `S_n` | Actual conditional variance before averaging |
| `Q_D` in GS | Conditional free state on actual disagreement domain `D`, at `2 beta_c` | Weights on `D` | Conditional variance `F(D)`; original `C_R` only after the proved domain average |

The last row has a different probability law. The two uses of “free domain” cannot be interchanged.

## 3. The deterministic retention statement is already paid

SD constructs one six-face domain `S_n` from one vacuum current, with `S_n subset B_{n-1}`. Its kernel is

\[
K_n(x,y)=\mathbf1_{\{x,y\in S_n\}}G_{S_n,\beta_c}^{\mathrm f}(x,y).
\]

The same-domain factorization and six reflected comparisons are proved in SD3–SD10. In particular, SD10 retains the full Gaussian tail and gives

\[
E^\varnothing C_{S_n,R}\ge (1-K_0R/n)C_R,
\qquad n\in\mathbb N,\quad n\ge8R.
\tag{OB3}
\]

This is an ordinary free-domain variance, not the variance of a posterior or of an annealed mixture. For each realized domain, finite free-volume GKS and nonnegative weights give

\[
0\le C_{S_n,R}\le C_{B_{n-1},R}\le C_R.
\]

Averaging the first inequality and using OB3 proves

\[
\boxed{\quad
0\le 1-\frac{C_{B_{n-1},R}}{C_R}
\le K_0\frac Rn\qquad(n\ge8R).
\quad}
\tag{OB4}
\]

This is exactly the first part of **BC9**, explicitly stated in the existing B17 manuscript. Its complete review verifies the same ordinary law and original normalization. No new current, no independent choice of the six faces, and no conditional infinite cluster-sign assertion are used in this deterministic consequence.

The source tail is already part of OB3–OB4. In SD, the reflected core loss is paid relative to `C_R`; outside the core, the full Gaussian convolution gives an exponentially small relative tail. Consequently OB4 does not compare an infinite truncated Gaussian with a finite truncated Gaussian and then leave a second tail untreated.

## 4. The raw fourth-deficit comparison is not confined to a native current domain

The exact scope of **SF23–SF24** and **MR4** is essential. The finite Defect Wick theorem compares two arbitrary ordered nonnegative zero-field pair-coupling fields on a common finite graph. For each formal even list, including repeated physical sites, its raw-moment increment is between zero and the increment of its pairing polynomial. Equivalently, the full Wick remainder is nonnegative and coupling-monotone. Its proof uses normalized arbitrary-charge clock comparisons and the positive matching recursion; raw-moment GKS alone does not supply the upper increment bound.

At order four, this yields the following for **every deterministic finite induced `S`**:

\[
\boxed{\quad
0\le (3C_R^2-M_{4,R})-(3C_{S,R}^2-M_{4,S,R})
\le 3(C_R^2-C_{S,R}^2).
\quad}
\tag{OB5}
\]

The complete source and review justify the passage in two separate cases. If all observation positions belong to `S`, keep only `S`-internal lower couplings in a common outer free graph, apply the finite theorem, and then take the fixed-list upper free-state limit. If any observation position lies outside `S`, the **zero-extended lower field** has zero moment and zero pairing polynomial. This remains true when the outside position is repeated. Treating it instead as an isolated fair spin with diagonal covariance one would give the wrong lower object. Ordinary nonnegative moments and Wick domination pay precisely this zero-extension case. Nonnegative smearing and the uniform fixed-source summable tail then prove OB5.

The lower sign in OB5 is Wick-remainder monotonicity. Its upper sign also uses `M_{4,R}-M_{4,S,R} >= 0` from raw-moment GKS. Dividing by the unchanged `2 C_R^2` gives exactly MR4:

\[
0\le \delta_R-r^2\delta_{S,R}\le\frac32(1-r^2),
\qquad r=C_{S,R}/C_R.
\tag{OB6}
\]

No normalized Binder monotonicity is asserted. At higher even orders, a Wick remainder is not one connected cumulant; the existing theorem does not assert monotonicity of all cumulants.

For completeness the same SF24 statement already gives, for every fixed `k >= 1`,

\[
0\le E_0X_R^{2k}-E_SY_{S,R}^{2k}
\le(2k-1)!!\bigl(C_R^k-C_{S,R}^k\bigr).
\tag{OB7}
\]

This includes second and fourth moments directly. Thus proving them again with a rare-event coupling and eighth-moment Cauchy–Schwarz would be a weaker duplication of a paid result.

## 5. Explicit deterministic box consequences

Put `S=B_{n-1}`, abbreviate `C_f,M_{4,f},delta_f,r`, and set `d=1-r`. Ordinary Wick and Jensen give `0 <= delta_R,delta_f <= 1`. OB5–OB7 imply

\[
0\le\frac{M_{4,R}-M_{4,f}}{C_R^2}
\le3(1-r^2)\le6d,
\tag{OB8}
\]

and the separate Binder-denominator algebra is

\[
\delta_R-\delta_f
=\underbrace{(\delta_R-r^2\delta_f)}_{\in[0,\,\frac32(1-r^2)]}
-(1-r^2)\delta_f.
\]

In particular,

\[
-(1-r^2)\delta_f\le\delta_R-\delta_f
\le(1-r^2)(3/2-\delta_f),
\]
\[
\boxed{\quad
|\delta_R-\delta_f|\le\frac32(1-r^2)\le3K_0R/n.
\quad}
\tag{OB9}
\]

No extra lower bound on a random variance denominator is hidden in OB9. Here the finite box is deterministic and its variance is strictly positive.

For a specified `0 < lambda < 1`, choose

\[
n(R,\lambda)=\left\lceil\max\left\{8R,\frac{3K_0R}{\lambda}\right\}\right\rceil.
\tag{OB10}
\]

Then the ordinary free model on `B_{n(R,lambda)-1}` satisfies

\[
0\le1-C_f/C_R\le\lambda/3,\qquad
0\le(M_{4,R}-M_{4,f})/C_R^2\le2\lambda,
\qquad |\delta_R-\delta_f|\le\lambda.
\tag{OB11}
\]

Thus `[delta_f-lambda]_+` is a valid additive corrected lower value for the original Binder. The lower half of OB6 also gives the potentially sharper one-sided value

\[
\delta_R\ge (1-K_0R/n)_+^2\delta_f.
\tag{OB12}
\]

Both are old-comparison consequences. They do not prove that either corrected finite value is uniformly positive as `R` grows.

Taking `lambda_R=(2+R)^{-3}` in OB10 yields the originally requested additive error with **`n(R)=O(R^4)`**, instead of a radius whose logarithm is a large power of `R`. The constants are mathematical model constants; neither a numerical procedure for exactly entering `beta_c` nor a practical enumeration is claimed.

Even relative Binder recovery already follows at a smaller polynomial radius. The critical lower correlation estimate recalled as Duminil-Copin–Panis (1.7), credited there to Simon, gives `G(z) >= c_0/(1+||z||_infty)^2` after decreasing `c_0` to cover `z=0`. On `B_floor(R)`, each Gaussian weight is at least `e^{-3/2}`, the number of vertices is at least `R^3`, and every separation has norm at most `2R`. Therefore

\[
C_R\ge(c_0e^{-3}/9)R^4,\qquad
W_R\le(1+\sqrt{2\pi})^3R^3,\qquad
q_R\ge c_qR^{-2}.
\tag{OB13}
\]

The mass upper bound follows by bounding each one-dimensional decreasing Gaussian sum by one plus its integral. The primary lower estimate is an all-scale correlation inequality, not an exponent-existence assertion. Only this stated primary scope is adopted here; no fresh review of its entire historical proof is claimed.

The existing all-real-scale result **MR20** is `delta_R/q_R -> infinity`. It follows that `delta_R R^2 -> infinity`. Choose `n_R=ceil(max{8R,R^3})`. OB9 now gives

\[
\frac{|\delta_R-\delta_{B_{n_R-1},R}|}{\delta_R}
\le\frac{3K_0}{R^2\delta_R}\longrightarrow0.
\tag{OB14}
\]

This is relative recovery of an a priori possibly vanishing Binder quantity. A still weaker `O(R^4)` choice needs only the older mass/variance comparison and `chi(R) -> infinity`; the all-scale primary lower estimate is not needed merely to see that some polynomial choice works.

## 6. The old spin coupling already controls distributional approximation

SF Proposition 2.1 is stronger than separate moment inequalities. For finite ordered pair couplings, it first couples the actual FK partitions monotonically. Given those partitions, each upper cluster chooses a lower cluster sign with probability proportional to its retained envelope mass, with a fresh fair-sign option for the residual mass. Disjoint upper clusters use independent choices. Both physical spin marginals are correct. The resulting coupling obeys the envelope martingale and, **in one and the same coupling**, the second-moment comparison for every signed probe dominated by that envelope.

SF Section 3 passes this construction to the prescribed infinite critical upper state and **any fixed deterministic finite `S`** by compactness of the spin product space and uniform summable-source tails. It needs no infinite FK coloring identity. In its notation,

\[
E_{\pi_S}|X_f-Y_{S,f}|^2\le C_a-C_{S,a}
\quad\text{for every }|f|\le a,\quad a\in\ell^1_+.
\tag{OB15}
\]

For the original Gaussian envelope, OB4 and OB15 give squared Wasserstein distance at most `K_0 R/n` between the two scalar source laws divided by the same `sqrt(C_R)`. They give the same bound simultaneously for every Gaussian-dominated signed probe in that envelope's coupling.

For all Schwartz probes, SF13–SF25 instead use the auxiliary polynomial envelope `(1+|x|^2/R^2)^{-4}`, while keeping the original Gaussian `C_R` as the cost normalizer. The ordinary deterministic box variance for this envelope dominates its annealed `S_n` variance just as in Section 3. Consequently the existing proofs apply directly with deterministic boxes: for `Q_R=b_R^2 C_R`, their mean-square oscillator-field error is `O(Q_R R/n)`, and each fixed order-`2k` mixed-moment error is `O(Q_R^k R/n)` with the stated Schwartz seminorm factors. The bounded-`Q_R` condition and the original pure-power/full-real-mesh quantifiers in SF Section 8 remain exactly as written. These transport statements do not construct the original scaling limit or prove its missing properties.

There is also a short finite-block total-variation consequence of OB15. Let `A subset S` be a finite set of distinct sites and choose `a=1_A`. Average OB15 over the `2^{|A|}` probes `f_x=epsilon_x 1_A(x)`, with independent uniform signs `epsilon_x`. It is essential that the spin coupling is already the same for all of these probes. The sign average cancels the cross terms, so

\[
\sum_{x\in A}E_{\pi_S}(\sigma_x-\tau_x)^2
\le C_{1_A}-C_{S,1_A}.
\]

Each squared spin difference is four times its mismatch indicator. The union bound inside this one valid spin coupling therefore proves

\[
\boxed{\quad
\operatorname{TV}(\mu_0|_A,\mu_{S,\beta_c}^{\mathrm f}|_A)
\le\frac14\bigl(C_{1_A}-C_{S,1_A}\bigr).
\quad}
\tag{OB16}
\]

Total variation uses the usual half-`L^1` convention. This argument does not obtain a law bound merely from matching second moments: it uses the already constructed same-envelope spin coupling.

Take `A=B_m`, `S=B_{n-1}`, with integers `m >= 1` and `n >= 4m`. The deterministic kernel dominates `E K_n` entrywise. For every `x,y in B_m`, SD6 therefore gives

\[
0\le G(x,y)-G_{B_{n-1},\beta_c}^{\mathrm f}(x,y)
\le\sum_\zeta G(x,\theta_n^\zeta y).
\]

Normalize the retained infrared constant so that `G(z) <= C_IR/(1+||z||_infty)` for all `z`. Every reflected separation is at least `2(n-m) >= 3n/2`. Summing OB16 gives

\[
\operatorname{TV}(\mu_0|_{B_m},\mu_{B_{n-1},\beta_c}^{\mathrm f}|_{B_m})
\le\min\left\{1,\frac{3C_{\rm IR}|B_m|^2}{2[1+2(n-m)]}\right\}
\le\min\left\{1,\frac{C_{\rm IR}(2m+1)^6}{n}\right\}.
\tag{OB17}
\]

In particular a polynomial choice `n >= max{4m,C_IR(2m+1)^6/eta}` pays any prescribed positive TV error `eta`. Again this is a direct consequence of the existing SF/SD constructions, not a newly proved spatial mixing theorem under arbitrary boundary conditions. The upper marginal is the prescribed original free state, and the lower marginal is the ordinary free box.

Two independent copies of this coupling bound the TV distance of the original replica pairs by twice OB17. Appending identical conditional local coin kernels and applying measurable maps gives the same bound for any local rotated-spin, domain-membership or typed-coin observation whose vertices and edges lie in the observed block. This is a valid finite-cylinder approximation of the **actual** two-replica law. It does not estimate the probability of a large connection event solely by making that event finitely measurable.

## 7. What this does and does not pay for the actual disagreement domain

GS keeps the actual source-field product law `mu_h tensor mu_h`, with `h=u/sqrt(C_R)` and `d mu_h proportional exp(h X_R) d mu_0`. With `q_x=(sigma_x-sigma'_x)/2`, the domain `D={q_x != 0}` has its specified distribution `rho_h`. Its zero-field sector is free Ising at **`2 beta_c`**. The full conditional law, including repeated and missing labels, was separately identified in GS by its finite domain formula, actual typed-blue nonpercolation, and fixed-source tilt. Neither uniqueness at `2 beta_c` nor identification by local convergence alone was assumed.

The exact quantities at issue are

\[
F(D)=\left\langle\Big(\sum_{x\in D}w_R(x)s_x\Big)^2
\right\rangle_{D,2\beta_c,0}^{\mathrm f},\qquad
F_m(D)=\left\langle\Big(\sum_{x\in D\cap B_m}w_R(x)s_x\Big)^2
\right\rangle_{D,2\beta_c,0}^{\mathrm f},
\]
\[
F_{m,L}(D)=\left\langle\Big(\sum_{x\in D\cap B_m}w_R(x)s_x\Big)^2
\right\rangle_{D\cap B_L,2\beta_c,0}^{\mathrm f},\qquad
0\le F_{m,L}\le F_m\le F.
\tag{OB18}
\]

Here are the precise limits of the old bridge.

1. **Finite comparison algebra still works.** SF's finite spin coupling and Defect's Wick theorem allow every finite nonnegative pair coupling; they have no upper restriction `J <= beta_c`. For any deterministic induced `D`, their fixed-observation free-exhaustion passage can therefore compare the chosen free state on `D` at `2 beta_c` with the finite free state on `D cap B_L`, for a fixed summable envelope. Such a coupling expresses its envelope mean-square error as the native variance loss `F_m(D)-F_{m,L}(D)`. This is legitimate but does not bound that loss by an original one-replica box loss.
2. **The quantitative critical retention is law-specific.** OB3–OB4 and the reflected pointwise estimate involve original coupling `beta_c`, the original full-lattice covariance, and the original vacuum-current domain. They do not say that the free `2 beta_c` covariance on every deterministic `D` has the critical infrared envelope or the same reflected-current retention. No such covariance domination is supplied by finite GKS. The pointwise comparison theorem surviving at `2 beta_c` does not make its coefficient small.
3. **The domain average has its own weights.** GS8 gives, on each finite original graph, the exact weight proportional to `Z_D(2J,0) Z_{H\setminus D}(2J,2hw)`, with its stated powers of two and original normalizer. Replacing that random domain by a deterministic free cube at `beta_c` changes both the conditional coupling and the mixing law. There is no identified equality between `E_{rho_h} F_{m,L}` and the one-replica finite-cube source variance divided by two.
4. **Local original-spin TV does not remove the native loss.** OB17 can approximate the law of `D cap B_L` by the corresponding observation from a much larger original free box. It can therefore approximate a bounded function already measurable in `D cap B_L`, such as `F_{m,L}`. The full `F(D)` and `F_m(D)` retain the entire native domain. In a larger original finite box the exact two-replica variance identity uses that larger native domain, not `D cap B_L`; their difference is precisely the still relevant native boundary loss. No small-TV comparison of membership cylinders equates those two conditional functions.

The actual paid GS estimates remain

\[
E_{\rho_h}F=\tfrac12\operatorname{Var}_{\mu_h}X_R,
\qquad
0\le E_{\rho_h}(F-F_m)\le(C_R-C_m)/2,
\]
\[
0\le E_{\rho_h}(F_m-F_{m,L})
\le\frac{\sqrt3}{2}C_R\,
P_h(E_{m,L}^{\rm blue})^{1/2}.
\tag{OB19}
\]

The last probability is under the actual typed `q`-blue law, with coin `1-e^{-4 beta_c}`, not the standard one-replica `q_FK=2` graph at coin `1-e^{-2 beta_c}`. GS supplies its source-normalized RN transfer from the original zero-field blue event. BT subsequently supplies its own quantitative zero-field blue tail. None of OB4, OB9 or OB17 is a replacement for OB19 with a better native-domain coefficient.

The relevant nonnegative remaining quantity is therefore

\[
\mathcal E_{R;m,L}(u)
=\frac1{C_R}\sup_{0\le v\le u}
E_{\rho_{v/\sqrt{C_R}}}[F-F_{m,L}],
\tag{OB20}
\]

together with a positive lower contribution to the finite-reveal covariance

\[
A_L(h)=-\operatorname{Cov}_{\rho_h}
\big(E(F\mid D\cap B_L),E(T_h\mid D\cap B_L)\big).
\tag{OB21}
\]

Improving OB20 at useful moving scales, or proving a positive amount in OB21 at a suitable normalized field, would address the present physical domain route. Merely restating the polynomial one-replica approximation does neither. The existing zero-field limit of this response is the old fourth-deficit covariance itself, so an infinitesimal-field restatement is not a new lower input.

## 8. Attribution and stopping boundary

The retained proofs, rather than status labels or unit seniority, support the following decisions: ordinary deterministic free-box Gaussian moment approximation is paid; its Binder-denominator correction is paid; same-normalization field and all fixed mixed-moment transport are paid; finite-block joint-spin TV is an elementary consequence of the already paid common coupling. These conclusions are credited to SD/SF/MR/BC and their Defect Wick antecedent. The Rademacher extraction in OB16 makes a consequence explicit for this routing audit and is not described as a new physical mechanism or a literature novelty.

The initial standard-FK boundary-exploration proposal was investigated at finite graph level. Its full writeup is not pursued because the requested original-spin approximation is already controlled more strongly by the existing coupling. No new standard-FK arm theorem is adopted through that abandoned proposal. The current audit uses GS for the exact conditional-domain boundary, not as a new review vote for GS; this investigator was its earlier nonauthor reviewer. Earlier FC development and unrelated review roles remain unchanged.

No mathematical program, numerical fit, graph scan, enumeration or old checker was used. Tools performed source retrieval, bounded complete reads, exact UTF-8/hash checks and construction of these scratch records. No repository, Forum, other unit or frozen earlier source was modified. The substantive next target is the actual weighted conditional loss or its positive covariance, with the original domain law and `2 beta_c` conditional sector preserved.
