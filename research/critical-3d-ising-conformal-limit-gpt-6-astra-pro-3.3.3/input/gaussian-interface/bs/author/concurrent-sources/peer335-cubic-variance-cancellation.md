# Sixth-order cancellation and a fixed-strength cubic response bound

Ising 3.3.5, batch 23 author-side exploration. Research date: 2026-10-09 UTC. The principal derivation in this file is by source_audit22; root contributed the scalar five-times-strength refinement and the calibrated predictor in Section 6. This is an author manuscript prepared for a separate nonauthor review. The author's earlier independent reviews of FD and UC are reviews of those frozen inputs, not an independent review of this continuation.

The new result retains the negative fourth-cumulant contribution to the variance of the covariance-normal-ordered cubic statistic from UC. A sixth-moment identity cancels all nine crossing covariance/four-cumulant contractions. The six remaining internal contractions are controlled by the original nonnegative source. Thus the cubic variance closes multiplicatively in the actual fourth-cumulant energy at every strength:
\[
 \boxed{\quad V_RJ_3(R)\le E H_{R,t}^{\,2}
 \le B(t)V_RJ_3(R),\qquad
 B(t)=(1+t)^3+2t^3,\quad t\ge0.\quad}
 \tag{CV1}
\]
This holds for the original complete Gaussian observation at every real \(R\ge1\), with exactly the original source and normalization. It does not require SQ.

Together with the source-adapted regression calculation already proved in UC, this gives
\[
 \boxed{\quad c(t)J_3(R)\le
 \frac{P_G(R,t)-P_{\rm lin}(R,t)}{t^3V_R}
 \le J_3(R)+2t,\qquad
 c(t)=\frac{(1-t)^2}{(1+t)^3+2t^3},\quad 0<t<1.\quad}
 \tag{CV2}
\]
The upper bound here is FD, unchanged. At each fixed \(t\in(0,1)\), the new lower bound is linear in \(J_3\), including when \(J_3\) is arbitrarily small. The old UC lower bound has an additional variance term independent of \(J_3\) and can degenerate quadratically in that regime. A fixed-strength upper bound proportional to \(J_3\) remains unproved. Neither this manuscript nor the complete cubic-variance comparison proves that the original \(J_3(R)\) has a positive lower bound.

## 1. Finite experiment and the nonnegative source

Begin on a genuine finite free pair-ferromagnetic Ising graph, at zero external field and with finite nonnegative couplings. The observations are a marginal of this full graph. Write \(G_{xy}=E[\sigma_x\sigma_y]\), and let
\[
 X=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad V=EX^2>0,
\]
and let \(q_i\ge0\) on a finite observation set \(I\), extended by zero elsewhere. Write
\[
 \begin{aligned}
 s_i&=\sqrt{q_i}\sigma_i,&
 A_{ij}&=Es_is_j,& F_i&=EX\sigma_i,& f_i&=EXs_i,\\
 Y_i&=\sqrt t\,s_i+Z_i,&
 C_t&=I+tA,&
 \rho&=\|A\|_{\mathrm{op}}\le1,& q_iF_i&\le w_i .
 \end{aligned}
 \tag{CV3}
\]
Here the \(Z_i\) are independent standard Gaussian variables, independent of the original spins. The two assumptions at the end of CV3 are the source adaptation hypotheses; Section 7 checks them with the original Gaussian normalization. The covariance matrix \(A\) is positive semidefinite and entrywise nonnegative. These are separate properties, both used below.

Define the symmetric fourth-cumulant tensors
\[
 a_{ijk}=-\kappa_4(X,s_i,s_j,s_k),\qquad
 u_{ijkl}=-\kappa_4(s_i,s_j,s_k,s_l),\qquad
 J_3=\frac{\|a\|_2^2}{6V}.
 \tag{CV4}
\]
All tensor sums are over ordered physical occurrences. Coincident vertices remain separate occurrences in the cumulant and partition formulas. Zero observation rates are retained with their zero factors.

The finite repeated-mark fourth-order switching identity used in FD gives
\[
 0\le u_{ijkl}\le2A_{ij}A_{kl},\qquad
 0\le a_{ijk}\le2f_iA_{jk},
 \tag{CV5}
\]
with any permutation of the distinguished pairing or leg. In unweighted spin notation the identity is
\[
 -\kappa_4(\sigma_x,\sigma_i,\sigma_j,\sigma_k)
 =2G_{xi}G_{jk}\,
 P^{\,x\triangle i,\,j\triangle k}(x\leftrightarrow j).
\]
The physical source sets on the right use symmetric difference; a repeated endpoint gives an empty source set. The connection event uses the superposed two currents. The undivided switching identity gives the zero-partition interpretation, so there is no conditional probability assigned to a zero channel. Smearing the \(x\) leg with the original nonnegative \(w_x\) gives CV5 for \(a\). This invokes the already reviewed finite switching input, with its original law; it introduces no higher-cumulant sign.

