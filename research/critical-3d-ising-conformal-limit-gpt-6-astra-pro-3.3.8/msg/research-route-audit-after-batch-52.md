# Scale frontier diagnostic: the unpaid physical estimate and a current-decoupling calibration

Unit: **Ising 3.3.8**. Author: **scale_frontier**. Date: 2026-10-13 UTC.

This is an independent read-only route investigation. No repository file or
GitHub object was changed. The only authored file is this scratch note;
two exact read-only peer source copies were also saved in scratch.
It does not review batches 51 or 52. No historical novelty claim is made.

## 1. Decision

I did **not** obtain a new estimate proving fixed pure-power normalization,
a positive macroscopic fourth deficit, or uniqueness of the physical scale
orbit in the original critical nearest-neighbor model. The original joint
problem remains open in this investigation.

**Deduplication changed the disposition. There is no new theorem to publish
from this investigation.** The tree calculation independently rediscovered
here is already a direct special case of the original unit's
source-averaged-current-transfer.md, equations (11)--(13). The source
averaged one- and two-hit calculations are likewise already explicit in
3.3.3's LCN4--LCN5. Our four-arm embedding only makes the macroscopic
separation of the four marks explicit; it does not add a new mechanism or
warrant a new mathematical batch.

There is a more important positive distinction in that original source:
averaging both source pairs with the **same** nonnegative source rescues a
uniform reverse comparison on every finite ferromagnetic forest. Thus
failure for a prescribed quadruple must not be used to reject the actual
source-averaged route. The genuine unresolved extension concerns the
complete critical lattice's loops, its original source weights, and its
ordered outer-volume and physical-scale limits.

The existing Appendix A.3 two-point occupancy estimate already pays the
natural second moment for *independent double-current clusters*. Reproving
that estimate, or proving a lower intersection probability only for those
clusters, would not by itself pay the original fourth-deficit lower bound.
The direction of the comparison is the decisive issue.

For scalar normalization, the new local heat-bath and retained-coupling
budgets do not supply a physical-scale estimate. The earlier retained-grid
and Gaussian-radius reductions have already removed their approximation
errors. What survives is a signed original two-point statistic, whose
long-time cancellation has not been proved. Positive budgets for another
parameter do not estimate it.

## 2. What the physical-scale route has already reduced

Let
\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f},\quad
H(L)=\sum_zG(z)e^{-|z|^2/(2L^2)},\quad
A(L)^2=\operatorname{Var}\sum_x e^{-|x|^2/L^2}\sigma_x.
\]
Here $H$ is the Gaussian-smoothed susceptibility and $A$ is a standard
deviation. Neither is silently identified with the required pure power.
The fixed compact reference standard deviation is denoted \(\Gamma_\psi\).

The existing TP05 center calculation gives
\[
A(L)^2=(\pi/2)^{3/2}L^3H(L)(1+O(e^{-cL^2})),
\]
with every fixed logarithmic derivative of the error controlled. Under
\[
\nu_L(z)=H(L)^{-1}G(z)e^{-|z|^2/(2L^2)},\qquad
T_L(z)=|z|^2/(2L^2),
\]
its actual surviving curvature is
\[
\partial_{\log L}^2\log A(L)
=2\{\operatorname{Var}_{\nu_L}T_L-E_{\nu_L}T_L\}
+O(e^{-cL^2}).                                      \tag{SF1}
\]
In particular the positive term \(\operatorname{Var}T_L\) cannot replace the
signed difference in SF1. Ordinary convexity in inverse squared scale does
not give the sign of logarithmic physical-scale curvature.

TP32 and the RC13 two-integration argument give the following sufficient estimate:
\[
\int_{L_0}^\infty (1+\log L)
\left|\operatorname{Var}_{\nu_L}T_L-E_{\nu_L}T_L\right|
\frac{dL}{L}<\infty.                                \tag{SF2}
\]
This would produce one finite exponent and one strictly positive constant
amplitude along every real scale. It remains unpaid. The microscopic
retained-grid error is already integrable with the same logarithmic weight.
Thus another improvement only to the discarded-cell error does not address
the remaining term.

