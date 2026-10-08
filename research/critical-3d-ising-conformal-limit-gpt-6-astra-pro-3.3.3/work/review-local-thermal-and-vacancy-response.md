# Complete independent review of local thermal and vacancy response

Adopted in Ising 3.3.3, batch 77, as the one complete independent nonauthor review of [LT1–LT25](local-thermal-and-vacancy-response.md). The frozen 327-LF report is unchanged. Root and review_native_initial_cost are authors; the reviewer's prior VT authorship and original AV review remain historical roles. [Exact frozen texts](../input/local-thermal-intake/frozen-manuscripts.json); [source scope](../input/local-thermal-source-audit.md).

2026-10-08 UTC. **Ising 3.3.3. Reviewer: current_six_degree_continuation. PASS for LT1–LT25 and all stated finite, fixed-scale, and same-SQ consequences. No mandatory mathematical revision was found.**

The result is a two-sided comparison between the actual annealed vacancy derivative and the weighted physical thermal covariance in that same spin law. It does not estimate that covariance from below by a macroscopic positive quantity. The mean-screen zero tail, native or hard recovery, positive original Binder amplitude, and original non-Gaussian conformal scaling-limit theorem remain open.

## 1. Exact object, independence, and scope

The reviewed author v1 is local-thermal-activity-comparison/local-thermal-and-vacancy-response.md: **28,637 bytes / 347 LF**, SHA-256 **d04e2547e59ea1bb23e8e33ad37f0df94b034da1846385164c6ef64e6e1e779d**, Git blob **b51b554552634e927890d3b70d7162e5749af607**. Its complete 341-LF source ledger and 168-LF author freeze were independently retrieved, identity-checked, and read in full. The declared freeze is 2026-10-08 14:24:28 UTC; the author reports complete readback at 14:24:41 UTC. My first retrieval of the new objects was at 14:25:52 UTC, after receiving the frozen review assignment.

The new LT authors are review_native_initial_cost and root. Both supplied mathematical steps before freeze and are not its independent reviewers. I did not read, derive, comment on, or help prepare the new LT proof before its freeze. I am the author of antecedent VT and the original independent reviewer of antecedent AV. I also authored earlier IHR/DV/CT contributions and reviewed other earlier own-unit manuscripts. These historical roles are disclosed; this is not another independent vote on any of those ancestors. In particular, root's old independent VT review remains an old VT review, while root is a coauthor of the present LT.

The finite theorem uses a simple finite zero-field graph with physical couplings \(0\le J_e\le J_*\), bounded incident physical degree and coupling sum at the eligible sites, actual activities \(0\le r_i=\alpha q_i\le1\), and deterministic nonnegative sources \(c,d\) vanishing on the eligible set. Their supports may overlap. The infinite assertion is the complete countable-plane spin comparison at each fixed real scale and on each admissible bounded dose interval. Its finite current interpretation is deliberately not asserted for a countably expanded infinite graph.

I independently reconstructed the equations and limiting arguments below. A source review's PASS was not substituted for that reconstruction. The exact identities and reader-specific ranges of every input are in the companion ledger.

## 2. Actual model and forced-site normalizers: LT1–LT9

At an eligible site the reference is the mixture of an ordinary fair spin, of weight \(1/(1+r_i)\), and a zero vacancy, of weight \(r_i/(1+r_i)\). Specifying the entire zero set \(B\) leaves precisely the independent rational-mask probability times a fair-spin reference on the actual complement. Thus the normalized Gibbs tilt gives
\[
\widehat\Pi_{\mathbf r}(B)\propto
\Pi_{\mathbf r}(B)\bar Z_{V\setminus B},
\qquad
(S_x)_{x\notin B}\mid B\sim\mu^{\rm f}_{V\setminus B}.
\]
Every other flag is reannealed with its appropriate partition weight. This is the AV law, not a hard-pin posterior and not an independent mask after normalization. Global spin flip makes both source means zero, so \(A=E[XY]\) is their covariance.

