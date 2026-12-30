# Independent full review of the fractional obstacle calibration

Unit **Ising 3.3.10**. Reviewer: **/root/fsp_independent_review**. Author of the reviewed candidate: **/root**. Date: 2026-10-12 UTC.

**Verdict: scoped PASS for the exact complete candidate identified below.** I found no correction requiring REQUEST CHANGES after reading the whole candidate, reading all three direct mathematical main sources, checking the specified primary sources at the exact depths recorded below, and independently reconstructing FOC1–FOC35. This is one noncontributor review vote. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

This review is independent of my earlier batch24 folded-source review. That earlier vote, its other source reads, and its author reception do not count as a vote on this fractional manuscript. I did not contribute to the present candidate, did not propose its construction or benchmark before its freeze, and did not edit it. Root formed the argument and cannot supply an independent vote. Complete author reception of this report must be recorded separately.

## 1. Exact object and reading boundaries

The reviewed object is the entire file work/fractional-obstacle-calibration.md in this unit, including its assumptions, source table, authorship statements, and final reference definitions.

| Identity | Value |
|---|---|
| Candidate bytes | 29,713 |
| Candidate LF | 433 |
| Git blob | f5a2fe2cc546ef7e8d3b57da6cfc69827370a6de |
| SHA256 | 5ffa98848c19bb829d230d52173a67df8e462aa1eff051953a09f059f58aaa9f |
| Personal candidate read | Every LF 1–433, in contiguous reads with overlap; the complete two halves were also read back while finishing this review |
| Mutation scope of this review | This review file only |

The complete applicable repository AGENTS.md was read earlier in this independent-review agent's work, and its unchanged identity was checked again for this review: 817 bytes / 30 LF, blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a, SHA256 49ff520dbef71839bf31dc590e8e94e1795d5ef27eb247341e09a6d159f16e25. AGENTS2 was not read. The original problem.md was personally read in full in the same agent, 2,354 bytes / 18 LF, blob 30a1064c0386821a8a3653fa52eb0e8791b92a76. Its target is retained, not replaced by a capacity subproblem.

The three directly used mathematical main sources were fetched at fixed commits, read completely, and their returned blobs and actual UTF-8 byte/LF counts checked. Their publication labels were read as metadata, not accepted in place of their arguments.

| Direct main | Fixed commit | Git blob | Bytes / LF | Personal read and adopted interface |
|---|---|---|---:|---|
| [NCO22][NCO] | 70b71b85b207307ffb5df0e468de5aba52c4839e | bf5f42cc22f1237ab6aac4946ca192d583b8768f | 37,756 / 462 | All LF 1–462. Original marks, native odd record, positive capacity, NCO18–NCO22 confinement and its fixed-source limit, existing containment use, and all later scope restrictions. |
| [NSR20][NSR] | 93a401730c0d8262bf7eeeee05d8dd5cc145657a | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | 40,742 / 499 | All LF 1–499. Actual joint S,T,C law and complete-record passage; NSR6–NSR7 capacity upper interface; NSR22 containment; all source and scope sections. |
| [CT][CT] | 70b71b85b207307ffb5df0e468de5aba52c4839e | 2b6493be12992cd915ec327625fee959b443fab1 | 20,968 / 243 | All LF 1–243, and a complete second read. CT2–CT9 all-real containment proof; later Hilbert-tail and SQ restrictions read but not needed for FOC. |

These total 1,204 LF of direct mathematical main sources. A full read of these texts is not a claim to have recursively reread every source they cite. NCO's VO/GO optimization, CT's FE/ID/WSO/IHR constructions and primary infrared ancestors, and NSR's NP/ND ancestry retain their stated source scopes. In particular, the NP used by NSR is native-prediction-hit-kernel.md, not a different manuscript with NP equation labels. No such ancestor is declared independently re-audited here merely because its descendant was fully read.

Primary sources were read directly in their fixed arXiv v1 HTML renderings. HTML display line numbers below describe retrieved page coverage, not a raw-file LF count. No external raw-byte hash was obtained.

| Primary source | Actual personal coverage | Use and boundary |
|---|---|---|
| [Teixeira, 0907.0316v1][TEI] | Full introduction, HTML lines 35–120; complete Section 2, lines 121–265, including all of Theorem 2.1's proof and Remarks 2.2–2.3. Displayed metadata and the opening of Section 3 through line 310 were also read. | Conductance and vertex-measure normalization; classical avoidance marginal. No complete Section 3 or later percolation proof is claimed. |
| [Ciaurri et al., 1507.04986v1][CRSTV] | Displayed ranges 0–242 and 351–548 were read. Operative complete portions: introduction 63–196; Section 2 through Theorem 1.2(a)'s proof, 197–225; Section 4, 419–449; Section 5, 450–533. Other displayed pieces are partial context. | Classical semigroup and negative-power formulas. The explicit one-dimensional formulas and Section 4's one-dimensional restriction are not three-dimensional estimates. Section 5 gives a two-dimensional discussion and a higher-dimensional remark. Neither the whole paper nor the remaining Section 2, Section 3, or illustrations is claimed fully read. |

