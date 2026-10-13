# Cavity-mass ceiling for the component-forest certificate

**Unit: Ising 3.3.2. Batch140, independently reviewed and author-accepted pointwise result, 2026-10-13 UTC. The original target remains OPEN.**

The component-forest comparison restores correlations only between different components of the true induced complement. For a finite deletion in the cubic lattice there is one infinite complement component. Every restored covariance therefore has at least one mark in a finite cavity. This observation gives a quantitative upper bound on the forest lower certificate. It does not bound the true exterior response from above.

Root formed the cavity-mass and initial cardinality bounds. After a complete reading of v1, /root/forest_response_frontier supplied the direct filled-set isoperimetric improvement in Section 3, lowering its coefficient from4 to2; root rederived and accepted that contribution. Both are forming actors with zero independent votes. Version1 remains preserved at commit48243aa1ac2428f3133de9055762becdf603f052, blobc5c4116a72ecac6a37490a5fc97ec5dd129afe3a. Version2 changes only this formation/version prose and Section 3; no review of v1 is represented as a review of v2. The frozen CFR137 calculation is the immediate comparison source; its complete independent review and actual author acceptance were subsequently published in batch137. The exact FCM140 v2 has its own complete independent review and actual author acceptance in the [reception record](review-component-forest-cavity-mass-ceiling.md); this does not transfer a source review to the new result. All arguments needed for the upper bound are stated explicitly below.

## 1. Exact model, comparison and observable

Fix a real R>=1 and 0<beta<beta_c in the homogeneous nearest-neighbour unit-coupling Ising model on Z^3, at zero field with free infinite-volume prescription. Let S be finite, D=Z^3\S its full induced complement, and D_0 its unique infinite connected component. Write
\[
 A=A(S)=D\setminus D_0,\qquad B=S\cup A .
 \tag{FCM1}
\]
Thus A is the union of all finite complement components and B is the filled deletion. Both are finite. Indeed, outside a box containing S the nearest-neighbour lattice is connected; every infinite complement component meets that outside set, and every other component is contained in the box. When S is empty, A and B are empty.

Use the original full Gaussian and critical external variance:
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad
 W_R=\sum_xw_R(x),\quad W_{2,R}=\sum_xw_R(x)^2,\quad
 C_R=\sum_{x,y}w_R(x)w_R(y)G_{\beta_c}^{\rm f}(x,y).
 \tag{FCM2}
\]
At this same fixed R, write
\[
 F_R(x)=\sum_y w_R(y)G_{\beta_c}^{\rm f}(x,y),
 \qquad L_R=F_R(0),\qquad M_U=\sum_{x\in U}w_R(x).
 \tag{FCM3}
\]
The notation L_R denotes a critical Gaussian potential; it is not the completed port cost L_S in DPB133 and is not the normalizer lambda_R=C_R/W_R.

An admissible CFR forest selects distinct centres in S, at most two retained cut edges per selected centre, with exterior endpoints in different original D components. All D couplings remain unchanged; S internal edges and unselected cut edges are removed; selected cut couplings may be weakened. The component multigraph of these two-edge bridges is a forest. Let H_F denote this one comparison graph, and set
\[
 \Gamma_F=E_{H_F}X_{w1_D}^2-E_DX_{w1_D}^2,\qquad
 \Gamma_S=\max_F\Gamma_F .
 \tag{FCM4}
\]
The maximum can be taken over the finite family of full-transmission forest choices, including the empty choice. This is the CFR score, not a sum over incompatible choices.

