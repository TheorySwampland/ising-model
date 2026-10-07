# A six-point budget for the fifth-degree residual, with its cubic correction retained

Ising 3.3.1. Scratch author: survey_early. This is a finite-law derivation and an application to the unchanged original full Gaussian-profile Bernoulli mask. It is not a complete fifth-degree or full-posterior upper bound.

The useful new estimate below controls the six-point term left after complete linear regression. The actual fifth-degree response also contains a complete cubic-regression correction. Both terms are identified exactly, and the latter is left unestimated. All moments and projections in each finite identity use one and the same spin law.

## 1. Finite setup and exact fifth-degree normal ordering

Let the spin law be finite, free, zero-field ferromagnetic pair Ising with bounded original degree and finite couplings. Let B be a deterministic finite observed set, let X be a nonnegative spin-linear target, and write G_B=(E sigma_i sigma_j)_(i,j in B). Put F_i=E X sigma_i and V_X=EX^2. The target need not be supported on B. Full support makes every finite raw-monomial Gram nonsingular.

All tuples indexing features below are UNORDERED subsets with distinct sites. Cumulants use formal labels; a label from one feature may coincide physically with a label from another feature or with a source label. Those coincidences are retained.

For a three-set T define
\[
 W_3(T)=\sigma_T-\sum_{\{i,j\}\subset T}G_{ij}\sigma_{T\setminus\{i,j\}}.
 \tag{FS1}
\]
For a five-set S define the full cumulant-normal-ordered feature
\[
\begin{split}
 W_5(S)={}&\sigma_S
 -\sum_{\{i,j\}\subset S}G_{ij}\sigma_{S\setminus\{i,j\}}\\
 &+\sum_{\substack{\{\{i,j\},\{k,l\}\}\\
                   \text{two disjoint unordered pairs in }S}}
       G_{ij}G_{kl}\sigma_{S\setminus\{i,j,k,l\}}\\
 &-\sum_{\substack{A\subset S\\|A|=4}}\kappa_4(\sigma_A)
                         \sigma_{S\setminus A}.
\end{split}
 \tag{FS2}
\]
There are ten terms in the first sum, fifteen two-pair terms, and five fourth-cumulant terms. The final sum is essential: Gaussian pair normal ordering alone would leave covariance-times-fourth-cumulant terms in the linear/fifth cross Gram.

These are the corresponding multilinear coefficients of
\[
 \frac{\exp(\sum_i t_i\sigma_i)}
      {E\exp(\sum_i t_i\sigma_i)}.
\]
Differentiating its expectation against any integrable target Z proves
\[
 E[Z W_3(T)]=\kappa_4(Z,\sigma_T),\qquad
 E[Z W_5(S)]=\kappa_6(Z,\sigma_S).
 \tag{FS3}
\]
For arbitrary Z the cumulants in FS3 are well-defined in the finite model. Zero-field spin flip kills the odd internal spin cumulants used to write FS1–FS2. The differences from raw monomials have lower degree, so replacing raw features by these features leaves the complete degree filtrations unchanged. No independent-spin law is being substituted.

Define matrices and the complete linear residual
\[
\begin{split}
 b&=G_B^{-1}F_B,\qquad Y=X-\sum_{i\in B}b_i\sigma_i,\\
 L_3(i,T)&=\kappa_4(\sigma_i,\sigma_T),\qquad
 L_5(i,S)=\kappa_6(\sigma_i,\sigma_S),\\
 \psi_T&=W_3(T)-\sum_i(G_B^{-1}L_3)_{iT}\sigma_i,\\
 \phi_S&=W_5(S)-\sum_i(G_B^{-1}L_5)_{iS}\sigma_i,\\
 S_3&=E[\psi\psi^T],\qquad H_{35}=E[\psi\phi^T].
\end{split}
 \tag{FS4}
\]
Here S_3 is the complete cubic quotient Gram, not a selected trial Gram. Its inverse exists. Empty feature spaces use the natural zero-dimensional convention. By FS3,
\[
 r_3(T)=E[Y\psi_T]=\kappa_4(Y,\sigma_T),\qquad
 t_5(S)=E[Y\phi_S]=\kappa_6(Y,\sigma_S).
 \tag{FS5}
\]
Write a=S_3^{-1}r_3. In the unpinned zero-field problem, projection of the odd target through degree four equals its projection through degree three. Therefore the actual complete fifth response is exactly
\[
\boxed{\quad
 r_5=t_5-H_{35}^TS_3^{-1}r_3,\qquad
 r_5(S)=E[(X-P_{\le4,B}X)\sigma_S].
 \quad}
 \tag{FS6}
\]
The mask B remains complete in every projection and matrix in this formula.

