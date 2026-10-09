# Complete even posterior and the geometric deficit certificate

Unit: Ising 3.3.6. Batch 17. Sole author: b17_even / Lacia. Date: 2026-10-09 UTC. Status: completed author manuscript, frozen for a separate complete nonparticipant review. The original non-Gaussian conformal scaling-limit problem remains open.

## 1. Result and physical meaning

The even source sector can be paid at arbitrary local observation strength in the geometrically separated regime of B16 HO. Its cost is smaller than the leading odd source allocation by a factor equal to the maximum off-diagonal spin correlation. Consequently a complete hard or soft local record has a positive physical deficit certificate asymptotic to its one-site source allocation. All its nonlinear terms and its actual posterior denominator are included.

The new estimate is
\[
 V_{m}(Y):=\operatorname{Var}E(X^2/C\mid Y)
 \le K_e(\rho,L)\,a A_e,
 \qquad
 A_e=\sum_i\varepsilon_i s_i^2,
 \qquad a=\max_{i\ne j}G(i,j).
 \tag{EE1}
\]
The source and channel notation is fixed in Section 2. The complete observed deficit satisfies
\[
 0\le\delta_Y:=E[E(XX'/C\mid Y)^2]-V_{m}(Y)\le\delta,
 \qquad
 \frac{\delta_Y}{A_e}=1+O(a)\quad(A_e>0).
 \tag{EE2}
\]
The middle comparison is an actual local-channel/FKG statement, proved separately in Section 6. It does not follow merely by contracting the odd and even projections separately.

The geometric row hypothesis can be taken as \(0<\rho<1\), with the same positive-density trace condition as HO. B16 HO used \(\rho<1/\sqrt3\) to prove its stronger approximation of the posterior function in squared \(L^2\) error. The energy comparison here needs only the density's second moment and the linear score's fourth moment, so the stronger row restriction is unnecessary for EE1–EE2. HO's sharper posterior-function error is retained on its original domain and is not extended here.

In the concrete class \(\rho=1/4\), \(L=1/8\), every permitted strength, including complete hard observations, satisfies
\[
 \boxed{\quad \delta\ge\delta_Y\ge\tfrac34 A_e.\quad}
 \tag{EE3}
\]
On the actual critical grid already constructed in HO, this gives a complete hard-record certificate with \(N_R\asymp R\) sites and \(\delta_{Y_R}=A_{e,R}[1+O(R^{-2/3})]\). Its absolute allocation still tends to zero; this result does not create a fixed Binder floor.

The order \(a A_e\) in EE1 is sharp for the stated general finite-graph class. An exact star-leaf family with fixed admissible geometric constants has \(V_{m}/A_e\ge a/50\). Thus a uniform replacement by \(O(a^2A_e)\) would be false. This sharpness example is not a counterexample in the fixed critical cubic model.

## 2. Original experiment and explicit constant

Let the original spin law be finite free zero-field pair Ising with finite nonnegative couplings. Choose a nonnegative source \(w\), not identically zero, and two independent original replicas \(\sigma,\tau\). Define
\[
 X=\sum_xw_x\sigma_x,\quad X'=\sum_xw_x\tau_x,
 \quad C=EX^2>0,
 \quad H=XX'/C,
 \quad Q=X^2/C-1,
\]
\[
 F_i=E(X\sigma_i),\quad u_i=F_i/\sqrt C,
 \quad s_i=u_i^2,
 \quad q_i=\sigma_i\tau_i,
 \quad \delta=\frac{3C^2-EX^4}{2C^2}.
 \tag{EE4}
\]
The variance \(C\) is the original variance at every stage. The source can meet an observation site; all such diagonal contractions remain inside \(F_i\).

At each distinct physical site \(i\in I\), the complete local record has kernel
\[
 K_i(dy\mid q_i)=(1+q_iT_i(y))\mu_i(dy),
 \qquad |T_i|\le1,
 \qquad \varepsilon_i=\int T_i^2\,d\mu_i.
 \tag{EE5}
\]
The law of \(T_i\) under the balanced reference \(\mu_i\) is symmetric. The local noises are conditionally independent given the complete original spins, and the stated kernel depends only on the one physical bit \(q_i\) before any source insertion. Every repeated record at a site must first be combined into its actual complete same-site binary-input experiment. Hard observation is allowed with \(\varepsilon_i=1\). The direct allocation Gaussian channel and the physical paired quotient treated by HO are included at every strength. Independent schedule metadata may be conditioned on first. A spin-adaptive cross-site policy or an actual source-current history is not presumed to have this product kernel.

Put
\[
 A_{ii}=0,\qquad A_{ij}=G(i,j)=E(\sigma_i\sigma_j)\ (i\ne j),
 \qquad
 \max_i\sum_{j\ne i}A_{ij}\le\rho<1,
 \qquad \operatorname{Tr}A^2\le L,
\]
\[
 0<\rho,
 \qquad 0\le L<2(1-\rho^2)\log2,
 \qquad a=\max_{i\ne j}A_{ij}.
 \tag{EE6}
\]
For at most one observed site set \(a=0\). Empty observations have zero information and allocation. The actual spin covariance is \(I+A\); the actual overlap covariance is \(I+A\circ A\). The zero-diagonal matrix \(A\) is an entrywise nonnegative symmetric matching matrix, and need not be positive semidefinite.

The constants used below are
\[
 d_0=2-\exp\!\left(\frac{L}{2(1-\rho^2)}\right)>0,
 \qquad h=1-\rho^4,
 \qquad j=\rho^2L,
 \qquad Z_*=\exp\!\left(\frac{j}{2h}\right),
\]
\[
 Q_o=(1+j/h)^3+
       \frac{6j}{h^2}(1+j/h)+
       \frac{4j(1+\rho^4)}{h^3},
 \qquad
 C_o=\frac{Z_*Q_o-1}{\rho^2},
 \qquad C_v=\frac{Z_*-1}{\rho^2},
\]
\[
 \boxed{\quad
 K_e=\frac{\rho Z_*}{d_0h^3}
       \{2+5j+j^2+(6+j)\rho^4\},
 \qquad
 C_J=\frac{\sqrt{3C_v}+2\sqrt{C_o}}{d_0}.
 \quad}
 \tag{EE7}
\]
All are finite and independent of source support, graph size, observation count and channel strength. The parameter \(\rho\) may be any fixed positive upper bound, including when the actual matrix is zero. This avoids artificial divisions by a vanishing actual row norm.

**Theorem 1.** In EE4–EE6, let \(g_Y=E(H\mid Y)\), \(h_Y=E(Q\mid Y)\), \(\mathcal J=Eg_Y^2\) and \(V_{m}=Eh_Y^2\). Then
\[
 d_0\le D:=\frac{dP_Y}{d\mu_{\rm ref}}\le2-d_0,
 \qquad \mu_{\rm ref}=\bigotimes_i\mu_i,
 \qquad \|D-1\|_{L^2(\mu_{\rm ref})}^2\le C_v a^2,
 \tag{EE8}
\]
\[
 \boxed{\quad V_{m}\le K_e a A_e,\qquad
 \frac{A_e}{1+a\rho}\le\mathcal J,\qquad
 |\mathcal J-A_e|\le
       \left(C_Ja+\frac{C_o}{d_0}a^2\right)A_e.\quad}
 \tag{EE9}
\]
In addition to EE2, the certificate has the explicit bounds
\[
 \delta_Y\ge
 \left(\frac1{1+a\rho}-K_ea\right)A_e,
 \qquad
 \left|\frac{\delta_Y}{A_e}-1\right|
 \le(C_J+K_e)a+\frac{C_o}{d_0}a^2
 \quad(A_e>0).
 \tag{EE10}
\]
If \(A_e=0\), then \(g_Y=h_Y=0\) and \(\delta_Y=0\). If \(a=0\), then \(g_Y=\sum_i s_iT_i\), \(h_Y=0\) and \(\delta_Y=A_e\) exactly.

The theorem extends to the prescribed infinite critical free state, every fixed nonnegative nonzero summable source, and countably many grouped physical-site records whose finite restrictions satisfy common EE6 constants. Section 8 proves the limit order and the actual complete density. No infinite density or conditional spin factorization is postulated in advance.

## 3. Centered source coefficient and the true density

For a finite subset \(B\subset I\), write
\[
 m_B=E\sigma_B,\qquad U_B=E(X\sigma_B)/\sqrt C,
 \qquad
 \beta_B=\frac{m_B}{C}\operatorname{Cov}(X^2,\sigma_B),
 \qquad T_B=\prod_{i\in B}T_i.
\]
Original replica independence and spin flip give the exact polynomials
\[
 D=\sum_{|B|\ {\rm even}}m_B^2T_B,
 \qquad N=Dg_Y=\sum_{|B|\ {\rm odd}}U_B^2T_B,
 \qquad P=Dh_Y=\sum_{\substack{|B|\ {\rm even}\\B\ne\varnothing}}\beta_BT_B.
 \tag{EE11}
\]
The constant coefficient of the centered numerator \(P\) is zero. Every product \(T_B\) is orthogonal to the other subset products under the reference, and its squared norm is \(\varepsilon_B:=\prod_{i\in B}\varepsilon_i\).

Let \(h_B\) be the sum of the matching weights \(\prod_{\{i,j\}}A_{ij}\) over perfect matchings of the even set \(B\), with \(h_\varnothing=1\). The retained first-root recursion DL7 and centered two-source inequality DL8 give
\[
 0\le m_B\le h_B,
 \qquad
 0\le\frac{\operatorname{Cov}(X^2,\sigma_B)}{C}
 \le2\sum_{i<k,\ i,k\in B}u_i u_k h_{B\setminus\{i,k\}}.
 \tag{EE12}
\]
For clarity, the centering is paid before smearing. Applying the first-root recursion with two source labels \(x,y\) and the even list \(B\), its mutual \(x,y\) pairing is the exact term \(G_{xy}G_B\). Subtracting that term gives
\[
 G_{xyB}-G_{xy}G_B
 \le\sum_{i\in B}G_{xi}G_{y,B\setminus i}
 \le\sum_{i\ne k\in B}G_{xi}G_{yk}G_{B\setminus\{i,k\}}.
\]
Sum \(w_xw_y\), divide by \(C\), and iterate the root recursion on the remaining even list. This proves the upper side of EE12; GKS proves its lower side. Repeated source labels are included in the original root recursion and in \(F_i\). This argument never subtracts two unrelated Wick upper bounds. DL and PS own this retained centered comparison; the new step starts with the use of its off-diagonal geometry below.

The row matching recursion gives
\[
 h_B\le\rho^{|B|/2},\qquad
 h_B\le a\rho^{|B|/2-1}\quad(B\ne\varnothing).
 \tag{EE13}
\]
For the first bound remove one matched pair and sum the first endpoint's row; for the second start the same induction from a final pair whose weight is at most \(a\).

The positive cycle majorant from HO is
\[
 Z(z)=\exp\!\left\{\sum_{k\ge1}
       \frac{z^{2k}\operatorname{Tr}A^{2k}}{2k}\right\}
       =\det(I-z^2A^2)^{-1/2},
 \qquad 0\le z<1/\rho,
\]
\[
 \sum_{|B|\ {\rm even}}z^{|B|}h_B^2\preceq Z(z),
 \qquad
 Z(z)\le\exp\!\left(\frac{z^2L}{2(1-z^2\rho^2)}\right).
 \tag{EE14}
\]
Here \(\preceq\) means coefficientwise domination by nonnegative power series. Two colored perfect matchings give double edges and simple even cycles. A double edge has the coefficient in \(\operatorname{Tr}A^2/2\); a longer unoriented even cycle has its two alternating colorings, the coefficient in \(\operatorname{Tr}A^{2k}/(2k)\). Exponentiating permits their disjoint collections and adds only nonnegative terms from overlaps and repeated walks. The eigenvalues of \(A\) lie in \([-\rho,\rho]\); applying \(-\log(1-t)\le t/(1-t)\) to their squares proves the last inequality. This is a combinatorial and spectral calculation, without a Gaussian covariance assigned to \(A\).

In particular
\[
 |D-1|\le Z(1)-1\le1-d_0,
 \qquad
 \|D-1\|_2^2
 =\sum_{B\ne\varnothing,\ |B|\ {\rm even}}\varepsilon_Bm_B^4
 \le\frac{a^2}{\rho^2}[Z(\rho)-1]\le C_v a^2.
 \tag{EE15}
\]
These steps of the HO proof require only \(\rho<1\). The true output density has now been bounded before dividing either source numerator by it.

## 4. Marked open path and the full even sum

For even \(n=|B|\ge2\), Cauchy–Schwarz over exactly \(\binom n2\) source pairs in EE12 gives
\[
 \beta_B^2
 \le4\binom n2
       \sum_{i<k\in B}s_i s_k
              h_B^2h_{B\setminus\{i,k\}}^2.
\]
The two factors in EE13 reserve one final observation edge:
\[
 h_Bh_{B\setminus\{i,k\}}
 \le a\rho^{n-2}.
\]
Consequently
\[
 \boxed{\quad
 \beta_B^2\le
 4\binom n2 a\rho^{n-2}
       \sum_{i<k\in B}s_i s_k
                h_Bh_{B\setminus\{i,k\}}.
 \quad}
 \tag{EE16}
\]
The remaining two matching sums retain both source attachments. Replacing them by an unweighted count or independently summing both source masses would lose the desired \(A_e\).

Define the finite marked polynomial and the deterministic source vector
\[
 W(z)=\sum_{\substack{B\subset I\\|B|\ {\rm even},\ |B|\ge2}}
    z^{|B|}\varepsilon_B
    \sum_{i<k\in B}s_i s_k h_Bh_{B\setminus\{i,k\}},
 \qquad v_i=\varepsilon_i s_i.
\]
The required positive comparison is
\[
 \boxed{\quad
 W(z)\preceq
 \frac{z^2}{2}Z(z)
 v^{\mathsf T}A(I-z^2A^2)^{-1}v
 \preceq
 \frac{A_e\rho z^2}{2(1-z^2\rho^2)}Z(z).
 \quad}
 \tag{EE17}
\]

To prove the first bound, superpose a perfect matching on \(B\) and a perfect matching on \(B\setminus\{i,k\}\). Exactly the two marked vertices have degree one. They belong to one alternating open path, with an odd number \(2r+1\) of edges and \(2r+2\) vertices. Its first and last edges have the color of the full matching, which fixes the path's alternating coloring uniquely. Every other component is an even cycle with the same multiplicity as in EE14. Reverse orientation counts each marked path twice, producing the factor \(1/2\).

On this actual configuration, retain the two endpoint weights \(\varepsilon_i s_i\) and \(\varepsilon_k s_k\), and bound each other reliability by one. The sum over oriented simple paths is bounded by \(v^{\mathsf T}A^{2r+1}v\). The matrix-power sum additionally permits repeated vertices, equal endpoints and intersections with the cycles; all added weights are nonnegative. Multiplying by the cycle series adds all disjoint cycle collections and further nonnegative terms. Summing \(z^{2r+2}\) proves the first bound. No probability of a repeated-edge path is used.

For the second bound, every scalar \(v^{\mathsf T}A^{2r+1}v\) is nonnegative entrywise, and the operator norm gives
\[
 v^{\mathsf T}A^{2r+1}v
 \le\rho^{2r+1}\|v\|_2^2
 \le\rho^{2r+1}A_e.
\]
The last inequality is \(\varepsilon_i^2\le\varepsilon_i\). The comparison holds coefficientwise, despite possible negative eigenvalues of \(A\).

With \(\Theta=z\,d/dz\), orthogonality, EE16 and EE17 give
\[
 \|P\|_2^2
 \le\frac{2a}{\rho^2}
       [\Theta(\Theta-1)W(z)]_{z=\rho}
 \le\frac{aA_e}{\rho}
       \left[\Theta(\Theta-1)
          \frac{z^2Z(z)}{1-\rho^2z^2}\right]_{z=\rho}.
 \tag{EE18}
\]
The operator \(\Theta(\Theta-1)\) multiplies the coefficient of degree \(n\) by \(n(n-1)\). Every series here starts at degree two and has nonnegative coefficients, so this operation preserves the comparison. Evaluation at \(z=\rho\) lies strictly inside the domain \(z\rho<1\).

For an explicit bound write \(B(z)=\log Z(z)\), \(x=\rho^2z^2\) and \(t=z^2L\). The spectral series gives
\[
 \Theta B\le\frac{t}{1-x},\qquad
 \Theta^2B\le\frac{2t}{(1-x)^2}.
\]
For \(F(z)=z^2Z(z)/(1-x)\), let \(b=2/(1-x)+\Theta B\). Direct differentiation yields
\[
 \Theta(\Theta-1)F
 =F\left\{b^2-b+\frac{4x}{(1-x)^2}+\Theta^2B\right\}.
\]
Here \(b\ge2\), so \(b^2-b\) is increasing in \(b\). At \(z=\rho\), \(x=\rho^4\), \(t=j\), \(1-x=h\), and the last two displays give
\[
 [\Theta(\Theta-1)F]_{z=\rho}
 \le\frac{\rho^2 Z_*}{h^3}
       \{2+5j+j^2+(6+j)\rho^4\}.
 \tag{EE19}
\]
Indeed the bracket numerator before simplification is \((2+j)^2-(2+j)h+4\rho^4+2j\). Divide EE18 by the actual density floor \(d_0\) to obtain
\[
 V_{m}=\int\frac{P^2}{D}\,d\mu_{\rm ref}
 \le d_0^{-1}\|P\|_2^2\le K_e a A_e.
 \tag{EE20}
\]
This proves the complete even estimate at the original channel strength, including hard outputs. No degradation to a smaller strength has occurred.

## 5. Complete odd energy under the enlarged row domain

This section extends only the energy asymptotic needed in EE2 to \(\rho<1\). It uses the HO source expansion and its positive sum, with an elementary replacement for the stronger density fourth-moment step.

Condition on the actual channel amplitudes \(r_i=|T_i|\). Reference symmetry makes the signs \(\zeta_i\) independent and fair, with an extra ancillary fair sign when \(r_i=0\). Given \(q_i,r_i\), the sign kernel is \((1+q_ir_i\zeta_i)/2\). Its sum over both signs is one, so the amplitudes are independent across sites and independent of both original spin fields. Conditional on these amplitudes, the true sign density is exactly \(D_r\) obtained by substituting \(T_i=r_i\zeta_i\) in EE11. Set
\[
 A_r=\sum_i r_i^2s_i^2,
 \qquad \ell_r=\sum_i s_i r_i\zeta_i,
 \qquad R_r=N_r-\ell_r.
\]
The retained one-source root inequality gives, for odd \(n=|B|\),
\[
 U_B^4\le n^3\rho^{n-1}
       \sum_{i\in B}s_i^2h_{B\setminus i}^2,
\]
and for \(n\ge3\) it gives the sharper factor \(n^3a^2\rho^{n-3}\). These follow from \((\sum_i b_i)^4\le n^3\sum_i b_i^4\) applied to \(U_B\le\sum_i u_ih_{B\setminus i}\), followed by EE13. Summing the marked root while using \(\prod_{k\in B}r_k^2\le r_i^2\), the positive cycle series gives
\[
 \|R_r\|_2^2
 \le\frac{a^2 A_r}{\rho^3}
       [\Theta^3(zZ(z)-z)]_{z=\rho}
 \le C_o a^2 A_r,
 \qquad
 \|D_r-1\|_2^2\le C_v a^2.
 \tag{EE21}
\]
This is HO19–HO23 with its same coefficient counting. For completeness, \(\Theta^3B\le4t(1+x)/(1-x)^3\) and
\[
 \Theta^3(zZ)=zZ\{(1+\Theta B)^3+
          3(1+\Theta B)\Theta^2B+\Theta^3B\}.
\]
Evaluation at \(\rho\) yields \(Q_o\) in EE7; the subtracted degree-one derivative is exactly \(\rho\). All these evaluations require only \(\rho<1\).

A linear fair-sign sum has
\[
 \|\ell_r\|_2^2=A_r,\qquad
 \|\ell_r\|_4^2\le\sqrt3\,A_r.
\]
The fourth-moment statement follows by expanding the sum: the fourth moment equals \(3A_r^2-2\sum_i(s_ir_i)^4\). Now
\[
 \left|\int\frac{\ell_r^2}{D_r}-A_r\right|
 \le\frac1{d_0}\|D_r-1\|_2\|\ell_r\|_4^2
 \le\frac{\sqrt{3C_v}}{d_0}\,a A_r,
\]
\[
 2\left|\int\frac{\ell_rR_r}{D_r}\right|
 \le\frac{2\sqrt{C_o}}{d_0}\,a A_r,
 \qquad
 \int\frac{R_r^2}{D_r}\le\frac{C_o}{d_0}a^2A_r.
 \tag{EE22}
\]
All integrals in this display use the conditional uniform-sign reference. Together they estimate the actual conditional energy \(\int N_r^2/D_r\). Averaging the independent amplitudes gives \(EA_r=A_e\), and proves the absolute odd-energy comparison in EE9. A rare hard erasure has been treated with its actual amplitude; no variance-only Rademacher fourth moment is assigned to the unconditioned \(T_i\).

The actual score \(\ell=\sum_i s_iT_i\) also satisfies
\[
 E(H\ell)=A_e,
 \qquad
 E\ell^2=A_e+\sum_{i\ne k}\varepsilon_i\varepsilon_k s_i s_k A_{ik}^2
 \le(1+a\rho)A_e.
 \tag{EE23}
\]
The last bound uses the row norm of \(A\circ A\), at most \(a\rho\), on the vector \((\sqrt{\varepsilon_i}s_i)_i\), with the remaining diagonal contractions \(\sqrt{\varepsilon_i}\le1\). Projection onto this actual score gives \(\mathcal J\ge A_e/(1+a\rho)\). This proves every odd-energy statement used in EE9–EE10 without the density fourth moment or an operator norm below one for the actual spin covariance.

## 6. Original local-channel deficit certificate

The retained allocation source of the query bridge has increasing and decreasing functions
\[
 f(q)=\frac{2}{C}E(((X+X')/2)^2\mid q),
 \qquad
 g(q)=\frac{2}{C}E(((X-X')/2)^2\mid q),
\]
\[
 Ef=Eg=1,\qquad
 1-E(fg)=\delta,
 \qquad f\ \text{increasing},\quad g\ \text{decreasing}.
 \tag{EE24}
\]
The allocation has the lattice condition. These finite statements and their actual critical continuation are the proved query-bridge input. In a finite graph they arise from the independent two color spin systems at doubled physical coupling on their allocated domains; this is the same original two-replica construction, not a change of the model in EE4.

For a fixed output vector with \(|T_i|<1\), the posterior allocation is the original allocation multiplied by
\[
 \prod_i(1+q_iT_i)
 =\prod_i\sqrt{1-T_i^2}
       \exp\!\left(\sum_i\operatorname{arctanh}(T_i)q_i\right).
\]
An arbitrary signed external field preserves the lattice condition. An output with \(T_i=\pm1\) imposes that coordinate pin and leaves the same property on the remaining subcube. Thus every actual positive-probability posterior is FKG, including hard observations and negative outputs. Opposite monotonicity gives \(\operatorname{Cov}(f,g\mid Y)\le0\).

Write \(f_Y=E(f\mid Y)\), \(g_Y^{\rm src}=E(g\mid Y)\). Replica interchange leaves the q-only kernel invariant and makes the two source-square conditional expectations equal. Hence
\[
 f_Y=1+h_Y+g_Y,
 \qquad g_Y^{\rm src}=1+h_Y-g_Y,
 \qquad
 1-E(f_Yg_Y^{\rm src})=\mathcal J-V_{m}=\delta_Y.
 \tag{EE25}
\]
Total covariance now gives
\[
 \delta-\delta_Y=-E\operatorname{Cov}(f,g\mid Y)\ge0.
 \tag{EE26}
\]
This separately pays the upper-certificate interface. The signs of the two projection contractions alone would not pay it.

For nonnegativity, reveal the independent local records one at a time. Given an earlier record history, its allocation posterior is again a signed-field tilt with any already hard-pinned coordinates. For the next observed bit, write its current mean as \(b=Eq_i\), and let \(F=Ef\), \(F_q=E(fq_i)\). Conditional on the next sufficient statistic \(t\),
\[
 E(f\mid t)=\frac{F+tF_q}{1+bt}.
\]
Its derivative is \(\operatorname{Cov}(f,q_i)/(1+bt)^2\ge0\); the corresponding derivative for \(g\) is nonpositive. If the bit was already deterministically pinned, the conditional means are constant instead. Endpoint hard values follow by their actual nonzero-likelihood limits. For any one-dimensional output law, an increasing and a decreasing function have nonpositive covariance, as follows by taking two independent output copies and multiplying their oppositely signed differences. Therefore the conditional covariance between the two new source means is nonpositive. Their product expectation decreases at each revealed local record, starting from one. This proves \(\delta_Y\ge0\), and also monotonicity under addition of these prescribed local records.

Combining EE20, EE22–EE23 and EE25–EE26 proves EE2 and EE10. If \(A_e=0\), the nonnegative numerator bounds give both projections zero. If \(a=0\), every nonempty even correlation on distinct observed sites is zero by EE12–EE13, while all odd source terms of degree at least three vanish by EE21. Thus the stated exact degenerate cases hold.

The proof concerns the full independent local-coordinate experiment. A nonlocal function of several output coordinates need not preserve the conditional allocation lattice condition. No deficit comparison for such a compressed output is inferred here, and no kernel identification with an NS source-current transcript is supplied.

## 7. A uniform three-quarter certificate

Take the fixed upper constants \(\rho=1/4\) and \(L=1/8\). Then \(a\le1/4\), \(h=255/256\), \(j=1/128\), and
\[
 d_0=2-e^{1/15}\ge13/14,
 \qquad Z_*=e^{1/255}\le255/254,
 \qquad h^{-3}\le256/253.
\]
The exponential estimates use \(e^x\le(1-x)^{-1}\); the last inequality uses \((1-1/256)^3\ge1-3/256\). The polynomial numerator in EE7 is
\[
 2+5j+j^2+(6+j)\rho^4
 =67587/32768<25/12.
\]
Consequently
\[
 K_e\le\frac14\frac{255}{254}\frac{14}{13}
                \frac{256}{253}\frac{25}{12}<\frac35.
 \tag{EE27}
\]
The final strict comparison is a rational inequality; multiplying its denominators gives \(114240000<120298464\). No floating approximation is used. EE10 therefore yields
\[
 \delta_Y\ge\left(\frac{16}{17}-\frac3{20}\right)A_e
 =\frac{269}{340}A_e>\frac34 A_e.
\]
This proves EE3 with spare numerical margin, at arbitrary permitted local strength and count.

## 8. Infinite free state and complete record

First fix a finite source support and finitely many observed physical sites. In a free-box approximation to the prescribed critical free state, every coefficient in EE11 is an ordinary local original-spin moment, and it converges. Entrywise GKS bounds the finite-box off-diagonal entries by their limiting entries, so common EE6 constants hold. The density floor \(d_0\) controls the finite Bayes formulas uniformly. The centered numerator, odd numerator and actual posterior integrals therefore converge, retaining the limiting original variance \(C\).

For the certificate it is also possible to use this local passage directly: in the finite-box formula, \(f_Y\) and \(g_Y^{\rm src}\) are the conditional projections of the bounded physical lifts \((X+X')^2/(2C)\) and \((X-X')^2/(2C)\). Their finite-record products converge by the same denominator bound, while the fourth-moment deficit converges. Thus \(0\le\delta_Y\le\delta\) passes without interchanging a thermodynamic limit with a complete conditional disintegration. The query bridge already supplies the matching actual full-allocation factorization, but a new proof of that stronger ancestor statement is not required here.

Next restore a fixed nonnegative summable source. For a finite truncation \(w^{(K)}\), the spin sums converge uniformly with error at most \(\sum_x|w_x-w_x^{(K)}|\); their squares and normalized two-replica products also converge uniformly because \(C_K\to C>0\). Conditional expectation is an \(L^2\) contraction. At each fixed finite observer the source projections, their energies and the physical fourth deficit converge. The actual channels and source-free matrix stay fixed. This proves the full-source assertions before any large-radius limit.

For a countable set of distinct physical sites, require EE6 on every finite restriction with the same \(\rho,L\), and interpret maxima as suprema. The standard source Gram contraction used in HO gives
\[
 \sum_i s_i\le1+\rho,
 \qquad
 A_e\le(1+\rho)\sup_i s_i<\infty.
 \tag{EE28}
\]
Indeed for a finite restriction, set \(S=\sum_i u_i^2\) and \(Z=\sum_i u_i\sigma_i\). Then \(E[(X/\sqrt C)Z]=S\) and Cauchy–Schwarz gives \(S^2\le u^{\mathsf T}(I+A)u\le(1+\rho)S\). Take increasing finite restrictions. This uses the full spin covariance and supplies no fictitious norm below one for it.

Under the countable product reference, the finite-prefix densities \(D_n\) form a consistent martingale: integrating an unobserved mean-zero coordinate removes exactly the monomials containing it. By EE8 they are bounded between \(d_0\) and \(2-d_0\), so they converge in \(L^2\) and almost surely to a mean-one density \(D_\infty\) with the same bounds. Its finite marginals are exactly the original output marginals. Thus it is the actual complete-record density.

At this fixed source, \(Q\) and \(H\) are bounded. Their finite-record conditional expectations converge in \(L^2(P_Y)\) to their actual complete-record projections. The source allocations increase to \(A_e\); passing EE9–EE10 proves the complete estimates. The finite \(\delta_{Y_n}\) increase by Section 6 and are bounded by the same physical \(\delta\); their limit is the difference of the two limiting energies. Hence the actual complete certificate still satisfies EE2. No sign-indefinite Fatou passage is used.

Complete repeated observations at one physical site remain a single binary-input experiment. Its balanced reference is the average of the two actual output laws; its sufficient statistic is their normalized difference. Finite-group posterior martingale convergence gives the complete bounded statistic and its reliability. Apply the theorem after this grouping, so the matrix counts each physical site once. The independent-across-site kernel remains an assumption on those complete local records, and arbitrary adaptive cross-site experiments remain outside the theorem.

## 9. Actual critical application and its remaining cost

Use the original complete Gaussian source \(w_R(x)=\exp(-|x|_2^2/(2R^2))\) in the prescribed critical free state, for every sufficiently large real \(R\). The fully read HO31–HO38 proof and review construct, for one sufficiently small fixed \(\upsilon>0\),
\[
 M_R=\lfloor(\upsilon R)^{1/3}\rfloor,
 \qquad d_R=\lfloor R/(2M_R)\rfloor,
 \qquad
 I_R=\{d_Rk:|k|_\infty\le M_R\}.
\]
Their established properties are
\[
 N_R=|I_R|\sim8\upsilon R,
 \qquad d_R\asymp R^{2/3},
 \qquad \max_i\sum_{k\ne i}G(i,k)\le1/4,
\]
\[
 \operatorname{Tr}A_R^2\le1/8,
 \qquad a_R^{\rm obs}=O(R^{-2/3}).
 \tag{EE29}
\]
This is the same deterministic within-window grid and its same infrared input, not a new geometry construction. Denote \(s_{*,R}=\sup_x F_R(x)^2/C_R\). HO's retained Gaussian envelope gives
\[
 e^{-3/2}N_Rs_{*,R}^2
 \le A_R^{\rm hard}:=\sum_{i\in I_R}s_i^2
 \le N_Rs_{*,R}^2,
 \qquad s_{*,R}=O(R^{-1}).
\]
The new conclusions for the complete hard record are
\[
 \boxed{\quad
 V_{m,R}\le O(R^{-2/3}) A_R^{\rm hard},
 \qquad
 \delta_{q_{I_R}}=A_R^{\rm hard}[1+O(R^{-2/3})],
 \qquad
 \delta_R\ge\tfrac34 A_R^{\rm hard}.
 \quad}
 \tag{EE30}
\]
Every local strength choice has the same relative statement after replacing the hard allocation by \(\sum_i\varepsilon_i s_i^2\), when it is positive. The full source, its tails and its original normalization are fixed before completing the observation. No subsequence or critical power law has been selected.

The source Gram bound EE28 still limits every uniformly admissible geometry to \(A_e\le(1+\rho)s_{*,R}\). The odd energy estimate of Section 5 also gives \(\mathcal J\le K_0A_e\), with \(K_0=Z_*Q_o/d_0\), by summing the full odd numerator as in HO19–HO23. Consequently all such certificates are \(O(R^{-1})\). With HO32's already proved original magnetic comparison and \(m_R=m_c(W_R/C_R)\to0\), they satisfy the retained relative ceiling
\[
 0\le\frac{\delta_{Y_R}}{\delta_R}
 \le\frac{\mathcal J_R}{\delta_R}=O(m_R^2)\longrightarrow0.
 \tag{EE31}
\]
The same composition works for the extended row range \(\rho<1\), since its count-free \(K_0\) is finite there. This states a limitation of these certificates, without an upper estimate on the physical deficit.

For any ordinary induced free domain \(S\), GKS decreases its covariance entrywise. The complete even estimate and certificate therefore apply to its restricted observer, with its own \(C_S,F_S,s_i^S\) and original free-domain deficit. On a domain retaining \(C_S/C_R\ge\eta\), the same HO39 magnetic comparison gives \(\delta_{Y,S}/\delta_S=O_\eta(m_R^2)\). The previously constructed one-vacuum-current domain retains its existing failure probability \(KR/[(1-\eta)n]\) for \(n\ge8R\). These are fresh ordinary-spin experiments on the realized domain, with no feedback into the current law. They have not been identified with a source-current posterior.

## 10. Sharpness of the even correlation factor

Fix \(\gamma=1/4\). For each integer \(N\ge2\), take the finite star with one center and \(N\) leaves, coupling
\[
 J_N=\operatorname{arctanh}\sqrt{\gamma/N}>0
\]
on every edge, zero field and free boundary. Observe the hard overlaps at all leaves. Put unit source weights on the leaves and zero weight at the center. Conditional on the center spin \(S\), the leaves are \(\sigma_i=S\xi_i\), with independent signs \(\xi_i\) of mean \(t=\sqrt{\gamma/N}\). Thus, with \(a=t^2=\gamma/N\),
\[
 G(i,k)=a\quad(i\ne k),
 \qquad F_i=F=1+(N-1)a,
 \qquad C=NF,
 \qquad s_i=F/N,
 \qquad A_e=F^2/N.
 \tag{EE32}
\]
The uniform geometric constants \(\rho=1/4\), \(L=1/8\) apply, because the row sum is \((N-1)a<1/4\) and \(\operatorname{Tr}A^2=N(N-1)a^2<1/16\).

For an even set \(B\) of \(n\) leaves, \(m_B=t^n\). Expand \(X^2=N+2\sum_{i<k}\sigma_i\sigma_k\), and separate pairs with zero, one or two endpoints in \(B\). This gives the exact centered covariance
\[
 \operatorname{Cov}(X^2,\sigma_B)
 =n t^{n-2}(1-a)\{(n-1)+(2N-n-1)a\}.
 \tag{EE33}
\]
In particular the actual degree-two coefficient of \(P\) is
\[
 \beta_{\{i,k\}}
 =\frac{2a(1-a)[1+(2N-3)a]}{NF}.
 \tag{EE34}
\]
This computation is under the original star law and its actual source normalization. It does not replace the spins by their Wick comparator.

For \(N\ge2\), \(a\le1/8\), \(F\le5/4\) and \(1+(2N-3)a\ge1\); hence \(\beta_{\{i,k\}}\ge a/N\). Under the hard reference the monomials are orthonormal. The actual density satisfies \(D<2\) by EE8. Therefore
\[
 V_{m}=\int P^2/D
 \ge\tfrac12\|P\|_2^2
 \ge\tfrac12\binom N2\frac{a^2}{N^2}
 \ge\frac{a^2}{8}.
\]
Since \(A_e\le25/(16N)\) and \(Na=1/4\),
\[
 \boxed{\quad
 \frac{V_{m}}{A_e}\ge\frac{a}{50},
 \qquad
 \frac{V_{m}}{a^2A_e}\ge\frac1{50a}\longrightarrow\infty.
 \quad}
 \tag{EE35}
\]
The upper theorem supplies the opposite \(O(a)\) bound, so this is a genuine linear-order family under fixed admissible geometry. It excludes a uniformly quadratic maximum-correlation improvement in the general theorem. Its center degree grows with \(N\), and the couplings vary; it makes no sharpness assertion in the fixed nearest-neighbor critical cubic model.

## 11. Attribution, failure and next direction

DL supplies the genuine centered two-source coefficient and its repeated-label proof. PS already supplies the source-pair Cauchy step, marked all-degree summation and an actual complete even-posterior bound for its specified weakened Gaussian channels and full spin-covariance costs. Those results are credited and retained. The new calculation reserves the distinct-site factor \(a\rho^{n-2}\), then sums a marked odd path and disjoint even cycles for an indefinite zero-diagonal matching matrix. It retains \(A_e\) and works at the actual arbitrary local strength. The true-density floor and base odd source sum come from HO, whose exact proof is extended only where the displayed reasoning needs \(\rho<1\).

The current peer 3.3.3 continuation was read completely at the fixed B17 intake ref for routing. It records that the raw-spin Gaussian posterior's fixed small-positive-strength relative lower estimate and its complete-record passage are already paid. That separate result is not a missing theorem claimed here, and no small-time reproof is presented. Its raw-spin target and kernels are not identified with the present q-only even target. No theorem from that routing report is adopted as a mathematical premise.

The B16 HO main and complete review also retain the existing RS and NLC boundaries. This branch did not reread those complete peer originals or replay their examples; it adopts no new RS or NLC theorem. In particular it does not claim the older general reliability budget as new, and its local-kernel proof does not purport to justify arbitrary nonlocal compression. All precise local read identities and the actual routing string are preserved in the [source record](../input/batch17-even-source.json).

The failed stronger candidate \(V_{m}=O(a^2A_e)\) is now excluded by EE35. Other discarded shortcuts were subtraction of unrelated Wick upper bounds, omission of the physical denominator, treating \(A\) as a Gaussian covariance, replacing a rare-erasure fourth moment by a variance square, and obtaining the signed certificate by subtracting two unrelated projection inequalities. Their correct replacements appear explicitly in the proof. No mathematical program, enumeration, simulation, numerical integration or old checker was run; the all-degree comparison, constants and star family are analytic.

The next useful geometric question must exceed this inexpensive regime. EE31 shows that fully paying its even sector cannot produce a macroscopic fraction of the original critical deficit. A promising extension would cancel or localize the global cycle/density cost while retaining a source-weighted marked-path budget, or establish a valid source-current channel with a physical amplitude estimate. No such cancellation, conversion, fixed Binder floor, pure-power field normalization, full real-mesh field law or full Möbius covariance has been proved here. The original complete problem remains the target.

### Immediate source

* [HO main](batch16-posterior-off-diagonal.md) and [complete review](../msg/batch16-review-posterior-off-diagonal.md): fully read; original local kernel, matching/cycle density, all odd degrees, amplitude disintegration, complete record and actual critical source/grid/domain interfaces.
* [DL main](allocation-directional-laplace.md) and [complete review](../msg/allocation-directional-laplace-review.md): fully read; DL7–DL10 with the original centered source and repeated-label scope.
* [PS main](batch13-posterior-marked-source-budget.md) and [complete review](../msg/batch13-posterior-marked-source-budget-review.md): fully read; prior centered source-pair counting and exact source allocation, with its original channel and spectral-cost boundary. Its moving-reference analytic bridge is not needed in this proof.
* [Query bridge](query-bridge.md) and [complete review](../msg/query-bridge-review.md): fully read; original allocation source, lattice condition, opposite monotonicity, physical deficit identity and ordered critical source completion. Its primary/predecessor ancestors are credited through this immediate source, without a new complete ancestor review claim.
* [Development record](../msg/batch17-even-development.md) and [source identity record](../input/batch17-even-source.json): this branch's actual read scope, independent formation, analytic failure and verification boundaries.
