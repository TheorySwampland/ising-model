# Read-only intake: actual grid covariance budgets and ghost-response excess

Reader: new_unit_intake, Ising 3.3.3. Date: 2026-10-08 UTC. This is a bounded complete-source intake, not a new mathematical theorem or an additional independent review. No repository, unit, source object, or remote ref was modified.

The fixed snapshot is **`e72a70bb91f85bfb19c9fd2d4dbda962bb18b5ef`**, root tree **`99d52eb8a3ae859adccfa51fb0a83a7e0bfb95b4`**, commit time **2026-10-08T22:08:14Z**, parent **`08c9a2bfb9d68af4985323a87780c2e4225a1098`**. Its tip is the peer339 batch03 publication; the selected peer338 files are read from that same checkpoint, not asserted to have been authored by the tip commit. The commit/root-to-research identity was already directly retrieved for the immediately preceding batch77 intake. Here I freshly fetched the research tree, both unit trees, and their work/msg trees, then fetched the four selected immutable blobs. All traversed trees were untruncated; all four bodies matched their expected Git blobs exactly. The peer339 text's `2026-10-09, Asia/Shanghai` date is retained as authored, without silently replacing it by a different UTC date.

The complete reading is **1361 LF**: CQ main 392 and review 249; GR main 628 and review 92. All definitions, proof text, limitations, verification claims, authorship disclosures and the late GR §7.3 are included. Neither tool output was truncated in these four complete reads. The separate `source-index.json`, `source-identities.json` and `read-scope.json` bind file identity, retrieval and reading scope.

## 1. Findings that affect an original-law research route

| Source | Actual new control in its declared law | What it does not control |
| --- | --- | --- |
| Peer338 CQ1–31 | In the original one-replica critical state and fixed spin-grid observation, an annealed joint exponential inequality for predictor and remaining variance budget; a finite-scale shrinking-layer predictor bound near the pathwise variance ceiling; a signed mixed fourth budget. | No conditional Gaussian MGF given the variance, no self-averaging of conditional variance, no prescribed sign of its covariance with squared predictor, no unique retained-record law. |
| Peer339 GR8/13–16 | Exact first-current deletion-pressure identity under the original zero-field ordered source-pair/current law, and an exact decomposition subtracting positive-field raw two-point growth from ghost attachment. | No lower bound for a typical original current's macroscopic deletion loss, no positive critical amplitude. The already published two-current squared-ratio formula is stronger as a response certificate. |
| Peer339 GR33a–d | An actual finite-graph comparison of first-current attachment with original zero-field endpoint marks to a deterministic overlap of the original correlated pair prior and its independent marginal product, with an explicit fourth-defect error. | This is not unchanged-current-kernel record contiguity: the current is genuinely sampled in the positive-field graph. A positive attachment or positive overlap reference alone is compatible with Gaussianization. |

These are law-specific inputs, not interchangeable conditional experiments. CQ's record is one-replica spin-grid data. GR uses zero-field marked current components for its deletion expectation but positive-field currents for its ghost event. Neither directly replaces the two-replica allocation target or supplies the missing original Gaussian-source current capacity or retained-avoidance lower bound.

## 2. CQ: actual predictor versus remaining conditional-variance budget

CQ fixes a **nonnegative smooth compact reference** \(\psi\), at every real \(L\ge2\), with its own exact variance normalizer:

\[
 X=\Gamma_L^{-1}\sum_x\psi(x/L)\sigma_x,
 \quad EX=0,\quad EX^2=1,
 \quad P=E[X\mid\mathcal F_r],
 \quad Q=\operatorname{Var}(X\mid\mathcal F_r),\quad D=1-Q.
\]

Here \(\mathcal F_r\) is the original fixed spin-grid record, \(2\le r\le\lfloor L\rfloor\). Nonnegative coefficients and the cell signed-field covariance domination give **pathwise** \(0\le Q\le1\). Total variance gives \(EP^2=ED\), and the positive-source pairing bound gives the sharp MGF ceiling \(Ee^{tX}\le e^{t^2/2}\), hence the same marginal ceiling for \(P\). None of these unit-variance assertions is claimed for arbitrary signed probes with their own variance normalizers.

The reproduced pressure argument defines cell proxies \(a_C\), \(S=\sum_Ca_C^{3/2}\), and \(\lambda_{\rm rem}=2S/3\). Writing \(q_r=\chi_r/\chi_{\lfloor L\rfloor}\) and \(\rho=r/L\), its deterministic bounds give

