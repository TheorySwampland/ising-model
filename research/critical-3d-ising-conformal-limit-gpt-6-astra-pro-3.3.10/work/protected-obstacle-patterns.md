# Conditional local composition of actual ordinary obstacles and protected mixed plaquettes

Unit **Ising 3.3.10**, batch **35**, 2026-10-12 UTC. **Adopted after one complete noncontributor independent review: scoped PASS; zero mathematical R1. Publication pending.** Main continuation and completed text: **/root/protected_patterns_continuation**. Earlier formation and continuing mathematical contributions: **/root/batch25_integration**, **/root**, and **/root/batch25_integration/boundary_range_probe**. None is this manuscript's independent reviewer. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Actual ordinary law and the local-composition result

Let \(g=(-\Delta)^{-1}\) be the Green kernel of the ordinary walk on \(\mathbb Z^3\), with jump rate one along each directed nearest-neighbor bond and total rate six. Capacity is the reciprocal minimum \(g\)-energy of a nonnegative probability charge; the empty set has zero capacity. Use the actual independent obstacle marginal
\[
 P(\mathcal O^u\cap A=\varnothing)=e^{-u\operatorname{cap}_g(A)}
 \quad(A\subset\mathbb Z^3\text{ finite}),\quad u\ge0.
 \tag{POP1}
\]
This is the ordinary probe constructed from finite Poisson out-flux walks in NCO22. It is not iid deletion. A common trajectory process for all levels is unnecessary.

Fix a finite nonempty pattern \(B\subset\mathbb Z^3\setminus\{0\}\), put \(F=B\cup\{0\}\), \(S=\{0\}\), and write
\[
 c_A=\operatorname{cap}_g(A),\quad
 \gamma=g(0),\quad c_S=\gamma^{-1},\quad
 \kappa_B=c_F-c_B.
 \tag{POP2}
\]
Assume \(\kappa_B>0\). This strictness is a real restriction, checked below for the concrete mixed-plaquette pattern. Define the actual whole-space statistics
\[
 X_x^B=\mathbf1_{\{x\in\mathcal O^u,\ (x+B)\cap\mathcal O^u=\varnothing\}},
 \qquad Y_x=\mathbf1_{\{x\in\mathcal O^u\}}.
 \tag{POP3}
\]
Let \(A_N\) be either \(Q_N=\{|x|_\infty\le N\}\) or \(B_N=\{|x|_2\le N\}\), centered at the origin for every real \(N\ge1\). Distinguish the window notation \(B_N\) from the fixed finite pattern \(B\). Set
\[
 X_N^B=\sum_{x\in A_N}X_x^B,\qquad
 Y_N=\sum_{x\in A_N}Y_x=|\mathcal O^u\cap A_N|,\qquad
 d_B=\gamma\kappa_B>0.
 \tag{POP4}
\]
The main result is the following **unconditional statement about the ordinary obstacle law**, with no Ising variance-amplitude hypothesis. For every fixed \(\alpha>0\), \(0<\delta<T<\infty\), and \(h>0\),
\[
 \boxed{\ 
 \lim_{R\to\infty,\ R\ {\rm real}}
 \max_{A\in\{Q,B\}}\sup_{\delta R\le N\le TR}
 P\left(Y_N>0,\ \left|\frac{X_N^B}{Y_N}-d_B\right|>h\right)=0,
 \qquad u=\alpha/R.\ }
 \tag{POP5}
\]
The ratio is evaluated only on \(Y_N>0\). The conditional probabilities given \(Y_N>0\) also tend uniformly to zero, because the hit probability is bounded below on this radius interval. The supremum is outside the probability, so the statement concerns deterministic radii; it is not a pathwise choice of the first hit radius.

A useful consequence, also proved below, is that for every \(0<r<2\),
\[
 \lim_{R\to\infty,\ R\ {\rm real}}
 \max_A\sup_{\delta R\le N\le TR}
 P(0<Y_N,\ X_N^B<N^r)=0.
 \tag{POP6}
\]
Only fixed finite patterns with their own positive \(\kappa_B\) are covered; no uniform statement for growing patterns or for every finite pattern is asserted.

For \(B_{\rm mix}=\{e_1,e_1+e_2\}\), every protected occupied center supplies a distinct mixed elementary plaquette for vertex deletion, with a globally vacant retained edge. Section 6 proves the resulting high-probability lower bound for the mixed-plaquette count. No macroscopic Ising response conclusion is drawn from this local geometry alone.

## 2. Full quantitative Green differences and actual capacity matrices

The ordinary symbol and Fourier representation are
\[
 a(\xi)=2\sum_{j=1}^3(1-\cos\xi_j),\qquad
 g(x)=(2\pi)^{-3}\int_{[-\pi,\pi]^3}a(\xi)^{-1}e^{i\xi\cdot x}\,d\xi.
 \tag{POP7}
\]
The positive continuous-time heat kernel gives \(g\ge0\) and \(g(0)<\infty\): its diagonal is bounded by \(C(1+t)^{-3/2}\) using \(a(\xi)\ge c|\xi|^2\) on the torus. The integrability of \(a^{-1}\), and its strict positivity away from its only zero, make every finite \(g\)-matrix strictly positive definite.

