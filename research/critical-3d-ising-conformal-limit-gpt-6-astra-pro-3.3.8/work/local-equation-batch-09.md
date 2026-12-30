# Finite spin observation separates the critical field from its local contact noise

Unit **Ising 3.3.8**, batch 09. Author: **local09**.
Date: 2026-10-09 UTC. Status: complete author derivation, awaiting nonauthor review.

The new estimate is an adaptive observation bound for the exact one-site
DLR residual. Revealing only \(o(L^3)\) actual spins cannot predict a nonzero
fraction of its volume-normalized variance. This remains true with arbitrary
locations, randomization, repeated queries, and stopping. In contrast, the
already reviewed RQ08 construction retains the variance-normalized critical
field with \(O(L^{5/3}\log L)\) queries. A second application gives a bounded
conditional projection of the divergent contact-normalized residual onto
an actual finite-query scalar record, and a quantitative weak score identity
for that record.

The local residual, its coercivity, its white-noise limit, and its independence
from every critical spin tangent were already established by unit 3.3.2.
The coercivity and concentration were independently reconstructed at the
start of this branch; the proposed white-noise continuation was then also
found already proved. Both were removed from the claimed increment after
reading the existing proofs.
Their explicit attribution is retained below. No new white-noise theorem,
pure-power amplitude, spin-tangent selection, or conformal limit is claimed.

## 1. Original state and inherited comparison

Throughout,
\[
 \mu_0=\mu_{\beta_c}^{\mathrm f},\qquad
 G(x-y)=E_0\sigma_x\sigma_y,\qquad
 \chi_n=\sum_{|z|_\infty\le n}G(z).
 \tag{LE1}
\]
This is the prescribed infinite critical zero-field nearest-neighbor cubic
Ising state, with unit coupling. Keep the unit's fixed nonnegative compact
smooth reference \(\psi\), positive on a cube, and put
\[
 \Gamma_L^2=E_0\left(\sum_x\psi(x/L)\sigma_x\right)^2,
 \quad b_L=\Gamma_L^{-1},\quad
 X_L(f)=b_L\sum_xf(x/L)\sigma_x.
 \tag{LE2}
\]
The already reviewed native comparisons, for every real \(L\ge2\), are
\[
 \Gamma_L^2\asymp_\psi L^3\chi_{\lfloor L\rfloor},\qquad
 c n^{4/3}\le\chi_n\le Cn^2,
 \qquad n_*(L)=\frac{L^3}{\chi_{\lfloor L\rfloor}}.
 \tag{LE3}
\]
CR08, CR19--CR23, additionally proves the signed translated envelope
\[
 \sup_y\sum_xG(x-y)|f(x/L)|\le C_f\chi_{\lfloor L\rfloor},
 \qquad
 \operatorname{Var}\sum_xf(x/L)\sigma_x
 \le C_f L^3\chi_{\lfloor L\rfloor}.
 \tag{LE4}
\]
Its finite-block proof uses positivity, translation invariance, and covariance
Cauchy--Schwarz. No pointwise power law is presumed here.

Define the actual one-site residual and its conditional variance by
\[
 m_x=\tanh\left(\beta_c\sum_{y\sim x}\sigma_y\right),\quad
 D_x=\sigma_x-m_x,\quad v_x=1-m_x^2,\quad
 \kappa=E_0v_0\in[\operatorname{sech}^2(6\beta_c),1].
 \tag{LE5}
\]
For every integrable local \(F\), the exact two-value conditional formula is
\[
 E_0[D_xF]=E_0[v_x\partial_xF],\qquad
 \partial_xF=\frac{F(\sigma_x=1)-F(\sigma_x=-1)}2.
 \tag{LE6}
\]
In particular \(E_0D_x=0\) and
\[
 E_0[D_x\sigma_y]=\kappa\mathbf1_{x=y}.
 \tag{LE7}
\]
Finite-set DLR suffices: in a set with no internal edges, conditional on its
complement the selected spins are independent Bernoulli variables with means
\(m_x\). Applying this to each finite subset of one parity class and then
conditioning on the entire opposite parity proves the same finite-dimensional
product specification. No uniqueness of an auxiliary infinite system is used.

## 2. Previously established local residual structure

This section records the precise already proved input needed for the variance
interpretation. It is not a new result of this batch. The complete unit 3.3.2
proof [dlr-score-structure.md](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-structure.md)
was read and its conditional-chaos argument reconstructed.

