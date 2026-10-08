# A microscopic force sector and the weak Stein interface

**Unit:** Ising 3.3.7.  
**Batch:** 004.  
**Author:** spectral_bridge.  
**Date:** 2026-10-08 UTC.  
**Repository snapshot:** `3a3508a4335e81173eb42b3517cce6b2e4fddad2`.  
**Status:** original-state propositions and an obstruction to a specified spectral closure. A positive fourth-deficit gap is not proved.

## 1. Outcome and the proposed connection

The candidate connection was to fourth-moment theorems for Markov chaos: an observable in a suitable eigenspace of a diffusion generator can be analyzed through its carré du champ and low-degree orthogonal polynomials. Two hypotheses of that mechanism are substantial here. The microscopic Ising generator is a jump generator, and the raw growing spin source need not approximate an eigenfunction after a change of clock.

This note proves a stronger failure of the second hypothesis in the exact model. The raw Gaussian-shaped positive source has an asymptotically vanishing Dirichlet energy, but a fixed interval of microscopic rates retains a positive fraction of its **energy-weighted** spectral measure. The corresponding part of the normalized microscopic force diverges in `L²`. Its small source variance does not contribute a positive fourth-deficit gap by itself.

At the same time, the normalized carré du champ converges to one in `L²`. Consequently the microscopic force obeys a weak Stein integration-by-parts identity when tested against smooth functions of the source. The strong `L²` failure and this weak scalar identity coexist. The distinction identifies which projection a future nonlinear effective-force argument must actually control.

Every expectation below is in the prescribed critical free state
\(\mu=\mu_{\beta_c}^{\mathrm f}\) on the **full** lattice `Z³`, at unit nearest-neighbor coupling, zero field, and rate one per site. Put \(\beta=\beta_c\),
\[
 m_x=\tanh\!\left(\beta\sum_{z\sim x}\sigma_z\right),\qquad
 v_x=1-m_x^2,\qquad f_x=\sigma_x-m_x,\qquad H=-L.
 \tag{SB1}
\]
Thus \(H\sigma_x=f_x\). The closed generator, its constant kernel, critical uniqueness and tail triviality are the previously audited original-state construction in [semigroup-stein.md](semigroup-stein.md), Section 5. No finite-volume dynamical limit is substituted for it.

The new local input is a degree-five conditional component, with explicit constants
\[
 \begin{split}
 v_*&=\operatorname{sech}^2(6\beta)>0,\\
 c_5&=\frac{\tanh(6\beta)-4\tanh(4\beta)+5\tanh(2\beta)}{32}
 =\frac{\tanh^5(2\beta)}{2[1+\tanh^2(2\beta)][1+3\tanh^2(2\beta)]}>0,\\
 k_*&=3c_5^2v_*^5>0,\qquad C_3=(1+6\tanh\beta)^2.
 \end{split}
 \tag{SB2}
\]
The constants are not claimed to be sharp. No numerical value of \(\beta_c\), static exponent, or mixing rate is needed.

## 2. The local force has finite-range covariance and positive bulk variance

Let \(a\) be any finitely supported real coefficient vector, let
\(F_a=\sum_xa_x\sigma_x\), and write
\[
 S(a)=\sum_xa_x^2,\qquad
 \nabla(a)=\sum_{x\in\mathbb Z^3}\sum_{j=1}^3(a_{x+e_j}-a_x)^2,
 \qquad \nu=Ev_0\in[v_*,1].
\]
All three assertions in the following proposition also hold for a fixed real `ℓ¹` source.

### Proposition SB1

There is a constant \(q>0\), depending on the actual state, such that
\[
 \begin{split}
 \langle F_a,HF_a\rangle&=\nu S(a),\\
 \|HF_a\|_2^2&=\kappa S(a)+q\nabla(a),\qquad
 \kappa=\nu-6q\ge k_*>0,\\
 \|H^{3/2}F_a\|_2^2&\le C_3 S(a).
 \end{split}
 \tag{SB3}
\]
In particular, the middle bound has a strictly positive bulk term even for arbitrarily slowly varying coefficients.

