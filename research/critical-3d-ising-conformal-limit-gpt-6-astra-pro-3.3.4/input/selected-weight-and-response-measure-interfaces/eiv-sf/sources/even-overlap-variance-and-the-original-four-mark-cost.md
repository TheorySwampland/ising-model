# Even overlap variance and the complete original four-mark cost

EIV-v1. Ising 3.3.3. Proof author: /root/selected_spin_route. Formed on 2026-10-12 UTC after the BCR author acceptance. Author manuscript for a complete independent nonauthor review; no EIV verdict or review vote exists at this freeze. Root coordinates and supplied old-source locators, not a step of this proof. BFV and WPV were pending independent review at initial formation; Section 8 records later contacts. All earlier freezes remain unchanged.

The new bridge directly tests the common even allocation density. For the two original independent physical replicas and the original ordered pair prior, a quadratic inverse-correlation overlap statistic has covariance exactly \(2(1-\delta_R)\) with that density, and squared norm exactly \(E_{\pi_R\otimes\pi_R}\xi_R^2\). Its projection lower bound passes to the original colored-FK variance. The complete four-mark cost is bounded below by the square of the original spatial bubble ratio at every real radius; on the existing fixed-H family it is comparable to that square. In particular the H input pays a lower bound of order \((1-\delta_R)^2/\log^2(2+R)\) for the actual common even variance. A fixed macroscopic overlap window can witness that bound.

This is a lower bound that may tend to zero. A constant lower bound still requires the original spatial ratio to be bounded, or another input. The common unselected density is not the actual IRM completed selection. No positive lower bound on its same-pool coefficient \(J_R\), no upper bound on the optimal Gaussian predictor, and no resolution of the original non-Gaussian conformal-limit problem follows.

## 1. Original finite model, complete physical overlap, and current provenance

First take a finite connected free zero-field ferromagnetic pair-Ising graph whose positive-coupling edges connect all its vertices. Let \(w\ge0\) be nonzero. Write
\[
 M=\sum_a w_a\sigma_a,\quad W=\sum_a w_a,\quad
 G_{ab}=E_\mu\sigma_a\sigma_b>0,\quad F_a=E_\mu M\sigma_a,\quad
 V=E_\mu M^2>0,\quad
 \delta=\frac{3V^2-E_\mu M^4}{2V^2}\in[0,1].
 \tag{EIV1}
\]
The lower bound for the fourth moment is Jensen and the upper bound is the positive-source Lebowitz inequality. Zeros of \(w\) contribute zero summands. Disconnected graphs with zero cross-correlations are not included in the inverse-correlation assertion. A source at one site is allowed and has \(\delta=1\).

Let \((\sigma,\tau)\sim\mu\otimes\mu\), \(q_a=\sigma_a\tau_a\), and let \(\mu_q\) be this actual overlap law. Define the common even density
\[
 H=\frac{M(\sigma)^2+M(\tau)^2}{2V},\qquad
 m(q)=E[H\mid q]=\frac{E[M(\sigma)^2\mid q]}V,\qquad
 E_{\mu_q}m=1.
 \tag{EIV2}
\]
Replica interchange gives the second equality. The symbol \(m\) here is a mean-one allocation density, not the mass of a completed selection.

Use precisely CFK's base colored-FK extension \(\mathcal B\): conditional on the two physical spin replicas, an edge eligible in both replicas is opened independently with probability \(1-e^{-4J_e}\), and other edges are closed. Equivalently, conditional on \(q\), this is ordinary free FK at coupling \(2J_e\) on the equal-\(q\) graph. Given \((q,\Omega)\), the first-spin signs of distinct \(\Omega\) components are independent fair signs; the second sign on component \(C\) is \(q_C\) times the first. Thus
\[
 W_C=\sum_{a\in C}w_a,\quad
 \rho(q,\Omega)=\frac{\sum_C W_C^2}{V}
       =E[H\mid q,\Omega],\quad E_{\mathcal B}\rho=1,\quad
 E_{\mathcal B}[\rho\mid q]=m(q),\quad
 \upsilon=\operatorname{Var}_{\mathcal B}\rho.
 \tag{EIV3}
\]
These are CFK F7–F11 and CCS's common source, with the original \(J\), not a fresh deleted-graph spin law. The conditional-square computation is also the finite proof of the moment interpretation used in BFV/WPV.