Forcing \(i\) ordinary or deleting it leaves the other activities unchanged in their reference measures. Summing the ordinary spin with its factor \(1/2\) gives
\[
\Xi_i^+/\Xi_i^-=E_{\mu_i^-}\cosh h_i,
\qquad
\rho_i=\Xi_i^-/\Xi_i^+\in[\operatorname{sech}\kappa_i,1].
\]
There is no factor two in this quotient. The complete partition is
\[
\Xi_{\mathbf r}=(\Xi_i^++r_i\Xi_i^-)/(1+r_i),
\]
and the actual occupancy probability is \(u_i=(1+r_i\rho_i)^{-1}\). The forced partitions do not depend on \(r_i\), although they do depend on every other activity. The two conditional expectations therefore give
\[
A=A_i^-+u_i\Delta_i,\qquad
\Delta_i=A_i^+-A_i^-,
\qquad
-\partial_{r_i}A=\rho_i u_i^2\Delta_i.
\]
The separately defined minus model remains meaningful when the original vacancy event has probability zero.

On the ray \(r_i=\alpha q_i\), the ordinary multivariable chain rule gives LT9. Other-activity dependence is included through the other coordinate terms, so adding another derivative of \(\rho_i\) in the \(i\)-th term would double count. Zero \(q_i\) contributes zero. The finite three-valued reference formula is smooth at zero activity and supplies the right derivative there without a current edge of infinite strength. Under \(r_i\le1\), \(u_i\in[1/2,1]\). All of these statements use the actual normalized forced and unforced laws.

The restriction \(c=d=0\) on the eligible set is stronger than needed merely to write this disintegration, but is used in the restoration identity in Section 5 below. It is retained in the theorem, including its infinite application.

## 3. Exact positive current numerator and every source collision: LT10–LT13

For a finite ordinary Ising graph with coupling vector \(K\), expansion of the exponent and summation over the fair product spin reference give
\[
z_B(K)=\sum_{\partial n=B}\prod_f K_f^{n_f}/n_f!,
\qquad
G_K(a,b)=z_{\{a\}\triangle\{b\}}(K)/z_\varnothing(K).
\]
Thus \(z_\varnothing\) is exactly the normalized spin partition on this vertex set. Repeated physical labels cancel in the current boundary, but the ordered source marks in a later mixture are retained.

Let \(e=uv\), remove the entire edge, and put
\[
A=\{a\}\triangle\{b\},\quad
g=G_0(A),\quad h=G_0(A\triangle\{u,v\}),\quad
\gamma=G_0(u,v),\quad t=\tanh K_e.
\]
The even/odd edge sums give
\[
G_K(a,b)=\frac{g+th}{1+t\gamma},
\qquad
z_\varnothing(K)=\cosh K_e\,z_\varnothing^0(1+t\gamma).
\]

I checked the switching step in its undivided form. Fix the total current and label every copy on every edge. Conditional on that total, the product current weight is the common total factorial weight times the number of allocations of the labeled copies into the two colors. On the event \(u\leftrightarrow v\), choose a path by a rule depending only on the total support and choose one labeled copy on each path edge. Reversing those colors is an involution. It changes the boundaries from \((A\triangle\{u,v\},\varnothing)\) to \((A,\{u,v\})\), leaves the total support unchanged, and preserves the total-copy weight. Conversely a current with boundary \(\{u,v\}\) necessarily connects these vertices in a finite graph, so the switched mass is the whole product \(z_A^0z_{\{u,v\}}^0\).

Subtracting that connected mass from the full \((A\triangle\{u,v\},\varnothing)\) mass gives
\[
M_e^{ab}=(z_\varnothing^0)^2(h-g\gamma)\ge0.
\]
Differentiating the cavity quotient and using \(1-t^2=\cosh^{-2}K_e\) now yields exactly
\[
\partial_{K_e}G_K(a,b)=\frac{M_e^{ab}(K)}{z_\varnothing(K)^2}.
\]
This is LT12, with no omitted vacuum normalization and no division by \(G_K(a,b)\) or by a deleted-source correlation.

Accordingly \(g=0\), a probe meeting either source, a probe equal to the source edge, and zero couplings are covered by the same finite analytic identity. When \(a=b\), \(g=1,h=\gamma\) and \(M_e^{aa}=0\), as required by the derivative of \(G_K(a,a)=1\). This also checks the all-label content of the source summation.

