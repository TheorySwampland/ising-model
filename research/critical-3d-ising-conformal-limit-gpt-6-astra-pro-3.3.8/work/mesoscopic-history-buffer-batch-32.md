# Surface-cost buffers for the complete history loss and response

Unit **Ising 3.3.8**, batch 32. Date: 2026-10-12 UTC.
Author: **/root/linear_response**. Complete nonauthor review is pending.

**Result.** In the original source/history experiment, the whole
variance loss and outside FK response can be restricted to test-source
pairs lying outside a growing neighborhood of the history, with an
explicit small error. The error concerns the actual response, not
just a selected lower certificate. For the original variance-one
Gaussian family and every integer radius \(r\ge1\), it is at most

\[
 2\left\{\frac{|B_{r-1}|}{c_GN^3}
                  +\frac{4r^2+2}{c_{\rm eff}N}\right\},
 \qquad c_G=e^{-3/2}(3/4)^3,\quad N\ge4\text{ real}.
 \tag{MB1}
\]

Here \(B_r=\{z\in\mathbb Z^3:|z|_1\le r\}\). Thus any integer
sequence \(r_N\ge1\) with \(r_N=o(\sqrt N)\) has vanishing error.
The same argument gives an entrywise kernel bound and absolute-value
control for every fixed signed pair of test sources.

The original one-site source-hit estimate is the prior SP/HS result,
already adopted and rederived in BH26. The new steps are its use with
the connected history's boundary crossing, the growth of the buffer,
and a decomposition of the full physical loss/response kernels.
No positive mass, convergence or conformal limit is proved for the
remaining contribution outside the buffer.

## 1. Original law, root marginal and connected visited set

Use exactly the critical free zero-field nearest-neighbor model on
\(\mathbb Z^3\), its full FK law \(\varphi_E\), and its free states
with finite edge sets deleted. Fix the original nonzero nonnegative
summable history source \(w\) before sampling. Write

\[
 F(a)=\sum_xw_xG_E(a,x),\quad F_* =\sup_aF(a),\quad
 V=\sum_aw_aF(a)>0,\quad a_w(a)=w_aF(a),\quad
 a_* =\sup_a a_w(a).
 \tag{MB2}
\]

All sums are finite since \(G_E\le1\) and \(w\in\ell^1\).
The symbols \(\xi,\eta\) below are the pair that generates the
history; \(x,y\) will instead denote test-source indices.
The unchanged probability is

\[
 \nu(\xi,\eta,h)
   =\frac{w_\xi w_\eta G_E(\xi,\eta)}{V}
                          \pi_{\xi\to\eta}(h),\qquad
 \nu(\xi=a)=\frac{a_w(a)}{V}.
 \tag{MB3}
\]

The second identity follows by summing the proper terminal kernel
over h and then over \(\eta\). It includes diagonal pairs. For
\(\xi=\eta\) the history is genuinely empty, so
\(K_h=V_h=\varnothing\), despite the nonzero root marginal.

For \(\xi\ne\eta\), the visited set \(V_h\) is the vertex set
of the original finite nearest-neighbor odd trail, including its
root and terminal vertex. It is connected even if the trail revisits
vertices. The complete queried set \(K_h\) retains every zero query.
Its queried edge was always incident to its actual active visited
vertex. Consequently

\[
 V(K_h)\subset V_h+B_1,
 \qquad
 \nu(a\in V_H)\le\frac{F(a)^2}{V}.
 \tag{MB4}
\]

The inclusion does not require the other endpoint of a zero query
to be visited. The second statement is the original completed-history
SP/HS hit inequality: sum
\(G_E(\xi,\eta)\pi_{\xi\to\eta}(a\in V_H)
 \le G_E(\xi,a)G_E(a,\eta)\)
with the original source weights. Its infinite passage uses HC's
proper completion, first bounded completion times and free boxes,
then all completion times. No query-count moment or optional M0
field assumption is introduced here.

## 2. A surface estimate for a growing buffer