The three-dimensional heat and jump estimates below are reconstructed from the candidate itself. The unpublished ordinary-walk WOV candidate is motivation, not a mathematical premise of this review. I did not use an earlier review PASS as a substitute for this reconstruction.

## 2. Scope of the mathematical vote

The unconditional content adopted from this candidate is the full-space fractional walk construction, its Green and jump estimates, the normalized obstacle marginal, the exact walk source formula, the matching benchmark in its stated range, and the original-law comparison FOC5. The Ising capacity conclusion is adopted as a conditional theorem with FOC6 and FOC7 retained. FOC34 is an unproved sufficient replacement for FOC7, not a newly proved comparison.

The parameter is fixed throughout:
\[
 1<p<3/2,\qquad \nu=3-p,\qquad s=\nu/2.
\]
Thus \(3/2<\nu<2\) and \(3/4<s<1\). This is a selectable probe parameter, not a proved Ising exponent. Constants may depend on it and may diverge as either endpoint is approached. No endpoint statement is obtained by continuity.

The following identities are used repeatedly and were recalculated:
\[
 3-2s=p,\quad 3+\nu=6-p,\quad
 2p<3,\quad p<\nu,\quad 2p>\nu.
\]
The last two conditions have different jobs. The first controls the time-pair integral after Minkowski; the second makes the final survival-time integral finite.

## 3. Full-space construction before killing: FOC8–FOC11

The starting Laplacian has rate one in each of the six directed nearest-neighbor directions. Its diagonal is six, and its symbol is
\[
 a(k)=2\sum_{j=1}^3(1-\cos k_j).
\]
This normalization is kept throughout; it is not the total-rate-one nearest-neighbor convention.

For \(0<s<1\), integration by parts gives
\[
 \int_0^\infty(1-e^{-tz})t^{-1-s}\,dt
 =\frac{z}{s}\int_0^\infty e^{-tz}t^{-s}\,dt
 =\frac{\Gamma(1-s)}s z^s.
\]
The boundary terms vanish at both ends, and \(z=0\) gives zero directly. This proves FOC8 with its exact coefficient.

For \(z\ne0\), define \(q_s(z)\) by FOC9. Positivity of the nearest-neighbor heat kernel at each site gives strictly positive rates; symmetry gives \(q_s(z)=q_s(-z)\). Tonelli gives
\[
 \rho_s=\frac{s}{\Gamma(1-s)}
          \int_0^\infty[1-p_t(0)]t^{-1-s}\,dt.
\]
The bound \(1-p_t(0)\le \min(1,6t)\) is enough to make this finite at both ends. Therefore a compound Poisson walk with rate \(\rho_s\) and jump distribution \(q_s/\rho_s\) is well defined and nonexplosive. Infinite possible jump destinations do not imply infinitely many jumps in finite time.

On bounded functions, the jump sum is absolutely convergent. On a Fourier character, symmetry and FOC8 identify its nonnegative generator symbol with \(a(k)^s\). This proves the asserted agreement with the spectral power on \(\ell^2\), as well as the concrete Markov construction in FOC10.

For FOC11, each of the two time integrals has Fourier multiplier \(a^{-s}\):
\[
 \int_0^\infty e^{-t a(k)^s}\,dt=a(k)^{-s},\qquad
 \Gamma(s)^{-1}\int_0^\infty t^{s-1}e^{-t a(k)}\,dt=a(k)^{-s}.
\]
The possible zero at \(k=0\) is negligible, and \(a(k)\asymp |k|^2\) near zero gives integrability in dimension three because \(2s<3\). This same integrable multiplier dominates the absolute Fourier-time integrals, so the stated Fubini step is legitimate, not only a formal equality of distributions.

Consequently \(g_s(0)<\infty\), proving transience of the concrete walk. Positivity follows from the nearest-neighbor heat representation. A nonzero finitely supported vector has a nonzero trigonometric polynomial, so integration of its squared modulus against the positive density \(a^{-s}\) is strictly positive. Every finite Green restriction is therefore strictly positive definite, as later capacity arguments require.

The construction is made on the whole lattice before any domain is chosen. In a finite domain the operator will be the principal restriction of this already defined \(A^s\). It is not obtained by first restricting \(A\) and then taking a fractional power.

## 4. Three-dimensional kernel estimates: FOC12–FOC16

