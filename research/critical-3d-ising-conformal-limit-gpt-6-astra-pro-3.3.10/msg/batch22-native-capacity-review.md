# Batch 22 independent review: native deterministic completion and walk obstacles

Unit: Ising 3.3.10. Date: 2026-10-12 UTC.

Reviewer: /root/native_route/nco_independent_review. This reviewer had not contributed to the initial manuscript before receiving the independent-review assignment. The countercheck recorded as R1 below was produced during review of the first frozen candidate; it was subsequently incorporated by the author as a necessary scope correction. It is not an additional independent review vote.

## 1. Final verdict and the exact versions it covers

**PASS AFTER R1, bound only to the revised mathematical freeze identified below. There are no remaining mandatory mathematical revisions in the reviewed scope.**

The initial freeze received **REQUEST CHANGES**, with one mandatory item, R1. It did not receive an unqualified PASS. This report preserves that history and contains the full coverage underlying both decisions.

The reviewed manuscript is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md.

| Version | UTF-8 bytes / LF | Git blob SHA-1 | SHA256 | Verdict |
|---|---:|---|---|---|
| Initial freeze | 35641 / 453 | 904b5d4a5672bb5778cd40e13982bbbd9853784e | f94b25bd692e8703556be77a81fe891eaa068e05971037500e21b8d62a45bd87 | REQUEST CHANGES: R1 |
| Revised freeze, completely reread | 36961 / 462 | 402feb59cb84cd2e1e0c5c4fb1ccf1283e16631a | b0df59781ec8556d5d3517ee243520e448273157d3d4e2f10f132dbf6496428f | PASS AFTER R1 |

The initial manuscript was identity-checked both before and after its first complete review. The preserved initial copy was again checked against that identity during the revision review. The revised manuscript's identity was calculated directly from its actual bytes; the author's supplied hashes were comparison targets, not substitutes for that calculation.

The initial exact copy, revision patch, and identity/diff record used for the revision check are:

- /workspace/scratch/b95d938bf448/native-capacity-next-initial-freeze.md
- /workspace/scratch/b95d938bf448/native-capacity-next-r1.patch
- /workspace/scratch/b95d938bf448/native-capacity-next-r1-diff.json

The saved patch has 13280 bytes / 78 LF, Git blob ceb1ff5a51ad840f24b86700026d3035905d2023, and SHA256 9a88cf47957586ea68cb66a7e0bfa4800535bce4db2b9e3bb38a2c7072ada2c5. The JSON has 14222 bytes / 18 LF, Git blob a48d24efb3adde2f7c7420441e276338ef2ba897, and SHA256 a18eb20349d986f98ae38b73101be8c82f95bdfeeee9ab404890a69089bd80f9.

The reviewer generated a unified diff independently from the two actual manuscript files. Both the saved patch and the JSON's unified_diff string equal that independently generated diff exactly, including the chosen file labels. The complete patch was read. The revised 462-LF manuscript was then reread in full, not merely inspected through its changed hunks. The original numbered NCO1–35 formulas are unchanged; the added unnumbered operator-order bound and the scope/provenance edits were separately checked below.

This PASS concerns the manuscript's proved comparisons, its explicit conditional implications, and its properly restricted obstruction. It does not assert NCO29, a positive native-capacity amplitude, a non-Gaussian scaling limit, full-mesh uniqueness, or the conformal/OS target.

## 2. Initial mandatory revision R1 and its resolution

### 2.1 What was wrong with the initial scope

The NCO33–35 straight-segment calculation correctly disproves a constant entrywise domination

\[
G_D^{\rm f}(x,y)\le Cg_D(x,y)
\]

required to hold for every induced domain and every pair of retained vertices. Its stated diagonal normalizations and finite positive mass mixtures retain that entrywise obstruction.

The initial introduction nevertheless said that the variance estimate NCO29 could not be obtained by a constant-factor, all-domain comparison to killed Gaussian covariances. The closing discussion of Section 7 likewise described the excluded comparison too broadly. Because NCO29 is a source-variance statement, that wording could also reject quadratic-form or positive-semidefinite covariance comparisons. The straight-segment example does not justify such a rejection.

