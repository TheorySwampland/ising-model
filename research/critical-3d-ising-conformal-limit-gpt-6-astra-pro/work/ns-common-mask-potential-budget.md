# Original common-mask potentials: exact response energy and a fractional budget

Ising 3.3.1; P44 complete author candidate by p42_signed_bridge, with root's task and normalization checks credited below. Scratch only; independent nonauthor review and canonical adoption are separate. Original O1–O5 remain open. The original four Gaussian marks, P/N1 laws, NS queries, CR observation nu, ordinary completion tau, common mask L, retained region and old n_A are unchanged.

The new uniform bound is an original completed fractional response budget. For each fixed 1<p<2,
\[
E_P\sum_{k<\nu}\mathbf1_{E_k}(L_k-L_{k+1})R_k^{p-1}
\le \frac{E_{P_U}[\mathbf1_A\xi^p]}{2-p}
\le\frac{B_p^p}{2-p}.
\]
The proof uses the actual joint two-color answer kernel and the potential L R^(p-1). Its exact dissipative balance passes to the original stop by a proved uniformly integrable majorant; no second initial moment is assumed. A separate exact identity for the linear source excess Q=R-kappa isolates an actual downward-jump square energy and an ordinary covariance-decrement term. That linear identity does not furnish a vanishing first-moment or KL upper bound. These are bounds within the same original NS route, not an equivalence reduction of O3.

## 1. Original measure, supported answers and the stopped likelihood

Use the complete original record beta under the one-generating-pair law mu, with its independent original target. At each fixed real Gaussian width R, retain the full source w=w_R and V=V_G(w)>0:
\[
P(d\beta,dx\,dy)=\mu(d\beta)\pi(dx\,dy),\qquad
\pi(x,y)=\frac{w_xw_yG_0(x,y)}V,\qquad
P_U=\pi\otimes\pi,\quad U=(a,b,x,y).
\tag{FP1}
\]
The generating prior w_a w_b G_0(a,b)/V and both original current laws remain inside mu. All ordered physical coincidences remain. At original supported prefixes define
\[
R_k=\frac{g_{H_k}(S_{1,k}\triangle X)}
{G_0(x,y)g_{H_k}(S_{1,k})},\qquad
\kappa_k=\frac{g_{H_k}(X)}{G_0(x,y)},\qquad
Q_k=R_k-\kappa_k\ge0,\qquad X=\{x\}\triangle\{y\}.
\tag{FP2}
\]
GKS gives the last inequality. The initial value is R_0=xi>=1 and kappa_0=1. The exact initial density is xi=g_G(a triangle b triangle x triangle y)/[G_0(a,b)G_0(x,y)]. Thus its measure in every initial moment below is exactly P_U.

IH2 stops at T before answering a query whose deletion separates x,y, or at ordinary completion. The original CR observation satisfies nu<=T. For k<nu it has R_k<=Lambda, with the crossing answer retained. No cap on R_nu after a crossing is asserted. The ordinary original record still continues to tau; R is used as a proper likelihood only through T, never through the target-separating answer or at an arbitrary later ordinary prefix.

At k<nu let p_k(z),q_k(z) be the full original and proper first-shift joint two-color answer probabilities of FD/OC. Their supports agree. Indeed deletion of the queried edge does not separate x,y. Toggling those two labels within one post-deletion component changes no component parity, so each original first-color branch is feasible exactly when its shifted branch is feasible. The second-color kernel is unchanged. At a nonseparating forced bridge both kernels force the same first-color answer; the target-separating bridge is not answered before T. Consequently p_k(z)=0 implies q_k(z)=0. If integer magnitudes are also retained, their conditional kernel given parity is the same under both laws by IH; this preserves the joint support and likelihood ratio.

On the supported answer alphabet put
\[
u_k(z)=\frac{q_k(z)}{p_k(z)}
       =\frac{R_{k+1}(z)}{R_k},\qquad
\mathbb E_k u_k=1,\qquad
v_k=\operatorname{TV}(p_k,q_k)
   =\mathbb E_k(1-u_k)_+=\mathbb E_k(u_k-1)_+.
\tag{FP3}
\]
Here \(\mathbb E_k=E_P[\,\cdot\mid\mathcal F_k]\) uses the original joint answer law p_k at the actual prefix; the retained region remains the separate event E_k. Null p=q=0 answers can be omitted. There is no p=0,q>0 term to drop: such a term is excluded by the preceding support proof. The same formulas hold for four parity-pair answers or the countable complete answer including its common ancillary magnitudes.

IH7–8 give the proper terminal density R_T, with E_P[R_T|U]=xi and
R_(n wedge T)=E_P[R_T|mathcal F_n]. This conditional-density identity, rather than a nonnegative local-martingale assertion, will supply the terminal passage.

