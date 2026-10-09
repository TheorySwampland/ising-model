# Local contact dissipation of an actual physical-scale experiment

Unit **Ising 3.3.8**, batch 10. Author: **contact10**.
Date: 2026-10-09 UTC. Status: complete author derivation, awaiting
complete nonauthor review.

For two genuine Gaussian magnetic sources in a fixed scale-ratio window,
the sum of the two single-parity conditional entropy losses, both
evaluated at the initial law, is asymptotic to their microscopic squared
coefficient difference. Its relative error tends to zero even when the
scale difference does. That microscopic norm is a
factor \(\chi_R^{-1}\) below the actual macroscopic source-pair distance.
A genuine reversible heat-bath kernel consequently preserves the scale
experiment for a small fixed multiple of \(\chi_R\) full-parity updates.

The exact DLR residual also determines the first two moments of an
auxiliary heat-bath spectral measure. A vanishing amount of fast spectral
mass dominates its contact energy. Its positive resolvent deficit is
**not** a Lee--Yang root-velocity deficit; an independent-spin comparison
makes that failed identification explicit.

The heat-bath clock does not replace physical dilation. Fixed pure-power
amplitude, the signed scale primitive, full-sequence field selection and
the complete original conformal limit remain open.

## 1. Original state and the precise scale family

Let
\[
 \mu_0=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x-y)=E_0\sigma_x\sigma_y,\qquad
 \chi_R=\sum_{|z|_\infty\le\lfloor R\rfloor}G(z).
 \tag{CT1}
\]
These are the prescribed infinite critical free-state nearest-neighbor
Ising spins, with unit coupling and zero background magnetic field.
For a real summable coefficient array \(h\), write
\[
 S_h=\sum_xh_x\sigma_x,\qquad
 p(h)=\log E_0e^{S_h},\qquad d\mu_h=e^{S_h-p(h)}d\mu_0.
 \tag{CT2}
\]
The sum and density are bounded at each fixed source. Applied fields
below may have either sign.

Fix \(A_0>0\), \(b>1\) and one real center \(c\). The center is fixed
throughout the scale comparison; constants are uniform over its value.
Put
\[
 g_{L,c}(x)=e^{-|x-c|^2/L^2},\quad
 A_c(L)^2=E_0S_{g_{L,c}}^2,\quad
 a_{L,c}(x)=g_{L,c}(x)/A_c(L),\quad Y_{L,c}=S_{a_{L,c}}.
 \tag{CT3}
\]
For \(L,M\in[R,bR]\), \(|\theta|,|\eta|\le A_0\), define
\[
 h=\theta a_{L,c},\quad k=\eta a_{M,c},\quad
 \delta=h-k,\quad d_2=\sum_x\delta_x^2,\quad Q=E_0S_\delta^2.
 \tag{CT4}
\]
The symbol \(d_2\) is a squared norm. When \(Q=0\), the argument below
gives \(\delta=0\); statements dividing by these quantities concern a
nonzero pair.

The adopted, reviewed native inputs are
\[
 A_c(R)^2\asymp R^3\chi_R,\qquad
 cR^{4/3}\le\chi_R\le CR^2,
 \tag{CT5}
\]
CR08's signed translated Schwartz covariance envelope, and SC09's bounded
logarithmic normalizer derivative and genuine source distances. For
\(\tau=|\log(M/L)|\) and \(m=\min(|\theta|,|\eta|)\), they give
\[
 Q\asymp_b(\theta-\eta)^2+m^2\tau^2,\qquad
 D(\mu_h\Vert\mu_k)\asymp_{A_0}Q,\quad
 D(\mu_k\Vert\mu_h)\asymp_{A_0}Q,
 \tag{CT6}
\]
\[
 \mathsf h(\mu_h,\mu_k)^2\asymp_{A_0}Q,\qquad
 \|\mu_h-\mu_k\|_{\rm TV}\asymp_{A_0}\sqrt Q.
 \tag{CT7}
\]
Here \(\mathsf h(P,Q)^2=1-\int\sqrt{dP\,dQ}\), as in SC09, and TV
is supremum over events. The uncapped \(\tau^2\) in CT6 is restricted
to the fixed window. These are distances of the true magnetic laws.

