# Whole-source positive pinning: actual field comparison and a source-response cost

**Unit:** Ising 3.3.9. **Batch:** 11. **Author:** multi_terminal. Baseline: ef5a180ba073b5acfea3b8acfe3cb65e88d3256d. Read-only source checkpoint: 3f4424e14234e47fa5fc8c49252d5959a7e515cd. The [complete problem](../input/problem.md) remains open. This new manuscript requires a separate nonauthor review.

The new comparison concerns the unchanged complete source under arbitrary actual nonnegative magnetic fields, including any finite set of simultaneous positive pins. There is no one-port decomposition, deletion of internal cycles, or independent-block premise. If \(m\) is the mean of the source after the fields are applied and \(V\) is its original zero-field variance, then:

* the centered variance changes by at most \(m^2\);
* the actual fourth deficit changes by \(O(Vm^2+m^4)\);
* the entire magnetization transform changes by \(O(m/\sqrt V)\) on every fixed complex compact set;
* on the entire positive real probe-field axis, the mean increment is at most \(m/\sqrt V\), the pressure increment is at most that quantity times the probe field, and the susceptibility loss has an explicit comparable bound.

The mean is independently paid by the original two-point source potentials:
\[
m\le\sum_i\tanh(h_i)F_i,\qquad F_i=E_0(\sigma_iM).
\]
For hard pins, each distinct pinned site has coefficient one in this sum. In the prescribed cubic normalization, simultaneous pins with total source potential \(o(\sqrt{V_N})\) therefore have vanishing normalized response changes. In particular \(o(\sqrt{N^3/\chi_{\lceil N\rceil}})\) arbitrarily placed positive pins are insufficient to cause an order-one change of the full-source fourth deficit. The sufficient count \(o(\sqrt N)\) follows without an assumed critical exponent.

These are perturbation comparisons, not upper bounds on the original fourth deficit. A complete-source pin average can still carry a fourth-amplitude signal after division by its vanishing first-order scale. An exact source-weighted mixture identifies that amplification, and a genuine finite ferromagnetic star family demonstrates why disappearance of every unamplified source-root pin perturbation does not imply disappearance of the amplified pin response.

## 1. Actual fields, means and third curvature

Let \(H\) be a finite free zero-field pair Ising graph with finite couplings \(J_e\ge0\). Fix
\[
M=\sum_xw_x\sigma_x,\qquad w_x\ge0,\qquad
W=\sum_xw_x,\qquad V=E_0M^2.
\]
Except where unnormalized identities are used, suppose \(w\not\equiv0\), so \(V>0\). A field vector \(h\ge0\) means exactly the actual density
\[
\frac{d\mu_h}{d\mu_0}
=\frac{\exp(\sum_i h_i\sigma_i)}
       {E_0\exp(\sum_i h_i\sigma_i)}.
\tag{PSR1}
\]
The coefficient in the exponent is \(h_i\), with no unrecorded factor of \(\beta\). A hard positive pin on a finite set \(U\) is the limit \(h_i\to+\infty\), \(i\in U\); it is the actual conditional law \(\mu_0(\,\cdot\mid\sigma_U=+)\). Any remaining finite nonnegative fields may be retained. All these conditioning events have positive probability in the finite model.

Put
\[
m=E_hM,\quad v=\operatorname{Var}_h(M),\quad
b=-\kappa_{3,h}(M),\quad D_h=-\kappa_{4,h}(M),\quad
F_i=E_0(\sigma_iM).
\]
GKS and GHS in the actual nonnegative-field pair model give
\[
\boxed{\quad
0\le m,\qquad 0\le V-v\le m^2,\qquad
0\le b\le2mv.
\quad}
\tag{PSR2}
\]
Here is the full argument. GHS makes \(\operatorname{Var}_h(M)\) nonincreasing when any field coordinate increases from zero, so \(v\le V\). GKS gives \(E_hM^2\ge E_0M^2=V\), so \(v\ge V-m^2\). GHS also gives \(b\ge0\). Finally,
\[
E_hM^3-mE_hM^2
=\sum_{a,b',c'}w_aw_{b'}w_{c'}
\operatorname{Cov}_h(\sigma_a,\sigma_{b'}\sigma_{c'})\ge0.
\]
Substitution in \(b=3mE_hM^2-E_hM^3-2m^3\) proves \(b\le2mv\). Repeated indices reduce by \(\sigma_x^2=1\); a resulting constant product has zero covariance. These inequalities also hold after actual hard pinning, by bounded moment convergence. Alternatively the pinned sites can be removed, leaving their constants in \(M\) and their nonnegative induced neighbor fields in the remaining graph.

The GHS input is the already adopted finite pair interface in [pinned-curvature.md](pinned-curvature.md), Section 1, with its retained Lebowitz attribution. PSR2 uses that established inequality in an arbitrary positive field. No new primary GHS audit or higher-cumulant sign is claimed.

