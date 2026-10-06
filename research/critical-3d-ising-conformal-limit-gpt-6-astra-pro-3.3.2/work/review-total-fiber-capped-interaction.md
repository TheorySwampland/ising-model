# Independent review of the original-total fiber and capped interaction proof

Reviewer: amplitude_batch15, unit 3.3.2. Research date: 2026-10-06 UTC. Repository input checkpoint: `6a427f00b537682e2eef2cadf3c0a1dd7f38467f`. This review is a mathematical reconstruction of the interaction branch's frozen manuscript, not acceptance of its review labels or computational output.

## 1. Verdict and exact versions

**The final manuscript passes the stated finite and native mathematical claims.** Every assertion TF1--TF26, including the added TF19a--TF19c and TF21a--TF21d, was reconstructed. The finite cubic interaction constant, the surplus-selected total density, the local affine coloring kernel, the bridge observable, the unnormalized complete-source tails, and the common-submeasure normalization are correct. No rate for the remaining biased detour, original-total dependence, or macroscopic source-position covariance is proved, and none is claimed.

The reviewed object is `/workspace/scratch/721cd34a7607/batch15-interaction-total-fiber-capped-interaction.md`.

| Version actually read | Bytes / lines | SHA256 | Git blob |
|---|---:|---|---|
| Initial complete core | 34281 / 564 | c575c949cd5a4fb2c310a93b5fac0c8dd1f6911e9e3aae316f196e26451b07b3 | 50f4430662532228f84f0cabccaed7dc4b4241e0 |
| Complete version with expanded native proofs | 37573 / 643 | 1f392a184a7868165a1e1d6495008de9822bdd912a35f1a73bfd3f03907ed10b | 5f2d5588321c83281e3f9ae8b5d5c7c48f4b2740 |
| Final citation-label correction | 37571 / 643 | 220ded8d52081e4d38c8bee2602762a2d81c20f52d84e2a1836454e6d38b2b3b | 7110980745bd65e1ec35e45b35b5dc6b9dcdc9c7 |

The initial complete core was read in one untruncated output. The expanded version was then read completely, including every line of the replacement section 7 and final dependency section. The final change replaces the citation label “Theorem A.1” by “Lemma A.1” for ADC v4; this reviewer requested that correction. It changes no formula or premise. Final bytes are independently hashed in the companion review ledger.

The full author audit, `batch15-interaction-audit.md`, was also read: 15218 bytes, SHA256 `5bfe8ce5e96166e9fd8388d6f3bdc025c4eb8a08f5175ab66c8804cb08e494f7`, blob `fc512b7c2473814388e935b124e23403764d5c8a`. Its substantive finite normalizations and comparison boundary were reconstructed against the original peer sources listed in section 9. The giant exact K6 second-moment fraction and the historical checker execution counts are not certification targets of this review.

## 2. The capped correction and the cubic interaction estimate

Under the original source-averaged component law Q, the disjoint-pair submeasure is

\[
d\nu=\mathbf1_{S\cap T=\varnothing}\,\mathfrak R(S,T)dQ(S)dQ(T),
\qquad \nu(1)=1-\delta.
\tag{IR1}
\]

The raw component recurrence keeps both endpoints, including a repeated endpoint's mark, inside its complete component. Both crossing currents are zero, so the exterior factor is the square of the vacuum current partition. Applying the finite component-deletion identity before averaging the second source pair gives exactly (IR1). In particular there is no conditioning by 1-delta. Vertex-addition GKS gives log-supermodularity of the induced vacuum partition and hence R>=1.

Put L=log R. Then the independent disjoint mass is
\(\int e^{-L}d\nu=1-\Theta\). Subtracting it from (IR1) proves TF1. The elementary identity
\(1-e^{-L}=\int_0^L e^{-s}ds\) proves the layer-cake formula by Tonelli. Concavity on [0,1] and the bound by one prove the two capped comparisons. The pointwise bound

\[
1-e^{-L}\le (1-e^{-\tau})+e^{-\tau}\mathbf1_{L>\tau}
\tag{IR2}
\]

proves TF3 with the correct submeasure mass. Also
\(\nu(L>\tau)\le(\Theta-\delta)/(1-e^{-\tau})\), which proves the necessity in the stated convergence criterion. Its sufficiency follows from TF3, first at a fixed tau and then as tau decreases to zero. This is an exact description of the correction. It provides no independent estimate that it is small.

