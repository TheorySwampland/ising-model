# Transverse nonbridge response: direct payment without a mass-error penalty

Ising 3.3.4, audit_scale, 2026-10-08 UTC. Scratch continuation of the frozen source-projected payment manuscript P. This manuscript leaves P, its review, all repository files and all peer files unchanged. It has not yet received a nonauthor review.

The actual parity comparison depends on a two-by-two determinant. Errors parallel to the base parity law do not change that determinant, whereas P's general L1 error bound charges them. The present estimate isolates the transverse error, pays the canonical determinant by the ordinary two-point deletion loss, and gives a strictly larger exact paid sector. It uses the same original NS policy and stopped P/Q laws as N-v2 and P; it does not assume that a residual current source has two points or adopt a new query policy.

## 1. Actual local law and notation

At an original feasible nonbridge prefix let the remaining graph be H, the next edge e=uv, D=H−e, and t=tanh J in (0,1). In the actual critical cubic application t=tanh beta_c is fixed. Use exactly P1–5:
\[
\gamma=G_D(u,v),\quad a=g_D(S)>0,\quad
b=g_D(S\triangle uv)>0,\quad R=b/a,
\]
\[
A=\frac{a-\gamma b}{1-\gamma^2}\ge0,\qquad
B=\frac{b-\gamma a}{1-\gamma^2}\ge0,
\quad a=A+B\gamma,\quad b=A\gamma+B.
\tag{T1}
\]
Here S is the actual first-current source and can have any feasible even cardinality. Positive finite couplings and nonbridge deletion give 0<gamma<1 on the query component. Sources in other components supply the same positive factors as in P. All spin labels in products are reduced by symmetric difference, so repeated labels are retained correctly.

For a target pair x,y in the query component, set
\[
g=G_D(x,y),\quad h=g_D(uv\triangle xy),\quad
a_{xy}=g_D(S\triangle xy),\quad
b_{xy}=g_D(S\triangle uv\triangle xy),
\]
\[
N=a+tb,\quad p=tb/N,\quad
r=\frac{a_{xy}+tb_{xy}}N,\quad
q=\frac{tb_{xy}}{a_{xy}+tb_{xy}}.
\tag{T2}
\]
The actual one-step weighted information is I_xy=r KL(Ber(q)||Ber(p)). Only the first-current parity kernel differs between N's two stopped experiments. The second current is unchanged. Targets in another component have zero one-step information, cross-component targets are omitted before their first separation, and diagonal targets have zero cost.

The formulas below extend to nonnegative target numerators, including zero coordinates. If their sum is zero, define I_xy=J_xy=0; q can then be assigned arbitrarily because its weighting mass is zero. At positive target mass q may be 0 or 1, using the usual 0 log 0 convention. The actual feasible finite-coupling connected sectors have strictly positive numerators, but none of the estimates relies on this stricter interior property.

## 2. Exact determinant and its canonical part

Introduce the canonical P comparison numerators and residuals
\[
a^0_{xy}=Ag+Bh,\qquad b^0_{xy}=Ah+Bg,
\]
\[
E_{xy}=a_{xy}-a^0_{xy},\qquad
F_{xy}=b_{xy}-b^0_{xy}.
\tag{T3}
\]
Let
\[
D_{xy}=a b_{xy}-b a_{xy},\quad
D^0_{xy}=a b^0_{xy}-b a^0_{xy},\quad
W_{xy}=aF_{xy}-bE_{xy}.
\tag{T4}
\]
Then direct cancellation, with no conditional projection assumption, gives
\[
\boxed{D_{xy}=D^0_{xy}+W_{xy},\qquad
D^0_{xy}=(A^2-B^2)(h-\gamma g).}
\tag{T5}
\]
The exact weighted total-variation increment is
\[
\boxed{J_{xy}:=r|q-p|=\frac{t|D_{xy}|}{N^2}.}
\tag{T6}
\]
To verify it before taking absolute values,
\[
r(q-p)=\frac{t b_{xy}}N-
\frac{tb(a_{xy}+tb_{xy})}{N^2}
=\frac{t(a b_{xy}-b a_{xy})}{N^2}.
\]
This undivided identity also proves the zero-mass convention. Thus W, rather than the entire two-component error (E,tF), is the part relevant to a change of parity.

