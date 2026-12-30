# Complete erasure gain at arbitrarily small strengths

2026-10-08 UTC, Ising 3.3.4, batch 14. Author: erasure14. **New author proof; complete non-author review pending.** This manuscript keeps the existing SQ radii, the original positive full Gaussian magnetic source, the critical free nearest-neighbor spin law, and the complete original rational erasure mask. It proves a direct small-strength upper bound for the complete posterior improvement above the entire mask-adaptive linear space. Combining that bound with the already adopted Gaussian theorem covers every positive small strength. No positive Binder amplitude, erasure lower bound, or solution of the full conformal-limit problem is asserted.

The direct proof uses finite pin likelihoods, a positive graph expansion on the existing good masks, and ordinary Wick moment domination. It does not transfer a Gaussian comparison error into the arbitrarily small-strength range. The Gaussian variables in §5 are only auxiliary finite-dimensional moment majorants; the observation experiment in §§2–7 remains erasure throughout.

## 1. Objects, retained inputs, and statements

Use the original infinite critical free zero-field state and the same SB/SQ integer radii. Write
\[
w_i=e^{-|i|_2^2/(2R^2)},\quad W=\sum_iw_i,\quad X=\sum_iw_i\sigma_i,
\quad F_i=E[X\sigma_i],\quad \lambda=F_0,\quad V=EX^2,
\quad \delta=-\kappa_4(X)/(2V^2),\quad L=1+\log R.
\tag{EC1}
\]
Independently select the original mask
\[
\pi_i=\frac{\alpha w_i/\lambda}{1+\alpha w_i/\lambda},\qquad
B=\{i:\xi_i=1\},\qquad \xi_i\sim\operatorname{Bernoulli}(\pi_i).
\tag{EC2}
\]
All mask flags are known. At each fixed scale and strength the full mask is finite almost surely because \(\sum\pi_i\le\alpha W/\lambda<\infty\). For a realized mask let \(P_{1,B}\) be the actual spin-\(L^2\) projection on all its linear coordinates. Put
\[
\Delta_B=\|E[X\mid\sigma_B]\|_2^2-\|P_{1,B}X\|_2^2,
\quad \Delta_E=E_B\Delta_B=P_E-Q_{1,E},
\quad A_E=\Delta_E/(\alpha^3V).
\tag{EC3}
\]
The coefficients in \(P_{1,B}\) may depend on the whole mask. Even and constant sectors have zero projection for this odd target. In particular \(0\le\Delta_B\le V\).

The retained spatial and source inputs are [SB6–SB19](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/square-root-scale-binder-cubic.md):
\[
W\asymp R^3,\quad cR^{3/2}\le\lambda\le CR^2,
\quad F_i\le\lambda,\quad V\asymp W\lambda,
\quad \sum_i\pi_iG_{ij}\le\alpha,
\quad \sum_i\pi_iF_i^2\le\alpha V.
\tag{EC4}
\]
For \(U=-\kappa_4\ge0\), including every repeated label, set \(U_X(i,j,k)=\sum_xw_xU(x,i,j,k)\). The source and covariance-square budgets are
\[
\begin{split}
\sum_{i,j,k}w_iw_jw_kU_X(i,j,k)^2&\le CW\lambda^4\delta^{2/3},\\
\sum_{\ell,i,j,k}w_\ell w_iw_jw_kU(\ell,i,j,k)^2&\le C\lambda^4,\\
\sup_i\sum_jw_jG_{ij}^2&\le CR,\\
\sum_{i,j}\pi_i\pi_jG_{ij}^2&\le C\alpha^2L.
\end{split}
\tag{EC5}
\]
The last estimate follows from the same SQ kernel and includes its diagonal. The first three are SB16, SB17, and SB11. No different planar record sequence is intersected with the SQ sequence.