\[
 \lambda_{\rm rem}\le C_\psi q_r^{3/2}\rho^{3/2},
 \qquad
 \left|\log E(e^{tX}\mid\mathcal F_r)-tP-t^2Q/2\right|
 \le\lambda_{\rm rem}|t|^3\quad(t\in\mathbb R).
\]

This pressure estimate is explicitly credited to the separate source-response manuscript. It holds pathwise in the grid configuration for all real tilt values, by bounding each tilted cell's third centered moment uniformly and using conditional independence of cells. The conditional covariance and moment domination here is an adopted batch02 input, not newly independently audited by this intake.

The lower pressure bound followed by the original global MGF ceiling proves CQ10:

\[
 E\exp(tP-t^2D/2)\le e^{\lambda_{\rm rem}|t|^3}.
\]

This is an **annealed joint** constraint. It cannot be conditioned further on \(D\) to infer that \(P\mid D\) is subgaussian with variance \(D\). CQ11–12 integrates the inequality against a Gaussian factor with the necessary cubic damping \(e^{-\lambda_{\rm rem}|t|^3}\). Removing that damping at finite positive remainder would produce a divergent integral.

For a variance-layer tolerance \(\varepsilon\in[0,1]\), CQ13–16 proves

\[
 \Pr(|P|\ge s,D\le\varepsilon)
 \le2\exp\left[-\tfrac14\min\left\{
 s^2/\varepsilon,\ s^{3/2}/\sqrt{\lambda_{\rm rem}}
 \right\}\right],
\]

and in particular

\[
 E[P^2\mathbf1_{\{Q\ge1-\varepsilon\}}]
 \le C_\psi\left(\varepsilon+
       \frac{\chi_r}{\chi_{\lfloor L\rfloor}}\frac rL\right).
\]

The source calls this tolerance `delta`; it is **not** the original Ising fourth-cumulant defect. Its `lambda` is the deterministic pressure-remainder constant, not the Gaussian-source normalization in our other files. The theorem bounds a shrinking neighborhood below the already deterministic ceiling \(Q=1\), not a new probability bound above that ceiling.

CQ17–22 separately expands the exact conditional fourth moment. If \(T_3,T_4\) are the sums of cell conditional cumulants,

\[
 \kappa_4(X)=E(P^4-6P^2D+3D^2)+4E(PT_3)+ET_4.
\]

The cell proxies control the last terms, and positive-source \(\kappa_4(X)\le0\) yields

\[
 E(P^4-6P^2D+3D^2)\le C_\psi q_r^{3/2}\rho^{3/2}.
\]

Spin flip makes \(ET_3=0\), but does not remove \(E(PT_3)\). This signed joint budget cannot be replaced by a separate estimate on \(\operatorname{Var}Q\), nor extracted by comparing fourth coefficients of a finite-scale bound with a cubic \(|t|^3\) error.

For deterministic \(r(L)=o(L)\), the error tends to zero. Along a joint subsequence, \((P,D)\) has a limit satisfying \(D_*\in[0,1]\), \(EP_*^2=ED_*\), spin-flip symmetry and

\[
 E e^{tP_*-t^2D_*/2}\le1,
 \qquad
 E\left[\sqrt{\frac a{a+D_*}}
      e^{P_*^2/[2(a+D_*)]}\right]\le1\quad(a>0).
\]

Thus \(P_*=0\) on \(D_*=0\), with the stated quantitative small-layer moments. The inherited cell replacement theorem identifies the corresponding **chosen scalar subsequential law** as \(P_*+\sqrt{1-D_*}Z\), with \(Z\) independent standard Gaussian. It does not determine the joint law of \((P_*,D_*)\) or make it independent of the subsequence.

CQ's exact Gaussian examples show why these restrictions do not force self-averaging or non-Gaussianity: a nonconstant random variance split can still complete to a standard Gaussian, and an adaptive Gaussian observation can produce the opposite sign of \(\operatorname{Cov}(P^2,Q)\) while satisfying the exact zero-error exponential identity. They are explicitly non-Ising tests of the reduced conditions, not counterexamples to an additional theorem about the fixed physical grid. The attempted direct Lebowitz argument for centered cells is stopped because subtracting a nonlinear predictor destroys the original linear-spin-source form.