## 2. The original two-point cost of any positive field

Let \(I=\{i:h_i>0\}\), initially finite with every \(h_i<\infty\). Increase its coordinates one at a time. GHS says that
\[
\operatorname{Cov}_{g+t e_i}(M,\sigma_i)
\le\operatorname{Cov}_{t e_i}(M,\sigma_i)
\]
whenever \(g\ge0\) has zero \(i\)-th coordinate. This follows by integrating the nonpositive third cumulants against \(w\) and each added coordinate of \(g\). Therefore the increase contributed by coordinate \(i\) is no larger than its increase in isolation.

At a single field, spin flip gives the exact density \(1+\tanh(h_i)\sigma_i\), and consequently \(E_{h_i e_i}M=\tanh(h_i)F_i\). Summing the coordinate increments proves
\[
\boxed{\quad
m\le\Lambda_h:=\sum_i\lambda_i F_i,\qquad
\lambda_i=\tanh h_i\in[0,1].
\quad}
\tag{PSR3}
\]
For a hard pinned site put \(\lambda_i=1\), after taking the indicated limit. The sum is over distinct physical sites. Repeatedly imposing the same hard pin does not create another term. The background can contain all original internal cycles and arbitrary interactions between the pinned sites. In particular PSR3 is not a sum of responses computed after deleting their mutual interactions.

The quantity \(\Lambda_h\) depends only on the actual field coefficients and the original zero-field two-point function. It contains neither a fourth cumulant nor an unknown Binder amplitude.

## 3. One auxiliary spin gives the exact fourth-order comparison

Add a spin \(\tau\) with zero external field and nonnegative pair couplings \(h_i\) to the physical sites \(i\). All original pair couplings are kept. Let \(\widetilde\mu_h\) be the free zero-field law on this augmented graph, with source coefficient zero at \(\tau\). Its partition function is twice the physical partition function at \(h\), because the partition functions at \(h\) and \(-h\) are equal. Thus
\[
\mathcal L_{\widetilde\mu_h}(M\mid\tau=+)=\mathcal L_{\mu_h}(M),\qquad
\mathcal L_{\widetilde\mu_h}(M\mid\tau=-)=\mathcal L_{\mu_h}(-M).
\tag{PSR4}
\]
The conditional law, including its normalizer, is exact. The augmented zero-field law is used for the proof; it is not substituted for the actual physical field law when an odd or centered observable is evaluated.

Write
\[
s=E_hM^2-V=v+m^2-V,\qquad
\widetilde V=V+s,\qquad
\widetilde D=3\widetilde V^2-E_hM^4.
\]
By PSR2, \(0\le s\le m^2\). Both even moments in this display are moments of the augmented zero-field source. Starting with an isolated auxiliary spin and increasing its couplings, the reviewed finite FT1--FT7 comparison in [fourth-order-transfer.md](fourth-order-transfer.md) gives
\[
0\le\widetilde D-D_0\le3[(V+s)^2-V^2],
\qquad
0\le E_hM^4-E_0M^4\le3[(V+s)^2-V^2].
\tag{PSR5}
\]
Every interpolation here is between genuine zero-field pair models. No positive-field extension of FT is assumed.

Expanding the actual centered fourth cumulant and using the definition of \(b\) gives
\[
\boxed{\quad D_h=\widetilde D-4mb-2m^4.\quad}
\tag{PSR6}
\]
Indeed \(E_hM^3=3mE_hM^2-2m^3-b\); substitution in the fourth-cumulant formula leaves exactly the two displayed correction terms. They cannot be omitted.

PSR2, PSR5 and PSR6 imply the finite comparison
\[
\boxed{\quad
-8Vm^2-2m^4\le D_h-D_0\le6Vm^2+m^4.
\quad}
\tag{PSR7}
\]
For the lower bound use \(\widetilde D-D_0\ge0\) and \(b\le2mv\le2mV\). For the upper bound use \(b\ge0\), \(s\le m^2\), and subtract the \(2m^4\) retained in PSR6. In particular
\[
|D_h-D_0|\le8Vm^2+2m^4.
\]
These inequalities extend to hard pins by finite-spin moment limits. They remain unnormalized identities at \(w=0\).

For reference, the leading constant eight on the negative side is sharp in the class of finite models. One spin with source \(M=\sigma\), \(V=1\), and actual mean \(m=\tanh h\) has
\[
D_h=2-8m^2+6m^4.
\]
Thus \((D_h-D_0)/m^2\to-8\) as \(h\downarrow0\). This is a finite sharpness check, not an original critical-scale example.

