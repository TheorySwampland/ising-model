# Actual boundary parity and vacuum two-edge cuts

2026-10-09 UTC. Ising 3.3.2. Authors: batch85_global_frontier and root. This is a complete author manuscript, not an independently reviewed theorem. Source checkpoint: 1b13e762a9e22e6ad3301324844fcd07a5fa73c1. The original critical free nearest-neighbor Z3 non-Gaussian full conformal scaling-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-actual-boundary-parity-completion.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The concrete result is an exact probability representation of FBR's actual domain-completion cost, together with a same-law vacuum two-edge-cut representation of every distinct-edge covariance in NBB's interpolation. The probability representation uses two sourceless currents on H and S=A minus K and a finite parity-feasibility event. It keeps the four-point cancellation and has a genuine fixed-box infinite-exterior limit. The supplied sufficient criterion counts parity obstructions under the original FK root-mass law and these conditional current laws; its required scale-uniform estimate is not proved here. Tree, cycle and induced-cubic cactus calculations show both strict cancellation and the limit of what the identities alone imply.

The first author developed both representations and the fixed-coordinate limit. Root independently reconstructed the switching, insertion, Eulerian-cut argument, unequal-domain coloring count and interpolation coefficients, and clarified the source credit and original-target boundary. These are shared author contributions, not independent review votes.

## 1. Finite graph conventions and the elementary coloring fact

Let H be a finite simple graph, with finite positive real couplings j_e that already include inverse temperature, and zero external field. A subset U of its vertices always carries the induced graph, with the same couplings on retained edges and free boundary. Currents on a smaller induced graph are extended by zero. Write tau_e=sigma_a sigma_b for e={a,b}. Define
\[
 w_U(n)=\prod_{e\in E(U)}\frac{j_e^{n_e}}{n_e!},\qquad
 Z_U^B=\sum_{\partial n=B}w_U(n),\qquad Z_U=Z_U^\varnothing,
 \qquad {\bf P}_U^B(n)=\frac{w_U(n){\bf1}_{\{\partial n=B\}}}{Z_U^B}.
 \tag{ABP1}
\]
The probability is used only when its denominator is positive. An isolated vertex contributes one to Z_U. Taylor expansion followed by summing spins gives Z_U=2^{-|U|}Z_U^{spin}, and G_U(B)=Z_U^B/Z_U for an even source set B. Infeasible sources have the undivided sum zero. The finite identities below extend to zero couplings by deleting those edges or by continuity. No spatial bound from the original translation-invariant critical state is assigned to these general graphs.

Regard an integer current M as a multigraph with M_e distinguishable copies of each edge. For a multigraph on a fixed vertex set S, let m be its number of copies and c its number of connected components, including isolated vertices. The number of subsets of the copies with prescribed odd-degree set Q is
\[
 \#\{\eta\subset M:\partial\eta=Q\}
 ={\bf1}_{\{|Q\cap C|\ {\rm even\ for\ every\ component}\ C\}}
       2^{m-|S|+c}.
 \tag{ABP2}
\]
If S is empty, the right side is one. To prove this, work over F2. The incidence matrix on a connected component has rank |C|-1: its columns have even total parity, while the columns of a spanning tree generate every even vertex vector. A forest with one spanning tree per component therefore gives rank |S|-c. Feasible affine fibers all have dimension m-|S|+c. This proof includes parallel copies and isolated vertices.

This is standard switching/affine-feasibility counting. In particular, it is the same counting principle already used in the legacy FK parity-cut transfer note, not a newly claimed binary-rank theorem.

## 2. A probability for the overlapping-domain partition ratio

Fix K subset A subset H, and put S=A minus K and D=H minus A. Sample independently n^(1) with law P_H^empty and n^(2) with law P_S^empty. Put M=n^(1)+n^(2). All coupling restrictions are the actual ones in ABP1. Define the following event:
\[
 \begin{split}
 {\cal E}_{A,K}(M)=\{&
 M_e=0\text{ for every }e\in E(K,D),\\
 &\sum_{s\in C,\ d\in D:\{s,d\}\in E(H)}M_{\{s,d\}}
             \text{ is even for every component }C\text{ of }M[S]\}.
 \end{split}
 \tag{ABP3}
\]
Here M[S] retains all vertices of S, including its isolated vertices; edge multiplicities, not only occupied-edge indicators, determine the displayed parity. Equivalently, put Q(M)={s in S: the total M-count from s to D is odd}; every M[S] component must contain an even number of Q(M) vertices. This definition permits disconnected S and D.

The exact finite identity is
\[
 \boxed{\quad
 p_A^H(K):=({\bf P}_H^\varnothing\otimes{\bf P}_S^\varnothing)
                   ({\cal E}_{A,K})
       =\frac{Z_A Z_{H\setminus K}}{Z_H Z_S}.
 \quad}
 \tag{ABP4}
\]
It is valid for arbitrary K subset A; when subsequently interpreted as an FK root-set completion cost, K is restricted to the positive support of that FK law.

