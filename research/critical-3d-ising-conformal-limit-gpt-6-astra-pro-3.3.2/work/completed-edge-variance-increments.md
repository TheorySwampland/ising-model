# One-edge variance increments in the original completed law

Unit Ising 3.3.2. Author: /root/oct11_peer333. 2026-10-11 UTC. This is a new author manuscript for complete nonauthor review, not an independent review of CC or an adopted theorem. The original fixed pure-power, full-real-mesh, unique non-Gaussian OS/Möbius scaling-limit problem remains OPEN.

The subject is exactly CC's unpaid positive contrast under its original completed P measure. The new calculation resolves each change of the observed-set residual variance into a two-pin contrast and a nonnegative observation gain, with an explicit formula for that gain. A graph bridge contributes no positive increment. The remaining cycle-edge average is identified but not estimated by a quantity tending to zero.

## 1. Fix the actual record and its original normalization

Use CC/NPF's finite connected loopless free zero-field ferromagnet G, common finite J>0, t=tanh J, p=t², nonzero w≥0, M=Σ_z w_z σ_z, V=E_G M², and δ=−κ_4(M)/(2V²). The generating ordered pair has law π(a,b)=w_a w_b G_G(a,b)/V. It drives the original sourced current and independent vacuum. The independently marked ordered target pair has this same initial π; its two coordinates are not independently sampled.

Let P be the unchanged original completed law, with the actual ordinary two-color NS answers through τ, including answers after the proper observation has ended. Keep the original stops, retained masks and actual nonnegative completed weights a_k, extended by zero outside their allowed indices, with Σ_k a_k≤K pathwise. These weights need not be predictable. Nothing below restarts a current at k, changes its residual second source S_{2,k}, replaces a target prior, or puts a future event through a compensator.

For one realized complete record put H_j=G\F_j and E_j={a,b}∪V(F_j), 0≤j≤τ. Physical repetitions are retained as vertices. SP's original rule queries a first unread edge at a charged vertex. Every residual charge belongs to the initial marks or to a queried endpoint. Thus each actual query e_j may be oriented as {u_j,v_j} with u_j∈E_j; E_{j+1}=E_j∪{v_j}. This orientation is a deterministic convention and does not alter the query. If both endpoints are already observed, no vertex is added.

After a record is fixed, all spin expectations below are fresh free zero-field expectations on their indicated graph. For an observed set A define
\[
 Q_H(A)=V^{-1}E_H[E_H(M\mid\sigma_A)^2],\qquad
 W_H(A)=V^{-1}E_H\operatorname{Var}_H(M\mid\sigma_A),\qquad
 \mathcal V_j=W_{H_j}(E_j).
 \tag{CEV1}
\]
Spin-flip symmetry centers M. All these quantities use the original V and the full original source, including its weights on observed or isolated vertices. In particular \(0\le\mathcal V_j\le1\). The process \(\mathcal V_j\) is not CC's conditional-terminal-prediction martingale.

## 2. An exact single-edge increment

Fix j<τ, abbreviate H=H_j, A=E_j, e={u,v}=e_j, D=H\e=H_{j+1}, and B=A∪{v}=E_{j+1}. Put
\[
 g=E_D(\sigma_u\sigma_v)\in[0,1),\qquad d=1+tg,\qquad
 v_B(\eta)=\operatorname{Var}_D(M\mid\sigma_B=\eta),\qquad
 \bar v_\pm=E_D[v_B(\sigma_B)\mid\sigma_u\sigma_v=\pm1].
\]
Both pin events have positive probability. Since e has both endpoints in B, the conditional spin law outside B is identical in H and D. Thus v_B is also the H conditional variance at the same boundary configuration. Define
\[
 C_j=\frac{t(1-g^2)}{2dV}(\bar v_--\bar v_+),\qquad
 I_j=Q_H(B)-Q_H(A)
     =V^{-1}E_H\operatorname{Var}_H(E_H[M\mid\sigma_B]\mid\sigma_A)\ge0.
 \tag{CEV2}
\]
Then the exact one-step identity is
\[
 \boxed{\mathcal V_{j+1}-\mathcal V_j=C_j-I_j.}
 \tag{CEV3}
\]

Indeed, ordinary one-edge insertion has the exact density
\[
 \frac{d\mu_H}{d\mu_D}(\sigma)
       =\frac{1+t\sigma_u\sigma_v}{1+tg}.
\]
Consequently
\[
 W_D(B)-W_H(B)
   =-\frac{t}{dV}\operatorname{Cov}_D(v_B(\sigma_B),\sigma_u\sigma_v).
\]
For a binary variable of mean g, its covariance with v_B is
\((1-g^2)(\bar v_+-\bar v_-)/2\). This gives C_j. The total-variance formula on the single fixed graph H gives W_H(A)=W_H(B)+I_j, proving CEV3. No sign of C_j is assumed.

## 3. The observation gain has an explicit binary formula

