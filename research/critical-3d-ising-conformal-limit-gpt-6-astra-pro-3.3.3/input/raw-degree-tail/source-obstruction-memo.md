# Raw polynomial degree under retained Dobrushin contraction: source and obstruction audit

2026-10-07. Ising 3.3.3; independent research note by audit_old_unit, at root's request. Scratch only. This note records a bounded primary-literature investigation and two exact finite calculations. It does **not** prove or disprove a dimension-uniform Jackson inequality for actual critical Ising retained marginals.

## 1. The precise missing statement

For a finite set T, let ν be its actual zero-field ferromagnetic pair-Ising marginal after integrating out the other original spins. The retained construction gives a symmetric nonnegative majorant C for every subsequently pinned one-site TV influence, with
\[
 C_{ii}=0,\qquad \|C\|_1,\|C\|_\infty\le q\le\tfrac12.
 \tag{RJ1}
\]
All complete one-site probabilities lie in [(1-q)/2,(1+q)/2]. This is a property of the marginal specification; ν need not have a pair-interaction Hamiltonian on T.

For an original positive spin-linear target X, put
\[
 g=E[X\mid\sigma_T],\quad F_i=E[X\sigma_i],\quad
 \partial_i g=\tfrac12(g(\sigma_{-i},+)-g(\sigma_{-i},-)).
\]
Original DSS plus monotone coupling gives 0≤∂_i g≤F_i, including arbitrary pins among T. The desired useful statement is
\[
 \inf_{p\in V_{\le d}}\|g-p\|_{L^2(\nu)}^2
 \le \varepsilon_d(q)\sum_{i\in T}F_i^2,\qquad
 \varepsilon_d(q)\longrightarrow0,
 \tag{RJ2}
\]
uniformly in |T|, the original finite graph, the source, the retained mask and the permitted pins. Here V_{\le d} is the span of raw square-free spin monomials of degree at most d. In the actual mask application the squared envelope has an annealed budget of order α Var(X).

A stronger sufficient estimate, for every real f on the cube, would be
\[
 \|Q_df\|_\nu^2\le\varepsilon_d(q)\,\mathcal E_\nu(f,f),\quad
 Q_d=I-P_{V_{\le d}},\quad
 \mathcal E_\nu(f,f)=\sum_iE_\nu\operatorname{Var}(f\mid\sigma_{-i}).
 \tag{RJ3}
\]
Indeed \(\mathcal E_\nu(g,g)\le\sum_iF_i^2\). Neither RJ2 nor RJ3 is established here. A bound uniform only for a fixed finite T is inadequate: the mesh/scale limit precedes the degree limit.

The more general bounded-Lipschitz target tests in peer CP17 require either a general envelope version of RJ2 or a separate extension beyond positive spin-linear X. Even a proof of RJ2 would still need a fixed-degree approximation by declared finite macroscopic tests, and then the prescribed independent-noise limit. A uniform raw-degree tail alone does not identify those macroscopic tests.

## 2. Fixed repository interfaces actually used

* Own covariance-row-pruning at commit 039ece10, cached as audit-old/posterior-pruning-review/covariance-row-pruning-at-039ece10.md: Git blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433, SHA256 d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07, 22,312 bytes. CR1–9 were read again in this investigation; the complete CR proof was independently reviewed previously. In particular CR5 is the original DSS pin bound, CR6–8 the all-pinned influence/finite-energy input. No withdrawn alternative DSS proof is imported.
* Native finite posterior candidate clipped-posterior-linearization.md: SHA256 cd8d175d63e7d45281d688b918c8f1f3686e99e6fd5d3c6022ba9d62b29b5455, blob 7191b36b4b24848f096c420deeaaaab61cd7fadc. Its complete proof was independently reviewed earlier. PL23 and its scope paragraphs expressly leave raw-degree tails open. It is background, not a new theorem adopted here.
* Own trim-polynomial-caution.md, TP1–8, was read in full again. Its five-leaf star already proves failure of raw-degree invariance (TP8), as well as the different full-posterior versus fixed-degree deletion caution (TP3–7). The frozen original author's SHA256 is 81a58693d7cd912ef1b3973d86ccec56daeb64ede64595b0d660a26a15aebc62 and blob 13e99130dfaa54b4ca7c191c27f7e55735a1b04b. Those existing conclusions are credited to TP, not recounted here as a new result. The three-leaf calculation below is retained for its specific signed-residual obstruction.
* Peer 3.3.2 conditional-boundary-projection-continuity.md at 0114906b853b3c24112d5ec7b465352d0a11ee36: blob 6502f046c222f34dda3718408c8605705b318bc5, SHA256 6dcc76c4f087674251768dcb9741a857ebd8a70391d3442b89b1113e4e63871b, 17,943 bytes. This investigation reread section 7 and CP17, not its full historical proof or either review. The local exact copy is root-peer-011/conditional-boundary-projection-continuity.md. CP17 concerns retained posterior versus finite noisy tests, with limits in the order written there.

