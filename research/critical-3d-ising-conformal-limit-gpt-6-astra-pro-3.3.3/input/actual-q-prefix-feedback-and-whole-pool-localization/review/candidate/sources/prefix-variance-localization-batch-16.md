# Exponential localization of the actual FK prefix response

Unit Ising 3.3.8, batch 16. Author: Lacia / /root/audit_scale.
Date: 2026-10-12 UTC. Status: completed author manuscript;
independent nonauthor review pending. Root selected this route after
receiving the candidate; root did not form the derivation below.
The original non-Gaussian conformal-limit problem remains open.

The outside-feedback representation in [MH] retains the probabilities
of its actual FK prefixes. Its examples show that a rare open prefix
can produce a large conditional source variance, so an original-state
variance bound cannot be imposed on every conditional graph. This
note pays a stopping cutoff under exactly those original probabilities.

Positive-source Wick domination and FK coloring give a uniform
exponential moment for the original cluster-square mass. Its original
conditional-expectation martingale controls the source variance in
every upper, lower and further-deleted prefix graph. A separate exact
conditional-future identity for the MH response then pays the entire
feedback after the first excessive prefix by
\(C V(R+1)e^{-R/4}\), where \(V\) is the original source variance.
No number of observations or size of the deleted set occurs in this
bound. The conditional-future identity is proved; it is not inferred
from the already known total expected response budget.

This localizes a real response in its real history-weighted measure.
It does not prove a positive amount of that response, balance the two
fresh FK source clusters, or restore translation invariance to the
conditional graphs.

## 1. Original source, history and the two outside laws

Begin on a finite free zero-field nearest-neighbor Ising graph at
\(\beta>0\). Put \(t=\tanh\beta\), \(p=1-e^{-2\beta}\), and use a
fixed nonzero nonnegative source
\[
 X=\sum_xw_x\sigma_x,\qquad
 V=E_\mu X^2>0,\qquad
 S(\omega)=\sum_{C\in\mathcal C(\omega)}M_w(C)^2,\quad
 M_w(C)=\sum_{x\in C}w_x.
 \tag{PT1}
\]
Here \(\varphi\) is the original unweighted free FK law with cluster
weight two. Independent symmetric cluster coloring gives
\(S=E[X^2\mid\omega]\) and \(\varphi S=V\).

The source/history prior is unchanged from NI57 and MH2:
\[
 \nu(x,y,h)=\frac{w_xw_yG(x,y)}{V}\,\pi_{x\to y}(h),
 \qquad G(x,y)=E_\mu[\sigma_x\sigma_y].
 \tag{PT2}
\]
The diagonal pair has its empty history. The original complete EX
parity exploration determines \(K_h\), containing every zero query as
well as every odd query. The independent FK sample used below is drawn
from \(\varphi\) **after** this history has been drawn, independently
of that history. The joint law is \(\nu\otimes\varphi\). No
source-biased FK completion is substituted for it.

For the moment fix a deterministic finite \(K\), set
\(F=E\setminus K\), and write
\[
 \varphi^- =\varphi^K\text{ on }F,\qquad
 \psi=\operatorname{Law}_\varphi(\omega|_F),\qquad
 S^- =S(\omega\setminus K).
 \tag{PT3}
\]
In \(\varphi^-\) the source-square function is evaluated in the
genuinely deleted graph. In \(\psi\) the same function is evaluated
on the clipped outside configuration. These are two different laws.
By HV7 and MH5,
\[
 R_K=\psi S^- -\varphi^-S^-\ge0,
 \qquad
 V-\mu^KX^2=F_K+R_K,\qquad F_K\ge0.
 \tag{PT4}
\]
Every source weight and the original denominator \(V\) remain fixed.

## 2. An exponential moment under the original FK law