Set
\[
 \epsilon_R=\sqrt{\chi_R/R^3},\qquad
 \rho_R=C_{A_0,b}/A_c(R),\qquad
 \zeta_R=\epsilon_R+\rho_R+\chi_R^{-1}.
 \tag{CT8}
\]
Choose the constant in \(\rho_R\) so that it bounds
\(\|h\|_\infty\vee\|k\|_\infty\). CT5 gives
\(\zeta_R\le C_{A_0,b}R^{-1/2}\); it supplies no exact susceptibility
exponent.

## 2. Microscopic norm of an arbitrarily small scale difference

**Lemma CT-A.** For every sufficiently large real \(R\), uniformly over
CT4,
\[
 \boxed{c_bQ/\chi_R\le d_2\le C_bQ/\chi_R.}
 \tag{CT9}
\]
There is one nonnegative Schwartz envelope \(P_b\), independent of the
pair, \(R\), and \(c\), such that
\[
 \delta_x^2\le C_b\frac{Q}{A_c(R)^2}P_b((x-c)/R).
 \tag{CT10}
\]
No lower bound on the amplitudes or on their scale separation is needed.

**Proof.** First use the continuum Gaussian profiles
\(f_u(z)=e^{-|z|^2/u^2}\), \(u\in[1,b]\). For real \(\alpha,\beta\), put
\[
 q_{\rm e}=(\alpha-\beta)^2+
       \min(|\alpha|,|\beta|)^2|\log(u/v)|^2.
\]
The continuum squared \(L^2\) norm of \(\alpha f_u-\beta f_v\), and
its sampled squared norm divided by \(R^3\), are uniformly comparable
to \(q_{\rm e}\). Here is a relative proof at a vanishing secant.

For opposite coefficient signs, positivity gives the lower bound from
\((|\alpha|+|\beta|)^2\); a common envelope gives the upper bound. For
equal signs, decompose with the smaller absolute coefficient. Dividing
by \(\sqrt{q_{\rm e}}\) gives a linear combination of an endpoint
profile and \((f_v-f_u)/\log(v/u)\), whose two coefficients have squared
sum one, with their signs retained. The quotient extends continuously
in Schwartz space at \(v=u\) to
\(\partial_{\log u}f_u=2|z|^2f_u/u^2\).
For every \(u,v\), including this extension, the endpoint and quotient
are linearly independent as functions of \(|z|^2\). Compactness gives
a positive minimum continuum norm on that coefficient circle and
bounds every Schwartz seminorm. Uniform Riemann summation gives the
same positive sampled lower bound for large \(R\). It is uniform in
the shift \(c\): separate an integer translation and use the same
derivative and tail bounds on a fractional lattice cell. Thus the
quadrature acts on a bounded normalized secant, rather than subtracting
a fixed error from a vanishing difference. The compact family also
gives a common Gaussian times polynomial envelope.

For CT4 take
\[
 \alpha=\theta A_c(R)/A_c(L),\quad
 \beta=\eta A_c(R)/A_c(M),\quad u=L/R,\quad v=M/R.
\]
The normalizer ratios and their reciprocals are bounded on the window;
their logarithmic Lipschitz bound controls increments by \(C_b\tau\).
Decomposing with the smaller endpoint amplitude, then applying the
same argument to inverse ratios, proves
\(q_{\rm e}\asymp_b(\theta-\eta)^2+m^2\tau^2\asymp_b Q\).
The sampled norm is comparable to \(R^3Q/A_c(R)^2\).
CT5 proves CT9 and the common envelope proves CT10. \(\square\)

## 3. A local contact secant under the genuine magnetic law

