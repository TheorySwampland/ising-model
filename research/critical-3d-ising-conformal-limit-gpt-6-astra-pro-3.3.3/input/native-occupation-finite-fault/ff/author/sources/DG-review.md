# Complete nonauthor review: linear finite deletions and polynomial core KL payment

Ising 3.3.3; reviewer /root; 2026-10-09 UTC. **PASS, zero mandatory corrections**, for the complete frozen DG manuscript, DG1–19 and all unnumbered proofs and scope qualifications. This is one new nonauthor DG review and zero new ancestor review votes. The original non-Gaussian conformal scaling-limit problem remains OPEN.

The reviewed main is author-packet/linear-finite-deletion-and-core-kl.md, 20822 B / 201 LF / 0 CR, SHA256 e85e53cc36c14af397580f2f9ea161e209e6402939eaec2e690ff39e416eab36, Git blob 3ffb79bff0b468a282d36d03943bf476d915d9ab. The author freeze has SHA256 bd757e5f07ebe5c2c38ce4dac8c8abd614d112845ac6c20e21eecaa73914aef7, blob 9e968072cdb29e72f8edc5c40993ed84c46b584c. All 17 bound objects were checked and the entire 18-file author packet was copied byte for byte. No source was repaired.

## 1. Independence and actual source scope

Foundation is the sole new DG author. Root supplied the research question and received announcements of the already derived finite-field construction and compensator consequence; root supplied no DG construction, proof step or repair. This review is therefore nonauthor and nonblind. Root and foundation were substantive coauthors of the preceding UG restoration/shell manuscript. That ancestry remains credited and is not certified again by this DG vote.

The entire DG main was read in two nonoverlapping ranges, LF1–120 and121–201. The complete request15, author ledger17, search scope13 and source ledger186 were also read. Each DG assertion below was reconstructed analytically, including the finite-box remark and all limitations.

Fresh complete source reads are SFN206, WS210 and WS-review104, plus the actual independent UG review145: **665 LF**. Retained complete readings at unchanged identities are CP271, CO236, CO-review138, CK230, CK-review150 and UG242: **1267 LF**. These categories do not double count one another. Other researchers' deeper readings and the author's retained1787 source LF are not relabelled as this reviewer's fresh scope.

The UG review reached PASS after DG froze. Its entire 47-file freeze was identity-verified; only the exact review main and freeze are added here as status/source objects, not a claim that the entire review package was copied. Its reviewer is new_unit_intake. The original DG statement that UG was pending when this derivation began remains untouched and historically correct.

No new complete NS, DH, AD, FRA, P32 or external-primary audit is claimed. Their existing interfaces are used only through the specified already adopted sources. WS's canonical metadata update is explicitly identified by its complete review: mathematical freeze8735f08d… and final canonical SHA2560fbd8b4b…. No new WS review vote follows.

## 2. The finite-field path proof

For a finite closed lattice walk, encode its steps as a word of signed coordinate directions. Interchanging adjacent steps in different coordinates changes its edge vector over \(\mathbb F_2\) by precisely the four sides of their unit square. Repeated commutations group the word by coordinate. Closedness gives zero total displacement in each group, so adjacent opposite steps can be cancelled until that group is empty. Backtracking contributes an edge twice and therefore zero to the finite edge vector. This gives a finite square representation; no infinite homology or open-square assumption enters.

Choose a Manhattan path \(P_0\) of length \(D=|x-y|_1\), and any finite surviving path Q. Their concatenation with reversed Q is a closed walk. Consequently \(P_0+Q\) lies in the span of finitely many plaquette vectors. Restrict to the m coordinates corresponding to all deleted edges F. Since Q has zero restriction, \(y_F=P_0|_F\) lies in that restricted span.

Choose a basis of the restricted plaquette vectors, express \(y_F\) in that basis and retain only basis vectors with coefficient one. Their k restrictions remain independent, with \(k\le m\). The edge chain
\[
S=P_0\triangle C_1\triangle\cdots\triangle C_k
\]
has zero restriction to every edge of F and boundary exactly \(\{x,y\}\). This simultaneously cancels all faults. A selected square may itself contain deleted edges and need not be an available local detour.

Each connected component of the finite support graph S has an even number of odd-degree vertices. Since its only odd vertices are x,y, they lie in the same component. A path between them has length at most \(|S|\). This conclusion does not require that their surviving component in the infinite graph be infinite.

