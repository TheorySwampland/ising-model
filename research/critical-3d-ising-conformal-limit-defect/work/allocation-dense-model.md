# Dense allocation on a finite tree

Research date: 2026-10-08. This note separates the two obstacles in extending [the collective allocation bound](allocation-collective-lower.md) beyond its sparse pivot budget. The odd conditional term has an unrestricted covariance-matrix lower bound. The even term cannot generally be removed. An exactly solvable star nevertheless permits order \(N^2\) pivots with pair correlations \(N^{-1}\), retaining four independent source sums, even though the sparse theorem permits only order \(N\) pivots at that correlation scale.

The construction is a finite ferromagnetic tree with an unrestricted hub degree and couplings depending on \(N\). It is not the homogeneous nearest-neighbor model on \(\mathbb Z^3\), and supplies no improved critical-lattice lower bound.

## Odd conditional projection

Use the notation of the collective note for a finite zero-field ferromagnetic Ising model, a nonnegative source sum \(M\), and a disjoint pivot set \(B\). All couplings are finite. For independent replicas, let \(\xi_z=\sigma_z\tau_z\), and let \(\nu\) be uniform on the pivot cube. Define

\[
Q(\xi)=\frac{A(\xi)}{P(\xi)}
=\mathbb E[M(\sigma)M(\tau)\mid\xi_B],\qquad
R(\xi)=\frac{E(\xi)}{P(\xi)}
=\mathbb E[M(\sigma)^2\mid\xi_B]-\mu(M^2).
\tag{1}
\]

The overlap law is \(P\,d\nu\). Write

\[
b_z=\mu(M\sigma_z)^2,\qquad
K_{uv}=\mu(\sigma_u\sigma_v)^2.
\tag{2}
\]

Since \(\mathbb E\xi_z=0\), \(K\) is the covariance matrix of the observed overlaps. It is positive definite: finite Ising couplings give positive mass to every overlap pattern, so a linear form of zero variance must vanish identically. Independence of the replicas gives

\[
\mathbb E[Q\xi_z]=b_z.
\]

Projection onto the span of the coordinates therefore proves

\[
\boxed{\quad
\mathbb E_\nu\frac{A^2}{P}
\ge b^{\mathsf T}K^{-1}b.
\quad}
\tag{3}
\]

This step requires no smallness of \(P-1\), of the sum of pivot correlations, or of their total squared sum. In particular, if

\[
\rho_B=\max_{u\in B}\sum_{v\in B\setminus\{u\}}
\mu(\sigma_u\sigma_v)^2,
\]

then \(\lambda_{\max}(K)\le1+\rho_B\) gives

\[
\boxed{\quad
-\kappa_4(M)\ge
2\left[
\frac{\sum_{z\in B}\mu(M\sigma_z)^4}{1+\rho_B}
-\mathbb E_\nu\frac{E^2}{P}
\right].
\quad}
\tag{4}
\]

Equation (4) retains the exact even conditional variance. It is not an unconditional positive lower bound of the displayed odd term alone.

## Four-vertex obstruction

Take the path \(u-x-y-v\), where \(x,y\) are the source sites and \(u,v\) are the pivots. Put

\[
\tanh J_{xy}=r,\qquad
\tanh J_{ux}=\tanh J_{yv}=t,\qquad
M=\sigma_x+\sigma_y.
\]

The edge-spin variables of a zero-field tree are independent. Summing the pendant pivots leaves the source marginal unchanged, so

\[
\mu(M^2)=2+2r,\quad
\mu(M^4)=8+8r,\quad
-\kappa_4(M)=4(1+r)(1+3r).
\tag{5}
\]

Also

\[
g_u=g_v=(1+r)t,\qquad
q=\mu(\sigma_u\sigma_v)=rt^2,\qquad
T=\operatorname{Cov}(M^2,\sigma_u\sigma_v)
=2t^2(1-r^2).
\tag{6}
\]

For any two-pivot block, the exact Walsh expressions are

\[
P=1+q^2\xi_u\xi_v,\quad
A=g_u^2\xi_u+g_v^2\xi_v,\quad
E=qT\xi_u\xi_v.
\]

Direct averaging over the four overlap patterns yields

\[
C_B:=2\mathbb E_\nu\frac{A^2-E^2}{P}
=2b^{\mathsf T}K^{-1}b
-\frac{2q^2T^2}{1-q^4},
\qquad
2b^{\mathsf T}K^{-1}b
=\frac{4(1+r)^4t^4}{1+r^2t^4}.
\tag{7}
\]

Set \(r=1/2\) and \(t=49/50\), both corresponding to finite positive couplings. Then \(-\kappa_4(M)=15\), whereas

\[
2b^{\mathsf T}K^{-1}b
=\frac{81t^4}{4+t^4}>15,
\qquad
t^4=\frac{5764801}{6250000}>\frac{10}{11}.
\tag{8}
\]

