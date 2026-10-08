# Defect-unit delta intake at 96a3713: normalized signed comparison and actual collision law

This is a bounded read-only mathematical intake by Ising 3.3.1, written on 2026-10-08. It updates the research picture after the separately frozen [3fe intake](../current-defect-3fe-intake/intake.md); it does not edit or retroactively relabel that historical audit. Repository revision: `96a3713d1d218cd7ff91208f6275fdaed3a4d859`. Peer unit: `research/critical-3d-ising-conformal-limit-defect`.

**Conclusion.** The new self-contained clock proof closes the normalized signed-energy and fourth-Ursell comparison gaps recorded at 3fe. The same revision proves genuinely joint endpoint estimates and a canonical critical collision-component **set** law at each fixed source scale. These are substantive improvements. They do not prove a positive normalized fourth amplitude, a positive ordinary-fold connector coefficient, the missing native-component prediction energy, or O1–O5.

The source normalizations and fixed positive comparison graph are essential. Nothing below identifies the native odd component with a sourced-plus-vacuum component.

## 1. Exact reading and source boundary

All cached texts were fetched through the GitHub connector at the fixed revision above. Their bytes were materialized exactly and their Git blobs independently recomputed. The adjacent [manifest](intake.json) contains full paths, SHA-256, Git blob, byte counts and actual read scopes.

Completely read and independently reconstructed in this intake:

- `work/signed-energy-product.md`, equations (1)–(19), and its complete written review `msg/signed-energy-product-review.md`; also the complete auxiliary `msg/clock-comparison-review.md`.
- `msg/cjn-source-qualification.md`, including its finite restricted-coloring counterexample.
- `work/joint-endpoint-geometry.md`, equations (1)–(22), and the complete `msg/joint-source-geometry-review.md`, including its occupation addendum.
- `work/collision-component-escape.md`, equations (1)–(16), and its complete review.
- The complete displayed derivations in `msg/shifted-source-transport.md` and `msg/susceptibility-growth-audit.md`, to check the specific dependencies used in the joint theorem.

The current ENTRY was cached and its identity compared with the earlier navigation source; it is not the proof evidence. This is not a full audit of the defect unit or all changes since 3fe.

The new finite clock result is self-contained. This intake does **not** claim a new direct reading of Ginibre's original article, CJN's complete primary paper, the underlying Duminil-Copin–Panis/ADC proofs, the two earlier reflected-screen manuscripts, or the signed-state uniqueness theorem. Their exact uses are separated below. The canonical current-localization and separator identities had already been read in the earlier bounded intake; they are retained inputs, not mislabeled as newly fetched current files. No numerical certificate was rerun or needed.

## 2. Normalized signed comparison: the old gap is closed

Let a finite zero-field Ising graph have arbitrary finite real couplings \(\kappa_e\), and let finite \(J_e\ge|\kappa_e|\). All statements allow repeated labels and zero couplings. The peer theorem proves

\[
|\operatorname{Cov}_{\kappa}(\sigma_x\sigma_y,\sigma_u\sigma_v)|
 \le G_J(x,u)G_J(y,v)+G_J(x,v)G_J(y,u),                 \tag{DI96.1}
\]
\[
|U_{\kappa}(x,y,u,v)|\le -U_J(x,y,u,v).                \tag{DI96.2}
\]

Here \(G_J\) belongs to the **full** positive comparison graph. The comparison is normalized, with coefficient one in (DI96.1). It does not use an unproved current FKG statement or the disputed CJN argument.

### Independent reconstruction

Two Ising replicas map bijectively at each vertex to a four-state clock variable
\[
z_i=e^{i\theta_i}
 =\frac{\sigma_i+\tau_i+i(\tau_i-\sigma_i)}2,
\qquad
\sigma_i\sigma_j+\tau_i\tau_j
 =2\cos(\theta_i-\theta_j).
\]
The clock partition function with uniform reference measure is
\(\mathcal Z_L=(Z_L^{\rm spin}/2^{|V|})^2>0\).

