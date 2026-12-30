# Full independent review of the outside FK history response

**Unit:** Ising 3.3.10.  
**Batch:** 15, 2026-10-12 UTC.  
**Reviewer:** /root/gram_response.  
**Author reviewed:** /root/variance_loss.  
**Verdict:** PASS for MH1--MH34 and the complete frozen manuscript,
with the scope and unpaid conclusions stated below.
No mathematical or textual correction was requested.

## 0. Exact reviewed object and independence

The reviewed main is
macroscopic-history-loss.md,
at the author's mathematical freeze:

| Identity | Value |
|---|---|
| Git blob | 1a9826ab4e4e3b6176db88bfb4d6853696000e15 |
| Bytes / LF / CR | 36,990 / 876 / 0 |
| SHA256 | 1d7991b20cb543b5c60fc9b87f65d490e873ef8d22e06cb7efa646f60fda1294 |
| Fixed remote baseline | 130f3e61688ddd472afa8d188106836ecd306800 |
| Fixed owned tree | 693ed8d0d70b38c687e1b3cd7775e3e4810446ca |

The reviewer read all 876 lines continuously in ranges
1--300, 301--600, and 601--end, including all prose, examples,
source records, and failure statements. No display clipped.
The supplied scratch freeze at
/workspace/scratch/85835e247d5d/batch15-macroscopic-history-loss-freeze.md
was checked byte-for-byte against that main.

The complete 188-line
[handoff](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/macroscopic-history-loss.md) was also read.
Its Git blob is c17a72a17ed1b348d3d422ebae57bdda9a80c5dd,
7,673 bytes, 188 LF, 0 CR, SHA256
f02f8cf359c94e634167a1aa1597a80a6689897de7ce3eac17b9bf6bde69a542.
The handoff accurately states the main's scope; it was not used
as a substitute for the proof.

This reviewer authored the separate CS branch. Its entire
mathematical manuscript was frozen at
059c585c7561ab3977224f53bf2d05675a130135
before first opening MH. The MH author likewise froze MH before
opening CS. Neither branch supplied the other's derivation.
The reviewer has not read the root's new GG derivation.
The earlier independent HV review is explicitly reused below
at its unchanged identity; that is one previous review,
not a second new vote on HV.

Only this review file is written for the present assignment.
The author main, handoff, navigation, other units, and publication
state are not changed.

## 1. What passes, and what remains open

The new positive prefix identity is valid for the original
outside marginal of a fresh independent FK sample. Its exact
coefficient is
\[
 \frac{G_j^+-G_j^-}{1+G_j^-}.
\]
The denominator is essential. The corresponding product sum
without that denominator and the response have uniform two-sided comparison
constants, even though the individual conditional source
variances can be much larger than the original source variance.

The short-path and two-fresh-sample source-mass lower bounds
also pass. They preserve the actual upper prefix probabilities
and the lower further-deleted conditional law. Their positive
macroscopic lower limit is not established.

The infinite-state extension fixes the physical mesh first.
It pays the cluster-observable limits using the already audited
critical finite-cluster result, proves the countable positive
series inside the infinite state, and only then averages over
complete actual histories. It does not need a mean query count
or a mesh-uniform completion tail.

The review does not certify a nonzero fourth deficit in the
scaling limit. It certifies no exponent, pure-power normalization,
whole-field limit, non-Gaussian limiting law, scalar OS/clustering
package, stress/Ward matching, trace identity, or SCT covariance.
The full original problem remains open.

## 2. Original sampling laws and the completion bias: MH1--MH5

At fixed finite graph, \(t=\tanh\beta\) and
\(p=2t/(1+t)\). Independent signs on FK clusters give
\[
 E_\epsilon X^2=\sum_C M(C)^2=S,\qquad
 V_X=\varphi S.
\]
All vertices, including newly isolated ones, must be retained
when edges are deleted. The manuscript does this.