There are constants \(a_D>0\), \(s_D>0\), such that
\[
 E_0[D_0D_z]=
 \begin{cases}\kappa,&z=0,\\-a_D,&|z|_1=1,\\0,&|z|_1>1,
 \end{cases}
 \qquad s_D=\kappa-6a_D>0.
 \tag{LE8}
\]
For every real \(a\in\ell^2(\mathbb Z^3)\), the \(L^2\) sum
\(R(a)=\sum_xa_xD_x\) is well defined and satisfies
\[
 E_0e^{tR(a)}\le e^{t^2\sum a_x^2},\qquad
 \operatorname{Var}R(a)
 =s_D\sum_xa_x^2
   +a_D\sum_{\{x,y\}:x\sim y}(a_x-a_y)^2.
 \tag{LE9}
\]
Every unordered edge is counted once. The exponential estimate follows by
conditioning each parity sum on the other parity and applying Cauchy--Schwarz
at parameter \(2t\). Finite-support approximation gives the \(\ell^2\) extension.

The nontrivial strict positivity in LE8 has an actual finite-spin proof.
The degree-five Walsh coefficient of the odd six-neighbor function is
\[
 c_5(\beta)=
 \frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}
 =\frac{z^5}{2(1+z^2)(1+3z^2)}>0,
 \quad z=\tanh(2\beta).
 \tag{LE10}
\]
Conditional on one parity, the centered products of the other parity spins
are orthogonal. A chosen five-neighbor monomial of a weighted center belongs
to no other cubic star; distinct same-parity stars share at most two vertices.
There is no raw degree-six term which could descend into it under biased
centering. Its squared coefficient is at least
\(a_x^2c_5(\beta_c)^2\operatorname{sech}^{10}(6\beta_c)\).
Keeping one such coefficient per center and choosing the larger parity sum
gives
\[
 \operatorname{Var}R(a)\ge c_D\|a\|_2^2,
 \qquad c_D=\tfrac12c_5(\beta_c)^2\operatorname{sech}^{10}(6\beta_c)>0.
 \tag{LE11}
\]
Large-cube weights in LE9 imply \(s_D\ge c_D\). These arguments are credited
to the cited complete source; this branch makes no priority claim for them.

