# The averaged raw matching certificate vanishes uniformly over deterministic ordinary-walk windows

Unit **Ising 3.3.10**, 2026-10-12 UTC. Formation authors: **/root and /root/batch24_integration**. **One complete noncontributor review has returned scoped PASS without a mathematical R1, and both formation authors have actually received and accepted its entire scope.** The sole [RWM review](../msg/batch32-random-window-matching-review.md), by **/root/batch25_integration**, binds the complete mathematical initial freeze: 28,311 bytes / 374 LF, blob **a9c728d00c2eb822c4a28bdbf9acb19e60954344**, SHA256 **a2e289812fbeaee40af64c53d6f831764226049bdfa3e7a23afae66490990616**. The text-forming author's full reception was completed by 20:12:11 UTC and root's separate full reception at 20:12:30 UTC. Author receptions and this status update add zero independent votes. This manuscript preserves the actual original Ising/vacuum/FK laws. Its variance-amplitude hypothesis is additional and unproved. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Actual object, conditional hypothesis and precise optimization

The Ising model is the original zero-field, unit-coupling nearest-neighbor ferromagnet on \(\mathbb Z^3\), at the fixed finite \(\beta=\beta_c>0\), in its free-exhaustion state. At every real \(R\ge1\), keep the full Gaussian source
\[
w_R(x)=e^{-|x|_2^2/(2R^2)},\qquad
W_R=\sum_xw_R(x),\qquad
V_R=\left\langle\left(\sum_xw_R(x)\sigma_x\right)^2\right\rangle_{\beta_c}^{\rm f}>0.
\tag{RWM1}
\]
All finite deletion sets below are inserted into the actual [MCD30][MCD] certificate. Explicitly, for finite \(O\), delete all original bonds incident to \(O\), obtaining \(H\), and retain \(z=w_R\mathbf1_{O^c}\). Independently sample the **original full-graph sourceless high-temperature vacuum** \(\eta\) and a **fresh free \(q_{\rm FK}=2\) FK configuration on \(H\)**. Put \(A=\partial(\eta\cap K(O))\). Include every \(A\)-odd FK cluster, even a cluster of zero source mass; their number is finite and even. If their masses are \(a_1,\ldots,a_n\), then
\[
\mathcal C(O;w_R)
=E_\eta E_{\omega,H}\left[
2\min_{\mathcal P\ {\rm perfect\ matching\ of}\ [n]}
\sum_{\{i,j\}\in\mathcal P}a_i a_j\right],
\tag{RWM2}
\]
with zero cost when \(n=0\). Both laws are normalized separately before this product expectation. The source enters only the cluster masses. The vacuum is not the marked law \(Q_R\), and no one fixed FK law is reused for distinct deleted graphs.

MCD4–5, with exactly this source and these laws, give
\[
0\le\mathcal C(O;w_R)
\le \min\left\{V_R,\frac{C_\beta W_R^2}{1+|O|^{2/3}}\right\},
\qquad
\mathcal C(\varnothing;w_R)=0.
\tag{RWM3}
\]
The constant is uniform in the finite set's position and shape. These are bounds on one specific lower certificate of retained covariance loss, not upper bounds on the loss itself. MCD already defines the infinite Ising/vacuum/FK quantities at each fixed finite \(O\) and fixed summable source; no new exchange of those free-volume limits with \(R\) is made here.

The independent obstacle is the ordinary walk trace marginal of [NCO22][NCO]:
\(\mathbb P(\mathcal O^u\cap F=\varnothing)=e^{-u\operatorname{cap}_g(F)}\) for finite \(F\), where \(g=(-\Delta)^{-1}\) uses rate one per directed nearest-neighbor jump. Capacity is the reciprocal minimum \(g\)-energy of a **nonnegative probability charge**, with empty capacity zero. Sections 2 and 5 below reconstruct the finite equilibrium and Poisson normalization used. No common trajectory process for all \(u\) is assumed.

Fix \(\alpha>0\). For a real radius \(N\ge1\), let the window be either of the two nested families
\(Q_N=\{x:|x|_\infty\le N\}\) or \(B_N=\{x:|x|_2\le N\}\), centered at the fixed origin. Write \(A_N\) for the chosen family and \(O_{R,N}=\mathcal O^{\alpha/R}\cap A_N\). The two families are treated with common constants below. A fixed lattice translation has the same proof.