For the ordered pair/history law,
\[
 \sum_{x,y,h}w_xw_yG(x,y)\pi_{x\to y}(h)=V_X.
\]
The complete pair law is proper; diagonal pairs have one empty
history. Thus the stated denominator gives a probability law.

For \(x\ne y\), the terminal parity cylinder has weight
\[
 t^{L_h}\frac{Z_\varnothing^{\rm HT}(E\setminus K_h)}
                      {Z_{\{x,y\}}^{\rm HT}(E)}.
\]
Using the spin high-temperature partition identity turns this
into MH3, including the factor \((\cosh\beta)^{|K_h|}\).
A zero query deletes its edge from the residual partition
function. There is no independent Bernoulli-zero factor.
The rooted rule and its stopping convention are the actual
SP/HC conventions, including coincident endpoints.

For deterministic \(K\), clipping preserves all outside bits.
Therefore its law is the marginal \(\psi\), while fresh deletion
gives \(\varphi^-\). The finite ordered FK comparison proves
\(\psi\) stochastically dominates \(\varphi^-\).
The quantity \(S\) increases upon merging clusters because the
increment is \(2M(C)M(D)\ge0\). Hence
\[
 R_K=\psi S-\varphi^-S\ge0,\qquad
 F_K=\varphi[S(\omega)-S(\omega|_{E\setminus K})]\ge0.
\]
Adding the two terms gives the exact loss in MH5.
The fresh original FK configuration is independent of the
source history; only the deterministic set used to clip it
depends on that history.

The distinct completion experiment has upper density
\(S/V_X\), not one. Its exact calculation is
\[
 E_{\rm comp}S(\omega^+)=\frac{\varphi S^2}{V_X},\qquad
 E_{\rm comp}S(\omega^-)=V_X-\Lambda.
\]
Subtracting proves
\[
 E_{\rm comp}[S(\omega^+)-S(\omega^-)]
 =\Lambda+\frac{\operatorname{Var}_\varphi S}{V_X}.
\]
Thus the negative variance correction retained after MH5 has
the correct sign and normalization. No completion marginal is
used in the new outside-prefix calculation.

## 3. Outside density: MH6--MH8

Fix an outside cluster partition. Conditional uniform signs
\(\epsilon_C\) give
\[
 E_\epsilon\prod_{uv\in K}(1+t\epsilon_{C(u)}\epsilon_{C(v)})
 =\sum_{A\subset K}t^{|A|}
      1_{\{\text{every outside cluster sees an even number
                     of endpoints of }A\}}.
\]
This proves the parity formula for \(D_K\). A loop in the
outside quotient contributes two endpoints to the same class
and has no parity obstruction.

For a choice \(\zeta\subset K\), the probability that uniform
outside signs satisfy all its edge equalities is exactly
\(2^{k(\omega\cup\zeta)-k(\omega)}\).
Summing the corresponding FK edge weights gives
\[
 E_\epsilon\prod_{uv\in K}
   [(1-p)+p1_{\{\epsilon_{C(u)}=\epsilon_{C(v)}\}}]
  =(1+t)^{-|K|}D_K.
\]
The factor independent of \(\omega\) cancels on normalization.
This independently reconstructs the density in MH7 and its
covariance formula for \(R_K\).

The empty subset contributes one, and the full positive sum
is bounded by \(\sum_{A\subset K}t^{|A|}\).
Merging outside clusters preserves every already-even cluster
partition. Thus \(D_K\) is increasing and
\[
 1\le D_K\le(1+t)^{|K|}.
\]
Together with the finite FK association proof from HV, this
also establishes \(R_K\ge0\) directly.
The exponential bound is used later only for fixed \(K\)
absolute continuity; it is not integrated over histories.

## 4. Actual conditional graphs: MH9--MH11

The upper conditional law given an outside prefix is
the original FK law given that prefix: restricting first
to the outside marginal does not change any such conditional.
The lower law is the actual deleted FK law given the same
prefix.