For TF4, the two-parameter Hamiltonian must include srZ for the edges directly joining S to T. With that term included, the four corner partitions are exactly the four partitions in R, even if a corner leaves isolated vertices. Differentiation gives both terms

\[
\partial_s\partial_rF
=\langle Z\rangle_{s,r}
+\operatorname{Cov}_{s,r}(X+rZ,Y+sZ).
\tag{IR3}
\]

Omitting the first term would already lose the single-edge case. GKS proves both are nonnegative. The zero-field fourth Ursell inequality bounds an edge-energy covariance by its two crossed two-point products; repeated endpoints cause no exception, because sigma squared is one.

Each edge of X+rZ can be assigned to an S endpoint, and each edge of Y+sZ to a T endpoint. There are at most 6 times 6 ordered assigned edge pairs per (x,y). Use full, undeleted correlations after applying coupling monotonicity. The two endpoint shifts in a crossed product cost at most t^-2 by GKS and the actual neighbor lower bound G(x,a)>=t. Each edge pair therefore contributes at most 2 beta^2 t^-2 G(x,y)^2. The covariance constant before the outer factor two is 72 beta^2 t^-2. Direct joining edges contribute at most beta t^-2 times the same vertex-pair sum. This reproduces exactly

\[
C_\beta=(2\beta+144\beta^2)/\tanh^2\beta.
\tag{IR4}
\]

The argument applies to each genuine finite free cubic box at beta_c. It does not transport a growing-degree clique example to that box. It also does not replace the component-vertex interaction by a source-label interaction. Those two scope distinctions are essential and are correctly retained in TF7.

## 3. Original selected mass and the total-current density

For a fixed even occurrence list P, the selected factor c_I-2 depends only on the original total T and that occurrence record. All labels in a total component have an even total occurrence count, so this factor is nonnegative. An ordered-pair switch gives, including repeated physical sites,

\[
g_{A(P)}\Pr(p_i\leftrightarrow p_j)
=G(p_i,p_j)g_{A(P)\triangle\{p_i\}\triangle\{p_j\}}.
\tag{IR5}
\]

Summing over i unequal to j supplies m(m-1), while the remaining even Taylor list carries its original factorial (m-2)!. The full ordered-pair mass is z^2 v_f M_f. The selected single-label mass is zM'_f. Their difference is W_f=M_fD_f, exactly as in TF9. Lists of four copies of a positive-source site have strictly positive mass, so division by W_f is justified at every fixed z>0. The selected index is not uniformly substituted into this law.

For a fixed integer total, replace each physical edge e with T_e labeled strands. The incidence matrix over F2 has rank v-k(T), including isolated vertices, and its even-coloring nullity is M_T-v+k(T). A vacuum-color count array h represents exactly product_e binomial(T_e,h_e) labeled colorings. Thus

\[
w_K(h)w_K(T-h)=w_K(T)\prod_e\binom{T_e}{h_e},
\tag{IR6}
\]

and summing all even-coloring solutions produces 2^(M_T-v+k(T)). This establishes TF10, with w_(2K)(T) times 2^(k-v) and the original W_f Z_0^2 denominator. The notation w_(2K) is an algebraic factor here; discarding 2^(k-v) would produce a different measure.

Given P,I,T of positive selected mass, all source and surplus factors cancel from the conditional color law. TF11 is therefore the correct binomial-count pushforward of the uniform labeled cycle-space law. Selection changes the law of T, and cannot be removed from that law.

## 4. Local boundary kernel and the one-edge bridge calculation

For general first-color source set A, feasibility means that every support component contains an even number of A vertices. The feasible labeled solutions are an affine cycle space of the same dimension. Fixing inner color counts h leaves exterior boundary A triangle partial h. When this is feasible on every outside component, the number of exterior solutions is

\[
2^{M_T-M_{\rm in}-v+k_{\rm out}}.
\tag{IR7}
\]

Multiplication by the inner binomial multiplicity and division by the full affine count gives TF12. The factor k_out-k(T) counts mergers when positive inner edges are restored; it depends on the exterior connectivity partition of their endpoints. For nonempty A, each outside component's A parity is additional necessary data. No exterior integer count is erased before this exact conditioning.

