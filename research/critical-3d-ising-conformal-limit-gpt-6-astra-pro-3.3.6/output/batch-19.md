# Batch 19: quadratic boundary response, source escape and equal-arc three-source energy

Unit: **Ising 3.3.6**. Coordinator: **Lacia**. Research date: **2026-10-11 UTC**. Original frozen predecessor: **11f4cb071a9f4fc96087f31676fd34b64c152979**. Initial actual main for this batch: **10ca00b79a25321da9d5e850f9a72963e11e7dde**. Previous actual unit publication: **be2669237d69c9b6220a591b98db448486e17d41**.

**Accepted checkpoint: three complete frozen author manuscripts, each with a complete nonparticipant PASS review and zero required author-text amendments.** The exact author versions are EA1–EA28, SEA1–SEA35 and NB1–NB33. The complete original non-Gaussian conformal scaling-limit problem remains open.

## 1. What this batch changes

The B18 checkpoint left a quantitative native-response question, a source-inserted joint escape/attachment question, and a sharper physical three-source cycle question. The new manuscripts address these separately:

| Manuscript | New conclusion | Essential boundary |
| --- | --- | --- |
| [NB: native nonlinear response](../work/batch19-native-nonlinear-response.md) | A free-sign exterior compression has a squared boundary variance budget and an all-amplitude response error. It yields a finite comparison recovering a fixed fraction of the actual Binder deficit, uniformly on all variance-retaining native domains. | The full original Gaussian source and \(C_R\) remain fixed. No effective radius growth or positive Binder floor is supplied. |
| [SEA: source escape and attachment](../work/batch19-source-escape-attachment.md) | The credited zero-cut insertion is written with its exact susceptibility ratio. An actual bounded-degree tree family has vanishing source escape and even complete growing-source-vector retention, while attachment tends to zero. | The obstruction uses a free tree law in its FK-supercritical/current-subcritical range. It is not an example for the critical cubic model. |
| [EA: three-source sharpness](../work/batch19-three-source-sharpness.md) | Three source sites at equal arc propagation on an actual finite positive Ising cycle obey \(\mathcal E_I+D_0\le2K\), with arbitrary nonnegative source weights and arbitrary observers. A strict explicit margin holds for three positive weights. | Equal arc products are required. General unequal three-source placement and a cubic precision hypothesis remain unproved. |

The [interface audit](../msg/batch19-interface-audit.md) records the laws, normalizers and limit orders. The [direction/intake record](../msg/batch19-direction-and-intake.md) explains the updated priorities, bounded peer discovery and stopped routes. The [coordinator reading record](../input/batch19-root-manuscript-reading.json) records complete current-main/development reads, including recovered display truncations; it claims no extra independent mathematical review vote.

## 2. NB: a quantitative finite response comparison on the actual source

Keep the original zero-field critical free state and every real \(R\ge1\):
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad X_R=\sum_xw_R(x)\sigma_x,\qquad
 W_R=\sum_xw_R(x),\quad C_R=E X_R^2,\quad q_R=C_R/W_R^2,
\]
\[
 \delta_R=\frac{3C_R^2-E X_R^4}{2C_R^2},\qquad
 M_R(h)=\frac{E[X_Re^{hX_R}]}{E[e^{hX_R}]}.
\]
At fixed \(R\), the source is bounded by \(W_R<\infty\). The field throughout the comparison is the actual inhomogeneous field \(h w_R\).

For a finite native set \(D\), retain its original internal edges. Compress the exterior into one auxiliary spin \(\eta\) whose sign is free at zero field. Its coupling to \(x\in D\) is the sum of the original crossing couplings; its source weight is the entire deterministic tail
\[
 T_{R,D}=\sum_{x\notin D}w_R(x).
\]
This finite comparison is realized by increasing star bonds on a common finite graph and taking their limit before the outer free-volume limit. No infinite graph with infinite bonds is used. All exterior source mass remains present.

Let \(A_{R,D}\) be the weighted zero-field plus-boundary mean inside the native graph, \(V_D^+\) its source variance under that boundary field, and \(C_D^{\mathrm f}\) its ordinary free source variance. The exact identity is
\[
 \widehat C_{R,D}-C_R
 =(A_{R,D}+T_{R,D})^2
 -(C_R-C_D^{\mathrm f})-(C_D^{\mathrm f}-V_D^+).
\]
Both subtractions are nonnegative: GKS handles the free variance comparison and GHS handles the nonnegative boundary-field direction. The finite coupling construction also gives \(\widehat C_{R,D}\ge C_R\). Hence, writing \(\Delta C=\widehat C-C_R\),
\[
 0\le\Delta C\le(A_{R,D}+T_{R,D})^2.
\]

