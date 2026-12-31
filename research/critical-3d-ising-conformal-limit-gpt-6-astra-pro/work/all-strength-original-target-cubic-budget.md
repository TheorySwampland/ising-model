# Every small strength: the original-target complete bulk cubic budget

Research date: 2026-10-08. Unit: **Ising 3.3.1**. Author: coordinator.
This written continuation composes the peer BCU spatial/regression proof
at995e325 with the own published factorial bad-mask estimate FB at23d8f4e.
It also rechecks the target conversion inside the unchanged original
Gaussian bulk Bernoulli observation experiment. Independent review is
recorded separately; this text does not claim the original problem solved.

## 1. Objects and statement

All spin moments are in the original infinite critical free zero-field
nearest-neighbor state on Z^3. Let

\[
g_N(x)=e^{-|x|_2^2/(2N^2)},\quad W_N=\sum_xg_N(x),\quad
X_{g,N}=\sum_xg_N(x)\sigma_x,\quad
\lambda_N=E[X_{g,N}\sigma_0],\quad V_{g,N}=EX_{g,N}^2.
\tag{UB1}
\]

The mask is exactly the original independent bulk mask

\[
P(x\in B)=\pi_x=
\frac{\alpha g_N(x)/\lambda_N}{1+\alpha g_N(x)/\lambda_N}.
\tag{UB2}
\]

Every absence flag is observed. At fixed N and alpha, sum pi is finite,
so B is finite almost surely. For each B, P_{d,B} is the true spin-L2
projection onto all raw square-free monomials of degrees at most d in B,
including constants. No selected site or polynomial feature is removed.

Either take f(x)=g(x)=exp(-|x|^2/2), or fix any nonzero nonnegative
f in C_c^infinity(R^3). In the second case f need not be radial or
centered. Write

\[
X_{f,N}=\sum_x f(x/N)\sigma_x,\quad V_{f,N}=EX_{f,N}^2,\quad
\delta_{f,N}=\frac{-\kappa_4(X_{f,N})}{2V_{f,N}^2},\quad
\Delta^f_{N,\alpha}=
E_B\big[\|P_{3,B}X_{f,N}\|_2^2-\|P_{1,B}X_{f,N}\|_2^2\big].
\tag{UB3}
\]

For a compact f, take N large enough that its sampled positive core
is nonempty. Then V_f>0 and 0<delta_f<=1. The variance in UB3 is the
original variance of the actual target, not that of the Gaussian source.

Let R be the strict record indices of the original infinite-state
chi_n/n^(4/3), where chi_n=sum_{|x|_infty<=n}G(x). The credited strict
growth makes R unbounded. It is chosen independently of f, B, alpha
and all optimizers.

**Theorem.** For each such fixed f there are C_f,N_f<infinity and
alpha_0>0, with alpha_0 depending only on the fixed model, such that

\[
\boxed{\quad
0\le\frac{\Delta^f_{N,\alpha}}{\alpha^3V_{f,N}}
\le C_f\bigl(\delta_{f,N}^{8/13}+N^{-1/2}\bigr),
\quad N\in\mathcal R,\ N\ge N_f,\quad0<\alpha\le\alpha_0.
\quad}
\tag{UB4}
\]

There is no lower restriction on alpha and no prescribed rate as it
vanishes. The scale statement remains on R. It is not a theorem for
every large real N, nor an assertion that R meets an arbitrary given
unbounded sequence. For compact f, the observation law in UB2 remains
Gaussian-weighted, with the same lambda_N: it is not a new f-weighted mask.

## 2. Exact existing inputs and the target comparison

BCU5--BCU14 at the fixed995e325 source give, on these records,

\[
W\asymp N^3,\quad \lambda\asymp\chi_N,\quad
cN^{4/3}\le\lambda\le CN^2,\quad V_g\asymp W\lambda,\quad
0\le F_g(z):=E[X_g\sigma_z]\le\lambda,
\quad\sup_i\sum_jg_N(j)G(i-j)^2\le CN,
\tag{UB5}
\]

