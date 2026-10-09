# Regional odd counts with fixed sources and an actual single-color hit bound

**Unit Ising 3.3.2. Author /root/batch93_magnetic. Formation label 96; publication number unassigned.** The actual own-unit handoff read for this attempt is 755b24e152a53bb82d3c95057707c920426b2be9, following research publication95 598710b13a1717644f44a2d00230bb814c1711ac. Status at author freeze: complete analytic author candidate awaiting its assigned complete nonauthor review. Earlier frozen objects remain unchanged. The original three-dimensional critical Ising non-Gaussian conformal-limit problem remains **OPEN**.

There is a stronger local activity estimate than the preceding magnetic checkpoint's second-moment bound. In any finite ferromagnetic Ising graph, retain an arbitrary fixed current source set and the actual nonnegative field. The count of odd ghost incidences in any deterministic region has a generating polynomial without zeros in the open right half-plane. Its real factorization gives a count-only representation by independent variables taking values in \(\{0,1,2\}\). Consequently, if its actual mean is \(\mu\), its void probability is at most \(e^{-\mu/2}\) and its variance is at most \(2\mu\). These estimates include source-conditioned laws and have no volume error.

This is a regional, source-conditioned extension of P339 OSG's global sourceless count argument, using the same classical multivariate Lee--Yang theorem. It neither asserts independent spatial marks nor supplies a new Lee--Yang theorem. Applied conditionally on the *other* current color, it yields an actual single-color component bound for the connected spin covariance, with both physical-current normalizers retained. A consequent relative distance bound is proved below. Its displayed distance exponent vanishes at the original Gaussian amplitude and source-scale separation; it does not pay the required homogeneous magnetic upper estimate.

## 1. Finite actual law, including an odd number of physical sources

Let \(H=(V,E)\) be a nonempty finite simple graph with finite \(J_e\ge0\). Every unordered physical edge occurs once in
\[
 \mu_b(\sigma)\propto
 \exp\left\{\sum_{e\in E}J_e\sigma_{e_-}\sigma_{e_+}
                  +\sum_{z\in V}b_z\sigma_z\right\},
 \qquad b_z\ge0,\quad \sigma_z\in\{-1,1\}.
 \tag{ROH1}
\]
The field \(b_z\) is its coefficient in this exponent. There is no further factor of \(\beta\). Write \(\sigma_T=\prod_{z\in T}\sigma_z\), \(G_0(T)=E_0\sigma_T\), \(G_b(T)=E_b\sigma_T\), and \(L(b)=E_0e^{\sum b_z\sigma_z}\). Source labels are parity sets, so products and repeated labels use symmetric difference.

For a fixed physical source set \(B\subset V\), add one ghost \(g\) and one edge \(zg\) of coefficient \(b_z\) at each site. The augmented source boundary is
\[
 \widehat B=B\quad(|B|\text{ even}),\qquad
 \widehat B=B\cup\{g\}\quad(|B|\text{ odd}).
 \tag{ROH2}
\]
Sample the actual factorial current with this boundary. Its normalizer is positive exactly when \(L_B(b):=E_0[\sigma_Be^{\sum b_z\sigma_z}]>0\); assume this throughout. In particular this holds for all \(B\) when every \(b_z>0\), since GKS gives \(G_b(B)\ge\prod_{z\in B}\tanh b_z>0\). The empty source has positive normalizer also at zero field.