For every integer charge vector \(q\), use the real character
\(f_q(\theta)=\cos(q\cdot\theta)\). Independent uniform clock configurations
\(\theta,\phi\) are obtained from
\[
\theta=\pi(a+b)/4,\quad \phi=\pi(a-b)/4,
\quad a,b\in(\mathbb Z/8\mathbb Z)^V,\quad a\equiv b\pmod2.
\]
There are 32 allowed pairs per vertex and exactly two preimages of each clock pair. This is the correct covering of the even-order group; division by two inside \(\mathbb Z/4\mathbb Z\) is not assumed.

For \(m\) target factors with \(r\) differences, the uniform integral of
\(\prod_j[f_{q_j}(\theta)\pm f_{q_j}(\phi)]\) is
\[
\frac{2^m(-1)^r}{32^{|V|}}
 \sum_{p\in\{0,1\}^{V}}
 \left[\sum_{a\equiv p\ (2)}
   \prod_{j:+}\cos(\pi q_j\cdot a/4)
   \prod_{j:-}\sin(\pi q_j\cdot a/4)\right]^2 .
\]
For odd \(r\), each inner sum vanishes by \(a\mapsto-a\); for even \(r\), the displayed coefficient is positive. Constants and repeated charges cause no exception. Setting \(m=0\) also checks the normalization.

Writing \(g_e(\theta)=\cos(\theta_i-\theta_j)\), the doubled exponent is
\[
2J_eg_e(\theta)+2\kappa_eg_e(\phi)
=(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
 +(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)).
\]
Both coefficients are nonnegative. Expanding the finite bounded exponential and including the target plus or minus factor gives
\[
\mathcal Z_J\mathcal Z_\kappa
  \big(\langle f_q\rangle_J^{\rm clk}
       \pm\langle f_q\rangle_\kappa^{\rm clk}\big)\ge0.
\]
Thus \(|\langle f_q\rangle_\kappa^{\rm clk}|
 \le\langle f_q\rangle_J^{\rm clk}\).
The **mixed** product of the two normalizers is retained throughout; no replacement of \(Z_\kappa\) by \(Z_J\) occurs.

For \(\alpha=\theta_x+\theta_y\), \(\beta=\theta_u+\theta_v\), put
\(F_\pm=\langle\cos(\alpha\pm\beta)\rangle^{\rm clk}\). Direct multiplication gives
\[
F_--F_+=\operatorname{Cov}(\sigma_x\sigma_y,\sigma_u\sigma_v),
\quad
F_-+F_+=G(x,u)G(y,v)+G(x,v)G(y,u),
\quad F_+=-\tfrac12U_4 .
\]
Character comparison and the triangle inequality prove (DI96.1); the all-plus character alone proves (DI96.2). These identities hold with repeated vertices, including a constant probe \(\sigma_x^2\). Two independent positive dimers prove coefficient-one sharpness in the stated finite-graph class.

**Audit verdict:** the self-contained finite proof and constants pass. In particular, for two nonnegative coupling fields \(J\ge K\), this directly proves \(-U_K\le-U_J\) at fourth order. A previous general caution about importing CJN monotonicity must not be used to discard this new independent fourth-order proof.

### Exactly which old obstacles are resolved

For four distinct terminals and \(J=|\kappa|\), combine (DI96.2) with the earlier algebraic current numerator identity \(U_\kappa=-2I_\kappa/z_\kappa^2\). On the positive all-connected current law,
\[
\left|\mathbb E_{\nu_J^{\rm conn}}
       \prod_e\eta_e^{n_{1,e}+n_{2,e}}\right|
 \le (Z_\kappa/Z_J)^2,\qquad \kappa_e=\eta_eJ_e.       \tag{DI96.3}
\]
The zero connected-mass case needs no conditional law. This is precisely the normalized phase estimate missing from the earlier four-replica interface. The earlier failed augmented-FK conditional-balancedness argument stays invalid; the new clock proof supplies a different valid route.

Likewise, the earlier negative covariance example for arbitrary Hadamard-coordinate monomials remains correct. The new positivity class is cosine characters with duplicated plus/minus factors, not that false larger class.

The reviewed CJN qualification correctly keeps three separate facts: restricted assertion (43) is contradicted by the subdivided parallel-path example; this does not contradict unrestricted (42) or the stated main theorem; its examined proof is not adopted as verified. The new clock argument repairs neither the false auxiliary assertion nor general-order Ursell monotonicity. It proves the fourth-order statement independently.