Assume, additionally, that there are fixed constants
\[
a_0>0,\qquad 1\le q<\frac43,\qquad R_0<\infty,
\qquad
V_R\ge a_0R^{6-q}\quad\text{for every real }R\ge R_0.
\tag{RWM4}
\]
The exponent \(q\) in RWM4 is an amplitude parameter, not the FK cluster parameter. In particular \(q=1\) is the extra smeared-variance hypothesis \(V_R\ge a_0R^5\). Neither that special case nor any other instance of RWM4 is proved in this manuscript.

The conditional conclusion is
\[
\boxed{\quad
\lim_{\substack{R\to\infty\\R\ {\rm real}}}
\max_{A\in\{Q,B\}}\ \sup_{N\ge1}
\frac{\mathbb E_{\mathcal O}\mathcal C(O_{R,N};w_R)}{V_R}=0.
\quad}
\tag{RWM5}
\]
The supremum is **outside** the obstacle expectation. It permits each deterministic radius to depend on \(R\); it does not take the expectation of a sample-wise optimal radius, choose a window after seeing the obstacle, or optimize over arbitrary shapes. No upper bound on the actual retained response is asserted.

## 2. Coarse ordinary capacity bounds and an exact shell identity

Let \(L=-\Delta\) on the full lattice. Its Fourier symbol and the ordinary heat kernel are
\[
a(\xi)=2\sum_{j=1}^3(1-\cos\xi_j),\qquad
p_t(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}e^{-ta(\xi)}e^{i\xi\cdot x}\,d\xi,
\qquad g(x)=\int_0^\infty p_t(x)\,dt.
\tag{RWM6}
\]
The walk's three coordinates are independent differences of rate-one Poisson processes. Since \(a(\xi)\ge c|\xi|_2^2\) throughout the torus, the integral gives
\[
0\le p_t(x)\le p_t(0)\le C(1+t)^{-3/2},\qquad
g(0)<\infty,\qquad
\widehat g(\xi)=a(\xi)^{-1}.
\tag{RWM7}
\]
The bound on \(|p_t(x)|\) follows by taking the absolute value of the positive Fourier integrand; nonnegativity follows from the walk law. The multiplier \(a^{-1}\) is integrable in dimension three. Its energy is strictly positive for every nonzero finitely supported real charge, because its Fourier polynomial is nonzero on a set of positive measure.

For a finitely supported real \(f\), put
\(\mathscr E(f)=\langle f,Lf\rangle=\sum_{\{x,y\}\in E}(f(x)-f(y))^2\), counting unordered bonds once. If \(f=1\) on \(A_N\) and \(\mu\) is any probability charge supported there, Parseval and weighted Cauchy–Schwarz imply
\[
1=|\langle\mu,f\rangle|^2
\le \langle\mu,g\mu\rangle\,\mathscr E(f).
\tag{RWM8}
\]
One may take \(f(x)=[1-\operatorname{dist}_\infty(x,Q_N)/N]_+\). It equals one on either \(A_N\), has support in a cube of radius at most \(2N+1\), and changes by at most \(1/N\) across a bond. Thus \(\mathscr E(f)\le CN\). Taking the infimum over the permitted charges in RWM8 proves \(\operatorname{cap}_g(A_N)\le CN\). No unproved infinite-volume Dirichlet variational equivalence is needed for this upper bound.

Conversely let \(\mu\) be the uniform probability on \(A_N\), whose cardinality is at least \(cN^3\) for either family and every \(N\ge1\), after adjusting a constant at small radii. Fourier contraction in \(\ell^2\) and RWM7 give
\(\langle\mu,P_t\mu\rangle\le\min\{|A_N|^{-1},C(1+t)^{-3/2}\}\).
Integrating the first bound up to \(N^2\) and the second thereafter bounds its \(g\)-energy by \(C/N\). Hence
\[
cN\le\operatorname{cap}_g(A_N)\le CN,\qquad N\ge1.
\tag{RWM9}
\]
These are only comparison bounds. No capacity scaling limit or leading coefficient of \(g(x)\) has been invoked.

