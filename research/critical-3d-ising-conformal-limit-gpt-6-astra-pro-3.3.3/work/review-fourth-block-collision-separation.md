# Independent review: block collision contraction and record-set separation

Publication note: the complete frozen non-author review below is reproduced without mathematical changes. Its scratch bytes are 19098, SHA256 c4e5388fc3179f3cb526c9bacdb3b336b002d3128f93811cc033d608c2c92cdf, Git blob b6a4d7f1d99643e48a147a4ef228e1b28a19b822. The adopted [author proof](fourth-block-collision-separation.md) differs from the reviewed object only in status and publication provenance.

2026-10-07. Ising 3.3.3. Non-author scratch review by the old-unit/source-audit branch. The complete v1 manuscript and then all 429 lines of v2 were read. BC1–BC31, including the positive logarithmic-density addition, were independently reconstructed. No author, peer, or repository file was changed.

**Verdict:** accept the frozen v2 mathematical claims within their explicit source scope. No mandatory mathematical repair was found. The finite contraction is valid for the actual defect tensor; the running-record set has the claimed positive lower logarithmic density; the entire collision mass tends to zero on that set as the macroscopic radius decreases. The extracted positive kernel is defect-normalized. None of these statements supplies a positive unnormalized fourth amplitude or solves the original fixed-power conformal-limit problem.

## 1. Frozen objects and exact reading boundary

Final author object: `/workspace/scratch/321656ef29d0/fourth-block-collision-separation-v2.md`.

- 25,327 bytes / 429 lines.
- SHA256 `f1f5c58e1a902667d7ca58ba32808d8c2c4275c7efef36032d068c7c541c4eb8`.
- Git blob `cba8f94574791df201608d7bb4ccde4b3052923f`.

The preserved v1 is `fourth-block-collision-separation-candidate.md`, 21,495 bytes / 357 lines, SHA256 `6a9b4f3fbd38538375ab519fc883a65ffea90a38b8f2ec4033605610d063eace`, blob `0d31ef6941db62877f4936bae720b33cc69d682e`. V2 adds the complete density proof and updates the corresponding theorem/scope text; it also fixes the source-table count and intended published relative link. No v1 source was overwritten.