The incidence refinement is essential for the coefficient two. Put \(f_0=|P_0\cap F|\), let q be the number of fault coordinates used by the selected squares, and I their total fault incidence count. Independence gives \(q\ge k\). Every one of the \(f_0\) coordinates has odd positive incidence; each other used coordinate has positive even incidence. In particular \(f_0\le q\), and
\[
I\ge f_0+2(q-f_0)=2q-f_0\ge2k-f_0.
\]
Only nonfault edges can remain in S, so support subadditivity gives
\[
|S|\le(D-f_0)+(4k-I)\le D+2k\le D+2m.
\]
Possible repetitions or cancellations among nonfault edges only improve this upper bound. When \(P_0\cap F\) is empty choose \(k=0\) directly. The case \(x=y\) uses the empty path. This proves DG1–5 for every finite F in the full lattice, independently of the location of F and of the length of the initially chosen surviving Q.

The finite rectangular-box extension is valid. In each commutation the alternative intermediate vertex takes each coordinate from one of the original two endpoints. A Cartesian product of coordinate intervals therefore contains the swapped step. Cancellation cannot leave the box. The original Manhattan path also lies in it. Thus the same finite-cycle generation and restriction proof hold for a complete rectangular free box, including a thin box. This does not extend the result to an arbitrary finite subgraph with holes.

## 3. Sharpness and the one-gate tube

For a single deleted edge between adjacent vertices, the original distance is one. A three-step square detour exists in the full lattice, and a shorter surviving path cannot exist: the edge itself is absent, there are no parallel edges, and bipartiteness excludes length two. Hence any uniform additive coefficient in \(D+C|F|\) is at least two. This proves the stated one-fault sharpness without asserting equality for all m.

For the straight segment \(S_L=\{(i,0,0):0\le i\le L\}\), the number of edges leaving it is \(6(L+1)-2L\). Keeping only its positive-axis gate gives exactly \(m_L=4L+5\) deletions. Its complement is connected: a vertex on the remaining part of the coordinate line can first move to a transverse parallel line, and the transverse directions join all such paths while avoiding the finite segment. The segment itself then attaches through the retained gate, so the complete remaining graph stays connected.

Every path from its first vertex x to the adjacent exterior target y must follow L internal edges and the gate, reaching \(g=(L+1,0,0)\) in at least \(L+1\) steps. The remaining coordinate distance to y is \(L+2\). Taking the transverse step at g and then moving along the parallel line attains this length. Thus the exact total is \(2L+3\), with original distance one. It rules out a uniform sublinear deletion-number correction.

The Ising covariance calibration also has the stated orientation. The segment and its gate form a chain of \(L+1\) edges attached to the exterior at g. Its conditional mean at x is \(t^{L+1}\sigma_g\); summing this zero-field free one-gate piece does not tilt the exterior marginal. Therefore
\[
G_{H_L}(x,y)=t^{L+1}G_{H_L\setminus S_L}(g,y)\le t^{L+1}.
\]
Finite-volume factorization and free limits justify this with an infinite exterior. Each partial deletion graph contains the final connected graph, so the specified edges can be deleted in nonbridge order as a geometric statement. None of this proves useful probability for that order under NS, or sharpness of the KL bound. The manuscript retains these distinctions.

## 4. Restored graphs, current-edge count and the local coefficient

DG re-proves the needed joint UG restoration rather than assuming its then-pending review. Initially \(K_0=B_0=G\). An exterior query changes neither. An internal nonbridge is deleted in both K and B; existing one-gate pieces cannot connect two different retained vertices, so the extension persists. At an allowed internal bridge, K keeps the bridge and discarded side as one attachment to the retained target side. Optional genuine one-vertex erasures compose with the old extensions. Old gates later erased cannot introduce a second retained neighbor.

This establishes \(K_k=G\setminus F_k\), with \(|F_k|=N_k\). Source updates and the actual exterior law are not replaced by vacuum laws on K. Summing a finite zero-field attachment gives a constant independent of its gate spin; restricting K and B to common finite boxes keeps that property for infinite pieces. Hence the target correlation after the current internal nonbridge deletion equals that on
\[
G\setminus(F_k\cup\{e\}),
\]
which has \(N_k+1\) deleted edges. Finite-path GKS along DG1 gives precisely
\[
\log(1/G_{B-e}(x,y))
\le b_t[|x-y|_1+2(N_k+1)],\qquad b_t=\log(1/t).
\]
There is no discarded current-edge term and no illicit assumption of an intact square in the actual retained core.