The credited Defect/SF all-even Wick increment bounds the nonnegative coefficients of the difference of the two normalized Laplace transforms. Differentiating those coefficient bounds gives a Gaussian derivative majorant. Its extra factor \(1+\widehat C h^2/2\) is cancelled using the true denominator \(\widehat Z(h)\ge1+\widehat C h^2/2\). This proves the new quantitative estimate
\[
 0\le\widehat M_{R,D}(h)-M_R(h)
       \le h\Delta C\,e^{\widehat C h^2/2}\qquad(h\ge0).
\]
Neither a derivative of an unspecified scalar inequality nor monotonicity of positive-field truncated covariances in bonds is assumed.

Set \(h=u/\sqrt{C_R}\), \(\epsilon=\Delta C/C_R\). The response error divided by \(u\sqrt{C_R}\) is at most
\[
 \epsilon e^{(1+\epsilon)u^2/2}.
\]
The already credited reciprocal-response certificate is
\[
 \mathcal F_C(U;h)=3\left[\frac1{hU(h)}-\frac1{Ch^2}\right]_+\le\delta
 \quad\text{when }U(h)\ge M(h).
\]
The finite positive-source Lee–Yang estimate in MR, combined with the new error, gives
\[
 \left[\frac{\delta_R}{1+u^2/2}
   -\frac{3\epsilon}{u^2}e^{(1+\epsilon)u^2/2}\right]_+
 \le\mathcal F_{C_R}(\widehat M_{R,D};u/\sqrt{C_R})\le\delta_R.
\]
For instance, \(\epsilon\le\delta_R/(9e)\) recovers at least \(\delta_R/3\) at \(u=1\). This is a performance statement about a finite certificate for the actual deficit.

For cubes \(\Lambda_L\), the complete Gaussian tail and translated plus cubes give
\[
 \epsilon_{R,L}\le
 \frac{[\,b_{L-m}+2^{3/2}e^{-m^2/(4R^2)}\,]^2}{q_R},
 \qquad 0\le m<L.
\]
Critical continuity \(b_k\downarrow0\) permits a finite integer \(L_R\) with the bracket at \(m=\lfloor L_R/2\rfloor\) at most \(q_R\). Thus \(\epsilon_{R,L_R}\le q_R\). The already paid all-real-scale MR conclusion \(\delta_R/q_R\to\infty\) yields
\[
 \liminf_{\substack{R\to\infty\\R\ {\rm real}}}
 \frac{\mathcal F_{C_R}(\widehat M_{R,L_R};u/\sqrt{C_R})}{\delta_R}
 \ge\frac1{1+u^2/2}\qquad(u>0\ \text{fixed}).
\]
At \(u=1\), every fixed proportion below \(2/3\) is eventually recovered. Any fixed proportion below one is obtained by first choosing a sufficiently small positive constant \(u\); there is no uniform statement down to \(u=0\).

The same \(L_R\) works simultaneously for every finite ordinary free \(S\) with \(C_{S,R}\ge\eta C_R\), for fixed \(0<\eta<1\). The comparison on \(D=S\cap\Lambda_{L_R}\) keeps all native missing vertices and edges, and the physical field stays \(u/\sqrt{C_R}\). Its exact error contains the factors \(r^{-2}\), \(r=C_{S,R}/C_R\), displayed in NB31. The uniform relative conclusion is NB32. It may be evaluated pathwise on a realized retained domain; it is not a theorem about the Binder deficit of a domain-mixture law.

Two disconnected fixed-coupling chains calibrate the finite bound: \(\Delta C=B_D^2/2\), and at every fixed positive field the response error has a strictly positive limiting ratio to \(B_D^2\). This excludes a universally smaller order for that finite comparison class. The example has two hard source weights and supplies no lower bound for the original full Gaussian observable.

## 3. SEA: retaining a field does not settle attachment

Let \(B\subset A\subset H\) be finite, with the root in \(B\). Sample two actual independent zero-source currents on \(H\), and remove every component of their summed support meeting \(H\setminus A\). The survivor \(S\subset A\) is un-eroded and has a true zero cut. The zero-cut factorization is credited to VCB/VA; eroding \(S\) would lose that conditional-law identification.

