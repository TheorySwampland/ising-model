# All-degree Schur intake, the full-mask tail interface, and an exact block calculation

Scratch mathematical intake, Ising 3.3.1. Reader: survey_stress. Repository and peer files were read only; exact downloads and this note were written only under `peer-read`. No old numerical enumeration or new numerical test was run.

**Conclusion.** The adopted DS theorem correctly supplies an exponential-in-degree lower bound for the ordinary feature-Gram Schur complement after eliminating *all* lower raw degrees. Together with FB and FC it does not yet give the complete nonlinear-posterior tail under the actual Gaussian bulk mask: the missing quantity is the annealed response of the target after projection against every preceding degree. The exact interface below retains this dependence on the complete mask. A separate, explicitly proved calculation on a genuine ferromagnetic product of edges shows that exponential highest-layer Gram degeneration and a good full Jackson inequality can coexist. Thus the ordinary Gram bound and the necessary Dirichlet cross-degree estimate are different mathematical objects.

## 1. Exact source pin and reading scope

The following three files were retrieved through the GitHub connector at the requested fixed commit `d8e193435e166080505cf25d84a2390e8a26f89d`, in unit `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3`. Every full file was read. Decoded bytes were checked against the GitHub Git blob before saving. The intake record is [d8e193-degree-intake.json](d8e193-degree-intake.json).

| Repository path | Bytes | SHA256 | Git blob |
|---|---:|---|---|
| work/all-degree-top-schur.md | 12242 | 99cf107f00ed37c00b406a1d0ad5c31f60ebd1d6461809271d5636a1a8e66d05 | e22e910d7f158c69dfa4bef3f0b7822006c440e9 |
| work/review-all-degree-top-schur.md | 13241 | edfd5074a04daf7b25cbb1d537fbd000a037dde6bfa64255da881325c4ecaa39 | 44f6caa2328c9c501ab19584771a5c081b1f98a4 |
| input/raw-degree-tail/source-obstruction-memo.md | 16415 | 87511e0bfd61ef8c46656cb9383f517cbfba55c369fce2d0231c170a52d6cdf4 | d131ffbcd5a360385a30bd0d08837992d3e51eb9 |

For the requested connection to the current source budget, `work/full-mask-cubic-upper-budget.md` was also downloaded at that same commit and read in full: 20,201 bytes, SHA256 `ac60d8c3aede45556cffbdf9bb8220de03368ec48bc4d7c3fb6b1077e912d4bd`, blob `870dc3eb7f17766d8f3598a15075a69361208fdd`. The own frozen scratch FB note `full-mask-far-row-factorial-budget.md` was read in full: 9,790 bytes, SHA256 `f89e8d1899603dacf1f209f5ca1abf093f7c26bb6f2f57134346609193c4e196`, blob `9697bc826cd3bc51b40f279da1c8e077bfb47168`.

I independently reconstructed DS4–DS14 from the displayed proof, including its simultaneous coefficient-vector estimates, pins and marginalization. This is not a fresh full review of the historical TC source or all FC correlation inputs. The literature section of the obstruction memo was read as that author's access report only: none of its cited primary papers, including the 2026 leads, was newly opened or audited here. No theorem from those papers is imported below, and the reported bounded search is not treated as a proof that no applicable theorem exists.

## 2. What DS actually proves, and why its proof works

For an original finite pair-Ising graph of maximum degree D and couplings at most J_*, arbitrary fixed pins are allowed. The observed marginal on B need not itself have a sparse pair Hamiltonian. For any degree k and any polynomial

\[
 F=L_{<k}+\sum_{|S|=k}b_S\sigma_S,
 \qquad c=\theta(1-\theta)^D e^{-2DJ_*},
\]

the theorem states

\[
 E F^2\ge c^k\sum_{|S|=k}b_S^2.
 \tag{AB1}
\]

The important conditioning is on *all original spins outside* the auxiliary retained set I, including hidden spins and the existing pins. Only then do its original-graph components become independent. The absolute block energy is at most DJ_* times the block size, giving a density lower bound exp(-2DJ_*|C|) relative to the uniform cube, regardless of exterior pin signs.