### 4.1 Nearest-neighbor heat upper bound

For the one-dimensional Fourier integral, the contour shift has the correct sign: for positive \(n\), replacing \(k\) by \(k-i\eta\) produces \(e^{-n\eta}\). The integrand is entire and periodic for integer \(n\), so the two vertical sides cancel. Its absolute value is exactly the product stated in Section 2.2 of the candidate.

With \(\eta=\eta_0\min(1,|n|/t)\), sufficiently small fixed \(\eta_0\) gives
\[
 -\eta|n|+2t(\cosh\eta-1)
 \le -c\min(n^2/t,|n|).
\]
The remaining integral is at most \(C(1+t)^{-1/2}\), using the quadratic lower bound for \(1-\cos k\) on the entire interval. The \(n=0\) case uses no shift.

The three coordinates are independent. A coordinate of magnitude at least \(|x|/\sqrt3\) supplies the required spatial exponential, while all three supply the heat prefactors. This yields FOC12 with Euclidean \(|x|\); no nearest-neighbor Gaussian estimate outside its valid range is assumed.

### 4.2 Moderate-distance lower bound and the small-time patch

A coordinate is the difference of two independent Poisson variables of mean \(t\). If \(|n|\le\sqrt t\) and \(t\) is large, the two intervals of counts within \(2\sqrt t\) of \(t\), shifted by \(n\), overlap in at least \(c\sqrt t\) nonnegative integers. Each of the two Poisson masses there is at least \(ct^{-1/2}\) by Stirling. Their products sum to at least \(ct^{-1/2}\). For bounded \(1\le t\le t_0\), only finitely many integers \(n\) occur, and positive continuous probabilities give a uniform lower constant. Coordinate multiplication proves FOC13.

The separate FOC14 estimate is necessary. Reaching \(x\ne0\) requires at least \(n=|x|_1\) nearest-neighbor jumps. For \(0<t\le1\),
\[
 P\{\operatorname{Pois}(6t)\ge n\}
 \le e^6(6t)^n/n!
 \le C_c\,t\,e^{-c|x|}.
\]
The final bound follows from \(t^n\le t\), \(|x|\le n\), and the finite supremum of \(6^ne^{cn}/n!\). It supplies an integrable \(t^{-s}\) bound after multiplication by \(t^{-1-s}\). The weaker exponential-in-distance FOC12 alone would leave a nonintegrable singularity at zero in the jump-rate formula; the candidate explicitly pays this step.

### 4.3 Integration, tails, and the new walk heat bound

For \(r=|x|\ge1\), the Green integral over \(0<t<r\) is exponentially small: FOC12 supplies \(e^{-cr}\), and
\(\int_0^\infty t^{s-1}(1+t)^{-3/2}\,dt<\infty\).
On \(t\ge r\), the substitution \(t=r^2v\) gives an upper constant times \(r^{2s-3}\). The integral over \([r^2,2r^2]\) gives the matching lower bound by FOC13. The origin is covered by its strictly positive finite value. This proves FOC2 at all lattice sites.

For the jump kernel, first use FOC14 on \((0,1)\), then FOC12 on \((1,r)\), and the same \(r^2\) substitution on the remainder. The lower contribution again comes from \([r^2,2r^2]\). The exponent is
\[
 r^{-3-2s}=r^{-3-\nu}.
\]
Lattice shells therefore give
\[
 \sum_{|z|>L}q_s(z)\le CL^{-\nu},\qquad
 \sum_{0<|z|\le L}|z|^2q_s(z)\le CL^{2-\nu},
 \quad L\ge1.
\]
The second sum uses \(\nu<2\); lattice radii near one cause no singularity. These are FOC15, including its range over real \(L\).

Finally Fourier inversion for the constructed walk bounds every \(p_t^{(s)}(x)\) by the integral of \(e^{-ta(k)^s}\). The torus inequality \(a(k)\ge c|k|^2\) and radial integration give \(Ct^{-3/\nu}\) for \(t\ge1\); the bound by one handles smaller time. This proves FOC16 without importing a one-dimensional fractional formula into dimension three.

## 5. Capacity, finite exit flux, and normalization: FOC17–FOC21

On a nonempty finite set, compactness of the probability simplex and strict positive definiteness make the minimum in FOC17 positive and attained. The admissible class consists of nonnegative probability charges. Monotonicity in the set is immediate by inclusion of those classes.

For a Euclidean ball of radius \(L\ge1\), every pair of its points has \(g_s\ge cL^{-p}\). Every probability charge therefore has energy at least \(cL^{-p}\). This proves the upper ball-capacity bound in FOC18. The singleton formula is exactly \(1/g_s(0)\). Signed charges would not justify the pairwise lower bound, but none are used.