No status label, numerical check, or peer approval is treated as a replacement for the relevant mathematical statement.

## 3. Primary literature: what was read and what it supplies

The searches used both web engines, including a recency-limited primary check on 2026-10-07. The conclusion below is that **no directly applicable theorem was located in this bounded search**, not that none exists.

### 3.1 Wu: first-order spectral gap

Liming Wu, *Poincaré and transportation inequalities for Gibbs measures under the Dobrushin uniqueness condition*, Ann. Probab. 34 (2006), 1960–1989; DOI 10.1214/009117906000000368. Primary full PDF: https://arxiv.org/pdf/math/0611635 (v1, 31-page reprint). Directly read introduction and §2.1–2.2 through Theorem 2.1; later proof and transportation sections were not newly audited. Theorem 2.1 gives
\[
 (1-r_{\rm sp}(C))\operatorname{Var}_\nu(f)\le\mathcal E_\nu(f,f).
 \tag{RJ4}
\]
This supports the already-used first-order gap. The displayed theorem has no raw-degree projection or degree-dependent constant. Applying it to Q_df controls \(\mathcal E(Q_df,Q_df)\), not \(\mathcal E(f,f)\). The missing comparison is substantive.

### 3.2 Götze–Sambale–Sinulis: higher differences, not a first-gradient tail

Friedrich Götze, Holger Sambale and Arthur Sinulis, *Higher order concentration for functions of weakly dependent random variables*, primary https://arxiv.org/pdf/1801.06348. Read the statements of Proposition 1.1 and Theorems 1.2–1.5 on PDF pages 2–5, plus the relevant approximate-tensorization/Dobrushin discussion in §3.1. Proposition 1.1 supplies a dimension-independent logarithmic Sobolev/moment input under its hypotheses. The higher-order results additionally control lower-order difference norms and a highest difference norm; the polynomial results are concentration statements for specified polynomials or their centered corrections. They do not state RJ2/RJ3 from a first-gradient envelope alone. No claim about the uninspected remainder of that paper is made.

### 3.3 Gur–Lifshitz–Liu: ambient-dimension losses remain

Tom Gur, Noam Lifshitz and Siqi Liu, *Hypercontractivity on High Dimensional Expanders: Approximate Efron–Stein Decompositions for ε-Product Spaces*, primary v4 https://arxiv.org/html/2111.09375v4. Read the introduction/Theorem 1.1, ε-product definitions, §§3–4 through the approximate-orthogonality and Parseval bounds, including Lemmas 3.3, 3.5 and 4.6. The conditional pair maximal-correlation assumption is required after all relevant pinnings. Lemma 4.6 has error \(2^{4k}\epsilon\|f\|_2\|g\|_2\), with k the ambient number of coordinates. The dependent Efron–Stein components are not an orthogonal degree decomposition. A fixed Dobrushin q does not give the exponentially vanishing ε needed by this displayed estimate as |T| grows. A weighted-matrix refinement could be a research direction; it is not a consequence invoked here.

### 3.4 Chandrasekaran–Gaitonde–Moitra–Vasilyan: actual approximation, but not uniform degree

*Learning AC⁰ Under Graphical Models*, arXiv:2604.06109v1, 7 April 2026; primary https://arxiv.org/html/2604.06109v1. Read the introduction and sampler-inverter overview, then §7.2 Theorems 7.8–7.11 and their complete displayed proofs; checked the statement of Theorem 8.16. Section 7.2 assumes strong spatial mixing, polynomial growth and bounded marginals, using local sampler/inverter structure. Its bounded-influence degree bound contains \([\log(C_{\rm SSM}n/\eta)]^{(\Delta+2)^2}\Gamma/\epsilon\). Thus it does not give degree independent of n, and the dense retained marginal has not been shown to satisfy its local-graph hypotheses. Theorem 8.16 is a dimension-independent L¹ approximation for halfspaces; the posterior g is not shown to be a halfspace. The sampler-inverter method clarifies why a polynomial in independent sampler seeds is insufficient without a return map to observed coordinates.