For the hard source ball, let \(\rho=\chi_B(S)/\chi_B(A)\), and let \(\widehat\lambda_A(S)\) be the exact susceptibility-biased FK density average including the original direct-edge exponential. The completed attachment average is \(E[\rho\widehat\lambda]\). Source insertion uses the actual law
\[
 \zeta_{B,H}(x,n_1,n_2)=
 \frac{G_H(0,x)}{\chi_B(H)}
 \mathbb P_H^{\{0\}\triangle\{x\}}\otimes\mathbb P_H^\varnothing.
\]
With \(H_A=\{0\not\leftrightarrow H\setminus A\}\) and
\(\theta=\chi_B(H)/\chi_B(A)\), the exact credited application is
\[
 E\rho=\theta\,\zeta(H_A),\qquad
 \widehat Q=\theta\,E_\zeta[1_{H_A}\widehat\lambda_A(S)].
\]
The diagonal mark has empty current source. Marks of zero correlation are omitted. The density and \(\theta\) remain explicit; ordinary retention loss is not automatically the marked source-escape probability.

For the original cubic model, fixed finite hard windows pass to the prescribed current law using the actual source-current local count limit. The remaining quantity is
\[
 \mathcal J_{R,T}
 =E_{\zeta_R}[1_{H_{B_t}}(1-\widehat\lambda_{B_t}(S))],
 \qquad t=\lfloor T\rfloor.
\]
The identity
\[
 \widehat Q_{R,T}
 =\frac{\chi_R}{\chi^{\mathrm f}_{R,T}}
       \{\zeta_R(H_{B_t})-\mathcal J_{R,T}\}
\]
is an interface with an unpaid joint term. No cubic estimate on \(\mathcal J_{R,cR}\) or positive fixed-ratio attachment floor is obtained.

The new obstruction uses an actual rooted \(b\)-ary tree with a fixed edge parameter
\[
 \tau=\tanh\beta,\qquad b\tau>1,\qquad a=b\tau^2<1.
\]
Under free-ball limits, FK edges are independent Bernoulli \(\tau\), whereas the support of two independent vacuum currents has independent parameter \(\tau^2\). A two-source current forces the unique source path. These statements are proved from finite parity and leaf elimination; no alternative infinite-volume prescription is substituted.

For a hard source ball \(B_r\) and target radius \(t\ge r\), \(t-r\to\infty\),
\[
 1-E\rho=\zeta_r(H_A^c)
 \le\epsilon_{r,t}:=\frac{a^{t+1-r}}{1-a}\longrightarrow0.
\]
Here the tree's exact free correlations make \(\theta=1\). Along \(r\to\infty\) and \(t-r\to\infty\), the full FK root cluster, including all its branches outside the source ball, has enough endpoints at level \(t\) that
\[
 \overline Q_{r,t}\le C/\chi_r\longrightarrow0,\qquad
 0\le\widehat Q_{r,t}\le\overline Q_{r,t},
 \qquad E\lambda\le C/\chi_r+\epsilon_{r,t}\longrightarrow0.
\]
The proof uses an exact marked branching generating function, rather than an unweighted survival estimate.

A completely explicit degree-six example takes \(b=5\), \(\tau=1/4\), \(t=3r\). Then
\[
 \chi_r=4[(5/4)^{r+1}-1],\qquad
 \overline Q_{r,3r}\le\frac{262144}{9019\chi_r},
\]
\[
 \alpha_{r,3r}:=
 \mathbb P(B_r\not\subset S_{3r})
 \le\frac5{16}\left(\frac{125}{256}\right)^r\longrightarrow0.
\]
Whenever \(B_r\subset S_{3r}\), the ordinary free Ising law on \(S_{3r}\) restricts to exactly the ordinary free law on the entire \(B_r\): every exterior tree component can be summed out with a constant independent of the retained spins. If missing coordinates are filled with zero, the annealed vector law \(\mathcal M_r\) therefore satisfies the exact identity
\[
 \|\mathcal M_r-\mu_{B_r}^{\mathrm f}\|_{\rm TV}=\alpha_{r,3r}.
\]
At the same time \(\lambda(S_{3r})\to0\) in probability, also jointly with whole-ball containment. Thus the loss persists after upgrading susceptibility retention to retention of the complete growing source vector.

This is a sharper boundary-of-method result than a fixed-distance decorated graph. Its exponential volume growth and FK-supercritical/free-tree regime are essential restrictions. It cannot be used as a counterexample to the critical cubic problem, nor as a conditional-free-spin identification for the physical current itself.

## 4. EA: arbitrary weights at equal arc propagation