For \(0\le L\le K\), the nonnegative current series gives \(M_e^{ab}(L)\le M_e^{ab}(K)\), independently of whether a connectivity event is monotone in a different probability law. On the same vertex set, with \(S=\sum_f(K_f-L_f)\), the pointwise Hamiltonian difference is at most \(S\), whence
\[
z_\varnothing(K)/z_\varnothing(L)\le e^S.
\]
Combining these statements gives LT13 with the factor \(e^{2S}\). It is a comparison with its explicit partition factor; it does not assert coefficient-one monotonicity of the normalized derivative during cooling.

The complete canonical CB source and its complete independent current review were read. Their CB4–CB7/CB11 are the exact finite antecedent of this calculation. Their actual infinite-current extension is a separate source result and is not required, or imported as a twin-current extension, in LT.

## 4. Reverse local comparison: LT14–LT15

The lower bound requires retaining support as well as parity. In the deleted-probe numerator, each changed edge and each color is grouped into the three disjoint classes
\[
0,\qquad\text{positive odd},\qquad\text{positive even},
\]
whose complete weights are \(1,\sinh k,\cosh k-1\). The source constraints depend on the class parity, and union-support disconnection depends on whether each class is zero. They therefore remain fixed when one sums within these classes. In particular, a positive even current is not replaced by an absent edge.

For \(0<k\le J_*\), reducing the coupling to \(sk\), \(1/2\le s\le1\), has class ratios bounded below by
\[
\frac{\cosh(k/2)-1}{\cosh k-1}
=\frac1{4\cosh^2(k/4)}
\ge c_0,
\]
and
\[
\frac{\sinh(k/2)}{\sinh k}
=\frac1{2\cosh(k/2)}
\ge\frac1{4\cosh^2(k/4)}
\ge c_0,\qquad
c_0=\frac1{4\cosh^2(J_*/4)}.
\]
The zero-class ratio is one. The ratios only increase with \(s\). The odd-versus-even comparison follows from \(\cosh(k/2)=2\cosh^2(k/4)-1\).

If \(d\) nonzero edges are scaled and the probe \(e\) is one of them, \(e\) itself is absent from \(M_e^{ab}\). There are therefore at most \(2(d-1)\) changed edge/color classes. Termwise comparison after the class regrouping gives
\[
M_e^{ab}(K(s))\ge c_0^{2(d-1)}M_e^{ab}(K).
\]
The positive vacuum series gives \(z_\varnothing(K(s))\le z_\varnothing(K)\). Dividing by that denominator improves the lower bound and proves LT15 in the displayed direction.

Unchanged couplings, including internal twin couplings, may be arbitrarily large but remain finite during this finite-current argument. A changed edge of coupling zero is omitted, and the empty changed set is handled separately. No bound on an individual positive current multiplicity is asserted or needed. The argument retains every multiplicity by summing the three complete classes. Both local estimates survive a finite nonnegative source sum, including repeated labels and a vanishing response.

## 5. Ordinary-site restoration and the degree count: LT16–LT17

In the forced-plus graph \(i\) is one ordinary spin. Every other eligible site with \(r_j>0\) is represented by the exact AV pair with internal coupling \(-\log r_j/2\). An ordinary/paired physical bond splits into two \(J/2\) edges; a paired/paired bond splits into four \(J/4\) edges. The internal reference partition factors cancel from normalized observables. Sites of zero activity are kept ordinary. The source coefficients in the theorem are ordinary because the sources vanish on the eligible set.

Scale just the physical bonds incident to \(i\) by the common factor \(s\). At \(s=0\), the fair isolated spin at \(i\) integrates to one and the observable \(XY\) has no coefficient at \(i\). The remaining normalized law is exactly the forced-minus law. Thus
\[
A_i^+(0)=A_i^-,
\qquad
\Delta_i=\int_0^1R_i^+(s)\,ds,
\qquad
R_i^+(s)\ge0.
\]
The last sign follows directly from LT12 and positive coefficients. No sign of a higher derivative is assumed. If both sources contained \(i\), the first equality would instead gain \(c_id_i\); the manuscript correctly excludes that case from LT6.