For clarity, the elementary comparison facts used here can be seen directly. Integrating a centre yields a factor 1+t_e sigma_a sigma_b, where t_e is the product of its two nonnegative tanh couplings. Leaf-component spin flip integrates each remaining leaf factor to one. Consequently the full normalizer is one and every original D-component marginal is unchanged. Distinct forest trees are independent. The unique component-path expansion gives nonnegative cross-component covariances; finite GKS weakening bounds all comparison two-point functions by their full-lattice counterparts at beta. These are exactly the relevant CFR facts. The same fixed-hole finite-path stabilization and absolutely summable Gaussian source expansion pass them from free boxes. In particular
\[
 G_{H_F}(x,y)=G_D(x,y)\quad
 \text{if x,y belong to one original D component},
 \qquad 0\le G_{H_F}(x,y)\le G_\beta^{\rm f}(x,y)
 \le G_{\beta_c}^{\rm f}(x,y).
 \tag{FCM5}
\]
At marks from different original D components, G_D(x,y)=0 by the product free prescription.

Let T_S be the ordered touch term at the same subcritical beta:
\[
 T_S=\sum_{\{(x,y):x\in S\ {\rm or}\ y\in S\}}
               w_R(x)w_R(y)G_\beta^{\rm f}(x,y).
 \tag{FCM6}
\]
For the actual total deletion loss Delta_S and true exterior response d_S, the already paid decomposition is Delta_S=T_S+d_S. Thus the dimensionless lower certificate
\[
 J_S=\frac{T_S+\Gamma_S}{C_R}
 \quad\hbox{satisfies}\quad
 0\le J_S\le\frac{\Delta_S}{C_R}\le1.
 \tag{FCM7}
\]
It is J_S, not Delta_S/C_R, whose upper ceiling is proved next.

## 2. Gaussian potential input and exact cavity-mass ceiling

The earlier adopted BG2 and BG4 give, at exactly the critical source in FCM2,
\[
 0\le F_R(x)\le L_R,\qquad C_R\ge W_{2,R}L_R.
 \tag{FCM8}
\]
Their short proofs are retained to make the normalization transparent. The lattice Gaussian has nonnegative Fourier transform, and the translation-invariant spin covariance is positive definite. Their convolution is positive definite, hence its absolute value is at most its value at zero. For the lower comparison, symmetry of the covariance gives
\[
 F_R(x)=w_R(x)\sum_z w_R(z)G_{\beta_c}^{\rm f}(0,z)
                         \cosh(x\cdot z/R^2)
        \ge w_R(x)L_R .
\]
Multiplication by w_R(x) and summation gives the second inequality in FCM8. These statements concern the critical comparison potential; no critical susceptibility sum or two-point power law is required. All sums converge since w_R is summable and spin correlations are bounded by one. The positive-definite convolution fact can equivalently be obtained by integrating the nonnegative lattice-Gaussian Fourier transform against the finite covariance spectral measure.

For any forest F, unchanged component marginals and zero intercomponent correlation under D give the exact ordered expansion
\[
 \Gamma_F=
 \sum_{\substack{x,y\in D\\
     x,y\ {\rm in\ different\ original\ }D{\rm\ components}}}
    w_R(x)w_R(y)G_{H_F}(x,y).
 \tag{FCM9}
\]
Each nonzero summand has at least one endpoint in A: two marks outside A both belong to D_0. All summands are nonnegative. Counting the two possible positions of an A mark, and allowing an upper overcount of terms with both marks in A, gives
\[
 \begin{split}
 0\le\Gamma_F
 &\le 2\sum_{x\in A}w_R(x)\sum_{y\in D}w_R(y)G_{H_F}(x,y)\\
 &\le 2\sum_{x\in A}w_R(x)F_R(x)
 \le2L_R M_A .
 \end{split}
 \tag{FCM10}
\]
This holds uniformly over every admissible forest and reduced transmission. Taking the finite maximum and using FCM8 proves
\[
 \boxed{\quad 0\le\frac{\Gamma_S}{C_R}
                \le\frac{2M_A}{W_{2,R}}.\quad}
 \tag{FCM11}
\]
A fixed multiplicity of microscopic cavities cannot be replaced in this estimate by the square of an ambient potential. The actual cavity source mass is retained.