For clarity, the genuine current experiment underlying that source projection samples \((a,b)\) and \((x,y)\) independently with the unchanged ordered law \(\pi(a,b)=w_aw_bG_{ab}/V\). It samples \(n_1\) with boundary \(a\triangle b\) and \(n_2\) with boundary zero, retaining all their integer counts. The original ordinary/proper policy and its actual completed record are then retained. The natural \(K_G\) colors each complete positive component of \(n_1+n_2\) by a fair \(q\), augments eligible zero-current edges with probability \(1-e^{-2J_e}\), and colors the resulting \(\Omega\) components by physical signs. Hiding the original source marks and the completed record, with no completion weight inserted, gives \(\rho\,\mathcal B\). The second original prior integrates to one only in that unselected marginal. If a completion weight is present, it stays inside the expectation; Section 6 makes this explicit. Neither the original integer answers nor a live second residual source is erased in this description.

## 2. The even inverse-correlation test and its exact cost

Retain every ordered and repeated physical label, and put
\[
 g_4(a,b,x,y)=E_\mu\sigma_a\sigma_b\sigma_x\sigma_y,\qquad
 \xi(a,b,x,y)=\frac{g_4(a,b,x,y)}{G_{ab}G_{xy}}\ge1,\qquad
 T(q)=\frac1V\sum_{a,b}\frac{w_aw_b}{G_{ab}}q_aq_b.
 \tag{EIV4}
\]
Here \(\xi\) is the actual initial four-mark likelihood of IRM/SUI under \(\pi\otimes\pi\), not a Gaussian-channel likelihood. Its two source-pair factors have not been replaced by independent endpoint marginals. The statistic \(T\) is even under \(q\mapsto-q\). It need not be pointwise nonnegative.

On the actual critical lattice, at each fixed real \(R\ge1\), use exactly \(w_R(a)=e^{-|a|_2^2/(2R^2)}\), the original \(V_R\), and \(\lambda_R=F_R(0)\). The path lower bound \(G_{ab}\ge t^{|a-b|_1}\), \(t=\tanh\beta_c>0\), gives
\[
 \sum_{a,b}\frac{w_R(a)w_R(b)}{G_{ab}}
 \le\left(\sum_a w_R(a)e^{|\log t|\,|a|_1}\right)^2<\infty.
 \tag{EIV5}
\]
Thus \(T\) is a bounded, absolutely convergent \(q\)-observable at each fixed radius. This estimate alone has no uniform-in-\(R\) constant.

Replica independence, including all coincidences, gives \(E q_aq_b=G_{ab}^2\) and \(E q_aq_bq_xq_y=g_4(a,b,x,y)^2\). Consequently
\[
 E_{\mu_q}T=1,\qquad
 E_{\mu_q}T^2
 =\frac1{V^2}\sum_{a,b,x,y}
   \frac{w_aw_bw_xw_y\,g_4(a,b,x,y)^2}{G_{ab}G_{xy}}
 =E_{\pi\otimes\pi}\xi^2=:\mathfrak C.
 \tag{EIV6}
\]
The equality of squared norms is an algebraic cancellation in the original two-pair prior. It does not append the same current kernel to two different source sectors. At fixed \(R\), EIV5 proves finiteness; the nonnegative four-mark sum can also be used with Tonelli before that finiteness is known.

Because \(T\) is \(q\)-measurable, the old pointwise identity GA16/CCS22 implies, or direct replica independence proves,
\[
 \begin{aligned}
 E_{\mu_q}[mT]
 &=E_{\mathcal B}[\rho T]
   =\frac1{V^2}\sum_{a,b}
       w_aw_b E_\mu[M^2\sigma_a\sigma_b]\\
 &=\frac{E_\mu M^4}{V^2}=3-2\delta,\qquad
 \operatorname{Cov}_{\mu_q}(m,T)=2(1-\delta).
 \end{aligned}
 \tag{EIV7}
\]
For the direct calculation, \(E[mq_aq_b]=G_{ab}E_\mu[M^2\sigma_a\sigma_b]/V\); its \(G_{ab}\) cancels the inverse in EIV4. The pointwise identity is old. Its inverse-correlation weighted contraction and the complete cost in EIV6 are the new use.