Conditioning an FK edge open identifies its endpoints;
conditioning it closed removes that edge. Contracting all
open-prefix components, deleting the observed closed edges,
and leaving every unobserved edge copy at \(\beta\)
therefore gives exactly the asserted quotient models.
The lower model additionally removes \(K\).
Aggregating source weights on each contracted vertex preserves
the random variable \(X\) under cluster coloring.

Parallel copies retain their separate edge parameters.
A loop has Bernoulli parameter \(p\), contributes a constant
to the spin energy, and cannot change \(S\).
Closed FK observations do not impose opposite spin signs.
Accordingly every finite bit prefix has positive probability,
including prefixes in which a closed edge has already wired
endpoints.

For the current edge, the Edwards--Sokal conditional opening
rule gives
\[
 r_j=\frac p2(1+G_j^-),\qquad
 s_j=\frac p2(1+G_j^+).
\]
These correlations concern the edge-present quotient laws.
Inserting that one edge into a graph with endpoint
correlation \(g_0\ge0\) gives
\[
 G_j^-=\frac{g_0+t}{1+tg_0}\ge t.
\]
The original and deleted quotient laws have the same prefix
wiring. The ordered finite heat-bath comparison yields
\[
 t\le G_j^-\le G_j^+\le1,\qquad
 t\le r_j\le s_j\le p<1.
\]
This is an actual-law comparison, not a claim about arbitrary
conditioned spin insertions.

Writing \(U_1,U_0\) for the lower conditional values after
observing the current FK bit, one has
\[
 V_j^-=r_jU_1+(1-r_j)U_0,\qquad
 d_j=V_j^--U_0=r_j(U_1-U_0).
\]
The open condition orders both the edge and the remaining
conditional law above the closed condition, so \(U_1\ge U_0\).
If the edge is already a loop, \(U_1=U_0\) and both displayed
correlation differences vanish. All exceptional cases in MH11
are consequently consistent.

## 5. Doob/Bayes coefficient and uniform budget: MH12--MH16

Under the lower law, let \(M_j=E_-[S\mid\mathscr F_j]\).
At a fixed prefix its next value is \(U_1\) or \(U_0\).
Under the upper prefix law the conditional expectation is
instead \(s_jU_1+(1-s_j)U_0\). Therefore
\[
 E_\psi[M_j-M_{j-1}\mid\xi]
 =(s_j-r_j)(U_1-U_0)
 =\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j.
\]
This proves MH12 with the exact retained denominator.
The realized increment can have either sign.
Only its conditional mean under \(\psi\) is nonnegative.

Telescoping the finite martingale gives MH13 because
\(M_m=S\) and \(M_0=\varphi^-S\).
All expectations retain the actual upper prefix probability.
There is no reassignment of the prefix to its lower law.

For an independent check of Bayes normalization, put
\(D_{j-1}=r_j\ell_1+(1-r_j)\ell_0\).
The density formula gives
\[
 s_j=\frac{r_j\ell_1}{D_{j-1}},\qquad
 s_j-r_j=\frac{r_j(1-r_j)(\ell_1-\ell_0)}{D_{j-1}},
 \qquad
 \frac{d\psi_{\rm prefix}}{d\varphi^-_{\rm prefix}}
   =\frac{D_{j-1}}{\varphi^-D_K}.
\]
The conditional covariance of the two martingale increments
is \(r_j(1-r_j)(U_1-U_0)(\ell_1-\ell_0)\).
Orthogonality of different times under the lower law and
the last density identity recover MH13 exactly.
No upper-law orthogonality was assumed.

Since \(1+G_j^-\in[1+t,2]\), termwise comparison yields
\[
 \frac12Q_K^{\rm out}\le R_K
     \le\frac1{1+t}Q_K^{\rm out}.
\]
Pointwise clipping gives \(\psi S\le\varphi S=V_X\), so
\(R_K\le V_X\) and \(Q_K^{\rm out}\le2V_X\).
Positivity yields all stated partial-sum bounds.
The constants are independent of order, \(K\), and source
weights. The individual terms and \(Q_K^{\rm out}\) may
depend on the order.

