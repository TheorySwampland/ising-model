# Field-weighted cuts, a joint pressure limit, and loss in the critical window

Unit: **Ising 3.3.8**. Batch 06. Date: 2026-10-09 UTC.
Proof author: **radius06**. **Root supplied the finite-graph edge-response
candidate and the direction of applying it to the slow-source pressure
argument.** The estimates, infinite-state passages, joint-window theorem,
and critical-window obstruction below were developed by radius06.

**Status.** These are proved estimates for the original nearest-neighbor
model and its explicitly specified deleted-edge comparisons. A source-dependent
surface estimate gives a relative local-pressure limit when
\(M(u)/u=o(L)\), where \(M\) is the original uniform-field free magnetization.
This includes \(u=L^{-\alpha}\), \(0<\alpha<1\). The same sufficient window
provably excludes every bounded critical normalized strength
\(u=\theta/\Gamma_L\). Moreover, independent free blocks of side \(r\)
lose asymptotically all of that source pressure whenever
\(\chi_r/\chi_{\lfloor L\rfloor}\to0\).
No pure-power normalizer, magnetic exponent, non-Gaussian limit, or full
sequence field limit is asserted.

## 1. The finite-graph edge estimate

On a finite graph \(V,E\), use dimensionless couplings \(K_e\ge0\) and
dimensionless source \(h_x\ge0\):
\[
 Z_K(h)=\sum_{\sigma\in\{-1,1\}^V}
  \exp\left\{\sum_{e=xy}K_e\sigma_x\sigma_y+\sum_xh_x\sigma_x\right\},
 \qquad p_K(h)=\log Z_K(h)-\log Z_K(0).
 \tag{FW1}
\]
There is no additional factor of \(\beta\) in \(h\). For the original
nearest-neighbor model \(K_e=\beta_c\). All vertices in FW1 are free;
arbitrary signed fields produced by conditioning spins are outside this
section's hypotheses.

Write \(m_{K,h}(x)=\langle\sigma_x\rangle_{K,h}\),
\(C_{K,h}(x,y)=\operatorname{Cov}_{K,h}(\sigma_x,\sigma_y)\), and
\(G_K(x,y)=\langle\sigma_x\sigma_y\rangle_{K,0}\).
The finite GKS and GHS inequalities give
\[
 \begin{split}
 &\operatorname{Cov}_{K,h}(\sigma_A,\sigma_B)\ge0,\\
 &0\le C_{K,h}(x,y)\le G_K(x,y),\\
 &\partial_{h_z}C_{K,h}(x,y)
     =\langle\sigma_x;\sigma_y;\sigma_z\rangle_{K,h}\le0 .
 \end{split}
 \tag{FW2}
\]
The last inequality holds for repeated vertices too. The middle upper
bound follows by integrating the last one from \(0\) to \(h\); it is
entrywise, with no Loewner comparison being inferred.

For clarity, the GKS fact needed here has an elementary finite proof.
Expand the Boltzmann factors with nonnegative coefficients to obtain
\(\langle\sigma_A\rangle\ge0\). For the GKS covariance inequality take two
independent copies \(\sigma,\tau\) and put
\(s_i=(\sigma_i+\tau_i)/2,\ t_i=(\sigma_i-\tau_i)/2\).
The expression \(\sigma_A-\tau_A\) is a sum, with coefficient \(2\),
of monomials having an odd number of \(t\)'s. The doubled density has
exponent
\[
 2\sum_{e=ij}K_e(s_is_j+t_it_j)+2\sum_i h_i s_i .
\]
After expanding this density, every coefficient in
the numerator of
\(\frac12 E[(\sigma_A-\tau_A)(\sigma_B-\tau_B)]\)
is nonnegative. Each monomial's mean under the independent, uniform
local pairs \((s_i,t_i)\in\{(\pm1,0),(0,\pm1)\}\) is nonnegative:
it vanishes if an odd sign remains or both coordinates have positive
powers, and otherwise is positive. Absolute convergence of the finite
exponential expansion proves the required covariance sign.
The classical GHS input and its precise field hypotheses are sourced in
Section 7.

