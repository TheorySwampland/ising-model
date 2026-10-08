# Total-odd occupation in the original self-source collision law

Research batch 35, 2026-10-08 UTC. Unit Ising 3.3.2. Contribution by frontier_intake. The coordinating investigator requested the self-source adaptation and independently checked the finite-law route during development and final reconstruction; this contribution is disclosed. The separate [complete non-author review](review-self-source-total-odd-occupation.md) is by branch_energy_audit. The [source index](../input/batch35-source-index.json) binds the frozen author text, the exact canonical edits and each reading scope. No earlier frozen manuscript or other unit is changed.

The defect unit's logarithmic even-component argument is adapted here to four original physical marks sampled from one compact profile. Repeated and cancelled marks are retained. A local window union avoids any full-component escape estimate. The resulting actual conditional total-odd occupation has mean at least a constant times susceptibility divided by log R in a fixed positive-core window. This concerns the odd parity of the sum of the two original currents, not the first current's native odd component.

## 1. Original model, source and conclusions

Use the prescribed critical free zero-field nearest-neighbor Ising state on Z^3. Fix f in C_c^infinity(R^3), f >= 0, f not identically zero, and f_R(x)=f(x/R) at every sufficiently large real R. Set
\[
 X_R=\sum_x f_R(x)\sigma_x,\quad
 V_R=\langle X_R^2\rangle,\quad
 D_R=-\kappa_4(X_R),\quad
 W_R=\sum_xf_R(x),\quad
 \chi_R=\sum_{\|x\|_\infty\le R}G(x).
 \tag{SO1}
\]
All infinite spin quantities use the original state. Choose fixed z_0,r,m with r,m>0 and
\[
 f\ge m\quad\hbox{on }z_0+[-4r,4r]^3,\qquad
 \Omega_R=(Rz_0+[-rR,rR]^3)\cap\mathbb Z^3.
 \tag{SO2}
\]
Let Q_R be the original endpoint-and-current experiment: the four ordered physical marks a,b,c,d have mass f_R(a)f_R(b)f_R(c)f_R(d)G(a,b)G(c,d)/V_R^2, followed by independent currents with sources a triangle b and c triangle d. Source sets are symmetric differences; physical marked occurrences are never erased.

Let E_4 require all four marked locations to belong to one complete positive-union component K. The already established fixed-source law satisfies
\[
 \delta_R=Q_R(E_4)=\frac{D_R}{2V_R^2}>0,\qquad
 \widehat Q_R=Q_R(\,\cdot\mid E_4).
 \tag{SO3}
\]
For total current k=n_1+n_2 on K define
\[
 E_{\rm ev}(k)=\{e\subset K:k_e>0,\ k_e\ {\rm even}\},\quad
 B(k)=\{e\subset K:k_e\ {\rm odd}\},\quad
 \mathcal B_K=\{x\in K:x\hbox{ is incident to an edge of }B(k)\}.
 \tag{SO4}
\]
The even-edge graph includes isolated vertices. Write C_ev(z) for its component of z. For L_R=ceil(10000 log R), with the natural logarithm, define
\[
 \mathcal G_R^\Omega=
 \{|C_{\rm ev}(z)|\le L_R\ \hbox{for every }z\in K\cap\Omega_R\},
 \qquad
 U_R=\Omega_R^{+L_R}
 =\{x:\operatorname{dist}_\infty(x,\Omega_R)\le L_R\}.
 \tag{SO5}
\]

There are constants c_f,C_f>0 and R_0, independent of the outer volume, such that
\[
 \widehat Q_R((\mathcal G_R^\Omega)^c)\le C_fR^{-8},
 \qquad
 |K\cap\Omega_R|
 \le L_R\bigl(|\mathcal B_K\cap U_R|+
                    \mathbf1_{\{B(k)=\varnothing\}}\bigr)
 \quad\hbox{on }\mathcal G_R^\Omega.
 \tag{SO6}
\]
This is a local-window structural event. It does not bound every even component throughout an arbitrarily distant part of K.

