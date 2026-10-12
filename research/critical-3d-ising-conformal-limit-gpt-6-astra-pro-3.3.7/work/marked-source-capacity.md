# Riesz capacity and finite-energy measures of the actual marked q source cluster

Unit **Ising 3.3.7**, batch **021**, 2026-10-12 UTC. Author candidate **v1**.
Author: **audit_020**. Mathematical contributors: **root / Lacia and audit_020**.
**A complete new noncontributor review is pending. The original problem remains OPEN.**

## 1. The increment and the actual probability law

The [FCS019 source-cluster theorem](folded-cluster-source-law.md) already identifies a probability law on complete finite q FK components in the single physical reflection experiment. Its two-point estimate gives macroscopic source-weighted diameter. This note uses the same exact law to obtain a stronger geometric conclusion: under the explicitly conditional H2 and \(E_\Delta\) input, the portion of the marked component inside a fixed source has a nonvanishing scaled Riesz capacity in probability. The source-weighted probability measure on that portion has subsequential continuum laws, and every such law is concentrated on measures of finite \(s\)-energy for \(0<s<3-2\Delta\). Their supports have Hausdorff dimension at least \(3-2\Delta\).

The energy method and its relation to capacity and Hausdorff dimension are classical. The additional content here is the exact calibration to FCS's physical marked law and the resulting scale bounds. This does not prove a positive Ising deletion response after the actual reflection-edge compensation, a bulk scaling law, or non-Gaussianity.

Let \(\mu=\mu_{\beta_c}^{\mathrm f}\) be the original unit-nearest-neighbor, zero-field critical state on \(\mathbb Z^3\). Use the physical reflection and fold
\[
 H=\{x_1>0\},\quad P=\{x_1=0\},\quad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\qquad
 q_x=\frac{\sigma_x-\sigma_{\theta x}}2,\quad
 r_x=\frac{\sigma_x+\sigma_{\theta x}}2\quad(x\in H),\quad
 D=\{x\in H:q_x\ne0\}.
 \tag{MSC1}
\]
On \(P\), the agreement variable is the original spin. Let \(\rho\) be the actual law of \(D\). The already proved [FSC017 completion](folded-sector-completion.md), FSC14 and FSC16–20, supplies the coupled geometric law
\[
 \mathbb B(dD,d\eta^q,d\eta^t)
   =\rho(dD)\phi_D^q(d\eta^q)\phi_D^t(d\eta^t).
 \tag{MSC2}
\]
Conditional on \(D\), these are the genuine canonical free sector FK laws. Independent fair signs on their complete components reconstruct \(\mu\). Every active FK component is finite almost surely. Upper q edges have exponent coupling \(2\beta_c\); agreement HH and HP edges also have \(2\beta_c\), and PP edges have \(\beta_c\). The plane is counted once. No assertion that the two geometries are independent after averaging \(D\) is used.

For \(x,y\in H\), write \(x\stackrel q\longleftrightarrow y\) for the event that both vertices are q active and belong to the same q FK component. With \(G(x,y)=\mu(\sigma_x\sigma_y)\), fair component coloring and the physical reflection give
\[
 \mathbb B(x\stackrel q\longleftrightarrow y)
   =\mu(q_xq_y)
   =\frac12\,[G(x,y)-G(x,\theta y)],
 \qquad
 0\le\mu(q_xq_y)\le\frac12G(x,y).
 \tag{MSC3}
\]
The last inequality uses the ferromagnetic nonnegativity of \(G(x,\theta y)\). In particular, for a repeated mark the event still requires activity:
\(\mathbb B(x\stackrel q\longleftrightarrow x)=\mu(q_x^2)=[1-G(x,\theta x)]/2\).
This is not an automatic connection of an absent vertex.