This proves the conditional-expectation identity TF13 by the tower property, including a mark-dependent window after conditioning on the mark. The covariance identity follows by applying the same conditional expectation to the first factor. It does not assert independence from the original-total test J. Likewise, in the pair Palm comparison the first-color boundary must be the pair source, rather than zero. Counting feasible partners gives c_I-1 because feasibility of a pair boundary is precisely total connectivity of its two marked sites. This checks the stated counting comparison without requiring an identity for arbitrary color tests in the switched law.

The bridge rule has a further reduction. On each positive physical edge with n strands,
\(\sum_{j\ {\rm even}}\binom nj=\sum_{j\ {\rm odd}}\binom nj=2^{n-1}\).
Hence physical-edge vacuum parities are uniform over the simple support's cycle space. An edge coordinate is forced to zero exactly for a bridge. Otherwise a cycle containing it pairs the zero and one values bijectively. The sourced parity equals the total parity minus the vacuum parity. These facts give all three cases of TF14, including absent edges and a physical bridge with more than one parallel strand.

A window cannot create a new alternative path that is absent globally. The only discrepancy is a global alternative path that leaves the window. At either total parity the absolute difference between the fair-parity score and the fixed-parity score is (t^-1-t)/2. This proves the exact indicator identity TF16. Bounds TF17 and TF18 then follow by multiplication by J and by J minus its actual mean, respectively; the latter has bound 2b. The apparent factor two is therefore necessary.

The event of an alternative path requiring arbitrarily large windows is empty for a fixed support: any existing connecting path is finite. This proves only fixed-law detour convergence. It supplies no bound for a changing biased law or an integrable moving-scale detour probability.

## 5. Complete source tails and the added native derivations

The all-order Gaussian pairing majorant can itself be seen from (IR5). A root occurrence's component contains at least one other occurrence, so the sum over its possible partners dominates one. Switching bounds the original even correlation by the sum of its paired two-point correlations times the residual even correlation. Iterating gives the perfect-pairing sum, with repeated physical labels still kept as different indices. Summation against a nonnegative source gives
\(\langle Y_f^{2n}\rangle\le(2n-1)!!v_f^n\).

At m=2n, the surplus is at most m(m-2)=4n(n-1). Consequently its series majorant is

\[
\sum_{n\ge2}4n(n-1)\frac{(z^2v_f/2)^n}{n!}
=z^4v_f^2e^{z^2v_f/2},
\tag{IR8}
\]

which proves TF19 with its exact quartic factor.

For the final Gaussian source, the Poisson formula has positive terms at every torus frequency. Increasing N to lambda N, lambda>=1, increases its prefactor by lambda^3 and decreases each exponential term. Thus the pointwise Fourier comparison and positive covariance spectral measure prove V_(lambda N)<=lambda^6 V_N. Differentiation, retaining every alias, gives the same upper logarithmic derivative 6. The real-space positive covariance sum gives the lower derivative zero. Hence 0<=k_N<=3 and v_g<=8 follow without a critical exponent or a discarded lattice correction.

The Gaussian product identity separates a displacement factor exp(-|r|^2/(4L^2)) and a shifted Gaussian lattice sum. That sum is bounded below by cL^3 uniformly in the half-lattice shift for L>=1. Comparing any one term to this sum proves TF19b. Summing over displacement with G>=0 gives the uniform selected pair-density upper bound in TF19c.

The weighted source change is exact: multiplying each original record by exp(theta m+Q_N/4) changes z to tau=e^theta z and f_N to g_N, while leaving the original W_f denominator. It follows that

\[
D_f E_{\mathscr R_f}e^{\theta m+Q_N/4}
=W_g(\tau)/M_f(z).
\tag{IR9}
\]

Use (IR8), v_g<=8 and M_f>=1 to obtain TF20. For the source-order tail, multiply by exp(-theta m_0)exp(theta m). For the cloud tail, use (Q+4)1_(Q>q_0)<=Cexp(-q_0/8)exp(Q/4). These give TF21, and its thresholds theta A>1 and B>8 are exactly the thresholds for integration in dN/N when the cutoffs are multiples of log log N.