## 2. What the cubic/fifth cross matrix actually contains

Put K_{35}(T,S)=E[W_3(T)W_5(S)]. In a partition of the eight FORMAL labels of T and S, call a block crossing if it meets both groups. The generating identity
\[
 E\frac{e^{s\cdot\sigma_T}}{Ee^{s\cdot\sigma_T}}
     \frac{e^{t\cdot\sigma_S}}{Ee^{t\cdot\sigma_S}}
 =
 \exp\{\mathcal K(s,t)-\mathcal K(s,0)-\mathcal K(0,t)\}
\]
implies
\[
 K_{35}(T,S)
 =\sum_{\substack{\pi\text{ partition of the eight labels}\\
                  \text{every block crossing and even}}}
           \prod_{A\in\pi}\kappa_{|A|}(\sigma_A).
 \tag{FS7}
\]
This identity includes T intersect S without reduction or deletion of repeated formal labels.

The possible types, with their exact multiplicities, are:

| Block sizes | Number | Contribution type |
|---|---:|---|
| 8 | 1 | kappa_8 |
| 6+2 | 15 | one cross covariance times kappa_6 |
| 4+4 | 30 | product of two crossing fourth cumulants |
| 4+2+2 | 60 | two disjoint cross covariances times kappa_4 |

For 4+4, select the single T label in one block and its three S labels: 3 times 10 equals 30. The complementary block has two T and two S labels. The five partitions with a wholly internal S-four-block have been canceled by the last sum in FS2. For 4+2+2 the count is choose(3,2) choose(5,2) times 2 equals 60. Four cross pairs cannot cover groups of sizes three and five.

The matrix used in FS6 is
\[
 H_{35}=K_{35}-L_3^TG_B^{-1}L_5.
 \tag{FS8}
\]
Thus even after expressing the direct source as a six-point cumulant, the true cubic correction contains eighth moments/cumulants and full lower-degree regressions. No sign or uniform norm bound for this matrix is asserted.

## 3. A signed linear-source six-point bound from the finite NK inequality

The only higher-cumulant input adopted here is peer NK5: for six labeled spins and every formal label pair e,
\[
 |\kappa_6(\sigma_{x_0},\ldots,\sigma_{x_5})|
 \le2\sum_{M:\ e\notin M}\prod_{ij\in M}G(x_i,x_j).
 \tag{FS9}
\]
The sum runs over twelve of the fifteen perfect matchings. NK2–NK12 prove this in the finite original law, including repeated labels; no sign of the sixth cumulant is used. Its proof uses the finite current moment recursion and fourth-point bound, not a higher-cumulant spectator estimate.

Let Z=sum_x z_x sigma_x be any signed finite linear source, Z^+=sum_x|z_x|sigma_x, and f_i=E[Z^+ sigma_i]>=0 for i in B. For each fixed formal e, multiply FS9 by |z_x| and sum its source label x=x_0. Every matching contains the source label in exactly one edge. Therefore its source sum is exactly a matching product on six virtual labels, with edge weights
\[
 w_{0i}=f_i,\qquad w_{ij}=G_{ij}\quad(1\le i<j\le5).
\]
Taking the minimum AFTER summation is legitimate: the same upper bound holds for every e. It would not be legitimate to identify this virtual source with a sampled current endpoint.

