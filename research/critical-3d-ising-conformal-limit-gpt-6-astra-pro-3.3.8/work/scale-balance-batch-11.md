# Remote Gaussian extrapolation, amplitude cost, and the history limit

Unit **Ising 3.3.8**, batch 11. Author: **scale11**.
Date: 2026-10-09 UTC. Status: complete analytic author draft; a complete
nonauthor review is required before adoption as a reviewed result.

The useful new estimate in this branch is a cost for canceling a current
physical dilation with arbitrarily many remote Gaussian amplitude sources.
A total-variation budget on those amplitudes gives a uniform original-state
lower bound. A second, local DLR bound gives a quantitative accuracy cost
at every fixed scale ratio, and survives in an actual record after at most
fourteen specified spin queries. An explicit finite Gaussian extrapolator
proves that unrestricted cancellation is nevertheless possible and pays its
error, number of widths, and coefficient budget.

There is an important distinction between two amplitude budgets. On a dense
past interval, an arbitrarily small nominal coefficient \(\ell^2\) ball can
approximate any radial summable source: nearby widths allow coefficients
to be split among almost identical sources. It is therefore not a stable
parameter budget on that family. This is a concrete reason why AR10's
geometric separation cannot be removed from its \(\ell^2\) magnetic bounds.

The underlying analytic span-density mechanism is **already proved by
3.3.2's SG8--SG13 and Section 7.1**. It is credited and re-used, not
claimed as new. The efficient-Fisher collapse is a stated composition of
that mechanism with actual magnetic scores. Its two orders of limits are
computed here. Neither this composition nor the new quantitative cost
proves signed cancellation of the centered amplitude primitive. The complete
original critical conformal-limit problem remains unproved and unrefuted.

## 1. Original state, current source, and the past budget

Use exactly the infinite-volume critical free, zero-field, unit-coupling
nearest-neighbor Ising state prescribed in the problem, denoted by mu_0.
For a fixed real center c, set

\[
 g_{L,c}(x)=e^{-|x-c|^2/L^2},\qquad
 A_c(L)^2=E_0 S_{g_{L,c}}^2,\qquad
 a_{L,c}=g_{L,c}/A_c(L),\qquad S_f=\sum_xf_x\sigma_x,
\]
\[
 Y_{L,c}=S_{a_{L,c}},\quad Z_{L,c}=D Y_{L,c},\quad
 z_{L,c}(x)=[2|x-c|^2/L^2-k_c(L)]a_{L,c}(x),
\quad k_c(L)=D\log A_c(L),\quad D=L\partial_L.
\tag{SB1}
\]

The center is fixed under D. These are auxiliary exact variance
normalizations, not the fixed pure power required by the full problem.
The full [SC09 proof](scale-cancellation-batch-09.md), its complete
[nonauthor review](../msg/review-scale-cancellation-batch-09.md), and the
full [AR10 proof](amplitude-response-batch-10.md) with its complete
[review](../msg/review-amplitude-response-batch-10.md) were read. Their
adopted original-state inputs are

\[
 E_0Y_L^2=1,\qquad E_0Y_LZ_L=0,\qquad
 0<s_*\le s_c(L):=E_0Z_L^2\le s^*,\qquad |k_c(L)|\le K,
\tag{SB2}
\]
\[
 |E_0Y_LY_M|+|E_0Z_LY_M|
       \le C\sqrt{M/L}\qquad(L\ge M\ge L_0).
\tag{SB3}
\]

The half-power overlap in SB3 retains its original SG attribution.
The mixed derivative envelope is AR9. Constants are uniform in the
fixed center; none is differentiated away.

Fix R with R/sqrt(2) at least L_0, and let

\[
 I_R=[R/\sqrt2,R],\qquad L>R,\qquad
 W_b=\sum_{j=1}^N b_jY_{M_j,c},\quad M_j\in I_R,
\qquad \mathcal B(b)=\sum_{j=1}^N|b_j|.
\tag{SB4}
\]