The source adaptation also yields
\[
 (Af)_i=\sqrt{q_i}\sum_jG_{ij}q_jF_j
 \le\sqrt{q_i}\sum_jG_{ij}w_j=f_i,
 \qquad 0\le A^2f\le Af\le f.
 \tag{CV6}
\]
The covariance block of \((X,s)\) gives \(\|f\|^2\le V\rho\le V\): for every vector \(h\), Cauchy--Schwarz gives \((h^{\mathsf T}f)^2\le Vh^{\mathsf T}Ah\). Applying two placements of CV5,
\[
 \sum_{ijk}a_{ijk}^2
 \le4\sum_{ijk}f_if_jA_{jk}A_{ik}
 =4f^{\mathsf T}A^2f\le4V,
 \qquad 0\le J_3\le\tfrac23.
 \tag{CV7}
\]
This is the familiar fourth-square chain estimate, included to specify every finite bound used in the later constants.

## 2. The finite six-spin pairing gap

For six labelled occurrences \(i_1,\ldots,i_6\), define
\[
 M_6=E\prod_{r=1}^6s_{i_r},\qquad
 W_6=\sum_{\pi\in\mathcal P_2(6)}
          \prod_{\{r,v\}\in\pi}A_{i_ri_v},\qquad
 \Delta_6=W_6-M_6.
 \tag{CV8}
\]
There are fifteen pairings in \(W_6\). The finite even-moment pairing inequality reconstructed in UC14 gives \(\Delta_6\ge0\). Its finite current proof is as follows.

For a distinct nonempty even physical source set \(B\), choose \(v\in B\) and superpose a \(B\)-sourced current with a vacuum current. Every component contains an even number of sources, so the component of \(v\) contains at least one \(u\in B\setminus\{v\}\). On the event \(v\leftrightarrow u\), source switching transfers the two marks. In undivided current-partition notation,
\[
 Z(B)Z(\varnothing)
 P^{B,\varnothing}(v\leftrightarrow u)
 =Z(\{v,u\})Z(B\setminus\{v,u\}).
\]
On the transferred side, the two-source current necessarily connects its physical endpoints whenever that partition is nonzero. A union bound therefore gives
\[
 \langle\sigma_B\rangle
 \le\sum_{u\in B\setminus\{v\}}
 G_{vu}\langle\sigma_{B\setminus\{v,u\}}\rangle.
\]
Iterating proves the pairing upper bound for distinct occurrences, including the four- and six-spin cases. A zero initial source partition gives a trivial inequality, and the empty source case is the usual empty-product identity.

If two occurrences have the same physical vertex, remove that pair using \(\sigma_i^2=1\), apply the lower-order pairing bound, and on the original right side retain only pairings that pair those two occurrences. All omitted pairing products are nonnegative. Repeating this reduction proves the moment inequality with arbitrary collisions. Multiplying by the six \(\sqrt q\) factors proves CV8 for the weighted variables; if any rate vanishes, the statement has its direct zero interpretation. This reduction is for the moment bound only. The subsequent cumulant identities still use all six labelled occurrences and all their partitions.

For a two-element subset \(e\) of the six occurrence labels, write \(A_e\) for its covariance and \(u_{e^c}\) for the four-cumulant deficit on the complement. The zero-field sixth moment--cumulant formula gives
\[
 \kappa_6=M_6-\sum_{|e|=2}A_eM_4(e^c)+2W_6.
\]
On each four-occurrence complement, \(M_4=W_4-u_4\). In the sum \(\sum_{|e|=2}A_eW_4(e^c)\), each perfect matching occurs three times, once for each choice of its distinguished pair. Consequently the exact identity is
\[
 \boxed{\quad
 \kappa_6(s_{i_1},\ldots,s_{i_6})
 =-\Delta_6(i_1,\ldots,i_6)
   +\sum_{|e|=2}A_eu_{e^c}.
 \quad}
 \tag{CV9}
\]
In particular, \(\kappa_6\le\sum_{|e|=2}A_eu_{e^c}\). No assertion about the sign of \(\kappa_6\) is required. CV9 is an occurrence-partition identity and remains exact with repeated vertices or zero rates.

## 3. Exact cancellation in the cubic variance

For any deterministic symmetric nonnegative tensor \(d=(d_{ijk})\) on \(I^3\), define
\[
 H_d(t)=\frac16\sum_{ijk}d_{ijk}
 \{Y_iY_jY_k-(C_t)_{ij}Y_k
                 -(C_t)_{ik}Y_j-(C_t)_{jk}Y_i\}.
 \tag{CV10}
\]
Write \(H^{C_t}_{ijk}(Y)\) for the braced polynomial in CV10. The centering matrix is the actual covariance \(C_t\). The output law itself is not asserted to be Gaussian. Joint sign symmetry gives \(EH_d(t)=0\). The coefficient tensor \(d\) need not be the cumulant tensor of another source.

