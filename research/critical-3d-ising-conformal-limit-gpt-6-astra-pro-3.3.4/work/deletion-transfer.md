# Original-source deletion and a fractional even-channel criterion

**Batch-8 successors.** [deletion-clock-bridge.md](deletion-clock-bridge.md) preserves these matrices along the actual deletion history and strengthens the heat certificate to a linear one after observation localization inside a positive source core. [even-port-transfer.md](even-port-transfer.md) supplies its exact two-current source weights, an unaugmented intersection criterion, and a quantitative local IIC transfer. The new results leave the strict physical-scale heat gap unproved; this batch-7 fractional and unlocalized theorem remains valid.

**Review status:** the full proof and its original-source, sign, and scale-quantifier interfaces have passed the root's [independent review](review-deletion-transfer.md). The large-scale threshold \(N_g\) and the distinction between a controlled subsequence and all sufficiently large scales are explicit below.

Date: 2026-10-07, batch 7. This note concerns the actual infinite-volume free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). The new result is a quantitative lower bound for its normalized fourth deficit in terms of a **positive, explicitly weighted even-channel response**. The weights retain the original source. A uniformly bounded fractional response, or a suitable response bound at one fixed diffusive scale, would give a strictly positive fourth deficit. Neither required estimate is proved here.

The input distinguishing this argument from earlier scalar deletion estimates is the peer unit's annealed deletion matrix positivity. Section 1 independently reconstructs the required positivity from the signed-field Ding–Song–Sun inequality. Sections 2–6 are the present deduction, in an auxiliary Dirichlet box with the actual infinite-state correlations throughout. Section 7 records the independent source assessment, including the new replica-zero result and the precise limitation of our earlier overlap uniqueness theorem. There is no replacement of the original state by a torus or a finite-box critical state. The original fixed-power, unique non-Gaussian conformal-limit problem remains open.

## 1. Independently checked matrix input

For the moment let \(w\ge0\) be any nonzero finitely supported source in the actual critical state. Write
\[
 M=\sum_xw_x\sigma_x,\quad V=\mathbb E M^2,\quad
 F_x=\mathbb E(M\sigma_x),\quad
 \delta=\frac{-\kappa_4(M)}{2V^2},\qquad
 L_{xy}=-\frac{\kappa_4(M,M,\sigma_x,\sigma_y)}{2V}.
 \tag{1.1}
\]
All \(F_x\) are positive: a positive source site can be joined to \(x\) by a finite positive-coupling path, and GKS bounds its two-point function below by the positive path correlation.

The peer [annealed-deletion-response-operator.md, §§1–4](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/annealed-deletion-response-operator.md), at the fixed commit indicated, identifies in finite volume
\[
 L=G-\mathbb E_{Q_w}G^{(K)}.
 \tag{1.2}
\]
Here \(Q_w\) selects the ordered original source pair \((a,b)\) with probability \(w_aw_bG_{ab}/V\), uses the corresponding sourced and sourceless currents, and deletes their marked complete component \(K\). The deleted covariance is extended by zero on deleted sites, including the diagonal. This is an annealed identity; no Loewner comparison with each individual deleted graph is asserted.