For an edge \(e=xy\), differentiate FW1 at fixed \(h\):
\[
 \begin{split}
 \partial_{K_e}p_K(h)
 &=\langle\sigma_x\sigma_y\rangle_{K,h}
       -\langle\sigma_x\sigma_y\rangle_{K,0}\\
 &=m_{K,h}(x)m_{K,h}(y)+C_{K,h}(x,y)-G_K(x,y).
 \end{split}
 \tag{FW3}
\]
The first expression is nonnegative: integrate
\(\sum_z h_z\operatorname{Cov}_{K,th}
(\sigma_x\sigma_y,\sigma_z)\ge0\) over \(0\le t\le1\).
The second expression and FW2 bound it above by
\(m_{K,h}(x)m_{K,h}(y)\).
GKS also gives
\(\partial_{K_{yz}}m_{K,h}(x)
=\operatorname{Cov}_{K,h}(\sigma_x,\sigma_y\sigma_z)\ge0\).
Therefore, for any \(K^0\le K^1\), interpolation along
\(K^t=K^0+t(K^1-K^0)\) proves
\[
 \boxed{
 0\le p_{K^1}(h)-p_{K^0}(h)
 \le\sum_{e=xy}(K^1_e-K^0_e)
                 m_{K^1,h}(x)m_{K^1,h}(y).}
 \tag{FW4}
\]
Vanishing couplings, disconnected graphs, and zero source entries cause
no difficulty. In particular deleting edges of strength \(\beta_c\)
costs at most \(\beta_c\), rather than \(2\beta_c\), times their
endpoint magnetization products.

Integrating the field derivative of a single spin mean gives a further
original-covariance bound:
\[
 0\le m_{K,h}(x)
 =\int_0^1\sum_z h_z C_{K,th}(x,z)\,dt
 \le\sum_z G_K(x,z)h_z.
 \tag{FW5}
\]
This proves the candidate estimate with the full-model convolution on
both endpoints; it does not replace it by a susceptibility of an
isolated small block.

## 2. Free-state passage and an actual box boundary

Let \(K\) be any nearest-neighbor coupling family on \(\mathbb Z^3\)
with \(0\le K_e\le\beta_c\). Its free zero-field state is obtained by
free finite-box exhaustion. GKS monotonicity of finite spin monomials,
followed by their finite Walsh expansion, gives consistent local
limits. The resulting prescription also applies when some edges
are absent.

For a fixed nonnegative \(h\in\ell^1(\mathbb Z^3)\), define
\[
 p_K(h)=\log E_{\mu_K^{\rm f}}\exp\{\sigma(h)\},\qquad
 d\mu_{K,h}^{\rm f}=e^{\sigma(h)-p_K(h)}d\mu_K^{\rm f},
 \qquad \sigma(h)=\sum_x h_x\sigma_x.
 \tag{FW6}
\]
The source sum converges uniformly over all spin configurations.
Its tail is bounded by the \(\ell^1\) norm of the omitted coefficients.
Thus both its pressure and every finitely inserted tilted spin moment
are limits of their free finite-box expressions with the truncated
source. This is a fixed-source passage at each \(L,u\); no uniform
thermodynamic susceptibility is required.

For \(0\le K^0\le K^1\le\beta_c\), if \(K^1-K^0\) is supported
on a finite edge set, passing FW4 and FW5
through this exhaustion gives
\[
 \boxed{
 0\le p_{K^1}(h)-p_{K^0}(h)
 \le\sum_{e=xy}(K^1_e-K^0_e)m_{K^1,h}(x)m_{K^1,h}(y)
 \le\sum_{e=xy}(K^1_e-K^0_e)(G_{K^1}h)(x)(G_{K^1}h)(y).}
 \tag{FW7}
\]
Here \(G_{K^1}\) is the zero-field covariance of the same infinite
free graph. Passage in the last convolution is justified by
\(0\le G\le1\) and \(h\in\ell^1\).
All differentiated identities used to prove FW7 were finite-graph
identities before passage.