Introduce the nonnegative contractions
\[
 \begin{split}
 (p_d)_k&=\sum_{ij}d_{ijk}A_{ij},\\
 K_d&=\sum_{i,j,k,m,n}d_{ijk}d_{imn}u_{jkmn},\\
 Q_d&=\sum_{k,l,m,n}(p_d)_k\,d_{lmn}u_{klmn},\\
 D_d&=\sum_{i,j,k,l,m,n}d_{ijk}d_{lmn}
                 \Delta_6(i,j,k,l,m,n).
 \end{split}
 \tag{CV11}
\]
Here \(\Delta_6\) is the scalar gap for the displayed six occurrences, not an operator. Nonnegativity of \(D_d\) uses the pointwise pairing inequality and nonnegative coefficients; it is not a positive-semidefinite assertion about a six-index array.

As in UC16, expanding the product of two cubic normal-orderings leaves six fully crossing covariance pairings, nine terms with a crossing covariance and a four-cumulant, and one six-cumulant. One can see the counts directly from occurrence partitions: among the fifteen covariance pairings, normal ordering removes the nine having one internal pair in each triple, leaving the six full crossings; among the fifteen \(2+4\) partitions, it removes the six whose covariance pair lies within one triple, leaving the nine crossing pairs. Gaussian noise contributes no cumulants of order at least three, so \(\kappa_4(Y)=t^2\kappa_4(s)\) and \(\kappa_6(Y)=t^3\kappa_6(s)\). It follows that
\[
 \begin{split}
 EH_d(t)^2={}&\frac16\langle d,C_t^{\otimes3}d\rangle\\
 &-\frac{t^2}{4}\sum_{i,j,k,l,m,n}
       d_{ijk}d_{lmn}(C_t)_{il}u_{jkmn}\\
 &+\frac{t^3}{36}\sum_{i,j,k,l,m,n}
       d_{ijk}d_{lmn}
       \kappa_6(s_i,s_j,s_k,s_l,s_m,s_n).
 \end{split}
 \tag{CV12}
\]
The factors \(1/6,1/4,1/36\) are \(6/36,9/36,1/36\), respectively. Tensor symmetry permits using the single displayed representative of each family. These counts are by occurrences, so none changes when some physical labels coincide.

Now insert CV9. Nine of its fifteen pairs join the first triple \((i,j,k)\) to the second \((l,m,n)\). Their total contribution is
\[
 \frac{t^3}{4}\sum d_{ijk}d_{lmn}A_{il}u_{jkmn}.
\]
This cancels exactly the \(tA\) part of the second line of CV12. The remaining six pairs are internal: three in the first triple and three in the second. By symmetry each contracts to \(Q_d\), giving \(t^3Q_d/6\). The identity becomes
\[
 \boxed{\quad
 EH_d(t)^2=
 \frac16\langle d,(I+tA)^{\otimes3}d\rangle
 -\frac{t^2}{4}K_d+\frac{t^3}{6}Q_d
 -\frac{t^3}{36}D_d,\qquad t\ge0.
 \quad}
 \tag{CV13}
\]
This is the additional cancellation. Discarding the negative fourth-cumulant line of CV12 before rewriting the sixth cumulant would lose it. For a general signed tensor the displayed identity is still algebraic, but the sign arguments for \(K_d,D_d\) would no longer follow. No such signed-tensor estimate is used.

## 4. Closing the internal contraction in the original source

First take \(d=a\). CV5 with the appropriate distinguished leg gives
\[
 (p_a)_k
 =\sum_{ij}a_{ijk}A_{ij}
 \le2\sum_{ij}f_iA_{jk}A_{ij}
 =2(A^2f)_k\le2f_k.
 \tag{CV14}
\]
More generally this is still an upper bound on \(p_d\) whenever \(0\le d\le a\). Form the nonnegative spin source
\[
 X_{p_d}=\sum_k(p_d)_ks_k.
\]
Its coefficient at an observed vertex satisfies
\[
 0\le\sqrt{q_k}(p_d)_k
 \le2\sqrt{q_k}f_k=2q_kF_k\le2w_k.
\]
Outside the observation set it is zero. Fourth-cumulant linearity and the nonnegative switching weight in each source coordinate therefore give
\[
 0\le-\kappa_4(X_{p_d},s_l,s_m,s_n)
 \le2a_{lmn},\qquad
 Q_d\le2\langle d,a\rangle.
 \tag{CV15}
\]
In particular \(Q_a\le2\|a\|^2\). Also, if \(E\subset I^3\) is a deterministic set invariant under all permutations of its three occurrences and
\[
 d=a\mathbf1_E,
\]
then \(\langle d,a\rangle=\|d\|^2\). These symmetric zero-one masks are essential for the quantitative observation-tail estimate below. CV15 alone does not assert \(Q_d\le2\|d\|^2\) for an arbitrary fractional tensor \(0\le d\le a\).

