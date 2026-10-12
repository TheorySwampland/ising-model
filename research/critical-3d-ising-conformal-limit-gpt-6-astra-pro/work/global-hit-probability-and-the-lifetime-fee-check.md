# The original global hit probability and the lifetime fee check

Ising 3.3.1. Sole author: /root/peer_audit_c. A separate bounded follow-up to the actually accepted APT-v1-R1 and ATW-v1, 2026-10-12 UTC. This new note still requires its own complete noncontributor review; no old freeze is changed.

**Outcome.** The global-hit/time split of the whole attachment fee is already APT18–19, and is credited there. The check below shows that its susceptibility-times-hit input cannot tend to zero on the very H family used for the initial density estimate. This remains true when the crude boundary union bound is replaced by the *actual original global boundary-hit probability*. Removing the physical cap by ATW's initial-density truncation does not remove that obstruction. A shifted-target calculation also shows that the lower bound need not be carried by either internally repeated mark pair.

This is a lower bound for an original unweighted hit probability at its susceptibility scale, and a lower bound for the particular analytic upper certificate. It is **not** a lower bound for the actual attachment fee, its initial gate, its retained P60.28 part, or any positive response. The full original weighted fee remains unpaid. No new name or ownership is assigned to APT's time split.

## 1. Original law and the old finite identities

For fixed real \(R\ge1\), use the same critical free nearest-neighbour Ising covariance \(G_0\), full Gaussian, and normalizers:
\[
\begin{gathered}
w_z=e^{-|z|_2^2/(2R^2)},\quad Z_R=\sum_z w_z,\quad
F_z=\sum_a w_aG_0(a,z),\quad \lambda_R=F_0,\\
V_R=\sum_z w_zF_z,\quad q_*=\lambda_R^2/V_R,\quad
\delta_R=(3V_R^2-\langle M_w^4\rangle)/(2V_R^2),\\
\pi_R(a,b)=w_aw_bG_0(a,b)/V_R,\\
P_R(d\Omega)=\pi_R(a,b)\pi_R(x,y)
P_G^{a\triangle b,\varnothing}(dN_1,dN_2).
\end{gathered}
\tag{1}
\]
Independence is between the two ordered pairs; the coordinates in either pair are correlated. All physical repetitions remain in \(P_R\). Write \(\mu_R\) for the marginal on \((a,b,N_1,N_2)\). Let \(K\) be the complete positive-union component containing physical \(a\), with its genuine marked vacuum component when \(a=b\). It is not replaced by the queried support or an auxiliary-current component.

The complete original-law identities in [GN6–9](ns-current-event-target-balls.md), with its [complete review](review-p46-current-event-target-balls.md), give
\[
\begin{gathered}
G_0(a,b)P_G^{a\triangle b,\varnothing}(z\in K)
=G_0(a,z)G_0(b,z),\\
\mu_R(z\in K)=F_z^2/V_R,\qquad
\pi_{R,1}(z)=w_zF_z/V_R,\\
w_z\lambda_R\le F_z\le\lambda_R,\qquad
\lambda_R\sum_z w_z^2\le V_R\le\lambda_R Z_R,\qquad
q_*\le8\delta_R,\\
\frac{\sum_z w_z^4}{Z_R}=\frac{Z_{R/2}}{Z_R}\ge\frac18 .
\end{gathered}
\tag{2}
\]
The spectral ceiling, Gaussian reflection lower bound, exact one-visit switching identity and Poisson ratio in (2) are old inputs, not new theorems here. Their complete-component critical passage is retained. In particular (2) includes repeated physical generating and visited labels.