Put \(a=m/\sqrt V\). If \(a^2<1\), then \(v\ge V(1-a^2)>0\). The original zero-field bound \(0\le D_0/V^2\le2\) and PSR7 also give
\[
\left|\frac{D_h}{v^2}-\frac{D_0}{V^2}\right|
\le\frac{12a^2}{(1-a^2)^2}.
\tag{PSR8}
\]
To check the constant, use \(|D_h-D_0|/V^2\le8a^2+2a^4\), and bound the normalization change by \(2[(1-a^2)^{-2}-1]\). The numerator is \(12a^2\). No sign of \(D_h\) is needed.

## 4. Entire transforms and the actual odd part

Normalize by the original \(V\), and set
\[
L_h(z)=E_h e^{zM/\sqrt V},\quad L_0(z)=E_0 e^{zM/\sqrt V},
\qquad d=s/V\in[0,a^2].
\]
The augmented graph gives the exact splitting
\[
L_h(z)=
\underbrace{E_{\widetilde\mu_h}e^{zM/\sqrt V}}_{L_{\rm even}(z)}
+
\underbrace{E_{\widetilde\mu_h}\tau e^{zM/\sqrt V}}_{L_{\rm odd}(z)}.
\tag{PSR9}
\]
The first term is the even part of \(L_h\); the second is its odd part.

### 4.1 Even part: the existing finite coloring

The finite scalar FK martingale coloring BS23a of [boundary-scale.md](boundary-scale.md) applies to the original graph with an isolated auxiliary spin and the augmented graph. Both are zero-field pair models and use the same nonnegative source. It gives a coupling \(X_0,X_{\rm even}\) with
\[
E(X_{\rm even}\mid X_0)=X_0,\qquad
E(X_{\rm even}-X_0)^2=d.
\]
The source-dependent coloring is legitimate for this one scalar probe. It is not asserted to be a simultaneous optimal coupling of signed test functions. Zero-field GHS gives sub-Gaussian proxies \(1\) and \(1+d\) for these two variables.

Using the line integral for \(e^{zX_{\rm even}}-e^{zX_0}\), Hölder for the exponential, and Cauchy--Schwarz for the difference, exactly as in the read BS22 proof, gives
\[
|L_{\rm even}(z)-L_0(z)|
\le |z|\sqrt d\,
\exp\{(1+d)(\operatorname{Re}z)^2\}.
\tag{PSR10}
\]
The martingale cancellation also gives, for real \(t\),
\[
|L_{\rm even}(it)-L_0(it)|\le\tfrac12d t^2.
\]
This use of an existing zero-field coupling is separate from the physical positive-field law in PSR1.

### 4.2 Odd part: root pairing with repeated marks

For any finite zero-field pair ferromagnet, ordinary source switching gives the pairing upper bound
\[
G_{x_1\cdots x_{2k}}
\le\sum_{j=2}^{2k}G_{x_1x_j}\,
G_{x_2\cdots\widehat{x_j}\cdots x_{2k}}.
\tag{PSR11}
\]
Here products retain repeated labels. If \(x_1\) is repeated, the term pairing it with one equal label is already the entire left side, after cancellation. Otherwise reduce the other repetitions modulo two. In a sourced-plus-vacuum current pair, the component of \(x_1\) contains another surviving source. The union bound and the same source-switching identity used in CR8 of [core-response.md](core-response.md) give the displayed bound. Restoring the additional repeated-label terms only adds nonnegative correlations. A zero source partition is treated without division.

Contracting PSR11 proves the usual moment recursion and, with \(x_1=\tau\), its rooted version:
\[
E_{\widetilde\mu_h}M^{2k}\le(2k-1)!!\,\widetilde V^k,
\qquad
E_{\widetilde\mu_h}\tau M^{2k+1}
\le(2k+1)!!\,m\,\widetilde V^k.
\tag{PSR12}
\]
In the second statement the source has zero weight at \(\tau\), and \(E_{\widetilde\mu_h}\tau M=m\). Its first pairing step is \((2k+1)mE_{\widetilde\mu_h}M^{2k}\). All these contracted correlations are nonnegative.

The absolutely convergent odd power series then gives
\[
|L_{\rm odd}(z)|
\le a|z|\exp\{(1+d)|z|^2/2\}.
\tag{PSR13}
\]
No inequality of real transforms has been differentiated to infer coefficient signs.

There is a sharper bound on the imaginary axis. In the free FK graph of the augmented model, let \(T\ge0\) be the physical source mass of the cluster containing \(\tau\), and let \(T_C\ge0\) be the other cluster masses. Then
\[
E_{\widetilde\mu_h}[\tau e^{itM/\sqrt V}\mid\omega]
=i\sin(tT/\sqrt V)\prod_{C\not\ni\tau}\cos(tT_C/\sqrt V),
\qquad ET=m.
\]
The conditional probability of \(\tau=+\) is \(1/2\) for each FK graph, so this also has the exact physical pin interpretation. Using \(|\sin x|\le|x|\) and \(|\cos x|\le1\) yields \(|L_{\rm odd}(it)|\le a|t|\). This representation retains the complete cluster factor; it is not a claim that a magnetic tilt leaves an FK distribution unchanged.

