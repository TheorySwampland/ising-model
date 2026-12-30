# Exact source conditioning can retain the microscopic heat-bath noise

Ising 3.3.9, batch 12. Author: multi_terminal. Published own-unit baseline: 60ba64860e3fa9414f83d673532a0076c490d4d3. Batch intake boundary: bc175f5bff3d515466877fba44e8a886c1953bf3. The original problem remains open.

## Result and change of direction

The first candidate was a lower bound for the microscopic heat-bath drift after subtracting its best scalar linear regression. Source comparison found that Ising 3.3.2 had already proved the required score coercivity, its contact amplification, a white-noise limit, and a controlled Gaussian-smoothed projection. Those results are inherited; neither the fifth-order Walsh argument nor the diverging unprojected score is presented as new here.

The new conclusion concerns **conditioning on the exact complete source itself**. Fix any nonzero nonnegative smooth compactly supported function \(\psi\). For almost every fixed vector \(\alpha\in\mathbb R^3\), the single, scale-independent test
\[
 f_\alpha(u)=\psi(u)e^{\alpha\cdot u}
\]
has the following properties. At every sufficiently large integer scale, and at almost every sufficiently large real scale, its exact scalar magnetization identifies all spins with nonzero source weight. Averaging the actual heat-bath drift conditional on that scalar therefore discards only a small weighted boundary contribution.

Write \(M_N=\sum_x f_\alpha(x/N)\sigma_x\), \(V_N=E M_N^2\), \(Q_N=\sum_x f_\alpha(x/N)^2\), and \(B_N=-LM_N\), for the **original infinite critical free law** and the rate-one-per-site heat-bath generator. Let
\[
 C_N=E[B_N\mid M_N],\qquad
 \lambda_N=\frac{E[B_NM_N]}{V_N}=\frac{\kappa Q_N}{V_N},
 \qquad \kappa=E\!\left[1-\tanh^2\!\left(\beta_c\sum_{y\sim0}\sigma_y\right)\right].
\]
Then, on the stated scales,
\[
 \inf_{\lambda\in\mathbb R}E(C_N-\lambda M_N)^2
   \sim s_D Q_N,\qquad s_D>0,
\]
and
\[
 \boxed{\quad
 \left\|\frac{C_N-\lambda_NM_N}{\lambda_N\sqrt{V_N}}\right\|_p
 \asymp_f \sqrt{\frac{V_N}{Q_N}}
 \asymp_f\sqrt{\chi_{\lceil N\rceil}}\longrightarrow\infty,
 \qquad p=1,2.
 \quad}
\]
Here \(s_D\) is the already proved positive covariance sum of the actual local DLR score. The exact limiting constant for the squared \(L^2\) norm is given below. The new statement is the retention of that noise **after exact source conditioning**, with the boundary and source quantifiers paid.

This is a limitation of an unsmoothed scalar-regression error estimate. It is not a lower bound on a Wasserstein distance to a Gaussian, and does not rule out a different fixed probe, a properly regularized observation, a nonlocal Poisson solution, or non-Gaussianity. The allowed \(\alpha\)'s occur arbitrarily close to zero, so the obstruction cannot be excluded merely by requiring an arbitrarily small smooth perturbation of a chosen positive probe.

## 1. Original state, normalization, and inherited score facts

Throughout the new results, \(\mu=\mu_{\beta_c}^{\mathrm f}\) is the prescribed infinite-volume, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\), with every original edge at \(\beta_c\). No edges are deleted. For a finitely supported source \(w\), set
\[
 m_x=\tanh\!\left(\beta_c\sum_{y\sim x}\sigma_y\right),\qquad
 D_x=\sigma_x-m_x,\qquad v_x=1-m_x^2,
\]
\[
 M=\sum_xw_x\sigma_x,\quad B=\sum_xw_xD_x=-LM,\quad
 Q=\sum_xw_x^2,\quad V=E M^2,\quad W=\sum_xw_x\quad(w\ge0).
 \tag{LD1}
\]
For a cylinder function, \(L=\sum_x(E_x-I)\) is a finite sum of nonzero terms, where \(E_x\) conditions on every spin except \(x\). Thus LD1 is an exact local formula; the proof below does not require constructing an infinite trajectory or an infinite Poisson inverse.

