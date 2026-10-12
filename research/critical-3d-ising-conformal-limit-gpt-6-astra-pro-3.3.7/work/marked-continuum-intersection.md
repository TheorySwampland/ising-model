# A continuous intersection measure for independent marked source limits

**Ising 3.3.7 / batch 024 / 2026-10-12 UTC. Author candidate v1.** Mathematical contributors: **root / Lacia and audit_response**. Author: **audit_response**. A complete new noncontributor review is still required. The original problem remains **OPEN**.

## 1. Fixed hypotheses and the actual two source laws

This note constructs a positive finite intersection measure for two **explicitly independent** continuum source-measure draws. It combines the already established q intensity in [MSIL022 v2](marked-source-limit-intensity.md) with the actual t marking in [MIO022](marked-independent-overlap.md), and proves the continuous intersection passage itself. The result concerns those independent continuum draws. It does not identify the limit of MIO's lattice collision variable or transfer the actual physical q/t exclusion through weak convergence.

The only additional original-model hypothesis is H2, in the exact [PK4](positive-kernel.md) normalization. For the original nearest-neighbor, unit-coupling, zero-field critical free state \(\mu\) on \(\mathbb Z^3\), fix one \(c>0\), one \(1/2<\Delta<3/4\), and assume
\[
 \Phi_a(g)=ca^{3-\Delta}\sum_xg(ax)\sigma_x,\qquad
 \mu[\Phi_a(g)\Phi_a(h)]\longrightarrow
 Q(g,h)=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
 \tag{MCI1}
\]
for every real \(g,h\in C_c^\infty(\mathbb R^3)\), along all positive real \(a\downarrow0\). H2 remains unproved in the original model. No Gaussian branch, separate pointwise lattice envelope, source-uniform mixing rate or collision limit is assumed.

Write \(H=\{x_1>0\}\), \(P=\{x_1=0\}\), and \(\theta(x_1,x_2,x_3)=(-x_1,x_2,x_3)\). Fix one nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\), extended by zero outside the upper half. Set
\[
 K=\operatorname{supp}f,\quad d_0=\operatorname{dist}(K,\{u_1=0\})>0,
 \quad D_K=\operatorname{diam}K>0,\quad
 w_{a,x}=ca^{3-\Delta}f(ax),\quad S_a=\{x\in H:f(ax)>0\}.
 \tag{MCI2}
\]
For all sufficiently small real meshes, \(S_a\) is finite and nonempty. A fixed positive source ball and lattice rounding prove this without a subsequence restriction. On upper sites define
\[
 q_x=(\sigma_x-\sigma_{\theta x})/2,\qquad
 r_x=(\sigma_x+\sigma_{\theta x})/2,\qquad
 Q_a(g)=\tfrac12[\Phi_a(g)-\Phi_a(\theta g)],\quad
 R_a(g)=\tfrac12[\Phi_a(g)+\Phi_a(\theta g)].
 \tag{MCI3}
\]
Here the last two expressions are used for compact upper tests; they equal the corresponding q/r source sums. The actual physical folded law \(\mathbb B\) is the one identified in FSC017 and FCS019, retained in MIO2. Conditional on its actual membership set, it has the canonical free q and t FK laws, with fair component colors reconstructing the one original spin configuration. The t graph includes the plane once: its upper-upper and upper-plane exponent couplings are \(2\beta_c\), its plane-plane couplings \(\beta_c\). All active FK components are finite \(\mathbb B\)-almost surely. These are prior results on the actual membership law, not statements about every deterministic hidden domain.

Use a minus sign for q and a plus sign for t. If \(E_C^\pm\) is the event that the finite set \(C\) is an entire active component of that sector, let
\[
 z_{a,-}=\mu Q_a(f)^2,\quad z_{a,+}=\mu R_a(f)^2,\quad
 W_{a,C}=\sum_{x\in C}w_{a,x},\qquad
 \pi_a^\pm(C)=\frac{W_{a,C}^2\mathbb B(E_C^\pm)}{z_{a,\pm}},\qquad
 \nu_{a,C}^\pm=\sum_{x\in C\cap S_a}\frac{w_{a,x}}{W_{a,C}}\delta_{ax}.
 \tag{MCI4}
\]
The two normalizers are positive, the laws \(\pi_a^\pm\) have mass one, and zero-weight components have zero probability and are never divided by their weight. A t component can meet the plane, but its source measure is supported on the same compact upper \(K\). These exact laws, including their fixed-source infinite-volume identification, are MIO5–10 and its complete unnumbered passage in §3; the q case was previously FCS17 and MSC7.