Combining the two parts proves
\[
\boxed{\begin{aligned}
|L_h(z)-L_0(z)|
&\le |z|\left[\sqrt d\,e^{(1+d)(\operatorname{Re}z)^2}
             +a\,e^{(1+d)|z|^2/2}\right]\\
&\le2a|z|e^{(1+a^2)|z|^2},\\
|L_h(it)-L_0(it)|&\le a|t|+\tfrac12d t^2
\le a|t|+\tfrac12a^2t^2.
\end{aligned}}
\tag{PSR14}
\]
All moments of the one nonnegative probe consequently agree asymptotically whenever \(a\to0\). For example Cauchy's formula on \(|z|=R>0\) gives
\[
|E_h(M/\sqrt V)^k-E_0(M/\sqrt V)^k|
\le2k!\,aR^{1-k}e^{(1+a^2)R^2}.
\tag{PSR15}
\]
The centered transform has the similarly explicit bound
\[
\left|e^{-az}L_h(z)-L_0(z)\right|
\le3a|z|\exp\{a|z|+(1+a^2)|z|^2\}.
\]
The fourth-cumulant comparison PSR7 is quadratic in \(a\), stronger than the general fixed-compact estimate for that observable.

## 5. Direct actual response on the whole positive real field axis

The entire comparison is not the best real-axis estimate. Write
\[
p_h(t)=\log E_h e^{tM/\sqrt V},\qquad
p_0(t)=\log E_0 e^{tM/\sqrt V},\qquad
a_t=p_h'(t)-p_0'(t),\qquad t\ge0.
\]
Both derivatives are actual magnetic means with physical source fields \(tw/\sqrt V\), added to their respective backgrounds. FKG and GHS imply
\[
0\le a_t\le a_0=a,\qquad
a_t'=p_h''(t)-p_0''(t)\le0.
\]
The second inequality compares covariances at \(h+tw/\sqrt V\) and at \(tw/\sqrt V\), where all coordinates are nonnegative. Also \(0\le p_0'(t)\le t\), since \(p_0''(t)\le p_0''(0)=1\).

GKS for the raw second moment, at these same two field vectors, gives
\[
0\le p_0''(t)-p_h''(t)
\le[p_h'(t)]^2-[p_0'(t)]^2
=a_t[p_h'(t)+p_0'(t)].
\]
Consequently
\[
\boxed{\begin{aligned}
0&\le p_h(t)-p_0(t)\le at,\\
0&\le p_h'(t)-p_0'(t)\le a,\\
0&\le p_0''(t)-p_h''(t)\le a(a+2t),
\qquad t\ge0.
\end{aligned}}
\tag{PSR16}
\]
These are actual pressure, magnetization and susceptibility comparisons, derived separately from GKS/GHS. They are not obtained by differentiating an ordered pressure inequality.

For fixed finite source, both means tend to \(W/\sqrt V\) as \(t\to\infty\), because the event that all positive source sites are plus has positive probability in both laws, including after positive pinning. Hence \(a_t\to0\), and
\[
\boxed{\quad
\int_0^\infty[p_0''(t)-p_h''(t)]\,dt=a.
\quad}
\tag{PSR17}
\]
For the source centered in its own background law, subtract \(at\) from \(p_h(t)\). Its pressure difference lies in \([-at,0]\), and its mean difference lies in \([-a,0]\); its susceptibility is unchanged. The centered positive-field response is therefore also controlled on the same window.

The GHS comparison in this section is restricted to \(t\ge0\). For negative real \(t\), the combined fields can have mixed signs; PSR16--PSR17 are not copied to that case. The entire bound PSR14 covers any fixed negative or complex field without that misuse.

## 6. The original cubic model, all real scales, and arbitrary pin locations

Fix the prescribed infinite critical free state and a nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\). For every sufficiently large real \(N\), let
\[
w_N(x)=f(x/N),\quad M_N=\sum_xw_N(x)\sigma_x,\quad
V_N=E_0M_N^2,\quad F_N(i)=E_0(\sigma_iM_N),\quad n=\lceil N\rceil.
\]
The already reviewed original inputs, in PC12 and MT29--MT31, are
\[
V_N\asymp_f N^3\chi_n,\qquad
\Phi_N:=\sup_iF_N(i)\le C_f\chi_n,\qquad
\chi_n\le Cn^2,\qquad
W_N:=\sum_xw_N(x)\asymp_f N^3.
\tag{PSR18}
\]
The last comparison follows directly from compact support and a positive plateau. The all-space qualifier on \(\Phi_N\) is essential because pins need not lie in the source support.