## 2. Actual losses and the exact linear response energy

Use the unchanged initial event A and common mask
\[
L_0=\mathbf1_A\xi,\qquad
L_{k+1}=L_k\min(1,u_k),\qquad
0\le L_k\le\mathbf1_A\min(\xi,R_k).
\]
The bounds follow directly from the nonincreasing L and L_(k+1)/R_(k+1)=(L_k/R_k) min(1,u_k^(-1)), whose initial value is 1_A. Freeze L at nu. At a live step put lambda_k=L_k-L_(k+1), and put lambda_k=0 after nu. For the same original predictable retained region E define
\[
h_k=\mathbf1_{\{k<\nu\}}\mathbf1_{E_k}\lambda_k,\qquad
\mathcal H_E(F)=E_P\sum_kh_kF_k,\qquad
\sum_k\lambda_k=\mathbf1_A\xi-L_\nu.
\tag{FP4}
\]
Write mathcal H_all for the same measure without the retained-region restriction, and M_all=mathcal H_all(1)<=Gamma(A)<=3. Marked scores inside these sums are evaluated only at supported k<nu and set to zero elsewhere; they never require a likelihood at a later ordinary prefix. This is the actual OC answered-loss completion: the original-heavy answer and the true original continuation remain inside a function of beta. Only for a predictable score may OC11 replace lambda_k by its conditional mean L_k v_k.

The queried edge is determined before its answer. Therefore kappa_(k+1) and Delta kappa_k=kappa_k-kappa_(k+1)>=0 are predictable. On k<nu, FP3 gives the exact original one-step identity
\[
\boxed{
\mathbb E_k[L_{k+1}Q_{k+1}]
=L_k(Q_k+\Delta\kappa_k)-\mathbb E_k[\lambda_kQ_{k+1}].
}
\tag{FP5}
\]
All quantities are finite at a fixed supported prefix. This formula keeps the post-answer Q_(k+1) inside its actual lambda-weighted expectation.

To convert it to the pre-answer response, use lambda_k=L_k(1-u_k)_+ and
Q_(k+1)=Q_k+R_k(u_k-1)+Delta kappa_k. With
\(d_k^{\rm down}=\mathbb E_k(1-u_k)_+^2\), direct substitution yields
\[
\boxed{
L_kv_kQ_k
=L_kQ_k-\mathbb E_k[L_{k+1}Q_{k+1}]
 +L_kR_k d_k^{\rm down}
 +L_k(1-v_k)\Delta\kappa_k .
}
\tag{FP6}
\]
The second correction is a true downward-jump square energy:
\(\mathbb E_k[\lambda_k(R_k-R_{k+1})]=L_kR_kd_k^{\rm down}\ge0\).
The last term equals \(\mathbb E_k[L_{k+1}\Delta\kappa_k]\). It cannot be omitted when switching from the post-answer to the pre-answer source excess.

The signed potential increments in FP6 are absolutely integrable at every fixed original CR cap, without an initial second-moment hypothesis. In fact
\[
\begin{aligned}
E_P\sum_{k<\nu}L_k|R_{k+1}-R_k|
 &=2E_P\sum_{k<\nu}L_kR_kv_k\le2\Lambda M_{\rm all},\\
E_P\sum_{k<\nu}\lambda_kQ_{k+1}
 &\le\Lambda M_{\rm all}.
\end{aligned}
\]
For the second line, lambda_k>0 implies R_(k+1)<R_k<=Lambda, and 0<=Q_(k+1)<=R_(k+1). Also sum L_k Delta kappa_k<=1_A xi(1-kappa_beta), where kappa_beta=G_(H_beta)(x,y)/G_0 is evaluated on the complete original record. Since
Delta(LQ)=L_k Delta R_k+L_k Delta kappa_k-lambda_k Q_(k+1), this proves
\[
\boxed{
E_P\sum_{k<\nu}|\Delta(LQ)_k|
\le3\Lambda M_{\rm all}
  +E_P[\mathbf1_A\xi(1-\kappa_\beta)]<\infty .
}
\tag{FP7}
\]
The initial L_0Q_0=1_A xi(xi-1) need not have a uniformly bounded expectation. FP7 instead proves integrability of the paired difference L_0Q_0-L_nu Q_nu; it is identically zero on nu=0. No subtraction of two possibly infinite endpoint expectations is made.

Multiplying FP6 by the original predictable retained indicator and using FP7 gives the exact completed equality
\[
\boxed{
\mathcal H_E(Q)=\mathcal P_E+\mathcal E_E^\downarrow+\mathcal K_E ,
}
\tag{FP8}
\]
where
\[
\begin{aligned}
\mathcal P_E&=E_P\sum_{k<\nu}\mathbf1_{E_k}
       [L_kQ_k-L_{k+1}Q_{k+1}],\\
\mathcal E_E^\downarrow&=E_P\sum_k h_k(R_k-R_{k+1})\ge0,\\
\mathcal K_E&=E_P\sum_{k<\nu}\mathbf1_{E_k}
                 L_{k+1}\Delta\kappa_k\ge0 .
\end{aligned}
\]
All three are finite at fixed Lambda. For the unselected full sum only, P_all=E_P[L_0Q_0-L_nu Q_nu], as an integrable paired difference. A retained indicator does not telescope away.