For a full proof, fix the total multigraph M in both numerator and denominator of the ratio in ABP4. Its total degree is even everywhere. Factor out w_H(M). Assigning distinguishable copies to two colors supplies exactly the binomial factors that turn this weight into w(n^(1))w(n^(2)); thus counting labeled colorings is equivalent to summing the original factorial weights.

In the denominator Z_H Z_S, every copy outside E(S) must have color 1. Color 2 is an even subgraph inside M[S]. By ABP2 its number of choices is 2^{m_S-|S|+c(M[S])}, where m_S counts copies internal to S. The choice with color 2 empty always exists; color 1 then has even degree because M does.

In the numerator Z_A Z_{H minus K}, a copy on a K--D edge cannot be assigned either color, so the count is zero if any such copy exists. Otherwise all copies internal to K or from K to S have color 1; all copies internal to D or from D to S have color 2. The color-2 parity constraint at each D vertex is already satisfied by the even total degree of M, since there are no K--D copies. There are no color-2 copies at K. On S, color 2 must have odd-degree set Q(M). By ABP2 this has exactly the same number of choices as in the denominator if every M[S] component has even Q(M) parity, and no choices otherwise. Color 1 is then even as well.

Consequently the numerator count for each fixed M is exactly the denominator count times the indicator in ABP3. Nonnegative summation over M proves ABP4. This proof does not apply an equal-domain switching statement to unequal domains without tracking the forced colors. The ordinary spin partitions give the same ratio because |A|+|H minus K|=|H|+|S|, so all powers of two cancel.

## 3. Binding to the actual FK completion cost

For a positive-support FK root set K in A, FBR5 gives its actual completion density in H:
\[
 e^{-L_A^H(K)}
   =e^{-d_A^H(K)}\frac{Z_A Z_{H\setminus K}}{Z_H Z_{A\setminus K}},
 \qquad
 d_A^H(K)=\sum_{e\in E(K,H\setminus A)}j_e.
 \tag{ABP5}
\]
The exponential edge factor is essential. Combining the already proved FBR identity with ABP4 yields
\[
 \boxed{\quad
 L_A^H(K)=d_A^H(K)-\log p_A^H(K).
 \quad}
 \tag{ABP6}
\]
In the original application A=B_T, j_e=beta_c and H is a genuine finite outer free box containing every nearest neighbor of B_T. Then d_A^H(K)=beta_c N_T(K), where N_T is exactly NBB's full-lattice count of outer crossing edges incident to K. Thus the finite mixed-response integral in NBB9 is precisely -log p_A^H(K). This identifies its exact nonnegative remainder, not its failed GG upper budget.

A simple event also checks strict positivity and the surface bound. If every count of n^(1) on the cut from A to H minus A is zero, then ABP3 holds regardless of n^(2). Removing those couplings in ABP1 gives
\[
 p_A^H(K)\ \ge\
 {\bf P}_H^\varnothing(n_e=0\text{ for every }e\in\partial_H A)
 =\frac{Z_H(j|_{\partial_H A}=0)}{Z_H(j)}
 \ge \exp\!\left(-\sum_{e\in\partial_H A}j_e\right)>0.
 \tag{ABP7}
\]
The last inequality follows by writing the ratio as the full spin expectation of exp(-sum_cut j_e tau_e), and using tau_e<=1. It is the familiar surface-sized estimate, not a scale-uniform payment. In particular, ABP6 is finite and well defined on every allowed finite set.

## 4. A finite-coordinate event survives the outer-box limit

Now use only the original beta=beta_c nearest-neighbor zero-field free model on Z3. Fix T and K in the actual positive support of the free FK root set in A=B_T. Let H increase through genuine free outer boxes containing A and all its nearest neighbors. S=A minus K is fixed and finite.

The event in ABP3 depends only on the counts inside S and on the finitely many edges from A to its complement. In particular, the components being tested are components of M[S], not components of the full current in H. After H contains the nearest neighbors of A, its rule is identical in all H. It is a finite-coordinate event, even though each count can be arbitrarily large.

Here is a direct local-limit justification that does not assume stochastic monotonicity of whole currents. For any fixed finite edge set F and z_e in [0,1], the current generating function is
\[
 {\bf E}_H^\varnothing\prod_{e\in F}z_e^{n_e}
 =\frac{Z_H(j_e z_e:e\in F)}{Z_H(j)}
 =\left\langle\exp\!\left(\sum_{e\in F}j_e(z_e-1)\tau_e\right)
                                                   \right\rangle_H,
 \qquad
 {\bf E}_H^\varnothing\sum_{e\in F}n_e
       =\sum_{e\in F}j_e\langle\tau_e\rangle_H
       \le\sum_{e\in F}j_e .
 \tag{ABP8}
\]
The first equality follows directly from the current weights; the second is a finite spin partition ratio. The right expectation is a bounded local spin observable, so the established free spin limit supplies its limit. The final bound gives tightness on the countable space N^F. Every subsequential limit has that same generating function; uniqueness of a discrete multivariate generating function identifies it. Convergence is in total variation: restrict to a finite set of count vectors carrying uniformly arbitrarily high probability, then use pointwise convergence there. Consistency for different F gives the usual local current law, denoted here by P_infty^empty.