The remaining physical input is joint-record control **away from the variance ceiling**, such as a genuine conditional-variance fluctuation estimate or a contraction selecting its law. No result here transfers the estimate to a different positive Gaussian source by renormalization alone, to the two-replica allocation \(m\), or to a source-conditioned current kernel.

## 3. GR: finite exact laws and the subtraction that matters

GR fixes a finite free zero-field pair-Ising graph \(H\) with finite nonnegative couplings and an arbitrary nonzero nonnegative source \(w\). Write \(M=\sum w_x\sigma_x\), \(V=E_0M^2\), and \(L_H(h)=E_0e^{hM}\). On every induced complement, the source keeps its original restricted weights and couplings. The magnetic ghost coupling is exactly \(h w_x\), with no hidden inverse-temperature factor.

There are two distinct ordered mark priors,

\[
 \pi_0(x,y)=w_xw_yG_0(x,y)/V,
 \qquad \pi_h(x,y)=w_xw_yG_h(x,y)/R(h),
 \quad R(h)=E_hM^2.
\]

Repeated marks remain marked vacuum currents; the marked vertex is not discarded. Zero original pair partitions can occur on disconnected graphs even where the positive-field raw pair is positive. All divisions omit zero original numerators first.

Under \(\nu_0\), draw marks from \(\pi_0\), then a **single zero-field sourced current**, and let \(T\) be the complete positive-support component of its first mark. This is not a sourced-plus-vacuum union law and is not an odd-edge record. GR8 proves

\[
 G_h(x,y)\Pr_{H_h}^{x\triangle y}(x\not\leftrightarrow\mathfrak g)
 =G_0(x,y)E_{H}^{x\triangle y}
       \frac{L_{H\setminus T}(h)}{L_H(h)}.
\]

The proof fixes the complete first component, closes every physical crossing edge and incident ghost edge, and leaves one complement partition. The special two-current ghost-switching identity is separately proved by a deterministic path color involution on distinguished edge copies. Its proof includes repeated marks; no unread general switching proof is substituted.

Define \(A_1(h)\) as the ghost-attachment **mass weighted by the actual positive-field raw pair**; define \(A_{\rm alt}(h)\) as the mass where only the union with the vacuum current reaches the ghost. Then GR13 gives exactly

\[
 A_1(h)=R(h)-V+B_1(h),
 \qquad V-\operatorname{Var}_h(M)=B_1(h)+A_{\rm alt}(h),
\]

where

\[
 B_1(h)=V E_{\nu_0}\left[1-
               L_{H\setminus T}(h)/L_H(h)\right]\ge0.
\]

The mass \(R-V\ge0\) is raw two-point growth. A lower bound on \(A_1\) can be entirely consumed by it. The useful response input is the excess \(B_1\), the alternating remainder, or a directly proved deletion loss; a bare ghost-connection lower bound is insufficient.

For \(a_1=E_{\nu_0}(V-V_{H\setminus T})/V\), positive-source moment comparison gives the finite bound

\[
 B_1(t/\sqrt V)/V\ge\tfrac12t^2e^{-t^2/2}a_1,
 \qquad a_1\ge E_{\nu_0}\sum_{x\in T}p_x,
 \quad p_x=\frac{w_x(G_0w)_x}{V}.
\]

This keeps original source weights and induced-domain correlations; it is not a proved positive macroscopic probability or amplitude. The existing peer334 GG8 identity is explicitly credited and reconstructed as GR17. With the same marks and a zero-field sourced-plus-vacuum component \(K\supseteq T\),

\[
 \frac{\operatorname{Var}_h(M)}V
 =E_Q\left[\left(\frac{L_{H\setminus K}(h)}{L_H(h)}\right)^2\right],
 \qquad
 E_Q\frac{V-V_{H\setminus K}}V
 =\frac{-\kappa_4(M)}{2V^2}.
\]

The square is **inside** the expectation. Consequently \(0\le a_1\le-\kappa_4(M)/(2V^2)\). The full two-current formula is the stronger existing response certificate; the new single-current split is not a new proof of a positive fourth amplitude. No extra ghost activities, padding claims or unrelated capacity results from peer334 are adopted in GR or in this intake.

## 4. Original-mark ghost calibration and its relation to pair reweighting