The exact ordinary second moment measures, including repeated marks and their activity, are
\[
 M_{a,\pm}:=E_{\pi_a^\pm}[\nu_a^\pm\otimes\nu_a^\pm]
 =\frac1{z_{a,\pm}}\sum_{x,y\in S_a}w_{a,x}w_{a,y}
       K_\pm(x,y)\delta_{(ax,ay)},\qquad
 K_\pm(x,y)=\tfrac12[G(x,y)\pm G(x,\theta y)].
 \tag{MCI5}
\]
Here \(G(x,y)=\mu(\sigma_x\sigma_y)\). The cancellation is exact: the two mark denominators cancel \(W_{a,C}^2\), and after fixing an active connected pair there is exactly one complete finite component containing it. At \(x=y\), the probabilities are \([1\pm G(x,\theta x)]/2\); no factorial-moment convention discards that mark. No factorization of the two physical sectors after averaging the membership set is used.

## 2. Both continuum intensities under H2 alone

For compact upper tests put \(Q_\pm(g,h)=\tfrac12[Q(g,h)\pm Q(g,\theta h)]\). Expanding MCI3's four terms and using the original reflection symmetry yields
\[
 z_{a,\pm}\longrightarrow z_\pm:=Q_\pm(f,f)>0,\qquad
 k_\pm(u,v)=\frac{f(u)f(v)}{2z_\pm}
       \bigl[|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}\bigr].
 \tag{MCI6}
\]
The densities are extended by zero outside \(K^2\), and their values on the Lebesgue-null diagonal can be chosen arbitrarily. Their integrals equal one. The reflected distance on \(K^2\) is at least \(2d_0\); the direct singularity is locally integrable. For two upper points, \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\), so the minus kernel is positive off the diagonal wherever both source values are positive. This proves \(z_->0\); positivity of \(z_+\) is immediate. The prescribed \(c\) is already included in H2; there is no further \(c^2\) in these limiting densities.

MSIL14–16 establish the minus case below. We give the full plus passage rather than transferring a lattice collision statement. If \(\alpha,\beta\) are smooth near \(K\), MCI5 and H2 give
\[
 M_{a,+}(\alpha\otimes\beta)
 =\frac{\mu[R_a(f\alpha)R_a(f\beta)]}{z_{a,+}}
 \longrightarrow\frac{Q_+(f\alpha,f\beta)}{z_+}
 =\iint\alpha(u)\beta(v)k_+(u,v)\,du\,dv.
 \tag{MCI7}
\]
Signed \(\alpha,\beta\) are tests of the same nonnegative-source probability law. They do not change its marking source.

For completeness, this convergence determines all continuous pair tests. Given \(F\in C(K^2)\) and an error tolerance, take a sufficiently fine finite cover of \(K\) by small balls with centers \(u_i\). Smooth nonnegative bumps subordinate to this cover can be chosen with positive sum on a neighborhood of \(K\). Divide by that sum there to obtain \(\chi_i\ge0\), \(\sum_i\chi_i=1\). Each \(f\chi_i\) is a legitimate compact smooth upper test. Uniform continuity gives a uniformly accurate approximation
\[
 F(u,v)\simeq\sum_{i,j}F(u_i,u_j)\chi_i(u)\chi_j(v).
\]
MCI7 applies to the finite sum. The approximation errors in both integrals are bounded by its sup-norm error because both \(M_{a,+}\) and \(k_+(u,v)du\,dv\) have mass one. First pass the real-mesh limit for this fixed finite sum, then decrease the approximation error. Thus
\[
 M_{a,\pm}\Longrightarrow k_\pm(u,v)\,du\,dv
       \quad\hbox{along all real meshes},\qquad
 E[\nu^\pm\otimes\nu^\pm](du,dv)=k_\pm(u,v)\,du\,dv
 \tag{MCI8}
\]
for every respective subsequential weak law \(\nu^\pm\) of the random probabilities \(\nu_a^\pm\). To justify the second assertion, \({\cal P}(K)\) is compact, and \(\eta\mapsto\iint F\,d\eta\,d\eta\) is bounded continuous for \(F\in C(K^2)\), by the same finite-product approximation. Weak convergence of a chosen law subsequence and the first assertion identify its expected pair measure on all continuous tests, hence as a finite Borel measure. Taking a marginal identifies
\[
 E\nu^\pm(du)=m_\pm(u)\,du,\qquad
 m_\pm(u)=\frac{f(u)}{2z_\pm}\int_Kf(v)
       \bigl[|u-v|^{-2\Delta}\pm|u-\theta v|^{-2\Delta}\bigr]dv.
 \tag{MCI9}
\]
This proof does not need \(E_\Delta\) or pass an unbounded kernel through mesh weak convergence. It identifies the first two intensities, not a unique full random-measure law.

The strict exponent window now has a new role. If \(p=2\Delta\), the reflected kernel is no larger than the direct one on \(K^2\). Consequently
\[
 0\le k_-(u,v)\le\frac{\|f\|_\infty^2}{2z_-}|u-v|^{-p},\quad
 0\le k_+(u,v)\le\frac{\|f\|_\infty^2}{z_+}|u-v|^{-p},\qquad
 k_-,k_+\in L^2(\mathbb R^6)\quad(4\Delta<3).
 \tag{MCI10}
\]
For example, integrating either squared upper bound uses
\(\int_Kdu\int_{|v-u|\le D_K}|u-v|^{-4\Delta}dv
=|K|4\pi D_K^{3-4\Delta}/(3-4\Delta)\).
The same row integral with exponent \(2\Delta\) shows that \(m_\pm\) are bounded. Both densities are strictly positive where \(f>0\). All these deterministic intensities are the same for every admissible choice of subsequential laws.