The following inputs are restored from the fully read Ising 3.3.2 [score structure proof][DS], §§1–3. Their proof and source scope match the actual state above. They are **not new batch-12 results**. Write
\[
 \kappa=E v_0,\qquad a_\beta=-E(D_0D_{e_1}),\qquad s_D=\kappa-6a_\beta.
\]
Translation and cubic symmetry, and the single-site conditional law, give
\[
 E[D_xF]=E[v_x\partial_xF],\qquad
 \partial_xF=\frac{F(\sigma_x=+1)-F(\sigma_x=-1)}2,
\]
\[
 E(D_x\sigma_y)=\kappa\,1_{\{x=y\}},\qquad
 E(D_xD_y)=
 \begin{cases}
 \kappa,&x=y,\\
 -a_\beta,&x\sim y,\\
 0,&\text{otherwise}.
 \end{cases}
 \tag{LD2}
\]
The identity holds first for bounded local \(F\); every application here has finite source support. In particular,
\[
 E(BM)=\kappa Q,\qquad
 \operatorname{Var} B
 =s_D Q+a_\beta\sum_{\{x,y\}:x\sim y}(w_x-w_y)^2,
 \tag{LD3}
\]
where weights are extended by zero and each unoriented edge is counted once. For nonnegative \(w\), the negative off-diagonal score covariances also give
\[
 \operatorname{Var}B\le\kappa Q.
 \tag{LD4}
\]
Finite covariance range in LD2 is not finite dependence.

For clarity, the strictly positive constant imported here is not a conjectural susceptibility assertion. With
\[
 v_*=\operatorname{sech}^2(6\beta_c),\quad
 z=\tanh(2\beta_c),\quad
 c_5=\frac{\tanh(6\beta_c)-4\tanh(4\beta_c)+5\tanh(2\beta_c)}{32}
     =\frac{z^5}{2(1+z^2)(1+3z^2)},
\]
the established coercivity proof gives
\[
 s_D\ge \tfrac12 c_5^2v_*^5>0.
 \tag{LD5}
\]
Its mechanism was checked in the actual source: condition on one lattice parity; the other parity consists of independent conditional Bernoulli spins with variances at least \(v_*\). One chosen five-neighbor set at each opposite-parity center has coefficient \(-w_xc_5\) in the unstandardized centered-product basis. No other cubic star contains that set, and there is no sixth-degree term descending into it. Conditional Parseval and the larger parity mass give the support-uniform variance bound. Cube indicators in LD3 give LD5. This restores the already proved positivity input; it is not counted a second time.

The same source proves, for all finite real weight families,
\[
 E e^{tB}\le e^{t^2Q}\quad(t\in\mathbb R),\qquad
 E B^4\le64Q^2.
 \tag{LD6}
\]
For the first statement, condition separately on each parity and apply the length-two centered Bernoulli exponential bound, then Cauchy–Schwarz between the two parity sums. The second follows by Chernoff and tail integration:
\(P(|B|\ge r)\le2e^{-r^2/(4Q)}\) and
\(E B^4\le8\int_0^\infty r^3e^{-r^2/(4Q)}dr=64Q^2\).
No coefficientwise fourth-moment comparison is inferred from the exponential inequality.

Put \(G_c(z)=E(\sigma_0\sigma_z)\) and \(\chi_n=\sum_{\|z\|_\infty\le n}G_c(z)\) for integer \(n\ge1\). For a fixed \(0\le f\in C_c^\infty(\mathbb R^3)\), \(f\ne0\), all sufficiently large **real** \(N\) have
\[
 w_{N,x}=f(x/N),\quad
 Q_N\asymp_f N^3,\quad W_N\asymp_f N^3,\quad
 \sum_{\{x,y\}:x\sim y}(w_{N,x}-w_{N,y})^2=O_f(N),
\]
\[
 V_N\ge Q_N,\qquad
 V_N\asymp_f N^3\chi_{\lceil N\rceil},\qquad
 \chi_{\lceil N\rceil}\longrightarrow\infty.
 \tag{LD7}
\]
The Riemann and gradient statements follow by cell comparison and the mean-value theorem, without restricting \(N\) to integers. The variance comparison is the already reviewed original-source interface [MT29](multi-terminal.md), §7; the critical susceptibility divergence is the retained original-state input. A positive inner region gives its lower bound. No anomalous exponent or pure-power normalization is imported. Only \(V_N/Q_N\to\infty\) is needed for the divergence conclusion below.