The endpoints can be omitted when a dense open interval is needed.
The total variation B in this manuscript is the total absolute Gaussian
amplitude, not the actual signed field's \(\ell^1\) norm and not the norm
of the vector of independent observations. There is one underlying spin
configuration. Arbitrary finite N and signed coefficients are allowed.

## 2. A uniform budget prevents remote cancellation at large separation

For every real alpha and every finite past combination in SB4,

\[
 \boxed{
 \|Z_L-\alpha Y_L-W_b\|_{L^2(\mu_0)}
 \ge\left[\sqrt{s_c(L)}-
       \frac{C\mathcal B(b)}{\sqrt{s_c(L)}}\sqrt{R/L}\right]_+ .}
\tag{SB5}
\]

Indeed take the inner product with Z_L. Its current amplitude term
vanishes by SB2, while SB3 bounds the entire past term by
C B sqrt(R/L). Cauchy--Schwarz gives SB5. This argument pays the
sum of absolute coefficients; it has no factor for the number of
widths and does not assume a well-conditioned past Gram matrix.

Define the budgeted profiled quantity

\[
 j_B(L;I_R)=\inf_{\alpha\in\mathbb R,\,N<\infty,\,
                 M_j\in I_R,\,\mathcal B(b)\le B}
            E_0(Z_L-\alpha Y_L-W_b)^2 .
\tag{SB6}
\]

Then

\[
 \left[\sqrt{s_c(L)}-
          CB\sqrt{R/L}/\sqrt{s_c(L)}\right]_+^2
 \le j_B(L;I_R)\le s_c(L).
\tag{SB7}
\]

In particular B=o(sqrt(L/R)) preserves j_B/s_c to one as L/R tends
to infinity, uniformly over N and the chosen past widths. Achieving
an error at most sqrt(s_*)/2 requires B at least a positive constant
times sqrt(L/R). This is a lower cost for canceling the **current
dilation after arbitrary current amplitude adjustment**, not SG12's
cost for predicting sigma_0 from future observations.

SB5 is a zero-field covariance estimate. Its extension to actual tilted
and recorded experiments at fixed scales uses a different, local argument
below; no unproved signed upper covariance matrix order is being used.

## 3. A two-site DLR certificate at every fixed scale ratio

### 3.1 Exact coefficient witnesses

Let h be any fixed real \(\ell^1\) lattice field, and let

\[
 d\mu_h=\frac{e^{S_h}}{E_0e^{S_h}}d\mu_0,\qquad
 D_x^h=\sigma_x-\tanh\left(\beta_c\sum_{y\sim x}\sigma_y+h_x\right),
\]
\[
 \kappa_x^h=E_h\operatorname{sech}^2
       \left(\beta_c\sum_{y\sim x}\sigma_y+h_x\right),\qquad
 \kappa_*(h)=\operatorname{sech}^2(6\beta_c+\|h\|_\infty)>0.
\tag{SB8}
\]

The genuine tilted law has this matching DLR specification: multiply
the original one-site conditional probabilities by exp(h_x sigma_x).
For every real summable coefficient v,

\[
 E_hD_x^h=0,\quad E_h(D_x^h)^2=\kappa_x^h\ge\kappa_*(h),\quad
 E_h[D_x^hS_v]=\kappa_x^h v_x.
\tag{SB9}
\]

For y different from x, sigma_y is measurable in the conditioning
outside x; for y=x the conditional covariance is the displayed
conditional variance. Absolute source summability passes the finite sum
identity. In particular, for any constant q,

\[
 \|S_v-q\|_{L^2(\mu_h)}\ge\sqrt{\kappa_*(h)}\,|v_x|.
\tag{SB10}
\]

If a parameter-independent record U includes the spins at x and its six
neighbors, D_x^h is U-measurable. The same proof then gives