Let \(h_N\ge0\) have any finite support, allowing hard positive pins. Define
\[
\Theta_N=\frac{\sum_i\lambda_{N,i}F_N(i)}{\sqrt{V_N}},
\qquad Q_N=\sum_i\lambda_{N,i},\qquad
\lambda_{N,i}=\tanh h_{N,i}
\]
with \(\lambda_{N,i}=1\) for a hard pin. Then
\[
\boxed{\quad
a_N:=\frac{E_{h_N}M_N}{\sqrt{V_N}}\le\Theta_N
\le C_fQ_N\sqrt{\frac{\chi_{\lceil N\rceil}}{N^3}}.
\quad}
\tag{PSR19}
\]
In the hard-pin case \(Q_N\) is exactly the number of distinct pinned sites. No locations, distances between pins, or conditional independence assumptions enter this bound.

**Original-scale theorem.** If \(\Theta_N\to0\) along all real \(N\to\infty\), then the actual positive-field or pinned source law has:
\[
0\le1-\frac{\operatorname{Var}_{h_N}(M_N)}{V_N}\le\Theta_N^2,\qquad
\frac{|D_{h_N}(M_N)-D_0(M_N)|}{V_N^2}
\le8\Theta_N^2+2\Theta_N^4\longrightarrow0.
\tag{PSR20}
\]
The means vanish after original normalization; the entire transforms and every moment of this one scalar positive probe agree asymptotically, for both uncentered and centered sources. Formula PSR8 also gives agreement of their own-variance normalized fourth deficits once \(\Theta_N<1\).

More quantitatively:

* complex disks \(|z|\le R_N\) are controlled whenever \(\Theta_NR_N\exp\{(1+\Theta_N^2)R_N^2\}\to0\); in particular \(R_N^2=o(\log(1/\Theta_N))\) with \(R_N\ge1\) is sufficient;
* imaginary-axis windows \(|t|\le T_N\) are controlled whenever \(\Theta_NT_N\to0\);
* on positive real windows \(0\le t\le T_N\), the actual pressures, magnetizations and susceptibilities all agree uniformly if \(\Theta_N\to0\) and \(\Theta_NT_N\to0\), by PSR16. The centered pressures and means obey the same error bounds.

At \(\Theta_N=0\), the source laws coincide exactly; no logarithm of zero is required to state the disk condition.

In particular,
\[
Q_N=o\!\left(\sqrt{\frac{N^3}{\chi_{\lceil N\rceil}}}\right)
\tag{PSR21}
\]
is sufficient. The stronger restriction \(Q_N=o(\sqrt N)\) is an unconditional simpler sufficient condition from the infrared upper bound. For a bounded number of hard pins, PSR20 gives a fourth-response error \(O_f(\chi_n/N^3)=O_f(N^{-1})\), uniformly over all pin locations.

Conversely, an order-one change of the original-normalized fourth deficit requires an order-one \(a_N\), by PSR7. Since \(a_N\le Q_N\Phi_N/\sqrt{V_N}\), a change of magnitude at least \(\varepsilon>0\) requires
\[
Q_N\ge c_{f,\varepsilon}\sqrt{\frac{N^3}{\chi_{\lceil N\rceil}}}
\ge c'_{f,\varepsilon}\sqrt N.
\tag{PSR22}
\]
For example \(8a^2+2a^4\ge\varepsilon\) forces \(a\ge\min\{1,\sqrt{\varepsilon/10}\}\). This is a necessary linear-source-response cost, not a sufficiency theorem for positive fourth amplitude or for a useful pin configuration.

The original fixed normalized scalar tilt remains outside the vanishing-cost conclusion. If \(h_{N,i}=t\,w_N(i)/\sqrt{V_N}\) with fixed \(t>0\), then \(\sum_iw_N(i)F_N(i)=V_N\) and \(0\le x-\tanh x\le x^3/3\) give
\[
0\le t-\Theta_N
\le\frac{t^3\|w_N\|_\infty^2}{3V_N}\longrightarrow0.
\]
Thus its cost tends to \(t\), not to zero. The true nonlinear response at such a fixed normalized field remains a possible original-amplitude mechanism and is not evaluated by this perturbative theorem.

### Limit order and finite-volume uniformity

First fix \(N\), the finite source, the finite field or pin set, and all finite field strengths. Prove the finite identities in a free box containing these sets, and exhaust the lattice. All required observables are bounded functions of these finitely many spins; multiplying by the fixed positive-field density, or by the finite pin indicator, preserves convergence and its strictly positive normalizer. Hard pins can equivalently be imposed directly before exhaustion. Their conditional event retains positive probability in the limiting free state by finite energy (also by positive association).

Only after this passage do the source scale and the field or pin sets vary. The auxiliary-spin law and finite coloring may be passed at each fixed source in the same way; no infinite-volume auxiliary graph, current tail, uniform rate of FK convergence, or interchange with \(N\to\infty\) is required. The positive-axis saturation argument in PSR17 also holds for the resulting fixed finite source.

