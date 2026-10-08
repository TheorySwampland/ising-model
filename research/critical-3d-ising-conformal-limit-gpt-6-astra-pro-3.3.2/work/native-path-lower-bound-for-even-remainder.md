# An existing native path bound gives a growing single-even remainder

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author manuscript by occupied_proof_review with the coordinating investigator root's author-side direction. Root proposed combining the newly reviewed fixed-cycle comparison with the older actual native source-distance result, supplied its exact source object, and requested a proved weaker remainder bound instead of only another reformulation of an open susceptibility-scale criterion. The author reconstructed that combination below. Neither contributor provides independent review of this new text. All frozen NT, LC, PQ, AF and earlier texts remain unchanged. This canonical links the complete [nonauthor review](review-native-path-lower-bound-for-even-remainder.md), which found no necessary mathematical or scope correction and makes the retained AF first-color total-variation lift explicit. The older [native path anchor](native-path-capacity-anchor.md), [fixed-cycle comparison](fixed-cycle-native-remainder-comparison.md) and [original native/even interface](native-thermal-response-and-even-remainder.md) retain their own authorship, proofs and priority.

The positive source-distance and native path mechanism is already present in the published native-path-capacity-anchor, Sections 3--5.1. It gives a positive fraction of original source pairs separated by the intrinsic scale sqrt(chi_R), not necessarily by a constant times R. The new deduction recorded here is its combination with LC: the original SINGLE-even remainder has an unconditional lower bound of order sqrt(chi_R), even for an observer restricted to a fixed positive core of the source. The native core-mass lower quantile is reconstructed as an elementary corollary of the old source-distance result and is not claimed as a new capture theorem. No susceptibility-scale remainder floor or positive Binder amplitude follows.

## 1. Original law, observer and retained inputs

Use the prescribed critical free nearest-neighbor Ising state on Z^3, with coupling beta_c>0, and write G(z)=<sigma_0 sigma_z>. For real r>=0 let Lambda_r={z in Z^3: |z|_infinity<=r}, and chi_r=sum_{z in Lambda_r}G(z). Fix a nonzero nonnegative Schwartz profile f and put f_R(x)=f(x/R), for real R. All assertions concern sufficiently large real R so that this lattice source is nonzero. Write
\[
 V_R=\left\langle\left(\sum_x f_R(x)\sigma_x\right)^2\right\rangle,
 \qquad
 Q_R(a,b)=\frac{f_R(a)f_R(b)G(b-a)}{V_R}.
 \tag{NR1}
\]
Conditional on these ordered physical marks, sample the original sourced current with boundary a triangle b and retain its FIRST odd-edge component C rooted at a. When a=b the canceled parity boundary still leaves its physical marked component, including a singleton. An independent vacuum may be present in the underlying pair experiment but is marginalized; it does not enlarge C. This is the original same-source native law, with denominator V_R, not a collision-conditioned law or a source distribution chosen after seeing C.

For a nonnegative summable observer g, define N_g(C)=sum_{z in C}g_z, a_{uv}=(g_u+g_v)/2, and
\[
 {\cal L}_{R}(g)
 =E^{\rm ev}\sum_{D\ {\rm complete\ component}}
       W_a(D)\left[1-\frac{V_{f_R}(\mathbb Z^3\setminus D)}{V_R}\right],
 \qquad W_a(D)=\sum_{e\in D\ {\rm occupied}}a_e .
 \tag{NR2}
\]
The expectation is under ONE original sourceless parity graph. Its components, edge records and fixed-R free-state construction are precisely those of the published NT/LC notes. The deleted variance is a fresh free induced-domain variance with the surviving source unchanged. Isolated components have edge weight zero. The notation cal L is used here to distinguish the remainder scalar from the scale R; it is the same quantity R_{f_R,g} in LC, not a new law.