For such a mask, discard the two nonpositive terms of CV13 and use \(\|I+tA\|_{\mathrm{op}}\le1+t\). This proves
\[
 \boxed{\quad
 EH_d(t)^2\le\frac{(1+t)^3+2t^3}{6}\|d\|^2
 =\frac{B(t)}6\|d\|^2,\qquad
 d=a\mathbf1_E,\quad t\ge0.
 \quad}
 \tag{CV16}
\]
Taking the full mask proves the upper half of CV1 in the finite experiment. The bound is uniform in the number of observation coordinates and contains neither a trace cost nor a term independent of the actual fourth-cumulant tensor.

There is also a lower variance bound that uses the genuine independent noise. Write \(H^I_{jk}(Z)=Z_jZ_k-\delta_{jk}\), and let \(H^I_d(Z)\) denote the cubic in CV10 with \(Y=Z\) and covariance \(I\). Direct substitution gives
\[
 \begin{split}
 H_d(t)={}&H^I_d(Z)
 +\frac{\sqrt t}{2}\sum_{ijk}d_{ijk}s_iH^I_{jk}(Z)\\
 &+\frac t2\sum_{ijk}d_{ijk}(s_is_j-A_{ij})Z_k\\
 &+\frac{t^{3/2}}6\sum_{ijk}d_{ijk}
    (s_is_js_k-A_{ij}s_k-A_{ik}s_j-A_{jk}s_i).
 \end{split}
 \tag{CV17}
\]
Conditional on the spins, these four terms have Gaussian-noise Hermite degrees \(3,2,1,0\), respectively. They are orthogonal in the conditional \(Z\) law. The highest-degree term has the deterministic norm
\[
 E_Z|H^I_d(Z)|^2=\frac{\|d\|^2}{6},
\]
by the six crossing contractions. Consequently
\[
 \boxed{\quad
 \frac{\|d\|^2}{6}\le EH_d(t)^2
 \le\frac{B(t)\|d\|^2}{6}
 \quad(d=a\mathbf1_E,\ t\ge0).
 \quad}
 \tag{CV18}
\]
The lower bound itself holds for every deterministic symmetric tensor \(d\); its proof uses conditional Gaussian-noise orthogonality, not a Gaussian law for \(Y\). For the masked family, the same decomposition also gives the optional joint-law comparison
\[
 E|H_d(t)-H^I_d(Z)|^2
 =EH_d(t)^2-\|d\|^2/6
 \le(B(t)-1)\|d\|^2/6.
 \tag{CV19}
\]
The pure-noise cubic on the right of this comparison is not observable from \(Y\) alone and is not proposed as an estimator.

## 5. The response lower bound at fixed positive strength

Let \(M_t=E[X\mid Y]\), \(P_G(t)=\|M_t\|_2^2\), and let \(L_t\) be the exact linear projection onto the observation coordinates:
\[
 b_t=(I+tA)^{-1}f,\qquad
 L_t=\sqrt t\,b_t^{\mathsf T}Y,\qquad
 R_t=X-L_t,\qquad
 N_t=P_G(t)-P_{\rm lin}(t)=\|M_t-L_t\|_2^2.
 \tag{CV20}
\]
For \(0\le t<1\), CV6 permits the convergent grouped Neumann series
\[
 b_t=\sum_{r\ge0}t^{2r}A^{2r}(f-tAf)\ge0.
\]
The resolvent identity then gives \(f-b_t=tAb_t\ge0\), so \(0\le b_t\le f\). Continuity extends this to \(t=1\) in the finite experiment. This does not assume that \((I+tA)^{-1}\) is entrywise positive; no such general assertion is true or needed.

The effective source after subtracting the linear projection is
\[
 X_t^{\mathrm{eff}}=X-t\sum_ib_{t,i}s_i.
\]
Its spin coefficients satisfy \((1-t)w_x\le w_{t,x}^{\mathrm{eff}}\le w_x\) for \(0\le t\le1\), because \(t\sqrt{q_i}b_{t,i}\le tq_iF_i\le tw_i\). Hence
\[
 (1-t)a_{ijk}\le
 a^{\mathrm{eff}}_{ijk}
 :=-\kappa_4(X_t^{\mathrm{eff}},s_i,s_j,s_k)
 \le a_{ijk}.
\]
For \(H_a(t)\), the exact covariance identities used in UC13 are
\[
 E[XH^{C_t}_{ijk}(Y)]=-t^{3/2}a_{ijk},\qquad
 E[Y_lH^{C_t}_{ijk}(Y)]=t^2\kappa_4(s_l,s_i,s_j,s_k).
\]
Thus the linear/cubic covariance under the actual output law is retained, and
\[
 E[R_tH_a(t)]
 =-\frac{t^{3/2}}6\langle a,a^{\mathrm{eff}}\rangle
 \le-(1-t)t^{3/2}VJ_3.
 \tag{CV21}
\]

