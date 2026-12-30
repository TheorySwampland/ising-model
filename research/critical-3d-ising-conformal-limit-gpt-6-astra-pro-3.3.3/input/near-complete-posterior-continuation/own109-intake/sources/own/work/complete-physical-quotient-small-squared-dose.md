# Complete physical-quotient information at a small squared-dose budget

Adopted in Ising 3.3.3 batch97 with the [complete nonauthor review](../../../../../budget-and-initial-prior/own97-intake/sources/review-complete-physical-quotient-small-squared-dose.md). Original QAB proof/review bytes and its historical pending/unpaid statements remain unchanged; the completed reviews and later QP results are distinguished in the [adoption report](../../../../../../output/continuation-full-quotient-budget-2026-10-09.md) and [source audit](../../../../../full-quotient-source-audit.md). [Exact originals](../../../../../full-quotient-intake/frozen-manuscripts.json).

Unit Ising 3.3.3. Author: retained_profile_continuation. QAB-v1, 2026-10-09 UTC. Independent review pending. This manuscript was developed after QNB-v1 was frozen and does not modify it. Root supplied the full-posterior research question and permitted this successor after receiving the candidate; root supplied no step of the new all-degree summation. The proof invokes the frozen, not yet independently adopted QNB bridge, whose review status must remain explicit.

There is a complete-posterior estimate for the actual magnitude-retaining quotient, in a stronger smallness regime than the fixed-degree QPI hypotheses. It uses
\(J_e=\sum_{ij}e_i e_jG_{ij}^2\), not merely \(B_e=\sum_{ij}e_i e_jG_{ij}^4\). At the same-SQ natural-plane normalization, a small fixed total squared dose pays this condition even when the number of copied planes grows. Both original source posterior modes then vanish. This controls a genuine whole quotient experiment; it does not transfer raw-spin recovery through the quotient or resolve the original Ising problem.

## 1. Fixed source and the precise smallness condition