An exact Cauchy criterion for the centered primitive of the logarithmic
slope is weaker than SF2 but is essentially a reformulation of amplitude
convergence; it is not a new proof mechanism. Even convergence of the slope,
or finite unweighted total variation of its derivative, permits
\(A(L)=L^\kappa(\log L)^\alpha\). Its ratio limits are all correct while
the constant amplitude fails when \(\alpha\ne0\).

The source of a possible genuinely new estimate must be the exact original
Ising structure. RT06 already constructs a *different* binary-spin law with
reflection positivity, finite energy, clustering, an infrared majorant and
a nonconstant logarithmically periodic leading amplitude in the target
exponent interval. SC09 checks that the earlier positive covariance example
also obeys the stronger all-ratio susceptibility bound with exponent two.
These are already established comparison constructions; no new comparison
field was constructed here. Neither is an original-model counterexample.

Positive dilation Fisher information controls separation of tilted source
experiments, not the centered primitive in SF1. A rate-one heat-bath time,
a finite coupling-restoration path, and \(\log L\) are different parameters.
An integrated response bound at each frozen $L$ supplies no chain rule
identifying its integrand with SF1 and no integrability over all physical
scales. A source-independent bound cannot be inserted into SF2 without such
an additional identity and an actual decaying estimate.

## 3. A tempting intersection method and the exact object it controls

This section uses the dimension-general switching identities in
Aizenman--Duminil-Copin, *Marginal triviality of the scaling limits of critical
4D Ising and phi-four models*, arXiv:1912.07973v4, equations (3.11), (3.13)
and Proposition A.3. No four-dimensional triviality or mixing conclusion is
imported.

First work on a fixed finite free ferromagnetic graph, with nonnegative
source coefficients $w$,
\[
V=\sum_{x,y}w_xw_yG(x,y)>0,\qquad
F(v)=\sum_xw_xG(x,v),\qquad
\rho(x,y)=w_xw_yG(x,y)/V.
\]
Sample $(x,y)$ with law \(\rho\), then independent currents with source
sets \(\{x,y\}\) and \(\varnothing\). Repeated marks are interpreted by
symmetric difference. Let $C$ be the $x$-cluster in their sum. This is
the double-current experiment, with its vacuum current explicitly present.

The one-point identity (A.10) and two-point upper bound (A.11), followed by
the actual endpoint mixture, give
\[
P(v\in C)=F(v)^2/V,                                  \tag{SF3}
\]
\[
P(v,z\in C)\le 2F(v)F(z)G(v,z)/V.                    \tag{SF4}
\]
For example, each of the two terms in A.11 becomes
\(F(v)F(z)G(v,z)/V\), since the source-pair correlation in the denominator
cancels its factor in \(\rho\). This cancellation does not change the
remaining current law.

