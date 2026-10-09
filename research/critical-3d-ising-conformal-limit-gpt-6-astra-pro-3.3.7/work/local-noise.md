# Local noise and the cylinder diffusion calculus

Date: 2026-10-09 Asia/Shanghai; investigation begins 2026-10-08 UTC. Unit Ising 3.3.7, batch005. Author: root. **PASS after [nonauthor review by lattice_ward](../msg/local-noise-review.md).**

## 1. Object and contribution

Throughout, \(\mu=\mu_{\beta_c}^{\mathrm f}\) is exactly the infinite-volume, zero-field, unit nearest-neighbor Ising state on \(\mathbb Z^3\) specified in [the problem](../input/problem.md). Write \(G(x-y)=E_\mu\sigma_x\sigma_y\). All scales \(N\ge1\) below are real. Constants can depend on \(\beta_c\), a fixed finite support, and the indicated Schwartz seminorms, but never on \(N\).

The previous [spectral bridge](spectral-bridge.md), SB23, proved qualitative self-averaging of the actual heat-bath carré du champ. This note supplies an explicit rate, valid for any bounded local observation, and a common deterministic \(L^2(\mathbb R^3)\) noise metric for finite families of Schwartz sources. It also quantifies the asymptotic diffusion chain rule on cylinder functions. These statements do not assert convergence of the rescaled semigroups, a closed limiting generator, or Gaussianity of the original spin field.

The external input added here is the classical infrared quadratic-form bound for the specified nearest-neighbor model. A direct derivation of every subsequent weighted estimate is included. The proposed stronger even-observation two-crossing bound is **not** used.

## 2. The precise infrared input and a susceptibility consequence

There is \(C_{\mathrm{IR}}<\infty\) such that every finitely supported real sequence \(u\) satisfies
\[
 \sum_{x,y}u_xu_yG(x-y)
 \le C_{\mathrm{IR}}\int_{[-\pi,\pi]^3}
             \frac{|\widehat u(k)|^2}{\varepsilon(k)}
                    \frac{dk}{(2\pi)^3},
 \qquad
 \varepsilon(k)=2\sum_{j=1}^3(1-\cos k_j).
 \tag{LN1}
\]
The value at \(k=0\) is irrelevant to this integrable three-dimensional integral.

