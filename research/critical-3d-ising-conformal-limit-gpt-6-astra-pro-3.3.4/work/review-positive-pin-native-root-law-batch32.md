# Independent review of PN: positive pin under the original marked source

Ising 3.3.4. Reviewer: audit_scale. 2026-10-09 UTC. Complete nonauthor analytic review of PN1–22 and all scope/limit paragraphs.

**Verdict: PASS, with no required correction.** This accepts the exact finite-law interface, the stated original critical free-law completion, and the fixed summable-source identities. It supplies no positive macroscopic pin-response mean, adaptive-history density comparison, q-only recovery, or solution of the original scaling-limit problem.

## 1. Exact subject, independence and actual reading

The reviewed author manuscript is /workspace/scratch/8e5a123ef71e/next-batch-positive-pin-native-root-law.md: 21,391 bytes / 235 LF / 0 CR; Git blob f55948285b9d7fb6a81a44286c1e596763a02534; SHA256 07f7f11063e5ceb962ee2c4088ea374d5b7fbb37aa4607b08314ef8a15f338c0. Its source ledger is 16,844 bytes / 309 LF, blob 709afcdd600173ff8506847147ec6e8d509572cd, SHA256 b565de1df6ae532abaeb79da67760ea8fd57eea34efb2f35c242a1bfb42f3c27. Its author freeze is 1,899 bytes / 43 LF, blob 87474c20c8abfad38865a2627c2f878c04e965b8, SHA256 cd947cf76a7b5509869db9ab59c11e5a96d6f523973b891a1f0c19fc5903da78. All three were newly read completely and their actual bytes independently hashed.

I did not participate in PN's formation or supply its equations. The author is audit_response; root selected the problem and requested critical/source-scope completion. My earlier RM/BK/DRC/HSA authorship and PV review concern distinct objects. The later pin card discusses my DRC/HSA work; reading that discussion cannot create another independent vote on those ancestors. This review is of the new PN object, not a re-review of the earlier current–FK or pin-card sources.

Fresh direct-source reading comprised all 350 LF of F, all 211 LF of its existing full review, all 119 LF of the original pin card PI, all 82 LF of the later pin-law card, and their complete 248-LF and 148-LF metadata objects. Thus the four newly read source prose texts total 762 LF, and the two metadata objects total 396 LF. The B107 report was identity-checked only for this review; I do not adopt the author's retained reading of that report as my own. Source identities and precise roles are in the companion review ledger.

The cached complete remote tree at ba1c53d9704e67f4f9272c247a1f2a8043d8cfeb, tree ceee82f0c31376ce7dd6070805c32bac15b72b73, was independently parsed. All seven author-listed source objects match both their exact local bytes and their canonical path/blob/size in this tree. This is a fixed cached snapshot check, not a newly fetched live-main observation. The author's additional historical comparison with 70993 was read as metadata; I did not independently recheck that second tree.

No linked peer339 FT/FS proof, Defect signed-energy proof, external GHS proof, external ADTW/HJK proof, or colored-cluster-nonpercolation ancestor was newly opened. The PI card is a source/use checkpoint, not an independent review. F's existing review retains its original reviewer's disclosed prior F4 source-audit role. The precise adopted portions are F2/F4/F15–16/F21–22, PI3–7, and the later card's law-distinction context. PN supplies and I reconstruct below the ordinary-FK completion actually needed here; F's colored nonpercolation and rooted-component TV are not new premises of this PN review.

## 2. PN1–7: original currents, the ordinary FK parameter and the root density

The finite source is nonnegative, nonzero and deterministic. Hence W>0, v>=sum w_x^2>0, F_x>=w_x>0 at every retained root. Also sum_x w_x F_x=v, so pi is a probability. Original ordered pairs of zero correlation have zero mass; repeated labels carry their ordinary positive diagonal mass and use empty current boundary. None of these conventions requires connectivity of the whole finite graph.

The proposed augmentation appends independent Bernoulli coins to the first current only. Conditional on the original two currents and marks it is a normalized sampling kernel. Integrating the coins leaves the exact original sourced-plus-vacuum law; in particular the vacuum current is still present, at the same couplings, and independent of the first current conditional on the pair. The FK graph is neither the original two-current union nor the allocation-colored graph of F5. The latter uses the total current on the overlap agreement graph at doubled coupling and is not the graph in PN.