For all large real R, U_R lies inside the fixed positive-core cube (Rz_0+[-2rR,2rR]^3) intersected with Z^3. The actual means obey
\[
 \frac{c_f\chi_R}{\log R}
 \le E_{\widehat Q_R}|\mathcal B_K\cap U_R|
 \le C_f\chi_R,
 \qquad
 \frac{c_f\chi_R}{\log R}
 \le E_{\widehat Q_R}O_{f_R}(K)
 \le C_f\chi_R,
 \quad
 O_{f_R}(K)=\sum_{x\in\mathcal B_K}f_R(x).
 \tag{SO7}
\]
In particular the lower count bound also holds with U_R replaced by the fixed hard window (Rz_0+[-2rR,2rR]^3) intersected with Z^3. This window contains source support from the positive core; no source-excluding shell conclusion is asserted.

## 2. Finite original and auxiliary laws, including coincidences

Work first in a finite connected free lattice box H containing the full source support. Write Z_A for its current partition function, Z_0 for the sourceless one, and g_A=Z_A/Z_0=<sigma_A>_H. The source f_R and its physical marks are fixed independently of H. Use V_H,D_H,W_R and M_{4,H}=<X_R^4>_H. Subscripts R on finite spin quantities are suppressed.

The usual arbitrary-label four-point switching identity gives D_H=2V_H^2 Q_H(E_4). Its nonnegative four-point kernel has all-equal diagonal value two. Consequently, uniformly in these boxes,
\[
 D_H\ge2\sum_x f_R(x)^4,\qquad
 0<M_{4,H}\le W_R^4,\qquad
 \sum_xf_R(x)^4\ge c_fR^3,\qquad W_R\le C_fR^3.
 \tag{SO8}
\]
The last lower bound counts lattice points in the fixed positive core; rounding works along all sufficiently large real R. No scale-independent standardized fourth-deficit lower bound is claimed.

Introduce an auxiliary experiment only for the even-support comparison. Choose the same ordered marks x=(x_1,x_2,x_3,x_4) with mass
\[
 \frac{\prod_{i=1}^4 f_R(x_i)\,g_S}{M_{4,H}},
 \qquad S=\mathop{\triangle}_{i=1}^4\{x_i\},
 \tag{SO9}
\]
then take independent currents with sources (S,empty). This is normalized by the original fourth spin moment, including every repeated tuple.

For a fixed total multigraph k, the number of assignments of its labelled edge copies to current one, with any specified feasible source set A, is 2^{|k|-|V(H)|+c(k)}. Feasibility means that each support component contains an even number of A vertices. This follows from the incidence-matrix rank |V(H)|-c(k) over F_2. Summing labelled assignments gives precisely the binomial factors required by the original factorial current weights.

On E_4 every physical mark lies in one component. Therefore both A=x_1 triangle x_2 and B=x_3 triangle x_4 are even in every total-support component, as is S. All these source allocations have the same number of colorings of k. This remains true for cancelled or coincident marks: it is the number of physical occurrences in each pair that is even before reducing parity. Outside the marked component there are no source occurrences.

The endpoint correlation factors cancel the sourced-current normalizers in each experiment. Thus on E_4 the two joint measures on the ordered marks and the entire total current k differ only by V_H^2 versus M_{4,H}. In particular,
\[
 P_{{\rm aux},H}(E_4)=\frac{D_H}{2M_{4,H}},
 \qquad
 {\cal L}_{{\rm aux},H}(x,k\mid E_4)
 ={\cal L}_{Q_H}(x,k\mid E_4),
 \qquad
 \frac{2M_{4,H}}{D_H}\le C_fR^9.
 \tag{SO10}
\]
The last inequality is the deliberately crude diagonal bound SO8. It is enough here. The original normalizer remains D_H/(2V_H^2); the auxiliary comparison is divided by its different exact normalizer D_H/(2M_{4,H}). The argument never applies a Bernoulli bound directly under the collision-conditioned law.

## 3. Conditional even support before joining

Let b=k mod 2 under the auxiliary law, on the entire finite box, and B={e:b_e=1}. Necessarily boundary b=S, including when S is empty. Therefore every support component is source-compatible automatically; there is no remaining source indicator after conditioning on x,b.