We also need the potential-theoretic normalization. In a finite containing set \(U\), put \(g_U=L_U^{-1}\), where \(L_U\) has diagonal six and off-diagonal \(-1\) on internal nearest-neighbor bonds, retaining killing at exits. For nonempty finite \(F\subset U\), let \(h_{F,U}(x)=P_x(H_F<\tau_U)\), with hitting at time zero allowed. This function equals one on \(F\), zero outside \(U\), and is harmonic elsewhere in \(U\). Consequently \(e_{F,U}=L_Uh_{F,U}\) is nonnegative and supported on \(F\), and
\[
h_{F,U}=g_Ue_{F,U},\qquad
\operatorname{cap}_{g_U}(F)=\sum_{x\in F}e_{F,U}(x).
\tag{RWM10}
\]
To check the second equality with the nonnegative-charge convention, set \(c_F=\sum e_{F,U}=e_{F,U}^{\mathsf T}g_Ue_{F,U}>0\). The charge \(e_{F,U}/c_F\) has energy \(1/c_F\). For any other probability charge \(\mu\), \(1=(\mu^{\mathsf T}g_Ue_{F,U})^2\le(\mu^{\mathsf T}g_U\mu)c_F\). This is the operative NCO25 argument.

As boxes \(U\) increase, \(g_U\uparrow g\) entrywise. On a fixed finite \(F\) the convergence is uniform, so the minimum energies converge and \(\operatorname{cap}_{g_U}(F)\downarrow\operatorname{cap}_g(F)\). Also \(h_{F,U}\uparrow h_F=P_x(H_F<\infty)\); the finite neighbor formula for \(L_Uh_{F,U}\) gives a nonnegative limit \(e_F\), supported on \(F\). Passing the finite sums in RWM10 shows \(h_F=ge_F\) and \(\sum e_F=\operatorname{cap}_g(F)\).

For finite nonempty \(F\subset G\), symmetry and the fact that \(h_G=1\) on \(F\) now give the exact identity
\[
\begin{split}
\operatorname{cap}_g(G)-\operatorname{cap}_g(F)
&=\sum_{x\in G}e_G(x)[1-h_F(x)]\\
&=\sum_{x\in G}e_G(x)P_x(H_F=\infty).
\end{split}
\tag{RWM11}
\]
Indeed, \(\sum_x e_G(x)h_F(x)=\sum_y e_F(y)h_G(y)=\operatorname{cap}_g(F)\). All sums in that argument are finite. This retains the rate-one capacity normalization without an unspecified factor of six.

## 3. An elementary boundary hitting estimate for cubes and balls

For a finite nonempty \(F\), write \(d_F(x)=\min_{y\in F}|x-y|_\infty\). On lattice vertices this distance is integer-valued and changes by at most one under a nearest-neighbor jump.

First fix an integer \(s\ge1\), a real \(n\ge100000s\), and either \(F=Q_n\) or \(F=B_n\). Start the continuous-time ordinary walk at \(x\notin F\) with \(d_F(x)\le s\), and set \(T=8s^2\). For a single coordinate increment \(Y_t\), the Poisson representation gives
\[
E Y_T^2=2T=16s^2,\qquad
E Y_T^4=12T^2+2T\le784s^4.
\tag{RWM12}
\]
Writing \(Z=Y_T^2\), Cauchy–Schwarz and \(E[Z;Z\ge4s^2]\ge12s^2\) give \(P(|Y_T|\ge2s)\ge144/784=9/49\). By symmetry, the probability of a displacement at least \(2s\) in either prescribed sign is at least \(9/98\). The square-martingale maximal inequality gives
\(P(\sup_{0\le t\le T}|Y_t|\ge100s)\le16/10000\).
For example this follows by stopping at the first such crossing and using the conditional expectation of \(Y_T^2\) after that bounded stopping time.

Choose the prescribed sign in each coordinate to point toward zero, taking the negative sign if that starting coordinate is zero. Independence of the three coordinate processes therefore gives an event of probability at least
\[
p_0=12^{-3}>0
\tag{RWM13}
\]
on which every coordinate moves at least \(2s\) in its prescribed direction by \(T\), while its entire displacement has absolute value at most \(100s\). The one-coordinate probability exceeds \(1/12\), since \(9/98-16/10000>1/12\).