The second current remains on the genuine finite induced graph S and is independent of the first. Total variation on the needed finite coordinates passes the probability of ABP3, without requiring its full-current connectivity to be continuous. Therefore
\[
 p_T(K):=({\bf P}_\infty^\varnothing\otimes{\bf P}_{B_T\setminus K}^\varnothing)
                  ({\cal E}_{B_T,K})
       =\lim_{H\uparrow{\mathbb Z}^3}p_{B_T}^H(K)>0,
 \qquad
 \boxed{\ L_T(K)=\beta_c N_T(K)-\log p_T(K),\
         {\cal C}_T(K)=-\log p_T(K).\ }
 \tag{ABP9}
\]
Strict positivity follows from the uniform-in-H bound ABP7, with T fixed. FBR19--21 already supplies the actual FK completion-ratio limit L_T, and NBB9--10 supplies its mixed-response integral; ABP9 identifies those same objects. No infinite partition quotient is assigned a value. The limit is taken separately for each fixed T,K before any scale limit. The FK law in B_T has finitely many possible K, so any bounded average over that law also passes at fixed T.

## 5. The exact distinct-edge covariance as a vacuum two-edge-cut probability

This section again concerns a finite graph with arbitrary finite positive couplings j and zero field. It uses two independent currents on that same graph, in contrast to the H-plus-S experiment of ABP4. For distinct edges e={a,b} and f={c,d}, put A_e={a,b}, A_f={c,d}, and D_ef=A_e symmetric-difference A_f. Shared vertices between distinct edges are allowed.

The usual finite switching count gives
\[
 G(A_e)G(A_f)
   =G(D_{ef})\,{\bf P}^{D_{ef},\varnothing}(c\leftrightarrow d),
 \qquad
 {\rm Cov}_j(\tau_e,\tau_f)
   =G(D_{ef})\,{\bf P}^{D_{ef},\varnothing}(c\not\leftrightarrow d).
 \tag{ABP10}
\]
For clarity, at a fixed total multigraph with total source D_ef, its color-2 source class A_f has the same number of colorings as its empty-source class exactly when c,d lie in the same total component, by ABP2. This proves the first equality directly with the factorial weights; subtracting it from G(D_ef) proves the second. If Z^{D_ef}=0, use the undivided zero sum rather than an undefined sourced law.

Insert one copy of e and one copy of f into the first current in that undivided second sum. It becomes sourceless. Since e and f are distinct, the factorial identity is n_e n_f w(n)=j_e j_f w(n-1_e-1_f). With N=n^(1)+n^(2) under two independent sourceless currents on the same graph, this yields
\[
 j_e j_f\,{\rm Cov}_j(\tau_e,\tau_f)
  ={\bf E}^{\varnothing,\varnothing}_j
     \left[n^{(1)}_e n^{(1)}_f\,
       {\bf1}_{\{c\not\leftrightarrow d\
                    {\rm in}\ N-{\bf1}_e-{\bf1}_f\}}\right].
 \tag{ABP11}
\]
The summand is defined as zero unless n^(1)_e and n^(1)_f are both at least one, so no negative multiplicity is used.

On a nonzero summand let U be the component of c after the two selected copies are removed. The removed f copy crosses from U to its complement. Every cut of the original sourceless total multigraph N has even total multiplicity. The only other possibly removed crossing copy is e, so e also crosses that cut. No copy of either edge can remain across it. It follows that N_e=N_f=1 and the displayed polynomial factor is one.

Conversely, define
\[
 {\cal P}_{ef}(N)=
 \{N_e=N_f=1,\quad c\not\leftrightarrow d
                  \text{ in }N-{\bf1}_e-{\bf1}_f\}.
 \qquad
 \boxed{\quad
 j_e j_f\,{\rm Cov}_j(\tau_e,\tau_f)
       =\tfrac12{\bf P}^{\varnothing,\varnothing}_j({\cal P}_{ef}).
 \quad}
 \tag{ABP12}
\]
On this event the two unique copies lie on the same two-edge cut. Each individual current has even cut parity, so the copies must have the same color. Exchanging the two current colors maps the possibility that both are in color 1 bijectively to both being in color 2 and preserves their joint law. Thus ABP11 is exactly one half of the event probability, proving ABP12. This argument also proves that the event is symmetric in e,f and does not rely on all four endpoints being distinct.

The diagonal is a different identity. Switching with two equal two-point sources gives
\[
 G(a,b)^2={\bf P}^{\varnothing,\varnothing}_j(a\leftrightarrow b),
 \qquad
 {\rm Var}_j(\tau_e)=1-G(a,b)^2
   ={\bf P}^{\varnothing,\varnothing}_j(a\not\leftrightarrow b).
 \tag{ABP13}
\]
ABP12 is never used with e=f. These formulas retain the actual truncated edge correlation, including the cancellation between the two cross-pair products and kappa_4 in NBB27; none replaces that covariance by the original full-lattice GG majorant.

## 6. Exact substitution in NBB, including common edges

