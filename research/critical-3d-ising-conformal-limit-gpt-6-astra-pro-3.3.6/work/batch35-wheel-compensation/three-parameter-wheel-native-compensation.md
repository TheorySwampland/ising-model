# Three-parameter five-site native compensation and a finite lattice transfer

**Unit Ising 3.3.6 — NW. Developers `/root/noncollision_response_review` and `/root`. 2026-10-12 UTC. Complete author candidate; zero independent NW reviews at formation.** All mathematics is hand derived. The original non-Gaussian three-dimensional critical Ising conformal-limit target remains **OPEN**.

This manuscript proves an actual-law compensation inequality for two opposite retained pairs in a five-vertex wheel. The two opposite spoke pairs may have different strengths, and the four rim strengths agree. The central vertex touches all four terminals, so this is beyond a three-terminal decoration. The proof uses the exact four-atom posterior and a graph-derived partition inequality to pay its potentially negative cross terms. It then transfers the whole covariance to the nine-vertex planar 3×3 nearest-neighbor grid by exact original-law elimination of its four degree-two corners. Every finite nonnegative strength, including the zero-strength boundaries, is included. This is a finite graph theorem, not an arbitrary-exterior or critical-scale assertion.

The normalized two-replica law and covariance ceiling are credited to [NQ](sources/NQ.md) and its [paired review](sources/NQR.md). The general double-parity identity is credited to [NG](sources/NG.md) and its [paired review](sources/NGR.md). The degree-two refinement argument below specializes [TI](sources/TI.md), with [its complete paired review](sources/TIR.md). Root's four-atom and equal-spoke wheel checkpoints are exact author-formation inputs. The source ledger separates complete earlier personal reading, exact-byte reuse, current targeted rereading, source authorship and new development. A source review is not an independent NW vote.

## 1. Actual original law and the credited covariance interface

On a finite graph G=(V,E), take finite strengths J_e>=0, zero field and free boundary. Use normalized counting partitions
\[
 Z_G(J)=2^{-|V|}\sum_{\sigma\in\{-1,1\}^V}
              \exp\!\left(\sum_{e=ij}J_e\sigma_i\sigma_j\right).
 \tag{NW1}
\]
The partition of the empty graph is one. Missing or zero-strength edges may be omitted. Take two independent samples sigma,sigma' from this same original law, put eta_i=sigma_i sigma'_i, and write g_S=E sigma_S for any vertex set S. Empty products are one; repeated marks reduce by symmetric difference.

The substitution sigma'=eta sigma cancels every edge between different eta colors and doubles every equal-color edge. Thus, with U={eta=+1}, the exact overlap law and native kernel are
\[
 \rho_J(\eta)=\frac{2^{-|V|}Z_{G[U]}(2J)Z_{G[V\setminus U]}(2J)}{Z_G(J)^2},
 \qquad K_S(\eta)=E[\sigma_S\mid\eta].
 \tag{NW2}
\]
Conditional on eta, the two induced monochromatic sectors are independent free zero-field models at strength 2J. They contain every induced original edge. All allocations have positive mass. For even S, sector spin-flip symmetry and finite GKS give
\[
 0\le K_S\le1,\quad E K_S=g_S,\quad
 K_S(-\eta)=K_S(\eta),\quad \eta_S K_S=K_S.
 \tag{NW3}
\]
Odd sector marks make the corresponding moment zero, including disconnected component-parity zeros. No current, FK, biased endpoint or freely chosen mixture replaces NW2.

For even A,B put
\[
 m=g_A,\quad n=g_B,\quad k=g_{A\triangle B},\quad
 D=k-mn\ge0,\quad d=1+m^2+n^2+k^2,\quad
 E=\{\eta_A=\eta_B=+1\}.
 \tag{NW4}
\]
Replica independence gives E eta_A=m², E eta_B=n², E eta_A eta_B=k² and rho_J(E)=d/4>=1/4. Conditional expectation gives E(K_A eta_B)=nk and E(K_B eta_A)=mk. By NW3,
\[
 E(K_A1_E)=\frac{m+nk}{2},\qquad
 E(K_B1_E)=\frac{n+mk}{2},\qquad K_AK_B=1_EK_AK_B.
 \tag{NW5}
\]
Consequently, with c_{++}=Cov(K_A,K_B|E),
\[
 \boxed{\quad
 C:=\operatorname{Cov}_{\rho_J}(K_A,K_B)
   =\lambda D+\frac d4c_{++},\qquad
 \lambda=\frac{m^2+n^2}{d}.
 \quad} \tag{NW6}
\]
Indeed, subtract mn from `(m+nk)(n+mk)/d`; its numerator becomes `(m²+n²)(k−mn)`. This derivation also covers empty or repeated sets, although the new wheel theorem below uses two fixed distinct pairs. The identity is NG's paid interface, not a new assertion of universal compensation. On an arbitrary graph the term c++ can still have an unpaid sign.