\[
 \|E_h[S_v-E_hS_v\mid U]\|_2
          \ge\sqrt{\kappa_*(h)}\,|v_x|.
\tag{SB11}
\]

These are direct DLR calculations in the prescribed model. They use no
contact CLT, inverse covariance density, or mixing theorem.

### 3.2 Quantitative bound with the current amplitude fully profiled

Let

\[
 A_-=\min_{M\in I_R}A_c(M)>0,\qquad
 d=R^{-2}-L^{-2}>0,\qquad D_B=BA_c(L)/A_-,
\]
\[
 T_B=d^{-1}\log\bigl(2\max\{1,D_B\}\bigr),\qquad
 r_B=\sqrt{T_B}+2L+2\sqrt3,
\qquad
 \mathfrak e_B(L,R,h)=
       \frac{\sqrt{\kappa_*(h)}}{2A_c(L)}e^{-r_B^2/L^2}.
\tag{SB12}
\]

The minimum exists by continuity of the actual positive normalizer on
the fixed compact interval. For every alpha, every N, and every past
combination with B(b) at most B,

\[
 \boxed{
 \operatorname{Var}_{\mu_h}(Z_L-\alpha Y_L-W_b)
                   \ge\mathfrak e_B(L,R,h)^2>0.}
\tag{SB13}
\]

There are two deterministic lattice sites, chosen from L,R,B,c alone,
such that SB13 remains true with the left side replaced by

\[
 E_h\{E_h[Z_L-\alpha Y_L-W_b
           -E_h(Z_L-\alpha Y_L-W_b)\mid U]^2\}
\tag{SB14}
\]

whenever U contains their two closed nearest-neighbor stars. At most
fourteen original spin queries suffice. Other queries, including a
native AR record, may be retained. The claimed lower bound for a
general record is only made after adding these explicit witnesses.
For physical Fisher information at a nonzero current magnetic amplitude
theta, the displayed bound is multiplied by theta squared. It vanishes
at zero current amplitude. The instrument is chosen at the declared
base width L and then held fixed under local scale and amplitude
variations; no single fourteen-query instrument for every base width
is asserted.

**Proof.** Write tau_x=|x-c|^2. The past coefficient array satisfies

\[
 \left|\sum_j b_j a_{M_j,c}(x)\right|
       \le (B/A_-)e^{-\tau_x/R^2},\qquad
 \left|\frac{\sum_j b_j a_{M_j,c}(x)}{a_{L,c}(x)}\right|
       \le D_B e^{-d\tau_x}.
\tag{SB15}
\]

Choose x_1 nearest to
c+(sqrt(T_B)+sqrt(3)/2)e_1 and x_2 nearest to
c+(sqrt(T_B)+2L+3sqrt(3)/2)e_1. Euclidean rounding costs at most
sqrt(3)/2. Thus both tau_i are at least T_B,
|x_2-c|-|x_1-c| is at least 2L, and |x_2-c| is at most r_B.
Consequently tau_2-tau_1 is at least 4L^2. Each past ratio in SB15
is at most one half at these sites.

Let epsilon be either the square root of the variance in SB13 or the
norm in SB14, with its stated record. SB10 or SB11 bounds the absolute
residual coefficient at each x_i by epsilon/sqrt(kappa_*(h)). Divide
by a_L(x_i) and subtract the two resulting identities. Both the
arbitrary current amplitude alpha and the normalizer slope k_c(L)
cancel exactly. The result is

\[
 8\le 1+
 \frac{\epsilon A_c(L)}{\sqrt{\kappa_*(h)}}
          [e^{\tau_1/L^2}+e^{\tau_2/L^2}].
\tag{SB16}
\]

The rightmost bracket is at most 2 exp(r_B^2/L^2). This gives the
stronger constant 7/2 in place of 1/2 in SB12, and hence proves the
stated convenient bound. The two sets of seven queried spins can
overlap; their union never has more than fourteen elements. The sites
and policy are fixed throughout the compared amplitude family. QED.