The changed expanded edges have total coupling \(\kappa_i\), independent of how neighboring sites are split. Each is at most \(J_*\), and their count is at most \(d_*\). Applying LT13 with \(S=(1-s)\kappa_i\) to the weighted coordinate derivative gives
\[
R_i^+(s)\le e^{2(1-s)\kappa_i}R_i^+(1).
\]
Applying LT15 on \(s\in[1/2,1]\), then using \(c_0\le1\) and the edge-count bound, gives
\[
R_i^+(s)\ge c_0^{2(d_*-1)}R_i^+(1).
\]
Integration proves
\[
c_-R_i^+\le\Delta_i\le c_+R_i^+,
\quad
c_-=\tfrac12c_0^{2(d_*-1)},\quad
c_+=\frac{e^{2\kappa_*}-1}{2\kappa_*},
\]
with the continuous value \(c_+=1\) at \(\kappa_*=0\). The integral in the upper bound is increasing in the nonnegative incident sum, so replacing \(\kappa_i\) by \(\kappa_*\) is valid. If there are no incident positive edges, both response and loss are zero and no exponent with a negative edge count is used.

In the cubic plane the forced site has two ordinary off-plane neighbors and at most two spins at each of its four plane neighbors. Hence its changed expanded edge count is at most \(2+4\cdot2=10\), and its coupling sum is at most \(6\beta_c\). The unforced graph can instead have a paired \(i\), producing \(4\cdot4+2\cdot2=20\) physical expanded edges. LT uses ten only for the forced-plus comparison. The unforced physical coupling sum is still \(6\beta_c\). These counts and the distinction between the two graphs are correct.

## 6. The occupied weight must also be differentiated: LT18–LT20

Now hold every activity fixed while performing that physical scaling in the actual unforced law. The vacant branch does not change. In the occupied branch,
\[
C_i=\partial_s\log\Xi_i^+(s)\big|_{s=1}
=E_{\mu_i^+}{\cal H}_i.
\]
The finite expanded ferromagnet gives \(C_i\ge0\), and \(|{\cal H}_i|\le\kappa_i\) gives \(C_i\le\kappa_i\). Therefore
\[
\rho_i'=-\rho_i C_i,\qquad
u_i'=u_i(1-u_i)C_i.
\]
Differentiation of the exact covariance mixture, not just its occupied observable, gives
\[
T_i^{\rm th}
=u_iR_i^++u_i(1-u_i)C_i\Delta_i\ge0.
\]
The second term pays the change in the occupied probability. The model's reference and all outside activities remain the original ones, so this is the covariance with the physical incident energy in the same annealed law.

The endpoint comparison now yields, without dividing by a possibly zero loss or response,
\[
\frac{u_i}{c_+}\Delta_i
\le T_i^{\rm th}
\le u_i\big(c_-^{-1}+(1-u_i)\kappa_i\big)\Delta_i
\le u_i(c_-^{-1}+\kappa_*/2)\Delta_i.
\]
Since
\[
\operatorname{sech}(\kappa_*)/2\le\rho_i u_i\le1,
\]
the local dose contribution satisfies
\[
\frac{\operatorname{sech}(\kappa_*)c_-}
{2+\kappa_*c_-}\,T_i^{\rm th}
\le \rho_i u_i^2\Delta_i
\le c_+T_i^{\rm th}.
\]
This checks exactly the manuscript's \(\eta_*\), with no missing factor two. Multiplication by \(q_i\ge0\) and summation with LT9 proves LT6. The comparisons also cover an identically zero covariance response and the right endpoint values of an admissible dose interval.

The thermal observable here is the physical incident interaction, not the internal twin-spin product used in VT's activity-contact identity. In particular, this derivation has not discarded that earlier contact or treated a macroscopic fourth deficit as a bound on it.

## 7. Finite bridge law and the two physical endpoint weights: LT21–LT23

Each original physical bond \(\{x,y\}\) contributes to both \({\cal H}_x\) and \({\cal H}_y\) when both endpoints are eligible. Consequently the chain rule has weight \(q_x+q_y\), with \(q=0\) outside the eligible set:
\[
{\cal E}_q
=\sum_{\{x,y\}}(q_x+q_y)J_{xy}\partial_{J_{xy}}A.
\]
For representatives \(n_x,n_y\in\{1,2\}\), each physical expanded edge has \(K_e=J_{xy}/(n_xn_y)\). Differentiating with respect to the original \(J_{xy}\) distributes exactly over those \(n_xn_y\) coordinates, so the final weight is \((q_x+q_y)K_e\). Internal twin edges are not differentiated.

