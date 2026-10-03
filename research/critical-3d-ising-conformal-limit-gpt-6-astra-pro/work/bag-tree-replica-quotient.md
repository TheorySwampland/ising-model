# Replica-sign quotient on tree partitions: covariance without a global loop cost

Research date: 2026-10-03. Read baseline: `f4cfe3f1bb0eba7b2e4f88bf2d1d3aa6ba43a8a8`. This note replaces the previous product of all loop costs by an exact finite-state representation across separators. It covers arbitrarily many overlapping microscopic cycles in a fixed-width strip. It does not prove a critical bulk-cube covariance or spectral-gap estimate.

## 1. Tree partitions and the covariance envelope

Take a finite free zero-field ferromagnetic Ising graph with finite couplings K_e >= 0, and two independent matched replicas sigma,tau. Partition its vertices into disjoint nonempty bags V_a. The graph T on bags, with an edge ab whenever an original edge joins V_a to V_b, must be a forest. Multiple original edges across a single bag interface are allowed. Edges and arbitrarily many cycles inside one bag are unrestricted.

This is a tree partition of disjoint vertex bags, not a tree decomposition with duplicated vertices. In particular, a ladder partitioned into its two-vertex columns qualifies even though none of its individual microscopic edges is a bridge.

Set X_i=sigma_i tau_i. For an interface ab define

\[
 k_{ab}=\sum_{e\text{ crossing }V_a,V_b}K_e,
 \qquad g_{ab}=\tanh^2 k_{ab}.
 \tag{1}
\]

For bags in the same T-component, let

\[
 R_{ab}=\prod_{e\in P_T(a,b)}g_e,
 \qquad R_{aa}=1;
\]

put R_ab=0 between different components. If a(i) is the bag of site i, define L_ij=R_{a(i),a(j)}. In particular, L_ij=1 for every pair in the same bag. The matrix R is positive semidefinite: it is the covariance of a fair-root sign broadcast on T with independent edge means g_e. L is its duplication to the original sites, so L is also PSD and entrywise nonnegative.

For any real field h on the original vertex set, let mu_h be the overlap law tilted by exp(sum_i h_i X_i). These are overlap fields, not magnetic fields on either original replica.

**Theorem 1 (uniform tilted covariance).** For all finite h and all i,j,

\[
 \boxed{\left|\operatorname{Cov}_{\mu_h}(X_i,X_j)\right|\le L_{ij}.}
 \tag{2}
\]

There is no smallness assumption on h, the within-bag couplings, or the total number of bags. The estimate retains all hidden vertices. Restricting (2) to an observed marginal does not replace the model by the graph induced on that marginal.

For a singleton-bag forest, k_ab is its original edge coupling and L_ij=G(i,j)^2. Thus this proof recovers the forest overlap covariance comparison directly, without using an external field-correlation theorem. For wider bags L can exceed the actual zero-field covariance substantially; no reverse comparison is claimed.

## 2. Exact removal of one joint replica sign per bag

In each bag choose a reference site r_a and write

\[
 \sigma_i=\epsilon_a s_i,\qquad
 \tau_i=\epsilon_a t_i,\qquad s_{r_a}=+1.
 \tag{3}
\]

The bag representative y_a=(s,t) has 2^(2|V_a|-1) possible values. Each original pair of spin configurations has exactly one such representative and one epsilon_a in {-1,+1} per bag. The overlaps are X_i=s_i t_i and do not depend on epsilon.

Internal interactions and all overlap fields contribute a positive one-bag factor

\[
 A_a(y_a)=\exp\!\left[
 \sum_{ij\in E(V_a)}K_{ij}(s_i s_j+t_i t_j)
 +\sum_{i\in V_a}h_i s_i t_i\right].
\]

Across an interface, the only orientation-dependent factor is exp(epsilon_a epsilon_b J_ab), where

\[
 J_{ab}(y_a,y_b)=\sum_{ij\text{ across }ab}
 K_{ij}(s_i s_j+t_i t_j),\qquad |J_{ab}|\le2k_{ab}.
 \tag{4}
\]

The epsilon variables form a zero-field Ising model on the BAG forest, possibly with signed J_ab. Summing a leaf orientation gives 2 cosh J_ab. Repeating to the roots gives the exact identity

\[
 \sum_{\epsilon\in\{-1,+1\}^{T}}\exp\!\left(\sum_{ab\in E(T)}
 \epsilon_a\epsilon_b J_{ab}\right)
 =2^{|T|}\prod_{ab\in E(T)}\cosh J_{ab}.
\]

Consequently the quotient law is exactly

\[
 \boxed{\pi_h(y)\propto\prod_a A_a(y_a)
                  \prod_{ab\in E(T)}\cosh J_{ab}(y_a,y_b).}
 \tag{5}
\]

All normalization is retained. This is a Markov field on a tree of finite-state variables, NOT independent bags. Its edge kernels satisfy

\[
 1\le K_{ab}(y_a,y_b):=\cosh J_{ab}(y_a,y_b)
 \le c_{ab}:=\cosh(2k_{ab}).
 \tag{6}
\]