For the fee comparison keep precisely ATW1–7's original proper observation, all queried integer counts, both actual currents, the original finite live cap \(\Lambda>1\), predictable \(b_\lambda\in[0,1]\), and bounded completed physical \(H_\lambda\in[0,1]\). In its notation
\[
\begin{gathered}
\xi=\frac{g_G(a\triangle b\triangle x\triangle y)}
 {G_0(a,b)G_0(x,y)},\quad
\bar h_k=\mathbf1_{\{k<\nu\}}(L_k-L_{k+1}),\\
a_k^H=\bar h_km_\lambda b_\lambda d_{C,\lambda}H_\lambda,\quad
M_H=E_{P_R}\sum_k a_k^H\le3,\quad
B_p(R)=\|\xi\|_p,\quad r_p=1-1/p .
\end{gathered}
\tag{3}
\]
Here \(m_\lambda\) still contains the original Far mask and \(r_0\), while \(d_C=\omega_\lambda\mathfrak t_\lambda/\varpi_\lambda\) is the same original auxiliary-hit fraction. The full physical reconstruction \(\Pi_\lambda^{\rm orig}\), including the true second-current mixture, all factorial counts and the exterior allocation square, is exactly ATW3–4/P60.4–8. None is reweighted here. Zero, nonheavy and unsupported branches keep their old zero conventions. The actual \(H^{\rm rem}\) in ATW16 is allowed, with its original light-component and large-connector restrictions.

For integer \(L\ge0\), let \(\mathsf B_L=\{K\cap Z_L(x,y)\ne\varnothing\}\), using the original inner boundary union for \(L\ge1\), and \(Z_0(x,y)=\{x,y\}\). Set
\[
\beta_R(L)=P_R(\mathsf B_L),\qquad
\beta_R^\circ(L)=P_R(\mathsf B_L,\ a\ne b,\ x\ne y).
\tag{4}
\]
These are probabilities in (1), without a new conditional law or an initial selection gate. ATW5 supplies \(a_k^H\le\min(\Lambda,\xi)\mathbf1_{\mathsf B_L}\); it does not replace the sum in (3) by a telescoping sum on this future event.

## 2. A shifted original target hit, with the two diagonal costs retained

For a deterministic \(d\in\mathbb Z^3\), summing only the second target coordinate and using (2) gives the exact original-law formula
\[
p_R(d):=P_R(x+d\in K)
=\frac1{V_R^2}\sum_xw_xF_xF_{x+d}^2
\le q_* .
\tag{5}
\]
The lower estimates in (2), and then \(V_R\le\lambda_RZ_R\), give
\[
\frac{p_R(d)}{q_*}
\ge\frac{\lambda_R}{V_R}\sum_xw_x^2w_{x+d}^2
\ge\frac1{Z_R}\sum_xw_x^2w_{x+d}^2 .
\]
Reflection of \(x\) to \(-x\) in this nonnegative Gaussian sum proves
\[
\begin{split}
\sum_xw_x^2w_{x+d}^2
&=e^{-|d|_2^2/R^2}\sum_xw_x^4e^{-2x\cdot d/R^2}\\
&=e^{-|d|_2^2/R^2}\sum_xw_x^4
       \cosh(2x\cdot d/R^2)
\ge e^{-|d|_2^2/R^2}\sum_xw_x^4 .
\end{split}
\]
Consequently
\[
\boxed{\quad \frac18e^{-|d|_2^2/R^2}q_*
\le p_R(d)\le q_*.\quad}
\tag{6}
\]
This uses the original target marginal, not a uniform distribution in a box. The shifted Gaussian is a summand in the proof, not a replacement prior.

For the generating diagonal, apply the first line of (2) before summing that pair. The elementary \(0\le G_0\le1\) and \(0<w_a\le1\) yield
\[
\begin{split}
P_R(a=b,\ x+d\in K)
&=\frac1{V_R^2}\sum_xw_xF_x
       \sum_a w_a^2G_0(a,x+d)^2\\
&\le \frac1{V_R^2}\sum_xw_xF_xF_{x+d}
\le\frac{\lambda_R}{V_R}=\frac{q_*}{\lambda_R}.
\end{split}
\]
For the target diagonal use its actual probability \(w_x^2/V_R\), and \(V_R\ge\lambda_R\sum_xw_x^2\):
\[
P_R(x=y,\ x+d\in K)
=\frac1{V_R^2}\sum_xw_x^2F_{x+d}^2
\le\frac{\lambda_R^2\sum_xw_x^2}{V_R^2}
\le\frac{q_*}{\lambda_R}.
\]
Subtracting the union of these two events, with their intersection harmlessly counted twice, proves
\[
P_R(x+d\in K,\ a\ne b,\ x\ne y)
\ge q_*\left[\frac18e^{-|d|_2^2/R^2}
                       -\frac2{\lambda_R}\right]_+ .
\tag{7}
\]
This is an analytic restriction of the full law, not removal of diagonal terms from its definition. All cross-pair coincidences remain. Taking \(d=L e_1\) for \(L\ge1\), or \(d=0\) for \(L=0\), selects one point of the original \(Z_L(x,y)\). Thus (6)–(7) also lower-bound the two probabilities in (4).