The review immediately reported the following explicit countercheck to the author and /root. For the same induced path,

\[
G_{D_n}^{\rm f}(i,j)=t_c^{|i-j|},
\qquad
\|G_{D_n}^{\rm f}\|_{\rm op}
\le 1+2\sum_{k\ge1}t_c^k
=\frac{1+t_c}{1-t_c}.
\]

The path adjacency matrix has spectrum in [-2,2], so

\[
g_{D_n}=(6I-\operatorname{Adj}_{D_n})^{-1}\succeq I/8.
\]

It follows that, uniformly in n,

\[
\boxed{
G_{D_n}^{\rm f}
\preceq
\frac{1+t_c}{1-t_c}I
\preceq
8\frac{1+t_c}{1-t_c}g_{D_n}.
}
\]

In particular these same domains do admit a uniform quadratic-form comparison, including for every nonnegative source. Thus R1 was a substantive restriction of what the counterexample proves, rather than a cosmetic terminology preference.

No error was found in the original NCO33–35 numerical or determinant calculations. R1 was the sole mandatory revision after completion of the first whole-manuscript review.

### 2.2 What the revised full readback establishes

The revised introduction now expressly identifies the rejected input as an entrywise upper comparison. It explicitly leaves quadratic-form and source-variance comparisons open, even if they are uniform over domains.

Section 7's heading, its opening comparison statement, its mass-mixture normalization discussion, and its concluding scope paragraph all retain that entrywise qualification. The DF source-scope row was corrected consistently.

The same-segment operator-order countercheck is now displayed and correctly justified by row sums and the upper spectral bound on 6I minus the adjacency matrix. The constant is finite because the original finite critical coupling has \(t_c<1\), and it is independent of the segment length. The new text correctly says that NCO35 cannot reject a variance or quadratic-form route to NCO29.

The source/authorship paragraph records that R1 arose in the first independent review, that the initial freeze did not receive an unqualified PASS, and that the added bound is a scope countercheck rather than a newly paid capacity result. These changes resolve R1. No additional defect was found during the complete revised readback.

## 3. Full proof reconstruction and NCO1–35 coverage

### 3.1 Original source, marked law and capacities: NCO1–4

At each fixed real \(R\ge1\), the source is the full Gaussian on the original zero-field, nearest-neighbor, unit-coupling critical Ising free state on \(\mathbb Z^3\). It is nonnegative and summable. With \(0\le G\le1\), the stated Gaussian source sums are finite, and \(V_R>0\).

The ordered physical marks have their original probability \(w_R(a)w_R(b)G(a-b)/V_R\). The current's parity source is the symmetric difference of the two singleton labels. The sampled set S is the complete marked odd-edge component. Coincident marks retain the physical marked vertex, including the marked singleton when appropriate. The manuscript does not replace S by a positive component, an augmented component or an FK cluster.

NCO3 uses nonnegative charges with the actual full-space Ising covariance. On a finite nonempty set, covariance strict positivity follows from finite-temperature finite energy; the empty-set capacity convention is explicit. The deterministic spin covariance Cauchy–Schwarz bound also gives the usual normalized capacity ceiling at one where needed through NSR.

NCO4 is the retained NSR19 completion certificate, with its exact \((Kh)^{\mathsf T}H(Kh)\) denominator. The product is convolution/matrix composition, not entrywise multiplication. Since \(K=G^2\) and \(0\le G\le1\), the entrywise relation \(K\le H\le2K\) holds. No signed positive-definiteness claim about H is necessary or used.

The independent check of the NSR interface distinguishes three steps: \(Kq\ge r_R\) is an averaged consequence of the native conditional-completion upper comparison; NSR's nonnegative occupation-energy inequality applies to the deterministic test \(Kh\); its capacity expectation is under the unchanged native law. None of those steps identifies the native singleton probability with the augmented singleton formula.