For fixed L>R, c and h, as B tends to infinity this bound has the
explicit logarithmic form

\[
 \log\mathfrak e_B
 =-\frac{R^2}{L^2-R^2}\log B
      -O_{L,R,c,h}(\sqrt{\log B}+1).
\tag{SB17}
\]

Therefore any sequence of such fits with error epsilon tending to zero
must have B tending to infinity and obey

\[
 \boxed{
 \liminf_{\epsilon\downarrow0}
 \frac{\log B}{\log(1/\epsilon)}
                \ge L^2/R^2-1.}
\tag{SB18}
\]

The liminf is along any chosen sequence of fits with actual errors
epsilon tending to zero; it is not a claim of a matching optimal rate.
To check the implication, put X=log B and Y=log(1/epsilon).
SB13 implies Y at most [R^2/(L^2-R^2)]X+C sqrt(X)+C. A bounded X
cannot coexist with Y tending to infinity, and division proves SB18.
This bound keeps the exact scale ratio and pays its lattice rounding.

## 4. Explicit finite extrapolation from the remote interval

The previous lower bounds do not prohibit approximation with an
unbounded signed amplitude budget. Here is a construction with an
explicit error and node count. It also supplies a quantitative version
of the existing analytic density mechanism for this particular target.

Suppress c and write

\[
 u_0=R^{-2},\quad u=L^{-2},\quad a=u_0-u>0,\quad
 q=a/u_0=1-R^2/L^2\in(0,1),\quad \tau=|x-c|^2,
\]
\[
 v_h(\tau)=\frac{1-e^{-h\tau}}h,\qquad
 F_{m,h}(x)=e^{-u_0\tau}
                 \sum_{k=0}^m\frac{a^k v_h(\tau)^k}{k!},
\]
\[
 P_{m,h}(x)=F_{m,h}(x)/A_c(L),\qquad
 Q_{m,h}(x)=[2u v_h(\tau)-k_c(L)]F_{m,h}(x)/A_c(L).
\tag{SB19}
\]

Here m is a nonnegative integer and h>0 is an inverse-width step.
The magnetic field of Section 3 is held fixed when this approximation
is used in a tilted norm.

F_{m,h} is a combination of exactly the m+1 possible Gaussian arrays
with inverse squared widths u_0+jh, 0 at most j at most m.
Q_{m,h} uses at most m+2 of them. In particular these arrays lie
within I_R whenever (m+1)h is at most u_0. Although the displayed
F is nonnegative, its Gaussian expansion has signed coefficients.

For r=2 or 3 define

\[
 \mathfrak t_{m,r}(q)=\sum_{k>m}(k+2)^r q^k
 \le C_r\frac{(m+2)^r q^{m+1}}{(1-q)^{r+1}}.
\tag{SB20}
\]

There is a fixed C, using only the inherited slope bound K, such that

\[
 \boxed{
 \|a_{L,c}-P_{m,h}\|_{\ell^1}
  +\|z_{L,c}-Q_{m,h}\|_{\ell^1}
 \le\frac C{A_c(L)}
       [R^3\mathfrak t_{m,3}(q)+hL^7/R^2].}
\tag{SB21}
\]

The estimate is uniform in real c and in L>R with R at least two
and L at least L_0. The polynomial and small-step terms have both
been retained; it is not an error statement based solely on a formal
Taylor series outside its radius of convergence.

**Proof of the coefficient budget.** The elementary inequalities
0 at most v_h(tau) at most tau and
tau-v_h(tau) at most h tau^2/2 give

\[
 0\le e^{-u\tau}-
       e^{-u_0\tau}e^{a v_h(\tau)}
          \le\tfrac12ah\tau^2 e^{-u\tau}.
\tag{SB22}
\]