There is a uniform finite-graph version. In any actual finite original-lattice subgraph with retained couplings in \([0,\beta_c]\) and source \(0\le w\le w_N\), normalize by the original \(V_N\) and compare that graph's actual positive-field law with its own zero-field law. Write \(V_{H,0}=E_{H,0}M^2\le V_N\); its source potentials are bounded by \(F_N\). The transform and positive-axis bounds PSR14 and PSR16 still follow with \(\Theta_N\) as upper bound, because the reference exponential proxy is at most one. The variance and fourth bounds are precisely
\[
0\le\frac{V_{H,0}-\operatorname{Var}_{H,h}(M)}{V_N}\le\Theta_N^2,\qquad
\frac{|D_{H,h}(M)-D_{H,0}(M)|}{V_N^2}
\le8\Theta_N^2+2\Theta_N^4.
\]
Their constants are independent of finite outer depth. This version compares two laws on the same chosen finite graph; it does not replace \(V_{H,0}\) by \(V_N\) in the variance loss, or assert that the finite zero-field law has already retained the full original variance.

## 7. The complete source at every marked root: the necessary amplification

Return to a fixed zero-field graph and keep exactly the same full \(M\) for every marked root \(u\). Let
\[
b_u=-\kappa_3(M\mid\sigma_u=+),\qquad
a_u=F_u/\sqrt V,\qquad K=D_0/V^2.
\]
The existing actual-pin calculation PC2 gives
\[
b_u=3VF_u-E_0(\sigma_uM^3)-2F_u^3.
\]
Summing against the original source weights gives the already known PG root identity
\[
\sum_uw_ub_u=D_0-2\sum_uw_uF_u^3,\qquad
E_\pi\frac{b_u}{VF_u}
=K-\frac{2\sum_uw_uF_u^3}{V^2},
\quad \pi_u=\frac{w_uF_u}{V}.
\tag{PSR23}
\]
Terms with \(w_u=0\) have no root mass; nonzero \(w_u\) implies \(F_u\ge w_u>0\). The established GHS bound gives \(0\le b_u/(VF_u)\le2\). The identity is recorded as an existing interface, not as an independent lower bound on its left side.

There is also an exact actual single-pin fourth relation. Its even source moments are precisely the original even moments, so PSR6 becomes
\[
D_{u+}=D_0-4F_ub_u-2F_u^4.
\tag{PSR24}
\]
Consequently \(0\le D_0-D_{u+}\le8VF_u^2-6F_u^4\le8VF_u^2\). In the original cubic source, every such actual pinned fourth deficit differs from \(K_N\), in the common normalization, by at most \(8\Phi_N^2/V_N=O_f(\chi_n/N^3)\). The unknown original deficit has not disappeared: it is preserved by all these weak macroscopic pin perturbations.

To expose the source-reuse normalization through an actual law, choose a root independently with prior \(q_u=w_u/W\) and then use its actual plus-pin law. The root-forgotten mixture \(\bar\mu=\sum_uq_u\mu_{u+}\) obeys exactly
\[
\boxed{\quad
\frac{d\bar\mu}{d\mu_0}=1+\frac MW=1+a_*X,\qquad
X=M/\sqrt V,\qquad a_*=\sqrt V/W.
\quad}
\tag{PSR25}
\]
This is nonnegative because \(|M|\le W\). It is a specified spin experiment; it is not identified with the different native-current or FK marked-root priors in the peer PN/PD sources.

It follows without a Binder assumption that
\[
\chi^2(\bar\mu\Vert\mu_0)=a_*^2,\qquad
\|\bar\mu-\mu_0\|_{\rm TV}
=\frac{a_*}{2}E_0|X|\le\frac{a_*}{2},\qquad
\operatorname{Ent}(\bar\mu\Vert\mu_0)\le a_*^2.
\tag{PSR26}
\]
The entropy bound uses \(\log r\le r-1\) and \(0\log0=0\); no reverse entropy bound is claimed. For the original smooth source, \(a_*^2=V_N/W_N^2\asymp_f\chi_n/N^3\to0\).

Nevertheless the actual mixture has
\[
E_{\bar\mu}X=a_*,\quad E_{\bar\mu}X^2=1,\quad
-\kappa_{3,\bar\mu}(X)=a_*K-2a_*^3.
\]
Equivalently,
\[
\boxed{\quad
K=\frac{-\kappa_{3,\bar\mu}(X)}{a_*}+2a_*^2.
\quad}
\tag{PSR27}
\]
The price of extracting the fourth-amplitude signal is the diverging factor \(1/a_*=W/\sqrt V\). No positive lower bound on the numerator at that relative scale has been proved.