The same coloring count gives total-current weight proportional to
\[
 2^{c(k)}\prod_e\frac{(2\beta_c)^{k_e}}{k_e!}.
\]
The omitted 2^{-|V(H)|} is constant. Summing positive even counts on an occupied edge gives v=cosh(2 beta_c)-1. Summing odd counts on each fixed B edge gives sinh(2 beta_c), a factor independent of the even support. Hence, conditional on x,b, the even occupied set omega, a subset of E(H) minus B, has exact weight
\[
 2^{c(B\cup\omega)}\prod_{e\in\omega}v,
 \qquad v=\cosh(2\beta_c)-1.
 \tag{SO11}
\]
This is the peer conditional-support calculation, now with the repeated-mark compatibility explicitly retained.

Given every other even-support edge, an unforced edge opens with probability v/(1+v) if its endpoints are already connected and v/(2+v) otherwise. The peer's exact critical-coupling argument gives
\[
 \beta_c\le95/288<1/3,\qquad
 p_{\rm ev}=1-\operatorname{sech}(2\beta_c)\le3/16.
 \tag{SO12}
\]
Its FSS normalization, explicit unit flow and rational cosh bound are retained inputs with the source scope below. Thus both edge conditionals are at most 3/16. Averaging preserves the bound under partial revelation, and sequential independent uniforms dominate omega by Bernoulli(3/16) on the original degree-six lattice edges. Omitted B edges can be filled with independent Bernoulli variables for an upper comparison. They are not forced open in the graph whose even components are bounded.

The standard exploration has root offspring Bin(6,3/16) and later offspring Bin(5,3/16). For s=16/15 and a=81/80,
\[
 r_*=\frac{a^5}{s}
 =\frac{52301766015}{52428800000}\le\frac{499}{500},
 \qquad
 P(T\ge n)\le2e^{-n/500}\quad(n\ge1).
 \tag{SO13}
\]
For n>=2 the offspring sum of the first n-1 explored vertices must be at least n-1. Exponential Markov bounds its probability by a r_*^{n-1}; a/r_*<2 proves the display. Missing edges and repeated discoveries only reduce exploration. Consequently the tail is uniform in x,b,H and the selected vertex z.

If z lies in the joined component K, its full-box even component is its internal even component: an occupied edge cannot leave a complete total-support component. Drop E_4 and this membership condition in the auxiliary numerator, then divide by SO10. The finite original-law conclusion is
\[
 \widehat Q_H\{z\in K,\ |C_{\rm ev}(z)|\ge n\}
 \le \frac{4M_{4,H}}{D_H}e^{-n/500}
 \le C_fR^9e^{-n/500}.
 \tag{SO14}
\]
Neither full total-current stochastic domination nor association of the conditioned current law is used.

## 4. Local union and the repeated-mark geometric correction

The core window has at most C_f R^3 vertices. Union-bound SO14 over only these vertices at n=L_R. This bounds even the event with size at least L_R, so in particular
\[
 \widehat Q_H((\mathcal G_R^\Omega)^c)
 \le C_fR^{12}e^{-L_R/500}
 \le C_fR^{-8}.
 \tag{SO15}
\]
No union over a containing box for all of K is taken. A long excursion or a large even component not meeting Omega_R does not invalidate the local event used here.

On the good event, take every even component meeting K intersect Omega_R. Each has at most L_R vertices and lattice diameter at most L_R-1. If B(k) is nonempty, every even component in the connected K has a vertex incident to an odd edge. Otherwise that even component would have no outgoing occupied edge and would be all of K, contradicting the presence of any odd edge. Choose one such representative per component meeting Omega_R. Different components have different representatives, each represents at most L_R vertices, and representatives assigned from Omega_R lie in U_R.

The peer's four-distinct-mark conclusion cannot be copied without a correction: with repeated marks S can be empty, and B(k) itself can be empty. If B(k) is empty, K is a single even component. If K meets Omega_R, the good event gives |K|<=L_R; if it does not, the desired local count is zero. Thus, for both cases,
\[
 |K\cap\Omega_R|\mathbf1_{\mathcal G_R^\Omega}
 \le L_R\bigl(|\mathcal B_K\cap U_R|
       +\mathbf1_{\{B(k)=\varnothing\}}\bigr).
 \tag{SO16}
\]
The additive term cannot in general be deleted: four coincident physical marks may have an isolated joined root and no odd edge. Their cancelled source sets do not erase that physical collision.

