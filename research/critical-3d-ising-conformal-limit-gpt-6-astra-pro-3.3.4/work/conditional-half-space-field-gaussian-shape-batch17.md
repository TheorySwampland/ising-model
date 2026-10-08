# Actual half-space conditional fields: Hilbert Gaussian shape and uniform plane-channel reduction

2026-10-08 UTC, batch 17. Author: root. **Author v1, frozen only after its separate identity record; complete nonauthor review is required before adoption.**

On a given same-SQ branch with vanishing original Gaussian-source fourth defect, the finite smooth-source conditional Gaussian rigidity of peer GR extends to a localized negative Sobolev field. Its actual conditional covariance converges in trace norm, in every finite moment. The resulting conditional-law comparison is uniform over every channel generated from the complete microscopic plane and independent auxiliary randomness, even if the channel and its strengths depend on the scale. It reduces the remaining hard/soft recovery problem to the actual plane conditional mean. It does not prove that this mean is observable from a prescribed macroscopic trace.

The probability rigidity theorem and its finite-source Ising application are credited to the complete [peer GR main](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/hard-plane-conditional-gaussian-rigidity.md) and [complete GR review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/review-hard-plane-conditional-gaussian-rigidity.md). Their fixed source identities and the author's actual reading scope are specified in Section 10. The new work here is the field topology, uniform Hilbert tails, trace-class covariance passage, and the quantitative-in-the-shape-error reduction for arbitrary genuine plane channels. No new proof or priority claim is made for the finite-dimensional rigidity theorem.

## 1. The original experiment and the only Gaussianizing premise

Keep the exact critical zero-field nearest-neighbor Ising state in the full problem, and let
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 V_R=E\left(\sum_xw_R(x)\sigma_x\right)^2,\qquad
 \Phi_R(f)=V_R^{-1/2}\sum_xf(x/R)\sigma_x,\qquad
 \delta_R=-\frac{\kappa_4(\sum_xw_R(x)\sigma_x)}{2V_R^2}.
 \tag{CGF1}
\]
Consider an already given SQ sequence \(R\to\infty\) on which \(\delta_R\to0\). Neither existence of such a sequence nor a failure of non-Gaussianity is asserted. The normalization in CGF1 is the original variance normalization. It is not the fixed pure power required in the full problem.

Write \(D=\{u_1>0\}\), \(P=\{x_1=0\}\), \(\theta(u_1,u_\parallel)=(-u_1,u_\parallel)\), and \(\mathcal P=\sigma(\sigma_x:x\in P)\). The actual complete-plane product property used and proved through peer PD/GR says that the two half-space configurations are conditionally independent given \(\mathcal P\), and reflection identifies their conditional laws. This statement concerns the original infinite critical state; finite free boxes are not treated as translation invariant. No sampled current, deleted domain, posterior spin law, or substituted Gaussian field defines \(\mathcal P\).

We use two precise inputs from the adopted finite-source theory.

* For each fixed finite family of real smooth sources supported a positive distance inside \(D\), the joint vector of sources and reflected sources converges to a centered Gaussian vector after passage to one further covariance-convergent sublist of the given branch.
* If \(\eta_R=\mathcal L(Z_R\mid\mathcal P)\) is that actual vector kernel, \(m_R=E(Z_R\mid\mathcal P)\), and the limiting Gaussian block covariance is \(\left(\begin{smallmatrix}\Sigma&A\\A&\Sigma\end{smallmatrix}\right)\), then
  \[
  E W_2^2\bigl(\eta_R,N(m_R,\Sigma-A)\bigr)\longrightarrow0,
  \quad m_R\Rightarrow N(0,A),
  \quad \operatorname{Cov}(Z_R\mid\mathcal P)\longrightarrow\Sigma-A
  \ \hbox{in every finite }L^p .
  \tag{CGF2}
  \]

These are GR23--GR24 and their stated finite-vector extension. They allow singular covariances. GR supplies a complete rigidity and stability proof; it does not identify \(m_R\) with a function of a previously chosen coarsening of the plane. The first input uses the original Binder defect and labelled ferromagnetic Wick bounds, rather than assuming a new Gaussian prior. We next record the uniform version of the latter bounds that is needed for infinitely many field coordinates.

## 2. A fixed local Hilbert topology and a summable coordinate tail