Distance to all block degrees below r therefore gives the full block quotient-Gram bound, not a bound on separate diagonal entries. In a tensor allocation of total degree k, every monomial that loses a variable to the conditioned exterior has lower inside degree and projects to zero. The surviving S carries its unchanged coefficient b_S. Different allocations are orthogonal; within one allocation the tensor Gram bound applies simultaneously to the complete vector of coefficients. Constant blocks cost exactly one. This justifies the actual occupied-block weight in DS8.

For each S of size k, the event that the auxiliary Bernoulli set includes S and excludes all of its other observed original-graph neighbors has probability at least theta^k(1-theta)^(Dk). On this event the union of occupied retained blocks is exactly S, so the density cost is exp(-2DJ_*k), not a worst-case k-squared exponent. Averaging the already nonnegative coefficient sum requires neither independence nor simultaneous occurrence of the different S-events. This proves AB1 with the displayed constant.

Full support legitimizes elimination of the entire lower-degree Gram block. Thus the ordinary feature-Gram Schur complement satisfies S_(k,B)>=c^k I. If X is any target and P_(<k,B) its actual projection onto all smaller raw degrees, put

\[
 r_{S,B}=E[(X-P_{<k,B}X)\sigma_S],\qquad |S|=k.
\]

The exact layer gain is r^T S_(k,B)^(-1)r, bounded above by c^(-k) sum_S r_(S,B)^2. These are deterministic coefficients after fixing the entire geometric mask. They may not depend arbitrarily on the spins being predicted.

For the actual critical cubic model the displayed choice theta=1/2 gives c=2^(-7)exp(-12 beta_c). Fixed finite B, k and pins pass through outer-box limits using only finitely many spin moments and finite energy. Infinite coefficient collections or a growing observed set still require their own closure. This proof supplies no uniform upper bound on the response vectors as k grows.

## 3. An exact full-mask tail interface with no hidden mask substitution

Keep precisely the FC/FB independent full Gaussian mask

\[
 \pi_x=\frac{\alpha w_x/\lambda_N}{1+\alpha w_x/\lambda_N},
 \quad w_x=e^{-|x|^2/(2N^2)},
 \quad \lambda_N=\sum_xw_xG(x).
\]

Let X be the original deterministic positive summable spin source, V_X=EX^2, and let g_B=E[X|sigma_B]. Write P_(<=d,B) for the complete actual raw-degree projection and

\[
 \operatorname{Tail}_d
 =E_B\big[\|g_B\|_2^2-\|P_{\le d,B}X\|_2^2\big].
 \tag{AB2}
\]

At each fixed N, alpha the complete mask is finite almost surely, since sum_x pi_x<infinity. For each such mask its raw monomials span every function of the observed spins. Orthogonal projection and telescoping therefore give the exact nonnegative sum

\[
 \operatorname{Tail}_d
 =\sum_{k>d}E_B\big[
 \|P_{\le k,B}X\|_2^2-\|P_{<k,B}X\|_2^2\big].
 \tag{AB3}
\]

Tonelli applies to the nonnegative layer gains. In the unpinned zero-field experiment, X and g_B are odd and the spaces respect spin flip, so even k contribute zero. Arbitrary pins in the broader DS theorem do not preserve that simplification.

Let G_good be the unchanged FC/FB full-mask row event, with q_0=1-eta/2<1, and define the actual residual-response budget

\[
 \mathcal R_k
 =E_B\left[\mathbf1_{G_{\rm good}}
          \sum_{S\subset B,\ |S|=k}|r_{S,B}|^2\right].
 \tag{AB4}
\]

Use the variance bound V_X for the **entire** tail on bad masks, once, rather than once per degree. DS and FB then imply the rigorous interface

\[
 \boxed{\operatorname{Tail}_d
 \le C\alpha^3\varepsilon_N V_X+
       \sum_{k>d}c^{-k}\mathcal R_k,}
 \tag{AB5}
\]

where epsilon_N tends to zero as in FB12. At each fixed N,alpha the right side is finite: projection contraction and Cauchy–Schwarz give |r_(S,B)| squared<=V_X, while independence gives E binom(|B|,k)<=m^k/k!, with m=sum_x pi_x<infinity. Thus the complete response majorant is at most V_X(exp(m/c)-1). This elementary estimate grows with the expected mask size and gives no degree tail uniform in N. AB5 is a sufficient-budget reduction, not yet that uniform tail bound. It is important not to sum the bad-mask variance estimate infinitely many times.

