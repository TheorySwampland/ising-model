# Multi-terminal quartic gain and the microscopic edge budget

**Unit:** Ising 3.3.9. **Batch:** 08. **Author:** multi_terminal. **Date:** 2026-10-09 UTC. Read-only peer checkpoint: `3b9e1c32f0f16780ef15d6362e03fcaba241851e`. The [complete problem](../input/problem.md) remains open. This manuscript is to be used with its designated nonauthor review.

The finite single-bridge mechanism extends in two different ways. First, every increase of one pair coupling, even inside an already connected graph with arbitrary cycles, has an exact nonnegative derivative term plus three times the square of its variance gain. Second, joining two initially independent arbitrary blocks by exactly two edges gives the same coefficient three for their **total** variance gain; the denominator two from a generic two-step argument is unnecessary. A connected six-spin example shows why this two-edge theorem cannot simply be extended to three edges.

There is also an independent original-model scale estimate. A convolution-square argument bounds the magnetic two-point row at **every** lattice vertex by the source-scale susceptibility, without restricting the outer box. It follows that, along any monotone insertion path of original microscopic edges, the sum of all the explicit quadratic gains divided by the original variance squared is at most \(C_f/N\). This is an upper bound on that particular certificate. It does not upper bound the physical fourth deficit: an exact positive clock-covariance remainder is retained and can carry its macroscopic part.

## 1. Finite convention and the inputs actually used

Let \(G\) be a finite free pair Ising graph at zero field, with finite couplings \(J_e\ge0\). Parallel edges can be combined as a single pair coefficient; arbitrary internal cycles and disconnected components are allowed. Keep a nonnegative source \(w\), and put
\[
 M=\sum_xw_x\sigma_x,\qquad
 V=E M^2,\qquad
 D=-\kappa_4(M)=3V^2-E M^4,
\]
\[
 F_x=E(M\sigma_x),\qquad
 D_x=-\kappa_4(M,M,M,\sigma_x).
 \tag{MT1}
\]
Zero sources are permitted in auxiliary blocks, with these quantities set to zero. Variance-normalized conclusions require a nonzero total source. The magnetic variable \(h\) is the coefficient in \(e^{hM}\), without another factor of inverse temperature.

The finite fourth-order input is FT1 of [fourth-order-transfer.md](fourth-order-transfer.md), with its attribution to Defect's finite four-state clock proof: every entry of \(-U_4\), including repeated labels, is nonnegative and nondecreasing in every nonnegative pair coupling. Its application here is only to finite zero-field laws. In particular
\[
 {\cal R}_e:=\partial_{J_e}D\ge0.
 \tag{MT2}
\]
The derivative exists by finite analyticity; at a zero coefficient it is the right derivative. Ordinary GKS gives nonnegative derivatives of even spin moments. The weighted Lebowitz identity gives, for \(e=uv\),
\[
 c_e:=\operatorname{Cov}(M^2,\sigma_u\sigma_v)
 =2F_uF_v+\kappa_4(M,M,\sigma_u,\sigma_v),
 \qquad 0\le c_e\le2F_uF_v.
 \tag{MT3}
\]
This is also the previously used TS7, not a new correlation inequality.

One further classical input is GHS at nonnegative fields for finite ferromagnetic pair interactions, already adopted in [real-response.md](real-response.md), the paragraph after (9), and used in MA4 and TS8: all third spin cumulants are nonpositive, including repeated labels. Its existing primary pointer is Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), (1.8), DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608). The present branch reuses that established general-pair input. The new positive-pin consequence below is derived explicitly.

A useful positive-pin consequence, with a short proof, is
\[
 \boxed{D_x\ge2F_x^3.}
 \tag{MT4}
\]
Indeed, conditional on \(\sigma_x=+1\), the remaining graph is a pair ferromagnet with fields \(J_{xy}\ge0\). A source term at \(x\) becomes a constant, which does not affect a third cumulant. Spin flip in the unpinned law gives
\[
 E^+M=F_x,\quad E^+M^2=V,\quad
 E^+M^3=E(\sigma_xM^3).
\]
Thus GHS says
\[
 0\ge\kappa_3^+(M)=E(\sigma_xM^3)-3VF_x+2F_x^3
 =-D_x+2F_x^3.
\]
No mixed-sign boundary condition, posterior law, or zero-field sixth-order sign is used.

## 2. One physical edge at arbitrary finite strength