**Conditional orthogonality.** For any bounded observable \(G\), conditioning only spin \(x\) gives
\[
 E[f_xG]=E[v_x\delta_xG],\qquad
 \delta_xG=\tfrac12[G(x+)-G(x-)].
 \tag{SB4}
\]
It follows that \(E[f_x\sigma_y]=\nu\mathbf1_{x=y}\), and
\[
 E[f_xf_y]=
 \begin{cases}
 \nu,&x=y,\\
 -E[v_x\delta_xm_y],&x\sim y,\\
 0,&x\ne y,\ x\not\sim y.
 \end{cases}
 \tag{SB5}
\]
The last line is exact: \(f_y\) then does not depend on \(\sigma_x\). It does not claim that separated forces are independent. Since every interaction is positive and finite, \(\delta_xm_y>0\) on an edge. Translation and cubic symmetries give the same value
\(q=E[v_0\delta_0m_{e_1}]>0\) on every nearest-neighbor edge. Expanding the force square yields
\[
 \|HF_a\|_2^2
 =\nu\sum_xa_x^2-q\sum_x\sum_{y\sim x}a_xa_y
 =(\nu-6q)S(a)+q\nabla(a).
 \tag{SB6}
\]
The coefficient covariance being positive semidefinite would only give \(\kappa\ge0\). The next argument proves strict positivity uniformly over all sources.

**A degree-five component cannot cancel.** Split the full cubic lattice into its even and odd sublattices. Condition on all odd spins. The even spins are conditionally independent, with means \(m_e\) and variances \(v_e\ge v_*\). This follows directly from the nearest-neighbor Gibbs specification: there are no even-even interactions. Let \(z_e=\sigma_e-m_e\). The products \(z_A=\prod_{e\in A}z_e\) over distinct finite even-site sets are conditionally orthogonal, and their squared norms are \(\prod_{e\in A}v_e\).

For an odd center \(o\), its conditional mean, as a function of its six even neighbors, has the unique multilinear expansion
\[
 m_o=\sum_{r\in\{1,3,5\}}c_r
       \sum_{\substack{A\subset N(o)\\|A|=r}}\prod_{e\in A}\sigma_e.
 \tag{SB7}
\]
Permutation symmetry makes the coefficient depend only on the degree; spin-flip oddness removes all even degrees, in particular degree six. Walsh averaging on the six neighbor spins gives the coefficient \(c_5\) in SB2. To verify its positive rational form, set \(t=\tanh(2\beta)\), substitute
\(\tanh(4\beta)=2t/(1+t^2)\) and
\(\tanh(6\beta)=(3t+t^3)/(1+3t^2)\), and combine the three numerators. The result is \(16t^5\) before division by 32.

Replacing every even spin by \(z_e+m_e\) does not change the coefficient of any degree-five product in SB7: no degree-six monomial exists to contribute after centering. The coefficient of \(z_A\), for any five-element \(A\subset N(o)\), in
\[
 HF_a=\sum_{e\text{ even}}a_e(\sigma_e-m_e)
       +\sum_{o\text{ odd}}a_o(\sigma_o-m_o)
\]
is therefore exactly \(-a_oc_5\).