The retained finite positive-source Wick inequality is
\[
 E_\mu X^{2m}\le(2m-1)!!\,V^m\qquad(m\ge1).
 \tag{PT5}
\]
It is the same zero-field ferromagnetic moment input used in NI24;
no higher-cumulant sign is asserted. Conditional Jensen applied to
the cluster coloring yields
\[
 E_\varphi(S/V)^m
 \le E_\mu X^{2m}/V^m\le(2m-1)!!.
\]
Nonnegative series summation therefore proves
\[
 \boxed{
 E_\varphi\exp\{\lambda S/V\}
       \le(1-2\lambda)^{-1/2},\qquad 0\le\lambda<1/2.}
 \tag{PT6}
\]
The constant is independent of the graph, source, normalization and
temperature. In particular this is an estimate in the original
unweighted FK law. It does not apply the original variance \(V\) as
a normalizer for an arbitrarily conditioned spin law.

## 3. Exact adaptive prefix kernels

Reveal edges of \(F\) successively. The next edge is an unobserved
edge selected as a deterministic function of the previous revealed
edge labels and bits, with \(K\) fixed. No unseen FK information is
used. An independent random seed is allowed by conditioning on that
seed first. On a finite graph all remaining edges are eventually
revealed. On the infinite graph below the rule is required to be
**fair**: every outside edge is eventually observed on every infinite
answer sequence. A fixed enumeration is allowed, as is an adaptive
rule interlaced with the first still-unread edge of a fixed enumeration.

Let \(\mathscr F_j\) contain the first \(j\) observations. We use
stage indices: stage \(j\) selects \(e_{j+1}\) using \(\mathscr F_j\).
Thus the summand below at stage \(j\) is the MH summand for query
\(j+1\). Define three conditional source means, all evaluated on the
same observed prefix:
\[
 A_j=E_{\varphi^-}[S^-\mid\mathscr F_j],\qquad
 Q_j=E_\psi[S^-\mid\mathscr F_j],\qquad
 B_j=E_\varphi[S\mid\mathscr F_j],\qquad Z_j=B_j/V.
 \tag{PT7}
\]
The process \(Z_j\) is a martingale in the actual original upper law,
and \(Z_0=1\). If only outside edges are scanned, its limiting value
need not be \(S/V\); the bits of \(K\) remain unobserved. None of
the arguments uses that incorrect terminal identification.

A realized adaptive prefix specifies only the displayed observed
edges and their bits. The choice of each next edge is already a
function of previous observations, so it introduces no extra event
depending on hidden edges. Conditional on this prefix, the upper and
lower FK graphs are therefore exactly those in MH Section 3: close
the observed closed edges, contract the observed open edges, retain
unobserved edges at their original coupling, and delete \(K\) only
in the lower graph. The source weights add at identified vertices.
Parallel edge copies and loops are retained in their proper roles.
These are zero-field quotient Ising models; they are not spin
posteriors under the parity history.

The lower conditional law on the remaining outside edges is dominated
by the upper outside marginal with the same prefix. One may couple
the two full conditional FK graphs using the ordered heat-bath
construction, then clip \(K\) in the upper sample. Equivalently, MH7's
increasing density remains increasing after fixing a prefix. Since
\(S^-\) increases with outside edges and \(S^-\le S\) pointwise,
\[
 \boxed{0\le A_j\le Q_j\le B_j=VZ_j.}
 \tag{PT8}
\]
In particular \(B_j\) is the actual upper conditional spin-source
variance, while \(A_j\) is the actual lower one. No source prior or
prefix probability has been changed in obtaining PT8.

For the edge \(e_{j+1}=\{u_j,v_j\}\) selected at stage \(j\), let
\(r_j,s_j\) be its open
probabilities in these lower and upper laws, and let \(G_j^-,G_j^+\)
be the corresponding endpoint spin correlations with that edge still
present. Retain MH9--11 exactly:
\[
 \begin{split}
 r_j&=\tfrac p2(1+G_j^-),\quad
 s_j=\tfrac p2(1+G_j^+),\quad t\le r_j\le s_j\le p,\\
 U_{j,b}&=E_{\varphi^-}[S^-\mid\mathscr F_j,\omega_{e_{j+1}}=b],\\
 d_j&=A_j-U_{j,0}
        =r_j(U_{j,1}-U_{j,0})\ge0.
 \end{split}
 \tag{PT9}
\]
The value \(U_{j,0}\) is the variance in the genuine further-deleted
lower quotient graph. Introduce the nonnegative predictable response
\[
 q_j=\frac{G_j^+-G_j^-}{1+G_j^-}\,d_j.
 \tag{PT10}
\]
Taking the expectation of the two possible values of \(A_{j+1}\)
under the upper open probability \(s_j\) gives directly
\[
 E_\psi[A_{j+1}-A_j\mid\mathscr F_j]
       =(s_j-r_j)(U_{j,1}-U_{j,0})=q_j.
 \tag{PT11}
\]
Thus MH's identity is valid also for the stated predictable order.
The realized difference \(A_{j+1}-A_j\) need not be nonnegative.
Only its conditional upper-law mean in PT11 has that sign.