The ordinary target deletion drop is
\[
\Delta_{xy}=G_H(x,y)-G_D(x,y)
=\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
\tag{T7}
\]
Define the target-independent coefficient
\[
\Lambda=\frac{|A^2-B^2|(1+t\gamma)}{[A(1+t\gamma)+B(\gamma+t)]^2}.
\tag{T8}
\]
The canonical weighted total variation satisfies the exact equality
\[
J^0_{xy}=\frac{t|D^0_{xy}|}{N^2}
=\Lambda\Delta_{xy},\qquad 0\le\Lambda\le t^{-2}.
\tag{T9}
\]
Here J^0 denotes the same r|q−p| expression for the nonnegative canonical numerators, not a claim that the actual cost is smaller. The bound can be checked directly. If A>=B, its denominator is at least A²(1+t gamma)² and its numerator at most A²(1+t gamma), so Lambda<=1/(1+t gamma)<=1. If B>A, it is at most (1+t gamma)/(gamma+t)². This last function decreases on 0<=gamma<=1, since its derivative has numerator t²−2−t gamma<0, and its maximum is t^{-2}. If A=B, Lambda=0. A=0 or B=0 is included, and A,B cannot both vanish.

Consequently, for every actual source and target,
\[
\boxed{J_{xy}\le\Lambda\Delta_{xy}
+\frac{t|W_{xy}|}{N^2}
\le t^{-2}\Delta_{xy}+\frac{t|W_{xy}|}{N^2}.}
\tag{T10}
\]
No anchor condition is used in T5–10. This is a local total-variation upper bound, not a proved upper bound on the total stopped-history variation or information.

## 3. A sharp elementary secant factor for the two entropy directions

For p in (0,1), define
\[
C_+(p)=\frac{\log(1/p)}{1-p},\quad
C_-(p)=\frac{\log(1/(1-p))}{p},\quad
C(p)=\max\{C_+(p),C_-(p)\}.
\tag{T11}
\]
Convexity of q↦KL(Ber(q)||Ber(p)), its value zero at q=p, and its endpoint values give
\[
\operatorname{KL}(q\|p)\le
\begin{cases}
C_+(p)(q-p),&p\le q\le1,\\
C_-(p)(p-q),&0\le q\le p.
\end{cases}
\tag{T12}
\]
These are the two secants from (p,0) to the corresponding endpoint of the convex graph. Equality holds at q=p and at the applicable endpoint. In particular q=0,1 is fully covered, with finite constants at every interior p. Multiplication by r yields
\[
I_{xy}\le C(p)J_{xy}.
\tag{T13}
\]
If 0<lambda<=1/2 and p is in [lambda,1−lambda], both constants are at most
\[
C_\lambda=\frac{\log(1/\lambda)}{1-\lambda}.
\tag{T14}
\]
Indeed x↦log(1/x)/(1−x) decreases on (0,1): its derivative has the sign of 1−1/x−log x<=0. The second constant is the same function evaluated at 1−p. This proves the simultaneous bound without replacing it by a one-sided estimate that would fail near the other endpoint.

