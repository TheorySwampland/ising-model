# Independent review: accepted contact, gate-tree cost and post-record selection

2026-10-08 UTC. Reviewer: root, Ising 3.3.5. Author of the reviewed manuscript: accepted_depth. Root assigned the broad geometry direction and, after the author reported the long-path extension, asked the author to include that extension before review. Root did not provide the AG6–AG31 derivations to the author. This review independently reconstructs them. Earlier NR/AC/AD source work is retained and disclosed below; it is not relabeled a fresh independent audit of every historical primary paper.

**Verdict: the complete author v2 passes within its stated finite-graph and original-average scopes. No mandatory mathematical correction was found.** The fixed-parameter exponential budget, optimization over gate trees, prior-weighted parameter selection, and the logarithmically divergent counterexample are valid. The optimized tree toll and all AD messages remain unpaid in the original critical average.

## 1. Exact subject and evidence

The complete 510-LF author v2 was read, including all 31 numbered displays, the scope discussion, both finite calibrations and the appended version record.

| Object | Bytes / LF | Git blob | SHA-256 |
| --- | --- | --- | --- |
| work/accepted-depth-response.md | 25205 / 510 | 24815c22ea64110921be85ed8f8ae0a895dd64bd | 6dd0780851f69b94b1589e8d7adb813c6ffa54dbed9c00a60b50414a9ded5913 |
| input/accepted-depth-source.json | 28943 / 503 | 9a0678af9483c73cd12b0c19185bf2be2a780a72 | c7887b8735b1aadc47f5b1bbf1db7c3581d3accf6fc50f80e83b5cc3fd9db38b |

The author v1 is exactly the first 21998 bytes and 441 LF of v2. Its blob is 25df5d06df93de9d2e75f43a2235dd27f9dd9feb. The appended 3207 bytes contain AG29–AG31 and their calibration. Both author versions were still awaiting independent review; this is not a claim of a separate v1 pass.

The [review source record](../input/accepted-depth-review-source.json) lists the freshly verified identities, actual reading ranges, unchanged archived checker copies and exact subject binding. The two author scripts were each actually executed once. The author confirmed that the source field author_execution_count=2 is their cumulative total, not two runs of the first script. This review read both scripts and their captured outputs without presenting a repeated execution as a new independent check.

## 2. The original measure, all odd edges and the fixed kernel

Keep the original root distribution, partner weights and two physical sourced currents. On nonconnection, K and L are complete positive-support root components. The inherited AC color exchange inside L preserves the two-color odd-edge union and gives
\[
\mu=\mathbf1_{E^c}\mathsf P_\rho
 =\mathbf1_{K\cap L=\varnothing}W_H(K,L)^2
                 \rho(x,y)Q_H^x(dK)Q_H^y(dL),\qquad
\mu(1)=1-r .
\tag{RAG1}
\]
The Q product is a representation of this subprobability. It does not add two vacuum currents to the physical experiment. The marked coincidences inside each source pair remain present.

After fixing both complete parities, every edge odd in at least one color is forced. In particular a double-odd edge cannot be thinned. On the complement, two even count sums give probability
\(1-\operatorname{sech}^2J_e=\tanh^2J_e=p_e\) of positive support. These support bits are independent. The split with probabilities \(\eta p_e\) and
\((1-\eta)p_e/(1-\eta p_e)\) has exactly this union probability. Given a final occupied double-even edge, its base label has conditional probability \(\eta p_e/p_e=\eta\). It remains independent of the other auxiliary labels, even when the full physical counts are kept and labels are attached afterwards.

I rederived NR's deletion of the complete target base component C. After revealing the entire reserve on its complement, let K° be the x component there. A connection occurs exactly when a still unread K°–C edge opens. Its conditional failure probability is
\(\exp(-Y_\eta)\), with the exact sum of the logarithmic edge factors. The off-base channel has mass \(1-r_\eta\). Consequently
\[
\int R_\eta\,d\mu=1-r_\eta,\qquad
\int(R_\eta-1)\,d\mu=r-r_\eta.
\tag{RAG2}
\]
On nonconnection, C lies inside the final L; this returns the same expectation to the stated internal thinning kernel. Unmarked base components outside C were retained in K°. The identity does not normalize by \(1-r\).

