# Root review of higher insertion and full-current conditioning

Reviewer: root, independent Ising unit 3.3.2, batch 17, 2026-10-07 UTC. Mathematical checkpoint: 24ec79bc14b0d014a86616548f0d9550ccb45df8. The complete final higher-insertion manuscript, HI1–HI44, and the complete full-current boundary-source manuscript, CP1–CP16, were read and reconstructed. The author source ledger and the independent flow-branch CP review were also read. Repository source files stayed read-only during review.

The inspected HI manuscript has SHA256 05eaf7ffb0337ecf20378995376558c5a357cc4e668c2649f2d5f71c8b41aba1 and Git blob b44260b1e272456b0bb331259c4a99cf83910e08. The inspected CP manuscript has SHA256 a05db79495e7d3fa7b8535cd67764470e71dab5e368f2843149492f64aca0f2c and Git blob c409a10e3dc66e9f5a43d6a271b9a6dbdec89108. These identities record the text reviewed; they do not certify its mathematics.

## 1. Verdict and division of claims

**Pass with the manuscripts' stated boundaries.** HI proves the fixed-order chain-mass theorem, the full colored insertion identity, the exact multi-hole component formula, the negative finite component record, and the collision subtraction. The inverse-square logarithmic exterior comparison is a conditional consequence of HI43. HI43 is not proved.

CP proves an unconditional actual-current theorem: after revealing all internal integer counts, the source set of the true exterior conditional law has order of the boundary area with exponentially high probability. This applies to the prescribed critical free state. It concerns the exact conditioning operation used in the theorem and does not imply that every new port has a macroscopic arm or belongs to the original sourced component.

No result here determines the critical exponent, a fixed pure-power amplitude, uniqueness of the full field law, a persistent non-Gaussian witness, or the final OS and Möbius conclusions.

## 2. The inherited quadratic input and scale geometry

The root reread the complete archived quadratic source-comparison proof, including its original one-target component identity, full labeled exterior switch, ordered double insertion, same-scale bound, positive gain, exact chain mass, normalization, and finite-graph passage. Its original source is preserved at the earlier checkpoint in input/batch15-peer-3.3.3-quadratic-annular-source-comparison.md. The quantitative tail is the separately retained batch16 result in quantitative-annular-deficit.md.

The marker sets are deterministic, chosen from the original critical correlations and the common far endpoint. They are the same for both roots. Every finite calculation nevertheless uses that finite graph's own source correlations and partition functions. In particular the identity \(E_\Gamma U_k=1\) is exact; an infinite critical normalizer has not been inserted into a finite expectation.

For the critical deterministic link,
\[
T_x(k,z;l,w)=
\frac{G(x,p)}{G(z,p)}\frac{G(z,w)}{G(x,w)},
\]
the admissibility inequality bounds the first ratio from above. It does not require a far-endpoint gradient theorem. The outer annulus gradient bounds the second ratio after the fixed geometric thinning keeps both shifted arguments in its enlarged regular annulus. Thus
\[
0<T_x\le1+C2^{-(l-k)}.
\]
The exponent uses the rank difference of selected scales. It does not use a potentially sparse difference of raw dyadic labels as if every label were present. All near roots are inside the innermost admissibility range.

The previously proved same-scale estimate and two-chain mass give HI4. The older quadratic proof establishes them by finite switching and coefficient bounds before free exhaustion. No convergence of a nonlocal two-current occupation variable is necessary.

## 3. Reconstruction of every fixed-order chain mass

The exact two-chain coefficient identity gives
\[
\frac2{L^2}\sum_{k<l}E_{\delta_k\otimes\delta_l}T_x=c_{x,2}.
\]
The distinction between \(c_{x,2}\) and \(q_{L,2}=1-1/L\) matters. Together with \(c_{x,2}=1+O(1/L)\), it implies that the signed sum of \(E(T_x-1)\) is \(O(L)\). The pointwise upper estimate separately bounds the total positive part by \(O(L)\). Using
\[
|t-1|=1-t+2(t-1)_+
\]
then gives the absolute two-link budget HI13. No lower pointwise estimate on the far-source ratio is silently substituted.

For each increasing \(r\)-tuple, the chain coefficient is exactly the product of its independent marker probabilities and its \(r-1\) adjacent link factors. All intermediate far correlations cancel in this factorization. Product telescoping costs at most \(D^{r-2}\) times the sum of adjacent absolute errors. A fixed link can be adjacent in at most \(\binom{L-2}{r-2}\) increasing \(r\)-tuples. The coefficient \(r!/L^r\) consequently turns the \(O(L)\) link budget into \(O_r(1/L)\). Finally,
\[
1-q_{L,r}\le r(r-1)/(2L)
\]
gives HI8. This proves every fixed order, with no uniform claim when \(r\) grows with \(L\).