After deleting a cubic edge, one endpoint has at most five remaining neighbors. The conditional-spin identity bounds its absolute conditional mean by \(\tanh(5J)\), and hence bounds its remaining endpoint correlation by the same value. GKS supplies nonnegativity. Thus the credited CP constant
\[
\kappa_*=\log\frac{1+t}{1+t\tanh(5J)}>0,\qquad C_k\ge\kappa_*N_k
\]
is valid for every fixed finite \(J>0\), including the intended fixed critical coupling. This is an upper bound on the deleted endpoint correlation, not a uniform positive lower bound.

The exact scalar inequality
\[
\frac{N+1}{1+C}\le\max(1,\kappa_*^{-1})
\]
follows from \(C\ge\kappa_*N\). The distance term divided by \(1+C\) is at most the original distance. Combining the two post-answer target secant with this inequality yields DG13, with \(h_t=2\max(1,\kappa_*^{-1})\) and \(B_{xy}=|x-y|_1+h_t\). This is a genuinely pre-query compensator bound and does not add any covariance guard.

## 5. Exact laws and the ordinary-loss account

The manuscript uses the original ordered generating and target marks, the original nominal NS policy, actual shifted first current and vacuum second current. The normalized Q has the four-point prior divided by c; \(N_1=cQ\) and \(Z=r/(cG_0)\). It is not a successful-response normalization or the TIP law. The second conditional kernel is common, and the permitted bridge or exterior kernels have no KL discrepancy.

On the actual core, CK's two reverse-GKS inequalities control the logit difference by \(2\log(1/G_{B-e}(x,y))\). The forward Bernoulli KL is at most the Jeffreys sum, so its orientation and factor two are correct. Repeated targets give zero discrepancy; other repeated physical marks remain in the original sums and are simplified only in source boundaries.

Freshly read SFN supplies its full finite minor proof: the equal labelled-current coloring fibers give the feasibility identity, and the difference of two feasibility indicators is supported on the corresponding failed event. Its absolute minor therefore applies to every feasible even residual source. The resulting exact local inequality is \(s_k^2r_k|q-p|\le\Delta_{xy,k}\), with the projected nominal source square retained.

For each original target pair, ordinary deletion telescoping bounds the full covariance loss by \(G_0(x,y)\). This proves \(\nu\le\pi\); the inherited original loss theorem gives \(\nu(1)=l\le\delta\). The positive majorant is the full ordinary record, not a new target-conditioned experiment.

At bounded horizons, multiplying the Q/P prefix density \(r/(cG_0)\) by \(\pi_{xy}=w_xw_yG_0/V\) leaves \(w_xw_yr/(cV)\). Apply the local source-square inequality and DG13 before dropping any target-dependent core or stopping mask. Nonnegative summation then gives exactly \(2b_tJ_\nu/c\) in DG15. Neither a likelihood cap nor a certified-root rule is needed for that source-square whole-T account.

## 6. Certified occupation and the precise polynomial denominator

DG16 additionally imposes the CO certified-root rule and \(B_0=G\). Its original exterior kernels, actual second-color residual source, historical internal positive-edge certification and common post-answer theta killing remain. Arbitrary consistent CP rules are not claimed to satisfy CO's FK containment.

On the entire auxiliary initial space the reference has mass \(W^2/V\), roots independently drawn from w/W, targets of law \(\pi\), and an original physical FK configuration initially independent of those marks. Multiplying CO's pathwise two-cluster majorant by the fixed nonnegative \(B_{xy}\) before averaging gives
\[
(W^2/V)\,2\Delta(V/W)J_\pi=2\Delta WJ_\pi.
\]
The later core selection and survival may depend on all the marks and FK. No conditional independence after those events is used.