The needed spatial estimates are
\[
 |g(x)|\le\frac{C}{1+|x|},\qquad
 |g(x+v)-g(x)|\le\frac{C_v}{(1+|x|)^2}
 \quad(v\in\mathbb Z^3\text{ fixed}).
 \tag{POP8}
\]
Here is a complete Fourier proof, without a spatial Green leading coefficient. Choose a smooth cutoff \(\chi\), supported strictly inside the torus and equal to one near zero. Put
\(\chi_j(\xi)=\chi(2^j\xi)-\chi(2^{j+1}\xi)\), with annular scale \(\lambda_j=2^{-j}\). Then, away from the measure-zero origin,
\[
 a^{-1}=(1-\chi)a^{-1}+\sum_{j\ge0}\chi_j a^{-1}.
 \tag{POP9}
\]
The annular supports have volume \(O(\lambda_j^3)\). The quadratic zero of \(a\), the fixed cutoff and differentiation give, for each needed integer \(k\ge0\) and coordinate \(\ell\),
\[
 \|\partial_\ell^k(\chi_j/a)\|_1\le C_k\lambda_j^{1-k},\qquad
 \|\partial_\ell^k((e^{iv\cdot\xi}-1)\chi_j/a)\|_1
 \le C_{v,k}\lambda_j^{2-k}.
 \tag{POP10}
\]
Indeed \(a^{-1}=O(\lambda_j^{-2})\) and its \(k\)-th derivatives are \(O(\lambda_j^{-2-k})\) on the annulus. The extra factor is \(O_v(\lambda_j)\); its higher derivatives obey the compatible \(O_{v,k}(\lambda_j^{1-k})\) bound for \(k\ge1\). Product differentiation and the annular volume prove both displayed \(L^1\) bounds.

For \(n=|x|_\infty\ge1\), take a coordinate with \(|x_\ell|=n\). Integrate by parts twice for the first multiplier and three times for the shifted multiplier. Their annular Fourier coefficients are bounded by
\[
 C\min\{\lambda_j,n^{-2}\lambda_j^{-1}\},\qquad
 C_v\min\{\lambda_j^2,n^{-3}\lambda_j^{-1}\},
 \tag{POP11}
\]
respectively. The sums over \(\lambda_j\le n^{-1}\) are \(O(n^{-1})\) and \(O(n^{-2})\); the sums over \(\lambda_j>n^{-1}\) have the same orders by the corresponding geometric series. The smooth remaining multiplier is periodic and permits integrations by parts with stronger decay. Bounded \(x\) is absorbed into constants. This proves POP8 for every fixed \(v\); constants may depend on the pattern diameter. It also implies \(g(x)\to0\).

For nonempty finite \(A\), let \(h_A(x)=P_x(H_A<\infty)\). The finite killed-walk construction gives \(e_{A,U}=L_Uh_{A,U}\ge0\), supported on \(A\), \(h_{A,U}=g_Ue_{A,U}\), and \(\operatorname{cap}_{g_U}(A)=\sum e_{A,U}\). The latter follows by using \(e/\sum e\) as a nonnegative probability charge and comparing any other charge by \(g_U\)-Cauchy–Schwarz. The matrix \(L_U\) has diagonal six, retaining exit killing.

Keep \(A\) fixed while \(U\) increases. Killed Green kernels increase to \(g\), uniformly on the finite matrix; minimum energies converge. The finite-neighbor formula for \(L_Uh_{A,U}\) gives \(e_{A,U}\to e_A\ge0\), and passing finite sums gives \(h_A=ge_A\), \(\sum e_A=c_A\), \(h_A=1\) on \(A\). Thus
\[
 e_A=g_A^{-1}\mathbf1,\qquad c_A=\mathbf1^{\mathsf T}g_A^{-1}\mathbf1.
 \tag{POP12}
\]
This inverse-matrix capacity formula is justified by the actual Green equilibrium charge. It is not a claim that unconstrained inverse charges solve the nonnegative-charge problem for an arbitrary positive definite probe.

## 3. Two-block capacity expansion and exact covariance cancellation

For two nonempty fixed finite sets \(A,C\), write \(r=|z|\), and take \(r\) large enough that \(A\) and \(z+C\) are disjoint. Their actual Green matrix has block form
\[
 G_{A\cup(z+C)}=H+E_z,\qquad
 H=\begin{pmatrix}g_A&0\\0&g_C\end{pmatrix},\qquad
 E_z=\begin{pmatrix}0&M_z\\M_z^{\mathsf T}&0\end{pmatrix},
 \quad (M_z)_{a,c}=g(z+c-a).
 \tag{POP13}
\]
By POP8, \(M_z=g(z)\mathbf1_A\mathbf1_C^{\mathsf T}+O(r^{-2})\) entrywise, and \(\|E_z\|=O(r^{-1})\). Here and below finite matrix constants may depend on the fixed sets. Since \(H^{-1}\) is fixed and bounded, the convergent Neumann expansion gives
\[
 (H+E_z)^{-1}=H^{-1}-H^{-1}E_zH^{-1}+O(r^{-2}).
\]
Insert the all-ones vector and use POP12. The two off-diagonal terms each equal \(e_A^{\mathsf T}M_ze_C\); hence
\[
 c_{A\cup(z+C)}=c_A+c_C-2c_Ac_Cg(z)+O(r^{-2}).
 \tag{POP14}
\]
The nonnegative equilibrium justification preceding POP12 is essential: this calculation uses actual ordinary Green matrices, and does not extend the inverse formula to arbitrary probes.