Fix nonzero nonnegative coefficients \(w=(w_x)_{x\in H}\) with finite support \(S_w=\{x:w_x>0\}\). Put
\[
 Q_w=\sum_xw_xq_x,\qquad z_w=\mu(Q_w^2)>0,\qquad
 W_C=\sum_{x\in C}w_x,\qquad
 E_C=\{C\text{ is a complete active q FK component}\}.
 \tag{MSC4}
\]
At a fixed source, all sums of coefficients are finite. Nonnegativity in MSC3 and finite energy imply \(z_w>0\): any one positive source coefficient has \(\mu(q_x^2)>0\). FCS17 identifies the probability law
\[
 \pi_w(C)=\frac{W_C^2}{z_w}\,\mathbb B(E_C),
 \qquad C\subset H\text{ finite and nonempty},\qquad
 \sum_C\pi_w(C)=1.
 \tag{MSC5}
\]
Only components with \(W_C>0\) carry mass. This is the actual complete-component source law, with the global denominator \(z_w\). The events \(E_C\) for all components are not themselves a partition of the unmarked geometry. For a fixed pair of active connected vertices, however, exactly one complete component contains both.

The use of MSC5 takes place in the already identified original infinite state. FCS §4 proves its fixed-source outer-volume passage, countable mass one and total-variation convergence on complete finite components. That passage precedes any mesh limit below. No uniform component-radius estimate is inserted into it.

## 2. The exact energy identity for the source marks

For a component of positive \(\pi_w\) mass, define its source portion and its mark probability measure by
\[
 A_C=C\cap S_w,\qquad
 \nu_C(x)=\frac{w_x\mathbf1_{\{x\in C\}}}{W_C}
 \quad(x\in H).
 \tag{MSC6}
\]
Thus \(A_C\) is finite and nonempty, and \(\nu_C\) is a probability measure supported on \(A_C\). It weights the source vertices by \(w\); it is not uniform volume measure on \(C\). In FCS4's ordered two-mark construction, conditional on the complete \(C\), the two marks have law \(\nu_C\otimes\nu_C\).

**Proposition MSC-A (the exact marked energy).** For any nonnegative kernel \(K\) on \(H\times H\), with nonnegative sums understood in the extended sense,
\[
 \boxed{\quad
 E_{\pi_w}\sum_{x,y}\nu_C(x)\nu_C(y)K(x,y)
   =\frac1{z_w}\sum_{x,y\in S_w}
       w_xw_yK(x,y)\,\mu(q_xq_y).
 \quad}
 \tag{MSC7}
\]
The support-restricted sum avoids irrelevant zero coefficients; the usual nonnegative-sum convention applies if a kernel value is infinite.

**Proof.** On \(W_C>0\), multiplying the energy in MSC6 by the probability in MSC5 cancels \(W_C^2\) exactly. Nonnegative summation therefore gives
\[
 \begin{split}
 E_{\pi_w}\sum_{x,y}\nu_C(x)\nu_C(y)K(x,y)
 &=\frac1{z_w}\sum_{x,y\in S_w}w_xw_yK(x,y)
       \sum_{C\supset\{x,y\}}\mathbb B(E_C)\\
 &=\frac1{z_w}\sum_{x,y\in S_w}w_xw_yK(x,y)
       \mathbb B(x\stackrel q\longleftrightarrow y).
 \end{split}
\]
The second equality uses the unique complete component of a connected active pair and FSC's almost-sure finiteness. For \(x=y\), it sums the complete component of that vertex only on the event that the vertex is active. Applying MSC3 proves MSC7, including all repeated marks. No per-configuration normalization or independent-replica prior replaces \(z_w\) or \(\mathbb B\). \(\square\)

The same identity is valid in a finite symmetric free box with its actual finite folded kernels, by the identical calculation. Its infinite version above is applied after FCS's actual complete-component construction. Nonnegative \(w\) is essential for the mark measure to be a probability measure; no signed-source capacity statement is inferred.

## 3. A precisely defined lattice capacity

Use Euclidean distance. For \(s>0\), define
\[
 K_s(x,y)=(1+|x-y|)^{-s},\qquad
 {\cal E}_s(\nu)=\sum_{x,y}\nu(x)\nu(y)K_s(x,y),
 \qquad
 \operatorname{Cap}_s(A)
   =\left[\inf_{\nu\in{\cal P}(A)}{\cal E}_s(\nu)\right]^{-1}
 \tag{MSC8}
\]
for a finite nonempty \(A\subset\mathbb Z^3\). Here \({\cal P}(A)\) is its probability simplex. This is the variational capacity for the displayed regularized discrete Riesz kernel. Its diagonal is \(K_s(x,x)=1\). No positive-definiteness assertion is needed for any step below.