If the bag graph has a cycle, summing epsilon leaves an additional cycle polynomial; (5) is then false in general. The checker explicitly rejects such partitions. Taking all original vertices as one bag is always allowed but generally gives only the trivial envelope L_ij=1.

The source M is not replaced by its conditional mean or moved to bag representatives. Only the overlap probability law is represented in (5); later spectral estimates apply to its complete observable space, including any source posterior.

## 3. A positive-kernel contraction lemma with its constants

Let K(x,y) be any positive finite matrix with 1<=K<=c, c>=1. For an arbitrary positive downstream weight v(y), normalize its rows:

\[
 Q_x(y)=\frac{K(x,y)v(y)}{\sum_z K(x,z)v(z)}.
\]

Then

\[
 \boxed{\sup_{x,x'}\|Q_x-Q_{x'}\|_{\rm TV}
 \le\frac{c-1}{c+1}.}
 \tag{7}
\]

Here TV is one half of the l1 distance. To verify the constant directly, use Q_{x'} as a reference and set r(y)=K(x,y)/K(x',y). Its range is in [1/c,c]. If r is in [m,M] and its mean is z, the secant bound for |r-z| gives

\[
 \frac{\mathbb E|r-z|}{2z}
 \le\frac{(M-z)(z-m)}{z(M-m)}
 \le\frac{\sqrt M-\sqrt m}{\sqrt M+\sqrt m}.
\]

The maximum in z occurs at sqrt(mM). Substitution m=1/c, M=c proves (7); c=1 is immediate. This elementary likelihood-ratio/TV inequality is included in full rather than imported as an unspecified mixing theorem.

For (6), its coefficient is

\[
 \frac{\cosh(2k)-1}{\cosh(2k)+1}=\tanh^2 k=g.
 \tag{8}
\]

The square is important. Applying a crude transfer estimate before removing the joint replica sign would lose this improvement.

For a path in T, integrate every side branch first. Their effects are positive one-bag weights. The resulting conditional transitions along the path have precisely the row-normalized form in (7), regardless of the fields or these branch weights. Composition of Markov kernels multiplies the bounds on oscillations: osc(Qf)<=g osc(f). Thus the conditional mean of X_j given y_{a(i)} has oscillation at most 2R_{a(i),a(j)}. Since X_i has oscillation at most two,

\[
 |\operatorname{Cov}(X_i,X_j)|
 \le\tfrac14\operatorname{osc}(X_i)
       \operatorname{osc}(\mathbb E[X_j\mid y_{a(i)}])
 \le R_{a(i),a(j)}.
\]

The first inequality follows from Cauchy--Schwarz and Var(F)<=osc(F)^2/4. If the sites are in one bag it gives the bound one. Different components are independent under the tilted law, yielding zero. This proves Theorem 1, including arbitrary fields at hidden sites.

The argument uses a worst-case bound over finite-state transfer rows, not a claim about the information carried by a typical separator configuration. A sharper, averaged separator analysis remains possible but is not established here.

## 4. Exact compression of the weighted envelope

For a selected observation set D with nonnegative strengths q_i, put

\[
 \mathfrak L_D(q)=\|\operatorname{diag}(\sqrt q)L_D
                         \operatorname{diag}(\sqrt q)\|,
 \qquad r_a=\sum_{i\in V_a\cap D}q_i.
\]

The envelope norm can be computed at bag level without duplicating its site rows:

\[
 \boxed{\mathfrak L_D(q)=
 \|\operatorname{diag}(\sqrt r)R\operatorname{diag}(\sqrt r)\|.}
 \tag{9}
\]

To prove it, let P_ia=1_{i in V_a}, and W=diag(sqrt(q)) on D. The columns of WP have disjoint supports and squared norms r_a. After omitting zero columns, U=WP diag(r)^(-1/2) is an isometry, and WL_DW=U diag(sqrt(r))R diag(sqrt(r))U^T. Hidden bags remain in the path products in R even when r_a=0.

At zero field and for ferromagnetic inputs, the physical overlap covariance C has entries G(i,j)^2>=0, and (2) gives C<=L ENTRYWISE. Perron monotonicity therefore gives ||diag(sqrt(q))C diag(sqrt(q))||<=mathfrak L_D(q). The reverse direction is not supplied. In particular, mathfrak L must not be relabeled as the original bubble norm.

## 5. Evidence and dependencies

The companion [binary-gap application](strip-binary-even-gap.md) uses the already checked finite [Bochner theorem](discrete-bochner-even-gap.md). Sections 1--4 above are self-contained and do not use that theorem, Ding--Song--Sun, a cumulant-monotonicity assumption, or a continuum limit. Standard positive-kernel contraction has substantial prior literature; this note makes no literature-wide novelty claim.

The standalone [checker](../checks/check_bag_tree_overlap.py) constructs the complete overlap table by original two-replica integer enumeration and separately by the quotient formula. It checks arbitrary-field covariance bounds, transfer-kernel ranges and positive-message TV contractions, proper observation marginals, and complete even/odd output-form certificates. It includes a two-row ladder with successive shared-edge squares, strong internal couplings, a cubic cell split into two four-site bags, singleton forests, and disconnected bag components. The universal statement is proved above; finite exact checks supplement it.
