# P18 complete independent nonauthor manuscript review

Reviewer: `survey_early_unit`. Date: 2026-10-08 UTC. The reviewer did not contribute to the P18 manuscript's authoring and wrote this review only in scratch. The manuscript's main NC1–NC31 derivation is by `survey_332_333`; `survey_334_335` contributed the new NC32–NC33 argument and reports having suggested the elementary NC6a corollary and the NC17 selected-class correction during their segmented review. Their cross-reviews therefore have explicitly different contribution boundaries. This report supplies a separate nonauthor review of the whole final manuscript.

## Exact binding and verdict

| Field | Reviewed object |
|---|---|
| Author manuscript | `/workspace/scratch/a42a54005e51/ns-critical-transversal-obstruction.md` |
| Publication path | `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-critical-transversal-obstruction.md` |
| SHA-256 | `62a7614baff27f8d7ee8c04674a44c8f1245838891f9bf47053e011441442db2` |
| UTF-8 bytes | 27,787 |
| LF count | 507 |
| Git blob SHA-1 | `09cd00efecb5db6e897916405dae649ed963923b` |
| Complete reading | All 507 lines, §§1–9, NC1–NC33 including NC6a and the complete new §8.1 |
| Verdict | **Pass, with the manuscript's stated coefficient, source-law, localization and scale qualifications. No mathematical correction requested.** |

The author file, the reviewer's frozen scratch copy `p18-ns-critical-transversal-obstruction-audited.md`, and the existing own-unit publication-path copy were independently read and hashed. All three have exactly these bytes. This review does not bind future modified author bytes without a new comparison.

The reviewer independently reconstructed the macro-source probability, the actual exposed-path certificate, the inherited deletion-budget application, the full-kernel positive-capacity optimization, the exact legal NS cylinder, its original mass and complete prediction, and the new undeleted full-prediction upper bound. The fixed inherited theorems used in that reconstruction are identified below; this is not a claim to have freshly audited every historical primary ancestor of HP, NS, GP or RC.

## 1. The model, two-point inputs and order of limits

NC1 keeps the nearest-neighbor, zero-field, free critical Ising state on the connected lattice \(\mathbb Z^3\), with coupling \(\beta_c\). The source remains \(w_L(x)=\exp[-|x|_2^2/(2L^2)]\); \(V_L\) is its full original variance and \(\delta_L=-\kappa_4(M_{w_L})/(2V_L^2)\). The two ordered endpoint pairs are independently sampled from the original \(w_L(a)w_L(b)G(a-b)/V_L\) distribution. Neither a collision normalizer nor a new conditioned source law is introduced.