The purely combinatorial NK10–NK11 lemma applies to arbitrary nonnegative matching weights, hence to these weights. Squaring gives
\[
 |\kappa_6(Z,\sigma_S)|^2
 \le576\sum_{\text{unoriented six-cycles on }\{0\}\cup S}
          f_i f_j\!\!\prod_{\substack{ab\text{ cycle edge}\\a,b\ne0}}\!G_{ab}.
 \tag{FS10}
\]
The root 0 has exactly two incident edges, accounting for the two f factors.

Set C_B=G_B-I, so C_B has nonnegative off-diagonal entries and zero diagonal. Summing FS10 over unordered five-sets yields
\[
\begin{split}
 \sum_{|S|=5}|\kappa_6(Z,\sigma_S)|^2
 &\le288
   \sum_{\substack{i_0,\ldots,i_4\in B\\\text{all distinct}}}
       f_{i_0}C_{i_0i_1}C_{i_1i_2}C_{i_2i_3}C_{i_3i_4}f_{i_4}\\
 &\le288\,f^TC_B^4f.
\end{split}
 \tag{FS11}
\]
For each five-set the sixty cycles correspond to 120 oriented paths modulo reversal, giving the factor 576/2. The last step ADDS nonnegative repeated-walk terms only as an upper bound; it does not claim those repeats are original quintic features.

On a good mask with off-diagonal covariance row sum at most q<1, FC gives
\[
 |b|\le R_BF_B,\quad R_B=(I-C_B)^{-1},\qquad
 E[(X+\sum_i|b_i|\sigma_i)\sigma_B]\le2R_BF_B.
\]
Apply FS11 to the actual signed linear residual Y in FS4. Since C_B is symmetric, nonnegative and has norm at most q, R_B commutes with it and ||R_B||<=1/(1-q). Hence
\[
\boxed{\quad
 \sum_{|S|=5}|t_5(S)|^2
 \le\frac{1152}{(1-q)^2}F_B^TC_B^4F_B.
 \quad}
 \tag{FS12}
\]
This is an actual finite bound on the direct sixth-cumulant term after complete LINEAR regression. It is not yet a bound on r_5 after cubic regression.

## 4. Exact independent-mask path bookkeeping

This section is a deterministic-matrix lemma, independent of Ising. Let C be symmetric, nonnegative and zero-diagonal on a finite index set, pi_i in [0,1], and B have independent inclusion bits. Let F>=0, Pi=diag(pi), and define
\[
 f=\Pi^{1/2}F,\quad
 K=\Pi^{1/2}C\Pi^{1/2},\quad
 S_F=\|f\|^2,\quad
 \|K\|\le\kappa,\quad
 \beta_p=\sup_i\sum_j\pi_j C_{ij}^p\quad(p=2,3,4).
 \tag{FS13}
\]
Then
\[
\boxed{\quad
 E_B[F_B^TC_B^4F_B]
 \le S_F\{\kappa^4+6\kappa^2\beta_2
                +5\beta_2^2+2\kappa\beta_3+\beta_4\}.
 \quad}
 \tag{FS14}
\]

Proof. Expand the four-edge walk. The inclusion factor is the product of pi over DISTINCT visited vertices. Consecutive repetitions vanish because C has zero diagonal. The fifteen possible equality partitions of the five positions are listed below; equal letters mean equal vertices, and different letters remain distinct before taking an upper bound.

| Number of vertices | Patterns or description | Bound per pattern, divided by S_F |
|---|---|---:|
| 5 | abcde | kappa^4 |
| 4 | one repeated nonadjacent pair: 02,03,04,13,14,24 | kappa^2 beta_2 |
| 3 | abaca, abcba | beta_2^2 |
| 3 | abacb, abcab, abcac | beta_2^2 |
| 3 | ababc, abcbc | kappa beta_3 |
| 2 | ababa | beta_4 |

All bounds enlarge sums only after fixing the correct inclusion factor of that equality pattern.

For the five-distinct pattern, the enlarged sum is f^T K^4 f<=kappa^4 S_F. For four vertices:

- A repeated two-step return, patterns 02,13,24, contributes a rooted sum bounded by beta_2 and a remaining two-edge quadratic form bounded by kappa^2 S_F.
- A rooted triangle, patterns 03,14, has weight v_a^T K v_a<=kappa beta_2, where v_a(j)=sqrt(pi_j)C_aj; the remaining edge contributes at most kappa S_F.
- A closed four-walk, pattern 04, has rooted weight v_a^T K^2v_a<=kappa^2 beta_2, multiplied by pi_a F_a^2.

For the three-vertex closed patterns abaca and abcba, successively summing squared edges gives beta_2^2 S_F. For each triangle pattern abacb, abcab, abcac, use
\[
 \sum_c\pi_c C_{ac}C_{bc}\le\sqrt{\beta_2(a)\beta_2(b)}\le\beta_2.
\]
The remaining weighted squared-edge matrix has operator norm at most beta_2 by Schur with weight sqrt(pi), so again the result is beta_2^2 S_F. The two triple-edge patterns equal quadratic forms f^T K_3Kf or f^T KK_3f after enlarging, where K_3=sqrt(Pi) C^{\circ3}sqrt(Pi) has norm at most beta_3. Finally ababa contributes sum_a pi_a F_a^2 sum_b pi_b C_ab^4<=beta_4 S_F. Zero pi entries can be omitted before using positive Schur weights. Summing these 1+6+5+2+1 contributions proves FS14.

Neither K nor C is assumed positive semidefinite. The estimates use their operator norms and nonnegative entries, not entrywise-to-Loewner comparison. The seven three-vertex words are an exhaustive canonical list, and each unlabeled equality partition occurs once.

## 5. Consequence for the unchanged full Gaussian-profile bulk mask

Use precisely the original infinite critical covariance and probabilities
\[
 w_x=e^{-|x|^2/(2N^2)},\qquad
 \lambda_N=\sum_xw_xG(x),\qquad
 \pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N}.
 \tag{FS15}
\]
The target X is any deterministic nonnegative summable spin-linear source in that original state. Its normalization is arbitrary and is retained in V_X. These are Bernoulli reveal observations with absent-site flags; Gaussian here describes the spatial PROFILE, not added Gaussian observation noise.

On a finite observation restriction, take C=G-I. The existing FC spectral estimate gives ||sqrt(Pi)Csqrt(Pi)||<=kappa<=alpha and the covariance-vector inequality gives S_F<=alpha V_X. The actual infrared bound yields uniformly over all centers
\[
 \beta_2\le C\alpha N/\lambda_N,\qquad
 \beta_3\le C\alpha\log(2+N)/\lambda_N,\qquad
 \beta_4\le C\alpha/\lambda_N.
 \tag{FS16}
\]
The first is the retained FC estimate. For the second, sum (1+r)^(-3) over three-dimensional shells to radius N and bound the outside by N^(-3)sum_x w_x<=C. For the third, sum (1+r)^(-4) over the full three-dimensional lattice and use w<=1. The omitted diagonal is zero in C.

Let G_good be the original full-mask covariance-row event at q=q_0=1-eta/2<1. Combining FS12, FS14 and FS16 proves
\[
\boxed{\begin{split}
 E_B\left[1_{\mathrm{good}}\sum_{|S|=5}|t_5(S)|^2\right]
 \le C V_X\bigg[
 &\alpha^5+\frac{\alpha^4N}{\lambda_N}
 +\frac{\alpha^3N^2}{\lambda_N^2}\\
 &+\frac{\alpha^3\log(2+N)}{\lambda_N}
 +\frac{\alpha^2}{\lambda_N}\bigg].
\end{split}}
 \tag{FS17}
\]
The repeated-walk terms have not been discarded or treated as independently observed repeated labels. They are the explicitly budgeted second through fifth terms in this upper bound.