There is no cancellation from another odd center. Two distinct sites of the same parity in `Z³` have at most two common nearest neighbors. Indeed, a common neighbor gives a displacement of `ℓ¹` length two: a displacement \(\pm2e_j\) has one common neighbor, and \(\pm e_j\pm e_k\), \(j\ne k\), has two. Other displacements have none. Thus a five-site set contained in \(N(o)\) cannot be contained in \(N(o')\) for \(o'\ne o\). For each center its six five-site subsets are also distinct.

Bessel's inequality for these conditional orthogonal products consequently gives
\[
 E[(HF_a)^2\mid\sigma_{\rm odd}]
 \ge\operatorname{Var}(HF_a\mid\sigma_{\rm odd})
 \ge6c_5^2v_*^5\sum_{o\text{ odd}}a_o^2.
 \tag{SB8}
\]
Conditioning the other parity gives the same inequality with the sum over even centers. Adding the integrated bounds and dividing by two proves
\[
 \boxed{\ \|HF_a\|_2^2\ge k_*S(a).\ }
 \tag{SB9}
\]
This argument uses the six-neighbor geometry of the full original lattice, even if the source has finite support. A finite free graph with missing neighbors is not silently covered by SB9. Applying SB6 and SB9 to indicators of successively larger cubic boxes, for which \(\nabla(a)/S(a)\to0\), proves \(\kappa\ge k_*\).

**The third spectral moment.** Differentiating the local force gives
\[
 \delta_z(HF_a)=a_z-\sum_{x\sim z}a_x\delta_zm_x,
 \qquad 0<\delta_zm_x\le\tanh\beta.
 \tag{SB10}
\]
The Dirichlet form, the bound \(v_z\le1\), and the `ℓ²` norm bound of the nearest-neighbor adjacency operator give
\[
 \begin{split}
 \|H^{3/2}F_a\|_2^2
 &=\mathcal E(HF_a,HF_a)
 =\sum_zE[v_z(\delta_zHF_a)^2]\\
 &\le\sum_z\left(|a_z|+\tanh\beta\sum_{x\sim z}|a_x|\right)^2
 \le(1+6\tanh\beta)^2S(a).
 \end{split}
 \tag{SB11}
\]
This avoids a global bound on the infinite generator and is stronger than a mere support count.

**Fixed `ℓ¹` passage.** Truncate a fixed source on growing finite boxes. Both \(F_a\) and \(HF_a=\sum a_xf_x\) converge uniformly, because \(|\sigma_x|\le1\) and \(|f_x|\le2\). Closedness of \(H\) then identifies the latter series as the generator applied to the former. SB11 applied to differences shows that the forces are Cauchy in the closed form norm. Hence \(HF_a\in D(H^{1/2})\), so \(F_a\in D(H^{3/2})\), and SB3 passes to the limit. The coefficient sums and discrete gradient norms also converge. Each fixed source is treated before its scale is varied. No growing-volume inverse of \(H\) is used. \(\square\)

## 3. A microscopic spectral sector survives energy weighting

Use exactly the growing source in [response-scales.md](response-scales.md),
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 Y_N=\frac{\sum_xw_N(x)\sigma_x}{\sqrt{V_N}},\quad
 a_{N,x}=\frac{w_N(x)}{\sqrt{V_N}},\quad
 EY_N^2=1,
 \tag{SB12}
\]
for all real \(N\ge1\). Write
\[
 S_N=\sum_xa_{N,x}^2,\quad d_N=\langle Y_N,HY_N\rangle=\nu S_N,
 \quad B_N=\frac{HY_N}{d_N}.
 \tag{SB13}
\]
Here \(B_N\) is a microscopic force; it is not the small diagonal correction called \(B_N\) in the prior response manuscript. Below that correction is denoted \(b_N^{\rm diag}\).

The adopted original-state bound RS10 gives
\(S_N\le C/\chi_{\lfloor N\rfloor}\to0\); the critical shell estimate RS12 guarantees this divergence of susceptibility. The Gaussian coefficient profile also satisfies
\[
 \frac{\nabla(a_N)}{S_N}=O(N^{-2}),\qquad
 \frac{\|HY_N\|_2^2}{d_N}\longrightarrow\frac{\kappa}{\nu}>0.
 \tag{SB14}
\]
For the first statement, write a unit shift of \(w_N\) as the integral of its derivative. Cauchy-Schwarz bounds the sum of squared shifts by \(CN\), while \(\sum_xw_N(x)^2\ge cN^3\). The one-dimensional Gaussian sums and their second moments have the same bounds uniformly over a shift in \([0,1]\). The normalization by \(V_N\) cancels in the ratio. SB6 proves the second statement.

Let \(\zeta_N\) be the probability spectral measure of \(Y_N\) for \(H\) on \((0,\infty)\), and introduce its energy weighting
\[
 d\widehat\zeta_N(\lambda)=\frac{\lambda}{d_N}\,d\zeta_N(\lambda).
 \tag{SB15}
\]
This is a different measure from the source response-time distribution. Its first two moments obey
\[
 \int\lambda\,d\widehat\zeta_N\ge\frac{k_*}{\nu},\qquad
 \int\lambda^2\,d\widehat\zeta_N\le\frac{C_3}{\nu}.
 \tag{SB16}
\]

### Proposition SB2

There is a fixed compact interval \(I=[\omega_0,R_0]\subset(0,\infty)\) and a fixed \(p_0>0\) such that
\[
 \widehat\zeta_N(I)\ge\frac{p_0}{2},\qquad
 \frac{p_0d_N}{2R_0}\le\zeta_N(I)\le\frac{d_N}{\omega_0}.
 \tag{SB17}
\]
One explicit choice is
\[
 \omega_0=\frac{k_*}{2\nu},\qquad
 p_0=\frac{k_*^2}{4\nu C_3},\qquad
 R_0=\frac{2\sqrt2 C_3}{k_*}.
 \tag{SB18}
\]
Furthermore, with \(\Pi_I=\mathbf1_I(H)\),
\[
 \|\Pi_I B_N\|_2^2\ge\frac{\omega_0p_0}{2d_N},
 \qquad
 \|\Pi_I(B_N-Y_N)\|_2^2\ge\frac{\omega_0p_0}{8d_N}
 \quad\text{if }d_N\le\omega_0/2.
 \tag{SB19}
\]