In particular, let \(\Lambda\subset\mathbb Z^3\) be a finite box and
\(h\) be supported in \(\Lambda\). Delete exactly
\(\partial_E\Lambda=\{xy:x\in\Lambda,y\notin\Lambda,\ x\sim y\}\).
The cut free state factors into the free Ising law on \(\Lambda\)
and the free law on its exterior. The exterior has zero source,
so its partition-function ratio is one. Consequently
\[
 0\le p_{\rm full}(h)-p_\Lambda^{\rm f}(h)
 \le\beta_c\sum_{xy\in\partial_E\Lambda}
                   m_{{\rm full},h}(x)m_{{\rm full},h}(y).
 \tag{FW8}
\]
This cuts the boundary of the actual original infinite graph.
It does not condition on a random boundary and apply GHS to the
resulting mixed field. For a source also outside \(\Lambda\), the
exterior source pressure must instead be retained, or its removal
must be bounded as in Section 4.

For an infinite set of deleted edges, the same finite-exhaustion
argument proves FW7 as an extended-real upper bound with a possibly
infinite sum. No finite estimate follows by summing a constant bound
over an entire infinite grid. The independent-block pressure used
in Section 6 is defined by its absolutely convergent source-pressure
sum, not by an unjustified infinite interpolation derivative.

## 3. Uniform-field magnetization and a weighted surface estimate

For \(u\ge0\), define the original uniform-field free magnetization
by a directed free-volume limit
\[
 M(u)=\lim_{N\to\infty}
       \langle\sigma_0\rangle^{\rm f}_{[-N,N]^3,u},
 \qquad
 \phi(u)=\lim_{N\to\infty}N^{-3}p^{\rm f}_{B_N}(u\mathbf1),
 \quad B_N=\{0,\ldots,N-1\}^3.
 \tag{FW9}
\]
The existence of the pressure limit in FW9 follows below from the
averaged magnetizations. It is the same \(\phi\) as in PL21--PL23;
no pressure-limit theorem is required as an additional premise here.
Uniform \(u\) in FW9 is not an \(\ell^1\) source. It is defined by its
own free-volume limit and is used as an upper envelope for the
localized \(\ell^1\) sources.

GKS makes the finite-volume magnetizations increase under enlarging
the graph and under increasing the nonnegative field. Cofinality
and translation of the exhausting boxes give a translation-invariant
limit. Thus every magnetization on a finite subgraph of the original
cubic lattice, or on an infinite free graph obtained by decreasing its
couplings, with \(K\le\beta_c\) and \(0\le h_x\le u\), is at most \(M(u)\).
This conclusion for localized fields follows by finite-volume field
comparison and FW6; it does not assume uniqueness in a uniform
nonzero field.

One has \(\tanh u\le M(u)\le1\), \(M(0)=0\), and \(M\) is
nondecreasing and concave on \([0,\infty)\). Concavity follows from
GHS in the uniform field direction and pointwise free-volume
passage. These assertions do not require a continuity claim at
zero.

The spatial average of the uniform-field magnetizations in \(B_N\)
converges to \(M(u)\): the upper bound is \(M(u)\); for sites at
distance at least \(R\) from the boundary the lower bound is the
center magnetization of the free radius-\(R\) cube. First send
\(N\to\infty\) and then \(R\to\infty\).
Integrating the finite-volume pressure derivative and using
bounded convergence therefore gives
\[
 \phi(u)=\int_0^u M(t)\,dt,\qquad
 \frac12uM(u)\le\phi(u)\le uM(u),\qquad
 s^2\phi(u)\le\phi(su)\le s\phi(u)\quad(0\le s\le1).
 \tag{FW10}
\]
For the middle lower bound use \(M(t)\ge(t/u)M(u)\).
For the last lower bound use \(M(st)\ge sM(t)\) inside the integral.
In particular \(\phi(u)>0\) for \(u>0\).

Tile \(B_{kr}\) by \(k^3\) free cubes of side \(r\). Exactly
\(3(k-1)k^2r^2\) nearest-neighbor edges connect distinct cubes.
Applying FW4 inside \(B_{kr}\), and bounding its magnetizations
by \(M(u)\), yields
\[
 0\le p^{\rm f}_{B_{kr}}(u)-k^3p^{\rm f}_{B_r}(u)
 \le3\beta_c(k-1)k^2r^2 M(u)^2.
\]
Divide by \((kr)^3\) and send \(k\to\infty\):
\[
 \boxed{
 0\le \phi(u)-r^{-3}p^{\rm f}_{B_r}(u)
       \le \frac{3\beta_c}{r}M(u)^2.}
 \tag{FW11}
\]
This holds for every integer \(r\ge1\) and \(u\ge0\).
The upper bound is a proved improvement of the fixed surface cost.