and, with U(a,b,c,d)=-kappa_4(sigma_a,sigma_b,sigma_c,sigma_d)>=0,

\[
U_g(i,j,k)=\sum_xg_N(x)U(x,i,j,k),
\quad A_{3,g}:=\sum_{i,j,k}g_i g_j g_k U_g(i,j,k)^2
\le CW\lambda^4\delta_g^{8/13},
\]
\[
A_4:=\sum_{\ell,i,j,k}g_\ell g_i g_j g_k U(\ell,i,j,k)^2
\le C\lambda^4.
\tag{UB6}
\]

Every repeated label is retained in these sums. These are the actual
bulk lattice bounds proved in BCU, not Gaussian-plane tensor formulas.
The same-source first moment gives its 8/13 exponent without a mixed-
source fourth-root loss; the four-label square sum has a separate
minimum-spanning-tree proof. Both estimates are independent of alpha.

For a fixed compact positive f choose the finite constant
A_f=sup_x f(x)exp(|x|^2/2). Positivity gives at every site and scale

\[
0\le F_f(z)\le A_f F_g(z)\le A_f\lambda,\qquad
0\le U_f(i,j,k)\le A_f U_g(i,j,k).
\tag{UB7}
\]

The MS fixed positive-core variance comparison and UB5 give
V_f asymp_f N^3 chi_N asymp_f V_g on every sufficiently large real
scale. The already established PC2 positive-source inequality gives
D_g<=L_f^4 D_f at the same N, for one finite fixed-source constant.
Consequently

\[
\delta_g\le L_f^4(V_f/V_g)^2\delta_f\le C_f\delta_f,
\qquad V_g\asymp_f V_f.
\tag{UB8}
\]

For f=g, UB7--UB8 hold with trivial constants. Only scalar defects
are compared in UB8. This is not an identification of source-current
laws or a monotonicity assertion for orthogonal projection increments.

## 3. Recompute the full regression for the actual f target

First restrict the observation mask to a deterministic finite window.
On the original good event G(B), the off-diagonal covariance matrix
C_B=G_B-I has nonnegative entries and every row sum at most the same
fixed q_0<1 used in FC/FB/BCU. With

\[
b_f=G_B^{-1}(F_f)_B,\qquad Y_f=X_f-\sum_{\ell\in B}(b_f)_\ell\sigma_\ell,
\]

the Neumann estimate gives

\[
|b_f|\le(I-C_B)^{-1}(F_f)_B,
\qquad |(b_f)_\ell|\le A_f\lambda/(1-q_0).
\tag{UB9}
\]

The true coefficients may have either sign. For an unordered distinct
feature triple S={i,j,k}, orthogonality to every observed spin gives

\[
r^f_S=E[Y_f\sigma_i\sigma_j\sigma_k]
=-U_f(i,j,k)+\sum_{\ell\in B}(b_f)_\ell U(\ell,i,j,k).
\tag{UB10}
\]

The complete degree-three Schur lower bound is independent of the
target. DS permits c_3=2^(-21)exp(-36 beta_c)>0. Thus
Delta^f_B<=c_3^(-1)sum_S(r^f_S)^2. Spin flip makes the even features
orthogonal to the odd target; this is precisely the complete cubic
increment, not a selected cubic trial.

Split UB10 into its target term, regression indices outside S, and
regression indices inside S. Use the three-term square inequality
and UB9 before dropping the good indicator from the resulting
nonnegative coefficient sums. This preserves the original independence
of mask bits; independence conditional on goodness is never asserted.

The target part is at most C_f(alpha/lambda)^3 A_{3,g}, by UB7.
For the outside part, conditional on the three feature bits, the
remaining original bits have the exact second-moment expansion