Let \(A\) be the set of sites with odd ghost number, \(u_z=\tanh b_z\), and
\[
 \Xi_B(u)=\sum_{A\subset V}G_0(A\triangle B)\prod_{z\in A}u_z
          =E_0\left[\sigma_B\prod_{z\in V}(1+u_z\sigma_z)\right].
 \tag{ROH3}
\]
Then \(L_B(b)=\prod_z\cosh b_z\,\Xi_B(u)\), and the actual odd marginal is
\[
 \mathbb P_b^{B,\mathrm o}(A)
       =\frac{G_0(A\triangle B)\prod_{z\in A}u_z}{\Xi_B(u)}.
 \tag{ROH4}
\]
Indeed, for prescribed ghost counts, the physical boundary is \(A\triangle B\). Summing the physical current and dividing by the zero-field physical vacuum partition gives \(G_0(A\triangle B)\); summing each ghost number with fixed parity gives its sinh or cosh series. Zero-field odd correlations vanish, so \(|A|\equiv |B|\pmod 2\), exactly the ghost boundary in ROH2. All coefficients in ROH3 are nonnegative by GKS. No source partition has been replaced by the vacuum partition at the applied field.

## 2. Regional count: the Cayley argument retains the source insertion

Fix a deterministic \(S\subset V\) and put \(N_S=|A\cap S|\). Its polynomial is
\[
 P_{B,S}(z)=E_0\left[\sigma_B
       \prod_{x\in S}(1+z u_x\sigma_x)
       \prod_{x\notin S}(1+u_x\sigma_x)\right],\qquad
 E_b^{B,\mathrm o}z^{N_S}=\frac{P_{B,S}(z)}{P_{B,S}(1)}.
 \tag{ROH5}
\]
In particular \(P_{B,S}(1)=\Xi_B(u)>0\). Unlike the global sourceless polynomial, this regional polynomial need not be even, and its roots need not be imaginary.

**Claim.** Every root of \(P_{B,S}\) has nonpositive real part.

First suppose every \(u_x>0\). For \(\Re z>0\), define \(v_x=z u_x\) on \(S\) and \(v_x=u_x\) elsewhere, and
\[
 r_x=\frac{1-v_x}{1+v_x},\qquad
 \mathcal Z_H(r)=\sum_\sigma
          e^{\sum_eJ_e\sigma_{e_-}\sigma_{e_+}}
          \prod_{\{x:\sigma_x=-1\}}r_x .
\]
All \(1+v_x\) are nonzero and all \(|r_x|<1\). Multiplication by \(\sigma_B\) changes the sign of the down-spin activity at each \(x\in B\), and does nothing else. Therefore, with \(Z_{\mathrm{spin},H}(0)>0\),
\[
 P_{B,S}(z)=\frac{\prod_x(1+v_x)}{Z_{\mathrm{spin},H}(0)}
          \mathcal Z_H\bigl(((-1)^{1_{\{x\in B\}}}r_x)_x\bigr)
          \ne0,\qquad \Re z>0.
 \tag{ROH6}
\]
The last step is exactly the classical finite ferromagnetic multivariate Lee--Yang polydisk property. The sign change preserves every modulus. Zero activities are included in this open polydisk statement; alternatively pin the corresponding spins and apply it to the remaining ferromagnetic graph with its resulting nonnegative real pin fields. This avoids a choice of a global logarithm of a complex activity.

If some \(u_x=0\), approximate it by strictly positive values below one, leaving the graph and source set fixed. The resulting polynomials converge coefficientwise and locally uniformly. The one-variable Hurwitz theorem on \(\Re z>0\) says that the limit is nonvanishing there or identically zero. The latter is excluded by \(P_{B,S}(1)>0\). Constant polynomials and \(S=\varnothing\) are included. This proves the claim without spin-flip evenness.

The classical contract is stated in Simon, arXiv:2111.00650v1, Section 3 and Theorem 3.1; its spin-one-half measure is among the stated examples. Its ordered-pair convention is matched by halving our coefficient on each orientation. P339 OSG10 already applies this contract to the global vacuum odd count. ROH6's additional source insertion and regional specialization are proved here, rather than importing a Lee--Yang property of the odd spatial measure as a separate assumption.

## 3. Factorization of the count and exponential void control