For \(A>0\), the endpoint probabilities
\[
{\cal Q}^{\rm ann}_{c,d}(a,b)
=\widetilde c_a\widetilde d_bG_K(a,b)/A
\]
are nonnegative and sum to one. Conditional on each ordered pair, the current law is the product with boundaries \(\{a\}\triangle\{b\}\) and \(\varnothing\), normalized by \(z_{\{a\}\triangle\{b\}}(K)z_\varnothing(K)\) at the actual expanded coupling vector. A paired source coefficient, were it used in this representation, must be split by \(1/2\); in the stated theorem the nonzero sources are ordinary.

The support event removes every current copy on the one expanded edge \(e\). It is neither removal of one integer unit nor simultaneous removal of all expanded edges arising from the same original physical bond. If this edge separates the two source marks, the sourced multiplicity on it is positive odd and the vacuum multiplicity is arbitrary even. The latter includes positive even counts. Conversely the deleted-probe disconnected numerator, with those two classes inserted, gives precisely this event. Its undivided weight is
\[
\sinh K_e\cosh K_e\,M_e^{ab}.
\]
Division by the complete current normalizer and comparison with LT12 give
\[
\partial_{K_e}\log G_K(a,b)
=\frac{1-\tanh^2K_e}{\tanh K_e}
\,P_K^{ab,\varnothing}({\cal B}_e).
\]
The \(G_K\) in the endpoint sampling exactly converts this logarithmic identity back to the derivative of the source sum \(A\). This verifies every coefficient and normalization in LT23.

For positive \(K_e\le J_*\),
\[
K_e\frac{1-\tanh^2K_e}{\tanh K_e}
=\frac{2K_e}{\sinh(2K_e)}
\in\left[\frac{2J_*}{\sinh(2J_*)},1\right].
\]
The monotonicity follows from the positive power series of \(\sinh(2k)/(2k)\). This proves the stated finite weighted-bridge-count comparison. If \(J_*=0\), the sum is empty. An endpoint pair with zero \(G_K(a,b)\) stays disconnected under variation of any already positive edge and has zero derivative in that direction. Edges of weight zero are omitted from the weighted sum. At \(A=0\), the unnormalized spin identities remain valid but no endpoint probability is defined. At \(a=b\), its ordered label mass is retained and its bridge event is empty.

The source law in LT22 differs from the defect charged-leg mixture with fixed \(\rho_{1,R}(a)\rho_{j,R}(b)\), and from a collision-conditioned four-source current law. No substitution between them is made. LT23 is a finite-model identity only. At zero activity the representation uses ordinary spins; it does not insert an infinite internal coupling into a finite-current count law.

## 8. Free outer limits, source tails, and actual complete masks: LT24

The limiting construction holds the original \(q,c,d\) fixed at each real scale. First take finite eligible and source sets and exhaust by finite free boxes. For each of the finitely many masks, the spin kernel is the canonical free law on that actual finite-hole complement. AV's local cosh quotient gives the partition-ratio limit \(R(B)\in(0,1]\), with \(R(\varnothing)=1\). No infinite partition function is introduced.

For finitely many masks, all mixture coefficients have limits and the denominators stay positive uniformly over a compact dose interval. The corresponding forced-plus law suppresses only the \(i\)-th activity; the forced-minus law uses the fixed base graph with \(i\) removed. The local cosh factor is bounded between one and \(\cosh\kappa_*\). Hence the limiting reciprocal cavity ratio and all local moments are correctly defined, including at zero activity.

Writing \(W_c=\sum c_x\), \(W_d=\sum d_x\), every actual deleted model satisfies \(|XY|\le W_cW_d\). Removing source tails changes the product by at most
\[
W_d\sum_{\rm tail}c_x+W_c\sum_{\rm tail}d_x.
\]
The local physical energy is bounded by \(\kappa_*\), so the same deterministic source truncation controls covariances and every forced local response, uniformly in the mask.

