# After142: complete forming report on the capacity substitution

This is a jointly formed next-route result, with0independentvotes and no formal theorem adoption. The root actually whole-read the following complete report at2026-10-13 09:55:25 UTC. The helper's phrase 'pending GBN142' records its formation-time boundary; GBN142 was separately adopted and published at172796f5396c38748fcbc905a9de1b6077fad68b. No GBN premise is needed here.

```json
{
  "at": "2026-10-13 09:55:25 UTC",
  "role": "Joint formation by remote_after133_delta androot,0independentvotes",
  "actualWholeReportRead": true,
  "rootCheck": "Capacity order and two-point minimum, literal all10cut charge aggregation, fixed-beta monotone Gaussian limit/reflection, strict four-cycle GKS comparison, completed-denominator sign, and explicit supportlowerbound β²/(2χ)e^-22β recomputed. The latter follows from eventweight β²/2*(z_D/z_H)^2 and z_H/z_D<=exp(11β) afteraddingthe11incidentedges.",
  "status": "Complete forming record accepted as such; no independent proof adoption or new formal theorem",
  "scope": "Universal ambient-capacity substitution fails; no bounded-s critical-window or annealed counterexample."
}
```

## Bounded result: ambient OC capacity cannot replace induced-\(S\) capacity in the DPB numerator

**The attractive direct implication fails, even for the literal original full cut, the unchanged Gaussian source, and a finite hole having positive probability under the original \(Q\).** This identifies a specific missing comparison; it does not refute a lower bound restricted to a separately established favorable event in the critical window.

I derived the capacity-direction obstruction and the selected-port example. Root supplied the stronger full-cut formulation below, which I checked algebraically and analytically. **This is joint formation, with zero independent review votes.** I did not adopt the pending GBN142 manuscript.

### 1. The comparison goes in the wrong direction

Aggregate the actual port source on the physical vertices of \(S\):

\[
h_S(p)=\sum_{i:p_i=p}q_iF_D(a_i;w_R1_D).
\]

The exact DPB numerator quantity is

\[
P_S=h_S^{\mathsf T}G_Sh_S.
\]

Define the nonnegative-charge capacity using the **induced** covariance:

\[
\operatorname{cap}_{G_S}(S)
=\sup_{a\ge0,\ a\ne0}
\frac{(\sum_{p\in S}a_p)^2}{a^{\mathsf T}G_Sa}.
\]

Its definition gives the valid inequality

\[
P_S\ge
\frac{\bigl(\sum_ph_S(p)\bigr)^2}
     {\operatorname{cap}_{G_S}(S)}.
\tag{1}
\]

OC14 instead uses the ambient homogeneous covariance \(G\). GKS gives \(G_S(p,p')\le G(p,p')\), so for nonnegative charges,

\[
\operatorname{cap}_{G_S}(S)\ge\operatorname{cap}_{G}(S).
\tag{2}
\]

Consequently, substituting OC’s ambient capacity into the denominator of (1) **increases the proposed lower bound without justification**. Moreover, OC’s favorable-event results supply lower bounds on ambient capacity, whereas (1) would benefit from an upper bound on induced capacity and separate control of its actual charge \(h_S\).

### 2. A literal full-cut violation

Fix any \(0<\beta<\beta_c\), and write

\[
\tau=\tanh\beta,\qquad
g=G_\beta(0,e_1),\qquad
S=\{0,e_1\},\qquad D=\mathbb Z^3\setminus S.
\]

The induced graph \(S\) is one edge, hence

\[
G_S(0,e_1)=\tau.
\]

The ambient correlation is strictly larger. A four-cycle containing that edge has adjacent correlation

\[
\frac{\tau+\tau^3}{1+\tau^4}>\tau,
\]

and GKS embeds this lower bound into the full lattice. Thus \(g>\tau\).

Use **all ten actual cut edges**, with their original transmission \(\tau\). Define their two aggregated charges:

\[
h_p(R)=
\tau\sum_{\substack{a\sim p\\a\in D}}
F_D(a;w_R1_D),
\qquad p\in\{0,e_1\}.
\]

Each sum has five terms. The true DPB expression is exactly

\[
P_S(R)=h_0(R)^2+h_1(R)^2+2\tau h_0(R)h_1(R).
\tag{3}
\]