Put \(V_{x+A}=\mathbf1_{\{(x+A)\cap\mathcal O^u=\varnothing\}}\). POP1 and POP14 imply, uniformly for \(0\le u\le u_0\),
\[
 \operatorname{Cov}(V_{x+A},V_{x+z+C})
 =2u\,g(z)\bigl(c_Ae^{-uc_A}\bigr)\bigl(c_Ce^{-uc_C}\bigr)
   +O\bigl(u r^{-2}\bigr).
 \tag{POP15}
\]
Indeed the exact covariance is
\(e^{-u(c_A+c_C)}[e^{u(c_A+c_C-c_{A\cup(z+C)})}-1]\).
Its bracket is \(2uc_Ac_Cg(z)+O(ur^{-2})\): POP14 controls its linear remainder and the exponential Taylor remainder is \(O(u^2r^{-2})\), absorbed because \(u\le u_0\). Only finitely many pairs of fixed sets will be used, so one choice of constants suffices.

Abbreviate \(a=c_S=\gamma^{-1}\), \(b=c_B\), \(f=c_F\), and define
\[
 d(u)=\frac{f e^{-uf}-b e^{-ub}}{a e^{-ua}},\qquad
 D_x=X_x^B-d(u)Y_x
     =V_{x+B}-V_{x+F}+d(u)V_{x+S}-d(u).
 \tag{POP16}
\]
The denominator is positive, \(d(u)\to(f-b)/a=d_B\), and \(d(u)\) is bounded on a sufficiently small fixed interval \([0,u_0]\). The three nonconstant coefficients are \((1,-1,d(u))\). Their capacity-weighted sum vanishes exactly:
\[
 b e^{-ub}-f e^{-uf}+d(u)a e^{-ua}=0.
 \tag{POP17}
\]
Apply POP15 to the nine pairs from \(\{B,F,S\}\). The leading coefficient of \(2ug(z)\) in \(\operatorname{Cov}(D_x,D_{x+z})\) is the square of POP17 and is zero. Thus the far-block covariance is bounded by \(Cu|z|^{-2}\). For the finitely many nearby displacements, \(0\le X_x^B\le Y_x\) gives \(|D_x|\le CY_x\), so
\(E D_x^2\le C P(Y_x=1)=C(1-e^{-ua})\le Cu\).
Cauchy–Schwarz for covariance therefore gives, at every displacement,
\[
 \left|\operatorname{Cov}(D_x,D_y)\right|
 \le \frac{Cu}{(1+|x-y|)^2}.
 \tag{POP18}
\]
The mean also has an extra small-intensity factor. From POP1,
\[
 E X_x^B=e^{-ub}-e^{-uf}=(f-b)u+O(u^2),\qquad
 E Y_x=1-e^{-ua}=au+O(u^2).
\]
Together with \(d(u)=d_B+O(u)\), this proves \(|ED_x|\le Cu^2\).

Let \(D_N=\sum_{x\in A_N}D_x=X_N^B-d(u)Y_N\). Each window has at most \(CN^3\) vertices and diameter at most \(CN\). The number of lattice displacements with integer radius in \([k,k+1)\) is at most \(C(k+1)^2\), so for every \(x\in A_N\),
\(\sum_{y\in A_N}(1+|x-y|)^{-2}\le C(N+1)\).
For every real \(N\ge1\), POP18 consequently proves
\[
 \boxed{\quad |ED_N|\le Cu^2N^3,\qquad
 \operatorname{Var}(D_N)\le CuN^4,\qquad 0\le u\le u_0.\quad}
 \tag{POP19}
\]
This bound concerns the correlated ordinary obstacle law itself; there is no iid approximation or concentration assumption about individual trajectories.

## 4. The positive-small-trace probability, with its actual walk proof

The ordinary-walk portion of [RWM32](random-window-matching-decay.md), reconstructed here, implies the following statement for every \(0<s<2\):
\[
 \lim_{R\to\infty,\ R\ {\rm real}}
 \max_{A\in\{Q,B\}}\sup_{\delta R\le N\le TR}
 P(0<Y_N<N^s)=0,\qquad u=\alpha/R.
 \tag{POP20}
\]
RWM32 additionally discusses an Ising variance-amplitude hypothesis in its matching application. That hypothesis is not used in its boundary, range or Poisson arguments, and is not a premise of POP20. The proof below chooses only \(0<s<\theta<2\).

