# Review of source parity and response transport

Research date: 2026-10-08.

**Verdict: PASS.** The four complete actual source files below were read and independently reconstructed, including every numbered equation, the additional equation (3a) in the source-pair note, and all limiting and scope qualifications. No correction is required.

| Reviewed source | SHA-256 |
| --- | --- |
| [parity-source-pair-floor.md](parity-source-pair-floor.md) | `3c65c97d994b1c11e01c3a6cb23700a69f7ca73f6da807d0fb57011d0cd0aa55` |
| [parity-quartic-bond-identity.md](parity-quartic-bond-identity.md) | `af2067e2b108f84dfcd4260114b8ac16f94086e3b67fa4e17450d0d08060c7c5` |
| [parity-moment-transport-obstruction.md](parity-moment-transport-obstruction.md) | `e378c388598811de105ab053525d7062e721129ecd0c7ca812c6695e9f0496b9` |
| [parity-pair-determinant-transfer.md](parity-pair-determinant-transfer.md) | `502027a09646aaff70cb20ce9e1558a58e93874beb5733b920cbca4ca4fdfcba` |

The packet proves a polynomial excess at the original source pairs and an exact refinement of the physical bond identity. Its comparison-law construction and continuum calculation identify limitations of particular transport arguments. Neither supplies an actual polynomial response floor in the source-excluding collar. The product lower bound recovered from the quartic identity is the already established deletion bound, not a new lower estimate.

## Source pair

All thirteen numbered equations and (3a) in the source-pair note pass. The normalized weights retain the four independent source sums, and the source law is always the original \(\mu_R\). Compact separation gives both the \(O(R^3)\) support counts and the positive macroscopic distance between different supports.

For a fixed tuple, the two clock characters in (5) have the stated signs and factors of one half. Multiplication by the doubled character at the first two source sites reverses precisely those two clock charges. Thus

\[
\operatorname{Cov}_{\rm clk}(f_{abcd},h_{ab})
=B+C-(1+G_{ab}^2)c_{abcd}.
\]

GKS gives \(H\ge A\), equivalently \(B+C\ge2c_{abcd}\), proving (7). Ginibre positivity permits discarding all other source tuples when the probe pair is fixed. The posterior \(\nu_R\) is the exact accounting probability \(\omega_Rc_{\boldsymbol x}/\bar c_R\), not a replacement for the original smearing. This reconstructs (9), including its factor \(G_{ab}^2\).

Conditioning one physical spin bounds \(G_{ab}\) by \(g_*:=\tanh(6\beta_c)<1\) for distinct sites. At the actual critical endpoint, the retained lower propagator estimate and the bounded diameter of the source union give \(G_{ab}^2\ge cR^{-4}\). Summing (9) and using normalization of its posterior marginal gives the total \(cR^{-4}\) excess; dividing by at most \(CR^6\) probe pairs gives the maximum bound \(cR^{-10}\). Dividing (9) by its positive propagator factor before summing gives (3a) with the exact lower constant \(1-g_*^2\).

The original-weight estimate (11) also checks. With \(v_{ab}=\rho_1(a)\rho_2(b)\), the source-star input gives \(k_{ab}\ge cR^{-6}\). The upper propagator bound, separation, and \(c_{abcd}\le(B+C)/2\) give \(\bar c_R\le CR^{-2}\). Hence the lower factor in (12) is \(R^{-4}R^{-6}/R^{-2}=R^{-8}\), followed by \(\sum v_{ab}^2\ge cR^{-6}\). This yields exactly \(cR^{-14}\).

Equation (13) is explicitly an unproved sufficient transfer statement. The three-site example shows only that Walsh positivity and finite energy alone do not imply it. No positive-coupling bond comparison is applied to an absent long edge.

## Quartic bond identity

All six equations pass, including the final inline normalization of \(B_e\). Expanding the original four independently smeared clock factors gives the two negative single-replica terms and the six positive mixed terms in (1). GKS applies to each independently weighted pair-energy covariance \(A_{ij,e}\).

In the centered product

\[
\mathbb E\bigl[F_R(E_e(\sigma)-G_e)(E_e(\tau)-G_e)\bigr],
\]

each single-replica term vanishes. The six mixed terms count the three unordered pairings twice, giving \(\widetilde B_e/2\). Expanding the same centered product as a covariance proves \(Q_e-2G_eC_e=\widetilde B_e/2\), with no omitted normalization term.

The identities \(\partial_{J_e}\log D_R=2C_e/\bar c_R\) and \(\Delta_e=G_e^2Q_e/\bar c_R\) therefore give

\[
\Delta_e=G_e^3\partial_{J_e}\log D_R
+\frac{G_e^2\widetilde B_e}{2\bar c_R}
=G_e^3\partial_{J_e}\log D_R+\frac{G_e^2B_e}{D_R}.
\]

