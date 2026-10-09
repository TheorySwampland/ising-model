# Full visible-spin likelihood resampling: a bounded unresolved checkpoint

Ising 3.3.3, 2026-10-09 UTC. Author `/root/new_unit_intake`. This is an analytic research checkpoint, **not an independently reviewed result or a claimed new payment of the original frontier**. Root supplied the question and source navigation, no formula or proof. The source preparation was frozen before this note. The original non-Gaussian conformal-limit problem remains OPEN.

The following concrete common kernels use the entire positive projected likelihood, rather than replacing that density by a parity certificate. They give an exact two-sided error accounting. Their presently available estimates do not make both errors vanish. The full-spin low conditional source-probability tail below is unbounded at the scale needed. No claim of impossibility for another kernel is made. The elementary Bernoulli association and probability-mixture algebra are not new general statistical theorems.

## 1. Actual positive experiments

Use exactly PSK/PSE/GN's critical spin/coin probability space. The underlying two independent physical replicas have law eta. Conditional on both complete spins, Omega consists of independent eligible-edge coins of parameter p=1-exp(-4 beta_c); ineligible edges are absent. For a finite even source S let F_S mean that each complete Omega component intersects S evenly, and set
\[
 r_S=E[1_{F_S}\mid\sigma,\tau],\qquad g(S)=E r_S,\qquad h_S=r_S/g(S).
 \tag{L1}
\]
The actual positive spin inputs at ordered physical marks U=(a,b,x,y) are alpha_U=h_A eta and beta_U=h_C eta, with A=a triangle b, X=x triangle y, C=A triangle X. Write s=g(A),u=g(X),z=g(C). Physical repetitions remain in every sum; empty source has r=g=1. Every fixed finite source correlation in this model is positive.

The desired probabilities P^U,Q^U are the original whole proper-T records, under actual currents (A,empty) and (C,empty), respectively, with the same nominal (A,empty) policy. The ordinary-completion answer is retained; the next target-separating answer is not read. Their terminal/UI contract, all queried integer magnitudes, and fixed-mark likelihood (s/z)r_T are inherited unchanged. No success conditioning occurs.

The original full Gaussian weights and priors are
\[
 p_R(U)=W_4(U)su/V_R^2,\qquad
 q_R(U)=W_4(U)z/(c_RV_R^2),\quad
 W_4=w_aw_bw_xw_y,
 \tag{L2}
\]
where c_R=E X_R^4/V_R²=3-2 delta_R. Neither spin input equals eta in general. In particular r_C is not a signed insertion, an actual-current conditional overlap distribution, or a fair-color law given an NS history.

## 2. A concrete finite-parameter family

For an integer n>=1 define the measurable spin function
\[
 a_{n,U}=1-(1-r_C)^n.
 \tag{L3}
\]
A common kernel outputs a fresh Q^U record with probability a_n,U and a fresh P^U record otherwise. Auxiliary randomness is independent of the given input. Equivalently the Bernoulli decision can be described using n fresh eligible-coin configurations conditional on the visible spin pair and asking whether at least one is C-feasible. This description is statistical, not a finite algorithm: complete connectivity may be required. It does not read the actual input Omega, the original current, or a future original answer. The kernel itself is fully specified by L3 and the existing target probabilities.

Put d_U=TV(P^U,Q^U), with event-supremum convention. Conditional mixtures give exactly
\[
 e_{P,n}^U=d_U\,E_{\alpha_U}[1-(1-r_C)^n],\qquad
 e_{Q,n}^U=d_U\,E_{\beta_U}(1-r_C)^n.
 \tag{L4}
\]
This is a genuine change from the Q-exact certificate construction: finite n generally allows a Q error. Both errors are measured against the original conditional whole-record laws. A=empty or X=empty gives d_U=0 and zero errors even if the trigger mass is nonzero. C=empty gives r_C=1 and the input-ignoring Q kernel.