For nonempty finite \(U\), set \(L_U=(A^s)_U\). It has diagonal \(\rho_s\), the indicated interior off-diagonal entries, and row sum
\[
 \kappa_U(x)=\sum_{y\notin U}q_s(x-y)>0.
\]
Every point of \(U\) can jump directly outside; the exit flux is not merely the nearest-neighbor geometric boundary. At the same time \(\kappa_U(x)\le\rho_s\), and the number of points of \(U\) is finite.

For a vector supported in \(U\),
\[
 f^{\mathsf T}L_U f
 =\frac12\sum_{\substack{x,y\in U\\x\ne y}}q_s(x-y)(f_x-f_y)^2
    +\sum_{x\in U}\kappa_U(x)f_x^2
 \ge(\min_U\kappa_U)\|f\|_2^2.
\]
Thus the inverse exists and is the occupation Green kernel of the killed walk. This argument applies even though the full jump graph has infinite degree. The finite positive exit lower bound also ensures almost sure finite killed lifetime.

For nonempty \(E\subset U\), the hitting function \(h_E\) is one on \(E\), killed-harmonic on \(U\setminus E\), and lies in \([0,1]\). Thus \(e_E=L_Uh_E\) is supported on \(E\) and nonnegative. Writing \(c_E=\sum e_E\), one has
\[
 g_{s,U}e_E=h_E,\quad e_E^{\mathsf T}g_{s,U}e_E=c_E>0,\quad
 \mu^{\mathsf T}g_{s,U}e_E=1
\]
for every probability charge \(\mu\) on \(E\). Green-matrix Cauchy–Schwarz gives energy at least \(1/c_E\); the charge \(e_E/c_E\) attains it. This verifies the equilibrium capacity identity without a signed inverse-capacity assertion. Empty \(E\) is interpreted separately as zero.

Symmetry and \(L_U1=\kappa_U\) then give the exit-flux identity
\[
 \sum_{x\in U}\kappa_U(x)h_E(x)
   =1^{\mathsf T}L_Uh_E
   =\sum_{x\in E}e_E(x).
\]
Starting independent Poisson families with means \(u\kappa_U(x)\) therefore gives exactly FOC21 by thinning. The total mean \(u\sum_U\kappa_U\) is finite. There is no missing factor of six, \(\rho_s\), or a holding time.

For increasing finite \(U\) exhausting the lattice, a realized whole-space path has finitely many visited sites on every bounded interval. Its exit times increase to infinity. Consequently the killed Green entries increase to the full Green entries. On a fixed finite \(E\), uniform convergence of matrix entries gives uniform convergence of probability-charge energies; taking minima and reciprocals gives the asserted decreasing capacities.

For each finite coordinate window, inclusion–exclusion expresses every binary obstacle probability using its finite-subset avoidance probabilities. Their limits preserve nonnegativity, mass one and consistency, so a countable product law with FOC3 exists. Neither stochastic monotonicity of the finite obstacle constructions nor a joint process over all \(u\) is required.

The normalization can also be checked directly against [TEI]. Conductances are \(q_s\), vertex mass is \(\rho_s\), and the embedded Green visit count is \(\rho_s g_s\). Multiplying escape probabilities by the vertex mass cancels that Green factor. For a singleton, \(\rho_s P(\text{no return})=1/g_s(0)\), as required. FOC17 is the matching weighted capacity, not \(\rho_s\) times it. No bounded-degree percolation theorem is imported.

## 6. Exact source formula and survival-time estimate: FOC22–FOC26

For any deterministic domain, use the full-space fractional path killed on first exit; a start outside the domain has zero killed occupation. Conditional on its finite range through time \(t\), the chance to avoid the independent obstacle is FOC3. The starting point is included in that range, so no free initial holding interval has been omitted.

Nonnegative sums and integrals then give FOC22 by Tonelli. This uses the independent walk/obstacle law only. It does not pass an Ising covariance through a changing sequence of obstacle measures.

For FOC23 at \(t\ge1\), put \(L=t^{1/\nu}\). Inside radius \(L\), the fractional heat upper bound gives
\[
 Ct^{-3/\nu}\sum_{|x|\le L}(1+|x|)^{-2p}
 \le Ct^{-3/\nu}L^{3-2p}=Ct^{-2p/\nu}.
\]
Here \(3-2p>0\). Outside the ball, the Green square is at most \(CL^{-2p}\), and the total probability is at most one. For \(t<1\), positive definiteness implies \(g_s(x)\le g_s(0)\). This verifies the whole FOC23 bound.