Fix K in the positive FK support inside A=B_T, and let O=partial_E B_T and B=partial_E K be NBB's two full-lattice cuts. H is a finite outer free box containing all their endpoints. Write beta=beta_c throughout this section. The actual same-law couplings of NBB are
\[
 j_g(t,u;K)=\beta\,t^{{\bf1}_{\{g\in O\}}}
                         u^{{\bf1}_{\{g\in B\}}},\qquad
 J_f(t)=\beta\,t^{{\bf1}_{\{f\in O\}}}\quad(f\in B),
 \qquad 0<t,u\le1 .
 \tag{ABP14}
\]
All other edges, including edges internal to K, keep coupling beta. In particular, j_f=u J_f(t). NBB's finite mixed-response integral is the integral of sum_{e in O,f in B} beta J_f(t) Cov_{H,t,u;K}(tau_e,tau_f).

Let r^H_ef(t,u;K) be the probability of ABP12 under two independent sourceless currents on H, both with exactly the couplings ABP14. Let V^H_e(t,u;K) be the corresponding spin variance of tau_e. Dividing ABP12 by the actual positive couplings gives the exact decomposition
\[
 \begin{split}
 {\cal C}_T^H(K)
 ={}&\beta^2\int_0^1\!\!\int_0^1
          t\sum_{e\in O\cap B}V_e^H(t,u;K)\,du\,dt\\
 &+\frac12\int_0^1\!\!\int_0^1
        \frac{\displaystyle\sum_{e\in O\setminus B}\sum_{f\in B}
                       r_{ef}^H(t,u;K)}{tu}\,du\,dt\\
 &+\frac12\int_0^1\!\!\int_0^1
        \frac{\displaystyle\sum_{e\in O\cap B}
                              \sum_{f\in B,\ f\ne e}
                       r_{ef}^H(t,u;K)}{tu^2}\,du\,dt .
 \end{split}
 \tag{ABP15}
\]
Indeed beta J_f(t)/(2j_ej_f)=1/(2tu) for e outside B, and equals 1/(2tu^2) for e in B. The factor t attached to the diagonal comes from J_e(t)=t beta on a common edge. This tracks the common cut explicitly and does not replace its derivative by beta.

For any ferromagnetic finite graph, deleting the single coupling j_e first gives G_e=(tanh j_e+g_0)/(1+tanh j_e g_0), where g_0 is that edge's endpoint correlation in the edge-deleted graph. The first GKS inequality, or the positive current expansion, gives g_0>=0. Therefore G_e>=tanh j_e, and the common-edge diagonal has the uniform bound
\[
 0\le\beta^2\int_0^1\!\!\int_0^1t V_e^H(t,u;K)\,du\,dt
 \le\beta^2\int_0^1\!\!\int_0^1
                  t\,{\rm sech}^2(ut\beta)\,du\,dt
 =\log\cosh\beta .
 \tag{ABP16}
\]
Consequently L_A^H(K) is at most (beta+log cosh beta) N_T(K) plus the two nonnegative off-diagonal integrals in ABP15. The direct beta term is still required.

The apparent singular factors in ABP15 do not license estimates obtained by replacing an event probability with one near the axes. The formula is used for t,u>0 and interpreted on [0,1]^2 through the original covariance integrand. GKS and Cauchy--Schwarz for the two bounded energy variables give 0<=Cov<=1, so ABP12 implies r^H_ef<=2j_ej_f. Thus each weighted probability term in ABP15 is bounded by the original coefficient beta J_f(t)<=beta^2. All finite sums and integrals are finite; values on t=0 or u=0 may be assigned by the original continuous finite-spin covariance. No division by a zero coupling is made.

For fixed T,K,t,u>0 the finite weakened-coupling spin moments have NBB's actual free outer-box limits. Define only the numerical limits
\[
 r_{ef}^{\,*}(t,u;K)
   :=\lim_{H\uparrow{\mathbb Z}^3}r_{ef}^H(t,u;K)
    =2j_e(t,u;K)j_f(t,u;K)\,
          {\rm Cov}_{\infty,t,u;K}(\tau_e,\tau_f).
 \tag{ABP17}
\]
The original bounded covariance integrands and the fixed finite edge lists justify dominated convergence in ABP15. This passes it to C_T(K). Unlike ABP3, the full-graph event P_ef is not a finite-coordinate event. No identification of ABP17 with the probability of a global two-edge-cut event in an infinite pair of currents is needed or asserted.

If K has no edge directly to the complement of B_T, then O intersect B is empty and the formula simplifies to
\[
 {\cal C}_T(K)
 =\frac12\int_0^1\!\!\int_0^1\frac1{tu}
       \lim_{H\uparrow{\mathbb Z}^3}
       {\bf E}_{H,t,u;K}^{\varnothing,\varnothing}
           \sum_{e\in O,\ f\in B}{\bf1}_{{\cal P}_{ef}}\,du\,dt .
 \tag{ABP18}
\]
This is an exact canceled-current formula with the fixed-K, then outer-limit, then scale order. ABP9 gives the more compact probability representation using the different H-plus-S pair. The two experiments have been related by their common exact cost, not identified as the same current law.

## 7. A concrete same-law criterion under the FK root-mass bias