### 3.2 The arbitrary-location observer interface: NCO8

The complete VO manuscript was read, including its finite positive-matrix proof and zero-coordinate/support treatment. For a finite observation set I, its matrix is \(c=K_I\), and its source vector is \(s=r_R|_I\). The finite Ising replica marginal has full support, which gives the required strict positive definiteness of c. Homogeneity turns VO14's variance-normalized optimization into the displayed inequality for every nonnegative finite-support a.

The complete GO proof was read. GO5 takes its supremum over every finite observer set with arbitrary location and cardinality. Its constants are uniform in real \(R\ge1\). This is sufficient for the quantifiers in NCO8: neither support size nor distance from the source must be fixed as R varies.

The important spatial ingredient is the source-relative tail with amplitude \(\lambda_R\), not just the coarser infrared upper bound \(CR^2\). The GO reconstruction first obtains sliding-scale Gaussian susceptibility control from the credited Fourier inequalities, then uses inward MMS comparison to obtain a real-space tail. Convolving against the unchanged Gaussian yields \(F_R(x)\lesssim\lambda_R R/(R+|x|)\). The Gaussian variance calibration then gives the stated tail for \(r_R\).

GO's local Gram estimate controls the total admissible diagonal strength on each spatial block. Summing that estimate against the square of the source tail uses the convergent three-dimensional block series with fourth-power decay. VO's finite optimization is precisely the interface extending the unbudgeted diagonal statement to all nonnegative linear probes. The manuscript correctly transfers GO5 only. It does not assert that the optimizing transformation preserves GO4's extra trace budget.

No attained infinite-window observer or countably infinite observation experiment is required by this argument.

### 3.3 Gaussian bubble calibration and midpoint comparison: NCO9–12

The two-replica kernel K has a finite positive spectral measure on the torus. The Gaussian Poisson formula is applied with the correct width and prefactor. At \(a\ge1\), every exponential term at width as is bounded above by the corresponding term at width s, leaving the prefactor \(a^3\). Integration against the positive spectral measure gives \(B_{as}\le a^3B_s\).

Consequently \(b_R=B_{R/2}\ge B_R/8\); the reverse comparison follows directly from the real-space Gaussian weights. On \(|z|>4s\), the ratio \(f_s(z)/f_{\sqrt2s}(z)\) is at most \(e^{-2}\). Thus the outside contribution is at most \(2^{3/2}e^{-2}B_s<B_s/2\), proving \(B_s\le2\mathcal B(4s)\). Combined with the scale inequality and the direct bound on \(\mathcal B(2R)\), this proves NCO10 with the displayed widths.

NCO11 is the direct sum of the two shifted Gaussian expansions. Its cosh factor is at least one. Applying \(A^2+B^2\ge(A+B)^2/2\) gives the stated lower bound on \(r_R(x+z)+r_R(x-z)\). Multiplying by the even K and summing nonnegative terms proves \(Kr_R\ge b_Rr_R\). This comparison uses neither a power law nor an inverse covariance nor an approximation to the conditional current law.

### 3.4 Composition, arbitrary nonnegative tests and vanishing: NCO5,13–15

For finite nonzero h, \(a=Kh\) is generally not finitely supported. The manuscript correctly applies NCO8 to \(a_L=a\mathbf1_{Q_L}\) first. All numerator and quadratic-energy summands are nonnegative, so monotone convergence passes the inequality. If the H-energy is finite, the K-energy is no larger, and the resulting numerator is finite.

Symmetry and Tonelli give

\[
b_R(h\cdot r_R)\le h\cdot Kr_R=(Kh)\cdot r_R.
\]

Combining this with the observer inequality and \(b_R\asymp B_R\) yields the exact scale \(\lambda_R^2/(R^3B_R^3)\). For a general nonnegative h, increasing support truncations give the same conclusion. Infinite denominators contribute zero in the stated class, and a finite denominator forces a finite numerator. There is no hidden signed cancellation or infinity-over-infinity normalization.

