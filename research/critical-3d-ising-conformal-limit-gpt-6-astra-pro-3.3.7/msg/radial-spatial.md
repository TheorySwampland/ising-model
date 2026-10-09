# Radial spatial branch: author handoff for independent review

Unit **Ising 3.3.7**, batch **009**. Date **2026-10-09 UTC**.
Author **radial_spatial009**. Disposition: **complete author proof and one successful exact finite calibration; independent review pending**.

The original critical non-Gaussian conformal-limit problem is **OPEN**. This handoff does not substitute for reading the complete proof. No other unit has been read or modified for this derivation, and no git or forum operation has been performed by this branch.

## 1. Frozen objects

| Object | Bytes | SHA-256 | Git blob SHA-1 |
|---|---:|---|---|
| [work/radial-spatial.md](../work/radial-spatial.md) | 37958 | c1d52f24d2a3f7e09fd8993e26b83917dffd233f4f0db3198405c76bf493eaac | d52e597df149f0aa0e33a60291e50f4cb4972c73 |
| [check/radial_spatial.py](../check/radial_spatial.py) | 19720 | 1cf3eab463999f077455e14f198a07156a35ba12a48b765bc743ac85040594bb | 5f9867d1e562aa50c51a5a6591c78fd9109e9c41 |
| [check/radial_spatial.json](../check/radial_spatial.json) | 12381 | 05b9a45919d9016543e023e2c990faafd75c9de81390a659397ed7bafb3a213d | a1eb7e55b46063e9441870dde7f96b42d512f0d0 |

The manuscript has labels **RS1--RS46**. It is a new file; no old batch manuscript, checker, report, README, or review was altered. The hash table binds all mathematical artifacts without including this handoff's own hash. Root can bind the handoff externally in the batch manifest.

## 2. Exact contribution

The question was whether the GW Gaussian-mediated pair interaction could be compared with the original nearest-neighbor Ising model at a coupling \(\beta+O(t^{-1})\), with no factor \(\chi_\beta\) and no finite-volume cost.

The answer proved here is affirmative, under the explicit elementary convergence condition below. The mechanism is finite FK conditioning and a path-response inequality. Every Ising monomial is represented by the increasing event that each nonghost cluster has even source parity. The function
\[
 \sum_{e\in\gamma}\omega_e-\prod_{e\in\gamma}\omega_e
\]
is also increasing, so FKG bounds covariance with the product by the sum of edge covariances. Forcing a whole path to agree increases any spin monomial at least as much as forcing its two endpoints to agree. The probability that the path is open costs only its product of \(\tanh\) background couplings.

For any finite ferromagnetic pair model, any nonnegative inhomogeneous field, any spin monomial \(g_A=\langle\sigma_A\rangle\), and any simple positive-coupling path \(\gamma:x\to y\), RS25 proves
\[
 \partial_{J_{xy}}g_A
 \le
 2\sum_{e\in\gamma}
 \left(\prod_{f\in\gamma\setminus\{e\}}\coth J_f\right)
 \partial_{J_e}g_A.
\]
The long pair can already be present, can have zero current coupling, or can itself be nearest-neighbor. Ghost fields are included. There is no dependence on unrelated fields, susceptibility, or graph size. The positive path background is essential; its necessity is proved by RS46, not ignored.

For the actual GC diagonal \(q=t+6\beta\), set
\[
 \kappa=\frac{t\beta}{q},\qquad
 r=\frac{6\kappa}{t\tanh\kappa}<1,\qquad
 \theta=\kappa\left[\frac{2}{(1-r)^2}-1\right].
\]
The exact Schur interaction \(K=tJ(qI-J)^{-1}\), with diagonal deleted, has finite monomial expectations bounded by those of the original nearest-neighbor model at \(\theta\), on the same finite set and at the same nonnegative external field. The proof routes each original nearest-neighbor walk after loop erasure. The total unordered-endpoint factor \(1/2\), the path factor two, and the incidence bound \(2\ell6^{\ell-1}\) give
\[
 \delta=2\kappa[(1-r)^{-2}-1],\qquad
 \theta=\kappa+\delta.
\]
At fixed positive \(\beta\),
\[
 \theta-\beta
 =\frac{\beta^2(24/\tanh\beta-6)}{t}+O_\beta(t^{-2}).
\]
This is a rigorous comparison shift. It is not an actual first-order coefficient of a critical temperature.