I independently recomputed the finite edge weights before using F4. For a proposed closed edge the current must be zero and its coin absent, giving e^{-J}. For an open edge with even current parity, positive even counts contribute cosh J-1, and zero current with an open coin contributes 1-e^{-J}; their sum is sinh J. Open odd parity has summed weight sinh J too, since the edge is already in the current support. Thus each feasible parity subgraph of a given open graph has the same weight
\[
\prod_{e\in\omega}\sinh J_e\prod_{e\notin\omega}e^{-J_e}.
\]
The incidence-map rank gives exactly 2^{|\omega|-|V|+k(\omega)} parity subgraphs when every component meets the source evenly, and none otherwise. Since e^{J}\sinh J=(e^{2J}-1)/2, multiplication yields
\[
2^{k(\omega)-|V|}\prod_{e\in E}e^{-J_e}
\prod_{e\in\omega}(e^{2J_e}-1)\,1_{\mathcal F_A}.
\]
The omitted factor is independent of the graph and the source. This is ordinary free cluster-weight-two FK with p_e=1-e^{-2J_e}, conditioned on the source-feasibility event. Summing all augmented current weights gives Z_A, while the empty-source sum gives Z_0. Therefore the conditioning probability is Z_A/Z_0, a single spin correlation. For A={a} triangle {b}, feasibility is exactly a connected to b. PN4, including its diagonal and zero-mass conventions, follows with no squared correlation or factor of two.

Multiplying the conditional density by the original ordered-pair prior cancels G(a,b) exactly. This proves PN5 as a pushforward of the original law, with the second current integrated rather than altered. Summing over b gives
\[
\widehat\mu(a=x,d\omega)=\frac{w_xT_x}{v}\phi(d\omega),
\qquad \widehat\mu(a=x)=\frac{w_xF_x}{v}.
\]
The last equality uses E_phi T_x=sum_y w_y phi(x connected to y)=F_x. Dividing proves Q_x=(T_x/F_x)phi. Summing both ordered marks gives (mathcal V/v)phi because every connected ordered pair contributes once, including x=y. Both densities integrate to one. Dividing the unsummed b weight by T_x proves PN7. This establishes PN1–7 while retaining all marked endpoints.

## 3. PN8–9: the genuine positive pin and the direction of change of law

In the finite Edwards–Sokal joint construction, conditional on FK edges the component signs are independent fair signs. An open edge enforces equal spins. When signs are summed or edges are summed, the respective FK and Ising weights have the stated ordinary parameter. For every fixed edge graph the root sign is plus with probability exactly 1/2. Conditioning on sigma_x=+1 consequently leaves the FK marginal equal to phi. It pins just the root component's sign; the other component signs stay fair and independent. This is precisely R_x, not the Q_x-biased FK law.

Because T_x>=w_x>0 on every configuration and F_x>0, the measures Q_x and phi are equivalent. Their derivatives are T_x/F_x and F_x/T_x, respectively. The common coloring kernel does not change the derivative while the FK record is retained. Thus PN8 is valid for every bounded joint FK/spin observable, and its inverse factor has Q_x-mean one:
\[
E_{Q_x}\frac{F_x}{T_x}=E_\phi1=1.
\]
The deterministic bounds F_x/W <= F_x/T_x <= F_x/w_x are correct but have only fixed-source/root scope. The joint laws of PN9 use the same pi root marginal, so no extra pi or pair-correlation factor enters either derivative.

This comparison is explicitly on root/FK records, possibly with the same spin-coloring appended. It gives no absolute continuity between full vacuum and sourced integer records, whose parity supports differ, and gives no derivative on an adaptively conditioned NS record. Also the auxiliary colored spins are newly sampled via R_x; they are not declared to equal a previously retained original spin or an overlap allocation.

## 4. PN10–15: independent moment reconstruction and the adverse signed term