## 2. A single fixed smooth probe can encode all its weighted spins

**Theorem 1 — fixed-probe separation.** Fix any nonzero \(\psi\ge0\) in \(C_c^\infty(\mathbb R^3)\). There is a full-Lebesgue-measure set \(\mathcal G_\psi\subset\mathbb R^3\) with this property. For each \(\alpha\in\mathcal G_\psi\), put \(f=f_\alpha=\psi e^{\alpha\cdot u}\). There is a conull set \(\mathcal N_\alpha\subset[1,\infty)\), containing every positive integer, such that for each \(N\in\mathcal N_\alpha\), the finite family
\[
 (f(x/N))_{x\in S_N},\qquad S_N=\{x\in\mathbb Z^3:f(x/N)>0\},
 \tag{LD8}
\]
is linearly independent over \(\mathbb Q\). Empty families at small scales are harmless. In particular, at all sufficiently large such scales,
\[
 \boxed{\quad
 \sigma(M_N)=\sigma(Y_N)=\sigma(\sigma_x:x\in S_N),
 \qquad Y_N=M_N/\sqrt{V_N}.
 \quad}
 \tag{LD9}
\]
These equalities hold as sigma-fields for any law on the lattice spins, before choosing Ising probabilities.

**Proof.** Let \(q=(q_x)\) be a nonzero finitely supported integer family. Consider only scales where every point of its support belongs to \(S_N\), and define
\[
 F_q(N,\alpha)=\sum_{x\in\operatorname{supp}q}
             q_x\psi(x/N)e^{\alpha\cdot x/N}.
 \tag{LD10}
\]
For each fixed such \(N\), this is a nonzero exponential polynomial in \(\alpha\). To see that its zero set has three-dimensional measure zero without any number-theoretic assumption, choose a direction \(h\) for which the finitely many \(h\cdot x\)'s are distinct. Write \(\alpha=\eta+th\), with \(\eta\) in a transverse plane. As a function of \(t\), LD10 is a sum of exponentials with distinct real frequencies and nonzero coefficients. It is not identically zero: vanishing derivatives of orders \(0,\ldots,k-1\) at a point, where \(k=|\operatorname{supp}q|\), would give an invertible Vandermonde system forcing all coefficients to vanish. Its zeros are discrete. Fubini in \((\eta,t)\) proves the measure-zero assertion.

For each positive integer \(n\), exclude these null sets for all \(q\) whose support is active at \(n\). There are only countably many pairs \((n,q)\). This gives integer-scale separation for almost every \(\alpha\).

For real scales, the set where all sites in \(\operatorname{supp}q\) are active is measurable, and \(F_q\) is jointly continuous there. Fubini on bounded \(N\)-intervals and bounded \(\alpha\)-boxes, using the just proved null section at each fixed \(N\), shows that for almost every \(\alpha\) the bad scales for this \(q\) have one-dimensional measure zero. Intersect over the countably many \(q\)'s and interval/box sizes, and with the integer-scale good set. This constructs \(\mathcal G_\psi\) and \(\mathcal N_\alpha\).

A rational relation is equivalent, after clearing denominators and dropping zero coefficients, to one of the integer relations just excluded. If two assignments on \(S_N\) give the same value of \(M_N\), their difference gives a relation with coefficients in \(\{-2,0,2\}\); hence the assignments agree. The inverse of this finite injective map is Borel measurable on its finite image. This proves LD9. \(\square\)