Let
\[
 \ell_x=\beta_c\sum_{y\sim x}\sigma_y,\quad
 m_x^h=\tanh(\ell_x+h_x),\quad v_x^h=1-(m_x^h)^2,\quad
 D_x^h=\sigma_x-m_x^h.
 \tag{CT11}
\]
Write \(v_x=v_x^0\) and
\(\kappa=E_0v_0\in[\operatorname{sech}^2(6\beta_c),1]\).
The summable tilt and finite-set DLR give
\[
 E_h[D_x^hF]=E_h[v_x^h\partial_xF],\qquad
 \partial_xF=\tfrac12(F|_{\sigma_x=1}-F|_{\sigma_x=-1}).
 \tag{CT12}
\]
Given all spins of the opposite parity, spins in either parity are
independent with these Bernoulli means. To justify the infinite
assertion, apply finite-set DLR to every finite subset of that parity,
whose parameters depend only on the opposite parity, and condition
down. These finite-dimensional specifications determine the countable
product. No auxiliary uniqueness or mixing assumption is used.

### Local averaging with the actual difference weight

Ding--Song--Sun and FKG, passed through finite free boxes and summable
source truncation as in SC24, give
\[
 0\le\operatorname{Cov}_{\mu_z}(\sigma_x,\sigma_y)\le G(x-y)
                \quad\text{for every real }z\in\ell^1.
 \tag{CT13}
\]
For bounded local functions define
\[
 l_x(F)=\tfrac12\sup_\sigma
       |F(\sigma_x=1)-F(\sigma_x=-1)|.
\]
The four FKG inequalities for
\(\sum_xl_x(F)\sigma_x\pm F\) and
\(\sum_yl_y(H)\sigma_y\pm H\) imply
\[
 |\operatorname{Cov}_{\mu_z}(F,H)|
       \le\sum_{x,y}l_x(F)l_y(H)G(x-y).
 \tag{CT14}
\]
This is LE32 in the actual tilted law, including overlapping supports.
It is not a covariance matrix-order assertion.

For a nonzero pair put \(V_\delta=d_2^{-1}\sum_x\delta_x^2v_x\).
Each \(v_x\) has bounded oscillations supported on the six neighbors.
CT10 and the translated-envelope estimate CR22 yield
\[
 \boxed{\sup_{z\in\ell^1(\mathbb Z^3;\mathbb R)}
         \operatorname{Var}_{\mu_z}V_\delta\le C_b\epsilon_R^2.}
 \tag{CT15}
\]
Indeed the numerator variance is bounded by finitely many forms
\(C\sum_{x,y}\delta_x^2\delta_y^2G(x-y+\omega)\), \(|\omega|\le2\).
Their upper bound is
\(C_b(Q/A_c(R)^2)^2R^3\chi_R\).
The lower microscopic norm in CT9 divides this by a quantity of order
\((QR^3/A_c(R)^2)^2\), giving CT15. Bounded weighted sums and truncation
pay the infinite summation.

Since \(E_0V_\delta=\kappa\), and for \(j=h,k\)
\[
 \|d\mu_j/d\mu_0\|_{L^2(\mu_0)}\le e^{A_0^2},
\]
Cauchy--Schwarz gives
\(|E_jV_\delta-\kappa|\le C_{A_0,b}\epsilon_R\).
The density bound uses the variance-one positive-source Gaussian
exponential bound, together with \(p(j)\ge0\).
Combining this mean estimate with CT15 at \(j\) proves
\[
 \boxed{\|V_\delta-\kappa\|_{L^2(\mu_j)}
          \le C_{A_0,b}\epsilon_R,\qquad j=h,k.}
 \tag{CT16}
\]

