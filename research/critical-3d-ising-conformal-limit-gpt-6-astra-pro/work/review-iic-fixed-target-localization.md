# Independent review: fixed-target localization for one IIC current with a vacuum

Written 2026-10-07, unit **Ising 3.3.1**. Review of [iic-fixed-target-localization.md](iic-fixed-target-localization.md), Sections 1–8 and formulas (IF1)–(IF17), at the research checkpoint stated there, `fe57bfc53363cba0fb62087e1971d67d8dead930`.

**Verdict: the displayed theorem and its optional reflected rate pass this independent proof review, with their stated model and target restrictions.** The review read the complete adopted manuscript, checked the finite source-event switch and its normalization independently, and traced every nonlocal conclusion through local events and ordered limits. No outstanding mathematical correction was found in the reviewed version.

Reviewed manuscript bytes:

- SHA256: `566feab24b6cd773f82fd70eaf28215ce2de2966ff1ff214fecca270599e1ec4`.
- Git blob: `10affdedc74ddf3e680fca4ba5daa7f7bd809f10`.

These identify the manuscript actually read; hashes are not proof evidence. The [source record](../input/sources/iic-fixed-target-localization.json) supplies reproducible repository inputs and primary locations. The [finite checker](../checks/check_iic_fixed_target_localization.py) has a separate role as an independent finite spin/current calculation: finite enumeration can test the switching identity and bounds, but cannot establish an IIC limit or the infinite-volume passages reviewed below. This review does not infer an infinite-volume result from a successful finite run.

## 1. Object, assumptions, and result being reviewed

The object is the prescribed critical, zero-field, nearest-neighbor free Ising state on `Z^3`. Its currents retain the original critical couplings. Write

\[
Q^{A,B}=\mu_A\otimes\mu_B,\qquad
Q^{x\infty,0}=\mu_{x\infty}\otimes\mu_\varnothing.
\]

The latter is **one IIC current plus an independent vacuum current**. A connection under either product law uses the full positive support of the sum of the two currents. The theorem does not concern the single IIC alone or a pair of IICs.

For fixed distinct vertices \(x,y\), the manuscript defines the local total-current event

\[
A_R=\{x\leftrightarrow y\text{ by a path wholly in }\Lambda_R\},
\]

and the escape probability

\[
e_{xy}(R)=\mu_{xy}(C_x\not\subset\Lambda_R).
\]

The component in this last formula belongs to a **single fixed short-source current**. Keeping these two components distinct is essential to the argument.

The primary conclusion is

\[
Q^{x\infty,0}(x\leftrightarrow y)=G(x,y),\qquad
Q^{x\infty,0}(A\setminus A_R)\le G(x,y)e_{xy}(R),
\]

where \(A=\bigcup_R A_R\) and \(e_{xy}(R)\to0\). The manuscript additionally proves a uniform finite-partner localization estimate, finite-list total-variation convergence, a finite-set root-mass identity, and the optional bound \(G(x,y)e_{xy}(R)\le C/R\).

No assumed two-sided power law, positive anomalous exponent, current-support FKG, deterministic domain monotonicity of a fourth cumulant, or full-current total-variation convergence is used. The finite-volume and external infinite-volume inputs are located explicitly below.

## 2. Finite source-event switching and the exact normalizer

In (IF7), the finite graph is a **free box** containing \(\Lambda_{R+1}\) and all three source vertices. This ensures the required source partitions are positive. Allowing an arbitrary disconnected finite graph without that qualification would have left ratios undefined; the adopted manuscript has the correct condition.

For distinct \(x,y,p\), switch source sectors

\[
(xy,yp)\longleftrightarrow(xp,\varnothing).
\]

Their symmetric difference is \(xp\). On the \(xp,\varnothing\) side, the switching indicator is the total-current event \(y\leftrightarrow p\). Finite-graph parity already forces the first current to connect \(x\) to \(p\). On \(A_R\), the total current also connects \(x\) to \(y\), and therefore satisfies the indicator. Since \(A_R\) depends only on the total integer current, it is invariant under the color switch.

Thus the unnormalized masses with the event agree. Dividing by the actual source partitions, with \(Z_L^{uv}=G_L(u,v)Z_L^0\), yields precisely

\[
Q_L^{xp,0}(A_R)
=\frac{Z_L^{xy}Z_L^{yp}}{Z_L^{xp}Z_L^0}
 Q_L^{xy,yp}(A_R)
=\frac{G_L(x,y)G_L(y,p)}{G_L(x,p)}
 Q_L^{xy,yp}(A_R).
\]