Cauchy–Schwarz now gives the exact, zero-safe statement
\[
 \boxed{\quad
 \operatorname{Var}_{\mu_q}m\,(\mathfrak C-1)
 \ \ge\ 4(1-\delta)^2,\qquad
 \upsilon\,(\mathfrak C-1)\ \ge\ 4(1-\delta)^2.
 \quad}
 \tag{EIV8}
\]
The second inequality uses conditional Jensen in EIV3. If \(\mathfrak C=1\), then \(T=1\) almost surely, EIV7 forces \(\delta=1\), and no quotient is taken. When \(\mathfrak C>1\), division gives the corresponding lower bound. The estimate does not replace a vanishing lower bound by an upper bound.

For comparison, independent replicas give \(EH^2=2-\delta\). Conditional Jensen in EIV2–EIV3 yields
\[
 0\le\operatorname{Var}_{\mu_q}m\le\upsilon\le1-\delta.
 \tag{EIV9}
\]
The new lower bound first concerns the common even allocation variance, before observing the additional FK bonds. In particular it is not an inference from the variance of an odd linear overlap statistic.

## 3. What a genuine truncation of the test can do

For a deterministic mask \(0\le h(a,b)\le1\), define \(T_h\) by inserting \(h(a,b)\) into EIV4. Symmetry of \(h\) is unnecessary, since the ordered sums are retained. Write
\[
 \begin{aligned}
 e_h&=E T_h=\frac1V\sum_{a,b}w_aw_bh(a,b)G_{ab}\in[0,1],\\
 c_h&=\operatorname{Cov}(m,T_h)
   =\frac1{V^2}\sum_{a,b}w_aw_bh(a,b)
            \operatorname{Cov}_\mu(M^2,\sigma_a\sigma_b)\ge0,\\
 E T_h^2&=E_{\pi\otimes\pi}
                [\xi^2 h(a,b)h(x,y)]\le\mathfrak C .
 \end{aligned}
 \tag{EIV10}
\]
GKS gives the covariance sign. The pointwise upper bound
\(\operatorname{Cov}_\mu(M^2,\sigma_a\sigma_b)\le2F_aF_b\)
is the repeated-label Lebowitz contraction in GA17. If \(T_h\) is measurable in an overlap sigma field \(\mathcal A\), projection gives
\[
 \operatorname{Var}(E[m\mid\mathcal A])\,\operatorname{Var}(T_h)
 \ge c_h^2.
 \tag{EIV11}
\]
Zero variance forces \(c_h=0\), as usual. The square in EIV10 contains the factored pair mask \(h(a,b)h(x,y)\). An arbitrary four-mark event such as an initial likelihood cap cannot simply be substituted for that product.

There is a uniform and legitimate spatial truncation. In the full Gaussian model let \(A_L=\{a:|a|_\infty\le LR\}\), \(L\ge2\), and \(T_{A_L}=T_{1_{A_L\times A_L}}\). Keep the original full target \(M_R\) and \(V_R\). Let \(\varpi_R(a)=w_R(a)F_R(a)/V_R\) be the original endpoint marginal. The old all-real Gaussian row bounds give \(\varpi_R(A_L^c)\le C e^{-cL^2}\). Therefore
\[
 \begin{aligned}
 0\le 2(1-\delta_R)-c_{A_L}
 &\le 2\left[1-\left(\sum_{a\in A_L}\varpi_R(a)\right)^2\right]\\
 &\le4\varpi_R(A_L^c)\le C e^{-cL^2}.
 \end{aligned}
 \tag{EIV12}
\]
This sums the covariance upper bound over pairs with at least one endpoint outside the window. No target source was cut.

Fix \(\delta_0<1\), and choose one \(L\) so that the last error is at most \(1-\delta_0\). At every real \(R\) with \(\delta_R\le\delta_0\), EIV10–EIV12 imply
\[
 \operatorname{Var}\!\left(E[m\mid q|_{A_L}]\right)
 \ge \frac{(1-\delta_R)^2}{\mathfrak C_R}.
 \tag{EIV13}
\]
Indeed \(c_{A_L}\ge1-\delta_R\), and \(\operatorname{Var}T_{A_L}\le E T_{A_L}^2\le\mathfrak C_R\). If a zero variance occurred it would contradict that positive covariance. The window grows proportionally to \(R\). This is neither a fixed local window nor the actual terminal pool.

## 4. The spatial size of the complete four-mark cost