An empty-prefix first term is precisely MH16.
Choosing a different first edge gives a different filtration.
Adding these different first-term inequalities is not valid,
and the manuscript correctly prohibits it.

The phrase “no \(|K|\) loss” is thus justified exactly as a
coefficient comparison and response budget. It is not a
statewise bound on \(d_j\), a lower response amplitude, or
a uniform estimate on the probabilities of prefixes.

## 6. Two fresh conditional samples and a short path: MH17--MH21

In the lower prefix graph with the current edge absent, the
one-edge spin tilt gives
\[
 d_j=\frac{t}{1+tg_{j,0}}
  \left(\mu_0[X^2\sigma_u\sigma_v]-\mu_0X^2g_{j,0}\right).
\]
Independent cluster coloring splits the first expectation as
\[
 \mu_0[X^2\sigma_u\sigma_v]
   =E_0[S C_j]+2E_0[(1-C_j)M(C(u))M(C(v))].
\]
This independently reconstructs MH18 from HV15.
The covariance of the two increasing observables \(S,C_j\)
is nonnegative on the quotient as well, by the finite
association proof allowing arbitrary fixed partitions.
Thus
\[
 d_j\ge\frac{2t}{1+t}\alpha_j.
\]
A loop gives \(C_j=1\), zero covariance, and \(\alpha_j=0\).

In the upper prefix graph, full connection minus clipped
connection is the indicator defining \(b_j\).
The clipped outside law dominates the fresh deleted law,
with exactly the same prefix wiring. Therefore
\[
 G_j^+-G_j^-
 =b_j+\left(\varphi_{j,\xi}^+
       [1_{\{u_j\leftrightarrow v_j\text{ after clipping }K\}}]
           -G_j^-\right)\ge b_j.
\]
Here the clipped and fresh lower connection laws both retain
\(e_j\); the mass \(\alpha_j\) still uses the further-deleted
law with \(e_j\) absent.
Combining this with the denominator lower estimate \(1/2\)
and the restoration bound proves
\[
 R_K\ge\frac{t}{1+t}\sum_jE_\psi[b_j\alpha_j].
\]
The product is realizable by two independent fresh samples
conditional on the common prefix. No source-completion
coupling or \(S/V_X\) tilt is hidden in it.

For the short-path event, condition on all outside edges
under the actual upper marginal. In the finite quotient of
their clusters, choose a deterministic shortest simple
\(K\)-path when one of length at most \(L\) exists.
Its distinct edge copies can be exposed successively.
Every conditional FK open probability is at least \(t\);
hence all its edges open with probability at least \(t^L\).

The outside classes are required to be distinct. Opening
the chosen path then connects them, while clipping all \(K\)
leaves them distinct. This proves \(b_j\ge t^L\chi_{j,L}\).
In particular the event \(\mathscr B_{j,L}\) is evaluated on
the full outside configuration, including the current edge
bit. Its upper probability already pays any necessary
closed current-edge observation. No additional such
probability was silently omitted.

The denominator constants give precisely MH20--MH21.
Only the selected path length incurs \(t^L\);
nothing prescribes every edge of the queried history.

## 7. Infinite-state passage: MH22--MH23 and Section 6

This is an extension to the original critical free NN law,
not to arbitrary infinite wired states.
The existing HC10--HC12 argument constructs its free FK law
and uses zero critical magnetization to prove that all
clusters are finite. No decay rate enters.

Fix \(a>0\), finite \(K\), finite prefix, and finite source
truncation first. The open/closed heat-bath bounds imply
\[
 P(\xi)\ge t^{n_1}(1-p)^{n_0}>0
\]
in both conditional graph families and uniformly in large
outer free boxes. Conditioning on \(K\) closed also has
positive probability. Cylinder convergence can therefore be
divided by these fixed denominators. It gives the stated
identity between fresh deletion and the all-closed conditional.