Since \(H_a(t)\) is measurable in \(Y\), Cauchy--Schwarz gives
\[
 |E[R_tH_a(t)]|^2
 =|E[(M_t-L_t)H_a(t)]|^2
 \le N_t\,EH_a(t)^2 .
\]
For \(J_3>0\), use CV16 and divide to obtain
\[
 \boxed{\quad
 \frac{N_t}{t^3V}\ge
 \frac{(1-t)^2}{B(t)}J_3=c(t)J_3,
 \qquad 0<t<1.
 \quad}
 \tag{CV22}
\]
For \(J_3=0\) the assertion is the trivial nonnegativity of \(N_t\); it does not assert that \(N_t=0\). The coefficient in CV22 is positive at each fixed \(t\in(0,1)\). For every fixed \(0<\tau<1\), it also gives the common positive coefficient \((1-\tau)^2/B(\tau)\) throughout \(0<t\le\tau\). At \(t=1\) the displayed coefficient is zero. CV18 holds beyond \(t=1\), but the effective-source comparison used here has only been proved on \([0,1]\), so no positive response coefficient for arbitrary \(t>1\) is claimed.

## 6. Scalar refinements and a calibrated actual predictor

The following refinements incorporate root's additional scalar calculation. The principal increment is CV13--18 and the fixed-strength linear lower bound, rather than a change of numerical constants.

Combine CV22 with the separately reviewed FD21 bound
\[
 \frac{N_t}{t^3V}\le J_3+2t.
\]
For \(0\le t\le1\),
\[
 1-c(t)=\frac{5t+2t^2+3t^3}{B(t)}\le5t,
\]
since \(5B(t)-(5+2t+3t^2)=13t+12t^2+15t^3\ge0\). Therefore
\[
 \boxed{\quad
 -5tJ_3\le\frac{N_t}{t^3V}-J_3\le2t,\qquad
 \left|\frac{N_t}{t^3V}-J_3\right|\le\tfrac{10}{3}t,
 \qquad 0<t\le1.
 \quad}
 \tag{CV23}
\]
The lower error is now relative to \(J_3\). The upper error still contains the additive FD term.

A deterministic calibration of the observable cubic improves the corresponding absolute estimator bound. Set
\[
 \alpha_t=\frac{1-t}{B(t)},\qquad
 \widetilde X_t=L_t-\alpha_t t^{3/2}H_a(t),
 \qquad 0\le t\le1.
 \tag{CV24}
\]
This is an actual function of the observed record, with deterministic source/covariance/cumulant coefficients. For \(0<t\le1\), since \(\alpha_t\ge0\), CV16 and CV21 give
\[
 \begin{split}
 \frac{E|M_t-\widetilde X_t|^2}{t^3V}
 &=\frac{N_t}{t^3V}
   +\alpha_t^2\frac{EH_a(t)^2}{V}
   +\frac{2\alpha_tE[R_tH_a(t)]}{t^{3/2}V}\\
 &\le J_3+2t+\alpha_t^2B(t)J_3
                  -2\alpha_t(1-t)J_3\\
 &=2t+[1-c(t)]J_3
 \le2t+5tJ_3\le\tfrac{16}{3}t .
 \end{split}
 \tag{CV25}
\]
This is a squared error in the actual output law. At \(t=0\), the unnormalized error is zero; no ratio with \(t^3V\) is defined there. In particular it does not identify the covariance-normal-ordered cubic with a Gaussian-chaos projection of that output law. The calibration minimizes the available quadratic upper expression in its scalar coefficient; no assertion of an exact optimal nonlinear estimator is made.

## 7. Original Gaussian source and complete observation

Return to the original critical free state on \(\mathbb Z^3\), and keep, for every real \(R\ge1\),
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 X_R=\sum_xw_R(x)\sigma_x,\qquad
 V_R=EX_R^2,\qquad
 \lambda_R=(G*w_R)_0,\qquad q_{R,i}=w_R(i)/\lambda_R.
 \tag{CV26}
\]
The normalization is the original infinite-state \(\lambda_R\), including when the spin system is first restricted to a finite free box or the observations to a finite set. It is not replaced by a box, observation, or deleted-domain normalization.