For a compatible fixed mark/parity fiber, the same proof holds with that fiber's own r and \(r_\eta\). This is the correct interpretation in both path counterexamples. The AC cost-tail theorem used later is instead an original-mixed-law statement and cannot be carried into an arbitrary fiber.

## 3. Jensen and Harris bounds really share one conditional expectation

For each contact edge, conditional Jensen pays its inclusion probability \(\kappa_\eta(v)\). The concavity inequality
\(\log(1-\eta p)\ge\eta\log(1-p)\) yields
\(\alpha_e^\eta\ge2(1-\eta)\ell_e\). Thus AG6 is a deterministic lower bound on \(R_\eta(\omega)\).

For the Harris version, partition the contacted O components into disjoint blocks. If all components of a block are captured, all its contact factors occur in \(e^{Y_\eta}\); otherwise replacing them by one only decreases this exponential. The indicators that whole blocks are captured are increasing functions of the independent auxiliary labels. A one-bit covariance calculation, followed by conditional induction and multiplication of nonnegative increasing functions, proves the required product lower bound. No positive association of the physical current measure is asserted.

Every grouping is chosen from the final physical record before sampling the auxiliary thinning labels. All candidate deterministic expressions are bounded above by one and the same \(R_\eta(\omega)\). Their maximum is therefore still a valid lower bound, and RAG2 pays its exponential integral. This pointwise argument is why this type of record-dependent optimization is allowed.

## 4. Gate trees, exact cost and the positive excess

Contract all O components in L. Distinct parallel gates use disjoint original edges; hence for a gate with m occupied double-even edges its opening probability is
\(s_\eta=1-(1-\eta)^m\), independently across the gates in a chosen tree. This remains true for unequal physical couplings: the internal posterior label rate is \(\eta\), whereas the physical reserve rate is a different quantity.

For a rooted tree \(\tau\), opening all its gates has probability \(e^{-\Lambda_\eta(\tau)}\) and suffices to capture every tree vertex. It need not be necessary for capture in the full contracted graph. Therefore
\[
R_\eta\ge 1+e^{-\Lambda_\eta(\tau)}
                      (e^{a_\eta T_\tau}-1),\qquad a_\eta=2(1-\eta).
\tag{RAG3}
\]
All contact-edge multiplicities are retained in \(T_\tau\). The zero-edge root tree is allowed.

For \(t,\lambda\ge0\),
\[
1+e^{-\lambda}(e^t-1)\ge\max\{1,e^{t-\lambda}\}.
\]
The author’s minimum cost satisfies
\[
T_{\rm all}-\mathcal L_\eta
 =\max_\tau\{T_\tau-\Lambda_\eta(\tau)/a_\eta\}\ge0 .
\]
Also \(\mathcal L_\eta\ge0\), because each tree covers only some contacts and has nonnegative cost. Optimizing RAG3 and applying RAG2 gives exactly
\[
\int\{\exp[a_\eta(T_{\rm all}-\mathcal L_\eta)]-1\}\,d\mu
 \le r-r_\eta.
\tag{RAG4}
\]
There is no union bound over the tree family and no tree-count factor. The statement is nevertheless conditional on one fixed \(\eta\); it does not permit selecting a different \(R_\eta\) afterwards.

The fixed cost class AG15–AG16 is also valid. A path with gate cost at most B supplies \(\kappa_\eta(v)\ge e^{-B}\) for its endpoint. Jensen then pays all contacts in that class with exponential coefficient \(a_\eta e^{-B}\), however many single edges the path contains.

## 5. The accepted-average denominator and its exact remaining terms

For any nonnegative T with \(\int(e^{aT}-1)d\mu\le b\), Markov, the exponential series and Jensen under \(\mu/(1-r)\) give all three assertions of AG17. The \(r=1\) case has zero subprobability and uses no conditional normalization.

The AD insertion theorem supplies
\(\log W\le T_{\rm all}+\mathsf C_H^\pi\), with all partial-domain even messages nonnegative and retained. In the actual critical cubic setting, the previously reviewed AC estimate bounds this entire displayed cost by \(5|K|\) and constructs the same good-history event so that its bad-history integral is at most \(\varepsilon(1-r)\). This constant is not asserted for an arbitrary finite graph or arbitrary coupling.