For a fixed FK graph under a root pin, let T=T_x and write M=T+sum_{C not root}W_C epsilon_C. The conditional centered remaining sum has second moment mathcal V-T^2 and zero first and third moments. Therefore its first three raw moments are T, mathcal V, and
\[
T^3+3T(\mathcal V-T^2)=3T\mathcal V-2T^3.
\]
Averaging gives PN10, since E_phi T=F_x and E_phi mathcal V=v. Independently spin-flip gives E_x^+M=F_x, E_x^+M^2=v and E_x^+M^3=<sigma_x M^3>, including repeated source labels. Consequently
\[
D_x=3vF_x-3E_\phi(T_x\mathcal V)+2E_\phi T_x^3
=2E_\phi T_x^3-3\operatorname{Cov}_\phi(T_x,\mathcal V),
\]
which is PN11.

Under Q_x, E T_x^2=E_phi T_x^3/F_x and E mathcal V=E_phi(T_x mathcal V)/F_x. Substitution in PN12 gives exactly
\[
E_{Q_x}Z_x=\frac{D_x}{vF_x}-\frac{2F_x^2}{v}
=\frac{-\kappa_{3,x}^+(M)}{vF_x}.
\]
Thus its positive part is the existing PI6 observable Y_x. The positive part is outside the conditional expectation. PN does not assume a GHS sign for the pinned third cumulant. The inherited 0<=Y_x<=2 follows from PI4's 0<=D_x<=2vF_x and the nonnegative subtraction; it is not a new cluster-size bound. This does not assert that the outer positive part is indispensable under additional already available GHS input: PI itself says that such input can remove it. The prohibited inference here is moving the positive part inside the Q_x average to get a lower bound; PN19 proves the strict gap even though its true conditional response is positive. I did not newly read EH14 or an external GHS proof for this review, and no late GHS reading is retrospectively attributed to the PN author.

Both T_x and mathcal V increase when edges open: a merge enlarges root mass if it reaches the root, and increases mathcal V by twice the product of the two merged nonnegative cluster masses. Ordinary q=2 FK association therefore gives Cov_phi(T_x,mathcal V)>=0. One can verify its finite lattice condition directly from supermodularity of the component-count factor, and then pass bounded increasing functions. This proves PN13 with the adverse minus sign in Z_x. No monotonicity of a one-current domain, external field covariance, or Gaussian posterior is used.

Convexity of the positive-part function gives [E_Q Z]_+<=E_Q[Z]_+ for each root. Summing under pi proves PN14 in the stated direction; a lower bound on its right side does not lower-bound its left side. The signed average is
\[
\sum_x\pi_x E_{Q_x}Z_x
=\frac{\sum_xw_xD_x}{v^2}
 -2\sum_x\pi_x\frac{F_x^2}{v}
=K-2E_\pi(F_x^2/v).
\]
For the other equality in PN15, unpinned independent component signs have conditional fourth moment 3 mathcal V^2-2 sum_C W_C^4. Subtracting its expectation from 3v^2 yields 2 E sum W_C^4-3 Var(mathcal V), divided by v^2. This independently verifies every sign and coefficient. It leaves the usual even-fluctuation cancellation and supplies no positivity beyond the old pin interface.

## 5. PN16–19: both joint divergences, integrability and the strict finite calibration

Write r=T_x/F_x. With the joint root probability pi, the forward chi-square is E_{Ppin}(r-1)^2. Therefore
\[
\chi^2(Qaug\Vert Ppin)=\sum_x\pi_x
 \frac{\operatorname{Var}_\phi T_x}{F_x^2}
=\frac1v\sum_x\frac{w_x\operatorname{Var}_\phi T_x}{F_x}.
\]
Since T_x^2<=WT_x, the last numerator gives
\[
\frac1v\sum_x w_x(W-F_x)=\frac{W^2}{v}-1.
\]
This proves PN16 and its finiteness for fixed summable source. The chi-square direction is important: it is the biased law relative to the pin reference.

The reverse cost is E_{Qaug}(r^{-1}-1)^2. At a fixed root,
\[
E_{Q_x}(F_x/T_x-1)^2
=E_\phi\{F_x/T_x-2+T_x/F_x\}
=F_xE_\phi(1/T_x)-1.
\]
It is nonnegative by Jensen and at most F_x/w_x-1. Root averaging proves PN17. An infinite root sum is legitimately defined by the nonnegative square integrands; no subtraction of two infinite sums occurs. The individual bound is not summable merely because w is in ell1, so allowing +infinity for the joint reverse cost is necessary and correct. The manuscript does not claim convergence of these reverse costs along source truncations.