The touch term has the independent elementary estimate
\[
 T_S\le2\sum_{x\in S}w_R(x)
                  \sum_y w_R(y)G_\beta^{\rm f}(x,y)
       \le2L_RM_S.
\]
The possible double count of pairs inside S only increases the upper bound. Hence
\[
 \boxed{\quad
 0\le J_S\le\min\left\{1,\frac{2M_B}{W_{2,R}}\right\}.
 \quad}
 \tag{FCM12}
\]
This is uniform in the fixed subcritical temperature: the external normalization and potential in FCM8 remain critical throughout.

The cube of radius floor(R) contains at least R^3 vertices for R>=1; its Gaussian-square weights are at least e^{-3}. Therefore W_{2,R}>=e^{-3}R^3. In particular M_B=o(R^3), along any specified real-scale family of finite sets and subcritical temperatures, implies J_S->0. Likewise M_A=o(R^3) implies Gamma_S/C_R->0. These are deterministic conditional statements, not probability estimates for original currents.

## 3. An elementary cardinality ceiling

Apply the lattice edge isoperimetry directly to the filled deletion B:
\[
 |B|\le |S|^{3/2},\qquad
 |A|=|B|-|S|\le |S|^{3/2}-|S|.
 \tag{FCM13}
\]
The empty case is literal. An edge leaving B ends in D_0. Its endpoint inside B must belong to S, since A has no edge to D_0. Consequently
\(|\partial_E B|\le6|S|\).
This direct filled-set estimate improves the weaker separate bounds
\(|A|\le|S|^{3/2}\) and \(|B|\le|S|+|S|^{3/2}\).

For completeness the needed lattice edge isoperimetry has the following elementary proof. Let P_1,P_2,P_3 be the three coordinate-plane projections of the finite set B. Every nonempty fibre parallel to coordinate i has at least two boundary edges in that direction, so
\[
 |\partial_E B|\ge2(|P_1|+|P_2|+|P_3|)
             \ge6(|P_1||P_2||P_3|)^{1/3}.
\]
The discrete Loomis--Whitney inequality
\[
 |B|^2\le |P_1||P_2||P_3|
\]
follows directly as follows. If p(x,y),q(x,z),r(y,z) are the three projection indicators, then
\[
 |B|\le\sum_{x,y,z}p(x,y)q(x,z)r(y,z).
\]
Cauchy--Schwarz in x bounds the inner sum by
\(\sqrt{U(y)V(z)}\), where
\(U(y)=\sum_xp(x,y)^2\) and \(V(z)=\sum_xq(x,z)^2\).
Cauchy--Schwarz in (y,z) then bounds the whole sum by
\[
 \left(\sum_{y,z}r(y,z)^2\right)^{1/2}
 \left(\sum_{y,z}U(y)V(z)\right)^{1/2}
 =\sqrt{|P_1||P_2||P_3|}.
\]
The projection labels may be permuted without changing this product. Combining these inequalities gives
\(6|B|^{2/3}\le|\partial_E B|\le6|S|\), proving FCM13. No geometric or graph enumeration is involved.

Since 0<w_R<=1, FCM12--13 imply
\[
 \boxed{\quad
 J_S\le\min\left\{1,\frac{2|S|^{3/2}}{W_{2,R}}\right\}.
 \quad}
 \tag{FCM14}
\]
This also covers empty S. Thus |S|=o(R^2) suffices to force the entire touch-plus-forest certificate to zero. The mass bound FCM12 is more precise when sets are distant from the source. No assertion that the original current component satisfies this size condition is made.