For example, with the retained actual lower bound lambda_N>=c N^(4/3), this direct six-point budget is O(alpha^5 V_X) on the nonempty common interval C_0 N^(-1/3)<=alpha<=alpha_0 for a sufficiently large fixed C_0. More precisely, it suffices that alpha dominate max(N/lambda_N,lambda_N^(-1/3)); the logarithmic condition is then absorbed for large N. This is only a sufficient regime, not an optimal threshold claim.

## 6. The exact remaining correction and a sufficient fifth-layer interface

Define
\[
 \mathcal C_5=
 E_B[1_{\mathrm{good}}\|H_{35}^TS_3^{-1}r_3\|_2^2].
\]
FS6 gives
\[
 \mathcal R_5:=
 E_B[1_{\mathrm{good}}\sum_{|S|=5}|r_5(S)|^2]
 \le 2\,(\hbox{right side of FS17})+2\mathcal C_5.
 \tag{FS18}
\]
Every entry of H_{35}, S_3 and r_3 depends on the COMPLETE realized mask. Independence permits forcing a tuple only if all these complete-mask quantities remain inside its conditional expectation, as in the already reviewed AB6.

DS supplies the genuine fifth-degree Schur lower bound c^5 I after eliminating every smaller degree. FB bounds the full bad-mask contribution by C alpha^3 epsilon_N V_X once. Therefore, for the complete original degree-five improvement over degree three,
\[
\begin{split}
 E_B[\|P_{\le5,B}X\|^2-\|P_{\le3,B}X\|^2]
 \le{}&C\alpha^3\epsilon_N V_X\\
 &+2c^{-5}\{(\hbox{right side of FS17})+\mathcal C_5\}.
\end{split}
 \tag{FS19}
\]
No estimate for C_5 on the original scale tail is proved here.

A target-independent way to display its missing factor is
\[
 \|H_{35}^TS_3^{-1}r_3\|^2
 \le \|S_3^{-1/2}H_{35}\|_{\rm op}^2
          (r_3^TS_3^{-1}r_3).
 \tag{FS20}
\]
The second factor is the actual maskwise cubic gain. The two factors are correlated under the mask; multiplying separate expectations would not be valid. DS controls the inverse factor in S_3 but gives no uniform estimate of H_{35}. A bound on the annealed product in FS20, or a direct cancellation estimate for FS6, would be a new required input.

## 7. A finite calibration: the cubic correction is actually nonzero

This paragraph checks a possible false identity, not a critical-lattice tail claim. Consider a zero-field five-leaf ferromagnetic star, center 0, leaves B={1,...,5}, common edge tanh coupling t in (0,1), and target X=sigma_0. It is a finite induced graph embeddable in the cubic lattice, not the infinite homogeneous critical model.

For distinct leaves, even moments of 2r leaves equal t^(2r). Set u=t^2. Then
\[
 G_B=(1-u)I+u\,\mathbf1\mathbf1^T,\qquad
 b_i=\frac{t}{1+4u},
\]
and for each triple T and the sole five-set S=B,
\[
 r_3(T)=-\frac{2t^3(1-u)}{1+4u},\qquad
 t_5(S)=\frac{16t^5(1-u)}{1+4u}.
 \tag{FS21}
\]
Here kappa_4(sigma_i,sigma_T)=-2t^4 for every observed i, including i in T, and kappa_6(sigma_i,sigma_S)=16t^6 for every observed i. These repeated-label values are retained.

Directly from FS2,
\[
 W_5=\sigma_S-t^2\sum_{|A|=3}\sigma_A+5t^4\sum_i\sigma_i.
\]
For any T, moment expansion gives
\[
 E[W_3(T)W_5]=-6t^4+12t^6-38t^8,
\]
while L_3^TG_B^{-1}L_5=-160t^(10)/(1+4u). Thus every entry of H_{35} equals
\[
 h_{35}
 =-\frac{2t^4(1-u)(4u^2+9u+3)}{1+4u}<0.
 \tag{FS22}
\]
By leaf-permutation symmetry S_3 has the constant vector as an eigenvector with some strictly positive eigenvalue rho_3 (full support suffices). Since all ten entries of r_3 are the same negative number,
\[
 (H_{35}^TS_3^{-1}r_3)_S
   =10 h_{35}r_3(T)/\rho_3>0.                                       \tag{FS23}
\]
The actual fifth response therefore differs strictly from t_5.

