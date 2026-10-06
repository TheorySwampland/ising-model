# Rooted thermal response from the native convolution

Date: 2026-10-06. This note quantifies the rooted thermal coefficient of the [growing energy insertion](growing-energy-odd-projection.md). The new consequence is a lower bound obtained by taking a justified fixed-source IIC limit in the previously proved [finite response inequality](native-weighted-response.md#finite-four-spin-inequality), together with a positive-current-projection estimate controlling the actual finite thermal response. It is not a new finite response inequality. The complete proof passes the [fresh independent review](rooted-thermal-response-review.md).

## Statement

Work in the actual infinite-volume free critical nearest-neighbor Ising state on \(\mathbb Z^3\). Assume explicitly
\[
 c(1+|x|)^{-p}\le G(x)\le C(1+|x|)^{-p},
 \qquad 1<p\le\frac32,\qquad \chi_R=R^{3-p}.
 \tag{1}
\]
Write \(\Lambda_R=[-R,R]^3\cap\mathbb Z^3\), and count each unordered edge once. The inherited [fixed local-odd theorem](../../critical-3d-ising-conformal-limit/work/local-odd-projection.md) gives the direction-independent limits
\[
 a_e=\lim_{|x|\to\infty}
 \frac{\operatorname{Cov}_c(\sigma_0\sigma_x,\sigma_u\sigma_v)}{G(x)}
 =\frac1{\beta_c}\mathbf E_c^{0\infty}n_e-G(u-v),
 \qquad e=\{u,v\}.
 \tag{2}
\]
Here \(\mathbf P_c^{0\infty}\) is the original single-current IIC with full integer counts. It is not a parity law or a current with an independent sourceless augmentation. Every limit defining (2) is taken with the edge fixed.

Set
\[
 A(R)=\sum_{e\subset\Lambda_R}a_e,\qquad
 \lambda_R=\frac{A(R)}{\chi_R},\qquad
 Z_R=\frac1{\chi_R}\sum_{e\subset\Lambda_R}
 [\sigma_u\sigma_v-G(u-v)].
 \tag{3}
\]
The coefficient \(\lambda_R\) is exactly the fixed-observable spin-projection coefficient of \(\sigma_0Z_R\). For \(1<p<3/2\), there are constants \(c,C>0\) such that, for all sufficiently large \(R\),
\[
 \boxed{
 c\max\{R^{2-p},R^{3p-3}\}\le A(R)\le CR^{3-p},
 \qquad
 cR^{-\kappa_p}\le\lambda_R\le C,\qquad
 \kappa_p=\min\{1,6-4p\}.
 }
 \tag{4}
\]
Also,
\[
 \boxed{\displaystyle
 \limsup_{R\to\infty}\frac{A(R)}{R^p}\ge c,
 \quad\text{equivalently}\quad
 \limsup_{R\to\infty}R^{3-2p}\lambda_R\ge c.
 }
 \tag{5}
\]
The new all-scale term \(R^{3p-3}\) improves the elementary gradient lower bound only when \(p>5/4\). Equation (5) is a subsequential lower bound, not an all-scale \(R^p\) bound. At the endpoint \(p=3/2\), the corresponding conclusion is
\[
 \boxed{
 A(R)\ge\frac{cR^{3/2}}{1+\log R},
 \qquad \lambda_R\ge\frac c{1+\log R}.
 }
 \tag{6}
\]
The strict-\(p\) analytic consequence below also lower-bounds the actual response to fixed normalized heating and cooling. None of these estimates proves \(A(R)\asymp\chi_R\), a positive limit of \(\lambda_R\), energy-variance vanishing, or exclusion of a Gaussian spin limit.

## Edge estimate and gradient bound

Put \(q_e(x)=\operatorname{Cov}_c(\sigma_0\sigma_x,\sigma_u\sigma_v)/G(x)\). GKS gives \(q_e(x)\ge0\). The usual switched four-point bound is
\[
 0\le-U_4(0,x,u,v)
 \le2\min\{G(u)G(x-v),G(v)G(x-u)\}.
\]
Since the covariance is the sum of the two displayed products plus \(U_4\), and the inherited shifted-spin normalization gives \(G(x-y)/G(x)\to1\) for every fixed \(y\),
\[
 \boxed{|G(u)-G(v)|\le a_e\le G(u)+G(v).}
 \tag{7}
\]
The upper bound gives \(A(R)\le C\chi_R\).

For the lower bound, choose a small fixed \(\delta>0\) and \(cR^2\) disjoint lattice segments parallel to the first axis. Each starts at \((0,y_2,y_3)\), with \(|y_i|\le\delta R\), and ends at \((\lfloor R/2\rfloor,y_2,y_3)\). Choose \(\delta\) using the two constants in (1), so that the starting correlation exceeds the ending correlation by at least \(cR^{-p}\). Sum (7) along each segment and telescope. All segments lie in \(\Lambda_R\), proving \(A(R)\ge cR^{2-p}\). This inherited elementary bound is included to identify exactly where (4) improves it.

## Rooted convolution

The accepted [finite response inequality](native-weighted-response.md#finite-four-spin-inequality), with its [finite-free scope audit](native-response-scope-review.md), states
\[
 -U_4(a,b,c,d)\le
 G_{ab}(G_{ac}G_{ad}+G_{bc}G_{bd})
 +\sum_{e=\{u,v\}}K_e
 (G_{cu}G_{du}+G_{cv}G_{dv})
 \operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v).
 \tag{8}
\]
It retains both edge endpoints and has coefficient one for unordered edges. Its primary-source proof and finite-free extension are credited in those notes.

Take \(a=0,b=x,c=d=z\), divide by \(G(x)\), and first exhaust finite free outer volumes with \(x,z\) fixed. This gives
\[
 2G(z)\frac{G(x-z)}{G(x)}
 \le G(z)^2+G(x-z)^2
 +\beta_c\sum_{e=\{u,v\}}
 [G(z-u)^2+G(z-v)^2]q_e(x).
 \tag{9}
\]
The exhaustion is justified before taking a source to infinity: its denominator is eventually at least \(G(x)/2\), and the Lebowitz product upper bound makes the far-edge summand at most \(C_{x,z}(1+|u|)^{-4p}\). This is summable. No uniform finite-volume lower bound for arbitrary source positions is used.

The next limit needs a separate tail argument. Let \(h_s(y)=(1+|y|)^{-s}\). The two-sided power law, the triangle inequality, and nearest-neighbor comparability give
\[
 0\le q_e(x)\le
 \frac{G(u)G(x-v)+G(v)G(x-u)}{G(x)}
 \le C[h_p(u)+h_p(x-u)].
 \tag{10}
\]
For fixed \(z\), \(M\ge2|z|+4\), and \(|x-z|\ge2M\), the portion of the last sum in (9) outside \(\Lambda_M\) is bounded, for \(p<3/2\), by
\[
 C\sum_{|u|>M}h_{2p}(z-u)h_p(u)
 +C(h_{2p}*h_p)(x-z)
 \le CM^{3-3p}.
 \tag{11}
\]
The convolution estimate follows by splitting into a neighborhood of each endpoint and the remaining dyadic annuli; \(p<3\), \(2p<3\), and \(3p>3\). At \(p=3/2\), the same argument bounds (11) by \(CM^{-3/2}(1+\log M)\), which also tends to zero. Thus the source can tend to infinity on every fixed finite edge set, followed by \(M\to\infty\). The all-direction shift limit and (2) give
\[
 \boxed{
 \beta_c\sum_{e=\{u,v\}}
 [G(z-u)^2+G(z-v)^2]a_e
 \ge2G(z)-G(z)^2\ge G(z).
 }
 \tag{12}
\]
The full edge sum is retained. It converges absolutely by (7) and \(3p>3\). In particular, no growing-support IIC limit or boundary-conditioned law has entered the argument.

## Scale consequence

For \(1<p<3/2\), sum (12) over \(z\in\Lambda_r\). The left-side lower target is at least \(cr^{3-p}\). Uniformly in an edge with an endpoint within distance \(4r\), its squared-Green sum over \(\Lambda_r\) is at most \(Cr^{3-2p}\). For an edge at radius \(s>4r\), it is at most \(Cr^3s^{-2p}\). Give an edge radius \(\max\{|u|_\infty,|v|_\infty\}\), so that \(A\) is its cumulative weighted mass. Therefore
\[
 r^p\le C\left[
 A(4r)+r^{2p}\int_{(4r,\infty)}s^{-2p}\,dA(s)
 \right].
 \tag{13}
\]
This is a Stieltjes integral over actual edge masses, with no smoothing of the native law.

For any \(T\ge4r\), the portion through \(T\) is bounded by \(CA(T)\). The pointwise upper bound (7) yields
\[
 \int_{(T,\infty)}s^{-2p}\,dA(s)\le CT^{3-3p},
 \qquad
 r^p\le CA(T)+Cr^{2p}T^{3-3p}.
 \tag{14}
\]
Choose \(r=\lfloor\varepsilon T^{(3p-3)/p}\rfloor\), with a sufficiently small fixed \(\varepsilon>0\). Since \((3p-3)/p<1\), \(4r\le T\) eventually. The last term is absorbed into the left side, proving \(A(T)\ge cT^{3p-3}\). Together with the gradient estimate, this proves (4).

For (5), write \(L=\limsup_{R\to\infty}A(R)/R^p\). If \(L=\infty\), there is nothing to show. Otherwise, for every \(\varepsilon>0\), \(A(s)\le(L+\varepsilon)s^p\) for all sufficiently large \(s\). Integration by parts gives
\[
 \int_{(4r,\infty)}s^{-2p}\,dA(s)
 \le2p\int_{4r}^\infty s^{-2p-1}A(s)\,ds
 \le2(L+\varepsilon)(4r)^{-p}.
\]
Inserting this and the bound on \(A(4r)\) into (13) gives \(1\le C(L+\varepsilon)\), hence \(L\ge c\). This argument does not bound every radius from below by \(cR^p\): the far part of the positive convolution can supply the response.

At \(p=3/2\), the nearby squared-Green sum is \(C(1+\log r)\). For \(T\ge4r\), (7) bounds the remote sum, giving
\[
 cr^{3/2}
 \le C(1+\log r)A(T)+Cr^3T^{-3/2}.
 \tag{15}
\]
Set \(r=\lfloor\varepsilon T\rfloor\), with \(\varepsilon\) small enough to absorb the final term. This proves (6). The strict-\(p\) limsup statement (5) is not claimed at this endpoint.

## Actual thermal amplitude

This section assumes \(1<p<3/2\). It uses the uniform centered-current and complex insertion estimates already proved in [growing-energy-odd-projection, (12)–(17)](growing-energy-odd-projection.md#centered-count-exponential-moment), with no Gaussian premise. The endpoint is excluded because that proof uses \(2p<3\) in its energy exponential bound.

More generally, take \(0\le b_e\le B\) supported in \(\Lambda_R\), and put
\[
 Z_R(b)=\chi_R^{-1}\sum_e b_e(\sigma_u\sigma_v-G(u-v)),\qquad
 U_R(b)=\frac1{\beta_c\chi_R}\sum_e b_e[n_e-\beta_cG(u-v)],
 \qquad \lambda_R(b)=\mathbf E_c^{0\infty}U_R(b).
 \tag{16}
\]
For the genuine additive coupling perturbation \(J_e(\theta)=\beta_c+\theta b_e/\chi_R\), define
\[
 f_R(\theta)=\lim_{|x|\to\infty}
 \frac{G_{J(\theta)}(0,x)}{G_c(x)},\qquad r_R(\theta)=\log f_R(\theta).
 \tag{17}
\]
There is a common complex disk on which these limits exist analytically, \(f_R(0)=1\), and \(f_R,r_R\) and their derivatives on smaller disks are uniformly bounded.

Here are details ensuring that this is an actual thermal amplitude. Set
\[
 P_R(z,n)=
 \exp\!\left[-\frac z{\chi_R}\sum_e b_eG(u-v)\right]
 \prod_e\left(1+\frac{zb_e}{\beta_c\chi_R}\right)^{n_e},
 \quad F_R(z)=\mathbf E_c^{0\infty}P_R(z,n),
 \quad M_R(z)=E_c e^{zZ_R(b)}.
 \tag{18}
\]
The exact finite-current identity, followed by free-volume exhaustion at fixed \(R,x\), is
\[
 \mathbf E_c^{0x}P_R(\theta,n)
 =M_R(\theta)\frac{G_{J(\theta)}(0,x)}{G_c(x)}.
\]
For sufficiently small \(|z|\), the accepted modulus estimate also bounds
\(\sup_{R,x}\mathbf E_c^{0x}|P_R(z,n)|^2\): use the real profile
\(2\beta_c\log|1+zb_e/(\beta_c\chi_R)|\) in the centered-current estimate. Its centering error is \(O(\sum_e|zb_e/\chi_R|^2)=O(R^{2p-3})\). This supplies uniform integrability for local IIC convergence at each fixed \(R\). Locally uniform analytic convergence follows from the uniform bounds. No perturbed IIC is assumed.

Both \(F_R,M_R\) are uniformly bounded on a fixed disk and equal one at zero. Cauchy estimates give a smaller common disk on which both stay within \(1/4\) of one. Thus \(f_R=F_R/M_R\) and \(r_R=\log F_R-\log M_R\) are well-defined there. For real parameters in this signed interval all couplings remain positive; GKS gives \(f_R'\ge0\) and \(r_R'\ge0\). Differentiation at zero verifies
\[
 \boxed{
 f_R'(0)=r_R'(0)=\lambda_R(b),\qquad
 r_R''(0)=
 \operatorname{Var}_{\mathrm{IIC}}U_R(b)
 -\operatorname{Var}_cZ_R(b)
 -\sum_e\frac{b_e^2\,\mathbf E_c^{0\infty}n_e}
 {\beta_c^2\chi_R^2}.
 }
 \tag{19}
\]
The last term comes from differentiating the logarithm of the product in (18). Omitting it would substitute an exponential count tilt for the additive thermal path.

## Positive current projection

A finite-current argument controls the full thermal response more strongly than analyticity and monotonicity alone. Work first in a finite free graph \(H\) containing the thermal block and fixed source vertices \(a,x\), with \(G_{H,\theta}(a,x)>0\). Use the actual additive couplings \(K_e(\theta)=\beta_c+\theta b_e/\chi_R\). Independently draw \(n_1\) with source set \(a\triangle x\) and \(n_2\) with empty source set, both at these couplings. Put \(m=n_1+n_2\), \(c_e(\theta)=b_e/(\chi_RK_e(\theta))\), and
\[
 D_\theta=\sum_ec_e(\theta)(n_{1,e}-n_{2,e}),\qquad
 V_\theta(m)=\mathbf E_\theta[D_\theta\mid m]
 =\sum_ec_e(\theta)\mathbf1_{B_e(m)}\ge0,
 \tag{20}
\]
where \(B_e(m)\) means that \(m_e=1\) and \(e\) is a bridge in the support of \(m\) separating \(a,x\).

To prove the conditional identity, distinguish the \(m_e\) copies of each edge and color a copy red or blue according to its current. Conditional on \(m\), all colorings with the prescribed color-source parities have equal probability, independently of the coupling values. A copy in a cycle has mean red-minus-blue color zero, by flipping that cycle. Parallel copies form a two-edge cycle. Every remaining bridge copy separates the two total sources by cut parity and is forced red. This proves (20), including repeated source labels; when \(a=x\), no such bridge can occur.

The pair-law score and its exact derivative are
\[
\begin{split}
 S_\theta&=\sum_ec_e(\theta)m_e
 -\mathbf E_\theta\sum_ec_e(\theta)m_e,\\
 y_{H,\theta}&=\partial_\theta\log G_{H,\theta}(a,x)
 =\mathbf E_\theta D_\theta=\mathbf E_\theta V_\theta,\\
 y_{H,\theta}'&=\mathbf E_\theta[V_\theta S_\theta]
 -\mathbf E_\theta\sum_e
 \frac{b_e^2}{\chi_R^2K_e(\theta)^2}\mathbf1_{B_e(m)}.
\end{split}
\tag{21}
\]
The score uses total counts and is centered under the perturbed pair law. The explicit final term is nonnegative and at most \(C_By_{H,\theta}/\chi_R\).

Here the required exponential bound is for the positive projection itself, not for uncentered raw counts. Let \(g_H(e)\) be the original finite critical bond mean, and define
\[
 W_i=\sum_e\frac{b_e[n_{i,e}-\beta_cg_H(e)]}{\chi_RK_e(\theta)}.
\]
Then \(D_\theta=W_1-W_2\) pointwise and \(S_\theta=W_1+W_2-\mathbf E_\theta(W_1+W_2)\). The identical deterministic center cancels from the difference; it does not assert that the sourced current has zero centered mean.

The proof of the accepted all-source count bound applies in finite \(H\), with this finite critical centering, once \(G_{H,0}(a,x)\ge G_c(a-x)/2\). Its constants are uniform in \(R,a,x\); only the threshold outer volume depends on them. To transfer it to \(K(\theta)\), the single-current Radon–Nikodym density is
\[
 \frac{e^{L_\theta}}{\mathbf E_0e^{L_\theta}},
 \qquad
 L_\theta=\sum_e
 \log\!\left(1+\frac{\theta b_e}{\beta_c\chi_R}\right)
 [n_e-\beta_cg_H(e)].
\]
This centered score has profile
\(\beta_c\chi_R\log(1+\theta b_e/(\beta_c\chi_R))=O_B(|\theta|)\).
On a common sufficiently small signed interval, the critical count estimate gives
\(\mathbf E_0e^{2L_\theta}\le C_B\) and, by Jensen and its uniform first-moment bound, \(\mathbf E_0e^{L_\theta}\ge e^{-C_B}\).
The critical profile for \(W_i\) is \(\beta_cb_e/K_e(\theta)\), uniformly bounded because \(K_e(\theta)\ge\beta_c/2\). Hölder therefore gives uniformly bounded exponential moments of \(|W_i|\) under the perturbed law. Shrinking a constant \(\eta>0\) if necessary,
\[
 \mathbf E_\theta e^{\eta(|D_\theta|+|S_\theta|)}\le C_B,\qquad
 \mathbf E_\theta e^{\eta(V_\theta+|S_\theta|)}
 \le\mathbf E_\theta e^{\eta(D_\theta+|S_\theta|)}
 \le C_B.
\]
The middle inequality is conditional Jensen; \(S_\theta\) is measurable with respect to \(m\). This avoids the order-\(R^p\) mean of uncentered counts.

Consequently, for \(T\ge1\),
\(\left|\mathbf E_\theta V_\theta S_\theta\right|
\le Ty_{H,\theta}+C_Be^{-c_BT}\).
The exponential remainder follows from the joint bound on \(V_\theta,|S_\theta|\). Choose \(T\) proportional to \(\log(C_0/y_{H,\theta})\), with \(C_0\) larger than \(e\) times the uniform upper bound on \(y\). Equation (21) gives
\[
 \boxed{
 |y_{H,\theta}'|
 \le C_By_{H,\theta}\log(C_0/y_{H,\theta}),
 }
 \tag{22}
\]
where the right side is defined to be zero at \(y=0\). All constants are uniform on a common signed parameter interval.

Write \(\lambda_H=y_{H,0}\). Integrating (22), first on the finite graph, gives
\[
 C_0(\lambda_H/C_0)^{e^{C_B|\theta|}}
 \le y_{H,\theta}\le
 C_0(\lambda_H/C_0)^{e^{-C_B|\theta|}}.
 \tag{23}
\]
For \(\lambda_H=0\), the same conclusion follows by the Osgood integral criterion, or by integrating the differential inequality up to the first putative positive value; \(y\) is identically zero. Exhaust \(H\) with \(R,a,x\) fixed, and then let \(a=0\), \(|x|\to\infty\). The uniform analytic construction (17)–(18) passes the source-correlation derivatives. Thus (22)–(23) hold for \(y=r_R'\) and \(\lambda=\lambda_R(b)\). No global bridge event in an infinite IIC is identified or passed to a limit.

Combining (19), (22), and \(\mathbf E_c^{0\infty}n_e\le C\) from (2), (7), proves
\[
 \boxed{
 \left|\operatorname{Var}_{\mathrm{IIC}}U_R(b)
 -\operatorname{Var}_cZ_R(b)\right|
 \le C_B\lambda_R(b)\log(C_0/\lambda_R(b))
 +C_BR^{2p-3}.
 }
 \tag{24}
\]
This is variance agreement if \(\lambda_R(b)\to0\), not variance vanishing.

For fixed sufficiently small \(s>0\), put \(L=\log(C_0/\lambda)\ge1\). The lower bound (23) implies \(r_R'(\theta)\ge\lambda e^{-C_sL|\theta|}\) for \(|\theta|\le s\). Integrating from zero toward either sign gives
\(\min\{r_R(s),-r_R(-s)\}\ge c_s\lambda/L\).
The upper bound (23) gives
\(\sup_{|\theta|\le s}|r_R(\theta)|\le sC_0(\lambda/C_0)^{e^{-C_Bs}}\).
Since the amplitudes are uniformly bounded, these logarithmic-response estimates imply
\[
 \boxed{
 \begin{gathered}
 f_R(s)-1,\quad 1-f_R(-s)
 \ge\frac{c_s\lambda_R(b)}{\log(C_0/\lambda_R(b))},\\
 \sup_{|\theta|\le s}|f_R(\theta)-1|
 \le C_s(\lambda_R(b)/C_0)^{e^{-C_Bs}},\\
 b_e=\mathbf1_{\{e\subset\Lambda_R\}}
 \quad\Longrightarrow\quad
 \min\{f_R(s)-1,1-f_R(-s)\}
 \ge\frac{c_sR^{-\kappa_p}}{1+\log R}.
 \end{gathered}
 }
 \tag{25}
\]
The zero-amplitude case is interpreted continuously. Along any radii and nonnegative bounded profiles, \(\lambda_R(b)\to0\) if and only if \(f_R(s)\to1\) for any one fixed sufficiently small nonzero \(s\); in that case convergence is uniform on smaller signed parameter intervals.

Thus \(\lambda_R\) controls the actual far-field response to a perturbation of strength \(s/\chi_R\) in both directions. The lower bounds still decay with \(R\). They do not compare a second source at distance \(KR\), with \(K\) fixed, to the IIC limit at fixed \(R\); that order-of-limits comparison and the susceptibility-size lower bound remain unproved.