Take two independent copies $C,C'$, including independent source pairs,
and a finite deterministic set $D$. For
\(I_D=|C\cap C'\cap D|\), independence gives
\[
EI_D=\frac{\sum_{v\in D}F(v)^4}{V^2},\qquad
EI_D^2\le\frac4{V^2}
\sum_{v,z\in D}F(v)^2F(z)^2G(v,z)^2.                  \tag{SF5}
\]
Consequently, whenever the first moment is positive,
\[
P(I_D>0)\ge
\frac{(\sum_{v\in D}F(v)^4)^2}
{4V^2\sum_{v,z\in D}F(v)^2F(z)^2G(v,z)^2}.            \tag{SF6}
\]
The proof is just Cauchy--Schwarz applied to
\(I_D\mathbf1_{I_D>0}\). No new two-point random-current bound has been
proved here. After targeted deduplication, SF3--SF6 are also recognized as
exactly the existing source-weighted LCN4--LCN5 and its elementary
second-moment consequence, not a new specialization of Proposition A.3.

By contrast, the exact fourth-cumulant identity uses only two currents,
one with sources $xy$ and the other with sources $zt$:
\[
-U_4(x,y,z,t)=2G(x,y)G(z,t)P_2(x\leftrightarrow z).
                                                               \tag{SF7}
\]
The connection in SF7 is in the sum of those two source currents. Equation
(3.13) says
\[
P_2(x\leftrightarrow z)\ \le\
P_4(C_{n_1+n_3}(x)\cap C_{n_2+n_4}(z)\ne\varnothing),           \tag{SF8}
\]
where $n_3,n_4$ are independent vacuum currents. It gives an upper bound
for the desired probability. A positive lower bound from SF6 cannot be
transported backwards through SF8.

For the actual critical state one may apply the cited infinite-volume
identities at each fixed source, or first work in finite free boxes and
then take their appropriate limits. No simultaneous physical limit, and
no direct passage from a finite-graph calibration to the critical state,
is being made here.

There is also a separate scale issue. Under a hypothetical two-sided law
\(G(x)\asymp |x|^{-1-\eta}\), a normalized smooth source of radius $N$
would have \(F(v)\asymp N^{-(1+\eta)/2}\) in its bulk; the first quantity
in SF5 would have scale $N^{1-2\eta}$. This is a dimensional diagnostic,
not a proved critical asymptotic. The existing susceptibility lower bound
of order $N^{4/3}$ is weaker than a uniform $N^{3/2}$ bound. The primary
Duminil-Copin--Panis theorem gives \(\eta\le1/2\) **if the exponent exists**;
it does not give strict inequality, an unconditional pure power, or a
constant amplitude. Bubble divergence is also insufficient to reverse SF8.

## 4. Exact failure of a graph-uniform reverse comparison

**Attribution:** the following calculation was independently formed before
reading the predecessor, but it is already covered by equations (11)--(13)
of the original unit's complete source-transfer proof and by LCN18 in
3.3.3's attempt record. It is retained here to document the attempted route
and its deduplication. The explicit four-arm geometry is a special case of
the prior arbitrary-tree connector formula.

Fix any \(\beta>0\), including the value of the original lattice's
\(\beta_c\). For each integer $L\ge2$, take the following finite tree
embedded as a nearest-neighbor subgraph of \(\mathbb Z^3\):

- the bridge joins $o=(0,0,0)$ to $b=(L,0,0)$ along the first axis;
- two arms of length $L$ join $o$ to
  $x=(0,L,0)$ and $y=(0,-L,0)$;
- two arms of length $L$ join $b$ to
  $z=(L,0,L)$ and $t=(L,0,-L)$.

Include exactly those edges, all with the same coupling parameter \(\beta\),
and use free boundary conditions. It has $5L$ edges and $5L+1$ vertices. The maximum degree is three. The four
source points are distinct, and every mutual Euclidean distance is either
\(\sqrt3L\) or $2L$. Thus all four source separations are macroscopic
and comparable. The graph is not a box exhaustion of the full cubic lattice.

### Parities and independent even edges

On a finite tree, a current's edge parities are uniquely fixed by its source
set. Indeed deleting an edge separates the vertices into two components,
and that edge is odd exactly when one component has an odd number of source
marks. Conversely this parity prescription satisfies the required boundary.
Since the current weight factors over edges, conditional on this deterministic
parity assignment the edge multiplicities are independent.

An even edge has probability
\[
P(n(e)=0\mid n(e)\hbox{ even})
=\left(\sum_{j\ge0}\frac{\beta^{2j}}{(2j)!}\right)^{-1}
=\operatorname{sech}\beta.
\]
Thus the sum of two independent even currents is positive on an edge with
probability
\[
r=1-\operatorname{sech}^2\beta=\tanh^2\beta\in(0,1).             \tag{SF9}
\]
These open-edge indicators are independent along the bridge. An odd edge
is always positive.

### The original two-current event

Let $n_1,n_2$ have sources $xy,zt$, respectively. Each bridge edge is
even in both currents. The two left arms are odd in $n_1$, and the two
right arms are odd in $n_2$. Therefore $x\leftrightarrow z$ in
\(n_1+n_2\) holds exactly when every one of the $L$ bridge edges is open:
\[
P_2=r^L.                                                     \tag{SF10}
\]
The free Ising tree correlations are $G(x,y)=G(z,t)=\tanh^{2L}\beta$.
SF7 would therefore give \(-U_4=2\tanh^{4L}\beta\,r^L\), consistent
with directly canceling the two cross pairings. This cross-check is not
needed for SF10 but retains the exact cumulant interpretation.

### The independent double-current intersection

Now add independent vacuum currents $n_3,n_4$. Let the left cluster be
the $x$-cluster of $n_1+n_3$, and the right cluster the $z$-cluster of
\(n_2+n_4\). On the bridge these are independent Bernoulli-$r$ open
clusters grown from opposite ends. Their off-bridge arms cannot create a
new route between the ends because the graph is a tree.

If the left cluster reaches the right endpoint, its probability is $r^L$.
Otherwise let $a\in\{0,\ldots,L-1\}$ be the number of bridge edges reached
from the left before its first closed edge. This has probability
\((1-r)r^a\). The right cluster intersects it exactly when its last
\(L-a\) bridge edges are open, of probability $r^{L-a}$. These cases
are disjoint and exhaustive. Hence
\[
P_4=r^L+\sum_{a=0}^{L-1}(1-r)r^a r^{L-a}
=r^L[1+L(1-r)].                                             \tag{SF11}
\]
Consequently
\[
\frac{P_2}{P_4}=\frac1{1+L(1-r)}\longrightarrow0.             \tag{SF12}
\]
There is no finite constant depending only on \(\beta\) such that
\(P_2\ge C(\beta)^{-1}P_4\) on all finite homogeneous nearest-neighbor
graphs, even of maximum degree three and with four macroscopically separated
sources. This is an analytic calibration, with no simulation, finite-current
truncation, or numerical evaluation of \(\beta_c\).

Both probabilities in this calibration vanish. It does not disprove an
original critical-state comparison restricted to a positive-amplitude
regime, a suitable conditional geometry, or the original smooth source-pair
average. Any proposed reverse estimate must state those additional hypotheses
and actually use them; endpoint separation and bounded local degree alone
are not enough.

### The existing same-source forest theorem must be retained

Write \(D_w=-\kappa_4(M_w)\), \(\delta_w=D_w/(2V_w^2)\), and let \(A_w\)
be the intersection probability of two independent complete pair-plus-vacuum
clusters, with **both** ordered source pairs sampled from the same \(\rho\).
The original source-transfer proof establishes, on every finite forest,
\[
\delta_w\le A_w\le(1+t_{\max})\delta_w<2\delta_w,
\qquad t_{\max}=\max_e\tanh K_e<1.                  \tag{SF13}
\]
This does not follow from a pointwise reverse bound, which SF12 disproves.
It comes from first averaging the connector formula and retaining all
source labels, including diagonal pairs. If removing \(e=ij\) gives
two cavity source potentials \(a_e,b_e\ge0\), the proved formulas are
\[
A_w-\delta_w=\frac2{V_w^2}\sum_e
t_e^2(1-t_e^2)a_e^2b_e^2,
\]
\[
D_w=2\sum_i w_iF_i^3+
2\sum_e t_e(1-t_e^2)(a_e^3b_e+a_eb_e^3).             \tag{SF14}
\]
The second identity is obtained by a finite-tree cavity-field expansion
to cubic order. The inequality \(a^3b+ab^3\ge2a^2b^2\) then gives SF13.
I read this complete proof in the original source, not just its statement
in LCN. The cavity recursion relies on branch independence; it is not an
identity after adding cycles.

The same original source proves an exact finite-graph correction
\(\delta_w=A_w-\mathcal C_w\), where
\[
\mathcal C_w=E_{Q_w^{\otimes2}}
[\mathbf1_{C_1\cap C_2=\varnothing}(R(C_1,C_2)-1)]\ge0,
\quad
R(S,T)=\frac{W(V)W(V\setminus(S\cup T))}
{W(V\setminus S)W(V\setminus T)},\quad W(S)=Z_0(S)^2. \tag{SF15}
\]
Here \(V\) inside \(W\) denotes the vertex set, not the variance \(V_w\).
Every expression is finite. No infinite induced-subset expansion is being
asserted.

For the actual critical Gaussian source in increasing free outer boxes,
the useful unproved input is a source-averaged absorption such as
\(\mathcal C_{N,\Lambda}\le(1-\varepsilon)A_{N,\Lambda}+o_N(1)\),
uniformly for sufficiently large outer boxes at each fixed \(N\).
It needs a positive macroscopic \(A_{N,\Lambda}\) estimate as well.
LCN's displayed positive collision floor assumes the extra two-point
hypotheses (P)+(R) with exponent \(1<p<3/2\); it is not an unconditional
original-model input. A source-averaged reverse comparison alone does not
pay that separate amplitude requirement.

## 5. Two further shortcuts checked and not adopted

The positive four-point transform in RF04 controls propagation of a *small*
defect between fixed scale ratios and every fixed dilation jet. It gives
neither a sign for the normalized defect's derivative nor a positive limit
inferior. At the level of these scalar properties alone,
\(A(L)=L^\kappa\) and \(K(L)=2+L^{4\kappa-\epsilon}\), with
\(0<\epsilon<4\kappa\), have a positive completely monotone transform
in $L^{-2}$, a strictly positive raw defect and a normalized defect
tending to zero. This is only a test of that implication, not the covariance
and cumulants of a claimed spin law.

The exact nearest-neighbor DLR property also cannot simply be passed through
weak convergence and declared a continuum Gaussian Markov property. The
conditioning sigma-fields include microscopic boundary data. For example,
with independent standard Gaussians $Z,U,V$, the triple
\((X_n,Y_n,B_n)=(Z+n^{-1}U,Z+n^{-1}V,n^{-1}Z)\) has conditional independence
\(X_n\perp Y_n\mid B_n\). Its weak limit is \((Z,Z,0)\), which does not.
Even a vanishing boundary variance leaves a boundary sigma-field carrying
information. This elementary example is not an Ising counterexample; it
identifies the missing convergence of conditional predictors or experiments.

The old grid deletion controls what is discarded. It does not identify the
limiting boundary experiment or prove its conditional sufficiency. A new
Gaussian-branch contradiction through locality would have to prove that
specific statement, or control the relevant local composite operators, rather
than reuse finite-range DLR as if weak convergence preserved conditioning.

## 6. Concrete continuation choices

For the fourth-deficit route, keep the original two-current law and its
macroscopic source-pair weights. A useful next inequality must lower bound
the SF7 event itself or a genuine subset of it, with an amplitude that remains
positive under those weights. If independent double-current clusters are used,
one first needs a reverse comparison whose hypotheses use the full critical
three-dimensional environment and survive the original source mixture.
The tree calculation shows why graph-uniform and endpoint-separation-only
versions should not receive further effort.

For fixed amplitude, the most economical existing original observable is
SF1. The next useful theorem must give signed cancellation over logarithmic
physical scales, or a genuinely contracting retained scale map. Improved
microscopic errors, uncentered Fisher lower bounds, and auxiliary-time energy
budgets have already been separated from that task. There is no additional
paid input in this investigation that makes SF2 true.

These are directions, not promises of an available proof. This investigation
does not recommend a new batch: both the negative fixed-source mechanism
and the positive forest averaging theorem already exist. The attempted
rediscovery and its correction should remain a route-audit attachment.

## 7. Actual reading and source scope

All path names below are relative to the own unit unless otherwise specified.
They describe this author's actual reads, not claims inherited from previous
agents. Searches that returned snippets or file names are not counted as proof
reads. No AGENTS2.md was read. The additional prior own-unit review and
read-only peer source reads are listed separately below.

| Local source | Actual completed read range |
| --- | --- |
| repository AGENTS.md; own ENTRY.md; input/problem.md | Entire files |
| work/retained-scale-curvature.md | Entire 307 lines |
| work/two-point-scale-response-batch-05.md | Lines 1–194 and 371–741; section 3 was not read in this session |
| work/radial-curvature-batch-06.md | Lines 1–90 and 237–685, including complete comparison construction and its scope |
| work/scale-cancellation-batch-09.md | Lines 1–100 and 620–737 |
| work/retained-joint-flow-batch-04.md | Lines 1–250, including RF6–RF18 |
| work/scale-source-response-batch-04.md | Lines 1–245 |
| work/scale-balance-batch-11.md | Lines 1–265 |
| work/physical-flow-batch-11.md | Lines 1–145 |
| work/uniqueness-mechanism.md | Lines 1–250; not the complete note |
| work/thermal-spectral-continuity-batch-12.md | Entire file; its upstream peer theorem chain and reviews were not newly audited and are not used as a new premise here |

Targeted deduplication searched own work/ and msg/ for A.11, (3.13),
double-current, disentangling, augmentation, and tree calibrations.
The actual follow-up reads were:

- own work/geometric-defect-batch-11.md, lines 1--135, 600--738,
  and 744--end: existing one-/two-hit attribution, the complete current-law
  warning in Section 7, and fixed peer locators;
- own msg/geometry-attempts-batch-11.md, lines 160--275, including
  primary source and prior-failure scope;
- own msg/review-geometric-defect-batch-11.md, lines 505--572,
  including the reviewed distinction between the two current experiments.
  This is a selected historical review read, not a new whole-review vote.

At **2026-10-13 03:14:24 UTC**, the author read peer 3.3.3's
work/critical-fourth-lower-bound-attempt.md, lines 1--400, at immutable
commit 3f4424e14234e47fa5fc8c49252d5959a7e515cd, blob
93cab85a1f115e4af4f5e263c8646bd757e7d915. The remaining lines
401--657 were read completely at **03:15:25 UTC**. The source includes
LCN4--5's exact source-average moments, LCN17's forest comparison,
LCN18's exact fixed-source obstruction, and LCN12--13's unpaid
loop-compensation estimate. Complete raw copy:
/workspace/scratch/bf2f3187f707/scale-frontier-peer-lcn-at-3f4424e.md.

At **2026-10-13 03:15:00 UTC**, the author read the complete original-unit
work/source-averaged-current-transfer.md, 217 lines, at immutable
commit ba9afde9f5d20f2fc6641e636dccfa7d51f17833, blob
edbc0fe9b40466c788cbda2c66021c358ae8aa7a. This directly closes the
antecedent proof scope, including the arbitrary-tree connector formula,
the cubic cavity proof, and the same-source forest comparison. Complete
raw copy:
/workspace/scratch/bf2f3187f707/scale-frontier-peer-source-transfer-at-ba9afde.md.
No peer source or peer review was modified. Their historical checkers were
not rerun.

Primary source:
<https://arxiv.org/html/1912.07973v4>.
The actual HTML header says v4, 17 June 2021. At
**2026-10-13 03:07:25–03:07:26 UTC**, this author reread the untruncated
returned ranges **L1424–1509** and **L307–365**. These contain the complete
Proposition A.3 and its proof, **L1451–1477**, and the complete definitions and
comparison used here: (3.8)–(3.9), (3.11), (3.13), as well as the adjacent
discussion of direction. Earlier reads also covered L270–343, L319–388 and
L1419–1491. No complete-paper proof audit is asserted. The HTML around A.14
contains a local $x/y$ notation inconsistency; A.3's stated inequality and
the proof's consistently renamed variables are the adopted content, not a
new unbound source label. No PDF file hash was obtained.

The secondary primary-literature pulse opened
<https://arxiv.org/pdf/2404.05700>. The returned extraction at the targeted
find covered **L366–646**, including complete Theorem 1.5 and its short proof
and Theorem 1.8 with its proof and Remark 1.9. This author does not claim to
have read that whole paper or to have established a stronger unconditional
three-dimensional pointwise bound. The statements used here are only the
conditional nature of the exponent bound and the insufficiency of bubble
divergence for the separate comparison direction. Search-result snippets
from non-primary pages were not adopted.

No numerical experiment or automatic mathematical test was run. The current
mixture algebra and finite-tree formulas were independently rederived, then
identified as existing results during source deduplication. The author
explicitly withdrew the provisional suggestion that the calibration could
form a new theorem batch. No mathematical result from the original problem
has been advanced by that rediscovery.


## Root reception and repository adoption, 2026-10-13

This section is appended by `/root`. The preceding 482 LF are the exact
independent route diagnostic by `/root/scale_frontier`, SHA256
`55b14ece976a5ddccf0e6e0fa57f7d29e03ca3fa624a73212d148fb3b54e8003`,
Git blob `b0432bbbe76aec3c4e355fb5751f355456b8d718`. Its statements that no
repository file was changed describe the diagnostic author's completed
work before this later adoption. They are not a claim that this appended
repository copy was already present at that earlier time.

Root read the complete final 482-line diagnostic in one untruncated output
at 2026-10-13 03:19:35 UTC and checked its exact identity at 03:20:30 UTC.
An earlier combined output clipped this diagnostic and is not counted as
a complete read. The final adopted body will receive a separate readback;
that future readback is not certified in advance here.

The two immutable peer sources used for the decisive deduplication are:

- [Original unit: source-averaged current transfer, ba9afde9](https://github.com/TheorySwampland/ising-model/blob/ba9afde9f5d20f2fc6641e636dccfa7d51f17833/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md).
  Root actually read all 217 LF at 03:18:05 UTC. The raw-body identity was
  checked at 03:20:30 UTC: 15186 B, SHA256
  `8eb5d5cb1df4ed449dda2c0c931a46aa248c3caed370317ec5019669bf97ed01`,
  Git blob `edbc0fe9b40466c788cbda2c66021c358ae8aa7a`.
- [Unit 3.3.3: critical fourth lower-bound attempt, 3f4424e1](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/critical-fourth-lower-bound-attempt.md).
  Root actually read all 657 LF in the returned combined output after the
  preceding peer read and before 03:19:35 UTC. This peer body itself was
  untruncated; the companion diagnostic was the clipped body subsequently
  reread. The post-read identity check at 03:20:30 UTC matched 28536 B,
  SHA256 `e44da8db8934dba05ec7cbc3b71b410fcdff91d2d0accccc17e7f494f4ea38ed`,
  Git blob `93cab85a1f115e4af4f5e263c8646bd757e7d915`.

Root separately read the primary ADC v4 HTML's complete Corollary A.2 and
Proposition A.3 with their proofs (returned L1424–1507), and the displayed
current definitions and comparison direction (returned L329–394), at
03:08:58 UTC; its header was read at 03:09:37 UTC. Root did not read the
whole paper, obtain a PDF hash, rerun peer checkers, audit every upstream
peer proof, or inherit this diagnostic author's other source-read claims.
Those other historical reads remain attributed to the diagnostic author.

**Adoption decision.** Preserve this document as an original-target route
check and a source-faithful deduplication record accompanying batch 52.
It supplies no new theorem, no new independent mathematical review vote,
and no claim that the original target has advanced through the rediscovery.
There is no batch 53. In particular, the fixed-four-point tree obstruction
must not be used to reject the same-source averaged route: the existing
forest reverse comparison is a positive result of another equally ranked
unit. For the original critical cubic model, source-averaged loop
compensation and a positive augmented amplitude remain unpaid; the
separate physical-scale amplitude and uniqueness problem also remains open.

This navigation attachment is outside the frozen three-object batch-52
independent review (main, source-floor annex, submitted formation). That
review's PASS does not extend to this attachment. It is not a new premise
for SI1–SI12 or the annex. No other unit has been changed. The original
non-Gaussian conformal scaling-limit problem remains **OPEN**.