For completeness, r_C>0 holds exactly on the visible-component parity event H_C of PSE, up to the fixed conditional versions. Necessity is Omega subset D. For sufficiency, H_C permits pairing the finitely many source vertices within their D components and choosing finitely many finite paths realizing those pairs. Opening every edge of their finite union has positive conditional coin probability. This ensures F_C; no finiteness of the ambient D components is used. Thus a_n increases to 1_(H_C), and these kernels converge at every fixed R to PSE's sampler in their two conditional mixing coefficients. This limit supplies no uniform rate in R.

## 3. A paid positive-source cross moment

Conditional on the spin pair, F_A and F_C are increasing events of independent Bernoulli edges. Their finite-window versions can be defined by requiring finite connecting paths inside a box; they increase to the complete events. On a finite product of Bernoulli variables, association follows by induction: condition on the last bit, use nonnegative conditional covariance by the induction hypothesis, and then use the two-point covariance of the two increasing conditional means. Passing to increasing finite-window events preserves the inequality. Hence, with v_U=E[1_(F_A intersect F_C)|sigma,tau],
\[
 r_A r_C\le v_U,
 \qquad E v_U=B(F_A\cap F_C)=:h_U.
 \tag{L5}
\]
Only conditional product-coin association is used. This is not current FKG, an unconditional order on union supports, or an assertion of spin association for the source functions r_A,r_C. The old source parity identity is F_A intersect F_C = F_A intersect F_X.

Introduce the actual nonnegative moment
\[
 B_R^{\rm coin}=\frac1{V_R^2}\sum_U W_4(U)u\,E_\eta[r_A r_C].
 \tag{L6}
\]
Then L5 and GN/PSK's previously paid source sums give
\[
 0\le B_R^{\rm coin}\le H_R^{\rm GN}
 :=V_R^{-2}\sum_UW_4u h_U
 \le Z_R:=V_R^{-2}\sum_UW_4u z
 \le C R^{-2/3}.
 \tag{L7}
\]
The last inequality is old GN19/PSK13, not newly proved here. The n=1 P mixing error is exactly the L6 sum with d_U inserted. The elementary inequality 1-(1-r)^n<=nr yields, for every n and unchanged original prior,
\[
 E_{P,n}\le n B_R^{\rm coin}\le n Z_R.
 \tag{L8}
\]
This provides the P-side payment of the family. It does not pay the Q side or a whole-record relative-deficit rate. All conditional normalizers have canceled only against their own original mark factors.

## 4. Exact missing tail and the estimates which fail to pay it

The Q false-negative mass without the record-TV factor is
\[
 T_R(n):=\sum_U q_R(U) E_{\beta_U}(1-r_C)^n
 =\frac1{c_RV_R^2}\sum_UW_4 E_\eta[r_C(1-r_C)^n].
 \tag{L9}
\]
Consequently E_Q,n<=T_R(n). This is an expectation under the original proper-Q *input spin* experiment. It is not a proper-Q history occupation, a completion-weighted measure, or the untilted eta expectation without r_C. It includes all C=empty tuples, whose contribution is zero.

For 0<epsilon<1 define the directly testable input-tail quantity
\[
 L_R(\epsilon)=\frac1{c_RV_R^2}\sum_UW_4
 E_\eta[r_C\,1_{\{0<r_C\le\epsilon\}}].
 \tag{L10}
\]
An elementary split gives T_R(n)<=L_R(epsilon)+exp(-n epsilon). Thus one sufficient condition for this particular family to achieve two-sided vanishing error is an integer n_R and epsilon_R with n_R B_R^coin ->0, L_R(epsilon_R)->0 and n_R epsilon_R ->infinity. This is a conditional interface only. Neither this condition nor the required small-r_C tail has been proved for the actual model. The displayed variables are all under the original positive input, rather than an arbitrary surrogate kernel.

