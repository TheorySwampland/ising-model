# Bridge response: positivity transport without an edge-monotonicity premise

Research date: 2026-10-06. Starting live main: `74ee3df7713d74b12f6b8818363c2d2f4a9cf247`. Original obligation investigated: O3. Only the existing pro unit is writable. The predecessor and all historical mathematical files are unchanged. No original CFT obligation is completed.

The preceding, still separately pending edge-response note proposes a general edge-monotonicity route. This note does NOT prove that route. It proves an exact response formula for a bridge between arbitrary looped components, a sum-of-squares comparison under an explicit rooted Gram condition, and preservation of that condition under root loading and source-free root extension. These give an all-source comparison for two previously certified cubes linked by an arbitrary source-bearing path. A separate all-size path calculation proves monotonicity for two endpoint sources, despite a negative ordinary derivative coefficient. Neither result covers closing a loop between two vertices already connected in the background.

The square completion is the new proof mechanism. No scan of positive finite derivatives is used as a premise. The old cube certificate is an explicitly inherited computer-assisted input, reconstructed by its own checker, not a newly discovered cube theorem.

## 1. Actual source average and rooted coefficients

Let H be a finite zero-field pair-ferromagnet, with finite nonnegative couplings, and w>=0. Hidden vertices are retained. Put M=sum w_i sigma_i, v=E M^2, D=3v^2-E M^4 and delta=D/(2v^2) when v>0. Choose ordered marks i,j with probability w_i w_j G_ij/v, including repeats, and take independent currents with boundaries i triangle j and empty. Their FULL marked union component has law Q_w. For two independent samples define A=P(C_1 intersects C_2) and

\[
 F_H(w)=D_H(w)-v_H(w)^2 A_H(w)=v_H(w)^2(2\delta_H-A_H).       \tag{1}
\]

For the zero source set the unnormalized quantities v,D,F and the measures below to zero. No normalized zero-source experiment is used. Standard finite switching gives delta<=A separately. Direct intersection is not connectivity after joining all four currents.

Fix a root r. Write mu_w=v Q_w, rho=Q_(e_r), and let eta_w be the positive unnormalized cluster measure obtained by taking ordered sources (r,i) with raw weight w_i G_ri and a sourceless partner. Both marks remain in their component, and eta_w has mass m=E[M sigma_r]. Source averaging, including the two orientations of a mixed pair, gives

\[
 \mu_{w+ze_r}=\mu_w+2z\eta_w+z^2\rho .                       \tag{2}
\]

Let j=<mu_w,eta_w>_cap, k=<mu_w,rho>_cap and T=-kappa_4(M,M,M,sigma_r). The one-visit switching identity is mu_w(r in C)=m^2. Since every eta/rho component contains r, expanding (2) and separately using sigma_r^2=1 gives the already established exact root profile

\[
 F_H(w+ze_r)=F_H(w)+f_1z+f_2z^2+4mz^3+z^4,\quad
 f_1=4(T-j),\quad f_2=8m^2-2k.                             \tag{3}
\]

This formula is reconstructed here, not credited as new. Sources at the root are allowed in (2)-(3). Introduce

\[
 C=f_2-3m^2,\quad U=f_1-m^3,\quad \Delta=4mU-C^2.             \tag{4}
\]

Call the specified graph/root/source profile Gram-admissible when U>=0 and Delta>=0 (m>=0 is automatic). Equivalently the matrix with rows (U,C/2) and (C/2,m) is positive semidefinite. This is an ADDITIONAL hypothesis on a general graph, not an automatic consequence of ferromagnetism proved here. It implies

\[
 F_H(w+ze_r)-F_H(w)\ge z(z+m)^3\ge z^4\quad(z\ge0).          \tag{5}
\]

Indeed the difference after subtracting z(z+m)^3 is z[U+Cz+mz^2], whose bracket is nonnegative by the Gram condition. A root with m=0 is disconnected by positive-coupling paths from every positive-weight source. Then the source-bearing components factor, j=k=T=f_1=f_2=0; this also handles zero sources without division.

