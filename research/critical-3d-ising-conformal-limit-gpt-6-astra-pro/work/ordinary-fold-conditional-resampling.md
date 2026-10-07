# Conditional resampling for ordinary-fold connector certificates

Scratch manuscript, Ising 3.3.1, 2026-10-08. This gives exact finite identities and sufficient criteria for the existing ordinary-fold connector amplitude. It supplies no positive critical-scale lower estimate. No frozen proof or peer file is modified.

The input is the ordinary-fold theorem OF1–OF19, frozen at SHA256
99db438802019b51641c47ff12f7f8b2d810cad8fe8c3b7a13aa1833758d76da.
Its finite connector is inherited from the defect unit's
work/smooth-bulk-allocation.md at 047b2744f581ba861fe41424c559588792a20d72,
Git blob 48198d0e86364ef8c23ef8ec5c84163752fdbd06.
All notation below retains that original ordinary-model allocation law and variance.
The separated-source step retains MS11–MS17 from the frozen scratch
ordinary-fold-mesoscopic-source-separation.md, SHA256
8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414.

## 1. Original finite experiment

At fixed real source scale R, let u_R<=w_R=u_R+v_R be the unchanged nonnegative compact sources, with u_R on the left of the bond plane x_1=1/2. Write V_R=E[M_(w_R)^2] in the original infinite critical free state. Use the symmetric free boxes Lambda_n={-n,...,n+1}^3 and their folded left half-graphs H_n=(W_n,E_n).

The finite allocation law is

\[
\pi_n(A)\ \propto\
Z_{H_n[A],2\beta} Z_{H_n[A^c],2\beta}
\exp\left(2\beta\sum_{x\in A}\mathbf1_{\{x_1=0\}}\right),
\qquad \beta=\beta_c.
\tag{CR1}
\]

This is the fold of the ordinary ferromagnet. Each finite allocation pattern has positive probability. Conditional color FK laws are free q=2 laws at Ising coupling 2 beta.

For a pivot i, B subset W_n minus {i}, and two source marks x,y, use exactly the retained OF connector

\[
\begin{aligned}
C_i(B;x,y)
={}&\mathbf1_{\{x,y\in B\}}
\sum_{\substack{r<s,\ r,s\in N_i\cap B\\x,y,r,s\ {\rm distinct}}}
\big[
\phi_B(x\leftrightarrow r,\ y\leftrightarrow s,\ x\nleftrightarrow y)\\
&\hspace{11em}
+\phi_B(x\leftrightarrow s,\ y\leftrightarrow r,\ x\nleftrightarrow y)
\big],\\
C_i^u(B)&=\sum_{x,y}u_R(x)u_R(y)C_i(B;x,y).
\end{aligned}
\tag{CR2}
\]

Source pairs are ordered; neighbor pairs are unordered. Set

\[
X_i(A)=C_i^u(A\setminus\{i\}),\qquad
Y_i(A)=C_i^u(A^c\setminus\{i\}).
\tag{CR3}
\]

Both functions are nonnegative, bounded at fixed R, and independent of the allocation bit at i. Neither is assumed monotone. Cross-factor repeated source labels remain allowed.

For any T subset W_n minus {i}, define

\[
\Phi_{n,R,i}(T)=
E_{\pi_n}\left[
 E_{\pi_n}(X_i\mid A|_T)\,
 E_{\pi_n}(Y_i\mid A|_T)\right].
\tag{CR4}
\]

A deterministic reveal order eta has exactly
I_(n,R,eta)=sum_i Phi_(n,R,i)(T_(i,eta)),
where T_(i,eta) is its deterministic set of predecessors. The common observed allocation record in CR4 is not replaced by two independent records.

## 2. Exact conditional-completion law

Sample a record omega on T with its actual marginal pi_(n,T). Conditional on that same record, sample two independent full allocations A^1,A^2 from pi_n(. | A|_T=omega). Then

\[
\boxed{\;
\Phi_{n,R,i}(T)=E\left[X_i(A^1)Y_i(A^2)\right].
\ }
\tag{CR5}
\]

The joint density on the finite pair space, relative to pi_n tensor pi_n, is exactly

\[
\frac{\mathbf1_{\{A^1|_T=A^2|_T\}}}
{\pi_{n,T}(A^1|_T)}.
\tag{CR6}
\]

To verify normalization, sum first over allocations with each common record omega: the two independent marginal masses give pi_(n,T)(omega)^2, and division by one marginal mass leaves pi_(n,T)(omega). Summing records gives one. The same calculation shows that both completion marginals are pi_n. Conditioning and factoring the two connector expectations proves CR5.