### Infinite volume and use boundaries

For fixed finite labels, bounded cylinder observables pass through any signed free-volume subsequential limit. The positive side passes through the corresponding ferromagnetic free exhaustion. The cubic application \(|\kappa_e|\le\beta_c\) uses the full homogeneous critical \(G_c\), and identification with a canonical signed state additionally cites the unit's prior signed-state uniqueness theorem. The finite proof itself does not need that theorem.

On a duplicated coupled graph, (DI96.1) retains both within-layer and cross-layer positive propagators. It does not permit replacement by a decoupled halfgraph, signed propagators, or a smaller conditional source law. These distinctions matter for attempted fold-connector compositions. The theorem is an upper comparison, and alone supplies no positive ordinary-fold connector mass.

## 3. A genuine joint endpoint improvement

For four fixed nonzero nonnegative smooth compact profiles with pairwise disjoint supports, let
\[
w_{i,R}(x)=b_Rf_i(x/R),\quad
D_R=\sum_{\mathbf x}\prod_iw_{i,R}(x_i)Q(\mathbf x),\quad
\Pi_R(\mathbf x)=\prod_iw_{i,R}(x_i)Q(\mathbf x)/D_R,
\quad Q=-U_4\ge0.
\]
This is the actual four-source law conditioned on joining; \(b_R>0\) is arbitrary. Finite source sums are exhausted at each fixed \(R\) before translation invariance or critical estimates are used.

The full-correlator transport input follows from the already checked localized current theorem:
\(2T_z\ge G_{az}Q(z,b,c,d)\), while \(T_z\le Q(a,b,c,d)/2\). Hence
\[
Q(a,b,c,d)\ge G_{az}Q(z,b,c,d).                       \tag{DI96.4}
\]
It includes marked coincidences and is not a new monotonicity assumption.

The new nonradial convolution lemma says, for every fixed smooth nonnegative \(f\),
\[
F_R(z)=\sum_yG(y)w_R(z-y)
 \ge c_{f,\varepsilon}R^{-\varepsilon}\chi_R w_R(z)
 \quad\text{for every }z,\qquad
\chi_R=\sum_{\|y\|_\infty\le R}G(y).                 \tag{DI96.5}
\]
The proof handles small smooth values, not just a positive plateau:

1. Bounded signed reproducing weights on every sufficiently large discrete cube reproduce all polynomials below a fixed degree \(k\). Taylor expansion and \(f\ge0\) give
\[
|Q_n|^{-1}\sum_{y\in Q_n}f(t-y/R)
 \ge c_k f(t)-C_{f,k}(n/R)^k.
\]
For finitely small \(n\), retain the central sample. No invalid estimate of derivatives by powers of \(f(t)\) is used.
2. On \(f(t)\ge R^{-2}\), set \(r=\lfloor R^{1-\eta}\rfloor\), \(k\eta>2\). The error absorbs uniformly for every \(n\le r\). The MMS cube-radial minorant \(q(3\|y\|_\infty)\) has a positive layer decomposition, so every such cube average can be used.
3. MMS shell counting gives its mass at least \(c\chi_r\) and \(\chi_r\ge c(r/R)^3\chi_R\). Choose \(\eta=\varepsilon/3\).
4. On \(0<f(t)<R^{-2}\), the critical \(cR^{-2}\) two-point lower bound summed over a fixed positive part of the profile gives \(F_R\ge cb_RR\), while the desired right side is at most \(Cb_RR^{-\varepsilon}\). At \(f(t)=0\) the assertion is immediate.

Summing (DI96.4) against the unchanged \(i\)-th profile and using (DI96.5) yields, uniformly over every positive-probability conditioning on the other endpoints or any subset of them,
\[
P(X_i=x\mid X_J=x_J)
 \le C_\varepsilon R^\varepsilon/\chi_R.             \tag{DI96.6}
\]
This is a conditional estimate, not a product law.