Put \(B_{-1}=\varnothing\), \(S_r=B_r\setminus B_{r-1}\), and
define the actual history buffer

\[
 D_{h,r}=V_h+B_r
      =\{x:\operatorname{dist}_1(x,V_h)\le r\},
 \qquad r\in\mathbb Z_{\ge0}.
 \tag{MB5}
\]

An empty visited set has empty buffer. The radius is a deterministic
integer for each scale. For a fixed test point x, the following is a
pointwise implication of the actual history geometry:

\[
 1_{\{x\in D_{h,r}\}}
 \le 1_{\{\xi\in x+B_{r-1}\}}
       +\sum_{b\in x+S_r}1_{\{b\in V_h\}}.
 \tag{MB6}
\]

For \(r=0\), the first term is zero and the assertion is the
identity that x is visited. For \(r\ge1\), a root strictly inside
the ball pays the first term. Otherwise the nearest-neighbor trail
from that root to any visited vertex inside the ball must hit its
sphere. If the root already lies on the sphere, it itself is visited.
An empty diagonal history has zero left side and needs no exception.
Revisits and the order of zero queries do not change this argument.

Let \(b_r=|B_r|\), \(s_r=|S_r|\). Applying the exact root marginal
and the original one-site hit bound to MB6 gives, for every x,

\[
 \nu(x\in D_{H,r})
 \le \min\left\{1,\frac{1}{V}\left[
       \sum_{z\in x+B_{r-1}}a_w(z)
       +\sum_{z\in x+S_r}F(z)^2\right]\right\}
 \le \theta_r:=\min\left\{1,
             \frac{b_{r-1}a_*+s_rF_*^2}{V}\right\}.
 \tag{MB7}
\]

There is no independence assumption between the root and the visit
events. The minimum simply uses that the left side is a probability.
The exact lattice counts are

\[
 b_{-1}=0,\quad b_r=1+6\binom r1+12\binom r2+8\binom r3
        =\frac{4r^3+6r^2+8r+3}{3}\quad(r\ge0),
 \qquad s_0=1,\quad s_r=4r^2+2\quad(r\ge1).
 \tag{MB8}
\]

To count the ball, choose its k nonzero coordinates, their signs,
and positive absolute values with sum at most r. These choices give
\(2^k\binom3k\binom rk\), for \(k=0,1,2,3\); binomial terms with
\(k>r\) are zero. Subtraction of consecutive ball counts gives the
sphere formula for \(r\ge1\). Thus the hit cost outside a root
exception is a surface cost, rather than a separate hit cost at
every point of the ball.

## 3. Full physical loss and outside response kernels

For any fixed finite K and test points x,y, set

\[
 \begin{split}
 \ell_K(x,y)&=G_E(x,y)-G_{E\setminus K}(x,y),\\
 \rho_K(x,y)&=
 E_{\varphi_E}1_{\{x\leftrightarrow y\text{ using }E\setminus K\}}
                        -G_{E\setminus K}(x,y).
 \end{split}
 \tag{MB9}
\]

Full FK versus the fresh deleted law has a monotone coupling.
The retained-path indicator is increasing, and is bounded by the
full-path indicator. Hence, entry by entry,

\[
 0\le\rho_K(x,y)\le\ell_K(x,y)\le G_E(x,y),
 \qquad \ell_K(x,x)=\rho_K(x,x)=0.
 \tag{MB10}
\]

These are kernel inequalities, not positive-semidefinite matrix
claims. In particular a nonzero covariance difference with zero
diagonal need not be positive semidefinite.

For \(T=\ell\) or \(T=\rho\), partition its actual history average
into near and far pieces:

\[
 \begin{split}
 \overline T_r^{\rm near}(x,y)
 &=E_\nu[1_{\{x\in D_{H,r}\ \mathrm{or}\ y\in D_{H,r}\}}
                                           T_{K_H}(x,y)],\\
 \overline T_r^{\rm far}(x,y)
 &=E_\nu[1_{\{x,y\notin D_{H,r}\}}T_{K_H}(x,y)],\\
 \overline T&=\overline T_r^{\rm near}
                       +\overline T_r^{\rm far}.
 \end{split}
 \tag{MB11}
\]