### 4.1 Capacity comparison and shell continuity

For either window family, POP8 and lattice shell counting give
\(\sup_{x\in A_N}\sum_{y\in A_N}g(x-y)\le CN^2\).
The uniform probability charge on \(A_N\), whose cardinality lies between \(cN^3\) and \(CN^3\), therefore has energy at most \(C/N\). This proves \(c_{A_N}\ge cN\). For the upper bound, put
\(q_N(x)=[1-\operatorname{dist}_\infty(x,Q_N)/N]_+\).
It equals one on \(A_N\), has finite support of size at most \(CN^3\), and changes by at most \(1/N\) across a nearest-neighbor bond. Thus
\(\mathscr E(q_N)=\langle q_N,(-\Delta)q_N\rangle\le CN\), where unordered bonds are counted once. For every nonnegative probability charge \(\mu\) on \(A_N\), the Fourier Cauchy–Schwarz inequality using the multipliers \(a^{-1}\) and \(a\) gives
\(1=|\langle\mu,q_N\rangle|^2\le\langle\mu,g\mu\rangle\mathscr E(q_N)\).
Taking the minimum permitted energy proves
\[
 cN\le c_{A_N}\le CN\qquad(N\ge1).
 \tag{POP21}
\]

For finite nonempty \(F_0\subset G_0\), the actual equilibrium from POP12 gives the exact identity
\[
 c_{G_0}-c_{F_0}
 =\sum_{x\in G_0}e_{G_0}(x)[1-h_{F_0}(x)]
 =\sum_{x\in G_0}e_{G_0}(x)P_x(H_{F_0}=\infty).
 \tag{POP22}
\]
Indeed symmetry gives \(\sum e_{G_0}h_{F_0}=\sum e_{F_0}h_{G_0}=c_{F_0}\); all sums are finite.

Here is the needed uniform boundary estimate, including the Euclidean ball. Write \(d_{A_n}(x)=\min_{y\in A_n}|x-y|_\infty\). Fix an integer \(k\ge1\), \(n\ge100000k\), and \(x\notin A_n\) with \(d_{A_n}(x)\le k\). At time \(t_k=8k^2\), each independent coordinate displacement \(Z\) of the continuous-time walk has
\(EZ^2=16k^2\) and \(EZ^4=768k^4+16k^2\le784k^4\).
Since \(E[Z^2;|Z|\ge2k]\ge12k^2\), Cauchy–Schwarz gives \(P(|Z|\ge2k)\ge9/49\). Symmetry gives probability at least \(9/98\) for either prescribed sign. The squared-martingale maximal inequality gives
\(P(\sup_{t\le t_k}|Z_t|\ge100k)\le16/10000\).
Hence with probability at least \(p_0=12^{-3}\), all three coordinates have moved toward zero by an amount in \([2k,100k]\) at \(t_k\), and their entire displacements stay within \([-100k,100k]\). For a zero starting coordinate choose either sign; the same lower bound applies. The one-coordinate probability exceeds \(1/12\), and independence gives the stated joint bound.

For a cube, every final coordinate lies in \([-n,n]\), since its starting absolute value is at most \(n+k\) and any overshoot across zero is at most \(100k\le n\). For a ball, write \(r=|x|_2\le n+\sqrt3k\) and let the three final inward displacement magnitudes be \(d_j\in[2k,100k]\). Then
\[
 |X_{t_k}|_2^2
 \le r^2-4k\sum_j|x_j|+30000k^2
 \le n^2-(4-2\sqrt3)nk+30003k^2\le n^2.
\]
Here \(r>n\), \(\sum_j|x_j|\ge r\), and \(4-2\sqrt3>1/2\). During this event the distance from \(A_n\) never exceeds \(101k\). Therefore, with \(\sigma_a=\inf\{t:d_{A_n}(X_t)\ge a\}\),
\(P_x(H_{A_n}<\sigma_{102k})\ge p_0\).
This also holds at points inside \(A_n\), by hitting at time zero.

For a start with \(d_{A_n}(x)\le h\), set \(k_0=\lceil\max(h,1)\rceil\), \(k_j=102^jk_0\). Integer distance changes by at most one per jump, so its first visit to level \(k_j\) has no overshoot. Apply the previous bound successively at all stages with \(100000k_j\le n\). By the strong Markov property the probability of avoiding the window at each stage is at most \(1-p_0\). On never hitting the window, each of these distance levels is reached almost surely: from any finite set a walk has a uniform positive probability of following a finite exiting path, and iteration forces eventual exit. Counting the stages proves, for a common \(C\) and
\(\eta=-\log(1-p_0)/\log102>0\),
\[
 P_x(H_{A_n}=\infty)
 \le C\left(\frac{h+1}{n}\right)^\eta
 \quad\text{if }d_{A_n}(x)\le h.
 \tag{POP23}
\]
When there is no usable stage, enlarge \(C\) to make the displayed upper bound at least one.