### 3.5 July 2026 lead, not an adopted theorem

Weiming Feng, Xiongxin Yang, Yixiao Yu and Yiyao Zhang, *Learning AC⁰ under Locally Sampleable Graphical Models*, arXiv:2607.08303, 9 July 2026, primary abstract https://arxiv.org/abs/2607.08303. The search exposed the primary abstract, describing a local-sampler extension for graphical models and AC⁰. Ordinary primary PDF/HTML opens repeatedly failed here; no full theorem or proof was read or adopted. Third-party summaries were not used as mathematical evidence. This remains only a bibliographic lead.

## 4. Three-leaf calculation for the signed-residual obstruction

Consider the four-vertex zero-field star with center 0, leaves 1,2,3 and edge coupling J>0. Let \(t=\tanh J\le1/6\). The usual symmetric TV majorant has each center-leaf entry t and maximum row sum 3t≤1/2, uniformly after pins. This is a finite nearest-neighbor graph embeddable in the cubic lattice, with ferromagnetic pair interactions and full support; it is not the infinite homogeneous critical model.

Observe the leaves and take the positive spin-linear target \(X=\sigma_0\). Its posterior is
\[
 g=E[X\mid\sigma_1,\sigma_2,\sigma_3]
 =\tanh[J(\sigma_1+\sigma_2+\sigma_3)].
 \tag{RJ5}
\]
Direct evaluation at leaf sum 3 and 1 yields
\[
 \tanh[J(\sigma_1+\sigma_2+\sigma_3)]
 =A(\sigma_1+\sigma_2+\sigma_3)+B\sigma_1\sigma_2\sigma_3,
\]
\[
 A=\frac{\tanh(3J)+\tanh J}{4}
   =\frac{t(1+t^2)}{1+3t^2},\qquad
 B=\frac{\tanh(3J)-3\tanh J}{4}
   =-\frac{2t^3}{1+3t^2}\ne0.
 \tag{RJ6}
\]
Raw-degree non-invariance is already established by own TP8; no new claim to that mechanism is made. The useful additional question is whether the *optimal residual* retains the positive-target monotonicity needed for iteration.

## 5. The same actual positive target loses monotonicity after optimal linear subtraction

Observe only the leaves and take the positive spin-linear target \(X=\sigma_0\). Its posterior is the expression in RJ6. On the tree,
\[
 E[\sigma_i\sigma_j]=t^2\ (i\ne j\text{ leaves}),\qquad
 E[X\sigma_i]=t.
\]
The actual leaf marginal has a symmetric all-pinned influence majorant with off-diagonal entries t² (by the original single-pin inequality); its row sum is 2t². Its best linear predictor is
\[
 \ell=b(\sigma_1+\sigma_2+\sigma_3),\qquad b=\frac{t}{1+2t^2}.
 \tag{RJ7}
\]
Spin flip makes constants and even-degree functions orthogonal to X and to the odd residual, so this is also the degree≤2 projection. Let \(r=g-\ell\). Then
\[
 \partial_i r=A-b+B\sigma_j\sigma_k,\qquad
 A-b=\frac{2t^5}{(1+3t^2)(1+2t^2)}.
\]
Consequently
\[
 \partial_i r=
 \begin{cases}
 -\dfrac{2t^3(1+t^2)}{(1+3t^2)(1+2t^2)}<0,&\sigma_j\sigma_k=+1,\\[4pt]
 \dfrac{2t^3}{1+2t^2}>0,&\sigma_j\sigma_k=-1 .
 \end{cases}
 \tag{RJ8}
\]
Thus the residual is not coordinatewise monotone. Applying the positive-target DSS/PL mechanism repeatedly to successive optimal residuals requires a new argument; its sign hypothesis has already failed on this finite ferromagnetic example. The signed residual may have an absolute-source envelope, but no summable degree-by-degree envelope budget follows from RJ8. Again, there is no counterexample here to RJ2: the posterior is exactly cubic.

## 6. A compressed spectral gap is the wrong quadratic form