The last equality uses \(D_R=2A_R\bar c_R\) and \(B_e=A_R\widetilde B_e\); both are correct for the original independent smearings. Positivity of the remainder proves the upper comparison \(\partial_{J_e}\log D_R\le\Delta_e/G_e^3\). The lower comparison retains the proved doubled-character Gram inequality. Positive physical edge coupling ensures the needed positive \(G_e\), uniformly on the stated cooling interval.

Combining the exact remainder with \(Q_e\le2\coth(2J_e)C_e\) yields

\[
\partial_{J_e}D_R\ge
\frac{B_e}{\coth(2J_e)-G_e}.
\]

The actual [deletion comparison](../work/clock-response-comparison.md#deletion-response), including its equations (12)–(14), was read directly. Its coefficient \(R_e=\tanh(2J_e)/(1-G_e\tanh(2J_e))\) is exactly the reciprocal denominator above. The new interpretation and upper comparison do not change the provenance of that older product lower bound.

## Comparison law

All twenty-one equations in the moment-transport obstruction pass. The reference is the actual infinite-volume critical four-replica parity law. Conditioning the four replicas outside one site bounds each conditional spin mean by \(g_*\), so either parity value has probability at least \(\ell_*=(1-g_*^4)/2\). The tower property preserves this bound when conditioning only on the other parities. Successive conditioning then proves \(\kappa_A\ge\ell_*^{|A|}\), including conditioning on the entire parity complement.

The factor \(2^{-|A|}\) in \(\Psi_A\) is essential and correct. Disintegration cancels \(\kappa_A\), leaving uniform Walsh orthogonality on \(A\). The surviving conditional character is \(\chi_{T\setminus A}\), whose reference mean is \(q_{T\setminus A}^4\). This gives (5), and hence normalization, positivity under (6), and every nonnegative Walsh excess in (8). The bound is independent of any outer volume.

For a source tuple, the critical upper propagator and four-point bounds give \(G_{ij}=O(R^{-1})\) and \(q_S=O(R^{-2})\). The identities \(f_qh_S=f_q\) and \(\langle f_qh_A\rangle-c_q=q_S-G_{ij}G_{kl}\) follow from the same clock algebra as the source-pair note. They verify the actual tuple anchors used in (10)–(11).

The quartet correction is nonnegative uniformly for large \(R\): GKS gives \(q_S\ge G_{ij}G_{kl}\), so the sum subtracted from \(q_S^2(1-q_S^2)\) is at most \(q_S^2\sum_{i<j}G_{ij}^2\). The remaining bracket tends to one. Thus all seven perturbation amplitudes are nonnegative, the six pair amplitudes are \(O(R^{-2})\), and the quartet amplitude is \(O(R^{-4})\). Together with the fixed-cardinality finite-energy bounds, this proves the uniform \(O(R^{-2})\) likelihood perturbation.

The Walsh formula verifies all three parts of (16) exactly. A given source pair receives just its specified amplitude. The quartet receives the six complementary-pair contributions plus the selected correction, giving \(q_S^2\). Every nearest-neighbor pair receives zero excess because, at large scale, it contains none of the six distant source pairs and cannot contain the quartet. This last assertion holds for every physical lattice edge, including all of \(W_R\).

The mixture weights \(w_q=\omega_Rc_q/\bar c_R\) are precisely the actual source posterior weights. Averaging the comparison laws with these weights retains the exact formula (19), the latent quartet identity (20), and zero nearest-neighbor excess. For probes in the first and second supports, the coefficient \(\alpha_{ab}\) is the posterior marginal in the genuine source-pair lower bound. Thus the construction reproduces the lower anchors used by the proposed transport inference, including their unchanged-profile weighted versions.

The critical lower propagator bound and GKS give \(q_S\ge cR^{-4}\), so the latent quartet excess is at least \(cR^{-8}\). The latent pair excess has scale at least \(cR^{-4}\). These are critical lower statements. The positivity, identities, and upper bounds also hold at the stated cooled baselines, whose correlations are dominated by the critical ones; no polynomial cooled lower anchor is asserted.

Finally, \(\mathbb E_\pi r_q=1\) and \(\log r\le r-1\) imply \(D(\widetilde\mu_q\Vert\pi)\le\mathbb E_\pi(r_q-1)^2\le CR^{-4}\). The joint entropy is the posterior average of these quantities, and marginalization can only reduce it. Uniform likelihood bounds pass through the mixture. A lift whose density depends only on parity retains the vacuum conditional spin law and has exactly the same entropy. This verifies all factors and directions in (21).

The comparison laws are not the actual Gram source laws. They reproduce the specified consequences of that source construction, not its full moment formula or its physical response identity. Their zero bond excess therefore proves insufficiency of those listed moment, support, and entropy data; it is not an Ising-source counterexample to a stronger transport theorem.

## Determinant transfer

All ten equations pass. In the finite double-current law with source sets \((\{a,b,u,v\},\varnothing)\), each component contains an even number of marked vertices. The all-connected event and the three pair partitions exhaust the possibilities, while unmarked components remain unrestricted. Switching gives \(A=m_0+m_{ab}\), \(B=m_0+m_{au}\), and \(C=m_0+m_{av}\). Consequently

\[
\operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v)
=m_{au}+m_{av},\qquad
G_{au}G_{bv}-G_{av}G_{bu}=m_{au}-m_{av}.
\]