Decompose the good-history direct contact as its paid excess
\(T_{\rm all}-\mathcal L_\eta\) plus its toll \(\mathcal L_\eta\). RAG4 and AG17 then give
\[
J\le (r-r_\eta)/a_\eta+
\mathcal R_{\eta,\varepsilon}^{\rm tree}
+\varepsilon(1-r).
\]
Substituting into the exact \(r\ge h-2J\) yields
\[
r(1+2/a_\eta-2\varepsilon)
 \ge h-2\mathcal R_{\eta,\varepsilon}^{\rm tree}
       -2\varepsilon+2r_\eta/a_\eta .
\tag{RAG5}
\]
Dropping the last nonnegative term and taking the positive part is exactly AG19. At \(\eta=1/2\) the denominator is \(3-2\varepsilon\). It is fixed because \(\eta\) is fixed; it does not prove the numerator positive.

The remaining average includes the optimized tree toll and every AD message. In particular the proof does not move a partial-domain covariance decrement to the final deleted graph, which would require a separate theorem. Nor does small positive-even component size bound this tree cost.

## 6. Two-edge and n-edge failures of free parameter selection

On the legal path fiber with repeated roots, both currents are vacuum currents and all parity edges are empty. Every support bit is independent Bernoulli(p). On a two-edge path, the two records with one missing edge each have mass \(p(1-p)\). Their kernel excesses are
\[
(1-\eta)p/(1-p),\qquad
\eta(1-\eta)p/(1-p).
\]
Thus the fixed-\(\eta\) integral is \(r(1-\eta^2)\), while choosing respectively \(0\) and \(1/2\) after seeing the record gives \(5r/4\). These are exact sums of the full even-count laws, not truncated-current numerical examples.

For n edges, there is contact precisely when one edge is missing. Let d count the occupied edges between that contact and the target root. Each depth \(0,\ldots,n-1\) occurs once, and its contribution is \(r(1-\eta)\eta^d\). For d positive, direct differentiation gives the maximizer \(d/(d+1)\); d=0 gives the boundary maximizer zero. Hence the independently recomputed excess is
\[
\frac1r\int(R_{\eta(\omega)}-1)d\mu
 =1+\sum_{d=1}^{n-1}\frac{d^d}{(d+1)^{d+1}}=S_n .
\tag{RAG6}
\]
If \(\eta\) is restricted to be strictly positive, use any positive \(\epsilon\) at d=0 and retain the other maximizers. The ratio is exactly \(S_n-\epsilon\); the same divergence persists.

The elementary logarithmic bounds give
\[
\frac1{e(d+1)}
\le\frac{d^d}{(d+1)^{d+1}}
\le\frac1{e(d+1)}
+\frac1{2\sqrt e\,d(d+1)} .
\]
The correction is summable. Therefore
\[
S_n=(1/e)\log n+O(1)\longrightarrow\infty,
\tag{RAG7}
\]
including the explicit harmonic bounds in AG31. No finite constant C independent of path length can rescue the freely selected parameter bound in this conditional finite class.

These paths have maximum degree two and any fixed positive finite coupling may be used. This strengthens the finite-fiber obstruction. It does not assert that their probability in the original full critical Gaussian source mixture is appreciable.

## 7. Why the fixed-prior replacement is valid

For a predetermined countable menu \((\eta_j,\pi_j)\) and nonnegative exponents \(Z_j\) below their respective \(\log R_{\eta_j}\),
\[
\int\left(\sum_j\pi_j e^{Z_j}-1\right)d\mu
\le\sum_j\pi_j(r-r_{\eta_j})
=r-\sum_j\pi_jr_{\eta_j}.
\tag{RAG8}
\]
Tonelli is legitimate. On a finite physical graph each candidate is bounded by \(2T_{\rm all}\), so the pointwise mixture is finite as well.

For any measurable selection \(j(\omega)\),
\[
\sum_j\pi_j(e^{Z_j}-1)
 \ge\pi_{j(\omega)}(e^{Z_{j(\omega)}}-1).
\]
This proves AG25 and, by Markov, its exact logarithmic threshold in AG26. The prior weight cannot be omitted. A scale-dependent menu is possible only with its actual scale-dependent prior penalty. The physical current law is unchanged.