Take \(n=(1-\varepsilon)N\), \(0<\varepsilon\le1/2\), \(N\ge4\). Every point in \(Q_N\) has integer distance at most \(\varepsilon N+1\) from \(Q_n\). For the ball, round \((n-2)x/|x|_2\) to a nearest lattice point whenever \(x\in B_N\setminus B_n\). The rounding error is below one in Euclidean norm, so the resulting point lies in \(B_n\) and its distance from \(x\) is at most \(\varepsilon N+3\). Combine POP22–23 with POP21 to obtain, for either family,
\[
 0\le c_{A_N}-c_{A_{(1-\varepsilon)N}}
 \le CN(\varepsilon+N^{-1})^\eta.
 \tag{POP24}
\]
No continuum capacity limit or spatial Green leading coefficient is required.

### 4.2 A long range with high probability after an inner hit

Fix \(0<s<\theta<2\), and for sufficiently large \(N\) put
\[
 m_N=\lfloor N^\theta\rfloor,\qquad
 \ell_N=\left\lfloor\tfrac12N^{\theta-s}\right\rfloor\ge1.
\]
Start the embedded discrete-time ordinary walk \(Z_j\) anywhere in \(K=A_{(1-\varepsilon)N}\), and let \(\tau_N\) be its first exit from \(A_N\). An exit requires displacement of Euclidean norm at least \(\varepsilon N\), for either family. Since \(E|Z_m-Z_0|_2^2=m\), stopping its square martingale gives
\[
 P(\tau_N\le m_N)\le \frac{m_N}{\varepsilon^2N^2}.
\]
Let \(\rho\in(0,1)\) be the embedded walk's probability of ever returning to its starting point after the first step. Positivity follows from a two-step return, and transience follows from the finite \(g(0)\) proved above, since each visit has mean holding time \(1/6\). Repeated use of the return Markov property makes its total visits to a starting point geometric: \(P(L_\infty\ge j)=\rho^{j-1}\). A union bound over the at most \(m_N+1\) possible first-visit times yields
\[
 P\left(\max_z\sum_{j=0}^{m_N}\mathbf1_{\{Z_j=z\}}>\ell_N\right)
 \le(m_N+1)\rho^{\ell_N-1}.
\]
This uses the Markov property at each first visit, not independence of site local times. If neither bad event occurs, all visited sites lie in \(A_N\) and their number is at least \((m_N+1)/\ell_N\ge2N^s\). Consequently their number is at least \(N^s\) with probability at least \(1-b_N(\varepsilon)\), uniformly over starts in \(K\), where
\[
 b_N(\varepsilon)=\min\left\{1,\frac{m_N}{\varepsilon^2N^2}
                  +(m_N+1)\rho^{\ell_N-1}\right\},\qquad
 \sup_{N\ge M}b_N(\varepsilon)\longrightarrow0
 \quad(M\to\infty)
 \tag{POP25}
\]
for every fixed \(\varepsilon>0\). The first error is at most \(\varepsilon^{-2}N^{\theta-2}\), and the second is a polynomial times \(e^{-cN^{\theta-s}}\).

### 4.3 The finite Poisson count and the fixed-window limit

Choose a finite outer cube \(U\) containing \(Q_{N+m_N+2}\). At each \(x\in U\), independently sample a Poisson number of walks of mean \(u d_U^{\rm out}(x)\), where \(d_U^{\rm out}(x)\) counts its original nearest neighbors outside \(U\). Each starts at \(x\), uses the ordinary rate-one jumps and stops on first exit from \(U\). Let \(\mathcal O_U^u\) be the union of their traces before exit. This is precisely the finite construction underlying POP1.

For finite \(F_0\subset U\), \(d_U^{\rm out}=L_U\mathbf1\) and the finite equilibrium used in Section 2 give
\[
 \sum_{x\in U}d_U^{\rm out}(x)P_x(H_{F_0}<\tau_U)
 =\langle L_U\mathbf1,g_Ue_{F_0,U}\rangle
 =c_{F_0,U},\qquad
 c_{F_0,U}=\operatorname{cap}_{g_U}(F_0).
 \tag{POP26}
\]
Thus Poisson thinning makes the count hitting \(F_0\) Poisson with mean exactly \(u c_{F_0,U}\), and its zero probability is \(e^{-u c_{F_0,U}}\). The intensity is not normalized by conditioning on a nonempty trace, and no factor of six is omitted.

Call a sampled trajectory good if it hits \(K\) and its first \(m_N\) embedded steps after that first hit stay in \(A_N\) and visit at least \(N^s\) distinct sites. The choice of \(U\) prevents killing during any such finite segment; its conditional forward law after the entrance is the unrestricted ordinary walk. POP25 and the strong Markov property imply that the Poisson mean of good trajectories is at least \(u c_{K,U}(1-b_N(\varepsilon))\). Every good trajectory supplies at least \(N^s\) vertices to the union in \(A_N\), regardless of all other trajectories and of its own earlier visits.