The existing `articulation-current-transfer.md`, Section 4, certifies (4) on an isolated homogeneous cube for every nonnegative source vanishing at its root, and also F>=sum w_i^4. Its 7005-integer certificate remains a computer-assisted input with its original scope.

## 2. Exact bridge polynomial for arbitrary components

Let H_1,H_2 have disjoint vertex sets, arbitrary internal loops, roots r_1,r_2 and nonnegative sources w_1,w_2. Join the roots by ONE new edge with t=tanh K in [0,1). No other intercomponent edges are present. All old couplings and all weights, including root weights, stay fixed. Use m_i,f_(1,i),f_(2,i),j_i,k_i,T_i from the two original free components.

**Exact identity, without Gram assumptions.**

\[
 \boxed{
 F_H(w_1+w_2)=F_1+F_2
 +t[m_2f_{1,1}+m_1f_{1,2}]
 +t^2[m_1^2f_{2,2}+m_2^2f_{2,1}-8m_1^2m_2^2]
 +2t^4m_1^2m_2^2.}                                      \tag{6}
\]

The missing cubic term is exact. The edge-deleted background has zero root-root correlation; its edge-response denominator is consequently one. This does not assert that the general edge-response numerator has no cubic term.

Here is an independent sector derivation. Conditional on the two root spins, the component interiors are independent. Their root spin correlation after adding the bridge is t. Their even conditional moments equal the free even moments; their odd conditional moments are the root sign times the corresponding root-inserted moment. Therefore

\[
 v_H=v_1+v_2+2tm_1m_2,\quad
 D_H=D_1+D_2+4t(m_2T_1+m_1T_2)+12t^2m_1^2m_2^2.           \tag{7}
\]

Put N_i=v_i^2 A_i. In each sourced/sourceless current pair, the bridge parity is forced by which sides contain its marks. A cross pair forces the edge open and contributes a factor t in unnormalized source mass. For a within-side pair the bridge has even parity in both currents and is independently open with probability t^2. Summing the four labelled source occurrences by side gives

\[
 N_H=N_1+N_2+4t(m_2j_1+m_1j_2)
       +2t^2(m_1^2k_2+m_2^2k_1)
       +(4t^2-2t^4)m_1^2m_2^2.                            \tag{8}
\]

The 3+1 allocation gives j_i. In the 2+2 allocation, two cross pairs always meet and have mass 4t^2 m_1^2m_2^2. For one within-side pair on each side, either bridge attachment can cause a collision in the other component. Their union has raw weight t^2 m_1^2 k_2+t^2 m_2^2 k_1-t^4m_1^2m_2^2. The two ordered allocations give the factor two. This retains the attachments missed by requiring only both original root visits. Subtracting (8) from (7) gives (6).

At t=0, (6) reduces to the sum of disjoint-component margins. At t approaching one it agrees with exact root identification and the older articulation formula. The t=1 endpoint is a limiting locked bridge, not a finite coupling.

## 3. A positive bridge increment from the rooted Gram condition

Suppose each specified rooted component is Gram-admissible. Put a=m_1,b=m_2, and use C_i,Delta_i from (4). When a,b>0, completing two squares in (6) yields

\[
 \boxed{
 F_H-F_1-F_2
 =\frac{tb}{4a}\big[(C_1+2tab)^2+\Delta_1\big]
 +\frac{ta}{4b}\big[(C_2+2tab)^2+\Delta_2\big]
 +t(1-t^2)ab\big[(a-b)^2+2(1-t)ab\big]\ge0 .}           \tag{9}
\]

This is an equality followed by a sign consequence. If a or b is zero, the factorization observation after (5) gives a zero increment directly, so no singular expression is used. In particular, positive component margins remain positive after the bridge. A quantitative part that can be retained is

\[
 F_H-F_1-F_2\ge 2t(1-t)^2(1+t)m_1^2m_2^2.                 \tag{10}
\]