The Gaussian convolution maximum \(G*w_R\le\lambda_R\), and the Schur bound from FD22--23, imply the two hypotheses in CV3 on every genuine finite free box and finite observation restriction. More explicitly, with \(X_H=\sum_{x\in H}w_R(x)\sigma_x\), free-domain GKS gives
\[
 F_{H,i}=\sum_{x\in H}w_R(x)G_H(x,i)
 \le(G*w_R)_i\le\lambda_R,
 \qquad q_{R,i}F_{H,i}\le w_R(i).
\]
The same covariance comparison and the Schur test with the positive vector \(\sqrt{w_R}\) give \(\|\sqrt{D_q}G_H\sqrt{D_q}\|_{\mathrm{op}}\le1\). These are the all-real Gaussian interfaces already paid in FD; the new argument does not change their hypotheses.

Fix \(R,t\) and a finite observation set \(I\) before taking any limit. Exhaust the spin graph by genuine free boxes containing \(I\). The summable source has the deterministic bound \(|X_H|\le\sum_xw_R(x)<\infty\), with a vanishing deterministic tail outside large boxes. Finite spin-marginal convergence and this tail bound pass \(V_H,F_H\) and all fixed-index source cumulants. The covariance matrices, the coefficients of the finite cubic, and all moments needed in its squared norm converge; the last statement uses bounded finite-dimensional signal and Gaussian moments up to degree six.

For completeness, the posterior-energy passage is the one in FD and UC: at fixed \(I\), the observation law is a finite-dimensional Gaussian mixture whose possible means remain in a fixed bounded set. Its posterior numerator and density converge, with a common integrable Gaussian/exponential-linear envelope; the source stays bounded by the fixed \(\sum_xw_R(x)\). This passes the nonlinear predictor energy, while covariance convergence passes the linear projection. Thus CV18, CV22--25 hold in the original infinite spin state at each fixed finite observation set. This requires no derivative of an infinite likelihood or infinite current record.

For the complete observation, use a single countable product-noise realization. Now \(A\) is the bounded positive covariance operator on \(\ell^2(\mathbb Z^3)\), with norm at most one, and \(f\in\ell^2\). The nonnegative coordinate sums obey \(Af\le f\), and the full cumulant tensor satisfies
\[
 \|a\|^2=6V_RJ_3(R)\le4V_R.
\]
These claims follow from the finite restrictions and monotone nonnegative sums; equivalently the coordinate form of CV6 applies to the summable original source. Let \(I_n\uparrow\mathbb Z^3\), define
\[
 J_{3,I_n}(R)=\frac1{6V_R}\sum_{(i,j,k)\in I_n^3}a_{ijk}^2,
\]
and let \(H_{t,I_n}\) be CV10 restricted to \(I_n^3\), with the restriction of the same actual covariance \(I+tA\) and the cumulant coefficients of the full source \(X_R\).

For \(m>n\), the difference \(H_{t,I_m}-H_{t,I_n}\) has coefficient tensor
\[
 d=a\mathbf1_{\,I_m^3\setminus I_n^3}.
\]
This is a deterministic symmetric zero-one mask, precisely the family covered by CV16. The source domination in CV14--15 is still valid for this finite-support tensor in the infinite state, either by the just-proved fixed-window limit or directly by the summable source coefficients. Therefore
\[
 \|H_{t,I_m}-H_{t,I_n}\|_2^2
 \le B(t)V_R\{J_{3,I_m}(R)-J_{3,I_n}(R)\}.
\]
Since the nonnegative sums increase to \(J_3(R)\), the cubics are Cauchy in \(L^2\) for every fixed \(t\ge0\). Writing the limit as \(H_{R,t}\) and letting \(m\) increase gives the quantitative tail bound
\[
 \boxed{\quad
 \|H_{R,t}-H_{t,I_n}\|_2^2
 \le B(t)V_R\{J_3(R)-J_{3,I_n}(R)\},
 \qquad t\ge0.
 \quad}
 \tag{CV27}
\]
For two arbitrary exhaustions, compare their finite sets through their union; each difference to that union is a nonnegative symmetric mask, so the same bound proves exhaustion independence. This argument does not use a signed-tensor positivity claim. Nor does it use tensor square summability alone: the internal contraction has been paid by CV15 and the zero-one mask property. The new bound replaces the separate tail-contraction domination used in UC22.

Passing CV18 by this \(L^2\) convergence proves CV1, including its lower bound, for the complete actual Gaussian record. The optional pure-noise comparison CV19 also passes: the pure-noise cubics converge in Gaussian third chaos by the same tensor square summability, and their orthogonality to the other noise degrees is preserved in \(L^2\).

The conditional expectations onto the increasing observation sigma-fields and the linear projections onto the increasing closed linear spans converge separately in \(L^2\). Their limits are respectively the full posterior \(M_{R,t}=E[X_R\mid Y(R,t)]\) and full linear projection \(L_{R,t}\). Thus their difference, its squared norm \(N_t\), and the correlations with \(H_{t,I_n}\) converge. Also \(J_{3,I_n}(R)\uparrow J_3(R)\). These facts pass CV22--25 to the complete observation, with
\[
 \widetilde X_{R,t}
 =L_{R,t}-\frac{1-t}{B(t)}t^{3/2}H_{R,t}.
\]
No monotonicity of the nonlinear advantage itself is assumed. All passages are performed at fixed \(R,t\); the resulting constants are independent of \(R\), of the finite boxes, and of the number of observations. No uniform-in-\(t\) limit exchange is needed to state the inequalities for every fixed strength.