Fix a real \(\chi\in C_c^\infty(D)\). Choose a three-dimensional flat torus \(\mathbb T_L^3\) whose fundamental domain contains \(\operatorname{supp}\chi\) in its interior. Fix \(s>3/2\) and the real Hilbert space
\[
 H=H^{-s}(\mathbb T_L^3),\qquad
 \|u\|_H^2=\sum_j h_j|u(e_j)|^2,\qquad
 h_j=(1+|\kappa_j|^2)^{-s}.
 \tag{CGF3}
\]
Here \(e_j\) is a real \(L^2\)-orthonormal trigonometric eigenbasis, \(\kappa_j\) its frequency, with \(\sup_j\|e_j\|_\infty<\infty\). Repeated frequencies and the zero mode are included. Let \(P_N\) be the orthogonal projection onto frequencies at most \(N\), and \(Q_N=I-P_N\). The cutoff may be chosen along any increasing sequence containing all frequencies. Put
\[
 \tau_N=\sum_{|\kappa_j|>N}h_j\le C_{L,s}(1+N)^{3-2s}\longrightarrow0.
 \tag{CGF4}
\]
The Hilbert orthonormal coordinates are \(\sqrt{h_j}u(e_j)\); no \(L^2\) and \(H^{-s}\) covariance matrices are silently identified.

Define actual field variables
\[
 F_R=\chi\Phi_R,\qquad F_R'=\chi(\theta\Phi_R),\qquad
 F_R(e_j)=\Phi_R(\chi e_j),\quad
 F_R'(e_j)=\Phi_R((\chi e_j)\circ\theta).
 \tag{CGF5}
\]
At every fixed \(R\), these are finite linear combinations of point masses, hence are \(H\)-valued. The condition \(s>3/2\) ensures this atomic embedding and the summability in CGF4; it is not an assertion about the critical spin dimension. The reflected source is supported in the actual negative half-space.