For \(m=1,2,3\) relative vectors from a fixed anchor, the old marginal atom estimate used once plus (DI96.6) gives
\[
\|\rho_R^{(m)}\|_\infty\le C_\varepsilon R^\varepsilon\chi_R^{-m}.
\]
The complementary all-scale input \(G_{\rm separated}\ge c/(R\sqrt{\chi_R})\), ordinary upper \(G_{\rm separated}\le C\chi_R/R^3\), and a three-leg source star give
\[
D_R\ge cb_R^4R^9\chi_R^{-3/2},\qquad
\|\rho_R^{(m)}\|_\infty\le C\chi_R^{7/2}R^{-3(m+1)}.
\]
Interpolating with weight \(2m/(2m+7)\) on the latter removes \(\chi_R\):
\[
\|\rho_R^{(m)}\|_\infty\le C_\varepsilon
 R^{-6m(m+1)/(2m+7)+\varepsilon}.                    \tag{DI96.7}
\]
The exponents \(4/3,36/11,72/13\) and joint exponent \(111/13\) check. Relative boxes of radius \(R^{\alpha_m/(3m)-\delta}\) have vanishing mass. Unlike marginal diffusion alone, this excludes rigid relative offsets at those specified submacroscopic scales. It still permits concentration in shrinking macroscopic neighborhoods and proves neither independence nor a full-dimensional limiting density.

The Duminil-Copin–Panis lower estimate, MMS, infrared bound, and ADC susceptibility comparison retain their earlier primary-source status. This intake read and reconstructed the scalar all-scale \(\chi_R\ge cR^{4/3}\) and strict-refinement audit, but did not reopen those primary papers. The joint proof needs the constant-power and separated-correlation consequences, not the unquantified strict refinement.

## 4. Actual component-set law and controlled escape

The escape theorem works with the original four independent source sums. Write \(C_{ij}=\langle M_iM_j\rangle\), \(Q=-\kappa(M_1,M_2,M_3,M_4)\), and \(\nu\) for the joined component-set law. Clear the union of vacuum components hitting \(B\), leaving \(D\), and set
\(\Delta C_{ij}=C_{ij}-C_{ij}^D\ge0\), \(H_{ij}=\mathbb E^{00}\Delta C_{ij}\).
The exact component-record factorization gives
\[
Q\,\nu(K\cap B\ne\varnothing)
 \le 2[C_{ij}H_{k\ell}+C_{k\ell}H_{ij}
           -\mathbb E^{00}(\Delta C_{ij}\Delta C_{k\ell})].       \tag{DI96.8}
\]
At fixed physical marks, source-component avoidance is
\(\mathbb E^{00}(G_D(a,b)/G(a,b))(G_D(c,d)/G(c,d))\).
All physical marked occurrences, including pairs canceled in the parity set, must survive. In particular \(G_D(a,a)=1_{\{a\in D\}}\) for this record identity. This prevents a repeated-label loophole. The two losses live in the same random remainder, and their product is nonnegative without current association.

The imported pair-plus-vacuum reflected screen supplies
\(H_{ij}(B_L)\le12K_{\rm IR}W_iW_j/L\). It is not directly applied to two sourced currents; (DI96.8) supplies that separate step. Let
\(m_R=\min_{\|v\|_\infty\le2C_0R}G(v)>0\).
The source star retains the two pair covariances separately:
\[
Q_R\ge2m_R^2W_3W_4C_{12},\qquad
Q_R\ge2m_R^2W_1W_2C_{34}.
\]
Apply these lower bounds only after outer exhaustion. The cancellation gives
\[
\limsup_{N\to\infty}\nu_{R,\Lambda_N}
 (K\not\subset\Lambda_L)
 \le \min\{1,24K_{\rm IR}/(Lm_R^2)\}
 \le \min\{1,CR^4/L\}.                              \tag{DI96.9}
\]
I independently checked the factor \(24\), same-graph record identity, and order of limits. The earlier reflected-screen theorem itself is a retained attributed input, not newly fully re-audited here.