Only the test-index mask is being changed. The history source w,
its pair weight, \(\pi\), every zero query, and the denominator V
are unchanged. In particular this is not a new history law generated
by a source restricted to the complement of its realized history.

By MB7 and the union bound for the two test points,

\[
 0\le\overline\rho_r^{\rm near}(x,y)
 \le\overline\ell_r^{\rm near}(x,y)
 \le\min\{1,2\theta_r\}\,G_E(x,y).
 \tag{MB12}
\]

This bounds the complete true near contribution. It does not bound
the full kernel \(\overline\rho\) or its far piece by a small multiple
of G. The mask's dependence on h has already been integrated with
its actual original probability in MB11--MB12.

## 4. All fixed probes, including signed probes

For real summable test sources u,v, fixed before drawing the history,
write

\[
 G(u,v)=\sum_{x,y}u_xv_yG_E(x,y),\qquad
 \overline T(u,v)=\sum_{x,y}u_xv_y\overline T(x,y),
 \tag{MB13}
\]

Use the same bilinear convention for fixed-K kernels and the two
pieces. All these sums are absolutely convergent. MB12 yields the
uniform signed estimate

\[
 \left|\overline T(u,v)-\overline T_r^{\rm far}(u,v)\right|
 \le\min\{1,2\theta_r\}\,G(|u|,|v|),
 \qquad T\in\{\ell,\rho\}.
 \tag{MB14}
\]

When \(u,v\ge0\), the difference is nonnegative; the near response
is at most the near loss. For signed probes only the displayed
absolute-value conclusion is asserted. If probes vary with N, the
same bound holds separately at each N; absolute convergence to zero
then also requires that its displayed envelope product tends to zero.
No unproved uniform bound on arbitrary moving probe norms is used.

Write \(L_K(u)=\ell_K(u,u)\) and \(R_K(u)=\rho_K(u,u)\).
For the original history source used again as the test source,
abbreviate \(L_K=L_K(w)=V-G_{E\setminus K}(w,w)\) and
\(R_K=R_K(w)\), exactly the old outside response. Then

\[
 \begin{split}
 0&\le E_\nu L_{K_H}-\overline\ell_r^{\rm far}(w,w)
       \le\min\{V,2(b_{r-1}a_*+s_rF_*^2)\},\\
 0&\le E_\nu R_{K_H}-\overline\rho_r^{\rm far}(w,w)
       \le\min\{V,2(b_{r-1}a_*+s_rF_*^2)\}.
 \end{split}
 \tag{MB15}
\]

At r=0 this is a consequence of the already known source-hit
bound. The growth of r and the surface term are the added estimate.
The near and far parts themselves are nonnegative for this source,
and each is bounded by V, so all history averages are automatically
integrable without any moment of history length or buffer size.

## 5. The older leaf contributions lie inside the true near response

There is a direct comparison explaining the scope of the new result.
For fixed K put \(D=V(K)\) and define the fixed retained observable

\[
 S_D^K=\sum_{x,y}w_xw_y
 1_{\{x\in D\ \mathrm{or}\ y\in D\}}
 1_{\{x\leftrightarrow y\text{ using }E\setminus K\}}.
 \tag{MB16}
\]

At any current restoration graph J and block B, LM31's selected
\(a\in\partial C\) belongs to D. Let
\(S_a^K=2w_a\sum_{x\ne a}w_x
 1_{\{a\leftrightarrow x\text{ using }E\setminus K\}}\).
Both \(S_a^K\) and \(S_D^K-S_a^K\) are increasing, with
nonnegative coefficients in their connection expansions. Therefore
association gives
\(\operatorname{Cov}_J(S_D^K,I_{\partial C})
 \ge\operatorname{Cov}_J(S_a^K,I_{\partial C})\).