## 4. A relative pressure limit for joint \(L,u\)

For real \(L\ge2\), a center \(c\) in a fixed bounded set, and \(u>0\),
put
\[
 g_{L,c}(x)=e^{-|x-c|^2/L^2},\qquad
 p_{L,c}(u)=p_{\rm full}(u g_{L,c}),\qquad
 P(u)=\int_{\mathbb R^3}\phi(u e^{-|y|^2})\,dy .
 \tag{FW12}
\]
FW10 implies the useful uniform comparison
\[
 (\pi/2)^{3/2}\phi(u)\le P(u)\le\pi^{3/2}\phi(u).
 \tag{FW13}
\]
In particular this integral is finite for every \(u>0\).

The source replacement cost also contains magnetization. For two
nonnegative \(\ell^1\) fields \(h,k\) bounded above by \(u\), integrate
the pressure derivative along their line segment. Each intervening
magnetization is at most \(M(u)\), giving
\[
 |p_K(h)-p_K(k)|\le M(u)\|h-k\|_1,\qquad K\le\beta_c.
 \tag{FW14}
\]
The difference \(h-k\) can have either sign; the interpolating fields
remain nonnegative. Also
\(|\phi(v)-\phi(w)|\le M(u)|v-w|\) for \(v,w\in[0,u]\),
by FW10. Thus both the finite-source replacement and its limiting
local-pressure counterpart have the same field weight.

**Quantitative theorem.** For every fixed sufficiently large \(R\),
there is \(C_R<\infty\), also depending on the bounded center set,
such that for all real \(L\ge2\), all integers \(1\le r\le L\),
and every \(u>0\),
\[
 \left|L^{-3}p_{L,c}(u)-P(u)\right|
 \le C_R\left\{\frac{\beta_c M(u)^2}{r}
                   +uM(u)\frac rL\right\}
      +C uM(u)e^{-R^2/16}.
 \tag{FW15}
\]
The constants do not depend on \(u,L,r\). Enlarging \(C_R\) covers
the bounded initial ranges of \(L\).

**Proof.** Truncate the source to
\(\Lambda=[-\lfloor RL\rfloor,\lfloor RL\rfloor]^3\).
For a bounded \(c\), elementary Gaussian sums give
\[
 L^{-3}\sum_{x\notin\Lambda}g_{L,c}(x)
       \le C e^{-R^2/16}.
\]
For example, outside the box one has
\(|x-c|/L\ge R/2\), after choosing \(R\) large enough; keep half
the Gaussian to sum and use the other half for the exponential
factor. FW14 shows that the pressure tail costs at most
\(C uM(u)L^3e^{-R^2/16}\). This is uniform in an arbitrary
choice of \(u=u(L)\).

Take every translate of \(B_r\) in the fixed \(r\)-block partition
that is contained in \(\Lambda\). The uncovered strip has
\(O_R(rL^2)\) sites. Remove its source, at cost at most
\(O_R(uM(u)rL^2)\) by FW14.
Delete all edges between these finitely many blocks and their
complement, including the edges between different blocks.
There are \(O_R(L^3/r+L^2)\) such edges. The complement has zero
source, and FW7 factors the resulting pressure into the free
block pressures with error at most
\[
 O_R\bigl(\beta_c M(u)^2(L^3/r+L^2)\bigr).
\]
This bound includes edges adjacent to the outer active region;
no boundary condition is discarded without a cost.

Within each block replace \(u g_{L,c}\) by its value at a chosen
point in that block. The Gaussian has lattice Lipschitz constant
at most \(C/L\), so the total source change is
\(O_R(urL^2)\). FW14 makes its pressure cost
\(O_R(uM(u)rL^2)\). Apply FW11 to each resulting constant
source \(q_B\in[0,u]\). The total error is
\[
 \sum_B 3\beta_c r^2M(q_B)^2
 \le O_R(\beta_c M(u)^2L^3/r),
\]
where \(M(q_B)\le M(u)\) is justified by field monotonicity.