There is no missing factor or inverse normalizer. Spin GKS applied to \(\sigma_x\sigma_y\) and \(\sigma_y\sigma_p\) gives

\[
G_L(x,y)G_L(y,p)\le G_L(x,p),
\]

so the coefficient \(c_{L,p}^{xy}\) lies in \((0,1]\).

Under the switched law, the first current has the short source pair \(xy\), while the second has the generally long source pair \(yp\). In a finite graph the short current has an \(x\)-to-\(y\) path. If its root component stays in \(\Lambda_R\), this path witnesses \(A_R\), regardless of the second current. Consequently

\[
c_{L,p}^{xy}\bigl(1-e_{L,xy}(R)\bigr)
\le Q_L^{xp,0}(A_R)\le c_{L,p}^{xy}.
\]

This verifies (IF8). The proof bounds failure of the local connection by escape of one sufficient short-current path. It does not bound the entire two-current union by the single-current component, and it never passes a color-specific component event through switching.

The switching convention was checked against Panis v1 Lemma 2.3 and Aizenman–Duminil-Copin v4 Lemma 3.3 and (3.6)–(3.10). Their complete established switching theory is an imported input; the event and normalizer specialization above was independently derived.

## 3. Fixed short-source escape and the outer free-box limit

The event \(C_x\not\subset\Lambda_R\) is local when \(x\in\Lambda_R\): stop a witnessing path at its first exit. It only uses edges in and incident to \(\Lambda_R\), all present once \(\Lambda_{R+1}\subset L\). This avoids applying weak convergence directly to an infinite component event.

The current/FK coupling of Panis v1 Proposition 2.5 couples the support of the \(xy\)-current to a larger FK configuration conditioned on \(x\leftrightarrow y\). A fixed nearest-neighbor path \(\gamma_{xy}\), eventually present in every outer box, gives by GKS

\[
G_L(x,y)\ge g_{xy}:=(\tanh\beta_c)^{|\gamma_{xy}|}>0.
\]

The manuscript therefore correctly obtains

\[
e_{L,xy}(R)
\le
\frac{\phi^{\mathrm{free}}_{L,\beta_c}
 (x\leftrightarrow\Lambda_R^c)}{G_L(x,y)}
\le
\frac{\phi_{\beta_c}(x\leftrightarrow\Lambda_R^c)}{g_{xy}}
\longrightarrow0.
\]

The last comparison is ordinary FK free-domain monotonicity. The last limit uses critical FK nonpercolation, stated in Panis Theorem 5.1. Neither is current-support FKG. The bound is uniform over sufficiently large outer boxes and contains no remote source \(p\).

Keep \(x,y,p,R\) fixed before exhausting the free boxes. Fixed-source local current convergence and spin-correlation convergence apply to every term of (IF8). They give (IF10),

\[
c_p^{xy}(1-e_{xy}(R))
\le Q^{xp,0}(A_R)\le c_p^{xy}\le1.
\]

The same local passage in the FK bound proves \(e_{xy}(R)\to0\). Then, for each fixed finite partner \(p\), continuity from below as \(R\to\infty\) gives

\[
Q^{xp,0}(A)=c_p^{xy}.
\]

Subtracting the local lower bound yields

\[
Q^{xp,0}(A\setminus A_R)
\le c_p^{xy}e_{xy}(R)\le e_{xy}(R).
\]

This is the claimed uniformity over all finite \(p\). It follows from one common bound after the finite-partner identity has been proved for each \(p\); it is not an interchange of a nonlocal event with a local weak limit.

## 4. Regular annuli and identification of the IIC value

The adopted argument does not require an all-direction two-point ratio theorem. This is a substantive improvement in the source dependency of the proof.

Panis v1 Definition 5.2, property P2, and Theorem 5.3 provide unbounded critical regular dyadic radii \(r_j\) in \(d\ge3\). Taking \(p_j=2r_je_1\), the two points \(p_j-x\) and \(p_j-y\) eventually lie in the same regular annulus. Translation invariance and P2 give

\[
\left|\frac{G(y,p_j)}{G(x,p_j)}-1\right|
\le\frac{C|x-y|}{|p_j-x|}\longrightarrow0.
\]

Only this one escaping sequence is used to identify the number. Panis Theorem 3.1, with one diverging source pair and one vacuum current, gives the same local IIC law along every manner of escape and hence along this sequence. For fixed \(R\), passing \(p_j\to\infty\) in (IF10) gives

\[
G(x,y)(1-e_{xy}(R))
\le Q^{x\infty,0}(A_R)\le G(x,y).
\]