The omitted positive exponential series is bounded term by term by
e^{-u_0 tau} sum_{k>m} a^k tau^k/k!. The elementary lattice count
#{x: |x-c|^2/R^2 at most t} is at most C R^3(1+t)^(3/2),
uniformly in c and R at least two. Partitioning t into unit
intervals and integrating the resulting exponential moments gives

\[
 \sum_x e^{-u_0\tau}\frac{(u_0\tau)^k}{k!}
       \le CR^3(k+2)^2,
\]
\[
 \sum_x\tau e^{-u_0\tau}\frac{(u_0\tau)^k}{k!}
       \le CR^5(k+2)^3 .
\tag{SB23}
\]

For example the first bound is at most a constant times
R^3 Gamma(k+3)/k! after using the coarser count (1+t)^2;
the second is R^2(k+1) times the first at k+1. Thus no k-dependent
exponential factor is inserted into q^k.

Fixed Gaussian moments give sum tau^2 exp(-u tau) at most C L^7
and sum tau^3 exp(-u tau) at most C L^9. SB22--SB23 prove

\[
 \|e^{-u\tau}-F_{m,h}\|_1
       \le C[R^3\mathfrak t_{m,2}(q)+ahL^7],
\]
\[
 \|\tau e^{-u\tau}-v_h(\tau)F_{m,h}\|_1
       \le C[R^5\mathfrak t_{m,3}(q)+h(L^7+aL^9)].
\tag{SB24}
\]

Use |k_c(L)| at most K, multiply the second line by 2u,
and observe that R^5/L^2 is at most R^3 and
L^5+aL^7=L^7/R^2. This proves SB21. The bound in SB20 follows
by writing k=m+1+j, bounding (m+3+j)^r by C_r(m+2)^r(j+1)^r,
and summing the fixed polynomial-geometric series. QED.

A concrete node schedule is

\[
 h_m=R^{-2}\frac{2^{-m^2}}{m+2},\qquad m\ge1.
\tag{SB25}
\]

All widths stay in I_R. For each fixed L>R, SB21 tends to zero.
Its leading geometric factor is (1-R^2/L^2)^m; the inverse decay
rate of this displayed bound is of order (L/R)^2 at a growing scale
ratio, in addition to the precision and polynomial factors. This
does not prove an optimal lower bound on the number m of nodes.

The unnormalized Gaussian coefficients d_j in F_{m,h} are explicit:

\[
 d_j=(-1)^j\sum_{k=j}^m\frac{(a/h)^k}{k!}{k\choose j},\qquad
 \sum_{j=0}^m|d_j|=\sum_{k=0}^m\frac{(2a/h)^k}{k!}=:E_m(2a/h).
\tag{SB26}
\]

Every term at fixed j has the same sign, so the equality includes
all cancellations correctly. Let A_+=max_{M in I_R} A_c(M).
After converting to the normalized past arrays a_M, the total
amplitudes of P and Q have the valid upper bounds

\[
 \mathcal B(P)\le\frac{A_+}{A_c(L)}E_m(2a/h),\qquad
 \mathcal B(Q)\le\frac{A_+}{A_c(L)}
                 (4u/h+K)E_m(2a/h).
\tag{SB27}
\]

These can be very large for SB25. SB18 is a necessary lower cost;
SB27 is a constructive upper cost. No claim that they match is made.
Uniform coefficient \(\ell^1\) error controls the spin-sum error on every
configuration, so SB21 also controls every fixed tilted L2 error and
every conditional-mean error under any fixed record.

## 5. What a dense past \(\ell^2\) ball actually permits

### 5.1 Adopted density and its exact scope