Let \(Q=\sum_iq_i<\infty\) and \(0\le\alpha\le a_*\). The independent rational mask has finitely many vacancies almost surely and
\[
\Pi_\alpha(\varnothing)\ge e^{-a_*Q},\qquad
\Pi_\alpha(B\not\subset I_n)\le a_*\sum_{i\notin I_n}q_i.
\]
After the outer free limit, couple \(B_n=B\cap I_n\). If there is no omitted vacancy, the two reweights and their conditional free spin kernels agree exactly. Both reweights are in \((0,1]\), and both normalizers are at least \(e^{-a_*Q}\). Comparing first the unnormalized weighted measures and then their masses gives a total-variation bound by a fixed constant times
\[
a_*e^{a_*Q}\sum_{i\notin I_n}q_i,
\]
uniformly in dose. The same construction works for each fixed forced model with its own correct base complement. This proves actual joint mask/spin-mixture convergence after the free outer limit. It does not assert total variation between entire finite-box and infinite-volume spin configurations.

It follows that each fixed-index \(\rho_i,u_i,\Delta_i,C_i,R_i^+\), and \(T_i^{\rm th}\) converges uniformly on the dose interval. The deterministic bounds
\[
|T_i^{\rm th}|,\ |R_i^+|\le2\kappa_*W_cW_d,
\qquad
0\le\Delta_i\le2W_cW_d
\]
supply summable \(q_i\)-weighted tails. Finite retained indices are passed first, followed by these tails. The mask normalizer need not have a lower bound uniform in growing \(R\).

## 9. Actual thermal derivatives and the full dose \(C^1\) passage

The infinite physical thermal direction is defined by the bounded local tilt \(e^{(s-1){\cal H}_i}\) of the actual annealed spin law, with its exact normalization. This follows from the identical finite formula and the bounded-tilt limit. Its derivative at one is \(\operatorname{Cov}(XY,{\cal H}_i)\). In the forced-plus law the same operation defines \(R_i^+\) and \(C_i\). Decoupling the ordinary site at \(s=0\) gives the same restoration identity. This construction has not differentiated an infinite partition, nor replaced the outside mask law while changing the physical interaction.

For the dose derivative, first use the finite-window integral identity
\[
A_n(\alpha)-A_n(0)
=-\int_0^\alpha
\sum_{i\in I_n}q_i\rho_i^{(n)}(s)
\big(u_i^{(n)}(s)\big)^2\Delta_i^{(n)}(s)\,ds.
\]
Each fixed-index term is continuous in dose. The uniform finite-index convergence and deterministic summable tail bound proved above give uniform convergence of this series on the whole interval. The functions \(A_n\) also converge uniformly. Passing the integral identity proves that the limiting \(A\) is \(C^1\), with the right derivative at zero and the continuous one-sided endpoint value.

The same convergence passes the local inequalities and the \(q\)-weighted thermal sum. Thus LT6 is an actual complete-plane spin theorem at fixed \(R\). This proof does not require an infinite Ising-current law on the graph with countably many twins and unbounded internal couplings. In particular, it does not promote LT23 to such an infinite-current statement. All zero-activity limits are taken through the ordinary or three-valued spin formulas.

## 10. Original SQ calibration and the precise remaining gap: LT25

The original reflected targets have \(c_R\) in one strict half-space and \(d_R=\theta c_R\), with \(0\le c_R\le Cw_R/\sqrt{V_R}\). Their coefficients vanish on the eligible plane. The retained precision is
\[
q_{R,i}=w_R(i)/\lambda_R^{\rm pl,G},\qquad
V_R=E\left(\sum_xw_R(x)\sigma_x\right)^2.
\]
These original infinite-state quantities remain fixed while activities, physical bonds, source cutoffs, and outer boxes vary. No derivative of a changed normalization or replacement by a free-box \(\lambda_R\) is included.

AV/VT's declared same-SQ facts give summability at each scale and \(q_R^*\le CR^{-1/2}\) on that same list. Hence every fixed bounded dose interval is admissible on an eventual SQ tail. With \(J_*=\beta_c,\kappa_*=6\beta_c,d_*=10\), the constants \(\eta_*,c_+\) are independent of scale, interval length, and internal twin couplings within the stated admissible range. This is not an all-dose ferromagnetic assertion at one fixed \(R\), and it needs no Binder-vanishing assumption.