The nonlocal cluster observables require an additional step.
For finitely many source vertices and relevant endpoints,
all required partitions are determined inside an auxiliary
box unless at least one of those vertices hits its boundary.
The actual finite-volume HC10 comparison bounds this by
a finite sum of plus-boundary magnetizations.
It tends to zero by HC11, uniformly in larger outer
free boxes. Deletion can only decrease the unconditioned
boundary-hit event. Conditioning on the fixed prefix divides
by its fixed positive probability and preserves convergence.

This pays, in particular, the outside partition in \(D_K\),
the two cluster-mass observables, the connection/clipping
difference, and the quotient-path event. The argument
does not pass a nonlocal connection event through weak
convergence without this error control.

For the full source at this mesh, \(W=\sum_xw_x<\infty\).
If omitted mass is \(W_{\rm tail}\), then configurationwise
\[
 |S-S_{\rm trunc}|\le2WW_{\rm tail}.
\]
For either product of two distinguished cluster masses the
same bound holds, since each mass and its tail are bounded
by the corresponding total masses. The estimates are
uniform over the fixed conditional configurations.
They pay removal of the source truncation without any
mesh-uniform assumption on \(W\).

Passing the density identity first against cylinder functions,
then using the monotone-class theorem, identifies all of
\(\psi\). At this fixed \(K\), the density is bounded above
by a finite constant. This is the sole role of the potentially
exponential bound from MH8.

Finally enumerate all outside edges in the infinite state.
The lower martingale \(M_n\) converges to \(S\) in
\(L^1(\varphi^-)\), because the prefix sigma-fields generate
the whole outside edge sigma-field and \(S\) is bounded.
The fixed-\(K\) density bound transfers convergence to
\(L^1(\psi)\). Telescoping the finite prefixes and taking
this limit proves the full countable positive series.

The resulting partial sums are nonnegative and increasing,
so monotone summation gives the full response and all budgets.
This construction does not exchange the entire finite-box
edge sum with the box limit. Its constants are not asserted
uniform in prefix length, history, or mesh.

HC17 and HC19 then supply a countable proper terminal
history law with \(K_H\) finite almost surely. At fixed mesh,
the pair sum is bounded by \(W^2\), with normalizer \(V_X\).
Apply the fixed-\(K_h\) infinite identities for each terminal
history and use Tonelli on their positive terms.
No estimate of \(E_\nu|K_H|\) is needed.
No fixed-source tail has been promoted to a moving-source
or moving-mesh tail.

## 8. History averages, fourth deficit, and normalized mass: MH24--MH28

The previous positive sums are bounded by constants times
the same unconditioned \(V_X\), for every deterministic
history. Their \(\nu\)-averages are therefore finite and
satisfy MH25. The outside FK sample remains independent
of \(H\) before its prefix is revealed.

The use of SP in MH26 needs only the sign of its remainder.
For distinct source labels, SP9 writes the difference
between the Wick deficit and unrestricted deletion loss
as a sum of
\[
 G_{1j}E_{\pi_{1j}}[1_{A_j^c}G_{kl}^{K_H}]\ge0.
\]
For coincident labels, the appropriate Wick term cancels
the four-spin expectation, and its deletion term is zero:
either the history is empty or the residual correlation
is diagonal. The other two deletion terms are bounded
by their Wick products. This is SP11 and preserves the
same nonnegative remainder for every labelled tuple.

Summing absolutely at fixed mesh gives, without M0,
\[
 3V_X^2-\mu X^4
     =3V_X\Lambda+\mathcal E,\qquad \mathcal E\ge0.
\]
Division by \(3V_X^2\) proves the first inequality of MH26.
The factor three and the source denominator are correct.
M0 would bound the remainder from above, but is not needed
for this one-sided statement.