The denominator in CR6 is indispensable. Conditioning two independent allocations merely to agree on T would give a different record distribution. These are two conditional completions of the same spatial-fold allocation experiment; they are not two separately chosen Ising source laws, a current switching operation, or the independent physical replicas of the peer's full-block theorem.

## 3. A random-priority identity without a pivot-count loss

Choose any nonempty deterministic finite pivot set P_R subset W_n, of size m. Reveal every vertex of P_R before any vertex outside it. Order P_R by independent continuous uniform priorities U_i; the resulting permutation is uniform and independent of all spin/allocation randomness. Append any deterministic ordering of the remaining vertices.

Conditioning on U_i=t makes the predecessor set inside P_R a Bernoulli-t subset of P_R minus {i}. Define

\[
\Psi_{n,R,P}(t)
=\sum_{i\in P_R}
 E_{T\sim{\rm Ber}(t)\ {\rm on}\ P_R\setminus\{i\}}
       \Phi_{n,R,i}(T),
\]

\[
\mathcal A_{n,R,P}(J)=\int_J\Psi_{n,R,P}(t)\,dt,
\qquad J\subset[0,1]\ \text{measurable}.
\tag{CR7}
\]

The mask is independent of the allocation; inside Phi, the record still has its actual pi_n marginal and common-past coupling. The exact identity is

\[
\boxed{\;
E_{\eta\ {\rm uniform\ on}\ P_R}
 I_{n,R,\eta}^{\rm prefix}
=\mathcal A_{n,R,P}([0,1]).
\ }
\tag{CR8}
\]

This is a finite expectation identity. It does not invoke connector monotonicity, allocation FKG, Jensen, or a random-current correlation sign. All omitted later-pivot terms are nonnegative, so

\[
\boxed{\;
\max_{\eta\ {\rm deterministic\ on}\ W_n} I_{n,R,\eta}
\ge\mathcal A_{n,R,P}([0,1])
\ge\mathcal A_{n,R,P}(J).
\ }
\tag{CR9}
\]

In particular some deterministic prefix order attains at least the average. Its choice may depend on the deterministic law, n, R and sources, but not on realized allocation bits.

An equivalent rank formula makes the counting explicit:

\[
\mathcal A_{n,R,P}([0,1])
=\frac1m\sum_{i\in P_R}\sum_{k=0}^{m-1}
 \frac1{\binom{m-1}{k}}
 \sum_{\substack{T\subset P_R\setminus\{i\}\\|T|=k}}
       \Phi_{n,R,i}(T).
\tag{CR10}
\]

Indeed integral_0^1 t^k(1-t)^(m-1-k) dt
=1/[m binom(m-1,k)]. The factor 1/m averages the m possible ranks of each pivot. The full sum over pivots and ranks is retained; it is not an estimate that discards all but the first reveal or divides a collective certificate by the graph size.

P_R may be a source-scale region, a separated deterministic grid, or another finite geometric choice. No small row budget is assumed. Choosing only this finite prefix also prevents an artificial loss from the size of the outer box.

## 4. Original normalization and order of limits

For each fixed R, choose P_R independently of the outer-volume index and take n large enough to contain it and the complete original source support. Set

\[
\mathfrak A_R(P_R,J_R)
=\limsup_{n\to\infty}
 \frac{\mathcal A_{n,R,P_R}(J_R)}{V_R^2},
\tag{CR11}
\]

where J_R is any deterministic measurable subset of [0,1]. OF gives

\[
\boxed{\;
\delta_R\ge4b_\beta\Gamma_R
\ge4b_\beta\mathfrak A_R(P_R,[0,1])
\ge4b_\beta\mathfrak A_R(P_R,J_R).
\ }
\tag{CR12}
\]

All denominators are the original infinite-state V_R^2. Every inequality is first finite at fixed R and then passed through the same free-box limsup as OF. No infinite allocation conditional law is defined. The nonlocal color connector, its conditional-completion density and the t-integral are not individually interchanged with an outer-volume limit.

The finite OF upper bound also bounds each normalized A by the convergent sequence D_(Lambda_n)(w_R)/(8b_beta V_R^2), so CR11 is finite. The fixed finite prefix has only m! orders. If desired, at each fixed R at least one prefix order independent of n has outer limsup at least the limsup of the prefix average: limsup of a finite average is at most the average of limsups, hence at most their maximum. No limiting permutation is required.

A concrete sufficient original-model amplitude condition is