The energy is continuous on the compact simplex, so the infimum is attained. Every pair of points in \(A\) has distance at most \(\operatorname{diam}A\), hence every candidate energy is at least \((1+\operatorname{diam}A)^{-s}>0\). A point mass has energy one, while nonnegative off-diagonal terms and Cauchy–Schwarz give
\({\cal E}_s(\nu)\ge\sum_x\nu(x)^2\ge |A|^{-1}\).
Consequently
\[
 1\le\operatorname{Cap}_s(A)
       \le\min\{|A|,(1+\operatorname{diam}A)^s\},
 \qquad
 \operatorname{Cap}_s(A_C)^{-1}\le {\cal E}_s(\nu_C).
 \tag{MSC9}
\]
Enlarging \(A\) enlarges the admissible probability measures and can only increase capacity. In particular, the lower capacity bounds proved for \(A_C\) also lower-bound the capacity of the complete finite \(C\). The later deterministic upper bound applies to \(A_C\), which stays in the source, and supplies no upper bound on the excursion of \(C\) outside that source.

## 4. Conditional finite-mesh capacity bounds

Keep one fixed \(c>0\) and \(1/2<\Delta<1\). The bulk second-moment hypothesis is the same H2 as in [BS §2](boundary-screening.md) and [PK4](positive-kernel.md):
\[
 \Phi_a(g)=c\,a^{3-\Delta}\sum_{x\in\mathbb Z^3}g(ax)\sigma_x,\qquad
 \mu[\Phi_a(g)\Phi_a(h)]
    \longrightarrow
 Q(g,h):=\iint g(u)h(v)|u-v|^{-2\Delta}\,du\,dv
 \quad(a\downarrow0)
 \tag{MSC10}
\]
for all real \(g,h\in C_c^\infty(\mathbb R^3)\), along **all positive real meshes**. Also retain explicitly the envelope used in FCS31:
\[
 G(x,y)\le C_E(1+|x-y|)^{-2\Delta}
 \qquad(x,y\in\mathbb Z^3).
 \tag{MSC11}
\]
This is \(E_\Delta\). BS Corollary BS2 also derives it from H2 for this model, but the estimates here display both inputs and do not claim either as an unconditional critical theorem. No Gaussian hypothesis is made.

Fix a nonzero nonnegative \(f\in C_c^\infty(\{u_1>0\})\), extended by zero to \(\mathbb R^3\), and set
\[
 K=\operatorname{supp}f,\quad D_K=\operatorname{diam}K,\qquad
 w_{a,x}=c\,a^{3-\Delta}f(ax),\quad
 S_a=\{x\in H:f(ax)>0\},\quad
 z_a=z_{w_a},\quad \pi_a=\pi_{w_a}.
 \tag{MSC12}
\]
The compact \(K\) has positive distance from the plane. It contains an open ball on which \(f>0\), so \(S_a\) is nonempty for every sufficiently small real \(a\): a nearest lattice rounding at scale \(a\) is within \(\sqrt3a/2\) of the center of a smaller such ball. At each fixed mesh the source is finite, and the law MSC5 is already defined in the original infinite state.

Let \((\theta f)(u)=f(\theta u)\). The exact equality \(Q_{w_a}=[\Phi_a(f)-\Phi_a(\theta f)]/2\), reflection symmetry and H2 give
\[
 z_a\longrightarrow
 z=\frac12[Q(f,f)-Q(f,\theta f)]
   =\frac12\iint f(u)f(v)
       \left[|u-v|^{-2\Delta}-|u-\theta v|^{-2\Delta}\right]du\,dv
   >0.
 \tag{MSC13}
\]
Indeed \(|u-\theta v|^2-|u-v|^2=4u_1v_1>0\) on the open upper half. The difference is positive off the diagonal wherever both source factors are positive. Its first singularity is locally integrable since \(2\Delta<3\), and the reflected term is nonsingular on \(K\times K\). The positive source contains a set of positive volume. These facts prove both finiteness and strict positivity. Fix \(a_0\le1\) sufficiently small that \(S_a\ne\varnothing\) and \(z_a\ge z/2\) whenever \(0<a\le a_0\).