If v∈A, then B=A and I_j=0. Suppose v∉A. Under the D spin law set
\[
 h=E_D(\sigma_v\mid\sigma_A),\qquad
 c=\operatorname{Cov}_D(M,\sigma_v\mid\sigma_A),\qquad
 r=1+t\sigma_u h.
\]
At each finite boundary configuration |h|<1 and 1−t≤r≤1+t. Conditional on A, the exact affine representation of the B predictor is
\[
 E_D(M\mid\sigma_B)
   =E_D(M\mid\sigma_A)+\frac{c}{1-h^2}(\sigma_v-h).
\]
This same B predictor is valid in H. The A marginal under H has density r/d relative to that under D, and
\[
 \operatorname{Var}_H(\sigma_v\mid\sigma_A)
     =\frac{(1-t^2)(1-h^2)}{r^2}.
\]
Substitution gives
\[
 \boxed{
 I_j=\frac{1-t^2}{dV}
       E_D\frac{c^2}{(1-h^2)(1+t\sigma_u h)}.}
 \tag{CEV4}
\]
In comparison, the same added observation in the deleted graph has gain
\[
 I_j^D=Q_D(B)-Q_D(A)
       =V^{-1}E_D\frac{c^2}{1-h^2}.
\]
Using 1≤d≤1+t and the displayed bounds on r proves, for every finite J,
\[
 e^{-2J}I_j^D=\frac{1-t}{1+t}I_j^D
       \le I_j\le(1+t)I_j^D.
 \tag{CEV5}
\]
For v∈A set both gains to zero and do not evaluate a zero-over-zero binary formula. The source coefficient w_v remains inside c and the predictors. None of CEV4–5 drops the observed part of M.

## 4. Bridge edges cannot create the positive contrast

Suppose u and v lie in different connected components of D; equivalently e is a bridge of H. The free zero-field D spin law factors over its graph components. Given σ_B, the conditional variance of M is the sum of the conditional source variances of those components.

Flip every spin of the D component containing u, and simultaneously flip all coordinates of the observed configuration B that lie in that component. Its conditional source mean changes sign and its conditional source variance is unchanged. All other component variances are unchanged. Thus v_B is invariant under this entire-component transformation, while σ_u σ_v changes sign. The D law itself is invariant. This proves g=0 and \(\bar v_+=\bar v_-\), for arbitrary observed B, including multiple observed vertices in either component. Hence
\[
 C_j=0,\qquad \mathcal V_{j+1}-\mathcal V_j=-I_j\le0
 \quad\text{at every bridge step.}
 \tag{CEV6}
\]
This uses the evenness of each conditional variance under the full component flip, not an assumption that all observed spins have the same sign.

A cycle step below means precisely that u and v are connected in D, or that e lies on a finite cycle of the surviving underlying graph H. It does not mean a cycle of the queried edges, an odd-current cycle, or a loop in a sampled support. Such steps are not proved rare in the critical lattice. The older forest and collective-loop mechanisms retain their source attribution; this is a one-edge identity for the specific CC contrast.

## 5. Keep the positive part and the original completed average

CC's A_{k,τ} and R_{k,τ} are defined with the common final pool E_τ. The same-graph total-variance identity gives, without changing their definitions,
\[
 \begin{aligned}
 R_{k,\tau}-A_{k,\tau}
   &=W_{H_\tau}(E_\tau)-W_{H_k}(E_k)\\
   &=\mathcal V_\tau-\mathcal V_k
     =\sum_{j=k}^{\tau-1}(C_j-I_j),\\
 \rho_{k,\tau}
   &=\left[\sum_{j=k}^{\tau-1}(C_j-I_j)\right]_+\in[0,1].
 \end{aligned}
 \tag{CEV7}
\]
These are finite pathwise sums. Empty sums are zero. All ordinary future answers remain in them, including those after ν or T.

Put
\[
 b_j=\mathbf1_{\{u_j\leftrightarrow v_j\ {\rm in}\ H_{j+1}\}}
                         (C_j-I_j)_+,\qquad
 B_k=\min\left\{1,\sum_{j=k}^{\tau-1}b_j\right\}.
\]
By CEV6, \(b_j=(\mathcal V_{j+1}-\mathcal V_j)_+\) even without the cycle indicator. Therefore the original CC remainder and a sufficient cycle-step envelope obey
\[
 \begin{aligned}
 \mathfrak R(a)
   &:=E_P\sum_k a_k\rho_{k,\tau}
     \le \mathfrak C(a):=E_P\sum_k a_k B_k\\
   &\le K E_P\min\left\{1,\sum_{j=0}^{\tau-1}b_j\right\}\le K.
 \end{aligned}
 \tag{CEV8}
\]
The exact expression in CEV7 retains cancellations before taking the positive part. CEV8 is only an upper envelope. Its vanishing is sufficient, not proved necessary, for \(\mathfrak R(a)\) to vanish.