The Gaussian weighted Cauchy–Schwarz calculation in NCO14 gives \(\lambda_R^2\le CR^3B_R\). If \(B_R\) diverges, the certificate ceiling is bounded by \(C/B_R^2\), hence vanishes.

If \(B_R\) has a finite limit, monotone convergence gives exactly \(G\in\ell^2\). At a fixed spatial cutoff, the finite inner sum divided by \(R^{3/2}\) tends to zero. The outer sum is bounded by a fixed multiple of the \(\ell^2\) tail norm. Sending R to infinity first and the cutoff to infinity second proves \(\lambda_R/R^{3/2}\to0\). Since \(B_R\ge1\), the certificate ceiling vanishes in this branch too. The argument covers real R and does not assume an actual critical bubble-divergence theorem.

**NCO5 is an upper bound on the best deterministic nonnegative NCO4 certificate. It is not an upper bound on native capacity or its mean.** It does not prohibit a stronger conditional estimate, a correctly formulated geometry-dependent test, or a different native-capacity proof.

### 3.5 Literal Coulomb branch: NCO16–17

The two-sided Coulomb premise is explicitly additional and confined to this section. In the restricted convolution sum, u and v each have order \(L^3\) choices in the two specified separated boxes. All three relevant distances are at most a constant times L, so the product of the three K factors is at least a constant times \(L^{-6}\). Each dyadic scale therefore contributes a positive constant, and the chosen scale sets are disjoint.

This proves \(K^3(x,y)=\infty\) for fixed x,y. Since \(H\ge K\) entrywise, the KHK kernel is also infinite. Any nonzero nonnegative h has a positive coordinate, whose diagonal energy contribution is already infinite. The whole-space certificate is therefore zero at every R in this additional branch.

A finite localized energy used elsewhere, including NSR4's localized capacity argument, does not contradict this whole-space divergence. The manuscript does not certify an earlier momentum/radiality chain as a premise establishing NCO16 for the actual model.

### 3.6 Exact finite native confinement: NCO18–20

The conditional sourced parity weight has the source normalizer \(G_\Lambda(a,b)Y_\Lambda\). Multiplication by the original marked-pair prior cancels precisely its \(G_\Lambda(a,b)\) factor. Summing the independent exterior even-parity configurations leaves NCO18's \(Y_{\Lambda\setminus S}/Y_\Lambda\) ratio and the original \(w_aw_b/V_{\Lambda,w}\). The complete-component record prohibits crossing odd edges. Coincident physical marks are retained.

For the deletion comparison, start with all edges incident to S switched off in both graphs and turn them on. The derivative of log Y with respect to a retained t-coordinate is

\[
\frac{G(e_-,e_+)-t_e}{1-t_e^2}.
\]

On common edges GKS orders the correlations in the full and deleted graphs at the same interpolated couplings. Extra full-domain edges have nonnegative derivative, since the edge-only correlation is \(t_e\) and GKS gives \(G(e_-,e_+)\ge t_e\). The full-domain increase is therefore no smaller, which yields exactly NCO19's direction. Finite nonnegative pair couplings and zero coordinates are covered by the same argument and continuity.

Summing legal confined records gives NCO20 with both original normalizers intact. Marks outside D give a zero confinement event. A retained domain with no source has zero variance. Zero two-point terms are interpreted in undivided form. No stochastic ordering of current supports is inferred from this partition-ratio comparison.

### 3.7 Fixed R, arbitrary deterministic domains and measurability: NCO21–22

For each deterministic \(D\subset\mathbb Z^3\), the free correlations on \(D\cap Q_L\), extended by zero outside the retained set, have monotone limits. This remains valid for disconnected induced domains. Entrywise domination by the full critical covariance and the summable Gaussian source give \(0\le V_R(D)\le V_R\).