Finally, \(r^3\sum_B\phi(q_B)\), after division by \(L^3\), is
a Riemann sum for the local-pressure integral over the covered
region. The Lipschitz bound following FW14 makes its error
\(O_R(uM(u)r/L)\). The uncovered strip in the integral costs
the same amount. The continuous tail is bounded by
\(C uM(u)e^{-R^2/16}\), since
\(\phi(u g)\le uM(u)g\). The full integral with center \(c/L\)
equals \(P(u)\) exactly by translation of \(y\).
Adding these bounds and using \(r\le L\) proves FW15. \(\square\)

Define the actual uniform-field ratio
\[
 \chi_{\rm eff}(u)=\frac{M(u)}u,\qquad u>0.
\]
It is a defined original-model quantity, not an assumed power.
By FW10, FW15 implies
\[
 \frac{|L^{-3}p_{L,c}(u)-P(u)|}{\phi(u)}
 \le C_R\left\{\frac{\beta_c\chi_{\rm eff}(u)}r+\frac rL\right\}
       +C e^{-R^2/16}.
 \tag{FW16}
\]
Hence, for **every** function \(u(L)>0\) satisfying
\(\chi_{\rm eff}(u(L))/L\to0\) as real \(L\to\infty\), choose
an integer \(r(L)\) with the explicit scale separations
\[
 \frac{\max\{1,\chi_{\rm eff}(u(L))\}}{r(L)}\longrightarrow0,
 \qquad \frac{r(L)}L\longrightarrow0 .
 \tag{FW17}
\]
For example the integer part of
\(\sqrt{L\max\{1,\chi_{\rm eff}(u(L))\}}\), rounded up, works
eventually. No monotonicity or continuity of \(u(L)\) is needed.
First take \(L\to\infty\) in FW16 for fixed \(R\), and then
\(R\to\infty\). Uniformly over bounded centers,
\[
 \boxed{
 \frac{L^{-3}p_{L,c}(u(L))-P(u(L))}{\phi(u(L))}\longrightarrow0,
 \qquad
 \frac{L^{-3}p_{L,c}(u(L))}{P(u(L))}\longrightarrow1.}
 \tag{FW18}
\]
The second statement follows from FW13.
Since \(M(u)\le1\), the explicit joint window
\(u(L)=L^{-\alpha}\), \(0<\alpha<1\), satisfies the hypothesis.
One can take \(r(L)=\lceil L^{(1+\alpha)/2}\rceil\).
This is a relative small-field extension of PL23, whose displayed
argument fixes \(u\) before taking \(L\to\infty\).

## 5. What the edge budget pays for a normalized Gaussian

Return to the fixed original reference from RC1:
\[
 G(z)=E_0[\sigma_0\sigma_z],\qquad
 \chi_n=\sum_{|z|_\infty\le n}G(z),\qquad
 \Gamma_L^2=E_0\left(\sum_x\psi(x/L)\sigma_x\right)^2.
 \tag{FW19}
\]
Here \(\psi\) is the already fixed nonnegative compact smooth
plateau; it is not changed to the Gaussian.
Let \(n=\lfloor L\rfloor\) and
\[
 V_{L,c}=E_0\left(\sum_xg_{L,c}(x)\sigma_x\right)^2,\qquad
 S_{L,c}=\sum_xg_{L,c}(x).
\]
The established original-covariance comparisons give, uniformly
over large real \(L\) and bounded \(c\),
\[
 \Gamma_L^2\asymp L^3\chi_n,\qquad
 V_{L,c}\asymp\Gamma_L^2,\qquad S_{L,c}\asymp L^3.
 \tag{FW20}
\]
These are comparisons, not asymptotics with limiting constants.