Set
\[
 W_L(f)=L^{-3/2}\sum_x f(x/L)D_x.
 \tag{LE12}
\]
Then LE9 and real-scale Riemann sums give
\[
 \operatorname{Var}W_L(f)\longrightarrow s_D\int f^2.
 \tag{LE13}
\]
The companion peer proof
[dlr-score-white-noise.md](https://github.com/TheorySwampland/ising-model/blob/2b63a3ed6ada2947a7ee7d42574695effad34a52/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-white-noise.md),
and its complete nonauthor review, were also read. They prove the stronger
full real-scale white-noise law and joint independence from every spin tangent.
The new observation theorem below requires only LE5--LE9; LE13 pays its
nonzero limiting variance statement. It does not depend on redoing that CLT.

## 3. Adaptive query theorem for the local residual

An admissible algorithm has an independent random seed \(\zeta\). At each
stage it either stops or chooses one lattice site as a measurable function
of \(\zeta\) and the previous locations and answers. It receives the original
spin at that site. All repetitions return the same spin. After stopping,
pad the record with a fixed dummy symbol. An algorithm that never stops
produces a countable record. Let \(U\) contain the seed, all queried locations,
all answers, and the stop information. Let \(A(U)\) be the set of distinct
queried sites and \(\tau=|A(U)|\in\mathbb N\cup\{\infty\}\).
Any smaller statistic of this record has no greater prediction variance.

The policy must use only its recorded past and independent seed; it has no
oracle giving an unqueried spin, a configuration-dependent advice bit, or the
answer to its own query before choosing the location. Its locations can be
arbitrarily far away. No independence of the queried Ising spins is assumed.

**Theorem LE-A.** For every deterministic real \(a\in\ell^2(\mathbb Z^3)\),
\[
 \boxed{
 \left\|E_0[R(a)\mid U]\right\|_2^2
 \le 2E_0\sum_{x\in A(U)}a_x^2v_x
 \le 2E_0\sum_{x\in A(U)}a_x^2
 \le 2\|a\|_\infty^2 E_0\tau.}
 \tag{LE14}
\]
The last expression can be infinite; the preceding weighted bound is always
finite for \(a\in\ell^2\). Expectations include the independent seed.
For deterministic vector weights \(a_x\in\mathbb R^r\), the corresponding
Loewner bound is
\[
 \operatorname{Cov}\left(E_0\left[\sum_xa_xD_x\mid U\right]\right)
 \preceq 2E_0\sum_{x\in A(U)}v_x a_xa_x^{\mathsf T}.
 \tag{LE15}
\]

### Proof by an enlarged actual information set

Write \(R=R_{\mathcal E}+R_{\mathcal O}\) according to parity. First add all
odd spins to the information available at time zero. This is an upper bound
on information, not a change of their law or an instruction to the original
algorithm. Conditional on these odd spins, the even spins are independent,
with the actual means \(m_x\) and variances \(v_x\). Also
\(E_0[R_{\mathcal E}\mid\sigma_{\mathcal O},\zeta]=0\).

The original strategy remains simulatable in this enlarged filtration.
Its next decision is still the same function of its original past. Every
odd answer is already known; a fresh even answer is revealed at the moment
the original algorithm requests it. The enlarged knowledge is never fed
back into the decision rule. Thus each next location is predictable for
the enlarged filtration as well, with exactly the original stopping rule
and record law. A repeated or odd query supplies no new even spin.

For a finite prefix, conditional independence and induction on the query
stage give the exact conditional mean
\[
 E_0[R_{\mathcal E}\mid\sigma_{\mathcal O},\zeta,U_{\le n}]
 =\sum_{x\in A(U_{\le n})\cap\mathcal E}a_xD_x.
 \tag{LE16}
\]
Adaptive choices impose no extra condition on a never-revealed even spin:
once the past is fixed, the next index and the decision whether to stop
are already determined. This observation is the induction step in LE16.
For infinite \(a\), first use finite support, or pass by its \(L^2\) sum;
conditional expectation is an \(L^2\) contraction.

The right side of LE16 is a martingale. At a fresh even query \(x\), its
increment is \(a_xD_x\), has conditional mean zero, and conditional variance
\(a_x^2v_x\). In the enlarged filtration \(v_x\) is known initially. Hence
orthogonality of successive increments gives
\[
 \left\|E_0[R_{\mathcal E}\mid\sigma_{\mathcal O},\zeta,U_{\le n}]\right\|_2^2
 =E_0\sum_{x\in A(U_{\le n})\cap\mathcal E}a_x^2v_x.
 \tag{LE17}
\]
This martingale is \(L^2\)-bounded by \(\|a1_{\mathcal E}\|_2\). The increasing
filtration theorem and monotone convergence give LE17 for the entire record,
including an infinite lifetime. No expected-lifetime assumption is needed.
Projecting back from the enlarged information to \(U\) gives
\[
 \|E_0[R_{\mathcal E}\mid U]\|_2^2
 \le E_0\sum_{x\in A(U)\cap\mathcal E}a_x^2v_x.
 \tag{LE18}
\]
Repeating the proof with the parities reversed gives its odd analogue.
The square of the sum of two vectors is at most twice their squared norms.
This proves LE14. Applying the scalar result to every real vector direction
proves LE15. This completes the proof of Theorem LE-A.

The same argument permits bounded opposite-parity measurable multipliers:
for \(J_x=g_xD_x\), with each \(g_x\) measurable in the opposite parity and
\(|g_x|\le M\),
\[
 \left\|E_0\left[\sum_xa_xJ_x\mid U\right]\right\|_2^2
 \le2E_0\sum_{x\in A(U)}a_x^2g_x^2v_x
 \le2M^2E_0\sum_{x\in A(U)}a_x^2.
 \tag{LE19}
\]
The sums are defined by the same conditional \(L^2\) bound. For example,
\(g_x=(\sigma_{x+e_i}-\sigma_{x-e_i})/v_x\) is admissible by finite energy.
This proves an observation bound for the actual translation contact score
without adopting any continuum stress-tensor assertion.

## 4. Distinct costs of the critical field and its contact noise

Applying LE14 to \(a_x=L^{-3/2}f(x/L)\) gives, for every real Schwartz \(f\),
\[
 \boxed{
 \|E_0[W_L(f)\mid U_L]\|_2^2
 \le2L^{-3}\|f\|_\infty^2E_0\tau_L.}
 \tag{LE20}
\]
Consequently, for nonzero \(f\) and \(E_0\tau_L=o(L^3)\),
\[
 \inf_{H\in L^2(\sigma(U_L))}E_0|W_L(f)-H|^2
 =\operatorname{Var}W_L(f)-\|E_0[W_L(f)\mid U_L]\|_2^2
 \longrightarrow s_D\int f^2>0.
 \tag{LE21}
\]
The lost fraction tends to one. The infimum is over all nonlinear predictors;
mean zero of the target makes its conditional expectation the minimizer.
Conversely, a limiting captured variance bounded below by a fixed positive
number requires an expected number of queries of order at least \(L^3\).
No sufficiency assertion for every volume-order record is made.

There is also one field-valued statement. Let
\(\rho(u)=(1+|u|^2)^{-m}\), \(m>3/2\), and \(h>3/2\). The finite-range
covariance gives \(\sup_L E_0\|\rho W_L\|_{H^{-h}}^2<\infty\).
Define its Bochner conditional expectation and divide by \(\rho\):
\[
 \mathcal P_L:=\rho^{-1}E_0[\rho W_L\mid U_L].
 \tag{LE22}
\]
For every Schwartz test this equals \(E_0[W_L(f)\mid U_L]\).
Apply LE14 directly to real and imaginary parts of
\(\rho(u)e^{-ip\cdot u}\). Their sampled coefficients are square summable;
the supremum of the modulus is independent of \(p\). Fourier integration
of \((1+|p|^2)^{-h}\) therefore gives
\[
 \boxed{E_0\|\rho\mathcal P_L\|_{H^{-h}}^2
       \le C_{m,h}L^{-3}E_0\tau_L.}
 \tag{LE23}
\]
The preceding \(L^2\) assertion makes the Bochner conditional expectation
legitimate. At each fixed scale the weighted conditional measure is the absolutely
convergent sum of its conditional coefficients, bounded in total variation
by \(2L^{-3/2}\sum_x\rho(x/L)\). Its Fourier transform therefore agrees
with the pointwise conditional expectation; truncation and Fubini justify
the displayed integration. Multiplication by \(\rho^{-1}\)
maps this weighted control continuously into strong \(\mathcal S'\): every
bounded Schwartz set has a uniformly bounded \(H^h\) norm after division
by \(\rho\). Thus the conditional-mean contact-noise field tends to zero
in probability in strong \(\mathcal S'\) for \(E_0\tau_L=o(L^3)\).

Now choose the RQ08 polynomial-envelope sampler with
\[
 N(L)=\lceil L^{5/3}\log(2+L)\rceil.
 \tag{LE24}
\]
It uses at most \(N(L)\) original spins. RQ18--RQ21 give one record-measurable
field \(\mathcal Z_L\) satisfying
\[
 \mathcal Z_L-\mathcal X_L\longrightarrow0
 \quad\text{in probability in strong }\mathcal S',
\]
with convergence of every fixed mixed-moment difference to zero. On exactly
this same record,
\[
 E_0\|\rho\mathcal P_L\|_{H^{-h}}^2
 \le C L^{-4/3}\log(2+L)\longrightarrow0.
 \tag{LE25}
\]
This is a proved separation between two observables of the unchanged model.
It concerns the prediction of the auxiliary local noise. It does not assert
that its complete conditional law is independent of the whole adaptive
record, or that the critical spin law has a full-sequence limit.

## 5. A native finite-query projection of the amplified contact insertion

Use the optimized positive reference sampler from RQ27. To simplify formulas,
write at the fixed real scale \(L\)
\[
 w_x=\psi(x/L),\quad M=\sum_xw_x,\quad A=\sum_xw_x^2,
 \quad C_3=\sum_xw_x^3,\quad b=b_L,\quad B=bM.
 \tag{LE26}
\]
All these sums are finite; for large \(L\), each of \(M,A,C_3\) is comparable
to \(L^3\). Ratios below involve only positive \(M,A\). Let \(N\ge1\) be an
integer, let \(J_1,\ldots,J_N\) be independent with law \(\pi_x=w_x/M\),
independent of the original configuration, and put
\[
 X=b\sum_xw_x\sigma_x,
 \quad Z=\frac BN\sum_{j=1}^N\sigma_{J_j},
 \quad T=\frac{\sum_xw_xD_x}{\kappa bA},
 \quad Q=E_0[T\mid Z].
 \tag{LE27}
\]
The \(J_j\) are sampled locations in one fixed configuration; a repeated
location returns the same spin. The full record consists of these locations
and answers. The statistic \(Z\) retains only their signed sum. The variable
\(T\) is the known divergent contact normalization, with
\[
 E_0[TX]=E_0[TZ]=1,\qquad E_0T=E_0Z=0,
 \qquad \operatorname{Var}T\asymp\chi_{\lfloor L\rfloor}.
 \tag{LE28}
\]
The first identity uses LE7 and the second uses \(E_J[Z\mid\sigma]=X\).
The variance order follows directly from LE9 and the sampled gradient bound.

**Theorem LE-B.** The actual conditional projection satisfies the finite-
scale bounds
\[
 \boxed{
 \frac1{1+(B^2-1)/N}
 \le E_0Q^2
 \le\frac{2N C_3}{\kappa b^2A^2M}
 =\frac{2N}{B^2}\frac{MC_3}{\kappa A^2}.}
 \tag{LE29}
\]
For every real \(h\in C_b^2(\mathbb R)\),
\[
 \boxed{
 |E_0[T h(Z)]-E_0h'(Z)|
 \le C_\psi\left(N^{-1/2}
       +\sqrt{\frac{\chi_{\lfloor L\rfloor}}{L^3}}\right)\|h'\|_\infty
 +\left(\frac BN+b\frac{C_3}{A}\right)\|h''\|_\infty.}
 \tag{LE30}
\]
Constants can absorb a fixed initial range of \(L\). This is a weak identity
for an actual finite-query record. No external continuous noise is added.

### Projection bound

Apply LE14 to \(a_x=w_x/(\kappa bA)\), and then project from the full record
to \(Z\). Charging repeated visits as fresh can only increase the bound.
Independence of the sampled indices and translation invariance give
\[
 E_0Q^2\le\frac{2}{\kappa^2b^2A^2}
 E_0\sum_{j=1}^Nw_{J_j}^2v_{J_j}
 =\frac{2NC_3}{\kappa b^2A^2M}.
 \tag{LE31}
\]
Since \(Z\) is measurable in its own record, \(E_0QZ=1\). The exact RQ
sampling variance is \(E_0Z^2=1+(B^2-1)/N\); covariance Cauchy--Schwarz
proves the lower bound. This pays both sides of LE29.

### Local self-averaging without an additional even-field theorem

Here a deliberately weaker bound than the peer even-local estimate suffices.
If \(F,H\) are bounded functions of finitely many spins, let
\(l_x(F)=\tfrac12\sup|F(\sigma_x=1)-F(\sigma_x=-1)|\).
The functions \(\sum_xl_x(F)\sigma_x\pm F\) are increasing, and the same
holds for \(H\). Apply FKG to all four sign choices and add the two opposite
choices or the two equal choices. This proves, including overlapping supports,
\[
 |\operatorname{Cov}(F,H)|
 \le\sum_{x,y}l_x(F)l_y(H)G(x-y).
 \tag{LE32}
\]
For \(v_x\), these oscillations are uniformly bounded and supported on the
six neighbors. LE4, applied to the compact smooth envelope \(\psi^2\) and
its finitely many shifts, consequently gives
\[
 \operatorname{Var}\left(\frac1{\kappa A}\sum_xw_x^2v_x\right)
 \le C_\psi\frac{\chi_{\lfloor L\rfloor}}{L^3}.
 \tag{LE33}
\]
No decay of higher connected spin correlations or Gibbs mixing is an extra
premise of this estimate.

### Exact count expansion and error payment

For each sampled index configuration put
\(K_x=\#\{j:J_j=x\}\). Holding the indices fixed, flipping the spin at \(x\)
changes \(Z\) by \(2d_x\), where \(d_x=BK_x/N\ge0\). Taylor's formula in
its integral form at either actual value of \(\sigma_x\) gives
\[
 |\partial_x h(Z)-d_x h'(Z)|\le d_x^2\|h''\|_\infty.
 \tag{LE34}
\]
There is no assumption that a site is sampled at most once. Insert LE34
into LE6, average the independent indices, and sum the weights in LE27:
\[
 E_0[T h(Z)]=E_0[H_{L,N}h'(Z)]+\mathcal R,
 \quad H_{L,N}=\frac{M}{\kappa NA}\sum_xw_xK_xv_x.
 \tag{LE35}
\]
Conditional on the spins,
\[
 E_JH_{L,N}=\frac1{\kappa A}\sum_xw_x^2v_x,
 \qquad
 E_0\operatorname{Var}_JH_{L,N}
 \le\frac{MC_3}{\kappa^2NA^2}.
 \tag{LE36}
\]
The conditional variance is that of an independent sample average of
\(w_Jv_J\). Hence its sum with LE33, and \(E_0H_{L,N}=1\), yields
\[
 \|H_{L,N}-1\|_2
 \le C_\psi\left(N^{-1/2}
          +\sqrt{\chi_{\lfloor L\rfloor}/L^3}\right).
 \tag{LE37}
\]
For the Taylor error, use
\(E_JK_x^2=N\pi_x+(N^2-N)\pi_x^2\) and \(E_0v_x=\kappa\).
The latter expectation factors from \(K_x^2\) because the entire location
sample is independent of the configuration. It gives the explicit bound
\[
 |\mathcal R|
 \le\frac{B^2}{bAN^2}
    \left(\frac{NA}{M}+\frac{(N^2-N)C_3}{M^2}\right)\|h''\|_\infty
 \le\left(\frac BN+b\frac{C_3}{A}\right)\|h''\|_\infty.
 \tag{LE38}
\]
Replace \(H_{L,N}\) by one against the bounded derivative of \(h\), using
LE37. This proves LE30 in full.

## 6. The score of a limiting native scalar record

Suppose the deterministic counts obey
\[
 \frac{N(L)}{B_L^2}\longrightarrow t\in(0,\infty).
 \tag{LE39}
\]
Since \(B_L^2\asymp n_*(L)\), the upper bound in LE29 is uniformly finite
and its lower bound tends to \(t/(1+t)>0\), while the unprojected variance
in LE28 diverges. LE30 becomes
\[
 |E_0[Q_Lh(Z_L)]-E_0h'(Z_L)|
 \le C_{t,\psi}
 \sqrt{\frac{\chi_{\lfloor L\rfloor}}{L^3}}
 (\|h'\|_\infty+\|h''\|_\infty)
 \le C_{t,\psi}L^{-1/2}(\|h'\|_\infty+\|h''\|_\infty).
 \tag{LE40}
\]
Only eventual upper and lower bounds on \(N/B^2\) enter this error; no rate
for its convergence is assumed. The comparisons use
\(N^{-1/2}\asymp B^{-1}\asymp\sqrt{\chi/L^3}\), \(B/N\asymp B^{-1}\),
and \(b\le C\sqrt{\chi/L^3}\).

Along any sequence on which \(X_L\Rightarrow X_\infty\), the reviewed
RQ29 theorem gives
\[
 Z_L\Rightarrow Z_\infty=X_\infty+t^{-1/2}\mathsf G,
 \qquad \mathsf G\text{ independent of }X_\infty,
 \tag{LE41}
\]
with all fixed mixed moments of the displayed variables. Let \(p_t\) be
the strictly positive smooth density of this convolution and put
\(s_t(z)=-p_t'(z)/p_t(z)\). Direct differentiation of the Gaussian kernel
gives
\[
 s_t(Z_\infty)=tE[Z_\infty-X_\infty\mid Z_\infty],
 \qquad
 \frac{t}{1+t}\le\int s_t^2p_t\le t.
 \tag{LE42}
\]
The upper bound is conditional Jensen; the lower bound follows from
\(E[s_t(Z_\infty)Z_\infty]=1\) and
\(E Z_\infty^2=1+1/t\). Unit variance of \(X_\infty\) is paid by RQ's
uniform moment bound, not inferred from weak convergence alone.

The laws of \((Z_L,Q_L)\) are tight by their bounded second moments.
Every convergent subsubsequence, with limit \((Z_\infty,Q_\infty)\), satisfies
\[
 \boxed{E[Q_\infty\mid Z_\infty]=s_t(Z_\infty).}
 \tag{LE43}
\]
Indeed uniform \(L^2\) bounds give uniform integrability of \(Q_L\) in first
moment. Passing LE40 for smooth compactly supported \(h\) yields
\(E[Q_\infty h(Z_\infty)]=\int h'p_t=-\int hp_t'\).
The weak conditional-mean identity then identifies the \(L^2(p_t)\) function
in LE43. In particular
\[
 \liminf E_0Q_L^2\ge\int s_t^2p_t
\]
along that spin subsequence. LE43 does not assert
\(Q_\infty=s_t(Z_\infty)\) almost surely: graphs of varying measurable
functions can acquire extra conditional variation in a weak limit. Strong
convergence of the conditional scores would need a further argument.

This finite record supplies a native weak score interface without introducing
an external Gaussian observation. Its limiting Gaussian noise is produced
by random locations in the original spin configuration, as proved in RQ29.
It does not identify the law of \(X_\infty\). Every allowed spin tangent
still has its own convolution and its own density score in LE41--LE43.

## 7. Relation to the physical scale question

Theorem LE-A explains why accurate reconstruction of the critical field can
coexist with loss of essentially all variance of a local equation residual.
At the scale \(N\asymp n_*(L)\), LE29--LE40 show that the same divergent
contact insertion has a bounded, nontrivial conditional projection. The
contact response is retained one order below the independent local-noise
limit; the projection does not remove it from the amplitude equation.

There is no conclusion that a locally centered equation closes an equation
for the physical normalizer. The unresolved PR08 centered scale integral,
the possible slowly varying amplitude, the equality of spin tangents, and
the non-Gaussian witness remain unpaid. LE40 supplies a controlled observed
contact identity; proving convergence of its moving conditional score or
its signed scale response is still a separate problem.

The full target of input/problem.md remains unproved and unrefuted: one
fixed pure power and constant, every real mesh, strong \(\mathcal S'\) law
and all fixed Schwartz mixed moments, a non-Gaussian limiting field, the
complete scalar OS package, smooth separated kernels with normalized
two-point function, and every finite-image Möbius transformation including
special conformal transformations.

## 8. Source and verification scope

The repository AGENTS.md, unit ENTRY.md, input/problem.md, and input/README.md
were read completely before this work. AGENTS2.md was not read. Only this
unit's assigned new files and a temporary read packet were written. No git
operation, mathematical program, old checker rerun, or numerical calibration
was used by this author.

Actual reading and attribution:

- Peer 3.3.2 `dlr-score-structure.md`: complete text at commit
  `2b63a3ed6ada2947a7ee7d42574695effad34a52`, blob
  `a9fee930b54c4e04a7f174619f420dda6561327b`; its local score structure,
  coercivity, and amplified-contact boundary are established antecedents.
- Peer 3.3.2 `dlr-score-white-noise.md`: complete text at the same commit,
  blob `3e7e16f890a3baf396425cba0a9539c63efc4f1d`; complete nonauthor
  `review-dlr-score-white-noise.md`, blob
  `ccce48c3fb6078a64e8a94415b1344282461ae9a`. The existing white-noise and
  tangent-independence theorem is credited; LE-A and LE-B do not reprove it.
- Peer 3.3.3 `vector-contact-white-noise.md`: complete text at that commit,
  blob `f96e24e86b742631483023cd25de897d3984d236`, read for overlap. Its
  vector positivity and CLT are not mathematical premises of LE19.
- Own CR08: freshly read lines 1--65 and 251--357, covering the original
  state, the complete finite-block envelope proof, and the reference
  comparison. Its nonauthor review's lines 1--45 and 130--165 were read.
  Main SHA256 `489ee1886654132c28f53919cf4f62910284ad4cafa6b84e92da726540746c3b`;
  review SHA256 `f9df99dc6a8dde20e6e03d1214dbd6ec2167a231178d5db16be709157ba52a7f`.
- Own RQ08: complete 559-LF main and complete 349-LF nonauthor review read.
  Main SHA256 `9e507ea15a27d93f38fe6fa8dd7bc21e68b4a0a36940c631b5014e71d7036652`;
  review SHA256 `42aaaa6404fa50e358439a1640a8bae8f5a94171478858d2863b38d56f283885`.
  The field approximation and scalar sampling-noise theorem are used with
  their actual normalizer, count, and all-real-scale hypotheses.
- Own AM: freshly read lines 1--85, 185--208, and 299--330. The native
  susceptibility, reference comparison, and fixed-moment bounds are inherited
  reviewed inputs. No fresh audit of their entire older primary ancestry is
  claimed. Main SHA256
  `931682c864dfee878abd4d2662dac77ea8ea9c7e9cc772fe7eae9a8b6ae13951`.

Three additional peer prefixes were read only for overlap screening and are
not adopted; their scope is preserved in the author attempt record. The new
proof consists of the enlarged-filtration observation budget, its joint use
with RQ08, and the actual multinomial-count contact projection with its error
and weak limiting-score interpretation. A nonauthor review of these claims
is required before they are used as a published result.