At fixed R, the original full-domain complete-record TV passage is the retained NSR Section 6 interface. The event \(\{S\subset D\}\) is a bounded measurable function of that complete record even when D is infinite; it need not be a local cylinder event. On the right of the finite confinement bound, the same source truncation and free-domain limits give \(V_R(D)/V_R\). Thus NCO22 follows for every deterministic D.

The function \(D\mapsto V_R(D)\) is a pointwise limit of functions depending on finitely many retained vertices, so it is measurable. The complete-record law itself is finite almost surely at each fixed source, as retained in NSR. This review adopts that established law interface after fully reading NSR; it does not relabel NSR's recursive FE/ID/CT ancestors as new complete source readings or independent reviews.

### 3.8 Killed walk, nonnegative equilibrium charge and finite Poisson normalization: NCO23–27

The generator is rate one per directed ambient nearest-neighbor bond. Killing upon exit leaves diagonal six and off-diagonal minus one on retained bonds. Every finite nonempty retained set has a positive-definite killed operator and a nonnegative Green inverse, including disconnected sets.

For nonempty A, the hitting function is one on A, harmonic off A in U, zero outside U, and between zero and one. Therefore \(e_A=(-\Delta_U)p_A\) is supported on A and nonnegative. The identities \(p_A=g_Ue_A\) and \((g_Ue_A)|_A=1\) imply

\[
c_A=\sum_Ae_A=e_A^{\mathsf T}g_Ue_A>0.
\]

The charge \(e_A/c_A\) attains energy \(1/c_A\). For any nonnegative probability charge on A, covariance Cauchy–Schwarz proves that its energy is at least \(1/c_A\). This verifies NCO25 with the manuscript's positive-charge capacity convention.

Poisson thinning yields the avoidance exponent \(u\sum_xd_U^{\rm out}(x)p_A(x)\). Since \((-\Delta_U)\mathbf1=d_U^{\rm out}\), symmetry gives

\[
(d_U^{\rm out})^{\mathsf T}g_Ue_A=\mathbf1^{\mathsf T}e_A.
\]

This proves NCO26 with no missing factor of six. For example, the normalization also agrees with a single-site retained domain: its Green entry is \(1/6\), its capacity is six, and the total injected Poisson mean is \(6u\). This is an algebraic normalization check, not a numerical experiment.

The obstacle is independent of every Ising object. Averaging the exact finite native confinement inequality over its realized domain gives NCO27. No FK bias, changed source prior, or Ising-to-Gaussian covariance identification enters that finite comparison.

### 3.9 Infinite obstacle marginal and original-law annealing: NCO6–7

The product one-coordinate heat-kernel bound proves transience in dimension three and finiteness of the full-space Green entries. Under increasing boxes, killed-walk coupling gives \(g_U\uparrow g\). On a fixed finite A this is uniform entrywise convergence; consequently the energies converge uniformly on its probability simplex, their minima increase to the full-space minimum, and capacities decrease to \(\operatorname{cap}_g(A)\).

The finite avoidance probabilities therefore converge. Inclusion–exclusion recovers each finite occupied/vacant binary pattern from avoidance events. Positivity and consistency pass from the finite laws, yielding the required probability measure on obstacle subsets. This proves the specific marginal independently of a complete trajectory-space construction or any interlacement percolation theorem.

The fixed Sznitman v3 definitions use the discrete-time Green function, which is six times the present continuous-time Green function. Hence its capacity is \(\operatorname{cap}_g/6\), and the manuscript's intensity u corresponds to its level \(6u\). The primary-source normalization was checked at the exact scope recorded in Section 5 of this review.

For the Ising comparison, first fix R and use the original complete native law. Its S is finite almost surely, so conditional obstacle avoidance is exactly \(\exp[-u\operatorname{cap}_g(S)]\). Conditional instead on the independently sampled obstacle set, apply the already proved deterministic-domain NCO22. Integrating gives NCO7.

The order is essential and correct: original fixed-source complete law, deterministic infinite-domain comparison, then obstacle averaging. The proof does not pass a random deleted-domain Ising covariance through a merely local obstacle limit, and it does not assert complete TV for infinite currents on every random deleted domain.

