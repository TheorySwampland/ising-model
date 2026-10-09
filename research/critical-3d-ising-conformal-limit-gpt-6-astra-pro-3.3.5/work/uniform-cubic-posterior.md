# A uniform cubic posterior estimator at every real critical scale

Ising **3.3.5**, batch 22. Research date: 2026-10-08 UTC. Author: root. This is a separate continuation of the frozen [FD manuscript](finite-strength-deletion-energy.md); its complete nonauthor review is required before adoption. FD itself proves only an upper bound. The argument here supplies the missing reverse comparison and an actual cubic estimator, using a sixth-moment calculation and the source-adapted resolvent. The original full conformal-limit problem remains open.

For the original Gaussian source, all real \(R\ge1\), and every \(0<t\le1\), the conclusions are
\[
 \boxed{\left|\frac{P_G(R,t)-P_{\rm lin}(R,t)}{t^3V_R}-J_3(R)\right|
 \le11t,}
 \tag{UC1}
\]
and, for the actual estimator defined below,
\[
 \boxed{\frac{E\left|E[X_R\mid Y(R,t)]-\widehat X_{R,t}\right|^2}
 {t^3V_R}\le13t.}
 \tag{UC2}
\]
Neither bound needs SQ, deficit collapse, or a logarithmic relation between strength and scale. These are absolute errors after the displayed cubic normalization; they are not relative errors divided by a possibly vanishing \(J_3\).

## 1. Finite source-adapted experiment

Work first on a genuine finite free ferromagnetic pair-Ising graph. All couplings are finite, the field is zero, and the nonnegative source is \(X=\sum_xw_x\sigma_x\), with \(V=EX^2>0\). On a finite observation set, put
\[
 s_i=\sqrt{q_i}\sigma_i,\quad
 A_{ij}=Es_is_j,\quad f_i=EXs_i,\quad
 Y_i=\sqrt t\,s_i+Z_i,\quad C_t=I+tA,
 \tag{UC3}
\]
where the standard noises are independent of the original spins. The observation marginal is the marginal of the full graph. Extend \(q\) by zero to unobserved vertices. Assume
\[
 \rho=\|A\|_{\rm op}\le1,\qquad q_iF_i\le w_i,
 \qquad F_i=E[X\sigma_i].
 \tag{UC4}
\]
The second assumption will follow automatically from the actual Gaussian normalization at every real critical scale; it is not an assumption about an arbitrary finite source/rate pair.

Let
\[
 b_t=(I+tA)^{-1}f,\quad L_t=\sqrt t\,b_t^{\mathsf T}Y,
 \quad R_t=X-L_t,\quad
 N_t=P_G(t)-P_{\rm lin}(t).
 \tag{UC5}
\]
Then \(L_t\) is the exact linear projection of \(X\), and
\(N_t=\|E[R_t\mid Y]\|_2^2\). Let the symmetric tensor and its contraction be
\[
 a_{ijk}=-\kappa_4(X,s_i,s_j,s_k)\ge0,\quad
 J_3=\frac{\sum_{i,j,k}a_{ijk}^2}{6V},\quad
 p_k=\sum_{i,j}a_{ijk}A_{ij}.
 \tag{UC6}
\]
All sums are ordered and retain repeated physical labels. The finite fourth-order switching identity used in FD gives, for each placement of the distinguished leg,
\[
 0\le a_{ijk}\le2f_iA_{jk},\qquad
 0\le p_k\le2(A^2f)_k.
 \tag{UC7}
\]
Indeed smear \(-\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
\le2G_{xi}G_{jk}\) with the original nonnegative \(w_x\), and multiply by the observation weights. This includes coincidences by the physical-mark convention in FD. No higher-cumulant sign is used.