**Theorem MSC-B (macroscopic Riesz capacity under the actual source law).** Under H2 and \(E_\Delta\), for each
\[
 0<s<d_*:=3-2\Delta
\]
there is a finite deterministic \(C_s>0\), depending only on the fixed source, normalization, envelope and \(s\), such that for every real \(0<a\le a_0\),
\[
 \boxed{\qquad
 E_{\pi_a}{\cal E}_s(\nu_C)\le C_s a^s,\qquad
 E_{\pi_a}\operatorname{Cap}_s(A_C)^{-1}\le C_s a^s.
 \qquad}
 \tag{MSC14}
\]
Here \(A_C=C\cap S_a\) and \(\nu_C\) uses \(w_a\). Consequently, for every \(\varepsilon>0\),
\[
 \boxed{\quad
 \pi_a\{a^s\operatorname{Cap}_s(A_C)\le\varepsilon\}
     \le\min\{1,C_s\varepsilon\},\qquad
 0<a^s\operatorname{Cap}_s(A_C)
     \le(a+D_K)^s\le(1+D_K)^s
 \quad}
 \tag{MSC15}
\]
almost surely. In particular, for each \(0<\delta<1\), the scaled capacity exceeds \(\delta/C_s\) with probability at least \(1-\delta\), uniformly for these meshes.

**Proof.** The elementary lattice shell bound needed here is, for \(0<p<3\) and \(R\ge0\),
\[
 \sum_{\substack{v\in\mathbb Z^3\\|v|\le R}}(1+|v|)^{-p}
       \le B_p(1+R)^{3-p}.
 \tag{MSC16}
\]
To verify it, put lattice points into unit annuli \(j\le|v|<j+1\). The disjoint unit cubes centered on their points lie in an annulus of fixed enlarged thickness, whose volume is at most a constant times \((j+1)^2\). Thus the sum is bounded by a constant times \(\sum_{j\le R+1}(j+1)^{2-p}\), and comparison with the integral of \(t^{2-p}\) proves MSC16. This includes the central site. The constant may depend on \(p\), and this estimate with a positive power uses \(p<3\).