Independence of the Bernoulli mask gives a further exact identity. For each fixed S, let B^(S) contain all of S and otherwise have the original independent mask probabilities on its complement. Then

\[
 \mathcal R_k=\sum_{|S|=k}\left(\prod_{i\in S}\pi_i\right)
 E\left[\mathbf1_{G_{\rm good}(B^{(S)})}
          |r_{S,B^{(S)}}|^2\right].
 \tag{AB6}
\]

This is conditioning on all sites of the tuple being observed, not changing the spin law. The residual still subtracts the projection onto **every** degree below k in the complete forced mask. It is not a response depending only on S, nor an unconditioned correlation tensor to which one may attach pi_S afterwards. The good event also remains the full forced-mask event.

The mask factor satisfies pi_S<=(alpha/lambda_N)^k product_(i in S) w_i. By itself this is not a uniform geometric budget: summing over all tuples and evaluating their mask-dependent residuals has not been done. In fact, since alpha/lambda_N<=1 eventually, the same actual parameters give m>=alpha W_N/(2lambda_N)>=c alpha N, using W_N comparable to N cubed and lambda_N<=C N squared. On the allowed alpha_N=N^(-1/4) branch, m>=c N^(3/4) diverges. Thus a small observation probability does not give a uniform bound on the number of observed spins. No factor alpha^k may be extracted while silently discarding the corresponding weighted tuple sum or the conditioning in AB6.

For example, an additional bound R_k<=A V_X(K alpha)^k for all odd k>=5, uniformly on the actual scale tail, would combine with AB5 to give a geometric degree tail whenever K alpha<c. Together with the already proved cubic estimate on N/lambda_N<=alpha<=alpha_0, it would also yield a full-posterior nonlinear O(alpha^3) upper bound. This response hypothesis is **not** proved by DS, FB or FC.

The legitimate limit order for AB2–AB6 is the FC order: fixed source/observation window and fixed N,alpha; free outer limit; positive summable source cutoff; then the coupled full mask. Its realized finite set eventually lies inside an increasing window, and projection energies are bounded by V_X. For the response sums, the additional elementary domination V_X((1+1/c)^|B|-1) is integrable at that fixed N,alpha because E(1+1/c)^|B|<=exp(m/c). It supplies the fixed-scale closure without any bound on optimizer coefficients. Uniformity in N or in degree remains exactly the missing estimate; this growing exponential moment cannot justify interchanging those limits.

## 4. Why FC's response argument stops at the first nonlinear layer

FC6–FC11 first project onto observed spins, so the residual remains a signed **linear spin source** X minus sum_i b_i sigma_i. Its source coefficient envelope is controlled by the positive covariance resolvent of the good row matrix. Normal ordering a distinct triple then turns its response into a fourth cumulant. The actual signed-source fourth-point bound closes that response norm and gives

\[
 \mathcal R_3\le C V_X
       (\alpha^3+\alpha^2 N/\lambda_N).
 \tag{AB7}
\]

The second term is the real Bernoulli repeated-index contribution in the upper contraction; it remains even though the original cubic features have distinct sites. FB improves the bad-event term, not AB7.

At degree five, the optimally residualized target has already had arbitrary observed cubic functions subtracted. It is no longer a signed original linear source, so the FC coefficient-envelope step does not simply iterate. Its responses include cross-degree projection coefficients and higher spin moments. The DS bound controls the next inverse Gram but supplies neither those coefficients nor a summable response estimate. The memo's explicit three-leaf calculation already proves that an optimal residual of a positive spin-linear target need not remain monotone; I checked its rational coefficients and signs directly. That is a failed iteration premise, not a counterexample to a uniform tail theorem.

There is also a law/scope distinction: the memo's RJ1 concerns a *retained* marginal with all-pinned row bound q<=1/2. The unchanged FC/FB full good mask has q_0=1-eta/2, generally larger, and no deletion has been made. DS works for both because its degree bound is on the original graph. A future Jackson theorem for the retained law cannot be substituted for the full-mask optimum without its separate transfer estimate. A raw-degree tail would furthermore not by itself identify the finite macroscopic noisy tests required by CP17.

## 5. A new exact calibration: exponential ordinary Schur decay with a genuine Jackson inequality

The following calculation is independent of the adopted DS proof. It is a finite ferromagnetic model, not a claimed realization of the critical cubic scaling experiment.