\[
\liminf_{R\to\infty}\mathfrak A_R(P_R,J_R)>0.
\tag{CR13}
\]

Its conclusion is a positive liminf of the original delta_R, by CR12. A subsequential positive left side gives only the corresponding subsequential conclusion. CR13 is not proved here.

No fixed-width t-window is inferred. At finite n and R, Psi is a nonnegative Bernstein polynomial and the integral is ordinary Lebesgue integration. As R grows, its normalized mass may concentrate near t=0 or t=1, or in a shrinking interior window. The total finite bound supplies no uniform density or endpoint control. Keeping the entire interval in CR13 is the default; a proposed restricted window must come with its own lower estimate.

Conversely, a positive optimized Gamma_R has not been proved to imply a positive random-prefix average. CR9 is one-sided. Randomizing orders is an exact representation of a lower certificate, not a universal approximation guarantee for the optimum.

## 5. Source separation passes before randomization

Expand CR5 into its four independent source sums and retain only tuples with pairwise distances greater than r. Denote the resulting nonnegative kernel by Phi^sep(r), and define Psi^sep(r) and A^sep(r) by the same finite sums and integrals. This restriction is imposed on source labels; it does not change either allocation law or the common record.

Linearity gives the exact counterpart of CR8 for the source-separated prefix certificate. Thus

\[
\Gamma_R^{\rm sep}(r)
\ge
\limsup_n\frac{\mathcal A^{\rm sep(r)}_{n,R,P_R}(J_R)}{V_R^2}.
\tag{CR14}
\]

The all-scale MS theorem bounds the omitted near-source mass by
C V_R^2 chi_r/chi_R uniformly in every deterministic full order and outer box. Restricting to a prefix and a t-window only removes nonnegative terms. Therefore

\[
0\le
\frac{\mathcal A_{n,R,P_R}(J_R)
-\mathcal A^{\rm sep(r)}_{n,R,P_R}(J_R)}{V_R^2}
\le C\frac{\chi_r}{\chi_R}.
\tag{CR15}
\]

This preserves the MS bound without multiplying it by the number of pivots or reveal times. At the MS radius r_R the right side tends to zero. Taking limsups preserves that additive estimate for the corresponding quantities in CR11. Thus the random-prefix sufficient criterion may likewise be posed on pairwise distinct, diverging lattice-separated source quadruples.

For a fixed macroscopic separation one may define the same restricted identity with r=epsilon R; the identity itself needs no estimate. Positivity of that restricted certificate still requires the separately justified geometric/record-set input. Nothing here upgrades the all-scale MS cutoff to uniform fixed macroscopic separation.

## 6. Exact reveal-density variation and an explicit loss budget

There is an exact way to identify what a t-integrated estimate would need to control. Fix i, a deterministic T subset P_R minus {i,j}, and j in P_R minus {i}. Write

\[
p_{j,T}=P_{\pi_n}(j\in A\mid A|_T),
\]

\[
\Delta_{j,T}X_i
=E(X_i\mid A|_T,j\in A)-E(X_i\mid A|_T,j\notin A),
\]

and define Delta_(j,T) Y_i similarly. Conditional two-point averaging gives

\[
\Phi_i(T\cup\{j\})-\Phi_i(T)
=E_{\pi_n}\left[
 p_{j,T}(1-p_{j,T})
 \Delta_{j,T}X_i\,\Delta_{j,T}Y_i\right].
\tag{CR16}
\]

No sign is imposed on the product. Differentiating the finite Bernoulli mask polynomial yields

\[
\Psi'_{n,R,P}(t)
=\sum_{\substack{i,j\in P_R\\i\ne j}}
 E_{T\sim{\rm Ber}(t)\ {\rm on}\ P_R\setminus\{i,j\}}
 E_{\pi_n}\left[
 p_{j,T}(1-p_{j,T})
 \Delta_{j,T}X_i\,\Delta_{j,T}Y_i\right].
\tag{CR17}
\]

The ordered i,j sum has no symmetry divisor. At t=0 there is no revealed bit, so

\[
\mathcal S_{n,R,P}
:=\Psi_{n,R,P}(0)
=\sum_{i\in P_R}E_{\pi_n}X_i\,E_{\pi_n}Y_i.
\]

Integrating Psi(t)=Psi(0)+integral_0^t Psi'(s) ds gives the exact signed formula
A([0,1])=S+integral_0^1(1-t)Psi'(t)dt. Define