Since |K intersect Omega_R|<=|Omega_R|<=C_fR^3, the entire discarded expectation is bounded uniformly in H:
\[
 E_{\widehat Q_H}
 [|K\cap\Omega_R|;\,(\mathcal G_R^\Omega)^c]
 \le C_fR^{-5}.
 \tag{SO17}
\]
The same calculation applies to any bounded compact source mass at most W_R. An event of merely small probability would not suffice without this deterministic mass bound.

## 5. Fixed-scale passage to the actual critical current law

This section uses the already published fixed-source construction in SV34 and CPB Section 7; it does not assume uniform source-arm estimates.

For fixed finite even source sets A,B, choose finite edge sets F_A,F_B with those boundaries. Relative to a vacuum current parity eta, the original sourced current is produced by the bounded local tilt t^{|F_A|-2|eta intersect F_A|}/g_A, t=tanh beta_c, followed by toggling parity and resampling counts only on F_A with the required even/odd kernels. Its bound is t^{-|F_A|}/g_A, and g_A>=t^{|F_A|}>0. Use the empty edge set for empty A.

Perform these transformations independently in two original vacuum currents. The retained double-vacuum screen implies that their union has only finite components almost surely. A bounded local change of measure preserves that event, and modifying finitely many edges can only join finitely many finite components. Therefore the resulting original pair with sources A,B also has only finite components almost surely. These constants are used at fixed marks only and do not enter SO14--SO17.

For each fixed tuple a,b,c,d, refine the complete root-component record used in CPB: retain K, all four physical marks, and on every internal edge the total-current category 0, positive even, or odd. Every edge crossing out of K is zero in both currents. A fixed such finite record is a finite-edge cylinder; local integer-current convergence also passes parity and positivity categories. The set of complete finite records is countable, and its limiting probabilities sum to one by the preceding localization. Pointwise convergence of those atom probabilities therefore yields total-variation convergence of the complete record.

At fixed real R the source support and the list of possible marked tuples are finite. The endpoint weights converge with the local spin moments. The just-described record convergence hence applies to the original mixture Q_H. E_4 is determined by the marked complete record, and delta_H tends to delta_R>0 by SO3 and SO8. Conditional record laws thus converge in total variation to the actual widehat Q_R.

This refined record, not just the binary union support, identifies the total odd graph and the even components. Its bounded fixed-R functions include the good event, |K intersect Omega_R|, |mathcal B_K intersect U_R| and O_{f_R}. Accordingly SO14--SO17 pass to the actual law before R varies. No infinite exterior parity law, simultaneous growing-box/scale limit, or unproved continuity of a nonlocal current event is substituted for this argument.

## 6. From actual core occupation to actual total-odd mass

The published OC12 theorem concerns exactly the same source f_R, original ordered endpoint mixture, two original sourced currents and physical E_4. Its sharper localization and scalar fourth-deficit comparison give
\[
 \liminf_{H\uparrow\mathbb Z^3}
 E_{\widehat Q_H}|K\cap\Omega_R|\ge c_f\chi_R.
\]
The actual-record passage above, also already established for this observer in CPB24, identifies the limit. Therefore
\[
 E_{\widehat Q_R}|K\cap\Omega_R|\ge c_f\chi_R.
 \tag{SO18}
\]
This is a conditional mean, not a lower-tail assertion. It is the published sharper-shifted-deficit result, not the product seed alone.

Take expectations in SO16, use SO17, and bound the possible empty-odd indicator by one:
\[
 E_{\widehat Q_R}|\mathcal B_K\cap U_R|
 \ge \frac{c_f\chi_R-C_fR^{-5}}{L_R}-1.
 \tag{SO19}
\]
The retained actual all-scale susceptibility estimate chi_R>=c R^{4/3}, from SG Section 3 and already used in CPB18, implies log R=o(chi_R). Only that non-strict consequence is needed; mere susceptibility divergence would not suffice to absorb the minus one. Since L_R is comparable to log R, SO19 gives the lower count bound in SO7.

For large R, L_R<rR, hence U_R lies in the radius-2rR positive-core cube and f_R>=m there. Consequently O_{f_R}>=m |mathcal B_K intersect U_R|, proving the weighted lower bound.