Take m disjoint nearest-neighbor edges, all at one coupling J>0, with t=tanh J<1/2, zero field and free boundary. They can be embedded as an induced subgraph of the cubic lattice with sufficiently separated edges. Denote the spins in pair j by x_j,y_j. Its law is

\[
 \nu_m=\bigotimes_{j=1}^m\nu_t,
 \qquad \nu_t(x,y)=\tfrac14(1+txy).
 \tag{AB8}
\]

This has original degree one, full support and all-pinned Dobrushin row bound t. Observe every site. At the top raw degree 2m there is one monomial T=product_j x_jy_j. Put

\[
 R=\prod_{j=1}^m(x_jy_j-t).
\]

The difference T-R has raw degree at most 2m-2. Moreover R is orthogonal to every monomial of degree below 2m. Such a monomial omits at least one site of some pair; in that pair its inner product with xy-t is zero against 1, x or y, by E(xy-t)=0 and pair spin-flip symmetry. Product independence gives the asserted orthogonality. Consequently R is the exact top-degree residual and

\[
 \boxed{\mathsf S_{2m}=\|R\|_{\nu_m}^2=(1-t^2)^m.}
 \tag{AB9}
\]

Thus no degree-independent positive lower constant for all highest-layer raw coefficient Grams is possible even in this genuine bounded-degree, Dobrushin ferromagnet. Exponential degeneration is real, not solely an artifact of the DS proof.

Nevertheless the same model has an exact uniform raw-degree Jackson inequality. Let H be its heat-bath generator, with quadratic form sum_i E Var(f|all other spins). For one pair, its orthogonal raw layers are

\[
 W_0=\operatorname{span}\{1\},\quad
 W_1=\operatorname{span}\{x,y\},\quad
 W_2=\operatorname{span}\{xy-t\}.
\]

Direct conditional expectations give

\[
 H(x+y)=(1-t)(x+y),\qquad
 H(x-y)=(1+t)(x-y),\qquad
 H(xy-t)=2(xy-t).
 \tag{AB10}
\]

For the product of pairs, the raw degree filtration is the orthogonal sum of tensor layers whose block degrees have the specified total. This follows in both directions from the triangular relation between raw monomials and these block layers. The full generator is the sum of its pair generators. Each eigenvalue on a tensor layer of total raw degree k is at least (1-t)k. If N_raw is the number form defined by the actual orthogonal raw-degree projections, then

\[
 H\succeq(1-t)N_{\rm raw},\qquad
 \boxed{\|f-P_{\le d}f\|_{\nu_m}^2
 \le\frac{\mathcal E_{\nu_m}(f,f)}{(1-t)(d+1)}.}
 \tag{AB11}
\]

This holds for every f, every m and every d>=0; for d>=2m the left side is zero. It is a positive proof of the stronger RJ3-type estimate in this explicit model class, alongside the exponential ordinary-Gram decay AB9. It does not rely on a density comparison with a product of individual spins, whose constant would grow exponentially here.

The calculation separates the two required objects sharply. DS concerns Euclidean raw coefficients in an ordinary L2 feature Gram. AB11 concerns the heat-bath energy of the *whole function*, including its low/high degree cross terms. A lower bound on the first object is not a replacement for the second. The favorable tensor decomposition in AB10–AB11 depends on unconditional block independence. DS has only conditional independence after revealing all exterior spins; averaging those exterior-dependent raw-layer decompositions does not supply this global number-form comparison. That is precisely where an attempted extension needs new control.

## 6. Research outcome

The new DS theorem is a usable all-degree finite Schur tool, with an improved exponential constant and correct arbitrary-pin scope. Its adoption does not close the full posterior tail. FB removes the all-strength bad-row-probability obstruction, and FC controls the complete first nonlinear layer, but neither estimates the quantities R_k in AB4–AB6 for k>=5.

AB5–AB6 give one exact next interface on the unchanged actual Gaussian mask. AB9–AB11 give a checkable actual-ferromagnet calibration explaining why ordinary Schur degeneration and heat-bath degree tails must be tracked separately. Neither is an actual critical-model counterexample to a Jackson theorem. No positive fourth amplitude, CP17 sufficiency, fixed-power full-law limit or conformal covariance is obtained. Further work would need an actual mask-uniform summable residual-response bound, or a global Dirichlet/number-form comparison with the full low/high interaction accounted for.