The event of no trajectory hitting \(A_N\) is contained in the event of no good trajectory. If the union has positive size below \(N^s\), there was a hit but no good trajectory. Subtract the two zero probabilities to get
\[
 P(0<|\mathcal O_U^u\cap A_N|<N^s)
 \le e^{-u c_{K,U}(1-b_N(\varepsilon))}-e^{-u c_{A_N,U}}.
 \tag{POP27}
\]
The right side is nonnegative since \(K\subset A_N\) and \(0\le b_N\le1\).

Keep \(u,N,\varepsilon,m_N\) fixed and send \(U\uparrow\mathbb Z^3\). On every finite subset of \(A_N\), the killed capacities converge to the corresponding \(g\)-capacities. Its avoidance probability therefore converges to POP1; inclusion–exclusion determines every binary cylinder probability on \(A_N\). In particular the cardinality event in POP27 converges to the event for the actual obstacle marginal. Hence, using \(e^{-a}-e^{-b}\le b-a\) for \(0\le a\le b\),
\[
 \begin{split}
 P(0<Y_N<N^s)
 &\le e^{-u c_K(1-b_N(\varepsilon))}-e^{-u c_{A_N}}\\
 &\le u\bigl[c_{A_N}-c_K+b_N(\varepsilon)c_K\bigr]\\
 &\le CuN\bigl[(\varepsilon+N^{-1})^\eta+b_N(\varepsilon)\bigr].
 \end{split}
 \tag{POP28}
\]
Only the finite-window obstacle law is passed to the limit; a limiting trajectory ensemble or common process in \(u\) is not assumed.

At \(u=\alpha/R\), \(\delta R\le N\le TR\), the limsup as real \(R\to\infty\) of the supremum in POP20 is at most \(C\alpha T\varepsilon^\eta\), by POP25. Then let \(\varepsilon\downarrow0\), with \(\delta,T\) fixed. This proves POP20 with the supremum outside the probability. The outer killed volume has already been removed at each fixed set of parameters before this scale limit.

## 5. Conditional local composition and its quantifiers

Choose \(3/2<s<2\). At \(u=\alpha/R\) and \(\delta R\le N\le TR\), POP19 gives, uniformly in both families,
\[
 \frac{|ED_N|}{N^s}\le C R^{1-s}\longrightarrow0,
 \qquad
 \frac{\operatorname{Var}(D_N)}{N^{2s}}\le C R^{3-2s}\longrightarrow0.
 \tag{POP29}
\]
The constants may depend on \(\alpha,\delta,T,B\). Given \(h>0\), for sufficiently large \(R\) one has \(|d(u)-d_B|\le h/2\) and \(|ED_N|\le hN^s/4\) at every such deterministic radius. Chebyshev and POP29 show
\[
 \sup_{\delta R\le N\le TR}P(|D_N|>hN^s/2)
 \le C_h R^{3-2s}\longrightarrow0.
\]
On \(Y_N\ge N^s\) and \(|D_N|\le hN^s/2\), the identity \(X_N^B=d(u)Y_N+D_N\) implies \(|X_N^B/Y_N-d_B|\le h\). Therefore
\[
 P\left(Y_N>0,\left|X_N^B/Y_N-d_B\right|>h\right)
 \le P(0<Y_N<N^s)+P(|D_N|>hN^s/2).
 \tag{POP30}
\]
POP20 and POP29 prove POP5. In particular this is an actual local-composition result at the correlated trace law's sparse intensity, without replacing its random denominator by its expectation.

Moreover POP1 and POP21 give the uniform hit bound
\[
 P(Y_N>0)=1-e^{-(\alpha/R)c_{A_N}}
 \ge1-e^{-c\alpha\delta}>0.
 \tag{POP31}
\]
Dividing POP30 by this lower bound proves the asserted uniform conditional-on-hit convergence. These are maxima of two families and suprema over deterministic real radii outside their respective probabilities. The proof does not control the probability of the union over radii, or permit a radius selected from a realized obstacle record.

To prove POP6 for a given \(0<r<2\), choose \(\max\{r,3/2\}<s<2\). For sufficiently large \(N\), \((d_B/2)N^s\ge N^r\). On \(Y_N\ge N^s\) and \(X_N^B/Y_N\ge d_B/2\), one therefore has \(X_N^B\ge N^r\). The two complementary events vanish uniformly by POP20 and POP5, the latter with \(h=d_B/2\). This proves POP6, including its conditional-on-hit version by POP31.

## 6. A protected mixed plaquette in the actual vertex-deleted graph

For clarity, the strict-increment condition can be checked exactly for any proposed fixed pattern. Let \(v=(g(y))_{y\in B}\), and put
\[
 \sigma_B=\gamma-v^{\mathsf T}g_B^{-1}v>0,\qquad
 h_B(0)=v^{\mathsf T}g_B^{-1}\mathbf1.
\]
Strict positivity of \(\sigma_B\) is the Schur complement property of the actual positive definite \(g_F\). Its block inverse and POP12 give
\[
 \kappa_B=c_F-c_B
 =\frac{(1-h_B(0))^2}{\sigma_B}.
 \tag{POP32}
\]
The potential representation in Section 2 identifies \(h_B(0)\) with the actual hitting probability. The restriction \(\kappa_B>0\) is therefore substantive: if \(B\) contains all six nearest neighbors of zero, a first jump hits \(B\), so \(h_B(0)=1\) and \(\kappa_B=0\). On the other hand \(d_B\le1\) for every admitted pattern: \(EX_x^B\le EY_x\) and their first-order expansions at \(u=0\) give \(f-b\le a\). Thus \(0<d_B\le1\), consistently with a limiting proportion.

