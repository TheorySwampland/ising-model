# A mixed-envelope plane bubble and the weak-channel boundary of NCS

Unit Ising 3.3.3. Author: new_unit_intake. Status: author candidate, awaiting complete nonauthor review. Root supplied the research question and source navigation and received progress announcements; no proof step below was supplied by root. The previously frozen NCS/PTA/GP/MQ packets are unchanged. This note concerns NCS's stand-alone numerator theorem and the original WA binary channel, not the PTA/NCS combined posterior theorem.

The new application uses the already published peer335 IB mechanism of taking the pointwise minimum of the infrared and SQ envelopes before summing. For the original complete Gaussian planes, this improves the squared Hilbert–Schmidt budget of NCS. A separate exact source inequality identifies a genuine limitation: throughout NCS's determinant convergence domain, the WA linear signal is at most a constant times R^{-1} on the original SQ. This is a method-domain obstruction, not a counterexample to WA0 or an upper bound on all posterior information.

## 1. Original objects and inherited finite theorem

Use exactly the actual three-dimensional nearest-neighbor zero-field critical free state, the original SQ list and full Gaussian source
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 V_R=EX_R^2,\quad F_R(x)=EX_R\sigma_x,\quad
 \lambda_R=F_R(0).
 \tag{PB1}
\]
The accepted QT/PC inputs, with no additional scale selection, are
\[
 cR^{3/2}\le\lambda_R\le CR^2,\quad
 V_R\asymp R^3\lambda_R,\quad
 F_R\le\lambda_R,\quad
 \Lambda_R\asymp\lambda_R/R.
 \tag{PB2}
\]
Here Λ is the actual complete-Gaussian plane covariance norm. Define
\[
 L_R=\lambda_R/R^{3/2},\qquad
 \ell_R=\log(2+L_R),\qquad
 \mathfrak b_R=R\ell_R/L_R^2.
 \tag{PB3}
\]
Thus c≤L_R≤C√R. These are parameters of the actual state; no power-law behavior of L_R is assumed.

For a finite ordered plane list with arbitrary integer heights, including repeats, and nonnegative strengths α_j, retain the physical precisions
\[
 \rho_{j,u}=\alpha_j\zeta_R(u)/\Lambda_R,\quad
 \zeta_R(u)=e^{-|u|_2^2/(2R^2)},\quad S_2=\sum_j\alpha_j^2.
\]
PAI identifies the original quotient's unconditional reliability e_i=b(ρ_i)²≤ρ_i². If max_j α_j/Λ_R≤1/√2, put t_i=atanh e_i, so
\[
 t_{j,u}\le2\alpha_j^2\Lambda_R^{-2}\zeta_R(u)^2.
 \tag{PB4}
\]
All physical copies and their independent original noises are retained.

For the original source insertions h=d or m−1, NCS defines the complete positive coefficient numerator
\[
 N_h(e)=\sum_{S\text{ finite}}e_S\,[E(hq_S)]^2.
\]
For finite observers its proved theorem, with T=D_{√t}G D_{√t}, r=||T||, H=TrT² and a=Σ_i t_iF_i²/V, is
\[
 N_d\le\frac a{1-r^2}\exp\frac H{2(1-r^2)},\qquad
 N_{m-1}\le\frac {ar}{4(1-r^2)}\exp\frac H{2(1-r^2)}
 \quad(r<1).
 \tag{PB5}
\]
NCS also already proves, uniformly in the ordered heights and finite compression,
\[
 r,a\le C S_2R/\lambda_R
       =C\,\frac{S_2}{\sqrt R\,L_R}.
 \tag{PB6}
\]
These are inherited results. Merely retaining L_R in the earlier H≤CS_2²/L_R² would give an immediate NCS parameter corollary; that is not claimed as the new step here.

## 2. A complete-Gaussian two-dimensional bubble

The actual infrared envelope and QT's SQ envelope give
\[
 G(x)\le C(1+|x|_\infty)^{-1},\qquad
 G(x)\le CL_R(1+|x|_\infty)^{-3/2}\quad(|x|_\infty\le 2R).
 \tag{PB7}
\]
The infrared statement is also IB3. It follows from QT4 with m=1, χ_n≤Cn², and the MMS averaging bound quoted immediately before QT10. QT3 gives the second statement with enlarged constants also for R<|x|≤2R. QT10 retains the actual far tail
\[
 G(x)\le C L_R R^{-1/2}(1+|x|_\infty)^{-1}
 \quad (|x|_\infty>R).
 \tag{PB8}
\]
No deleted-domain or tilted-state analogue of these estimates is asserted.