LC12 proves, at this fixed original coupling and for every such observer,
\[
 c_* E_{Q_R}N_g\le {\cal L}_{R}(g)\le3E_{Q_R}N_g,
 \qquad
 c_*=\frac{(\tanh\beta_c)^4}{1+(\tanh\beta_c)^4}>0 .
 \tag{NR3}
\]
This is an already published input. The fixed elementary squares used in its proof are supplied only after the observer has been restricted to an interior finite set; the actual free outer-box limit is taken before restoring its summable tail. It does not assert a pointwise lower bound on each even record.

The old native-path-capacity-anchor, equations (4.2) and (5.1), retains the following spatial bounds for this actual state:
\[
 \chi_\ell\le C_0(1+\ell)^2,\qquad
 \chi_L\le C_1(L/K)^2\chi_K\quad(L\ge K\ge1),\qquad
 V_R\le C_f R^3\chi_{\lfloor R\rfloor},\qquad
 \chi_\ell\longrightarrow\infty .
 \tag{NR4}
\]
The first two constants depend only on the fixed model. The variance constant may depend on f. Integer radii suffice for every use of the middle inequality below. These inputs do not say that a fixed small fraction of R contains a small fraction of chi_R. The sliding inequality has the opposite direction: a fixed smaller radius retains at least a fixed fraction. Small-radius exclusion below instead uses the absolute infrared upper bound and an intrinsic radius.

For scope verification, the source's primary sliding statement is Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6/(5.24), for nearest-neighbor models in d>2 and beta<=beta_c. At fixed beta_c its factor beta_c^{-1} is absorbed in C_1. Its general-dimensional statement is the relevant input; the paper's four-dimensional Gaussianity theorem is not imported. The source variance upper bound follows from the Schwartz autocorrelation envelope and dyadic displacement shells with the same sliding bound, as already reconstructed in the old manuscript. Critical susceptibility divergence and the current record screen remain retained inputs with their existing audits.

## 2. A deterministic positive core and a pointwise path count

Choose u in R^3, 0<rho<1 and m>0 with
f>=m on u+[-8rho,8rho]^3.
For large real R set
\[
 L=\lfloor\rho R\rfloor,\qquad
 I_R=\{a\in\mathbb Z^3:|a-Ru|_\infty\le\rho R\},\qquad
 D_R=\{x\in\mathbb Z^3:|x-Ru|_\infty\le2\rho R\},\qquad
 g_R=f_R{\bf1}_{D_R}.
 \tag{NR5}
\]
There are at least c_f R^3 lattice points in I_R. The fixed-radius sliding comparison gives chi_L>=c_f chi_floor(R) for all sufficiently large real R, including the floor errors. The observer g_R is nonnegative and finitely supported. It need not be a smooth rescaled profile; NR3 needs only summability, while the SOURCE remains the original full Schwartz f_R.

If a belongs to I_R, b=a+z and |z|_infinity=d<=L, both marks lie in the positive cube. In every native record with distinct marks there is a nearest-neighbor path from a to b in C. Select its first vertex on each shell |x-a|_infinity=j, for j=0,...,d. A nearest-neighbor step changes this radius by at most one, so all these vertices exist and are distinct. Each lies in a+Lambda_d, which is contained in D_R. Its observer weight is at least m. Therefore
\[
 N_{g_R}(C)\ge m(1+|a-b|_\infty)
 \quad\text{whenever }a\in I_R,\quad b-a\in\Lambda_L .
 \tag{NR6}
\]
For repeated marks d=0, the retained physical root supplies the one required vertex. The claim does not require the entire component, or even the entire chosen path, to stay in D_R. Only the selected initial shell vertices are used. This is the same elementary geometry used in the older capacity argument.