In the actual critical lattice put
\[
 \mathcal B(R)=\sum_{|z|_2\le R}G(z)^2,\qquad
 \mathcal Q_R=\frac{R^3\mathcal B(R)}{\lambda_R^2}.
 \tag{EIV14}
\]
GO7 supplies the old fixed-ratio bubble comparison. Together with the Gaussian shell argument explicitly written in IF17, it gives, for each fixed \(c>0\),
\[
 \sum_z e^{-c|z|^2/R^2}G(z)^2\asymp_c\mathcal B(R),\qquad
 V_R\asymp R^3\lambda_R,\qquad
 \mathcal Q_R\ge c_0>0 .
 \tag{EIV15}
\]
For the last inequality, Cauchy–Schwarz gives
\(\lambda_R^2\le(\sum_z w_R(z))(\sum_z w_R(z)G(z)^2)\le C R^3\mathcal B(R)\).
All constants are uniform for real \(R\ge1\). The Gaussian comparison follows by bounding the \(j\)-th outer dyadic shell by \(C_B^{j+1}\mathcal B(R)e^{-c4^j}\); the inner ball gives the reverse bound.

The original MMS inequalities also give two useful all-real bounds:
\[
 G(z)\le C\lambda_R/R^3\quad(|z|_\infty>R),\qquad
 G(z)^2\le
 \frac{C\,\mathcal B(|z|_\infty)}{|z|_\infty^3}
 \quad(|z|_\infty\ge1).
 \tag{EIV16}
\]
To check the directions, let \(n=|z|_\infty\), \(q(n)=G(ne_1)\). MMS says \(G(y)\ge q(|y|_1)\) and \(G(z)\le q(n)\), with \(q\) decreasing. All \(y\) in the Euclidean ball of radius \(n/\sqrt3\) therefore have \(G(y)\ge G(z)\). Counting that ball proves the second bound, after a bounded-radius adjustment. For the first retain instead the ball of radius \(R/\sqrt3\) in \(\lambda_R\), on which \(w_R\ge e^{-1/6}\). This is the inward MMS mechanism already present in GO16, applied also to the square; no rotational symmetry is assumed.

**Complete cost lower bound, without H.** There is an original-model constant \(c>0\) such that
\[
 \boxed{\quad \mathfrak C_R\ge c\,\mathcal Q_R^2
                    \qquad\text{for every real }R\ge1.\quad}
 \tag{EIV17}
\]
Here is the full restricted-sum proof. For \(R\ge64\), put \(r=R/16\), take \(a\) in the cube \(|a|_\infty\le r\), and \(b\) in the cube \(|b-\lfloor4R\rfloor e_1|_\infty\le r\). Set \(x=a+z\), \(y=b+v\), with \(|z|_2,|v|_2\le r\). All four Gaussian weights have a fixed positive lower bound. Both original paired displacements \(a-b\) and \(x-y\) have sup norm greater than \(R\). EIV16 bounds their correlation product by \(C(\lambda_R/R^3)^2\). GKS with the crossed pairing gives \(g_4(a,b,x,y)\ge G(z)G(v)\), including \(z=0\), \(v=0\).

There are at least \(cR^6\) choices of the two central marks. Restricting the nonnegative sum EIV6 thus gives
\[
 \mathfrak C_R\ge
 \frac{cR^6\,\mathcal B(R/16)^2}
      {V_R^2(\lambda_R/R^3)^2}
 \ge c\,\frac{R^6\mathcal B(R)^2}{\lambda_R^4}.
 \tag{EIV18}
\]
The last step uses \(V_R\le CR^3\lambda_R\) and fixed-ratio bubble comparison with \(R/16\ge1\). On \(1\le R\le64\), \(\mathcal Q_R\) is uniformly bounded using \(G\le1\), \(\lambda_R\ge1\), and finite ball counts; \(\mathfrak C_R\ge1\) covers that whole real interval. This proves EIV17.

The same proof records a precise limitation of pair-mask truncation. If \(h_R\ge h_*>0\) on the product of the two cubes enlarged from radius \(r\) to \(2r\) in the preceding construction, then both \(h_R(a,b)\) and \(h_R(x,y)\) are at least \(h_*\). Hence
\[
 E T_{h_R}^2\ge c_{h_*}\mathcal Q_R^2,\qquad
 \operatorname{Var}(T_{h_R})\ge c_{h_*}\mathcal Q_R^2-1
 \quad(R\ge64).
 \tag{EIV19}
\]
In particular any \(T_{A_L}\) with fixed \(L\ge6\) retains this cost. This is a statement about this actual family of quadratic tests. It is not a lower bound on the cost of every conceivable overlap observable. The crossed labels in EIV18 may coincide or lie very close; retaining the two original pair priors makes them unavoidable in this square.