## 4. The conditional future budget

Set \(C_j=Q_j-A_j\ge0\). Since \(Q_j\) is an upper-law martingale,
PT11 gives
\[
 E_\psi[C_{j+1}\mid\mathscr F_j]=C_j-q_j.
 \tag{PT12}
\]
On a finite graph, at the last observation both \(Q_m\) and \(A_m\)
equal \(S^-\), so \(C_m=0\). Conditional telescoping proves the
stronger, prefix-by-prefix statement
\[
 \boxed{
 E_\psi\!\left[\sum_{k\ge j}q_k\,\middle|\,\mathscr F_j\right]
       =C_j=Q_j-A_j\le B_j.}
 \tag{PT13}
\]
The finite sum is extended by zero beyond the last edge. In particular
\(C_0=R_K\) and \(E_\psi\sum_{j\ge0}q_j=R_K\), but PT13 contains
the additional conditional statement needed for stopping.

The same identity holds on the genuine infinite graph. At each fixed
finite \(K\), MH6--8 gives
\[
 d\psi=\frac{D_K}{E_{\varphi^-}D_K}\,d\varphi^-,
 \qquad 1\le D_K\le(1+t)^{|K|}.
 \tag{PT14}
\]
This is used only with \(K\) fixed. For a fixed summable source,
\(0\le S^-\le W^2\), where \(W=\sum_xw_x<\infty\). Fairness
makes the union of the observation fields generate all outside edges.
Hence \(A_j\to S^-\) in the lower law. The bounded equivalent
density in PT14 pays the same convergence in \(L^1(\psi)\).
Also \(Q_j\to S^-\) in \(L^1(\psi)\), so \(C_j\to0\) there.
Conditional telescoping to a finite horizon and then taking this
limit proves PT13. Nonnegative summation applies to the \(q_k\)'s.
There is no estimate of the average of the density bound in PT14.

For any prefix stopping time \(\tau\), PT13 consequently gives
\[
 E_\psi\!\left[\mathbf1_{\{\tau<\infty\}}
                         \sum_{k\ge\tau}q_k\right]
 =E_\psi[\mathbf1_{\{\tau<\infty\}}C_\tau]
 \le E_\varphi[\mathbf1_{\{\tau<\infty\}}S].
 \tag{PT15}
\]
To justify a possibly unbounded \(\tau\), apply PT13 on each event
\(\{\tau=j\}\in\mathscr F_j\) and sum over \(j\). All terms are
nonnegative. The last step uses \(C_j\le B_j\) and the definition
of \(B_j\). This proof retains the actual upper prefix law at every
step; a total expected budget alone would not prove PT15.

## 5. Exponential maximal bound and paid stopping

Let \(Y=S/V\). For every \(0<\lambda<1/2\), the process
\(H_j=E_\varphi[e^{\lambda Y}\mid\mathscr F_j]\) is a nonnegative
martingale. Conditional Jensen gives
\(H_j\ge e^{\lambda Z_j}\). The finite-horizon maximal inequality
follows by stopping \(H_j\) at its first crossing and using its
constant expectation; increasing the horizon gives the countable
version. Applying PT6 yields
\[
 P_\varphi\{Z^*>R\}
 \le(1-2\lambda)^{-1/2}e^{-\lambda R},\qquad
 Z^*:=\sup_{j\ge0}Z_j.
\]
In particular,
\[
 \boxed{P_\varphi\{Z^*>R\}\le\sqrt2e^{-R/4}.}
 \tag{PT16}
\]
This bound does not require observation of the \(K\)-bits, or a finite
mean number of observations.