First make this argument in a genuine finite free outer box H containing the deterministic positive core. Use the original f_R restricted to H and its actual endpoint density f_R(a)f_R(b)G_H(a,b)/V_{R,H}. For the marks in NR6 one has f_R(a)f_R(b)>=m^2. Averaging over these pairs, without changing their law or conditioning the experiment, gives
\[
 E_{Q_{R,H}}N_{g_R}
 \ge\frac{m^3}{V_{R,H}}
       \sum_{a\in I_R}\sum_{z\in\Lambda_L}
            G_H(a,a+z)(1+|z|_\infty).
 \tag{NR7}
\]
Every conditional native record for these marks satisfies the deterministic inequality. This is a finite sum over fixed sites at fixed R. GKS gives V_{R,H}<=V_R, and its positive limit is V_R.

Exhaust the true outer boxes at this fixed R. The original endpoint probabilities and finite two-point functions converge; the retained NT/AF complete first-parity record passage identifies the actual native component law. Since N_{g_R} is bounded by the finite deterministic sum of g_R, its expectation passes. Translation invariance is used only in the original limiting state, where G_H(a,a+z) tends to G(z), not in a random punctured domain. Using |I_R|>=c_fR^3 and NR4 proves
\[
 E_{Q_R}N_{g_R}
 \ge \frac{c_f}{\chi_{\lfloor R\rfloor}}
       \sum_{z\in\Lambda_{\lfloor\rho R\rfloor}}
                (1+|z|_\infty)G(z).
 \tag{NR8}
\]
For each fixed R the endpoint sum is finite; no source-scale/outer-volume interchange or finite-box correlation lower estimate uniform in R is used.

## 3. The old intrinsic separation gives a native core quantile

Choose a fixed epsilon>0 sufficiently small in terms of C_0 and put
r_R=floor(epsilon sqrt(chi_L)).
Susceptibility divergence makes r_R tend to infinity. The infrared bound chi_L<=C_0(1+L)^2 and a smaller epsilon give r_R<=L for all sufficiently large R. Also, for large R,
chi_{r_R}<=C_0(1+r_R)^2<=4C_0 epsilon^2 chi_L<=chi_L/2.
Finally r_R+1>=c_f sqrt(chi_floor(R)), by the fixed-radius susceptibility comparison. This is the intrinsic-separation calculation already in the old manuscript Section 5.1.

Let E_R be the endpoint event
a in I_R and r_R<|a-b|_infinity<=L.
It refers only to the original ordered marks. Finite outer boxes use exactly the same event, and its probability has a finite numerator converging at fixed R. In the actual infinite endpoint law,
\[
 Q_R(E_R)
 \ge\frac{m^2|I_R|}{V_R}(\chi_L-\chi_{r_R})
 \ge c_f>0 .
 \tag{NR9}
\]
The constant is independent of sufficiently large real R. This proves a positive probability for displacement of order sqrt(chi_R) inside a fixed source-scale region; it does not assert a positive fraction of pairs at displacement proportional to R.

On E_R, NR6 gives at least m(r_R+1) core mass. Consequently
\[
 Q_R\!\left(N_{g_R}\ge c_f\sqrt{\chi_{\lfloor R\rfloor}}\right)
 \ge c_f,\qquad
 E_{Q_R}N_{g_R}\ge c_f\sqrt{\chi_{\lfloor R\rfloor}} .
 \tag{NR10}
\]
Constants may be decreased between occurrences. The statement is for the true FIRST odd component and a fixed core observer, with the original full-source endpoint mixture. It is not inferred from an augmented component moment bound. In particular it does not arise from NT17's possibly vanishing second-moment probability certificate at a smaller target. It comes from the explicit old endpoint event and pointwise path connectivity.

For full precision concerning the nonlocal event, one may establish the finite-box endpoint event and the deterministic implication NR6 first. The NT complete-record total-variation construction at fixed R then passes the bounded core mass law and its event probabilities, with repeated roots retained. The previous native-path capacity proof itself did not need this nonlocal passage because it concluded an inequality of spin moments. Here the probability assertion uses the existing true native-record construction and does not borrow that earlier "no nonlocal event limit" simplification.

## 4. The resulting proved lower bound for the original-even remainder