**Source and boundary passage.** The finite periodic infrared inequality, its zero-mode term, the subcritical infinite-volume limit, and the transfer to free correlations are set out in Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, [arXiv:1311.1937](https://arxiv.org/pdf/1311.1937), §3.3, equations (3.13)–(3.19). The original infrared provenance is Fröhlich–Simon–Spencer and Fröhlich–Israel–Lieb–Simon, identified in that source. Only this dimension-independent reflection-positive bound and its displayed boundary passage are used; no quantitative critical exponent is imported. The unit nearest-neighbor interaction satisfies its reflection-positivity hypothesis, as explicitly listed in §1.4 of that paper.

For completeness, below \(\beta_c\) the Gibbs state is unique, so the infinite periodic and free two-point functions agree. One first passes the periodic quadratic inequality to that state; one does **not** apply an entrywise finite free-to-periodic comparison to signed vectors. Passage from \(\beta<\beta_c\) to this critical free state is then especially simple. Each finite free even correlation is continuous and increasing in \(\beta\), and the infinite free correlation is the supremum over finite free volumes. The two increasing suprema commute. Thus \(G_\beta^{\mathrm f}(z)\uparrow G_{\beta_c}^{\mathrm f}(z)\). For a finite real \(u\), each entry of the quadratic form therefore converges, including when \(u\) has signs. Apply the subcritical bound with \(\beta\in[\beta_c/2,\beta_c)\) and a uniform constant, and take the limit. This argument does not silently discard a critical zero mode or identify an arbitrary critical boundary state with the free state.

Let
\[
 \chi_R=\sum_{|z|_\infty\le R}G(z).
\]
Then
\[
 \boxed{\chi_R\le C R^2,\qquad R\ge1.}
 \tag{LN2}
\]

**Proof.** Put \(v_R(x)=e^{-|x|^2/(2R^2)}\). The exact square completion and shifted Gaussian-sum bounds from [scale-density.md](scale-density.md), SD13–SD14, give
\[
 \sum_xv_R(x)v_R(x+z)\ge cR^3
 \quad\text{for }|z|_\infty\le R.
\]
Positivity of \(G\) consequently implies \(v_R^TGv_R\ge cR^3\chi_R\).

The Poisson summation formula gives, uniformly on \([-\pi,\pi]^3\) and \(R\ge1\),
\[
 |\widehat v_R(k)|
 =(2\pi)^{3/2}R^3\sum_{m\in\mathbb Z^3}
            e^{-R^2|k+2\pi m|^2/2}
 \le C R^3e^{-cR^2|k|^2}.
\]
To see the uniform inequality, use the product of the one-dimensional sums; the nearest terms have \(|k+2\pi m|\ge |k|\), and the remaining terms give a uniformly summable Gaussian tail after half of this exponential has been factored out. Since \(\varepsilon(k)\ge c|k|^2\) on the torus, LN1 gives
\[
 v_R^TGv_R\le C R^6\int_{[-\pi,\pi]^3}
           e^{-cR^2|k|^2}|k|^{-2}\,dk
 \le CR^5.
\]
For this non-finite source first truncate \(v_R\). The covariance form converges absolutely because \(0\le G\le1\) and \(v_R\in\ell^1\). Its Fourier transform converges uniformly, and dominated convergence against the integrable \(1/\varepsilon\) gives the same bound. Combining both inequalities proves LN2. \(\square\)

## 3. A local covariance comparison with a short proof

For a function \(F\) of finitely many spins define its coordinate oscillation by
\[
 \ell_i(F)=\sup_\sigma|\delta_iF(\sigma)|,\qquad
 \delta_iF=\tfrac12[F(i+)-F(i-)].
\]
For any two such real functions,
\[
 \boxed{
 |\operatorname{Cov}_\mu(F,H)|
 \le\sum_{i,j}\ell_i(F)\ell_j(H)G(i-j).}
 \tag{LN3}
\]
No monotonicity or spin-flip parity of \(F,H\) is required.

**Proof.** Set \(U=\sum_i\ell_i(F)\sigma_i\), \(V=\sum_j\ell_j(H)\sigma_j\). All four functions \(U+F,U-F,V+H,V-H\) are increasing. FKG applied to the two equal-sign pairs, then added, gives
\[
 2\operatorname{Cov}(U,V)+2\operatorname{Cov}(F,H)\ge0.
\]
Applied to the two opposite-sign pairs it gives
\[
 2\operatorname{Cov}(U,V)-2\operatorname{Cov}(F,H)\ge0.
\]
The cross terms cancel in each sum. Since the state has zero mean spin, \(\operatorname{Cov}(U,V)=\sum\ell_i(F)\ell_j(H)G(i-j)\). This proves LN3. The same proof works with the truncated spin covariance in a nonzero-field FKG state, but no infrared estimate for such a state is asserted here. \(\square\)

This is an elementary Lipschitz form of the classical FKG covariance-comparison mechanism. It is not claimed as a new general inequality. For provenance, Lebowitz, *Bounds on the Correlations and Analyticity Properties of Ferromagnetic Ising Spin Systems*, CMP 28 (1972), 313–321, [author-hosted PDF](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_90.pdf), §I, Lemma 1 and its monotone domination proof, were checked. The complete argument needed here is the four-covariance proof just given.

## 4. Quantitative weighted local averaging

Let \(B\) be any fixed bounded local real observable, and let \(B_x=B\circ\tau_x\), where the choice of translation sign is used consistently. Suppose deterministic real weights obey
\[
 |q_{N,x}|\le A N^{-3}(1+|x|_\infty/N)^{-M},
 \qquad M>3.
 \tag{LN4}
\]
Then
\[
 \boxed{
 \left\|\sum_xq_{N,x}(B_x-EB)\right\|_2
       \le C_{B,A,M}N^{-1/2}.}
 \tag{LN5}
\]
The same estimate holds for a fixed finite sum of such families, including finitely many shifted profiles and different fixed local observables.

**Proof.** LN3 bounds each covariance by a finite linear combination, with nonnegative fixed coefficients, of \(G(y-x+s)\), where \(s\) ranges over differences of sites in the support of \(B\). It therefore suffices to estimate
\[
 \sum_{x,y}e_N(x)e_N(y)G(y-x+s),\quad
 e_N(x)=N^{-3}(1+|x|_\infty/N)^{-M}.
\]
The lattice sum of \(e_N\) is uniformly bounded. Splitting the convolution according to \(|x|_\infty\ge |z|_\infty/2\) or \(|x+z|_\infty\ge |z|_\infty/2\) gives
\[
 \sum_xe_N(x)e_N(x+z)
 \le CN^{-3}(1+|z|_\infty/N)^{-M}.
 \tag{LN6}
\]
A fixed shift \(s\) only changes the constant because \(N\ge1\). On \(|z|_\infty\le N\), LN2 gives a contribution \(CN^{-3}\chi_N\le C/N\). On the annulus \(2^jN<|z|_\infty\le2^{j+1}N\), the contribution is at most
\[
 CN^{-3}2^{-jM}\chi_{2^{j+1}N}
 \le CN^{-1}2^{j(2-M)}.
\]
The annular series converges. Hence the variance is \(O(N^{-1})\).

Each weighted observable is an absolutely and uniformly convergent series at fixed \(N\), by boundedness of \(B\) and summability in LN4. Finite-source truncation justifies the covariance expansion and its limit. For finitely many families use the \(L^2\) triangle inequality; no independence is assumed. \(\square\)

For example, LN4 holds uniformly for
\[
 N^{-3}f(x/N)h((x+s)/N),
 \qquad f,h\in\mathcal S(\mathbb R^3),\quad s\text{ fixed},
 \tag{LN7}
\]
with either sign, and for \(CN^{-3}e^{-c|x|^2/N^2}\). Only finitely many Schwartz seminorms are needed. The conclusion is uniform on sets bounded in those seminorms.

## 5. Explicit error in the scalar force identity

Retain the exact notation of SB12–SB24:
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\quad
 V_N=E\Big(\sum_xw_N(x)\sigma_x\Big)^2,\quad
 a_x=w_N(x)/\sqrt{V_N},\quad Y_N=\sum_xa_x\sigma_x,
\]
\[
 m_x=\tanh\!\Big(\beta_c\sum_{z\sim x}\sigma_z\Big),\quad
 b_x=1-\sigma_xm_x,\quad
 \nu=Eb_x=E(1-m_x^2)>0,
\]
\[
 S_N=\sum_xa_x^2,\quad d_N=\nu S_N,\quad
 \Gamma_N=\sum_xa_x^2b_x,\quad B_N=HY_N/d_N,\quad H=-L.
\]
The pointwise \(b_x\) is the actual heat-bath coefficient. It is not replaced by its single-spin conditional mean \(1-m_x^2\).