Use the actual original critical free FK-Ising law. Fix one c>=max(16,2C_B), where FBR24 supplies delta_{R,T}<=C_B R/T, and take T=cR with the existing lattice-cube convention. Constants below may depend on this single fixed c. Let K_T be the free FK root set in B_T, and define
\[
 W_R(K)=|K\cap B_R|,\qquad
 \chi_{R,T}^{\rm f}=E_{\phi_T^{\rm f}}W_R(K_T),\qquad
 \nu_{R,T}^{\rm f}(dK)=
       \frac{W_R(K)}{\chi_{R,T}^{\rm f}}\phi_T^{\rm f}(K_T\in dK).
 \tag{ABP19}
\]
These are hard-box root masses, not the Gaussian spin source and not squared cluster masses. Every K drawn here belongs to NBB's positive root-set support.

Define the joint probability law J_{R,T} by first drawing K with law nu_{R,T}^f, then drawing an independent original infinite vacuum current n^(1), and, conditionally on K, an independent finite vacuum current n^(2) on S=B_T minus K. The second current's domain depends on K; it is not replaced by a full-domain current or a current drawn before K without adjustment. All conditional events below use ABP3 at this same K.

ABP9 immediately gives the exact averaged identity
\[
 \Lambda_{R,T}:=E_{\nu_{R,T}^{\rm f}}e^{-L_T(K)}
   =E_{{\cal J}_{R,T}}\!
       \left[e^{-\beta_c N_T(K)}{\bf1}_{{\cal E}_{B_T,K}}\right].
 \tag{ABP20}
\]
At fixed T the construction is equivalently the limit of the corresponding finite-H joint experiments, by Section 4.

For a realization of K and its two currents, let I_dir be one if some M-count on a K-to-outside-B_T edge is positive, and zero otherwise. Let O_odd be the number of components of M[S] with odd total M-count toward outside B_T. Define
\[
 {\cal B}_{A,K}(M)
    =I_{\rm dir}+(1-I_{\rm dir})\,\frac{O_{\rm odd}}2,
 \qquad
 0\le{\bf1}_{{\cal E}_{A,K}^{\,c}}\le{\cal B}_{A,K}(M).
 \tag{ABP21}
\]
This is an obstruction count, not NBB's old deterministic GG budget. To prove the inequality, on I_dir=0 sum the even current degrees over the finite vertex set A: its total crossing multiplicity is even. Since there are no K--D counts, the total S--D multiplicity is even, so O_odd is even. If the parity test fails it is at least two. If I_dir=1, failure is certain and the displayed obstruction count is one. This argument works directly in the local infinite-current law because the even-degree constraint at each of the finitely many A vertices survives the local limit. The count is bounded by max(1,|S|/2) for fixed A.

Here is an explicit sufficient condition. Suppose that on a specified family of original scales there are fixed p_0>0, epsilon in (0,1], an integer n_0>=0, and measurable root-set sectors Gamma_R such that
\[
 \nu_{R,T}^{\rm f}(\Gamma_R)\ge p_0,\qquad
 N_T(K)\le n_0\quad(K\in\Gamma_R),\qquad
 E_{{\cal J}_{R,T}}\!
   \left[{\cal B}_{B_T,K}(M)\mid K\in\Gamma_R\right]
      \le1-\epsilon .
 \tag{ABP22}
\]
All three requirements are hypotheses. In particular, the sector's mass, the number of direct crossing edges, and the obstruction estimate must be proved for this original mass bias and these actual conditional current laws. One cannot choose c=c_R tending to infinity while retaining constants asserted only for fixed c.

By ABP21, E[p_T(K) | K in Gamma_R]>=epsilon. Since 0<=p_T(K)<=1, its conditional probability of being at least epsilon/2 is at least epsilon/(2-epsilon): if that probability is q, its mean is at most q+(1-q)epsilon/2. Hence
\[
 \begin{split}
 \Lambda_{R,T}&\ge p_0 e^{-\beta_c n_0}\epsilon,\\
 \nu_{R,T}^{\rm f}
 \left(L_T(K)\le\beta_c n_0+\log(2/\epsilon)\right)
     &\ge p_0\,\frac{\epsilon}{2-\epsilon}.
 \end{split}
 \tag{ABP23}
\]
This proves the requested positive-probability bounded-cost conclusion under the concrete parity-obstruction hypotheses, rather than assuming that conclusion as a premise.

For completeness, the already established FBR26 has the original infinite FK root-mass law nu_R on its left, not the finite free law:
\[
 \nu_R(K_\infty(0)\subset B_T)
   =(1-\delta_{R,T})\Lambda_{R,T}
   \ge(1-\delta_{R,T})p_0e^{-\beta_c n_0}\epsilon
   \ge\tfrac12 p_0e^{-\beta_c n_0}\epsilon .
 \tag{ABP24}
\]
Here chi_R=E_{phi_infty} |K_infty(0) intersect B_R|, nu_R has density that mass divided by chi_R, and delta_{R,T}=1-chi_{R,T}^f/chi_R. The last inequality uses the fixed c chosen above. FBR's further grid consequence is not re-proved or strengthened here. If all-real-scale conclusions are desired, ABP22 must hold on all sufficiently large real scales; no subsequence-intersection assertion is supplied.