Define the actual contact secant
\[
 \mathcal C_{h,k}=d_2^{-1}\sum_x\delta_x(m_x^h-m_x^k).
 \tag{CT17}
\]
The identity
\[
 m_x^h-m_x^k=\delta_x\int_0^1
      \operatorname{sech}^2(\ell_x+k_x+s\delta_x)\,ds
\]
and \(|(\operatorname{sech}^2)'|\le2\) show pointwise
\(|\mathcal C_{h,k}-V_\delta|\le C\rho_R\). Therefore
\[
 \boxed{\|\mathcal C_{h,k}-\kappa\|_{L^2(\mu_h)}
       +\|\mathcal C_{h,k}-\kappa\|_{L^2(\mu_k)}
       \le C_{A_0,b}(\epsilon_R+\rho_R).}
 \tag{CT18}
\]
This controls the random local response under finite critical magnetic
tilts, uniformly for differences tending to zero arbitrarily fast.

### The adaptive residual budget has a matching tilted version

For deterministic \(u\in\ell^2\), let \(U\) be an admissible adaptive
record of original spins under \(\mu_h\), and \(A(U)\) its distinct
queried sites. Then
\[
 \boxed{\left\|E_h\left[\sum_xu_xD_x^h\mid U\right]\right\|_2^2
       \le2E_h\sum_{x\in A(U)}u_x^2v_x^h.}
 \tag{CT19}
\]
The strategy uses only its independent seed and recorded past; repeated
locations return the same spin. Reveal the opposite parity only in the
proof, without feeding the extra information into the decisions. The
fresh-query martingale in the other parity has predictable variance
\(\sum u_x^2v_x^h\). Projecting back and adding the two parity
contributions proves CT19. These martingales are \(L^2\)-bounded by
\(\sum u_x^2\), so finite-support approximation and increasing
filtrations cover stopping, infinite coefficients and a countable
lifetime. This is LE-A's argument in its matching tilted DLR law.
It implies no strong convergence of a projected score.

## 4. Relative entropy of one genuine parity update

For \(\mathcal A=\mathcal E\) or \(\mathcal O\), denote by
\(P_{\mathcal A}^k\) conditional expectation under \(\mu_k\) given
all spins outside \(\mathcal A\). Its Markov kernel keeps those
spins and resamples the selected parity from the actual conditional
product law. The kernel exists by CT12 and preserves \(\mu_k\).
One such update is a full-parity heat-bath step, not a single site query.

For \(p_u(s)=e^{us}/(2\cosh u)\), \(s=\pm1\), put
\[
 \mathfrak d_x(h\Vert k)
   =D(p_{\ell_x+h_x}\Vert p_{\ell_x+k_x}),\qquad
 \mathfrak L_{h,k}=\sum_x\mathfrak d_x(h\Vert k).
\]
With \(F=\log\cosh\), exact Taylor integration gives
\[
 \mathfrak d_x(h\Vert k)
  =\delta_x^2\int_0^1s\,F''(\ell_x+k_x+s\delta_x)\,ds
  \le\tfrac12\delta_x^2.
 \tag{CT20}
\]
The conditional product and relative-entropy chain rule give
\[
 \begin{split}
 \mathcal D_{\mathcal A}(h\Vert k)
 &:=E_h\sum_{x\in\mathcal A}\mathfrak d_x(h\Vert k)\\
 &=D(\mu_h\Vert\mu_k)-D(\mu_hP_{\mathcal A}^k\Vert\mu_k)\\
 &=D(\mu_h\Vert\mu_hP_{\mathcal A}^k).
 \end{split}
 \tag{CT21}
\]
The updated density relative to \(\mu_k\) is
\(P_{\mathcal A}^k(d\mu_h/d\mu_k)\). Conditioned on the retained
parity, each factor has the genuine Bernoulli KL above. First truncate
the source difference \(\delta\) to finite support, keeping \(k\)
fixed. Only finitely many factors of the conditional product ratio
then differ from one. The \(\ell^1\) convergence makes the density and
the retained-parity conditional density converge uniformly, and both
stay bounded above and below at this fixed pair. The summable CT20
bound passes the product KL. This pays the complete parity without
identifying an unexamined decreasing-filtration tail with that parity.
The updated first law is not asserted to be another magnetic tilt.

Pointwise,
\[
 \left|\mathfrak L_{h,k}
             -\tfrac12\sum_x\delta_x^2v_x\right|\le C\rho_Rd_2.
\]
Hence
\[
 \boxed{\left\|\frac{\mathfrak L_{h,k}}{d_2}-\frac\kappa2
                        \right\|_{L^2(\mu_h)}
             \le C_{A_0,b}(\epsilon_R+\rho_R),}
 \tag{CT22}
\]
and
\[
 \boxed{\mathcal D_{\mathcal E}(h\Vert k)+
        \mathcal D_{\mathcal O}(h\Vert k)
     =\frac\kappa2d_2+
           O_{A_0,b}((\epsilon_R+\rho_R)d_2).}
 \tag{CT23}
\]
Both summands in CT23 are evaluated under the same initial \(\mu_h\).
Their sum is not the entropy loss of two successive even/odd updates.
The reversed pair has the same leading term. In particular, for every
nonzero pair at sufficiently large \(R\),
\[
 \frac{\mathcal D_{\mathcal E}(h\Vert k)+
       \mathcal D_{\mathcal O}(h\Vert k)}
      {D(\mu_h\Vert\mu_k)}
              \asymp_{A_0,b}\chi_R^{-1}.
 \tag{CT24}
\]
This is a local dissipation ratio in the true scale experiment. It
does not iterate the magnetic-family calculation after an unrestricted
number of updates.

## 5. Square-root likelihood energy and its coefficient

Define the random-parity heat-bath operator
\[
 K_k=\tfrac12(P_{\mathcal E}^k+P_{\mathcal O}^k)
                     \quad\text{on }L^2(\mu_k).
 \tag{CT25}
\]
It is a positive self-adjoint Markov contraction with spectrum in
\([0,1]\), since both summands are orthogonal projections. A step
chooses the parity with an independent fair coin and performs its
genuine update. The coin need not be retained.

Let \(f=d\mu_h/d\mu_k\), \(r=\sqrt f\), and
\[
 \mathcal E_k(r)=\langle r,(I-K_k)r\rangle_{\mu_k},\qquad
 \|r\|_2=1.
 \tag{CT26}
\]
The squared conditional Bernoulli affinity at \(x\) is
\[
 q_x=\frac{\cosh^2(\ell_x+(h_x+k_x)/2)}
           {\cosh(\ell_x+h_x)\cosh(\ell_x+k_x)}.
\]
For one parity put \(U_{\mathcal A}=\sum_{x\in\mathcal A}-\log q_x\).
Then exactly
\[
 \|r\|_2^2-\|P_{\mathcal A}^kr\|_2^2
                     =E_h[1-e^{-U_{\mathcal A}}].
 \tag{CT27}
\]
Indeed, conditioned on the retained parity,
\(P_{\mathcal A}^kr\) equals the square root of its marginal density
times the product conditional affinity. Squaring and integrating with
\(\mu_k\) changes the retained marginal to the \(\mu_h\) marginal.
Thus the expectation on the right really is \(E_h\).
The infinite product converges by the following summable bound.

The exact central second difference of \(F=\log\cosh\) is
\[
 -\log q_x=\delta_x^2\int_{-1/2}^{1/2}(1/2-|s|)
 F''(\ell_x+(h_x+k_x)/2+s\delta_x)\,ds.
 \tag{CT28}
\]
The triangular weight integrates to \(1/4\). Thus
\(0\le U_{\mathcal A}\le\frac14\sum_{x\in\mathcal A}\delta_x^2\), and
\[
 \left|U_{\mathcal A}
          -\tfrac14\sum_{x\in\mathcal A}\delta_x^2v_x\right|
                    \le C\rho_Rd_2.
\]
Use \(0\le u-(1-e^{-u})\le u^2/2\), sum both parities, and apply
CT16. The result is
\[
 \boxed{\mathcal E_k(r)
     =\frac\kappa8d_2+
        O_{A_0,b}((\epsilon_R+\rho_R+d_2)d_2)
     =\frac\kappa8d_2+O_{A_0,b}(\zeta_Rd_2).}
 \tag{CT29}
\]
Here \(d_2\le C_{A_0,b}/\chi_R\). There is also the exact general bound
\[
                     0\le\mathcal E_k(r)\le d_2/8
 \tag{CT30}
\]
for any two summable real magnetic sources, without the scale-window
assumption. The coefficients in CT23, CT28 and CT29 respectively come
from the KL Taylor weight, the squared affinity, and the random choice
between the two parities.

## 6. Many local updates retain the genuine scale experiment

**Theorem CT-B.** For every integer \(n\ge0\),
\[
 \boxed{\mathsf h(\mu_h,\mu_hK_k^n)^2
    \le n\,\mathcal E_k(\sqrt{d\mu_h/d\mu_k})
    \le\frac n8d_2\le C_b\frac n{\chi_R}Q.}
 \tag{CT31}
\]
For some \(c_{A_0,b}>0\), whenever \(0\le n\le c_{A_0,b}\chi_R\),
both directed KL distances, squared Hellinger distance and TV distance
of \(\mu_hK_k^n\) from \(\mu_k\) have the same respective orders
\(Q,Q,Q,\sqrt Q\) as the unupdated pair.

**Proof.** On the stationary length-\(n\) path of \(K_k\), compare
the probability densities \(f(\sigma_0)\) and \(f(\sigma_n)\).
Their affinity is
\[
 E_{\rm stat}[r(\sigma_0)r(\sigma_n)]
                         =\langle r,K_k^nr\rangle_{\mu_k}.
\]
Their first-coordinate marginals are respectively \(\mu_h\) and
\(\mu_hK_k^n\), using reversibility for the second. Data processing
bounds their squared Hellinger distance by
\(\langle r,(I-K_k^n)r\rangle\).
Apply \(1-s^n\le n(1-s)\) on \([0,1]\) to the positive self-adjoint
contraction. CT30 and CT9 finish CT31. In particular this proof does
not assume that intermediate updated laws stay in the magnetic family.

By CT7 and the Hellinger triangle inequality,
\[
 \mathsf h(\mu_hK_k^n,\mu_k)
 \ge\mathsf h(\mu_h,\mu_k)
                  -C_b\sqrt{n/\chi_R}\sqrt Q.
\]
The bound \(\operatorname{TV}(P,Q)\le\sqrt2\,\mathsf h(P,Q)\)
gives the analogous TV lower estimate. A small fixed upper bound on
\(n/\chi_R\) preserves the positive constants. Upper distances
contract under \(K_k^n\), which leaves \(\mu_k\) exactly invariant.
Both KL lower bounds follow from retained squared Hellinger; both
upper bounds follow from data processing in their respective
orientations. \(\square\)

There is one **known anchor** \(k\), fixed throughout the comparison;
every alternative \(h\) is acted on by that same transition rule.
The rule does not learn the unknown alternative scale. The theorem
does not assert retention of all pairs by one anchor-free kernel.
At \(k=0\) the rule is the ordinary zero-field equilibrium heat bath.
Its time counts full-parity updates, rather than individual spin
queries, logarithmic physical scale, or RG steps.

## 7. The residual determines a different spectral response

Use the already established LE8--LE9 structure, credited there to
unit 3.3.2:
\[
 R(u)=\sum_xu_xD_x,\qquad E_0[D_x\sigma_y]=\kappa1_{\{x=y\}},
\]
\[
 \operatorname{Var}_0R(u)
 =s_D\sum_xu_x^2+
       a_D\sum_{\{x,y\}:x\sim y}(u_x-u_y)^2,\qquad s_D>0,\ a_D>0.
 \tag{CT32}
\]
Every unordered edge is counted once. The finite-star coercivity and
the separate white-noise theorem are established antecedents; neither
is claimed as new here.

Set \(\mathcal L_0=I-K_0\). Conditional expectation of a linear source
gives the exact identity
\[
                         \mathcal L_0S_u=R(u)/2.
 \tag{CT33}
\]
Consequently
\[
 \langle S_u,\mathcal L_0S_u\rangle=\frac\kappa2\sum_xu_x^2,\qquad
 \langle S_u,\mathcal L_0^2S_u\rangle
 =\frac14\left[s_D\sum_xu_x^2+
             a_D\sum_{\{x,y\}}(u_x-u_y)^2\right].
 \tag{CT34}
\]
Finite support proves the identities first. Conditional expectation
is an \(L^2\) contraction, and CT32 pays the residual limit, so
Gaussian summable sources follow. No formal infinite generator sum
is needed.

Let \(\nu_{L,c}\) be the spectral probability measure of
\(\mathcal L_0\) at the variance-one vector \(Y_{L,c}\).
Its variable \(\omega\in[0,1]\) is a heat-bath relaxation frequency.
For \(u=a_{L,c}\) and \(d_L=\sum_xa_{L,c}(x)^2\),
\[
 d_L\asymp\chi_L^{-1},\qquad
 \sum_{\{x,y\}}(a_{L,c}(x)-a_{L,c}(y))^2\le CL^{-2}d_L.
 \tag{CT35}
\]
The gradient estimate follows by integrating the Gaussian derivative
over each unit edge, summing its Schwartz envelope, and using the
positive sampled \(L^2\) lower Riemann bound. It is uniform in real
centers and scales.

Writing \(m_j(L)=\int\omega^j\nu_{L,c}(d\omega)\), CT34 gives
\[
 m_1(L)=\kappa d_L/2\asymp\chi_L^{-1},\qquad
 \boxed{\frac{m_2(L)}{m_1(L)}
     =\frac{s_D}{2\kappa}+O(L^{-2})=:r_*+O(L^{-2}),\quad r_*>0.}
 \tag{CT36}
\]
Thus \(\nu_{L,c}\Rightarrow\delta_0\) along every real scale, but
a fixed fast band has mass precisely of order \(\chi_L^{-1}\):
\[
 \boxed{c\chi_L^{-1}\le\nu_{L,c}([\omega_*,1])
                              \le C\chi_L^{-1}}
 \tag{CT37}
\]
for a fixed \(\omega_*>0\). Indeed choose \(\omega_*=r_*/4\);
for large \(L\), \(m_2/m_1\ge r_*/2\). The inequality
\(m_2\le\omega_*m_1+\nu([\omega_*,1])\) gives the lower bound.
Markov's inequality \(\nu([\omega_*,1])\le m_1/\omega_*\) gives
the upper bound. The same upper estimate at any positive fixed cutoff
proves the weak limit. The bulk is also localized on the slow scale:
\[
 \nu_{L,c}([0,M/\chi_L])\ge1-C/M,\qquad M>0,
 \tag{CT38}
\]
trivially when the cutoff exceeds one.
A vanishing fast mass contributes a fixed fraction of the first
contact moment. A single relaxation rate of order \(\chi_L^{-1}\)
cannot reproduce CT36.

Define the Dirichlet-weighted probability measure
\[
 d\widehat\nu_{L,c}(\omega)=
                \frac{\omega}{m_1(L)}\,d\nu_{L,c}(\omega).
 \tag{CT39}
\]
Its mean tends to \(r_*>0\). Hence for every fixed \(u>0\),
\[
 \boxed{
 1-\int\frac{\widehat\nu_{L,c}(d\omega)}{1+u\omega}
 \ge\frac{u}{1+u}\frac{m_2(L)}{m_1(L)}
 \ge\frac{ur_*}{2(1+u)}}
 \tag{CT40}
\]
at every sufficiently large real scale.

This is **not** RD09's measure \(\Omega_t\). RD weights positive
velocities of Lee--Yang roots under a change of magnetic source.
CT39 weights relaxation frequencies of a specified heat-bath
operator. No comparison, equality or intertwining between them has
been proved.

A concrete comparison rules out a general identification. At inverse
temperature zero, take \(n\) independent symmetric Ising spins and
\(X_n=n^{-1/2}\sum_{j=1}^n\sigma_j\), with any spatial parity
assignment. The random-parity heat bath has
\(\mathcal L_0X_n=X_n/2\); both spectral measures in CT39 are
\(\delta_{1/2}\), with resolvent deficit \(u/(2+u)\). Nevertheless
\[
 E e^{zX_n}=\cosh(z/\sqrt n)^n\longrightarrow e^{z^2/2}
\]
locally uniformly in \(z\), by expanding \(\log\cosh(z/\sqrt n)\)
on each fixed disk. The scalar limit is Gaussian. This different-
temperature comparison excludes the bare spectral identification;
it does not refute the critical three-dimensional problem.

## 8. What has become summable, and what has not

The relative local coefficients CT18, CT22 and CT29 have errors at
most \(C\zeta_R\le CR^{-1/2}\). They are integrable in logarithmic
physical scale and summable on a geometric schedule. Because the
error multiplies the actual squared difference, there is no positive
scale-gap threshold.

Their leading term is the microscopic DLR constant \(\kappa\) times
the lattice \(\ell^2\) metric. The global magnetic metric is the
original covariance quadratic form \(Q\), separated by the factor
\(\chi_R^{-1}\) in CT9. Thus these paid errors do not make the
centered global dilation integral
\(\int[s_c(t)-(3-\kappa_{\rm amp})]\,dt\) Cauchy.
Here \(\kappa_{\rm amp}=3-\Delta_\sigma\) is a candidate amplitude
exponent; it is distinct from \(\kappa=E_0v_0\).

CT31 shows why a fixed number of local heat-bath sweeps cannot
supply a uniform contraction selecting a critical scale law: the
genuine magnetic experiment changes by at most a relative
\(C\sqrt{n/\chi_R}\). At times of order \(\chi_R\) or larger,
no matching convergence or contraction theorem has been paid.
CT36--CT40 identify an amplified local contact layer, but its
frequency distribution does not select the Lee--Yang roots or the
signed physical-scale primitive.

The complete target remains unproved and unrefuted: one fixed pure
power and positive constant, all real meshes, strong \(\mathcal S'\)
law and every fixed real Schwartz mixed moment, a non-Gaussian field,
the complete scalar OS package including clustering, smooth separated
kernels with the exact standard two-point function, and every finite-
image Möbius transformation including special conformal transformations.

## 9. Source and verification scope

Repository AGENTS.md, this unit's ENTRY.md, input/problem.md and
input/README.md were read completely before this branch. AGENTS2.md
was not read. Only this assigned new manuscript, its new attempt
record and temporary source receipts were written. There was no
staging, commit, forum action or other-unit modification.

Actual adopted own-unit sources:

* LE09 main, complete 608 LF, and its complete nonauthor review:
  exact original residual, conditional-parity proof, local covariance
  domination and the already attributed CT32 structure. The
  white-noise theorem is not a premise of CT31 or CT34.
* CR08 main lines 1--85 and 251--357, containing the summable-field
  passage and the complete translated finite-block envelope proof;
  its complete 289-LF nonauthor review. The pinned observation chain
  outside this scope is not adopted.
* SC09 main lines 23--124, 172--516 and 690--779, and its complete
  nonauthor review: the actual normalizer, small-separation metric,
  arbitrary-field source comparison and genuine KL/Hellinger/TV proof.
  The review retains checked provenance of its older spectral input;
  this is not a fresh re-verification of that entire ancestry.
* RD09 main Section 5, lines 434--625, read to delimit its distinct
  root-velocity measure. No RD09 theorem is a premise of CT-A or
  CT-B, and no independent RD09 review is claimed in this branch.

Fresh primary reading of
[Ding--Song--Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3)
covered finite model (1.1), Theorem 1.1, Corollary 1.3, the boundary
interpretation, Remark 1.4 and both complete Section 3 deductions of
Corollary 1.3. The full two-parameter induction is an established
primary theorem, not a newly reconstructed proof. No high-temperature
mixing theorem is used at criticality.

For overlap screening the current full tree at commit
1b13e762a9e22e6ad3301324844fcd07a5fa73c1 was available. A filename
screen found no heat-bath or Glauber title. The first 90 requested
lines of Defect's parity-source-information-transfer.md and
parity-local-score.md were read at that commit. They concern four-
replica site parity and thermal edge changes. They are not theorem
inputs or complete file reads, and imply no global novelty claim.
Exact objects and returned-prefix identities are retained in the log.

**New mathematical programs executed: zero. Old checker reruns: zero.**
All profile, DLR, product-affinity and spectral arguments are analytic.
Metadata calculations are not independent mathematical verification.
A complete nonauthor review is required before publication.

