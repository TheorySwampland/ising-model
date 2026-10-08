# Source-weighted thermal checks: local resolution and endpoint dominance

Saved in batch 92 as an author-side analytical checkpoint, with no new independent theorem-review vote. It diagnoses the attempted thermal/capacity route and preserves its failure bounds; [exact source and reading scope](../input/plane-families-source-audit.md).

Ising 3.3.3, 2026-10-08 UTC. Author: review_native_initial_cost. This is a short author-side failed-route checkpoint, not a new positive-capacity theorem or a new independent-review vote. Root supplied the question and source navigation. All existing frozen manuscripts and reviews remain unchanged.

The exact root-conditioned kernel below is **old**: plain-pro's physical-iic-deficit-interface.md, PI6–11/PI16, at ba9afde9f5d20f2fc6641e636dccfa7d51f17833. Its complete 375-line body was actually read before this checkpoint froze. The two checks here concern the resolution of that scalar average on physical edges and a particular proposed replacement of a capacity-energy estimate. Neither closes the critical Ising problem.

## 1. Retained original law

First let a finite free zero-field ferromagnet have finite nonnegative couplings and a nonzero nonnegative source w. Write X=Σw_iσ_i, G_ij=Eσ_iσ_j, F_i=E[Xσ_i], V=EX² and δ=−κ₄(X)/(2V²). Put
\[
 D_w(u,v)=-\kappa_4(X,X,\sigma_u,\sigma_v),\qquad
 c_w(u,v)=\frac{D_w(u,v)}{2F_uF_v},\qquad
 \mu_w(u)=\frac{w_uF_u}{V}.
\]
Only positive denominators are used; omitted sectors have zero source weight.

PI10's exact experiment picks a and b independently with probabilities w_aG_ua/F_u and w_bG_vb/F_v, then two independent currents with boundaries u△a and v△b. Its event is u↔v in their **total positive support**. Alternating paths through other components are retained; intersection of the two separate rooted components is not a substitute. The old all-label switching identity gives
\[
 0\le c_w\le1,\qquad
 \delta=\sum_{u,v}\mu_w(u)\mu_w(v)c_w(u,v),\qquad
 \partial_{J_{uv}}\log V=\frac{2F_uF_v}{V}(1-c_w(u,v)).       \tag{1}
\]
The last formula, for a physical edge with fixed source in finite volume, is CAP TH6 and PI7's cumulant algebra. It is not an infinite-susceptibility derivative.

Repeated physical marks remain roots: c_w(u,u)=1; two repeated source pairs have double-vacuum connection probability G_uv²; cross-pair coincidence forces joining. For one repeated pair (u,u),(v,b), the switching probability is G_uvG_ub/G_vb, whenever that denominator is positive. These are checks of the inherited law, not new identities.

## 2. The scalar defect budget cannot resolve all nearest-neighbor pairs

In the original restored critical cubic state let w_R(i)=exp(−|i|²/(2R²)), λ_R=Σ_i w_R(i)G(0,i). The existing Gaussian-source estimates are
\[
 \lambda_Rw_R(i)\le F_i\le\lambda_R,\qquad V\asymp\lambda_RR^3.
\]
Hence μ_R(i)≤Cw_R(i)/R³ globally and μ_R(i)≥c/R³ on a fixed central R-box. Ordered nearest-neighbor pairs in that box have total μ_R⊗μ_R mass e_R comparable to R⁻³. Even summing all physical edges gives
\[
 \sum_{u\sim v}\mu_R(u)\mu_R(v)
 \le6\sup_v\mu_R(v)\sum_u\mu_R(u)\le CR^{-3}.                 \tag{2}
\]
Constants for a central box depend on its fixed size.

CAP TH11 already supplies δ_R≥cλ_R/R³. On the unchanged SQ, λ_R≥cR^{3/2}, so e_R/δ_R≤C/λ_R→0. Thus (1)'s mean and c∈[0,1] alone allow c=1 on this entire local-pair set: its cost in the scalar budget is negligible compared with δ_R. More precisely, altering a bounded kernel only there changes its scalar mean by at most e_R=o(δ_R). This is only a resolution statement about these two constraints. The altered kernel is not asserted to be an Ising kernel or to satisfy its other identities.

Avoiding CAP's two absolute Harnack divisions therefore does not by itself pay a physical-edge lower bound on 1−c_w. An additional spatial estimate for the actual root-conditioned kernel is needed for that argument. Nothing here asserts that the genuine local response vanishes.