The normalizer comparison can also be checked directly from BC5:
if \(T_n=\sum_{x\in B_n}\sigma_x\), then
\(n^3\chi_n/64\le E T_n^2\le n^3\chi_n\).
The fixed plateau contains \(B_n/L\), while a bounded number of
translates of \(B_n\) cover its compact support. Positivity of
\(G\), followed by the \(L^2\) triangle inequality, compares
\(\Gamma_L^2\) with \(ET_n^2\).
For the Gaussian upper bound tile the whole lattice by \(B_n\)
and sum the supremum of \(g_{L,c}\) on each tile; that sum is
uniformly finite. The Gaussian is uniformly positive on the
compact support of \(\psi(\cdot/L)\), proving the reverse
comparison. This also verifies FW20 at noninteger \(L\).

Positive definiteness of \(G\) and the positive Fourier transform
of the lattice Gaussian imply that \(G*g_{L,0}\) is maximized
at the origin. For bounded \(c\),
\(g_{L,c}\le Cg_{\sqrt2L,0}\), so TP15 and FW20 give
\[
 \sup_x(G*g_{L,c})(x)
 \le C\sum_zG(z)e^{-|z|^2/(2L^2)}
 \le C\chi_n.
 \tag{FW21}
\]
This only uses TP's exact positive Gaussian variance formula;
no old Poisson error or curvature check is rerun.

Put \(h=\theta g_{L,c}/\Gamma_L\), \(\theta>0\).
For a finite set of mesoscopic cuts in a radius-\(RL\) box,
including its actual outer boundary if it is cut, suppose
\(|D|\le C_R(L^3/r+L^2)\).
FW7, FW5, and FW21 yield the two bounds
\[
 \begin{split}
 0\le\Delta_D p
 &\le\beta_c\sum_{xy\in D}m_h(x)m_h(y),\\
 \Delta_D p
 &\le C_R\beta_c\theta^2\chi_n
                      \left(\frac1r+\frac1L\right).
 \end{split}
 \tag{FW22}
\]
One may keep the sharper endpoint products in the first line,
or replace their uniform bound by
\(\min\{M(\theta/\Gamma_L)^2,\ C\theta^2\chi_n/L^3\}\).
At bare strength \(u\), the corresponding per-volume cost is
\[
 L^{-3}\Delta_D p
 \le C_R\beta_c\min\{M(u)^2,\ C u^2\chi_n^2\}
                         \left(\frac1r+\frac1L\right).
 \tag{FW23}
\]
For fixed nonzero \(\theta\), the displayed quadratic budget in
FW22 cannot tend to zero with \(r=o(L)\) and the known critical
susceptibility growth below. This is initially a failure of that
upper estimate. The loss itself does not diverge:
GHS gives \(p_{L,c}(\theta/\Gamma_L)\le C\theta^2\), hence
\(\Delta_Dp\le C\theta^2\). The next section proves a genuine
loss statement for the independent-block cut.

The joint condition FW17 is also genuinely excluded at bounded
critical normalized strength, rather than merely unverified.
By spin-flip symmetry, with \(Y=\sum g_{L,c}\sigma\),
\[
 F(u)=E_0e^{uY}=E_0\cosh(uY)
       \le e^{u^2V_{L,c}/2},\qquad
 F'(u)=E_0[Y\sinh(uY)]\ge uV_{L,c}.
\]
The upper bound follows by twice integrating FW2 along the
nonnegative Gaussian source. On the other hand,
\[
 p'_{L,c}(u)=\sum_xg_{L,c}(x)m_{ug_{L,c}}(x)
       \le S_{L,c}M(u).
\]
Therefore, for every \(u>0\),
\[
 \boxed{\chi_{\rm eff}(u)
 \ge \frac{V_{L,c}}{S_{L,c}}\,e^{-u^2V_{L,c}/2}.}
 \tag{FW24}
\]
Taking \(u=\theta/\Gamma_L\) and \(0<\theta\le T<\infty\)
in FW20 proves
\[
 \chi_{\rm eff}(\theta/\Gamma_L)\ge c_T\chi_n .
 \tag{FW25}
\]
The already proved critical bounds in this unit are
\[
 c n^{4/3}\le\chi_n\le C(n+1)^2 .
 \tag{FW26}
\]
Thus \(\chi_{\rm eff}(\theta/\Gamma_L)/L\ge c_TL^{1/3}\)
uniformly for \(0<\theta\le T\) at all large real \(L\).
There cannot be an \(r=o(L)\) satisfying FW17 in this window.
No magnetic equation of state was inserted into this conclusion.