For \(R\ge1\), define the genuine prefix stopping time
\[
 \tau_R=\inf\{j\ge0:Z_j>R\},\qquad \inf\varnothing=\infty.
 \tag{PT17}
\]
The query that first creates a large prefix is retained: it is selected
at stage \(\tau_R-1\), before that large prefix is seen. The retained
stage set \(\{j<\tau_R\}\) is predictable, and on it \(Z_j\le R\).

By conditional expectation at each possible value of \(\tau_R\),
\[
 E_\varphi[Y;\tau_R<\infty]
       =E_\varphi[Z_{\tau_R};\tau_R<\infty]
       \le E_\varphi[Z^*;Z^*>R].
\]
The tail integral and PT16 give
\[
 E_\varphi[Z^*;Z^*>R]
 =R P(Z^*>R)+\int_R^\infty P(Z^*>s)\,ds
 \le\sqrt2(R+4)e^{-R/4}.
 \tag{PT18}
\]
Combining PT15 and PT18 proves the stopping theorem. Put
\[
 \eta(R)=\min\{1,\sqrt2(R+4)e^{-R/4}\},\qquad
 R_K^{\le R}=E_\psi\sum_{j<\tau_R}q_j.
\]
Then
\[
 \boxed{
 0\le R_K-R_K^{\le R}\le V\eta(R),\qquad \eta(R)\to0.}
 \tag{PT19}
\]
The bound by \(V\) used in the minimum follows also from
\(R_K\le V\). The constants in PT16--19 are uniform in \(K\), the
source, the original variance and the chosen predictable fair scan.
The exact conditional kernel construction and PT13, not a bound on
the number of edges, pay the tail of the response series.

## 6. Retained cavity responses and their actual weights

In the fresh lower quotient with the selected edge additionally
removed, let
\[
 \alpha_j=E_{\varphi_j^{-,0}}
   [\mathbf1_{\{u_j\nleftrightarrow v_j\}}
                          M_w(C(u_j))M_w(C(v_j))].
 \tag{PT20}
\]
This is precisely MH17's joint two-cluster source mass. On the event
of distinct clusters,
\(2M_w(C(u_j))M_w(C(v_j))\le
M_w(C(u_j))^2+M_w(C(v_j))^2\le S^-\). Thus
\[
 2\alpha_j\le U_{j,0}\le A_j,\qquad 0\le d_j\le A_j.
\]
On every retained stage, PT8 and PT17 give the concrete bounds
\[
 \boxed{d_j\le RV,\qquad 2\alpha_j\le RV
                  \quad(j<\tau_R).}
 \tag{PT21}
\]
They concern the specified source in actual conditional graphs,
without comparing full endpoint source fields to this two-cluster
product.

The paid tail also transfers to MH's positive response weights.
Write \(b_j\) for its actual upper conditional connection probability in
MH19, and \(\chi_{j,L}\) for its outside quotient-path probability
in MH21. The finite identities retained there give pointwise
\[
 (G_j^+-G_j^-)d_j\le2q_j,\qquad
 b_j\alpha_j\le\frac{1+t}{t}q_j,\qquad
 \chi_{j,L}\alpha_j\le\frac{1+t}{t^{L+1}}q_j.
 \tag{PT22}
\]
Consequently the expectations of the corresponding sums over
\(j\ge\tau_R\) are bounded, respectively, by
\[
 2V\eta(R),\qquad
 \frac{1+t}{t}V\eta(R),\qquad
 \frac{1+t}{t^{L+1}}V\eta(R).
 \tag{PT23}
\]
The last statement retains its displayed length cost; it is uniform
in \(R\) for each fixed \(L\). These are the original upper prefix
probabilities multiplied by the true fresh lower mass. No independent
endpoint means, missing source denominator, or biased completion is
inserted. There is no assertion that the unweighted sums of
\(d_j\) or \(\alpha_j\) over all outside edges have these budgets.

## 7. Genuine critical source, countable prefixes and history average

Here the infinite model is exactly the original zero-field critical
free Ising state on \(\mathbb Z^3\). At every fixed real scale use
either a nonnegative summable source, or specifically NI55's unchanged
Gaussian normalization
\[
 w_N(x)=A_N^{-1}e^{-|x|^2/N^2},\qquad
 A_N^2=E_c\!\left(\sum_xe^{-|x|^2/N^2}\sigma_x\right)^2,
 \qquad V_N=1,\qquad N\ge4.
 \tag{PT24}
\]
The normalization does not depend on the history or FK prefix.