The complete VT source and its complete original independent review were read for the upper budget. Their bound
\[
0\le-A_R'(\alpha)\le C
\]
uses the same Gaussian envelope and original plane normalization. Combining it with \(\eta_*{\cal E}_{q_R}\le-A_R'\) gives the asserted uniform upper bound for \({\cal E}_{q_R}\). Integrating gives
\[
\eta_*\int_0^{a_*}{\cal E}_{q_R}(\alpha)\,d\alpha
\le A_R(0)-A_R(a_*).
\]
Both are upper budgets. Neither proves a positive fraction of a potential product or a lower comparison with \(A_R(\alpha)^2\).

The coefficient-one cooling shortcut is excluded only at the finite structural scope established by the cited cube example. LT replaces that shortcut by explicit local constants and an exact occupied-weight derivative. Its constants were obtained for a bounded incident set and give no uniform transport through an arbitrary growing cooled collar. The prior connected-four-leg clock weakening and deletion statements concern a different deficit and retain their own provenance. They are not a missing lower estimate for LT's two-point thermal covariance.

Accordingly the scale-first mean-screen decay remains a substantive unresolved estimate. An independent-mask mean calibration cannot simply be differentiated into an independent-mask version of LT6. Nor can a small smooth fourth deficit erase the local response or its earlier twin contact. The order remains fixed-scale construction, the same-SQ scale limit at fixed bounded dose, and only then dose to infinity. There is no new positive native gain or conformal-limit conclusion.

## 11. Source depth, repaired read truncation, and final disposition

All three LT author objects were read completely and matched their frozen byte/LF/SHA-256/Git identities. All twelve declared source payloads were freshly fetched at immutable a90af0420fb0806ecde26ca486c8c398ee2bb63a. Each recomputed identity and returned blob matched the pinned complete 4,599-entry, nontruncated tree. I additionally fetched and fully read the canonical AV independent review. The source ledger distinguishes the following scopes:

- Complete source reading: canonical CB current-plus-cube work 534 LF, current review 101 LF, transfer audit 52 LF, cube review 59 LF, AV 286 LF, AV review 150 LF, VT 287 LF, VT review 164 LF, clock work 439 LF, and complete synthesis review 104 LF: **ten full mathematical source payloads, 2,176 LF**.
- Scoped context: charged-leg work LF1–48 and LF150–281 for the original fixed endpoint weights and actual thermal path.
- Identity/provenance only: raw current source headings and LF333–353; raw cube source headings. Their scientific bodies were read in the full canonical CB, not counted as additional full raw reads.
- Metadata only: the complete preexisting 13-LF identity protocol used by the LT author was fetched and checked. It is not a mathematical premise.

One combined output truncated part of canonical CB's star calculation. I separately reread CB420–495, including every omitted formula, before marking CB's full source reading complete. The source-to-canonical transfer audit and the appended historical binding information in both peer reviews were read in full. Their historical preimage comparisons remain those reviewers' attributed checks; I do not claim an independent retrieval of those historical preimages. The current canonical identities were directly verified.

For AV and VT, removing only the two canonical adoption lines reproduces the frozen author byte counts, SHA-256 values, and Git blob identities named in their complete reviews. These exact reversible maps are recorded in the ledger; this does not claim an additional remote retrieval of those raw author objects.

LT's finite current proof is explicit and was independently reconstructed above. The original-paper and older ancestor reading recorded in AV/VT retains its historical scope; this review did not fetch a new external paper or reopen every cited ancestor. In particular, the full clock source was read for overlap and restrictions, but no new higher-order clock assertion is a premise for LT6. IHR's critical current result appearing in CB's infinite context is not an asserted infinite twin-current input here. No numerical experiment or finite-graph scan was performed.

**Final disposition: complete independent PASS for the frozen LT v1, with no mandatory mathematical changes.** The accepted result is the actual two-sided local thermal/activity comparison, its exact finite \(G\)-weighted bridge interpretation, and its complete fixed-scale spin passage with the stated same-SQ application. All original author objects and every prior frozen or peer object remain unchanged. The independent review, its reader-specific source ledger, its identity/scope protocol, and its separate freeze are new immutable artifacts.