The positive covariance block of \((X,s)\), or FD's exact operator argument, gives
\[
 \|f\|^2\le V\rho\le V,\qquad
 0\le J_3\le\tfrac23,
 \qquad p^{\mathsf T}Ap\le4V.
 \tag{UC8}
\]
For the last bound, entrywise \(p\le2A^2f\) and \(A\ge0\) give
\(p^{\mathsf T}Ap\le4f^{\mathsf T}A^5f\le4\|f\|^2\le4V\).
The middle bound is the previously proved DE/FD fourth-square chain bound; it is not inferred from the cubic statistic below.

## 2. The source remains nonnegative after linear regression

The source adaptation in UC4 yields entrywise
\[
 (Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
 \le\sqrt{q_i}\sum_jG_{ij}w_j=f_i.
 \tag{UC9}
\]
For \(0\le t<1\), the convergent Neumann series can be grouped as
\[
 b_t=\sum_{k\ge0}t^{2k}A^{2k}(f-tAf)\ge0.
\]
Since \(f-b_t=tAb_t\ge0\), it follows that \(0\le b_t\le f\).
The same assertion at \(t=1\) follows by finite-dimensional resolvent continuity. No entrywise positivity of the inverse matrix is asserted for arbitrary vectors or arbitrary strengths.

Consequently the effective spin source
\[
 X_t^{\rm eff}=X-t\sum_i b_{t,i}s_i
 =\sum_x w_{t,x}^{\rm eff}\sigma_x
\]
has
\[
 (1-t)w_x\le w_{t,x}^{\rm eff}\le w_x
 \qquad(0\le t\le1).
 \tag{UC10}
\]
The inequalities use \(t\sqrt{q_i}b_{t,i}\le t q_iF_i\le tw_i\); outside the observation set the source coefficient is unchanged. Fourth-order linearity and the nonnegative four-mark switching weight therefore imply
\[
 (1-t)a_{ijk}\le
 a^{\rm eff}_{ijk}:=-\kappa_4(X_t^{\rm eff},s_i,s_j,s_k)
 \le a_{ijk}.
 \tag{UC11}
\]

## 3. The covariance-normal-ordered cubic statistic

For the actual covariance \(C_t\), define
\[
 H^{C_t}_{ijk}(Y)=Y_iY_jY_k-(C_t)_{ij}Y_k
 -(C_t)_{ik}Y_j-(C_t)_{jk}Y_i,
\]
\[
 H_t=\frac16\sum_{i,j,k}a_{ijk}H^{C_t}_{ijk}(Y),
 \qquad \widehat X_t=L_t-t^{3/2}H_t.
 \tag{UC12}
\]
The statistic is a polynomial in the actual observed record; its centering covariance is \(I+tA\), not the covariance of noise alone. Its expectation is zero by spin/noise sign symmetry.

The exact fourth-cumulant identity gives
\[
 E[XH^{C_t}_{ijk}(Y)]=-t^{3/2}a_{ijk},
 \quad
 E[Y_lH^{C_t}_{ijk}(Y)]=t^2\kappa_4(s_l,s_i,s_j,s_k).
\]
Subtracting the linear projection in UC5 hence gives
\[
 E[R_tH_t]=-\frac{t^{3/2}}6
       \sum_{i,j,k}a_{ijk}a^{\rm eff}_{ijk}
 \le-(1-t)t^{3/2}VJ_3.
 \tag{UC13}
\]
This step accounts for the nonzero covariance between a linear observation and a cubic normal-ordered polynomial under a non-Gaussian output law. Treating them as orthogonal by Gaussian chaos would be incorrect.

## 4. A sixth-moment upper bound with no trace loss

The needed finite spin inequality is
\[
 E\prod_{r=1}^{6}s_{i_r}
 \le\sum_{\pi\in\mathcal P_2(6)}
       \prod_{\{u,v\}\in\pi}A_{i_ui_v}.
 \tag{UC14}
\]
Here is a direct finite-current proof, including its repeated-label extension. For a distinct even physical source set \(B\), choose \(v\in B\) and superpose an original \(B\)-sourced current with a vacuum. Every connected component of this union contains an even number of sources. The root component therefore connects \(v\) to at least one \(u\in B\setminus\{v\}\). Source switching on the event \(v\leftrightarrow u\) gives, in undivided partition form,
\[
 Z(B)Z(\varnothing)P^{B,\varnothing}(v\leftrightarrow u)
 =Z(\{v,u\})Z(B\setminus\{v,u\}).
\]
On the switched side the two-source current connects its physical endpoints, so the switched event is certain whenever that source partition is nonzero. A union bound yields
\[
 \langle\sigma_B\rangle
 \le\sum_{u\in B\setminus\{v\}}G_{vu}
              \langle\sigma_{B\setminus\{v,u\}}\rangle.
\]
Iterating to two sources proves the pairing upper bound. A zero left partition gives a trivial inequality, so no undefined conditional current is required. If any two physical occurrences coincide, remove that pair using \(\sigma_i^2=1\), apply the lower-order bound, and retain just the nonnegative pairings pairing those two occurrences on the right. Finally multiply by all \(\sqrt q\) factors. Thus UC14 holds also when labels repeat or rates vanish. This is the ordinary finite even-moment pairing inequality reconstructed here, not a new higher-Ursell sign theorem.

Writing the sixth cumulant in moments, all of whose even spin factors are nonnegative by finite GKS, gives the pointwise upper bound
\[
 \begin{aligned}
 \kappa_6(s_1,\ldots,s_6)
 &=E(s_1\cdots s_6)
   -\sum_{\substack{B\subset\{1,\ldots,6\}\\|B|=2}}
           E(s_B)E(s_{B^c})
   +2\sum_{\pi\in\mathcal P_2(6)}\prod_{\{u,v\}\in\pi}A_{uv}\\
 &\le3\sum_{\pi\in\mathcal P_2(6)}
                  \prod_{\{u,v\}\in\pi}A_{uv}.
 \end{aligned}
 \tag{UC15}
\]
The labels \(1,\ldots,6\) here denote occurrences, and need not denote distinct vertices. There are fifteen \(2+4\) partitions and fifteen pairings. UC15 is an upper bound; the sixth cumulant is not assumed nonnegative.

Expanding the product of the two cubics in UC12 leaves exactly three types of terms: six fully crossing covariance pairings, nine terms consisting of one crossing covariance and a four-cumulant, and one six-cumulant. Covariance pairs internal to a cubic cancel against its three normal-ordering subtractions. Therefore
\[
 \begin{aligned}
 EH_t^2={}&\frac16\langle a,C_t^{\otimes3}a\rangle\\
 &+\frac14\sum_{i,j,k,l,m,n}
   a_{ijk}a_{lmn}(C_t)_{il}
                 t^2\kappa_4(s_j,s_k,s_m,s_n)\\
 &+\frac{t^3}{36}\sum_{i,j,k,l,m,n}
   a_{ijk}a_{lmn}\kappa_6(s_i,s_j,s_k,s_l,s_m,s_n).
 \end{aligned}
 \tag{UC16}
\]
Every coefficient in the second line is nonnegative, while its four-cumulant is nonpositive. Thus that entire line is nonpositive. The first line is at most \((1+t)^3\|a\|_2^2/6\).

For the last line use UC15. Of its fifteen pairings, six cross between the two triples in all three places; each gives the same tensor contraction \(\langle a,A^{\otimes3}a\rangle\le\|a\|_2^2\). Each of the remaining nine pairings contains one internal pair in each triple and one crossing pair; its contraction is exactly \(p^{\mathsf T}Ap\le4V\). Consequently
\[
 \boxed{EH_t^2\le
 V\{D(t)J_3+3t^3\},\qquad
 D(t)=(1+t)^3+3t^3.}
 \tag{UC17}
\]
Indeed the sixth-cumulant contribution is bounded by
\(t^3\{\|a\|_2^2/2+3p^{\mathsf T}Ap/4\}
\le3t^3V(J_3+1)\).
The internal contractions are controlled by UC7, not by \(\operatorname{Tr}A\) or \(\operatorname{Tr}A^2\). This is what avoids a scale-dependent logarithm.

## 5. Reverse energy comparison and actual estimator error

Cauchy–Schwarz applied to \(E[R_t\mid Y]\) and \(H_t\), followed by UC13 and UC17, gives
\[
 \boxed{\frac{N_t}{t^3V}\ge
 \frac{(1-t)^2J_3^2}{D(t)J_3+3t^3}}
 \quad(0<t\le1).
 \tag{UC18}
\]
If \(J_3=0\), the right side is zero. Together with the separately proved FD21 upper bound,
\[
 \frac{N_t}{t^3V}\le J_3+2t,
 \tag{UC19}
\]
this proves UC1 in the finite source-adapted model. To check the explicit constant, for \(0<t\le1\),
\[
 D(t)-(1-t)^2=5t+2t^2+4t^3\le11t,
\]
and the deficit between \(J_3\) and the right side of UC18 is at most
\(11tJ_3+3t^3\le(31/3)t\le11t\), using \(J_3\le2/3\). The upper excess in UC19 is at most \(2t\).

For the actual estimator in UC12, the square is computed in the actual output law:
\[
 \begin{aligned}
 E|E[X\mid Y]-\widehat X_t|^2
 &=N_t+t^3EH_t^2+2t^{3/2}E[R_tH_t]\\
 &\le t^3V\{[D(t)-1+2t]J_3+2t+3t^3\}
 \le13t^4V.
 \end{aligned}
 \tag{UC20}
\]
The last step uses \(D(t)-1+2t=5t+3t^2+4t^3\le12t\) and \(J_3\le2/3\). This proves an estimator error, rather than only equality of two energies. Neither a Gaussian-chaos orthogonality assumption nor a limit derivative of an infinite likelihood is present.

## 6. Actual infinite state and complete Gaussian observation

At every real \(R\ge1\), keep exactly
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad
 X_R=\sum_xw_R(x)\sigma_x,\quad
 \lambda_R=(G*w_R)_0,\quad q_{R,i}=w_R(i)/\lambda_R.
 \tag{UC21}
\]
FD23 proves \(\rho\le1\) for every finite observation restriction of each true finite free outer graph, with the same infinite-state normalizer \(\lambda_R\). The actual Gaussian maximum and free-domain GKS also give \(F_{H,i}\le\lambda_R\), so \(q_{R,i}F_{H,i}\le w_R(i)\). Thus both hypotheses in UC4 hold without SQ.