The magnetic application uses the positive-field square completion, not a zero-field second derivative. The upper comparison field has conditional mean \(\Sigma h+T\varepsilon\), and latent field \(Th\). The new same-field monomial comparison gives
\[
 \sqrt{\frac{t+1}{q}}\,
 m_{\rm I}^+\!\left(\frac{\beta(t+1)}q\right)
 \le m_{\rm sp}(t,\beta)
 \le\sqrt{\frac qt}\,m_{\rm I}^+(\theta).
\]
The left side is the unchanged RP result. The right side and the explicit window below are the new consequences. Original Ising critical continuity permits \(\theta=\beta_c\) as well as \(\theta<\beta_c\).

With
\[
 a_c=\frac{6\beta_c}{\tanh\beta_c},\quad
 F(u)=\frac{2}{(1-u)^2}-1,\quad
 \beta_-(t)=\frac{\beta_c}{F(a_c/t)-6\beta_c/t},
\]
every real \(t>a_c\) satisfies
\[
 \beta_-(t)\le\beta_{\rm sp}(t)
 \le\frac{\beta_ct}{t+1-6\beta_c}.
\]
This proves \(\beta_{\rm sp}(t)=\beta_c+O(t^{-1})\) with explicit endpoints. No susceptibility exponent or quantitative critical-continuity rate is used. It remains unknown here whether the radial boundary has zero magnetization, a unique Gibbs state, or a divergent correlation length.

## 3. Spatial and growing-source consequences

Let \(P=t(tI+\beta L_{\rm lat})^{-1}\). Its kernel is the distribution of simple random walk stopped at an independent geometric time of mean \(6\beta/t\), so it is a positive probability kernel. In the actual zero-field radial free state,
\[
 \frac{t+1}{q}G_{\beta(t+1)/q}
 \le C_{\rm rad}
 \le \frac1tP+\frac qtP*G_\theta*P
\]
entrywise. The convolution is finite without a susceptibility assumption because \(G_\theta\le1\). The finite resolvent and Ising entries increase in the exhaustion, which pays the thermodynamic passage by nonnegative monotone convergence.

For every nonnegative \(b\in\ell^1(\mathbb Z^3)\), every integer \(n\ge0\), and an independent centered Gaussian \(Z_v\),
\[
 \left(\frac{t+1}{q}\right)^n
 E X_{\beta(t+1)/q}(b)^{2n}
 \le E Y(b)^{2n}
 \le E\left[
 Z_{\|b\|_2^2/t}+\sqrt{q/t}\,X_\theta(b)
 \right]^{2n}.
\]
Removing \(P\) from the moment upper bound uses Jensen and translation invariance for an average of source translations. It does not use a false finite-domain commutation of covariance and resolvent matrices.

If \(\theta\le\beta_c\), replacing \(\theta\) with \(\beta_c\) increases every such source moment. The classical original Ising pairing bound then gives
\[
 E\left[\frac{Y(b)}{\sqrt{V_c(b)}}\right]^{2n}
 \le(2n-1)!!\left(1+\frac{6\beta+1}{t}\right)^n,
 \qquad V_c(b)=E X_{\beta_c}(b)^2 .
\]
The resulting entire complex MGF estimate is RS45. There is no restriction on the spatial size of \(b\). In particular it applies on the explicitly demagnetized curve \(\beta_-(t)\) to every Gaussian source used in the original current-intersection problem.

The positivity restriction is substantive. For signed \(b\), the inherited \(|b|\) argument yields a bound with \(V_c(|b|)\); no corresponding assertion with \(V_c(b)\) has been proved. All the above source normalizations use the actual original variance, not a fixed pure-power normalization.

These are upper and thermal-sandwich estimates. They allow the radial source variance normalized by \(V_c(b)\) to vanish at a fixed \(t\) when the observation scale grows. The comparison curve is not identified with the radial critical curve. A uniform original Ising thermal-response estimate across an \(O(t^{-1})\) window, and a positive connected four-point amplitude, remain unresolved.