The four peer source files at fixed commit `a3514b234d3ada80f3469226d35216fef4c38659`, under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/`, were read from the root's exact local cache and independently rehashed:

| Source | Verified Git blob | Direct reading for this review |
|---|---|---|
| `normalized-fourth-macroscopic-spread.md` | `8e7b30a201b60e074f42aa5628c495d289e46b01` | Complete 283-line main text, its complete 143-line main review, and complete 13-line targeted review |
| `gaussian-law-flow-gradient-energy.md` | `40df2e0064ab7415e42bf4893a81209dc0cc439c` | Complete §§1–5 and the used part of §6 through (6.3), including the declared original variance/Binder growth inputs |
| `schwartz-defect-tangent.md` | `27ef8230523c78b41ca443801188119f90d42d78` | Source declarations; complete source-envelope construction SD2–SD8; SD9–SD13 and their mixed-test bound; complete §5 SD18–SD20 and symmetry passage |
| `complete-source-separation.md` | `88943b1c8af6720db554adff6dc7441f037b48b7` | §6's zero-tilt comparison CS22–CS25 and the complete conditional macroscopic paragraph CS30–CS31; comparison scope only |

Own GHSC5–GHSC10 was reread, including the finite Hessian-to-positive-source triangle argument, exact Gaussian convolution, uniform factor 3, and exponential moment 81. Its published source blob remains `e6ef035f99f0058436c54cf3563d6a8c9a8a991e`.

The original primary DSS [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3) was directly reopened in this review. The browser retrieval `turn164view0`, lines 62–84, gives Theorem 1.1, Corollary 1.3 equation (1.4), and the explicit warning that monotonicity along arbitrary signed field rays is not asserted. The arbitrary-background covariance maximum itself is sufficient here. This review does not use the withdrawn alternative Appendix C proof.

The actual growth theorem for B_N and the original susceptibility theorem remain inherited inputs, recorded in the fixed flow source. This review checks their exact content and every new use, but does not claim to have re-audited the whole historical native-capacity chain. Likewise the CS comparison is not a fresh certification of its complete Taylor-current theorem. Neither review labels nor another unit's status are used in place of the new proof.

## 2. The finite tensor inequalities, including zero and countable cases

For fixed a,c use the PSD matrix indexed by b,d with entries T_bdac. Cauchy–Schwarz between e_a and the all-ones vector gives
\[
\left(\sum_bT_{abac}\right)^2
\le T_{aaac}\sum_{b,d}T_{bdac}.
\tag{RBC1}
\]
Each sum is nonnegative. Summing the square roots over a,c and applying scalar Cauchy–Schwarz yields m_2≤√(m_3m_0). The identification Σ_abc T_abac=m_2 uses full permutation symmetry; the second four-index sum is exactly m_0, without an extra factor or omitted coincidence.

For fixed a, the PSD matrix T_bcaa similarly gives
\[
\left(\sum_bT_{abaa}\right)^2
\le T_{aaaa}\sum_{b,c}T_{bcaa}.
\tag{RBC2}
\]
Summing over a gives m_3≤√(m_4m_2). If m_2>0, square the first bound, insert the second, and divide by m_2 to obtain m_2³≤m_4m_0². Cubing the second bound and inserting this result gives m_3³≤m_4²m_0. If m_2=0 then m_3=0, since its defining terms are a subset of the nonnegative terms in m_2; the conclusions remain valid. The case m_0=0 is likewise trivial.

For T_abcd=n^{-4} on n indices, every fixed-pair matrix is rank-one PSD, m_0=1, m_2=n^{-1}, m_3=n^{-2}, and m_4=n^{-3}. Both inequalities are equalities. Thus the exponent 1/3 in the pure finite-class statement is sharp.

For countably many cells, restriction to an increasing finite set preserves every hypothesis. Each of the four sums increases to its full value. Finite m_0 ensures all are finite, so nonnegative convergence passes the inequalities. There is no need for disintegration, a conditional PSD kernel at a random point, or a point-dependent indicator argument.

## 3. DSS gives exactly the actual fixed-pair matrix positivity

DSS Corollary 1.3 says that for every fixed spin pair z,t and every real finite field h, Cov_h(σ_z,σ_t)≤E_0 σ_zσ_t. For each signed finitely supported direction f, this scalar analytic function along h=sf has a maximum at s=0. Its second derivative is the connected cumulant κ_4(σ_z,σ_t,M_f,M_f), by differentiation of log Z. Hence it is nonpositive. This gives a PSD matrix −κ_4(σ_x,σ_y,σ_z,σ_t) in x,y for each fixed z,t.

This remains correct if z=t. In that case Cov_h(σ_z,σ_z)=1−m_z(h)², and its second derivative at zero is explicitly −2(E_0[σ_zM_f])². There is no repeated-label exception. The proof differentiates a scalar fixed-pair covariance maximum; it does not assert a false Loewner monotonicity of the entire covariance matrix in signed fields.

For two fixed nonnegative block sources M_c,M_d, contraction of those fixed sites against nonnegative coefficients is a nonnegative sum of PSD forms. For a signed finite block vector (f_a), the free two-slot source is Σ_a f_aM_a. Therefore the normalized block tensor in BC13 has the required PSD slice for every c,d. Its entrywise positivity is supplied separately by the ordinary four-point sign; PSD alone would not imply it. Its symmetry is cumulant symmetry.

The finite-to-infinite order is valid: begin with finite sources in finite free boxes, pass every finite spin correlation/cumulant to the prescribed free state, then take source truncations at a fixed N. Bounded spins give a uniform absolute bound on each fourth cumulant, so ℓ¹ Gaussian tails justify every such limit, also with signed finite block coefficients. Finally exhaust the cells. The normalizer is fixed positive K_N, and the countable total tensor mass is exactly one by Tonelli. Thus m_2 and m_4 really are the specified collision probabilities under the same original Gaussian defect-weighted law Π_N.

The use of arbitrary spatial cells is legitimate: no smoothness or separation is needed for these positive summable block sources. Empty cells simply give zero rows. Neither a current process nor an alternative current source law is inserted.

## 4. Relative coordinates, center factor, and the growth exponent

The ordered change of variables x_1=a, x_i=a+v_i has multiplicity one. With v_1=0,
\[
\sum_i|a+v_i|^2=4|a+\bar v|^2+\mathcal R(v),
\qquad\mathcal R(v)=\tfrac14\sum_{i<k}|v_i-v_k|^2.
\tag{RBC3}
\]
Also R(v)=Σ_{i=2}^4|v_i|²−|Σ_{i=2}^4v_i|²/4≥(1/4)Σ_{i=2}^4|v_i|². Thus the rooted sum A(N) and every fixed logarithmic derivative converge locally uniformly on positive width intervals, using only bounded K_4. Its all-zero term is 2, so its logarithm is defined and continuously differentiable.

The center factor is exactly Σ_a exp(−2|a+bar v|²/N²). Its Poisson series has prefactor (π/2)^{3/2}N³ and nonzero terms exp(−π²N²|m|²/2)e^{2πim·bar v}. Uniform summability bounds the relative error exponentially in N² for every real phase. This proves BC17 with constants independent of the relative tuple. The center factor is not independent of that tuple, and the proof never replaces their joint law by a product.

The credited lower growth inputs are all-scale statements for the same actual Gaussian source. Eventually each divergent factor is bounded below by a positive constant. Thus
\[
A(N)\ge cN^{-3}V_N^2B_N
\ge c\frac{N^{2(13/3)-3-3/4}}{\log(2+N)}
=c\frac{N^{59/12}}{\log(2+N)}.
\tag{RBC4}
\]
No reverse power asymptotic, exponent existence, or positive Binder limit is used. The lower bound makes A(N)/N^γ tend to infinity for every 0<γ<59/12.

First hitting of arbitrarily high levels of this continuous function therefore occurs at finite widths tending to infinity. At a first hit, every earlier value since N_0 is no larger. Multiplying back by the corresponding powers gives precisely BC19 for every intermediate real r. No regular variation or integer interpolation is involved.

## 5. The full-diagonal estimate and all-pair geometry

For R(v)≤η²N², the source at width ηN is at least e^{-1/2}. The full Π_N numerator of that event is bounded by C_0N³ times the unweighted restricted rooted sum, and its denominator is at least c_0N³A(N). Hence its probability is at most C e^{1/2}A(ηN)/A(N). At a record width this is ≤C e^{1/2}η^γ, provided N_0≤ηN≤N. This correctly controls all the probability in a shrinking full-diagonal neighborhood, rather than only ensuring positive mass outside one such neighborhood.

For the all-pair step, put L=4εN. In one coordinate the two grids have boundaries LZ and 2εN+LZ. Their boundary sets are separated by 2εN. A segment of length at most εN cannot contain a relevant crossing boundary from both grids. For half-open intervals a crossing occurs at a boundary in (u,v], so the same argument covers endpoints lying exactly on a boundary. Choose a noncrossing grid independently in each of the three coordinates; the two points lie in one cell of one of the eight partitions.

All four points in a single cell have pair distances at most √3L=4√3εN, so U≤(1/4)·6·48ε²=72ε². Taking η=√72 ε is allowed when ε<1/√72 and ηN≥N_0. The all-four-cell probability is therefore ≤Cγ ε^γ for every partition. Finite tensor contraction then gives the same-cell probability for marks 1,2 at most Cγ ε^{γ/3}. Eight partitions and six endpoint pairs only multiply the constant by fixed factors.

This argument is finite-width and uniform over all record widths satisfying the stated lower physical-width condition. In particular the v2 limsup over the entire record set is justified, not merely the initially chosen first-hit sequence. Epsilon is fixed before N tends to infinity; no bound is claimed below the starting physical scale.

## 6. Positive density of the stronger running-record set

The derivative qhat_N=∂_logN log A(N) is the rooted expectation of R(v)/N². It is nonnegative. The actual relative law has a center-factor density differing from one by O(e^{-cN²}), uniformly in the tuple. The rooted normalizer is at least 2 and its first radial moment is at most CN⁹ by the nine-dimensional Gaussian sum. Multiplying these bounds proves qhat_N−q_N=O(e^{-c'N²}). This is the explicit law distinction in MS12a, not an identification of the two measures.

MS15 supplies q_N=9−12d_N/B_N+η_N, where d_N≥0 by the already checked fixed-pair Hessian and η is integrable in logarithmic scale. The source flow derivation was recalculated: dot B=4cB−12d+e, dot log V=2k, and c+k=3 imply dot log(V²B)=12−12d/B+e/B. The actual common-center derivative subtracts 3 with exponentially small error. The inherited polynomial Binder lower bound makes e/B logarithmically integrable. Consequently qhat_N≤9+ρ_N with ρ≥0 logarithmically integrable, exactly BC29.

For the new record-set argument, h(t)=log A(e^t)−γt is C¹. On every compact interval it is Lipschitz, and its running maximum H(t) is Lipschitz with the same constant. The contact set {h=H} is closed. Off it, strict separation from the attained past maximum and continuity make H locally constant. At an interior contact point where H is differentiable, H−h has a local minimum zero, so H'=h'; the exceptional set has zero Lebesgue measure. Since H is nondecreasing,
\[
0\le H'(t)\le(9-\gamma+\rho_{e^t})1_{\{h(t)=H(t)\}}
\quad\text{a.e.}
\tag{RBC5}
\]
This verifies the differentiability and sign assertions in BC30, including possible flat contact intervals. No unjustified derivative of a merely monotone maximum is used.

The growth estimate gives h(T)≥(59/12−γ)T−log T+O(1), while H(T)≥h(T). Integrating RBC5 therefore yields
\[
(9-\gamma)|\{t\in[t_0,T]:e^t\in\mathcal E_\gamma\}|
\ge(59/12-\gamma)T-o(T).
\tag{RBC6}
\]
Here the total integral of ρ contributes only O(1), and 9−γ>0. Divide by T−t_0 and take the lower limit. This proves BC1a/BC31. The numerical checks are (59/12−2)/7=5/12 and (59/12−4)/5=11/60.

Every width in this contact set satisfies the same earlier-scale record inequality, since h(log N) is the maximum over all earlier logarithmic scales. Thus the positive-density statement concerns the stronger record set used in BC20, not merely the older instantaneous event {q_N≥γ}. The numerical density formula has the same inherited growth/derivative constants, while this running-maximum application is an additional deduction. The density strengthening uses MS's upper derivative bound in addition to BC4; the subsequence-only collision proof did not need that extra input.

## 7. Positive tempered compactness and the fixed separated witness

The source-envelope proof SD3 was independently checked: cubes of side floor N yield integer translates of w_N that dominate any |f(·/N)| with coefficient sum at most C_s p_s(f), s>3. Positive-cone fourth-root subadditivity and translation invariance give the corresponding normalized positive-source bound. For a(u)=(1+|u|²)^{-s/2}, this yields the uniform weighted mass bound ∫∏a(u_i)dT_N≤C_s. Thus local masses are uniformly bounded, vague extraction produces a positive Radon measure, and a stronger Schwartz decay controls the omitted tails uniformly. The resulting convergence is on every Schwartz test, not just product tests. The Gaussian product keeps integral one.

The widening argument GHSC5–GHSC9 was also checked: the normalized convolution p_N*w_N dominates w_sqrt2N/3, the positive quartic root contracts under probability convolution, and hence K_sqrt2N≤81K_N. Multiplying the four original Gaussian legs by exp(|x_i|²/(4N²)) gives exactly that ratio. The probability exponential moment therefore has no reciprocal Binder loss.

Along any extracted sequence of record widths, T_N converges on Schwartz tests. Multiplication by the positive Gaussian product identifies the vague limit of the endpoint probabilities. Smooth approximation plus uniform local mass handles compact continuous tests, while the exponential moment prevents loss at infinity. Hence μ_N converges weakly to μ=(∏g)T of total mass one.

For the open event O_ε={min pair distance<ε}, Portmanteau has the direction μ(O_ε)≤liminf μ_N(O_ε). Each term is bounded by the corresponding closed-radius event used in BC1, so μ(O_ε)≤Cγ ε^{γ/3}. Decreasing ε to zero proves zero μ-mass on the union of all pair diagonals. On every compact cube ∏g has a strictly positive minimum; hence zero weighted collision mass is equivalent to zero unweighted T collision mass there. Exhausting compact cubes proves BC25 for the locally finite, possibly infinite-total-mass T.

The fixed separated product witness is justified. Countably many products of bounded rational balls with pairwise disjoint closures cover the set of four distinct points. At least one has positive T-mass because μ has total mass one on that set. Its closure is compact and has finite T-mass. Inner regularity supplies a compact positive-mass subset; its coordinate projections are compact inside the respective balls. Smooth nonnegative functions equal to one on those projections and supported inside the balls have pairwise disjoint supports and positive product integral.

For the same subsequence, the exact lattice identity is
\[
T_N(f_1\otimes f_2\otimes f_3\otimes f_4)
=\frac{-\kappa_4(\Phi_N(f_1),\Phi_N(f_2),\Phi_N(f_3),\Phi_N(f_4))}{B_N}.
\tag{RBC7}
\]
Schwartz convergence proves BC27 directly; no spin-field convergence is necessary. SD's translation argument uses integer approximations and the common normalized mixed-test seminorm, so it does not divide an uncontrolled lattice error by B_N. Its inherited cubic symmetries and fixed-pair positivity are compatible with the conclusion, but do not supply Euclidean rotations or a conformal identity.

## 8. Scope and comparison verdict

The result does strengthen the stated earlier MS conclusion: it excludes all partial collisions for a nonzero normalized tangent, with a quantitative all-pair estimate on a positive-density record set. MS supplied only positive mass away from the full diagonal. The read CS comparison does contain unconditional mesoscopic four-point estimates and a conditional macroscopic result requiring both regular variation and a uniform positive Binder bound. Its factor B_N^{-1} at fixed macroscopic radius is exactly the obstruction the new selected-scale argument avoids. No complete-Taylor/current theorem is reasserted by BC.

The law throughout is the original Gaussian **defect-normalized** four-endpoint law. The theorem is not an estimate for the unconditioned source-plus-vacuum component law. The scalar normalizer B_N remains unknown. Positive logarithmic density does not imply intersection with every prescribed unbounded subsequence, and nonzero T need not be a nonzero cumulant of a Gaussianizing field limit. The statements distinguishing whole-tail Gaussianization, an arbitrary isolated Gaussianizing branch, and a positive-amplitude subsequence are correct.

No lower bound on liminf B_N or limsup B_N follows. No density is claimed for every width, and no uniqueness, fixed scaling dimension, full pure-power field limit, all-order non-Gaussianity, or special conformal covariance has been obtained. The finite contraction and record-set separation remove collision concentration as one possible loss mechanism on the selected set, while leaving the scalar amplitude problem intact. Within exactly these limits v2 passes independent review.