On LM's actual selected closure event, \(S_a^K=2w_aZM\).
Its conditional covariance with \(I_{\partial C}=ZJ_A\), times
the actual event probability, is exactly \(\Lambda_{K,J,a,z}\)
of LM11. The same nonnegative total-covariance argument used there
gives \(\operatorname{Cov}_J(S_a^K,I_{\partial C})\ge\Lambda\).
Thus each LM maximum is bounded by the covariance of the single
fixed observable \(S_D^K\), independently of the chosen endpoint.

Sum the positive block expansion with its actual current normalizer,
then telescope with the same \(S_D^K\) over the ordered partition.
This proves the new deterministic comparison

\[
 \mathfrak U_K\le
    E_{\varphi_E}S_D^K-E_{\varphi_{E\setminus K}}S_D^K
   =\sum_{x,y}w_xw_y1_{\{x\in D\ \mathrm{or}\ y\in D\}}
                                         \rho_K(x,y).
 \tag{MB17}
\]

All block and order maxima remain covered because the right side
does not depend on them. Empty K gives zero. For an actual history,
MB4 puts D inside \(D_{h,1}\), so MB17 is bounded by the genuine
near response at radius one, and at every larger radius. LP's product
certificate included in LM inherits the same containment.
This argument retains their true current covariance and normalizer;
it does not infer an upper bound on R from \(\mathfrak U_K\le R_K\).

## 6. Original Gaussian scale, limits and remaining mass

Take precisely
\(g_N(x)=e^{-|x|^2/N^2}\), \(w_N=g_N/A_N\),
\(A_N^2=G_E(g_N,g_N)\), so \(V_N=1\), for every real N\(\ge4\).
PB25--PB31 give

\[
 \Gamma_N=\sum_xg_N(x)G_E(0,x),\quad
 F_{*,N}=\Gamma_N/A_N,\quad
 A_N^2\ge c_GN^3\Gamma_N,\quad
 F_{*,N}^2\le\frac1{c_{\rm eff}N}.
 \tag{MB18}
\]

Both \(g_N\) and \(g_N*G_E\) attain their maximum at zero;
the second statement is the already proved nonnegative Fourier
representation in PB27--PB28. Their product therefore also attains
its maximum there. Consequently the root marginal has the additional
uniform bound

\[
 a_{*,N}=\frac{\Gamma_N}{A_N^2}
                    \le\frac1{c_GN^3},\qquad
 \theta_{r,N}\le
 \min\left\{1,\frac{b_{r-1}}{c_GN^3}
                           +\frac{s_r}{c_{\rm eff}N}\right\}.
 \tag{MB19}
\]

This uses the same scalar normalizer; it is not a fixed pure-power
asymptotic. Substitution in MB15 proves MB1. In particular, if
\(r_N\ge1\) is integer and \(r_N=o(\sqrt N)\), then

\[
 \begin{split}
 E_{\nu_N}L_{K_H}(w_N)
             -\overline\ell_{r_N}^{\rm far}(w_N,w_N)&\longrightarrow0,\\
 E_{\nu_N}R_{K_H}(w_N)
             -\overline\rho_{r_N}^{\rm far}(w_N,w_N)&\longrightarrow0.
 \end{split}
 \tag{MB20}
\]

The estimates apply to every real N before a growth choice is made.
For example \(r_N=\lfloor N^\alpha\rfloor\), \(0<\alpha<1/2\),
grows to infinity and has error
\(O(N^{3\alpha-3}+N^{2\alpha-1})\). The corresponding near random
loss or response also tends to zero in original-history probability
by Markov's inequality and MB15. This is a lattice-mesoscopic
buffer; its radius in coordinates divided by N still tends to zero.