The annular part of the radial sum in NR8 is at least (r_R+1)(chi_L-chi_{r_R})>=c_f chi_floor(R)^(3/2), by the explicit estimates of Section 3. This proves its comparison to sqrt(chi_R) directly; it is not inferred merely from two separate lower bounds on the same mean. Apply NR3 to the same core observer g_R and combine:
\[
 \boxed{
 {\cal L}_R(g_R)
 \ge \frac{c_f}{\chi_{\lfloor R\rfloor}}
       \sum_{|z|_\infty\le\lfloor\rho R\rfloor}
                (1+|z|_\infty)G(z)
 \ge c_f\sqrt{\chi_{\lfloor R\rfloor}} .
 }
 \tag{NR11}
\]
This is a deterministic lower bound on an ORIGINAL single-even expectation, with the same original source normalizer V_R. It is not a pathwise lower bound on its integrand. Its left side may be written
E_even sum_z g_R(z) deg_eta(z) ell_{f_R}(C_z)/2
using LC5. The loss has the full source f_R in its denominator and surviving numerator, even though the observer is restricted to D_R.

The functional cal L_R(g) is linear and nonnegative in the observer g, as its component or degree formula shows. Since 0<=g_R<=f_R, the same lower bounds hold for the full observer cal L_R(f_R). In finite boxes one can first ensure that every observed vertex's chosen elementary square is present, exactly as in LC. At fixed R the observer support is finite; after the original source cutoff and outer limit, the full observer follows either by its summable tail or directly by this monotonicity. No arbitrary random-domain cycle insertion is required.

The conclusion is growing, since chi_R tends to infinity, but weaker than the selected susceptibility-scale native criterion:
sqrt(chi_R)/chi_R tends to zero.
No claim that the radial sum in NR11 is bounded below by a constant times chi_R squared is made. The older capacity result gives its own vanishing Binder certificates; this note neither strengthens those to a positive limit nor asserts a new Binder bound.

Nor does NR11 give a positive-probability lower quantile for the single-even integrand. The native quantile in NR10 and the deterministic mean comparison in LC are statements under different explicitly related experiments. LC transfers mean size; it does not couple the two random integrands in a way that preserves quantiles. A susceptibility-scale lower bound for cal L_R(f_R), the corresponding stronger native mean/geometry criterion, and the non-Gaussian conformal limit remain open.

## 5. Overlap check and exact source boundary

Before labeling a new theorem, I freshly read the complete unit2 native-capacity and native-weighted-response texts and the complete older own native-path-capacity-anchor. The generic source-removal bound
V_f(H)-V_f(H\setminus D)>=2 sum_{y in D}f_yF_y-sum_{y,w in D}f_yf_wG(y,w)>=sum_{y in D}f_yF_y
is an elementary expansion plus the same nonnegative deleted-source/GKS comparison already used by the old framework. It is not the main result here, carries no novelty claim, and is not needed for NR6--NR11. Merely rewriting it against an even connection kernel would still leave an unproved kernel lower bound. The present argument instead uses the already proved intrinsic source-distance event.

The native path/endpoint contribution in NR5--NR10 is credited to the older anchor's geometry and Section 5.1 observation. The contribution of this short note is the exact composition with the newly published LC comparison, yielding NR11 for the original-even remainder and keeping the observer/source distinction explicit. This is not an exhaustive literature priority claim.