At the immutable intake
[3f4424e](https://github.com/TheorySwampland/ising-model/commit/3f4424e14234e47fa5fc8c49252d5959a7e515cd),
the complete peer [SG main](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/sequence-scale-germ.md)
and its complete [nonauthor review](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-sequence-scale-germ.md)
were read. SG Section 7.1 already proves weighted \(\ell^1\) density of
center-zero Gaussian arrays sampled on a positive width interval.
Its variance convention converts by N=M/sqrt(2). The proof only
needs bounded spins and positive deterministic normalizers, not an
unproved scaling limit. The corresponding review checks its complete
Banach-space dual and analytic-uniqueness argument.

For precision at a real center, let B_c be the closed subspace of
\(\ell^1\)(Z^3) whose arrays are constant on each finite shell
{x: |x-c|^2=tau}. If D is any countable dense subset of I_R, then

\[
 \overline{\operatorname{span}\{a_{M,c}:M\in D\}}^{\ell^1}=B_c.
\tag{SB28}
\]

Here is the small real-center extension, stated as a lemma rather
than a new recovery mechanism. Any bounded functional on B_c has
the form sum_tau n_tau b_tau f_tau, where n_tau is the shell size
and sup_tau |b_tau| is finite. Its values on exp(-u tau) form a
normally convergent Laplace series on Re u>0, because shells have
polynomial counting growth. If it annihilates the sampled Gaussians,
analytic uniqueness makes that series zero at every positive u.
List its distinct radii as tau_0<tau_1<... tending to infinity.
Multiplication by exp(u tau_0), followed by u tending to infinity,
isolates the first shell coefficient; dominated convergence is paid
at one fixed positive u. Repeat after removing each zero coefficient.
All coefficients vanish. Hahn--Banach proves SB28. This is exactly
SG's method, with its integer radii replaced by these discrete radii.

For c=0, SG8 already identifies the generated sigma-algebra with the
radial shell spin sums. SB28 gives the same statement for any c, by
uniform approximation of each shell indicator. Outside the countable
union of perpendicular-bisector planes of distinct lattice sites,
all these shells are singletons. Thus at such a fixed generic center
the exact countable real-width record generates the whole original
spin sigma-algebra. This qualitative extension carries no finite
precision or bounded-sensitivity promise. No result about an arbitrary
prescribed sequence accumulating only at infinite width is inferred.

### 5.2 Small nominal \(\ell^2\) norm does not bound the actual source

For every f in B_c, every delta>0 and every epsilon>0 there are
finitely many **distinct** widths M_j in the same D and real b_j with

\[
 \boxed{
 \sum_j b_j^2\le\delta^2,\qquad
 \left\|f-\sum_j b_j a_{M_j,c}\right\|_{\ell^1}<\epsilon.}
\tag{SB29}
\]

First use SB28 to approximate f by a finite combination
sum_i d_i a_{N_i} with error epsilon/2. Each map M to a_M is
continuous into \(\ell^1\) on the fixed compact interval. Replace
d_i a_{N_i} by n_i distinct nearby arrays, each with coefficient
d_i/n_i. Take n_i so large that sum_i d_i^2/n_i is at most delta^2,
and choose disjoint small neighborhoods and sufficiently close nodes
so their total coefficient error is below epsilon/2. Each neighborhood
contains arbitrarily many members of D. The nominal squared coefficient
norm has the displayed value. This proves SB29 without repeated
identical labels or an undefined infinite magnetic sum.

In particular choose sequences delta_n and epsilon_n tending to zero
and denote the resulting finite source by f_n. Every f_n is an actual
\(\ell^1\) magnetic field and f_n tends to f in that norm. Its actual
\(\ell^1\) norm is bounded by ||f||_1+epsilon_n and its pointwise field
is bounded likewise, even though its signed Gaussian-amplitude cost
may diverge. The nominal coefficient vector tends to zero in \(\ell^2\).

The associated genuine source laws still approach mu_f. Indeed on the
line segment between any two summable sources v,w, the variance of
S_{v-w} is at most ||v-w||_1^2, under every law on binary spins.
The two exponential-family Taylor remainders give

\[
 D(\mu_v\Vert\mu_w)\le\tfrac12\|v-w\|_1^2,
 \qquad D(\mu_w\Vert\mu_v)\le\tfrac12\|v-w\|_1^2.
\tag{SB30}
\]

Consequently SB29 gives convergence in both KL directions, Hellinger
and TV, and in every parameter-independent record by data processing.
This remains a statement at each fixed target source f. The actual
\(\ell^1\) norm of a unit-variance Gaussian target grows with its physical
scale, so no uniform bare-field \(\ell^1\) budget at all L is asserted.

There can therefore be no continuous \(\ell^2\) source-synthesis map, or
uniform magnetic Hessian bound of AR16's type, for this dense indexing.
Already N nearby normalized Gaussians, with positive coefficients
delta/sqrt(N), have variance asymptotic to delta^2 N if the nodes
are chosen sufficiently close. Their parameter vectors stay in one
\(\ell^2\) ball. This is consistent with AR10, which proves that map
only under sufficiently separated scales. It also explains why a
sum-of-squares budget cannot replace SB4's total variation here.

## 6. Fisher collapse and a genuine noncommutation of limits

This section is a composition of the credited span result with
actual score formulas, plus the original separation estimate SB3.
It is not advertised as a new analytic uniqueness theorem.

Enumerate a fixed countable dense D in I_R without repetitions,
and let D_N be its first N widths. At zero field put

\[
 j_N(L)=\inf_{\alpha,b_1,\ldots,b_N\in\mathbb R}
         E_0\left(Z_L-\alpha Y_L-
                        \sum_{j=1}^N b_jY_{M_j}\right)^2.
\tag{SB31}
\]

For every fixed L>R, SB28, or the explicit construction SB21 followed
by approximation of its finitely many widths within D, gives

\[
                         j_N(L)\downarrow0.
\tag{SB32}
\]

Conversely, for each fixed N the old-source Gram matrix is strictly
positive. A nonzero finite combination of distinct Gaussian arrays
cannot vanish on all lattice sites: along points tending to infinity,
its largest-width nonzero term dominates all narrower terms. SB9 at
h=0 then makes its variance positive. The current-old covariance
vector is O_N(sqrt(R/L)), and the same is true for Z against the
old sources, by SB3. The current amplitude has variance one and is
orthogonal to Z. For sufficiently large L the full nuisance Gram
matrix thus has a positive inverse bound depending on N. Its Schur
complement gives

\[
 0\le s_c(L)-j_N(L)\le C_N R/L,\qquad
                    j_N(L)/s_c(L)\longrightarrow1.
\tag{SB33}
\]

There is no hidden uniformity in N in C_N. These two conclusions
establish the explicit noncommutation

\[
 \boxed{
 \lim_{N\to\infty}\lim_{L\to\infty}\frac{j_N(L)}{s_c(L)}=1,
 \qquad
 \lim_{L\to\infty}\lim_{N\to\infty}\frac{j_N(L)}{s_c(L)}=0.}
\tag{SB34}
\]

Each inner limit exists. No effective exponent or limit of s_c(L)
is needed. Thus letting the past dimension grow without paying its
conditioning is a substantive limit change in the original model.

The collapse at fixed L persists at every fixed real summable tilt h
and under every parameter-independent observation kernel U. Center
all scores under mu_h and replace each by its conditional expectation
given U. A physical current scale tangent of nonzero amplitude
theta is theta times the centered Z_L; past amplitude tangents are
the centered Y_M. Uniform coefficient \(\ell^1\) approximation implies
uniform spin-sum approximation, hence L2(mu_h) approximation of the
centered scores and their U-conditional means. The infimum of the
observed or full residual variance therefore tends to zero as N grows.

These are actual magnetic scores. For a bounded summable tangent v,
the record likelihood derivative is obtained by differentiating
E_h[exp(t S_v)/E_h exp(t S_v) | U] at zero; it is
E_h[S_v-E_h S_v | U]. Uniform boundedness of S_v justifies that
derivative. Every finite nuisance family has an open real amplitude
neighborhood and consists of genuine finite sums of summable fields.
No infinite DLR field is introduced. At zero current physical
amplitude its scale score is zero from the outset.

The nuisance optimization permits arbitrarily large tangent
coefficients. It is not a finite-displacement comparison with one
uniform total-variation budget; SB13 forbids that upgrade. A fixed
small nominal \(\ell^2\) parameter ball does not repair this distinction
on dense scales, by SB29. A well-conditioned separated family, as in
AR10, or an explicit stable amplitude budget is essential.

## 7. Consequence for the signed amplitude task

AR41--AR43 retain the actual centered primitive with its slope
endpoint. They remain unchanged. The corresponding history criterion
only holds because its lost response has an absolutely integrable
bound, supplied there for a specified separated past and query schedule.

If the past is instead replaced by the complete dense interval at
each fixed scale, the profiled density is zero by SB32. Its loss from
s_c is at least s_*, so that loss has a divergent logarithmic-scale
integral. For a candidate target exponent kappa in (2,5/2), substituting
this zero density into the old criterion would give the linearly
divergent integral of -(3-kappa). Such a substitution is invalid;
it cannot refute a possible pure-power amplitude in the original model.

The quantitative outcome is sharper than the statement that some
analytic continuation is unstable. A bounded total absolute amplitude
cannot cancel the dilation at large separation; at a fixed separation,
SB18 quantifies its necessary divergence with accuracy and SB21--SB27
give a finite construction with a fully paid, much larger cost. The
two-star DLR record is an actual finite observation witnessing the
finite-budget obstruction. Conversely, mere dense-family \(\ell^2\)
control allows the entire source experiment to escape every local
parameter bound. These facts specify what an admissible history
comparison must control before it can be used for the missing signed
Cauchy estimate.

No sign or Cauchy estimate for j_hist-(3-kappa), and no limiting
amplitude, is proved here. The fixed compact reference, full-sequence
Schwartz-dual law and every fixed finite real Schwartz mixed moment,
non-Gaussianity, complete scalar OS package including clustering,
smooth separated Schwinger kernels and standard two-point normalization,
and all finite-image Möbius transformations remain separate original
obligations. The generic-center exact-record lemma does not pay any of
them; infinite precision on a fixed lattice is not a scaling limit.

## 8. Source and execution boundary

AGENTS.md, ENTRY.md, input/problem.md and input/README.md were read
completely. AGENTS2.md was not read. Other units were read only at the
fixed intake. Exact identities, source ranges, the independent proposal
and subsequent SG priority correction, unsuccessful routes, and the
full original-task boundary are retained in the accompanying
[attempt record](../msg/scale-attempts-batch-11.md).

The principal new derivations are SB12--SB27's coefficient certificate
and finite extrapolation, SB29--SB30's dense-family budget degeneration,
and SB33--SB34's computation of the two original-state limits. SB5 is
a direct short consequence of AR9; SB28's center-zero density and
exact-record content are SG's existing result; SB32 and its true-tilt
and record version are explicitly composed from that density.

The reflection-positive oscillatory comparison in RT06 and the positive
center-averaged pressure production in PL06 were screened only at their
actual opening ranges. They were not rebuilt or used as new assumptions.
A fresh ADC primary lookup of Section 5.3 found only coordinate and
axial monotonicity at the needed place; no isotropic differential
inequality was imported from its fixed-constant sliding bound.

**New mathematical programs executed: zero. Old checker reruns: zero.**
All estimates and constructions above were derived analytically. Python
via uv, where used, inspected repository metadata and exact source
objects only; it supplied no mathematical evidence. Only the assigned
new main and attempt record, and private scratch source receipts, were
written. No git publication, forum action, rule edit, old-source change,
or other-unit modification was performed by this branch.