## 8. Reliable deep gates and the fine-path comparison

At \(\eta=1/2\), n gates each containing m occupied double-even edges have exact capture probability \((1-2^{-m})^n\). Choosing even \(m=O(\log n)\) with \(n2^{-m}\le1/4\) gives capture at least \(3/4\), hence gate cost at most \(\log(4/3)\). The positive exponent in AG16 is then at least \(3/4\), without a bound on n.

The comparison with PC's optimized fine-path capacity was checked from its actual finite proof, not just from a trial distribution. On \(\{1,\ldots,m\}^n\), expand the overlap kernel:
\[
\mathcal I(\nu)=\sum_{J\subset[n]}(\eta^{-1}-1)^{|J|}
                    \sum_a\nu_J(a)^2
\ge[1+(\eta^{-1}-1)/m]^n .
\tag{RAG9}
\]
The uniform product distribution attains equality for every marginal. Its inverse at \(\eta=1/2\) is \((m/(m+1))^n\), which tends to zero for logarithmic m. Thus the discrepancy is with the complete optimized fine-certificate family.

PC's rectangular perimeter \(P_m\) has m vertices and is an induced chordless even cycle for every admitted even \(m\ge8\). Taking its Cartesian product with the n-step interval produces precisely the desired rung bundles after all cycle components are contracted. The author's variant assigns count one to each cycle, count two to each rung, and zero to the second current. All vertices have even first-current parity. Adding an isolated repeated root adjacent to the last layer, with that crossing edge closed, realizes a legal nonconnection support inside a full finite cubic box. Additional box edges with zero count do not alter the construction. The positive source weights only show strictly positive finite probability; no uniform probability lower bound follows.

## 9. Source reading and validation boundaries

The reviewer freshly read and reconstructed the following:

- Complete AG v2 and its complete source record.
- NR lines 20–197 and 248–351: the original mark/partner law, W2 lifting, parity/reserve kernel, exact internal expectation, accepted-cost combination and ordered-limit scope. Earlier full batch-14 reading and its nonauthor review are retained.
- AC lines 1–232: exact original accepted lift, finite conditional even-tail construction, critical constant scope, AC19 and the \(5|K|\) envelope. The historical FSS and other primary audits are retained.
- AD lines 152–279: the actual insertion order, exact partial-domain even polynomial, direct contact and all local-message terms. The previously reviewed upstream two-point bound is retained.
- Peer PC lines 57–148 and 238–282 at the fixed commit: full gate and optimized finite capacity proof and the legal cubic realization, including its rarity. These cover the mathematical PC statements used by the new gate argument.
- Both complete new author checker scripts and captured results, with their script/result fingerprints. No additional mathematical test execution is claimed.

The other ID, AB, AQ, NS and HP files in the author's source record were checked for exact fixed-tree identity and for the author's stated reading scope. They are contextual route comparisons, not premises of this independent new-proof reconstruction. The reviewer does not claim to have freshly read them all in full.

The four-vertex enumeration includes forced graphs beyond the physical source-parity class, so its 9984/15865/26832 comparisons check the conditional Bernoulli theorem. The 27 path models and 6132 support states check actual legal path fibers. Neither finite calculation proves a critical-average estimate. The source record's two executions are author calculations; the review's substantive independent verification is the analytical reconstruction above.

## 10. Limit order and remaining research gate

All exponential and parameter-selection statements are finite statements, with the exact original source weights. The original critical application must first fix its real scale and heat parameter, pass through the already specified free outer boxes and source cutoff, and only afterwards vary the scale. Applying upper/lower limits to finite inequalities is allowed; convergence of unbounded full-cluster tree costs has not been proved by local spin-moment convergence.

AG19 would become a positive response criterion only after a uniform original-average estimate gives its numerator a strictly positive margin at fixed \(\eta,\varepsilon\). The alternative fixed gate-cost class likewise requires its actual residual estimate. Positive probability under a chosen conditional parity fiber does not provide this margin.

The proof therefore advances the paid direct-contact part and identifies an exact invalid adaptive shortcut. It does not establish the positive fourth amplitude, the fixed pure-power full-mesh field, all Schwartz moments, Ward/contact closure, scalar OS/clustering or full conformal covariance required by the original problem.