## 3. A compact-support second-moment construction

We prove the analytic lemma in exactly the compact-support scope needed here. Let \(\nu,\eta\) be **independent** random probability measures on one fixed compact \(K\subset\mathbb R^3\). Suppose their ordinary pair intensities have nonnegative densities
\[
 E[\nu\otimes\nu](du,dv)=k_\nu(u,v)du\,dv,\qquad
 E[\eta\otimes\eta](du,dv)=k_\eta(u,v)du\,dv,
 \qquad k_\nu,k_\eta\in L^2(\mathbb R^6).
 \tag{MCI11}
\]
They are extended by zero outside \(K^2\). Their first intensities are their marginals, with densities \(m_\nu,m_\eta\). These belong to \(L^2(\mathbb R^3)\): integrate the pair density over a bounded cube containing \(K\), and apply Cauchy–Schwarz in that variable. Thus, for that cube \(B\), \(\|m_\nu\|_2^2\le |B|\|k_\nu\|_2^2\), and similarly for \(\eta\).

An admissible mollifier means a nonnegative even \(\phi\in C_c^\infty(\mathbb R^3)\) of integral one. Write \(\phi_\epsilon(u)=\epsilon^{-3}\phi(u/\epsilon)\), with \(\operatorname{supp}\phi\subset\overline B(0,R_\phi)\). Define positive finite random measures
\[
 \tau_\epsilon^\phi(du)=(\phi_\epsilon*\eta)(u)\nu(du),\qquad
 \tau_\epsilon^\phi(h)=\iint h(u)\phi_\epsilon(u-v)\nu(du)\eta(dv),
 \quad h\in C(K).
 \tag{MCI12}
\]
They are supported on \(K\), with mass at most \(\|\phi_\epsilon\|_\infty\). For each fixed \(\epsilon\), the map from \((\nu,\eta)\in{\cal P}(K)^2\) to this measure is measurable, indeed weakly continuous: for a continuous test, the displayed integrand is continuous on \(K^2\), and finite-product approximation proves continuity of its integral. No absolute continuity of an individual realization of \(\nu\) or \(\eta\) is presumed.

For two admissible mollifiers \(\phi,\psi\), positive \(\epsilon,\delta\), and bounded real continuous \(h,g\), independence gives the exact cross second moment
\[
 E[\tau_\epsilon^\phi(h)\tau_\delta^\psi(g)]
 =\iint h(u)g(v)k_\nu(u,v)
       [ (\phi_\epsilon\otimes\psi_\delta)*k_\eta ](u,v)du\,dv.
 \tag{MCI13}
\]
The bracket is six-dimensional convolution, separately in its two coordinates. To see this without any distribution-product rule, expand the two integrals in MCI12, average the independent product \((\nu\otimes\nu)\otimes(\eta\otimes\eta)\), and then use MCI11. For nonnegative tests Tonelli applies directly; the signed case follows by decomposition, or from the finite bounds of the two mollifiers. The displayed integral is also an ordinary \(L^2\)-\(L^2\) pairing. No conjugation convention is implicit.

Translation continuity in \(L^2(\mathbb R^6)\) and the probability-kernel property imply, jointly as \(\epsilon,\delta\downarrow0\),
\[
 \| (\phi_\epsilon\otimes\psi_\delta)*k_\eta-k_\eta\|_2\longrightarrow0,
 \qquad
 \| (\phi_\epsilon\otimes\psi_\delta)*k_\eta\|_2\le\|k_\eta\|_2.
 \tag{MCI14}
\]
Indeed the difference norm is at most the average of
\(\|k_\eta(\cdot-(s,t))-k_\eta\|_2\), with \(|s|\le R_\phi\epsilon\), \(|t|\le R_\psi\delta\). The supremum of those norms tends to zero. Translation continuity itself follows first for continuous compactly supported functions by uniform continuity and a common bounded support, then for every \(L^2\) function by their density and translation invariance of the norm. There is no prescribed relation between the two shrinking parameters.

For one fixed mollifier and every real \(h\in C(K)\), all three terms in the second-moment expansion of \(E|\tau_\epsilon^\phi(h)-\tau_\delta^\phi(h)|^2\) have the same limit from MCI13–14. Therefore the variables are Cauchy in \(L^2\); write their limit as \(\Xi(h)\). In particular,
\[
 \sup_{\epsilon>0}E[\tau_\epsilon^\phi(1)^2]
 \le\|k_\nu\|_2\|k_\eta\|_2<\infty,\qquad
 E|\tau_\epsilon^\phi(h)|^2
 \le\|h\|_\infty^2\|k_\nu\|_2\|k_\eta\|_2.
 \tag{MCI15}
\]
The following construction pays the fact that all these variables are evaluations of **one positive random measure**, on a common measurable event.