Use the original zero-field ferromagnetic Ising law and independent original replicas sigma,tau. For a nonzero nonnegative source keep
\[
 X=\sum_x w_x\sigma_x,\quad X'=\sum_x w_x\tau_x,\quad
 V=EX^2,\quad q=\sigma\tau,\quad
 m=E(X^2/V\mid q),\quad d=E(XX'/V\mid q),\quad
 s_x=(EX\sigma_x)^2/V .
 \tag{QAB1}
\]
No source marks, source variance or current law are changed. An observation copy i has physical site x_i and two independent Gaussian noises. Several copies may have the same physical site. The observed quotient is
\[
 Z_i=(|\sqrt{r_i}\sigma_{x_i}+N_i|,
       |\sqrt{r_i}\tau_{x_i}+N_i'|,
       \operatorname{sgn}Y_i\operatorname{sgn}Y_i').
 \tag{QAB2}
\]
Here Y_i and Y_i' denote the two raw variables inside the displayed absolute values. All calculations condition on fixed location metadata independent of the spins.

For a finite copied set I, choose stronger precisions \(0\le r_i^+\le r_0<1\), and weaker ones
\[
 0\le r_i^-\le6^{-1/(1-r_0)}r_i^+ .
 \tag{QAB3}
\]
Let \(e_i=b(r_i^+)^2\le(r_i^+)^2\), where b is the one-spin posterior square in PAI. Every quantity below uses these stronger local reliabilities:
\[
 A=\sum_i e_i s_{x_i}^2,\qquad T=\sum_i e_i s_{x_i},\qquad
 J=\sum_{i,j}e_i e_jG(x_i,x_j)^2 .
 \tag{QAB4}
\]
This new J includes diagonal and repeated-site contributions. It is the actual variance of the auxiliary deterministic probe \(\sum_i e_iq_{x_i}\). It is not QPI's Hilbert--Schmidt quantity B_e. Since \(|G|\le1\), B_e<=J; the converse is not asserted.

The complete finite-posterior bounds are
\[
 \boxed{\quad
 E|E(d\mid Z_I^-)|^2
 \le A\,{1+10J+4J^2\over(1-J)^4},\qquad
 \operatorname{Var}E(m\mid Z_I^-)
 \le T^2\,{2+J\over(1-J)^3},
 \quad J<1 .\quad}
 \tag{QAB5}
\]
These apply to arbitrary square-integrable output functions through the conditional projection, not a fixed polynomial degree. In particular J<=1/2 gives constants 112A and 20T^2. The second source cost is T^2; it has not been replaced by A.

## 2. Exactly which known denominator input is used

For stronger quotient reference measure mu_+ and actual density D_+, let N_{F,+} be its F-weighted signed density, as explicitly constructed in QNB. Define
\[
 \mathcal B_I=E_{\mu_+}D_+^2,\qquad
 \mathcal S_I(F)=E_{\mu_+}N_{F,+}^2.
\]
Frozen QNB13--16 gives, at QAB3,
\[
 E_{\mu_-}D_-^{-2}\le\mathcal B_I^2,\qquad
 E_{\rm actual}|E(F\mid Z_I^-)|^2\le\mathcal S_I(F)\mathcal B_I.
 \tag{QAB6}
\]
QNB proves this for the actual common OU evolution of the quotient and its changing balanced-mixture reference, using the mixture curvature constant 1-r0. It preserves the real denominator and signed target, including repeated physical sites. It is not an application of stationary reverse hypercontractivity to an unrelated measure.

The exact orthogonal product expansion under the stronger reference is
\[
 \mathcal B_I=\sum_{S\subset I}e_S G_S^4,\quad
 \mathcal S_I(d)=\sum_{S\subset I}e_S
      {(E[X\sigma_S])^4\over V^2},\quad
 \mathcal S_I(m-1)=\sum_{S\subset I}e_S
      {G_S^2\operatorname{Cov}(X^2,\sigma_S)^2\over V^2}.
 \tag{QAB7}
\]
Here sigma_S is the product over copied positions, \(G_S=E\sigma_S\), and \(e_S=\prod_{i\in S}e_i\). These are all subset sizes. The formulas are QNB14--15 and the original PAI/QPI source identities, not a new covariance approximation. Parity removes even subsets from the d sum and odd subsets from the other sums; centered source terms at the empty subset vanish.

## 3. The original moment envelope, with its full factorial

For nonnegative copied weights e_i, put
\[
 H_{2k}=\sum_{i_1,\ldots,i_{2k}\in I}
     e_{i_1}\cdots e_{i_{2k}}G_{i_1\cdots i_{2k}}^2,\qquad H_0=1.
\]
The ordinary repeated-label first-root inequality yields
\[
 0\le G_{i_1\cdots i_{2k}}
   \le\sum_{\pi\ {\rm pairing}}\prod_{\{a,b\}\in\pi}G_{i_ai_b}.
\]
There are (2k-1)!! pairings. Cauchy--Schwarz over them and then the unrestricted ordered label sum give
\[
 \boxed{\ H_{2k}\le[(2k-1)!!]^2 J^k.\ }
 \tag{QAB8}
\]
For each fixed pairing its label sum is exactly J^k; source normalization does not enter it. This is the already established DL7/DL5 product-Gaussian moment envelope at the actual quadratic cost J, rederived here to retain the summation factors. It is not a new Gaussian physical law.

Set \(c_k=\binom{2k}{k}/4^k\). Then
\[
 {[(2k-1)!!]^2\over(2k)!}=c_k,\qquad
 \sum_{k\ge0}c_kz^k=(1-z)^{-1/2},\quad 0\le z<1 .
 \tag{QAB9}
\]
The factorial (2k)! comes from an unordered subset sum bounded by its unrestricted ordered-position sum. Keeping it is essential; the existing fixed-degree constants alone are not summed.

## 4. Three convergent all-degree positive sums

Since \(0\le G_S\le1\) for even S, \(G_S^4\le G_S^2\). Thus QAB7--9 imply
\[
 \mathcal B_I\le\sum_{k\ge0}{H_{2k}\over(2k)!}
                    \le(1-J)^{-1/2}.
 \tag{QAB10}
\]
Extending a finite nonnegative sum to the infinite series is legitimate when J<1. This is a bound on the density's positive L2 moment, not a lower pointwise bound on D.

For a list S of odd length n=2k+1, the actual first-root source estimate DL9 gives
\[
 E[X\sigma_S]/\sqrt V
       \le\sum_{a=1}^n\sqrt{s_{i_a}}G_{S\setminus a}.
\]
Raise to the fourth power, use \((\sum_{a=1}^nz_a)^4\le n^3\sum_a z_a^4\), and then \(G^4\le G^2\). After dividing the unrestricted ordered sum by n!, the n choices of the marked position give
\[
 \sum_{|S|=2k+1}e_S{(E[X\sigma_S])^4\over V^2}
 \le {n^4\over n!} A H_{2k}
 \le A(2k+1)^3c_kJ^k.
 \tag{QAB11}
\]
All terms are nonnegative. Allowing equal copied labels only enlarges the bound; equal physical labels in different copies were present from the beginning.

For an even list S of length n=2k>=2, the exact centered two-source inequality DL8 gives
\[
 0\le\operatorname{Cov}(X^2,\sigma_S)/V
 \le2\sum_{a<b}\sqrt{s_{i_a}s_{i_b}}G_{S\setminus\{a,b\}} .
\]
There are L=n(n-1)/2 formal position pairs. Cauchy--Schwarz gives the squared upper \(4L\sum_{a<b}s_{i_a}s_{i_b}G_{\rm rest}^2\). Dropping the other replica factor \(G_S^2\le1\), summing and retaining n! yields
\[
 \sum_{|S|=2k}e_S{G_S^2\operatorname{Cov}(X^2,\sigma_S)^2\over V^2}
 \le {4L^2\over n!}T^2H_{2k-2}
 \le T^2(2k)(2k-1)c_{k-1}J^{k-1}.
 \tag{QAB12}
\]
The two marked weights sum to T^2, not A. This weakening is precisely what is used and will be paid by the original spatial source estimate.

Differentiating QAB9 inside its convergent disk, or applying \(2z\partial_z+1\), gives
\[
 \sum_{k\ge0}(2k+1)^3c_kz^k
 ={1+10z+4z^2\over(1-z)^{7/2}},\qquad
 \sum_{k\ge1}(2k)(2k-1)c_{k-1}z^{k-1}
 ={2+z\over(1-z)^{5/2}} .
 \tag{QAB13}
\]
QAB10--13 bound both stronger all-degree source sums. Multiplication by QAB10 in the real-denominator bridge QAB6 proves QAB5. The exponent four in the odd denominator and exponent three in the even denominator include this final density factor.

## 5. Countable copied records, genuine free state and full source

For a countable record define J,A,T by their full nonnegative sums, and suppose J<1, A,T<infinity. Every finite copied restriction has smaller costs, so QAB10--13 give uniform finite positive L2 sums. QNB's complete-record passage is therefore paid here, not merely assumed: the density and signed density martingales are L2 bounded, and actual conditional projections converge to the full quotient projection. QAB5 and the inverse estimate
\[
 E_{\mu_-}D_-^{-2}\le(1-J)^{-1}
 \tag{QAB14}
\]
hold for the complete record. Atoms of zero weak precision can simply be forgotten. No infinite covariance inverse or infinite Euclidean observation vector is introduced.

DL7--9, their centered source identities, and the three nonnegative costs can first be used in genuine finite free boxes with a fixed finite source and copied window. Pass to the actual critical free spin state at that fixed window, then restore the fixed summable source. Correlation/source moments converge, the variance remains positive, and the source bounds remain valid with the original variance. Equivalently one can apply the finite-label inequalities directly in the actual infinite free state. The finite posterior convergence is the QNB Gaussian-tail domination argument. Complete the copied record only after these fixed-R operations. Later bounds in R use the existing same-SQ constants; there is no exchange of a hard-record limit and the scale limit.

## 6. Actual natural planes pay the stronger J condition

Now retain the original full Gaussian \(w_R(x)=e^{-|x|^2/(2R^2)}\), original V_R,lambda_R and the existing same SQ. For any finite copied list of parallel planes, including coincident ones at arbitrary heights, let the stronger natural doses be beta_j and
\[
 r_{j,u}^+={\beta_j\zeta_R(u)\over\Lambda_R},
 \quad \zeta_R(u)=e^{-|u|^2/(2R^2)},\quad
 S_2^+=\sum_j\beta_j^2 .
\]
The completely read PAI/QPI interfaces supply, on this same SQ,
\[
 \Lambda_R\asymp\lambda_R/R,\quad
 \lambda_R\ge cR^{3/2},\quad
 s_x\le C\lambda_R/R^3,\quad
 A\le C S_2^+/R^2 .
 \tag{QAB15}
\]
They also retain the all-space covariance envelope in QPI's proof of QPI12. Taking its square root gives, uniformly in the two normal heights,
\[
 G((h,u-v))^2\le
 C\lambda_R^2\{R^{-3}(1+|u-v|_\infty)^{-3}+R^{-6}\}.
 \tag{QAB16}
\]
This is a credited same-SQ estimate, not a newly assumed critical power law. Its transverse power three is summable in dimension two. The full Gaussian sums obey
\[
 \sum_{u,v}\zeta_R(u)^2\zeta_R(v)^2(1+|u-v|_\infty)^{-3}\le CR^2,
 \qquad \left(\sum_u\zeta_R(u)^2\right)^2\le CR^4 .
\]
Since \(e_{j,u}\le\beta_j^2\zeta_R(u)^2/\Lambda_R^2\), they yield
\[
 \boxed{\quad
 J\le C(S_2^+)^2\,{R^3\over\lambda_R^2}\le C_J(S_2^+)^2,\qquad
 T\le C S_2^+\,{R\over\lambda_R}\le C_T S_2^+/\sqrt R .
 \quad}
 \tag{QAB17}
\]
There is no plane-count factor hidden in these constants: normal separation was discarded before the transverse sum, and the two copy indices sum exactly to (S_2^+)^2. The bound includes the whole planes and all repeated copies, not a compact transverse replacement.

Choose a constant b_*>0 sufficiently small that C_J b_*^2<=1/2. Whenever S_2^+<=b_* and max_j beta_j/Lambda_R<=1/2, choose weak doses alpha_j=beta_j/36. Applying QNB with r0=1/2 gives the complete original quotient estimates
\[
 \boxed{\quad
 E|E(d_R\mid Z^-_{\rm all})|^2\le C S_2^+/R^2,\qquad
 \operatorname{Var}E(m_R\mid Z^-_{\rm all})
       \le C(S_2^+)^2/R .
 \quad}
 \tag{QAB18}
\]
The source normalization and the plane normalization are identical in the two experiments. Only physical doses change by the fixed factor 36.

In particular, for every finite M_R>=1 take alpha_j=a/sqrt(M_R) for all copies, where a>0 is a sufficiently small constant. Then S_2^+=36^2a^2 is constant, max r^+<=36a/Lambda_R is eventually small, and QAB18 tends to zero uniformly in every list of heights. This statement allows M_R to change with R. Independent random location metadata may be retained: the same inequalities hold conditionally on every list and hence after averaging.

## 7. Actual source information and the remaining distinction

Let m_-=E(m|Z^-), d_-=E(d|Z^-). The original pointwise |d|<=m follows by conditional replica symmetry and 2|XX'|<=X^2+(X')^2; hence |d_-|<=m_- and E m_-=1. Under the actual mean-one common-source output weighting m_-, the hidden-sign squared posterior is
\[
 \Theta_- = E_{\rm actual}(d_-^2/m_-),
\]
with zero contribution when m_-=0. Splitting at m_-=1/2 gives
\[
 \Theta_-\le2E d_-^2+2E(m_--1)^2.
 \tag{QAB19}
\]
Indeed on the small-m set the integrand is at most m_-<=1/2 and that set has probability at most 4E(m_--1)^2. Thus QAB18 also forces this correctly weighted complete quotient information to zero. It is not a computation under a product allocation prior.

When M_R grows, the above weak physical doses have total M_R alpha_R=a sqrt(M_R), although their squared-dose sum is constant. This is compatible with paying the existing RLS raw-spin estimator noise term of order 1/(M_R alpha_R), and with further degrading an existing fixed-dose NDT experiment by data processing. These are scope comparisons, not additional proofs of those theorems. No inference that raw-spin recovery survives the coordinatewise quotient is made. The new result instead supplies the complete-quotient upper bound at this different, explicit physical dose schedule.

The general fixed-positive-dose schedule with S_2 growing is not covered by J<1; an A exp(C B_e) budget there remains open. This theorem also does not bound the complete hard allocation record, prove a constant native-information lower bound, or decide the original non-Gaussian conformal-limit problem.

## 8. Attribution and independent-review status

The first-root source inequalities and product-Gaussian moment envelope are existing DL7--10/DL5; DL and its complete review were freshly read in full before writing this successor. PAI/QPI supply the actual quotient, exact source coefficients and same-SQ spatial inputs. QNB supplies the actual-denominator bridge. The new step is the summation of all positive squared coefficients using G^4<=G^2 while retaining the subset factorial, followed by the original natural-plane small squared-dose budget and the full posterior conclusions.

The author previously reviewed PAI/QPI/NDT/RLS and authored QNB. Those roles do not supply a new independent review of any ancestor or this manuscript. Root has received the candidate and author progress only. No numerical checker, graph enumeration, filesystem operation, peer mutation or branch/ref update is used. Only the new main and source-and-freeze orphan objects are created.