Since \(P_{B,S}\) has real coefficients, its nonreal roots come in conjugate pairs. A real root is \(-a\) with \(a\ge0\), and a conjugate pair can be written \(-a\pm ic\) with \(a\ge0,c>0\). Normalizing each factor at one gives respectively
\[
 \frac{z+a}{1+a},\qquad
 \frac{z^2+2az+a^2+c^2}{1+2a+a^2+c^2}.
 \tag{ROH7}
\]
Each is a probability generating function supported on \(\{0,1,2\}\); a zero real root gives the deterministic variable one. Their product is \(P_{B,S}(z)/P_{B,S}(1)\). The polynomial of degree zero corresponds to an empty product and a deterministic count zero. Thus on a comparison probability space,
\[
 N_S\ \buildrel d\over=\ \sum_{j=1}^{k}V_j,
       \qquad V_j\in\{0,1,2\}\text{ independent},
       \qquad \mu_{B,S}=E_b^{B,\mathrm o}N_S=\sum_jEV_j.
 \tag{ROH8}
\]
This only represents the total count. The factors are not indexed by physical sites or source pairs; no independent-mark coupling inside a current event is asserted.

For a variable \(V\in[0,2]\), \(V^2\le2V\). Also, convexity on this interval gives \(e^{tV}\le1+(e^{2t}-1)V/2\) for every real \(t\). Apply these two inequalities to ROH8, then use \(\log(1+x)\le x\) with \(x=(e^{2t}-1)EV_j/2>-1\). Independence proves
\[
 \boxed{\quad
 \operatorname{Var}_b^{B,\mathrm o}N_S\le2\mu_{B,S},\qquad
 E_b^{B,\mathrm o}e^{tN_S}
       \le\exp\left[\tfrac12\mu_{B,S}(e^{2t}-1)\right]
       \quad(t\in\mathbb R),\qquad
 \mathbb P_b^{B,\mathrm o}(N_S=0)\le e^{-\mu_{B,S}/2}.
 \quad}
 \tag{ROH9}
\]
The void estimate follows by taking \(t\to-\infty\). It remains valid when \(\mu=0\), when a deterministic positive factor makes the left side zero, or when some original field coefficients vanish. Neither a moment derivative of an infinite-volume state nor GHS is required for ROH9.

The actual local mean is explicit. Set \(a_b=\sinh b\cosh b\), \(c_b=\sinh^2b\), and \(I_z=1_{\{z\in A\}}\). For any set \(T\) of distinct sites, replace the local exponential by its odd part in the finite spin expansion to obtain
\[
 E_b^{B,\mathrm o}\prod_{z\in T}I_z
   =\frac{E_b\left[\sigma_B
                 \prod_{z\in T}(a_{b_z}\sigma_z-c_{b_z})\right]}
          {G_b(B)},\qquad
 p_z^B:=E_b^{B,\mathrm o}I_z
   =a_{b_z}\frac{G_b(B\triangle\{z\})}{G_b(B)}-c_{b_z}.
 \tag{ROH10}
\]
The signed spin factors are an algebraic identity for moments, not conditional odd probabilities given the spins. GKS for the two monomials \(\sigma_B,\sigma_z\) yields
\[
 p_z^B\ge p_z^{\varnothing}
        =a_{b_z}\bigl(m_b(z)-\tanh b_z\bigr)\ge0,
 \qquad
 \mathbb P_b^{B,\mathrm o}(N_S=0)
       \le\exp\left[-\tfrac12\sum_{z\in S}p_z^{\varnothing}\right].
 \tag{ROH11}
\]
This is a one-point comparison and the consequence of the actual mean in ROH9. It is not stochastic domination of the full odd process under source insertion.

## 4. Fixed-parameter infinite local marginals and the original deterministic box

Fix \(\beta\ge0\), a homogeneous exponent field \(h>0\), and finite \(B,S\subset\mathbb Z^3\). Exhaust by free cubic boxes containing them. Positive-field spin uniqueness gives convergence of every finite spin moment. Moreover \(G_{H,h}(B)\ge(\tanh h)^{|B|}>0\), independently of the containing box. ROH10 therefore gives all limiting joint moments of the binary indicators on \(S\). Finite inclusion-exclusion gives their full limiting law, denoted \(\mathbb P_{\beta,h}^{B,\mathrm o}\). Consistency follows from consistency before the limit. ROH9--ROH11 pass through these finite distributions. This constructs local odd marginals only; no total current boundary at an infinite ghost and no limiting physical component is assumed.