The occupation measure is a legitimate nonnegative probability charge on the realized finite range. If
\[
 I_t=\int_0^t\int_0^t g_s(X_v-X_r)\,dv\,dr,
\]
its energy is \(I_t/t^2\), so range capacity is at least \(t^2/I_t\). The integral is positive and finite for \(t>0\).

Stationary increments identify the \(L^2\) norm of the integrand with at most \(C(1+|v-r|)^{-p/\nu}\). Minkowski, with no assumption of independence between different time pairs, gives
\[
 \|I_t\|_2
 \le 2C\int_0^t(t-v)(1+v)^{-p/\nu}\,dv
 \le Ct^{2-p/\nu}.
\]
For large time this uses \(p/\nu<1\). For time below one, the stronger preliminary \(Ct^2\) bound implies the displayed weaker power. Thus the estimate is valid for every positive \(t\), as used in the next integral.

Since \(\sup_{z>0} z^2e^{-z}<\infty\),
\[
 E e^{-u\operatorname{cap}(\mathcal R_t)}
 \le C u^{-2}t^{-4}E I_t^2
 \le C u^{-2}t^{-2p/\nu}.
\]
Combining with the trivial upper bound one and making the substitution \(t=u^{-\nu/p}v\) proves FOC25. The remaining integral of \(\min(1,Cv^{-2p/\nu})\) is finite because \(2p/\nu>1\). This is exactly the strict lower restriction \(p>1\).

| Restriction | Actual use |
|---|---|
| \(s<1\) | Finite total jump rate and the small-time jump integral |
| \(2s<3\) | Three-dimensional Green integrability and transience |
| \(2p<3\) | Green-square spatial sum |
| \(p<\nu\) | Large-time Minkowski pair integral |
| \(2p>\nu\) | Survival-time integrability |
| \(\nu<2\) | Truncated jump second moment for confinement |

Finally \(\|w_R\|_\infty=1\) and \(\sum w_R\le CR^3\) turn FOC22 and the survival-time estimate into FOC26. All constants are independent of the starting site by translation invariance.

## 7. Same-source upper and lower benchmarks: FOC4 and FOC26–FOC29

The obstacle-free source form uses the same full Gaussian, without truncation or renormalization. Completing the square gives
\[
 \sum_y w_R(y)w_R(y+z)
  =e^{-|z|^2/(4R^2)}
       \sum_y e^{-|y+z/2|^2/R^2}.
\]
The shifted Gaussian sum is bounded by \(CR^3\) uniformly in its shift and every real \(R\ge1\). Summing against \(g_s(z)\le C(1+|z|)^{-p}\) gives \(CR^{6-p}\). For the lower bound, both source sites in \(B(0,R)\) have weights bounded below, all pairwise Green values are at least \(cR^{-p}\), and the number of sites is at least \(cR^3\). This gives \(cR^{6-p}\).

Substituting \(u=\alpha/R^p\) in FOC26 gives
\[
 R^3u^{-\nu/p}=R^{3+\nu}\alpha^{-\nu/p}
             =R^{6-p}\alpha^{-\nu/p}.
\]
Combining with the obstacle-free upper bound proves the upper half of FOC4 for every \(\alpha>0\) and real \(R\ge1\).

For confinement, split jump sizes at a real \(L\ge1\). The large-jump event before \(T\) has probability at most \(CTL^{-\nu}\). The smaller jumps form a symmetric square-integrable vector martingale with second moment at most \(CTL^{2-\nu}\); the norm form of Doob's inequality bounds its maximum exceeding \(L\) by \(CTL^{-\nu}\). Their union has probability at most \(1/2\) when \(T=c_pL^\nu\) with sufficiently small fixed \(c_p\). This reconstructs FOC27 without a nearest-neighbor path assumption.

For \(0<\alpha\le R^p\), take
\[
 L=R\min(1,\alpha^{-1/p})\ge1,\qquad u=\alpha/R^p.
\]
Then \(L\le R\) and \(uL^p\le1\). A source point with \(|x|\le R\) has \(w_R(x)\ge e^{-1/2}\). On the confinement event up to \(T\), every endpoint has distance at most \(2R\) from the origin and hence weight at least \(e^{-2}\). The range is in \(B(x,L)\), so its obstacle factor is at least \(e^{-C_p}\).

For every \(t\in[T/2,T]\), that full confinement event has probability at least \(1/2\) and supplies all these bounds. Summing at least \(cR^3\) initial sites and integrating an interval of length \(T/2\) yields
\[
 W_{s,R}(\alpha/R^p)\ge cR^3L^\nu
    =cR^{6-p}\min(1,\alpha^{-\nu/p}).
\]
This is FOC28 with the same Gaussian and the same obstacle law as the upper bound.