Choose a countable dense sequence \((h_j)\) in the unit ball of real \(C(K)\), including \(h_1=1\). Select a deterministic decreasing sequence \(\epsilon_n\downarrow0\) such that
\[
 E|\tau_{\epsilon_n}^\phi(h_j)-\Xi(h_j)|^2\le2^{-n}
       \quad(1\le j\le n).
 \tag{MCI16}
\]
The Cauchy property permits each finite collection of requirements and the next smaller mesh. For each fixed \(j\), the sum of these expected squared errors over \(n\ge j\) is finite. Tonelli makes their sum finite almost surely, so the errors tend to zero. Intersecting over countably many \(j\) gives a single event of probability one. On it all these tests converge and the nonnegative masses converge to the finite variable \(\Xi(1)\). In particular the masses are bounded samplewise.

On compact \(K\), every sequence of positive measures with bounded total mass is weakly relatively compact. One proof views integration as positive bounded functionals on \(C(K)\): a diagonal subsequence on a countable dense set gives a bounded positive limit functional, and the Riesz representation theorem gives its unique finite measure. Its norm is the limiting mass. In the present situation, every convergent subsequence must have the same values on all \(h_j\), hence the same finite measure; density and bounded mass give equality on all \(C(K)\). Thus the entire \(\epsilon_n\) sequence converges weakly to a positive finite measure \(\tau\).

This also gives an explicit measurable version. The event that the masses are bounded and every displayed \(h_j\) integral converges is a Borel event of \((\nu,\eta)\), by its countable description. It has probability one by MCI16. Define \(\tau\) there by the weak limit and define it to be the zero measure on the complement. Positive finite measures on compact \(K\), with the weak topology, form a metrizable separable space; their Borel structure is generated by the countable evaluations just used. A pointwise limit into that space is measurable. Equivalently, the integrals of all dense tests are the measurable coordinate limits, which determine the same measure. This proves that \(\tau\) is a positive finite **random** measure, not just a collection of unrelated \(L^2\) variables.

For an arbitrary fixed \(h\in C(K)\), its full \(\epsilon\)-family already has the \(L^2\) limit \(\Xi(h)\). Along \(\epsilon_n\), weak convergence gives \(\tau_{\epsilon_n}^\phi(h)\to\tau(h)\) almost surely on the same event. Uniqueness of a limit in probability identifies \(\Xi(h)=\tau(h)\) almost surely. In particular,
\[
 \tau_\epsilon^\phi(h)\longrightarrow\tau(h)\quad\hbox{in }L^2
   \text{ for every fixed }h\in C(K),\qquad
 \tau_{\epsilon_n}^\phi\Longrightarrow\tau\quad\hbox{almost surely}.
 \tag{MCI17}
\]
The almost-sure weak convergence is on one common event and therefore covers all continuous tests on that event. The deterministic sequence may depend on the chosen pair law and mollifier; it is not claimed uniform over all limiting laws.