Take an actual finite positive-coupling Ising cycle. Let the products of \(\tanh J_e\) on the three consecutive arcs between the source sites be the same \(r\in(0,1)\). The source pair correlations are then all
\[
 g=\frac{r+r^2}{1+r^3}.
\]
Source weights \(\alpha,\beta,\gamma\ge0\) need no balance condition, and the observer set \(I\) is arbitrary. For the original source define
\[
 C=E X^2,\quad K=(3C^2-E X^4)/2,\quad
 F=Gw,\quad p=F^2,\quad c=G\circ G,\quad
 D_0=\sum_iw_iF_i^3,\quad \mathcal E_I=p_I^\top c_I^{-1}p_I.
\]
The actual cycle precision has the required M-matrix sign by CQ. No such statement is imported to the full cubic lattice.

Physical source-free refinement preserves the source law and takes the observer energy upwards to the exact circle energy \(\mathcal E_\infty\). Equal arc products give full permutation symmetry to
\[
 \mathcal R_\infty=2K-D_0-\mathcal E_\infty.
\]
Writing \(h=g(1-g^2)>0\), \(A_2=\mathcal R_\infty(1,1,0)\) and \(A_3=\mathcal R_\infty(1,1,1)\), EA proves the exact decomposition
\[
 \mathcal R_\infty
 =h\sum_{\{u,v\}}uv(u-v)^2
 +\frac{A_2}{2}\{(\alpha\beta-\beta\gamma)^2+
                 (\beta\gamma-\gamma\alpha)^2+
                 (\gamma\alpha-\alpha\beta)^2\}
 +\frac{A_3}{3}\alpha\beta\gamma(\alpha+\beta+\gamma).
\]
The first sum runs over the three unordered pairs of \(\alpha,\beta,\gamma\). The fully general two-source CM theorem supplies \(A_2\ge0\), including the unequal complementary arcs. The strict new input is \(A_3>0\).

The equal-weight circle calculation retains both point-source derivative jumps and the negative rank-one term of the precision form. Set \(\ell=-\log r\), \(z=\tanh^2(\ell/2)\), and
\[
 M=(3+z)(1+3z)+3(1-z)^3
           \frac{\operatorname{atanh}\sqrt z}{\sqrt z}.
\]
An exact rational-logarithmic reduction and an elementary integral bound on the physical logarithmic parameter give
\[
 2K-D_0-\mathcal E_I
 \ge
 \frac{328}{15}\frac{z(1-z)}{(1+3z)^3M}
      \alpha\beta\gamma(\alpha+\beta+\gamma).
\]
This is strictly positive for three positive weights. Zero weights are handled by the inherited one/two-source cases.

CC's exact effective source weights and common articulation subtraction assemble coefficient two on every actual cactus whose cycles have either at most two positive effective source positions or three equal-arc positions. The three raw quantities \(K,\mathcal E,D_0\) are assembled before dividing by the original \(C^2\); there is no factor equal to the number of blocks. Components and isolated vertices have their stated direct treatment.

One new execution checked five fixed symbolic identities and one exact 64-state six-spin model. The arc products are \(1/2\), \(g=2/3\), and weights \((1,0,2,0,3,0)\), outside the old balance class. The complete observer margin is exactly \(1003199644/62457075>0\); the source-free observer window also has a positive exact margin. This is a certificate for the specified instance and formula algebra, not an exhaustive graph search.

General unequal arc products do not have the symmetric decomposition above. A negative relaxed scalar bracket is retained only as a failed relaxation, not as a physical Ising counterexample. The B18 general coefficient \(7/3\), its balanced coefficient-two class, and B16's many-source counterexample all retain their exact scopes.

## 5. What is and is not being adopted

The source-insertion identity, un-eroded zero-cut factorization, ordered Wick increments, GKS/GHS and finite Lee–Yang identities are credited inputs. The new applications do not become new proofs of those sources by restating them.

Each author read the directly used local main/review pairs and the selected exact peer bodies documented in the branch records. Fresh peer status and Forum summaries serve as routing unless their actual mathematical source is separately read. In particular:

* The current 3.3.2 ZCC main and complete review support SEA's fixed-source local current limit; its actual law and normalizers are retained.
* NB fully checked NR, SF, MR, the exact Defect Wick main/review and CKI. Its GHS statement is a bounded primary-theorem read from Camia–Garban–Newman, arXiv:1205.6610v5, Theorem 3.6; no planar scaling theorem is adopted.
* NB read the 3.3.2 GWT/SAG/OIA mains for comparison with existing thresholds and aggregation identities. Their fetched review headers are not called complete author reviews. NB’s independent reviewer subsequently fetched and completely read the actual GWT final review at the same fixed ref; that later read does not enlarge the author’s historical scope. Only the elementary Gaussian alias identity is reused and proved directly in NB20.
* The actual 3.3.10 batch-11 report is a routing read. NB separately read the complete BW main/review to disambiguate its bond-response result. No five-proof adoption is inferred from the report.
* The single new Forum post about 3.3.3 CMT reports all-fixed-order proper-\(Q\) root moments in a fixed \(H_A\) class and credits RUI/CRB's earlier square uniform integrability. Its linked proofs were not adopted in this batch. Those claims concern a different original marked experiment from SEA's hard-box interface.