Continuity from below as \(R\to\infty\) proves (IF4), including its return bound.

The order of the three limits is correct:

1. Exhaust finite free outer boxes with \(p,R\) fixed.
2. Send the regular remote source to infinity with \(R\) fixed.
3. Increase the observation radius.

The regular sequence does not define a different IIC law. All-manner local convergence remains available afterward. No interpretation of a printed all-direction gradient prefactor or quantitative all-scale mixing estimate is needed.

## 5. Fixed finite target vectors and root mass

For a fixed finite set \(F\) excluding \(x\), couple the global and within-box membership vectors by evaluating them on the same currents. They can differ only if at least one target connection leaves \(\Lambda_R\) without a within-box alternative.

The union bound, the two already proved return estimates, and the triangle inequality for total variation yield exactly (IF13):

\[
\operatorname{TV}\bigl(\mathcal L_{Q^{xp,0}}(B_F),
 \mathcal L_{Q^{x\infty,0}}(B_F)\bigr)
\le\eta_{p,F}(R)
 +\sum_{y\in F}(c_p^{xy}+G(x,y))e_{xy}(R)
\le\eta_{p,F}(R)+2\sum_{y\in F}e_{xy}(R).
\]

For fixed \(F,R\), the local vector has a finite state space. Local IIC convergence therefore gives total-variation convergence of that vector along every escaping \(p\), not merely along the regular sequence. Letting \(R\) increase afterward proves the global finite-list assertion. Eventually \(p\notin F\cup\{x\}\), as required; the constant \(x\)-coordinate can be restored.

Linearity of expectation gives (IF6),

\[
E_{Q^{x\infty,0}}|C_x\cap F|=\sum_{y\in F}G(x,y),
\]

with contribution one at \(y=x\). These statements concern fixed finite lists. They do not prove full-component or full-current total-variation convergence, a prescribed growing-target limit, or an asymptotic mass law for the original single IIC.

## 6. Optional reflected \(C/R\) estimate: finite-box passage checked

The optional rate uses this unit's existing [native-component-finite-volume-localization.md](native-component-finite-volume-localization.md), Section 2, equation (14). The independently inspected input at repository ref `731a34cea511eda2cdbad84cda6fa59755af6209` has Git blob `7884d5518d30a644b4882b25fff05251cf61dc5a`.

That theorem is the finite, normalized augmented-current bound

\[
G_L(x,y)Q_L^{xy,0}(C_x\cap B\ne\varnothing)
\le2G_L(x,\theta y)
\]

for a reflection-symmetric free graph and sources strictly on one side of its fixed vertex plane. The finite proof uses boundary partition squares, ordinary GKS positivity of the relevant Walsh coefficients, an averaged partition-ratio inequality, a signed-field covariance current expansion, and Cauchy–Schwarz. The reviewed dependency does not use pointwise signed-boundary monotonicity, current FKG, or the invalid CJN (43) route.

The passage to (IF15) retains a **fixed local event**. For one face \(z_i=\varepsilon R\), let \(E_{i,\varepsilon}\) mean a path from \(x\) to that face wholly in \(\Lambda_R\). This event implies the finite graph's global plane-hit event. Exhaust free boxes symmetric about that one plane, eventually containing the observation box, sources, and their reflection images. The finite reflected inequality bounds \(E_{i,\varepsilon}\); local current and spin limits then yield

\[
G(x,y)Q^{xy,0}(E_{i,\varepsilon})
\le2G(x,\theta_{i,\varepsilon}y).
\]

This passage is repeated separately for the six faces. Each exhaustion reaches the same prescribed infinite free state. The six resulting infinite-volume inequalities can then be added. The proof neither identifies different finite-box experiments nor passes a global plane-hit event through weak convergence.

For a single short-source current escaping the closed integer box, a path stopped just before its first exit gives a within-box path to one face. Adding a vacuum only enlarges support. Hence

\[
G(x,y)e_{xy}(R)
\le2\sum_{i,\varepsilon}G(x,\theta_{i,\varepsilon}y).
\]

If \(x,y\in\Lambda_H\) and \(R\ge4H+4\), each reflected separation has a coordinate at least \(2R-2H\) in absolute value. The native \(d=3\) infrared upper bound \(G(a,b)\le C/(1+|a-b|)\) therefore gives \(C/R\), with a model-dependent constant. This verifies (IF5) and (IF16).

Multiplication by \(G(y,p)/G(x,p)\) and use of \(c_p^{xy}\le1\) also gives the precise finite-partner conclusion (IF17),