**Proof.** For a nonnegative random variable of mean \(m\) and second moment at most \(M\), Cauchy-Schwarz applied above \(m/2\) gives probability at least \(m^2/(4M)\). Apply this to \(\lambda\) under \(\widehat\zeta_N\) using SB16. At least \(p_0\) mass lies at or above \(\omega_0\). Markov's inequality for its second moment places at most \(p_0/2\) above \(R_0\). This proves the first assertion. The change of measure SB15 and \(\lambda\in I\) prove both ordinary-mass bounds. Finally,
\[
 \|\Pi_I B_N\|_2^2
 =\frac1{d_N}\int_I\lambda\,d\widehat\zeta_N
 \ge\frac{\omega_0p_0}{2d_N}.
\]
If \(d_N\le\omega_0/2\), then \(|\lambda/d_N-1|\ge\lambda/(2d_N)\) on \(I\), proving the second bound. \(\square\)

The ordinary mass in this fixed microscopic interval tends to zero, at exactly order \(d_N\) up to constants. It nevertheless carries a fixed positive proportion of the Dirichlet energy. SB19 locates a diverging part of the normalized force in that same interval. This is an original full-lattice statement; it does not use an attached path or the smallest finite-volume eigenvalue.

## 4. What spectral closure is rigorously excluded

Since \(\langle B_N,Y_N\rangle=1\),
\[
 \boxed{\quad
 \|B_N-Y_N\|_2^2
 =\frac{\|HY_N\|_2^2}{d_N^2}-1
 \ge\frac{k_*}{\nu^2S_N}-1
 \longrightarrow\infty.
 \quad}
 \tag{SB20}
\]
The right side is at least a fixed positive multiple of
\(\chi_{\lfloor N\rfloor}\), minus one. More generally, elementary minimization gives
\[
 \inf_{\lambda>0}
 \frac{\|HY_N-\lambda Y_N\|_2^2}{\lambda^2}
 =1-\frac{d_N^2}{\|HY_N\|_2^2}
 \longrightarrow1.
 \tag{SB21}
\]
The infimum is attained at \(\lambda=\|HY_N\|_2^2/d_N\). Thus there is no choice of deterministic eigenvalue, including after any deterministic rescaling of the actual clock, for which the raw \(Y_N\) becomes a strong relative `L²` approximate eigenfunction. Equation SB20 states the stronger divergence at its own energy clock \(d_N^{-1}\).

This excludes applying a diffusion-chaos eigenfunction theorem to the **unfiltered microscopic source and generator** through an assumed strong eigenfunction approximation. It does not exclude static Gaussian convergence, a Gaussian space-time limit, a limiting generator on a smaller algebra, or a source modified by a controlled spatial/dynamical correction. Such assertions concern different convergence requirements. In particular, an arbitrarily small amount of source variance can produce SB20 after multiplication by \(H/d_N\).

## 5. A weak Stein identity nevertheless holds

The actual pointwise carré du champ of the linear source is
\[
 \Gamma_N=\tfrac12[L(Y_N^2)-2Y_NLY_N]
 =\sum_xa_{N,x}^2(1-\sigma_xm_x),\qquad E\Gamma_N=d_N.
 \tag{SB22}
\]
It equals the instantaneous response density \(R_{N,0}\). It is not the different, conditionally averaged function \(\sum_xa_{N,x}^2v_x\).

### Proposition SB3