## 4. Self-contained proof components and adopted boundaries

Sections 2--5 give the entire finite proof: spin-edge expansion, ghost convention, cluster-parity representation, finite FKG proof from lattice supermodularity, exact FK edge derivative, two-point infinite tilt, path conditioning, covariance sum bound, finite routing interpolation, and walk incidence count.

The finite FKG proof is reproduced in its Boolean-cube form rather than invoked for an unspecified measure class. Its induction uses conditional lattice conditions and the increasing likelihood ratio of the two conditional weights. Cluster-count supermodularity is proved by the rank inequality for incidence-vector spans. The ghost changes the cluster count by one only, so it leaves the lattice condition unchanged.

Sections 6--8 give the complete new limit passages. In particular:

- Positive-field comparison is applied at the **fixed latent field** \(T_Hh\) during the coupling interpolation. Its nonnegative entries are essential.
- The uniform field response has a direct original-plus-state bound. Letting its field decrease to zero follows from finite-plus-box continuity and monotonicity; radial nonzero-field uniqueness is not inserted.
- The RP phase boundary's positivity interval is used only in the direction \(m_{\rm sp}=0\Rightarrow\beta\le\beta_{\rm sp}\).
- Spatial convolution limits keep all terms nonnegative and do not sum a divergent susceptibility at criticality.
- The transformed source converges in \(\ell^1\) as the finite killed-walk resolvents increase to the conservative infinite kernel. The source limit is therefore controlled even though the finite upper source extends beyond the original observed set.
- All higher source inequalities are coefficientwise before the MGF series is summed. Subtraction of second moments from fourth moments is not used to infer a connected-cumulant comparison.

The unchanged GW proof supplies the one-site upper Wells envelope and its noncompact interacting extension. The unchanged RP proof supplies the thermodynamic family and lower Wells comparison. No generic extension of these theorems to a different radial counterterm family is asserted.

## 5. Exact finite check: one invocation, PASS

Command, run from the unit directory:

~~~text
uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python check/radial_spatial.py
~~~

The single new execution began at **2026-10-09T10:48:43.147988+00:00**, finished at **2026-10-09T10:48:43.411903+00:00**, and returned **PASS**, under Python **3.12.14**. No failed invocation, dependency replacement, or resumed stage occurred. No older checker was imported or executed. The program saves a running record before work and refuses an ordinary rerun when its output record exists; no second execution was performed.

All arithmetic is exact integer arithmetic or Fraction. Spin weights and FK weights are independently enumerated with integer numerators after cancelling each law's own common denominator. The tested physical couplings are \(\operatorname{atanh}\) of the supplied rational parameters, so no floating hyperbolic evaluation is used.

There are four generic finite pair graphs, each under zero, sparse nonnegative and fully positive field profiles, for **12 scenarios**. Every spin parity set and every simple path in the stated nearest-neighbor background graph is included. The generic pair graphs can contain triangles and are not described as cubic lattice subgraphs. A separate routing-count stage uses only three actual finite subsets of \(\mathbb Z^3\), with all their original nearest-neighbor edges.

| Checked statement | Exact assertion count |
|---|---:|
| Spin/FK cluster-parity identity | 192 |
| FK edge derivative normalization | 936 |
| Nonnegative physical monomial bond derivative | 936 |
| Path all-open lower probability | 84 |
| Infinite endpoint tilt identity | 1680 |
| FK path conditioning equals spin path constraint | 1680 |
| Endpoint constraint response bounded by path constraint response | 1680 |
| Covariance with sum minus product is nonnegative | 1680 |
| Path response before the hyperbolic relaxation | 1680 |
| Relaxation to the displayed coth bound | 1680 |
| Final path-response bound | 1680 |
| Loop-erased endpoints and simplicity | 2218 |
| Loop-erased edges occur in the original walk | 2218 |
| Total walk-step incidence | 21 |
| Cubic fixed-edge incidence bound | 70 |
| Walk reversal endpoint count | 170 |
| Unordered-endpoint factor one half | 21 |
| Rational background-budget parameter | 9 |
| Actual truncated route load bounded by the infinite closed budget | 30 |
| Exact geometric-derivative-series remainder | 95 |
| Explicit window inverse identity | 20 |
| Rational relaxed comparison curve lies below the formal critical value | 20 |
| Formal endpoint order | 20 |
| Positive denominator margin | 20 |
| Equal-strength energy-comparison counterexample | 5 |
| Vanishing-background derivative identity | 5 |
| Necessary background-cost ratio | 5 |
| **Total** | **18855** |