Total variation with the supremum-over-events convention is one half the reference integral of |r-1|. Inserting pi gives exactly PN18, namely (2v)^{-1} sum_x w_x E_phi|T_x-F_x|. Appending a common R_x preserves both divergences and TV on the full retained record: the derivative remains r, and projection back to that record is an inverse measurable observation. Discarding records only gives data processing. None of these identities proves smallness as R grows.

I checked PN19 by hand, without execution. For a single edge with t=1/3 and source (2,1), v=4+1+4/3=19/3 and F_x=2+1/3=7/3. Ordinary FK open probability is t, while Q_x open probability is 3t/F_x=3/7; closed probability is 4/7. The closed values T=2, mathcal V=5 give Z=(108-98)/57=10/57. The open values T=3, mathcal V=9 give Z=(90-98)/57=-8/57. Hence
\[
E_QZ=(40-24)/399=16/399,\qquad E_QZ_+=40/399.
\]
Under the actual pin, M=2+sigma_y and E sigma_y=t. A spin of mean t has centered third moment -2t(1-t^2), so -kappa_3=16/27. Division by vF_x=133/9 again gives 16/399. The strictly positive weights and finite J are legitimate. This is a strict conditional Jensen gap, not a critical Gaussian-source counterexample or a macro-frequency claim.

## 6. PN20–21: actual critical currents and monotone ordinary FK

The use of F15–16 is precise. For a fixed finite set of edges and pair or empty source A, its current generating function is the ratio of bounded local free-spin expectations after replacing only those edge couplings by z_e J_e. The pair denominator has a fixed positive path lower bound. Shifting one current count gives E n_e=J_e<sigma_{A triangle e}>/<sigma_A>, hence finite-edge tightness. The limiting generating function determines the probability on the countable integer state space. This gives consistent actual infinite current laws, local total variation on each finite integer set, and conditional independence of the two currents. It does not require any global-current TV or finite-component conclusion. These are the portions of F directly needed.

For ordinary free FK, place two boxes in one larger finite graph, with exterior edges of the smaller box set to parameter zero. The conditional open probability is p when endpoints are already connected without that edge and p/[p+2(1-p)] otherwise. It is increasing in both p and the other edge configuration. A common-uniform heat-bath coupling proves stochastic domination from the smaller free graph to the larger one. Zero-parameter exterior edges stay closed; isolated-vertex factors do not change the marginal. Taking stationary limits gives the finite-volume domination. Along a countable exhaustion, consistent monotone couplings give a joint sequence of edge configurations increasing coordinatewise. This supplies PN20's first assertion.

For any fixed two sites, connection in the union means existence of one finite open path. Each of that path's finitely many edges is present from some finite stage onward; hence the whole path is present at a common finite stage. Conversely every finite-stage connection remains present. This proves the second assertion of PN20 as an actual monotone event limit, rather than pretending connection is a cylinder. Together with finite Edwards–Sokal and free-spin convergence it yields phi_c(a connected to b)=G_c(a,b). A fixed lattice path and GKS give strict positivity for distinct fixed sites; the diagonal is automatic.

Every bounded FK cylinder stabilizes almost surely under this monotone coupling, as do the connection indicators. Their product therefore converges by bounded convergence. For the augmented current side of finite PN4, the finite-edge integer law converges and the independent coin kernel is local. Positive integer support is measurable on this finite discrete state space, so its probability passes. Thus the limiting augmented first-current graph has the same cylinder integrals as phi_c conditioned on a connected to b. Cylinder sets determine measures on the countable edge space, which proves PN21 as a full pushforward identity.

There is no unsupported exchange of a nonlocal event under merely local convergence: nonlocal connectivity was passed on the FK side through the monotone coupling, and only cylinders were passed on the current side. No assumption that ordinary FK clusters, single-current components, or the two-current union are finite is inserted at any point.

For the infinite spin kernel, fix finitely many vertices. Under the ordered FK coupling every pair that is connected in the limit has a finite witnessing path, and every pair disconnected in the limit remains disconnected at all earlier stages. The connectivity partition of this finite set therefore eventually stabilizes. Independent component-sign moments at the finite stages converge to those for the limiting partition. These moments determine the finite spin law and hence the original free spin state. Countably many finite or infinite components can be enumerated by their least vertex in a fixed enumeration and given independent signs measurably. Conditioning the root sign to plus has probability 1/2 for every FK configuration, so phi_c stays unchanged and R_x is the actual conditional positive-pin kernel. Nonpercolation, uniqueness of an infinite FK cluster, and a new cluster-tail bound are unnecessary.