For a cube, \(|x_j|\le n+s\), so on this event every final coordinate lies in \([-n,n]\): its inward motion is at least \(2s\), and any overshoot across zero is at most \(100s\le n\). For a ball, let \(r=|x|_2\). A closest point of \(F\) shows \(n<r\le n+\sqrt3s\). Writing the three final inward displacement magnitudes as \(d_j\in[2s,100s]\), we get
\[
\begin{split}
|X_T|_2^2
&\le r^2-4s\sum_j|x_j|+30000s^2\\
&\le n^2-(4-2\sqrt3)ns+30003s^2
\le n^2.
\end{split}
\tag{RWM14}
\]
For the middle bound use \(r^2\le(n+\sqrt3s)^2\) and \(\sum_j|x_j|\ge r>n\). The last inequality follows from \(4-2\sqrt3>1/2\) and \(n\ge100000s\). Thus in both families the walk has hit \(F\) by \(T\), and throughout this event its distance from \(F\) is at most \(s+100s=101s\). If \(\sigma_a=\inf\{t:d_F(X_t)\ge a\}\), then
\[
P_x(H_F<\sigma_{102s})\ge p_0
\quad\text{whenever }d_F(x)\le s,\ n\ge100000s.
\tag{RWM15}
\]
The assertion is also true if \(x\in F\), by hitting at time zero.

Now suppose \(d_F(x)\le h\), let \(s_0=\lceil\max(h,1)\rceil\), and set \(s_j=102^js_0\). Before hitting \(F\), the first visit to \(\{d_F\ge s_j\}\) has distance exactly \(s_j\); integer nearest-neighbor increments cause no overshoot. At every stage with \(100000s_j\le n\), RWM15 and the strong Markov property give probability at most \(1-p_0\) of reaching the next distance level before hitting \(F\).

On the event of never hitting \(F\), all these finitely many distance levels are reached almost surely: a nearest-neighbor walk exits any fixed finite set almost surely. The latter fact follows, for example, from a positive chance, uniformly over a finite set of starting states, to follow an exiting finite path in a fixed finite number of jumps, followed by iteration. Consequently
\[
P_x(H_{A_n}=\infty)
\le C\left(\frac{h+1}{n}\right)^\eta,\qquad
\eta=\frac{-\log(1-p_0)}{\log102}>0,
\qquad d_{A_n}(x)\le h.
\tag{RWM16}
\]
If there is no usable stage, the constant makes the right side at least one. Otherwise the number of stages is \(\lfloor\log_{102}(n/(100000s_0))\rfloor+1\), which gives the displayed bound directly. The exponent is deliberately not optimized.

For \(0<\varepsilon\le1/2\), put \(n=(1-\varepsilon)N\). A point of \(Q_N\) has integer distance at most \(N-n+1\) from \(Q_n\). For a ball and \(n\ge2\), if \(x\in B_N\setminus B_n\), round \((n-2)x/|x|_2\) to a nearest lattice point \(y\). The rounding error has Euclidean norm at most \(\sqrt3/2<1\), so \(y\in B_n\) and \(|x-y|_\infty\le N-n+3\). Apply RWM16 with this bound, then RWM11 and the upper bound in RWM9. For either family and \(N\ge4\),
\[
0\le
\operatorname{cap}_g(A_N)-
\operatorname{cap}_g(A_{(1-\varepsilon)N})
\le CN(\varepsilon+N^{-1})^\eta.
\tag{RWM17}
\]
This proves the needed quantitative shell continuity from elementary walk moments and Markov stopping. It uses neither a spatial Green main term nor a continuum capacity asymptotic.

## 4. A high-probability range from an inner window to an outer window

Fix, once the exponent \(q\) in RWM4 is fixed,
\[
\frac{3q}{2}<r<b<2,\qquad
m_N=\lfloor N^b\rfloor,\qquad
\ell_N=\left\lfloor\frac12N^{b-r}\right\rfloor.
\tag{RWM18}
\]
All following estimates are for sufficiently large \(N\), so \(\ell_N\ge1\). Let \(Y_j\) be the embedded discrete-time ordinary nearest-neighbor walk. Start it at any point of \(A_{(1-\varepsilon)N}\), with \(0<\varepsilon\le1/2\), and let \(\tau_N\) be its first exit from \(A_N\).