The upper limit \(\alpha\le R^p\) is material. At equality, \(L=1\), which the proof includes. Above it, this choice of \(L\) is below the lattice scale, and the stated lower proof does not apply. The candidate correctly does not assert a power lower bound there.

Every range contains its initial point, so its capacity is at least \(1/g_s(0)\). Splitting the intensity in half gives
\[
 E e^{-u\operatorname{cap}(\mathcal R_t)}
 \le e^{-u/(2g_s(0))}
       E e^{-(u/2)\operatorname{cap}(\mathcal R_t)}.
\]
FOC25 then proves FOC29, with the constant \(2^{\nu/p}\) absorbed into \(C_p\). It justifies the stronger microscopic-intensity qualification and is compatible with all the previous upper bounds.

## 8. Original Ising law and deterministic-domain comparison: FOC5

The actual marked-pair density remains
\[
 w_R(a)w_R(b)G(a-b)/V_R.
\]
Conditional on this pair, the current has parity source \(\{a\}\triangle\{b\}\). The complete marked odd-edge component is \(S\). Physical coincident marks remain present even when parity cancels. The first-current positive component \(T\), the augmented positive component \(C\), and an FK component do not replace \(S\).

I reconstructed the operative NCO22 interface from the fully read direct main. On a finite graph, the native record factor is
\[
 \frac{w_aw_b}{V_{\Lambda,w}}
      \left(\prod_{e\in\xi}\tanh j_e\right)
      \frac{Y_{\Lambda\setminus S}}{Y_\Lambda}.
\]
The marked-pair correlation cancels against its original prior. Completeness of the odd record excludes crossing odd edges, leaving the indicated even exterior partition factor.

For \(S\subset D\), turning on incident edges gives
\[
 Y_{\Lambda\setminus S}/Y_\Lambda
 \le Y_{D\setminus S}/Y_D.
\]
For common edges the logarithmic derivative is
\((G(e_-,e_+)-t_e)/(1-t_e^2)\), ordered by GKS; additional full-domain edges have nonnegative derivative. This checks the inequality's direction. Summing complete records confined to \(D\) gives the actual source variance ratio, not a source-free probability comparison.

At fixed \(R\), complete marked-record TV passes the bounded event \(S\subset D\), including infinite deterministic \(D\). Absolute Gaussian source summability and monotone free pair limits pass the variance ratio. Thus NCO22 holds on the one actual full-domain native law for every deterministic induced \(D\). Its covariance is free nearest-neighbor Ising at the same \(\beta_c\) on retained bonds, extended by zero on deleted sites. The map from retained vertices to that variance is measurable through finite-domain approximants.

Now construct the obstacle independently. Conditional on the whole obstacle, apply the already proved deterministic-domain inequality. Conditional on the almost surely finite native \(S\), apply FOC3. These two orders give
\[
 E_{Q_R}e^{-u\operatorname{cap}_{g_s}(S)}
   =E\,Q_R(S\subset\mathbb Z^3\setminus\mathcal O_s^u)
   \le E\,V_R^{\mathrm{Ising}}(\mathbb Z^3\setminus\mathcal O_s^u)/V_R.
\]
GKS bounds the final ratio above by one. This is FOC5.

The only use of the fractional walk in this step is the independent obstacle marginal. The Ising couplings, current measure, marks, and source normalizer have not changed. In particular, no local convergence of random obstacles is used to assert continuity of an infinite Ising covariance.

## 9. Gaussian normalization and positive charges: FOC6 and FOC30–FOC31

For the actual bounded, even, nonnegative covariance,
\[
 F_R(x)=w_R(x)\sum_y G(y)w_R(y)\cosh(x\cdot y/R^2)
       \ge w_R(x)\lambda_R.
\]
The Gaussian makes this absolutely convergent at each fixed \(R,x\). The positive spectral measure of \(G\), multiplied by the nonnegative Gaussian Fourier series, makes \(F_R\) positive definite. Hence \(|F_R(x)|\le F_R(0)=\lambda_R\). Summing the lower and upper bounds against \(w_R\) proves
\[
 \lambda_R\sum w_R^2\le V_R\le\lambda_R\sum w_R,
\]
which is FOC30 for every real \(R\ge1\). No spatial lower power for \(G\) was used.

Under the upper-power assumption in FOC6, the lower Green estimate in FOC2 implies \(G(x-y)\le C_{p,C_0}g_s(x-y)\). For nonnegative charges this gives an energy upper bound for \(G\), and therefore a capacity lower bound:
\[
 \operatorname{cap}_G(E)\ge C_{p,C_0}^{-1}
                         \operatorname{cap}_{g_s}(E).
\]
The direction is correct because capacity is reciprocal minimum energy. An entrywise covariance bound does not give positive-semidefinite order for signed charges; the manuscript makes no such inference.