For clarity, the matching upper scale C_f chi_R is an older first-moment consequence, not a new cancellation estimate. Write F_R(z)=<X_R sigma_z> and q_R(z)=-kappa_4(X_R,X_R,X_R,sigma_z)>=0. The published SC7a--SC7c, equivalently SM5--SM6, retain the original component law and give
\[
 E_{\widehat Q_R}M_{f_R}(K)
 \le \frac{4}{D_R}\sum_zf_R(z)F_R(z)q_R(z),
 \qquad
 \sum_z f_R(z)q_R(z)=D_R.
 \tag{SO20}
\]
For every z with f_R(z)>0, all source displacements lie in a cube of radius C_f R. Thus translation invariance, positivity and the retained fixed-dilation susceptibility comparison MS7 give
\[
 F_R(z)\le\|f\|_\infty\chi_{C_fR}\le C_f\chi_R.
\]
No uniform potential claim near a finite free boundary is required. Passing finite SC first at fixed R proves SO20 with these original infinite-state spin quantities. Since O_{f_R}<=M_{f_R}, and m |mathcal B_K intersect U_R|<=M_{f_R}, this proves both upper bounds in SO7.

One may also compare the odd occupation to the ordinary bubble. OC14 gives, for every fixed A>0,
\[
 {\cal B}_{AR}:=\sum_{\|x\|_\infty\le AR}G(x)^2
 \le C_A\sqrt{\chi_R},\qquad
 \frac{E_{\widehat Q_R}|\mathcal B_K\cap U_R|}
      {{\cal B}_{AR}}
 \ge \frac{c_{f,A}\sqrt{\chi_R}}{\log R}
 \longrightarrow\infty .
 \tag{SO21}
\]
The last limit uses the same actual non-strict susceptibility lower bound. This concerns precisely the conditional total-odd vertex occupation just defined; it is not a statement about intersections, pivots or a native odd-source component.

## 7. Normalizers and remaining limitations

Returning to the original unconditioned source/current experiment retains its exact collision probability:
\[
 E_{Q_R}[\mathbf1_{E_4}O_{f_R}(K)]
 =\frac{D_R}{2V_R^2}\,E_{\widehat Q_R}O_{f_R}(K)
 \ge c_f\frac{D_R}{2V_R^2}\frac{\chi_R}{\log R}.
 \tag{SO22}
\]
The same formula holds for the localized odd count. The crude polynomial joining estimate used for the structural bad event does not become a scale-independent Binder lower bound.

The odd edges here are those of the total k=n_1+n_2. An edge is odd in the total exactly when it is odd in one of the two currents and even in the other. Its vertex set can include vacuum odd components attached to the joined cluster. No conclusion identifies it with the first current's native odd component, its native branches, a pivot set or the prediction/capacity observer.

SO6 is a high-probability local structural comparison. SO7 is only a mean consequence of a mean component lower bound. It gives no positive quantile of chi_R/log R odd occupation, no conditional second-moment estimate, no control on long odd chains or cycles, and no source-scale tightness. The logarithmic loss has not been removed. The critical averaged-B negative-part budget and the actual native energy lower bound remain open, as do positive Binder amplitude and the original non-Gaussian conformal-limit conjunction.

A common deterministic positive scalar multiplying f_R leaves Q_R and widehat Q_R unchanged. The odd count bounds are unchanged and the weighted mass scales by that scalar. This invariance does not determine the original problem's prescribed pure-power normalization.

## 8. Exact sources and actual reading scope

All source paths below were read-only fetched at main commit 33f097f5ef7352f2e0bbcc09f4285fcc7e42d25a. Complete byte counts, LF counts, SHA-256 and Git blob identities were recomputed from the returned contents. This is a mathematical source pin, not a publication receipt for this contribution.