If exit occurs by step \(m_N\), the displacement from the starting point has reached Euclidean norm at least \(\varepsilon N\), for either family. The martingale \(Y_j-Y_0\) has \(E|Y_{m_N}-Y_0|_2^2=m_N\). The same stopping argument for its squared norm yields
\[
P(\tau_N\le m_N)\le \frac{m_N}{\varepsilon^2N^2}.
\tag{RWM19}
\]
This controls an early exit probability, not merely a mean exit time.

Let \(\varrho\in(0,1)\) be the full-space embedded walk's probability of returning to its starting site after its first step. Transience follows from RWM7. The successive return Markov property makes the total number of visits to a starting site geometric, with
\(P(L_\infty\ge j)=\varrho^{j-1}\).
The normalization is compatible with the continuous-time Green function: \(g(0)=1/[6(1-\varrho)]\), since each visit has mean holding time \(1/6\). We use only \(\varrho<1\).

If some site appears more than \(\ell_N\) times among \(Y_0,\ldots,Y_{m_N}\), consider its first visit. From that time the number of subsequent visits, including the current one, has the stated geometric tail. A union bound over the at most \(m_N+1\) possible first-visit times gives the conservative bound
\[
P\!\left(\max_z\sum_{j=0}^{m_N}\mathbf1_{\{Y_j=z\}}>\ell_N\right)
\le (m_N+1)\varrho^{\ell_N-1}.
\tag{RWM20}
\]
No independence between different sites is asserted.

If neither bad event in RWM19–20 occurs, all these visited sites belong to \(A_N\) and their number is at least
\((m_N+1)/\ell_N\ge2N^r\), hence at least \(N^r\). Define
\[
b_N(\varepsilon)=
\min\left\{1,\frac{m_N}{\varepsilon^2N^2}
+ (m_N+1)\varrho^{\ell_N-1}\right\}.
\tag{RWM21}
\]
Uniformly in every starting point of the inner window,
\[
P(\text{at least }N^r\text{ distinct sites are visited in }A_N
\text{ during the first }m_N\text{ steps before exit})
\ge1-b_N(\varepsilon).
\tag{RWM22}
\]
For every fixed \(\varepsilon>0\), \(\sup_{N\ge M}b_N(\varepsilon)\to0\) as \(M\to\infty\): the first term is at most \(\varepsilon^{-2}N^{b-2}\), and the second is bounded by a polynomial times \(\exp(-cN^{b-r})\). Holding times do not affect this range statement. No expected-range calculation is substituted for this probability estimate.

## 5. Actual finite out-flux, good-hit thinning and the obstacle limit

Fix \(N,\varepsilon\), put \(K=A_{(1-\varepsilon)N}\), and choose a finite outer cube \(U\) containing \(Q_{N+m_N+2}\). Use precisely NCO's finite ordinary-walk construction: for every \(x\in U\), independently sample a Poisson number of walks of mean \(u\,d_U^{\rm out}(x)\), where \(d_U^{\rm out}(x)\) counts original nearest neighbors outside \(U\). Each walk starts at \(x\) and stops upon its first exit from \(U\). Denote the union of their traces before exit by \(\mathcal O_U^u\).

For finite \(F\subset U\), Poisson thinning, \(d_U^{\rm out}=L_U1\), symmetry and RWM10 give
\[
\sum_{x\in U}d_U^{\rm out}(x)P_x(H_F<\tau_U)
=\langle L_U1,g_Ue_{F,U}\rangle
=\operatorname{cap}_{g_U}(F),
\qquad
P(\mathcal O_U^u\cap F=\varnothing)
=e^{-u\operatorname{cap}_{g_U}(F)}.
\tag{RWM23}
\]
Thus the count of trajectories hitting \(F\) is Poisson with this **unnormalized intensity** multiplied by \(u\). In particular there is no replacement by a probability on nonempty traces and no missing factor of six.

Call a trajectory good if it hits \(K\) and, after its first hit, its first \(m_N\) embedded steps stay in \(A_N\) and visit at least \(N^r\) distinct sites there. The strong Markov property at first entrance into \(K\), and the pointwise-in-start estimate RWM22, give its conditional success probability at least \(1-b_N(\varepsilon)\). The choice of \(U\) ensures that none of these first \(m_N\) steps after entrance can be killed by \(U\); they have the actual unrestricted ordinary-walk forward law during this finite segment. An entrance distribution need not be postulated or changed.

