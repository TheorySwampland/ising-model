# Complete quintic prediction under the original full Gaussian mask

Publication note, Ising 3.3.3 batch 41 (2026-10-08 UTC): adopted after the [complete coordinating proof review](review-appell-quintic-and-degree-response.md), with the [exact source audit](../input/quintic-chain-source-audit.md). Changes are limited to this banner and the explicitly recorded character repair, if any; scratch no-write statements and earlier research status describe the original frozen checkpoint. The frozen derivation and review preceded acquisition of peer FS, which was already public at [79d34fb4](https://github.com/TheorySwampland/ising-model/blob/79d34fb48d5cc310980f6a5494705d1ed741af4a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fifth-residual-six-point-budget.md). The original words "new steps" describe that investigation, not exclusive priority: the six-point cut and fifteen-pattern direct budget were independently obtained and published by FS first at the observed checkpoint. The [FI comparison](peer-fifth-response-and-appell-interface.md) identifies the additional complete cubic-correction closure supplied by AP/QF. The QF reviewer authored AP; AP itself has a separate non-author review.

2026-10-07 UTC. Ising 3.3.3. Scratch author: audit_current_mixing. This is a finite-current and finite-projection proof, followed by the prescribed free-volume/source/window limits. No peer or repository file is edited.

The result extends the complete cubic upper budget FC to the entire degree-at-most-five class, with all coefficients allowed to depend on the complete original mask. In the original critical free three-dimensional nearest-neighbor Ising state, for every deterministic nonnegative summable spin-linear target X, there are constants independent of X, real N and observation strength such that
\[
 0\le \mathcal Q_{\le5,N,\alpha}(X)-\mathcal Q_{\le1,N,\alpha}(X)
 \le C V_X\left[\alpha^3(1+\varepsilon_N)
                       +\frac{\alpha^2N}{\lambda_N}\right],
 \qquad 0<\alpha\le\alpha_0,\quad N\ge N_0,
 \tag{QF1}
\]
where V_X=EX², the original mask is specified below, and epsilon_N tends to zero. In particular, on the same interval as FC,
\[
 \frac{N}{\lambda_N}\le\alpha\le\alpha_0
 \quad\Longrightarrow\quad
 \mathcal Q_{\le5,N,\alpha}(X)-\mathcal Q_{\le1,N,\alpha}(X)
 \le C\alpha^3V_X.
 \tag{QF2}
\]
It includes alpha_N=N^(-1/4). It neither gives order alpha^5 for the complete quintic increment nor controls the full nonlinear posterior or an infinite degree tail. There is no positive-amplitude conclusion.

The new steps are the positive-source contraction of the existing six-label matching inequality, the exact four-edge Bernoulli walk budget including every repetition, and their combination with a bounded Appell synthesis map to retain the complete cubic Schur correction. The Appell/Poincaré lemma was independently reconstructed during this investigation, then the native branch's already frozen AP manuscript was discovered and fully read. That shared mechanism is adopted with AP authorship and rederived for the interface; it is not claimed here as a separately originating theorem.

## 1. Actual law, mask, projections and imported finite inputs

Let G_xy=E sigma_x sigma_y in the zero-field critical free state on Z³. At a real scale N set
\[
 w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
 \lambda=\sum_xw_xG(x),\qquad
 \pi_x=\frac{\alpha w_x/\lambda}{1+\alpha w_x/\lambda}.
 \tag{QF3}
\]
The mask bits xi_x are independent of each other and of the spins, with these exact probabilities. All parameters and good events use the original infinite-state G, including in finite free-box approximations.

For X=sum_x a_x sigma_x, a_x>=0 summable, write F_i=EX sigma_i and V_X=EX². For a deterministic finite B, let P_{<=d,B} be the ordinary L² projection onto all distinct raw spin monomials of degree at most d, including constants. Define Q_{d,B}=||P_{<=d,B}X||² and mathcal Q_{<=d}=E_B Q_{d,B}. Repeated powers are reduced using sigma_i²=1. Spin flip makes only odd degrees relevant to X.

The complete layer increments are
\[
 \Delta_{3,B}=Q_{3,B}-Q_{1,B},\qquad
 \Delta_{5,B}=Q_{5,B}-Q_{3,B}.
 \tag{QF4}
\]
The entire sum lies between zero and V_X on every mask.

Use the already proved highest-degree Schur theorem DS: in any original graph of maximum degree D and coupling bound J_*, the coefficient Schur complement after eliminating every lower degree obeys
\[
 \mathbb S_k\succeq c^k I,\qquad
 c=2^{-(D+1)}e^{-2DJ_*}.
 \tag{QF5}
\]
Thus here c=2^(-7)e^(-12 beta_c). It applies to observed marginals; no sparse effective Hamiltonian on B is assumed.

The current inputs are the labelled pairing recursion and the six-label consequence NK5–NK11. Their finite proof is recalled in Section 2 rather than extrapolating a diagram inequality to arbitrary order. Repeated physical marks remain labelled. The previously established cubic finite response estimate FC11–FC14 is stated at its use and its exact probabilistic parameters are retained.

Set eta=(1/2)sech²(6 beta_c), q0=1-eta/2<1, and define the original event
\[
 \mathsf G=\left\{\max_{i\in B}
       \sum_{j\in B\setminus i}G_{ij}\le q_0\right\}.
 \tag{QF6}
\]
The empty mask is good. FB's unforced factorial estimate is
\[
 P(\mathsf G^c)\le C\alpha^3\varepsilon_N,\qquad
 \varepsilon_N=
 \frac{WL^6}{\lambda^3}+
 \frac{WL^2}{\lambda}e^{-c_1L}
 \le C[N^{-1/2}+N^{11/6}e^{-c_2N^{1/12}}],
 \quad L=\lceil N^{1/12}\rceil .
 \tag{QF7}
\]
It holds on one common real-scale tail, uniformly for every 0<alpha<=alpha0 and every finite observation restriction. This probability will be charged exactly once.

## 2. Finite six-point bound and its positive-source contraction

For an even number of labelled spins write S_A=E product_{i in A}sigma_i. Finite switching gives
\[
 0\le S_{1\cdots n}-G_{12}S_{3\cdots n}
 \le\sum_{j=3}^nG_{1j}S_{\widehat{1j}}.
 \tag{QF8}
\]
For distinct marks, under currents with sources A and empty set, every component containing label 1 contains another source. Switching identifies
\(S_A P^{A,\varnothing}(1\leftrightarrow j)=G_{1j}S_{A\setminus\{1,j\}}\).
The connection indicators have sum at least one and each at most one, proving QF8. A separate leaf of coupling K at every labelled mark, followed by K tending to infinity, proves the same labelled formula for repeated physical sites; the original spin marginal is unchanged because the leaves sum to constants. Zero-coupling or disconnected cases follow by continuity.

For six labels let M range over the 15 perfect matchings and w_M=product_{ij in M}G_ij. The existing NK cancellation gives
\[
 |U_6|\le2\min_e\sum_{M:e\notin M}w_M.
 \tag{QF9}
\]
Here is its algebraic content. For e=12, write D=S_6-G_12 S_3456, A_1=sum_{j=3}^6G_1j S_hat1j, A_2 analogously, and
C=sum_{ij subset{3,4,5,6}}G_ij(S_12kl-G_12G_kl).
QF8 gives 0<=D<=A_1, and each of A_1,A_2,C is between zero and W^not12:=sum_{M:12 notin M}w_M, using the four-point Wick bound. The exact cumulant formula reduces to
\(U_6=D-A_1-A_2-C+2W^{\not12}\).
Thus -W^not12<=U_6<=2W^not12, proving QF9 without a sign premise for U_6.

For arbitrary nonnegative matching weights b_M, not necessarily factorizable, NK11 says
\[
 \left(\min_e\sum_{M:e\notin M}b_M\right)^2
 \le144\sum_{\{M,M'\}:M\cap M'=\varnothing}b_Mb_{M'}.
 \tag{QF10}
\]
For completeness let t=min_e max_{M:e notin M}b_M. Each avoid sum has 12 terms, so its minimum is <=12t. The matchings of weight >=t have no common edge. A pairwise-intersecting family of perfect matchings on six labels has a common edge: two distinct members share exactly one edge, and a third avoiding it cannot meet both remaining two-pair matchings on four vertices. Hence there are two disjoint members of weight >=t. This proves QF10. Their union is a six-cycle; every unoriented labelled six-cycle occurs once. There are 60.

Now take any finite signed spin-linear source Z=sum_x z_x sigma_x, and let
\[
 H_i=E[Z_{\rm abs}\sigma_i],\qquad
 Z_{\rm abs}=\sum_x|z_x|\sigma_x.
\]
For five distinct observation marks S={i_1,...,i_5}, apply QF9 with source label 0 at x and sum the absolute coefficients. For each fixed forbidden label pair e, the sum is still an upper bound. Therefore
\[
 |\kappa_6(Z,\sigma_S)|
 \le2\min_e\sum_{M:e\notin M}b_M,\qquad
 b_M=H_i G_{jk}G_{\ell m}
 \quad\hbox{if }M=\{0i,jk,\ell m\}.
 \tag{QF11}
\]
The min is taken after source summation, in the valid direction. The source may coincide with any observation mark; the labelled current bound already permits that.

Apply QF10 to these new nonnegative weights. Every root-deleted six-cycle is a path through the five observation labels with endpoint weights H. Summing over unordered distinct five-sets, each unoriented path has two orientations. Thus, for C_B=G_B-I,
\[
 \boxed{\quad
 \sum_{\substack{S\subset B\\|S|=5}}
       |\kappa_6(Z,\sigma_S)|^2
 \le288\!\!\sum_{\substack{i_0,\ldots,i_4\in B\\
                          \text{all distinct}}}
 H_{i_0}C_{i_0i_1}C_{i_1i_2}C_{i_2i_3}C_{i_3i_4}H_{i_4}
 \le288\,H_B^{\mathsf T}C_B^4H_B .
 \quad}
 \tag{QF12}
\]
The coefficient is 4·144/2=288. The first sum has no physical observation repetitions. They are added only for the last nonnegative upper bound. This is a scalar source inequality, not an asserted Loewner comparison of an entrywise cumulant bound.

A useful consequence retains distinctness before averaging. For an independent mask with deterministic Pi=diag pi and
\(\kappa=\|\Pi^{1/2}G\Pi^{1/2}\|\), put
\(S_H=\sum_i\pi_iH_i^2\).
QF11–12 and independence give
\[
 \boxed{\quad
 E_B\sum_{|S|=5,\ S\subset B}\kappa_6(Z,\sigma_S)^2
 \le288\,\kappa^4 S_H
 \le288\,\kappa^5\,\operatorname{Var}(Z_{\rm abs}).
 \quad}
 \tag{QF13}
\]
Indeed, after each distinct site's own pi factor has been inserted, enlarge the positive path sum to all ordered vertices. It becomes
\((\sqrt\Pi H)^{\mathsf T}(\sqrt\Pi G\sqrt\Pi)^4(\sqrt\Pi H)\).
The final bound follows from the true covariance inequality
\(HH^{\mathsf T}\preceq\operatorname{Var}(Z_{\rm abs})G\)
by taking the rank-one operator norm. For a deterministic positive X in the original mask, kappa<=alpha gives 288 alpha^5 V_X on every scale. This is not yet its completely orthogonalized fifth response.

## 3. Exact Bernoulli bound for the four-edge walk

Work on a finite deterministic observation set I. Let C be symmetric, nonnegative off the diagonal and zero on the diagonal, with C=G_I-I for a spin covariance G_I. Let F be any deterministic nonnegative vector. Define
\[
 \kappa=\|\sqrt\Pi G_I\sqrt\Pi\|,\quad
 S_F=\sum_i\pi_iF_i^2,\qquad
 \beta_r=\sup_i\sum_{j\ne i}\pi_j C_{ij}^r
 \quad(r=2,3,4).
 \tag{QF14}
\]
Coordinates of zero selection probability can be removed. The nonnegative matrix
L=sqrt(Pi) C sqrt(Pi) has ||L||<=kappa: take absolute values in its quadratic form and dominate by the positive covariance kernel. This is not an entrywise-to-Loewner inference. Schur's test with weight sqrt(pi_i) likewise gives
\[
 \|\sqrt\Pi C^{\circ r}\sqrt\Pi\|\le\beta_r.
 \tag{QF15}
\]

Expand exactly
\(E_B\|C_B^2F_B\|^2=E_B F_B^{\mathsf T}C_B^4F_B\).
The five path positions have no equal neighbors because C_ii=0. There are precisely 15 equality patterns of these positions. In the table, letters denote distinct sites; after choosing a pattern, its independent Bernoulli weight is the product of pi over its distinct letters, once each. Dropping the requirement that different letters actually be different is a subsequent nonnegative upper bound.

| Number of sites | Patterns | Number | Upper bound per pattern |
|---|---|---:|---|
| 5 | abcde | 1 | kappa^4 S_F |
| 4 | abacd, abcad, abcbd, abcda, abcdb, abcdc | 6 | kappa² beta_2 S_F |
| 3 | ababc, abcbc | 2 | kappa beta_3 S_F |
| 3 | abaca, abacb, abcab, abcac, abcba | 5 | beta_2² S_F |
| 2 | ababa | 1 | beta_4 S_F |

Here are full checks of the different contraction types. Put
\(v_i(j)=\sqrt{\pi_j}C_{ij}\), so ||v_i||²<=beta_2. A rooted triangle is v_i^T L v_i<=kappa beta_2; a rooted four-cycle is v_i^T L²v_i<=kappa² beta_2. The six four-site patterns are respectively a single backtrack at an endpoint, a triangle with a remaining edge, an internal backtrack, a rooted four-cycle, and their reversals. A backtrack contributes at most beta_2; the remaining two-edge path has norm at most kappa². A triangle contributes kappa beta_2 and its remaining edge contributes kappa. This proves every four-site entry.

For ababc and its reversal, the path has one tripled edge and one ordinary edge. The two weighted matrix norms are beta_3 and kappa, proving the stated bound. Pattern abaca is two squared edges rooted at the common endpoint and gives beta_2² directly. Pattern abcba is a length-two chain of squared edges with common source endpoint and gives the same bound. The other three-site patterns have a squared edge and a two-edge return through the third site. For endpoints i,j the latter sum satisfies
\[
 \sum_k\pi_k C_{ik}C_{jk}
 \le\sqrt{\sum_k\pi_kC_{ik}^2}
      \sqrt{\sum_k\pi_kC_{jk}^2}\le\beta_2;
\]
the remaining weighted squared-edge matrix has norm <=beta_2. Finally ababa is one fourth-power edge with the same source endpoint, whose row is <=beta_4.

These patterns can also be listed exhaustively by beginning with ab and successively assigning either a previous non-neighboring letter or the next new letter. The above 1+6+2+5+1 list is the whole expansion, not just its all-distinct part. Consequently
\[
 \boxed{\quad
 E_B\|C_B^2F_B\|^2
 \le S_F\,\Psi,\qquad
 \Psi=\kappa^4+6\kappa^2\beta_2+
              5\beta_2^2+2\kappa\beta_3+\beta_4 .
 \quad}
 \tag{QF16}
\]
No replacement of pi_i by pi_i² occurs on a repeated site.

## 4. The full good-mask gap and the credited Appell norm bound

Fix any deterministic B satisfying the original q0 row event. The normalized DSS single-pin inequality in CR5 gives, after arbitrary preceding pins among B,
\[
 c^\nu_{ij}\le G^{\rm finite}_{ij}\le G_{ij}\quad(i\ne j),
 \qquad c^\nu_{ii}=0,
 \tag{QF17}
\]
for the one-site TV influences of the actual observed marginal. Thus both row and column sums are <=q0<1. This is the unchanged full good mask; it is not the CR-deleted set, and q0 is not assumed <=1/2.

The finite rate-one heat-bath gap is at least g0=1-q0. One direct proof couples two such chains with the same update clocks and maximal one-site couplings. If d_j are their disagreement indicators, an update at i has conditional expected new disagreement at most sum_j c_ij d_j. Summing and using the column bound gives exponential contraction of expected Hamming distance at rate 1-q0. The semigroup contracts the Hamming-Lipschitz seminorm at that rate. Every nonconstant eigenfunction of the finite irreducible reversible chain has a nonzero such seminorm, so its eigenvalue is >=1-q0. Spectral decomposition then gives
\[
 \operatorname{Var}_\nu f
 \le g_0^{-1}\sum_i E_\nu\operatorname{Var}_\nu(f\mid\sigma_{-i})
 \le g_0^{-1}\sum_i\|\partial_i f\|_\nu^2.
 \tag{QF18}
\]
This also holds after further pins within B, although only the unpinned good-mask form is needed below. No degree invariance or stronger Jackson theorem is invoked.

Here is the AP5–AP9 mechanism, fully restated to fix its exact discrete convention. With formal commuting variables z,
\[
 Z(z)=E_\nu\prod_{i\in B}(1+z_i\sigma_i),\qquad
 A_S(\sigma)=[z_S]\frac{\prod_{i\in B}(1+z_i\sigma_i)}{Z(z)}.
 \tag{QF19}
\]
Only squarefree coefficients are extracted; inverse-series powers z_i² cannot contribute. These coefficients depend only on the marginal on S, hence in the original infinite law they do not change when extra observed sites are added.

One has A_empty=1, E A_S=0 for nonempty S, and the exact half-difference identity
\[
 \partial_i A_S=1_{\{i\in S\}}A_{S\setminus i}.
 \tag{QF20}
\]
The denominator is a fixed moment polynomial, not differentiated with respect to the spin argument. The numerator difference has a factor z_i; extracting a squarefree coefficient then sets all other z_i powers to zero and gives QF20.

For a_k(t)=sum_{|S|=k}t_S A_S, iterate the same-law Poincaré inequality QF18 and QF20. Every intermediate polynomial before the final derivative is centered. Each k-set is differentiated k times at the first step, then k-1 times, and so on. Starting from constants gives
\[
 \boxed{\quad
 \|a_k(t)\|_\nu^2\le k!g_0^{-k}\sum_{|S|=k}t_S^2.
 \quad}
 \tag{QF21}
\]
In particular the synthesis map for A_5 has squared norm at most
\(a_5=120g_0^{-5}\). Its adjoint consequently obeys, for every u in the same ordinary L² space,
\[
 \sum_{|S|=5}|\langle u,A_S\rangle|^2
 \le a_5\|u\|^2.
 \tag{QF22}
\]
This does not say Appell polynomials are mutually orthogonal or optimal representatives.

For any integrable X in this finite space, differentiating formally in an extra source variable shows
\[
 \langle X,A_S\rangle=\kappa(X,\sigma_i:i\in S).
 \tag{QF23}
\]
Indeed the coefficient in E[X product(1+z_i sigma_i)]/Z(z) is the coefficient of the source-linear part of its logarithmic generating function. Squarefree coefficients agree with those of the exponential generating function. At zero field odd A_S are odd polynomials with leading monomial sigma_S and only lower odd terms.

## 5. First remove the entire linear predictor

On a deterministic good mask write C_B=G_B-I,
\(R_B=(I-C_B)^{-1}\), and b=G_B^{-1}F_B. The complete linear residual is
\[
 Y_1=X-\sum_{i\in B}b_i\sigma_i .
\]
The FC envelope proof gives |b|<=R_BF_B and therefore
\[
 H_B:=E[(X+\sum_{i\in B}|b_i|\sigma_i)\sigma_B]
 \le F_B+G_B|b|\le2R_BF_B .
 \tag{QF24}
\]
This positive source dominates the absolute coefficients of Y_1, even when an original source site is also observed. Apply QF12 to that signed source and enlarge its nonnegative envelope. Since C_B^4 is entrywise nonnegative and commutes with R_B,
\[
 \begin{split}
 \sum_{|S|=5}|\kappa_6(Y_1,\sigma_S)|^2
 &\le288\,H_B^{\mathsf T}C_B^4H_B\\
 &\le1152\|C_B^2R_BF_B\|^2
 \le\frac{1152}{(1-q_0)^2}\|C_B^2F_B\|^2.
 \end{split}
 \tag{QF25}
\]
This has removed every observed linear feature; b is the full mask-dependent optimizer. Its proof does not factor a mask expectation of b or change the spin law.

Averaging QF25 only on good masks and then using QF16 on the unrestricted nonnegative walk yields
\[
 E_B\!\left[1_{\mathsf G}\sum_{|S|=5}
                  |\kappa_6(Y_1,\sigma_S)|^2\right]
 \le\frac{1152}{(1-q_0)^2}S_F\Psi .
 \tag{QF26}
\]

## 6. Then remove every cubic feature: exact fifth Schur step

Let L be the complete observed linear space and Z_3 the span of
\((I-P_L)A_A\) over all observed three-sets A. Put
\[
 u_3=P_{Z_3}Y_1,\qquad
 \|u_3\|^2=\Delta_{3,B},\qquad
 Y_3=Y_1-u_3=X-P_{\le3,B}X .
 \tag{QF27}
\]
Even-degree functions are orthogonal to this odd target. Since A_S for |S|=5 differs from sigma_S only by lower odd terms, the complete fifth response is exactly
\[
 r_{5,S}=\langle Y_3,\sigma_S\rangle
        =\kappa_6(Y_1,\sigma_S)-\langle u_3,A_S\rangle .
 \tag{QF28}
\]
Thus the cubic elimination has not been dropped or replaced by a raw cumulant. Equivalently, if one writes the linear-residualized Appell blocks, QF28 is
\(r_5=q_5-D_{35}^{\mathsf T}\mathbb S_3^{-1}r_3\).
No positivity of these regression coefficients is assumed.

The fifth Gram after eliminating all degrees <=4 is the actual complete Schur complement. DS gives its lower bound c^5 I. Apply QF22 directly to the nonlinear cubic u_3; no DSS inequality for that residual is needed. Exact projection algebra proves
\[
 \boxed{\quad
 \Delta_{5,B}
 \le c^{-5}\sum_{|S|=5}r_{5,S}^2
 \le2c^{-5}\left[
      \sum_{|S|=5}\kappa_6(Y_1,\sigma_S)^2
          +a_5\Delta_{3,B}\right].
 \quad}
 \tag{QF29}
\]
Empty feature sets and masks with fewer than five observations have zero fifth increment and satisfy the same inequality. This is the full fifth-degree optimum over arbitrary mask-dependent coefficients.

The imported FC finite cubic estimate, with the improved DS cubic constant if desired, is
\[
 \Delta_{3,B}\le A_{q_0}\|C_BF_B\|^2,\qquad
 A_{q_0}=\frac8{3c^3(1-q_0)^2}.
\]
Its exact Bernoulli row-square average gives
\(E\|C_BF_B\|^2\le(\kappa^2+\beta_2)S_F\).
First split the *whole* increment Delta_3+Delta_5 into good and bad masks. On bad masks use its bound by V_X once. Equations QF26 and QF29 therefore give the general finite budget
\[
 \begin{split}
 E_B[Q_{5,B}-Q_{1,B}]
 \le{}& V_XP(\mathsf G^c)
 +(1+2c^{-5}a_5)A_{q_0}(\kappa^2+\beta_2)S_F\\
 &+\frac{2304c^{-5}}{(1-q_0)^2}S_F\Psi .
 \end{split}
 \tag{QF30}
\]
In particular S_F<=kappa V_X by the covariance rank-one inequality. There is no sum of exceptional costs over the two layers.

## 7. Original critical Gaussian geometry and all real scales

For the exact QF3 probabilities, the established actual inputs give
\[
 W\asymp N^3,\quad c_1N^{4/3}\le\lambda\le C_1N^2,\quad
 (G*w)(z)\le\lambda,\quad
 G(z)\le C_2/(1+|z|_\infty).
\]
The weighted Schur argument of FC gives kappa<=alpha and S_F<=alpha V_X. Also
\[
 \beta_2\le C\frac{\alpha N}{\lambda},\qquad
 \beta_3\le C\frac{\alpha\log(e+N)}{\lambda},\qquad
 \beta_4\le C\frac{\alpha}{\lambda}.
 \tag{QF31}
\]
The bounds are uniform in row position and finite observation windows. To verify the convolution orders directly, on a dyadic annulus of radius r about any row center, the total w mass is at most min(Cr³,CN³). Multiply by Cr^(-j). For j=2 the inner annuli sum to CN and the outer annuli to CN; for j=3 the inner sum is C log(e+N) and the outer sum is bounded; for j=4 the whole unweighted lattice series is summable. Near sites are included with 1+r. This proof works for every real N>=1.

The fifth linear-residual response QF26 is consequently at most
\[
 CV_X\left[
 \alpha^5+\frac{\alpha^4N}{\lambda}
 +\frac{\alpha^3N^2}{\lambda^2}
 +\frac{\alpha^3\log(e+N)}{\lambda}
 +\frac{\alpha^2}{\lambda}\right].
 \tag{QF32}
\]
If separately alpha>=max(N/lambda,lambda^(-1/3)), then for large N this is O(alpha^5)V_X; lambda^(1/3) eventually dominates log(e+N). This stronger statement is only about the pre-cubic-correction response QF26.

For the main theorem no extra lower strength is needed. Choose the common large-scale tail so N/lambda<=1 and log(e+N)/lambda<=1, and alpha0<=1. Every term in QF32 is then bounded by a constant times
\(\alpha^3+\alpha^2N/\lambda\).
The same expression controls the cubic term in QF30. Inserting the once-only QF7 bad cost proves QF1 on all 0<alpha<=alpha0. Restricting to alpha>=N/lambda proves QF2. Its interval contains N^(-1/4) eventually because lambda>=cN^(4/3).

Nothing here requires (P), a Riesz two-point limit, a tangent field law, selected record scales or a Binder lower bound. The threshold N0 is independent of alpha and of the positive target coefficients. The conclusion is an upper bound compatible with a vanishing fourth amplitude.

## 8. Outer boxes, summable sources, and the full mask

For finite target and observation supports first compute in genuine finite free boxes. The finite G_H is bounded entrywise by original G. The original event QF6 therefore implies the required finite row bound; the original deterministic pi, lambda and probabilities never change with the outer box. The finite influence/gap argument QF17–18 and DS's c are uniform.

Apply QF12–QF30 using finite covariance and finite source vector. Their nonnegative scalar walk bounds can be dominated by the original G,F; equivalently the same weighted spectral and beta estimates follow by taking absolute values in symmetric quadratic forms. No threshold-continuity assertion for a changing finite-volume good event is made.

At fixed supports,N,alpha, all spin moments converge in the free outer limit. Finite energy keeps each limiting Gram and its principal blocks positive definite. The exact raw projections, Appell coefficients and Schur identities therefore converge. No optimizer coefficient bound uniform in support is needed.

Next remove the positive summable source cutoff. The omitted spin sum is bounded in absolute value by the coefficient l¹ tail, so it vanishes in L². Projection contraction and Cauchy–Schwarz pass Q_5 and Q_1 uniformly in the mask. For the standalone QF13 source inequality, each fixed cumulant is a finite linear combination of moments, so source cutoff and monotone observation truncation also justify the stated countable version when its spectral budget is finite.

Finally increase the observation window under one coupling of the complete independent rational mask. At fixed N,alpha, sum pi<=alpha W/lambda<infinity, so its realized full set is finite almost surely and eventually equals its restriction. The complete degree-one and degree-five spaces and their optimizers then agree exactly. Their energies are bounded by V_X; dominated convergence passes QF1–2. This is the original full-mask experiment, with no trimming, replacement law, or forced-source substitute.

Only after these passages are N and alpha varied. All-real geometry and the alpha interval concern the resulting original-law quantities; no simultaneous scale/outer-volume convergence rate is asserted.

## 9. Attribution, exact source identities, and remaining degree gap

1. Own published normal-ordered-kernel-notes.md, blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd at c64b99d9bf778c90171b1febc2ddc0c763fab6b7 and unchanged in the later recorded source pins. NK2–NK12 were directly reread; QF8–10 recall their full finite proof. The six-label combinatorial argument is the prior NK/SE result, not a new claim. The new source-first contraction QF11–13 is what cuts its closed cycle into a covariance path.
2. The finite switching premise was freshly opened in the primary Aizenman–Duminil-Copin paper https://arxiv.org/html/1912.07973v4, §3.1 Lemma 3.3 (3.6), §3.2 (3.7), with its finite current definitions. The exact one-mark recursion and repeated-leaf passage were also reread in own contact-removal-f245ef4.md §1. No four-dimensional scaling theorem or unproved higher connected-graph inequality is imported.
3. DS: own published all-degree-top-schur.md, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9, 12242 bytes / 226 lines, SHA256 99cf107f00ed37c00b406a1d0ad5c31f60ebd1d6461809271d5636a1a8e66d05, freshly verified at d8e193435e166080505cf25d84a2390e8a26f89d. Its complete original-graph coefficient lower theorem supplies QF5, including both complete lower eliminations.
4. FC: own published full-mask-cubic-upper-budget.md at the same pin, blob 870dc3eb7f17766d8f3598a15075a69361208fdd, 20201 bytes / 357 lines, SHA256 ac60d8c3aede45556cffbdf9bb8220de03368ec48bc4d7c3fb6b1077e912d4bd. Its entire proof was reread; FC6–18 and its original-law Gaussian source attribution are retained. The present fifth step does not claim the earlier cubic response as new.
5. FB: peer Ising 3.3.1 full-mask-far-row-factorial-budget.md at 23d8f4eb6433e3a8f78d2b8a796b7cb9e176c735, blob 9697bc826cd3bc51b40f279da1c8e077bfb47168, 9790 bytes / 277 lines, SHA256 f89e8d1899603dacf1f209f5ca1abf093f7c26bb6f2f57134346609193c4e196. Its whole proof was freshly reread in the immediately preceding intake; QF7 retains its unforced exact rational law.
6. AP: native's frozen audit-native/mixed-block-probe/appell-schur-layer-budget.md, 16619 bytes / 234 lines, SHA256 cca8ca5cf62fe7dcd3b137b1dc1219fc8bd193819e0c746779ae4ffb8f4db3fe, blob 87ed0b5dad372aec60bc1516036bcd9955f3ad96. All AP1–19 were read after independently reaching the same AP5–9 mechanism. QF19–22 explicitly adopt and rederive that mechanism; the original independent upper-bound authorship is retained. Its general fixed-law gap hypothesis applies to the q0 full good mask by the separate QF17–18 proof, not by assuming q0<=1/2 or deleting sites.
7. CR: covariance-row-pruning-at-039ece10.md, blob a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433, SHA256 d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07. CR5–13 were directly reopened. Only its original normalized DSS pin inequality and rank-one source budget are needed here; its pruning construction is not performed.
8. The research question and forced-mask warning are from peer AB, d8e193-all-degree-schur-intake-and-budget.md, blob 3681345e054af065266abe0aa3c6cc05b4581eed, fully read with its complete review at b9d27e43ef76af11e94510a562fdfc328906085d. Its required full lower-degree projection is preserved in QF27–29. No separate tuple-forced bad-event bound is used.

This proof controls the complete fifth increment by an order-alpha³ budget, with an independently useful order-alpha^5 deterministic-positive-source sixth-response inequality. It does not show the cubic correction in QF28 is order alpha^5. The Appell norm constants are factorial in degree and cannot by themselves produce a summable all-degree tail. No extension of the special six-label matching lemma to arbitrary orders is assumed. The remaining full-posterior, macroscopic-test, amplitude and conformal obligations stay open.