First fix \(R,t\) and a finite observation set, and exhaust the lattice by free boxes while summing the source only in each box. Fixed-spin-marginal convergence and the deterministic summable-source tail pass all needed source moments and finite-index cumulants. The finite Gaussian-mixture argument in FD passes the actual nonlinear and linear predictor energies. The cubic coefficients and covariance matrix converge; their polynomial second moments pass by the same bounded finite signal plus Gaussian moments. Hence UC18–20 hold in the original infinite spin state at each fixed finite observation window.

The complete cubic statistic requires a separate convergence check. Use one countable product-noise realization, and let \(I_n\uparrow\mathbb Z^3\). Now \(A\) is the bounded positive covariance operator with norm at most one, \(f\in\ell^2\), and the full tensor \(a\in\ell^2\) with \(\|a\|_2^2=6V_RJ_3(R)\); these follow by the finite bounds and monotone sums. The contractions \(p_k=\sum_{i,j}a_{ijk}A_{ij}\) exist by nonnegativity and satisfy \(p\le2A^2f\) pointwise. Let \(H_{t,I_n}\) use UC12 restricted to \(I_n^3\), with the restriction of the same actual covariance \(I+tA\).

For \(m>n\), the difference has a symmetric nonnegative coefficient tensor \(d\) supported on \(I_m^3\setminus I_n^3\). The UC16 argument, applied to this tensor rather than to the original source, gives
\[
 \|H_{t,I_m}-H_{t,I_n}\|_2^2
 \le\left\{\frac{(1+t)^3}{6}+\frac{t^3}{2}\right\}\|d\|_2^2
       +\frac{3t^3}{4}\,p_d^{\mathsf T}Ap_d,
 \quad (p_d)_k=\sum_{i,j}d_{ijk}A_{ij}.
 \tag{UC22}
\]
The tensor norm tends to zero uniformly in \(m>n\). The contractions are bounded by the full tensor tail contraction, which tends pointwise to zero and is dominated in \(\ell^2\) by \(2A^2f\). Dominated convergence and \(\|A\|\le1\) imply \(p_d^{\mathsf T}Ap_d\to0\). This proves that \(H_{t,I_n}\) has a well-defined \(L^2\) limit \(H_{R,t}\), independently of the exhaustion. It also justifies the formal ordered infinite Wick sum in UC12. A coefficient \(\ell^2\) bound alone would not have controlled the internal contractions, so it is not used alone.