## 7. PN22 and the complete fixed Gaussian profile

Fix one nonzero nonnegative ell1 profile. Then |M|<=W, T_x<=W and mathcal V<=W^2 even if FK components are infinite. Nonnegative pair sums and PN20 give E_phi T_x=F_x and E_phi mathcal V=v. The countable original pair prior sums to one; conditional current laws are the actual fixed-pair laws just constructed. Appending the same coins and summing PN21 therefore gives PN5–9 directly on the infinite marked experiment, without having to assign finite support to a randomly selected component.

For A increasing over finite sets with A containing one fixed positive-mass A_0, v_A>=v_0=sum_{A_0}w_x^2>0. Since 0<=G<=1, the omitted pair sum gives
\[
0<=v-v_A<=W^2-W_A^2.
\]
On a fixed finite or infinite background, the conditional current kernels given marks do not depend on the profile. Thus the full marked law for w^A is precisely the original full marked law conditioned on both endpoints lying in A, an event of probability v_A/v. The TV distance from a law to its conditioning on a positive-probability event equals one minus that probability. This proves the equality and bound in PN22. With the full marked record retained, appending a common augmentation still gives equality; after a further projection only contraction is guaranteed. The manuscript makes no whole-infinite-record TV assertion as the background volume changes.

The fixed A argument goes through the outer free-box limit first. In boxes containing A, the same upper bound uses the full W and v_0, so the omitted-source mark tail is uniform in the outer box. This justifies recovery of the entire fixed Gaussian profile originally cut by those boxes. Only after this recovery may the chosen R vary.

At a fixed root included in A, F_{A,x} increases to F_x>=w_x, while |T_x-T_x^A|<=W-W_A and 0<=mathcal V-mathcal V_A<=W^2-W_A^2 uniformly in the edge configuration. Together with v_A>=v_0, these estimates pass PN10–15. Equivalently M_A converges uniformly over spins, so all required first four moments and actual pinned third cumulants converge. Root averages are also valid: pi^A is a pushforward of the finite-mark truncation and converges to pi in TV; the Z integrands are bounded uniformly in A at this fixed w by a constant depending on W^2/v_0, and the positive-part operation is Lipschitz. No uniform bound in changing source scale is claimed.

The nonnegative square-integrand derivations prove PN16–18 directly in the infinite setting. In particular the forward chi-square sum stays finite, whereas the full reverse sum may be infinite; the latter is not incorrectly passed by dominated convergence. This completes each fixed full Gaussian radius, with repeated ordered marks and all tails present. It requires neither a same-H/SQ subsequence nor delta tending to zero, and proves no rate or lifetime estimate.

## 8. Scope, credit and final assessment

The new PN object gives an exact root-conditioned FK density of an augmentation genuinely obtainable from the original marked current experiment. It makes the positive-pin conditional response a signed conditional expectation with an explicit adverse susceptibility bias, and records both directions of the comparison cost. The elementary finite construction and fixed-source ordinary-FK completion are sufficient for its claims. These results remain useful without assigning them historical novelty for Edwards–Sokal moments or the credited F4 coupling.

The original pin card already owns the root prior, the bounded positive-part response and its fixed-patch conditional criterion. Its positive mean is still unpaid. The later pin card already distinguishes the undeleted pin experiment from the DRC/HSA queried-graph auxiliary occupation; PN does not erase that distinction. In particular it supplies no density on adaptive NS histories, no conversion of original covariance-loss or inverse-survivor budgets, and no q-only observable. Reading the later card gives no independent vote on my own DRC/HSA author work.

There were no mandatory revisions, author edits, or unresolved scope corrections during this audit. All original author and ancestor bytes were left untouched. This review's acceptance is confined to PN1–22 and their declared limit/measure scope; no ancestor proof is granted an additional independent review vote by association.

No mathematical program, enumeration, simulation, symbolic checker or received helper was executed. The single-edge calibration, all constants and all limit arguments were checked analytically. Python was used only through uv for metadata: exact byte/hash/line counts and the seven cached canonical tree matches. Only new scratch review artifacts were written. The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN.