Thus even the full fourth deficit cannot universally dominate twice the odd linear-projection norm. The even term is a genuine correction, not an artifact of the sparse proof. This counterexample does not rule out a smaller universal constant or an estimate under additional hypotheses.

## Star with four source groups

Consider a finite star with hub \(0\), four pairwise disjoint source-leaf sets \(X_1,\ldots,X_4\), and a disjoint pivot-leaf set \(B\). Let

\[
M_j=\sum_{x\in X_j}w_{j,x}\sigma_x,\quad
w_{j,x}\ge0,\quad
u_x=\tanh J_{0x},\quad
a_j=\sum_{x\in X_j}w_{j,x}u_x,
\qquad j=1,2,3,4.
\tag{9}
\]

All sets are finite and the couplings are finite and nonnegative. Each group may contain arbitrarily many source leaves. Statements about a positive numerical deficit take every \(a_j>0\); all displayed identities remain valid in the degenerate case. For a pivot \(i\), put \(t_i=\tanh J_{0i}\) and \(r_i=t_i^2\).

The hub spin is uniform and independent of the edge spins \(\epsilon_v=\sigma_0\sigma_v\). Those edge spins are mutually independent and have means \(\tanh J_{0v}\). Hence the four source groups are conditionally independent given the hub, with \(\mathbb E[M_j\mid\sigma_0]=a_j\sigma_0\). Consequently

\[
\mu(M_jM_k)=a_ja_k\quad(j\ne k),\qquad
\mu(M_1M_2M_3M_4)=\prod_{j=1}^4a_j,
\]

and the full four-source deficit is exactly

\[
\boxed{\quad
-\kappa(M_1,M_2,M_3,M_4)=2\prod_{j=1}^4a_j.
\quad}
\tag{10}
\]

Every term in the product expands into four independent source sums.

## Exact conditional certificate

Define

\[
U(\xi)=\prod_{i\in B}(1+r_i\xi_i),\qquad
V(\xi)=\prod_{i\in B}(1-r_i\xi_i),\qquad
A_0=\frac{U-V}{2},\qquad P=\frac{U+V}{2}.
\tag{11}
\]

For even \(S\subset B\), \(q_S=\prod_{i\in S}t_i\); for odd \(S\), \(\mu(M_j\sigma_S)=a_j\prod_{i\in S}t_i\). Also, for distinct groups \(j,k\),

\[
\operatorname{Cov}(M_jM_k,\sigma_S)=0
\qquad (|S|\text{ even}),
\tag{12}
\]

because \(M_jM_k\) depends only on source edge spins and even \(\sigma_S\) depends only on pivot edge spins. Thus the mixed-source conditional numerators satisfy

\[
A_{jk}=a_ja_kA_0,\qquad E_{jk}=0.
\tag{13}
\]

For completeness, the mixed allocation calculation conditions
\(F_{12}=\mathbb E[s(M_1)s(M_2)\mid\mathcal A]\) and
\(H_{34}=-\mathbb E[d(M_3)d(M_4)\mid\mathcal A]\)
on \(\xi_B\). The corresponding centered conditional means are
\((A_{12}+E_{12})/(2P)\) and \((A_{34}-E_{34})/(2P)\).
The odd-even cross terms integrate to zero under \(\xi\mapsto-\xi\). The resulting certificate is therefore

\[
C_B^{1234}
=2\mathbb E_\nu
\frac{A_{12}A_{34}-E_{12}E_{34}}{P}
=2\left(\prod_{j=1}^4a_j\right)I_B,
\qquad
I_B=\mathbb E\left[\mathbb E[R_0\mid\xi_B]^2\right],
\tag{14}
\]

where \(R_0=\sigma_0\tau_0\) is the hub overlap. The outside expectation in \(I_B\) is under the actual overlap law. Indeed, conditionally on uniform \(R_0\), the observations are independent and

\[
\Pr(\xi_i=y\mid R_0)=\frac{1+R_0r_i y}{2},\qquad
\mathbb E[R_0\mid\xi_B]
=\frac{U-V}{U+V}
=\tanh\!\left(\sum_i\operatorname{atanh}(r_i)\xi_i\right).
\tag{15}
\]

The allocation FKG lower inequality gives \(-\kappa\ge C_B^{1234}\); here that comparison is also directly visible from (10), (14), and \(0\le I_B\le1\).

## Uniform information bound

Let

\[
L_B=\sum_{i\in B}\frac{r_i^2}{1-r_i^2},\qquad
\Lambda_B=\sum_{i\in B}r_i^2.
\]

Then

\[
\boxed{\quad
\frac{L_B}{1+L_B}\le I_B
\le1-\prod_{i\in B}(1-r_i^2)
\le\min\{1,\Lambda_B\}.
\quad}
\tag{16}
\]