For any probability Q supported on finite nonempty S and any t>0, the deterministic implication yields
\[
 Q(J_S\ge t)\le
 Q\!\left(|S|\ge(tW_{2,R}/2)^{2/3}\right).
 \tag{FCM15}
\]
If the indicated moment is finite, it also yields
\[
 E_QJ_S\le
 \min\{1,2E_Q|S|^{3/2}/W_{2,R}\}.
 \tag{FCM16}
\]
These inequalities apply conditionally to the unchanged original current law whenever used at its actual fixed parameters. By themselves they do not supply that law's size tail or moment. The separately reviewed [original-Q companion](component-forest-original-current-moment-ceiling.md) derives such upper bounds from the already paid PH19 two-visit interface and this pointwise theorem. Under an unnormalized measure nu=D_chi Q, every expectation or probability bound retains the multiplier D_chi. There is no replacement of nu by Q.

## 4. Zero certificate need not mean zero true response

A finite nearest-neighbour square gives a direct check of the logical distinction. Delete one corner p and let its two neighbours be a,b; the other three corners form the connected path D from a to b. Put source one at a,b and zero at the other two corners. Every admissible CFR forest is empty, since there is only one original D component, so Gamma_S=0. Also T_S=0 since the source on S is zero.

Write g=G_D(a,b), the product of the two tanh couplings along the remaining path, and let t>0 be the product of the two restored centre transmissions. For strictly positive finite couplings, 0<g,t<1. The exact centre factor 1+t sigma_a sigma_b gives
\[
 G_H(a,b)=\frac{g+t}{1+tg},\qquad
 d_{H,S}=\frac{2t(1-g^2)}{1+tg}>0 .
 \tag{FCM17}
\]
The two diagonal source terms cancel in the variance difference. This two-factor spin identity shows that a vanishing forest certificate can coexist with a strictly positive true exterior response. It is a finite symbolic example, not a statement about a random hole or a failure of the original critical model.

The same structural distinction persists for a connected infinite complement: the forest score is zero, while restoration inside that component is outside its formula. DPB133's complete port numerator does retain such terms and is not bounded above by FCM11 or FCM14.

## 5. Research consequence, sources and scope

The new conclusion is a ceiling on one sufficient comparison certificate. To get an order-one forest exterior gain at the original normalization, FCM11 requires finite cavities carrying order-R^3 Gaussian mass. To get an order-one combined touch-plus-forest certificate, FCM12 requires the same order of mass in the filled deletion. A proof producing many isolated microscopic holes must still meet this aggregate amplitude requirement. FCM15 makes the corresponding necessary size event explicit, without asserting its probability.

The deterministic SLW138 logarithmic-window budget alone contains no such mass information. It does not pay these requirements. Conversely, failure of this particular certificate does not obstruct a full original-current boundary-potential or within-component response argument.

Immediate source: the complete frozen CFR137 manuscript at commit e3abac38093a4e1eada05f7ffa444fbabd646e40, path input/forest137-finite-formation-20261013.md, blob 2086dec043ae618bcf38114773219b76365af880. Root actually reread the entire frozen body during this continuation. Its original independent review and actual author acceptance are published at commit5290db959478b408f7aa42750f4d04675517a2fc. That source review is not a vote on this new manuscript.

Gaussian source: work/bulk-gaussian-reveal-calibration.md at commit 1049c7d0f4e9177eb7998c5dcdaa3dac9216c6e3, blob eb575b39fb8f9db4639bf9d0ea74ca6b9e3471cb, BG1--4. Root freshly read complete lines1--96, including the source distinction and Gaussian potential proof. This is a bounded new source reading, not a fresh whole 484-LF BG audit or an audit of its ancestors. The classical projection inequality above is proved explicitly; no unreceived external theorem is needed.

No new original-Q geometry, boundary-potential lower tail, compatible magnetic amplitude schedule, positive Binder floor, pure-power normalization, unique all-real-mesh field limit, or OS/Mobius hierarchy is proved. The original target remains OPEN; the previously paid conditional field-law-to-Schwartz-moment transfer is unchanged. Other units are read-only and retain equal standing. No mathematical program, numerical probe, simulation, graph/current enumeration, CAS or formal checker was used.