The conditional expectations and linear projections separately converge in \(L^2\) along the increasing observation spaces, as in FD. Let \(L_{R,t}\) be the complete linear projection and set
\[
 \widehat X_{R,t}=L_{R,t}-t^{3/2}H_{R,t}.
 \tag{UC23}
\]
The nonnegative \(J_{3,I_n}\) sums increase to \(J_3(R)\). Passing the finite-window inequalities by these \(L^2\) convergences proves UC1–2 and UC18 for the actual complete observation. No monotonicity of nonlinear advantage is assumed. All limits are at fixed \(R,t\), and the resulting constants are independent of those choices.

## 7. Consequences, attribution and remaining scope

For every prescribed positive strength schedule \(t_R\downarrow0\), on every diverging real scale sequence,
\[
 \frac{P_G(R,t_R)-P_{\rm lin}(R,t_R)}{t_R^3V_R}
   =J_3(R)+O(t_R),\quad
 \frac{E|E[X_R\mid Y(R,t_R)]-\widehat X_{R,t_R}|^2}
      {t_R^3V_R}=O(t_R).
 \tag{UC24}
\]
The constants in this statement are the explicit eleven and thirteen. This removes the logarithmic strength restriction for this energy comparison and this covariance-normal-ordered cubic estimator. The old PE proof and its noise-normal-ordered representation remain valid in their original window; they are not silently relabeled as this new estimator or as this proof.