The new direct selected-neighbor derivation is also valid. Differentiating the raw root density S_u with f_v partial_(f_v) counts every occurrence at v. Subtracting 1_(u=v)S_u removes just the original selected occurrence, so repeated physical sites are treated correctly. Differentiating its two terms gives exactly TF21a. The positive selected intensity at v implies m_v<=z(Gf)_v, with zero source values obtained by continuity. Field GKS follows by adjoining a ferromagnetic ghost spin: increasing its nonnegative incident couplings increases the even physical pair correlation. These two signs give TF21b and the raw pair-kernel bound TF21c.

Under the weighted source enlargement, the exact left side equals
\(W_g(\tau)E_{\mathscr R_g}L_b/M_f(z)\), as written in TF21d. Applying TF21c to g produces the extra M_g in its numerator and no inverse Binder factor. The stated near-neighbor conclusion then follows from the density bound and the finite mass of mu_g. Every bad-event removal remains a subprobability removal. It is not divided by a good-event probability.

## 6. Common submeasure, entropy, and fixed-source mixing

The reference q_0 has the actual exterior marginal q_E and the same total mass p as q. This makes its expectation of a pointwise pi_u-centered F times an exterior J exactly zero. Removing q wedge q_0 leaves two positive residual measures of mass Delta. Their integrals against FJ have total absolute value at most 2ab Delta, proving TF23. Multiplication by D is compatible with the minimum of the two densities and replaces W by M exactly.

For the Jensen--Shannon expression, divide by p only in this general equal-mass entropy calculation. Each normalized law is at total-variation distance Delta/(2p) from their midpoint. Pinsker gives each relative entropy at least Delta^2/(2p^2). Multiplication by p and averaging gives Delta^2<=2p JS, while density ratios to the midpoint are at most two, giving JS<=p log 2. The case p=0 is explicitly separate. Bounded entropy alone supplies no small overlap deficit.

For the fixed branch gamma=mu_pair tensor mu_B, integrating the independent spectator turns an exterior test of the original total into an exterior test of the pair current with the same supremum bound. Since F reads only the first current locally, the covariance identity preceding TF25 is exact. A signed bounded test is a layer-cake integral over an interval of length twice its supremum norm; applying this to both factors gives the constant 4 in TF25. No mixing theorem for the spectator is needed. The law-of-total-covariance term TF26 remains when source records are randomized. A radial position is part of that source record, so this fixed-branch bound does not estimate the claimed unresolved macroscopic covariance.

## 7. Passage to the prescribed critical state

The infinite-state passage uses the published fixed-finite-source free-current limit and absence of infinite components in the relevant two-current union at beta_c. These are retained primary inputs, not independently reproved deep theorems here. Their precise scope is recorded in ADC v4 around (3.7)--(3.10), including its footnote, and in the own even-Taylor source passage.

The additional limiting argument in the manuscript is correct. For the finitely many endpoints of the chosen local edge window, record their complete total components, including all integer counts and zero boundary counts. Each finite record is a cylinder event. There are countably many such records. The limiting law gives total mass one to finite records by nonpercolation. Pointwise cylinder convergence therefore gives tightness and total-variation convergence of this countable component record. It does not require a rate.

Removing the finitely many inner edges from these recorded components determines the needed outside connectivity partition, component-merger count and bridge status. Thus the local kernel averages are continuous on each of these cylinder records. This passes TF13 first against bounded cylinder tests J of the original total. Equality of the resulting finite signed measures then extends by a monotone-class argument to every bounded measurable original-total test. This avoids the false step of passing an arbitrary nonlocal J directly through local weak convergence.

For a fixed finite occurrence list the surplus is bounded by its finite order, so its weighting does not spoil this passage. At fixed N,z, remove the source cutoff after the volume limit, retaining the original V_N^-1/2 in every coefficient. Positive complete Taylor coefficients and (IR8)--(IR9) control the tails; the limiting complete list is finite almost surely. No nonpercolation statement uniform in increasing source order is required. The global finite-graph density TF10 is not asserted to become an infinite product. Only its well-defined finite boundary-kernel consequence is passed. TF1--TF7 remain stated on genuine finite free boxes, without an unproved passage of a global partition expectation.

## 8. Findings about the supporting peer audit