For the near-root comparison, the raw chain weight contains \(G(x,p)^{r-1}\). Its ratio at \(x'\) and \(x\) is the common factor
\[
[G(x',p)/G(x,p)]^{r-1}
\]
times \(1+O_r(|x-x'|/m)\). The same common factor occurs in the ratio of their total masses and therefore cancels after each measure is normalized by its own mass. The terminal constituent law \(\mu_{z_rp}\) is identical in the two mixtures. This proves the complete-current mixture TV bound HI9, hence any exterior projection of it. It does not require a separate rate for \(G(x',p)/G(x,p)\).

## 4. Colored insertion and the outer error

The observed variable is a function of the retained individual color's exterior integer counts. It is not a function of the total current. The finite switch uses a labeled subcurrent whose boundary is the new source pair and which contains every observed strand. Toggling this subcurrent transfers the observed counts from the original first color to the retained second color. Source partition functions give exactly the displayed factor \(b_i\).

The good subcurrent exists whenever the other color's short source component remains inside the observation box. Take the whole retained color and add the sourceless components of the other color touching an observed edge. The added components may intersect the retained color; their even boundary is what matters.

At each recursive stage, the actual auxiliary pair-current law is split into a fresh vacuum law plus the explicit signed difference \(J\). Only the fresh-vacuum base is inserted again. This yields precisely the prefix sum in HI21. It does not replace every auxiliary color by an independent vacuum under a fictitious common total.

Removing the good-event restriction costs each omitted nonnegative term at most the same source-tail quantity, so their difference pays that quantity once. This is the full colored identity inherited from the quadratic proof. At \(F=1\), ordinary switching removes the restriction exactly and the error is zero.

The strict-order sum of the \(i\)-th prefix error has \(r-i\) unused marker sums, each costing at most \(B_x\). The count of unused increasing indices is bounded by \(L^{r-i}/(r-i)!\). Converting the prefix sum to \(c_{x,i}\) gives the binomial coefficient in HI23:
\[
\rho_M^\Gamma(N)\sum_{i=1}^r\binom ri c_{x,i}^\Gamma B_x^{r-i}.
\]
All quantities in this finite expression belong to one graph. Only after fixed-parameter free exhaustion are the original critical bounds \(B_x\le CM^2\), \(B_x\ge1\), and \(\rho_M(N)\le CM^3/N\) inserted. The resulting fourth-order cost is \(CM^9/N\). Retaining the quadratic cost \(CM^5/N\) at order four would be wrong.

## 5. Exact multi-hole difference and the negative record

With the retained color fixed, a complete union component record determines the auxiliary crossing counts to be zero. Its auxiliary inside sources are empty whenever both required source vertices lie outside. The ratio of the two record probabilities is therefore the actual deleted correlation divided by the original one. If the record removes a required source, its augmented weight is zero. This gives HI25 without dividing by an infeasible partition function.

Inclusion-exclusion applies to the union of the complete components containing the unhit target vertices. Multiple targets in one component must be grouped before counting signs. The alternating sum over nonempty subsets of targets in one component is \(-1\), yielding exactly HI26. When all targets already meet the root, the difference integrand is zero; the special convention \(H_0=0\) is required.

For the square \(b,v,a,w\) with a free leaf at \(b\), the two source paths have weight \(t^2\) each and the vacuum polygons have weights \(1,t^4\). Deleting either intermediate vertex leaves one length-two path; deleting both disconnects the sources. The leaf factor cancels. Thus the displayed record has
\[
H_2=1-\frac{t^2+t^2}{2t^2/(1+t^4)}=-t^4.
\]
The specified retained and vacuum integer records have positive probability. This is a rigorous homogeneous finite-graph obstruction to a pointwise nonnegative-record argument at every positive coupling, including the numerical value \(\beta_c\).

The manuscript correctly does not infer negativity after the remaining vacuum and retained-color records are averaged. The example does not disprove the all-\(r\) Hamiltonian-chain bound mentioned by the primary, and it does not assert that this same fixed finite record occurs as stated in the infinite critical model.

The peer two-source deletion/Hölder theorem uses a different hole law. Its one-hole probability, source normalization, and independent second probe do not identify the several holes from one retained-color union in HI27. Root's separate peer audit also found the same Hölder inequality already in own-unit gaussian-pinning-residual.md, AT2–AT6, with its earlier review. That inequality is not counted as a new premise or used to erase the signed record.

## 6. Collision subtraction and the conditional rate

The exact cubic and quartic partitions in HI33–HI34 were checked with all multiplicities. The elementary symmetric mean inequality gives
\[
\frac{r!}{L^r}e_r(U_1,\ldots,U_L)\le q_{L,r}U^r.
\]
Since \(E_\Gamma U=1\) and every finite-volume \(U\) is bounded, Jensen yields the positive collision mass lower bound \(1-q_{L,r}\). This is a lower bound on the actual auxiliary positive measure; it is not a lower bound on the desired exterior response.

For sampling without replacement, a fixed \(j\)-subset occurs in \(\binom{L-j}{r-j}\) of the \(r\)-subsets. Dividing by \(\binom Lr\) gives exactly the binomial coefficients in \(1-W_r=R_r\). The rescaled chain mass is \(c_{x,j}/q_{L,j}\); omitting this correction would leave an order-\(L^{-1}\) term unaccounted for.

Substituting the full colored identities gives HI40–HI41 with the displayed signs. The chain-mass terms, multi-target gains and centered product \(R_r\) all remain. At the constant test their combined mass is zero, but that supplies no variation estimate.

Root requested an explicit scale-independent quantifier for HI43. The final text states the existence of one \(C_*\) independent of the geometry, selected marker sets, roots, far endpoint and finite exterior projection. With that unproved premise, the chosen powers satisfy
\[
M/2\ge m^3,\qquad
|x-x'|/m\le C N^{-3/200},\qquad
M^9/N\le N^{-1/4},
\]
and \(L\ge c\log N\). This proves the conditional HI44, whose three terms are integrable against \(dN/N\). Its smaller near-root window is explicit; it is not reported as an unconditional improvement over the batch16 quadratic theorem.

## 7. Full-current conditioning

The factorization of the complete integer weight gives the conditional law
\[
\mu_A^\Gamma(n_{\mathrm{out}}\mid n_{\mathrm{in}}=k)
=\mu_{A\triangle\partial k}^{E_{\mathrm{out}}},
\]
with the actual positive source partition function and every crossing edge retained. Strict interior source bits disappear because all their incident edges were revealed. This identifies the relevant conditional family before any mixing theorem is considered.

The selected \(R(2R+1)\) plaquettes are genuinely vertex-disjoint, lie in the required box, and each contains exactly one revealed edge. The parity marginal sums every integer multiplicity and has weight \(t^{|\eta|}\). Conditional on the finite cycle-toggle orbit, the selected toggles are independent and both outcomes have probability at least \(t^4/(1+t^4)\). No unconditional current association is used.

Each toggle flips the two selected interface bits. If they disagree, a source remains for both outcomes; if they agree, one outcome creates two sources. Indicators of at least one source in each disjoint pair are therefore conditionally independent with a uniform positive success probability. The exponential Markov calculation has coefficient \(1/2-e^{-1}>1/8\), exactly as in CP15.

The lower bound is of order \(R^2\); the deterministic upper bound is \(|\partial\Lambda_R|=24R^2+2\). This justifies the area statement. Local count convergence on a countable discrete coordinate space passes the event to the prescribed critical free current. For a positive-probability record, ratios of convergent joint cylinder probabilities identify the deleted-domain conditional law. Zero-probability records are not conditioned upon. The optional IIC passage keeps \(R\) fixed before sending the distant endpoint to infinity.

Microscopic crossing loops can create these ports. The theorem does not assert their connection to the original root or macroscopic persistence. It invalidates the direct substitution of a fixed-source-count unconditioned theorem into this particular full-count conditional law; it leaves other explorations and integrated many-source arguments available.

## 8. Reading and verification scope

Root freshly read both complete manuscripts, the complete archived quadratic comparison, the complete CP interaction review, and the author source/search record. The prior quantitative tail and critical local-current constructions are retained previously audited inputs. The primary Aizenman–Duminil-Copin v4 component lemma and complete two-hit proof were reopened, including the explicit statement after A.11 that its proof does not extend to more than two steps. The current branch separately records fresh full Panis v1 §5 and ADC Proposition 6.6 reading; root does not relabel that separate reading as its own.

The exploratory Python script was read but not rerun by root. Its ledger reports attempted finite floating-point searches, skipped infeasible sectors, and no certified negative averaged gain. Exact trial-validity counts were not recorded. The search supplies no theorem evidence. The square calculation and the CP cycle proof are analytical and use no count cutoff or numerical critical value.

This review establishes analytical agreement with the stated auxiliary results and their limits. No formal proof assistant, infinite-volume numerical test, or resolution of the original proposition is claimed.