Set
\[
 \gamma_N=\left\|\frac{\Gamma_N}{d_N}-1\right\|_2,\qquad
 r_N=\frac{\sum_xa_{N,x}^4}{S_N},\qquad
 \epsilon_N=\max_xa_{N,x}.
\]
Then, along the complete real scale,
\[
 \gamma_N\longrightarrow0,\qquad 0\le r_N\le\epsilon_N^2\longrightarrow0.
 \tag{SB23}
\]
For every \(g\in C^3(\mathbb R)\) with bounded third derivative and \(g'(Y_N)\in L^2\),
\[
 \left|E[B_Ng(Y_N)]-E[g'(Y_N)]\right|
 \le\gamma_N\|g'(Y_N)\|_2+\frac{r_N}{3}\|g'''\|_\infty.
 \tag{SB24}
\]
All terms are well-defined for each fixed \(N\); the bound also covers the cubic polynomial.

**Self-averaging without a rate.** Let \(b_x=1-\sigma_xm_x\), a bounded local observable of mean \(\nu\). Tail triviality implies
\(\operatorname{Cov}(b_0,b_z)\to0\) as \(|z|\to\infty\). To see this directly, condition \(b_0\) on the spins outside a large box. Reverse martingale convergence sends this conditional expectation to \(\nu\) in `L²`; every sufficiently distant \(b_z\) is measurable outside that box. Cauchy-Schwarz proves the covariance decay uniformly over such \(z\).

Write
\[
 p_{N,x}=\frac{a_{N,x}^2}{S_N}
 =\frac{e^{-|x|^2/N^2}}{\sum_ye^{-|y|^2/N^2}},\qquad
 \frac{\Gamma_N}{d_N}=\frac1\nu\sum_xp_{N,x}b_x.
\]
The weights sum to one and \(\sup_xp_{N,x}=O(N^{-3})\). In the covariance double sum, the finitely many separations \(|z|\le R\) contribute at most \(C_R\sup_xp_{N,x}\); the other separations contribute at most
\(\sup_{|z|>R}|\operatorname{Cov}(b_0,b_z)|\). First let \(N\to\infty\), then \(R\to\infty\). This proves the first assertion of SB23. The second follows from \(r_N\le\epsilon_N^2\le S_N\to0\). No decorrelation rate or critical exponent has entered.

**The integration identity and its jump correction.** Suppress \(N\), and write \(Y=U_x+a_x\sigma_x\), where \(U_x\) does not depend on spin \(x\). The conditional Dirichlet identity gives
\[
 E[(HY)g(Y)]
 =\sum_xa_x^2E\left[v_x\frac12\int_{-1}^1g'(U_x+a_xu)\,du\right].
 \tag{SB25}
\]
Conditional averaging of SB22 instead gives
\[
 E[\Gamma g'(Y)]
 =\sum_xa_x^2E\left[v_x
       \frac{g'(U_x-a_x)+g'(U_x+a_x)}2\right].
 \tag{SB26}
\]
The trapezoidal-rule error for a twice differentiable function on \([-1,1]\) is at most one third of the supremum of its second derivative. Applying it to \(g'(U_x+a_xu)\) shows that the difference of SB25 and SB26 has absolute value at most
\(\nu\sum_xa_x^4\|g'''\|_\infty/3\). Divide by \(d=\nu S\), and use Cauchy-Schwarz for the replacement of \(\Gamma/d\) by one. This proves SB24. Truncation at each fixed `ℓ¹` source justifies the same identities in the infinite state. \(\square\)

## 6. The cubic force and the late-time missing estimate

For \(g(y)=y^3\), the trapezoidal error can be evaluated exactly:
\[
 E[(HY_N)Y_N^3]
 =3E[\Gamma_NY_N^2]-2\nu\sum_xa_{N,x}^4.
 \tag{SB27}
\]
Define the force remainder and the fourth deficit by
\[
 F_N^{\rm rem}=B_N-Y_N,\qquad
 D_N=3-EY_N^4.
\]
Then \(E[F_N^{\rm rem}Y_N]=0\), and
\[
 \boxed{\quad
 E[F_N^{\rm rem}(Y_N^3-3Y_N)]
 =D_N+3\operatorname{Cov}(\Gamma_N/d_N,Y_N^2)-2r_N.
 \quad}
 \tag{SB28}
\]
The inherited Lee-Yang bounds \(EY_N^4\le3\), \(EY_N^6\le15\) imply
\[
 \left|E[F_N^{\rm rem}(Y_N^3-3Y_N)]-D_N\right|
 \le3\sqrt2\,\gamma_N+2r_N\longrightarrow0.
 \tag{SB29}
\]
Although \(\|F_N^{\rm rem}\|_2\to\infty\), its cubic scalar pairing remains bounded. Its conditional projection
\(\overline B_N=E[B_N\mid Y_N]\) is the force relevant to functions of this one source. In particular,
\[
 D_N\le\sqrt{15}\,\|\overline B_N-Y_N\|_2
                  +3\sqrt2\,\gamma_N+2r_N.
 \tag{SB30}
\]
Indeed, the exact orthogonality \(E[F_N^{\rm rem}Y_N]=0\) removes the linear term in SB28. Conditional expectation then gives
\(E[F_N^{\rm rem}(Y_N^3-3Y_N)]=E[(\overline B_N-Y_N)Y_N^3]\), whose absolute value is at most \(\|\overline B_N-Y_N\|_2\sqrt{EY_N^6}\le\sqrt{15}\|\overline B_N-Y_N\|_2\). The constant in SB30 does not use a bound of \(\sqrt{15}\) on \(\|Y_N^3-3Y_N\|_2\).

A strong linear closure of this **conditional projection** would imply \(D_N\to0\), and then scalar Gaussian convergence by the previously proved positive-source Lee-Yang criterion. SB20 does not disprove that conditional closure. Conversely, a positive fourth-deficit gap would force a nonvanishing nonlinear component of this projection. A large norm alone does not provide the required cubic sign or amplitude.

The response-time localization already proved in RS18 now has a local-force formulation. On its record scales \(N_k\), for any nonnegative \(t_k=o(N_k^2)\),
\[
 E_{\mathbb Q_{N_k}}[(Y_{N_k}^2-1)\mathbf1_{\{\mathcal T>t_k\}}]
 =-\frac13E[F_{N_k}^{\rm rem}(Y_{N_k}^3-3Y_{N_k})]+o(1).
 \tag{SB31}
\]
This follows by combining SB29 with RS18, including its vanishing diagonal correction \(b_{N_k}^{\rm diag}\). It is an exact-source interface to the remaining estimate, not an independently supplied positive amplitude.

For completeness, the microscopic band in Proposition SB2 cannot by itself supply a fourth-deficit gap. Let
\[
 K_N=\frac{Y_N^3}{3}-Y_N+\frac23\sum_xa_{N,x}^3\sigma_x.
\]
The checked identity TR2 uses this vector in the mixed spectrum. Positivity of all source coefficients and of the two-point function gives
\(\|\sum_xa_{N,x}^3\sigma_x\|_2\le\epsilon_N^2\), so
\(\|K_N\|_2\le1+\sqrt{15}/3+2\epsilon_N^2/3\). For any fixed \(\omega>0\),
\[
 |\langle K_N,\mathbf1_{[\omega,\infty)}(H)Y_N\rangle|
 \le\|K_N\|_2\sqrt{d_N/\omega}\longrightarrow0.
 \tag{SB32}
\]
Thus a fixed positive amount of energy at microscopic rates coexists with a vanishing contribution from those rates to the bounded cubic mixed-spectrum pairing. The still missing contribution is in the slow, projected nonlinear force.

## 7. Source, verification and scope boundary

The external candidate was checked against E. Azmoodeh, S. Campese and G. Poly, *Fourth Moment Theorems for Markov Diffusion Generators*, [arXiv:1305.5469](https://arxiv.org/pdf/1305.5469). The retrieved PDF identifies itself as v1. Definition 2.2, the diffusion/derivation assumption at the start of Section 3, Theorem 3.2 and its proof, and Corollary 3.3 were read. The theorem requires a chaos eigenfunction, a spectral product restriction, and a diffusion structure; none of these is imported as an Ising conclusion. SB9 and SB20 are independently derived original-lattice facts. No literature-wide priority claim is made.

The own-unit dependencies are limited and explicit:

- [semigroup-stein.md](semigroup-stein.md), Section 5: the original-state closed form, critical uniqueness/tail triviality, positive source law, and positive-source moment bounds; prior reviews are retained.
- [response-scales.md](response-scales.md), RS10 and RS12: the variance normalization and susceptibility divergence; RS18: the already proved late-time localization. The local polynomial filter and its peer attribution are unchanged and are not reconstructed here.
- [time-response.md](time-response.md), TR2: only the mixed-spectrum identity used in SB32. The old cone and pendant counterexamples are not repeated as new results.

The companion [exact checker](../check/spectral_bridge.py) checks the degree-five Walsh coefficient and its rational formula, biased conditional degree-five coefficients for two centers sharing two neighbors, the corresponding orthogonal lower bound, finite-graph residual covariance and three generator moments, and the exact cubic jump correction. Its saved outcome is [spectral_bridge.json](../check/spectral_bridge.json). These finite algebra checks do not replace the full-lattice, infinite-source, or asymptotic proofs above.

The retained obstacle is now precise: raw microscopic energy normalization produces a diverging fast force even while smooth scalar tests see an asymptotically constant carré du champ. A useful new mechanism must control a projected or smoothed nonlinear force and show a positive cubic overlap, with approximation errors small enough to return to SB31. No such positive lower bound is established here. The full fixed-power normalization, complete-mesh field and mixed-moment convergence, non-Gaussian limit, OS reconstruction, smooth off-diagonal Schwinger functions and full Möbius covariance remain open.