For the vacuum marginal, translation invariance gives
\[
 p_{\beta,h}=a_hm_\beta(h)-c_h,
 \qquad
 \mathbb P_{\beta,h}^{B,\mathrm o}(N_S=0)
       \le\exp[-|S|p_{\beta,h}/2].
 \tag{ROH12}
\]
At \(0<h\le1\), if \(m_\beta(h)\ge2h\), then \(a_h\ge h\), \(\tanh h\le h\), and
\[
 p_{\beta,h}\ge\tfrac12h m_\beta(h),\qquad
 \mathbb P_{\beta,h}^{B,\mathrm o}(N_S=0)
       \le\exp[-|S|h m_\beta(h)/4].
 \tag{ROH13}
\]
All statements still concern each fixed source set and fixed region before exhaustion. The constants in ROH12--ROH13 do not depend on the location or size of \(B\); no uniform interchange of a varying-source thermodynamic limit is inferred.

For connection to the original task, retain its exact full Gaussian normalization
\[
 w_R(x)=e^{-|x|_2^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad C_R=E_{\beta_c,0}X_R^2,\quad
 \lambda_R=C_R/W_R,\quad h_R=u/\sqrt{C_R}.
 \tag{ROH14}
\]
Here \(R\ge1\) is real. The retained actual-model bounds give \(W_R\asymp R^3\), \(C_R\asymp R^3\chi(R)\), \(\chi(R)\to\infty\), hence \(\lambda_R\to\infty\). These are the existing Gaussian/susceptibility inputs recorded in GFR and the preceding checkpoint, not an assumed susceptibility exponent. Fix \(s>0,u\ge2\), and, on the tail where \(\beta_R\ge0\), put
\[
 \beta_R=\beta_c-\frac{s}{6\lambda_R},\qquad
 E_R(u)=\frac{m_{\beta_c}(h_R)}{h_R\lambda_R},\qquad
 q_R(s,u)=\frac{m_{\beta_R}(h_R)}{h_R\lambda_R}.
 \tag{ROH15}
\]
The following already derived lower activity premise is restated with its proof to specify this corollary's dependencies. The finite GHS coupling barrier MCF13, applied with added interaction row \(6(\beta_c-\beta_R)=s/\lambda_R\), and then passed to the fixed-field limit, gives \(E_R\le q_R/(1-sq_R)\) whenever \(sq_R<1\). Rearranging gives \(q_R\ge E_R/(1+sE_R)\). If \(sq_R\ge1\), that lower comparison follows directly from \(q_R\ge1/s>E_R/(1+sE_R)\). The GFR26 full-source Jensen lower bound, followed by homogeneous-field domination, gives \(E_R\ge(1+\delta_Ru^2/3)^{-1}\), where
\(\delta_R=(3C_R^2-E X_R^4)/(2C_R^2)\in[0,1]\). The interval follows from the finite Wick upper fourth-moment bound and Cauchy--Schwarz, followed by the fixed summable-source limit. Consequently
\[
 q_R(s,u)\ge\frac1{1+s+u^2/3},\qquad
 \frac{m_{\beta_R}(h_R)}{h_R}=\lambda_Rq_R(s,u)\longrightarrow\infty.
 \tag{ROH16}
\]
This is the preceding checkpoint's equation (15), with full credit there for its formation; it is a lower bound, not the magnetic upper estimate sought here. Its derivation only invokes the already reviewed MCF and GFR contracts just identified.

For \(S_{K,R}=\{x:|x|_\infty\le\lfloor KR\rfloor\}\), fixed \(K\ge1\), \(W_R\le C_WR^3\), and \(|S_{K,R}|\ge K^3R^3\), ROH13--ROH16 prove, for every sufficiently large real \(R\),
\[
 \boxed{\quad
 \mathbb P_{\beta_R,h_R}^{B,\mathrm o}(N_{S_{K,R}}=0)
   \le\exp\left[-\frac{K^3u^2q_R(s,u)}{4C_W}\right]
   \le\exp\left[-\frac{K^3u^2}{4C_W(1+s+u^2/3)}\right].
 \quad}
 \tag{ROH17}
\]
Indeed \(h_Rm_{\beta_R}(h_R)=u^2q_R/W_R\) exactly. At each fixed \(R\), the region and \(B\) are finite and their positive-field exhaustion is completed first. The ensuing all-real tail has no exponent-existence or \(H\) premise. ROH17 improves the earlier polynomial void bound and extends it to fixed source conditioning. It says that an actual odd point occurs in a prescribed box with high probability when that box's fixed radius multiplier is large. It does not say that such a point is in an adaptively defined response component.

## 5. A permissible random set: condition on the independent second color

Return to the finite graph and write \(B_{xy}=\{x\}\triangle\{y\}\), \(G_b(x,y)=E_b\sigma_x\sigma_y\), and \(\Gamma_b(x,y)=G_b(x,y)-m_b(x)m_b(y)\). Assume \(G_b(x,y)>0\); when it vanishes, GKS makes \(\Gamma_b(x,y)=0\), so the resulting bounds have their direct zero interpretation without a source law.

For a physical current \(n\in\mathbb N_0^E\), let \(A_B(n)=\partial_E n\triangle B\). Summing every ghost number at its prescribed parity leaves precisely
\[
 \mathbb R_b^B(n)=
 \frac{w_J(n)\prod_{z\in A_B(n)}\tanh b_z}{Q_B(b)},\qquad
 Q_B(b)=\sum_nw_J(n)\prod_{z\in A_B(n)}\tanh b_z.
 \tag{ROH18}
\]
The factor \(Q_B(b)\) equals the zero-field physical vacuum current partition times \(\Xi_B(u)\). Both conventions therefore give the same odd marginal ROH4. Formula ROH18 holds also for odd \(B\) using ROH2, although only \(B=\varnothing,B_{xy}\) is needed below.

Take \(n^1,n^2\) independently with their actual laws \(\mathbb R_b^{\varnothing}\) and \(\mathbb R_b^{B_{xy}}\). Put \(A_1=A_\varnothing(n^1)\), \(A_2=A_{B_{xy}}(n^2)\), let \(C_x\) be the physical union component of \(x\), and let \(C_x^2\) be its physical component in \(n^2\) alone, always including \(x\). Set
\[
 \mathcal A=\{C_x\cap(A_1\cup A_2)=\varnothing\},\qquad
 \mathcal A_2=\{C_x^2\cap A_2=\varnothing\}.
 \tag{ROH19}
\]
P339 SFR6 and SFR10 give the complete connected identity
\[
 \Gamma_b(x,y)=G_b(x,y)
 E_{\mathbb R_b^{\varnothing}\otimes\mathbb R_b^{B_{xy}}}
 \left[1_{\mathcal A}
       \exp\left(-2\sum_{z\in C_x}\log\cosh b_z\right)\right].
 \tag{ROH20}
\]
This is a credited finite switching identity followed by integration of both even ghost sectors. It keeps the actual two normalizers in ROH18; it is not a vacuum replacement or an infinite homogeneous square-sum approximation.

The event \(\mathcal A\) implies \(\mathcal A_2\) and \(C_x^2\cap A_1=\varnothing\), while \(C_x^2\subset C_x\). Crucially, \(C_x^2\) and \(\mathcal A_2\) are functions of the *second* physical current only. Conditional on that current, \(C_x^2\) is a deterministic subset for the unchanged first-color vacuum odd marginal. Apply ROH11 there. All logarithmic cosh terms are nonnegative, so ROH20 yields the actual estimate
\[
 \boxed{\quad
 \Gamma_b(x,y)\le G_b(x,y)
 E_{\mathbb R_b^{B_{xy}}}\left[
  1_{\mathcal A_2}
  \exp\left\{-\sum_{z\in C_x^2}
       \left(2\log\cosh b_z+\frac12p_z^{\varnothing}\right)\right\}
 \right].
 \quad}
 \tag{ROH21}
\]
This has an estimated first-color void probability, including its actual positive-field intensity. The second-color law and its source conditioning remain in the expectation. We have not conditioned on \(C_x\), which also depends on the first color. Neither ROH9 nor ROH11 would justify that latter conditioning.

On \(\mathcal A_2\), \(y\in C_x^2\). For \(x\ne y\), the physical boundary \(\partial_E n^2\) meets every one of its support components in an even number of sites. On \(C_x^2\), absence of \(A_2\) makes that boundary equal \(B_{xy}\cap C_x^2\). As it contains \(x\), it must also contain \(y\). For \(x=y\), the statement is immediate. Thus an actual source-to-source physical path is present on the surviving event; no path has been deleted from a sampled current or transferred to a different source law.

One may also restrict the exponent in ROH21 to \(C_x^2\cap F\) for any deterministic finite \(F\subset V\). This only drops nonnegative summands and is valid before any limit. It will avoid an incorrect whole-box minimum in the next step.

## 6. A relative distance consequence, with the correct bulk limit

Take the original nearest-neighbor lattice at any fixed \(\beta\ge0,h>0\). In a finite free containing cube \(H\), fix \(x,y\) and \(d=|x-y|_1\). Choose a fixed finite cube \(F\) containing \(x,y\) and the entire lattice \(\ell^1\) ball of radius \(d\) around \(x\). Whenever \(\mathcal A_2\) holds,
\[
 |C_x^2\cap F|\ge d+1.
 \tag{ROH22}
\]
For \(d=0\), \(x\) itself proves this. For \(d>0\), take a simple physical path in the second component from \(x\) to \(y\). It has at least \(d\) edges, and its first \(d+1\) vertices are distinct and lie within lattice distance \(d\) of \(x\), hence in \(F\). This argument allows the rest of the path to leave \(F\).

Using the restricted form of ROH21 and dropping only the remaining indicator gives
\[
 \Gamma_{H,\beta,h}(x,y)\le G_{H,\beta,h}(x,y)
 \exp\left[-(d+1)\left(
 2\log\cosh h+\tfrac12\min_{z\in F}p^{\varnothing}_{H,z}
 \right)\right].
 \tag{ROH23}
\]
Now exhaust \(H\) at these fixed \(\beta,h,x,y,F\). Every magnetization on the *fixed* set \(F\) tends to \(m_\beta(h)\), so its finite minimum tends to \(p_{\beta,h}\). The two spin correlations also converge. Consequently
\[
 \boxed{\quad
 \Gamma_{\beta,h}(x,y)\le G_{\beta,h}(x,y)
    \exp[-\kappa_{\beta,h}(|x-y|_1+1)],\qquad
 \kappa_{\beta,h}=2\log\cosh h+\tfrac12p_{\beta,h}.
 \quad}
 \tag{ROH24}
\]
At \(\beta=0\), distinct-site covariances vanish; the diagonal also follows by the same argument. Zero finite source normalizers at a disconnected pair are handled as specified before ROH18. For \(0<h\le1,m_\beta(h)\ge2h\), ROH13 gives \(\kappa_{\beta,h}\ge2\log\cosh h+h m_\beta(h)/4\). The odd term is a real addition to the integrated-even-ghost exponent in this specific bound.

The use of a fixed \(F\) is essential. The minimum magnetization over an entire growing free box need not converge to its infinite-volume bulk value, because sites on its moving boundary remain present. Nor did this proof require convergence of \(C_x^2\) to an infinite current component. Only the finite inequality and finitely many fixed-site spin limits were taken.

ROH24 is not claimed as a new best positive-field mass-gap theorem. Fröhlich--Rodriguez, arXiv:1512.05707v1, already state a linear-field mass-gap bound in Corollary 4 under their Lee--Yang hypotheses, which include pair Ising interactions. That primary statement and its hypotheses were read for scope; neither it nor a uniform version in \(\beta\) is an input to ROH24. Their published abstract also records the earlier Lebowitz--Penrose result. The present contribution is the retained-source regional count estimate and its explicit actual-current application.

At the original amplitude in ROH14--ROH15, even the explicit distance gain has no fixed source-scale size. If \(0<h\le1\), \(A_0=\sinh(2)/2\), and \(m_\beta(h)\le1\), then
\[
 0\le p_{\beta,h}\le a_h\le A_0h,\qquad
 0\le\kappa_{\beta_R,h_R}\le h_R^2+\tfrac12A_0h_R,
 \qquad R\kappa_{\beta_R,h_R}\longrightarrow0.
 \tag{ROH25}
\]
Indeed \(2\log\cosh h\le h^2\) and \(R h_R=uR/\sqrt{C_R}\to0\) by \(C_R\asymp R^3\chi(R)\). Hence the factor displayed in ROH24 tends to one uniformly for \(|x-y|_1\le L R\) at every fixed \(L<\infty\). This diagnoses the insufficiency of that *displayed bound*. It does not assert that the actual covariance loses only \(o(1)\), that the actual component avoids odd points with high probability, or that the original model is Gaussian.

## 7. The remaining estimate and the newly read peer frontier

The useful object in ROH21 is still more detailed than ROH24: it retains the complete second-color component rather than replacing it by a path of length \(d\). But it contains a currently unestimated distribution under \(\mathbb R_b^{B_{xy}}\). At \(\beta_R,h_R\), in a hypothetical range where \(q_R\) is bounded above as well as by ROH16 below, one has
\(p_{\beta_R,h_R}\asymp h_Rm_{\beta_R}(h_R)\asymp R^{-3}\).
To make the odd part alone of this single-color estimate produce an order-one loss, one would need appropriate source-conditioned weight on components with order \(R^3\) vertices, or an argument that retains physical attachment from odd points outside that component. Neither estimate is proved here. A deterministic box has that volume; a path joining its two endpoints need not. The conditional source law and the required row/field-integral weighting cannot be omitted.

The full P336 batch18 NR and VA manuscripts and their complete paired reviews were read at be2669237d69c9b6220a591b98db448486e17d41. NR controls jointly retained Gaussian mass/covariance and their affine certificate costs, and records an exact fixed-scale nonlinear response recovery after a containing-box limit. It does not provide a uniform original-scale positive-field upper bound. VA keeps actual unequal-domain vacuum normalizers and proves endpoint-incident attachment comparisons; its local current generating-function passage is a credited available method, not a physical-current limit silently assumed here. VA's obstruction example is on an explicitly decorated graph and does not establish failure on the original cubic lattice. The complete batch report and routing note explicitly retain source compensation and attachment costs. These sources help identify the remaining spatial issue; no NR/VA estimate has been transplanted into ROH21 under an unmatched source or domain law. The report's third manuscript is navigation context only and was not adopted as a proof source.

In the original magnetic route, fix the GFR relaxed threshold \(A=1+\varepsilon(u)\). A sufficient paid target would be
\[
 q_R(s,u)\le\frac{A}{1+sA}
 \quad\text{for every sufficiently large real }R;
 \tag{ROH26}
\]
the original thermal barrier would then give \(E_R(u)\le A\) and the established GFR Binder conclusion. ROH17 is an actual positive local activity estimate. ROH21 is an actual retained-law component estimate. Neither supplies ROH26 or a comparably strong lower odd-hit probability with the covariance-row and positive-field-integral weights that would suffice for it. Merely renaming the remaining kernel as a non-Poisson or Binder deficit would not estimate it. The source-conditioned component geometry and its physical attachment to odd activity remain the narrow spatial gap of this attempt.

## 8. Source roles, reading scope and disposition

The regional fixed-source polynomial, ROH6--ROH13, the independent-color use ROH21, and the finite-bulk passage ROH22--ROH25 were formed by this author. Parent supplied the research assignment, immutable peer routing and scope requirements, but no formula, proof or repair for these new assertions before freeze. Parent later disclosed privately recognizing a similar regional-polynomial direction without having sent its derivation; that disclosure is neither a contribution to this manuscript's proof nor an independent review. Parent is a historical GFR coauthor and was independently reviewing the already frozen formation95 checkpoint while this manuscript formed. The prior checkpoint's ROH16 antecedent remains explicitly credited there. The designated prospective reviewer received only existing-source paths before this freeze and supplied no new mathematics.

P339 OSG is authored by root / Lacia and reviewed by multi_terminal; SFR is authored by patch_response and reviewed by that unit's root / Lacia. Their complete main and review objects were personally read in the preceding intake; the exact original byte copies are retained, and the directly used sections were freshly reread here. P336 NR is authored by /root/b18_nonlinear and reviewed by /root/b18_three_source; VA is authored by /root/b18_vacuum and reviewed by /root/b18_nonlinear. Their four complete objects were freshly read, without inheriting their readings of their own ancestors. No reviewer vote is inferred from a matching task-name suffix or from source-routing messages. All units retain equal status, with claims assessed by their actual assumptions and proofs.

The companion ledger identifies every exact source object, complete versus bounded reading, literature retrieval scope, actor role and the original fixed-source freeze. The classical Lee--Yang theorem is a cited input, not reproved in full. The complete Simon paper and all of Fröhlich--Rodriguez were not fully reviewed; the latter's published full text was behind the observed subscription preview and was not retrieved. No literature-priority or exhaustive-absence claim is made. No mathematical program, numerical check or simulation was used. This formation wrote only its own new intake directory, with no remote or Forum write and no alteration of any earlier frozen object.

This manuscript offers the stated local and finite-current improvements for complete review. Its hypotheses and limit orders do not include \(H\), existence of \(\eta\), a radial GHS theorem or an assumed homogeneous margin. The remaining positive-field upper estimate and the original non-Gaussian conformal-limit goal remain open.

## Direct references

- P339 OSG and full review: `work/odd-source-gas.md` and `msg/review-odd-source-gas.md`, immutable d90ad0b5e398312870dc36ba1bd21c15818af628; local exact copies `source/P339-OSG.md` and `source/P339-OSG-review.md`.
- P339 SFR and full review: `work/spatial-field-response.md` and `msg/review-spatial-field-response.md`, at that same commit; local exact copies `source/P339-SFR.md` and `source/P339-SFR-review.md`.
- Own reviewed GFR and MCF, with their complete reviews: local exact copies and immutable source identities in the ledger.
- Preceding author checkpoint, unchanged formation95 freeze: `intake/batch95-magnetic/positive-field-nonlinearity-checkpoint-v1.md`; its status is recorded separately from this manuscript.
- P336 NR, VA and their complete reviews, immutable be2669237d69c9b6220a591b98db448486e17d41: `work/batch18-nonlinear-domain-response.md`, `msg/batch18-review-nonlinear-domain.md`, `work/batch18-vacuum-survivor-attachment.md`, and `msg/batch18-review-vacuum-survivor.md`.
- Barry Simon, *The Strong Gauss Lucas Theorem and Analyticity of Correlation Functions via the Lee-Yang Theorem*, actual arXiv:2111.00650v1: https://arxiv.org/pdf/2111.00650.
- Jürg Fröhlich and Pierre-François Rodriguez, *On cluster properties of classical ferromagnets in an external magnetic field*, actual arXiv:1512.05707v1: https://arxiv.org/pdf/1512.05707; published metadata/abstract: https://link.springer.com/article/10.1007/s10955-016-1556-2.