Because \(a_x^2/S_N\) is the normalized Gaussian weight in LN4,
\[
 \boxed{
 \gamma_N:=\|\Gamma_N/d_N-1\|_2\le C N^{-1/2}.}
 \tag{LN8}
\]
The prior critical lower bound and Gaussian convolution estimate give \(V_N\ge cN^4\), hence \(\epsilon_N=\max a_x\le CN^{-2}\) and \(r_N=\sum a_x^4/S_N\le CN^{-4}\). The already proved scalar trapezoidal identity SB24 therefore becomes
\[
 |E[B_Ng(Y_N)]-E[g'(Y_N)]|
 \le CN^{-1/2}\|g'(Y_N)\|_2
       +CN^{-4}\|g'''\|_\infty.
 \tag{LN9}
\]
This is valid for the same \(C^3\) tests as SB24, including a cubic polynomial.

In particular, with \(D_N=3-EY_N^4\),
\[
 \left|
 E[(B_N-Y_N)(Y_N^3-3Y_N)]-D_N
 \right|
 \le CN^{-1/2}.
 \tag{LN10}
\]
No sign or positive lower bound for this cubic overlap follows from LN10. Combined with the existing marked late-response estimate SD7 and its explicit cutoff consequence SD26, its local-force replacement now has explicit error
\[
 O(N^{-1/2})+O((\log N)^{-\eta/4})
 \tag{LN11}
\]
on the previously constructed \(E_\eta\), with the same cutoffs
\(t=N^2/\log N\), \(r=N/\log N\), and \(L=\sqrt{8\log\log N}\).
The original positive response law and its endpoint convention are unchanged.

## 6. A deterministic noise metric for arbitrary Schwartz cylinders

Fix \(f_1,\ldots,f_m\in\mathcal S(\mathbb R^3;\mathbb R)\), and set
\[
 X_N(f)=V_N^{-1/2}\sum_xf(x/N)\sigma_x,\qquad
 \theta_N=\frac{V_N}{\nu N^3}.
 \tag{LN12}
\]
The normalization is still the one Gaussian reference variance \(V_N\); neither a fixed pure power nor individual variance normalization for every probe is asserted.

Let \(\Gamma(F,H)=\frac12[L(FH)-FLH-HLF]\) be the actual pointwise bilinear carré du champ. Its exact value on the linear sources is
\[
 I_{N,ij}:=\theta_N\Gamma(X_N(f_i),X_N(f_j))
 =\frac1{\nu N^3}\sum_xf_i(x/N)f_j(x/N)b_x.
\]
Write \(\mathsf M_{ij}=\int_{\mathbb R^3}f_i(u)f_j(u)\,du\). LN5 and the ordinary Riemann-sum estimate for Schwartz functions imply
\[
 \boxed{\|I_{N,ij}-\mathsf M_{ij}\|_2\le C_{\boldsymbol f}N^{-1/2}.}
 \tag{LN13}
\]
For clarity, the deterministic mean error here is \(O(N^{-1})\). It follows by partitioning space into cubes of side \(1/N\), comparing a function to its value at a cube corner along coordinate segments, and summing an integrable bound on its first derivatives. It holds for all real \(N\).

Let \(\Psi,\Theta\in C_b^2(\mathbb R^m)\), meaning here that the functions and all derivatives through order two are bounded. Then
\[
 \boxed{
 \left\|
 \theta_N\Gamma(\Psi(\boldsymbol X_N),\Theta(\boldsymbol X_N))
 -\sum_{i,j}\mathsf M_{ij}
       \partial_i\Psi(\boldsymbol X_N)
       \partial_j\Theta(\boldsymbol X_N)
 \right\|_1
 \le C_{\boldsymbol f,\Psi,\Theta}N^{-1/2}.}
 \tag{LN14}
\]
The \(L^1\) norm could also be replaced by \(L^2\) under these bounded-derivative hypotheses, by the same proof.

**Proof of the discrete chain error.** At a flip of \(x\), the vector \(\boldsymbol X_N\) changes by \(-2\sigma_x\boldsymbol a_x\), with
\(\boldsymbol a_x=V_N^{-1/2}(f_i(x/N))_{i=1}^m\).
The flip rate is \(b_x/2\), so its contribution to the bilinear carré is
\[
 \frac{b_x}{4}
 [\Psi(\boldsymbol X_N-2\sigma_x\boldsymbol a_x)-\Psi(\boldsymbol X_N)]
 [\Theta(\boldsymbol X_N-2\sigma_x\boldsymbol a_x)-\Theta(\boldsymbol X_N)].
\]
Taylor expansion to first order gives the leading term
\(b_x(\nabla\Psi\cdot\boldsymbol a_x)(\nabla\Theta\cdot\boldsymbol a_x)\).
The remainder is at most \(C(|\boldsymbol a_x|^3+|\boldsymbol a_x|^4)\), uniformly in the configuration. The Schwartz lattice-sum bounds and \(V_N\ge cN^4\) give
\[
 \theta_N\sum_x(|\boldsymbol a_x|^3+|\boldsymbol a_x|^4)
 \le C(V_N^{-1/2}+V_N^{-1})\le CN^{-2}.
 \tag{LN15}
\]
Replacing the finitely many \(I_{N,ij}\) by \(\mathsf M_{ij}\) costs \(O(N^{-1/2})\) in \(L^2\), since the derivative products are bounded. This proves LN14 and its stated \(L^2\) strengthening. Fixed-\(N\) source truncation makes the expansion legitimate before the limit; the displayed summable deterministic remainder controls the passage. \(\square\)

For \(\Psi\in C_b^3\), the same calculation at one higher Taylor order gives an equally explicit generator identity:
\[
 \theta_N L\Psi(\boldsymbol X_N)
 =\sum_i\partial_i\Psi(\boldsymbol X_N)\theta_N LX_N(f_i)
  +\sum_{i,j}\mathsf M_{ij}
           \partial_{ij}\Psi(\boldsymbol X_N)
  +\mathcal R_N,
 \qquad \|\mathcal R_N\|_2\le CN^{-1/2}.
 \tag{LN16}
\]
The factor of the Hessian is exactly one: the flip's second-order Taylor term is \(2\boldsymbol a_x^TD^2\Psi\,\boldsymbol a_x\), multiplied by rate \(b_x/2\).

If along a sequence the finite vector \(\boldsymbol X_N\) has a limiting law \(Z\), LN14 implies
\[
 \theta_N\mathcal E(\Psi(\boldsymbol X_N),\Theta(\boldsymbol X_N))
 \longrightarrow
 E\sum_{i,j}\mathsf M_{ij}\partial_i\Psi(Z)\partial_j\Theta(Z).
 \tag{LN17}
\]
Here \(\mathcal E(F,H)=E\Gamma(F,H)\). The integrand on the right is bounded continuous, so this particular conclusion needs only the stated finite-dimensional weak convergence. It does not assert that such limits are unique.

## 7. The remaining dynamical obstruction

LN13–LN17 identify the white spatial noise metric seen by smooth cylinder tests at the clock \(\theta_N\). They do not control the drift terms \(\theta_N LX_N(f_i)\). In fact, for the positive Gaussian source the previously proved SB20 gives a divergent normalized force. Thus passing from the cylinder identities to a limiting stochastic quantization requires a genuinely new treatment of the fast drift and its temporal compensation.

Convergence on these prescribed cylinder lifts is not Mosco convergence of closed forms. Arbitrary recovery sequences can use fast microscopic variables, and the closability of the candidate cylinder form on an eventual field law has not been established here. No generator, process convergence, dynamic exponent, or stationary stochastic PDE is inferred from LN17 alone.

The two metrics also remain distinct: \(\mathsf M\) is an \(L^2\) overlap matrix from the local noise, whereas the physical covariance of \(\boldsymbol X_N\) contains \(G\). Their difference is not itself a non-Gaussianity certificate. A Gaussian field with a nonlocal covariance can have precisely such a constant noise metric and a nonlocal drift.

## 8. Candidate, source and review record

The starting candidate was that the even nature of \(b_x\) might give a two-crossing covariance bound of order \(G^2\), improving the rate further. No complete bound of that form for arbitrary local even observations was established in this investigation. It is not used in any proposition. The FKG linear comparison is sufficient for the concrete \(N^{-1/2}\) improvement and for all cylinder statements; further diagram searches were stopped once this route closed the intended estimate.

An early guessed arXiv identifier, 1808.09986, resolved to an unrelated cluster-algebra paper. Its title was checked, the mismatch was immediately recognized, and no claim or theorem from it is used. The older cmsr.rutgers.edu path for the 1972 Lebowitz paper returned 404; the author-hosted sites.math.rutgers.edu/PUBLIST path supplied the actual source. Retrieval failures are not treated as proof reads.

Dependencies are the infrared result and boundary passage specified under LN1, classical FKG, the already approved own-unit Gaussian sums/critical susceptibility lower bound, and the exact previously reviewed SB24/SB28 and response identity. No other unit's new theorem is adopted in LN1–LN17. All proofs in this note are analytic; no numerical test is needed for the elementary covariance or summation estimates. The complete [independent review](../msg/local-noise-review.md) passed; final file identities are recorded in the batch manifest.

The original problem's fixed pure-power normalization, all-mesh field and all Schwartz mixed-moment convergence, non-Gaussianity, OS reconstruction and clustering, smooth off-diagonal kernels, and full Möbius covariance remain open.