Now take
\[
 B_{\rm mix}=\{e_1,e_1+e_2\},\qquad
 k_1=g(e_1)=g(e_2),\qquad k_d=g(e_1+e_2).
\]
Since the two points of \(B_{\rm mix}\) are nearest neighbors,
\[
 g_{B_{\rm mix}}=
 \begin{pmatrix}\gamma&k_1\\k_1&\gamma\end{pmatrix},\qquad
 g_{B_{\rm mix}}^{-1}\mathbf1
 =\frac{\mathbf1}{\gamma+k_1},\qquad
 h_{B_{\rm mix}}(0)=\frac{k_1+k_d}{\gamma+k_1}<1.
 \tag{POP33}
\]
Here \(\gamma+k_1>0\), and strict positive definiteness on \(\{0,e_1+e_2\}\) gives \(k_d<\gamma\). Equation POP32 proves \(\kappa_{B_{\rm mix}}>0\); thus all the preceding conclusions apply with the explicit positive constant \(d_{\rm mix}=\gamma\kappa_{B_{\rm mix}}\).

Let \(O_{R,N}=\mathcal O^{\alpha/R}\cap A_N\). As in the definition in [MCD30](matching-certificate-decay.md), let \(K(O_{R,N})\) contain every original bond incident to a vertex of \(O_{R,N}\), and \(H=E\setminus K(O_{R,N})\). Let \(M(O_{R,N})\) count all elementary plaquettes of \(\mathbb Z^3\), in all three coordinate-plane orientations, containing at least one \(K\)-edge and at least one \(H\)-edge. This number is finite because the deletion set is finite.

If \(x\in A_N\) and \(X_x^{B_{\rm mix}}=1\), the plaquette
\[
 P_x=\{x,x+e_1,x+e_1+e_2,x+e_2\}
\]
contains the deleted edge \(\{x,x+e_1\}\), since \(x\in O_{R,N}\), and the retained edge \(\{x+e_1,x+e_1+e_2\}\), since its endpoints are globally vacant. Global vacancy in particular implies vacancy for the restricted deletion set. No condition on the fourth vertex or on containment of the whole plaquette in \(A_N\) is needed. The map \(x\mapsto P_x\) is injective: \(x\) is the unique vertex of that plaquette minimal in both its first and second coordinates. Consequently
\[
 X_N^{B_{\rm mix}}\le M(O_{R,N}).
 \tag{POP34}
\]
It follows that for every \(0<h<d_{\rm mix}\) and every \(0<r<2\),
\[
 \begin{split}
 \max_A\sup_{\delta R\le N\le TR}
 P\left(Y_N>0,\frac{M(O_{R,N})}{Y_N}<d_{\rm mix}-h\right)&\longrightarrow0,\\
 \max_A\sup_{\delta R\le N\le TR}
 P\left(Y_N>0,M(O_{R,N})<N^r\right)&\longrightarrow0.
 \end{split}
 \tag{POP35}
\]
Both also hold conditionally on \(Y_N>0\). This comparison uses the explicit protected anchors; it asserts no monotonicity of the total mixed-plaquette count when deletion vertices are added, and no convergence of \(M(O_{R,N})/Y_N\) to \(d_{\rm mix}\).

## 7. Scope of the progress

The proved result is an asymptotically deterministic conditional proportion of a fixed protected pattern among the occupied vertices of an actual ordinary obstacle window. The coefficient is a finite-set capacity increment, not an iid pattern probability. Its proof accounts for the correlated trace law, the cancellation of the long-range covariance term, an actual high-probability walk range, the thin-shell hit probability, the exact Poisson intensity and the fixed-window limit order.

The mixed-plaquette consequence is local geometric information. No Ising source, marked-current, vacuum or FK law has been changed or even needed for POP5. Importing MCD30's geometric definition alone makes no claim about its matching certificate or an improvement of a previously established collapse theorem. This manuscript also makes no new retained-source covariance-loss bound: passing from a density of finite local patterns to a fixed positive fraction of a macroscopic critical variance requires an additional estimate. The optional two-neighbor restoration-floor direction is deferred rather than being included without its complete Ising comparison and normalization.

The original fixed-pure-power, all-real-mesh non-subsequence field and Schwartz-moment limit, non-Gaussianity, complete scalar OS including clustering, smooth separated correlators and full finite-image Möbius/SCT covariance remain **OPEN**.

## 8. Exact sources, formation roles and review boundary