The entire positive \(\epsilon\)-family converges weakly in probability. For clarity, one compatible weak metric is
\[
 d(\lambda,\lambda')=\sum_{j\ge1}2^{-j}
       \min\{1,|\lambda(h_j)-\lambda'(h_j)|\}.
 \tag{MCI18}
\]
Convergence in this metric implies convergence of the masses through \(h_1\), hence bounded masses, and density gives convergence of every continuous test; the converse is immediate. For any tolerance, choose a finite head of the sum with sufficiently small remaining tail. MCI17 makes every head coordinate converge in probability, so their finite sum does too. This proves \(d(\tau_\epsilon^\phi,\tau)\to0\) in probability, without asserting almost-sure convergence of the full uncountable family.

## 4. Kernel independence, moments and actual support

The limit is independent of the chosen mollifier at its precise probabilistic scope. For any other **fixed** admissible \(\psi\), MCI13–14 imply
\[
 E|\tau_\epsilon^\phi(h)-\tau_\delta^\psi(h)|^2\longrightarrow0
       \quad(\epsilon,\delta\downarrow0).
 \tag{MCI19}
\]
Comparing with MCI17 proves \(\tau_\delta^\psi(h)\to\tau(h)\) in \(L^2\) for every continuous test, and the same finite-head metric argument gives weak convergence in probability to this \(\tau\). If a second construction is made for \(\psi\), its limit agrees almost surely with \(\tau\) on all dense tests and hence as a measure. Countably many specified mollifiers can share a full-probability event; no uncountable common almost-sure event is asserted. The same uniqueness shows that another deterministic extraction realizing the construction cannot change its limit.

Evenness makes the construction symmetric in its two inputs. Let \(\widetilde\tau_\epsilon^\phi(du)=(\phi_\epsilon*\nu)(u)\eta(du)\). Exchanging integration variables gives
\[
 |\tau_\epsilon^\phi(h)-\widetilde\tau_\epsilon^\phi(h)|
 \le \omega_h(R_\phi\epsilon)\tau_\epsilon^\phi(1),
 \tag{MCI20}
\]
where \(\omega_h(r)=\sup\{|h(u)-h(v)|:u,v\in K,|u-v|\le r\}\). The masses of these two approximations agree exactly. Uniform continuity and MCI15 make the difference tend to zero in \(L^2\). The swapped construction thus has the same limit. Symmetry here concerns the two explicitly independent inputs; it does not create independence in an actual physical coupled law.

The first moment of MCI12 equals \(\int h(u)m_\nu(u)(\phi_\epsilon*m_\eta)(u)du\). The marginal \(L^2\) bounds and translation continuity make this converge to \(\int h m_\nu m_\eta\). For the second moment, MCI13–14 and the \(L^2\) convergence of each test give the corresponding product-density integral. In particular the expected mass square is finite. Equality for product continuous tests, followed by uniform approximation of an arbitrary continuous pair test, identifies the Borel moment measures:
\[
 \boxed{\quad
 E\tau(du)=m_\nu(u)m_\eta(u)du,\qquad
 E[\tau\otimes\tau](du,dv)=k_\nu(u,v)k_\eta(u,v)du\,dv.
 \quad}
 \tag{MCI21}
\]
The product density belongs to \(L^1\) by Cauchy–Schwarz. The expected pair measure is finite because its mass is \(E\tau(1)^2\). This justifies the uniform approximation step on both sides. Equality is therefore an equality of Borel measures, not only a formal equality of test pairings. It can subsequently be integrated against nonnegative singular kernels by monotone convergence.

There is also a pathwise support statement. For each realization and each \(\epsilon\),
\[
 \operatorname{supp}\tau_\epsilon^\phi
 \subset\operatorname{supp}\nu\cap
       \{u\in K:\operatorname{dist}(u,\operatorname{supp}\eta)
                         \le R_\phi\epsilon\}.
 \tag{MCI22}
\]
Absolute continuity relative to \(\nu\) supplies the first inclusion; the compact support of the mollifier supplies the second. On the common almost-sure weak-convergence event, fix any positive rational \(r\). All sufficiently late measures are carried by the closed set
\(\operatorname{supp}\nu\cap\{u\in K:\operatorname{dist}(u,\operatorname{supp}\eta)\le r\}\).
A weak limit of finite measures carried by a fixed closed set is carried there; this follows, for example, by testing continuous functions of the distance to that set. Intersecting these conclusions over rational \(r\downarrow0\) gives
\[
 \boxed{\quad\operatorname{supp}\tau
       \subset\operatorname{supp}\nu\cap\operatorname{supp}\eta
       \quad\hbox{almost surely}.\quad}
 \tag{MCI23}
\]
If a closed set above is empty, the late measures are zero and so is the limit. The inclusion is valid in that case as well. These supports are the actual supports of the continuum probability measures on the chosen product probability space.

## 5. Applying the construction to any two independent Ising limits

Choose any subsequential law \(\lambda^-\) of \(\nu_a^-\) and any subsequential law \(\lambda^+\) of \(\nu_a^+\), possibly obtained from different real mesh sequences. Work explicitly on
\[
 ({\cal P}(K)\times{\cal P}(K),\lambda^-\otimes\lambda^+),
 \qquad \nu^-(\xi,\zeta)=\xi,\quad\nu^+(\xi,\zeta)=\zeta.
 \tag{MCI24}
\]
This defines independent draws. MCI8 and MCI10 verify all hypotheses of the lemma, with \(\nu=\nu^-\), \(\eta=\nu^+\). Let \(\tau\) be its positive finite random intersection measure, and let \(L=\tau(K)\). Its first and second intensities are
\[
 E\tau(du)=m_-(u)m_+(u)du,\qquad
 E[\tau\otimes\tau](du,dv)=b(u,v)du\,dv,
 \tag{MCI25}
\]
\[
 \boxed{\quad
 b(u,v)=k_-(u,v)k_+(u,v)
 =\frac{f(u)^2f(v)^2}{4z_-z_+}
       \bigl[|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}\bigr].
 \quad}
 \tag{MCI26}
\]
The expression is a nonnegative density off the diagonal, not a subtraction of divergent integrals. It is integrable since \(4\Delta<3\).

Write
\[
 \ell=EL=\int_Km_-(u)m_+(u)du>0,
 \qquad b_0=EL^2=\iint_{K^2}b(u,v)du\,dv<\infty.
 \tag{MCI27}
\]
These numbers depend only on the fixed \(f,\Delta\), not on which two subsequential laws were chosen. Bounded marginals give finiteness of \(\ell\). In fact MCI6 implies \(m_+\ge(z_-/z_+)m_-\). Since \(m_-\) has mass one and is supported on \(K\), which has finite positive Lebesgue volume,
\[
 \ell\ge\frac{z_-}{z_+}\int_Km_-(u)^2du
       \ge\frac{z_-}{z_+|K|}>0.
\]
Thus \(b_0\ge\ell^2>0\), also directly a consequence of Cauchy–Schwarz for the constructed mass. If \(A=\{L\ge\ell/2\}\), nonnegativity and Cauchy–Schwarz give
\(\ell\le\ell/2+\sqrt{b_0\,\mathbb P(A)}\). Therefore
\[
 \boxed{\qquad
 \mathbb P\{L\ge\ell/2\}\ge\frac{\ell^2}{4b_0}>0.
 \qquad}
 \tag{MCI28}
\]
This is an exact positive-probability assertion for the independent continuum experiment. Its constants are the same for every choice in MCI24. In particular, by MCI23 it proves a positive-probability intersection of the two actual continuum supports in that experiment.

## 6. The exact expected-energy threshold and intersection dimension

For a finite positive measure \(\gamma\) and \(s>0\), define the extended nonnegative Riesz energy
\[
 I_s(\gamma)=\iint|u-v|^{-s}\gamma(du)\gamma(dv),\qquad
 |u-u|^{-s}=+\infty,\qquad s_*=3-4\Delta\in(0,1).
 \tag{MCI29}
\]
The zero measure has zero energy. The Borel pair-measure equality MCI25 permits the full extended identity
\[
 \boxed{\quad
 EI_s(\tau)=\frac1{4z_-z_+}\iint_{K^2}
 f(u)^2f(v)^2|u-v|^{-s}
       [|u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}]du\,dv.
 \quad}
 \tag{MCI30}
\]
All sides may equal infinity. First test the pair identity against the bounded continuous kernel \(\min\{N,|u-v|^{-s}\}\), with diagonal value \(N\). Increase integer \(N\) and apply monotone convergence inside each random measure and then in expectation. The energy is also measurable, as this increasing limit of measurable pair-measure integrals. This proves MCI30 without assuming finite energy and without any finite-mesh collision passage.