For every integer normal displacement h and planar displacement z, n=|z|∞, these imply
\[
 G((h,z))^2\le C
 \begin{cases}
 \min\{(1+n)^{-2},\,L_R^2(1+n)^{-3}\},&n\le R,\\
 (L_R^2/R)(1+n)^{-2},&n>R .
 \end{cases}
 \tag{PB9}
\]
Indeed if n≤R but |h|>R, PB8 is at most CL_R R^{-3/2}, hence also at most CL_R(1+n)^{-3/2}; the infrared part is valid regardless of h. Thus large heights cause no exception to the first line.

The exact Gaussian completion of squares gives, uniformly in z,
\[
 \sum_{u\in\mathbb Z^2}\zeta_R(u)^2\zeta_R(u-z)^2
 \le CR^2e^{-|z|_2^2/(2R^2)}.
 \tag{PB10}
\]
The remaining shifted lattice Gaussian sum is bounded by CR² uniformly over the half-integer center z/2. Consequently
\[
 \boxed{\quad
 \sup_{h\in\mathbb Z}
 \sum_{u,v\in\mathbb Z^2}
 \zeta_R(u)^2\zeta_R(v)^2G((h,u-v))^2
 \le CR^2\log(2+L_R).
 \quad}\tag{PB11}
\]

Here is the full summation. For 1≤n≤R the two-dimensional shell multiplicity is O(n), so the contribution after dividing by CR² is bounded by
\[
 1+\sum_{n=1}^{R}\min\{n^{-1},L_R^2n^{-2}\}
 \le C\log(2+L_R).
\]
Split at max{1,⌈L_R²⌉}; the infrared part costs a logarithm and the SQ remainder costs O(1). If the splitting point exceeds R, the truncated logarithm is smaller. The n=0 term is included. For n>R, PB8 and PB10 give at most
\[
 C(L_R^2/R)\sum_{n>R}n^{-1}e^{-cn^2/R^2}\le C L_R^2/R\le C.
\]
This includes the complete Gaussian tails and does not replace the profile by compact support.

The min-envelope mechanism and its crossover at order L_R² belong to peer335 IB8/17. Their path sum is one-dimensional with one G, and their complete-current bubble is three-dimensional with G². PB11 is the two-dimensional, Gaussian-weighted G² application needed here. Neither IB's capacity theorem nor its current-record law is used in this proof.

Multiplying PB11 by the nonnegative copied-plane weights in PB4 and summing the ordered pairs of planes proves
\[
 \boxed{\quad
 H\le C S_2^2\Lambda_R^{-4}R^2\log(2+L_R)
   \le C\,\frac{S_2^2}{L_R^4}\log(2+L_R).
 \quad}\tag{PB12}
\]
Diagonal sites, repeated heights and copied physical sites all remain in the sum. There is no extra plane-count factor beyond S_2². This improves the available NCS H bound when L_R grows; it is not an assertion that the actual H attains either upper envelope.

## 3. What strength range the improved comparison really permits

Set q_R=S_2/(√R L_R). Combining PB5, PB6 and PB12 gives constants C_0,C_1,c_0>0 such that, whenever q_R≤c_0 and the weak-precision premise holds,
\[
 \boxed{\quad
 N_d\le C_1 q_R e^{C_0\mathfrak b_Rq_R^2},\qquad
 N_{m-1}\le C_1 q_R^2e^{C_0\mathfrak b_Rq_R^2}.
 \quad}\tag{PB13}
\]
Choose c_0 so the PB6 radius is at most 1/2; the factors 1/(1−r²) and 1/4 are absorbed in these fixed constants. No denominator or posterior argument is included here.

The parameter satisfies
\[
 c\log R\le\mathfrak b_R\le CR
 \tag{PB14}
\]
on the original SQ tail. For the upper bound, log(2+L)/L² is bounded on L≥c. For the lower bound, if L≤R^{1/4}, then \(\mathfrak b_R\ge c\sqrt R\); otherwise log(2+L)≥(1/4)log R and R/L²≥c. Thus \(\mathfrak b_R\to\infty\) without any further hypothesis.

A convenient sufficient condition is
\[
 \frac{S_2^2}{L_R^4}\log(2+L_R)
   =o(\log\mathfrak b_R),
 \quad\text{equivalently}\quad
 q_R^2=o\!\left(\frac{\log\mathfrak b_R}{\mathfrak b_R}\right).
 \tag{PB15}
\]
It makes q_R→0. Moreover
\[
 \max_j\alpha_j^2/\Lambda_R^2
 \le CS_2/(R L_R^2)
 =Cq_R/(\sqrt R L_R)\longrightarrow0,
\]
so the physical weak-precision premise is automatic. PB13 then proves
\[
 N_d\le\mathfrak b_R^{-1/2+o(1)},\qquad
 N_{m-1}\le\mathfrak b_R^{-1+o(1)}.
 \tag{PB16}
\]
If S_2=0 both numerators are exactly zero. For a nonzero budget the displayed bounds follow by inserting \(q_R\le\sqrt{o(\log\mathfrak b_R)/\mathfrak b_R}\) and \(\exp(C_0\mathfrak b_Rq_R^2)=\mathfrak b_R^{o(1)}\).