For the source-induced anchor zeta=min(R,R^{-1}), choose 0<eta<1 and restrict to zeta>=eta. Then
\[
p\ge\frac{t\eta}{1+t\eta}=:\lambda_\eta,\qquad
1-p\ge\frac{\eta}{t+\eta}\ge\lambda_\eta,
\tag{T15}
\]
where the final comparison uses t²<=1. Since t eta<1, lambda_eta<1/2. Put C_eta=C_{lambda_eta}. Combining the exact determinant bound with the secants gives
\[
\boxed{ I_{xy}\le
C_\eta\left[\Lambda\Delta_{xy}
+\frac{t|aF_{xy}-bE_{xy}|}{(a+tb)^2}\right]
\le C_\eta\left[t^{-2}\Delta_{xy}
+\frac{t|aF_{xy}-bE_{xy}|}{(a+tb)^2}\right].}
\tag{T16}
\]
This bound has no logarithm of target mass divided by error, no lower bound on the vacuum anchor gamma, and no hypothesis controlling the shifted-source ratio b_xy/a_xy. It uses only the original source's parity p for the uniform entropy coefficient. Without that condition T13 and T10 still hold with the actual C(p), which need not have a uniform bound.

## 4. A larger exact paid sector and an approximate version

P's exact target projection requires E_xy=F_xy=0. T16 instead pays the larger predictable sector
\[
\mathcal Z_k=\{(x,y):a_kF_{xy,k}=b_kE_{xy,k}\}.
\tag{T17}
\]
On that sector J_xy=J^0_xy, and, when zeta>=eta,
\[
I_{xy}\le C_\eta\Lambda\Delta_{xy}
\le C_\eta t^{-2}\Delta_{xy}.
\tag{T18}
\]
This is a new direct secant payment. It is not derived by asserting I_xy<=I^0_xy. Equality of determinants alone does not justify that comparison because actual and canonical target masses can differ.

Algebraically, W=0 means F=R E, so the actual two-vector equals its canonical comparator plus a scalar multiple of the base probability vector (1−p,p). This scalar may be signed, subject to the nonnegativity of the actual numerators. Pure changes in that direction leave the weighted parity difference unchanged. The proof does not need a sign for the scalar.

A quantitative paid sector is also immediate. If a predictable collection of target pairs satisfies
\[
\frac{t|W_{xy,k}|}{N_k^2}\le L\Delta_{xy,k}
\tag{T19}
\]
for a fixed finite L≥0, then its actual information is at most C_eta(t^{-2}+L) times its ordinary drop. More generally one can retain the actual summed transverse budget in Section 6. Neither the exact or approximate condition is asserted to hold frequently at criticality.

## 5. A genuine finite prefix outside the full projection sector

Take a square with vertices o,u,v,s and edges ou,uv,vs,so, together with one pendant leaf z joined to o. All couplings are finite and positive. Query e=ou, so D contains the path o–s–v–u and the leaf oz. Let the leaf tangent be alpha in (0,1), and write gamma=G_D(o,u), the product of the three path tangents. Use original source S={o,z} and target pair x=o,y=z.

The leaf edge spin product Z=sigma_o sigma_z is independent of all spins on the remaining square, in the zero-field finite model: change variables from sigma_z to Z, and its only weight factor is exp(J_oz Z). Its mean is alpha. Thus
\[
a=\alpha,\quad b=\alpha\gamma,\quad A=\alpha,\quad B=0,
\quad g=\alpha,\quad h=\alpha\gamma,
\]
\[
a_{xy}=1,\quad b_{xy}=\gamma,\quad
E_{xy}=1-\alpha^2>0,\quad F_{xy}=\gamma(1-\alpha^2).
\tag{T20}
\]
The full P factorization fails. Nevertheless W=0, q=p=t gamma/(1+t gamma), Delta_xy=0 and I_xy=0. The target can distinguish the source insertion while the queried parity cannot; P's general L1 residual would charge this pure-mass discrepancy. The transverse criterion does not. Taking eta<=gamma puts it inside T18's strong-source-odds sector.

This is an actual finite pair-Ising graph and actual current kernel. Give every source weight a positive value and retain the positive-probability generating pair (o,z) and target pair (o,z). Choose a permitted finite NS vertex/edge order with o as the first charged vertex and ou as its first queried edge. It is an actual initial nonbridge prefix, not an abstract binary tree. Repeated labels between the generating and target pairs are legitimate; their product source is reduced by symmetric difference as usual.