Poisson thinning makes the good count Poisson with a mean \(\Lambda_{\rm good}\) satisfying
\[
u\operatorname{cap}_{g_U}(K)(1-b_N(\varepsilon))
\le\Lambda_{\rm good}
\le u\operatorname{cap}_{g_U}(K).
\tag{RWM24}
\]
Every good trajectory contributes at least \(N^r\) sites to the union inside \(A_N\), regardless of all other trajectories or earlier parts of that same trajectory.

If \(0<|\mathcal O_U^u\cap A_N|<N^r\), there is a trajectory hitting \(A_N\) but no good trajectory. The event of no hit on \(A_N\) is contained in the event of no good trajectory. Subtracting these two probabilities, using their actual Poisson means, proves
\[
\begin{split}
P(0<|\mathcal O_U^u\cap A_N|<N^r)
&\le e^{-u\operatorname{cap}_{g_U}(K)(1-b_N(\varepsilon))}
     -e^{-u\operatorname{cap}_{g_U}(A_N)},\\
P(|\mathcal O_U^u\cap A_N|<N^r)
&\le e^{-u\operatorname{cap}_{g_U}(K)(1-b_N(\varepsilon))}.
\end{split}
\tag{RWM25}
\]
The difference on the first line is nonnegative since \(K\subset A_N\) and \(0\le b_N\le1\).

Now keep \(u,N,\varepsilon,m_N\) fixed and let \(U\uparrow\mathbb Z^3\). For every subset \(F\subset A_N\), RWM23 and the finite-set capacity limit give the limiting avoidance probability \(e^{-u\operatorname{cap}_g(F)}\). Inclusion–exclusion determines all binary probabilities on the fixed finite window, so this is exactly the actual ordinary trace marginal used in NCO. Cardinality events in RWM25 are functions of that finite binary record, hence
\[
\begin{split}
P(0<|\mathcal O^u\cap A_N|<N^r)
&\le e^{-u\operatorname{cap}_g(K)(1-b_N(\varepsilon))}
     -e^{-u\operatorname{cap}_g(A_N)},\\
P(|\mathcal O^u\cap A_N|<N^r)
&\le e^{-u\operatorname{cap}_g(K)(1-b_N(\varepsilon))}.
\end{split}
\tag{RWM26}
\]
This passage asserts no new whole-trajectory limiting construction. Only the finite segment's actual forward law was needed before the limit, and only the finite obstacle record is passed. A global subset marginal with the displayed avoidance probabilities already exists by NCO's consistent finite-window construction; using its nested restrictions at a fixed \(u\) below is legitimate.

## 6. Uniform optimization over the three deterministic window ranges

The one-dimensional Gaussian integral and the product of the three coordinate sums give \(W_R\le CR^3\) for every real \(R\ge1\). Under RWM4, enlarge a constant \(K_0\ge1\) depending on the fixed \(\beta_c,a_0\) so that RWM3 gives the decreasing envelope
\[
\frac{\mathcal C(O;w_R)}{V_R}\le
\Phi_R(|O|),\qquad
\Phi_R(v)=\min\left\{1,\frac{K_0R^q}{1+v^{2/3}}\right\},
\quad v\ge0,\qquad \Phi_R(0)=1.
\tag{RWM27}
\]
Keep separately the exact zero value of the certificate when \(O=\varnothing\). The artificial value \(\Phi_R(0)=1\) is used only as an upper envelope in the large-window comparison.

Set \(u_R=\alpha/R\) and
\(F_R(N)=\mathbb E_{\mathcal O}\mathcal C(\mathcal O^{u_R}\cap A_N;w_R)/V_R\).
Fix \(0<\delta<1<T<\infty\) and \(0<\varepsilon\le1/2\) before taking \(R\to\infty\).

For \(1\le N\le\delta R\), the zero empty-set certificate and RWM9 imply
\[
F_R(N)\le P(\mathcal O^{u_R}\cap A_N\ne\varnothing)
\le u_R\operatorname{cap}_g(A_N)
\le C\alpha\delta.
\tag{RWM28}
\]