Let \(K_4=-\kappa_4(M)/V^2\), \(\mathfrak m(t)=E_{t/\sqrt V}M/\sqrt V\), and \(\mathfrak c(t)=\operatorname{Var}_{t/\sqrt V}(M)/V\). The source's Lee–Yang input and its explicit derivative calculation give

\[
 0\le t-\mathfrak m(t)\le K_4t^3/6,
 \qquad 0\le1-\mathfrak c(t)\le K_4t^2/2.
\]

Here \(K_4=2\delta\) in our usual normalized fourth-defect convention; its symbol must not be confused with the two-current component \(K\) or a covariance operator.

GR22 then proves that **every** Gaussianizing finite positive-source family \(K_4\to0\) retains positive first-current ghost probability under \(\pi_h\), converging to \(t^2/(1+t^2)\) for fixed \(t>0\). GR's high-temperature Curie–Weiss proof separately retains \(\pi_0\), including diagonal marks, and obtains \(\beta t^2/(\beta+t^2)>0\) while \(K_4\to0\). Its MGF and moment limits are derived analytically in the text. The complete graph and independent dimers are finite physical pair-Ising calibrations, not nearest-neighbor critical cubic counterexamples.

The most direct original-pair comparison is the late GR33a–d. It defines the deterministic overlap reference

\[
 q_t=\sum_{\pi_0(x,y)>0}\pi_0(x,y)
      \frac{t^2p_xp_y}{\pi_0(x,y)+t^2p_xp_y},
 \qquad
 p_1^0(t)=E_{\pi_0}\Pr_{H_{t/\sqrt V}}^{x\triangle y}
                       (x\leftrightarrow\mathfrak g).
\]

The exact one-sided bounds are

\[
 -[t^2-\mathfrak m(t)^2]-[1-\mathfrak c(t)]
 \le p_1^0(t)-q_t\le1-\mathfrak c(t),
\]

and therefore

\[
 |p_1^0(t)-q_t|\le K_4(t^2/2+t^4/3).
\]

The proof uses the original nonnegative field ray: \(0\le C_h(x,y)\le G_0(x,y)\), \(0\le m_x\le h(G_0w)_x\), and raw GKS \(G_h\ge G_0\). For a pair with \(g=G_0>0\), set \(C=C_h\), \(a=m_xm_y\), \(b=h^2F_xF_y\). Inserting \(a/(g+a)\) between \(a/(C+a)\) and \(b/(g+b)\) gives the two one-sided errors. Their weighted sum is paid by the magnetization-square and susceptibility deficits. Changing the full-union event to the first-current event costs the alternating mass only on the lower side. This keeps the stated constant without paying the same loss twice.

The weights \(p\otimes p\) are the independent product of the **original** marginal of \(\pi_0\). Thus the reference has a useful relation to the source-pair objects in PR/PRW. On positive \(\pi_0\)-support it is the nonlinear average of the likelihood ratio \((p_xp_y)/\pi_0(x,y)\); missing support in disconnected graphs is retained, and Jensen gives \(0\le q_t\le t^2/(1+t^2)\). However, this result is not a lifting through a common unchanged conditional current kernel: the event defining \(p_1^0\) uses **positive-field** sourced currents. It cannot be declared a new complete-record Radon–Nikodym or retained-avoidance estimate. A positive \(q_t\), and hence positive original-mark attachment under small fourth defect, is compatible with Gaussian response; the required response excess is still absent.

## 5. Critical-state passage and remaining original-source boundary

GR §8 returns to the actual infinite free critical nearest-neighbor state with a fixed nonnegative **compact** smooth source \(f(x/N)\), at fixed real source scale \(N\) and \(h_N=t/\sqrt{V_N}\). It first takes genuine finite outer free boxes with that same physical field. Bounded-source spin moments, MGFs and derivatives converge under the prescribed exhaustion. It states limsup inequalities for current deletion quantities where no infinite component law was constructed, for example

\[
 1-\operatorname{Var}_{h_N}(M_N)/V_N
 \ge\limsup_{H\uparrow\mathbb Z^3}
          B_{1,N,H}(h_N)/V_{N,H}.
\]

Only after that fixed-source passage may the source scale vary. The text does not form an infinite ghost partition, assume a jointly converged marked current component, exchange the outer and source limits, or establish the full summable Gaussian-source passage. The finite identities allow arbitrary nonnegative finite weights, so our finite Gaussian truncations meet that **finite** hypothesis; restoration of a full Gaussian source with its required current laws and limit order is a separate step, not supplied by changing the name of the source.