Increase a single pair coefficient \(J_{uv}\) by \(s\ge0\), leaving every other coefficient and the source fixed. The old graph may already connect \(u\) and \(v\). Write
\[
 \eta=\sigma_u\sigma_v,\quad g=E_-\eta,\quad
 t=\tanh s,\quad \alpha=\frac{t}{1+tg},\quad
 v=E_-M^2,
\]
\[
 c=\operatorname{Cov}_-(M^2,\eta),\qquad
 d=\operatorname{Cov}_-(M^4,\eta),\qquad
 {\cal R}=6vc-d=\partial_{J_{uv}}D_-.
 \tag{MT5}
\]
All expectations on the right are in the actual old law. Since \(g\ge0\), the denominator is positive. Direct expansion of the changed edge gives, for every observable \(A\),
\[
 E_+A=E_-A+\alpha\operatorname{Cov}_-(A,\eta).
 \tag{MT6}
\]
This is a normalized finite identity. In particular the actual generating function satisfies the entire identity
\[
 L_+(h)=
 \frac{L_-(h)+tE_-[\eta e^{hM}]}{1+tg}.
 \tag{MT7}
\]
For real \(h\), one may write \(L_+/L_-=(1+tE_{-,h}\eta)/(1+tg)\), where \(E_{-,h}\) is the **actual** source tilt. No frozen FK tilt is being substituted.

Let \(\Delta V=V_+-v=\alpha c\). Substituting MT6 for the second and fourth moments proves
\[
 \boxed{
 D_+-D_-=\alpha{\cal R}+3(\Delta V)^2,
 \qquad {\cal R}\ge0,
 \qquad D_+-D_-\ge3(\Delta V)^2.}
 \tag{MT8}
\]
Here \({\cal R}\ge0\) is exactly MT2. The first inequality in FT7 alone would not show the explicit square unless the binary edge reweighting MT6 were also used. Formula MT8 is valid on an already connected graph; it does not extend the independent-block factorization of FS15 to that graph.

The accompanying upper interval is
\[
 3(\Delta V)^2\le D_+-D_-
 \le6v\,\Delta V+3(\Delta V)^2
 =3(V_+^2-v^2),
 \tag{MT9}
\]
because \(d\ge0\) by GKS. If \(c=0\), MT2 and \(d\ge0\) force \({\cal R}=d=0\), so no first-fourth moment change occurs. Zero increments and zero source cases require no division.

### A mixed four-point version

For four nonnegative sources \(M_1,\ldots,M_4\), write
\[
 C_{ij}=E(M_iM_j),\qquad
 {\cal D}=-\kappa_4(M_1,M_2,M_3,M_4).
\]
The single-edge change gives
\(\Delta C_{ij}=\alpha\operatorname{Cov}_-(M_iM_j,\eta)\ge0\).
Expanding the three products in the fourth cumulant yields
\[
 \boxed{
 {\cal D}_+-{\cal D}_-
 =\alpha\,\partial_{J_{uv}}{\cal D}_-
 +\sum_{\pi\in{\cal P}_2(4)}
       \prod_{\{i,j\}\in\pi}\Delta C_{ij}
 \ge\sum_{\pi\in{\cal P}_2(4)}
       \prod_{\{i,j\}\in\pi}\Delta C_{ij}.}
 \tag{MT10}
\]
FT1 supplies the nonnegative derivative after contraction. The sources may overlap and all repeated labels are retained. This is a coefficientwise-positive four-source statement. It does not assert positive semidefiniteness of the covariance difference for arbitrary signed tests.

## 3. An exact many-edge path and its positive remainder

Let \(J^{(0)},\ldots,J^{(m)}\) be any finite monotone path in which step \(k\) increases the coefficient of \(e_k=u_kz_k\) by \(s_k\ge0\). A pair may recur, and all existing interactions are retained. Let \(V_k,D_k\) be the actual zero-field quantities after that step, and define
\[
 d_k=V_k-V_{k-1}\ge0,\quad
 \alpha_k=\frac{\tanh s_k}
 {1+\tanh s_k\,E_{k-1}(\sigma_{u_k}\sigma_{z_k})},\quad
 {\cal R}_k=\partial_{J_{u_kz_k}}D_{k-1}\ge0.
\]
Then
\[
 \boxed{
 D_m-D_0=\sum_{k=1}^m\alpha_k{\cal R}_k
              +3\sum_{k=1}^m d_k^2
 \ge3\sum_{k=1}^m d_k^2
 \ge\frac{3(V_m-V_0)^2}{m}.}
 \tag{MT11}
\]
The last bound is used only if \(m\ge1\); the empty path has no change. For positive total variance gain, the exact effective count
\[
 m_{\rm eff}=\frac{(V_m-V_0)^2}{\sum_kd_k^2}
 \quad\hbox{satisfies}\quad 1\le m_{\rm eff}\le m.
 \tag{MT12}
\]
Thus MT11 retains a measurable concentration benefit if the actual gains are concentrated. It does not assume that this effective count stays bounded.