Complete-file identities and actual reading scopes are distinguished below. The reading column records this continuation author's own fresh reads; it does not inherit another contributor's complete audit merely because a source or status is quoted. The source proofs are used for their stated mathematical content, with equal evidentiary status irrespective of unit, batch, authorship or review labels.

| Direct source | Complete local identity | Actual fresh reading and adopted scope |
|---|---|---|
| [RWM32](random-window-matching-decay.md) | 29,528 bytes / 374 LF; blob `2638515d74b36dd7f67c2e896dd1945b41756339`; SHA256 `25cf269677ae35305ae410f9f592f9d160f4e82536d82182774ead740093b70c`. | All LF1–374 actually read. Adopted: ordinary normalization, finite equilibrium, shell continuity, high-probability embedded-walk range, finite good-hit Poisson thinning and fixed-window limit. These are reconstructed in Sections 2 and 4 with an arbitrary range exponent below two. Its Ising variance-amplitude hypothesis, matching application and ancestral sources are not premises of POP5. Its current status text is included in this complete identity. |
| [NCO22](native-capacity-next.md) | 37,756 bytes / 462 LF; blob `bf5f42cc22f1237ab6aac4946ca192d583b8768f`; SHA256 `ee094d5b955af7ef037787af04105dec6678c8c0a32b78ce7e283c4fd2cc677a`. | Actually read LF1–67, LF245–317 and LF435–462, 168 LF total; complete identity checked. Adopted: the rate-one ordinary probe, finite killed equilibrium, unnormalized out-flux Poisson construction and limiting obstacle marginal. The marked-current, native-capacity, response and observer claims are not premises. This is not a complete new 462-LF audit or a fresh read of the external interlacement paper. |
| [MCD30](matching-certificate-decay.md) | 23,582 bytes / 288 LF; blob `f85340acad4ebf91fbdb71777301c64b0db878b1`; SHA256 `a15ed28dc0364500e29409d061294ac953361a0c10da19230b8fb8f080f51e97`. | Actually read LF1–67, with complete identity checked. Adopted solely: the original vertex-deletion edge sets and the definition counting all mixed elementary plaquettes. No MCD upper-bound proof or ancestral PM proof is newly adopted or audited here. |
| Formation helper `rwm-boundary-range-probe.md`, preserved in the task scratch record | 9,664 bytes / 294 LF; blob `7d5994cf8cda8f134a59801c2caf6767a2df2b71`; SHA256 `9e74b96ce748f896cdc130ac7d6ef7b60340c8a7a291738b9aa875531120b0b3`. | All LF1–294 actually read. This is a formation calculation by `/root/batch25_integration/boundary_range_probe`, not an independent review or a repository-source audit. Adopted: the finite-pattern capacity expansion, exact covariance cancellation, quantitative summed error, strict mixed pattern and protected-anchor route. Its assumed range input is supplied by Section 4. Its preliminary matching-collapse application is not adopted. |

The earlier `/root/batch25_integration` formation stopped at a saved 7,212-byte / 104-LF prefix, SHA256 `3c399f24dbed7797b2cb3403e94ec6778ffa93d33ebdd6beb0adc80879f3fa73`; this continuation author actually read that entire prefix before extending it. Its interrupted continuation was a tooling/compaction failure, not a negative mathematical result. The Fourier fixed-difference proof and actual equilibrium justification in that prefix are retained. The opening title, status and scope statements were revised to match the completed theorem and to remove the unproved optional response-floor promise.

The main route, rate-one capacity normalization, conditional-composition target and deterministic-radius restrictions were developed by `/root` and `/root/batch25_integration` with the helper's finite-pattern calculations. Root separately supplied the explicit Schur-complement strictness and mixed-plaquette injection during this continuation. `/root/protected_patterns_continuation` completed the block/covariance proof, reconstructed the exact range argument with its amplitude hypothesis removed, proved the conditional ratio and growth corollaries, and integrated this complete manuscript. These are all mathematical formation roles. The ordinary shell and range arguments are credited to RWM32's formation authors, `/root` and `/root/batch24_integration`; their reuse is not presented as a new boundary theorem.

The sole complete noncontributor independent review was completed by **/root/batch24_integration**, with **scoped PASS and zero mathematical R1**; that reviewer's earlier RWM32 formation role is separately disclosed. **/root** actually received the entire 180-LF review and 293-LF handoff at 21:11:33 UTC; the active continuation author **/root/protected_patterns_continuation** actually received those same complete artifacts at 21:13:49 UTC. Both accepted the stated scope. This paragraph and the opening status are the only post-review main changes; the entire reviewed mathematics is unchanged. No reception is asserted for the other two formation contributors. Source reviews, helper checks, formation cross-checks, author readbacks and these receptions add zero additional independent votes. This main does not modify another unit or shared repository files. No external primary-paper fetch, numerical simulation, mathematical enumeration, symbolic checker or claimed proof-assistant verification is evidence for its conclusions. Exact source identities, the original candidate freeze, complete review and actual reception records remain in the source ledger. Publication and its readback remain pending; the original target remains **OPEN**.