**Direct complete-erasure theorem.** For each fixed finite \(M\), there are constants \(C_M,\alpha_*,R_M>0\) such that
\[
\boxed{\quad
A_E(R,\alpha)\le C_M\{\delta_R^{2/3}+R^{-1}+\alpha^2L_R^2\},
\quad 0<\alpha\le\alpha_*,\quad \alpha^2W_R/\lambda_R\le M,
\quad R\ge R_M\text{ on the same SQ list}.
\quad}
\tag{EC6}
\]
These are sufficient conditions, not claims of sharpness. In particular one fixed constant works for the entire interval \(0<\alpha\le R^{-3/4}\) once R is sufficiently large, and there
\[
\boxed{\quad A_E(R,\alpha)\le C(\delta_R^{2/3}+R^{-1}).\quad}
\tag{EC7}
\]

**Uniform consequence using the previously adopted Gaussian result.** Let \(\alpha_0>0\) be the fixed common upper strength in [US](uniform-strength-binder-characterization.md), and set \(q=2/3\). For every fixed integer \(m\ge2\),
\[
\boxed{\quad
\sup_{0<\alpha\le\alpha_0}A_E(R,\alpha)
\le C_m\delta_R^{1/(m+1)}+Cq^m+C R^{-1/4}\sqrt{1+\log R}.
\quad}
\tag{EC8}
\]
Consequently, on any Binder-vanishing subsequence of these same SQ radii,
\[
\delta_R\longrightarrow0
\quad\Longrightarrow\quad
\sup_{0<\alpha\le\alpha_0}A_E(R,\alpha)\longrightarrow0.
\tag{EC9}
\]
This includes every prescribed positive small-strength schedule, with no condition on its decay or oscillation. The reverse implication, or a strength-uniform erasure lower bound, is not claimed. EC6–EC7 use no higher Ursell sign. EC8–EC9 additionally inherit US/MP's fixed-order inputs; their dependency list is not replaced by that of the direct theorem.

## 2. A pin-likelihood lower bound on every finite mask