If \(E\subset Q_{MR}\), then \(F_R(x)\ge e^{-3M^2/2}\lambda_R\) on \(E\). Applying this lower bound to each nonnegative trial charge gives
\[
 \operatorname{Cap}_G(F_R;E)
 \ge e^{-3M^2}\lambda_R^2\operatorname{cap}_G(E).
\]
Dividing by \(V_R\le CR^3\lambda_R\) gives FOC31, with the remaining factor \(\lambda_R/R^3\). A factor of \(\lambda_R\) has not been lost, and there is no insertion of a conditional covariance or reflected Hilbert kernel.

FOC6 retains both a pointwise upper power and a source-amplitude lower bound. They are not derived from the probe kernel or from the current identities in this manuscript.

## 10. All-real containment and the conditional quantile: FOC7 and FOC32–FOC33

Under FOC7, on the event \(\operatorname{cap}_{g_s}(S)\le bR^p\), where
\[
 b=\frac{\log(1/\theta)}{2\alpha},
\]
the exponential in FOC5 is at least \(e^{-\alpha b}=\sqrt\theta\). The probability of that event is at most \(\theta/\sqrt\theta=\sqrt\theta\). This proves FOC32 with its strict complementary threshold.

The containment input is CT9 on the original source-plus-vacuum law. I checked its full direct proof, including the real-scale extension. CT2's MMS/sliding-infrared inputs give
\[
 G(z)\le C\lambda_R/[R^2(1+|z|_\infty)]
 \quad\text{for }|z|_\infty\ge R.
\]
The proof takes \(m=\lfloor R\rfloor\ge R/2\), bounds \(\chi_m\) by \(e^{3/2}\lambda_R\), and applies the stated integer-radius input. Its Gaussian variance comparison does not require an SQ radius or an amplitude lower bound.

CT truncates its unchanged Gaussian source inside \(Q_{\lfloor MR/2\rfloor}\), paying the omitted source mass by a Gaussian tail. Its reflected escape inequality has six planes \(x_j=\pm(\lfloor MR\rfloor+1)\). Inner source points and their reflected partners are separated by at least \(MR\). The tail kernel bound and \(V_R\asymp R^3\lambda_R\) then give \(C/M\). The estimate is first uniform in the specified containing finite free graph, before a fixed-\(R,M\) complete-record passage. This checks the all-real conclusion actually used by FOC.

The reflected-screen theorem, sliding-infrared/MMS inputs and complete two-current law in CT remain its explicitly credited premises. This review does not claim new complete reads of all of those ancestors. CT's later plane-coordinate tails and its SQ-restricted deletion covariance are not used for FOC.

NSR constructs the original native \(S\) and augmented \(C\) together with \(S\subseteq C\), using the same Gaussian mark law. Thus CT9 gives
\[
 Q_R(S\not\subset Q_{MR})\le C_{\rm CT}/M
\]
for all sufficiently large real \(R\). It is only a transfer of a containment event; the two set laws are not equated.

Choose a single fixed \(M\ge4\) with \(C_{\rm CT}/M\le(1-\sqrt\theta)/2\). Union bounds, without any independence assertion, make the intersection of containment and the FOC32 capacity event have probability at least
\[
 \eta=(1-\sqrt\theta)/2.
\]
On that intersection, FOC31 and the lower half of FOC6 give
\[
 c_R(S)\ge c_{p,C_0,M}(\lambda_R/R^3)bR^p
          \ge c_{p,C_0,M}ab.
\]
This is precisely FOC33. All constants are fixed before the scale tends to infinity.

For the cumulant consequence, the operative source is NSR6–NSR7, not an equation-number reinterpretation of the source's batch name NSR20. They imply
\[
 E_{Q_R}c_R(S)\le2\delta_R-\delta_R^2\le2\delta_R.
\]
Thus the conditional capacity quantile yields \(\delta_R\ge c\eta/2>0\). Equivalently the normalized fourth cumulant is negative and bounded away from zero in magnitude. This is a conditional fourth-deficit statement. It does not construct a scaling limit or justify passing moments to an unconstructed field.

## 11. The unpaid comparison and its quantifiers: FOC34–FOC35

FOC34 compares the same source and the same obstacle marginal in two distinct models: free nearest-neighbor Ising on the retained induced domain, and the full-space fractional walk killed on leaving it. It is not a consequence of the full-space pointwise FOC6 bound.

The assumption supplies estimates at arbitrarily large fixed intensities, each with its own sufficiently-large-\(R\) threshold, and a liminf of
\(C_*(\alpha)\alpha^{-\nu/p}\) equal to zero along the available intensities. This is enough; an estimate for every large intensity or a uniform threshold in intensity is not required.