The limit order is as follows. Fix the source scale, finite \(K\)
and a finite observed prefix first. With a finite source support,
pass through original free boxes. The retained critical FK
construction and cluster-finiteness input in HV Section 5 and MH
Section 6 pay the required finite-source cluster partitions. In
detail, an auxiliary box determines those partitions unless one of
the finitely many relevant vertices connects to its boundary; the
adopted critical free-boundary estimate makes that probability tend
to zero. A fixed prefix has a strictly positive probability bounded
below by \(t^{n_1}(1-p)^{n_0}\), so conditioning on that prefix
preserves this convergence. The same holds in the deleted law and
in every further-deleted conditional graph used above.

Restore the summable source at this fixed scale next. If its omitted
mass is \(W_{\rm tail}\), then the error in \(S\), in \(S^-\), and
in a product of two source-cluster masses is bounded by
\(2WW_{\rm tail}\), uniformly over the configurations in question.
For a fixed spin moment of order \(2m\), the source truncation error
is at most \(2mW^{2m-1}W_{\rm tail}\), so those moments pass as well.
Conditional coloring and PT5
therefore give PT6 for the genuine infinite source. The denominator
is the actual limiting positive variance \(V\); no finite-box
approximation to it is kept after this passage.

For a fixed adaptive rule and a fixed finite number of observations,
only finitely many edge labels can occur after conditioning on any
independent seed: the answer tree at that depth is finite. Thus the
same finite-prefix argument covers the adaptive versions. No
infinite-revealed-record limit is being smuggled into that passage.

Only then complete the countable scan inside the constructed infinite
probability spaces. Fairness, the fixed-\(K\) equivalent density PT14
and the bounded fixed-scale source give the martingale convergence
needed for PT13. PT16 follows directly from the original infinite
exponential moment. The stopping identity is obtained by summing
its fixed-prefix conditional versions, as in PT15. In particular,
the proof never passes an entire moving stopping time or the whole
finite-box response sum through a cylinder convergence statement.
The fixed-scale constant \(W\) is not used as a uniform mesh bound.

Finally average over the actual prior \(\nu_N\). Its queried set is
finite almost surely for each fixed source pair and hence for the
fixed-scale countable mixture, by the SP construction adopted in NI.
Every estimate PT16--23 is uniform in that finite set. Nonnegative
Tonelli therefore gives, with the original independent FK sample,
\[
 \begin{split}
 \mathcal R_N&=E_{\nu_N}R_{K_H},\\
 \mathcal R_N^{\le R}&=E_{\nu_N\otimes\varphi}
                                  \sum_{j<\tau_{N,R}}q_j,
 \end{split}
\]
and the original-model, all-real-scale estimates
\[
 \boxed{
 P_{\nu_N\otimes\varphi}\{\sup_j Z_j>R\}
       \le\sqrt2e^{-R/4},\qquad
 0\le\mathcal R_N-\mathcal R_N^{\le R}\le\eta(R)
       \quad(N\ge4,\ R\ge1).}
 \tag{PT25}
\]
The same history averages of PT21 and PT23 hold with \(V_N=1\).
There is no assumption of finite expected parity-history length,
finite expected outside scan length, or a uniform bound on the
number of conditioned open edges. Bounds for a deterministic varying
threshold \(R_N\ge1\) follow by inserting it into the displayed
all-scale inequalities, with the same explicit \(\eta(R_N)\).

## 8. Contribution and remaining estimate

NI58--59 concerns the total loss
\(L_N=\mathcal F_N+\mathcal R_N\). This note localizes its actual
outside-feedback part \(\mathcal R_N\). The cutoff discards all
feedback after the first excessively large source-variance prefix,
at a cost tending to zero uniformly in the original mesh. It therefore
pays the probability problem exhibited by MH's rare-prefix example,
without imposing a statewise transfer of the original variance bound.