For each fixed finite connected set \(K\),
\[
\nu_{R,\Lambda_N}(K)\longrightarrow
 a_{\mathbf w}(K)\,r_c(K)^2/Q_R,\qquad
r_c(K)=\left\langle
 e^{-\beta_c\sum_{e:e\cap K\ne\varnothing}\sigma_e}
 \right\rangle_c .
\]
The normalized partition convention makes \(r_c(K)=\lim Z_{\Lambda_N\setminus K}/Z_{\Lambda_N}\); isolated spins contribute one. This is a bounded local spin observable. There are only finitely many subsets of each fixed cube, so (DI96.9) gives tightness and mass one on the countable space of finite component sets. Thus convergence is in **total variation at each fixed \(R\)**. No internal current-color convergence is claimed.

The limiting radius has fractional moments \(p<1\) bounded by \(C_pR^{4p}\). Uniform eventual finite-volume tails, with coefficient doubled to \(48K_{\rm IR}\), justify the unbounded-radius passage; an unbounded-observable conclusion is not inferred from total variation alone.

For a source-excluding slab of \(\ell\) levels, truncated transversely at \(L\), clocks of rate \(1/\ell\) give
\[
\limsup_{N\to\infty}\frac{\mathbb E Q_{D_t^{\Lambda_N}}}{Q_R}
 \le e^{-t}+CR^4/L .
\]
The exact limiting contact Laplace transform is now available. \(L=R^{4+\varepsilon}\) gives vanishing escape error, but its rescaled transverse diameter diverges. This does not control a fixed macroscopic plane patch or a scale-\(R\) escape modulus.

## 5. Relation to our occupation budget and the remaining original gap

For a finite \(\Omega_R\) containing the entire positive support of at least one \(w_{i,R}\), the localized seed and actual critical set law give
\[
D_R\,\mathbb E_\nu |K\cap\Omega_R|
 \ge\sum_{z\in\Omega_R}F_{i,R}(z)q_i(z),
\quad q_i(z)=-\kappa(\sigma_z,(M_j)_{j\ne i})\ge0 .
\]
By (DI96.5) and \(\sum_z w_i(z)q_i(z)=D_R>0\),
\[
c_R:=\mathbb E_\nu |K\cap\Omega_R|
 \ge c_\varepsilon R^{-\varepsilon}\chi_R
 \ge c'_\varepsilon R^{4/3-\varepsilon}.             \tag{DI96.10}
\]
For each fixed bubble radius multiplier \(C\), \(B_{CR}\le C'R\), so
\(c_R/B_{CR}\to\infty\) for \(\varepsilon<1/3\).
For \(|\Omega_R|\le CR^3\), the retained positive-profile potential bound gives, with
\(L_R=\sum_{\Omega_R}\prod_iF_i\) and
\(V_*=\sqrt{\prod_i\operatorname{Var}(M_i)}\),
\[
\frac{2L_R}{c_RV_*}\le C_\varepsilon R^{-1+\varepsilon},
\qquad 2L_R/c_R\le D_R.                             \tag{DI96.11}
\]
This controls the exact product-seed **certificate**, not \(D_R/V_*\) from above.

These statements extend the earlier self-source occupation obstruction to arbitrary four separated fixed smooth profiles, albeit with an arbitrarily small power loss and a window containing a whole source support. Our prior compact self-source core estimate had a different no-loss scope and did not require the window to contain the whole original source support. That core statement is not contradicted or automatically subsumed; the new four-profile statement also gives no source-excluding-window bound. The new critical set law removes a liminf/limsup limitation for fixed bounded component occupations. Both are meaningful improvements, not a claim that the original amplitude problem is solved.

A useful next reuse is the now-valid fourth-order signed comparison wherever an ordinary-fold argument retains its full positive graph, and the uniform conditional endpoint law when analyzing actual **joint** source configurations. What remains necessary is a positive lower estimate for an original four-source connector or a physical nonlinear prediction gain. The current inequalities do not produce it: signed comparison is an upper bound; endpoint law is already conditioned on a collision; scale-\(R\) contact/escape remains uncontrolled; and the product certificate is proved to vanish.

Finally, the 7a89 native/augmented law obstruction remains unaffected. These collision and branch theorems do not give the missing native odd-component one-point lower bound required by the rejected logarithmic-Binder shortcut. No claim of a positive original \(\Gamma\), a positive limiting Binder deficit, or completion of any remaining original O1–O5 target is made.