The test \(f\) is chosen once; it is not adjusted at scale \(N\). Since \(f_\alpha\to\psi\) in every \(C^\infty\) seminorm as \(\alpha\to0\), and a full-measure set intersects every parameter ball, such fixed probes can be chosen arbitrarily close to the originally selected \(\psi\). Their support and nonzero set equal those of \(\psi\).

The integer assertion alone suffices to contradict a proposed convergence statement claimed for every fixed positive smooth compact source and every sufficiently large real scale. The conull real-scale conclusion records what the same proof actually gives; it does not assert separation at **every** real \(N\).

## 3. The remaining outside spins cost only boundary source weight

Although LD9 reveals every positively weighted spin, \(B_N\) also contains conditional means involving neighbors outside \(S_N\). Those neighbors must not be silently discarded.

Define the full-star interior and its source boundary by
\[
 I_N=\{x\in S_N:x+e\in S_N\text{ for every nearest-neighbor }e\},\qquad
 J_N=S_N\setminus I_N,\qquad Q_{\partial,N}=\sum_{x\in J_N}w_{N,x}^2.
 \tag{LD11}
\]
No geometric regularity of the boundary or connectedness of \(S_N\) is assumed.

**Lemma 2 — weighted boundary bound.** For every fixed nonnegative \(f\in C_c^\infty\),
\[
 Q_{\partial,N}\le C_f N^{-1}\qquad(N\ge1).
 \tag{LD12}
\]
Indeed, for \(x\in J_N\), some nearest neighbor \(y\) has \(f(y/N)=0\). A zero of a differentiable nonnegative function is a minimum, so \(\nabla f(y/N)=0\). Taylor's formula with the globally bounded Hessian gives
\[
 0<w_{N,x}\le\frac{\|D^2f\|_{\mathrm{op},\infty}}{2N^2}.
\]
There are at most \(C_fN^3\) active sites, because the support is compact. Squaring and summing proves LD12. This counts all boundary points, including internal zero sets. For signed smooth tests the Lipschitz estimate would instead give \(O_f(N)\); the stronger bound here uses the stated nonnegative source.

For the rest of this section take the fixed \(f\) and scales supplied by Theorem 1. Split
\[
 B_N=B_{I,N}+B_{\partial,N},\qquad
 C_N=E[B_N\mid M_N].
\]
Every term of \(B_{I,N}\) is measurable with respect to \(\sigma(\sigma_x:x\in S_N)\). Thus LD9 gives the exact identity
\[
 B_N-C_N
 =B_{\partial,N}-E[B_{\partial,N}\mid\sigma(\sigma_x:x\in S_N)].
\]
Conditional expectation is an orthogonal projection, so LD4 applied to the boundary weights gives
\[
 \boxed{\quad
 0\le E(B_N-C_N)^2
 \le E B_{\partial,N}^2
 \le\kappa Q_{\partial,N}
 \le C_fN^{-1}.
 \quad}
 \tag{LD13}
\]
This argument uses the actual infinite-state boundary conditional law; it does not replace that law by a free boundary condition on \(S_N\).

Both \(B_N\) and \(C_N\) are centered. Pythagoras, LD3, LD7, and LD13 yield
\[
 \operatorname{Var}C_N
 =s_DQ_N+a_\beta\sum_{\{x,y\}:x\sim y}(w_{N,x}-w_{N,y})^2
   -E(B_N-C_N)^2,
\]
\[
 \boxed{\quad
 \frac{\operatorname{Var}C_N}{Q_N}=s_D+O_f(N^{-2}),\qquad
 E(C_NM_N)=\kappa Q_N.
 \quad}
 \tag{LD14}
\]
The conditional expectation in LD14 is the stationary conditional infinitesimal drift of the original source. No assertion that the scalar source trajectory is Markov is made.

The least-squares scalar coefficient is therefore exactly
\[
 \lambda_N=\frac{\kappa Q_N}{V_N}>0,\qquad
 \inf_{\lambda\in\mathbb R}E(C_N-\lambda M_N)^2
 =\operatorname{Var}C_N-\frac{\kappa^2Q_N^2}{V_N}.
 \tag{LD15}
\]
Together with \(Q_N/V_N\to0\), this proves
\[
 \boxed{\quad
 \frac1{Q_N}\inf_{\lambda\in\mathbb R}E(C_N-\lambda M_N)^2
 \longrightarrow s_D>0
 \quad(N\to\infty,\ N\in\mathcal N_\alpha).
 \quad}
 \tag{LD16}
\]