For verification of the finite expansion: when multiplying sigma_T by the sum of all ten triples, one identical triple contributes 1, six triples contribute t^2 and three contribute t^4. Multiplying sigma_T by the five individual leaves gives 3t^2+2t^4. Also E[sigma_i W_5]=16t^6. These counts give the displayed raw cross Gram and FS22 without numerical inference.

The example rules out identifying the complete fifth response with the sixth cumulant after only linear regression. It is NOT a counterexample to a possible upper inequality ||r_5||<=||t_5||, which is neither proved nor disproved here. It also does not refute a Jackson estimate, produce an actual critical counterexample, or establish the size of C_5 in FS18.

## 8. Limits, source attribution and result boundary

Start with finite target support and a finite observation restriction, retaining the original probabilities FS15 and the infinite-state good-row rule. All identities above hold in each containing free box. Finite free correlations are bounded by the original correlation, so the deterministic matrix upper bounds use the same original spectral and infrared budgets. At fixed N,alpha, first exhaust the outer box; then remove a positive summable target cutoff and increase the observation window under one coupled full mask.

The realized mask is finite almost surely because sum_x pi_x<infinity. Each fixed-mask finite projection passes through finitely many moments and positive finite Grams. There is a simple explicit domination for the correction, without estimating any optimizer coefficient. The finite four-point bound gives |kappa_4|<=2, so FS2 gives |W_5(S)|<=1+10+15+10=36. The cubic projection difference Z_3=(P_{<=3,B}-P_{<=1,B})X has squared norm at most V_X, and (H_{35}^TS_3^{-1}r_3)_S=E[Z_3 W_5(S)]. Hence
\[
 \mathcal C_5\le1296 V_X E\binom{|B|}{5}
                \le\frac{1296}{120}V_X m^5<\infty,
 \qquad m=\sum_x\pi_x.
 \tag{FS24}
\]
This is only a fixed-scale domination. The same bound, with the original V_X, holds for positive source cutoffs, and the realized finite mask eventually equals its window restriction. It justifies the stated closure by dominated convergence; FS17 also passes through the nonnegative walk expansion directly. The growing m^5 bound does not control C_5 uniformly on the original scale tail. No growing-degree optimizer or interchange of spatial and degree-tail limits is asserted.

The finite NK source was fetched through the GitHub connector at fixed commit d8e193435e166080505cf25d84a2390e8a26f89d:
research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/normal-ordered-kernel-notes.md,
blob e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd. Sections 1–3, NK2–NK12, were directly rederived for this use. No planar power premise NK1-P is used in FS9–FS17. The current finite recursion and repeated-mark convention retain the source's explicit earlier switching audit; its planar limit and sparse-inverse sections are not premises here.

The complete-mask linear regression envelope, covariance-vector estimate and original bulk-mask parameters are FC6–FC18 at that same fixed commit, blob 870dc3eb7f17766d8f3598a15075a69361208fdd. The DS constant and complete lower-degree quotient are the independently read DS1–DS15, blob e22e910d7f158c69dfa4bef3f0b7822006c440e9. FB11–FB14 supplies the already reviewed bad-mask bound. AB1–AB11 supplies only the already reviewed bookkeeping interface, not a fifth-response estimate.

The source kernel itself, its signed positive-envelope contraction, the fifteen-pattern four-walk budget, and the actual direct-term estimate FS17 are the mathematical content proved here. The full cubic correction in FS6/FS18 is not silently absorbed. A later reported peer Binder-sensitive cubic result was not adopted without reading and is not required for these derivations. No priority claim relative to unseen peer work is made.

This manuscript gives no complete fifth-degree or full-posterior O(alpha^5) bound, no positive Binder amplitude, and no resolution of the original fixed-power non-Gaussian conformal-limit problem.