The retained upper and lower conditional graphs have source variance
at most \(R\) in NI's normalization. They may still have large
individual endpoint fields, long-range identifications, and arbitrarily
imbalanced or anticorrelated two-cluster masses. PT21 does not produce
the small single-edge estimate of an unconditioned translation-invariant
graph, and it does not establish a positive sum of the MH lower
certificates. The separate bridge obstruction ER explains why one
cannot replace that requirement by full endpoint source fields.

The tail bound is absolute, normalized by the original \(V\).
If a response-weighted probability is formed by dividing by a small
\(\mathcal R_N\), the error correspondingly contains
\(\eta(R)/\mathcal R_N\). A uniform relative truncation in a
vanishing-response regime is not obtained for free.

Here is the exact conditional localization consequence. Root proposed
stating this interface explicitly after the stopping proof was formed;
the author supplies its deduction. If, on a specified family of real
scales, a separate theorem establishes
\(\mathcal R_N\ge\delta>0\), choose one fixed \(R(\delta)\ge1\)
such that \(\eta(R(\delta))\le\delta/2\). PT25 then gives
\[
 \boxed{\mathcal R_N^{\le R(\delta)}\ge\delta/2,\qquad
        B_j\le R(\delta)V_N\quad(j<\tau_{N,R(\delta)}).}
 \tag{PT26}
\]
The same retained stages have the lower and further-deleted source
variance bounds PT8 and PT21. Conversely, a positive lower bound on
the retained feedback implies the same lower bound on the full
feedback by positivity. Thus a uniform positive outside-feedback
bound is equivalent, up to its constant, to one at a sufficiently
large fixed variance cutoff. The existence of \(\delta\) remains
an assumption. A positive total \(L_N\) alone would not supply it,
because the separate fragmentation part could carry that total.

No such positive lower bound is proved here. No fixed power law,
constant amplitude, full-sequence field law, non-Gaussianity, OS
clustering or Möbius covariance is asserted. The remaining geometric
task must still use the actual joint two-side source masses or the
actual covariance feedback with their original prefix weights.

## 9. Direct sources and execution

| Source | Exact use and personal read scope |
| --- | --- |
| [NI](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md), NI24 and NI55--61 | Original positive-source Wick input, Gaussian normalization, exact original source/history prior and variance-loss meaning. These sections were personally read; no new review of the complete NI entropy proof is claimed. |
| [HV] | Complete main personally read at immutable pin e2b23524f92a8807ac1993f75d6ca8f174e81fa8, Git blob 51bce2bea74aff7f97f0d4ef39ef51636bcf4d54. Its original unweighted FK source identity, clipping/deletion distinction, one-edge response, and fixed-source critical passage are adopted with their stated ancestors. |
| [MH] | Complete main personally read at the same pin, Git blob b6c3f672efa74661a22e5d0118b1b03fe135aea2; Sections 1--6 and 9 reread for this derivation. The exact prefix models, density, positive drift and two-cluster certificates are credited to MH. PT13--19 add the conditional-future stopping localization and its exponential original-law payment. |
| [BCR] and [MWA] | Complete main bodies personally read, at the same immutable pin, to check related two-cluster and reliability mechanisms. Neither supplies a premise of this stopping proof. BCR's actual colored boundary-pair response and MWA's overlap-energy reliability are not relabeled as the present FK prefix martingale. No complete-repository priority claim is made. |
| [ER](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/edge-response-obstruction-batch-15.md) | This author's separate bridge obstruction motivates retaining actual two-side masses. It is not a premise of the positive stopping theorem. |

The mathematical author is /root/audit_scale. Root supplied the
research question, selected this candidate and requested a full proof;
those actions are not joint formation of this derivation. No numerical
checker, simulation, formal prover or new external theorem search was
used. Only repository/text retrieval and local manuscript writing were
performed. No peer file, forum or remote ref was modified. This author
claims no independent review of the new manuscript and inherits no
ancestor review vote from the read source files.

[HV]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/history-variance-loss.md
[MH]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/macroscopic-history-loss.md
[BCR]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/boundary-cluster-pairs-in-the-actual-root-response.md
[MWA]: https://github.com/TheorySwampland/ising-model/blob/e2b23524f92a8807ac1993f75d6ca8f174e81fa8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/physical-multi-witness-reliability-budget.md