If \(0<s<s_*\), discard the reflected subtraction and bound the source by its supremum. Radial integration gives the complete finite bound
\[
 EI_s(\tau)\le
 \frac{\|f\|_\infty^4|K|}{4z_-z_+}
       \frac{4\pi D_K^{3-s-4\Delta}}{3-s-4\Delta}<\infty.
 \tag{MCI31}
\]
It is strictly positive because \(I_s(\tau)\ge D_K^{-s}L^2\) in the extended sense, and \(EL^2=b_0>0\).

For the endpoint and above it, choose \(u_0,R_0,\beta_0>0\) such that \(f\ge\beta_0\) on \(B(u_0,R_0)\) in the upper half. Take
\(0<\epsilon_0\le\min\{R_0/2,2d_0\,2^{-1/(4\Delta)}\}\).
For \(u\in B(u_0,R_0/2)\) and \(0<|u-v|<\epsilon_0\), both source values are at least \(\beta_0\) and
\[
 |u-v|^{-4\Delta}-|u-\theta v|^{-4\Delta}
       \ge\tfrac12|u-v|^{-4\Delta}.
\]
For every \(0<\delta<\epsilon_0\), the nonnegative integral in MCI30 consequently obeys
\[
 EI_s(\tau)\ge
 \frac{\beta_0^4}{8z_-z_+}|B(u_0,R_0/2)|\,4\pi
       \int_\delta^{\epsilon_0}r^{2-s-4\Delta}dr.
 \tag{MCI32}
\]
At \(s=s_*\), the last integral is \(\log(\epsilon_0/\delta)\); above it, it is
\((\delta^{s_*-s}-\epsilon_0^{s_*-s})/(s-s_*)\). Each diverges as \(\delta\downarrow0\). The pointwise positive lower bound was taken before integration, so even for large \(s\) there is no undefined difference of infinite integrals. We have proved the exact expectation threshold
\[
 \boxed{\qquad
 0<EI_s(\tau)<\infty\quad(0<s<s_*),\qquad
 EI_s(\tau)=+\infty\quad(s\ge s_*).
 \qquad}
 \tag{MCI33}
\]
Infinite expectation in the latter assertion does not imply infinite energy almost surely, on the positive-mass event or elsewhere. It gives no upper bound on support dimension.

For every rational \(s\in(0,s_*)\), finite expectation gives \(I_s(\tau)<\infty\) almost surely. Intersect these countably many events with the support and construction event. This is one measurable full-probability event for the chosen product law. On it, if \(L>0\), define only then
\[
 \widehat\tau=\tau/L\in{\cal P}(K),\qquad
 I_s(\widehat\tau)=I_s(\tau)/L^2<\infty
       \quad\text{for every rational }0<s<s_*.
 \tag{MCI34}
\]
The normalization is pointwise by a finite positive mass. No expectation of \(L^{-1}\) or \(L^{-2}\) is used or asserted, and no probability normalization is made when \(L=0\). For every real \(0<s<s_*\), compare to a larger rational exponent using \(r^{-s}\le1+r^{-t}\); the corresponding energy is finite on the same event.

