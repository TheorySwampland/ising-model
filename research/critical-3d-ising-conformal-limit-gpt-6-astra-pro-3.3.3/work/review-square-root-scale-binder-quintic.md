# Independent review of the reconstructed SQ complete-quintic Binder theorem

Adopted in Ising 3.3.3, batch 42. The complete frozen reconstruction and this review were both read and rehashed by root. [Source identities and scope](../input/sq-quintic-source-manifest.json) and the [exact frozen texts](../input/sq-quintic/reconstruction-source.json) preserve the reviewed versions; mathematical text below is unchanged.
2026-10-08 UTC. Ising 3.3.3. Reviewer: old-unit/audit investigator. **BQR1–27 pass in their stated scope; no mathematical or source-applicability revision is required.** I did not author this reconstruction or the historical BQ manuscript. I had previously independently reviewed SQ, SB, DS and AP, and authored the finite six-matching verification. Those antecedent roles are disclosed rather than represented as new nonparticipating reviews of my own earlier work. The present proof, its new sixth-order estimates and all projection/limit interfaces were independently reconstructed.

## RBR1. Exact reviewed object and recovery boundary

This review binds the newly written root reconstruction:

- Path: root-sq-quintic/square-root-scale-binder-quintic.md.
- Bytes: 24,479; LF lines: 376.
- SHA-256: 62b7301fcff29c8420a8b39fcdc6b7f6eba5bc45112fbfc1334ba1df43ed7cb3.
- Git blob: 8183efbb364effebbc4b62a912b6543d0cc584fe.

I read every line and BQR1–27. This is not a review bound to the unavailable historical BQ e142396c manuscript or 396a7fda review. I do not assert that the old checker or its outputs have been recovered. No executable calibration is used as proof in this review. The current author file was not edited.

The source-identities.json beside this review binds the actual current source bytes and reading ranges. The restored published SB, AP, QF, DS and batch40/41 ledgers were read directly. SB and AP were read completely; QF was read in split passages covering its full text, especially the finite six-label cut and QF17–29; DS1–15 and its exhaustion discussion were reread. The full coordinating AP/QF/FI/DI review was also read. The earlier independent reviews of SQ/DS/AP and the primary DSS, MMS/IR and current chains retain their precisely recorded earlier scope; no new whole-paper primary audit is claimed.

At fixed ebb004c0d9f62e2e27cd89c79249941493201241 I fetched and read all 174 lines of peer 3.3.4's gaussian-detection-repair.md and all 224 lines of its review. Only bounded positive-source factorization, the scalar Gaussian-spectator inequality, ordinary Wick domination and fixed-source passages are imported. Their field-level consequences were read as context, not newly made premises.

At fixed 79d34fb48d5cc310980f6a5494705d1ed741af4a I fetched and read all 337 lines of peer BR and all 140 lines of its complete review. The author blob is fd02042a9b9a10c937295baa60cac8e0521b967d; review blob 60b7899f06d27abf0b6f8f8bf0efe70037adedb5. Their exact cached bytes are retained in this review's sources directory. No novelty claim is based on a file's current location or a PASS label.

## RBR2. Actual experiment and the precise claim

The spin law is the prescribed critical free zero-field nearest-neighbor state. The source is the full Gaussian \(X=\sum_xw_x\sigma_x\), not a varying compact substitute. The mask has the exact rational probabilities
\[
 \pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda}.
\]
All geometric flags remain known and independent of the spins. At each fixed \(R,\alpha\), its expected cardinality is finite, so its realized set is finite almost surely. Every projection is the complete ordinary spin-\(L^2\) projection on that realized set; arbitrary coefficients depending on the whole mask are permitted.

The positive fourth tensor and its all-equal terms give \(D>0\); \(EX^4\ge V^2\) gives \(D\le2V^2\). Thus \(\delta=D/(2V^2)\in(0,1]\). The mathematical target is the complete degree-at-most-five gain above the complete linear optimum. It includes both the cubic increment and the genuinely residual fifth increment.