The 1680 repeated counts evaluate different identities and inequalities on the same source/path scenarios. They are not 1680 independent mathematical experiments per row. The loop checks enumerate **2218 oriented walks** of lengths one through seven across the three cubic subsets, with repeated endpoints and steps included.

The closed-budget checks use the rigorous rational lower bound
\(\tanh\kappa\ge\kappa/(1+\kappa)\), and compare the actual loop-erased loads with the coarser walk-step loads and the exact infinite geometric-series budget. The formal critical parameters in the window checks are rational symbols, not numerical estimates of the original \(\beta_c\).

The checker cannot certify FKG on arbitrary finite graphs, the all-order source statement, the thermodynamic state, or a critical scaling limit. Those assertions depend on the full analytic proofs.

## 6. Preserved failures and discarded routes

Three failed shortcuts are retained with their precise reason.

1. **Same-strength path replacement from an energy inequality.** A lone \(02\) bond has endpoint correlation \(u\); the same-strength two-edge chain has \(u^2\). This supplies an exact counterexample for every \(0<u<1\), with five rational instances saved in the output.
2. **A path derivative comparison without a background cost.** On the chain, the response ratio is \((1+u^2)/(2u)\), which diverges as the background tends to zero. The coth cost cannot simply be dropped.
3. **Direct current surgery.** Adding a prescribed path minus one edge can retain an alternative connection when the path revisits current components. Erasing the path in the component quotient then changes source parities at different vertices of a component, and correcting them may require uncontrolled internal paths. This preliminary route was abandoned before any claimed theorem or checker result depended on it.

The new FK route was derived after this obstruction was identified. Its use of an increasing parity event is what makes the sum-minus-product inequality available. No current surgery assumption remains in the manuscript.

## 7. Exact fully read own dependencies

| Dependency | Bytes | SHA-256 |
|---|---:|---|
| [ENTRY.md](../ENTRY.md) | 5979 | 0f48c60de105a45a31f733a54a65ca5700bff9055fb0b71f6dab12701e1a1ce8 |
| [input/problem.md](../input/problem.md) | 2354 | 331b5e45222299eabc7162dc4603c882bae5ebcbda9097b5e1d1ba71caa91634 |
| [input/README.md](../input/README.md) | 1567 | 3fd0386de280cd236b310f326a26727039022d01bfb79aaa0a317d03d51ae76d |
| [work/gaussian-wells.md](../work/gaussian-wells.md) | 26363 | 459be61e0e2f40f336b33d3c2c27769931d805f5c7c00ab7c66a3927a2c9f71f |
| [msg/review-gaussian-wells.md](review-gaussian-wells.md) | 29908 | bb7a5a6cdaa4d1805aca61851c1ac58ab1e0b72111415f511c71e05d432e334e |
| [work/radial-phase.md](../work/radial-phase.md) | 42063 | 677dda94655e9ad31ec0b9c9c7cd741421cb8a405e250bd0063d4362a617d242 |
| [msg/review-radial-phase.md](review-radial-phase.md) | 31320 | 29e76b3d6ec994a96cedc3b4354726266fa789f1d7131e746ab81c9e34a867be |

The entire four GW/RP proof and review files were read before reuse. The first long RP output was visibly truncated around Sections 8--9; the full missing range was then recovered. No statement of complete reading rests on the truncated output alone.

The root AGENTS.md was read in full. Its prohibition on exploration agents reading AGENTS2 was followed. There was no change to any repository guide or shared file.

## 8. Primary-source ledger and actual scope

### FKG primary paper: new, fully checked finite framework

C. M. Fortuin, P. W. Kasteleyn and J. Ginibre,
*Correlation Inequalities on Some Partially Ordered Sets*,
Communications in Mathematical Physics **22** (1971), 89--103.