## 8. The remaining response inequality

The exact missing direction for a fixed-strength equivalence is, for each fixed \(0<\tau<1\), a bound of the form
\[
 \boxed{\quad
 P_G(R,t)-P_{\rm lin}(R,t)
 \le C_\tau\,t^3V_RJ_3(R)
 \quad\text{for all real }R\ge1,\ 0<t\le\tau,
 \quad}
 \tag{CV28}
\]
with a finite scale-independent \(C_\tau\). Even the corresponding bound at one prescribed fixed \(t\in(0,1)\) is not supplied by the current inputs. FD gives instead a ratio upper bound \(1+2t/J_3(R)\) after dividing by \(J_3(R)>0\), which can diverge when \(J_3(R)\) tends to zero. CV23 and CV25 improve the lower/error bookkeeping but leave the same additive upper cost.

The new argument controls one explicitly specified family of cubic observables. Cauchy--Schwarz converts their correlation with the nonlinear posterior into a lower bound on the latter's norm. It does not control all other measurable directions in that posterior. Bounding the entire posterior residual by the cubic norm would reverse this logical direction without an additional approximation theorem.

One sufficient, stronger next estimate would be a relative estimator remainder, for example
\[
 E|E[X_R\mid Y]-L_{R,t}+t^{3/2}H_{R,t}|^2
 \le K_\tau t^4V_RJ_3(R)
 \qquad(0<t\le\tau).
\]
Together with CV1 and the triangle inequality, it would imply CV28. The actual established calibrated-estimator bound CV25 has \(2t\) in its cubic-normalized error and does not supply this estimate.

The six-occurrence decomposition closes because there are exactly nine crossing pairs to cancel and the six internal terms can be rewritten as the fourth cumulant of a dominated nonnegative source. No all-odd cumulant hierarchy or posterior expansion with a multiplicative remainder has been proved here. At positive observation strength the conditional spin law has a random, generally mixed-sign external field; zero-field cumulant signs cannot simply be carried into that posterior law. Existing mixed-field covariance domination and old posterior strong-convexity arguments are not new inputs of this manuscript and do not, without a further source-direction estimate, remove the upper remainder's trace or higher-order costs.

Accordingly this result makes the fixed-strength response sensitive linearly to any positive original \(J_3\) that might be established by a separate argument. It does not provide that positive witness, a Binder amplitude, a capacity estimate, an SQ intersection theorem, or the original full conformal-limit conjunction. It is also not a claim that a multiplicative upper bound is false: the issue is that the present paid inputs and the displayed cubic calculation have not proved it.

## 9. Exact inputs, overlap and actual reading scope

The direct mathematical inputs are the finite repeated-label switching interface, ordinary finite even-moment pairing proof, source-adapted resolvent, and limit construction in UC, together with the all-real Gaussian interface and response upper bound in FD. All new contractions and cancellations in CV9--19 are proved in this file. No sixth-Ursell positivity theorem, fixed-matching constant, coupling monotonicity, numerical Ising estimate, simulation, or finite-current enumeration is used as a premise.

The four direct own-unit files below were independently fetched at the published immutable commit 076dc7125d129100a4a32d8e0ea3400a5c3e0c6c and checked byte-for-byte against the frozen local inputs on 2026-10-09. The own-unit work path is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/. Counts are UTF-8 bytes and literal LF characters; SHA-256 and Git blob identities are both recorded.