### 3.10 Conditional capacity consequence and its unpaid assumption: NCO28–32

On the event \(\operatorname{cap}_g(S)\le t\), the exponential is at least \(e^{-ut}\). Thus the complement has probability at least \(1-e^{ut}\mathcal A_R(u)\), proving NCO28 with the stated strict inequality event. Substituting \(u=\alpha/R\) and \(t=R\log(1/\theta)/(2\alpha)\) gives NCO30.

The walk Green lower bound in NCO31 is justified by the stated Poisson/Stirling argument over \(t\in[L^2,2L^2]\), with \(L=1+|z|_\infty\). Each coordinate has order \(\sqrt t\) count pairs near its Poisson means, each pair with probability bounded below by a constant times \(t^{-1}\). The three-coordinate product and time integration give a constant times \(L^{-1}\). Together with the original Ising infrared upper bound, this yields \(G\le C_gg\).

The positive-charge variational energy comparison has the stated direction: \(\operatorname{cap}_G(A)\ge C_g^{-1}\operatorname{cap}_g(A)\). It is a full-space deterministic-kernel statement, not a free-domain covariance assertion.

The retained Gaussian potential lower bound and variance upper bound give, on \(S\subset Q_{MR}\),

\[
\min_{x\in S}F_R(x)^2\ge e^{-3M^2}\lambda_R^2,
\qquad V_R\le CR^3\lambda_R.
\]

Choose fixed M sufficiently large to be in the retained containment range and to make the escape cost at most \((1-\sqrt\theta)/2\). The union bound with NCO30 then yields NCO32's positive probability and its level \(c(\alpha,\theta)\lambda_R/R^2\). No independence of native events is assumed.

NCO29 remains an explicit unproved estimate for the actual unchanged-temperature free Ising variance under the specified correlated deletion. A fixed positive capacity level additionally requires \(\lambda_R\ge aR^2\). Under both assumptions the retained capacity-to-deficit bound and moment control yield the stated conditional exclusion of a Gaussian limit along that branch. Neither assumption is paid by this manuscript, and the full conformal/scaling-limit problem remains open.

### 3.11 Actual induced straight segments and mass mixtures: NCO33–35

The original free Ising model on the induced path has covariance \(t_c^n\) between its endpoints. The critical direction \(t_c\ge1/5\) is correct: when \(5t<1\), the self-avoiding-path upper bound on plus-boundary magnetization has at most \(6\cdot5^{\ell-1}\) paths of length \(\ell\), and its tail to a distant boundary vanishes. Thus these temperatures have no spontaneous magnetization.

For the killed ambient walk, the determinant recurrence is \(d_m=6d_{m-1}-d_{m-2}\), with \(d_0=1,d_1=6\). The endpoint inverse cofactor is one. The matrix on \(n+1\) vertices therefore gives the \(n+2\) index in NCO34. Its roots are \(q^{-1}\) and q, with \(q=3-\sqrt8<1/5\). The endpoint Green function is within fixed factors of \(q^n\), proving the exponential entrywise divergence in NCO35.

The first holding time gives diagonal at least \(1/6\), and \(6I-\operatorname{Adj}_{D_n}\succeq4I\) gives diagonal at most \(1/4\). Thus sitewise diagonal normalization changes the off-diagonal only by fixed factors.

For any finite nonzero positive measure on finite masses, heat-kernel positivity gives the displayed mixture upper bound by its total mass times \(g_{D_n}\). Its full-space diagonal is finite and positive, and every finite-domain diagonal is at least \(\int(m^2+6)^{-1}\mu(dm)>0\). These facts hold even with unbounded mass support and with a zero-mass atom. They preserve the entrywise exponential obstruction after the specified normalizations.

The corrected manuscript now consistently confines this conclusion to entrywise domination. Section 2 above independently verifies the added opposite quadratic-form scope check. The proof does not exclude averaged comparisons on obstacle domains, general source-variance comparisons, suitably restricted thick-domain bounds, or separately justified boundary modifications.