The deterministic energy-to-dimension implication in **MSC §6, MSC26–28** applies to \(\widehat\tau\). Its complete proof uses a positive-mass sublevel set of the finite potential, restricts the measure to it, and bounds its mass on every set of diameter \(r\) by a constant times \(r^s\). Taking infima over covers gives positive Hausdorff \(s\)-measure and hence dimension at least \(s\). Only that already proved deterministic implication is imported, not MSC's lattice capacity estimate. Applying it on the common rational-exponent event and then increasing \(s\) yields
\[
 \boxed{\quad
 L>0\ \Longrightarrow\quad
 \dim_{\rm H}(\operatorname{supp}\nu^-\cap\operatorname{supp}\nu^+)
 \ge\dim_{\rm H}\operatorname{supp}\tau\ge3-4\Delta
 \quad\text{on that full-probability event}.
 \quad}
 \tag{MCI35}
\]
In particular there is a **measurable event** of probability at least \(\ell^2/(4b_0)\), namely \(\{L\ge\ell/2\}\) intersected with this full-probability event, on which MCI35 holds. This formulation does not need an additional measurability theorem for a dimension-valued map on random compact sets. It also gives non-atomic \(\widehat\tau\) there, since any positive atom has infinite positive-order energy. No exact Hausdorff dimension or almost-sure nonzero mass is claimed.

## 7. Limit order and the unpaid original-model interfaces

The order of operations is explicit. FCS/MIO first identify each actual infinite-state complete-component source law at a fixed finite source. H2 then identifies the first two moment measures along all real meshes, and compactness allows any respective subsequential laws. Next MCI24 imposes independence on a new product probability space. Only **on that continuum space** do \(\epsilon,\delta\) tend to zero in MCI12–23. The two smoothing parameters may shrink jointly there, but no step interchanges a mesh limit \(a\downarrow0\) with a smoothing limit. The deterministic extraction in MCI16 is a smoothing extraction after the two probability laws have been fixed.

The result does not identify a limit of \(L_a=a^{-3}\sum_x\nu_a^q(x)\nu_a^t(x)\) from MIO16, prove convergence of a lattice collision product, or claim a rate uniform in mollifier and mesh. MIO's previous lattice overlap and TV statements retain their own displayed H2-plus-envelope proof and scope; they are not premises of MCI's continuous product construction. Here H2 alone suffices because bounded product tests first identify genuine continuum pair measures, after which their actual \(L^2\) densities supply the new passage.

The actual simultaneous squared-source law in MIO26 has additional conditional weights in both marginals and disjoint lattice source portions. It is not replaced by MCI24. Neither its independence nor its equality to the product of the two singly marked limits has been shown. Disjoint atomic supports can acquire common continuum support under weak convergence; the pointwise identity \(q_xr_x=0\) is not a justified continuum product identity. MCI proves neither such an identity nor its negation for an unconstructed actual coupled limit.

Likewise, the intersection event and the measure \(\tau\) are not an actual plane lost-connection experiment. FCS's original response remains the singly q-source average of deletion loss minus compensation from its actual positive reflection edges, with the original denominator retained. None of the positive continuum mass, expected energy or support dimension bounds controls that compensated difference. No Gaussian hypothesis was used, no Gaussian bulk branch is excluded, and no independence of hidden geometry follows from a hypothetical Gaussian spin field.