The SQ sequence is the existing \(R=\lfloor n/16\rfloor\), where the actual axial \(A(n)=(n+1)^{3/2}q(n)\) has its fixed quasirecord upper envelope and a fixed positive lower value. The theorem does not select a new sequence using \(\delta\), a target, or an optimizer. It does not assert intersection with another prescribed record or Gaussianizing sequence.

## RBR3. Required SQ and bad-mask inputs

I checked the restored SB proof of
\[
 W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,\quad
 F_x\le\lambda,\quad V\asymp W\lambda,\quad
 (W/\lambda)G(x-y)\le Ck_R(x,y),
\]
where \(k_R=\max\{1,[R/(1+|x-y|_\infty)]^{3/2}\}\).
For near points this is the SQ axial quasirecord bound plus MMS. For far points axial monotonicity supplies the constant envelope. The diagonal follows from the same record lower bound, and no Gaussian source tail is omitted. The Gaussian spectral/cosh argument proves both \(F_x\le F_0=\lambda\) and \(F_x\ge w_x\lambda\). The row-square bound \(\sup_i\sum_aw_aG(i-a)^2\le CR\) uses the actual infrared estimate near \(i\), and the full Gaussian mass outside radius \(R\).

The inherited four-label square sum is
\[
 \sum_{i,j,k,l}w_iw_jw_kw_lU_4(i,j,k,l)^2\le C\lambda^4.
\]
Its MST proof includes every coincidence. With ordered tree lengths \(t_1\le t_2\le t_3\), choose a matching of lengths at least \(t_2,t_3\). The joint count costs \((s/R)^6(r/R)^3\); the squared envelope costs \((R/s)^3(R/r)^3\). Sum over \(s\le r\) first to get \((r/R)^3\), then over \(r\). This is why no artificial logarithm appears at this four-label endpoint.

The same original good rule is used:
\(\mathsf G=\{\max_{i\in B}\sum_{j\in B\setminus i}G_{ij}\le q_0\}\), with \(q_0=1-\eta_0/2<1\). SB's reproduction of peer FB retains root selection, two different near neighbors, and the degree-two remainder of the far-row exponential. Hence
\[
 P(\mathsf G^c)\le C\alpha^3
 \left\{\frac{WL^6}{\lambda^3}+\frac{WL^2}{\lambda}e^{-cL}\right\}
 \le C\alpha^3R^{-1},\quad L=\lceil R^{1/12}\rceil.
\]
The two powers before the exponential are \(R^{-1}\) and \(R^{5/3}\). The far-row requirement \(sh\ge3\) removes only a fixed spatial initial segment. The strength requirement is an upper bound on \(\alpha\), not a lower floor. This is the original unconditioned independent-mask probability; it is not reused after conditioning on a forced tuple.

## RBR4. Finite weighted Lee–Yang and the Gaussian spectator