Since \(ZL'=e^{-C}/s\), the actual pre-query \(Z<M\) cap and \(\widetilde D=D/(1+C)\le2b_tB_{xy}\) give the second factor integral \(4\Delta M b_tWJ_\pi\). Hölder on the single genuine measure \(\widetilde D\,dQ\) uses
\[
(s^2)^{1/3}(we^{-C}/s)^{2/3}
=w^{2/3}e^{-2C/3}.
\]
The \((1+C)^{-1}\) remains with the common cost measure. The two powers of \(2b_t\) sum to one, giving exactly DG16's constant and its sole \(c^{-1/3}\) contribution. No after-answer likelihood cap or deterministic lifetime enters.

The right side is quantitatively used when its marked moments are finite, as they are for every stated Gaussian application. If the loss is zero, DG15 and positivity of s force the counted cost to be zero directly, before any product with another possibly infinite moment is formed. Infinite general-source moments supply no additional finite budget. Bounded horizons and nonnegative convergence suffice; no terminal UI of the killed reference is asserted.

## 7. Gaussian first selected moment and epsilon comparison

The freshly read WS4–5 proof uses the positive spectral measure of the original covariance and the nonnegative Fourier transform of the sampled Gaussian for \(F_R\le\lambda_R\). The even nonnegative convolution gives the lower bound \(w_R\lambda_R\le F_R\), hence \(V_R\ge\lambda_RW_{R/\sqrt2}\). These unconditional statements apply at every real \(R\ge1\) and do not use the later conditional power diagnostic or an even-observation conjecture.

The resulting original endpoint marginal is at most \(CR^{-3}e^{-|x|^2/(2R^2)}\). For \(Y=(|x|_1+|y|_1)/R\), use \(Y^2\le6(|x|_2^2+|y|_2^2)/R^2\). Arithmetic-geometric mean reduces its exponential moment to the two single-endpoint exponentials with coefficient \(12a<1/2\). Pair independence is unnecessary.

For \(0<l\le1\), domination \(\nu/l\le\pi/l\), Jensen and Cauchy–Schwarz give \(\int Y\,d\nu\le Cl\sqrt{\log(e/l)}\). The \(l=0\) branch is the zero measure. This proves both marked moments in DG17 with the fixed \(h_t\). Actual loss selection can depend on the entire ordinary history.

DG16 then contains \(R^{1/3}R^{2/3}=R\), \(W_R^{2/3}\), and \(l^{1/3}[\log(e/l)]^{1/6}\). With \(W_R\asymp R^3\), the coarse scale is \(R^3\), not \(R^5\). The derivative of \(l\sqrt{\log(e/l)}\) is positive on \((0,1]\), so replacing l by \(\delta\) in the stated small-loss coefficients is justified on the full allowed interval.

For the optional positive-epsilon version, \(ne^{-an}\le1/(ea)\) and \(e^{-an}\le1\) give \(a_\epsilon\le1+(e\epsilon\kappa_*)^{-1}\). DG10 then proves DG19 with the displayed \(2a_\epsilon\), and the marked-moment factors have total degree one in that constant. Thus at fixed coupling its cost grows at most linearly in \(\epsilon^{-1}\). Likewise \((1+C)e^{-\epsilon C}\le1+(e\epsilon)^{-1}\) proves the comparison with the polynomial account. None permits \(\epsilon=0\) with a bounded exponential-account constant.

## 8. Limits, credit and verdict

The finite-field chain and its extracted path are finite. At each reached actual finite NS prefix the virtual ambient graph has only finitely many deleted edges. Common free restrictions justify one-gate marginal equality, and the finite surviving path justifies GKS without a simultaneous outer-volume/source limit. Rules and thresholds act on the already constructed actual prefix law; no discontinuous selected-core indicator is passed through unspecified weak convergence.

Proper prefix transfer uses bounded histories and finite nonnegative marked sums first. Subsequent monotone convergence retains the complete original source and laws at each fixed R. The final allowed low-covariance or likelihood overshoot is counted with its pre-query factors; the target-separating answer remains excluded by the original T. Full-space geometry and the fixed critical coupling are retained. No H/SQ family is enlarged.

The new single-author DG contribution is the plaquette-restriction proof, incidence improvement, geometric calibrations and polynomial-discount consequences. UG's virtual reconstruction and CP/CO/CK/WS mechanisms remain attributed to their actual sources. The author's bounded literature lookup adopted no external theorem; this reviewer has not used it to certify historical priority. The original SFN source reports an old finite mathematical checker, which was not executed in this review and is not new evidence here.

**Final verdict: PASS; mandatory corrections 0; new DG nonauthor review votes 1; new ancestor votes 0.** Accepted are DG1–19 in their stated domains. The remaining \(e^{-2C/3}\), origin weight and inverse reference tilt are not removed. No native frequency estimate, unweighted whole-history upper bound, positive limiting fourth deficit or conformal-limit obligation is closed.

Mathematical programs, enumerations, symbolic checkers, simulations, numerical scans and mathematical replays by this reviewer: **0**. Metadata programs verify and copy exact objects. Received author helpers are not executed. Review production changes only this fresh packet; root's separate publication of other reviewed batches has its own receipts and does not alter the DG author freeze or any other unit.
