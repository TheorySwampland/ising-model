# The absolute-rung clock majorant loses the quadratic observation scale

Ising 3.3.1, P26 contributor manuscript. Finite positive-time calibration.
Author: p26_allocation. No numerical scan or peer mutation. This is a
counterexample to a particular comparison-based upper estimate, not to the
desired bound for the actual even posterior.

## Actual posterior and the proposed majorant

Let a finite zero-field ferromagnetic Ising law have two independent replicas
\(\sigma,\tau\), a nonzero nonnegative source \(X=\sum_xw_x\sigma_x\),
and \(C=EX^2\). Write \(q_i=\sigma_i\tau_i\),
\(m=E[X^2/C\mid q]\), and observe

\[
 dO_i(t)=u_iq_i\,dt+dB_i(t),\qquad u_i\ge0.
                                                        \tag{SG1}
\]

All windows and graphs in this note are finite. Conditional on the endpoint
O(t), the two-spin law is exactly an Ising law on the doubled graph with the
original horizontal couplings and vertical rung couplings
\(r_i=u_iO_i(t)\). This follows because the likelihood term
\(-\frac12t\sum_i u_i^2q_i^2\) is constant. The full path has the same posterior
because its drift is the fixed latent vector. Conditional expectation first
through q then through O gives \(m_t=E_r[X^2/C]\).

Let \(G^+_r\) denote the correlation function on the same doubled graph with
each rung r_i replaced by |r_i|. The finite normalized signed-energy comparison
of the defect unit, signed-energy-product.md (1), at revision
96a3713d1d218cd7ff91208f6275fdaed3a4d859, gives

\[
 \begin{split}
 b_i(t)&=\operatorname{Cov}_t(m,u_iq_i)
       =\frac{u_i}{C}\operatorname{Cov}_r(X^2,\sigma_i\tau_i),\\
 |b_i(t)|&\le B_i(r),\\
 B_i(r)&:=\frac{u_i}{C}\sum_{x\ne y}w_xw_y
  \left[
  G^+_r(\sigma_x,\sigma_i)G^+_r(\sigma_y,\tau_i)
 +G^+_r(\sigma_x,\tau_i)G^+_r(\sigma_y,\sigma_i)
  \right].
 \end{split}                                           \tag{SG2}
\]

The source sum is ordered. The diagonal x=y has already been removed, since
\(\sigma_x^2\) is constant and its covariance is zero. This prevents a spurious
diagonal term from being the cause of the example below. All propagators in
SG2 belong to the **full** positive comparison graph, as the theorem requires.

The actual posterior martingale identity is

\[
 V_m(t):=\operatorname{Var}(m_t)
   =\int_0^t E\sum_i b_i(s)^2\,ds
   \le\int_0^t E\sum_i B_i(r(s))^2\,ds.             \tag{SG3}
\]

A natural proposed way to obtain a quadratic even-response estimate from this
majorant would be \(E\sum_i B_i(r(t))^2\le KtA\), with K uniform over finite
experiments and admissible strengths. The following theorem disproves that
proposal.

## Exact finite family

For each integer n≥2 take the free path with vertices 1,…,n and uniform
coupling

\[
 J_n=2\log n,\qquad a_n=\tanh J_n=\frac{n^4-1}{n^4+1}.
\]

Take \(w_i=1\) at every vertex and \(u_i=n^{-1/2}\). The original free-path
correlations are exactly \(G_n(i,j)=a_n^{|i-j|}\).
Set \(\epsilon_n=2(n-1)/(n^4+1)\). Then

\[
 1-\epsilon_n\le G_n(i,j)\le1,\qquad
 (1-\epsilon_n)n^2\le C_n\le n^2,\qquad
 (1-\epsilon_n)n\le F_i\le n.                       \tag{SG4}
\]

The first inequality uses \(a_n^k\ge1-k(1-a_n)\); the others follow by
summation. Let

\[
 M^{(n)}_{ij}=u_iu_jG_n(i,j)^2,\qquad
 s_i=F_i^2/C_n,\qquad A_n=\sum_i u_i^2s_i^2.
\]

M is a covariance matrix. Every row sum is at most one, so
\(0\preceq M^{(n)}\preceq I\). Cauchy–Schwarz gives s_i≤1, while SG4 gives
\(s_i\ge(1-\epsilon_n)^2\). Consequently

\[
 \boxed{(1-\epsilon_n)^4\le A_n\le1,\qquad A_n\longrightarrow1.}
                                                        \tag{SG5}
\]

The actual source m is nonnegative, has mean one and satisfies
\(m\le n^2/C_n\). Thus

\[
 \boxed{
 0\le V_m(t)\le\operatorname{Var}(m)
 \le\frac{n^2}{C_n}-1
 \le\frac{\epsilon_n}{1-\epsilon_n}=O(n^{-3})
 \quad\hbox{for every }t\ge0.}                       \tag{SG6}
\]