From FOC30 and the source lower bound in FOC6, \(V_R\ge caR^{6-p}\). For each fixed available \(\alpha\ge1\), combining FOC4 with FOC34 and dividing by this lower bound gives FOC35:
\[
 \limsup_{R\to\infty}\mathcal A_R^{(p)}(\alpha/R^p)
 \le (C_p/a)C_*(\alpha)\alpha^{-\nu/p}.
\]
Select one fixed \(\alpha\) making the right side less than one, then choose \(\theta\) strictly between it and one. The definition of real-\(R\) limsup gives FOC7 for every sufficiently large real \(R\), with that now fixed \(\alpha,\theta\).

The order cannot be replaced by an unproved choice \(\alpha=\alpha(R)\). The manuscript does not do so. Nor does the nearest-neighbor straight-domain entrywise obstruction in NCO settle this fractional source-form or annealed comparison. Uniform operator domination, if independently proved with the needed constants, would suffice, but is not asserted known.

## 12. Limit ledger, coverage, and remaining target

The limiting operations used in the candidate are legitimate in the following order.

1. Construct the whole-space finite-rate walk and its Green kernel. Then restrict its generator or kill its paths in finite domains.
2. Exhaust the whole lattice at a fixed finite test set \(E\) and fixed intensity \(u\). Obtain only the obstacle marginal required by its finite avoidance probabilities.
3. Use finite path ranges at each fixed time, then nonnegative integration over all times. No uniform bound on the number of jumps over an infinite time interval is assumed.
4. For the original Ising interface, use the already established complete-record and free-covariance limits at a fixed Gaussian width. Condition on the independent infinite obstacle only after the deterministic-domain inequality is established.
5. Apply CT's fixed-width original-law containment with constants already uniform over all sufficiently large real widths. No SQ estimate is silently extended.
6. Under FOC34, select a fixed available intensity first and then take the real-scale tail. The threshold may depend on that selected intensity.

The full numbered content is accounted for as follows.

| Candidate items | Audit outcome |
|---|---|
| FOC1 | Fixed probe range; no Ising exponent assertion; endpoint restrictions checked |
| FOC2, FOC8–FOC16 | Constructed and reconstructed in dimension three, including the small-time jump patch |
| FOC3, FOC17–FOC21 | Positive-charge capacity, finite exit-flux construction, normalization and product marginal checked |
| FOC4, FOC22–FOC29 | Exact same-source formula, upper estimate, matching lower range and microscopic-intensity qualification checked |
| FOC5 | Exact original Ising law and independent-obstacle conditioning checked |
| FOC6–FOC7 | Explicit unpaid assumptions, retained |
| FOC30–FOC33 | Gaussian identities, positive-charge transfer, all-real containment and conditional quantile checked |
| FOC34–FOC35 | Unpaid sufficient comparison and valid fixed-intensity consequence checked |

This review does not adopt an actual \(p>1\) Ising power law, prove the lower source amplitude, or pay the actual Ising obstacle-response estimate. It does not infer a signed covariance order from positive charges. It does not identify killed fractional Green kernels with fractional powers of killed nearest-neighbor Laplacians.

The original problem still requires a fixed normalization and scaling dimension, convergence along all real meshes to a non-Gaussian random tempered distribution, all stated mixed Schwartz moments, the complete scalar OS conditions including clustering, smooth off-diagonal correlations, the prescribed two-point form, and the full Möbius covariance including special conformal transformations on their finite images. None of these obligations is discharged merely by the walk benchmark or by stating its Ising comparison as an assumption.

## 13. Final independent disposition

**PASS**, confined to the exact 29,713-byte / 433-LF candidate with blob f5a2fe2cc546ef7e8d3b57da6cfc69827370a6de and SHA256 5ffa98848c19bb829d230d52173a67df8e462aa1eff051953a09f059f58aaa9f, and to the hypothesis, model, source and limit boundaries in this report.

There was no REQUEST CHANGES finding in this review. The author must still read the complete report and record acceptance of its boundaries; that reception is not a second vote. A change in the mathematical freeze requires review of the changed complete candidate, not a transfer of this vote by filename.

Only analytical reconstruction, source reading and file-identity bookkeeping were used. Python was run through uv only to obtain byte, LF and hash identities. No numerical search, simulation, symbolic checker, preexisting PASS token, response timing or tool behavior was treated as mathematical evidence. No subagent was started. No main manuscript, navigation file, other unit, remote repository or Forum was changed by this reviewer.

[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[NSR]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md
[CT]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/component-containment-and-reflected-hilbert-tails.md
[TEI]: https://arxiv.org/html/0907.0316v1
[CRSTV]: https://arxiv.org/html/1507.04986v1