This paragraph is an abstract operator obstruction, not an Ising realization. On a two-dimensional mean-zero Hilbert space, put
\[
 H_D=\begin{pmatrix}D&D-1\\D-1&D\end{pmatrix},\quad D\ge1,
\]
and let P select the first coordinate and Q the second. H_D has eigenvalues 1 and 2D−1, while \(QH_DQ=DQ\). Yet for \(f=(-1,1)\),
\[
 \|Qf\|^2=1,\qquad \langle f,H_Df\rangle=2.
 \tag{RJ9}
\]
Hence a uniform full spectral gap and a diverging compressed gap on the proposed high-degree space do not imply a vanishing projection tail controlled by the original energy. The optimized energy at fixed high component is the Schur complement
\[
 S_D=D-\frac{(D-1)^2}{D}=2-\frac1D,
 \tag{RJ10}
\]
which stays bounded.

More generally remove constants, decompose into raw low-degree P and its orthogonal complement Q, and let H be positive definite there. For r∈Q,
\[
 \inf_{p\in P}\langle p+r,H(p+r)\rangle
 =\langle r,[H_{QQ}-H_{QP}H_{PP}^{-1}H_{PQ}]r\rangle.
 \tag{RJ11}
\]
Thus RJ3 for all f is equivalent to a lower bound \(S_d\ge\varepsilon_d^{-1}I_Q\) on this **Schur complement**, not just on H_{QQ}. A full form comparison
\[
 H\ge c(q)\,\mathcal N_\nu,\quad
 \mathcal N_\nu=\sum_{k\ge1}k(P_{\le k}-P_{\le k-1})
 \tag{RJ12}
\]
would be sufficient: it immediately gives RJ3 with \([c(q)(d+1)]^{-1}\). Native's separate exploration of such a number-form bound addresses the real missing input. Its finite numerical checks cannot establish RJ12, and this note does not assume it.

## 7. Two other tempting reductions that do not resolve the issue

First, product comparison would work under an additional dimension-independent density upper bound. If π is a product law and ν≤Lπ, its product Fourier truncation gives
\[
 \inf_{p\in V_{\le d}}\|f-p\|_\nu^2
 \le \frac{L}{d+1}\sum_i\|\partial_i f\|_\infty^2.
 \tag{RJ13}
\]
For a biased product law, its conditional variance factor is at most one, so the same envelope bound holds. This is a valid sufficient condition, not a consequence of RJ1. For m independent interacting pairs with correlation t∈(0,1/2), all one-spin marginals are uniform and Dobrushin row sum equals t, but the density relative to their product is
\(\prod_{j=1}^m(1+t\sigma_{2j-1}\sigma_{2j})\), whose maximum is (1+t)^m. This only rules out that density-comparison shortcut; the block-product example itself has good degree approximation.

Second, weak high-order parity perturbations do not furnish a counterexample. For \(\nu_n=2^{-n}(1+\epsilon\prod_i\sigma_i)\) with \(\epsilon=q/(n-1)\), conditional TV influence equals |ε| and row sum is q. The parity has variance 1−ε² and Dirichlet energy n(1−ε²), so its high-degree tail divided by first energy is 1/n. Its all-coordinate envelope squared is also n. Thus the existence of a high-order interaction alone does not violate an ε_d→0 estimate. This signed parity model is not offered as an actual ferromagnetic marginal.

## 8. Exact research status and next useful input

The search located no theorem that closes RJ2 uniformly for the retained actual laws. Own TP already excludes raw-degree invariance. The new calculations here exclude repeated positive-residual DSS and compression-only spectral reasoning as valid proofs. They leave both RJ2 and the stronger RJ3 open.

The most useful new checkable input is either (a) a proof of RJ12 or of the Schur lower bound RJ11 for the actual all-pinned retained specification, with constants independent of |T|; or (b) a construction of observed-coordinate polynomial approximants with an explicit envelope bound of the form RJ2. A sampler argument must quantify both the forward dependence and the conversion back to raw observed spins; a spectral argument must control low/high cross terms. A positive-target-specific proof must explicitly survive loss of monotonicity after projection.

No conclusion is drawn about non-Gaussianity, strict fourth amplitude, fixed-power full convergence, special conformal covariance, or complete boundary sufficiency. In particular CP17 remains an additional target-specific limit assertion, beyond the pruning estimate already proved.

## Source-access ledger

For independent reopening in the shared web session: Wu PDF turn201view0; Götze–Sambale–Sinulis PDF turn179view1 and theorem find turn180view4; Gur–Lifshitz–Liu turn179view0, definitions turn181view0, and complete §4.1 extraction turn189view0; CGMV full primary HTML turn191view0 and §7.2 extraction turn193view0. These are retrieval identifiers, not substitute citations; the stable primary URLs above identify the papers. July 2026 was abstract-only (turn179academia10). No paywall or access restriction was bypassed.