There is also an exact nonnegative relative-entropy interpretation. For fixed K let mu_K=P_infty^empty tensor P_{B_T minus K}^empty. Since p_T(K)>0, conditioning this auxiliary law on its parity event gives
\[
 {\cal C}_T(K)
   =D\!\left(\mu_K(\,\cdot\mid{\cal E}_{B_T,K})\,\Vert\,\mu_K\right)
   =-\log p_T(K).
 \tag{ABP25}
\]
The conditional density is 1_E/p_T(K), so the equality follows by direct integration of its logarithm. This is the standard entropy cost of conditioning on the explicit event ABP3. It supplies no independent bound on that cost and is not a mutual-information identity for the original spins.

## 8. Analytic finite-graph checks and what they establish

### 8.1 Trees: exact vanishing of all distinct-edge terms

For a finite tree, assigning the root spin and every edge product tau_e is a bijection with spin configurations. At zero field the edge products are independent, with mean tanh j_e. Consequently the normalized partition and completion cost are
\[
 Z_H=\prod_{e\in E(H)}\cosh j_e,\qquad
 {\rm Cov}(\tau_e,\tau_f)=0\ (e\ne f),\qquad
 L_A^H(K)=\sum_{e\in E(K,H\setminus A)}
                         (j_e+\log\cosh j_e).
 \tag{ABP26}
\]
The last identity follows by cancelling the edge factors in ABP5; it permits disconnected induced subgraphs A and S. Every sourceless current on a tree has even count on every edge, by summing parity on either side of that edge. Hence the event ABP12 is impossible, and ABP3 is automatic when there are no direct K--D edges. This is a strict geometric improvement over replacing the actual covariance by two positive cross-pair products: those products can be nonzero on a connected tree even when the covariance is exactly zero.

At uniform beta_c, each direct crossing edge contributes beta_c+log cosh beta_c=-log(1-tanh beta_c), agreeing with FBR's pendant test. If there are no direct crossing edges, the actual cost is exactly zero, irrespective of the number of other boundary edges of K. The tree calculation is an exact check and a finite-graph theorem, not a claim that an original cubic box has tree geometry.

### 8.2 One cycle: an explicit nonzero remainder

For one simple cycle H of length ell>=4, put x_e=tanh j_e and q=product_{e in H} x_e. Its only even edge subsets are the empty set and the full cycle, so
\[
 Z_H=\left(\prod_{e\in E(H)}\cosh j_e\right)(1+q).
 \tag{ABP27}
\]
If K and D=H minus A are nonempty, and no edge joins K directly to D, then A, H minus K and S are forests. All hyperbolic edge factors cancel in ABP4. Thus p_A^H(K)=1/(1+q), L_A^H(K)=log(1+q), and this cost is less than log 2.

As an independent derivative check on the factor 1/2 in ABP12, differentiating the logarithm in ABP27 for distinct cycle edges gives
\[
 {\rm Cov}_j(\tau_e,\tau_f)
  =\frac{\displaystyle
        \left(\prod_{g\ne e,f}x_g\right)
        (1-x_e^2)(1-x_f^2)}
       {(1+q)^2}.
 \tag{ABP28}
\]
For a direct event-weight check, N_e=N_f=1 forces one color to have odd count on every cycle edge and the other to have even count on every edge. The first color's counts at e,f are exactly one and the second color's are zero. Deleting e,f breaks the only cycle, so these conditions suffice for the disconnection event. The two choices of odd color therefore give its probability as 2 j_e j_f product_{g!=e,f}(sinh j_g cosh j_g)/Z_H^2. Substituting ABP27 makes this exactly 2 j_e j_f times ABP28, independently checking the half factor. Both quantities are nonzero for positive couplings. No numerical enumeration or extrapolation in ell is used.

### 8.3 Induced cubic cactus: cancellation alone cannot pay a growing cost

There is an exact bounded-degree induced-nearest-neighbor Z3 example in which the direct term is zero but the actual cost grows. For m>=1 take the spine K={(x,0,0):0<=x<=3m}. At each v_i=(3i,0,0), i=1,...,m, add the three vertices
a_i=(3i,1,0), d_i=(3i,1,1), b_i=(3i,0,1).
Let H be the induced graph on these vertices and K, D={d_1,...,d_m}, and A=H minus D. It is a chain with m square cycles attached at one vertex each; spacing three creates no unintended nearest-neighbor edge. Its maximum degree is at most four. The origin belongs to K, K is connected, and it has positive probability as the precise FK root set in A. No edge joins K to D.

Give every edge the same original coupling beta_c and put q=tanh(beta_c)^4. Each even subgraph chooses independently whether to contain each entire square, while every spine edge has even current parity. Thus
\[
 Z_H=\left(\prod_{e\in E(H)}\cosh\beta_c\right)(1+q)^m,
 \qquad
 p_A^H(K)=(1+q)^{-m},\qquad
 L_A^H(K)=m\log(1+q),\qquad N_A^H(K)=0.
 \tag{ABP29}
\]
Here S consists of the 2m isolated vertices a_i,b_i, so its vacuum current is empty. In the first vacuum current each square has odd parity with probability q/(1+q), independently across squares; its two S vertices then each violate the parity test. Therefore O_odd is exactly twice a Binomial(m,q/(1+q)) random variable, and ABP21's obstruction count equals the number of odd squares.