Parallel labels on the same physical pair can first be combined as one pair coefficient. Combining consecutive updates of that same coefficient increases the retained quadratic sum, since their nonnegative variance increments add before squaring. Neither a sum of independent single-bridge responses at already connected stages nor an unsaturated sum of original channel labels is used.

If the initial graph consists of two independent vertex blocks \(A,B\), all \(m\) updates are the added cut edges, and \(C_{AB}=E_m(M_AM_B)\), then
\[
 V_m-V_0\ge2C_{AB}
\]
by GKS for the two within-block variances. Consequently
\[
 D_m-D_A-D_B\ge\frac{12 C_{AB}^2}{m}.
 \tag{MT13}
\]
The dependence on the number or concentration of actual updates is material. Section 5 gives a stronger bound for exactly two cut edges, and Section 6 gives a counterexample to removing that dependence for all cuts.

### The remainder as an actual positive clock response

The finite clock representation in FT4–FT5 permits a positive integral description of the part retained in MT11. Under the two-replica four-state clock law of the same graph, put
\[
 P_w(\theta)=\operatorname{Re}\left(\sum_xw_xe^{i\theta_x}\right)^4,
 \qquad c_e^{\rm clk}(\theta)=\cos(\theta_u-\theta_v).
\]
The representation and a finite differentiation give
\[
 D=2E^{\rm clk}P_w,\qquad
 \boxed{{\cal R}_e
 =4\operatorname{Cov}^{\rm clk}(P_w,c_e^{\rm clk})\ge0.}
 \tag{MT14}
\]
Although \(P_w\) need not be pointwise nonnegative, it is a nonnegative linear combination of real characters. The character monotonicity used in FT1 proves the displayed covariance sign. No pointwise replacement of this polynomial is made.

For any piecewise \(C^1\) coordinatewise nondecreasing finite coupling path \(J(s)\), the exact chain rule is
\[
 D(1)-D(0)
 =\int_0^1\sum_e\dot J_e(s)\,{\cal R}_e(J(s))\,ds.
 \tag{MT15}
\]
This is a real edge-coupling interpolation of the actual zero-field law, not a tilt by \(M^2\). The derivative has the source-field expression
\[
 \boxed{
 {\cal R}_{uv}
 =4(F_uD_v+F_vD_u)
 -\kappa_6(M,M,M,M,\sigma_u,\sigma_v).}
 \tag{MT16}
\]
To check the coefficient, expand \(E(M^4\sigma_u\sigma_v)\) into the sixth cumulant, its \(4+2\) partitions, and its \(2+2+2\) partitions. The \(uv\) pair contributes \(G_{uv}E M^4\); the six \(MM\) pairs and twelve remaining complete pairings together give \(6V c_{uv}\); the four \(Mu\) and four \(Mv\) choices give \(-4F_uD_v-4F_vD_u\). Subtracting \(G_{uv}E M^4\) and inserting MT5 proves MT16. All repeated labels remain valid in the moment-cumulant identity.

The sign of the whole expression is proved by MT14. No independent sign or smallness of the mixed sixth cumulant is inferred. In particular discarding that term is unjustified.

## 4. The exact two-cut-edge partition function

Let \(A,B\) now be disjoint finite ferromagnets with no interactions between them, with arbitrary internal cycles and nonnegative sources \(M_A,M_B\). Choose endpoints
\[
 a_1,a_2\in A,\qquad b_1,b_2\in B
\]
and add the two edges \(a_ib_i\), with \(t_i=\tanh J_i\in[0,1)\). Endpoints within a block may coincide, including identical parallel edges between the two blocks. Put
\[
 g_A=E_A(\sigma_{a_1}\sigma_{a_2}),\qquad
 g_B=E_B(\sigma_{b_1}\sigma_{b_2}),\qquad
 p=t_1t_2,\qquad Z=1+p g_Ag_B>0.
\]
Write
\[
 f_{A,i}=E_A(M_A\sigma_{a_i}),\quad
 f_{B,i}=E_B(M_B\sigma_{b_i}),\quad
 A_i=f_{A,i}f_{B,i},
\]
\[
 c_A=\operatorname{Cov}_A(M_A^2,\sigma_{a_1}\sigma_{a_2}),\quad
 c_B=\operatorname{Cov}_B(M_B^2,\sigma_{b_1}\sigma_{b_2}),
\]
\[
 R_A=\partial_{J_{a_1a_2}}D_A,\quad
 R_B=\partial_{J_{b_1b_2}}D_B,\quad
 L_i=f_{A,i}D_{B,b_i}+f_{B,i}D_{A,a_i}.
 \tag{MT17}
\]
The derivative in \(R_A\) is an increase of that pair coefficient even if the pair was absent. If the endpoints coincide, their product is constant one; define \(c_A=R_A=0\). The same convention applies to \(B\). MT2–MT3 give
\[
 R_A,R_B\ge0,\qquad
 0\le c_A\le2f_{A,1}f_{A,2},\qquad
 0\le c_B\le2f_{B,1}f_{B,2}.
 \tag{MT18}
\]