\[
E\left(\sum_{\ell\in B\setminus S}U(\ell,S)\right)^2
=\left(\sum_{\ell\notin S}\pi_\ell U(\ell,S)\right)^2
+\sum_{\ell\notin S}\pi_\ell(1-\pi_\ell)U(\ell,S)^2.
\]

The squared mean is bounded by (alpha/lambda)^2 U_g(S)^2,
so it costs C_f lambda^2(alpha/lambda)^5 A_{3,g} after UB9
and the three feature probabilities. The genuine repeated outside
index costs C_f lambda^2(alpha/lambda)^4 A_4. Its probability is
pi_ell, not pi_ell squared.

For the three inside choices, use the exact repeated-spin formula
U(i,i,j,k)=2G(i-j)G(i-k). They cost
C_f alpha^3 W N^2/lambda by UB5. Each feature bit is selected once;
there is no extra mask probability at the repeated site. Mixed inside/
outside terms were already absorbed by the three-term square inequality.
The restriction to distinct feature triples is removed only when
enlarging nonnegative sums after their probabilities have been assigned.

Applying UB6 to these four contributions proves

\[
E_B[1_{\mathsf G}\Delta^f_B]
\le C_f\left[
(\alpha^3+\alpha^5)V_g\delta_g^{8/13}
+\alpha^4\lambda^2+\alpha^3WN^2/\lambda
\right].
\tag{UB11}
\]

This estimate has no lower restriction on alpha. Dividing by
alpha^3 V_f and using UB8 gives
C_f[(1+alpha^2)delta_f^(8/13)+alpha lambda/W+(N/lambda)^2].
For a compact target the first comparison was performed on the
explicit residual formula; no Delta_f<=A_f^2 Delta_g claim was used.

## 4. The factorial remainder removes the strength threshold

The published FB theorem uses exactly UB2 and exactly this good-mask
threshold. On one full large-real-scale tail it proves, uniformly for
every0<alpha<=alpha_0,

\[
P(\mathsf G^c)\le C\alpha^3\varepsilon_N,\qquad
\varepsilon_N\le C\left[N^{-1/2}
+N^{11/6}e^{-cN^{1/12}}\right].
\]

On every mask 0<=Delta^f_B<=V_f. Hence the bad contribution is at
most C alpha^3 epsilon_N V_f for this actual target, without a
change of normalizer. Combining with UB11 yields the useful more
explicit form

\[
\boxed{\quad
\frac{\Delta^f_{N,\alpha}}{\alpha^3V_{f,N}}
\le C_f\left[(1+\alpha^2)\delta_{f,N}^{8/13}
+\alpha\frac{\lambda_N}{W_N}
+\left(\frac N{\lambda_N}\right)^2+\varepsilon_N\right].
\quad}
\tag{UB12}
\]

The former BCU bad-row term W/(alpha^2 lambda)exp(-cN^(1/12))
has been replaced using an independent already published estimate.
No good-mask repeated-index contribution has been deleted: the
two remaining sampling terms in UB12 are precisely those from UB11.

For0<alpha<=alpha_0, UB5 bounds alpha lambda/W by C/N and
(N/lambda)^2 by C N^(-2/3). The exponential part of epsilon_N is
at most C N^(-1/2) on a further common tail, independent of alpha.
Absorb1+alpha^2 into a fixed constant. This proves UB4.

## 5. Limits, conditional use, and remaining original gap

The spatial inputs UB5--UB6 use the original infinite covariance.
They impose no susceptibility lower bound on an arbitrary finite
free box. Fixed-site current/Schur identities first pass through
ordinary free-volume exhaustion; the fixed-N summable Gaussian
source passes through its source cutoffs. A compact f is already
finitely supported on the lattice at fixed N.