## 3. What the already stipulated H envelope forces

Use the exact [IP-H](ns-conditional-prefix-information.md) family, with one fixed constant \(A<\infty\):
\[
G_0(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R.
\end{cases}
\tag{8}
\]
The [complete combined P26 review](review-p26-source-capacity-information.md) is read in full; only its IP contract is used. The existence of a collapsing subfamily satisfying (8) is not asserted. The onsite consequence below was already explicitly recorded in [ST's discussion following ST18](ns-sliced-active-ray-cost.md); that elementary observation is credited, not rediscovered.

Since \(G_0(0)=1\), (8) gives \(\lambda_R\ge A^{-1}R^{3/2}\). The decreasing one-dimensional Gaussian and its integral give
\[
Z_R\le(1+\sqrt{2\pi}R)^3\le C_{\rm G}R^3,\qquad
C_{\rm G}=(1+\sqrt{2\pi})^3 .
\]
Together with the unchanged \(V_R\) in (2), this yields
\[
\lambda_Rq_*=\frac{\lambda_R^3}{V_R}
\ge\frac{\lambda_R^2}{Z_R}
\ge c_H:=\frac1{A^2C_{\rm G}}>0,\qquad
\delta_R\ge\frac1{8AC_{\rm G}}R^{-3/2}.
\tag{9}
\]
Combining (6)–(9), still in the original probability (1), gives the quantitative bounds
\[
\begin{gathered}
\lambda_R\beta_R(L)\ge \frac{c_H}{8}e^{-L^2/R^2},\\
\lambda_R\beta_R^\circ(L)
\ge c_H\left[\frac18e^{-L^2/R^2}
                        -\frac2{\lambda_R}\right]_+ .
\end{gathered}
\tag{10}
\]
Suppose now that the same already specified family has \(0<\delta_R\le1/2\) and \(\delta_R\to0\), with the old \(L_R=O(\log(1/\delta_R))\). Equation (9) forces \(R\to\infty\), \(\lambda_R\to\infty\), and \(L_R=O(\log R)=o(R)\). Hence
\[
\liminf \lambda_R\beta_R^\circ(L_R)\ge c_H/8,
\qquad
\liminf \lambda_R\beta_R(L_R)\ge c_H/8 .
\tag{11}
\]
This does not give a positive unscaled limiting hit probability. In particular it is compatible with the old \(\beta_R(L_R)\le c_{L_R}q_*\) tending to zero. The nondegenerate-pair version rules out explaining (11) solely by empty nominal runs or diagonal target pairs; it still does not insert the proper initial gate or actual attachment weight.

## 4. Consequence for the existing full-fee calculation

For \(R\ge R_0\), \(s>0\), the same counting argument as [APT18–19](actual-attachment-prefix-tails-r1-scope.md) allows its boundary union bound to be replaced by the exact \(\beta_R(L)\). At most \(\lfloor s\lambda_R\rfloor\) original queries have \(N_k=k+1\le s\lambda_R\). The old APT13 tail therefore gives
\[
M_H\le\Lambda s\lambda_R\beta_R(L)
 + B_p(R)[\min\{1,C_\tau s^{-1/2}\}]^{r_p},
\qquad M_H\le3 .
\tag{12}
\]
This is APT's existing mechanism, not a new full-fee theorem. Its original parameter is
\(\Lambda\lambda_R\min\{1,c_Lq_*\}\), which is at least
\(\Lambda\lambda_R\beta_R(L)\). By (11), under the old
\(\Lambda_R=\delta_R^{-\theta}\), \(0<\theta<1\), both these parameters diverge on the stipulated collapsing family. The formerly merely unverified sufficient balance in that particular calculation cannot be achieved there.

For completeness, even removing \(\Lambda\) by the elementary ATW6–7 truncation does not solve this problem. On \(\{\xi\le A_\xi\}\), the early-query majorant is \(A_\xi s\lambda_R\beta_R(L)\). The initial high-density event costs at most \(B_p(R)^pA_\xi^{1-p}\); future \(H\) is dropped before the permitted unread-first projection, as in ATW6. Taking \(A_\xi=B_p(R)[s\lambda_R\beta_R(L)]^{-1/p}\) yields exactly
\[
M_H\le U_R(s):=\min\left\{3,\,
2B_p(R)[s\lambda_R\beta_R(L)]^{r_p}
+B_p(R)[\min\{1,C_\tau s^{-1/2}\}]^{r_p}\right\}.
\tag{13}
\]
No physical cap, initial event, current law, allocation or query kernel is changed by this analytic cutoff. Equations (12)–(13) bound the same unnormalized fee, including its full \(H^{\rm rem}\) subfee.

Fix \(1<p<2\) and the same original initial moment assumption. Eventually (11) gives \(\lambda_R\beta_R(L_R)\ge c_0:=c_H/16\), while \(B_p(R)\ge E\xi=3-2\delta_R\ge2\). For \(s\le1\) the second term inside (13) is at least \(2\min(1,C_\tau)^{r_p}\); for \(s\ge1\) the first is at least \(4c_0^{r_p}\). Thus the *known analytic expression* obeys
\[
\inf_{s>0}U_R(s)\ge
\min\{3,\ 2\min(1,C_\tau)^{r_p},\ 4c_0^{r_p}\}>0
\tag{14}
\]
for all sufficiently large family scales. The fixed positive ordinary-law constant \(C_\tau\) is the original one from APT. The lower bound in (14) is a lower bound on this upper certificate, not on \(M_H\). Adding the unknown exact cap \(M_H\) to its displayed minimum would plainly not prove a small upper bound without already knowing the desired result.

## 5. Fixed-law passage, deduplication and the actual remaining input

Equations (5)–(7) are nonnegative Gaussian sums in the already constructed critical probability (1). The complete-component membership identity has GN's fixed-mark, genuine free outer-volume and complete-root passage before full fixed-\(R\) source restoration. The shifted physical mark \(x+d\) is fixed in each such summand. No nonlocal current event is passed through bare cylinder convergence, and no outer volume is coupled to \(L_R\) or \(R\). Temperature continuity and a new infrared bound are unnecessary here. The countable query sums in (12)–(13) use the same established completed law and the previously proved APT tail.

The new check applies the old exact one-visit Gaussian formulas to a shifted target, subtracts both actual internally repeated-pair contributions, and tests the existing lifetime certificate against the same H assumption. GN owns the unshifted calibration and Gaussian inequalities; ST already records the onsite H consequence; APT owns the time split; ATW owns its initial-density application. This is bounded source comparison, not an exhaustive repository or literature priority claim. New peer333 ENTRY metadata was only navigated at a fixed ref and is not a premise.

The failed step would be to treat the global event \(\mathsf B_L\) as enough information about the actual query-indexed weight. Its probability ignores when that component is visited, the original initial gate, the old Far and other physical masks, the actual answered decrease, and the source-normalized auxiliary-hit/allocation factor. Even on the nondegenerate-pair event, \(K\) may contain unqueried support. None of those factors has a lower bound in (10)–(11), and none is declared paid. They must remain in any useful estimate of the original joint fee.

Accordingly this check does not establish vanishing or positive total P60.28 mass, positive original Gaussian-pool response, an inverse-response budget, same-output \(p^{-3}\), Gram \(T_0\), PS16, or any of O1–O5. It closes the particular global-hit times susceptibility certificate as a route to a vanishing bound on the stated H-collapse branch, without deciding whether a genuinely joint original-weight argument can do so.

The author formed this follow-up independently after the ATW freeze. Root assigned the actual-fee goal and cautioned against duplicating APT18–19; no formula, parameter, proof or repair was provided. ATW's full independent review was actually received and accepted before this note's final formation. Existing ATW, APT, R2C, peer and canonical objects remain byte-identical. All mathematics is analytic; tools were limited to read-only source retrieval and self-written text/JSON/copy/bytes/hash/clock administration. No mathematical program, CAS, simulation, enumeration, received helper, Git CLI or AGENTS2 was used.