The event in MH27 is taken in the fresh lower
current-edge-deleted conditional law. On that event,
the two masses multiply to at least \(s^2V_X\), giving
\(\alpha_j\ge s^2V_X\theta_{j,s}\).
Substitution into the short-path bound yields MH28.
Its object \(\mathcal T_{L,s}\) is a nonnegative sum of
products of two conditional probabilities, not itself a
single event probability. The displayed finite upper
budget follows from \(\mathcal R\le V_X\).

Every quantity claimed invariant in MH26 and MH28 is
unchanged by \(w\mapsto cw\), \(c>0\):
the source/history probability is unchanged, each variance
and mass product scales by \(c^2\), and the mass threshold
scales by \(c\). This does not select a normalization.
A positive limiting mass certificate remains an additional
unproved input, as does the requisite moment convergence
for a statement about a limiting non-Gaussian field.

## 9. Independent exact calibrations: MH29--MH33

For the plaquette, the deleted graph is a three-edge tree,
whose FK bits are independent Bernoulli-\(t\).
With sources on the middle edge,
\[
 S=2+2I_{xy},\qquad
 E_-D_K=1+t^4,\qquad
 E_\psi I_{xy}=\frac{t+t^4}{1+t^4}.
\]
The cycle two-point function is
\((t+t^3)/(1+t^4)\).
Subtracting these expressions gives
\[
 R_K=\frac{2t^4(1-t)}{1+t^4},\qquad
 F_K=\frac{2t^3(1-t)}{1+t^4}.
\]
Thus \(R_K=tF_K\) and the total loss in MH29 is correct.
After observing \(xy\), \(S\) is measurable, so all later
Doob increments vanish. The first term has \(d_1=2t\)
and exactly exhausts the response. This checks the
denominator \(1+G_j^-\) by a separate finite computation.

For the conditioning example, the perimeter of a
\(2\) by \(N-2\) integer rectangle is indeed a NN
\(2N\)-cycle for \(N\ge4\); no NN chord is introduced.
Deleting opposite edges leaves two paths of \(N\) vertices.

The two possible high-temperature paths give
\[
 G(r)=\frac{t^r+t^{2N-r}}{1+t^{2N}}.
\]
Summing over \(r=0,\ldots,2N-1\) with weights \(N^{-1/2}\)
reproduces
\[
 V_X=2\frac{(1+t)(1-t^{2N})}{(1-t)(1+t^{2N})}.
\]
For the unconditioned path, the two geometric endpoint
sums are each \((1-t^N)/[\sqrt N(1-t)]\).
The cross covariance lost on deleting the middle edge is
twice their product times \(t\), exactly MH31.

Opening both internal paths aggregates each source weight
to \(\sqrt N\). The lower graph has one active edge,
the upper has two parallel copies. Hence
\[
 G_j^-=t,\quad G_j^+=\tanh(2\beta)=\frac{2t}{1+t^2},
 \quad d_j=2tN.
\]
The MH12 term is \(2t^2(1-t)N/(1+t^2)\), as claimed.

In the lower path law the specified prefix has probability
\(t^{2N-2}\). Given it, the remaining middle edge is still
Bernoulli-\(t\), so \(E_-[D_K\mid\xi]=1+t^2\);
unconditionally \(E_-D_K=1+t^{2N}\).
Bayes therefore gives exactly
\[
 \psi(\xi)=\frac{t^{2N-2}(1+t^2)}{1+t^{2N}},
\]
and its response contribution is
\(2Nt^{2N}(1-t)/(1+t^{2N})\to0\).

This proves the stated conditional-state obstruction,
including its rare-event weight. It does not contradict
the unconditional budget, provide a fixed Schwartz
source family, assign positive \(\nu\)-mass to these
prefixes, or refute the original three-dimensional
critical scaling-limit problem.

## 10. Actual M0 scope and remaining failed transfers: MH34