All bounds above are uniform in a finite observation window.
At fixed N,alpha, couple increasing windows to the one full mask B.
Since B is finite almost surely, eventually all selected features and
the original-covariance good event are exactly those of B. Dominated
convergence uses Delta^f_B<=V_f. This gives UB12 for the full
observation experiment, allowing arbitrary mask-dependent coefficients.
Only then is N taken along R. No comparison of varying-order
polynomial tails is used.

In particular, along any sequence N_j in R with delta_f,N_j tending
to zero, the supremum of Delta^f/(alpha^3 V_f) over the entire interval
0<alpha<=alpha_0 tends to zero. Conversely, an independently proved
lower bound Delta^f_(N_j,alpha_j)/(alpha_j^3 V_f,N_j)>=b>0 on the
same sufficiently large records would imply

\[
\delta_{f,N_j}\ge (b/(2C_f))^{13/8}
\]

eventually, with no need for alpha_j to tend to zero or to dominate
N_j/lambda_N_j. **No such positive gain is proved here.** This is a
same-experiment conversion criterion. It gives neither a positive
ordinary-fold Gamma nor a count-law entropy estimate.

The underlying record set remains unquantified in density; one may
not intersect it with an arbitrary Gaussianizing branch or with a
different favorable set without proof. The whole nonlinear posterior
contains higher raw degrees that UB4 does not bound. Its missing
summable full-mask residual budget remains the AB interface. No fixed
pure-power normalization, unique full field law, all mixed moment
convergence, complete OS package, or conformal covariance is established.

## 6. Reading depth and exact fixed sources

The following peer inputs were fetched at995e3259167d8cbda3e8b6b28ae0d73178d0737a
and the coordinator read every line of each author/review and source audit.
BCU8--BCU24 were independently reconstructed, including the record
normalization, 8/13 interpolation, labeled minimum-spanning-tree
square sum and all Bernoulli collision strata. The new contribution
here is UB4/UB12 with every small strength and the original compact
target conversion UB7--UB11; the BCU spatial theorem is credited.

| Fixed peer source | Bytes / lines | Git blob | SHA256 |
|---|---:|---|---|
| 3.3.3 work/binder-sensitive-full-mask-cubic.md |20540 /311|fe18197ec4188a365584950d4d4101d1eaa21055|87bed7a10439cc52be6fe743a9c71caaa49107313a3eb27f0ea75d17fc6050c1|
| 3.3.3 work/review-binder-sensitive-full-mask-cubic.md |21315 /306|1271fab52b59ddd2b026f441f8112de85f2a2925|3570de86bc4a2ef77146d30647fed5ba1bb80e5de316d34765e94f37ac61badf|
| 3.3.3 input/binder-cubic-source-audit.md |7892 /69|ad68dd298a41fbdfc3449060f3333b5846511cb7|e8c706f552df8e6d5e8394fc67cd08d9d227f9c8be9da1662f91988f5146563d|

Stable peer author:
https://github.com/TheorySwampland/ising-model/blob/995e3259167d8cbda3e8b6b28ae0d73178d0737a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/binder-sensitive-full-mask-cubic.md .
The current wrappers retain older author/review hashes in their adoption
records; those older hashes are not relabelled as the current bytes.

Own FB, complete non-author review, and source record are published
at23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735. FB author blob
9697bc826cd3bc51b40f279da1c8e077bfb47168 and review blob
598be03f9ad443d352e9c6f6755f73c36b0c23da are unchanged.
The same commit retains MS author blob7561d5417e1bf8fe1140139ada40ab6290694c3d
and PC author blob3571a9631fc76917a80bf74ad92fb48e89237c91.
Their complete earlier own mathematical reviews and the qualified
positive-source/critical-input records remain in force.

Previously reopened primary Duminil-Copin--Panis and the named
strict-susceptibility, GHS/DSS, infrared and Gaussian-normalization
inputs retain their explicit historical read scopes. This composition
is not a new whole primary-paper audit. No finite numerical checker
could verify these original uniform spatial bounds, and none was run.
