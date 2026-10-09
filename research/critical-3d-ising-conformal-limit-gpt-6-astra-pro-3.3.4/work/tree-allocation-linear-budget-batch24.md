# A trace-free original-allocation budget on arbitrary finite forests

Ising 3.3.4; audit_response; 2026-10-08 UTC. Scratch continuation after the frozen batch23 P/LC candidates. Author-stage analytic manuscript; no nonauthor PASS is claimed. No frozen manuscript, navigation, repository file or peer unit is changed.

For every finite ferromagnetic forest, arbitrary nonnegative source, and arbitrary finite observation with the prescribed normalization, this note proves
\[
 \boxed{A\le L_{\rm orig}\le2\delta.}                 \tag{T1}
\]
Here \(L_{\rm orig}\) is the linear projection gain in the original allocation law, whose covariance is \(c=G\circ G\). It is not the marked-sign output gain with the tilted covariance \(B\). An exact positive formula for \(L_{\rm orig}-\delta\) explains why a constant-one comparison fails even on trees. No comparison for graphs with cycles, in particular the critical cubic lattice, has been obtained.

## 1. The unchanged law and the sufficient linear comparison

Let \((V,E)\) be a finite forest with free zero-field Ising probability proportional to \(\exp(\sum_eJ_e\sigma_u\sigma_v)\), where \(0\le J_e<\infty\). Remove edges with zero coupling, so every remaining edge has \(0<t_e=\tanh J_e<1\). Let \(w\ge0\) be nonzero and define
\[
 X=\sum_vw_v\sigma_v,\quad C=EX^2>0,\quad h_i=EX\sigma_i,
 \qquad \delta=\frac{3C^2-EX^4}{2C^2}.
\]
For two independent original replicas let \(q_i=\sigma_i\tau_i\), with allocation marginal \(\mu\). Then
\[
 c_{ij}=E_\mu(q_iq_j)=G_{ij}^2,\qquad
 s_i=E_\mu(dq_i)=h_i^2/C,\quad
 d=E(XX'/C\mid q).                                  \tag{T2}
\]
These use the unweighted replica law. Finite spin full support gives full overlap support, so \(c\) is positive definite. For a deterministic observation set \(I\),
\[
 L_I=s_I^{\mathsf T}c_I^{-1}s_I
 =\sup_{\substack{a\ne0\\{\rm supp}(a)\subset I}}
 \frac{[E_\mu(d\sum_i a_iq_i)]^2}
      {E_\mu(\sum_i a_iq_i)^2}.                     \tag{T3}
\]
This is a projection norm of \(d\), not a hidden-bit explained fraction. Enlarging \(I\) gives \(L_I\le L_V=:L_{\rm orig}\).

Keep precisely the original admissibility condition
\[
 M=D_uc_ID_u\preceq I,\qquad u_i\ge0,\qquad
 A=\sum_{i\in I}u_i^2s_i^2.
\]
The contraction bound is equivalent to \(c_I^{1/2}D_u^2c_I^{1/2}\preceq I\), by equality of the nonzero singular-value squares of \(D_uc_I^{1/2}\) and its transpose. Thus \(D_u^2\preceq c_I^{-1}\), and
\[
 A\le L_I\le L_{\rm orig}.                           \tag{T4}
\]
No optimal choice of \(u\), restriction on the signs of the auxiliary \(a\), or infinite covariance inverse is used. The rest of the proof bounds the all-vertex quantity on a tree, without any observation-count restriction.

## 2. Exact tree potentials and covariance precision

First consider one connected tree. The root spin is fair and the edge products \(\sigma_u\sigma_v\) are independent with means \(t_e\). This follows directly by changing variables in the zero-field Hamiltonian. Therefore
\[
 G_{ij}=\prod_{e\in[i,j]}t_e,\qquad
 c_{ij}=\prod_{e\in[i,j]}t_e^2.                      \tag{T5}
\]
For an oriented edge \(u\to v\), let \(V_{u\to v}\) be its u-side after deletion and define
\[
 F_{u\to v}=\sum_{x\in V_{u\to v}}w_x
                   \prod_{e\in[u,x]}t_e\ge0,\qquad
 F_{u\to v}=w_u+\sum_{\substack{z\sim u\\z\ne v}}
                      t_{uz}F_{z\to u}.             \tag{T6}
\]
For \(e=uv\), put \(a=F_{u\to v}\), \(b=F_{v\to u}\), \(t=t_e\). Then
\[
 h_u=a+tb,\qquad h_v=b+ta.                           \tag{T7}
\]
Cavity potentials may be zero; the formulas need no division by them.

Root the tree at \(r\), with oriented parent-child edges \(p\to v\). The inverse covariance form is
\[
 z^{\mathsf T}c^{-1}z
 =z_r^2+\sum_{p\to v}
              \frac{(z_v-t_{pv}^2z_p)^2}{1-t_{pv}^4}.
                                                               \tag{T8}
\]
For a direct linear-algebra proof, construct a centered Gaussian vector with root variance one and transitions \(Z_v=t_e^2Z_p+\sqrt{1-t_e^4}\,\varepsilon_v\), using independent standard Gaussian innovations. Its covariance is exactly the matrix \(c\) in T5, and its density gives T8. This verifies the matrix inverse; it does not replace the actual allocation probability.

Applying T8 to the vector with coordinates \(h_v^2\) gives
\[
 C^2L_{\rm orig}
 =h_r^4+\sum_{p\to v}
       \frac{(h_v^2-t_e^2h_p^2)^2}{1-t_e^4}.         \tag{T9}
\]

## 3. The original fourth deficit by exact cavity differentiation

Give vertex x the external field \(z w_x\), with scalar parameter z. On a finite tree its exact cavity field is
\[
 H_{u\to v}(z)=zw_u+
 \sum_{\substack{a\sim u\\a\ne v}}
   \operatorname{atanh}[t_{ua}\tanh H_{a\to u}(z)].
\]
The complete field \(H_u\) includes every neighbor; the actual magnetization is \(\tanh H_u\). These are finite analytic odd functions near zero, with first derivatives \(F_{u\to v}\) and \(h_u\). The local expansion is
\[
 \operatorname{atanh}(t\tanh x)
 =tx-\frac{t(1-t^2)}3x^3+O(x^5).                   \tag{T10}
\]
Accordingly
\[
 H_{u\to v}'''(0)=\sum_{\substack{a\sim u\\a\ne v}}
 \big[t_{ua}H_{a\to u}'''(0)
       -2t_{ua}(1-t_{ua}^2)F_{a\to u}^3\big].
\]
Unroll this finite recursion. A cubic contribution entering edge \(u\to v\) is \(-2t_e(1-t_e^2)F_{u\to v}^3\), and it propagates to a vertex x on the v-side with the product of edge tangents along \([v,x]\). Contracting over x with the unchanged source weights gives exactly \(F_{v\to u}\). The final outer tanh at vertex u contributes \(-2h_u^3\). Finally,
\(\kappa_4(X)=\sum_u w_u[\tanh H_u(z)]'''|_{z=0}\).
These observations prove the exact identity
\[
 \boxed{\delta C^2=\mathcal S+\mathcal Q,}           \tag{T11}
\]
\[
 \mathcal S=\sum_uw_uh_u^3\ge0,\qquad
 \mathcal Q=\sum_{\{u,v\}\in E}t_e(1-t_e^2)
 \big(F_{u\to v}^3F_{v\to u}
      +F_{v\to u}^3F_{u\to v}\big)\ge0.
\]
Each oriented edge contribution occurs once. This is the actual fourth cumulant of the original source, not a postulated function of c. Nonnegativity uses the nonnegative source weights. No stronger signed-source assertion is made.

## 4. A rooted telescope and the exact positive gain excess

For parent p and child v put \(a=F_{v\to p}\), \(b=F_{p\to v}\), \(t=t_e\), so \(h_v=a+tb\), \(h_p=b+ta\). The cavity recursion gives
\[
 w_r=h_r-\sum_{v:\,p(v)=r}t_{rv}F_{v\to r},\qquad
 w_v=F_{v\to p(v)}-\sum_{x:\,p(x)=v}t_{vx}F_{x\to v}.
\]
Substituting in the definition of S telescopes:
\[
 \mathcal S=h_r^4+
        \sum_{p\to v} a(h_v^3-t h_p^3).
\]
Individual edge terms in this last display can be negative. Positivity is used only in S's original definition in T11, not in this telescope.

Adding Q edge by edge and expanding gives
\[
 a[(a+tb)^3-t(b+ta)^3]
   +t(1-t^2)(a^3b+ab^3)
 =(1-t^4)a^4+4t(1-t^2)a^3b.
\]
Hence
\[
 \delta C^2=h_r^4+\sum_{p\to v}
       [(1-t_e^4)a^4+4t_e(1-t_e^2)a^3b].            \tag{T12}
\]
This is a second, entirely nonnegative rooted representation of the same deficit.

On the other hand, the corresponding term of T9 is
\[
 \frac{(h_v^2-t^2h_p^2)^2}{1-t^4}
 =\frac{1-t^2}{1+t^2}a^2[(1+t^2)a+2tb]^2
\]
\[
 =(1-t^4)a^4+4t(1-t^2)a^3b
    +\frac{4t^2(1-t^2)}{1+t^2}a^2b^2.
\]
Comparison with T12 proves
\[
 \boxed{
 L_{\rm orig}=\delta+\mathcal R/C^2,\qquad
 \mathcal R=\sum_{\{u,v\}\in E}
 \frac{4t_e^2(1-t_e^2)}{1+t_e^2}
             F_{u\to v}^2F_{v\to u}^2\ge0.}         \tag{T13}
\]
The final R is independent of the chosen root. It is a genuine original-law identity.

For every edge, \(a^3b+ab^3\ge2a^2b^2\) and \(2t/(1+t^2)\le1\), so
\[
 \frac{4t^2(1-t^2)}{1+t^2}a^2b^2
 \le2t(1-t^2)a^2b^2
 \le t(1-t^2)(a^3b+ab^3).
\]
Thus \(\mathcal R\le\mathcal Q\). Together with T11 and T13 this yields
\[
 \boxed{\delta\le L_{\rm orig}
       \le2\delta-\mathcal S/C^2\le2\delta.}         \tag{T14}
\]
The factor 2 is sufficient here; its optimality is not claimed. No uniform lower bound for S as a fraction of \(\delta C^2\) has been proved in this note.

## 5. Forests and the actual weak logistic channel

For a forest, components are independent and spin-flip symmetric. Let \(C_B\) be their source variances, \(p_B=C_B/C\), and omit source-free components. Fourth cumulants add and c is block diagonal:
\[
 \delta=\sum_Bp_B^2\delta_B,\qquad
 L_{\rm orig}=\sum_Bp_B^2 L_B.
\]
Applying T14 componentwise proves T1. Equivalently, T11 and T13 can be summed with the global C. The number and sizes of source-bearing components play no role.

For A>0 use exactly the peer LD aligned statistic and actual bit kernel,
\[
 T=A^{-1/2}\sum_{i\in I}u_i^2s_iq_i,\qquad
 P(Y=y\mid q)=\frac{1+y\tanh(\theta T)}2.
\]
The credited all-theta odd-tail upper bound is \(b_\theta=E[d\tanh(\theta T)]\le\theta\sqrt A\), and the exact source posterior identity is
\(\operatorname{Cov}(f,g\mid Y=y)=b_\theta^2-\delta\).
Consequently the tree result implies
\[
 b_\theta^2\le2\theta^2\delta,\qquad
 \operatorname{Cov}(f,g\mid Y=y)\le(2\theta^2-1)\delta.
                                                               \tag{T15}
\]
Every \(0\le\theta\le1/\sqrt2\) is paid. In particular, for the prescribed \(\theta=1/3\),
\[
 \boxed{\delta\ge A/2,\qquad
 \operatorname{Cov}(f,g\mid Y=y)\le-7\delta/9.}       \tag{T16}
\]
This holds at both outputs, for arbitrarily many observations within one connected tree and arbitrary nonnegative source. It asserts no posterior FKG property after the bit. At A=0 the normalized T is undefined; the numerical inequality remains valid, and one may skip the channel or separately use an independent fair bit.

## 6. Exact dimer calibration and the two different covariance laws

Take n independent dimers, common tangent \(t\in(0,1)\), and unit source weight at every endpoint. Direct moments give
\[
 C=2n(1+t),\quad h_i=1+t,\quad s_i=\frac{1+t}{2n},
 \quad \delta=\frac{1+3t}{2n(1+t)}.
\]
Each block of c is \(\left(\begin{smallmatrix}1&t^2\\t^2&1\end{smallmatrix}\right)\). Therefore
\[
 L_{\rm orig}=\frac{(1+t)^2}{2n(1+t^2)},\qquad
 \frac{L_{\rm orig}}{\delta}
 =\frac{(1+t)^3}{(1+t^2)(1+3t)}.                    \tag{T17}
\]
Uniform strengths \(u_i^2=1/(1+t^2)\) are admissible and attain \(A=L_{\rm orig}\). At n=4,t=1/3,
\[
 A=L_{\rm orig}=\frac15,\qquad
 \delta=\frac3{16},\qquad L_{\rm orig}/\delta=\frac{16}{15}.
\]
Thus even A≤δ fails in an actual finite forest. The dimension-free constant in T1 survives. These fractions were calculated algebraically, not by a new model sweep.

The old AR marked-output gain instead uses
\(B_{ij}=G_{ij}E(X^2\sigma_i\sigma_j)/C\),
the covariance under output density m relative to the original allocation. Its optimum on this same fixture is 4/21, as the frozen AR calculation states. The numbers 1/5 and 4/21 differ because the laws differ. The new task initially cited the marked 4/21 calibration while proposing the original-c comparison; this distinction was noticed and explicitly clarified with the coordinator before the tree derivation. No frozen AR statement or bytes need correction. Its marked counterexample alone is not used to fix any original-c constant.

## 7. Fixed-source limits and the precise missing loop estimate

All statements above are finite, with no uniform restriction on source size, observation size, degree or number of edges. The finite-moment inequality δ≥A/2 also passes through a specified free exhaustion of a locally finite forest, first with fixed finite source and observation and then with a fixed summable source by uniform source-sum truncation. This refers to that forest state, not the actual critical cubic state. A is handled as a finite-observation quantity before taking limits, so no infinite inverse c^-1 is needed.

On a graph with cycles, spin edge products have constraints; G is not a single-path product; c^-1 need not have T8; and the displayed cavity recursion is not an exact magnetic equation. A spanning tree would change the source potentials and the covariance. No inequality controlling that change in the direction required for A/δ has been proved.

The missing general step is explicit: on trees the same-law fourth-deficit decomposition S+Q pays the exact positive covariance-energy excess R. On a loopy graph neither a substitute same-law decomposition nor a bound for its extra term has been obtained. One cannot assume a cavity equation for the cubic lattice, monotonicity of c^-1 under adding edges, or transfer the tree source moments to the original loopy graph.

This is a trace-free subclass at unrestricted tree size. It improves the previous component-trace restriction, but gives no uniform positive critical cubic deficit, no fixed-power scaling limit and no full conformal covariance.

## 8. Source, development and execution record

The original definitions, normalization, source identity and legal logistic channel were read in full in peer 3.3.6's LD manuscript and complete review at ref 3a3508a4335e81173eb42b3517cce6b2e4fddad2:

- work/low-dimensional-allocation-observation.md: blob ed194ba400bf7c06c066bc410acaeb54f579e547; SHA256 dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c.
- msg/low-dimensional-allocation-observation-review.md: blob 254be039e38eb60fa86a166ad50705645ed53182; SHA256 c530163219316278feabaf25df0a8aa4f1b92a60730b1e44143d623fb48b2fee.

That complete earlier read is recorded in the frozen own stage1 note and is reused, not presented as a new full ancestor audit. The later peer LC main and complete review were freshly read in full for the frozen attribution supplement at ref 2911734ca52016ba281a9bffcff7610f74f48825:

- work/batch10-logistic-source-covariance.md: blob 0edc05aa54b570630add700f08c48fe1f7fea372; SHA256 2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97.
- msg/batch10-logistic-source-review.md: blob d78d37230d9e72af2e271f571205e5177d7d64e4; SHA256 9413d8e2ef20216b6898c5f8df3d9def588569716c48fc63b000edd95dc2353b.

All four paths are under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/. Peer LC23 already proves the all-strength upper bound used in T15. No novelty is claimed here for it, the single-pin inequality, source-dominance theorem, or the peer long-path stronger-candidate counterexample. The tree theorem T11–T14 is the new candidate input.

Own LO was reopened in sections 1–6 and the beginning of its source table; own LL was reopened in sections 1–4 through LL16 and the opening next sentence. They were used to distinguish original c from marked B, not as new premises for the tree theorem. No DSS, Schur, critical spatial estimate or higher signed-probe inequality enters T11–T14. The old AR value is a retained reviewed calibration; the original-c value is derived here.

Peer 3.3.1 P26 was read only in its report's allocation-interface/limitation sections. Its linked QL proof and full review were not read and supply no input. A public search for tree-diagram lower bounds returned abstract/bibliographic leads; none was adopted, and no primary-paper theorem review is claimed from that search.

No mathematical program, symbolic-algebra program, new screen, simulation or old checker was run. All tree identities and the dimer fractions were derived analytically. An invalid rg expression and an attempted read of a nonexistent guessed own-file name were navigation failures only, followed by valid discovery/reads. One attempted initial manuscript patch was rejected before writing because of a missing patch-line prefix; the present file is the first successfully written manuscript. These are not mathematical runs.

The coordinator assigned the general trace-free question and accepted the law distinction. The tree mechanism and formulas were developed by audit_response, then sent to the coordinator as author results. Those exchanges are not independent review. No improvement of the factor 2 or extension beyond forests is asserted.