For this two-point set, minimizing the ambient energy over probability charges gives

\[
\operatorname{cap}_{G}(S)=\frac{2}{1+g}.
\]

Therefore the difference between the true numerator and the proposed ambient-capacity lower bound is

\[
\begin{aligned}
P_S(R)
-\frac{(h_0(R)+h_1(R))^2}
       {\operatorname{cap}_{G}(S)}
={}&
\frac{1-g}{2}\bigl(h_0(R)-h_1(R)\bigr)^2\\
&-2(g-\tau)h_0(R)h_1(R).
\end{aligned}
\tag{4}
\]

At this **fixed subcritical \(\beta\)**, \(w_R(z)\uparrow1\) as real \(R\to\infty\). Since \(G_D(a,z)\le G_\beta(a,z)\) and \(\chi(\beta)<\infty\), monotone convergence gives

\[
F_D(a;w_R1_D)\longrightarrow
\sum_{z\in D}G_D(a,z)<\infty.
\]

Reflection \(x\mapsto e_1-x\) preserves \(D\) and swaps the endpoint neighbor lists. Hence

\[
h_0(R),h_1(R)\longrightarrow h_*>0.
\]

The right side of (4) consequently tends to

\[
-2(g-\tau)h_*^2<0.
\]

For every sufficiently large finite \(R\),

\[
\boxed{\;
P_S(R)<
\frac{(h_0(R)+h_1(R))^2}
     {\operatorname{cap}_{G}(S)}.
\;}
\tag{5}
\]

All potentials here are true-\(D\) potentials. No transmission selection, source truncation, endpoint reweighting, or ambient-potential substitution occurred. Dividing (5) by the actual positive \(C_R(1+2L_S)\) preserves the strict failure. Retaining the correct completed cost therefore does not repair this invalid numerator comparison.

### 3. This hole belongs to the support of the original \(Q\)

The \(y=0\) term of the original endpoint mixture has weight \(1/\chi\), and its two currents are vacuum currents.

In finite boxes containing \(S\) and its neighbors, prescribe count two on the internal edge in the first current, count zero there in the second, and zero on all ten cut edges in both currents. Leave the exterior vacuum currents unrestricted. This event gives exactly the root component \(S\).

There are eleven edges incident to \(S\), including its internal edge. The elementary finite partition-function comparison gives a uniform lower bound

\[
P^{\varnothing,\varnothing}(\text{prescribed event})
\ge \frac{\beta^2}{2}e^{-22\beta}>0.
\]

The accepted fixed-endpoint complete-component passage therefore yields

\[
Q(\mathcal C=S)\ge
\frac{\beta^2}{2\chi}e^{-22\beta}>0.
\]

This establishes support, **not** a scale-uniform critical-window mass estimate.

### 4. What this resolves—and what remains available

This calculation rules out a direct promotion of OC’s ambient-capacity windows to the lower bound (1) with ambient capacity substituted for induced capacity. It leaves open methods that establish favorable geometry and true-complement transport **jointly under the same original \(Q\)**.

The order of limits matters: the violation above fixes \(\beta<\beta_c\) and then increases \(R\). It does not assert failure of every specially restricted bounded-\(s\) critical-window estimate. It is a counterexample to the proposed intermediate inequality, not to the original Ising scaling-limit problem.

### Actual source scope

I reused my complete reading of [DPB133 at `1049c7d0`](https://github.com/TheorySwampland/ising-model/blob/1049c7d0f4e9177eb7998c5dcdaa3dac9216c6e3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-defect-and-boundary-potential-response.md), blob `1d3db48d713b9cbd7d89d598a394e9e390e3a3fd`. For [OC at `b8cbfc36`](https://github.com/TheorySwampland/ising-model/blob/b8cbfc36d31b0a551570f10b459fee0027ed3ecc/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/original-current-energy-capacity-and-hitting-windows.md), blob `c4cbc0c1d3b02cab35718207508a6427d76f2d9a`, I freshly read lines **95–205 and 270–335**, in addition to my earlier **241–280** reading. These include the occupation/capacity definitions, fixed-parameter passage, and reported capacity windows. I claim no fresh full OC or ancestor audit.

No mathematical program, numerical check, enumeration, CAS, repository write, or publication action was used. **The bounded task ends here; the original target remains OPEN.**