One may also retain a fixed small endpoint coefficient. If
\[
 q_R^2\mathfrak b_R\le\vartheta\log\mathfrak b_R,
 \qquad 0<\vartheta<1/(2C_0),
\]
then
\[
 N_d\le C\sqrt{\log\mathfrak b_R}\,
        \mathfrak b_R^{-1/2+C_0\vartheta},\qquad
 N_{m-1}\le C\log\mathfrak b_R\,
        \mathfrak b_R^{-1+C_0\vartheta}.
 \tag{PB17}
\]
This is an endpoint of this sufficient comparison with its constants retained, not a sharpness theorem for the actual Ising numerator.

The budget form of PB15 is
\[
 S_2=o\!\left(
 L_R^2\sqrt{\frac{\log\mathfrak b_R}{\log(2+L_R)}}
 \right).
 \tag{PB18}
\]
For interpretation only, the following are parameter cases, not proved asymptotics of the actual critical model:

| Parameter case | Sufficient budget from PB18 |
|---|---|
| L_R bounded above and below | S_2=o(√log R) |
| L_R≈R^γ, fixed 0<γ<1/2 | S_2=o(L_R²) |
| L_R≈√R | S_2=o(R√(loglog R/log R)) |

For example the last line cannot be enlarged to all S_2=o(R) using PB13. The shrinking prefactor q must compete with the exponential cost; requiring H=o(log R) alone would miss this condition. No necessity or actual counterexample outside these sufficient ranges is inferred.

## 4. Exact WA interface: convergence radius versus linear source signal

This part first holds on every finite zero-field ferromagnetic graph with any fixed nonnegative source X, V>0. For finite observed positions define
\[
 s_i=F_i^2/V,\quad s_*=\max_i s_i,\quad
 A(u)=\sum_i u_i^2s_i^2.
\]
For the original WA BSC with θ≥0, u_i≥0 and squared reliability ε_i=θu_i²<1, use its original conditional law
\[
 P(\xi_i=y\mid q)=\tfrac12(1+\sqrt\theta\,u_i yq_i).
\]
Put t_i=atanh ε_i and form exactly the NCS spin-covariance matrix T. In its copied Gaussian realization B,z, ||z||=1 and
\[
 a=z^TBz=\sum_i t_is_i\le r.
\]
Since t_i≥θu_i², the following finite inequality is exact:
\[
 \boxed{\quad \theta A(u)
 \le s_*\theta\sum_i u_i^2s_i
 \le s_*a\le s_*r.
 \quad}\tag{PB19}
\]
It uses no smallness of θ, no overlap-operator condition and no posterior approximation. It also includes zero weights, repeated positions and singular spin covariance. If s_*=0 then A=0; for an empty observer use the convention s_*=A=a=r=0.

For the actual full Gaussian source, PB2 gives uniformly over all observed physical positions
\[
 s_*\le\lambda_R^2/V_R
 \le C\lambda_R/R^3\le C/R.
\]
Therefore throughout the NCS determinant domain r<1,
\[
 \boxed{\quad
 \theta A(u)\le C\lambda_R/R^3\le C/R.
 \quad}\tag{PB20}
\]
The finite-graph argument passes to the actual fixed-source state exactly as in NCS; the observation need not be a plane for this source bound.

When WA's separate overlap normalization ||D_u(G²)D_u||≤1 and u_i≤1 hold, WA17 gives E d_θ²≥θA/(1+θ). PB20 says that the *linear signal used by this lower bound*, within NCS's determinant domain, cannot itself stay at fixed positive amplitude as R→∞. It does not upper-bound E d_θ². It does not refute a possible uniform even estimate Var(m_θ)≤Kθ²A, and it is not a substitute for such an estimate. In particular no inference from a vanishing lower bound to a vanishing target quantity is made.

## 5. The usual WA bulk normalizations actually leave that domain

A stronger concrete diagnosis applies to the original WA/WS observation ball I_R and its original full Gaussian source. Let
\[
 B_I=\max_{i\in I_R}\sum_{j\in I_R}G(i-j)^2,\qquad
 u_i^2=B_I^{-1}
\]
be the existing admissible uniform overlap normalization. The physical spin covariance matrix restricted to I_R satisfies
\[
 \|G_{I_R}\|\ge c\lambda_R.
 \tag{PB21}
\]
For its proof, use the constant-vector Rayleigh quotient. A fixed positive fraction of row vertices lies in the concentric half-ball and permits every displacement in a smaller fixed-fraction cube. Thus the quotient is at least cχ_{c'R}. QT4 gives χ_{c'R}≥cχ_R, and QT's Gaussian-shell comparison gives χ_R≈λ_R. This uses actual covariances restricted to the ball, not a new finite-domain Gibbs covariance.