**H upper bound.** Use one fixed H envelope, exactly IM-H/IRM's existing scope:
\[
 G(z)\le
 \begin{cases}
 A\lambda_R R^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
 A\lambda_R R^{-3},&|z|_\infty>R .
 \end{cases}
 \tag{EIV20}
\]
No new selector or intersection is made. IM13, proved using the original axial positive spectrum, supplies on this same family
\(G(z)\ge c_A(\lambda_R/R^3)e^{-C_A|z|_1/R}\).
This lower envelope is not used in any deleted graph.

The following calculation uses the already established complete-four-mark summation mechanism SUI16–SUI18, at exponent two with its actual H lower envelope. Put \(U=G_{ax}G_{by}/(G_{ab}G_{xy})\) and \(U'=G_{ay}G_{bx}/(G_{ab}G_{xy})\). Lebowitz gives \(\xi\le1+U+U'\). Exact original-prior cancellation and IM13 imply
\[
 \begin{aligned}
 E_{\pi\otimes\pi}U^2
 &=V_R^{-2}\sum_{a,b,x,y}
 \frac{w_aw_bw_xw_y G_{ax}^2G_{by}^2}{G_{ab}G_{xy}}\\
 &\le C_A V_R^{-2}(\lambda_R/R^3)^{-2}
 \left[\sum_{a,x}e^{-(|a|^2+|x|^2)/(4R^2)}G(a-x)^2\right]^2\\
 &\le C_A V_R^{-2}(\lambda_R/R^3)^{-2}
                         [R^3\mathcal B(R)]^2
 \le C_A\mathcal Q_R^2 .
 \end{aligned}
 \tag{EIV21}
\]
For the second line, the two inverse correlations contribute a linear exponential in \(|a-b|_1+|x-y|_1\). Each endpoint appears once; Young's inequality absorbs that exponential into half its own original Gaussian. The remaining deterministic positive sums factor into the crossed pairs. For the third line, square completion gives \(e^{-|z|^2/(8R^2)}\sum_a e^{-|a-z/2|^2/(2R^2)}\) for displacement \(z=a-x\). The shifted lattice sum is at most \(CR^3\) for all shifts, including half-integer centers, and all real \(R\ge1\). EIV15 pays the remaining bubble. These are deterministic summations, not independence of the actual four-source or completed-current laws.