For \(\delta R<N<TR\), separate the positive-small-trace event from \(|O|\ge N^r\). The first line of RWM26 and the elementary inequality \(e^{-a}-e^{-b}\le b-a\) for \(0\le a\le b\) give
\[
\begin{split}
F_R(N)
&\le \frac{\alpha}{R}
\left[\operatorname{cap}_g(A_N)-\operatorname{cap}_g(K)
      +b_N(\varepsilon)\operatorname{cap}_g(K)\right]
     +\frac{K_0R^q}{N^{2r/3}}\\
&\le C\frac{\alpha N}{R}
 \left[(\varepsilon+N^{-1})^\eta+b_N(\varepsilon)\right]
 +\frac{K_0R^q}{N^{2r/3}}.
\end{split}
\tag{RWM29}
\]
For all sufficiently large \(R\), these windows have \(N\ge4\), so RWM17 applies. Since \(q-2r/3<0\), the last term tends uniformly to zero over this range. RWM21 is uniform for \(N\ge\delta R\). Thus, for either family,
\[
\limsup_{\substack{R\to\infty\\R\ {\rm real}}}
\sup_{\delta R<N<TR}F_R(N)
\le C\alpha T\varepsilon^\eta.
\tag{RWM30}
\]

For \(N\ge TR\), use nested restrictions of the same obstacle marginal at the fixed level \(u_R\):
\(|\mathcal O^{u_R}\cap A_N|\ge|\mathcal O^{u_R}\cap A_{TR}|\).
The decreasing envelope RWM27, rather than an unproved monotonicity of \(\mathcal C\), gives
\[
\begin{split}
\sup_{N\ge TR}F_R(N)
&\le E\Phi_R(|\mathcal O^{u_R}\cap A_{TR}|)\\
&\le P(|\mathcal O^{u_R}\cap A_{TR}|<(TR)^r)
     +\frac{K_0R^q}{(TR)^{2r/3}}\\
&\le \exp\!\left[-\frac{\alpha}{R}
\operatorname{cap}_g(A_{TR/2})(1-b_{TR}(1/2))\right]
     +\frac{K_0R^q}{(TR)^{2r/3}}.
\end{split}
\tag{RWM31}
\]
The last line is the second bound in RWM26 with outer radius \(TR\) and half-radius inner window. By RWM9 and \(b_{TR}(1/2)\to0\), the limsup is at most \(e^{-c\alpha T}\), after fixing a positive absolute constant \(c\). This argument explicitly includes the possibility that the comparison window is empty.

The constants in the capacity, boundary and range estimates can be chosen for both families simultaneously. Combining the three ranges yields
\[
\limsup_{\substack{R\to\infty\\R\ {\rm real}}}
\max_{A\in\{Q,B\}}\sup_{N\ge1}F_R(N)
\le C\alpha\delta+C\alpha T\varepsilon^\eta+e^{-c\alpha T}.
\tag{RWM32}
\]
First let \(\varepsilon\downarrow0\) at fixed \(\delta,T\), then \(\delta\downarrow0\), and finally \(T\uparrow\infty\). Nonnegativity proves RWM5. At no stage does an auxiliary parameter depend on an unverified convergence rate. The finite out-flux volume was already sent to infinity at each fixed \(R,N,m_N\), before this all-real-\(R\) analysis.

## 7. What this excludes, and what it leaves unpaid

Under the additional variance lower bound RWM4, no deterministic choice of a centered cube or Euclidean-ball radius can keep this **averaged raw original-vacuum/fresh-FK minimum-matching certificate** at a fixed positive fraction of \(V_R\) at ordinary intensity \(\alpha/R\). Both a small window's low hit probability and a sufficiently deep walk excursion's large range are paid by actual probabilities; a first moment of obstacle size is not used as a high-probability substitute.

The same theorem includes the \(V_R\ge a_0R^5\) special case, and permits the weaker exponents \(V_R\ge a_0R^{6-q}\) for individually fixed \(1<q<4/3\). Those hypotheses remain unproved for the actual critical source. The restriction \(q<4/3\) pays the choice \(3q/2<r<b<2\); failure of that choice at the endpoint is not a proof that any endpoint theorem is false.

The result is not \(\mathbb E[\sup_N\mathcal C(O_{R,N};w_R)]/V_R\to0\), and gives no adaptive-window, arbitrary-shape or general matching-functional exclusion. It does not bound the actual retained covariance loss or ORM response measure from above; it does not control the full sum of sequential edge-restoration terms on current-domain laws. No obstacle is replaced by iid deletion, no vacuum is resampled with source bias, and no native weighted-capacity amplitude, actual macroscopic response lower bound, Ising critical exponent or conformal field statement follows.