The full original conjunction remains **OPEN**: a fixed pure-power normalization and exponent for all positive real meshes, a non-Gaussian \({\cal S}'\) limit, all stipulated real Schwartz mixed moments, full OS/clustering, smooth separated kernels, the normalized Riesz two-point law and complete finite-image Möbius/SCT covariance. Even H2 is conditional. The present expectation threshold is not a proof of the almost-sure high-energy behavior, a matching dimension upper bound, full law uniqueness or a complete FK scaling limit.

## 8. Exact sources, actual reading and formation boundary

Before forming this manuscript, audit_response actually read the six complete frozen/accepted MSIL and MIO objects below, after recomputing their local byte identities. These are adopted original proofs and their review/acceptance boundaries, not new independent votes on those sources. All displayed ranges were complete; no clipped interval is credited. A separate clock after those readings and the direct MSC/PK sections returned **2026-10-12 17:25:18 UTC**.

| Direct source | Exact local frozen identity and actual reading |
| --- | --- |
| [MSIL022 v2 main](marked-source-limit-intensity.md) | **30,560 B / 454 LF**; blob **6b59d7bc65b2c553458e852c708a47cd6912fc72**; SHA-256 **166dd652c6715eb00d6dde460271be5220b5532e93b132692e9f24ad4020cce4**. Complete **1–160, 161–315, 316–454**. Its H2-only q intensity and product-test argument are credited directly. |
| [MSIL complete review](review-marked-source-limit-intensity.md) | **25,281 B / 222 LF**; blob **f445530590561444b94f858061ee716d50fa97b8**; SHA-256 **2db0f26527744b1553f8cbb97310d01eacbb61585732f6a5a65c2f31f1b7a949**. Complete **1–115, 116–222**, all thirteen sections; this is peer032's separate MSIL vote. |
| [MSIL accepted handoff](../msg/marked-source-limit-intensity.md) | **30,188 B / 205 LF**; blob **28675ceac21cb5b3b062c7c3660e8a389efbc0b7**; SHA-256 **d57351bca9cccfd425a58830d822c9e9fd710628b29c6f3c25648a24d630f645**. Complete **1–105, 106–205**, including the actually completed author acceptance in §9 and the explicit v1/v2 history. |
| [MIO022 main](marked-independent-overlap.md) | **29,990 B / 379 LF**; blob **42c26b53e10d47258a852008b3836532f2900898**; SHA-256 **6c63ba311b4996a3270718cf24fb37a607b947ea7994e62ec0f95e8f7733b178**. Complete **1–135, 136–265, 266–379**, all eight sections and unnumbered proofs. Its exact t marking and fixed-source passage are used; MIO's lattice overlap/TV estimates are scope comparisons, not analytic premises here. |
| [MIO complete review](review-marked-independent-overlap.md) | **22,329 B / 215 LF**; blob **b6f3e987c4ce375a1cfed69fdc722d66baafa19a**; SHA-256 **c8f87a5b9b5d8b9f019a3255b40de72910939e20d7e53d426bc45cc2957fbaf4**. Complete **1–110, 111–215**, all twelve sections; this is audit_020's separate MIO vote. |
| [MIO accepted handoff](../msg/marked-independent-overlap.md) | **20,709 B / 200 LF**; blob **3fac157e77e1c24b9522601283419be6ec8c9557**; SHA-256 **51993539368b1b2c83a4ac26fd23d6a106eeca25185fdccb43bc697e5fe826aa**. Complete **1–105, 106–200**, including the actual author acceptance in §9 and preserved pre-review history. |

The other direct input is [MSC021](marked-source-capacity.md), **29,176 B / 372 LF**, blob **7102850fb1d4f4e3f1b0e571c695d59a93895990**, SHA-256 **e146566f1a2d60abda7f19438a8dc635aa326c9d6627e7f50906937916e985d6**. Its main and complete review/accepted handoff had already been read for batch021 assembly scope, not as a new independent mathematical vote. Here **250–340** were freshly read, including the complete deterministic MSC26–28 covering proof. Only that direction is imported into MCI35. The classical energy method and its source remain credited there; this task does not claim a fresh reading of the cited Mörters–Peres book or its converse theorems.

[PK013](positive-kernel.md), blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**, was previously read at **1–111** and freshly at **32–65** for the exact H2/G definitions. Its later Gaussian conditional-kernel theorem is not used. FSC017, blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**, was previously completely independently reviewed by audit_response; FCS019, blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**, was previously coauthored with root and completely read back. Those old roles and readings are disclosed, not inflated into fresh whole-source reviews or a new noncontributor vote here. MIO's complete original text supplies the direct t-law interface. No new remote retrieval or publication of 022 is claimed by this source table; these exact local frozen texts and actual accepted records are what were read.

Root proposed the independent continuum experiment, the \(L^2\) cross-intensity route, the positive intersection measure, the expectation threshold and dimension consequence, and specified the physical-scope and limit-order restrictions. Audit_response completed the source readings, checked the plus-sector intensity passage, supplied the common compact-space measurable construction, full-parameter convergence, cross-mollifier and input-symmetry proofs, and wrote the complete constants, normalization and energy argument. Both are mathematical contributors. The analytic construction is a self-contained application of the classical second-moment/approximate-identity method; no first-discovery priority is claimed for that general method. The source-specific q intensity and t marking remain credited to MSIL and MIO.

During this author work, the newly delivered full CDG023 review was actually read and accepted in its own handoff before MCI writing resumed. CDG is not a premise of this note and its new vote does not certify it. Audit_response's prior FE/FSC/DBM/CWR reviews and FCS/PO/FPO/FQE/CDG author roles concern distinct objects; no old role is converted into the required new MCI review. A noncontributor must review this complete new manuscript and its handoff after author freeze. No PASS, future author acceptance or adoption is pre-recorded.

Only **work/marked-continuum-intersection.md** and **msg/marked-continuum-intersection.md** are authored for this MCI task. The separately authorized CDG handoff acceptance is an append-only historical event, not an MCI source or modification to CDG's theorem. Existing 022/CDG main and review objects, peer units, root/shared paths and original inputs are not edited for MCI. Root AGENTS.md is respected; AGENTS2.md is not read. Python is used only through uv run for document metadata. No mathematical program, simulation, enumeration, CAS, formal checker, numerical experiment or old test is run. No commit, push, ref update or Forum publication is performed by this author.