The square plus leaf embeds in the cubic lattice as a finite subgraph, but it is not a free cubic box with all its lattice edges. This example demonstrates strict inclusion of the algebraic paid sectors only. Its cost is zero, and it supplies no positive information capture, no claimed critical-prefix frequency and no critical counterexample.

## 6. Exact conversion to the same original NS law

Use N-v2's original physical pair and completed query law mu, the independent target prior
\[
\pi(x,y)=w_xw_yG_G(x,y)/V,
\]
and its common-prefix stopped P and Q. In this manuscript Q is the changed-current stopped law with initial four-point mass divided by c=3−2delta. It is **not** the normalized terminal first-killing response K/m used in peer331 P26. Their related densities must not be interchanged.

At a pre-separation prefix the actual N density is r_H^{xy}/[c G_G(x,y)]. The one-step first-parity divergence is KL(q||p). Multiplying the density by the target prior cancels G_G(x,y), so for every predictable target sector C_k,
\[
E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}
\mathbf1_{(x,y)\in\mathcal C_k}\operatorname{KL}(q_k\|p_k)
=\frac1{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\sum_{(x,y)\in\mathcal C_k}w_xw_y I_{xy,k}.
\tag{T21}
\]
The same identity holds with |q−p| and J in place of KL and I. A currently connected pair has not previously separated, since deletions never merge components; targets in other components have zero actual query cost. This is the original predictable-prefix change of measure. Conditioning on a future terminal event is not part of it.

Define the transverse amount at the actual original prefix by
\[
\mathcal A_k^{\perp}=\frac{t}{(a_k+tb_k)^2}
\sum_{x,y\ {\rm in}\ C(e_k)}w_xw_y
|a_kF_{xy,k}-b_kE_{xy,k}|.
\tag{T22}
\]
This is nonnegative and depends on the actual graph, current source, queried edge and original weights. Its definition does not require an endpoint projection or a two-point source.

The original ordinary-loss telescope is
\[
E_\mu\sum_{k<\tau}\frac{\Delta_k}{V}=l\le\delta,
\quad \Delta_k=\sum_{x,y}w_xw_y\Delta_{xy,k}.
\tag{T23}
\]
For the strong-source-odds part of the actual nonbridge information, T16, positivity and this telescope prove
\[
\boxed{
\mathcal I_{\ge\eta}:=
E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}
\mathbf1_{\zeta_k\ge\eta}\operatorname{KL}(q_k\|p_k)
\le\frac{C_\eta}{ct^2}l+
\frac{C_\eta}{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\mathbf1_{\zeta_k\ge\eta}\mathcal A_k^{\perp}.
}
\tag{T24}
\]
In particular the exact sector Z_k in T17 has cost at most C_eta l/(ct²), and the approximate sector T19 has cost at most C_eta(t^{-2}+L)l/c. These are bounds on the original Q cost over those selected pairs, without replacing the original target prior.

There is an anchor-free local-total-variation consequence of the same calculation:
\[
\boxed{
\mathcal J:=E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}|q_k-p_k|
\le\frac{l}{ct^2}+
\frac1{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
\mathcal A_k^{\perp}.
}
\tag{T25}
\]
This is the summed one-step total-variation cost. It is not asserted to equal the total variation distance between completed record laws. Deriving useful lower bounds for it from those records requires a separate history argument. No such new lower theorem is used here.

T24–25 display the precise remaining mean of the transverse error. They do not upper-bound that mean by l or delta. In particular the small one-prefix coefficient or the summability of the spatial weights cannot be summed over an unbounded stopping time without an additional argument. A uniform independent bound on this actual occupation sum would be new input, not a conclusion hidden in the notation.

## 7. Fixed-source limits and boundary cases

The determinant algebra and entropy secants are finite-model statements valid at arbitrary feasible S. For the prescribed actual critical state they use N-v2's established correlations and parity partition ratios at each finite revealed prefix. No replacement Gibbs specification, finite mean lifetime or two-source policy is introduced.