It is useful to retain the normalization actually used by a contact/Stein comparison:
\[
 \mathcal T_N=\frac{C_N}{\lambda_N\sqrt{V_N}}
             =\frac{\sqrt{V_N}\,C_N}{\kappa Q_N},\qquad
 E(\mathcal T_NY_N)=1.
\]
Then
\[
 \boxed{\quad
 \frac{Q_N}{V_N}\|\mathcal T_N-Y_N\|_2^2
 =\frac{\operatorname{Var}C_N}{\kappa^2Q_N}-\frac{Q_N}{V_N}
 \longrightarrow\frac{s_D}{\kappa^2}>0.
 \quad}
 \tag{LD17}
\]
Thus source conditioning has not made the best linear-regression remainder small at its required normalization.

## 4. An \(L^1\) remainder bound, and why it is not a Gaussian-distance bound

The \(L^2\) conclusion alone would not justify an \(L^1\) statement. Here that statement can be paid by actual moment bounds.

For a nonnegative finite source in the zero-field ferromagnetic law,
\[
 E M_N^4\le3V_N^2.
 \tag{LD18}
\]
This is the usual zero-field GHS consequence, with the same field convention and finite-to-infinite passage as [real-response](real-response.md), §2. Explicitly, in each enclosing finite free box the log moment-generating function \(p(h)=\log E e^{hM_N}\) obeys \(p'''(h)\le0\) for \(h\ge0\) and \(p'''(0)=0\). Its right derivative at zero is \(p''''(0)\le0\). Passing the bounded source moments to the prescribed free state proves LD18. This uses no lower bound for the fourth deficit.

Set \(R_N=C_N-\lambda_NM_N\). Jensen, LD6, LD18, \(V_N\ge Q_N\), and \(\kappa\le1\) give
\[
 E R_N^4
 \le8\left(E C_N^4+\lambda_N^4E M_N^4\right)
 \le8(64+3)Q_N^2=536Q_N^2.
 \tag{LD19}
\]
By LD16, \(E R_N^2\ge(s_D/2)Q_N\) at all sufficiently large good scales. Hölder interpolation gives
\[
 E|R_N|\ge\frac{(E R_N^2)^{3/2}}{(E R_N^4)^{1/2}}
 \ge\frac{(s_D/2)^{3/2}}{\sqrt{536}}\sqrt{Q_N}.
\]
On the other hand \(E|R_N|\le\sqrt{E R_N^2}\le\sqrt{\kappa Q_N}\), by LD4 and the two orthogonal projections. Consequently
\[
 \boxed{\quad
 c_\beta\sqrt{\frac{V_N}{Q_N}}
 \le\|\mathcal T_N-Y_N\|_1
 \le C_\beta\sqrt{\frac{V_N}{Q_N}},
 \quad N\in\mathcal N_\alpha,\ N\ge N_f.
 \quad}
 \tag{LD20}
\]
Constants may be enlarged to use the source comparison in LD7. The lower bound is for the **natural least-squares coefficient** of LD15; no optimization over all coefficients in \(L^1\) is asserted.

There is an exact distinction between these large norms and bounded smooth tests. For any real Lipschitz function \(g\), LD2 and nonnegative source weights give
\[
 |E[\mathcal T_N g(Y_N)]|
 =\frac{\sqrt{V_N}}{\kappa Q_N}
   \left|\sum_xw_{N,x}E[v_x\partial_x g(Y_N)]\right|
 \le\operatorname{Lip}(g).
 \tag{LD21}
\]
The finite spin difference changes \(Y_N\) by \(2w_{N,x}/\sqrt{V_N}\); hence
\(|\partial_xg(Y_N)|\le \operatorname{Lip}(g)w_{N,x}/\sqrt{V_N}\).
This specialization of the inherited DLR identity needs no local covariance decay or self-averaging estimate.

For \(\|g\|_\infty\le1\),
\[
 |E[(\mathcal T_N-Y_N)g(Y_N)]|
 \le\operatorname{Lip}(g)+1.
 \tag{LD22}
\]
Therefore a bounded \(g_N\) that witnesses a fixed positive fraction \(\eta\) of the \(L^1\) norm in LD20 must satisfy
\[
 \operatorname{Lip}(g_N)\ge
 \eta\,\|\mathcal T_N-Y_N\|_1-1
 \ge c_{\beta,\eta}\sqrt{V_N/Q_N}-1.
 \tag{LD23}
\]
The exact conditional remainder is a function of \(Y_N\), so its sign is an \(L^1\)-dual witness on the finite image; LD23 shows why resolving it with a Lipschitz function becomes costly. This is not evidence that any fixed smooth test sees a diverging error. In particular LD17 and LD20 do **not** give a positive lower bound on the Wasserstein or weak distance between \(Y_N\) and a Gaussian. They preclude only a proof that requires these particular unregularized regression-error norms to vanish.

## 5. A finite-resolution statement with its resolution cost explicit

The exact conditioning result is not silently extended to observations at a prescribed macroscopic precision. A separate finite statement makes that boundary explicit.

For a good scale with nonempty \(S_N\), let
\[
 d_N=\min_{\substack{s,t\in\{-1,1\}^{S_N}\\s\ne t}}
       \left|\frac1{\sqrt{V_N}}\sum_{x\in S_N}w_{N,x}(s_x-t_x)\right|>0.
 \tag{LD24}
\]
When the image has only one point there is nothing to prove; at all sufficiently large scales it has \(2^{|S_N|}\ge2\) distinct points. Let \(Z\) be an independent standard Gaussian, and observe
\[
 U_{N,\varepsilon}=Y_N+\varepsilon Z,\qquad
 C_{N,\varepsilon}=E[B_N\mid U_{N,\varepsilon}]\quad(\varepsilon>0).
\]
Because \(Z\) is independent of the full spin configuration,
\[
 C_{N,\varepsilon}=E[C_N\mid U_{N,\varepsilon}].
\]
Decode \(Y_N\) by the nearest point of its finite image, with any fixed rule for ties. Decoding is correct when \(|\varepsilon Z|<d_N/2\). The function \(C_N\) on that image is bounded by \(2W_N\). The decoded value is an admissible predictor of \(C_N\), so its mean-square error bounds the optimal conditional error:
\[
 \boxed{\quad
 \operatorname{Var}C_{N,\varepsilon}
 \ge\operatorname{Var}C_N
      -32W_N^2\exp\!\left[-\frac{d_N^2}{8\varepsilon^2}\right].
 \quad}
 \tag{LD25}
\]
Indeed the pointwise squared error is at most \(16W_N^2\), and
\(P(|Z|\ge r)\le2e^{-r^2/2}\).

For any positive choice \(\varepsilon_N\) at the good scales satisfying
\[
 \frac{W_N^2}{Q_N}
 \exp\!\left[-\frac{d_N^2}{8\varepsilon_N^2}\right]\longrightarrow0,
 \tag{LD26}
\]
LD14 and Jensen give
\[
 \frac{\operatorname{Var}C_{N,\varepsilon_N}}{Q_N}\longrightarrow s_D.
\]
For example it is enough to choose
\[
 0<\varepsilon_N\le\frac{d_N}{\sqrt{32\log(N+2)}},
 \tag{LD27}
\]
since \(W_N^2/Q_N=O_f(N^3)\). This is a deliberately fine-resolution regime, not an independently estimated polynomial smoothing window.

The cost cannot be hidden in \(d_N>0\). The \(2^{|S_N|}\) image points lie in an interval of length \(2W_N/\sqrt{V_N}\). Pigeonhole gives
\[
 d_N\le \frac{2W_N}{\sqrt{V_N}\,(2^{|S_N|}-1)}
       \le C_fN^{3/2}e^{-c_fN^3}.
 \tag{LD28}
\]
The last inequality uses \(|S_N|\ge c_fN^3\), \(W_N=O_f(N^3)\), and \(V_N\ge Q_N\asymp_fN^3\). This is an **upper** bound on the minimum separation, not a Diophantine lower bound. The sufficient observation precision in LD27 may have to be even smaller. No claim is made that the noise remains visible at every polynomially small \(\varepsilon_N\).

The previously proved [Gaussian-smoothed score comparison][DSP] concerns a different resolved observation regime, and has its own explicit covariance and source-normalization inputs. Its shrinking-radius conclusion is not contradicted by LD25–LD28. In particular the present coding proof does not extend its obstruction to the published window \(N\varepsilon_N\to\infty\), or remove smoothing from that theorem.

## 6. The local cubic identity does not pay the fourth amplitude

The generator also gives an exact identity for \(M^3\), but it does not escape the existing contact-score mechanism. Record it to prevent a later reintroduction as an independent non-Gaussian certificate.

At a fixed finite nonnegative source, write
\[
 M^{(x)}=M-w_x\sigma_x,\qquad
 \mathscr V=\sum_xw_x^2v_x,\qquad E\mathscr V=\kappa Q.
\]
The inherited LD2 gives
\[
 E(BM^3)
 =3\sum_xw_x^2E[v_x(M^{(x)})^2]+\kappa\sum_xw_x^4
\]
\[
 \boxed{\quad
 E(BM^3)
 =3E(\mathscr V M^2)
  -6\sum_xw_x^3E(v_xM\sigma_x)
  +4\kappa\sum_xw_x^4.
 \quad}
 \tag{LD29}
\]
This is just
\(\partial_xM^3=3w_x(M^{(x)})^2+w_x^3\), followed by expansion. It holds with \(B\) replaced by \(E[B\mid M]\) inside this expectation.

The statewise conditional-variance sum \(\mathscr V\) must not be confused with the pointwise carré du champ of the Markov generator:
\[
 \Gamma(M,M)
 =\tfrac12[L(M^2)-2MLM]
 =\sum_xw_x^2(1-\sigma_xm_x).
 \tag{LD30}
\]
Their expectations agree, but their products with \(M^2\) need not. Replacing one by the other inside LD29 would lose terms.

Replacing \(B\) by its scalar candidate \((\kappa Q/V)M\) in LD29 would require control of precisely the regression remainder already exposed above before drawing a fourth-moment conclusion. The known self-averaging local coefficients and the known weak contact identity do not license this replacement; the full score-structure and smoothing notes explicitly retain that distinction. This batch proves no sign or original-scale lower bound for the resulting projected cubic correlation. LD29 is retained as a checked specialization of an old exact identity, not as a new reformulation claimed to solve the Binder problem.

## 7. Sources, actual reading scope, and what remains open

The complete repository AGENTS, this unit's ENTRY, input/problem, and input/README were read at the start of the batch. AGENTS2 was not read. The original non-Gaussian condition is for at least one **real Schwartz probe**; choosing a positive probe here is an allowed test family and a sufficient-certificate route, not a restriction of the problem statement.

The following peer texts were read completely, at the exact recorded versions. Full reading of a review is not a claim that all of its unvisited ancestors have been newly audited.

| Text and pinned version | Actual use here |
|---|---|
| Ising 3.3.7, [semigroup-stein.md][SG], blob c25fbf2a1b291ab8f9a6d9176e3c3a8a5993e35e at 74cbd4b46942c393345d1d760e64bcfbc5b38af8 | Complete §§1–8 read. Its positive, nonlocal Poisson/semigroup response, unchanged two-point source-mark normalization, configuration bias, and short-time mass obstruction are already proved. None is counted as new or substituted for the local conditional drift. Only its bibliography and provenance statements were read; no new reading of those primary papers is claimed. |
| Ising 3.3.7, [configuration-potential.md][CP], blob 694657afe8257c3340d209ee9381c7370a194829 at the same commit | Complete §§1–7 read to screen the local-generator route. Its marked operator, negative killing pattern, and nonlocal positive transform remain attributed there. Its finite-cube checker and remote ancestors were not rerun or newly adopted as premises. |
| Ising 3.3.2, [review-dlr-score-stein-and-sources.md][DSR], blob aea473f82de42b786d591a38a7e6b836438e0960 at 3af321246c5c24f3961748deda8c5d8b2675df69 | Complete §§1–11 read. This exposed the already established score covariance/coercivity, parity exponential bound, white-noise theorem, contact amplification, and smoothed comparison. The review is not the sole proof source for the coercivity input: the actual structure proof below was then read. |
| Ising 3.3.2, [dlr-score-structure.md][DS], blob a9fee930b54c4e04a7f174619f420dda6561327b at the same commit | Complete §§1–8 read. Only the exact DLR calculus, finite-range covariance, explicit positive coercivity, and exponential envelope in §§1–3 enter the new proof. LD2–LD6 restore their hypotheses and constants. Its stronger susceptibility lower bound and its fixed-local projection ancestors are not used. |
| Ising 3.3.2, [dlr-score-smoothed-projection.md][DSP], blob 6b1f10341aab768dc1a23f2adf4c945b11691f6e at the same commit | Complete §§1–6 read to distinguish exact coding from coarse observation. Its global weighted Gaussian calculation and both shrinking-smoothing regimes are retained as prior scope, not new input to LD8–LD28. The even-local covariance ancestor was not separately opened, and no new proof of its \(G^2\) bound is claimed. |

The Ising 3.3.2 README at that old pinned commit was used only to locate the three actual score files; filtered title/link lines are metadata, not an adoption of its other research. The own-unit [peer-intake-02](../msg/peer-intake-02.md) was read completely to recover the already recorded semigroup scope. The complete current §7 of [multi-terminal](multi-terminal.md) and §§1–2, including the original GHS source paragraph, of [real-response](real-response.md) were restored for the source normalization and LD18. The latter's primary input is Lebowitz, *GHS and other Inequalities*, CMP 35 (1974), (1.8), with the [recorded author PDF](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf). That original PDF was not newly reopened in this batch.

The new independent conclusions are Theorem 1, LD12–LD17, LD20/LD23, and LD25–LD28: a fixed legal source with exact coding at the specified scales, the native weighted boundary loss, conditional rather than unconditioned drift-noise retention, paid \(L^1\) as well as \(L^2\) normalized remainder bounds, a Lipschitz resolution cost, and the explicit finite-noise separation condition. LD2–LD6, LD18, LD21, and LD29 restore inherited facts or their direct specializations. The generic exponential-polynomial fact and elementary decoding estimate are not claimed as first-discovery theorems in isolation. No literature-wide novelty claim is made.

No mathematical program, numerical scan, or old checker was executed for this branch. All new statements have analytic proofs above. File identity and publication checks are separate from mathematical execution.

The work leaves the following route boundary concrete. Exact scalar conditioning can keep microscopic information that disappears in weak field convergence. A successful use of conditional drift needs an explicitly controlled observation scale or another projection; one cannot infer its usefulness merely from the notation \(E[-LM_N\mid M_N]\). At a useful coarse scale, the remaining issue is a genuine quantitative property of the original spin law or of a nonlocal response, not positivity of the microscopic score variance. This batch supplies no positive limiting fourth amplitude.

The original single pure-power normalization, whole real-mesh spin-field limit with all real-Schwartz mixed moments, a non-Gaussian limiting probe, full OS properties and clustering, smooth separated kernels, and complete Möbius covariance, including special conformal transformations, remain unresolved.

[SG]: https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/semigroup-stein.md
[CP]: https://github.com/TheorySwampland/ising-model/blob/74cbd4b46942c393345d1d760e64bcfbc5b38af8/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/configuration-potential.md
[DSR]: https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-dlr-score-stein-and-sources.md
[DS]: https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-structure.md
[DSP]: https://github.com/TheorySwampland/ising-model/blob/3af321246c5c24f3961748deda8c5d8b2675df69/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/dlr-score-smoothed-projection.md