The full original partition-ratio proof and review, and the full earlier source-averaged transfer proof, were read and their finite normalization reconstructed. The connected clique-chain estimate is a valid obstruction to a graph-uniform untruncated second-moment bound: its root-sign/relative-spin factorization retains all multiplicity patterns in the fourth cumulant, its constants 6250/(3m) and 9 binomial(n,n/2)/(62500m) follow with the retained bridge factor, and its degree grows with n. It does not refute an averaged contact modulus on the critical cubic model.

The full separator proof and review were also read. Same-color partition joins and the union of direct red/blue incidence correctly compose all finite records. A transitive incidence closure would change the observable. The avoidance transform requires arbitrary subsets of local component cells, because several local cells can map to one global cell. The displayed all-fifteen-partitions witness indeed preserves the total and all retained boundary connectivities while changing the rooted augmented intersection. It is consistent with a nontrivial conditional coloring kernel; it does not contradict TF11--TF13.

This review did not rerun any peer checker, calculate a large exact K6 rational, or certify reported enumeration counts. The interaction audit's separate small rational lower calibration is not a premise of TF1--TF26. The new radial pair-Palm flow was independently reviewed by the interaction author in its separate review; this reviewer checks only the total-coloring interface and the source-mixture scope distinction stated here, and does not claim a second full independent audit of every radial theorem.

## 9. Exact source scopes and execution record

All five following peer source files were read completely. Their path-to-blob identities were freshly fetched independently with the GitHub connector at checkpoint 6a427f00b537682e2eef2cadf3c0a1dd7f38467f, and the staged local bytes were hashed against those blobs.

| Peer file in `critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/` | Bytes | Blob |
|---|---:|---|
| partition-ratio-second-moment.md | 19113 | 93a1a215c56a39cb3b3ad189341e85f56cd30c97 |
| review-partition-ratio-second-moment.md | 6209 | 46be9a588b658f4244ba81d35291e94003f3510b |
| separator-contact-signature.md | 24762 | 25b5677d963723aff06e4861f7a4785f4a2ab92a |
| review-separator-contact-signature.md | 8161 | 21568c937feb96674f0c472f774e9b98629244d1 |
| source-averaged-current-transfer.md | 15186 | edbc0fe9b40466c788cbda2c66021c358ae8aa7a |

Both staged peer source JSONs were also read completely as provenance. Their checker counts are not mathematical premises. A first combined output omitted part of the partition-ratio self-review; that whole self-review was reopened in a separate untruncated call, so no incomplete read is presented as complete.

Own `marked-source-local-comparison.md` (23870 bytes, blob ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9) and `even-taylor-surplus-radial-flow.md` (24232 bytes, blob 28b161dd43477f536cfc5578db0b4604735b5a46) were each read completely. The former supplies context and a check of the exact raw cancellation; the needed native Gaussian and neighbor inequalities are reconstructed independently in the final TF proof. The latter supplies the original complete current convention and fixed-source limiting premise; its later heat/Lee--Yang results are not inputs of this review. Own `review-concurrent-odd-source-deficit.md` (32787 bytes, blob 20260d5334b83c438235f3477fc87ceefb206cfc) was read in sections 1--2.3 and 6--7, with the last paragraph of section 5 displayed for context; its middle annular estimates are not freshly certified here. Those three own path identities were also independently refetched at the fixed checkpoint.

The primary finite-current material was freshly reopened in [Aizenman--Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): definitions (3.1)--(3.9), the Ursell representation (3.11)--(3.14), the finite-source passage around (3.10), and the complete displayed proofs of Lemma A.1 and Corollary A.2, (A.1)--(A.9), together with (A.10). The displayed A.12--A.16 two-hit proof was read but is not a new premise here. The corresponding current definitions and Theorem 2.4 statement in [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1) were reopened for the optional qualitative interpretation of TF25. This reviewer does not claim a fresh full reading of Panis section 5 or ADC Proposition 6.6 in this TF review; the finite TF25 bound does not depend on them.

The review was analytical. No mathematical executable, finite current enumeration, scaling fit or simulation was run. `uv run python` was used only for byte counts, hashes and this source ledger. Eight independent connector file fetches verified exact checkpoint paths. No repository file, peer file, policy file or frozen amplitude proof was changed. All newly written review artifacts are in the assigned staging directory outside the repository. The original pure-power amplitude and the full conformal-limit question remain open.