The average of the individual pin curvatures is not the curvature of their mixture:
\[
-\kappa_{3,\bar\mu}(X)-\sum_uq_u\,b_u/V^{3/2}
=2\left[\sum_uq_ua_u^3-a_*^3\right]\ge0,
\tag{PSR28}
\]
because \(\sum q_ua_u=a_*\). This is the exact mean-heterogeneity term. It cannot be discarded in a change of root law.

For completeness, forgetting the root is a substantive operation. The joint law of \((u,\sigma)\) has density \(1+\sigma_u\) relative to \(q\otimes\mu_0\), and its relative entropy is exactly \(\log2\). The entropy chain rule gives
\[
I_{\rm joint}(u;\sigma)
=\log2-\operatorname{Ent}(\bar\mu\Vert\mu_0).
\]
Thus the small total variation statement PSR26 is for the root-forgotten mixture. It is not a whole-record comparison for an experiment retaining the marked root and all spins, and it does not license changing the native marked current law.

## 8. An exact failure example for a stronger false conclusion

The conclusion “all source-root pin perturbations vanish, therefore the amplified mean in PSR23 vanishes” is false even among genuine finite ferromagnets.

Take a center spin \(\tau\) and \(n\) leaf spins, all center-leaf transmissions equal to \(t_n=n^{-1/4}\), \(n\ge2\). Use the complete source \(M=\sum_{i=1}^n\sigma_i\) on the leaves, with zero source at the center. Conditional on \(\tau\), the leaves are independent and have means \(t_n\tau\). Direct moment expansion gives, with \(t=t_n\),
\[
\begin{aligned}
F_i&=1+(n-1)t^2=:F,\qquad V=nF,\\
D_0&=2n+8n(n-1)t^2
+2n(n-1)(n^2+n-3)t^4.
\end{aligned}
\tag{PSR29}
\]
For example the fourth raw moment has the three terms
\[
3n^2-2n+2n(n-1)(3n-4)t^2
+n(n-1)(n-2)(n-3)t^4;
\]
subtracting it from \(3V^2\) gives PSR29, including repeated-label patterns.

Now \(V\sim n^{3/2}\), \(D_0/V^2\to2\), and
\[
\max_{i\ {\rm source}}F_i/\sqrt V=\sqrt{F/n}\sim n^{-1/4}\to0.
\]
Each individual physical source-root pin therefore has a vanishing entire-transform perturbation by PSR14. All source roots have the same \(F_i,b_i\), and \(\pi=q\) is uniform, so PSR23 gives
\[
\frac{b_i}{VF_i}
=K-\frac{2F}{n}\longrightarrow2.
\tag{PSR30}
\]
The amplified pin response remains positive although every unamplified normalized pin curvature tends to zero.

This is also visible directly in the source law: conditional fluctuations about \(nt_n\tau\) have variance \(n(1-t_n^2)=o(V)\), while \(nt_n/\sqrt V\to1\). Hence \(M/\sqrt V\) tends to a fair Rademacher variable. Its exact conditional transform, the average of
\((\cosh(z/\sqrt V)\pm t_n\sinh(z/\sqrt V))^n\), converges to \(\cosh z\) on complex compact sets.

The center degree grows with \(n\), and the couplings vary with \(n\). This is not the original critical cubic source, a lower-amplitude construction for it, or a contradiction of PC's original-lattice allocation theorem. It is an explicit check of the logical boundary of the new pin-perturbation result. No numerical program or asymptotic simulation is involved.

## 9. Interface with the already established separated four-point budget

For a finite original source, define the actual pin tensor
\[
T_{u;abc}
=-\kappa_3(\sigma_a,\sigma_b,\sigma_c\mid\sigma_u=+).
\]
The genuine positive pin has nonnegative induced fields, so \(T_{u;abc}\ge0\), including repeated labels; if a mark is the pinned site, its cumulant is zero. Its exact zero-field expansion is
\[
T_{u;abc}=-U_4(u,a,b,c)-2G_{ua}G_{ub}G_{uc}.
\tag{PSR31}
\]
Thus the full-source tensor sum equals PSR23. For any subset of four-mark configurations, the difference between the \(-U_4\) sum and the \(T\) sum is nonnegative and at most the total source-star sum \(2\sum_uw_uF_u^3\).

The all-six-pairs near-diagonal bound is **already proved**, not new here: [real-response.md](real-response.md), complete Section 5, equations (21)--(24), explicitly attributes it to unit 3.3.1. That source uses \(\delta=D/(2V^2)\) and \(p_x=w_xF_x/V\); its six-pair loss is at most \(6\sum_{\|x-y\|_\infty\le r}p_xp_y\). For the smooth original probe, \(\max p_x\le C_f/N^3\).