## 4. Complete direct repository source reads and exact identities

All eight sources below were personally read in full in this review, including their operative proofs, qualifications, source factors, limiting procedures, and scope/provenance discussions. These are complete direct-document readings; they are not claims of complete recursive readings of every reference those documents cite.

The immutable mathematical source checkpoint is 93a401730c0d8262bf7eeeee05d8dd5cc145657a. NSR was available in the local mirror and matched its listed Git blob. The other documents were fetched read-only through the GitHub connector at that exact checkpoint. Their returned text was independently rehashed, and all computed Git blobs matched both the connector identities and the candidate's source table.

| ID and exact canonical source | UTF-8 bytes / LF | Git blob SHA-1 | Actual read/use scope |
|---|---:|---|---|
| [NSR: native-spatial-response.md][NSR] | 40742 / 499 | 9c8cc1e49bb6b2d27d25e730c8225e567921865b | Complete. Native law and capacity definitions, NSR2/19, source factors, Gaussian bounds, containment, and Section 6 complete-record passage checked; the rest was also read. |
| [VO: batch11-positive-linear-optimization.md][VO] | 19101 / 293 | 4c0e23e42904fc76ae544f16e34d6f2901fab9be | Complete VO1–VO14, including support, zero coordinates, matrix feasibility, source passage, and unbudgeted global quantifiers. |
| [GO: batch11-spatial-global-observers.md][GO] | 17994 / 386 | 7bb4501c27e558f635fb9bba41cf1cb03a17b10a | Complete GO1–GO25. Actual source-relative tail, Fourier reconstruction, local Gram control, all finite sets, and trace-budget boundary checked. |
| [NCG: native-current-geometry.md][NCG] | 15091 / 323 | ef3e016a706d5c04d61b245cf7d3bebd049e6db7 | Complete. Native parity factorization/confinement adopted and reconstructed; prescribed tubes and paid probes read for exact overlap and limitations. |
| [DF: green-localization-critical-flux.md][DF] | 18070 / 418 | 0ee68f1b3872c0d65120749bebb7ef6cfe340a3a | Complete. Generator, cut flux, atomless mixture, normalization and Neumann qualifications checked. No general Gaussian free-domain identification adopted. |
| [NC: native-coulomb-geometry.md][NC] | 14201 / 278 | e978dd3dd168885a3f257e24ed914b4a752756a3 | Complete. Actual-capacity examples, exact record probabilities, surgery multiplicity and missing free-domain upper comparison read. Its earlier momentum/radiality chain is not a premise here. |
| [NSP: native-spreading-response.md][NSP] | 14585 / 225 | a04631105c6ce1f99c0b38dcda7ec7bcff082f7a | Complete. Original-law plaquette fibres, inverse load, thinning and the unproved exterior-capacity event read. No such event is supplied as a NCO premise. |
| [CBP: cavity-backbone-pair-bound.md][CBP] | 25936 / 277 | 55d49a839bad679dda7143491164ddcba90411d3 | Complete. Stopped-pair normalizers, inspection domains, fixed-window passage and the original FK root-mass bias read. That FK law is not substituted for native S. |

The corresponding independently computed SHA256 values are:

| ID | SHA256 |
|---|---|
| NSR | 37205c561924a868ccb33556cd8b978d5d2ae8bdf85c792f43aee8007aa6c06c |
| VO | fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373 |
| GO | ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081 |
| NCG | 86aaeb7af82782631bf6fe969ae0c633068e4343491c85402ea742ea839606bd |
| DF | 698229120b6ef7200dd29cc923ca8b6ad1c5191f0e96e0822ad14bc4896b939a |
| NC | 2740ea11226df12b8b035044cb7ae519f97b1dfda94e3fe39850ee20c1202db1 |
| NSP | e0a55fb34d3ac7e5a6a35b873c74c2b21d5afb9cc40f2739e835ce77827bab17 |
| CBP | caf3e7a3de786988bef3ae3f2e20c45df6f8274f23c4e103c6a658ba280bc842 |