## 6. Independent free blocks really lose the critical pressure

Let \(B_{r,z}=rz+B_r\), \(z\in\mathbb Z^3\).
Delete every edge between different blocks and use the product
of their zero-field free Ising laws. For \(h\ge0\) in \(\ell^1\),
its pressure is
\[
 p_r^{\rm blocks}(h)=\sum_z p^{\rm f}_{B_{r,z}}(h|_{B_{r,z}}).
 \tag{FW27}
\]
This sum converges absolutely, since each summand is between
zero and \(\|h|_{B_{r,z}}\|_1\). Finite exhaustion proves
\(0\le p_r^{\rm blocks}(h)\le p_{\rm full}(h)\).
For each block, GHS, free-domain monotonicity, and
\(2h_xh_y\le h_x^2+h_y^2\) give
\[
 \begin{split}
 p_r^{\rm blocks}(h)
 &\le\frac12\sum_z\sum_{x,y\in B_{r,z}}
                  h_xh_y\langle\sigma_x\sigma_y\rangle_{B_{r,z},0}^{\rm f}\\
 &\le\frac12\chi_r\sum_x h_x^2 .
 \end{split}
 \tag{FW28}
\]
Every pair retained in a block has sup-norm separation at most
\(r-1\). Thus the \(\chi_r\) here is exactly the truncated
susceptibility of the original infinite state, used in the valid
upper-bound direction; no finite-free-cell lower bound is used.

For \(h=\theta g_{L,c}/\Gamma_L\), FW20 and the Gaussian square
sum imply
\[
 p_r^{\rm blocks}(\theta g_{L,c}/\Gamma_L)
       \le C\theta^2\frac{\chi_r}{\chi_n}.
 \tag{FW29}
\]
The original pressure has an elementary lower bound, with the
same fixed normalizer:
\[
 p_{L,c}(\theta/\Gamma_L)
 \ge\log\left(1+\frac{\theta^2V_{L,c}}{2\Gamma_L^2}\right)
 \ge\log(1+c\theta^2).
 \tag{FW30}
\]
This follows from \(\cosh t\ge1+t^2/2\), and requires no
convergence or non-Gaussianity.
Consequently, for each \(T<\infty\), uniformly for \(0<\theta\le T\),
\[
 \boxed{
 0\le
 \frac{p_r^{\rm blocks}(\theta g_{L,c}/\Gamma_L)}
      {p_{L,c}(\theta/\Gamma_L)}
 \le C_T\frac{\chi_r}{\chi_n}.}
 \tag{FW31}
\]
Whenever \(\chi_{r(L)}/\chi_{\lfloor L\rfloor}\to0\),
the block pressure is a vanishing fraction of the original
pressure. For any fixed \(\theta>0\), the cutting loss has a
strictly positive liminf by FW29--FW30.
Using just FW26, this applies to every integer
\(r(L)\le L^{2/3-\delta}\), \(0<\delta<2/3\), along all real
\(L\to\infty\); its pressure ratio is \(O_T(L^{-2\delta})\).
More generally, every \(r(L)=o(L^{2/3})\) gives a vanishing ratio,
without a stated rate. This variance-based pressure loss is not a
non-Gaussianity criterion.

This operation changes the spin law by deleting bonds.
The prior retained-grid construction instead conditions on and
retains the actual grid record and its nonlinear predictor.
Its small discarded conditional variance is consistent with
FW31: the long-range part missing from independent free blocks
is retained by that record.

## 7. Sources, checked scope, and remaining input

The repository AGENTS.md and this unit's ENTRY.md, input/problem.md,
and input/README.md were read completely at the start of this
branch. This continuation changes only the present new manuscript.
No other unit is modified.

