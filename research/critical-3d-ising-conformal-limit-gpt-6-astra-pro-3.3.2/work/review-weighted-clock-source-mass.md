# Independent review of weighted clocks and original-source component mass

Research batch 21; Ising 3.3.2. Reviewer: the defect/forum investigator, independently of the main manuscript's author. Review date: 2026-10-07 UTC.

Reviewed main proof: [weighted-clock-source-mass.md](weighted-clock-source-mass.md), **19,452 bytes**, SHA256 **1cc47518697ec1e1034e51e9e68dbbc5f0f5a615f565445b7588809f09d150e0**. The entire WC1–WC21 manuscript was read and independently reconstructed. A missing backslash before the spacing command in WC6 was reported to the author and corrected before this binding.

**Decision:** the finite weighted-clock bound, optimized lower tail, fractional reciprocal moments, stopping-time exponential bound and stated original-Gaussian passages pass this review. They do not establish a Poisson law, a native-first-current geometric lower bound, or a scale-uniform positive fourth deficit.

## 1. Exact source scope and prior-result check

Peer inputs were read at frozen main **18cfbfb38e5737cf6ed73278376a59634ab1a7a2**, without peer modification. Their cached bytes were independently rehashed as Git blobs:

| Source | Git blob | Direct read/reconstruction here |
|---|---|---|
| unit -2, msg/plane-vacuum-clearing.md | f858933975587f6cb144c791107958c9fa82beb7 | Complete-record finite identities (1)–(3), cumulative rank-one formula (13), and fixed-edge count/localization passage (31)–(33) |
| unit -2, msg/plane-clearing-covariance-flow.md | b3a403900caa68a4424fabf44e63fd845711e4ca | Full supplement (66)–(73), including the arbitrary nonnegative source supported on the queried set and all \(0<r<1\) moments in (69); adjoining scope checked |
| original unit, work/current-hit-prediction.md | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da | Complete-record proof of (15b) and its conditional rank-one decomposition (15c) |
| original unit, work/white-source-occupation.md | 61fdeddfa35fc7f014c18f5e737ce4c904ee103a | Complete unconditional free-graph screen section, (7)–(10), including diagonal marks |
| own work/true-deletion-horizon.md | b3821c8aba4263f28fd7b7e0d9e748d979b0797a | Definitions, H4–H15 and the original-source/finite-history limit distinction |

This is not a rereview of every historical input to the reflected-current screen or the complete nonlinear plane-flow proof. The main proof only needs the explicitly reconstructed finite identities and the retained screen/critical-state inputs.

The existing peer (69) already proves a constant-rate Laplace estimate and the full family \(\Gamma(1-r)c_g^r\), \(0<r<1\), for sources supported on the queried set. That negative-moment family is not newly discovered here. WC extends the deterministic rate profile, takes the original source itself as the rate profile, and uses the resulting conditional Laplace bound to strengthen the actual discrete-history mean-time estimate.

A bounded additional prior-work check was made:

* Plain 3.3.1 work/source-occupation-resolvent.md, blob 79563a40dd2a9254b457d831afe2876be95129a6, was read in full. It gives an occupation resolvent law under explicit Gaussian candidate assumptions and a two-point envelope. It does not state WC's unconditional weighted-clock lower tail or actual stopping-time exponential bound.
* Plain 3.3.1 work/survival-weighted-occupation-transport.md, blob cfb14dd558325f09907670d5dd13cc4e92413cae, was read in full. Its finite positive moment/exponential upper-tail estimates concern a survival-weighted mixed/deleted experiment after a first native odd component. The retained survival factor and its observation bubble are different from WC3–WC14; its physical mass consequence does not replace WC's source law.
* 3.3.4 work/boundary-observation-clock.md, blob a7e2a9d6d1c1010cb10e11937fb615a9cfe2a9c2, was checked at the level of its full headings/keyword scope and §§1–2 definitions and exact finite observation law. Its variable rates govern Brownian statistical observation of spins. They are not first-arrival clearing of double-vacuum components. The rest of its theorem stack was not reaudited here.

The frozen tree's relevant clock/clearing/occupation paths and available local mathematical text were also searched. No matching arbitrary-rate clearing/source-mass stopping theorem was found within these checked sources. This is not a literature-wide priority claim.

## 2. Complete-record identity and the clock filtration

WC2 is the ordered two-mark source mixture with normalizer \(V_H\). For distinct positive-weight marks the sourced current plus vacuum has both marks in the same full union component. At a repeated mark the parity source is empty, but the marked root survives as part of the record. That sector cannot be discarded.

For a deterministic observed set \(B\), fix all complete current records touching \(B\), their vertex union \(S\), and \(D=H\setminus S\). Both crossing currents are zero. The double-vacuum record weight has exterior factor
\[
(Z_D^\varnothing)^2/(Z_H^\varnothing)^2.
\]
Multiplication by zero-extended \(G_D(x,y)\) replaces exactly one exterior partition factor by its two-mark factor, provided both labels survive. Summing yields the sourced-plus-vacuum avoidance mass multiplied by \(G_H(x,y)\), with no additional factor of two. On \(x=y\), the only distinction is the retained root survival indicator; on zero-correlation pairs no conditional law with a zero normalizer is used.