On any already paid same-SQ deficit-collapse branch, the retained \(J_3\le C\delta_R^{2/3}\) gives vanishing cubic-normalized nonlinear advantage for every vanishing strength schedule. GW may transport that small cubic energy to its stated growing neighboring windows. These consequences do not supply a positive \(J_3\) or Binder amplitude, an intersection of every bad scale sequence with SQ, or a full-mesh scaling law. A fixed positive \(t\) leaves a fixed error in UC1–2, so these bounds alone do not give a vanishing fixed-strength remainder when \(\delta_R\to0\).

Direct inputs are the exact FD upper theorem and its reviewed source/limit interfaces, DE's finite fourth-square bound, and the finite repeated-label four-cumulant switching identity. The six-spin pairing estimate has been reconstructed in Section 4 from the ordinary finite source-switching rule; no claim is made to invent that classical inequality. Root freshly read FD and its complete nonauthor review, and the DE/PE main texts, when deriving this continuation. Other peer/source ancestors are retained with their own reading boundaries. The batch source records exact frozen identities and does not turn an author's verification into independent review.

All new steps are analytic. No numerical Ising parameter, simulation, finite-current enumeration, density integration, or old checker execution is used for this theorem. The finite explorations elsewhere in batch 22 concern a different, unproved capacity comparison. The original fixed-exponent non-Gaussian full conformal scaling limit remains unproved.