There is a constant \(K_\chi\), independent of \(j\) and \(R\), with
\[
 |\chi(u)e_j(u)|\le K_\chi e^{-|u|^2/2}.
\]
For each integer \(p\ge1\), expand the even moment with labelled physical sites. Nonnegative zero-field even correlations and the labelled Wick upper bound give
\[
 \begin{split}
 E|F_R(e_j)|^{2p}
 &\le V_R^{-p}
       \sum_{x_1,\ldots,x_{2p}}\prod_a|\chi(x_a/R)e_j(x_a/R)|
                         E\prod_a\sigma_{x_a}\\
 &\le (2p-1)!!\,K_\chi^{2p}.
 \end{split}
 \tag{CGF6}
\]
Repeated sites are retained in this expansion. This is a moment comparison, not a false pointwise domination between signed spin sums. Reflection gives the same bound for \(F_R'\). Minkowski's inequality for the nonnegative series now yields
\[
 \left\|\|Q_NF_R\|_H^2\right\|_{L^p}
 +\left\|\|Q_NF_R'\|_H^2\right\|_{L^p}
 \le C_{p,\chi,L,s}\tau_N .
 \tag{CGF7}
\]
The same estimate with the full frequency sum gives uniform moments of every finite order for both Hilbert norms. Noninteger moment orders follow from an integer upper order. In particular, the estimates are uniform in the increasing frequency cutoff; no derivative norm of \(e_j\) occurs.

Define Bochner conditional moments in this separable Hilbert space:
\[
 M_R=E(F_R\mid\mathcal P)=E(F_R'\mid\mathcal P),\qquad
 C_R=E\bigl[(F_R-M_R)\otimes(F_R-M_R)\mid\mathcal P\bigr].
 \tag{CGF8}
\]
We use \(u\otimes v:z\mapsto u\langle v,z\rangle_H\). Thus \(C_R\) is almost surely positive trace class. Conditional Jensen and the variance identity show, for every finite \(p\ge1\),
\[
 \left\|\|Q_NM_R\|_H^2\right\|_{L^p}\le C_p\tau_N,\qquad
 \|\operatorname{Tr}(Q_NC_RQ_N)\|_{L^p}\le C_p\tau_N,
 \qquad \|\operatorname{Tr}C_R\|_{L^p}\le C_p.
 \tag{CGF9}
\]
For the middle inequality, the trace equals
\(E(\|Q_NF_R\|_H^2\mid\mathcal P)-\|Q_NM_R\|_H^2\), so it is bounded by the first nonnegative conditional term. These estimates hold in the original state before any observation is introduced.

## 3. A Hilbert Gaussian pair on one declared sublist

Select one further sublist on which the covariances of the countably many fixed sources \(\chi e_j\) and their reflections converge. This diagonal selection is performed inside the given \(\delta_R\to0\) branch. If a previously fixed Gaussian bulk sequence already supplies these limits, no additional selection is needed. It does not give a full-real-mesh limit or sequence independence.

Finite-dimensional Gaussian convergence from Section 1, together with CGF7, implies
\[
 (F_R,F_R')\Rightarrow (F,F')\quad\hbox{in }H\times H,\qquad
 (F,F')\sim N\left(0,
       \begin{pmatrix}\Sigma&A\\A&\Sigma\end{pmatrix}\right).
 \tag{CGF10}
\]
For completeness, approximate any bounded Lipschitz function by composition with \(P_N\oplus P_N\). Its expectation error is at most \(C\sqrt{\tau_N}\), uniformly in \(R\). The finite-block limits are consistent centered Gaussians, and their second-moment tails obey the same bound. They define a Gaussian measure on \(H\times H\); equivalently, their coordinate series is Cauchy in \(L^2(H\times H)\). First pass to the scale limit for fixed \(N\), then let \(N\) increase. This also proves tightness. Uniform higher norm moments from CGF7 give convergence of all continuous functions with polynomial growth, in particular all fixed norm moments.

The operators \(\Sigma,A,S=\Sigma-A\) are positive trace class. Indeed, at every scale,
\[
 \Sigma_R=E(F_R\otimes F_R),\qquad
 A_R=E(F_R\otimes F_R')=E(M_R\otimes M_R),\qquad
 \Sigma_R-A_R=E C_R\succeq0 .
 \tag{CGF11}
\]
The cross equality is the actual complete-plane conditional product property. It also proves positivity and symmetry of \(A_R\), which do not follow merely from a generic reflected Gaussian covariance matrix. Passing finite blocks and using CGF7--CGF9 gives
\[
 0\preceq A,S\preceq\Sigma,\qquad
 \operatorname{Tr}(Q_N\Sigma Q_N)\le C\tau_N .
 \tag{CGF12}
\]
The trace-norm passage can also be read directly from the elementary truncation estimate in Section 5. No inverse of \(A,\Sigma\), or \(S\) is needed.

## 4. Gaussian shape of the actual conditional Hilbert field

Let \(\eta_R=\mathcal L(F_R\mid\mathcal P)\in\mathcal P_2(H)\), and let \(\gamma_S=N_H(0,S)\). Define the nonnegative shape error
\[
 d_R=W_{2,H}^2\bigl(\eta_R,N_H(M_R,S)\bigr).
\]
For a fixed \(N\), the finite-dimensional input CGF2 applied to the Hilbert coordinates gives
\[
 \epsilon_{R,N}
 :=E W_{2,H}^2\bigl((P_N)_\#\eta_R,
             N_H(P_NM_R,P_NSP_N)\bigr)\longrightarrow0 .
 \tag{CGF13}
\]
The measures in CGF13 live in the finite-dimensional range of \(P_N\).

Translate both measures by the actual \(M_R\), project their centered versions, and use the Wasserstein triangle inequality. The projection coupling for a measure with itself gives
\[
 \begin{split}
 E d_R
 &\le 3\epsilon_{R,N}
    +3E\|Q_N(F_R-M_R)\|_H^2
    +3\operatorname{Tr}(Q_NSQ_N)\\
 &\le3\epsilon_{R,N}+C\tau_N.
 \end{split}
 \tag{CGF14}
\]
First \(R\to\infty\) for fixed \(N\), then \(N\to\infty\), proves
\[
 \boxed{\quad E W_{2,H}^2\bigl(\mathcal L(F_R\mid\mathcal P),
                       N_H(M_R,S)\bigr)\longrightarrow0.\quad}
 \tag{CGF15}
\]
The same conclusion holds in every finite \(L^p\) for the squared distance \(d_R\). In fact the independent coupling bounds
\[
 d_R\le2\operatorname{Tr}C_R+2\operatorname{Tr}S,
 \tag{CGF16}
\]
which has uniformly bounded moments of all orders by CGF9. Its mean tends to zero by CGF14, so truncation gives every finite power convergence. There is no asserted rate in \(R\): the finite-dimensional rigidity input is qualitative.

The mean field satisfies
\[
 M_R\Rightarrow M\sim N_H(0,A)
\]
with convergence of all continuous polynomial-growth expectations. This follows from finite-block GR and the uniform tails of \(M_R\). Conditional on the actual plane, the two half-space fields are iid with kernel \(\eta_R\), so the product coupling in CGF15 also gives
\[
 (M_R,F_R-M_R,F_R'-M_R)
 \Rightarrow (M,G_S,G_S'),
 \tag{CGF17}
\]
where the three limiting fields are independent and \(G_S,G_S'\) have law \(\gamma_S\). To see the independence without an illicit passage of sigma-fields, condition first on \(\mathcal P\), compare the two residual kernels to \(\gamma_S\otimes\gamma_S\) with squared transportation cost at most \(2d_R\), and only then pass the marginal law of \(M_R\).

An equivalent useful statement is that for every bounded Lipschitz \(h:H\to\mathbb R\) and every \(\mathcal P\)-measurable \(B_R\) with \(|B_R|\le1\),
\[
 \left|E B_R\left[h(F_R-M_R)-\int h\,d\gamma_S\right]\right|
 \le \operatorname{Lip}(h)\sqrt{E d_R}\longrightarrow0 .
 \tag{CGF18}
\]
The multiplier may depend on \(R\). This describes conditional residual shape, and makes no assertion about what part of \(M_R\) a coarse record retains.

## 5. Conditional covariance convergence in trace norm

If \(B\succeq0\) is trace class and \(P,Q=I-P\) are orthogonal projections, then
\[
 \|B-PBP\|_1
 \le\operatorname{Tr}(QBQ)
        +2\sqrt{\operatorname{Tr}(PBP)\operatorname{Tr}(QBQ)}
 \le\operatorname{Tr}(QBQ)
        +2\sqrt{\operatorname{Tr}B\,\operatorname{Tr}(QBQ)} .
 \tag{CGF19}
\]
Indeed \(B-PBP=QBQ+PBQ+QBP\), and
\(\|PBQ\|_1\le\|PB^{1/2}\|_2\|B^{1/2}Q\|_2\), by the trace-class product inequality. This proves CGF19 including singular \(B\).

Apply CGF19 to \(C_R\) and \(S\). Hölder and CGF9 give, for every finite \(p\ge1\),
\[
 \|\,\|C_R-P_NC_RP_N\|_1\,\|_{L^p}
       \le C_p(\tau_N+\sqrt{\tau_N}),\qquad
 \|S-P_NSP_N\|_1\le C(\tau_N+\sqrt{\tau_N}).
\]
For fixed \(N\), GR gives \(P_NC_RP_N\to P_NSP_N\) in every matrix \(L^p\); finite-dimensional norm equivalence permits the trace norm. Consequently
\[
 \boxed{\quad E\|C_R-S\|_1^p\longrightarrow0
                 \quad\hbox{for every finite }p\ge1.\quad}
 \tag{CGF20}
\]
The same truncation argument proves \(\Sigma_R\to\Sigma\) and \(A_R\to A\) in trace norm from CGF11.

In particular, CGF20 is uniform over dual sources in a fixed \(H^s\) unit ball. Such sources may be \(\mathcal P\)-measurable: after conditioning on \(\mathcal P\) their bilinear conditional covariance is defined by \(C_R\), and its error is bounded pointwise by \(\|C_R-S\|_1\) times their two dual norms. If the sources are random, the limiting bilinear form \(S\) is evaluated at those same realized sources. There is no uniformity for arbitrary individual lattice-site observables, sources with unbounded \(H^s\) norm, or a layer whose distance from the plane goes to zero with \(R\). These are different index classes.

## 6. Uniform reduction through every genuine plane-only observation

At each scale let \(Y_R\) take values in an arbitrary standard Borel space and be generated by a Markov kernel from the actual complete plane \(\mathcal P\). Auxiliary randomness is independent of both half-spaces given \(\mathcal P\). Thus
\[
 (F_R,F_R')\ \perp\!\!\!\perp\ Y_R\mid\mathcal P .
 \tag{CGF21}
\]
Examples include the exact plane itself, any coarsening, deterministic or randomly masked spin observations, and any finite or countable Gaussian channel with arbitrary deterministic profiles and strengths. Adaptive choices based on preceding plane-channel outputs are included if all their signals are functions of the plane and their additional randomness is independent. The choice may vary arbitrarily with \(R\). Observations of spins inside a half-space are not instances of CGF21.

Write \(\rho_{R,Y}=\mathcal L(M_R\mid Y_R)\), and let convolution denote addition of an independent \(\gamma_S\) field. Conditional mixing and quadratic transport give
\[
 \boxed{\quad
 E W_{2,H}^2\left(\mathcal L(F_R\mid Y_R),
                           \rho_{R,Y}*\gamma_S\right)
 \le E d_R\longrightarrow0.
 \quad}
 \tag{CGF22}
\]
The right side is independent of the observation kernel. Thus the supremum of the left side over all kernels satisfying CGF21 tends to zero. This does not require a small-strength expansion, an exchange of a strength limit with a scale limit, or a uniform posterior inequality. It follows from the stronger, actual complete-plane conditional shape.

Here are the mixture and measurability details. If \((\mu_z,\nu_z)\) is a measurable family of probability measures on a separable Hilbert space, and \(\pi\) is a mixing probability, then
\[
 W_2^2\left(\int\mu_z\,d\pi,\int\nu_z\,d\pi\right)
       \le\int W_2^2(\mu_z,\nu_z)\,d\pi .
 \tag{CGF23}
\]
Choose measurable \(\varepsilon\)-optimal couplings and mix them. One can avoid a selection assumption as follows. Approximate the Hilbert space by finite-image Borel quantizers that converge pointwise to the identity and in \(L^2\) under both averaged measures. Such quantizers are obtained by projecting to finitely many orthonormal coordinates, rounding on a bounded ball, and sending its exterior to zero. On each finite image choose an optimal finite transportation matrix measurably in its marginals, for example by lexicographic tie breaking in its finite linear program. Lift a matrix entry by the product of the two normalized restrictions to its cells. These are measurable kernels; zero-mass cells carry no weight. Their marginal projection errors tend to zero in \(L^2\). The ordinary triangle inequality and the finite transportation inequality then prove CGF23 by passage to the limit. The integrated cost is finite in this application by CGF9 and CGF16.

Apply CGF23 to the actual conditional law of the plane given \(Y_R\), with \(\mu_z=\eta_R(z)\) and \(\nu_z=N_H(M_R(z),S)\), and average over \(Y_R\). This proves CGF22 even for infinite records without introducing an idealized Gaussian spin experiment. The independent Gaussian in the comparison is a reference residual, not the prior or the observed plane.

There are also exact conditional-moment identities:
\[
 \begin{split}
 E(F_R\mid Y_R)&=E(M_R\mid Y_R),\\
 \operatorname{Cov}(F_R\mid Y_R)
       &=E(C_R\mid Y_R)+\operatorname{Cov}(M_R\mid Y_R),\\
 \operatorname{Cov}(F_R,F_R'\mid Y_R)
       &=\operatorname{Cov}(M_R\mid Y_R).
 \end{split}
 \tag{CGF24}
\]
The last cross covariance is the operator of the two centered fields and is positive and symmetric here. All identities follow by first conditioning on \((\mathcal P,Y_R)\), using CGF21 and actual conditional independence of the halves. They are finite-scale identities and do not rely on a Gaussian limit.

Conditional Jensen and CGF20 strengthen the second line to
\[
 \sup_{Y_R\ {\rm as\ in}\ {\rm CGF21}}
 E\left\|\operatorname{Cov}(F_R\mid Y_R)
      -S-\operatorname{Cov}(M_R\mid Y_R)\right\|_1^p
 \le E\|C_R-S\|_1^p\longrightarrow0 .
 \tag{CGF25}
\]
The exact Hilbert prediction-error decomposition is
\[
 E\|F_R-E(F_R\mid Y_R)\|_H^2
      =E\operatorname{Tr}C_R
          +E\|M_R-E(M_R\mid Y_R)\|_H^2 .
 \tag{CGF26}
\]
Thus complete-plane residual variance tends to \(\operatorname{Tr}S\), and any additional soft-channel loss is precisely the original \(M_R\) recovery error. Gaussianity of the marginal limit of \(M_R\) alone gives no value for this last term. The hard-plane energy tends to \(\operatorname{Tr}A\); for an individual fixed linear target, take the corresponding scalar specialization.

## 7. Compatible fields on the entire open half-space

The construction extends to one fixed Hilbert space encoding every compact subset of \(D\). This extension concerns the open half-space, not its boundary trace.

Choose compact sets \(K_j\uparrow D\) such that every compact subset of \(D\) is contained in some \(K_j\), and real \(\chi_j\in C_c^\infty(D)\) with \(\chi_j=1\) on a neighborhood of \(K_j\). Each support is put in its own torus, with the same fixed \(s>3/2\). Let \(H_j\) be the corresponding space, and choose \(B_j<\infty\) so that
\[
 \left\|\|\chi_j\Phi_R\|_{H_j}^2\right\|_{L^p}
       \le c_p B_j\qquad\hbox{for all }R\hbox{ and integers }p\ge1.
\]
Such a \(B_j\) is the square of the Gaussian-envelope constant times the full frequency weight sum; the factor \(c_p\) is the universal Wick moment factor. Pick
\[
 \omega_j=\frac{2^{-j}}{1+B_j},\qquad
 \mathscr H=\left\{(u_j):\sum_j\omega_j\|u_j\|_{H_j}^2<\infty\right\},
 \qquad \mathscr F_R=(\chi_j\Phi_R)_j .
 \tag{CGF27}
\]
Then the component tail has every-moment bound
\[
 \left\|\sum_{j>J}\omega_j\|\chi_j\Phi_R\|_{H_j}^2\right\|_{L^p}
      \le c_p\sum_{j>J}\omega_jB_j\longrightarrow0 .
\]
For the first \(J\) components, use the frequency tails of Section 2. These two truncations give exactly the finite-rank Hilbert approximation used in Sections 3--6. Diagonalize the countably many reflected sources once. CGF15, CGF17, CGF20, CGF22, and CGF24--CGF26 then hold in \(\mathscr H\).

The component fields have the compatibility relations
\(\chi_\ell(\chi_j\Phi_R)=\chi_j(\chi_\ell\Phi_R)\), interpreted as compactly supported distributions in \(\mathbb R^3\). Multiplication by each fixed smooth cutoff is continuous in the local negative Sobolev topology, so these relations pass to every limit. Together with the support in \(\operatorname{supp}\chi_j\), they give a unique distribution on \(D\): to evaluate on a compactly supported test \(f\), use component \(j\) with \(\chi_j=1\) near \(\operatorname{supp}f\). A larger such component gives the same answer by compatibility. Conditional means inherit the same linear relations; the limiting Gaussian covariance and residual laws are supported on this compatible subspace as well, since all its continuous linear defects have zero variance. Equivalently, this last support assertion follows by passing the actual residual pair in CGF17.

The weights in CGF27 define a fixed topology; they do not reweight the Ising state, change the source normalizer, or add a boundary condition. Very small distances to the plane occur only as later fixed members of the exhaustion. Uniform control of a moving microscopic boundary layer cannot be read from these weighted tails.

## 8. A precise obstruction to identifying the remaining mean from weak convergence

Here is a probability diagnostic, not an Ising construction or a counterexample to the original problem. Let \(M,T,G,G'\) be independent standard real Gaussians. Put
\[
 F=M+G,\qquad F'=M+G',\qquad \mathcal P=\sigma(M,T).
\]
The conditional kernel is exactly \(N(M,1)\), and the pair is jointly Gaussian. Choose any Borel bijection \(h:\mathbb R\to(0,1)\), for example \(h(m)=(1+e^{-m})^{-1}\), and for integers \(n\ge2\) define the genuine \(\mathcal P\)-measurable exact observation
\[
 T_n=\frac{\lfloor nT\rfloor}{n}+\frac{h(M)}{n^2}.
 \tag{CGF28}
\]
Then \(|T_n-T|\le n^{-1}+n^{-2}\), so \((F,F',T_n)\) converges jointly to the Gaussian vector \((F,F',T)\) with all moments. Nevertheless
\[
 h(M)=n\left(nT_n-\lfloor nT_n\rfloor\right),\qquad
 E(F\mid T_n)=M,\qquad E\{E(F\mid T_n)^2\}=1 .
 \tag{CGF29}
\]
Indeed \(nT_n=\lfloor nT\rfloor+h(M)/n\), whose fractional part is \(h(M)/n\), including when \(T<0\). The limiting exact observation \(T\) is independent of \(F\), and its prediction is zero. Thus joint Gaussian convergence, uniform moments, and even exact conditional Gaussian shape at every scale do not identify the limit of conditional means with conditioning on the limiting record. The issue is the information retained at vanishing precision scales. Adding a fixed nonzero observation noise is a different experiment; this example does not assert an obstruction for that experiment or for the actual Ising plane.

CGF22 remains exactly valid in this example. The uncomputed object is \(\mathcal L(M\mid T_n)\), not the residual Gaussian shape. This explains why the uniformity of CGF22 over all channels cannot itself imply hard/soft recovery.

## 9. What this closes, and what remains open

The theorem closes a field-topology gap in the actual complete-plane conditional Gaussian branch. One fixed negative Sobolev Hilbert space, or the fixed weighted exhaustion of the open half-space, supports the conditional-law comparison and every finite trace-norm moment. Smooth sources with bounded dual norms, including plane-adapted choices, are covered together. Every observation obtained from the actual plane has the same residual Gaussian comparison error.

The remaining variable is the original field \(M_R=E(\chi\Phi_R\mid\mathcal P)\), or its exhaustion. It has Gaussian marginal limits on the declared branch, but its coupling to a chosen macroscopic trace or noisy plane record still needs proof. The scalar hard/soft excess in LR/PC28 is an observability question for this variable. Neither CGF15 nor CGF25 proves that excess is zero, bounds the LR signed positive-time covariance vector, or yields a scale-independent original four-point amplitude. No current-law lower bound is inferred.

This Hilbert space is a space of spin distributions. It is not the current-component Hilbert space of peer IHR and not the deterministic-coefficient spin linear prediction space of LR. The three notions have different objects and different completeness statements. None is identified with the others.

The original target remains open: a fixed pure-power normalization, the full real mesh rather than a variance-normalized SQ sublist, uniqueness and all Schwartz mixed moments, non-Gaussianity, the full OS package and complete Möbius covariance are not established by this conditional result.

## 10. Fixed sources, actual reading, and review boundary

All peer identities below are at the complete, untruncated start tree of main commit
\(49750f735354bbf8060266fbb64bbda159d47dee\).

| Actual input | Fixed Git blob | Actual author reading in this batch |
|---|---|---|
| 3.3.3, hard-plane-conditional-gaussian-rigidity.md | 6535c13e46e50e1791cef7b128a13776c1a06ea2 | Full canonical 324 LF; the initially truncated combined output was completed by a separate 265--324 LF read |
| 3.3.3, review-hard-plane-conditional-gaussian-rigidity.md | 3d6bf7f8251ea4302c38316290c157fd6e847970 | Full canonical 284 LF in an untruncated output |
| Full original own-unit problem and ENTRY | Retained baseline, full identities in the batch source index | Full problem reread this batch; ENTRY reread for task and authority |

The GR main has SHA256 94fe0e408ed77c8614d3337c391ca280fd96d0a7afdfb5377cb85e58fa5cb15a (26,165 bytes); its complete review has SHA256 8816f127f5bbc7a538c7e81aca3bfb6a0a992e311ef65c00f322378759fa419e (30,226 bytes). Both were checked against the fixed recursive Git tree. The canonical mains include later adoption text; their earlier author-freeze line counts differ, as disclosed in their own histories.

The probability theorem is attributed by GR to Yushu Zheng and Qi Zhou, Gaussian rigidity for infinite exchangeable sequences, arXiv:2606.25976v1. Fresh official abstract and HTML access attempts by this author returned disabled-access errors; this batch does not claim a fresh full reading of that paper. It relies on the complete self-contained GR proof and its complete review, both actually read. GR's own later source audit is not converted into a claim of reading by this author. The earlier labelled Wick and complete-plane product inputs retain their established provenance through those adopted proofs; no fresh reading of every ancestor is claimed.

Two peer IHR files were also fetched and hash checked during initial direction selection, but were not read by this author and are not mathematical premises here. Their presence in a cache must not be recorded as a full audit. A separate bounded official 2016 bootstrap-paper abstract retrieval concerns research orientation only and is not a premise for CGF.

No numerical test is proposed for the analytic Hilbert or conditional-mixture proofs, nor for the exact arithmetic diagnostic CGF28--CGF29. The author freeze and a subsequent complete nonauthor review must be recorded independently before these claims enter the batch's adopted status. All earlier proof bodies and other units remain read-only.