First work in a finite zero-field pair-ferromagnet with degree at most D and couplings at most \(J_*\). Let G be its zero-field covariance, or a larger nonnegative kernel which bounds all the normalized one-site pin influences. The [Ding–Song–Sun Theorem 1.1](https://arxiv.org/html/2107.09243v3), applied with only the newly pinned site perturbed, gives
\[
\frac12\bigl|E[\sigma_i\mid\sigma_j=+,\text{other pins}]
-E[\sigma_i\mid\sigma_j=-,\text{other pins}]\bigr|\le G_{ij}.
\tag{EC10}
\]
This is the normalized half-jump statement already reconstructed in [EG4](https://github.com/TheorySwampland/ising-model/blob/6e7c48b5a02105e248f7ca77c085e90682216006/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/complete-posterior-energy-comparison.md). Arbitrary signs of the other pins are allowed.

For distinct observed sites, order B and let \(m_i\) be the conditional mean of the next spin given all previous pin values. FKG and spin flip bound its absolute value by the mean under all previous plus pins. Adding those plus pins successively increases that mean by at most \(G_{ij}\) per pin: the binary regression increment is \(a(1-m_j)\), with \(0\le a\le G_{ij}\) and \(m_j\ge0\) in the plus background. Thus
\[
|m_i|\le\sum_{j\text{ previous}}G_{ij}.
\]
Independently, finite energy gives \(|m_i|\le t_*:=\tanh(DJ_*)<1\), because i itself has no field or pin and its local conditional field is bounded by \(DJ_*\). With
\(c_*=-\log(1-t_*)/t_*\), interpreted as 1 if \(t_*=0\), one has
\(-\log(1-u)\le c_*u\) for \(0\le u\le t_*\).

Let \(u_B\) denote uniform independent signs on B and define the exact marginal density
\[
\ell_B(\varepsilon)=\frac{d\mu_B}{du_B}(\varepsilon)
=\prod_{i\in B}(1+\varepsilon_i m_i),\qquad
\tau_B=\sum_{\{i,j\}\subset B}G_{ij}.
\]
The preceding bounds prove the pointwise inequality
\[
\boxed{\qquad \ell_B(\varepsilon)\ge e^{-c_*\tau_B}
\quad\text{for every sign configuration and every finite B}.\qquad}
\tag{EC11}
\]
This is not a bound by \(e^{-c|B|}\). The distinction allows averaging over masks whose expected number of revealed spins grows with R.

## 3. A weighted factorial-moment lemma for the original mask

This paragraph is a finite combinatorial lemma. Suppose \(G_{ij}=G_{ji}\in[0,1]\), \(G_{ii}=1\), and independent bits have probabilities \(\pi_i\) satisfying \(\sup_i\sum_j\pi_jG_{ij}\le\alpha\). Fix \(0<q_0<1\), \(c>0\), and define
\[
\mathsf G=\left\{\max_{i\in B}\sum_{j\in B\setminus\{i\}}G_{ij}\le q_0\right\},
\qquad B_2=\sum_{i<j}\pi_i\pi_jG_{ij}.
\tag{EC12}
\]
The empty mask is good. There are constants \(a_c,C_c,K_c>0\), depending only on c and \(q_0\), such that, for \(\alpha\le a_c\),
\[
E[1_{\mathsf G}e^{c\tau_B}]\le e^{C_cB_2},
\qquad
\boxed{\quad
E[1_{\mathsf G}e^{c\tau_B}1_{T\subset B}]
\le e^{C_cB_2}K_c^{|T|}\prod_{i\in T}\pi_i
\quad}
\tag{EC13}
\]
for every finite forced set T. No probability law conditioned on \(\mathsf G\) is introduced.

Here is a direct proof. Put \(f_{ij}=e^{cG_{ij}}-1\le k_cG_{ij}\), where \(k_c=ce^c\). Expand
\(e^{c\tau_B}=\prod_{i<j\in B}(1+f_{ij})\) into nonnegative simple-graph terms. For a connected graph support S of size k, every such support inside a good B has \(\tau_S\le q_0k/2\). Summing connected graphs and choosing a spanning tree, allowing overcounting, gives
\[
\begin{split}
1_{\mathsf G(S)}\sum_{H\text{ connected on }S}\prod_{e\in H}f_e
&\le1_{\mathsf G(S)}\sum_{T'\text{ tree on }S}
       \prod_{e\in T'}f_e\prod_{e\notin T'}(1+f_e)\\
&\le e^{cq_0k/2}k_c^{k-1}
        \sum_{T'\text{ tree on }S}\prod_{e\in T'}G_e.
\end{split}
\tag{EC14}
\]
After expectation, disjoint connected supports carry exactly their independent inclusion probabilities. Dropping the disjointness restriction bounds the sum of all collections by the exponential of the sum of single connected supports. For each labeled k-vertex tree, keep one edge to the end and integrate all other leaves. The row budget pays \(\alpha\) for each of the k−2 removed leaves. Its last, distinct edge pays \(2B_2\). Cayley's tree count therefore yields
\[
\sum_{|S|=k}\pi_S\sum_{T'\text{ tree on }S}\prod_{e\in T'}G_e
\le \frac{2k^{k-2}}{k!}\,B_2\alpha^{k-2}.
\tag{EC15}
\]
The non-root label distinctness is relaxed only as an upper bound. The series over \(k\ge2\) in EC14–EC15 converges for a fixed sufficiently small \(\alpha\), since \(k^{k-2}/k!\le e^k\). This proves the first part of EC13, with no growing-degree constants left implicit.

Condition now on \(T\subset B\), and write \(B'=B\setminus T\). On \(\mathsf G(B)\),
\[
\tau_B-\tau_{B'}\le\sum_{i\in T}\sum_{j\in B\setminus\{i\}}G_{ij}
\le q_0|T|,
\qquad \mathsf G(B')\text{ holds}.
\]
The remaining bits retain their original independent law. Apply the first part of EC13 to \(B'\), whose row budget and \(B_2\) can only decrease. This proves the second part with \(K_c=e^{cq_0}\), after any harmless enlargement.

Consequently, for every polynomial in the bits with nonnegative coefficients, its expectation against \(1_{\mathsf G}e^{c\tau_B}\) is at most \(Z:=e^{C_cB_2}\) times its expectation for independent bits with probabilities \(p_i=K_c\pi_i\), whenever \(p_i\le1\). First reduce repeated bits by \(\xi_i^2=\xi_i\); this reduction is essential. The statement also holds for nonnegative series by monotone convergence. In the application \(\alpha\) is eventually small enough that all \(p_i\le1\),
\[
B_2\le\frac{\alpha^2}{2\lambda^2}V\le C\alpha^2W/\lambda,
\tag{EC16}
\]
so the factor Z is bounded by a constant depending only on M in EC6.

## 4. Complete linear subtraction and the cubic coefficient

Use the original good event EC12 with precisely SB's constants
\[
\eta=\tfrac12\operatorname{sech}^2(6\beta_c),\qquad
q_0=1-\eta/2<1.
\tag{EC17}
\]
On a good mask set
\[
b_B=G_B^{-1}F_B,\quad Y_B=X-\sum_{i\in B}b_i\sigma_i,
\quad r_B(\varepsilon)=E\left[Y_B\prod_{i\in B}(1+\varepsilon_i\sigma_i)\right].
\]
Since \(G_B=I+C_B\) and the nonnegative off-diagonal matrix \(C_B\) has row norm at most \(q_0\), the Neumann series gives
\[
|b_i|\le b_*:=\lambda/(1-q_0).
\tag{EC18}
\]
It does not assert that the inverse matrix or its regression coefficients are entrywise positive. The exact density identity and the complete linear normal equations give
\[
\Delta_B=E_{u_B}\frac{r_B^2}{\ell_B},\qquad
r_B=\sum_{\substack{S\subset B\text{ odd}}}r_{B,S}\varepsilon_S,
\quad r_{B,S}=E[Y_B\sigma_S],\quad r_{B,\{i\}}=0.
\tag{EC19}
\]
Indeed \(r_B=\ell_B(E[X\mid\sigma_B=\varepsilon]-b_B\cdot\varepsilon)\). Repeated spin powers are reduced before this Walsh expansion. Parseval and EC11 show
\[
1_{\mathsf G}\Delta_B
\le 1_{\mathsf G}e^{c_*\tau_B}
\sum_{\substack{S\subset B\text{ odd},\ |S|\ge3}}r_{B,S}^2.
\tag{EC20}
\]
Thus there is no surviving one-spin coefficient or deterministic-Gaussian benchmark mismatch.

For a distinct triple S, exact orthogonality cancels all Wick pair terms:
\[
r_{B,S}=-U_X(S)+\sum_{\ell\in B}b_\ell U(\ell,S).
\tag{EC21}
\]
Split the sum into \(\ell\notin S\) and \(\ell\in S\), use EC18 and a three-term square bound, and apply EC13 to the resulting nonnegative mask polynomial. With \(p_i=K\pi_i\), the outside sum pays
\[
p_S\left[\left(\sum_{\ell\notin S}p_\ell U(\ell,S)\right)^2
               +\sum_{\ell\notin S}p_\ell U(\ell,S)^2\right].
\tag{EC22}
\]
The second summand is a repeated outside sampling index and has one \(p_\ell\), not \(p_\ell^2\). The mean is at most \((K\alpha/\lambda)U_X(S)\). For \(\ell\in S\), the exact repeated-label formula is \(U(i,i,j,k)=2G_{ij}G_{ik}\); its three feature flags are not supplemented by a fourth flag. The source budgets EC5 give
\[
E_B\left[1_{\mathsf G}e^{c_*\tau_B}
          \sum_{|S|=3}r_{B,S}^2\right]
\le C_M\alpha^3V\left\{(1+\alpha^2)\delta^{2/3}
                  +\alpha\frac\lambda W+\left(\frac R\lambda\right)^2\right\}.
\tag{EC23}
\]
For clarity, before division the genuinely repeated outside index costs
\(C_M\lambda^2(K\alpha/\lambda)^4\sum w_\ell w_iw_jw_kU(\ell,i,j,k)^2
\le C_M\alpha^4\lambda^2\), and the inside-index contribution is at most \(C_M\alpha^3WR^2/\lambda\). This reproduces the SB collision algebra under the new weighted factorial estimate. No Schur lower bound or prescribed cubic optimizer is needed for EC23.

## 5. Summing all fifth-and-higher raw moment coefficients

All the tail estimates in this section are for actual full moments, not higher cumulants. Write
\[
M(S)=E\sigma_S\ge0\quad(|S|\text{ even}),\qquad
H(S)=E[X\sigma_S]\ge0\quad(|S|\text{ odd}).
\]
For odd \(|S|\ge5\), EC18 gives
\[
|r_{B,S}|\le H(S)+b_*\sum_{\ell\in B\setminus S}M(S\cup\{\ell\})
                      +b_*\sum_{\ell\in S}M(S\setminus\{\ell\}).
\tag{EC24}
\]
Apply EC13 after squaring and reducing repeated bits. The outside mean is bounded by \((K\alpha/\lambda)H(S)\). Its diagonal term has exactly one extra distinct selected site. The inside sum is bounded by \(|S|\sum_{\ell\in S}M(S\setminus\{\ell\})^2\). Summing all odd sizes at once therefore gives
\[
\begin{split}
\mathcal T_{\ge5}:={}&E_B\left[1_{\mathsf G}e^{c_*\tau_B}
                  \sum_{\substack{S\subset B\text{ odd},\ |S|\ge5}}r_{B,S}^2\right]\\
\le{}&C_M\left\{(1+\alpha^2)\sum_{\substack{S\text{ odd}\ |S|\ge5}}p_SH(S)^2
 +\lambda^2\sum_{\substack{T\text{ even}\ |T|\ge6}}|T|p_TM(T)^2\right.\\
&\hspace{30mm}\left.
 +\lambda^2\left(\sum_ip_i\right)
     \sum_{\substack{T\text{ even}\ |T|\ge4}}(|T|+1)p_TM(T)^2\right\}.
\end{split}
\tag{EC25}
\]
The factor \(|T|\) in the middle sum counts which selected site is the repeated outside index. It is not a second inclusion probability. In the last sum the removed site lies outside T, and extending its probability sum to all sites is an upper bound.

We now bound these three nonnegative series, uniformly in the observation window. Let \((g_X,(g_i))\) be a centered Gaussian vector with the actual covariance of \((X,(\sigma_i))\), and take an independent copy with primes. Put
\[
A=\sqrt P G\sqrt P,\qquad v=\sqrt P F,\qquad
\kappa=\|A\|,\qquad T_2=\operatorname{Tr}A^2,
\qquad P=\operatorname{diag}(p_i).
\]
Ordinary Ising Wick domination, including repeated labels and the positive source, bounds every spin moment in EC25 by its Gaussian counterpart. Gaussian integration gives, for \(|t|\kappa<1\),
\[
\begin{split}
D(t)&:=E\exp\!\left(t\sum_ip_ig_ig_i'\right)
      =\det(I-t^2A^2)^{-1/2},\\
N(t)&:=E\left[g_Xg_X'\exp\!\left(t\sum_ip_ig_ig_i'\right)\right]
      =D(t)\,t\,v^T(I-t^2A^2)^{-1}v.
\end{split}
\tag{EC26}
\]
The coefficients are nonnegative. Expanding the exponential shows that its degree k coefficient is the sum over all ordered k-tuples divided by \(k!\). Restricting to distinct tuples yields exactly the unordered-set terms in EC25; adding repeated tuples only increases the bound. No assertion is made that repeated tuples were independent mask selections.

Here are explicit all-order bounds. Fix \(t=2\). When \(\kappa\le1/4\) and \(T_2\le1\),
\[
\log D(t)=\frac12\sum_{j\ge1}\frac{t^{2j}}j\operatorname{Tr}A^{2j},
\qquad \operatorname{Tr}A^{2j}\le\kappa^{2j-2}T_2.
\]
Expanding this positive exponential, and the positive resolvent in N, shows that the sums of coefficients with the indicated degrees, including one factor of the degree, are bounded by
\[
\begin{split}
\sum_{k\ge4}(k+1)[t^k]D(t)&\le C(T_2+\kappa^2)^2,\\
\sum_{k\ge6}k[t^k]D(t)&\le C(T_2+\kappa^2)^3,\\
\sum_{k\ge5}[t^k]N(t)&\le C|v|^2(T_2+\kappa^2)^2.
\end{split}
\tag{EC27}
\]
In EC27, \([t^k]\) denotes the coefficient, not evaluation at the preceding value \(t=2\). One proof keeps the first one or two homogeneous orders in \(t^2\) and bounds their remainder at 2. For example, writing \(a_j=\operatorname{Tr}A^{2j}/(2j)\), the degree-at-least-six remainder of \(\exp\sum a_jt^{2j}\) is bounded by a constant times \(T_2^3+T_2^2\kappa^2+T_2\kappa^4\); the degree weight is paid by \(k\le2^k\). The N remainder additionally contains \(v^TA^{2j}v\le\kappa^{2j}|v|^2\), so its degree-at-least-five part is bounded by \(C|v|^2(T_2^2+T_2\kappa^2+\kappa^4)\). This proves the displayed bounds without choosing a degree cutoff or assuming constants uniform in an unproved fixed-order theorem.

The actual spatial budgets give
\[
\kappa\le K\alpha,\qquad T_2\le C\alpha^2L,
\qquad |v|^2\le K\alpha V,\qquad \sum_ip_i\le K\alpha W/\lambda.
\tag{EC28}
\]
Under the EC6 condition, \(\alpha^2\le M\lambda/W\le C_M/R\). Hence the hypotheses for EC27 hold on one fixed sufficiently large scale tail, uniformly in the entire allowed strength interval. Substitution into EC25 gives
\[
\mathcal T_{\ge5}
\le C_M\{\alpha^5VL^2+\lambda^2\alpha^6L^3\}.
\tag{EC29}
\]
The last term divided by \(\alpha^3V\) is \(O(\alpha^3(\lambda/W)L^3)\). Since \(\lambda/W\le C/R\), it is at most \(C_M\alpha^2L^2\) on the same fixed tail. Thus the complete fifth-and-higher tail in EC20 costs at most \(C_M\alpha^2L^2\) after the required normalization. It is a complete infinite series estimate, not a fixed quintic approximation.

## 6. Bad masks and the direct conclusion

The existing factorial bad-row proof SB28–SB32 applies to the unchanged probabilities and EC17 good event:
\[
P(\mathsf G^c)\le C\alpha^3
\left\{\frac{W\ell_R^6}{\lambda^3}
        +\frac{W\ell_R^2}{\lambda}e^{-c\ell_R}\right\}
\le C\alpha^3R^{-1},\qquad \ell_R=\lceil R^{1/12}\rceil.
\tag{EC30}
\]
The mechanism retains three distinct mask flags: a selected root with two near neighbors, or a selected root and the quadratic factorial remainder of the far row. Distinct correlations are at most \(1-\eta\); a lone near neighbor cannot exceed the good-row threshold. This is why an order-\(\alpha^2\) bad-mask cost is unnecessary. Its scale threshold does not depend on how small \(\alpha\) is.

Use the full posterior bound \(\Delta_B\le V\) on bad masks, without any regression coefficient bound there. EC20, EC23, EC29 and EC30 give
\[
\frac{\Delta_E}{\alpha^3V}
\le C_M\left\{(1+\alpha^2)\delta^{2/3}
  +\alpha\frac\lambda W+\left(\frac R\lambda\right)^2
  +R^{-1}+\alpha^2L^2\right\}.
\tag{EC31}
\]
The SQ estimates reduce this to EC6. If \(0<\alpha\le R^{-3/4}\), then \(\alpha^2W/\lambda\le C\), \(\alpha^2L^2\le R^{-3/2}L^2\le CR^{-1}\), and every smallness threshold is met for all sufficiently large R. This proves EC7.

## 7. The strength split and the exact limits

For \(\alpha\le R^{-3/4}\), use EC7. For \(R^{-3/4}<\alpha\le\alpha_0\), the adopted complete comparison and the correct benchmark inequality \(Q_{1,E}\ge q_G\) give
\[
A_E\le A_G+C\frac{\sqrt L}{\alpha R}
\le C_m\delta^{1/(m+1)}+Cq^m+C R^{-1/4}\sqrt L.
\tag{EC32}
\]
The first inequality is US8; the second is its Gaussian uniform theorem US2. Since \(0\le\delta\le1\) and \(2/3>1/(m+1)\), the low-strength bound is absorbed into the same right-hand side. This proves EC8. Take the scale limsup at fixed m, including the supremum over strengths, and then send m to infinity. That is the order proving EC9; no degree chosen as a function of R is used.

Here are the underlying finite-to-complete passages. At fixed R and \(\alpha\), start with a finite positive magnetic support and finite observation set inside a free outer box. The pin half-jump and finite energy arguments are finite, as are EC13's graph expansion, EC19's Walsh identity and EC26's auxiliary Gaussian integral. First take the free outer-volume limit with those supports fixed. Every pin atom has a positive limiting probability, and fixed finite Gram matrices remain invertible. These statements pass via finite moments and conditional ratios. Next restore the original summable source using its deterministic \(\ell^1\) tail and contraction of conditional expectations and projections. Only now apply the source-deficit and SQ bounds to the actual infinite-state moments; no domain monotonicity of \(U_4\) is assumed.

Finally increase the observation window, coupled to one full independent mask. Because \(\sum\pi_i<\infty\), its restriction eventually equals the complete finite realized mask almost surely. All posterior and mask-linear projection energies converge and are bounded by V. The good event also eventually agrees. All EC13 bounds were uniform in the window, and nonnegative source/moment series pass by monotone convergence. Thus EC31 applies to the original complete erasure experiment. R and the chosen strength schedule move only after these fixed-scale passages. The auxiliary Gaussian covariance need only be a finite positive semidefinite matrix; a degenerate one is handled by continuity or the same coefficient identities.

## 8. Failed approaches, provenance, and remaining work

The following preliminary routes did not supply the theorem and are retained as failure records.

1. Dividing the old complete-channel energy error by \(\alpha^3V\) leaves \(\sqrt L/(\alpha R)\), which is uninformative at very small strength. This is a failure of that estimate, not evidence that the actual erasure gain stays positive.
2. Bounding the pin likelihood only by \(e^{-c|B|}\) pays for the mean number of selected sites \(\alpha W/\lambda\), which can diverge even inside the useful strength split. EC11 pays only pair correlations, and EC13 keeps connected graph supports of size at least two.
3. An unconditioned estimate of \(E e^{c\tau_B}\) was not established. Rare dense masks make a naive attractive-gas expansion unsafe. EC14 first restricts each connected support to the hereditary good-row event; only then uses its finite per-vertex interaction bound. This restriction is essential to the actual proof.
4. Neither generic erasure hypercontractivity nor a raw-degree-preserving heat-bath semigroup is assumed. Small Bernoulli probabilities can make their naive uniform constants invalid. EC25–EC29 instead sum ordinary moment coefficients directly.
5. Replacing the random complete linear baseline by the deterministic common Gaussian score leaves a potentially quadratic mismatch. EC19 subtracts the exact linear predictor separately on each realized mask, before any expansion or averaging.

The frozen source checkpoint is commit `6e7c48b5a02105e248f7ca77c085e90682216006`, tree `4b5a1f1e4a40e53cc5f52914f865fc4469513685`. SB was read completely, with its original SQ choice, fourth-current inequality, square budgets and factorial three-flag bad-mask mechanism credited. EG1–EG9 and its normalized pin input were read directly; the primary DSS setup and Theorem 1.1 were reopened, not its full original proof. The local ordinary-Wick current recursion is the one already retained in this unit's [gaussian-detection-repair](gaussian-detection-repair.md) and [GB14](gaussian-binder-gain-sandwich.md). The complete MF manuscript and US were read for the external comparison and uniform consequence. A separate source record gives exact identities and all reading ranges, including exploratory reads which are not premises.

The new mathematical mechanism is EC11–EC16 plus the complete mask-linear Walsh numerator and its all-degree ordinary-moment sum. The imported finite current, SQ, DSS, and Gaussian-US results retain their authorship and review provenance. A participant's derivation is not an independent review. The original full problem still requires a scale-uniform positive original four-point amplitude, fixed pure-power normalization, full-real-mesh uniqueness and complete conformal covariance. Existing variance-normalized subsequential field and scalar OS results keep their established scope.