For one square the obstruction first-moment condition is nonvacuous and pays the exact factor 1/(1+q); for many squares neither a uniform event probability nor a uniform cost follows. This example is a finite induced cubic shape, with an irregular A and a prescribed K. It does not disprove ABP22 for the genuine full boxes B_T under their original root-mass law. It does rule out obtaining that missing estimate from zero direct term, finite degree, or switching cancellation alone.

A spin mutual-information replacement would also require a separate identity. Even on a three-vertex path, the two end spins have positive mutual information at positive couplings while the separated completion cost in ABP26 is zero. Conversely, with K and D separated by S, the finite Ising Markov property gives conditional mutual information I(sigma_K;sigma_D | sigma_S)=0, but the cycle cost above is positive. The positive quantity in ABP25 is precisely the stated auxiliary conditioning entropy.

## 9. Exact sources, read scopes and overlap

All six repository objects below were freshly fetched by path at checkpoint 1b13e762a9e22e6ad3301324844fcd07a5fa73c1 and matched in full to the already read bodies at 2026-10-09 08:56:25 UTC. UTF-8 bytes and literal LF counts refer to the complete actual bodies, not merely the reading excerpts. P332, P333 and P335 abbreviate research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/, ...3.3.3/ and ...3.3.5/; Legacy abbreviates research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/.

| Source | Actual Git blob; bytes / LF | SHA-256 | This author's actual reading and use |
|---|---|---|---|
| P332/work/fk-cut-edge-response-and-boundary-density.md (NBB) | a7c5b53b65038c8622b00f07b9a0700e39e3014c; 24590 /372 | 9464b2d7fe8583b778f666c44702a3164507057cbd5b587d1d7526a25c801cf9 | Full LF1--372 read in this continuation; LF44--135 freshly reread for the exact law and coefficients. NBB7--10 and its fixed-H passage are adopted; NBB23--27 explain the failed original GG budget. |
| P332/work/fk-root-mass-boundary-remainder.md (FBR) | b2aac4ce2837e5819dd7662f3d374d09bf049031; 28997 /312 | d08944e048a64f07944d00151f54e509876eb9f8b26e609b2a7a0ede1bbfef73 | Full LF1--312 read. FBR5,14,19--21,24,26--28 and the pendant diagnostic are used with their stated laws; full ancestral papers and peer proofs are not claimed freshly reread. |
| P335/work/single-positive-component-capacity.md (SPC) | 950e634ffc6b50741c7e857a4304aa2934ba6e39; 23400 /329 | ff6048c3f9b8a675bbc1d02ac1132d7275890c8bcfe02e0288554c952b44bcc1 | Full LF1--329 read. SPC7--8 already uses the same form of overlapping-domain partition ratio and GKS supermodularity. Its capacity/Binder theorem is not an input to ABP. |
| P335/work/single-current-occupancy.md | a7a78599ff9c6c0a09e032e6a7ca56a605fe14b9; 21081 /460 | a9f495d7a02ec9c7dcdaaf86ba74a553eca7abeaa976fa39ddd4fe686d3fea34 | Headings and LF139--213 read, including (4.1)--(4.5). This is credited prior finite partition-supermodularity and deleted-domain counting; the whole manuscript and its review were not freshly read. |
| P333/work/single-current-positive-component-prediction.md (PT) | 5586b35a10d8bdb0cb18f779bf27400ae2d91c76; 19428 /241 | be5bb8983baa2acb4712899459051ad18fad4468134a089de82aede881531edf | Headings and LF65--131,233--241 read. PT6--11 already distinguishes full and restricted vacuum domains and proves exact rooted-component avoidance sums. ABP does not claim those sums or PT's prediction bound anew. |
| Legacy/work/fk-parity-cut-transfer.md | d40c54effbbbb0e5a0385daa1227fd38699ff160; 17869 /186 | 8be4dc1d94eac42b848695de45f5704d56e05e32ae27f88295d6ef7d4fa95a8e | Headings and LF1--45,94--164,178--186 read. Affine parity feasibility/rank counting and its conditional cut minorant are credited. Its source-pair-biased FK/odd-contact experiment is different from ABP20; its unproved source-weighted lower bound is not adopted. |

The actual root AGENTS.md was also reread in full, 30 LF, at this checkpoint: blob a25aef365903faa0f4faed1f8b6255385620b25d, 997 B, SHA-256 afe333ebbc3f829b825e8687cf14fe4281a03f577c9cb0444e46990ce3ec6a92. AGENTS2 was not read.

Primary-source credit is limited to the stated read sections:

- Michael Aizenman, [A geometric perspective on the scaling limits of critical Ising and phi4_d models, arXiv:2112.04248v3](https://arxiv.org/html/2112.04248v3), actual HTML LF325--405 read: Section 5.1's expansion and Lemma 5.3, plus Section 5.2's squared-connection and avoided-intersection covariance formulas. This supplies standard switching context, including unequal domains with matching shared couplings. The local factorial proof above handles arbitrary finite nonnegative real couplings explicitly; it does not advertise that standard scope as a new extension.
- Hugo Duminil-Copin, [Random currents expansion of the Ising model](https://www.ihes.fr/~duminil/publi/2016EMSproceedings.pdf), actual PDF-text LF205--282 and LF530--610 read for nonuniform weights, the expansion, Lemma 3.1 and the GKS covariance interpretation. These sections and the Aizenman source credit Griffiths--Hurst--Sherman for the original switching mechanism and Aizenman's subsequent random-current development. No full-paper review is claimed.
- Duminil-Copin--Panis, [New lower bounds for the (near) critical Ising and phi4 models' two-point functions, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), actual HTML LF259--292 read for current definitions and the explicit multigraph switching involution. Its scaling estimates are not used as inputs here.

The first two primary sources already provide positive current interpretations of covariances and standard source-feasibility switching. ABP's asserted composition is the exact H-plus-S feasibility event for FBR's particular completion ratio, its finite-coordinate limit and root-mass obstruction criterion, together with the explicitly proved vacuum two-edge-cut form and its exact NBB coefficients. The algebraic partition ratio, positivity mechanism, affine counting principle, conditional-event entropy formula and elementary Laplace/quantile step are not claimed as new general principles.

Bounded repository searches for the phrases two-edge cut, energy covariance, recoloring, parity feasibility and two-edge returned no indexed results in this session. Such searches are not an exhaustive mathematical overlap audit. The actual prior files above, including their different probability spaces, are the basis of the credited comparison. No global literature-priority claim, whole-repository theorem audit or extra independent review vote is made.

## 10. Self-audit and the unpaid original input

The authors checked the source-sensitive points analytically: isolated vertices and disconnected S in the F2 count; powers of two in the normalized partitions; forced K--D zero counts; even-degree feasibility at D; the finite-coordinate exterior passage; repeated endpoints of distinct edges; separate diagonal variance; the factor one half; both 1/(tu) and 1/(tu^2) coefficients; the beta_c direct edge term; integrability at zero interpolation parameters; and the original hard-box mass bias and fixed-c order in the sufficient criterion. Sections 8.1--8.3 are full analytic calculations. No simulation, finite-spin enumeration, numerical fit of beta_c, mathematical checker or borrowed numerical output was run. Hashing and source/body equality checks are metadata operations only.

The structural gain is precise. An individual distinct-edge response is supported on the stated two-edge-cut event in the actual double vacuum. More compactly, the entire completion remainder is the negative logarithm of one feasible boundary-parity event whose test is confined to a fixed finite set. The tree and cycle calculations demonstrate exact removal of positive terms that the original GG budget retains. This is a proved structural reduction and finite-graph result; no rate for its probability under the original growing root-mass law follows.

In particular, ABP22 remains unproved for the physical family T=cR. The original lower bound on two-point correlations does not supply it in weakened current laws, NBB's boundary-density theorem does not estimate it, a finite first-current confinement statement does not identify this conditional H-plus-S experiment, and fixed-window local convergence gives no estimate uniform in the growing window. The cactus example proves that there can be many genuine parity obstructions even with zero direct crossing term. Replacing the new event by whole-current containment, the failed original GG sum, or a growing c_R with unpaid constants would abandon the proved scope.

ABP concerns actual finite ferromagnetic Ising graphs and their original critical free limit; it is distinct from the auxiliary Gaussian radial-endpoint curvature calculation NRC. Neither result supplies pure-power normalization, a nonzero limiting four-point amplitude, full-real-mesh uniqueness of the limiting field, or the complete Ward/SCT/OS and full conformal-limit obligations of the original problem. Previously proved conditional and partial results in all units retain their actual hypotheses and credit. The original problem remains OPEN.

This complete author body and its independent full backup are held in memory. It is prepared for a new complete nonauthor review. No new external blob, repository file, tree, commit, ref or Forum object has been created under this task. Any subsequent immutable preservation, review, canonical binding and publication require their separately tracked actual objects and authorization.

Author freeze: 2026-10-09 09:06:55 UTC. The complete preceding 407-LF body, all 29 displays ABP1--ABP29 and the source registry were read and checked by the first author in full; the drafting corrections were made before this freeze and retained separately. This exact complete author body and a separate full backup are frozen for a new complete nonauthor review. No external save attempt has occurred. Root's reconstruction is coauthorship and does not supply an independent review vote. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 7dc42fbd170bbd29cb6958fd9e6102e7e1b057e1 and fully read back at 2026-10-09 09:11:54 UTC. Its separately actual complete raw-review prefix is 8cc23840bef1b63a3e307f5c06332cadc1cdf082, 27347 B /171 literal LF, SHA-256 6315ac6badb9448634030684b8752727d7e5b8d4ec4061a261d7162aa02c447a, read back at 2026-10-09 09:31:14 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