The currently automatic bound is much weaker. Maximizing x(1-x)^n on [0,1] at x=1/(n+1) gives
\[
 T_R(n)\le\frac{W_R^4}{c_RV_R^2}
 \frac{n^n}{(n+1)^{n+1}}
 \le\frac{M_R}{n+1},
 \qquad M_R=\frac{W_R^4}{c_RV_R^2},\quad W_R=\sum_vw_R(v).
 \tag{L11}
\]
It follows, in particular, that M_R B_R^coin ->0 would be sufficient: choose n_R comparable to sqrt(M_R/B_R^coin), with the B_R^coin=0 branch handled by an arbitrarily large n. This sufficient product condition is not established. The L10 tail condition can be used directly instead of L11; no claim of strict logical weakness in this actual model is made.

Using only the existing majorant Z_R in place of B_R^coin cannot certify convergence through L8/L11. Indeed GKS gives z>=su, so
\[
 Z_R\ge\frac{B_R^{(w)}}{V_R},\qquad
 B_R^{(w)}=\sum_{x,y}w_xw_yG(x-y)^2
 \ge\sum_xw_x^2.
 \tag{L12}
\]
The old all-real Gaussian comparisons W_R comparable to R³, sum w² comparable to R³, V_R comparable to R³ lambda_R and 1<=c_R<=3 imply
\[
 M_R Z_R\ge c\frac{R^6}{\lambda_R^3}\ge c'>0,
 \tag{L13}
\]
where the last step uses the old infrared upper bound lambda_R<=C R². Therefore there is no n_R for which both *these two displayed majorants* n_R Z_R and M_R/(n_R+1) tend to zero. Their product would tend to zero but equals (n_R/(n_R+1))M_R Z_R, bounded below for integer n_R>=1. This is a precise failure of this estimate combination in the actual Gaussian model. It is not a counterexample to vanishing actual errors, since both inequalities discarded substantial information, including d_U and the small-r_C distribution.

The same distinction prevents an unsupported inference from M_R B_R^coin or L_R to the physical Binder deficit. No lower bound for either actual error, no comparison to delta_R, and no positive native amplitude has been obtained here. In particular the Q source normalization in L9 cannot be replaced by the original pair prior to remove M_R.

## 5. Completion weights and limits

For any common nonnegative measurable record weight W(U,record), define D_U^W=integral W d|P^U-Q^U|, possibly infinite. The errors of the two mixtures as weighted full variation measures are exactly the corresponding L4 mixing coefficients times D_U^W. This observation preserves the entire ordinary-completion answer and any terminal flags; it does not bound D_U^W. For W=1, D_U^W=2d_U. For bounded signed scores one may use the usual factor 2 times TV; for growing/unbounded completed weights the unweighted bounds above are insufficient. There is no coupling identifying the sampled record with a selected original spin.

Every construction begins with the already established infinite critical physical spin/coin law and fixed finite source/proper-record contracts. Finite Bernoulli approximants are used only for L5's conditional association; the complete infinite events have already been defined, not inferred from a local current limit. At fixed R, Gaussian summability bounds every displayed source sum and c_R,V_R are the original full quantities. Countably many mark-conditional kernels are measurable and can be combined. Positive sums are restored before R varies. A scale-dependent n_R, if considered, is defined directly after these fixed-R constructions and does not change the original scale family. The n->infinity recovery of PSE is only a fixed-R statement.

## 6. Decision and next actual obligation

This investigation found a concrete full-likelihood interpolation and a model-specific obstruction to closing it with the presently paid source-sum and counting majorants. It did **not** produce a substantive new vanishing-error estimate or a lower bound for optimal spin simulation. The checkpoint therefore remains unadopted rather than being promoted as another solved frontier theorem. The visible-domain nonpercolation question of PSE/VDG and the low conditional-probability tail L10 are distinct missing inputs; neither is asserted to imply a new best-kernel characterization here.

A continuation could estimate L10, or the sharper positive conditional-coin moment L6, in the actual model and original source mixture. Such an estimate must keep its whole proper-record TV multiplier and completed-weight obligation separate. Alternatively a record-dependent output remixture could outperform this family; the general Blackwell criterion alone would only redescribe that problem. The old GN/FKM optimization and all prior authorship remain credited, and no additional ancestor review vote is created.