For each fixed summable nonnegative source, including the full Gaussian at any fixed real width, the prefix quantities a,b,A,B are finite, N>0, and all source-spin correlations have magnitude at most one. Hence each target sum in T22 is finite at a fixed prefix, bounded by a prefix-dependent finite constant times (sum_x w_x)². No uniform lower bound on a as the prefix varies is claimed or needed for its definition.

The source-induced anchor restriction is applied to the actual limiting prefix quantities. The prefix law/density identities are inherited from N at that fixed source, as in P18; they are not established here by passing a discontinuous sector indicator through weak convergence. After those actual prefix identities, the estimates are pointwise. Their target sums and query sums are nonnegative, so Tonelli and the already proved ordinary telescope give T24–25 as extended inequalities. In particular an infinite transverse occupation sum is allowed; the formulas do not silently declare it finite.

At zero ordinary drop, T9 remains an undivided identity and its canonical determinant is zero. At A=B it is also zero, including nonzero actual target residuals; T16 still controls them by W. Pure A=0 or B=0 has been included in the coefficient bound. Zero target mass and the entropy endpoints were treated explicitly in Sections 1 and 3. No comparison of actual and canonical KL based only on their equal determinant has been asserted.

## 8. Provenance, parallel development and remaining work

The direct inputs are the frozen P manuscript, `next-batch-source-projected-nonbridge-payment.md`, blob `cfec67389d8d896345837722f4c12851c8750f0d`, SHA-256 `6d9a6b9daae8f93884a2cd9794f9f041e2f60a49238f0eea50359831a8a622b9`, and native N-v2, `next-batch-native-nonbridge-likelihood-v2.md`, blob `9c0e770c037ee8761b78518038f82f69f725e84b`, SHA-256 `2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8`. P was freshly read in full for this continuation. N's original full body and complete v2 changes/review had been read in the earlier P branch; this continuation adopts precisely those already recorded current-law, prefix-density, stopping and fixed-source interfaces rather than claiming a fresh full ancestor audit.

P's complete nonauthor review by audit_response is `review-next-batch-source-projected-nonbridge-payment.md`, blob `5f2be62d4721b267cec08e2abd8eda187b150392`, SHA-256 `c38520560dbe153e6dfef4774e090561b71c0a4ce468b51a6e35a5d6563f266b`. Its PASS is an input status, not an independent review of this new manuscript.

I also read all of peer331 `work/ns-conditional-prefix-information.md` in the exact cached `batch23-peer331-p26-NS.md`, at ref `90deb74b99565ced4f941b29e8a9e9c0ab797f87`, blob `4bfd30235d994c7bf39717ea43abd9be8f0f9048`, SHA-256 `c95d057fcb94b351d8d6137bc276bf5fb9b77c7d856ed52b22afcb0b89d740fb`. Its response law is K/m and its conditional-information conclusions are not imported into this proof. Its full review and all-real companion were not freshly read here. This scope comparison does not enlarge the theorem's stopped law.

The transverse determinant and entropy secant proposal was developed by audit_scale and sent to root before this manuscript was written. Root requested a complete statement with both secant sides, the strictly larger zero-transverse-error sector, genuine finite calibration and fixed-source boundaries; this was development/scope feedback, not nonauthor review. While the manuscript was being written, native independently identified the same local total-variation payment as the useful interface for a separate full-history total-variation argument. That parallel local combination is acknowledged. Native's proposed new charge-priority policy and full-history lower bound are not assumptions or results of this manuscript and have not been pre-adopted.

No new or old mathematical program was executed. All calculations, including the square-plus-leaf calibration, are exact analytic calculations. Identity checks are file checks, not numerical validation. No author input or repository file is changed.

The new content is the determinant-level residual estimate, its two-sided entropy coefficient, the strictly larger actual paid sector, and the exact original-law transverse occupation interface. No bound on the remaining transverse mean, no removal of the extreme-odds part from total entropy, no critical positive fourth-deficit floor, and no completion of the original non-Gaussian conformal scaling-limit problem is claimed.