| Input | Git blob | Bytes / LF | SHA-256 |
| --- | --- | --- | --- |
| EC: defect/work/even-current-component.md | a6fb1ffd23f61bc497d38ae3ff9131dcc761cc63 | 17042 / 297 | 111fb52d234f1bd1ceb6abedc31cf4e470349d3fbdc94662345f6e82fae6bf1c |
| EC review: defect/msg/even-current-component-review.md | 3154c26f2af55bc0aff1b022feef8dc96d121908 | 12696 / 132 | 71ffe96b85ea01f41fcfe4a7d00e22a688b1f68bfb6592038d6186babede7684 |
| OC: 3.3.1/work/critical-collision-occupation-budget.md | c63824888ac55f4063728e43da1e10a592d3295f | 12855 / 382 | 7c41d07541d86e864e59c92872ba75f2538e3f90132b910a8f10ebecf20f87d9 |
| CPB: own/work/collision-conditioned-branch-mass.md | 103f4784270a30ebbe45a6638dee668dc3a416f9 | 29371 / 450 | 5ea80c239911b3dc499b6a05f27de7f877c09ab4668341d08dd0e93035c50de1 |
| SV: own/work/selected-vacuum-swap.md | a7b873611d51d627c1dc21c48bd053c1ac6be80e | 32563 / 448 | 32b88d1278491b3bca71e5caa3dabf37a60319b0994402c2217bad69cafda83f |
| SG: own/work/review-susceptibility-growth-adoption.md | 22771a99697143861cf82558d14db4f56ecc305f | 8468 / 164 | 1bbadb9814e272441096295fc158815b0e71328d513f84c28a67d9243356c67a |
| MS: 3.3.1/work/ordinary-fold-mesoscopic-source-separation.md | 7561d5417e1bf8fe1140139ada40ab6290694c3d | 13754 / 314 | 8dfb8091e30cbc05bdde1a392386517c14d1dee7418305b2feeb40c2d5ba1414 |
| SC: defect/work/current-separator-clearing.md | 440d8d44244fcecfae0be17ece6f5d2b2bf9a54b | 13361 / 268 | ae85992fb50fd14ac09e8fe4b1958af2cd7fe5d5e7f5dab17cbbbe81d1cfd28b |
| SM: own/work/collision-mass-signed-remainder.md | c979d46cbec1fa60fd524d72a55d55d31984e2a8 | 22621 / 349 | 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07 |

Here defect means research/critical-3d-ising-conformal-limit-defect; 3.3.1 means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro; own means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2. These prefixes and the pinned commit uniquely specify every path.

EC and its latest complete review were read in full. The exact conditional FK support law, branching constants, unit-flow energy and coupling threshold were reconstructed. The original FSS paper's normalization and Theorem 3.1 were opened in the earlier intake; this author does not claim a new complete primary-paper proof audit or visual inspection that was not available. The stated infrared theorem remains the imported primary input in EC's analytic beta_c bound. The peer's global escape and disjoint-profile joining bounds are not used here.

OC was freshly read in full, including the arbitrary repeated-mark source convention, OC12 and its proof and OC14. Its sharper localization, positive-cone fourth-root comparison and underlying historical primary audits remain credited retained inputs. This note does not newly reaudit all those primary chains. The lower theorem is adopted for its exact original self-source law.

CPB was previously completely reviewed by this author in its separate non-author review. For this adaptation its susceptibility paragraph, complete fixed-source Section 7 and relevant source scope were reread; that earlier reviewer role does not make this new SO contribution independent-reviewed. SV Section 9 and SV34 were reread completely, and the twofold application was reconstructed in the present proof. The earlier reflected screen and local integer-current convergence keep their prior adoption scope; no new quantitative source-uniform screen is asserted.

SG was freshly read in full and its non-strict Section 3 derivation reconstructed. The proof retains its MMS, actual infrared and Duminil-Copin--Panis denominator inputs; those primary papers were not freshly reopened for this adaptation. Only log R=o(chi_R), not the strict growth refinement, enters SO19. MS Section 2, including MS6--MS8, was reread completely. SC's component law and complete local-loss/occupation derivation through 7c were reread. SM Section 1 and its first-moment derivation through SM6 were reread; its second-moment theorem is not a premise of SO7.

At the frozen author-draft stage, no mathematical simulation, numerical critical-temperature estimate, graph sampling, integer-count cutoff, Forum action or remote/unit-file write had been used for this contribution. The complete raw text was subsequently preserved as Git blob 8d2eb476f104d024d722545607df9b6143cd9a32 before canonical assembly. The new work is the self-source auxiliary-law compatibility, local-window union with a mass-discard bound, the empty-total-odd correction, the parity-refined actual-law passage and the resulting total-odd conditional mean. The [separate complete non-author review](review-self-source-total-odd-occupation.md) and [batch source record](../input/batch35-source-index.json) supply the final review and publication scopes. These two canonical edits change provenance and navigation only; every mathematical display and SO tag is preserved.