These full reads remain the direct-source record for the revised verdict; they were not counted again as additional reviews after the scope-only revision.

## 5. Primary literature checked, and the boundary of that checking

For [Aizenman–Duminil-Copin, arXiv:1912.07973v4][ADC], the reviewer directly read the used contents of Sections 5.1–5.3: the MMS statement, Proposition 5.2, Proposition 5.3's spectral statements and displayed application, the full Proposition 5.4 and Corollary 5.5 proofs, and Theorem 5.6 with its complete proof. The d>2 scope was verified. GO's Gaussian reconstruction retains the needed \(L^3,r^3\) factors omitted in the printed intermediate conversion (5.35). The four-dimensional triviality result was not used for dimension three. The underlying full transfer-matrix theorem and deeper MMS/infrared sources were not newly audited recursively.

For [Sznitman, arXiv:0704.2560v3][RI], the reviewer directly read the introductory model/avoidance definitions, (1.5)–(1.9), the relevant normalization remark, and Proposition 1.5 with its full proof through (1.64), including the final screening argument. The discrete-time normalization and level conversion were checked. Theorem 1.1's complete trajectory-space construction and the later percolation proofs were not fully read or adopted.

Those primary documents were read at their fixed version URLs. Their raw-file SHA256 values were not obtained, and none is claimed. The exact external version identifiers and actual section/proposition depth above are the primary-source identity record.

In particular, the full readings of NSR, VO and GO do not turn NP, ND, CT, FE, ID, B10, or still deeper ancestors into personal full readings in this review. Their stated established interfaces retain their own scope. Neither an author's source ledger nor a source's review-status label was counted as an independent proof or review vote.

## 6. Credit, remaining target and review procedure

The manuscript appropriately credits the existing VO/GO full-observer optimization and the classical interlacement avoidance law. The Gaussian midpoint observation is disclosed as helper development input. The helper's later checks and bounded-overlap readings do not count as independent review votes. The reviewer did not certify an exhaustive repository priority claim, and empty or capped searches were not used as mathematical absence proofs.

The positive-amplitude work remains unpaid. NCO29 is an actual Ising deleted-domain variance estimate under a specified independent correlated obstacle law; NCO7 does not prove it. A constant native-capacity level from NCO32 also requires the stated source-amplitude lower bound. Neither deterministic-certificate vanishing nor the corrected entrywise obstruction closes the original non-Gaussian conformal scaling-limit problem.

The review was read-only through both manuscript reads, direct-source retrieval, primary-source checking, and the actual diff verification. The reviewer did not read AGENTS2.md, alter the manuscript or another unit, write remotely, or post to a Forum. Only text retrieval, mathematical reasoning, cryptographic identity bookkeeping and text-diff checks were used; no mathematical program, symbolic checker, simulation or enumeration was run.

After the revised readback, /root expressly authorized this one canonical report file. Writing this report is the only repository mutation by this reviewer. Author readback and acceptance of the complete report remain a separate integration step and cannot be counted as another independent vote.

**Final disposition: the 36961-byte / 462-LF revised freeze, Git blob 402feb59cb84cd2e1e0c5c4fb1ccf1283e16631a and SHA256 b0df59781ec8556d5d3517ee243520e448273157d3d4e2f10f132dbf6496428f, passes the independent review after R1. The initial 904b5d4a... freeze retains REQUEST CHANGES. No claim is made that the unpaid positive-capacity or original field-limit target has been proved.**

[NSR]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-spatial-response.md
[VO]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-positive-linear-optimization.md
[GO]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-spatial-global-observers.md
[NCG]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-current-geometry.md
[DF]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/green-localization-critical-flux.md
[NC]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-coulomb-geometry.md
[NSP]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-3/work/native-spreading-response.md
[CBP]: https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/cavity-backbone-pair-bound.md
[ADC]: https://arxiv.org/pdf/1912.07973v4
[RI]: https://arxiv.org/html/0704.2560v3