All kernels in MB9 can first be constructed for fixed K, fixed test
indices and free finite boxes. The monotone FK coupling and finite
path witnesses pass retained and full connections to the prescribed
free states. MB17 uses the fixed-K finite subset and positive closure
probability passages already paid in LM31, with the same source-tail
control for its fixed retained target. A fixed completed history has
finite K and a finite visited set, so MB6 is already a finite
combinatorial assertion. The infinite
hit law used in MB4 was paid with its own bounded-completion/free-box
order, rather than inferred by weak convergence of a visit event.
After fixing the infinite history law, Tonelli gives the nonnegative
kernel bounds; absolute summability handles signed probes and source
tails. No uniform-in-N source \(\ell^1\) norm, lifetime, buffer-size
moment or maximum over random radii is used. Deterministic radii
depending on N are chosen only after the fixed-radius estimate.

If a positive macroscopic lower bound or a limit for the full L or R
is eventually proved, MB20 transfers it to the corresponding far
piece. Conversely a far lower bound is already a full lower bound
for the nonnegative original source. This does not supply either
lower bound: far source pairs can still interact through clusters
and queries inside the buffer. No conditional independence,
unchanged exterior law or Gaussianity follows from their separation.
The original non-Gaussian conformal scaling-limit target stays open.

## 7. Sources and actual formation

| Source | Adopted scope and actual read boundary |
|---|---|
| [BH26 main](local-block-response-and-history-obstruction-batch-26.md), 850 LF, SHA256 `d538f898317cc54472921c2b8c25bbeb92e7e5d2778a4cb0c96b28dc7ec0f00e`, blob `1e92ba47792b17605cb6ee604724d86c54f0ef52`; [complete review](../msg/review-local-block-history-obstruction-batch-26.md), 321 LF, SHA256 `e1544d3d3f45e862e367bde04b2ff97e4e40f7afee123071a7b5007d52355fc7` | Previously completely read, including the complete accepted nonauthor review. The original completed-history hit and actual active-endpoint facts are predecessors, not new theorems of this batch. |
| [SP current main](https://github.com/TheorySwampland/ising-model/blob/63a39a234d604e289221b6c7de66893e6e23f8b2/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/source-pair-response.md), 677 LF, SHA256 `d5004e98884b0636e82c4b74363655d2a589ac15ab2bc67c73b6d8d047a91655`, blob `eb56daf5ed8006712e83bbf71421c4c724e27535` | Previously completely covered; cached immutable bytes newly read at LF73--123 and LF375--475. The actual root/trail/diagonal definitions and SP16--SP17's original r=0 source-hit contribution are expressly credited. Its reviewed-old/current-byte distinction and HS/HC ancestry remain those recorded in BH, not a newly asserted source review. |
| [PB18 main](pinned-prefix-budget-batch-18.md), 746 LF, SHA256 `715b95740a00417f86cb901890d257c51479cde511dc091d480289149e3c9406`, blob `90601621a72a9435522d2fb255ba101c73c89f33` | Previously completely read; LF410--525 newly read for the exact Gaussian max, convolution constant, full-spectrum input and all-real effective-size estimate. |
| [LM31 main](source-insertion-leaf-contribution-batch-31.md), 473 LF, SHA256 `0cd16193f4db5b1b9a5ce1837613aaa4197c6485220b3bd939693682b6e94528`, blob `5052565803d1feadba3a68b343dd831978f4c6a5`; [complete review](../msg/review-source-insertion-leaf-contribution-batch-31.md), 172 LF, SHA256 `375b86d70e7d0795ddc3d454c35ec1b227684c2dedbeb8bbee68432c54d42da3` | Author wrote and completely read the main; the full PASS / mandatory-zero review was actually read and accepted before this B32 main was written. Only the explicit leaf contribution and selected-pattern covariance signs are used for MB17. The new buffer theorem does not require the LM upper estimate. |

The author independently formed first the full touched-source
decomposition, then the volume union bound, then the stronger surface
crossing estimate and the uniform signed-probe kernel extension.
Root selected batch 32 and requested a complete unified scope; root
provided no mathematical proof step or repair. Related r=0 work is
credited rather than claimed as new. No numerical or symbolic
mathematical program was used, and no old diagnostic was rerun.
Detailed formation, unused exploratory reads and actual self-read
are kept in the separate formation record.