Conditioned on the component \(K\), independent first-arrival clocks give
\[
P(B_t\cap K=\varnothing\mid K)
=\exp\!\left(-t\sum_{z\in K}\rho_z\right).
\]
Contracting the exact two-mark identity by \(w_xw_y/V_H\) proves WC4. The observable source coefficients and its normalizer remain the original ones.

The generator computation uses a specific filtration: reveal arrived clocks and complete cleared records, leaving future clock values and currents internal to the remainder unobserved. At a surviving vertex no arrival has occurred, so the clock has its original residual rate by memorylessness. Complete-record factorization leaves two independent vacuum currents on the remainder. The information that surviving clocks have not yet rung does not reveal the internal partition of those remaining currents. An already removed vertex's later arrival is skipped.

Thus, conditional on the entire revealed history, an alive root \(z\) clears its component with the fresh rooted double-vacuum kernel. The singleton switching identity gives
\[
E[G_A(x,y)-G_{A\setminus K}(x,y)\mid z,A]
=G_A(x,z)G_A(y,z).
\]
After source contraction the expected decrement is \(F_A(z)^2\). This proves the factor and sign in WC7. The graph-state jump process is finite even though the underlying current occupations are unbounded; the complete-record kernel is a probability law. The finite generator and all its expectations are therefore justified directly.

This auxiliary one-record clearing process is not the later fresh \(Q_{w,A}\) discrete deletion chain. WC uses an exact identity between certain expectations, not an identification of the two processes.

## 3. Coercivity, optimization and reciprocal moments

On every actual remainder, with zero extension,
\[
V_A=\sum_{z:w_z>0}\frac{w_z}{\sqrt{\rho_z}}\,
                   \sqrt{\rho_z}F_A(z).
\]
Cauchy–Schwarz gives WC8 with the **original** deterministic
\(A_\rho=\sum w_z^2/\rho_z\). Rates must be positive on the observing source support. Extra non-source rates are allowed and only increase the available squared-potential sum.

Combining the generator with Jensen gives
\[
y'(t)\le-(V/A_\rho)y(t)^2,\qquad y(0)=1.
\]
The coefficient is \(V/A_\rho\), not \(V^2/A_\rho\): \(y\) has already been divided by the original variance. Integrating the reciprocal, with extinction treated separately, proves WC5.

For \(Z_\rho=R_\rho/S_\rho\), substitute \(t=s/S_\rho\) to obtain
\(Ee^{-sZ_\rho}\le(1+s)^{-1}\).
Exponential Markov gives \(e^{s\varepsilon}/(1+s)\). Its minimum on \(s\ge0\), for \(0<\varepsilon<1\), occurs at \(s=\varepsilon^{-1}-1\), with value
\[
\varepsilon e^{1-\varepsilon}.
\]
At \(\varepsilon=1\) the minimizer is zero; for larger \(\varepsilon\) the stated optimized range is correctly not extended. The simpler choice \(s=\varepsilon^{-1}\) gives \(e\varepsilon/(1+\varepsilon)\), clipped at one.

The marked component contains a positive-source vertex, hence a positive-rate vertex. Thus \(Z_\rho>0\) in every finite experiment. Tonelli and the beta integral yield
\[
EZ_\rho^{-r}
\le\frac1{\Gamma(r)}
\int_0^\infty\frac{s^{r-1}}{1+s}\,ds
=\Gamma(1-r),\qquad 0<r<1.
\]
The restriction is necessary for this integral at both endpoints. No reciprocal first moment follows. The main statement does not present the gamma constant as an optimal constant for the class of finite Ising graphs.

For \(\rho=w\), \(A_\rho=W\), so the natural mass scale is \(S=V/W\). Multiplication of \(w\) by a constant changes both source mass and scale by that constant, leaving \(Q_w\) and the normalized mass unchanged. At total rate \(B\), the rate Cauchy inequality \(A_\rho B\ge W^2\) has equality at rates proportional to \(w\) and zero elsewhere. This optimizes the proof's coercivity coefficient, not every possible clearing experiment's true performance.

## 4. Stopped product and its exponential consequence

The genuine deletion chain uses fresh conditional \(Q_{w,A_j}\) components with unchanged observing coefficients. On \(j<\tau_a\),
\[
V_j>(1-a)V_0,\quad W_j\le W_0,\quad
V_j/W_j\ge(1-a)V_0/W_0=S_a.
\]
There is no zero denominator before this stopping time. Applying the finite one-step Laplace bound conditional on the entire previous record proves WC13.

For the stopped product WC14, its one-step ratio before stopping is
\((1+tS_a)e^{-ts_j}\),
whose conditional mean is at most one; after stopping the ratio is one. Thus it is a nonnegative supermartingale. The sum in its exponent includes exactly the masses removed before the stopped state, so no off-by-one query is present.