Restore the full original target prior before using the ordinary loss:
\[
E_P(1-\kappa_\beta)
=E_\mu\left[1-\frac{V_{H_\beta}(w_R)}V\right]
=l_R\le\delta_R.
\]
Thus 0<=K_E<=E_P[1_A xi(1-kappa_beta)]<=B_p l_R^(1-1/p) on exactly the original IP-H family. This pays the ordinary term in FP8. The downward square energy and selected signed potential are not proved small; FP8 is not a comparison of mathcal H_E(Q) to the original total KL.

## 3. A fractional common-mask potential and its exact dissipation

Fix 0<alpha<1 with C_alpha:=E_(P_U)[1_A xi^(1+alpha)]<infinity, and use the original observation without modification. Define the stopped potential
\[
\Psi_{\alpha,n}
 =L_{n\wedge\nu}R_{n\wedge\nu}^{\,\alpha}.
\tag{FP9}
\]
At a supported live prefix,
\(\mathbb E_k\Psi_{\alpha,k+1}
=L_kR_k^\alpha\mathbb E_k[\min(1,u_k)u_k^\alpha]\).
Define the predictable coefficients
\[
\begin{aligned}
D_{\alpha,k}
&=\mathbb E_k[u_k-\min(1,u_k)u_k^\alpha],\\
A_{\alpha,k}
&=\mathbb E_k\!\left[
 \mathbf1_{\{u_k\le1\}}u_k(1-u_k^\alpha)
 +\mathbf1_{\{u_k>1\}}
       \{1+\alpha(u_k-1)-u_k^\alpha\}\right].
\end{aligned}
\]
Both are nonnegative. For u<=1 the first integrand u-u^(1+alpha)>=0. For u>1, concavity gives
u-u^alpha>=(1-alpha)(u-1); the remaining tangent error
1+alpha(u-1)-u^alpha is nonnegative. Therefore
\[
\boxed{
D_{\alpha,k}=(1-\alpha)v_k+A_{\alpha,k},\qquad
\Psi_{\alpha,k}-\mathbb E_k\Psi_{\alpha,k+1}
 =L_kR_k^\alpha[(1-\alpha)v_k+A_{\alpha,k}].
}
\tag{FP10}
\]
The lower bound by (1-alpha)(u-1) is used on u>1 only; no false pointwise lower bound by the downward variation is asserted on every u. Equality of the two mean variations in FP3 is what converts the upward term into the actual original loss budget v_k.

## 4. The genuine terminal passage requires no E xi squared

The scalar inequality min(1,u)u^alpha<=u holds for every u>=0. Multiplication along the actually observed answers gives the pathwise domination
\[
0\le\Psi_{\alpha,n}
\le\mathbf1_A\xi^\alpha R_{n\wedge\nu}.
\]
Set Z_alpha=1_A xi^alpha R_T. The proper conditional law in IH7–8 and the initial measurability of xi and A give
\[
E_PZ_\alpha=E_{P_U}[\mathbf1_A\xi^{1+\alpha}]=C_\alpha,
\qquad
\mathbf1_A\xi^\alpha R_{n\wedge\nu}
=E_P[Z_\alpha\mid\mathcal F_{n\wedge\nu}].
\tag{FP11}
\]
This is an integrable comparison random variable, not a replacement sampling law. Conditional expectations of one integrable variable are uniformly integrable: truncate Z_alpha by a fixed bound and use the uniformly small L1 error E[(Z_alpha-bound)_+]. Domination therefore makes the nonnegative family Psi_(alpha,n) uniformly integrable. Since nu<=T is almost surely finite under the original law, Psi_(alpha,n) stabilizes pointwise at L_nu R_nu^alpha and converges to it in L1. This argument does not require a cap on the crossing answer, an expected query count, a moment of R_nu^p under P or any R defined beyond T.

At every bounded horizon, conditional iteration of FP10 is legitimate because FP11 gives integrability. The nonnegative dissipation sums then increase to the original nu-sums. UI on the potential and monotone convergence on those sums prove the exact balance
\[
\boxed{
C_\alpha
=E_P[L_\nu R_\nu^\alpha]
 +(1-\alpha)E_P\sum_{k<\nu}L_kR_k^\alpha v_k
 +E_P\sum_{k<\nu}L_kR_k^\alpha A_{\alpha,k}.
}
\tag{FP12}
\]
Fatou alone would already give an upper budget for the nonnegative sums; FP11 supplies the stronger equality. No uncontrolled endpoint term is discarded.