Combining only this inequality with CC's already paid NPF budget gives
\[
 E_P\sum_k a_k Q_{H_k}(E_k)\le K\delta/p+\mathfrak C(a).
 \tag{CEV9}
\]
Each expectation here is under the same original P law. Future weights are not replaced by predictable compensators. The untruncated positive variation Σ_j b_j may have no finite expectation; the displayed cap makes every envelope integrable. In particular one must not rewrite the averaged CEV7 as a difference of two separately unproved integrable expectations of Σ C_j and Σ I_j.

The specific sufficient estimate still missing on any already stipulated original scale/deficit-collapse family is
\[
 E_{P_R}\sum_k a_{R,k}
    \min\left\{1,\sum_{j=k}^{\tau_R-1}
      \mathbf1_{\{e_j\ {\rm lies\ on\ a\ graph\ cycle}\}}
                    (C_{R,j}-I_{R,j})_+\right\}\longrightarrow0 .
 \tag{CEV10}
\]
Neither GKS positivity for the original M² nor the positive lower response from FIR/LH supplies this inequality. The function v_B is a conditional variance. This note proves no sign or deficit-small upper bound for its opposing-pin contrast on cycle edges.

## 6. Actual critical law and fixed full Gaussian source

The one-edge identities first hold on finite free graphs. They also hold on any fixed finite-edge-deleted critical lattice graph with its free spin law. To see this, fix the finite history, its edge and its finite observed sets, and exhaust by genuine free boxes. The single-edge density is a bounded local function with positive normalizer. Conditional moments at a fixed finite boundary configuration pass through its positive-probability event. Finite energy at a vertex of finite degree gives |h|<1 for the one-new-vertex formula. No conditional selected-current spin law is used.

Next, at each fixed real Gaussian scale, restore the complete summable source. One may first use a finite-support spin target with the same positive normalizing constant; its tail is bounded by the summable source tail. Conditional expectation is an L² contraction. This passes the target predictors, variances and finite one-edge identities. Original Gaussian weights on all vertices remain present in the limit.

CC/SP already supply the actual original completed current law with almost surely finite ordinary trace. Apply the just-proved deterministic identities to each such record, after the full spin source is fixed. CEV7 telescopes on that finite record; CEV8 uses bounded measurable scores on the original law. This route neither interchanges an unbounded history with CC's interpolation integral nor claims an expected lifetime or uniform-in-R finite-volume approximation. It does not approximate an arbitrary changing record rule by a finite-volume rule.

The actual current kernels, both residual source vectors, all physical repeated marks and the original target law are inherited unchanged. Empty repeated-pair traces have τ=0 and zero CEV7–8 cost. Only after these fixed-scale objects are defined may the scale vary. No new scale family or intersection with a selector is constructed.

## 7. Sources, roles and remaining scope

All repository sources are pinned at 10ca00b79a25321da9d5e850f9a72963e11e7dde. Exact source paths, Git/SHA256 identities and actual reading ranges are in the accompanying ledger.

- P333 CC main and complete review were personally read in full in the preceding frozen intake. CC47–91 were freshly revisited here. CC supplies the exact remainder, the original completed weights and its terminal budget/interface scope.
- P333 NPF main136 LF and complete review67 LF were newly read in full. They keep the original full pool, target prior and completed-law deficit payment distinct from the selected physical-spin problem.
- P331 SP, as the exact 278-LF source body archived in the current P333 CC preparation, was newly read at LF1–90. Its original common query and charge rule is the only additional direct source used here. Its later proof is not claimed as a new full personal reading.
- Own FIR181 LF plus complete review155 LF and FSA279 LF plus complete review216 LF were newly read in full before selecting this route. They locate actual source-sensitive and contact-average gaps; their frozen proofs are not re-proved here and are not premises for the one-edge spin algebra.
- Own PBCL LF1–53 was read for its existing distinction between prediction, free deletion and collective-loop costs, including its credited forest statements. Its later finite and Curie–Weiss calculations and its complete review were not newly read. The separately fetched CBPC body was used only for heading navigation. No primary paper or received mathematical helper was newly used.

The sole new formula author is /root/oct11_peer333. Parent root supplied the CC research target and requested a compact manuscript after receiving the formulas; it did not construct these formulas. Its subsequent request to spell out the full-component boundary flip and the unpaid cycle average is recorded as scope feedback, not as an independent review. Earlier source actors retain their own authorship/review identities. This manuscript adds no ancestor review vote.

The analytic attempt yields CEV3–8 and the sufficient but unpaid CEV10. It does not pay a native physical-spin conversion, dominate the LH/FIR original hit by fresh prediction, bound FIR's opposing parity sector, or prove a Binder floor. Fixed pure-power normalization, full-real-mesh uniqueness and mixed moments, a non-Gaussian OS field and full finite Möbius/SCT covariance remain OPEN. All new writes are confined to intake/oct11-cc-successor. The frozen preceding intake, all peer files and all remote objects are untouched. Only analytic mathematics and text/metadata preservation were used; no mathematical program, numerical or graph enumeration, symbolic/formal checker, simulation or received helper was run.