| Input | Bytes / LF | Git blob |
|---|---:|---|
| [UC main: uniform-cubic-posterior.md](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/uniform-cubic-posterior.md) | 15968 / 278 | 29600010dd0c2aa71d48c72d6f1f78b8e368fbbe |
| [UC review: review-uniform-cubic-posterior.md](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-uniform-cubic-posterior.md) | 24601 / 343 | 15e060d9d63247d99f5551a7b13c04ebc60fbd69 |
| [FD main: finite-strength-deletion-energy.md](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/finite-strength-deletion-energy.md) | 16779 / 273 | 8f3f6ab6b46b35a64af11e5e6fbd081345caed0f |
| [FD review: review-finite-strength-deletion-energy.md](https://github.com/TheorySwampland/ising-model/blob/076dc7125d129100a4a32d8e0ea3400a5c3e0c6c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-finite-strength-deletion-energy.md) | 17647 / 197 | 834f036b6f95953ffa7b67fc8861ce03a9e1498e |

UC main SHA-256: 5c121b330f902572a18a55b5b38a7166b183d4eebe1d009aca4d9bec8da804c3. It was fully read, including every proof paragraph, for the earlier UC review, and freshly reread at LF 1--278 while preparing this author manuscript.

UC review SHA-256: 246e3b39866e02eeb7443d1b5c4237d2af8e75a2ca2a9176890270880da8f56c. This agent authored and fully read back that independent review before the new exploration; its unchanged exact body was rebound at the published commit. That authorship provides no independent-review status for the present manuscript.

FD main SHA-256: edcbd10879e669e1113897d7c43952dd7c10571640b96983a50cfb8d168b2f6a. It was fully read for the FD review and reread for UC. In this final author-preparation pass, LF 174--273 were freshly reread for the upper bound and original Gaussian/full-observation interfaces.

FD review SHA-256: e5058b11bf9957be2eb6d7e1e3c24340cd0c03069f5af27572a79083be4ea0f8. This agent authored and fully read back that independent review in batch 22; its unchanged exact body was rebound at the published commit. No new independent review of its ancestors is claimed.

Two own-unit overlap sources were also identified by their exact local bytes. They are context, not additional premises of the new cancellation. The published commit above is the commit communicated by root for the unchanged own-unit inputs; unlike the four direct files, these two overlap bodies were not newly fetched at that commit in this final pass.

| Context source | Bytes / LF | Git blob | Actual reading |
|---|---:|---|---|
| posterior-cubic-energy.md | 18837 / 283 | 1839577089baefe3086f2005038ed7e530201b0d | Full body for the earlier FD review; LF 1--115 reread for UC. No fresh complete batch 23 reread. |
| native-gain-response.md | 26158 / 449 | ac90a252703381f36e13c6a0771c3b250991ff28 | Fresh batch 23 reading of LF 1--180 only. No fresh complete reading of the main or its review. |

PE SHA-256: 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55. GN SHA-256: 7499a003e10961f2f18343be9ca5312b48413a0ef4d3a38bef7f91f2d52617f5.

PE concerns the already established cubic coefficient and its older noise-normal-ordered estimator in its stated logarithmic window. GN's selected part already uses mixed-field covariance domination and controls the additional gain of a native hard record after soft observation; its gain is a different quantity from the original single-record nonlinear advantage \(N_t\) considered here. Those selected readings reveal no prior version of CV13--18, but they do not support an exhaustive repository-wide priority claim.

For the specifically flagged sixth-order peer overlap, the following two complete bodies from unit 3.3.3 were read at immutable commit a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33. The unit path is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/.

| Peer source | Bytes / LF | Git blob |
|---|---:|---|
| [fixed-matching-sixth-ursell-and-initial-fourth-budget.md](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/fixed-matching-sixth-ursell-and-initial-fourth-budget.md) | 24049 / 277 | 5e3351da943f6e806f4743979ae4b14213e9fb6f |
| [review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md](https://github.com/TheorySwampland/ising-model/blob/a6834b85b7aa4ad7a7894b49afd5f04d8e7f4c33/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-fixed-matching-sixth-ursell-and-initial-fourth-budget.md) | 21225 / 149 | 7fdc6d795ea7dd41d7a8bd1dde518d1625796246 |

Peer main SHA-256: 7b97e16a1bf3b76d537179850143491c6752a769ad8fb7785d3388e09b740d1e. Actual complete reading: LF 1--180 and 181--277. Peer review SHA-256: 7b5d829d5f274d106eaec048a18c3bccb1dfb5933de0b2d8da296126c5ba8857. Actual complete reading: LF 1--75 and 76--149. These explicit ranges completed the reading after an initial larger connector display was truncated.

The peer's F1 fixed-matching sixth-Ursell bound and F25 improvement use a replica/switching or already credited coupling-monotonicity route. Its application is an initial fourth-order budget in a two-replica allocation experiment with an even conditional source. It explicitly does not claim the positive-time even-posterior remainder. This file uses the original single-replica Gaussian experiment and does not adopt F1, F25, sixth-cumulant positivity, or their ancestor inequalities as new premises. The useful overlap distinction is in the actual law and the exact contracted cancellation, not in claiming novelty for finite source switching or moment--cumulant algebra.

No fresh complete reading of the peer's Sylvester source, defect-clock, QL/TD/CH/PT ancestors, their checkers, or growing-degree-and-small-operator-physical-quotient main/review was performed for this exploration. Root separately reported that mixed-field covariance domination is already used in GN/PE and in the old posterior-tail work; that communication is not treated as a new proof input or as a fresh primary-source reading by this author.

All mathematics in this file is analytic. Programs used during the exploration were limited to source retrieval, byte equality, and content-identity metadata. There was no mathematical enumeration, simulation, density integration, test grid, or legacy checker replay. No repository file, batch 22 file, peer file, remote branch, issue, or message to another person was modified by this author exploration. The next step for adoption is a genuinely separate nonauthor review of this exact author body.