For the actual source tilt in each original block set
\[
 m_{A,i}(h)=E_{A,h}\sigma_{a_i},\qquad
 e_A(h)=E_{A,h}(\sigma_{a_1}\sigma_{a_2}),
\]
and use the analogous notation in \(B\). Summing both edge factors simultaneously gives
\[
 \boxed{
 L_H(h)=\frac{L_A(h)L_B(h)}{Z}
 \bigl[1+t_1m_{A,1}(h)m_{B,1}(h)
        +t_2m_{A,2}(h)m_{B,2}(h)
        +p e_A(h)e_B(h)\bigr].}
 \tag{MT19}
\]
The quotient form is restricted to nonzero child MGFs. Its entire numerator identity is valid at every complex \(h\). The zero-field normalizer is \(Z\), not one. The even endpoint correlations in the last term are actual field-dependent observables; they are not replaced by \(g_A,g_B\).

Let \(S=V_A+V_B\) and \(\Delta V=V_H-S\). The exact second-order expansion of MT19 is
\[
 \boxed{
 \Delta V
 =\frac{2(t_1A_1+t_2A_2)+p(g_Bc_A+g_Ac_B)}{Z}\ge0.}
 \tag{MT20}
\]
For fourth order, let \(N(h)\) be the square bracket in MT19. The local expansion
\[
 m_{A,i}(h)=f_{A,i}h-D_{A,a_i}h^3/6+O(h^5)
\]
and the even expansion of \(e_A\) give
\[
 N(0)=Z,\qquad N''(0)=Z\Delta V,
\]
\[
 N''''(0)
 =-4(t_1L_1+t_2L_2)
   +p(-g_BR_A-g_AR_B+6c_Ac_B).
 \tag{MT21}
\]
Indeed \(e_A''(0)=c_A\), while
\[
 e_A''''(0)
 =\operatorname{Cov}_A(M_A^4,\sigma_{a_1}\sigma_{a_2})
          -6V_Ac_A=-R_A.
\]
Since \(N\) is even, the fourth derivative of \(\log(N/Z)\) at zero is
\(N''''(0)/Z-3[N''(0)/Z]^2\). Therefore
\[
 \boxed{
 D_H-D_A-D_B
 =3(\Delta V)^2+
 \frac{4(t_1L_1+t_2L_2)
       +p(g_BR_A+g_AR_B-6c_Ac_B)}{Z}.}
 \tag{MT22}
\]
The negative term \(-6pc_Ac_B\) is essential. It is the product of the two original blocks' even energy responses. The theorem below pays it using a positive-pin magnetic inequality; it is not simply omitted.

## 5. A two-edge quartic theorem without an edge-count denominator

**Theorem.** In the complete finite scope of Section 4,
\[
 \boxed{
 D_H-D_A-D_B\ge3(V_H-V_A-V_B)^2.}
 \tag{MT23}
\]
In fact the remainder displayed in MT22 is at least
\(4(t_1A_1^2+t_2A_2^2)/Z\).

**Proof.** MT4 in each original block gives
\[
 L_i\ge2f_{A,i}f_{B,i}
              (f_{A,i}^2+f_{B,i}^2)\ge4A_i^2.
\]
By MT18, \(c_Ac_B\le4A_1A_2\). Thus, retaining also the nonnegative \(R\) terms, the numerator of the remainder is at least
\[
 16(t_1A_1^2+t_2A_2^2)-24pA_1A_2.
\]
Writing \(Q=t_1A_1^2+t_2A_2^2\), the elementary inequality
\(Q\ge2\sqrt p\,A_1A_2\) gives
\[
 24pA_1A_2\le12\sqrt p\,Q\le12Q.
\]
Hence the numerator is at least \(4Q\ge0\). If a source, coupling, or endpoint response vanishes, these same inequalities hold without division. This proves MT23 and the stated remainder. \(\square\)

This theorem allows a genuine two-edge cycle through arbitrary blocks. It is stronger than applying MT11 with \(m=2\). It also handles a source in only one block, when the two edges induce a nontrivial pair interaction inside that sourced block.

For \(m\ge2\) cut edges between two initially independent blocks, use MT23 on any first two cut edges, followed by MT8 on each of the remaining \(m-2\) edges. There are \(m-1\) nonnegative variance increments after grouping the first two. Cauchy–Schwarz gives
\[
 \boxed{
 D_H-D_A-D_B
 \ge\frac{3(V_H-V_A-V_B)^2}{m-1}
 \ge\frac{12\,\operatorname{Cov}_H(M_A,M_B)^2}{m-1}.}
 \tag{MT24}
\]
The case \(m=1\) is covered by the stronger independent-bridge identities FS15–FS22, or directly by MT8. Choosing the first two edges to capture a large part of the actual gain may improve the retained sum of squares. No bounded effective count on the original cubic source has been proved.

### The resulting actual magnetic and zero certificate

For any final nonzero source, let \(K_H=D_H/V_H^2\), let \(y_{1,H}\) be its first variance-normalized Lee–Yang zero, and let
\(m_H(t)=\partial_t\log E_H e^{tM/\sqrt{V_H}}\).
The previously proved positive-source sum rules and FT26 imply
\[
 K_H\ge B>0
 \ \Longrightarrow\
 y_{1,H}\le\sqrt{6/B},\qquad
 t-m_H(t)\ge\frac{t^3B}{6(1+t^2/2)}
 \quad(t>0).
 \tag{MT25}
\]
Here \(B\) may be the actual normalized right side of MT11, MT23 or MT24, including any retained initial \(D_0\). For example MT23 gives
\(y_{1,H}\le\sqrt2\,V_H/\Delta V\) when \(\Delta V>0\).
The real-field inequality concerns exactly the site field \(t w_x/\sqrt{V_H}\). It is obtained from a proved fourth certificate and the Lee–Yang product; no claim is made about first-zero monotonicity under a bond added to a connected graph.

## 6. A three-edge failure with both blocks connected

The tempting extension \(D_H-D_A-D_B\ge3(V_H-V_A-V_B)^2\) for an arbitrary number of cut edges is false. Here is an exact finite example with all internal block couplings positive.

Let \(A=\{a_1,a_2,a_3\}\) and \(B=\{b_1,b_2,b_3\}\). Each block is a three-spin chain, with
\(\tanh J_{a_1a_2}=\tanh J_{a_2a_3}
=\tanh J_{b_1b_2}=\tanh J_{b_2b_3}=r=1/100\).
Add the three edges \(a_ib_i\), each with \(\tanh J_i=3/4\), and put source weight one at all six spins. Both initial blocks are connected; the final graph is the six-vertex ladder, with all seven coefficients finite and strictly positive.

For a symbolic \(r\), define the high-temperature numerator by uniform spin expectation
\[
 T_r(\sigma)=
 \prod_{i=1}^3(1+\tfrac34\sigma_{a_i}\sigma_{b_i})
 \prod_{e\in E_A\cup E_B}(1+r\sigma_{e_-}\sigma_{e_+}),
 \quad
 Z_r=E_{\rm unif}T_r,\quad
 N_{j,r}=E_{\rm unif}(M^jT_r).
\]
Expansion using \(E_{\rm unif}\sigma_S=0\) unless every spin exponent is even gives
\[
\begin{aligned}
 Z_r={}&1+\tfrac98r^2+\tfrac9{16}r^4,\\
 N_{2,r}={}&\tfrac{21}2+\tfrac{49}2r+\tfrac{287}8r^2
                     +\tfrac{147}8r^3+\tfrac{231}{32}r^4,\\
 N_{4,r}={}&\tfrac{525}2+\tfrac{1813}2r+\tfrac{5131}4r^2
                     +\tfrac{1617}2r^3+\tfrac{1701}8r^4.
\end{aligned}
 \tag{MT26}
\]
These are complete finite polynomials, not floating estimates. The independent two-chain baseline is
\[
 S_r=6+8r+4r^2,\qquad
 D_{0,r}=12+64r+128r^2+96r^3+24r^4.
\]
Since \(V_H=N_{2,r}/Z_r\) and \(D_H=3V_H^2-N_{4,r}/Z_r\),
\[
 D_H-D_{0,r}-3(V_H-S_r)^2=\frac{P(r)}{Z_r},
\]
\[
\begin{aligned}
 P(r)={}&-\tfrac92+\tfrac{255}2r+\tfrac{3351}4r^2
 +1479r^3+\tfrac{4515}4r^4+\tfrac{531}2r^5\\
 &-\tfrac{675}4r^6-162r^7-\tfrac{81}2r^8.
\end{aligned}
 \tag{MT27}
\]
At \(r=1/100\), the exact values include
\[
 Z_r=\frac{1600180009}{1600000000},\qquad
 S_r=\frac{15201}{2500},
\]
\[
 \boxed{
 D_H-D_{0,r}-3(V_H-S_r)^2
 =-\frac{62794693722407481}{20002250112500000}<0.}
 \tag{MT28}
\]
At \(r=0\), the same negative margin is already \(-9/2\): the final graph is then three independent dimers, with total variance gain \(9/2\) and fourth gain \(225/4\). The positive \(r\) in MT28 avoids relying merely on a disconnected limiting example or an unspecified continuity margin.

A single new exact-rational enumeration of these 64 spin assignments generated the displayed polynomials. The formulas themselves specify a reproducible finite analytic verification; no old checker or random scan was rerun. This is a scope counterexample for a finite heterogeneous graph. It does not negate an original critical-lattice amplitude or the two-edge theorem.

### The same failed strong bound using only original critical edges

Root supplied the following strengthening after checking the six-spin example. It uses an actual finite subgraph of the original lattice with every retained edge at \(\beta_c\), though its sparse finite source is not a growing smooth source.

Put \(t_c=\tanh\beta_c\). The already established original susceptibility/path comparison in MA20–MA22 implies \(t_c\ge1/5\); only this weaker consequence is needed. Begin with eight isolated pairs \(a_i,b_i\), source weight one at their sixteen endpoints, and add eight rungs \(a_ib_i\) of transmission \(t_c\). For these eight independent dimers,
\[
 \Delta V=16t_c,\qquad
 \Delta D=128t_c+96t_c^2,\qquad
 \boxed{\Delta D-3(\Delta V)^2
 =128t_c-672t_c^2\le-\frac{32}{25}.}
 \tag{MT28a}
\]
Indeed \(128-672t_c\le-32/5\) and \(t_c\ge1/5\).

To make each initial block connected while retaining only actual critical nearest-neighbor edges, take
\[
 a_i=(i\ell,0,0),\qquad b_i=(i\ell,1,0),
 \qquad 1\le i\le8,
\]
with a positive integer \(\ell\). In each row connect successive marked endpoints by the straight length-\(\ell\) lattice path, put zero source on its interior vertices, and delete every other edge except the eight displayed rungs. Initially omit all rungs, giving two disjoint connected chains. Every retained physical edge has coupling \(\beta_c\). In the final graph add precisely those eight rungs.

Summing a degree-two zero-source path gives the endpoint transmission \(t_c^\ell\): expand its edge factors, and only the empty subset and the whole path have no odd internal vertices. Applying this to all fourteen row segments makes the endpoint source laws exactly the sixteen-spin ladder with internal row transmission \(\rho=t_c^\ell\) and rung transmission \(t_c\). It applies both before and after adding the rungs; all intervening partition factors cancel in source moments.

The difference \(\Delta D-3(\Delta V)^2\) is a continuous rational function of \(\rho\) near zero, with strictly positive finite spin partition denominator, and at \(\rho=0\) it has the margin MT28a. Since \(0<t_c<1\), some finite \(\ell\) therefore gives
\[
 \Delta D-3(\Delta V)^2<-\frac{16}{25}<0.
 \tag{MT28b}
\]
This is a finite existence proof; no numerical value of \(\beta_c\) or unproved correlation exponent is used. Both actual blocks are connected, all internal lattice paths and repeated interactions have been retained as specified, and the eight cut edges are physical original edges. The example refutes only the proposed unrestricted many-edge strengthening. It places no restriction on the non-Gaussian limit of the original diffuse family.

## 7. Uniform source potential at every original lattice vertex

Return to the prescribed original infinite critical free state. Fix
\(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), \(f\not\equiv0\), and for every sufficiently large **real** \(N\) put
\[
 w_N(x)=f(x/N),\quad
 V_N=E_{\mu_{\beta_c}^{\rm f}}\left(\sum_xw_N(x)\sigma_x\right)^2,
 \quad n=\lceil N\rceil,
 \quad F_N(x)=\sum_yw_N(y)G_c(x-y).
\]
Use the already reviewed original-state inputs from BS16–BS19,
\[
 V_N\asymp_f N^3\chi_n,\qquad
 \chi_n\le Cn^2,\qquad
 \chi_m\le C(m/n)^2\chi_n\quad(m\ge n\ge1).
 \tag{MT29}
\]
The only new spatial argument here is the following bound:
\[
 \boxed{\sup_{x\in\mathbb Z^3}F_N(x)\le C_f\chi_n.}
 \tag{MT30}
\]
In particular \(x\) is not restricted to an \(O(N)\) window.

**Proof.** Fix \(s\ge1\) with \(\operatorname{supp}f\subset[-s,s]^3\), put \(r=\lceil sN\rceil\), and let \(B=\Lambda_r\). Its indicator has the explicit convolution
\[
 (1_B*1_B)(y)
 =\prod_{j=1}^3(2r+1-|y_j|)_+.
\]
On \(B\) this is at least \((r+1)^3\), and hence on the whole lattice
\[
 w_N(y)\le\frac{\|f\|_\infty}{(r+1)^3}(1_B*1_B)(y).
\]
By \(G_c\ge0\) and symmetry of \(B\),
\[
 F_N(x)\le\frac{\|f\|_\infty}{(r+1)^3}
 \sum_{u,v\in B}G_c(x-u+v).
\]
The last sum is \(E(S_BS_{x+B})\), with \(S_B=\sum_{u\in B}\sigma_u\). Exact integer translation invariance and Cauchy–Schwarz give
\[
 E(S_BS_{x+B})\le E S_B^2
 =\sum_{u,v\in B}G_c(v-u)\le|B|\chi_{2r}.
\]
Finally \(|B|/(r+1)^3\le8\), \(2r/n\) is bounded in terms of \(s\), and MT29 gives MT30. No monotonicity of \(G_c(x)\) in a radial coordinate, positivity of a Fourier density, or noninteger translation is assumed. \(\square\)

If \(H\) is any finite original subgraph containing the source support and its coefficients lie in \([0,\beta_c]\), GKS and fixed-source free exhaustion imply
\[
 0\le F_{H,J}(x)\le F_N(x)\le C_f\chi_n
 \quad(x\in H).
 \tag{MT31}
\]
The bound is independent of the volume and depth of \(H\), even for an endpoint very far from the source.

## 8. Every purely quadratic microscopic path certificate vanishes

Take any such finite \(H\), and any finite single-pair monotone path
\(0\le J^{(0)}\le\cdots\le J^{(m)}\le\beta_c\)
on its original nearest-neighbor edges. Use the unchanged source \(w_N\). The number of steps, their ordering, their split increments and the outer volume may all depend on \(N\). From MT3, MT5 and MT31,
\[
 0\le d_k=\alpha_k c_{e_k}
 \le2\alpha_k F_{k-1,u_k}F_{k-1,z_k}
 \le C_f\chi_n^2.
\]
Moreover \(\sum_kd_k=V_m-V_0\le V_N\). Thus
\[
 \boxed{
 0\le\frac{3\sum_kd_k^2}{V_N^2}
 \le C_f\frac{\chi_n^2}{V_N}
 \le C_f\frac{\chi_n}{N^3}
 \le\frac{C_f}{N}.}
 \tag{MT32}
\]
All constants are independent of the path and the outer volume. This proves a uniform failure boundary for the **explicit squared-increment term** of MT11. It does not say \(K_N\le C_f/N\): the nonnegative \(\sum\alpha_k{\cal R}_k\) has not been bounded by MT32.

There is a quantitative effective-count consequence. If the actual total variance gain is at least \(\varepsilon V_N\), then
\[
 \boxed{
 m_{\rm eff}\ge
 \frac{\sum_kd_k}{\max_kd_k}
 \ge c_f\varepsilon\frac{N^3}{\chi_n}
 \ge c_f\varepsilon N.}
 \tag{MT33}
\]
Thus for an original microscopic-edge path that creates a fixed fraction of the source variance, the count in MT12 cannot stay bounded. A formal \(m_{\rm eff}^{-1}\) certificate is not an independent positive-amplitude input in this setting.

For a two-edge construction made only by retaining original vertices, reducing original couplings, and restricting the source, its total two-step variance increase is at most \(C_f\chi_n^2\). Accordingly the explicit new square in MT23, after division by \(V_N^2\), obeys
\[
 \frac{3(\Delta V)^2}{V_N^2}
 \le C_f\frac{\chi_n^2}{N^6}\le\frac{C_f}{N^2}.
 \tag{MT34}
\]
Any strong initial-block fourth deficit is separate from this estimate. The full theorem remains useful as a finite multi-terminal identity, but the original scale still needs a collective input beyond a bounded number of microscopic contacts.

### What remains after summing every edge

For a path beginning at all zero couplings and ending at the actual free law in \(H\), the initial source consists of independent fair spins:
\[
 D_0=2\sum_xw_N(x)^4,\qquad
 \frac{D_0}{V_N^2}\le\frac{C_f}{N^3\chi_n^2}.
\]
The exact decomposition is therefore
\[
 \boxed{
 \frac{D_H}{V_N^2}
 =\frac{2\sum_xw_N(x)^4}{V_N^2}
  +{\cal T}_{N,H}
  +\frac{3\sum_kd_k^2}{V_N^2},\qquad
 {\cal T}_{N,H}:=\frac{\sum_k\alpha_k{\cal R}_k}{V_N^2}\ge0.}
 \tag{MT35}
\]
Consequently any two such microscopic paths have \({\cal T}_{N,H}\) values differing by at most \(C_f/N\), despite potentially different exact square terms. The initial independent contribution and the uniformly bounded square contribution both vanish with the source scale. Only the retained clock response can carry a positive limiting amplitude in this decomposition.

At each fixed real \(N\), take genuine finite free outer boxes \(H\uparrow\mathbb Z^3\). The source is a bounded cylinder observable, so \(D_H\to D_N\) by the prescribed state definition. MT32 is uniform through that exhaustion. For any choice of paths in those boxes,
\[
 \left|K_N-{\cal T}_{N,H}\right|
 \le \left|K_N-D_H/V_N^2\right|
       +\frac{C_f}{N}+\frac{C_f}{N^3\chi_n^2}.
 \tag{MT36}
\]
One may pass to lower or upper limits in this formula in the stated order; a separate infinite graphical process is unnecessary. It makes a positive limiting clock response equivalent to a positive limiting fourth amplitude. It does **not** prove that response, so this equivalence is not advertised as a new positive input.

The same certificate limitation holds with a genuine finite source variance in the denominator whenever it retains a proved fixed fraction \(qV_N\), at the cost \(q^{-2}\). In particular FT21 permits an actual fixed macroscopic patch meeting a positive plateau, with its explicitly truncated source. FT24–FT27 remain available if such a patch obtains a positive certificate by some further mechanism.

## 9. Source, verification and continuation boundary

Read in full for this branch: repository AGENTS, this unit's ENTRY, complete problem and input README; FS07 and FT07. The actual simultaneous-channel PC1–PC7 and the stated real-tilt warning were read for the normalization interface. MA Sections 1–2, its original path comparison MA20–MA22, TS6–TS8, and real-response (8)–(9) with the full GHS source paragraph were read for the existing conventions and inputs. No old mathematical checker was rerun.

The newly read peer is Ising 3.3.6,
[batch13-two-terminal-source.md](https://github.com/TheorySwampland/ising-model/blob/3b9e1c32f0f16780ef15d6362e03fcaba241851e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md),
blob `6cbf46554e4bf8feff8df5de2e9d5a60c0f5b8b7`, 20,435 bytes. Its complete body, including the generated energy insertion, GHS scope and unresolved all-time posterior comparison, was read. It studies elimination of branches with at most two retained terminals in a different normalized observation experiment. Its additional source-allocation theorem is not a premise here. Neither its pending review nor an unread parent is substituted for a proof of MT22–MT23.

The newly opened primary research source was Dembo–Montanari, [arXiv:0804.4726v3](https://arxiv.org/html/0804.4726v3#S3), the finite model (16) and complete GHS statement Theorem 3.2/(17). It permits site-dependent nonnegative fields and repeated labels but is written with a common edge strength. Its tree-limit theorem is not used, and that common-strength statement is not silently widened as a new premise. The general-pair GHS input is the existing own-unit interface explicitly cited in Section 1. A fresh attempt at its author-hosted Lebowitz PDF returned 404; this is recorded as a failed retrieval, not a new proof read. Neither the 1970 nor the 1974 original GHS proof was newly audited.

The Defect fourth-order theorem retains its FT attribution. The finite quadratic identity, mixed version, two-edge compensation, connected three-edge failure, global row estimate and source-scale budget have complete derivations here. Root supplied and discussed the all-original-edge eight-rung strengthening MT28a–MT28b; its reconstruction is included in full. No literature-wide novelty claim is made.

The exact calculation over 64 assignments of six spins in Section 6 is one new finite calculation addressing the proposed extension to three bridges. It can be reproduced by expanding the seven displayed factors, retaining even spin exponents, and then using the listed moment-polynomial identity. It is not evidence for an asymptotic critical claim.

The independent positive input still needed is a macroscopic lower bound on the actual clock covariance in MT14–MT16, or a genuinely collective finite-patch response not exhausted by the quadratic microscopic budget. A nonnegative derivative without a uniform lower amplitude does not supply that input. The original fixed pure-power normalization, whole real-mesh field and all Schwartz mixed moments, non-Gaussian limiting amplitude, OS axioms and clustering, smooth separated kernels, and complete Möbius covariance remain unresolved.