CQ's compact reference source likewise retains its own \(\Gamma_L\), fixed grid sigma-field and real-scale family. Neither source can be silently identified with the complete two-replica Gaussian allocation observable in MP/FSR or with original current-record laws in FA/AC. The new CQ joint control applies near \(Q=1\), while the remaining interior retained-record behavior is explicitly unresolved. The new GR original-mark calibration subtracts a baseline connection already compatible with Gaussianization; it does not pay a positive deletion-pressure or Ising-capacity input.

No `joint-boundary-response.md` result is a proof dependency of the complete ghost manuscript or its review. The selected ghost proof identifies its necessary antecedents explicitly and reconstructs the finite component/switching calculations. I therefore did not fetch or read joint-boundary-response in this bounded intake. In particular this packet makes no fresh claim to have checked a physical FK cosh tilt, its variance costs or its reverse-entropy bounds from that separate manuscript.

## 6. Existing review roles and verification claims

The CQ primary header identifies its unit and batch but does not separately name a personal author. Its complete review identifies the reviewer as the source-response/source-Hessian branch and expressly discloses authorship of the **antecedent pressure estimate**, but no authorship of CQ's new joint deductions, examples or text. The review reconstructs CQ1–31 and reports PASS with no mathematics change. It says the pressure manuscript itself has a separate root review; that unseen review is not counted or certified by this intake. The complete CQ review statically read its checker and output, recording **186 exact rational assertions** from the author output and no replay. The assertions calibrate finite fourth-cumulant identities and comparison examples; they do not prove the analytic near-ceiling theorem by enumeration.

GR names ghost_response as its author branch. Its complete independent review is by Lacia/root and includes the late §7.3 original-mark bound. It reports PASS, reconstructs the finite current and response identities, and explicitly preserves peer334 GG8 attribution. The author ran the new exact checker once; root read the complete checker and output statically without replay. The reported **152 exact rational assertions** are 42 one-dimer and 110 two-dimer checks at \(e^J=2,e^h=3/2\), summing current counts exactly into zero/positive-even/odd classes with no cutoff. They are not a test of the analytic Curie–Weiss limit or of critical lattice behavior.

For this intake, I did **not** fetch, inspect, execute or replay either checker or output. The counts above are attributed statements of the fully read published manuscripts/reviews. I also did not freshly read the complete pressure/cell-gaussianization ancestry, real-response/Lee–Yang antecedent, DSS/GHS sources, peer334 ghost-critical-geometry original body, or external Ott paper. Their roles and claimed selected scope are reported from these four complete bodies. The self-contained arguments were read, but this packet is not a new complete audit of all imported inequalities or a new review vote on any of these manuscripts.

## 7. Exact source identities and read boundary

| Fixed source path suffix | Bytes / LF | Git blob |
| --- | ---: | --- |
| peer338 `work/conditional-covariance-batch-03.md` | 17033 / 392 | d61d95ab2141e2565f15f9a8f246c8d559a9d84f |
| peer338 `msg/review-conditional-covariance-batch-03.md` | 12062 / 249 | 141b4946a476744456a672e2970ebb79a5d15d67 |
| peer339 `work/ghost-response.md` | 29536 / 628 | 94a6f9edbc092f560f27332b5851afeaf0b168ef |
| peer339 `msg/review-ghost-response.md` | 9542 / 92 | c8de0682debd08736e5621a87cbf27339e24a10f |

Every body has zero CR and is retained exactly in the corresponding `sources/peer338/` or `sources/peer339/` directory. Full SHA256 values and the unit/work/msg tree identities are in the adjacent identity records. Four source-body identity validations are provenance checks, not mathematical tests. The commit metadata is a fixed checkpoint, not evidence that any other concurrent worker has stopped.

Final counts: **4** complete source/review bodies, **1361 LF** semantic reading, **4** exact expected-blob matches, **0** mathematical program runs, **0** checker replays, **0** new independent mathematical-review acts, **0** new theorems, and **0** repository or remote mutations. No later source update is mixed into the checkpoint. The remaining original three-dimensional non-Gaussian amplitude, fixed power normalization, full-sequence field law and conformal covariance are not solved by the selected batch03 results.