The inherited IB mixed-envelope shell count in dimension three gives
\[
 B_I\le\sum_{|z|\le2R}G(z)^2
 \le C L_R^2\,[1+\log_+(R/L_R^2)].
 \tag{PB22}
\]
Norm choices only alter fixed constants. Indeed the shell sum is bounded by C[1+Σ_{n≤CR}min{1,L_R²/n}], split at max{1,⌈L_R²⌉}; c≤L_R absorbs the onsite term. This is the already known bulk min-envelope calculation, now used to interpret the determinant domain.

Writing x=L_R/√R, the function x[1+log_+(x^{-2})] is bounded on 0<x≤C. Dividing PB22 by λ_R=L_RR^{3/2} therefore yields B_I/λ_R≤C/R. Since atanh(θ/B_I)≥θ/B_I,
\[
 \boxed{\quad
 r=\operatorname{atanh}(\theta/B_I)\|G_{I_R}\|
 \ge c\theta\,\lambda_R/B_I
 \ge c\theta R.
 \quad}\tag{PB23}
\]
Consequently every fixed θ∈(0,1) leaves the determinant domain on the original SQ tail. The condition r<1 forces θ≤C/R for this particular original channel. This is an actual-model conclusion using accepted bounds, not an artificial hidden-bit example or a pure-power model.

The same conclusion holds for the existing source-adapted weights u_i²=s_i/(cs)_i, c_{ij}=G(i-j)², in the same ball. WS6 gives s_i≈λ_R/R³ there, so (cs)_i≤s_{\max}B_I and u_i²≥c/B_I. Entrywise positivity implies ||D_uG_{I_R}D_u||≥c||G_{I_R}||/B_I. Equivalently one may use the Gaussian covariance realization, where D_{atanh(θu²)}≥θD_{u²} implies a positive-semidefinite order for B. Thus r≥cθR again. The overlap normalization remains exactly the original WA19/WS8 one; it has not been replaced by spin normalization.

This locates two distinct scales that cannot be identified: the overlap normalization makes ||D_u(G²)D_u||≤1, whereas NCS summation requires the spin matrix with atanh(θu²) weights to have radius below one. The latter condition is genuinely too restrictive for a fixed-strength WA experiment in the source ball. The proof does not establish a failure of WA0; it establishes the failure of using this particular determinant convergence domain to cover that fixed-strength regime.

## 6. Passage, provenance and remaining problem

All plane estimates are deterministic spatial bounds at each fixed R for the actual critical covariance. Begin with finite copied observers, use the inherited finite NCS theorem and its finite-source/free-box passage, restore the fixed full summable Gaussian source, and then exhaust the copied planes. Every numerator term is nonnegative, and PB6/PB12 are uniform in those finite compressions. Thus no infinite determinant is needed. Only afterward vary R along the same SQ. Independent original height metadata may be averaged after the uniform deterministic estimate; the proof does not condition on, reweight or optimize their sampling law.

PB19 is first finite-dimensional. With a fixed finite window its quantities are ordinary spin/source moments and pass through the same free-box and fixed-source limits. For the ball I_R the source is already the full original Gaussian and R remains fixed throughout that passage. PB21–23 then use spatial estimates for that one infinite state. No current component finiteness or random-domain comparison is required.

The min-envelope mechanism and crossover belong to peer335 IB; QT/PC and PAI give the original state, SQ, full plane norm and observation kernel; NCS gives the positive coefficient summation and its Gaussian realization. WA/WS supply the original BSC, target θ²A estimate, its existing overlap normalizations and the actual source comparisons. The additions here are the complete-plane G² application PB11–12, its honest joint prefactor/exponent strength range, and the determinant-domain/source-signal interface PB19–23. The related own-unit critical-bubble-Hardy paper was read only for bounded attribution; its bulk lower-bubble theorem and primary source chain are not proof inputs.

This manuscript has not yet received a nonauthor review. It runs no mathematical program, enumeration, scan, symbolic checker or numerical fit. Source copying and hash/manifest checks are metadata operations. No existing frozen object or repository unit was edited. The actual even posterior estimate at fixed WA strength, a positive limiting physical deficit, the full unique conformal scaling limit and the original joint goal remain open. No PTA denominator result or PTA/NCS combined posterior theorem is authored, reviewed or adopted here.