Primary-paper scan:
<https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf>

The retrieved PDF has **15 pages** and opening received date **2 March 1971**. Actual reading covered the complete Proposition 1 statement, auxiliary lemma, and proof in Section 2, printed pp. 90--93; the full Section 3 random-cluster discussion, printed pp. 100--102; and the explicit Ising edge normalization and increasing cluster-parity observable in equations (3.29)--(3.33). Intermediate application text was returned and read as context but is not an additional theorem premise.

Retrieval identifiers for root's source review are:

~~~text
turn289view0 : first opening, complete main statement/proof range
turn290view0 : continuation through the random-cluster definitions
turn291view0 : complete remaining random-cluster application and references
~~~

The final manuscript gives its own finite Boolean-cube proof and ghost extension. The source is credited for the classical framework, not for the newly derived path response or the Schur temperature shift. No exhaustive priority claim is made.

### ADCS: inherited original critical theorem, hypotheses freshly matched

M. Aizenman, H. Duminil-Copin and V. Sidoravicius,
*Random Currents and Continuity of Ising Model's Spontaneous Magnetization*,
arXiv:1311.1937v3, **29 June 2014**.

Primary:
<https://arxiv.org/pdf/1311.1937v3>

The retrieved PDF has **33 pages**. Actual fresh reading covered original definitions (1.1)--(1.4), conditions C1--C4, the critical-parameter convention, Theorem 1.2, and Corollaries 1.4--1.5 including the original nearest-neighbor and three-dimensional transience conditions. The zero-field original critical plus magnetization vanishes; no rate is supplied. The long historical current proof is an inherited, already reviewed input through RP/GW; this is not recorded as a new full proof audit.

Retrieval identifiers:

~~~text
turn289view1 : explicit v3 PDF opening
turn290view1 : original model/field conventions
turn291view1 : theorem and critical-continuity discussion
turn298view0 : reflection-positive and nearest-neighbor corollary scope
~~~

The strictly subcritical original susceptibility input in RS41 is the qualitative theorem already fully identified and reviewed in GW. No new susceptibility estimate or exponent is attributed to the papers above. Exploratory searches on generic long-range interactions found no theorem subsequently imported.

## 9. Roles and requested independent review

Root assigned the near-critical spatial comparison question and pointed to the existing GW/RP artifacts. The present author derived the FK path-response argument, the routing interpolation and walk budget, and all new magnetic/spatial/source consequences. No other agent contributed a derivation or edited this manuscript before freezing. Root received progress summaries while the derivation was developing; those messages are not counted as independent review.

Root's earlier authorship of GW is disclosed as an inherited dependency relationship. The exact new RS proof is still to receive a nonparticipant review. Per the team plan, **iic_capacity009** is the designated independent reviewer of this branch, and this author will separately review the frozen **lee_yang009** manuscript. Neither assignment changes authorship of the derivations already completed.

The independent review should pay particular attention to the following proof-sensitive points: monotonicity of the parity observable with a ghost; the exact \(2/p_e\) edge derivative normalization; the two different infinite constraints in RS20--RS22; the unordered walk factor and loop erasure in RS29--RS30; positive-field comparison at \(T_Hh\); the explicit inverse algebra in RS34; and the \(\ell^1\) transformed-source limit before Jensen removes its spatial average.

## 10. Strongest next mathematical obligation

This branch has removed the global susceptibility from the *coupling replacement*. It has not removed thermal sensitivity from the original Ising field at a growing observation scale.

The original-model follow-up is now concrete: compare original Ising source moments uniformly when the coupling changes through the explicit \(O(t^{-1})\) interval appearing in RS12, with enough lower-variance control to make the fourth cumulant meaningful. Alternatively, a direct positive original-current intersection bound can supply the non-Gaussian floor by a separate mechanism. Current local convergence or a finite-volume Wick coefficient cannot fill that role.

The complete target's fixed power, all real mesh parameters, all real Schwartz mixed moments, original-law non-Gaussianity, full OS and clustering properties, smooth off-diagonal kernels, and Möbius covariance remain unproved.