- The classical GHS statement was checked at
  [Camia--Garban--Newman, arXiv:1205.6610v5, Theorem 3.6](https://arxiv.org/html/1205.6610v5#S3.SS1):
  finite general graphs, pair ferromagnetic couplings, inhomogeneous
  nonnegative fields, and arbitrary repeated vertices.
  No planar scaling theorem is adopted.
  [Ding--Song--Sun, arXiv:2107.09243v3, model (1.1), Corollary 1.3,
  Remark 1.4](https://arxiv.org/html/2107.09243v3)
  was also directly checked for field and covariance conventions.
  Its arbitrary-signed-field extension is not needed in FW3--FW5.
- Lebowitz, [GHS and other Inequalities, Commun. Math. Phys. 35
  (1974), 87--92](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf),
  was read through the six-page extracted text. Some displayed
  equations are missing in the extraction; the exact GHS display
  was therefore checked in the preceding primary arXiv paper.
  The short GKS doubling argument and all subsequent deductions
  needed here are explicitly reconstructed above.
- FW26 is an already proved input concerning the original
  infinite free covariance. This branch directly read
  [block-mechanism.md, Section 5](block-mechanism.md) at
  SHA256 \(5b39e3437bcc1b97a66a16727cc4bfdf7a2506f236bb1aabee1396d01607c6fb\),
  and the complete
  [independent block review](../msg/review-block-mechanism.md)
  at SHA256 \(22ed149509b6136f058f3086d93c189786fbca5439c46555a687fae3e7c1b736\).
  The review expressly covers the original critical state and
  identifies the already independently reconstructed susceptibility
  proof. The source ledger was checked at SHA256
  \(4987d619b90d23a8c35a25a095d9f869d92fa32dd1cda3beb151fc0a3d21866c\).
  In that proof, MMS and the infrared bound give
  \(H_N\le C\sqrt{\chi_N}\) and
  \(G(ne_1)\le C\chi_{4n}/n^3\); the reflected inequality then
  yields \(n^3\le C(X^2+nX^{3/2})\), \(X=\chi_{4n}\).
  This proves \(X\ge c n^{4/3}\), with monotonicity and rounding
  covering every large integer \(n\). Here the only real-scale
  extension is \(n=\lfloor L\rfloor\asymp L\).
  The source inequalities remain those already audited from
  [Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.3](https://arxiv.org/html/2404.05700v2#S1.Thmtheorem3)
  and [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6).
  No repeated audit of their full ancestor chain, and no
  stronger strict susceptibility refinement, is claimed or needed.
- The reference convention was checked against RC1 and
  [amplitude-mechanism.md, (4.1)--(4.2)](amplitude-mechanism.md),
  SHA256 \(931682c864dfee878abd4d2662dac77ea8ea9c7e9cc772fe7eae9a8b6ae13951\).
  FW20 repeats its elementary comparison in the present notation.
  TP15 comes from the previously fully read and independently
  reviewed [two-point proof](two-point-scale-response-batch-05.md),
  SHA256 \(fc421bccf5ba23079d0e48f1f74df3e2c1d02cacd4c162ed654c4bd9795598ab\).
- [Pressure--Mellin flow](pressure-mellin-flow-batch-06.md),
  by root and magnetic06, supplied the PL21--PL23 baseline and
  the distinction between fixed bare \(u\) and \(u=\theta/\Gamma_L\).
  Its relevant definitions and complete tiling argument were read.
  Its pressure/Lee--Yang/Mellin conclusions are not assumptions
  of the new estimates: FW9--FW18 explicitly supply the
  magnetization passage and each cost used here.

The finite-graph candidate is successful, and the relative joint
window is a concrete new consequence. At critical normalized
strength, the unpaid input is not a better count of surface bonds:
FW31 proves that deleting them into sufficiently small independent
free cells destroys the source pressure. A route to fixed
normalization must keep the intercell dependence, as the retained
record does, and estimate that dependence across physical scales.
None of FW4, FW18, or FW31 controls the required weighted
integral of the physical amplitude curvature.

No mathematical program was run for this manuscript, and no old
checker was rerun. The inequalities and limit passages are proofs,
not inferences from finite graph data. File hashing uses
\(uv\ {\rm run}\ python\) only for metadata. This manuscript is
to receive a complete nonauthor review after freezing; root is a
candidate contributor and is not its sole independent reviewer.