## 5. Actual completed consequences and their limit

The score R_k^alpha is predictable. Only for this score, OC11 and FP12 give
\[
\boxed{
\mathcal H_E(R^\alpha)
\le\mathcal H_{\rm all}(R^\alpha)
\le\frac{C_\alpha}{1-\alpha},\qquad
E_P[L_\nu R_\nu^\alpha]\le C_\alpha .
}
\tag{FP13}
\]
These means use the actual h_k throughout. If a genuinely future-dependent nonnegative score F_k satisfies F_k<=c_0 R_k for a fixed finite c_0>=0, first use the pointwise bound F_k^alpha<=c_0^alpha R_k^alpha. It follows that mathcal H_E(F^alpha)<=c_0^alpha C_alpha/(1-alpha). No future F is left inside a predictable compensator substitution.

On exactly the original IP-H family, choose the same fixed 1<p<2 and alpha=p-1. CR7 gives ||xi||_(L^p(P_U))<=B_p, so C_alpha<=B_p^p. In particular
\[
\boxed{
\mathcal H_E(Q^{p-1})
\le\mathcal H_E(R^{p-1})
\le\frac{B_p^p}{2-p},\qquad
E_P[L_\nu\mathbf1_C]
\le\Lambda^{-(p-1)}E_{P_U}[\mathbf1_A\xi^p].
}
\tag{FP14}
\]
Here C is the original CR crossing flag. Its inequality follows from R_nu>Lambda on C and the second bound in FP13. It is a bound for the common-surviving density L_nu on the original crossing event, not for the proper first-source crossing mass n_A. No new target or source threshold is chosen.

FP13–14 are uniform finite budgets, not vanishing upper bounds for a first-power response. The same original pre-query cap only gives
mathcal H_E(Q)<=Lambda^(2-p)B_p^p/(2-p), which does not vanish as the original Lambda grows. The proof has not removed the exponent p-1, taken a p=2 endpoint, or supplied a uniformly bounded E xi^2. It proves a moment under the finite actual completion, not a late or stopped Lp likelihood moment under P or N1. It also does not identify the original KL or retained disagreement mass with this fractional moment. The separate bounded-response lower-comparison author work is not a premise here.

## 6. Critical law, source scope and authorship

The finite support and density identities pass by IH's existing fixed-source finite-deletion critical construction. The original stopped conditional laws are proper in that construction, with countably many finite records; this is precisely the input used in FP3 and FP11. The common mask and the actual residual-answer completion are the same FD/OC objects. All infinite sums in the fractional proof are nonnegative before the exact limit, and FP11 proves the needed UI. FP7 separately supplies absolute integrability for the signed linear-potential sum. The original critical common observation is defined directly; no stopping test is passed through a weak limit.

The full Gaussian marks in FP1 are retained at each fixed real R. Computing E Z_alpha conditions on the original U and uses E[R_T|U]=xi; neither mark prior is replaced and no target cancellation is guessed. Only after this actual measure is fixed is the existing initial IP-H moment invoked for uniformity as R varies. There is no new H assumption on a random graph and no replacement of n_A.

Fresh source reading for this author in P44: IH raw LF1–115 and OC raw LF49–123, including the original pre-separation support and complete original loss kernel; SD raw LF130–215 and HG raw LF126–190 were read only to distinguish the existing selected-kernel entropy potential and second-color normal-completion Hellinger route. Those latter two are not mathematical premises of the new fractional budget. Prior personal complete FD, OC, SG and RI readings and the previously selected CR/IH ranges remain at their unchanged identities, with exact scopes in the ledger. The bounded own-work keyword/tag searches were navigation only, not a semantic or literature-wide novelty audit. No peer theorem or external primary paper is newly adopted.

This author derived the fractional potential, its exact relative dissipation, the proper-terminal UI majorant, the true completed fractional budget, and the linear pre/post-response square-energy identity with its absolute-integrability proof. Root posed the actual one-step identity and requested the original joint support, source normalization, old observation, full Gaussian mixture and 1<p<2 endpoint checks. Another author communicated an independent L-only convex-potential comparison; none of that separate manuscript is an input here. Mathematical messages and checks remain author contributions, not independent review. The alpha=0 loss telescope is the already credited OC mass identity; the selected SD entropy potential and the HG second-color Hellinger budget keep their original distinct roles.

Only this new scratch manuscript and its ledger are written. P43 and earlier frozen targets, canonical files, peer units and remote refs are unchanged. No simulation, enumeration or mathematical checker is used. This complete author candidate awaits a new independent nonauthor review. The bounded fractional budget and exact residual accounting do not solve O1–O5.