At the stop the removed source mass is at most \(W_0\), and therefore
\[
E(1+tS_a)^{\tau_a}
=E\!\left[Z_{\tau_a}(t)e^{t\sum_{i<\tau_a}s_i}\right]
\le e^{tW_0}.
\]
The finite graph bounds the stopping time by its positive-source vertex count. Alternatively stopping first at \(\tau_a\wedge n\) and using monotone convergence proves the same conclusion whenever that passage is desired.

Setting \(t=(e^\theta-1)/S_a\) gives
\[
Ee^{\theta\tau_a}
\le\exp\{r_a(e^\theta-1)\},\qquad
r_a=W_0^2/((1-a)V_0).
\]
This is the positive-exponential-moment bound of a Poisson variable. It does not imply equality in distribution, stochastic domination, or a variance inequality obtained by comparing second derivatives. The first right derivative at zero is legitimate because both sides equal one there and does give the previously known mean bound.

For integer \(m>r_a\), Markov and \(\theta=\log(m/r_a)\) give the stated
\(\exp[-r_a\mathcal H(m/r_a)]\) bound for \(\{\tau_a\ge m\}\).
The event \(\{\tau_a>m\}\) equals \(\{V_m>(1-a)V_0\}\); using \(m+1\) gives the sharper integer threshold and the manuscript accurately labels its \(m\) version as weaker. WC15 preserves that convention.

## 5. Canonical Gaussian one-step law and conservative history limits

The finite-pair source plus vacuum law in the original critical state has finite components at fixed marks. The adopted free-graph screen bounds the **unnormalized** escape probability by twice the sum of the six reflected infinite-state correlations. Dividing by the finite-graph \(G_H(x,y)\), whose limit is positive, is valid at fixed marks; for repeated marks the denominator is one. The infrared estimate makes the reflected correlations tend to zero as the localization cube grows.

The finite-edge count formula (33) passes each current count probability by local spin convergence. Its first count-moment bound yields tightness on the finite count space, hence total-variation convergence there. Together with the uniform escape screen, this passes full finite component records and establishes almost sure finiteness of the limiting marked component. It is stronger than passing a global event by local weak convergence alone. No white-tangent assumption or scale-uniform screen rate is imported.

For a fixed finite source cutoff, only finitely many endpoint pairs are present and the complete-component passage applies. For the full Gaussian at each fixed real \(N\), the ordered endpoint weights are summable and normalize to \(V_N\). The truncated endpoint law is exactly the full law conditioned on both marks falling in the cutoff, once the free outer limit has been taken. Its total variation distance tends to zero.

WC18 supplies the uniform component-mass difference even if a component were not spatially bounded: the omitted source mass bounds every component's omitted weight. Thus the bounded Laplace functions pass through the source cutoff with the original full-source normalizer. Integrating the limiting Laplace estimate proves reciprocal moments directly; one does not pass an unbounded negative moment by an unsupported uniform-integrability assertion.

The occupation identity yields
\[
E_Qs_w(K)=V^{-1}\sum_xw_xF(x)^2.
\]
Cauchy with weights \(w_x\) gives the lower bound \(V/W\); the upper bound is \(\sup_xF(x)\). The original Gaussian susceptibility comparison then proves WC20 at all real scales. No such translation-invariant potential envelope is imposed on random remainders. Upper first moments give tightness at infinity, and the optimized small-tail estimate gives tightness away from zero. Portmanteau for the lower-semicontinuous reciprocal functions preserves every displayed fractional bound in any probability limit.

For histories the manuscript makes a deliberately weaker and valid statement. Apply the finite-graph exponential bound before limits, then take the free-box limsup at fixed source cutoff and real \(N\), and only then remove the cutoff. The deterministic original \(V,W\) converge. This proves WC21 directly for the limsup of the finite expectations; it requires neither convergence of stopping indicators nor identification of an infinite adaptive history. Only afterwards may a chosen real scale sequence and integer horizon vary.

## 6. Original-goal and geometry boundary

The controlled quantity is the original weighted source occupation of the **complete sourced-plus-vacuum union component**. It includes attached vacuum paths. It is not the first current's native odd component, not a physical two-sourced-current meeting event, and not the covariance loss among surviving source pairs.

For the full Gaussian its mass scale is \(\chi_N\), while total source mass is \(N^3\); the ratio is \(\gamma_N\asymp\chi_N/N^3\). A positive lower quantile at the former scale does not give a macroscopic source-mass fraction or a positive fourth deficit. The stopping upper scale remains \(1/\gamma_N\). The existing vanishing-loss condition \(m_N\delta_N\to0\) cannot overlap with \(m_N\gamma_N\gtrsim1\), since the already proved \(\delta_N\ge\gamma_N\) excludes that possibility.

A plane-only clock has zero rates at bulk source sites and hence no finite \(A_\rho\) for that bulk source. Consequently WC's weighted theorem does not silently transfer the plane-source lower tail to the opposite-bulk component's plane-contact law. The older likelihood/reciprocal-contact gap remains.

All stated improvements are therefore valid analytic control of the original component mass and deletion-time upper tail. They supply no native geometric joining estimate, surviving-pair positive jump, GS12 signed primitive, fixed-power amplitude or full conformal limit. This limitation is part of the reviewed theorem, not an additional premise concealed by the new bounds.
