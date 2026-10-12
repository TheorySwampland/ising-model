# Terminal native-covariance refinement and generalized theta graphs

**Unit:** Ising 3.3.6. **Developers:** /root/native_covariance_development and /root. **Date:** 2026-10-12 UTC. **Status:** complete new author manuscript for a fresh nonauthor review. The earlier TT, CM, NQ and HC objects remain frozen. This manuscript provides no independent review vote on them or on itself.

## Abstract

An exact two-terminal original Ising marginal compression preserves the spin law on the retained piece while reducing the overlap information available to its native conditional moments. We identify the single-replica positive class of the accepted TT refinement theorem as an exact comparison of two native covariances, retaining its full conditional-variance remainder. This is a corollary of TT, whose positive class was already proved. The new finite extension is that, on any generalized theta graph formed by finitely many internally disjoint simple paths with common terminals \(u,v\), the native kernel \(K_{uv}\) has nonnegative covariance with every native pair kernel. All original strengths may be finite, nonnegative and inhomogeneous. For an even test supported on one branch, the compressed cycle admits an explicit decomposition into an original connected correlation and a positive doubled-moment difference. The full graph adds an explicitly nonnegative posterior-variance remainder, which can itself be reduced to two positive terms. Tests on different branches are covered by the accepted separating-pair theorem. No general even-even property P, arbitrary disjoint-pair covariance theorem, simultaneous association of all kernels or macroscopic conformal conclusion is asserted.

## 1. Models, native moments and the accepted finite inputs

All graphs below are finite, all boundary conditions are free, all external fields are zero, and all original strengths are finite and nonnegative. Edges join distinct vertices. Parallel physical edges, if present, can be replaced by one edge with their summed strength. For a graph \(H\) with strength vector \(J\), use
\[
 Z_H(J)=2^{-|V(H)|}\sum_\sigma
              \exp\!\left(\sum_{ij\in E(H)}J_{ij}\sigma_i\sigma_j\right),
 \qquad
 g_A^{H,J}=\langle\sigma_A\rangle_{H,J},
 \qquad \sigma_A=\prod_{i\in A}\sigma_i.
 \tag{TR1}
\]
Repeated labels cancel; the empty product is one. Superscripts are omitted only when the model has been fixed explicitly. Finite ferromagnetic GKS gives nonnegative spin moments of even sets, nonnegative covariance of any two spin monomials, and increase of each such moment under increase of nonnegative strengths. These are the same classical finite inputs used and explicitly checked in TT and NQ.