\[
\begin{aligned}
\mathcal N_{n,R,P}
=\sum_{i\ne j}\int_0^1(1-t)
E_T E_{\pi_n}\big[
p_{j,T}(1-p_{j,T})
(\Delta_{j,T}X_i\,\Delta_{j,T}Y_i)_-
\big]\,dt,
\end{aligned}
\tag{CR18}
\]

where z_- = max(0,-z), and the mask in each term is the one in CR17. Then

\[
\boxed{\;
\mathcal A_{n,R,P}([0,1])
\ge [\mathcal S_{n,R,P}-\mathcal N_{n,R,P}]_+.
\ }
\tag{CR19}
\]

Every quantity is finite at fixed R and n. This is a source-averaged conditional-resampling loss budget, not a lower estimate already known for the critical lattice. For example, uniform bounds
S>=s_0 V_R^2 and N<=(1-epsilon)S
would give an epsilon s_0 V_R^2 collective certificate. Neither bound is asserted. In a limiting criterion the combined positive part in CR19 must be retained before the outer limsup; separate limsup manipulations of S and N are not justified.

The seed S is itself a sum of expectations of actual retained connectors. It has not been replaced by an additive one-hub propagator seed or claimed to satisfy the positive packet unit-mass budget. CR18 records all changes induced by revelation, with its genuine conditional probabilities.

## 7. Retained connectors are not allocation-monotone

The following exact example rules out applying conditional FKG directly to X_i or Y_i on the basis of their labels.

In a folded boundary plane choose six vertices

\[
i=(0,0,0),\quad r=(0,1,0),\quad s=(0,0,1),\quad
z=(0,1,1),\quad x=(0,2,0),\quad y=(0,0,2).
\]

Their induced half-graph has exactly the square edges ir,rz,zs,si and the pendant edges rx,sy. Give every intralayer edge coupling beta>0 and every vertex the ordinary positive boundary rung beta. This is a uniform finite induced folded geometry. It can also be placed inside a full half-box, with all unlisted allocation vertices absent from B. Both allocations below then have positive probability under the actual finite ordinary-fold law.

Set B_0={r,s,x,y} and B_1=B_0 union {z}; the pivot i is removed in both. Let c=tanh(2 beta). In free q=2 FK on a tree, edges are independent with open probability c. On B_0 the two source arms are disjoint edges, so

\[
C_i(B_0;x,y)=c^2.
\]

On B_1 the induced color graph is the path x-r-z-s-y. The same source-to-neighbor connections require the two pendant edges open, and separation additionally requires that the two bridge edges not both be open. The alternative pairing cannot keep x and y separated on this path. Therefore

\[
\boxed{\;
C_i(B_1;x,y)=c^2(1-c^2)<c^2=C_i(B_0;x,y).
\ }
\tag{CR20}
\]

All four source/connector labels x,y,r,s are distinct. For the same positive source u=1_x+1_y, the ordered source sum gives
C_i^u(B_0)=2c^2 and C_i^u(B_1)=2c^2(1-c^2).
Adding the bridge creates a route that joins the two clusters and destroys the retained separated-pair event.

Thus C_i^u is not generally increasing in its allocation domain, and the complementary function cannot generally be declared decreasing. The example holds at every beta>0, including beta_c; it is a finite conditional-domain counterexample, not an asymptotic statement about the prescribed smooth source. It suffices to invalidate a general connector-monotonicity proof. No sign for CR16–CR17 or fixed-window lower mass follows from allocation FKG alone.

## 8. Research boundary

CR5–CR10 replace a chosen deterministic reveal order by an exact two-completion experiment and a positive random-priority integral. CR12–CR15 retain the original variance, source sums, outer-limit order and separation error. CR16–CR19 expose an explicit conditional loss term without assuming its sign or smallness. These are finite identities and sufficient geometric criteria; they do not prove their positive critical-scale premise.

The construction avoids a per-tuple one-hub packet budget because it never asserts such a decomposition. This does not prove that its collective value is large. It also does not use the failed paired reverse comparison isolated by the independent finite-line DI theorem: indirect conditional dependence is retained throughout CR5–CR18 rather than silently discarded.

The unresolved estimate is now concrete: find a deterministic source-scale pivot region for which the common-record two-completion connector mass, integrated over its actual reveal-density range, stays comparable to V_R^2; or prove an adequate bound for the explicit conditional loss in CR19. Neither a fixed t-window nor a graph-size-free amplitude is postulated as a conclusion. Original O1–O5 remain open.

All new identities are analytical finite probability calculations. No numerical test or extra primary correlation inequality is used.