## 8. Direct sources, formation and review boundary

The two direct mathematical sources have equal evidentiary status with every other unit. Their exact hypotheses and proved content, not their batch numbers, authors or review labels, are used.

| Direct source | Fixed identity | This text-forming author's actual reading and adopted scope |
|---|---|---|
| [NCO22][NCO] | Commit 70b71b85b207307ffb5df0e468de5aba52c4839e; 37,756 bytes / 462 LF; blob bf5f42cc22f1237ab6aac4946ca192d583b8768f; SHA256 ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a. | /root/batch24_integration freshly read LF1–67, LF245–317 and LF435–462, 168 LF total, and checked the complete identity. Adopted: the rate-one ordinary probe, NCO23–26 finite killed equilibrium/out-flux construction, and fixed-window limiting marginal. Native-current/observer estimates are not premises. This is not a new complete 462-LF audit. Root separately recorded a fresh LF251–311 read, retaining its previous complete NCO reading. |
| [MCD30][MCD] | Commit c436a282bd67687ab5ae9d507c321c206772d59b; 23,582 bytes / 288 LF; blob f85340acad4ebf91fbdb71777301c64b0db878b1; SHA256 a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97. | /root/batch24_integration previously actually read all 288 LF and its sole 135-LF review during batch30 navigation preparation. The new reads here are LF1–82 and LF219–288, 152 LF, with exact identity verified. Adopted: the exact MCD1–3 object, MCD4–5 deterministic upper bounds, and their fixed-finite-obstacle/full-source scope. Root's earlier MCD review is a source role, not a new independent vote on this joint manuscript. No fresh full PM36 or ancestral review is claimed. |

The finite potential identities are reconstructed above; the heat bounds, Fourier capacity comparison, moment-based boundary hitting, shell estimate, high-probability range bound, finite good-hit thinning and uniform-window limit are written out. No spatial Green leading coefficient, continuum capacity limit, printed full interlacement trajectory construction, numerical simulation, enumeration or symbolic checker is mathematical evidence here. No new external primary-paper fetch or complete primary-proof audit was performed for this formation.

Root supplied the uniform-window research route, the extended amplitude range \(1\le q<4/3\), the general \(r,b\) range parameters, the finite good-hit Poisson shortcut, the Fourier Cauchy–Schwarz capacity upper comparison and quantifier restrictions. /root/batch24_integration supplied the independent-coordinate second/fourth-moment boundary hitting argument, its integer-distance iteration and ball extension, the uniform-charge capacity lower proof, and this complete derivation and integration. Both authors contributed mathematical formation; neither can be counted as this manuscript's independent reviewer.

**Adopted after the sole complete noncontributor review and actual complete reception by both formation authors.** The reviewer independently checked every initial-freeze section and RWM1–32, with scoped PASS and no mathematical R1. The exact review is 26,345 bytes / 186 LF, blob **1337c0916d7813da43c95fcd3bd865a6f088be29**, SHA256 **edcebe1f484b8810a15ab922dd6efb90e5e2c42530a11bb47b23b2b8b157001a**; both authors actually read all Sections 1–12 and the complete 169-LF handoff before accepting. Only this paragraph and the opening status paragraph differ from the reviewed initial freeze, by exact reversible replacement. The [batch32 source ledger](../input/batch32-source.json) retains the initial/final identities, both status strings and actual reading depths. Earlier LOR/IT/IID/MCD/source reviews, both author receptions and all integration checks add zero votes to this one RWM review. Postfreeze all-translation and finite-union suggestions are not adopted here. No batch32 publication is pre-recorded. No other unit or previously frozen mathematical main is edited. The original fixed-pure-power, all-real-mesh field and Schwartz-moment limit, non-Gaussianity, complete scalar OS including clustering, smooth separated correlators and full finite-image Möbius/SCT covariance remain OPEN.

[NCO]: https://github.com/TheorySwampland/ising-model/blob/70b71b85b207307ffb5df0e468de5aba52c4839e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/native-capacity-next.md
[MCD]: https://github.com/TheorySwampland/ising-model/blob/c436a282bd67687ab5ae9d507c321c206772d59b/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/matching-certificate-decay.md