Here the first inequality is conditional-variance contraction and the second
uses \(E m^2\le(n^2/C_n)E m\). The true even response vanishes uniformly in
observation time. This family is not a violation of the desired posterior
theorem.

## Positive comparison layers align at every fixed time

For a realized rung vector r let \(R=\sum_i|r_i|\). Let E be the event in the
positive comparison model that each horizontal layer is constant along its
entire path. Ordinary GKS gives, for every horizontal bond, its correlation at
least a_n. A union bound over the 2(n−1) horizontal bonds yields

\[
 P^+_r(E^c)\le\frac{2(n-1)}{n^4+1}=\epsilon_n.       \tag{SG7}
\]

Conditional on E, write the two layer values as S,T. All horizontal interactions
are constants and the remaining four-state law has weight \(e^{RST}\).
Therefore \(E^+_r[ST\mid E]=\tanh R\). On E all within-layer products equal one
and all cross-layer products equal ST. Consequently, for every x,y,

\[
 G^+_r(\sigma_x,\sigma_y)\ge1-\epsilon_n,\qquad
 G^+_r(\sigma_x,\tau_y)
   \ge\bigl(\tanh R-2\epsilon_n\bigr)_+.             \tag{SG8}
\]

The first bound follows directly from SG4 and GKS. For the second, the
contribution on E is at least \((1-\epsilon_n)\tanh R\), and the complementary
contribution is at least −ε_n. Ferromagnetic nonnegativity permits the positive
part.

Insert SG8 in SG2, use C_n≤n² and count the n(n−1) ordered off-diagonal source
pairs. Writing \(c_n(R)=(\tanh R-2\epsilon_n)_+\), one obtains, for every rung
realization,

\[
 B_i(r)\ge2u_i(1-1/n)(1-\epsilon_n)c_n(R).
\]

The upper bound uses all propagators at most one and SG4. Squaring, summing
and using \(\sum_i u_i^2=1\) gives

\[
 4(1-1/n)^2(1-\epsilon_n)^2c_n(R)^2
 \le\sum_iB_i(r)^2
 \le\frac{4(1-1/n)^2}{(1-\epsilon_n)^2}.             \tag{SG9}
\]

Now average over the **actual** output law. From SG1, at a fixed t>0,

\[
 r_i(t)=\frac{t}{n}q_i+\sqrt{\frac{t}{n}}\,\xi_i,
\]

where, conditional on q, the ξ_i are independent standard normals. For every
possible q configuration,

\[
 R(t)\ge\sqrt{\frac{t}{n}}\sum_{i=1}^n|\xi_i|-t.     \tag{SG10}
\]

The law of large numbers implies R(t)→∞ in probability as n→∞ for every fixed
t>0. This lower bound is uniform in q, so the statement holds under the actual
output mixture, without replacing it by a reference Gaussian measure. Since
\(0\le c_n(R)^2\le1\), bounded convergence in probability gives
\(E c_n(R(t))^2\to1\). SG9 now proves

\[
 \boxed{
 \lim_{n\to\infty}E\sum_iB_i(r(t))^2=4,\qquad
 \lim_{n\to\infty}\frac{E\sum_iB_i(r(t))^2}{A_n}=4
 \quad(t>0).}                                      \tag{SG11}
\]

For any t_0>0 and proposed K>0, choose
\(0<t<\min(t_0,4/K)\). For sufficiently large n the proposed bound
\(E\sum_iB_i^2\le KtA_n\) fails. This is a theorem about the explicit majorant
SG2, retaining the actual output law. A nonpositive K is already impossible
because SG11 is positive.

The upper side of SG9 is uniformly bounded in n≥2. Dominated convergence in
time, ignoring the single point t=0, also gives

\[
 \lim_{n\to\infty}\int_0^tE\sum_iB_i(r(s))^2\,ds=4t,
 \qquad\lim_{n\to\infty}V_m(t)=0.                   \tag{SG12}
\]

Thus direct integration of the valid majorant has a linear small-time cost on
this family, while the actual even response is much smaller. At t=0 the
positive comparison has zero rungs and B_i=0; the loss occurs in a time boundary
layer depending on n. This is consistent with uniform bounds on a fixed number
of initial derivatives of the actual posterior.

## Scope and usable consequence

Every member is a finite nearest-neighbor free ferromagnet with finite positive
couplings, fixed positive source and admissible observation matrix. The couplings
grow with n. This is not the infinite critical cubic model at fixed β_c, and it
does not exclude a geometry-dependent estimate there. Nor does it refute the
signed clock comparison: SG2 remains a valid upper bound.

What fails is its specific use after replacing each random rung by its absolute
value. Their total has size √(tn), although their actual signed sum has order one
at fixed t. The positive comparison layers consequently align and the majorant
loses the small-time gain required by the even channel. Removing constant source
diagonals does not cure the loss.

A positive-time proof must retain cancellation or another source-specific
response bound before taking these absolute values, or use an estimate sharper
than SG2. Neither the clock theorem nor the new initial source-tensor bound pays
that average alone. No original O1–O5 obligation is closed by this calibration.