Let \(\mathcal T_N^{\rm sep}(r)\) be the sum of the tensor in PSR31 over four physical marks with all mutual infinity-norm distances greater than \(r\), weighted by the four original \(w_N\)'s and divided by \(V_N^2\). Combining that established separation estimate with PSR31 gives only the following interface:
\[
0\le K_N-\mathcal T_N^{\rm sep}(r)
\le C_f\left(\frac{r+1}{N}\right)^3+\frac{2\Phi_N^2}{V_N}.
\tag{PSR32}
\]
The factor two between \(K\) and the older \(\delta\) is retained. In particular the difference tends to zero for \(r_N=o(N)\). This expresses the existing separated amplitude in terms of the actual complete-source pin tensor; it is not a new separation theorem or an independent positive lower input. No stronger local tensor estimate within a single branch is proposed as a replacement for the already excluded PC mechanism.

## 10. Source reading, failure record and remaining input

The new finite comparisons are the composition of PSR3--PSR17 and their original-scale consequences PSR19--PSR22, together with the explicit actual-mixture accounting and failure example. Ordinary GKS/GHS, source pairing and its Gaussian moment bounds, the reviewed finite FT fourth-order theorem, and the existing scalar FK coloring are retained inputs, not claimed as new correlation inequalities. The source-weighted root identity PSR23 and the source-star scale are already present in the read PG/PC interfaces. PSR32 is a composition with the old separation theorem.

The two newly suggested peer manuscripts were fetched by exact blob, cached outside all peer directories, and read completely:

| Object at the assigned checkpoint | Bytes / LF | SHA256 | Git blob |
|---|---:|---|---|
| [3.3.4 cubic-damage-source-tail-batch37.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/cubic-damage-source-tail-batch37.md) | 21,359 / 236 | dddd315194902a5f5be743408f4d0f1fe0d2b22f08e438f9a875540c82f3a9b7 | e9144dc3eb8948a5e6c375717dde21509d639111 |
| [3.3.5 gram-deletion-covariance-fee.md](https://github.com/TheorySwampland/ising-model/blob/3f4424e14234e47fa5fc8c49252d5959a7e515cd/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/gram-deletion-covariance-fee.md) | 9,801 / 153 | e11771d63b5d502a4e991028a33268e1ad06250091d52770a6f098c48e4891fb | bc23af8ab7624d2dcd305065830ca404554a6f73 |

The first source preserves its proper four-mark Q law and original deletion/query record. Its finite cubic routing controls small-source occupation only at a cubic logarithmic threshold and does not pay inverse-source moments. Its critical rooted-current and RM inputs are credited ancestor premises, not newly verified in this reading. The second source retains the original initial Gram law, its inverse Gram normalization, the four-field derivative's full matrix contractions and the CJN \(k=2\) premise. Its bounds on the initial deletion-covariance Hilbert--Schmidt fee do not bound a positive-time posterior kernel. Neither source gives a whole-source positive-pin amplitude used here; neither source's unread completion ancestors or candidate review status is upgraded. No statement from either is a premise of PSR1--PSR32.

For this batch I reread AGENTS.md and the complete ENTRY.md, input/problem.md and input/README.md, plus the complete PC main and handoff. AGENTS2.md was not read. The exact adopted BS7--BS10 finite coloring proof, BS21--BS23c complex and martingale arguments, and FT Sections 1--2 through its scalar source-order interface were reread. The root identified the existing separation attribution; I then read the complete real-response Section 5 and removed any claim of a new near-pair budget. A guessed pair of old filenames was absent and was not cited as an input. The local snapshot is not a Git working tree; the failed read-only Git metadata query did not modify it.

The first attempted extension was to use the stronger full-source pin response to defeat the fixed one-port exclusion. Its exact average immediately returned the known unknown-amplitude identity PSR23, so it was not retained as an independent positive input. The new evidence instead supplies a topology-independent comparison for small total pin response and an explicit cost for any field-induced fourth change. The star example prevents overextending that comparison into a false universal vanishing claim for the amplified root response.

The unresolved candidate is now precise: at the actual original critical smooth source, a positive lower bound for the root curvature at its first-order scale, or a useful configuration with \(\sum_i\lambda_iF_N(i)\) of order \(\sqrt{V_N}\) and a separately controlled non-Gaussian response. Neither the necessary count in PSR22 nor a finite pin's strict positivity provides that input. Paying the linear source-response cost is necessary, not sufficient.

All new mathematics here is analytic. No mathematical program, finite-graph enumeration, numerical or symbolic probe, or old checker was run in this batch. Python through uv was used only to verify cached file identities. Only this new work file and its new handoff are assigned author writes in the unit; old drafts and all peer files are preserved. The source caches are outside the peer directories.

The fixed pure-power exponent and normalization, full real-mesh field law, all real Schwartz mixed moments, an independent original positive non-Gaussian amplitude, OS completion and clustering, separated smooth kernels with exact two-point normalization, and full Möbius covariance all remain unproved.