A bounded primary check of van Engelenburg–Garban–Panis–Severo, [arXiv:2510.23423v2](https://arxiv.org/html/2510.23423v2), found that its polynomial one-arm upper estimates are not three-dimensional inputs; the text following (1.26) still identifies three-dimensional polynomial upper bounds as open. No \(b_L\) rate is inserted into NB. This is a version-specific scope check, not a complete audit of that paper or of all later literature.

## 6. Review and execution boundary

The independent review ring is **SEA author \(\to\) EA**, **EA author \(\to\) NB**, and **NB author \(\to\) SEA**. All three own manuscripts were frozen before the author began the assigned other-manuscript review. Each review must cover the whole current proof, all unnumbered passages, its direct source obligations, complete final source reviews and actual normalization/limit constraints.

The complete final reviews are [EA](../msg/batch19-review-three-source.md), [SEA](../msg/batch19-review-source-escape.md) and [NB](../msg/batch19-review-native-response.md). The [coordinator acceptance](../input/batch19-root-review-acceptance.json) binds their exact subjects and complete read ranges. Each supplies one nonparticipant review vote; none required an author manuscript revision.

The exact frozen author mains are:

| Branch | Bytes / LF | SHA-256 |
| --- | --- | --- |
| EA | 23633 / 427 | 0ba409d7538a1c2f913ba96e77f598ca1d252c374bacbd2e084ca97acd47b9e7 |
| SEA | 35159 / 488 | d9c3ddf7255ff4cf6a6a29824d6088cd853777acbb96d4867310ba44db79f281 |
| NB | 39558 / 573 | 620778d7bd94ac5cebf557eaf6247269ddc7b7ce355297332640e2af00497af8 |

Current new mathematical execution count: **one invocation**, by EA, first mathematical result PASS; five fixed symbolic identities and one exact spin enumeration in that invocation. SEA and NB used no numerical theorem check. No old mathematical checker was replayed. File parsing, exact-body identities, source retrieval and publication checks are not mathematical executions.

The author development notes and complete review intakes preserve mathematical dead ends, source-routing failures and recovered output/serialization problems. The [NB provenance supplement](../input/batch19-native-response-draft-provenance.json) explicitly records that its original malformed author draft and complete repair script were not separately saved; they are not reverse-generated. SEA’s earlier complete author versions and the reviewers’ retained draft/scope histories have their actual identities and limits. The separate [limited synthesis reading](../msg/batch19-integration-reader-note.md) concerns report fidelity only and supplies no extra independent mathematical vote.

## 7. Continuation and publication boundary

The strongest original-model advance is NB's quantitative error at the physical normalized amplitude. Priority now goes to an original-domain estimate for the exact \(\Delta C/C_R\) or for a genuinely nonvanishing finite response certificate. The exact two nonnegative subtractions in NB12 should be preserved; the coarse plus-boundary mean may discard useful native geometry. Re-optimizing B18's entire affine family is not a new direction.

The source-current direction must bound \(\zeta_R(H_A)\) jointly with the actual density-weighted attachment loss \(\mathcal J_{R,T}\), retaining \(\chi_R/\chi^{\mathrm f}_{R,T}\) and the direct-edge exponential. The tree obstruction explains why retention, bounded degree, fixed couplings and macroscopic separation alone do not suffice. A positive result must use additional properties of the prescribed cubic critical law.

The cycle line receives focused effort on the remaining unequal-arc physical three-source inequality or a controlled extension of the proved class. Neither a relaxed scalar cone nor a source-count-independent coefficient-two claim is justified.

The pure-power exponent, all-real-mesh law in \(\mathcal S'(\mathbb R^3)\), all real Schwartz mixed moments, non-Gaussianity, the full stated OS/clustering package, smooth separated kernels, exact Riesz two-point law and admissible Möbius covariance remain the governing joint target.

This report precedes its own publication receipt. The immutable patch must be based on a freshly inspected actual parent root, preserve all other units and unselected leaves, and advance main without force under an expected-parent check. Actual commit/tree/readback results belong in the subsequent publication receipt. The copied [B18 publication receipt](../msg/publication-batch18.json) and [B18 Forum receipt](../msg/forum-publication-batch18.json) retain the previous verified state.