For a,b>0 and 0<t<1 the right side is positive. It is a bound for F with the actual new source variance; it is not a positive critical defect at growing source scale. More importantly, (9) proves an endpoint comparison with the DISCONNECTED background. It does not prove monotonicity between every two positive bridge strengths. The latter is a different assertion.

## 4. Root loading and root transport preserve the certificate

The hypothesis in (9) can be transported through two exact operations.

**Add nonnegative source at the same root.** Increase its weight by h>=0. Then

\[
 m'=m+h,\quad C'=C+6mh+3h^2,\quad
 U'=U+(2C+3m^2)h+9mh^2+3h^3.                             \tag{11}
\]

For m>0 the new Gram determinant satisfies

\[
 \boxed{
 \Delta'=\frac{m+h}{m}\Delta
 +\frac hm(C-2m^2+mh)^2
 +h(h+m)(3h^2+8mh+8m^2)\ge0 .}                         \tag{12}
\]

For m=0,C=0 the direct expression is Delta'=4hU+3h^4. If m+h>0, Delta'>=0 implies U'>=0; if m+h=0 the old U is unchanged. Thus Gram-admissibility is preserved without restricting the original root weight. Equations (3),(5) also show the increase of F is at least h^4.

**Move the root across a fresh source-free edge.** Add a fresh root r' joined only to r with tangent t, leaving its source weight initially zero. The source distribution, F and full augmented collision for the old source remain unchanged: this is a one-terminal source-free decoration. The NEW root profile, however, is

\[
 m'=tm,\quad C'=t^2[C-2(1-t^2)m^2],\quad
 U'=t[U+(1-t^2)m^3].                                    \tag{13}
\]

To derive it, use (6) with the new isolated root carrying a variable source z, then read its coefficients. Direct substitution gives

\[
 \boxed{
 \Delta'=t^2\{\Delta+(1-t^2)(C+2t^2m^2)^2
                         +4(1-t^2)^2m^4\}\ge0 .}        \tag{14}
\]

U'>=0 is immediate; zero t and zero m are included. Alternating (13) with (11) therefore transports a specified certificate along any finite source-bearing path, with arbitrary finite nonnegative path couplings. Each newly assigned path weight contributes at least its fourth power to the retained margin.

**Certified application.** Take TWO disjoint homogeneous cube blocks, each at any separately chosen finite nonnegative coupling and with arbitrary nonnegative weights on all its vertices. Join selected vertices by any finite path whose internal vertices are fresh, with arbitrary nonnegative source weights and finite nonnegative edge couplings. There are no further edges. Start with the inherited root-zero cube certificate, use (11) for each endpoint source, transport one certificate along the internal path via (13),(11), and apply (9) to the final edge. Together with the inherited cube margin this proves

\[
 \boxed{F_H(w)\ge\sum_{i\in V(H)}w_i^4,\quad
 A_H\le2\delta_H-\frac{\sum_iw_i^4}{v_H^2}<2\delta_H}       \tag{15}
\]

for every nonzero nonnegative source. This is an unbounded-size source-bearing family, conditional only on the explicitly reconstructed finite cube certificate. It is not a general tree-of-cubes theorem: after joining two nontrivial blocks, preservation of a certificate at a different desired root is not proved. Cubes sharing edges/faces and dense boundaries are not covered. Even when this graph embeds as a subgraph of Z^3, it is not the infinite critical lattice marginal.

## 5. An all-size physical path check, and limitations of coefficient tests

For a tree with sources only at two distinct vertices, source-free branches off their unique path can be pruned without changing source moments or A. Let the path tangents be t_1,...,t_m in (0,1), r=product t_i, and S=sum_i(1-t_i^2). Give the two marked vertices weights u,v>=0. Direct parity summation along the path, or the independently established two-port series law, gives

\[
 \boxed{F=u^4+v^4+4uv(u^2+v^2)r+2u^2v^2r^2(3-S).}        \tag{16}
\]

For completeness, the two-spin source distribution determines D. On collapsing the path, the only disjoint source-cluster pair consists of the opposite singleton terminal sets. The conditional internal contact is r^2[S-1+r^2]/(1-r^2)^2. Multiplying its probability by the two singleton source masses and subtracting it from the effective-edge margin gives (16). No fixed-distinct-source conditioning replaces the same-source mixture.