The following matrix facts can be verified directly in spins, independently of constructing an infinite-volume deletion law:
\[
 L\succeq0,\qquad L_{xy}\ge0,\qquad L_{xx}=F_x^2/V,
 \qquad L_{xy}\le F_xF_y/V,\qquad w^TLw=\delta V.
 \tag{1.3}
\]
Indeed, [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, (1.4)](https://arxiv.org/html/2107.09243v3#S1) says that, on any finite ferromagnetic graph, \(h\mapsto\operatorname{Cov}_h(\sigma_a,\sigma_b)\) is maximized at \(h=0\), including signed external fields. Its Hessian there is \((\kappa_4(\sigma_a,\sigma_b,\sigma_x,\sigma_y))_{x,y}\), hence is negative semidefinite. Sum with the nonnegative coefficients \(w_aw_b/(2V)\) to obtain \(L\succeq0\). Lebowitz's four-point inequality gives entrywise nonnegativity, including repeated indices. The identity \(\sigma_x^2=1\) gives the diagonal; matrix Cauchy–Schwarz gives the upper bound. Multilinearity gives the last equality. Passing finite free volumes to the actual infinite state preserves each finite matrix inequality. This argument does not infer matrix order from an entrywise inequality or require differentiation of an infinite-volume pressure.

Restrict the matrix to a finite box containing the source, and put
\[
 d_x=\begin{cases}\sqrt{w_x/F_x},&w_x>0,\\0,&w_x=0,\end{cases}
 \quad D=\operatorname{diag}(d_x),\quad A=DLD,
 \quad u_x=\sqrt{w_xF_x}.
 \tag{1.4}
\]
Then
\[
 A\succeq0,\qquad \operatorname{Tr}A=1,\qquad
 \|u\|_2^2=V,\qquad \operatorname{Tr}A^2\le\delta.
 \tag{1.5}
\]
For the last assertion, (1.3) gives
\[
 \operatorname{Tr}A^2
 =\sum_{x,y}\frac{w_xw_y}{F_xF_y}L_{xy}^2
 \le\frac1V\sum_{x,y}w_xw_yL_{xy}=\delta.
 \tag{1.6}
\]
In particular \(\delta>0\) for every individual finite source. The size-dependent bound \(\delta\ge1/|\operatorname{supp}w|\) obtained by rank alone does not settle the scaling problem. The transformation \(D\) and (1.5) are already peer results; they are explicitly credited rather than presented as new.

## 2. A spectral estimate in a physical-scale Dirichlet box

Fix a nonzero nonnegative \(g\in C_c^\infty(\mathbb R^3)\), and from now on let
\[
 w_{N,x}=g(x/N)^2.
 \tag{2.1}
\]
Use subscripts \(N\) on the objects in (1.1) and (1.4). Choose a fixed \(R\ge1\) so that \(\operatorname{supp}g\) lies strictly inside \((-R,R)^3\), and set
\[
 n_N=\lceil RN\rceil,\quad
 \Lambda_N=\{-n_N,\ldots,n_N\}^3,\quad
 H_N=N^2\Delta_{\Lambda_N}^{\mathrm D}.
 \tag{2.2}
\]
Throughout §§2–6, restrict to integers \(N\ge N_g\), with \(N_g\) fixed sufficiently large that the sampled source \(w_N\) is nonzero and the support margin and positive-probe variance bounds used below hold. Such an \(N_g\) exists because \(g\) is continuous and strictly positive on some nonempty open ball. All uniform constants and infima in those sections concern this range; no division by the variance of a possibly zero small-scale sample is intended.

The positive Dirichlet lattice Laplacian has diagonal 6 and off-diagonal \(-1\) at internal nearest neighbors; exterior values are zero. It is a deterministic auxiliary operator. The Ising moments defining \(A_N\) continue to be those of the infinite critical state.

For \(0<s\le1\), define
\[
 E_{N,s}=\operatorname{Tr}(H_N^sA_N).
 \tag{2.3}
\]
There is a constant \(c_{R,s}>0\), independent of \(N\), such that
\[
 \boxed{\quad\delta_N\ge c_{R,s}(1+E_{N,s})^{-3/(2s)}.\quad}
 \tag{2.4}
\]

**Proof.** Writing \(m_N=2n_N+1\), the eigenvalues of \(H_N\) are
\[
 \lambda_k=4N^2\sum_{i=1}^3
 \sin^2\frac{\pi k_i}{2(m_N+1)},
 \qquad 1\le k_i\le m_N.
 \tag{2.5}
\]
Since \(m_N+1\le C_RN\) and \(\sin v\ge2v/\pi\) on \([0,\pi/2]\),
\(\lambda_k\ge c_R|k|^2\). Comparison with the radial integral yields
\[
 \operatorname{Tr}e^{-tH_N^s}\le C_{R,s}t^{-3/(2s)},
 \qquad 0<t\le2.
 \tag{2.6}
\]
In an eigenbasis of \(H_N^s\), the diagonal entries of \(A_N\) are nonnegative and sum to one. Scalar Jensen and Hilbert–Schmidt Cauchy–Schwarz therefore give
\[
 e^{-tE_{N,s}}
 \le\operatorname{Tr}(A_Ne^{-tH_N^s})
 \le\sqrt{\delta_N}\,
       \sqrt{\operatorname{Tr}e^{-2tH_N^s}}.
 \tag{2.7}
\]
Choose \(t=(1+E_{N,s})^{-1}\) and use (2.6). No commutation between \(A_N\) and \(H_N\) is used. \(\square\)

The exponent \(3/(2s)\) comes solely from the three-dimensional auxiliary box spectrum. Repeating the same calculation in dimension \(d\) gives \(d/(2s)\); it does not import a two-dimensional crossing estimate or a four-dimensional current-intersection estimate.

## 3. Exact decomposition into geometry and a positive pair response

Define the actual even-channel covariance
\[
 C_N(x,y)=\operatorname{Cov}(M_N^2,\sigma_x\sigma_y).
 \tag{3.1}
\]
GKS gives \(C_N(x,y)\ge0\), since \(M_N^2\) is a nonnegative linear combination of spin products. Also \(C_N(x,x)=0\). The exact cumulant expansion is
\[
 -\kappa_4(M_N,M_N,\sigma_x,\sigma_y)
 =2F_{N,x}F_{N,y}-C_N(x,y),
 \qquad
 A_N=\frac{u_Nu_N^T}{V_N}-\frac{D_NC_ND_N}{2V_N}.
 \tag{3.2}
\]
The matrix \(C_N\) is not asserted to be positive semidefinite. Omitting its minus sign in (3.2) would change the problem.

For \(0<s<1\), the scalar fractional-power formula applied spectrally gives
\[
 H_N^s=\frac{s}{\Gamma(1-s)}
 \int_0^\infty (I-e^{-tH_N})\,\frac{dt}{t^{1+s}}.
 \tag{3.3}
\]
The entries of the killed-walk semigroup \(e^{-tH_N}\) are nonnegative. Thus
\[
 J_{N,s}(x,y):=-H_N^s(x,y)\ge0\quad(x\ne y).
 \tag{3.4}
\]
The same assertion holds for \(s=1\), with \(J_{N,1}(x,y)=N^2\mathbf1_{\{x\sim y\}}\). Equations (3.2)–(3.4), with the vanishing diagonal of \(C_N\), prove the exact identity
\[
 \boxed{\quad E_{N,s}
 =\frac{\langle u_N,H_N^su_N\rangle}{V_N}
    +\mathcal T_{N,s},\qquad
 \mathcal T_{N,s}
 =\frac1{2V_N}\sum_{x\ne y}J_{N,s}(x,y)
 \sqrt{\frac{w_{N,x}w_{N,y}}{F_{N,x}F_{N,y}}}\,C_N(x,y)\ge0.\quad}
 \tag{3.5}
\]
Terms with a zero source coefficient are defined to be zero. The sum in (3.5) is over ordered pairs. In particular, at \(s=1\),
\[
 \mathcal T_{N,1}
 =\frac{N^2}{V_N}\sum_{\{x,y\}\subset\Lambda_N:\,x\sim y}
 \sqrt{\frac{w_{N,x}w_{N,y}}{F_{N,x}F_{N,y}}}
 \operatorname{Cov}(M_N^2,\sigma_x\sigma_y).
 \tag{3.6}
\]
This is a positive weighted bond response in the original model. The fractional expressions involve more general pair observables; they do not change the original nearest-neighbor Hamiltonian. An individual summand in (3.6) is the derivative of \(V_N\) with respect to that bond coupling, with the displayed weight frozen at the original state.

## 4. Uniform control of the geometric term

There is a constant \(C_g<\infty\), independent of all sufficiently large \(N\), such that
\[
 \frac{\langle u_N,H_Nu_N\rangle}{V_N}\le C_g,
 \qquad
 \frac{\langle u_N,H_N^su_N\rangle}{V_N}\le C_g^s
 \quad(0<s\le1).
 \tag{4.1}
\]
This assertion uses no unproved critical exponent or regularity of the two-point function.

**Proof.** Write \(g_x=g(x/N)\), \(F_x=\sum_zG(z)g_{x+z}^2\) and \(u_x=g_x\sqrt{F_x}\). The equality for \(u_x\) uses \(g\ge0\). For each coordinate vector \(e\),
\[
 (u_x-u_{x+e})^2
 \le2F_x(g_x-g_{x+e})^2
    +2g_{x+e}^2(\sqrt{F_x}-\sqrt{F_{x+e}})^2.
 \tag{4.2}
\]
The reverse triangle inequality in the weighted \(\ell^2\) representation of \(\sqrt{F_x}\) gives
\[
 (\sqrt{F_x}-\sqrt{F_{x+e}})^2
 \le\sum_zG(z)(g_{x+z}-g_{x+e+z})^2.
 \tag{4.3}
\]
Each vector here has finite support, so summability of \(G\) is unnecessary. Choose a fixed nonnegative smooth compact envelope \(h\) which is at least one on the support of \(g\) and its translates by vectors of length at most one. The mean-value theorem gives
\[
 (g_x-g_{x+e})^2\le C N^{-2}h(x/N).
 \tag{4.4}
\]
With \(M_N(h)=\sum_xh(x/N)\sigma_x\), [variance-field.md, (1.4), (3.2a)](variance-field.md) gives
\[
 \operatorname{Var}M_N(h)\le C_h\Gamma_N^2,
 \qquad V_N\ge c_g\Gamma_N^2.
 \tag{4.5}
\]
Consequently
\[
 \sum_xh(x/N)F_x
 =\operatorname{Cov}(M_N(h),M_N)
 \le C V_N.
 \tag{4.6}
\]
The sum of the second term of (4.2), after (4.3)–(4.4), is bounded by \(CN^{-2}\) times the covariance of \(M_N(h)\) with the one-lattice-step translate of \(M_N\). Translation invariance makes its variance exactly \(V_N\), so Cauchy–Schwarz and (4.5) give the same bound \(CN^{-2}V_N\). Sum (4.2) over the three orientations and all lattice sites. Extending \(u\) by zero outside \(\Lambda_N\), the resulting edge sum is exactly the Dirichlet quadratic form. The support has a fixed physical margin, so no uncontrolled boundary term occurs. Multiplication by \(N^2\) proves the first assertion of (4.1). Concavity of \(\lambda\mapsto\lambda^s\), applied to the probability weights \(|\langle u,e_k\rangle|^2/V_N\) in the eigenbasis of \(H_N\), proves the second. \(\square\)

Combining (2.4), (3.5) and (4.1) yields the main quantitative conclusion:
\[
 \boxed{\quad
 \delta_N\ge c_{g,s}(1+\mathcal T_{N,s})^{-3/(2s)},
 \qquad 0<s\le1.
 \quad}
 \tag{4.7}
\]
For any subsequence with \(\delta_{N_j}\to0\), this forces, for every fixed \(s\in(0,1]\),
\[
 \mathcal T_{N_j,s}\ge c'_{g,s}\delta_{N_j}^{-2s/3}-1.
 \tag{4.8}
\]
Thus a Gaussian branch must develop a divergent original-source fractional pair response at every positive fractional order. Uniform boundedness of \(\mathcal T_{N,s}\) for just one \(s>0\) would prove \(\inf_N\delta_N>0\) after discarding finitely many small \(N\). Conversely, bounded response is not claimed necessary for a positive deficit. In particular, an \(s=1\) energy bound may be unnecessarily strong.

## 5. A single diffusive scale and the noncommuting limits

On source sites define
\[
 \eta_N(x,y)=\frac{C_N(x,y)}{F_{N,x}F_{N,y}},\qquad
 R_N(x,y)=\frac{V_NL_N(x,y)}{F_{N,x}F_{N,y}}.
 \tag{5.1}
\]
Equation (1.3) gives a positive semidefinite correlation matrix \(R_N\) with diagonal one and entries in \([0,1]\). Thus
\[
 \eta_N(x,y)=2(1-R_N(x,y))\in[0,2],\qquad
 \eta_N(x,x)=0.
 \tag{5.2}
\]
Equivalently, \(\eta_N(x,y)\) is the squared distance between unit Gram vectors for \(R_N\). This is a normalized even-channel quantity; it is not the distance between original spins in their ordinary two-point Hilbert space.

Put \(P_{N,t}=e^{-tH_N}\), and define
\[
 b_N(t)=\frac{u_N^TP_{N,t}u_N}{V_N},\qquad
 \mathcal F_N(t)=\frac1{V_N}\sum_{x,y}P_{N,t}(x,y)
          u_{N,x}u_{N,y}\eta_N(x,y),
 \tag{5.3}
\]
where only positive source sites contribute. The exact identity (3.2) becomes
\[
 \operatorname{Tr}(A_NP_{N,t})=b_N(t)-\tfrac12\mathcal F_N(t).
 \tag{5.4}
\]
Since \(e^{-t\lambda}\ge1-t\lambda\), (4.1) implies
\[
 1-C_gt\le b_N(t)\le1,
 \qquad 0\le\mathcal F_N(t)\le2b_N(t)\le2.
 \tag{5.5}
\]
The upper bound on \(\mathcal F\) follows also directly from (5.2) and the nonnegative entries of \(P\); positivity of the trace in (5.4) is consistent with it. Equations (1.5), (2.6) for \(s=1\), and (5.4) give
\[
 \boxed{\quad
 \delta_N\ge c_Rt^{3/2}
 \big[1-C_gt-\tfrac12\mathcal F_N(t)\big]_+^2,
 \qquad 0<t\le1.
 \quad}
 \tag{5.6}
\]
Here \([a]_+=\max(a,0)\). Thus it suffices to find a fixed \(t>0\) and \(\epsilon>0\), independent of \(N\), such that
\(\mathcal F_N(t)\le2(1-C_gt-\epsilon)\). This weaker criterion needs a gap at one physical diffusive scale, rather than control of a whole fractional energy.

If \(\delta_{N_j}\to0\), Hilbert–Schmidt Cauchy–Schwarz instead gives the exact quantitative saturation statement
\[
 0\le2b_{N_j}(t)-\mathcal F_{N_j}(t)
 \le C_R\sqrt{\delta_{N_j}}\,t^{-3/4},
 \qquad 0<t\le1.
 \tag{5.7}
\]
In particular
\[
 \lim_{t\downarrow0}\liminf_{j\to\infty}\mathcal F_{N_j}(t)
 =\lim_{t\downarrow0}\limsup_{j\to\infty}\mathcal F_{N_j}(t)=2,
 \quad\text{whereas}\quad
 \lim_{t\downarrow0}\mathcal F_N(t)=0\quad\text{for each fixed }N.
 \tag{5.8}
\]
The latter assertion follows from \(P_{N,t}\to I\) and \(\eta_N(x,x)=0\). These are explicitly ordered limits. Fixed-source continuity does not give the uniform continuity that would exclude (5.8).

For \(0<s<1\), Tonelli's theorem and (3.3) give the further exact formula
\[
 \mathcal T_{N,s}
 =\frac{s}{2\Gamma(1-s)}
   \int_0^\infty \mathcal F_N(t)\,\frac{dt}{t^{1+s}}.
 \tag{5.9}
\]
For each fixed finite \(N\), the integral converges at zero because the finite-matrix semigroup has \(\mathcal F_N(t)=O_N(t)\); convergence at infinity follows from (5.5). A scale-uniform bound \(\mathcal F_N(t)\le C t^\gamma\) on \(0<t\le1\), for any \(\gamma>0\), would therefore bound \(\mathcal T_{N,s}\) whenever \(0<s<\min(1,\gamma)\). This averaged input is weaker than the pointwise condition in the next section.

## 6. A concrete positive-exponent fusion input that would close the gap

Consider the following currently **unproved** estimate, with \(\alpha\in(0,2]\) and \(C<\infty\) independent of \(N\):
\[
 \eta_N(x,y)\le C\min\{(|x-y|/N)^\alpha,1\}
 \quad\text{whenever }w_{N,x}w_{N,y}>0.
 \tag{6.1}
\]
If (6.1) holds, then \(\sup_N\mathcal T_{N,s}<\infty\) for every \(0<s<\alpha/2\), and (4.7) proves a uniform positive fourth deficit.

Here is a direct proof that requires no uninspected fractional-kernel estimate. Set \(q_N(x,y)=\min\{(|x-y|/N)^\alpha,1\}\). From \(2u_xu_y\le u_x^2+u_y^2\), symmetry, and \(\sum_xu_x^2=V_N\),
\[
 \mathcal T_{N,s}
 \le\frac{C}{2V_N}\sum_xu_x^2
         \sum_{y\ne x}J_{N,s}(x,y)q_N(x,y).
 \tag{6.2}
\]
Let \(X_r\) be the whole-lattice continuous-time nearest-neighbor walk whose generator is \(-\Delta\), with rate one along each of the six edges. The killed kernel satisfies
\[
 P_{N,t}(x,y)=\mathbb P_x(X_{N^2t}=y,\ \tau_{\Lambda_N}>N^2t).
 \tag{6.3}
\]
Its positive subordination kernel therefore obeys
\[
 \begin{split}
 \sum_{y\ne x}J_{N,s}(x,y)q_N(x,y)
 &\le\frac{s}{\Gamma(1-s)}
 \int_0^\infty t^{-1-s}
     \mathbb E_x q_N(x,X_{N^2t})\,dt\\
 &\le\frac{s}{\Gamma(1-s)}
 \int_0^\infty t^{-1-s}\min\{(6t)^{\alpha/2},1\}\,dt<\infty.
 \end{split}
 \tag{6.4}
\]
For the second inequality, \(\mathbb E_x|X_{N^2t}-x|^2=6N^2t\), concavity gives the \(\alpha\)-moment bound for \(\alpha\le2\), and the truncation is at most one. The final integral is finite precisely when \(0<s<\alpha/2\). Killing can only decrease the positive expectation. This proves the claimed uniform estimate and handles all microscopic distances without a continuum substitution. Equivalently the same argument applied to (5.3) gives \(\mathcal F_N(t)\le C\min\{(6t)^{\alpha/2},1\}\).

The requirement is a positive fusion exponent for the **normalized covariance of the two-spin product with the square of the growing source**. Smoothness of the limiting two-point kernel off the diagonal does not supply it. Nor does the pointwise bound \(0\le\eta_N\le2\), which gives no small-distance gain. No numerical prediction for a three-dimensional scaling dimension is used in this theorem.

## 7. Source assessment, relation to overlap uniqueness, and failures retained

The peer material was read at the single fixed commit [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/tree/f245ef496b4de1c8fba44871c6b1f1f2afa9163c), including both main notes and their review notes. Those review notes are useful records, but are not treated as independent verification by this unit.

**Annealed matrix positivity.** The signed-field hypothesis in DSS Corollary 1.3 was checked against the primary source, and the finite Hessian argument, diagonal normalization, and purity inequality used here were independently reconstructed in §1. The source weighting in (1.2) is the original \(w_aw_bG_{ab}/V\), not an adaptively reweighted or freshly normalized remainder source. The original-source spin formula (1.1) is sufficient for all new results, so no unproved infinite-current disintegration is hidden in the proof. The peer's homogeneous finite transitive calculation is not transferred to this nonhomogeneous infinite critical source; §§2–4 supply the additional argument needed here.

**Replica-zero constraint.** The peer [replica-zero-constraint.md](https://github.com/TheorySwampland/ising-model/blob/f245ef496b4de1c8fba44871c6b1f1f2afa9163c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/replica-zero-constraint.md) uses its exact deletion identity
\[
 (\phi')^2-\phi\phi''=V\,\mathbb E_{Q_w}\phi_{H\setminus K}^2
 \tag{7.1}
\]
for the characteristic function of the finite source. The consequences about zeros were checked algebraically: if a parent zero has order \(m\), the left side has leading coefficient \(m a^2(t-t_0)^{2m-2}\), where \(a=\phi^{(m)}(t_0)/m!\). Positivity of the right side forces every positive-weight remainder to vanish to order at least \(m-1\), and fixes the corresponding mean squared leading coefficient. A source-erasing event of probability \(q>0\) makes every scalar zero simple; the peer's finite-tree lower bound for \(q\) decreases with the tree size. Consequently this does not control the first standardized zero uniformly for our sources with growing support. The input deletion identity (7.1) is credited to that peer's construction; it is not a premise of §§1–6, and this paragraph is an independent audit of its stated zero consequences rather than a claim to reprove its entire current construction. Simple finite-source zeros and quantitative strictness at fixed volume are compatible with a vanishing normalized fourth deficit.

**Our quenched overlap result.** [critical-deficit.md](critical-deficit.md), independently reviewed in [review-critical-deficit.md](review-critical-deficit.md), proves uniqueness on each actual overlap-induced graph at coupling \(2\beta_c\). Its finite comparison averages over the actual free-pair overlap marginal and gives
\(\mathbb E p_{S,B}(x)\le m_B^+(x)\to0\) for fixed \(x\) along a growing buffer. Its total-variation consequence is for a fixed finite window. None of these statements estimates \(\mathcal F_N(t)\) uniformly in the growing original source, or bounds the weighted integral (5.9). The overlap marginal and the source-weighted deletion law \(Q_w\) are different measures; identifying them would discard precisely a normalization and a tilt that matter here. Thus the overlap result does not presently exclude the noncommuting limits (5.8).

**Discarded shortcuts.** Entrywise deletion domination alone does not prove matrix positivity; the DSS Hessian is essential to the present proof. Covariance-operator norm compactness alone does not prevent unit trace from moving to higher spatial frequencies. A microscopic strict bond bound without a power of \(|x-y|/N\) does not close (6.4). Demanding a uniformly bounded full nearest-neighbor energy is stronger than needed; all \(s>0\) are retained to avoid imposing this unnecessarily. No tree, strip, or weak-coupling graph example is promoted to a counterexample for the specified critical \(\mathbb Z^3\) state.

**Gaussianity dependency and subsequence quantifiers.** If \(\mathcal T_{N,s}\) is uniformly bounded for one fixed \(s>0\) at every \(N\ge N_g\), then (4.7) makes \(\delta_N\) uniformly positive there. Since \(V_N/\Gamma_N^2\) is bounded above and bounded away from zero, and moments converge along each block-variance field-law subsequence,
\[
 -\kappa_4\bigl(\Psi_N(g^2)\bigr)
 =2\delta_N\bigl(V_N/\Gamma_N^2\bigr)^2
\]
stays bounded away from zero. Thus **every** block-variance tangent law is non-Gaussian. If the response bound holds only on an unbounded subsequence, compactness gives **at least one** non-Gaussian tangent, and every tangent selected along that controlled subsequence is non-Gaussian; no conclusion about the other subsequences follows. The converse interpretation of vanishing fourth-defect measures uses [gaussian-detection-repair.md](gaussian-detection-repair.md), whose all-order estimate has a Gaussian spectator moment. The withdrawn ADC actual-spectator upper formula is not used anywhere above. Fixed-power normalization, uniqueness of the field limit, and conformal covariance remain separate unsolved requirements even if this fourth-defect criterion is eventually closed.

The actionable remaining estimate is now explicit: prove a uniform gap in (5.6), an integrable small-time bound for \(\mathcal F_N\), or a positive normalized fusion exponent such as (6.1) in the actual critical model. Sections 2–6 show exactly how such an estimate yields the required nonvanishing fourth amplitude and quantify what a Gaussian branch would force if it fails.