The same-mesh convolution estimate follows from original
translation invariance and positive two-point functions.
For \(N=\lfloor1/a\rfloor\), the two translated lattice-box
sums have covariance bounded by the one-bump M0 constant.
Each displacement within \(N\) of their relative center
has multiplicity at least \((N+1)^3\ge a^{-3}\).
Consequently
\[
 \sup_r |b_a|\sum_x f(ax)G(r,x)
       \le\mathfrak M q_a\mathcal W(f)
\]
on precisely the original mesh set.

On every unconditioned graph with only downward changes,
pair monotonicity bounds its two-point functions by this
original \(G\). The actual covariance response for deleting
one edge has two nonnegative legs, bounded by the product
of these convolutions. Integration over its coupling dose
\(\beta_c\) therefore gives
\[
 0\le\mu^KX^2-\mu^{K\cup\{e\}}X^2
       \le2\beta_c\mathfrak M^2q_a^2\mathcal W(f)^2.
\]
This is DS9 with upward dose zero and is exactly MH34.
The first-term coefficient in MH16 lies in \([0,1]\),
so its stated comparison with MH34 is also valid.

Open-prefix identifications are outside this downward
coupling class. The manuscript does not reuse translation
invariance of the original law on such quotient states.
The cycle computation gives an actual example of why a
statewise transfer of the original variance estimate fails.

The signs and density of \(R_K\) do not by themselves
compare it with \(F_K\) by a uniform constant.
The screened augmented-current statement supplies only
an upper direction for the proposed replacement.
No unproved reverse estimate, planar mixing comparison,
or new macroscopic amplitude enters MH1--MH34.

## 11. Exact dependency identities and actual reading scope

The three required unit inputs and supplied guide were
fully read at the fixed baseline before the separate CS
author work. They were not reread merely to create a
second reading claim. Their exact identities are:

| Required input | Git blob | Actual full coverage |
|---|---|---|
| ENTRY.md | 8633b7b257526c0bf5c3981cff29df5024cd8a23 | All 472 LF, ranges 1--240 and 241--472 |
| input/problem.md | 30a1064c0386821a8a3653fa52eb0e8791b92a76 | All 18 LF |
| input/README.md | 900acd4fa53f3bb5ce4c5524a1c43387a612e159 | All 23 LF |
| batch15-remote-repository-guide.md | 0f0b092d419aeb62b1cccce22a8c66929b38e05a | All 30 LF in the supplied scratch guide |

The operative owned sources were verified at their stated
identities. The following scopes distinguish fresh review
reading from reuse of a previous complete audit.

| Source | Exact Git blob | Actual review coverage and use |
|---|---|---|
| HV main | 51bce2bea74aff7f97f0d4ef39ef51636bcf4d54 | Fresh LF65--465 continuously; all outside-law comparison, one-edge restoration and completion-bias proofs used here. The complete mathematical freeze was independently reviewed by this same reviewer in batch 14. |
| HV review | 2fcc1b947198bea8b30471a98b8c763f1a782139 | Unchanged 430-LF previous full review, authored and completely read back in batch 14; reviewed mathematical freeze 99b0029106be4eb5947901f1f1bb2f0f85c8b51f. Identity reused, not counted as another new HV review. |
| SP | eb56daf5ed8006712e83bbf71421c4c724e27535 | Fresh LF1--515 continuously. Includes full rooted kernel and infinite passage, distinct and coincident remainder signs, original source sum and SP21. Only the sign, not the M0 remainder upper estimate, is needed for MH26. |
| HC | de235532c1b5d48235e7fd14d65fe9a983cb76ff | Fresh LF55--425 continuously. Includes FK/parity counting, fixed-partition comparison, all of HC10--HC12 and HC14--HC19, hence the actual critical finite-cluster and full zero-query terminal-law inputs. |
| DS | 385dd89ce08b8d9b6d0e52e757bdeb5e6dc7e353 | Fresh LF1--195; complete operative downward comparison and response estimate through DS9. No new full-field coupling theorem is imported. |
| WM | e1ae97ef5265ca174a2da040232b3f767c233050 | Fresh LF1--185 continuously, including all of the translated-box and same-mesh convolution proof WM2--WM8. No Ward amplitude is imported. |
| EX | 47926f3cab0b801b346a5d53af03e1f469566a99 | Identity checked. No new complete EX reread claimed; the needed terminal cylinder was independently reconstructed from the freshly read SP3/SP5 and HC19, using the complete earlier HV audit as the unchanged dependency record. |