I directly opened Fröhlich–Rodriguez, [arXiv:1205.6643v1](https://arxiv.org/pdf/1205.6643), Theorem 1 and (2.1)–(2.4), PDF page 3. The two-atom even Ising prior has all required tail integrals and zero-free Laplace transform for positive real part. Nonnegative pair couplings satisfy the theorem. For strictly positive arbitrary real weights, set \(h_x=za_x\); zero weights follow by positive approximation and Hurwitz. Spin flip supplies the other half-plane. No integer-replica encoding of irrational weights is necessary.

For bounded \(Y=\sum a_x\sigma_x\), \(|M(z)|\le e^{\|a\|_1|z|}\), and evenness writes \(M(z)=H(z^2)\). Thus \(H\) has order at most \(1/2<1\). Hadamard factorization has genus zero, negative real zeros and only a constant exponential polynomial. Since \(M(0)=1\),
\[
 M(z)=\prod_j(1+b_jz^2),\qquad
 \sum b_j=v/2,\qquad \sum b_j^2=d/12.
\]
The empty product covers the zero variable. This argument applies on each finite graph before the free-volume limit. It does not assert absence of a Gaussian factor in a field limit.

I also directly read the weighted Ising statement and Proposition 13 with its product proof in [Newman–Wu's published paper](https://link.springer.com/article/10.1007/s00220-019-03453-0). Its general product permits a Gaussian exponential factor, consistent with the narrower bounded argument. Only these sections, not the whole paper, were imported. The directly read tool references are turn306view0, turn307view0 and turn313view0.

For three iid indices with probabilities \(b_j/\sum b\), the probability of any collision is at most \(3\sum b_j^2/(\sum b)^2\). Therefore
\[
 0\le(\sum b)^3/6-e_3(b)\le(\sum b)(\sum b^2)/2 .
\]
Multiplication by \(720\) gives exactly
\[
 0\le15v^3-EY^6\le15vd.
\]
Countably many zeros pass through nonnegative coefficient truncations. This uses the Gaussian spectator \(v\); it does not restore the withdrawn general formula with a lower actual Ising moment.

## RBR5. Absolute common-source sixth budget

At zero field, every nonvanishing proper cumulant partition of six formal labels has type \(2+2+2\) or \(4+2\). Hence
\[
 K_6=T_6-(W_6-S_6),\quad
 T_6=\sum_{\{i,j\}}G_{ij}U_4(\mathrm{rest}).
\]
There are fifteen terms in \(T_6\). Each perfect matching is counted three times in \(\sum G_{ij}W_4(\mathrm{rest})\), confirming the coefficient.

Both \(T_6\) and \(W_6-S_6\) are nonnegative; the latter follows from finite current pairing recursion, not a sign theorem for \(K_6\). With repeated physical sites, attaching a separate leaf to each formal label and then sending leaf couplings to infinity preserves the parent marginal and proves the same identities. The auxiliary leaf construction is not an application of the degree-six nearest-neighbor Schur constant.

Integrate all six labels against the same nonnegative array. The first positive term sums to \(15VD\); the second to \(15V^3-EX^6\le15VD\). Thus
\[
 \sum_{x_0,\ldots,x_5}\prod_jw_{x_j}|K_6(x_0,\ldots,x_5)|
 \le30VD.
\]
This proves BQR10 without polarization of a scalar bound into a false signed measure inequality. For \(A(S)=\sum_xw_x|K_6(x,S)|\) and \(a=W^2A/\lambda^3\),
\[
 \int a\,d\mu^5
 =\frac{\sum\prod w\,|K_6|}{W^3\lambda^3}
 \le C\delta,\quad \mu=w/W.
\]
The absolute value remains inside the root fold, as required for the later outside-index mean.

## RBR6. Root folding, four-edge paths and the logarithmic interpolation

For each fixed forbidden matching edge \(e\), the finite NK inequality bounds \(|K_6|\) by twice the avoid-\(e\) pairing sum. Fold the positive root coefficient first; only then minimize over \(e\). The resulting arbitrary nonnegative matching weights are \(F_iG_{jk}G_{lm}\), so the six-matching square lemma applies.

For clarity, its combinatorial premise is valid: two different intersecting perfect matchings on six labels share exactly one edge; a third avoiding that edge cannot meet both residual pairings on four vertices, since such two residual edges share a vertex. Thus every pairwise-intersecting family has a common edge. The heavy family at threshold \(\min_e\max_{M:e\notin M}b_M\) has no common edge and contains two disjoint matchings. The minimum avoid sum has at most twelve terms. This proves the factor \(144\), with no factorization assumption on the weights.

Two disjoint matchings form a six-cycle. Removing the root leaves four edges through the five feature labels. \(F_iF_j\le\lambda^2\) and four covariance envelopes give
\[
 a(S)^2\le C\sum_{\text{five-label paths}}\prod_{ij\in\mathrm{path}}k_R(i,j).
\]
This remains valid when some physical positions coincide; the matching graph is on formal labels.

Uniformly in its anchor,
\(\mu\{k_R(x,\cdot)>t\}\le Ct^{-2}\) for \(t\ge1\). Above the lattice maximum the event is empty; below it the ball count and \(\sup\mu\le CR^{-3}\) include the atom. For a tree-edge product \(Z_j\), integrating a leaf conditional on all other coordinates gives
\[
 P(Z_j>t)\le P(Z_{j-1}>t)
 +Ct^{-2}E[Z_{j-1}^2;Z_{j-1}\le t].
\]
Induction and truncated layer cake yield
\(P(Z_j>t)\le C_jt^{-2}(1+\log t)^{j-1}\). A finite union over paths then gives
\[
 P(a>t)\le Ct^{-4}(1+\log t)^3,\quad
 E[a^2;a>M]\le CM^{-2}(1+\log M)^3 .
\]
The low part is at most \(M Ea\le CM\delta\). Put
\(M=\delta^{-1/3}(1+\log(1/\delta))\) for small \(\delta\). Both terms are at most \(C\delta^{2/3}(1+\log(1/\delta))\). The uniform second moment treats \(\delta\) away from zero, and positivity treats a formal zero value. Restoring weights gives precisely \(A_5\le CW\lambda^6\omega(\delta)\). There is no hidden removal of its endpoint logarithm.

## RBR7. Six-cycle square sums include every lattice contact

The convolution claim BQR16 is valid uniformly in the positions, including positions far from the source center. One explicit check is to write \(k_R\le1+j_R\), where
\[
 j_R(x,z)=R^{3/2}(1+|x-z|_\infty)^{-3/2}
                 \mathbf1_{\{|x-z|_\infty<R\}}.
\]
Its \(\mu\)-row integral is uniformly bounded. For the singular product use \(\mu_z\le CR^{-3}\), canceling the two factors \(R^{3/2}\). If \(D=|x-y|_\infty\) lies between two and \(R\), each endpoint ball of radius comparable to \(D\) costs a constant, as does the comparable-distance region. Annuli of radius \(\rho\) from \(D\) to \(R\) each cost a constant, giving \(1+\log(R/(1+D))\). For \(D\le2\), the atomic inner bin costs a constant and the rest gives the same logarithm. For \(D\ge R\), endpoint/complement splitting and the row bound suffice.

The logarithm squared is uniformly integrable under \(\mu_x\mu_y\): the dyadic bin of radius \(R2^{-m}\) has mass at most \(C2^{-3m}\), and its logarithm is \(O(1+m)\). At the terminal atomic bin the same estimate gives \(O(R^{-3}\log^2R)\).

On finite cutoffs, the symmetric matrix \(K_{xy}=\sqrt{\mu_x}k_R(x,y)\sqrt{\mu_y}\) has uniformly bounded operator norm by weighted Schur. The convolution estimate proves \(\operatorname{Tr}K^4\le C\). Since the eigenvalues are real, \(\operatorname{Tr}K^6\le\|K\|^2\operatorname{Tr}K^4\le C\), without asserting \(K\) is positive semidefinite. Nonnegative cycle sums pass monotonically to all sites. NK's six-cycle domination and the factor \((\lambda/W)^6\) now give \(A_6\le C\lambda^6\), with all repetitions retained.

## RBR8. Inside-feature contact identity and weights

Differentiate \(\partial_i^2\log Z=1-(\partial_i\log Z)^2\) in the four other labels at zero field. Only odd \(1+3\) splits survive; both orders appear. Therefore
\[
 K_6(i,i,j,k,l,m)
 =-2\sum_{a\in\{j,k,l,m\}}G(i,a)
       \kappa_4(i,\{j,k,l,m\}\setminus a).
\]
The factor and sign are correct. Squaring the finite sum, then the five possible choices of repeated source site, costs only a constant. The five feature weights remain \(w_iw_aw_jw_kw_l\). Thus
\[
 A_{\rm in}\le C\sum_iw_i
   \left(\sum_aw_aG(i,a)^2\right)
   \left(\sum_{j,k,l}w_jw_kw_lU_4(i,j,k,l)^2\right)
 \le CR\lambda^4.
\]
There is just one \(w_i\), because that site was already in the feature. The unrestricted upper sums retain all physical coincidences; no extra inclusion probability is inserted.

## RBR9. Signed regression and all Bernoulli strata

On each full good mask, \(b=(I+C_B)^{-1}F_B\) may have signs. The absolute Neumann envelope and \(F_i\le\lambda\) give \(|b_i|\le\lambda/(1-q_0)\). Split \(t_S=\kappa_6(Y_1,S)\) into the direct root fold, outside regression indices, and indices already in its five-site feature. Pay the three-part square inequality before dropping the good indicator.

After conditioning only on the five distinct feature bits, all outside bits remain independent. The exact outside square is its squared mean plus \(\sum\pi_\ell(1-\pi_\ell)|K_6(\ell,S)|^2\). This gives:

| Contribution | Bound before geometric substitution | Bound afterward |
|---|---|---|
| Direct source | \((\alpha/\lambda)^5A_5\) | \(C\alpha^5V\omega(\delta)\) |
| Outside mean | \(\lambda^2(\alpha/\lambda)^7A_5\) | \(C\alpha^7V\omega(\delta)\) |
| Equal outside index | \(\lambda^2(\alpha/\lambda)^6A_6\) | \(C\alpha^6\lambda^2\) |
| Source already in feature | \(\lambda^2(\alpha/\lambda)^5A_{\rm in}\) | \(C\alpha^5R\lambda\) |

An equal outside index carries its one additional probability, not its square. An inside index carries no new probability beyond the five feature inclusions. Random optimizer coefficients were bounded pointwise and were not factored out of an expectation as independent quantities. This establishes BQR20–21 in the actual unconditioned mask law.

## RBR10. Complete cubic elimination and the fifth Schur bound

The DSS pin majorant on the actual full good marginal has both row and column sums at most \(q_0<1\), including further pins inside that same mask. Common-clock maximal heat-bath coupling contracts Hamming distance at rate \(g_0=1-q_0\). A finite nonconstant eigenfunction has a nonzero Hamming-Lipschitz seminorm, so the reversible spectral gap is at least \(g_0\). Nothing requires \(q_0\le1/2\) or a sparse effective observed Hamiltonian.

The formal squarefree Appell numerator divided by its same-law expected numerator has centered nonempty coefficients and exact half difference
\(\partial_iA_S=\mathbf1_{\{i\in S\}}A_{S\setminus i}\).
The moment denominator is fixed under a spin half difference. Extracting a squarefree coefficient removes all other occurrences of that variable. Iterating the same Poincaré inequality gives
\[
 \|\mathcal A_dc\|^2\le d!g_0^{-d}\sum_Sc_S^2.
\]
These are synthesis bounds, not orthogonality of degrees. The auxiliary-target generating identity gives \(E[Y_1A_S]=\kappa_6(Y_1,S)\) for \(|S|=5\).

Let \(u_3=(P_3-P_1)X\), and \(Y_3=X-P_3X\). Since \(\sigma_S-A_S\) is lower odd degree and \(Y_3\) is orthogonal to it,
\[
 r_{5,S}=E[Y_3\sigma_S]
 =t_S-E[u_3A_S],\qquad
 \sum_S|E[u_3A_S]|^2\le120g_0^{-5}\Delta_{3,B}.
\]
The latter is the adjoint synthesis bound on the same mask. This retains the complete cubic correction; it does not identify it with a raw sixth cumulant or give a separate fifth-strength bound.

DS1–15 give the complete highest coefficient Schur lower bound \(c_*^5I\), \(c_*=2^{-7}e^{-12\beta_c}\), after minimizing every lower raw degree. The conditional original-graph allocation proof applies to observed marginals and is independent of effective observed degrees. Hence
\[
 \Delta_{5,B}\le2c_*^{-5}
 \left\{\sum_St_S^2+120g_0^{-5}\Delta_{3,B}\right\}.
\]
Zero-field parity justifies the use of \(P_3\) in place of \(P_4\) on the odd target, while the actual Schur quotient still eliminates all lower degrees. Masks with fewer than five sites cause no exception.

## RBR11. Combination, strength uniformity and limits

Pay the bad-mask variance cost once for the whole \(\Delta_3+\Delta_5\), which is between zero and \(V\). Insert the unconditional SB cubic bound, BQR21 and the full fifth Schur estimate. The two contact remainders satisfy
\[
 \frac{\alpha^6\lambda^2}{\alpha^3V}
 \le C\alpha^3\lambda/W\le CR^{-1},\quad
 \frac{\alpha^5R\lambda}{\alpha^3V}
 \le C\alpha^2R/W\le CR^{-2}.
\]
The direct/mean terms give \(C\alpha^2\omega(\delta)\), and the bad-mask probability gives \(CR^{-1}\). Thus
\[
 \frac{\Delta_{51}}{\alpha^3V}
 \le C\{\delta^{2/3}+\alpha^2\omega(\delta)+R^{-1}\}.
\]
For \(0<\delta\le1\), \(\omega(\delta)\ge\delta^{2/3}\) and
\(\omega(\delta)\le C_\eta\delta^\eta\) for every fixed \(0<\eta<2/3\).
All scale thresholds come from SQ geometry or the far-row condition, not division by a variable lower strength. The theorem is uniform for every \(0<\alpha\le\alpha_0\), including arbitrarily fast decreasing schedules.

The limiting construction is valid in the stated order. First fix finite magnetic and observation supports, \(R,\alpha\), and take free outer exhaustion. The original infinite covariance still defines the probabilities and sufficient good rule; finite covariance is entrywise smaller. Current identities, DSS/gap and DS apply in the finite original graph. Finite-site moments and nonsingular Grams pass projections through the limit. Remove the magnetic cutoff by its deterministic \(\ell^1\) tail; all fixed moments and projections converge. Nonnegative tensor sums pass monotonically. Only in the resulting original infinite state apply SQ and full Gaussian geometry. Finally couple increasing observation windows to one complete mask, whose finite realization eventually stabilizes. Projection gains are dominated by \(V\), with no bound on optimizer coefficient moments needed. Scale variation and arbitrary permitted strength schedules come afterward.

## RBR12. BR compatibility, attribution and remaining gap

Define \(H_m=\sum_{k=0}^m(k+2)q(k)\), as in BR. On the same SQ record \(n\), \(R=\lfloor n/16\rfloor\), \(h=q(n)\), the axial bound gives
\[
 H_m\le Ch(R+1)^{3/2}\sqrt{m+1},\quad
 H_R\ge ch(R+1)^2.
\]
For \(1\le m\le R\), \((m+1)/(R+1)\le2m/R\), proving \(H_m/H_R\le C\sqrt{m/R}\). Thus the existing SQ radii satisfy BR's abstract regularity assumption. This does not identify the independently defined lists of strict records or assert their intersection.

BR is a bulk Gaussian-mask theorem despite its filename. Its compact-target conclusion additionally uses the positive-source PC comparison and fixed positive-core variance comparison, then recomputes the target's signed regression; it does not order optimal gains under pointwise source domination. The BQR theorem is still Gaussian-target quintic only. I did not newly reread every source in BR's PC/MS/PL dependency chain, and no compact-target quintic or fresh PC theorem is adopted here.

The sixth source-first cut has credited peer FS and own NK ancestry; the full same-mask cubic-correction closure is the already published AP/QF/FI mechanism. The new content reviewed here is the common-source absolute sixth budget, its logarithmic SQ interpolation, and the cycle/contact sums combined with that complete closure. Historical BQ checker values are not evidence used in this review.

A vanishing Binder ratio along these same SQ scales forces the normalized complete quintic gain to vanish. This is an upper implication, not positive gain or positive amplitude. It gives no summable unbounded-degree tail, full posterior approximation, CP17, fixed-power full-grid convergence or special conformal covariance. These limitations are material and are accurately retained in the author manuscript.