A fixed box containing \(K\) gives \(\#S_a\le B_f a^{-3}\) for \(0<a\le1\). Also \(w_{a,x}\le c\|f\|_\infty a^{3-\Delta}\), and two sites in \(S_a\) have separation at most \(D_K/a\). Apply MSC7 to \(K_s\), then MSC3, MSC11 and MSC16 with \(p=s+2\Delta<3\):
\[
 \begin{split}
 E_{\pi_a}{\cal E}_s(\nu_C)
 &\le
   \frac{c^2\|f\|_\infty^2 C_E}{2z_a}
       a^{6-2\Delta}
       \sum_{x\in S_a}\sum_{y\in S_a}
                  (1+|x-y|)^{-(s+2\Delta)}
 \\
 &\le
   \frac{B_{s,f,c,\Delta,C_E}}{z_a}
       a^{3-2\Delta}(1+D_K/a)^{3-s-2\Delta}
 \\
 &=\frac{B_{s,f,c,\Delta,C_E}}{z_a}
       a^s(a+D_K)^{3-s-2\Delta}
 \le C_s a^s .
 \end{split}
 \tag{MSC17}
\]
No diagonal term was discarded. Its contribution to the unnormalized two-source sum is bounded by a constant times \(a^{3-2\Delta}\); after multiplication by \(a^{-s}\) this bound tends to zero in the stated strict range. The full shell estimate, including off-diagonal pairs, is what requires \(s+2\Delta<3\). MSC9 gives the second inequality in MSC14.

Let \(X_C=a^s\operatorname{Cap}_s(A_C)>0\). Then MSC14 says \(E_{\pi_a}X_C^{-1}\le C_s\), so Markov's inequality gives
\(\pi_a(X_C\le\varepsilon)\le C_s\varepsilon\), with the trivial additional upper bound one. Finally \(aA_C\subset K\), and MSC9 gives
\(a^s\operatorname{Cap}_s(A_C)\le(a+a\operatorname{diam}A_C)^s\le(a+D_K)^s\).
This proves MSC15. \(\square\)

The constants are uniform in the mesh for each fixed \(s\) and \(f\). They need not be uniform as \(s\uparrow d_*\), over changing source functions, or in a simultaneous source-size limit.

**Endpoint finite-mesh boundary.** At \(s=d_*\), the same annulus count gives \(\sum_{|v|\le R}(1+|v|)^{-3}\le B\log(2+R)\), by summing \((j+1)^{-1}\). Thus MSC17, with that replacement and \(z_a\ge z/2\), gives
\[
 E_{\pi_a}\operatorname{Cap}_{d_*}(A_C)^{-1}
      \le E_{\pi_a}{\cal E}_{d_*}(\nu_C)
      \le C a^{d_*}\log(2/a),\qquad
 \pi_a\left\{a^{d_*}\operatorname{Cap}_{d_*}(A_C)
                \le\frac{\varepsilon}{\log(2/a)}\right\}
      \le\min\{1,C\varepsilon\}.
\]
Here \(C\) is independent of \(0<a\le a_0\); the fixed source diameter is absorbed using \(\log(2+D_K/a)\le C_K\log(2/a)\). The probability bound is Markov applied to the reciprocal scaled capacity, whose expectation is at most \(C\log(2/a)\). This logarithmic bound does not supply a uniform expected continuum energy at \(s=d_*\), and no finite critical-energy conclusion is made below.

## 5. Subsequential laws of the mark probability measures

For \(C\sim\pi_a\), define the random probability measure on the fixed compact \(K\) by
\[
 \nu_a=\sum_{x\in A_C}\nu_C(x)\delta_{ax}.
 \tag{MSC18}
\]
Its definition uses the complete marked component, not just one of its two sampled marks. The countable complete-component law makes this map to \({\cal P}(K)\) measurable. There is no assertion that the \(\nu_a\) for different \(a\) have been jointly coupled. Their laws live on the compact metrizable space \({\cal P}(K)\) with its weak topology. Thus every sequence of real meshes tending to zero has a subsequence along which these laws converge weakly to a probability law on \({\cal P}(K)\).

For a probability measure \(\eta\) on \(K\), set
\[
 I_{s,a}(\eta)=\iint(a+|u-v|)^{-s}\eta(du)\eta(dv),\qquad
 I_s(\eta)=\iint|u-v|^{-s}\eta(du)\eta(dv),
 \tag{MSC19}
\]
where the second kernel is \(+\infty\) on the diagonal. The exact scaling of MSC8 is
\[
 I_{s,a}(\nu_a)=a^{-s}{\cal E}_s(\nu_C),\qquad
 E_{\pi_a}I_{s,a}(\nu_a)\le C_s
 \quad(0<s<d_*).
 \tag{MSC20}
\]
Finite-mesh \(\nu_a\) is atomic, so its unregularized \(I_s(\nu_a)\) is infinite. The regularization in MSC19 is essential at that stage.

**Theorem MSC-C (every subsequential mark-measure limit).** Suppose \(a_n\downarrow0\) through arbitrary real meshes and the laws of \(\nu_{a_n}\) converge weakly on \({\cal P}(K)\). Let \(\nu\) be the identity random probability measure with that limiting law. Under the same H2 and \(E_\Delta\) assumptions,
\[
 E I_s(\nu)\le C_s
 \quad\text{for every fixed }0<s<d_*.
 \tag{MSC21}
\]
On one event of probability one, \(\nu\) has no atoms, has finite \(I_s(\nu)\) for every \(0<s<d_*\), and
\[
 \dim_{\rm H}(\operatorname{supp}\nu)\ge d_*=3-2\Delta.
 \tag{MSC22}
\]
This theorem does not require any bulk field convergence in law or any Gaussian assumption. It asserts properties of every subsequential law of the specified mark measures, without asserting uniqueness of that law.

**Proof of the energy passage.** Fix \(0<s<d_*\) and \(L>0\). On \([0,\infty)\), define
\[
 \varphi_{s,L}(r)=\min\{L,r^{-s}\},\qquad
 \varphi_{s,L}(0)=L,\qquad
 F_{s,L}(\eta)=\iint\varphi_{s,L}(|u-v|)\eta(du)\eta(dv).
 \tag{MSC23}
\]
The truncated radial function is continuous and globally Lipschitz, with Lipschitz constant at most \(sL^{1+1/s}\): it is constant up to \(L^{-1/s}\), and its derivative beyond that point has absolute value at most this number. In particular,
\[
 \varphi_{s,L}(r)
    \le (a+r)^{-s}+sL^{1+1/s}a
    \qquad(r\ge0,\ a>0).
 \tag{MSC24}
\]
Indeed subtract \(\varphi_{s,L}(r+a)\) and use the Lipschitz bound, then use \(\varphi_{s,L}(r+a)\le(r+a)^{-s}\).

The kernel in MSC23 is continuous and bounded on \(K\times K\). Consequently \(F_{s,L}\) is bounded and continuous on \({\cal P}(K)\). One direct verification uniformly approximates that kernel by finite sums of products \(g(u)h(v)\), for which continuity follows from weak convergence of the two one-variable integrals; the uniform error bounds the error of every probability-measure integral. Weak convergence of the laws, MSC24 and MSC20 therefore imply
\[
 E F_{s,L}(\nu)
   =\lim_n E_{\pi_{a_n}}F_{s,L}(\nu_{a_n})
   \le\limsup_n\left(C_s+sL^{1+1/s}a_n\right)
   =C_s.
 \tag{MSC25}
\]
First \(n\to\infty\) is taken at fixed \(L\). Then \(L\uparrow\infty\); monotone convergence on \(K\times K\) and on the limiting probability space gives MSC21. In particular \(I_s(\nu)<\infty\) almost surely. This proves the energy assertion without passing an unbounded collision kernel directly through weak convergence.

## 6. The complete energy-to-dimension argument

The remaining part of MSC-C uses the following elementary form of the classical energy method. Its proof is included to make the geometry conclusion self-contained.

Let \(\eta\in{\cal P}(K)\) have finite \(I_s(\eta)\), with \(s>0\). It has no atoms: an atom of mass \(b>0\) would contribute at least \(Lb^2\) to \(F_{s,L}(\eta)\) for every \(L\), contradicting finite energy. Define the Borel potential
\[
 U_s^\eta(u)=\int|u-v|^{-s}\eta(dv),\qquad
 E_M=\{u\in\operatorname{supp}\eta:U_s^\eta(u)\le M\}.
 \tag{MSC26}
\]
Tonelli gives \(\int U_s^\eta\,d\eta=I_s(\eta)<\infty\). Hence some finite \(M>0\) has \(\eta(E_M)>0\). Restrict \(\eta\) to \(E_M\), calling the resulting finite measure \(\eta_M\).

If a closed set \(V\) of positive diameter \(r\) meets \(E_M\), choose \(u\in V\cap E_M\). Since every \(v\in V\) is within distance \(r\) of \(u\),
\[
 \eta_M(V)\le\eta(V)\le r^s U_s^\eta(u)\le M r^s.
 \tag{MSC27}
\]
If \(V\) does not meet \(E_M\), its restricted mass is zero. If its diameter is zero, the nonatomicity already proved gives the same bound. Any countable cover \((V_j)\) of \(E_M\) can be replaced by the closures of its members without changing their diameters. Thus, using outer covers if the original members are not Borel,
\[
 0<\eta(E_M)\le\sum_j\eta_M(\overline V_j)
       \le M\sum_j(\operatorname{diam}V_j)^s.
 \tag{MSC28}
\]
Infimizing over covers of maximal diameter at most \(\delta\) and then sending \(\delta\downarrow0\) proves
\({\cal H}^s(E_M)\ge\eta(E_M)/M>0\), in the unnormalized diameter convention for Hausdorff measure. It follows that \(\dim_{\rm H}(\operatorname{supp}\eta)\ge s\).

Apply this deterministic argument to \(\nu\) for every rational \(s\in(0,d_*)\). MSC21 gives finite energy outside a null event for each of these countably many exponents; intersect their full-probability events. On that common event, nonatomicity holds and the support dimension is at least every such rational, proving MSC22. Also, for any real \(0<s<d_*\), choose a rational \(t\) with \(s<t<d_*\). For \(r>0\), \(r^{-s}\le1+r^{-t}\), so \(I_s(\nu)\le1+I_t(\nu)<\infty\). This proves the claimed simultaneous subcritical energy assertion. It makes no assertion about \(I_{d_*}(\nu)\). The proof of MSC-C is complete. \(\square\)

The variational continuum Riesz capacity of a compact set \(A\) is defined using the kernel in \(I_s\) and probability measures on \(A\), with inverse infinite energy interpreted as zero. For every realization just considered,
\[
 \operatorname{Cap}^{\rm R}_s(\operatorname{supp}\nu)
   \ge I_s(\nu)^{-1}>0\qquad(0<s<d_*).
 \tag{MSC29}
\]
This is an immediate test-measure consequence of the definition, not a convergence assertion for the random finite-mesh capacities.

The energy and mass-distribution principles are credited to the classical theory, for example Mörters–Peres, [Brownian Motion, Chapter 4](https://www.mi.uni-koeln.de/~moerters/book/book.pdf), Theorems 4.19 and 4.27 and Definition 4.31. The required direction has been proved explicitly here; the converse Frostman lemma, Brownian hitting identities and lattice Green-function estimates are not used.

## 7. What the stronger geometry does and does not control

For every allowed \(\Delta<1\), the choice \(s=1\) belongs to the proved range. The limiting kernel is then the three-dimensional Riesz \(1\)-kernel. The choice \(s=2\Delta\) belongs to the range only when \(4\Delta<3\), that is, \(\Delta<3/4\). Equality is outside the theorem. The common numerical condition for an integrable product of covariance singularities supplies no q/r product factorization or collision-product convergence.

The new control concerns a probability measure spread over the marked component's **source portion**, and the capacity of that portion. A macroscopic diameter alone does not give such a capacity bound: for example, two mesh vertices at macroscopic separation have scaled diameter bounded away from zero, but MSC9 gives their scaled \(s\)-capacity at most \(2a^s\to0\). This is a deterministic comparison of the two geometric quantities. The probabilistic conclusion MSC15 is derived from the actual weighted connected-pair law, rather than from diameter alone.

The set \(A_C\) records source vertices and \(\nu_a\) normalizes their source weights; these constructions do not identify a full-cluster volume measure. The continuum theorem does not identify a limit of the entire FK configuration, its connected topology, a full spin field or the complete q/r geometries. No independence of any limiting q and r geometries is asserted. The auxiliary probability measures may have several different subsequential laws; all the displayed geometric properties hold for each such law.

The unpaid original response remains exactly the one exposed by FCS21–25. For a finite nonnegative plane source \(\ell\), put \(T_\ell=\sum_{i\in P}\ell_i\sigma_i\), \(W=T_\ell^2\), and \(B_W=-\operatorname{Cov}_{\mu|_{\mathcal B}}(\operatorname{Var}(U_w\mid\mathcal B),W)\), where \(U_w=\sum_xw_x\sigma_x\) and \(\mathcal B\) is the complete microscopic plane. The inherited identity is
\[
 \frac{B_W}{2z_w}
      =E_{\pi_w}d_W(C)-E_{\pi_w}c_W(C),
 \qquad d_W(C)\ge0,\quad c_W(C)\ge0.
 \tag{MSC30}
\]
Here \(d_W\) is the physical deletion loss for \(C\cup\theta C\), and \(c_W\) is the compensation from the actual positive reflection edges in FCS's conditional exterior. Capacity as defined in MSC8 is a potential-theoretic variational quantity. No inequality relating it to a positive lower bound for the difference in MSC30 has been proved. In particular, a capacity good event cannot justify dropping the compensation or retaining only favorable terms of a difference whose pointwise sign is unknown.

MSC14–29 give additional geometry under H2 and \(E_\Delta\), not a response or pivotal floor. A positive normalized deletion-minus-compensation estimate remains necessary for that route. The original fixed pure-power all-real-mesh non-Gaussian \(\mathcal S'\) limit, all required real Schwartz mixed moments, full OS/clustering, smooth separated kernels, normalized Riesz two-point law and full finite-image Möbius/SCT covariance remain **OPEN**.

## 8. Sources, actual reading, and contribution boundary

The repository source identities below were recomputed from the actual local cached bytes and matched against the corresponding GitHub paths at immutable commit **8897389c4e1ba1f33a049bcbfcd231d00ff4c590**. The remote path queries bound the full blobs; the substantive readings were of the matching complete local text or the precise sections stated.

| Source | Identity and actual reading for this candidate |
| --- | --- |
| FCS019 | [Main](folded-cluster-source-law.md), **37,217 B / 422 LF**, blob **b27882ccca618b9bbcddd89154c21323a71d9fd4**, SHA-256 **1f9809d26e2a380bf40b3a95272726d56a9a2747ee71f256e12ca0b8cf33b1be**; complete eight-section body, FCS1–37 and every unnumbered proof read. MSC3–7 use its actual marked law, repeated-mark convention and complete-component mass one; MSC30 retains its complete exterior and opposing terms. |
| FCS019 complete review | [Review](review-folded-cluster-source-law.md), **31,378 B / 191 LF**, blob **0a83c267d18bdbc3d37c4587a95098a71feafd70**, SHA-256 **5138e37f8dd9b544ca5e2ab0b8623b95a4cafa78384a1c941bf4b50b28854c7d**; all sixteen sections read as the old accepted scope. Its noncontributor reviewer was audit_geometry. This reading is not a new independent vote on FCS or on MSC. |
| FCS019 final handoff | [Handoff](../msg/folded-cluster-source-law.md), **15,034 B / 97 LF**, blob **219997d17c91841e126631146b33494f38429536**, SHA-256 **321cb2eea1797b9028e6f8a0cb436f9850437d8b5c3081150ef15a54a6e52f8b**; complete six sections, including actual author acceptance, read. The acceptance is historical evidence for that FCS review only. |
| FSC017 | [Main](folded-sector-completion.md), **22,279 B / 232 LF**, blob **c5144a3e973a41a3ca59ea42ceac1e444940565d**, SHA-256 **6180450ba2793426034ad160d405c5713a90cde0b5bd21a6096b6c08e841e892**; complete six-section body and all proofs read. The needed original product, canonical free FK laws, absence of infinite active FK components and complete-component coloring are FSC14 and FSC16–20. |
| BS010 | [Main](boundary-screening.md), **28,267 B / 359 LF**, blob **3add37a3caf73287c6cd0a1f293e3382412204d6**, SHA-256 **2b75d5d9168e4a0e15c7cfbe31fa00be44566e3c9f2ba0de9699c2fdc3b849e2**; lines 1–226, complete §§1–5, read. This includes exact H2, the full off-diagonal proof, BS16 envelope and the complete plane covariance proof. Only H2 and the envelope interface are needed here; no new historical MMS proof audit or full BS review is claimed. |
| PK013 | [Main](positive-kernel.md), **35,888 B / 605 LF**, blob **bd7ecb55c8e1e88e30d93ef7287000d8c5630828**, SHA-256 **19dbc0d738cb83221d864d0d72de4a7b1bb6dbddd0719b392ffcd09feb962548**; lines 1–111, complete §§1–2, read to check fixed \(c,\Delta\), H2 in PK4 and its separation from Gaussian branch G. The later conditional-kernel theorems are not premises of this note. |
| Classical energy method | Mörters–Peres, the author-hosted [Brownian Motion PDF](https://www.mi.uni-koeln.de/~moerters/book/book.pdf); the complete statements and proofs of Theorems 4.19 and 4.27 and the capacity definition 4.31 were read in the returned primary PDF text. The precise adopted ranges are recorded in the handoff. No whole-book reading, complete converse Frostman proof, or Brownian hitting theorem is claimed. |

The original problem and root rules were read in the preceding task; their quantifiers and restrictions remain in force. The earlier CC/FE sources remain credited through the fully read FCS/FSC construction. This candidate does not claim a new independent review of their old proofs or a repository-wide priority search. Reading an old source author's provenance table is not counted as reading all sources named in that table.

Lacia proposed applying the exact FCS complete-component marking to the regularized Riesz energy, the exponent range and capacity tail, and the possible continuum mark-measure consequence. audit_020 checked the actual complete FCS/FSC law, verified the calculation, supplied the full shell, truncation and energy-to-dimension arguments above, and wrote this manuscript and its handoff. Both are mathematical contributors. The completed FPO020 independent review and the separate 020 assembly scope check have different objects and are not votes on this candidate. A new complete noncontributor review of this entire manuscript remains pending.

Only this new author manuscript and its new handoff are written for this branch. No earlier frozen file, other unit, root/shared file or input target is edited. No mathematical program, simulation, enumeration, CAS, formal checker or old test is run. File identities are metadata calculations. No Git publication, ref mutation or Forum action is performed by this branch, and no future acceptance or publication is recorded as completed.