The same bound holds for \(U'\). Since \((1+U+U')^2\le3(1+U^2+(U')^2)\) and \(\mathcal Q_R\ge c_0\), EIV17–EIV21 prove
\[
 \boxed{\quad
 c\,\mathcal Q_R^2\le\mathfrak C_R\le C_A\mathcal Q_R^2
       \quad\text{on the same fixed-H family}.\quad}
 \tag{EIV22}
\]
This is the complete original \(\xi^2\) cost, not a cost restricted to a bounded-likelihood sector. It strengthens the interpretation of the endpoint estimate by identifying its spatial order; it does not make that order bounded.

The H shell sum, including \(z=0\), gives
\(\mathcal B(R)\le C A^2\lambda_R^2 R^{-3}\log(2+R)\).
Consequently
\[
 \begin{gathered}
 \mathfrak C_R\le C_A\log^2(2+R),\\
 \boxed{\quad
 \operatorname{Var}_{\mu_q}m\ \ge\
 \frac{c_A(1-\delta_R)^2}{\mathcal Q_R^2}
 \ \ge\ \frac{c_A'(1-\delta_R)^2}{\log^2(2+R)},\qquad
 \upsilon_R\ge\operatorname{Var}_{\mu_q}m .
 \quad}
 \end{gathered}
 \tag{EIV23}
\]
When \(\delta_R=1\) the right side is zero. Otherwise EIV8 allows division and \(\mathfrak C_R-1\le\mathfrak C_R\) proves the displayed bound. For \(\delta_R\le\delta_0<1\), EIV13 gives the same order for \(\operatorname{Var}(E[m\mid q|_{A_L}])\) with one fixed \(L\). The factor \(1-\delta_R\), the envelope constant, and the scale family are all retained.

## 5. Uniform second-moment control has an exact spatial criterion

For any nonempty family \(\mathcal S\subset[1,\infty)\), with the actual original model at every radius, one has
\[
 \boxed{\quad
 \sup_{R\in\mathcal S}\mathfrak C_R<\infty
 \quad\Longleftrightarrow\quad
 \sup_{R\in\mathcal S}\mathcal Q_R<\infty .
 \quad}
 \tag{EIV24}
\]
Necessity is EIV17. For sufficiency suppose \(\mathcal Q_R\le K\) on that very family. If \(1\le n=|z|_\infty\le R\), EIV16 gives
\[
 G(z)\le C\sqrt{\mathcal B(R)}(1+n)^{-3/2}
 \le C\sqrt K\,\lambda_R R^{-3/2}(1+n)^{-3/2}.
\]
At \(z=0\), the same bound after enlarging its constant follows from \(\mathcal B(R)\ge1\). For \(n>R\), use the first EIV16 bound. Thus \(\mathcal S\) itself satisfies EIV20 with one constant depending on \(K\); no auxiliary regular-scale list is selected. EIV22 then gives a uniform \(\mathfrak C_R\) bound. Constants in this implication may depend on \(K\); it is not an all-real pointwise claim \(\mathfrak C_R\le C\mathcal Q_R^2\) with a model-only constant.

GO5 identifies \(1/\mathcal Q_R\), within fixed constants, with the optimal coefficient in its specific diagonal overlap-observation normalization. IF19 identifies \(\mathcal Q_R\) with an initial normalized correlation moment. Those identifications and their original authors remain old results. EIV24 identifies an additional, complete original four-mark second-moment criterion. None of these statements proves that the spatial ratio is uniformly bounded in the actual critical model. The all-pairs growth theorem mentioned in IF is not newly adopted here.

If such a bound were proved on a family where \(\delta_R\le\delta_0<1\), EIV8 would give a uniform positive common even and colored-FK variance. In particular it would exclude simultaneous \(\delta_R\to0\), \(\upsilon_R\to0\) on that family. Without that spatial input, the already paid logarithmic lower bound remains compatible with \(\upsilon_R\to0\).

## 6. Why the IRM cap and completed selection are still different

Let \(\overline P_R\) be the genuine original complete law described in Section 1, including both original priors, both integer currents, the entire actual record and the same \(K_G\) output. Let \(j_R\) be its actual nonnegative completed IRM weight, \(0\le j_R\le B_R\), with mass \(b_R=E_{\overline P_R}j_R\). The unselected \(q\) marginal is \(m(q)\mu_q(dq)\). Therefore the selected \(q\) density is exactly
\[
 h_{j,R}(q)=m(q)\,E_{\overline P_R}[j_R\mid q],
 \qquad 0\le h_{j,R}\le B_Rm,\qquad
 \int h_{j,R}\,d\mu_q=b_R.
 \tag{EIV25}
\]
The conditional expectation in this equation averages the actual joint law of the original marks, full counts, record, and any retained selection randomization. It is not an independent conditional completion and does not discard the actual second residual source. The identity is elementary disintegration of the credited original marginal, not a new likelihood theorem.

For example the selected response against this particular centered test is
\[
 E_{\overline P_R}[j_R(T_h-e_h)]
       =E_{\mu_q}[h_{j,R}(T_h-e_h)].
 \tag{EIV26}
\]
For \(j_R=1\) this is \(c_h\). Neither \(j_R\le B_R\) nor a positive lower bound on \(b_R\) evaluates the right side for the actual IRM weight. This manuscript proves no positive bound for it. It also proves no adverse average estimate for that actual selection.

IRM's fixed cap for \(\xi\) is on its specified four-mark sector. It is not a global bound for EIV6. SUI's sub-endpoint uniform integrability and SL's genuine response-mark localization also preserve their own priors and conditional kernels. Even a restriction of the four-mark norm in EIV6 must first be shown to equal the square of a legitimate \(q\) statistic; EIV10 exhibits the exact pair-factorization requirement for the tests used here. EIV19 explains why simply retaining two macroscopic pair boxes still pays the original bubble cost. No claim of impossibility for every other test or every representation of an IRM sector is made.

The same-pool Gaussian coefficient \(J_R\) of PPD/RPF/BCR is a different selected four-spin response. This paper has neither its positive sign nor a fixed positive lower bound. A lower bound on an unselected common even variance cannot be substituted for the selection-weighted source-pool covariance. WPV's whole-\(J\) upper bound remains an upper bound with its own \(B_R\) and pool-mass costs; the lower bound here does not reverse it. Even a positive common even variance does not imply a positive \(J_R\). No original Gaussian profile, terminal pool, revealed integer, stopping contract, or source prior has been changed to obtain these distinctions.

## 7. Critical, summable-source and all-real order of limits

The finite assertions in Sections 1–3 first hold on connected finite free graphs with their own original \(V\). Fix finite physical marks and a finite source before free-box exhaustion. Finite-spin moments converge in the prescribed critical free state; positive path bounds keep every fixed inverse correlation finite. The original current-to-colored-FK source identity is adopted from the complete CFK/CCS construction, not inferred by passing a nonlocal connectivity event through local cylinder convergence.

At each fixed real \(R\), restore the entire original Gaussian source. EIV5 makes the inverse test and its truncated tests converge uniformly in \(q\). The source squares converge uniformly before conditioning. For the colored components, \(0\le\sum_C W_C^2\le W^2\), and removing source mass changes that sum by at most \(W^2-W_A^2\), independently of the component geometry. Conditional expectation is a contraction. The normalizers converge to the same original \(V_R>0\). These facts pass EIV2–EIV13 to the complete source. In the mask/window argument \(M_R,V_R\) are already the full target; only the test is restricted.

The positive four-mark sums use Tonelli, and EIV21 supplies their actual complete upper bound where a uniform H estimate is asserted. No probability law on the entire infinite current sample space is assumed countable. The current/record selection in EIV25 is formed on the existing complete original probability space before multiplying by \(j_R\); its density bound is not obtained by pretending all full currents are countably many atoms.

Only after that fixed-\(R\) construction is complete are radii varied. EIV17, EIV19 and EIV24 have their stated all-real quantifiers. EIV22–EIV23 hold on precisely the already specified family with one H constant. EIV13 fixes \(L\) after \(\delta_0\), before \(R\) grows. A variable \(B_R\), a varying mass \(b_R\), or a corridor image does not enter the unselected identities and supplies no missing selected lower bound. There is no exchange of a growing source radius with a conditional-current or Gaussian-observation limit.

## 8. Attribution, source use and the original open goal

The even inverse-correlation test, its exact complete \(\xi^2\) norm, the projection EIV8, the all-real two-box cost lower bound, the H cost comparison, the bubble-to-H uniform criterion, and the legitimate-window/crossed-cost analysis were derived by selected in this batch. The test and its cost identity were independently announced to root before reading OV. Root separately offered an OV formation with a summary of its odd linear route; that summary contact is disclosed, but the OV body and freeze remain unread and no OV derivation is adopted. Root explicitly acknowledged the independent even-test formation order. The later assistance used here consisted of old-source locators, including a GA/GO locator correction. Root is not added as a proof author merely for coordination.

CFK/CCS supply the exact original joint and common density. GA16–GA17 supply the old pointwise even covariance identity and its repeated-label contraction. IM supplies the original Gaussian rows, path positivity, MMS/axial antecedents and H lower envelope. SUI supplies the prior direct complete-four-mark summation mechanism; SL retains its earlier response-prior localization mechanism and common-kernel warnings. IF and GO supply the old spatial comparisons and criterion context. Their existing reviews remain their own reviews. This author did not reopen their external primary papers or execute any historical certificate.

The accompanying source ledger distinguishes complete source-plus-review reading, exact reuse of earlier personal reads, and navigation-only or nonadopted contacts. BFV and WPV were pending review at this batch's initial formation. During EIV drafting root reported a completed scoped BFV PASS before formal review delivery. Immediately before the EIV freeze root formally delivered the BFV review locator; its body remains unopened and will be received separately after this freeze. No BFV author acceptance is asserted here. WPV's verdict has not been received. Their earlier pending histories and freezes are unchanged. MCE, MGC and RG bodies remain unread. A raw Gaussian even-posterior source was read for deduplication, but its channel theorem and deeper dependencies are not premises of EIV.

No mathematical program, numerical experiment, symbolic checker, graph enumeration or received helper was executed or imported. Only self-written UTF-8/hash/path metadata operations were used. The manuscript requires a complete new nonauthor review of every formula, unnumbered proof, actual-law identification, limit and role boundary.

The original critical three-dimensional fixed pure-power, nonzero, unique full-mesh non-Gaussian conformal limit remains OPEN. This batch pays a quantitative even-variance lower bound on the specified original H family and identifies its exact global prior cost. It does not pay the spatial constant, the actual IRM selected response, or any outstanding continuum obligation.