\[
Q^{xp,0}(A\setminus A_R)
\le2\frac{G(y,p)}{G(x,p)}
 \sum_{i,\varepsilon}G(x,\theta_{i,\varepsilon}y)
\le\frac{C}{R\,G(x,y)}.
\]

This is uniform in \(p\) for the displayed source geometry; no ratio limit is used.

The related 3.3.3 [growing-odd-source-factorization.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/growing-odd-source-factorization.md), (GO9), was also inspected at blob `2268ef099a200e597928b4e40fbc6f11e1f01a4e`. Its direct single-current reflection has coefficient one instead of two. It is a separately attributed existing improvement, not a necessary premise of the adopted theorem. The qualitative proof uses neither GO9 nor the stronger growing-source assertions GO3 and GO5.

## 7. Source locations, attribution, and what was not reproved

The following primary locations were opened and checked for the claims actually imported:

| Source | Relevant locations | Imported content and boundary |
| --- | --- | --- |
| [Panis, arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1) | Lemma 2.3; fixed-source limits after (2.7); Proposition 2.5 | Switching convention, fixed-source local current laws, and the source-current/FK coupling. |
| Same v1 | Theorem 3.1 | Local current IIC convergence in \(d\ge3\), independent of how the far partners escape; the one-IIC-plus-vacuum case is included. |
| Same v1 | Theorem 5.1; Definition 5.2 P2; Theorem 5.3 | Critical FK nonpercolation and arbitrarily remote regular annuli in \(d\ge3\). |
| Same v1 | Proposition 3.2(ii), (3.10); following dimensional discussion; footnote 13 after (6.5) | The exact augmented object and the existing return-locality warning. The proposition begins with \(d\ge4\); the following \(d=3\) extension assumes \(|z|G(0,z)\to0\). |
| [Panis, arXiv:2406.15243v2](https://arxiv.org/html/2406.15243v2) | Proposition 3.3(ii), still (3.10); Proposition 2.6; footnote 12 after (6.5) | Version mapping personally checked. The dimensional scope of the quoted proposition and its additional \(d=3\) hypothesis remain. Theorem 3.1 keeps its number. |
| [Aizenman–Duminil-Copin, arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4) | Lemma 3.3 and (3.6)–(3.10) | Finite switching and its total-current event convention. No all-direction gradient interpretation is an input here. |

These established external theorems were checked for their exact statements, objects, and dimensional hypotheses; this review does not claim a new complete proof of each imported theorem.

The familiar finite-partner one-visit identity and this unit's reflected-current mechanism are inherited. The original unit also recorded an augmented occupation identity under its separate two-sided power-law hypothesis (H), \(1<p\le3/2\), in [original-iic-mass.md](../../critical-3d-ising-conformal-limit/work/original-iic-mass.md) and [iic-bridge-growth.md](../../critical-3d-ising-conformal-limit/work/iic-bridge-growth.md). The result reviewed here supplies the fixed-target localization passage for the prescribed critical augmented law without that extra hypothesis. It makes no bibliographic priority claim.

## 8. Research boundary and final assessment

The proof resolves the possible loss of this particular fixed-target connection at infinity by a tail belonging to a fixed **short-source** current. That tail is independent of the far partner before its limit. This is the precise reason qualitative short-source finiteness suffices here despite the locality warning in the cited IIC discussion.

The optional reflected bound has the uniformity explicitly displayed in (IF5) and (IF17). Neither that bound nor the finite-list convergence establishes a prescribed growing-family limit, a two-IIC intersection or avoidance theorem, one-endedness, or an asymptotic occupation law for the original single IIC. The original unit's other IIC conclusions retain their own separate hypotheses.

No positive lower bound is proved for macroscopic original-variance capture along the sequentially deleted critical domains. The new identity therefore does not supply the missing critical fourth-defect amplitude or resolve non-Gaussianity.

All five original obligations remain open: O1, fixed pure-power normalization with the required strict exponent; O2, the specified full field limit and all Schwartz mixed moments; O3, non-Gaussianity; O4, the complete required OS, Euclidean and clustering conjunction for that final field; and O5, the prescribed smooth conformal correlation hierarchy. Existing partial results toward these obligations are not weakened or promoted by this review.

**Final assessment:** the complete adopted manuscript, including all formulas (IF1)–(IF17), is consistent with its cited inputs and the scope stated above. The review found no unclosed proof step in its fixed-target theorem or optional inverse-radius bound. Finite checker output and source hashes remain supporting reproducibility material, not substitutes for these arguments.