For the lower bound, the overlap covariance matrix is
\(D+rr^{\mathsf T}\), where \(D=\operatorname{diag}(1-r_i^2)\), and
\(\mathbb E[R_0\xi_i]=r_i\). Linear projection and the Sherman–Morrison identity give

\[
I_B\ge r^{\mathsf T}(D+rr^{\mathsf T})^{-1}r
=\frac{r^{\mathsf T}D^{-1}r}{1+r^{\mathsf T}D^{-1}r}
=\frac{L_B}{1+L_B}.
\]

For the upper bound, reveal one channel at a time. If the current posterior mean is \(m_0\), the next observation \(Y\), with channel correlation \(r\), has conditional law \((1+m_0rY)/2\). Its updated posterior mean is \(m_1=(m_0+rY)/(1+m_0rY)\). A direct two-point average gives

\[
\mathbb E[m_1^2\mid m_0]-m_0^2
=\frac{r^2(1-m_0^2)^2}{1-r^2m_0^2}
\le r^2(1-m_0^2).
\]

Thus the expected residual variance after that observation is at least \((1-r^2)\) times its previous value. Iteration from the uniform prior gives \(1-I_B\ge\prod_i(1-r_i^2)\). The last bound in (16) follows by expanding the elementary union bound for the product. In particular,

\[
\frac{\Lambda_B}{1+\Lambda_B}\le I_B\le\min\{1,\Lambda_B\}.
\tag{17}
\]

No asymptotic approximation is used in these bounds.

## Dense weak-channel regime

Take \(N\ge2\), \(|B|=m\), and equal pivot couplings chosen so that
\(t_i=N^{-1/2}\), hence \(r_i=N^{-1}\). Distinct pivots have spin correlation \(G(i,k)=N^{-1}\). The exact finite bounds give

\[
\boxed{\quad
\frac{m}{N^2+m-1}\le I_B
\le\min\left\{1,\frac{m}{N^2}\right\}.
\quad}
\tag{18}
\]

In particular the captured fraction is comparable, with absolute constants, to \(m/(N^2+m)\):

\[
\frac{m}{N^2+m}\le I_B\le\frac{2m}{N^2+m}.
\tag{19}
\]

The four source-to-pivot correlations satisfy
\(\mu(M_j\sigma_i)=a_jN^{-1/2}\). Combining (14) and (18),

\[
C_B^{1234}
\ge
\frac{2}{1+(m-1)/N^2}
\sum_{i\in B}\prod_{j=1}^4\mu(M_j\sigma_i).
\tag{20}
\]

Therefore for every \(m\le N^2\), the exact full block certificate is at least the additive four-leg sum on the right without its prefactor. At \(m=N^2\), it captures more than half the full deficit in (10). Meanwhile the two sparse-budget parameters are

\[
s_B=\frac{m-1}{N},\qquad
\eta_B=\frac{m(m-1)}{2N^2}.
\tag{21}
\]

Both diverge along any sequence \(m/N\to\infty\). Hence the dense gain genuinely extends beyond the small-total-budget regime in this solvable family.

For \(m/N^2\to\infty\), (18) implies \(I_B\to1\). Further pivots then repeat information about the same hub overlap. The full deficit (10) remains fixed while the additive pivot sum \(m\prod_ja_j/N^2\) diverges. Thus no universal positive constant can multiply an unrestricted additive pivot sum, even when every even numerator vanishes and all four source supports are disjoint.

## Scope and review

The exact star denominator, posterior update, and information bounds were derived independently in [the tree audit](../msg/tree-dense-allocation.md). The present note extends that calculation to four independent source groups and adds the unrestricted odd projection and the finite four-vertex correction example. These are elementary finite-graph identities; no new historical claim is made.

An [independent review](../msg/allocation-dense-model-review.md) passed the complete derivation, including the mixed allocation normalization, source factorization, counterexample, and finite constants. Direct replica enumeration separately agreed with the mixed conditional identities to numerical precision; it supplements the analytical proof.

The star demonstrates that the sparse budget is not intrinsically necessary and identifies the correct information saturation scale in this model. The four-vertex example separately demonstrates that positive source weights and ferromagnetism do not justify dropping the even correction. A critical-lattice extension still requires control of that correction, or a different lower-bound mechanism.

The [squared-overlap capacity obstruction](../msg/overlap-capacity-fourpoint-obstruction.md) disproves the coefficient-one lower bound based on the inverse of \(K_B=(G(u,v)^2)\), with four distinct source groups on a finite induced cubic graph at unchanged uniform coupling, including \(\beta_c\). Independent positive source sums and the original pair normalizers are retained. Its exact even correction is the mechanism already recorded in (7) and (14); the added scope is the uniform-coupling cubic realization with distinct groups. Smaller coefficients and bounds requiring the full critical lattice remain open.