Nonnegativity of the masses proves (5). If the four-point function is zero, GKS makes the products zero as well, so the unnormalized argument remains valid without division.

For the original source-excluding probe, all four vertices are distinct. Averaging (5), then applying the triangle inequality, gives (7). The independent source weights factor the signed average exactly into the determinant of the two smeared propagators. Multiplying the nonnegative inequalities and summing the three unordered pairings proves (8). It keeps both determinants in each product; one inside–outside determinant alone is insufficient.

The Newton calculation is exact as a separate continuum calculation. For \(a=|z|<r\), direct angular integration gives

\[
\frac12\int_{-1}^{1}\frac{dt}{\sqrt{r^2+a^2-2ra t}}=\frac1r,
\]

with the same value at \(a=0\). Integrating against each radial annulus profile proves (9). Its potential is constant in the inner collar, so every outside–outside determinant in (10) vanishes. Every pairing product in (8) includes such a factor, independently of the first profile's potential.

This calculation does not identify the Newton kernel with the actual lattice Ising propagator or impose radial profiles on the original task. It demonstrates that the stated propagator envelopes and geometric separation do not by themselves prevent cancellation in this determinant certificate. The current covariance retains the sum of two masses, whereas the determinant retains their difference; no reverse comparison or positive polynomial collar bound follows.

## Limit and scope

The finite Ising and clock identities use the original nonnegative weights and pass through fixed-scale free exhaustion as bounded local expectations. Source and probe sums are finite at that scale. Division by the limiting source mean occurs only after its positivity is established, and the critical lower propagator estimates are not asserted uniformly near finite-box boundaries.

The conditional perturbation is constructed directly over the actual parity vacuum using finite-energy conditional probabilities. It requires no infinite outward partition function or interchange of growing scale with volume. The continuum determinant diagnostic has a separate, explicit reference kernel.

The source-pair excess, exact quartic identity, comparison-law obstruction, and determinant certificate all pass with their stated scopes. The packet leaves the actual far-pair-to-collar transfer open. This review changes no proof source, canonical file, navigation file, or commit and uses no script or numerical scan.

## Outside-source marginal addendum

**Verdict: PASS.** The new paragraph and equation (22) in [parity-moment-transport-obstruction.md](parity-moment-transport-obstruction.md) were read and independently checked, including the collar, parity-site, and cooled-baseline qualifications. This is a scoped audit of that addition; the complete earlier mathematical snapshot remains recorded above at SHA-256 `e378c388598811de105ab053525d7062e721129ecd0c7ca812c6695e9f0496b9`. The updated whole source has SHA-256 `03fd0198908e5cf4e7efb2cd8ccc8087607804e5ef4fffdce6a7a65608e75bfd`.

For each nonempty perturbation set \(A\), conditional disintegration cancels its actual conditional probability in \(\Psi_A\). The remaining uniform average of \(\chi_A\) is zero, proving \(\mathbb E_\pi[\Psi_A\mid\sigma(p_{A^c})]=0\). Every such \(A\) lies in the finite union \(\mathcal S_R\) of the original positive-weight source sets. Therefore \(\mathcal F_{\mathcal S_R^c}\subseteq\sigma(p_{A^c})\), and the tower property gives zero conditional mean on the complete outside-source parity sigma-field. This holds for the full sigma-field, not only for finite cylinder tests.

Each tuple comparison density consequently has conditional expectation one on \(\mathcal F_{\mathcal S_R^c}\). The actual posterior weights used to mix those densities are deterministic numbers at the fixed background and sum to one. Their mixture also has conditional expectation one. Multiplication by any bounded outside-source parity observable and integration proves both formulations of (22).

The original collar is separated from the source supports; in the sufficiently large-scale regime of the construction, its parity observables and the endpoint parities of its window edges are outside \(\mathcal S_R\). They therefore have exactly their vacuum distribution under the comparison law. Any parity-site limit tested entirely outside those supports retains its finite-scale laws and hence its existing limit. This conclusion concerns the comparison parity measure only. It does not establish equality of spin marginals or equality between the actual Gram source law and the vacuum.

At each prescribed cooled baseline, the conditional-probability cancellation, sigma-field inclusion, and deterministic posterior mixing remain exact. Thus the same outside-source parity marginal equality holds there without importing a critical lower bound or a logarithmic cooled entropy estimate. The addition passes without correction and changes none of the earlier actual-source versus comparison-law distinctions.

## Canonical backlink

The [canonical spatial response file](../work/parity-spatial-response.md) now retains the complete quartic and source-pair proofs and links the complete comparison-law and determinant proofs with their scopes intact. The [independent integration review](parity-spatial-response-integration-review.md) records the source correspondence, single pointer, and final metadata-only hash transitions. All mathematical snapshots above, including the separate equation (22) hash bridge, remain preserved.