The metadata checks give respectively HV main 32,281 B /733 LF,
HV review 18,407 B /430 LF, SP 29,306 B /677 LF,
HC 25,771 B /602 LF, DS 26,842 B /656 LF,
WM 26,121 B /706 LF, and EX 27,957 B /670 LF; all have 0 CR.
Partial source reads are not called complete manuscript reads.

The previously audited critical analytic input remains
zero critical magnetization for the original zero-field
unit NN model, as stated and applied in HC10--HC12.
The corresponding primary source is
[Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3](https://arxiv.org/html/1311.1937v3),
Corollaries 1.4--1.5 and the criterion/proof identified in HC.
This review rechecks HC's actual finite-cluster passage and
its application to fixed conditioned prefixes. It does not
claim a new full read of the external critical paper,
or import a critical decay rate.

## 12. Narrow primary-source screening audit

The reviewer directly opened the two primary author PDFs
listed in MH's source ledger, only to check that the claimed
failed transfer had the stated direction and dimensional scope.

[Aizenman--Duminil-Copin, Marginal triviality](https://www.ihes.fr/~duminil/publi/20194dising.pdf),
dated 2020-06-18: the title/abstract and the complete displayed
current formulas (2.7)--(2.14) with neighboring context were
read directly. Formula (2.13) increases the intersection
probability after the two separate vacuum augmentations;
(2.14) consequently bounds the absolute four-point Ursell
function from above. A lower bound on that larger
intersection alone does not give the proposed lower deficit.
Neither the appendix proof nor the full 56-page paper was
read for this review, and its four-dimensional scaling
theorem is not imported.

[Duminil-Copin--Manolescu, Planar random-cluster model: scaling relations](https://www.ihes.fr/~duminil/publi/2020scalingrelations.pdf),
dated 2020-11-30: the title/abstract and the introduction's
edge-influence/pivotality discussion around (1.11)--(1.18)
were read directly. Its stated mixing comparison concerns
planar crossing observables. The manuscript correctly records
this as a screen, not a theorem about its three-dimensional
cluster-source observable. The full proof and the full
85-page paper were not read or adopted.

These limited primary checks support the source ledger's
failure boundaries. They add no new premise to MH1--MH34.
No peer-unit theorem was read or adopted for this review.

## 13. Review outcome and continuation boundary

All finite algebra, conditional sampling, Bayes denominators,
restoration coefficients, two-sample products, short-path
probabilities, infinite limits, source/history normalizers,
and both finite examples have been independently reconstructed
above. The complete prose and handoff agree with these scopes.

No correction request was necessary. In particular this review
does not quietly repair any formula in the author's freeze.
No simulation, numerical enumeration, old checker, or repeated
finite-size test was run. Metadata hashes were used only to
identify the reviewed bytes and the unchanged dependencies.

During reviewer readback, one clarification patch failed because
its expected sentence began in the middle of a physical line.
The tool rejected it without applying any hunk; the unchanged
contexts were checked before the exact retry. The resulting
clarifications name the off-diagonal pair convention and the
edge-present connection laws explicitly and avoid calling
the prefix-weighted product budget an unweighted sum.
These are changes to this review only, not requests against MH.

The result available for continuation is the exact positive
outside-prefix response and its genuine conditional mass
certificates. The outstanding question is a positive
macroscopic lower estimate for the same original-law
weighted quantities. The finite budget alone supplies no
such estimate. The overall Ising 3.3.10 target remains open.