Vary one t_i=x, leaving b=product_(j!=i)t_j and S_0=sum_(j!=i)(1-t_j^2) fixed. Then

\[
 F(x)=u^4+v^4+4buv(u^2+v^2)x+2u^2v^2b^2[(2-S_0)x^2+x^4],
\]
\[
 F'(x)=4uvb[(u^2+v^2)+uvb((2-S_0)x+2x^3)].               \tag{17}
\]

Since S_0<=-2 log b and sup_(0<b<=1) b(-2 log b-2)_+=2e^{-2},

\[
 F'(x)\ge4uvb[u^2+v^2-2e^{-2}uv]>0                      \tag{18}
\]

for u,v,b>0 and 0<=x<=1. The derivative is zero for a single surviving endpoint source; zero edges follow by continuity. Thus this REAL all-size family has coupling monotonicity, not merely a sampled list of positive derivatives.

The ordinary monomial coefficients of the derivative need not be positive. A four-edge path, three tangents fixed at 1/2, the fourth x, and u=v=1 gives

\[
 F(x)=2+x-x^2/128+x^4/32,\qquad F'(x)=1-x/64+x^3/8>0.    \tag{19}
\]

The coefficient -1/64 is physical. It does not refute interval positivity or the earlier half-line/Bernstein sufficient test; the latter still succeeds on this example.

Finally the rooted Gram hypothesis alone must not be promoted to edge monotonicity or arbitrary re-rooted block closure. Algebraic profiles with m_1=m_2=1, f_(1,1)=f_(1,2)=5, f_(2,1)=f_(2,2)=-1 satisfy U_i=4,C_i=-4,Delta_i=0. Their bridge increment is 10t-10t^2+2t^4, nonnegative by (9), but its derivative at t=3/4 is -13/8. Identifying their roots gives m=2,U=-2,C=-2,Delta=-20, failing the Gram test. These are FORMAL profile controls; no Ising realization is asserted. They limit what follows from the stated cone alone, not the physical monotonicity conjecture.

## 6. Evidence boundary and decision

The bridge identity is for arbitrary internally looped components. The positive increment is conditional on the explicit root Gram matrices. The cone-preserving operations are unconditional algebra once that hypothesis holds. The two-cube/path application imports the published cube integer certificate with its exact homogeneous-block assumptions. The physical two-source path monotonicity is proved directly and does not import that certificate or CJN monotonicity.

No general physical cubic-sign theorem, all-graph F>=0, h<=g, scale-uniform fourth defect, pure-power normalization, full-limit uniqueness or conformal covariance is established. Exploratory long-double searches did not locate a negative derivative in the completed runs; these scans are NOT proof inputs or certificates and their results are not used to support a universal claim. They serve only to choose the analytic branch investigated here.

After the recent auxiliary-only batches, the research decision is to retain (9) as a verified positivity-preserving move and stop treating more bridge/path decorations as the next critical target. The missing step is closure across an edge whose endpoints are ALREADY connected through a source-bearing multi-terminal region, or an independent native critical meeting lower bound. Every dense cubic-lattice box needs that step. A proof of factor two would itself still require an independent scale-normalized augmented intersection lower bound to settle O3.

The new checker reconstructs root coefficients through positive cluster measures and independent spin sums, checks complete bridge collisions and their normalization, verifies the algebraic identities symbolically, and checks the physical path polynomial at additional rational values. The inherited cube certificate is rerun independently of the new checker. No independent-agent, proof-assistant or whole-history mathematical certification is claimed.

Primary conventions: Aizenman--Duminil-Copin, arXiv:1912.07973v4, Sections 3.1--3.2 and Appendix A.1 (finite switching and component weights only). Internal inputs: `source-averaged-current-transfer.md`, `articulation-current-transfer.md`, and `two-port-contact-closure.md`, only at the finite scopes reconstructed above. No literature-priority claim is made for the component factorization or square-completion technique.