Take two independent original replicas \(\sigma,\sigma'\), put \(\eta=\sigma\sigma'\), and let \(\rho_{H,J}\) be their overlap law. For \(E_\eta=\{ij:\eta_i=\eta_j\}\), direct substitution of \(\sigma'=\eta\sigma\) gives
\[
 \rho_{H,J}(\eta)
    =\frac{2^{-|V(H)|}Z_{(V(H),E_\eta)}(2J)}{Z_H(J)^2},
 \qquad
 K_A^{H,J}(\eta)
    =E_{H,J}[\sigma_A\mid\eta]
    =\langle\sigma_A\rangle_{(V(H),E_\eta),2J}.
 \tag{TR2}
\]
Here and below \(E_{H,J}\) applied to a pair observable means the actual product law of the two original replicas. Thus every native kernel uses twice the strengths of its own original model. The native graph is a finite zero-field ferromagnet, possibly disconnected. In particular \(0\leq K_A\leq1\) for even \(A\), \(E_\rho K_A=g_A\), \(K_A(-\eta)=K_A(\eta)\), and \(\eta_AK_A=K_A\). A native pair kernel vanishes when its two overlap signs differ.

The source labels are as follows. **TT** is the complete accepted two-terminal posterior-refinement manuscript T1–20 at fixed B31, with full paired report **TTR**. **CM** is the complete cycle-coefficient manuscript CM1–54 at fixed B30, with full paired report **CMR**. **NQ** is the earlier native-covariance manuscript NQ1–32, coauthored by this agent and root; its full paired independent report is **NQR**. Exact canonical locators, bodies, reading ranges and roles are recorded in the accompanying source ledger. TT's \(B=\varnothing\) positive class is an existing theorem, not new development credited to this manuscript.

We will use the NQ entrywise half ceiling
\[
 \operatorname{Cov}_\rho(K_A,K_B)
       \leq \frac12\operatorname{Cov}_{\mu}(\sigma_A,\sigma_B)
\]
for even sets. To recall why this does not assume an unproved lower sign, let \(Y_A=(\sigma_A+\sigma_A')/2\). Independence gives \(\operatorname{Cov}(Y_A,Y_B)=\frac12\operatorname{Cov}_{\mu}(\sigma_A,\sigma_B)\); conditioning on \(\eta\) gives \(E[Y_A\mid\eta]=K_A\). The conditional covariance is the native GKS covariance multiplied by the nonnegative indicators \(\mathbf1_{\{\eta_A=\eta_B=1\}}\). Total covariance proves the stated upper bound, without proving a lower bound for arbitrary native entries.

## 2. Exact original compression through two terminals

Let \(G=G_1\cup G_2\), with disjoint edge assignments and
\[
 V_1\cap V_2=T=\{u,v\},\qquad u\ne v,
\]
and no additional cross edges. A physical terminal edge belongs to exactly one piece. Detached components and zero strengths are allowed. Define
\[
 h_i=g_T^{G_i,J},\quad Q_i=1+h_i^2,\quad d=1+h_1h_2,\quad
 h=\frac{h_1+h_2}{d},\quad
 L=\operatorname{arctanh}h_2,\quad
 m=\tanh(2L)=\frac{2h_2}{1+h_2^2}.
 \tag{TR3}
\]
Since all strengths are finite and the terminal vertices are distinct, each finite original spin law has both terminal products in its support. Therefore \(0\leq h_i<1\), and \(L\) is finite.

In \(G_i\), global spin flip gives terminal probabilities
\[
 P_i(\sigma_u=s_u,\sigma_v=s_v)
                 =\frac{1+h_i s_us_v}{4}.
\]
Multiplying fixed-terminal partition sums and summing over the four terminal assignments gives the original \(G\) terminal mean \(h\). Integrating the second piece instead gives the exact retained marginal
\[
 \frac{d(\mu_G|_{V_1})}{d\mu_{G_1}}(\sigma)
     =\frac{1+h_2\sigma_T}{1+h_1h_2}.
 \tag{TR4}
\]
This is the free original Ising law of \(\bar G_1\), formed from \(G_1\) by adding strength \(L\) at \(uv\). If that edge is already present, its original strength increases by \(L\). Denote the complete compressed strength vector by \(\bar J\). In particular \(2\bar J\) doubles both the retained strengths and the added strength \(L\). It is not the old vector on \(G_1\) alone.

The two original replicas remain independent when restricted to \(V_1\), so their retained pair law is exactly \(\mu_{\bar G_1,\bar J}^{\otimes2}\). Write \(\eta^1=\eta|_{V_1}\). For every even \(S\subset V_1\), let
\[
 K=K_T^{G,J},\quad K_S=K_S^{G,J},\quad
 \bar K=K_T^{\bar G_1,\bar J},\quad
 \bar K_S=K_S^{\bar G_1,\bar J}.
\]
The two compressed kernels can both be realized under the full pair law:
\[
 \bar K=E_G[\sigma_T\mid\eta^1]=E_G[K\mid\eta^1],
 \qquad
 \bar K_S=E_G[\sigma_S\mid\eta^1]=E_G[K_S\mid\eta^1].
 \tag{TR5}
\]
This tower identity is the required marginal/kernel distinction. It compares the full graph's kernels with the compressed model's own doubled kernels.

## 3. The native-covariance refinement corollary

### 3.1 The retained affine mean

Under the isolated original pair on \(G_1\), define
\[
 k=E_{G_1}[\sigma_T\mid\eta^1],\qquad
 \kappa_A=E_{G_1}[\sigma_A\mid\eta^1].
\]
These are isolated native \(G_1\) moments, before compression or attachment. On equal terminal overlaps set
\[
 c_S=\frac{\kappa_S-k\kappa_{S\triangle T}}{1-k^2},
 \qquad
 b_S=\frac{\kappa_{S\triangle T}-k\kappa_S}{1-k^2}.
 \tag{TR6}
\]
The denominator is positive because the finite native terminal product takes both signs. The native GKS inequalities for the two pairs of spin monomials \((\sigma_S,\sigma_T)\) and \((\sigma_{S\triangle T},\sigma_T)\) give \(b_S,c_S\geq0\).

Let \(R=\sigma_T\). Since \(R\in\{-1,1\}\), conditioning on its value under the isolated native law gives exactly
\[
 E_{G_1}[\sigma_S\mid\eta^1,R=r]
  =\frac{\kappa_S+r\kappa_{S\triangle T}}{1+rk}
  =c_S+b_Sr.
\]
After fixing \(\eta^1\), all exterior weights depend on the retained spins only through the two terminal spins. Zero field makes the fixed-terminal exterior sum a function of their product. Once \(R\) is fixed, that weight is constant on the conditioning class above. For the partially observed pair the second terminal product is \(\eta_T R\), also fixed. Thus the same affine conditional mean applies with the full exterior revealed or integrated out. On the equal-terminal-overlap sector,
\[
 K_S=c_S+b_SK,\qquad
 \bar K_S=c_S+b_S\bar K.
 \tag{TR7}
\]
For example, the integrated exterior contributes \((1+h_2R)^2\), proportional to \(1+mR\), on that sector. The coefficient in TR6 is unsigned because the test is the single-replica monomial \(\sigma_S\). A general even-even test would retain TT's character \(\eta_B\).

### 3.2 Exact nonnegative increment

Define
\[
 C_G(T,S)=\operatorname{Cov}_{\rho_{G,J}}(K_T^{G,J},K_S^{G,J}),
 \qquad
 C_{\bar G_1}(T,S)=
     \operatorname{Cov}_{\rho_{\bar G_1,\bar J}}(\bar K,\bar K_S).
\]

**Theorem 1: two-terminal refinement.** Under the preceding finite hypotheses, for every even \(S\subset V_1\),
\[
 \boxed{C_G(T,S)=C_{\bar G_1}(T,S)+R_{G_1,G_2}(T,S)}
 \tag{TR8}
\]
with
\[
 \boxed{
 R_{G_1,G_2}(T,S)=
 E_G\!\left[
   \mathbf1_{\{\eta_u=\eta_v\}}\,b_S(\eta^1)
          \operatorname{Var}_G(K\mid\eta^1)
      \right]\geq0.
 }
 \tag{TR9}
\]

**Proof.** By TR5, total covariance reduces the difference in TR8 to \(E_G[\operatorname{Cov}(K,K_S\mid\eta^1)]\). On equal terminal overlaps, TR7 makes the conditional covariance \(b_S\operatorname{Var}(K\mid\eta^1)\). On unequal terminal overlaps, \(K=0\) pointwise, so it is zero. The sign follows from \(b_S\geq0\). Equivalently, the covariance of the overlap-measurable \(K\) with \(\sigma_S\) equals its covariance with \(K_S\), and the same identification holds in the compressed model. This is TT T11 with \(A=S,B=\varnothing\). \(\square\)

The theorem places no internal tree, cycle or sparsity requirement on either piece. It proves an increment; the sign of \(C_{\bar G_1}\) still needs its own justification.

### 3.3 Full overlap normalization and the retained variance

For the isolated pieces let
\[
 \lambda_i=\operatorname{Law}_{G_i}(\eta^i\mid\eta_u=\eta_v=+1),
 \qquad k_i=K_T^{G_i,J},\qquad
 m_i=E_{\lambda_i}k_i=\frac{2h_i}{1+h_i^2}.
 \tag{TR10}
\]
Indeed the equal-overlap event has probability \(Q_i/2\), the unequal-overlap kernel vanishes, and global overlap reversal equates the two equal-color conditional means. Thus \(E k_i=h_i=(Q_i/2)m_i\). In particular \(m_2=m\).

Set \(f(a,b)=(a+b)/(1+ab)\). Multiplication of the two fixed-terminal native partition factors gives, on positive equal terminal overlaps,
\[
 K=f(k_1,k_2),\qquad \bar K=f(k_1,m),
 \qquad
 d\lambda_G=
       \frac{1+k_1k_2}{1+m_1m_2}\,d\lambda_1d\lambda_2,
\]
\[
 dP_G(\eta^2\mid\eta^1)
       =\frac{1+k_1k_2}{1+k_1m}\,d\lambda_2.
 \tag{TR11}
\]
To see the density directly, each piece's complete native fixed-terminal sum is proportional to \(1+k_i s_us_v\); summing their product over the common terminal spins supplies \(1+k_1k_2\). All detached-component partition factors remain in the complete piece weights and cancel only through their normalizations. The negative equal-color sector is the globally reversed pushforward, giving the same values for the even native moments.

Write \(k=k_1,z=k_2\). Subtracting the two values of \(f\), and integrating the square with the actual tilted exterior law in TR11, gives
\[
 V(k):=\operatorname{Var}_G(K\mid\eta^1)
  =\frac{(1-k^2)^2}{(1+km)^3}
                  E_{\lambda_2}\frac{(z-m)^2}{1+kz}.
 \tag{TR12}
\]
The identity used here is
\[
 f(k,z)-f(k,m)=
           \frac{(1-k^2)(z-m)}{(1+kz)(1+km)}.
\]
The extra power of \(1+km\) in TR12 comes from the density in TR11. The product law \(\lambda_1\lambda_2\) cannot be used as the full overlap law.

Finally, \(P_G(\eta_u=\eta_v)=(1+h^2)/2\), and direct multiplication using TR3 gives
\[
 \frac{P_G(\eta_u=\eta_v)}{1+m_1m_2}
                =\frac{Q_1Q_2}{2d^2}.
\]
Combining the local marginal density \((1+km)/(1+m_1m_2)\), both equal colors, TR6 and TR12 yields
\[
 \boxed{
 R_{G_1,G_2}(T,S)=\frac{Q_1Q_2}{2d^2}
 E_{\lambda_1}\!\left[
 (\kappa_{S\triangle T}-k\kappa_S)
       \frac{1-k^2}{(1+km)^2}
       E_{\lambda_2}\frac{(z-m)^2}{1+kz}
             \right].
 }
 \tag{TR13}
\]
Every factor has a nonnegative sign. A constant exterior \(z\) gives zero remainder, as happens for a single exterior edge. If \(h_2=0\), then \(m=E_{\lambda_2}z=0\) and \(z\geq0\), so \(z=0\) almost surely and the remainder again vanishes. No division by \(h_i\) or a positive connected correlation is used.

## 4. A positive compressed baseline for a retained path

Assume now that \(G_1=P\) is a simple \(u\)-\(v\) path of length \(\ell\geq1\). The exterior \(G_2\) is still arbitrary subject to the two-terminal hypotheses. Put
\[
 u_e=\tanh J_e,\quad t_e=\tanh(2J_e),\quad
 p=\prod_{e\in P}u_e,\quad a=\prod_{e\in P}t_e,\quad
 q=h_2,\quad m=\frac{2q}{1+q^2},\quad
 h=\frac{p+q}{1+pq},
\]
\[
 c_F=\prod_{e\in F}\frac{1+u_e^2}{2}
       \quad(F\subset E(P)).
 \tag{TR14}
\]
Empty products are one. Thus \(a c_P=p\), including when \(p=a=0\).

For \(\ell\geq2\), the compressed graph is the simple cycle \(P+\{uv\}\), with original effective edge strength \(L=\operatorname{arctanh}q\). Its possibly zero edge is allowed by CM. CM50 with \(A=S,B=\varnothing\), together with the conditional-expectation identification, already proves \(C_{\bar G_1}(T,S)\geq0\) for every even \(S\subset V(P)\). We now prove an explicit decomposition of this particular cycle coefficient. This also handles \(\ell=1\), where the two strengths simply add on one physical edge.

### 4.1 Two overlap indicators

Let \(W=\eta_u\eta_v\), and let \(I_P\) be the indicator that \(\eta\) is constant on all vertices of \(P\). If the terminals disagree, their native correlation is zero. If they agree and the path is not retained throughout, the effective edge supplies the native terminal correlation \(m\). If all path vertices agree, the two native connections combine to \((a+m)/(1+am)\). Consequently
\[
 \bar K=m\mathbf1_{\{W=1\}}
          +\frac{a(1-m^2)}{1+am}I_P.
 \tag{TR15}
\]
For zero path strengths the second coefficient is zero, and the same formula still applies. For \(\ell=1\), \(I_P=\mathbf1_{\{W=1\}}\) and the coefficients add to the correct doubled combined-edge parameter.

For every even \(S\subset V(P)\), write
\[
 D=D_G(T,S)=
   \operatorname{Cov}_{\mu_G}(\sigma_T,\sigma_S)
   =\operatorname{Cov}_{\mu_{\bar G_1,\bar J}}(\sigma_T,\sigma_S).
\]
The equality follows from the exact original marginal. Replica independence gives
\[
 \operatorname{Cov}_{\mu_{\bar G_1,\bar J}^{\otimes2}}
       (\mathbf1_{\{W=1\}},\sigma_S)
 =\frac12\left[h\,g_{S\triangle T}^{\bar G_1,\bar J}
                    -h^2 g_S^{\bar G_1,\bar J}\right]
 =\frac h2D.
 \tag{TR16}
\]

There are precisely two overlap patterns with \(I_P=1\). In either pattern the conditional first-replica law is the full compressed graph at strengths \(2\bar J\). With the normalized partition convention TR1, their combined probability is
\[
 \pi=P_{\rho_{\bar G_1,\bar J}}(I_P=1)
  =2^{1-|V(P)|}\frac{Z_{\bar G_1}(2\bar J)}
                              {Z_{\bar G_1}(\bar J)^2}
  =c_P(1+q^2)\frac{1+am}{(1+pq)^2}.
 \tag{TR17}
\]
For the last equality, the original partition is
\[
 \left(\prod_{e\in P}\cosh J_e\right)\cosh L\,(1+pq),
\]
and its doubled counterpart has the products \(a,m\). Each ratio \(\cosh(2J_e)/\cosh^2J_e\) is \(1+u_e^2\), and the corresponding effective-edge ratio is \(1+q^2\). The prefactor \(2^{1-|V(P)|}=2^{-\ell}\) supplies one factor \(1/2\) per path edge. These formulas also follow by expanding a path plus two-terminal multiplier when \(\ell=1\).

Thus
\[
 \operatorname{Cov}(I_P,\sigma_S)
       =\pi\left(g_S^{\bar G_1,2\bar J}
                       -g_S^{\bar G_1,\bar J}\right),
 \qquad
 \frac{a(1-m^2)}{1+am}\pi
       =w(p,q):=\frac{p(1-q^2)^2}
                        {(1+q^2)(1+pq)^2}.
 \tag{TR18}
\]
The last identity uses \(a c_P=p\) and
\(1-m^2=(1-q^2)^2/(1+q^2)^2\), without division by \(a\) or \(p\).

### 4.2 Exact two-term covariance and original connected correlation

**Theorem 2: compressed path baseline.** For every finite path, every \(0\leq q<1\), and every even \(S\subset V(P)\),
\[
 \boxed{
 C_{\bar G_1}(T,S)
   =\frac{mh}{2}D
    +w(p,q)\left(g_S^{\bar G_1,2\bar J}
                          -g_S^{\bar G_1,\bar J}\right)
   \geq\frac{mh}{2}D\geq0.
 }
 \tag{TR19}
\]

**Proof.** Since \(\bar K\) is overlap-measurable, its covariance with \(\bar K_S\) equals its covariance with \(\sigma_S\). Substitute TR15 and then TR16 and TR18. GKS gives \(D\geq0\). It also gives \(g_S^{\bar G_1,2\bar J}\geq g_S^{\bar G_1,\bar J}\), since every original compressed strength, including \(L\), is increased along that comparison. The coefficient \(w(p,q)\) is nonnegative. \(\square\)

All scalar factors can be displayed using path products. For even \(S\subset V(P)\), there is a unique edge set \(F\subset E(P)\) with \(\partial F=S\): starting at one end, the successive vertex parities uniquely decide each path edge, and the even total guarantees the final endpoint condition. Put
\[
 \alpha=\prod_{e\in F}u_e,\qquad
 \beta=\prod_{e\in P\setminus F}u_e,\qquad
 r=\prod_{e\in F}t_e,\qquad
 s=\prod_{e\in P\setminus F}t_e.
 \tag{TR20}
\]
Then \(p=\alpha\beta\) and \(a=rs\). The two cycle edge representatives of \(S\) give
\[
 g_S^{\bar G_1,\bar J}=\frac{\alpha+q\beta}{1+pq},
 \qquad
 g_S^{\bar G_1,2\bar J}=\frac{r+ms}{1+am},
 \qquad
 \boxed{D=\frac{\beta(1-\alpha^2)(1-q^2)}{(1+pq)^2}.}
 \tag{TR21}
\]
Indeed the representative of \(S\triangle T\) on the path is \(P\setminus F\), with moment \((\beta+q\alpha)/(1+pq)\). Subtracting \(h(\alpha+q\beta)/(1+pq)\), using \(p=\alpha\beta\), cancels the mixed terms and leaves the displayed numerator. Alternatively the moment formulas follow directly from independent original path bonds reweighted by the terminal factor \(1+q\sigma_T\). For a pair \(S=\{x,y\}\), \(F\) is exactly the subpath from \(x\) to \(y\).

Combining Theorems 1 and 2 gives the following result for an arbitrary exterior attached to the endpoints of a path:
\[
 \boxed{
 \begin{aligned}
 C_G(T,S)
   &=\frac{mh}{2}D
      +w(p,q)\left(g_S^{\bar G_1,2\bar J}
                            -g_S^{\bar G_1,\bar J}\right)
      +R_{P,G_2}(T,S),\\
 \frac{mh}{2}D&\leq C_G(T,S)\leq\frac12D .
 \end{aligned}}
 \tag{TR22}
\]
Both displayed remainders are nonnegative and are retained exactly. The upper bound is the universal finite NQ ceiling recalled in Section 1. No property P assumption on the exterior appears.

## 5. Eliminating the retained-path average in the remainder

The general remainder TR13 has a further exact positive reduction when \(G_1=P\). Let \(F,\alpha,\beta,r,s\) be as in TR20 and \(c_F\) as in TR14. For an edge set \(B\subset E(P)\), let \(I_B\) indicate agreement across every edge of \(B\). Independent native path bonds, together with the unique edge representative of each even moment, give
\[
 \kappa_S=rI_F,\qquad
 \kappa_{S\triangle T}=sI_{P\setminus F},\qquad
 k=aI_P,\qquad
 \kappa_{S\triangle T}-k\kappa_S
        =sI_{P\setminus F}(1-r^2I_F).
 \tag{TR23}
\]
These statements also hold when some path strengths vanish: the corresponding native products are zero. Equivalently, an absent required agreement edge separates a native component with odd marked parity.

Under the isolated original free path, the bond overlaps
\(\xi_e=(\sigma_x\sigma_y)(\sigma_x'\sigma_y')=\eta_x\eta_y\)
are independent, with \(P(\xi_e=1)=(1+u_e^2)/2\). The isolated law \(\lambda_1\) conditions their product to be \(1\); fixing the common terminal color adds only an independent fair-root conditioning. The product event has probability \((1+p^2)/2=Q_1/2\). It follows that
\[
 P_{\lambda_1}(I_P=1)=\frac{2c_P}{Q_1},
 \qquad
 P_{\lambda_1}(I_{P\setminus F}=1)
        =\frac{c_{P\setminus F}(1+\alpha^2)}{Q_1}.
 \tag{TR24}
\]
In the second equality, all complementary edges agree and the remaining \(F\) edge-overlap product must be \(1\), whose probability is \((1+\alpha^2)/2\).

Keep the exterior native variable \(z\) and its actual isolated pinned law \(\lambda_2\). Define only the following two nonnegative quantities:
\[
 U_0=E_{\lambda_2}(z-m)^2,\qquad
 U_a=E_{\lambda_2}\frac{(z-m)^2}{1+az}.
 \tag{TR25}
\]
On \(I_{P\setminus F}\setminus I_P\), the local kernel is \(k=0\), and TR23's connected native moment is \(s\). On \(I_P\), it is \(k=a\), and that moment is \(s(1-r^2)\). Other local configurations contribute zero. Substitution of TR24 into TR13, with \(s c_{P\setminus F}=\beta\), therefore proves
\[
 \boxed{
 R_{P,G_2}(T,S)
   =\frac{\beta(1+q^2)}{2(1+pq)^2}
      \left[
        (1+\alpha^2-2c_F)U_0
        +2c_F\frac{(1-r^2)(1-a^2)}{(1+am)^2}U_a
      \right].
 }
 \tag{TR26}
\]
This is a closed two-term reduction of the exact posterior remainder. The first coefficient is nonnegative because, for the independent \(F\) bond overlaps, the event that all are \(+1\) is contained in the event that their product is \(+1\). Their probabilities are \(c_F\) and \((1+\alpha^2)/2\). The second coefficient is manifestly nonnegative.

All \(c_F\) are positive at finite strengths. If \(S\ne\varnothing\), its representative \(F\) is nonempty, so \(r<1\); also \(a<1\) since \(P\) is nonempty. Since \(1+az\) is everywhere positive, \(U_a>0\) exactly when \(U_0>0\). Thus TR26 also gives the precise finite strictness criterion
\[
 \boxed{
 R_{P,G_2}(T,S)>0
 \ \Longleftrightarrow\
 S\ne\varnothing,\quad \beta>0,\quad
       \operatorname{Var}_{\lambda_2}(z)>0.
 }
 \tag{TR27}
\]
If any of these three conditions fails, both terms in TR26 vanish. For \(S=\varnothing\), specifically, \(\alpha=r=c_F=1\), so the first coefficient is zero and the second contains \(1-r^2=0\). This criterion concerns one finite graph and one actual conditional exterior law; it provides no uniform lower bound as graph sizes vary.

## 6. Generalized theta graphs

Let \(G\) be the union of a finite family \(P_1,\ldots,P_N\), \(N\geq1\), of distinct, edge-disjoint, internally vertex-disjoint simple paths from \(u\) to \(v\). Their only common vertices are the designated terminals \(u,v\). The vertex set of \(G\) is the union of the path vertex sets. All strengths remain arbitrary finite nonnegative numbers. In a simple graph at most one path has length one; duplicate physical edges are first combined by adding strengths.

Write
\[
 p_i=\prod_{e\in P_i}\tanh J_e,\qquad
 H=\sum_{j=1}^{N}\operatorname{arctanh}p_j,\qquad
 h=g_T^G=\tanh H,
\]
\[
 L_i=\sum_{j\ne i}\operatorname{arctanh}p_j,\qquad
 q_i=\tanh L_i,\qquad m_i^{\rm ext}=\frac{2q_i}{1+q_i^2}.
 \tag{TR28}
\]
Every path is nonempty and has finite strengths, so \(p_i<1\); the finite sums \(H,L_i\) are finite. To verify TR28, a path's original fixed-terminal factor is proportional to \(1+p_i\sigma_T\). Multiplying these factors adds their effective original strengths. This is the same exact marginal calculation as TR4, now applied to all paths. Zero path products contribute zero strength; no division by them occurs.

**Theorem 3: designated terminal versus every pair.** On every graph just described,
\[
 \boxed{
 \operatorname{Cov}_{\rho_{G,J}}(K_{uv}^{G,J},K_{xy}^{G,J})
       \geq0\quad\text{for every }x,y\in V(G).
 }
 \tag{TR29}
\]
More generally, its covariance with \(K_S^{G,J}\) is nonnegative whenever the even set \(S\) is contained in the vertex set of one branch.

**Proof for one-branch tests.** Retain \(G_1=P_i\) and take \(G_2\) to be the union of all other branches with the terminal vertices. The two pieces meet precisely at \(T\), have disjoint edges, and have no other cross edges. Its exact original effective strength is \(L_i\). For \(|P_i|\geq2\), CM50 applies to the resulting compressed simple cycle; for \(|P_i|=1\), only the two terminals remain. Theorem 1 therefore already proves the stated sign. Theorems 2 and TR22 additionally supply the explicit original connected-correlation lower bound and both nonnegative remainders for every such even \(S\). With \(N=1\), the exterior consists of two isolated terminals, \(q_i=0\), and all the same formulas remain valid.

**Proof for pairs on different branches.** Suppose neither test endpoint is a terminal and the two endpoints lie on distinct branches. Deleting \(T\) leaves the branch interiors in different connected components. Deleting zero-strength edges can only split these components further. Hence the NQ separating-pair theorem applies to \(T\) and \(S=\{x,y\}\), and with
\[
 D_{T,S}=g_{S\triangle T}^{G,J}-g_T^{G,J}g_S^{G,J}\geq0
\]
it gives
\[
 \boxed{
 \frac{h^2}{1+h^2}D_{T,S}
       \leq C_G(T,S)\leq\frac12D_{T,S}.
 }
 \tag{TR30}
\]
For clarity, the separator hypothesis is used inside the actual two-terminal plus overlap pin: any minus-sector marked component then has exactly one \(S\) mark, so its native moment is zero. If both test marks are plus, their native correlation increases under growth of the plus sector. The terminal kernel increases as well, and the pinned allocation FKG theorem used in NQ gives the nonnegative conditional covariance. NQ's exact own-pair pinning identity supplies the displayed positive between-pin term. This argument allows every finite dense or cyclic structure outside the separated components; it does not assume a cactus law.

**Proof for terminal and diagonal cases.** If one endpoint of \(S\) is \(u\) or \(v\), the NQ common-root theorem applies. For example, if \(S=\{u,x\}\), let \(s=g_{ux}^{G,J}\). Then
\[
 \boxed{
 \max\!\left\{\frac{h^2}{1+h^2},\frac{s^2}{1+s^2}\right\}
        (g_{vx}^{G,J}-hs)
 \leq C_G(T,S)
 \leq\frac12(g_{vx}^{G,J}-hs).
 }
 \tag{TR31}
\]
This includes \(S=T\), with the repeated pair interpreted as a variance. If \(x=y\), \(K_{xx}=1\), so the covariance is zero. Every vertex is either a terminal or belongs to exactly one branch interior. The preceding cases exhaust all pairs and complete the proof. \(\square\)

For a pair \(S\) contained in branch \(P_i\), the quantitative one-branch conclusion may be displayed separately:
\[
 \boxed{
 \frac{h\,m_i^{\rm ext}}2D_{T,S}
       \leq C_G(T,S)\leq\frac12D_{T,S},
 \qquad
 C_G(T,S)=\frac{h\,m_i^{\rm ext}}2D_{T,S}
                +w(p_i,q_i)\,\Delta_i(S)+R_i(T,S),
 }
 \tag{TR32}
\]
where \(\Delta_i(S)=g_S^{\bar G_i,2\bar J_i}-g_S^{\bar G_i,\bar J_i}\geq0\), and \(R_i\) is given both by TR13 and the explicit two-term formula TR26. Formula TR21 supplies \(D_{T,S}\) from the products on that branch and the exact effective parameter \(q_i\). If the pair also belongs to a common-root or another separator class, the stronger applicable lower bound may be used, since its multiplying original covariance is nonnegative.

## 7. Endpoints, extension boundary and development roles

The theorem genuinely permits overlapping cycles: three or more internally disjoint terminal paths produce overlapping cycle structure. Its conclusion nevertheless fixes the designated terminal pair \(T\) as one kernel's roots. It does not prove nonnegative covariance between every two arbitrary pair kernels on the same theta graph, nor association of their whole vector. It does not cover an arbitrary overlapping core by choosing an unsupported theta representation.

The stronger local statement applies to an even \(S\) contained in one retained branch. A general even set spread across several branches is not covered unless a separately justified NQ mark-separator condition applies. Similarly, Theorem 1's exact refinement for arbitrary pieces does not manufacture a positive compressed covariance when the retained piece plus its effective edge has an unpaid sign.

Every zero-strength endpoint is included without division by \(p,a,\alpha,\beta,q,h_i\) or \(D\). The denominators \(1-k^2\) arise only for distinct terminals in a finite native model and are strictly positive. All other denominators in the displayed formulas are at least one or a positive product of such factors. For \(q=0\), the exterior native terminal mean and variance vanish; the remaining compressed path covariance is \(p(r-\alpha)\), as follows from TR19–21. If the whole original terminal correlation is zero, its nonnegative native kernel has zero mean and is identically zero under the finite full-support overlap law.

The half ceiling is an upper comparison. The lower coefficient in TR32 can vanish when the effective exterior connection vanishes, and the two retained positive remainders need not have a uniform size. None of these finite formulas proves a macroscopic retained Gaussian fraction, a Binder floor, a critical native conditional-state theorem or the original non-Gaussian conformal scaling limit. The unrestricted nonseparating disjoint-pair native covariance sign remains **OPEN**.

The existing TT author is /root/peer_survey_early, with root as developer; its independent reviewer is /root/two_terminal_review. Its single-replica positive increment was already explicit and accepted. Root supplied the present extraction of that result as a native-covariance comparison and the generalized-theta case split. This agent checked those model identifications, developed the explicit compressed-cycle decomposition TR15–22, and reduced the path remainder to TR23–27. These are developer contributions. CM supplies the accepted complete-cycle coefficient theorem and was read with its complete paired report; the sharper adjacent-root baseline needed here is also proved directly. NQ is the earlier work of this agent and root, and that authorship remains disclosed despite its separate independent acceptance.

The accompanying source ledger records exact fixed-commit source bodies, every complete source read and the reused prior author reading. No upstream verdict label substitutes for a current proof step, and no source review creates an independent vote on this manuscript. The first checkpoint and its receipt remain immutable; the present full manuscript contains the additional path-remainder reduction developed afterwards.

All calculations are hand analytic. Every new object belonging to this manuscript is confined to terminal-covariance-refinement-development/. During a separately assigned pause, one new actual-author HC reception was written in its explicitly authorized directory; it changed no frozen object and contributes no vote here. The old TT, CM, NQ and HC freezes, all frozen author/reviewer objects, repository objects, other units and Forum objects were left unchanged. Python was used only through uv run --no-project for text/file/JSON and byte/hash/LF metadata. No mathematical, numerical, symbolic, configuration-enumeration, parameter-scan, simulation, fit, Actions or received-helper program was run. AGENTS2.md was not read.