For clarity, the old coefficient and upper-ceiling bounds used here are
\[
 \max\!\left\{\frac{m^2}{1+m^2},\frac{n^2}{1+n^2}\right\}
 \le\lambda\le\frac12,
 \qquad C\le\frac12D.
 \tag{NW7}
\]
The lower coefficient bounds follow from GKS n>=mk and m>=nk; the upper follows from k>=mn and `(1−m²)(1−n²)>=0`. To recall the entrywise upper bound, set Y_S=(sigma_S+sigma'_S)/2. Then E(Y_S|eta)=K_S and `Cov(Y_A,Y_B)=D/2`. Conditional on eta, `Y_S=1_{eta_S=+1}sigma_S`; the residual conditional covariance is a nonnegative indicator times a native GKS covariance. Total covariance gives `D/2−C>=0` entrywise. A positive-semidefinite matrix statement alone would not give this entrywise conclusion. These are NQ/NG results, reproduced only to fix the exact interface.

## 2. The three-parameter wheel and its actual four-atom posterior

Let V={0,1,2,3,4}. The original strengths on 01 and 03 are p/2; those on 02 and 04 are q/2. Each rim edge 12,23,34,41 has original strength y/2. There are no edges 13 or 24. All p,q,y are finite and nonnegative; they are the **native doubled strengths**. Mark
\[
 A=\{1,3\},\qquad B=\{2,4\}.
 \tag{NW8}
\]
Let Z_F be the normalized native full-wheel partition and Z_H the normalized native rim-cycle partition. Define
\[
 u=1+\cosh(2p)\ge2,\quad v=1+\cosh(2q)\ge2,
 \quad t=\cosh(4y)\ge1,\quad s_y=\sinh(4y)\ge0,
\]
\[
 Q=t(u-1)(v-1)+s_y\sqrt{u(u-2)v(v-2)},
\]
\[
 F=4Z_F=Q+u+v-1,\qquad H=4Z_H=t+3,
 \qquad W_A=2u,\quad W_B=2v,\quad T=F+H+2u+2v.
 \tag{NW9}
\]
All square roots in this manuscript denote their nonnegative values. Here `sqrt(u(u−2))=sinh(2p)` and similarly for q. The scaling factor is four for every posterior weight, including W_A and W_B.

We derive the trace directly. Fix the central physical spin to plus; global physical reversal accounts for its other value. Put r=sigma_1 sigma_3 and r'=sigma_2 sigma_4. For given r,r', the two remaining physical spins epsilon=sigma_1 and epsilon'=sigma_2 have energy
\[
 p(1+r)\epsilon+q(1+r')\epsilon'
                  +y(1+r)(1+r')\epsilon\epsilon'.
 \tag{NW10}
\]
The normalized traces for `(r,r')=(+,+),(+,−),(−,+),(−,−)` are respectively Q, u−1, v−1, 1. In the first case the trace of `exp(2p epsilon+2q epsilon'+4y epsilon epsilon')` is `cosh(2p)cosh(2q)cosh(4y)+sinh(2p)sinh(2q)sinh(4y)`. In the other cases one or both spoke terms cancel. Averaging the four physical parity classes proves F in NW9. Setting p=q=0 proves H. Weighting the classes by r or r' gives the native full-wheel pair values
\[
 f_A=1-\frac{2v}{F},\qquad f_B=1-\frac{2u}{F},
 \qquad h_A=h_B=1-\frac4H.
 \tag{NW11}
\]
This is an analytic trace classification, not a spin enumeration program.

Condition on E in NW4 for the pairs NW8. There are eight allocations, forming four global-reversal orbits. Pin eta_0=+1 to choose a representative from each orbit. If both pair colors are plus the native graph is the full wheel; if both are minus it is the rim and isolated center; if only A is plus it is the two-spoke A cone and two isolated B terminals; the other mixed case is reversed. A cone with two strength-p edges has normalized partition `cosh² p=u/2` and pair value `tanh² p=1−2/u`. The analogous q-cone has partition v/2. The complete posterior is therefore

| Pair colors relative to eta_0 | Native sectors | (K_A,K_B) | Actual conditional probability |
|---|---|---|---|
| (+,+) | Full wheel | (1−2v/F,1−2u/F) | F/T |
| (−,−) | Rim and isolated center | (1−4/H,1−4/H) | H/T |
| (+,−) | A cone and B isolates | (1−2/u,0) | 2u/T |
| (−,+) | A isolates and B cone | (0,1−2/v) | 2v/T |

For an explicit normalization check, an orbit whose unscaled sector partition product is w has unconditioned mass `w/[16 Z_G(J)²]` by NW2: two allocations each contribute 2^-5. The weights in the table are four times these products, so
\[
 \rho_J(E)=\frac{T}{64Z_G(J)^2}=\frac d4,
 \qquad T=16Z_G(J)^2d.
 \tag{NW12}
\]
The original partition in this equation has strengths p/2,q/2,y/2. Every probability in the table is positive. The displayed probabilities use the actual graph-determined weights, without an equal-weight assumption; at p=q=y=0, all four scaled weights are 4 and each probability is 1/4. The two mixed native vectors need not be ordered; no allocation-FKG argument is being applied to them as increasing functions.

## 3. Explicit compensation on the entire parameter range

Use the deficits delta_A=1−K_A and delta_B=1−K_B. Complementing both coordinates preserves covariance. The table gives
\[
 E(\delta_A\mid E)=\frac{4(v+2)}T,\qquad
 E(\delta_B\mid E)=\frac{4(u+2)}T,
\]
\[
 E(\delta_A\delta_B\mid E)
   =\frac4T\left(\frac{uv}{F}+\frac4H+2\right),
\]
\[
 c_{++}=\frac4{T^2}\Psi(F,H),\qquad
 \Psi(F,H)=(F+H+2u+2v)\left(2+\frac{uv}{F}+\frac4H\right)
                         -4(u+2)(v+2).
 \tag{NW13}
\]
For example, the unnormalized delta_A contributions are 2v,4,4,2v. The mixed rows each contribute four to the unnormalized product, while the other two contribute 4uv/F and 16/H. Thus the potential negative mean-product term has been retained exactly.

The actual graph forces a stronger relation than arbitrary positive weights. Define F_0=uvH/4 and Delta=F−F_0. Subtracting NW9 gives
\[
 \Delta=(t-1)\left(\frac{3uv}{4}-u-v+1\right)
           +s_y\sqrt{u(u-2)v(v-2)}\ge0.
 \tag{NW14}
\]
The bracket is `3(u−2)(v−2)/4+(u−2)/2+(v−2)/2`, so every displayed factor is nonnegative. In particular H>=4 and F>=F_0>0. This relation, not positive association of the two color flags alone, pays the compensation.

At that comparison value, direct expansion gives
\[
 \Psi(F_0,H)
   =\frac{(H-4)(u-2)(v-2)}2
      +\frac{(u+v)(H-4)^2}{H}.
 \tag{NW15}
\]
For completeness, substitution `uv/F_0=4/H` first gives `(H−4)[uv/2+2−4(u+v)/H]`; writing the bracket as `(u−2)(v−2)/2+(u+v)(1−4/H)` gives NW15. No sign of a covariance derivative is assumed. The exact finite difference is
\[
 \begin{aligned}
 \Psi(F,H)-\Psi(F_0,H)
 &=\Delta\left[2+\frac4H-\frac{uv(H+2u+2v)}{FF_0}\right]\\
 &\ge\Delta\left[2+\frac4H-\frac{16}{uvH}
                  -\frac{32(u+v)}{uvH^2}\right]\\
 &\ge\Delta\left(2-\frac{32}{H^2}\right)\ge0.
 \end{aligned} \tag{NW16}
\]
The first inequality uses F>=F_0; the second uses uv>=4 and `1/u+1/v<=1`; the last uses H>=4. All denominators are strictly positive, including p=0, q=0 or y=0.

Define the explicit nonnegative certificate
\[
 B_*=\frac{(H-4)(u-2)(v-2)}2
       +\frac{(u+v)(H-4)^2}{H}
       +\Delta\left(2-\frac{32}{H^2}\right).
\]
Then
\[
 \boxed{\qquad c_{++}\ge\frac{4B_*}{T^2}\ge0.\qquad}
 \tag{NW17}
\]
If y>0, H>4 and the second term of B_* is strictly positive, regardless of zero spokes. If y=0, H=4, Q=(u−1)(v−1), F=uv=F_0 and Delta=0. Substitution into the exact NW13 gives c++=0. Therefore
\[
 c_{++}>0\quad\Longleftrightarrow\quad y>0.
 \tag{NW18}
\]
The case p=q is root's prior two-parameter wheel candidate, with a different common scaling of F,H,T. The y=0 case is the credited cut-vertex/forest calibration. The new range here allows p and q to vary independently without a perturbative smallness condition. If both vanish, the center is isolated and the result reduces to the four-cycle; one vanishing spoke pair is also included.

## 4. Whole original covariance, exact moments and strictness

Applying NW6 and NW7 to NW17 gives the actual wheel theorem
\[
 \boxed{\qquad
 \lambda D+\frac{dB_*}{T^2}
   \le\operatorname{Cov}_{\rho_J}(K_A,K_B)
   \le\frac12D.
 \qquad} \tag{NW19}
\]
In particular the old retained-fraction lower bound lambda D holds, and the gap above it is strictly positive if y>0. The upper bound remains the credited entrywise NQ ceiling, not a new wheel-specific constant.

To check the original-law endpoint and strictness directly, set
\[
 a=\cosh p,\quad b=\cosh q,\quad
 R=\cosh(2y)ab+\sinh(2y)\sinh p\sinh q,
 \quad L=R+a+b+1.
\]
Repeating the physical trace NW10 at the **original half-strengths** gives parity weights R,a,b,1, so
\[
 m=\frac{R+a-b-1}{L},\quad
 n=\frac{R-a+b-1}{L},\quad
 k=\frac{R-a-b+1}{L},
\]
\[
 D=k-mn
   =\frac{4(R-ab)}{L^2}
   =\frac{4[(\cosh(2y)-1)ab
             +\sinh(2y)\sinh p\sinh q]}{L^2}.
 \tag{NW20}
\]
The determinant formula is the exact covariance of the two physical parity spins, whose positive weights are R,a,b,1. For y>0 its numerator is strictly positive. Also `R+a−b−1=(a−1)(b+1)+(R−ab)>0`, and the analogous expression proves n>0. For y=0, D=0. Equations NW18–NW20 and the upper ceiling therefore give the complete zero/strict classification
\[
 \operatorname{Cov}_{\rho_J}(K_A,K_B)>0
 \quad\Longleftrightarrow\quad D>0
 \quad\Longleftrightarrow\quad y>0.
 \tag{NW21}
\]
At y=0 the full covariance is exactly zero, even when both pair means are positive. No assumption of positive spokes is needed for NW17–NW21. No infinite-strength endpoint or limit is used.

## 5. Exact two-terminal series refinement, with its actual law

The wheel has triangles and is not a nearest-neighbor cubic subgraph. To transfer its conclusion to a finite nearest-neighbor graph, we spell out the required special case of TI rather than assuming that native decimation commutes with original marginalization.

Let a single unmarked vertex w have at most two positive-strength neighbors i,j in a retained vertex set W. All other edges lie inside W. If its two original strengths are alpha,beta, summing out its original physical spin gives
\[
 2^{-1}\sum_{\sigma_w=\pm1}
   e^{\alpha\sigma_i\sigma_w+\beta\sigma_w\sigma_j}
 =\cosh\alpha\cosh\beta
    [1+\tanh\alpha\tanh\beta\,\sigma_i\sigma_j]
 =\frac{\cosh\alpha\cosh\beta}{\cosh\kappa}
       e^{\kappa\sigma_i\sigma_j},
\]
\[
 \kappa=\operatorname{arctanh}(\tanh\alpha\tanh\beta)
            \in[0,\infty).
 \tag{NW22}
\]
The value is finite for finite alpha,beta; a zero leg gives kappa=0. An existing original edge ij stays in the retained graph and receives the additional strength kappa. With fewer than two positive neighbors the added factor is constant. Thus the actual original retained law is a finite free zero-field pair ferromagnet, and its native graph has twice the **resulting original** strengths.

Take two independent copies of the original full model. Their retained marginal is exactly the product of two copies of this eliminated model. For every even retained S, let K_S be its full native kernel and bar K_S the native kernel of the eliminated model, with xi=eta|_W. Then the actual tower identity is
\[
 E[K_S\mid\xi]=\bar K_S(\xi).
 \tag{NW23}
\]
To prove the required covariance direction on each fiber, fix all xi. If the two terminal colors differ, each possible choice of eta_w attaches w to at most one terminal in each native sector. Summing its free spin gives a factor independent of that terminal spin, so the entire retained sector marginal is unchanged. Every retained kernel is constant on this fiber. The same is true with zero or one positive terminal attachment.

If the two terminal colors agree, one value of eta_w leaves w isolated, and the other adds it with its two native nonnegative edges to that terminal-color sector. Introduce w first as isolated and then turn on its native edges. GKS raises each fixed even sector moment, while the other sector stays unchanged. If a retained marked set has odd parity in one sector, its kernel is zero for both choices; otherwise its unchanged other-sector factor is nonnegative. Hence the full finite vector of even retained kernels has two values v_0<=v_1 coordinatewise. Its actual conditional probability q_xi for the larger value lies strictly between zero and one, since both allocations have positive mass. Therefore
\[
 \operatorname{Cov}(K_{S_i},K_{S_j}\mid\xi)
   =q_\xi(1-q_\xi)(v_1-v_0)_i(v_1-v_0)_j.
\]
\[
 \boxed{\quad C_G^{\rm native}-C_{\bar G}^{\rm native}
  =E_\xi[q_\xi(1-q_\xi)(v_1-v_0)(v_1-v_0)^{\mathsf T}]
  \text{ is completely positive}.\quad} \tag{NW24}
\]
On constant fibers use zero difference. This is a finite sum of outer products of nonnegative vectors, so every entry is nonnegative. Empty sources, repeated sets and diagonal entries are included. The argument reproduces the degree-two special case of TI10–TI17; it is not a new claim that an arbitrary native covariance matrix is entrywise positive.

For several degree-two interiors with no edges between them, eliminate them successively. Each step adds only an original edge between vertices of W, never an edge into a remaining interior. Each current graph is the actual original marginal on the vertices not yet removed, and its two retained replicas remain independent. The overlap sigma-algebras are nested on the same original pair probability space. Applying NW23 and total covariance at each step therefore gives
\[
 C_{\rm full}^{\rm native}-C_{\rm final}^{\rm native}
   =\sum_j R_j,\qquad R_j\text{ completely positive}.
 \tag{NW25}
\]
All marked vertices remain in W. This comparison concerns the whole covariance. It neither asserts that c++ increases under elimination nor deletes a negative conditional covariance from a different four-terminal problem. No product-posterior assumption or uniqueness of a new infinite model enters the finite tower.

## 6. A nine-vertex planar nearest-neighbor example at all strengths

Take exactly `{-1,0,1}²×{0}` with all nearest-neighbor edges between these nine vertices. Retain the center and four side midpoints:

| Label | Coordinate |
|---|---|
| 0 | (0,0,0) |
| 1 | (1,0,0) |
| 2 | (0,1,0) |
| 3 | (−1,0,0) |
| 4 | (0,−1,0) |

The four other vertices have these exact attachments:

| Corner | Coordinate | Retained neighbors |
|---|---|---|
| c12 | (1,1,0) | 1,2 |
| c23 | (−1,1,0) | 2,3 |
| c34 | (−1,−1,0) | 3,4 |
| c41 | (1,−1,0) | 4,1 |

There are precisely four center-to-midpoint edges and eight corner-to-midpoint edges. No two corners are adjacent, and no corner is adjacent to the center. Thus the four corners are separate degree-two interiors and the retained set has five vertices. This is the **nine-vertex planar 3×3 grid with twelve edges**, not the eight-vertex twelve-edge cube.

Assign original strengths p/2 to 01 and 03, q/2 to 02 and 04, and a common original strength r>=0 to the eight corner legs. All are finite. Applying NW22 at each corner leaves exactly the wheel of Sections 2–4 with
\[
 \kappa=\operatorname{arctanh}(\tanh^2r),
 \qquad y=2\kappa.
 \tag{NW26}
\]
The four normalization constants from eliminating the original corner spins multiply and cancel from the retained probability law. The native wheel rim strength is 2kappa; it is not obtained by eliminating the already doubled corner legs. The actual retained spin moments m,n,k, and therefore D,d,lambda, agree between the nine-vertex graph and this original wheel.

Let K_A^{grid},K_B^{grid} be the full native kernels conditioned on all nine overlap coordinates. The exact retained conditional means are the five-vertex native wheel kernels. Combining NW19 and NW25 gives
\[
 \boxed{\quad
 \lambda D+\frac{dB_*}{T^2}
 \le C_{\rm wheel}^{\rm native}(A,B)
 \le C_{\rm grid}^{\rm native}(A,B)
 \le\frac12D.
 \quad} \tag{NW27}
\]
Here B_*,T are evaluated at p,q,y from NW26; D,d,lambda are the actual retained original moments. If r>0 then y>0 and the leftmost correction is strictly positive. If r=0 then y=0 and D=0, so the entrywise ceiling and the nonnegative lower bound force C_grid=0. Hence
\[
 C_{\rm grid}^{\rm native}(A,B)>0
 \quad\Longleftrightarrow\quad r>0,
 \qquad p,q\ge0\text{ arbitrary finite}.
 \tag{NW28}
\]
In particular, every one of the twelve original edges may have the same arbitrary finite strength J>0: choose p=q=2J and r=J, so `y=2 arctanh(tanh² J)>0`. This is a full finite-strength statement, with no weak-edge perturbation. With p,q>0, removing pair A leaves B connected by 2–0–4, and removing B leaves A connected by 1–0–3. Thus the strictly positive example includes pairs that do not separate one another. The uniform J case has this property. No separator hypothesis is imposed to obtain NW27 itself.

## 7. Development, exact scope and unresolved questions

The new mathematical content is the three-parameter actual four-atom compensation certificate NW14–NW18, its exact original-law bound and strictness NW19–NW21, and its explicit finite nearest-neighbor application NW26–NW28. Root's checkpoint01 derived the general five-site four-atom remainder and explained why the color-flag lattice inequality alone does not settle it. Root's checkpoint02 paid the equal-spoke two-parameter wheel case. The present developing agent generalized the opposite spoke strengths and derived the original moment determinant and planar-grid transfer; root supplied author-side checking and the nonnegative bracket form. Both are author-side contributors and contribute zero independent NW votes. No helper supplied an additional review.

NW1–NW7 are credited NQ/NG interfaces. NW22–NW25 are the required degree-two TI specialization with an explicit finite proof. The earlier complete source reviews and NG's later actual author reception retain their own actors and scopes; neither is a vote on NW. Complete exact-byte source reuse is distinguished from fresh primary reading, and historical `pending` text in frozen sources is not silently rewritten. See the source ledger, source manifest and formation copies for the recorded objects and reading ranges.

The new covariance sign concerns the two opposite retained pairs A={1,3}, B={2,4} in the displayed family. It does not establish every pair-versus-even entry on an arbitrary five-vertex graph, association of the full wheel native vector, or monotonicity under arbitrary changes of the original strengths. Complete positivity in NW24–NW25 applies to the specified retained refinement difference. The four-atom posterior in Section 2 is special; no arbitrary ten-strength five-site sign is claimed.

The central wheel vertex has four terminals and is never eliminated by a false three-terminal rule. The corners of the planar graph have two terminals and are eliminated through the actual original law. No arbitrary four-terminal spin marginal is assumed to remain a ferromagnetic pair model. The source four-leaf-star obstruction to a general refinement comparison remains intact. The exact graph transfer does not add an uncontrolled exterior or take an infinite-volume limit.

There is no claim of an R-uniform non-Gaussian or response floor, critical-box lower bound, fixed exponent, pure power, full-mesh convergence, OS/SCT closure, or construction of the full non-Gaussian three-dimensional Ising CFT. The planar finite graph is not the entire critical cubic lattice. The original target remains **OPEN**. A fresh complete nonauthor review and subsequent actual author reception are required before this new candidate is accepted; at this formation stage it has zero independent NW reviews. No mathematical, numerical, symbolic, enumeration, scan, simulation or CAS program was used, and no Actions, received helper or AGENTS2 contents were used. Text, JSON and byte identity handling are the only computations.