## 3. A raw fourth-defect energy substitution is already weaker than endpoint capture

Let T be the complete positive component of a single original sourced current, with ordered mark law w_aw_bG_ab/V. For fixed i,j, fourth-Ursell switching with source pairing (a,b),(i,j) gives
\[
 G_{ij}\,P_w(i\in T\ \text{or}\ j\in T)
       \le \frac{D_w(i,j)}{2V}.                              \tag{3}
\]
Indeed, whenever either mark of an independent ij-sourced current is in T, the two source pairs join in their total support. Smear only a,b with their original weights. This proves (3), and hence the weaker two-visit bound. Repeated labels use the same physical roots. For G_ij=0 use the undivided inequality.

Consider specifically the trial b_i(T)=w_i1_{i∈T}, and set
\[
 Y(T)=\sum_{i\in T}w_iF_i,\qquad
 Z(T)=\sum_{i,j\in T}w_iw_jG_{ij}.
\]
The actual nonnegative capacity, defined in PT14, is at least Y²/(VZ), with the zero-trial convention. Summing (3)'s two-visit consequence yields E Z≤δ V. The old PT15 bound E Cap_w(T)≤2δ−δ²≤2δ and Cauchy–Schwarz therefore give only
\[
 \delta\ge \frac{EY(T)}{\sqrt2\,V}.                           \tag{4}
\]
For δ=0 the same inequalities force EY=0, so no division by zero is needed.

However, sample a second independent original sourced current. Its first physical mark has marginal μ_w. Membership of that mark in T already forces total-support joining, the event whose probability is δ. Consequently the old endpoint-capture event gives
\[
 \delta\ge P(\text{first mark of current 2 lies in }T)
          =\frac{EY(T)}{V}.                                 \tag{5}
\]
Thus the proposed raw-deficit substitution in this particular trial is algebraically weaker than an existing event bound, before any spatial estimate.

For comparison, peer335's newly read single-positive-component-capacity manuscript pays E[|T|;T⊂Q_{MR}]≥cλ_R/𝓑_R for a fixed M, where
\[
 \mathcal B_R=\sum_z e^{-|z|^2/(4R^2)}G(0,z)^2\ge1.
\]
Within that box w_i and F_i/λ_R are bounded below, giving EY≥cλ_R²/𝓑_R. Substitution in (5) yields only δ_R≥cλ_R/(R³𝓑_R), weaker than the old δ_R≥cλ_R/R³. This does not assert optimality of the larger augmented component's bubble bound, of T capacity, or of a different observer/energy pair.

## 4. Limits, credit and remaining scope

All probability arguments first use genuine finite-current measures. The spin identities (1) pass by fixing finite source support, taking free outer volumes, then restoring the fixed summable Gaussian source: X is bounded by Σw at each fixed R. This defines the limiting ratios from spin moments without inventing a new global-current theorem.

For (3)–(5), use PT Section 5's already constructed complete two-current records with fixed physical marks. Extracting T preserves the original one-current marginal; a separate two-sourced record determines the joining event. For fixed finite sources, total-variation convergence passes these bounded events. Source restoration has endpoint-law error 1−V_{w^{(L)}}/V_w→0 and deterministic spin tail ≤‖w−w^{(L)}‖₁. Y≤Σw F=V and Z≤(Σw)² give fixed-R domination. Capacity is the same actual-covariance trial functional. Only afterwards is R allowed to follow SQ. No new four-current finiteness, critical derivative interchange or remaining-graph substitution is claimed.

CAP's complete failed-route calculation and review, peer335's complete new T-capacity main/review, and peer336's complete FK edge-response main/review were read. The latter's nonnegative conditional opening bias is on the 2J contracted/deleted fixed-allocation FK law; its edge-by-edge original-deficit contribution after full allocation is zero. It supplies no missing positive budget here. The older defect CB1–11 support-bridge proof was read only in its stated selected range. The exact source ledger distinguishes these readings from navigation-only files and selected official primary statements.

The checkpoint's contribution is the local-prior resolution check (2) and the specific dominance calculation (3)–(5), not the inherited law (1) or a new capacity lower theorem. There is no nonvanishing native input. A useful improvement still needs a genuinely stronger spatial property of the original source-conditioned geometry or a matched occupation/energy estimate not absorbed by (5). No numeric enumeration, shell, author-helper execution, peer modification, ref action or Forum post was used.