The two-point input in NC2 is valid in this model. I directly reopened [ADC, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Proposition 5.1, equation (5.3), and Theorem 5.6, equation (5.24), including their surrounding model and critical-parameter scopes. Proposition 5.1 gives axial monotonicity and the comparison through the \(\ell^1\) and \(\ell^\infty\) radii. Theorem 5.6 applies to nearest-neighbor ferromagnets in \(d>2\) at \(\beta\le\beta_c\).

The manuscript's inner-cube derivation of the axial infrared estimate is correct. For \(n\ge3\), set \(r=\lfloor n/3\rfloor\). Every \(x\in[-r,r]^3\) has \(\|x\|_1\le n\), hence \(G(x)\ge g(n)\). The theorem with its small scale equal to one gives
\[
 (2r+1)^3g(n)\le\chi_r
 \le (C/\beta_c)\chi_1 r^2
 \le (27C/\beta_c)r^2.
\]
Since \(r\) is comparable to \(n\), this proves \(g(n)\le C_{\rm IR}/n\); the remaining two indices are absorbed in the constant. This proof does not use the questionable HTML intermediate equations (5.35)–(5.36). I do not certify a corrected transcription of those lines or a fresh complete proof of the historical spectral/reflection-positivity inputs.

The regular-scale input NC3 is the already reconstructed GP30–GP31 consequence of ADC P1/P4 and its abundance theorem. It uses one unbounded dyadic radius list with fixed constants, then \(R=8L\). The lower envelope holds for \(\|z\|_1\le R\), so in particular \(m_R\le g(R)\). No statement that all large scales are regular is used. The complete ADC regular-scale proof and its \(d>2\) applicability were checked in my earlier P17 block-hit review; this P18 review reuses that explicitly identified input.

For the infinite NS objects the order remains fixed \(L\), finite physical-source cutoff, true free outer exhaustion, cutoff removal, and only then \(L\to\infty\) or selection of regular scales. The finite-current localization and complete-record convergence used by NS/GP are inherited inputs at that order. The particular cylinder in NC23–NC25 has the additional direct local-density passage described in §6 below. NC32–NC33 need only finite spin-marginal convergence.

## 2. Original Gaussian macro-source probability: NC4–NC6a

The four bump supports are disjoint positive-volume neighborhoods of \(0,e_1,3e_2,e_1+3e_2\). Their union has \(\ell^1\) diameter less than \(8\), so the same choice \(K=8\) is sufficient for all the GP regular-block estimates. For large \(L\), Riemann sums give
\[
 \sum_x f_i(x/L)\ge a_iL^3,\qquad a_i=\tfrac12\int f_i>0.
\]
NC3 then gives
\[
 C_G(f_{i,L},f_{j,L})
 \ge a_*8^{-3}a_i a_j L^3\chi_R.
\]
The Gaussian unit-block \(L^2\) estimate is \(V_L\le p_W^2L^3\chi_R\), with finite \(p_W\) independent of \(L\). It controls the **same** \(V_L\) that normalizes the endpoint pairs.

Because \(f_i\le c_iW\), summing the original pair weights over the two bump supports dominates \(C_G(f_{i,L},f_{j,L})/(c_ic_jV_L)\). This is precisely the stated positive lower constant \(q_{ij}\). Independence of the two endpoint draws, before currents or records are examined, gives NC6 with \(p_0=q_{12}q_{34}>0\). The full \(V_L^2\) denominator is retained. No independence of the later port capacities or deletion factors is inferred.

For a fixed original NS record, \(h=1\) on the padded joined branch \(J\), and always \(h\ge0\). Thus NS's identity \(\delta_L=E^{\rm NS}_L h\) implies \(P^{\rm NS}_L(J)\le\delta_L\). Subtracting this event from \(E_L\) proves
\[
 P^{\rm NS}_L(E_L\cap J^c)\ge p_0-\delta_L.
\]
Consequently a defect-vanishing subsequence **inside this same regular class** has at least \(p_0/2\) original mass of macro-endpoint unjoined records eventually. NC6a does not assert that an arbitrary preselected vanishing subsequence intersects the regular class infinitely often.

The exact endpoints used later in the cylinder are at the centers where the bumps are positive, so that cylinder is included in this macro-source event on the relevant scales. Its much smaller mass is not used to prove NC6.

## 3. Actual exposed paths and the sparse certificate: NC7–NC13

At NS stopping, each exposed parity has boundary equal to its two distinct physical endpoints. A finite graph with this parity boundary has an exposed odd path between those endpoints. These are already queried paths, measurable in the stopping record. The selection does not inspect a successful future vacuum connection.

The first-exit radial construction is sound. A nearest-neighbor path from the starting point to distance at least \(4L/5\) visits every integer \(\ell^\infty\) radius \(0,\ldots,r\), where \(r=\lfloor L/4\rfloor\). Selecting the first such visits gives \(k=r+1\) different vertices. Reverse triangle inequality gives
\[
 \|x_i^\pm-x_j^\pm\|_\infty\ge |i-j|.
\]
This is a spatial separation statement for the selected transversal, not an incorrect assertion about arbitrary path-index separation.

The starting marks lie within \(L/10\) in each coordinate of their centers, and the selected points are within \(r\) of those marks. They therefore lie in the stated radius-\(2L/5\) windows. Every cross-window \(\ell^1\) distance is at most \(27L/5<8L\). On the unjoined branch the exposed paths, and hence both transversals, belong to their actual marked padded ports.

For each fixed record, deleting the actual queried edges decreases each nonnegative two-point correlation. MMS and the transversal spacing give
\[
 V_H(\mathbf1_{S_\pm})
 \le k+2\sum_{j=1}^r(k-j)g(j)
 \le k\mathcal L_r.
\]
The original cross covariance satisfies \(C_0\ge k^2m_R>0\). Defining
\(\lambda_{\rm tr}=(C_0-C_H)/C_0\) keeps the exact numerator loss in \([0,1]\). Testing the actual \(r_+\) with these two indicator vectors yields NC11. The original kernel only enlarges the nonnegative variances in the denominator; it does not replace \(C_H\) in the numerator.

The coefficient \(A_L=km_R/\mathcal L_r\) necessarily tends to zero along the regular class. If the axial series diverges, the infrared bound keeps \((r+1)g(r)\) bounded while \(\mathcal L_r\to\infty\). If it converges, monotonicity gives
\[
 \lfloor r/2\rfloor g(r)
 \le\sum_{j=\lceil r/2\rceil}^r g(j)\longrightarrow0.
\]
This proves NC12 without a fixed power law. It proves decay of this **lower-certificate coefficient only**. The manuscript correctly does not turn that result into an upper bound on \(r_+\), \(\eta_{\rm lin}\), or \(\eta_{\rm pred}\).

NC13 is also correctly paid from the existing actual NS budget. For each record in \(E_L\cap J^c\), let
\(D_{xy}=G(x-y)-G_H(x,y)\ge0\). Since the two random indicators are pointwise bounded by \(c_U^{-1}w_L\),
\[
 C_0-C_H
 \le c_U^{-2}\sum_{x,y}w_L(x)w_L(y)D_{xy}.
\]
This deterministic entrywise bound remains valid even though the indicators depend on the record. Averaging the right side uses RC4 under its original law. Dividing by the deterministic \(k^2m_R\) gives the first bound in NC13. Finally
\[
 \frac{V_L}{k^2m_R}
 \le C\frac{L^3\chi_R}{L^2(\chi_R/L^3)}
 =CL^4.
\]
The displayed \(L^4\delta_L\) is the cost of this particular envelope composition. Mere \(\delta_L\to0\) does not force that bound to vanish. The argument neither invokes pathwise PSD deletion nor establishes an impossibility theorem for every alternative estimate of the loss.

## 4. Positive capacity and the same-record joint lower criterion: NC14–NC17

For a finite set of distinct spins, finite energy gives positive probability to every spin assignment. Therefore its second-moment Gram matrix is strictly positive definite: a nonzero linear form cannot vanish on all assignments. Minimizing its quadratic form on the compact coefficient simplex gives a unique nonnegative minimizing vector. The restricted port sets are finite and nonempty, and their occurrence is record-measurable, so these deterministic full-kernel minimizers can be selected without reading a future vacuum current.

All within-window and cross-window original correlations are at least \(m_R\). Thus the full variance of either normalized positive optimizer is at least \(m_R\), while the original cross covariance is also at least \(m_R\). This proves \(\kappa_\pm\in(0,1]\), prevents a zero denominator in \(\lambda_*\), and gives \(\lambda_*\in[0,1]\) by GKS.

In the actual graph \(H\), test the two nonnegative full-kernel optimizers. Their variances are at most \(1/\operatorname{Cap}_G(T_\pm^U)\). Their actual cross covariance equals \((1-\lambda_*)\) times an original cross covariance at least \(m_R\). This proves
\[
 r_+(H;T_-,T_+)
 \ge\kappa_-\kappa_+(1-\lambda_*)^2.
\]
The target and observing coefficients in this step are genuinely nonnegative; no sign property of an inverse Gram matrix is assumed.

On \(J\), all three GP statistics are defined to be one. On \(E_L\cap J^c\), they dominate the displayed certificate because \(r_+\le\eta_{\rm lin}\le\eta_{\rm pred}\). On all remaining records they are nonnegative. Splitting this same original expectation proves the corrected NC17,
\[
 E^{\rm NS}_L\eta\ge P^{\rm NS}_L(J)+\mathcal B_L.
\]
The product in \(\mathcal B_L\) contains the two capacities and the actual deletion retention on **one and the same record under one and the same law**. No product of averages or unsupported positive-probability intersection is substituted.

A positive liminf of \(\mathcal B_L\) on the named regular class would give positive port mean and, by GP26, positive defect on that class. This is a sufficient condition. It does not by itself supply the all-real-scale liminf in GP34, the requisite full moment limit, or the original non-Gaussian limiting field. The manuscript explicitly retains those missing transfers and does not call NC17 an equivalence. The earlier path certificate only gives \(\kappa_\pm\ge A_L\), whose lower bound vanishes.

## 5. The cylinder is generated by a legal fixed NS rule: NC18–NC22

I directly reconstructed NS4 on the proposed path parities. The vertex order is increasing lexicographic order and the incident order is
\(-e_1,-e_2,+e_2,-e_3,+e_3,+e_1\). Both are fixed before endpoints and currents and independent of \(L\). Selecting the least member of the finite residual charged set does not require lexicographic order on all of \(\mathbb Z^3\) to be a well-order.

At the initial front, the five nonforward edges are queried double zero, and only the final \(+e_1\) query transports the color charge forward. At a later front its back edge is already queried, so four side edges are queried zero before its forward odd edge. The least charged vertex alternates between the two lines at each \(x_1\)-layer. Until a front reaches its terminal it has \(x_1<L\), and its terminal has \(x_1=L\). The terminals therefore cannot be queried as origins early. Their incoming odd edge cancels their initial source charge, and after the second terminal is reached both residual source sets are empty.

This verifies the whole stopping cylinder, rather than prespecifying a favorable edge set and assuming it can occur. Its query set is exactly all edges incident to the \(2L\) nonterminal vertices. On one line the degree sum is \(6L\); the \(L-1\) internal nonterminal edges are counted twice, giving \(5L+1\) distinct queried edges. The two lines are separated by \(3L\ge3\), so their queried-edge sets are disjoint. Hence
\[
 |F_L|=10L+2,\qquad |O_\alpha|=2L,\qquad
 |F_L\setminus O_\alpha|=8L+2.
\]
Every edge incident to a nonterminal really is removed. At each terminal only its incoming edge is removed. These facts are valid also for \(L=1\).

This is a boundary on the displayed legal order, and on claims meant to hold uniformly for all legal orders. It does not prevent a different fixed order from being useful for proving an original mean lower bound.

## 6. Original cylinder mass and the fixed-\(L\) infinite-volume passage: NC23–NC25

The independent queried padding parameter on a double-even edge is \(t^2\), \(t=\tanh\beta_c\). Setting all \(8L+2\) such padding variables to zero has probability \((1-t^2)^{8L+2}>0\). The padded positive graph consequently has exactly the two entire paths as its marked components. Both ports include every nonterminal and the terminal.

The exact Gaussian mark weights multiply to
\[
 \exp[-(0+1+9+10)/2]=e^{-10}.
\]
There are \(2L\) singly odd queried edges. NS6 therefore gives the original finite-box event mass in NC23 with factors \(e^{-10}\), \(t^{2L}\), the padding probability, the original \(V_{\Lambda,L}^{-2}\), and the squared parity-partition ratio. The two endpoint correlations cancel their sourced parity normalizers in NS3; they are not missing factors from NC23. No factor \(1/\delta_L\), factorial normalization, or extra source permutation is needed.

Here \(\mathcal Z_0\) is the high-temperature parity polynomial. Writing the normalized zero-field spin partition as \(\mathcal Z_0\prod_e\cosh\beta_c\) verifies exactly
\[
 \frac{\mathcal Z_0(H_{\Lambda,L})}{\mathcal Z_0(\Lambda)}
 =(\cosh\beta_c)^{|F_L|}
   \left\langle e^{-\beta_c\sum_{e\in F_L}\sigma_e}\right\rangle_\Lambda.
\]
The lower bound \((e^{-\beta_c}\cosh\beta_c)^{|F_L|}\) follows from the bounded local exponent. The upper bound one follows from the positive parity expansion under edge deletion. Using either partition convention without its cosh correction would be wrong; the manuscript keeps the distinction.

For each fixed \(L\), \(F_L\) is fixed and finite, so local spin convergence passes this strictly positive ratio directly. Summability of the fixed Gaussian source and \(|G|\le1\) pass \(V_{\Lambda,L}\) to \(V_L\). Thus NC25 gives a strictly positive event mass in the actual infinite original law. Since \(V_L\ge w_L(0)^2=1\), the explicit upper bound
\(m_L\le e^{-10}t^{2L}\) follows. This is positive mass at each fixed scale with an exponential upper bound in \(L\), not a scale-uniform positive mass. It cannot replace NC6a's positive-mass macro-source statement.

## 7. Complete prediction on all the actual ports: NC26–NC29

The actual edge deletion makes all \(2L\) nonterminal port spins isolated. In finite free boxes they are independent symmetric spins independent of the remaining graph; the same factorization passes to the prescribed free limit. The remaining terminals \(b,d\) are connected by the undeleted vertical path in the plane \(x_1=L,x_3=0\).

Each within-port Gram is therefore the identity, and the only cross-port covariance is \(u_L=G_{H_L}(b,d)\). For any nonnegative target \(v\) on the complete plus port,
\[
 V_{H_L}(M_v)=\sum v_y^2,\qquad
 E_{H_L}[M_v\mid\sigma_{P_-}]=v_du_L\sigma_b.
\]
This computes the full conditional expectation, including arbitrary nonlinear use of all observing spins. Isolated observing spins cannot add information; isolated target spins have zero conditional means. It is not merely a calculation of a trial linear predictor.

The ratio is \(v_d^2u_L^2/\sum v_y^2\le u_L^2\), and \(v=\mathbf1_{\{d\}}\) attains equality. The reverse direction is identical. The covariance and positive-cone optima attain the same value. Thus all three GP statistics equal \(u_L^2\).

A double-vacuum component can meet both complete ports only by connecting \(b\) to \(d\), since all other port vertices are isolated singletons and the two sets are disjoint. Singleton switching therefore also gives \(h=u_L^2\). The inherited fixed-record current passage justifies this identity in the infinite edge-deleted graph; it is not inferred from spin convergence of an arbitrary nonlocal event alone.

GKS and the retained vertical path give
\[
 t^{3L}\le u_L\le G(b-d)=g(3L)\le C_{\rm IR}/(3L).
\]
Consequently NC28–NC29 give genuine \(O(L^{-2})\) upper bounds on these actual-record statistics. This conclusion comes from the explicit residual spin law, not from the decay of \(A_L\).

## 8. Capacity of a straight line and what it cannot imply: NC30–NC31

Let \(N=L+1\) and let \(p\) be any nonnegative normalized coefficients on the segment. Partition its indices into consecutive blocks of at most \(r+1\) sites. There are \(\lceil N/(r+1)\rceil\) blocks. For independent \(X,Y\) of law \(p\), the probability of being in the same block is at least the reciprocal of that count by Cauchy–Schwarz, and implies \(|X-Y|\le r\). This proves the lower bound \((r+1)/(2N)\).

The finite layer-cake identity is
\[
 E g(|X-Y|)
 =g(L)+\sum_{r=0}^{L-1}(g(r)-g(r+1))
                      P(|X-Y|\le r).
\]
Inserting the probability lower bound and summing the finite differences gives at least \(S_L^g/(2N)\). For example, its unreduced expression is
\[
 g(L)+\frac1{2N}
       \left(\sum_{j=0}^{L-1}g(j)-Lg(L)\right)
 \ge \frac1{2N}\sum_{j=0}^Lg(j).
\]
This confirms the endpoint terms and constants. It is valid for every positive weight vector, not just uniform weights.

The uniform trial has variance at most \(\mathcal L_L/N\). Since
\(\mathcal L_L=2S_L^g-1\), these two variance estimates imply exactly the looser but valid capacity bounds
\[
 N/\mathcal L_L\le\operatorname{Cap}_G(P_\pm)
 \le 2N/S_L^g\le4N/\mathcal L_L.
\]
On the regular \(R=8L\) list, multiplying by \(m_R\le g(L)\) and applying the same axial-series dichotomy proves scaled-capacity decay. Restriction of a set can only decrease its positive capacity. In the proposed cylinder neither restricted window reaches its terminal, so both restricted ports contain only isolated spins in the actual \(H_L\); their cross covariance is zero and \(\lambda_*=1\).

Finally the original expectation decomposes exactly as NC31. The controlled cylinder term is \(m_Lu_L^2\), while the complement has probability \(1-m_L\to1\) and remains uncontrolled. The manuscript correctly rejects only a pointwise positive-floor inference from macroscopic endpoint separation and core connectivity. It does not infer small original mean or Gaussianity from a rare counterexample record.

## 9. The new undeleted full-prediction upper bound: NC32–NC33

This section concerns two deterministic straight segments in the **undeleted** critical model. For a nonzero nonnegative target \(v\), first work in a finite free box. HP14 bounds its complete prediction by the sourced hitting quadratic form, HP15 takes an ordinary union over the singleton observers, and HP18 identifies each singleton mass exactly. Thus
\[
 e_v^\Lambda(A)
 \le\mathsf H_v^\Lambda(A)
 \le\sum_{s\in A}\mathsf H_v^\Lambda(\{s\})
 =\sum_{s\in A}\left(\sum_{u\in B}v_uG_\Lambda(s,u)\right)^2.
\]
Nonnegative target coefficients are essential in adding the entrywise HP remainders and hitting masses. The observing experiment is the complete spin sigma-field on \(A\); no linearity restriction is imposed on its conditional expectation. The hitting quadratic form \(\mathsf H_v\) is not the residual graph \(H\).

For fixed \(L,A,B,v\), write each predictor term using the finite joint spin law:
\[
 \frac{E[M_v\mathbf1_{\{\sigma_A=\tau\}}]^2}
 {P(\sigma_A=\tau)}.
\]
Its absolute value is at most \(v_1^2P(\sigma_A=\tau)\), \(v_1=\sum v_u\). This permits continuous extension by zero if an atom probability tends to zero. Finite spin convergence therefore passes the entire inequality, while the right side contains only finitely many two-point functions. No infinite current hitting event or interchange of a supremum with an outer-volume limit is needed.

Every cross-line displacement has \(\ell^\infty\) norm \(3L\). MMS gives
\(e_v^G(A)\le N g(3L)^2v_1^2\).
After taking the free limit, translation invariance identifies the within-target Gram with the actual axial Toeplitz matrix. The preceding positive-weight lower bound gives
\(V_G(M_v)\ge S_L^g v_1^2/(2N)\).
Combining, optimizing over all nonnegative targets, and repeating in the reverse direction proves
\[
 \eta_{\rm pred}(G;P_-,P_+)
 \le\min\{1,\,2(L+1)^2g(3L)^2/S_L^g\}.
\]
The bound is independent of the target vector before the supremum is taken. It is therefore a bound for the optimized full-prediction statistic in exactly GP21's sense, including both directions.

If \(S_L^g\to\infty\), the infrared estimate bounds \((L+1)g(3L)\) and the denominator diverges. If the axial series converges, monotonicity gives \(ng(n)\to0\), so the numerator itself vanishes. The displayed bound tends to zero in both cases, for all integer \(L\to\infty\), without a power law or a regular-scale selection. The smaller statistics \(\eta_{\rm lin}\) and \(r_+\) follow.

This new upper bound does not extend automatically to arbitrary transversals, random NS ports, or actual residual \(H\), where the target variance can decrease. It also supplies no vacuum-hit upper bound: HP gives prediction below hitting mass, so the implication cannot be reversed. These restrictions are stated explicitly in the final manuscript.

## 10. Sources, actual fresh reading and limits of this review

The following adopted source bindings were independently checked against actual bytes. Historical peer inputs are at `82493f8bc3a68db1e1cbff2ad6d7195f9ac1cb04`; GP and RC are the separately frozen P17 manuscripts, not files falsely assigned to that historical snapshot.

| Input | SHA-256 | Actual P18 review reading/use |
|---|---|---|
| HP, original unit \(\texttt{work/current-hit-prediction.md}\) | `d75ee9d401c23bdbf7189a3642e9bbc9fa2bf7f4db8860dbfbf0a10be8ab94cc` | Fresh lines 1–424: finite conventions, signed-field identity, exact nonnegative posterior remainder, union/singleton formulas, and complete finite-support exhaustion through (23). NC32 uses (14), (15), (18) and the finite marginal argument. The later reflected-separator discussion is not an input. |
| NS, 3.3.4 \(\texttt{work/native-two-parity-stopping-batch14.md}\) | `495a0d14addd90e8fd753ba8fb365230f3d58aa8a41bf61710e55561298c3911` | Fresh §§1–4, NS1–NS13, including algorithm, source cancellation, cylinder, component geometry, padding and conditional hit. The read extended into NS14–NS19, which are not needed for the P18 proof. The full critical passage was already read in the earlier P17 review and is explicitly inherited here. |
| GP, own \(\texttt{work/stopped-source-hit-comparison.md}\) | `6078e419822822fa46c91904306c1a1053c93a7d7b32b39a6590dd7fcb1ae027` | Earlier complete independent GP review remains separately bound. Fresh lines 172–365: GP19–GP36, exact optimized statistics, original-law composition, fixed-scale passage, complete regular-block derivation and limitations. |
| RC, own \(\texttt{work/ns-residual-covariance-budget.md}\) | `883b9768a4c08c960cd77edca5dceb545d0fbdef7d672ce531c62928366b386f` | Fresh §§1, 3–4.1 and 8: RC1–RC4 statements, actual queried-edge comparison, entrywise signed envelope, Gaussian normalizer, same-class composition and functional source cutoff. RC4's exact inherited physical-union budget is adopted from P17 with its separate full review; this report does not claim a new full B2/B4 ancestor audit. |
| Own \(\texttt{work/native-path-capacity-defect.md}\) | `13b139df310fdd14ac16bc61180e5c580dab723189823bc803a2579b1a199d1c` | Fresh §3, lines 141–183, for the prior transversal construction and its source-law boundary. P18's radial argument was reconstructed directly. The earlier native/independent-augmented contact law is not substituted for NS. |
| Peer 3.3.2 \(\texttt{work/native-path-capacity-anchor.md}\) | `98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3` | Hash checked as an attribution/comparison locator. I did not freshly read or certify its full theorem in this P18 review; the finite positive-capacity and layer-cake arguments above were reconstructed directly from the P18 text. |

ADC primary fresh reading in this review is Proposition 5.1 and Theorem 5.6's exact statement, parameter range and surrounding explanatory text. The regular-scale theorem's full proof and ADS critical-localization scope were independently read earlier for P17 and remain limited to that recorded reading. No dimension-four scaling theorem, complete new proof of infrared bounds, or general theorem of growing-source uniform localization is claimed here.

The manuscript's all-author/source paragraph accurately distinguishes the two contributions and their segmented reviews. This review's whole-manuscript independence does not raise any unit's evidentiary standing. The mathematical conclusion remains determined by the actual arguments and source assumptions.

I did not run a new finite enumeration or an external publication command. The cylinder replay, counts, partition normalization, conditional prediction and positive-weight estimates were checked analytically. The supporting scratch metadata is in `p18-review-source-bindings.json`. The review binds the unchanged author manuscript above, not subsequent handoff, registry or publication-state edits.

## 11. Remaining original obligations

The real new lower task is positivity of the same-record joint quantity \(\mathcal B_L\), or another positive actual NS port mean. Macro-source probability is already positive on the regular class; the two long exposed paths alone supply a vanishing lower-certificate coefficient. The total RC deletion budget alone costs \(L^4\delta_L\) on those sparse witnesses. The legitimate thin-cylinder and undeleted-line calculations identify restrictions on geometry-based inferences while leaving almost all original record mass untreated.

No positive \(\liminf\mathcal B_L\), full-real-scale transfer, fixed-power normalization, unique full scaling limit, required full mixed-moment limit, final OS conjunction or Möbius covariance is established here. The manuscript expressly leaves **all original O1–O5 open**. It also does not solve ordinary-fold \(\Gamma\) positivity or the original dense-count entropy lower mechanism. The complete final P18 manuscript passes at exactly this scope.