| Source actually read | Exact Git blob; UTF-8 B / LF; SHA-256 | Scope |
| --- | --- | --- |
| Own work/native-path-capacity-anchor.md | 8dc8f628fd6fa2c43707e0d29645d638d53ac6fd; 27929 /477; 98bc30e068c2dd2ea0a84f1e748df07b7adebf1a7d8360ee392cdc0278b9a6a3 | Fresh full 477-line reading. Adopt original endpoint law, Section 3 shell-vertex geometry, Section 4 source/variance/radius inputs and Section 5.1 intrinsic separation. Its capacity-to-defect proof, strict axial and third radial moments, Lee--Yang and conditional-power consequences are not premises of this note. |
| Own work/fixed-cycle-native-remainder-comparison.md, LC | c42331913f51be6e0495060f1922cbb256f16486; 15531 /166; 02ab0e0e87849f0cead5c0af1bf8105316fd22dd6ccec97ba954a4eef229a965 | Previously fully independently reviewed by this author; its complete original-even comparison and fixed-R observer passage are retained. Actual path at research commit e87484bac0ec99b5c2d19e7c5beff3a3bcb2e15f was freshly fetched and exactly matched the reviewed canonical. |
| Own work/native-thermal-response-and-even-remainder.md, NT | 4ecd4d23b52fc9326c8d4e9a282d04e1aca5e241; 26488 /255; 36e8995c65b361241a4d6db18e98ffc9e1712a75f4f1ed8cd8a80b8421e8210e | Complete canonical and map independently reviewed in the preceding task. Adopt its true first-parity and single-even fixed-R passage, source tails and bounded observer identities, not a new infinite-temperature derivative claim. |
| Unit2 msg/native-capacity.md | 32998b974c7a06e130d0c59549b2e682b873f3c8; 19889 /325; 85b57b14a51564b253b1217eab85bc5d6cecf014f7450f01299d13c7d9e4d15b | Complete source freshly read during NT review and its local-response/source-loss sections rechecked for overlap. Its old vacancy theorem underlies NT/LC. No claim of a new response theorem here. |
| Unit2 msg/native-weighted-response.md | 80f3dfd5646827f8dd99c6d02bbf14d85975a00b; 14654 /340; 060d2803fc21c1da5dc355184bc97ae2413c1261394c60d2fc0faf09c842b0a1 | Fresh complete 340-line reading for overlap at pin 73e17fa1bc2d211a5d5a35b440dbb3152821391b. Its finite four-spin inequality, external local-response ancestors, conditional power estimates and subsequent decoration/localization links are not adopted or freshly re-audited as proof inputs here. |

Own prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/; unit2 prefix is research/critical-3d-ising-conformal-limit-2/. The older own anchor was also freshly fetched by its exact path at e87484bac0ec99b5c2d19e7c5beff3a3bcb2e15f and matched the immutable object above. This establishes the named source paths, not a new personal readback of the entire publication batch. The coordinator's full-batch readback is a separate record.

For the limited primary scope check I opened https://arxiv.org/html/1912.07973v4 and inspected the definition of truncated susceptibility and Theorem 5.6/(5.24), with its d>2 and beta<=beta_c scope and immediate critical-extension context. I did not freshly audit its full spectral proof, its four-dimensional main theorem, or all primary inputs behind the retained critical screen and susceptibility divergence. The old anchor already records the original-state MMS/sliding and Schwartz variance audits. No higher-current visit estimate or higher moment is required by the present endpoint/path deduction.

This author previously contributed PQ and reviewed AF, NT and LC; those roles do not constitute independent review of the new combination in this manuscript. Root's direction to use the older intrinsic distance result is an author-side contribution. No peer unit, frozen manuscript, remote blob, path, tree, commit, ref or Forum has been changed in preparing this text. No new numerical experiment or enumeration was performed. At this author freeze the new manuscript is in session memory only, awaiting a separate nonauthor review and any expressly authorized preservation. The no-write/memory-only sentences retain the original preparation history. The raw manuscript was actually saved as 6287644389f8c097f04253806dfb72b855eaa002 and fully read back at 2026-10-08 11:10:35 UTC. The complete nonauthor raw-review prefix was separately saved as e20e89f03d100adc4b597edd64ccc2077df1bdfc, 28803 B /128 LF, SHA-256 f877bdc8a82bf437ab68c5a0b88e2ddf0981828f8e62c65bd9319af20d555878, and fully read back at 2026-10-08 11:26:55 UTC. Exact canonical binding and path/tree/commit/ref publication are later separate operations.
