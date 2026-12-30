# Sixth-cumulant budgets for the original complete-component deletion loss

**Unit Ising 3.3.2. Formation author: /root/inverse_loss_frontier, 2026-10-12 UTC. This complete author-v3 manuscript is adopted after its own whole independent review and actual full-report author acceptance; both are preserved in the [complete review record](review-sixth-cumulant-complete-deletion-loss-budget.md). Root suggested auditing the fourth field derivative of the established complete-component ratio, supplied the original row constraints and the distinction from the older double-vacuum remainder, and received formation updates. Those contributions are author-side, not independent review. The original fixed-power non-Gaussian conformal-limit problem remains OPEN.**

The exact full-current normalizer identity already yields the first deletion moment through a fourth spin cumulant. Two more field derivatives give a sum of two nonnegative original observables: the squared full variance loss and the full fourth deficit removed from the genuine induced hole. This manuscript keeps that identity at a fixed source pair, contracts it under the actual susceptibility row, and pays the fixed-source infinite-volume passage. Separately, the positive-source Lee--Yang product bounds its contraction under the original same-profile pair prior by a power \(3/2\) of the Binder deficit. That probability law is explicitly different from the susceptibility row.

The repeated-pair double-vacuum specialization is already contained in SB7 and is credited below. No sign for BA's averaged deletion generator, scale-uniform inverse-loss bound, or event-conditioned positive-semidefinite kernel is claimed.

## 1. Finite model, source law, and the two full losses

Let \(H=(\mathcal V,\mathcal E)\) be a finite free zero-field Ising graph, with one finite coupling \(J_e\ge0\) per unordered edge. Put

\[
 Z_H(b)=2^{-|\mathcal V|}\sum_\sigma
       \exp\left(\sum_eJ_e\sigma_{e_-}\sigma_{e_+}
                        +\sum_xb_x\sigma_x\right),
 \qquad L_H(b)=Z_H(b)/Z_H(0).
 \tag{DL1}
\]

The empty graph has normalized partition function one. Every deleted graph below is the genuine induced free graph, with the original surviving couplings and source coefficients. Fix \(f\ge0\), not identically zero, and write

\[
 X_f=\sum_x f_x\sigma_x,\qquad
 V=E_HX_f^2>0,\qquad K=-\kappa_{4,H}(X_f)=3V^2-E_HX_f^4.
 \tag{DL2}
\]

For a deterministic vertex set \(C\), let \(D=H\setminus C\), retaining \(f_D\), and define

\[
 V_D=E_DX_{f_D}^2,\quad K_D=-\kappa_{4,D}(X_{f_D}),\quad
 \Delta_C=V-V_D,\qquad \mathscr K_C=K-K_D.
 \tag{DL3}
\]

All variance sums are ordered and include diagonal terms. GKS gives \(0\le\Delta_C\le V\). The adopted finite fourth-cumulant coupling comparison, reconstructed in SB Section 2, gives \(0\le K_D\le K\). To apply it, cut every coupling incident to \(C\) while retaining the original vertex set, then restrict all four nonnegative source sums to \(D\). Each omitted full-graph fourth-deficit coefficient is nonnegative. This handles the lost source coefficients explicitly. Consequently \(0\le\mathscr K_C\le K\le2V^2\). No higher-cumulant monotonicity is used.

For marks \(a,b\) with \(G_H(a,b)>0\), draw independent integer currents with sources \(\{a\}\triangle\{b\}\) and \(\varnothing\), each divided by its actual source partition. Let \(C=C_a^{12}\) be the complete component of the positive union of their counts. Positive even counts, the physical root, and both repeated occurrences when \(a=b\) are retained. The complete-component formula of EFNR14 is

\[
 \operatorname{Cov}_{H,tf}(\sigma_a,\sigma_b)
  =G_H(a,b)E_H^{ab,\varnothing}
        \left[\left(\frac{L_D(tf_D)}{L_H(tf)}\right)^2\right].
 \tag{DL4}
\]

This is the full ratio, with the full \(f\) in the denominator, rather than the exterior-only normalizer. Terms with \(G_H(a,b)=0\) are zero and carry no conditional source law. Such distinct marks lie in different positive-coupling components, so their covariance vanishes at every field and the contracted cumulants below vanish too.

## 2. The finite sixth-cumulant identity

**Theorem 1.** Under these assumptions,

\[
 \boxed{\quad
 \kappa_{6,H}(\sigma_a,\sigma_b,X_f,X_f,X_f,X_f)
 =G_H(a,b)E_H^{ab,\varnothing}
                   [12\Delta_C^2+2\mathscr K_C].
 \quad}
 \tag{DL5}
\]

In particular this mixed sixth cumulant is nonnegative for \(f\ge0\).

**Proof.** At each fixed \(C\), spin flip and finite analyticity give

\[
 \log\left[\frac{L_D(tf_D)}{L_H(tf)}\right]^2
       =-\Delta_Ct^2+\frac{\mathscr K_C}{12}t^4+O(t^6).
 \tag{DL6}
\]

The second logarithmic derivative is the variance and the fourth is \(-K\). Exponentiating therefore gives

\[
 \left[\frac{L_D(tf_D)}{L_H(tf)}\right]^2
 =1-\Delta_Ct^2+
      \left(\frac{\Delta_C^2}{2}+
                       \frac{\mathscr K_C}{12}\right)t^4+O(t^6).
 \tag{DL7}
\]

Multiplication by \(4!=24\) gives exactly \(12\Delta_C^2+2\mathscr K_C\). Although current counts are unbounded, their component vertex set takes only finitely many values on \(H\). Four derivatives thus pass through DL4 as a finite sum. The covariance's fourth field derivative is the sixth joint cumulant in DL5, by differentiating the finite log-partition function twice at the marks and four times along \(f\). This includes repeated marks. DL4 for \(t\ge0\) suffices, because its analytic right derivatives at zero give these Taylor coefficients. No arbitrary signed-field monotonicity is required. The signs follow from DL3. \(\square\)

The old second derivative, EFNR23/NW19, is

\[
 G_H(a,b)E_H^{ab,\varnothing}\Delta_C
       =-\tfrac12\kappa_{4,H}(\sigma_a,\sigma_b,X_f,X_f).
 \tag{DL8}
\]

DL5 and Jensen give the additional finite discriminant bound

\[
 [\kappa_{4,H}(\sigma_a,\sigma_b,X_f,X_f)]^2
   \le\frac{G_H(a,b)}3
           \kappa_{6,H}(\sigma_a,\sigma_b,X_f,X_f,X_f,X_f).
 \tag{DL9}
\]

It concerns this nonnegative source direction. It asserts no positive semidefiniteness of a deterministic hole kernel or an event-conditioned average.

### Full polarization

Define

\[
 d_C(i,j)=G_H(i,j)-\mathbf1_{\{i,j\in D\}}G_D(i,j),
\]
\[
 k_C(i,j,k,l)=K_{4,H}(i,j,k,l)
       -\mathbf1_{\{i,j,k,l\in D\}}K_{4,D}(i,j,k,l),
 \qquad K_4=-\kappa_4 .
 \tag{DL10}
\]

Both kernels are entrywise nonnegative by GKS and the adopted fourth-order comparison. Polarizing the four formal \(f\)-slots in DL5 gives

\[
 \begin{split}
 \kappa_{6,H}(\sigma_a,\sigma_b,\sigma_i,\sigma_j,\sigma_k,\sigma_l)
 =G_H(a,b)E_H^{ab,\varnothing}\bigl[
 4\{d_C(i,j)d_C(k,l)+d_C(i,k)d_C(j,l)+d_C(i,l)d_C(j,k)\}
                  +2k_C(i,j,k,l)\bigr].
 \end{split}
 \tag{DL11}
\]

Indeed each of the three products contracts against \(f_if_jf_kf_l\) to \(\Delta_C^2\); the last term contracts to \(\mathscr K_C\). Introducing four independent formal variables also proves the coefficient statement when their physical locations coincide. Thus every repeated-label pattern is retained. This establishes entrywise nonnegativity at this sixth order directly from the named inputs; no general higher-Ursell monotonicity or literature-wide priority is claimed.

### Finite majorants

The even fourth moment decreases when vertices and their source coefficients are removed. Hence

\[
 \begin{split}
 0\le\mathscr K_C
 &=3(V^2-V_D^2)-(E_HX_f^4-E_DX_{f_D}^4)\\
 &\le3(V^2-V_D^2)=6V\Delta_C-3\Delta_C^2.
 \end{split}
 \tag{DL12}
\]

DL5 consequently gives both convenient bounds

\[
 \begin{split}
 0\le\kappa_6(a,b,f^4)&\le16G_H(a,b)V^2,\\
 \kappa_6(a,b,f^4)
 &\le G_H(a,b)E[6\Delta_C^2+12V\Delta_C]
 \le18VG_H(a,b)E\Delta_C.
 \end{split}
 \tag{DL13}
\]

The first uses \(\Delta_C\le V\) and \(\mathscr K_C\le K\le2V^2\); the second uses DL12. These will dominate the true infinite susceptibility row.

## 3. Same-profile source contraction and Lee--Yang control

This section has a different, explicitly normalized probability law. Sample ordered marks with prior

\[
 \pi_f(a,b)=\frac{f_af_bG_H(a,b)}V,
 \tag{DL14}
\]

then the same actual sourced current and independent vacuum. Denote the resulting probability by \(Q_f\), omitting zero-weight sectors. Summing DL5 against \(f_af_b\) gives

\[
 \boxed{\quad
 \kappa_{6,H}(X_f)=12V E_{Q_f}\Delta_C^2
                                  +2V E_{Q_f}\mathscr K_C .
 \quad}
 \tag{DL15}
\]

Set

\[
 \delta=\frac K{2V^2},\qquad x(C)=\frac{\Delta_C}V,\qquad
 k(C)=\frac{\mathscr K_C}{2V^2}.
 \tag{DL16}
\]

Here \(0<\delta\le1\): raw fourth comparison with isolated spins gives \(K\ge2\sum_x f_x^4>0\), and \(E X_f^4\ge V^2\). The credited first-moment identity is \(E_{Q_f}x=\delta\).

The positive-source Lee--Yang product used in LNR1 gives, with zeros counted with multiplicity,

\[
 L_H(tf)=\prod_j(1+a_jt^2),\qquad a_j\ge0,\qquad
 V=2\sum_j a_j,\quad K=12\sum_j a_j^2,\quad
 \kappa_{6,H}(X_f)=240\sum_j a_j^3.
 \tag{DL17}
\]

Even on a finite spin graph the product need not have finitely many factors. Its near-zero expansion and finite power sums are the adopted product contract. If some source coefficients vanish, add a positive constant on this fixed graph and pass the finite moments as it tends to zero. Since \(\sup_j a_j\le(\sum_j a_j^2)^{1/2}\),

\[
 0\le\kappa_{6,H}(X_f)
 \le240\left(\frac K{12}\right)^{3/2}
 =\frac{10}{\sqrt3}K^{3/2}.
 \tag{DL18}
\]

This is a scalar consequence of the old product, not a new Lee--Yang theorem. No optimality over finite Ising graphs is claimed for the constant.

**Theorem 2.** Let \(c_6=5\sqrt6/9\). In precisely the probability \(Q_f\),

\[
 \boxed{\quad
 E_{Q_f}x^2+\frac13 E_{Q_f}k
       =\frac{\kappa_{6,H}(X_f)}{12V^3}
       \le c_6\delta^{3/2}.
 \quad}
 \tag{DL19}
\]

In particular,

\[
 E_{Q_f}x^2\le c_6\delta^{3/2},\qquad
 E_{Q_f}\frac{K-K_D}K\le3c_6\sqrt\delta,
 \tag{DL20}
\]
\[
 E_{Q_f}(K_D/K)\ge\max\{0,1-3c_6\sqrt\delta\}.
 \tag{DL21}
\]

The latter is relative fourth-deficit retention in the genuine induced hole. Both nonnegative terms in DL19 share a single budget. Discarding the fourth-deficit difference gives only a weaker consequence, not an identity for the square alone.

For \(0<\theta<1\) and \(u>0\), elementary Cauchy--Schwarz and Markov give

\[
 Q_f(x>\theta\delta)\ge\frac{(1-\theta)^2}{c_6}\sqrt\delta,
 \qquad
 Q_f(x\ge u\sqrt\delta)\le\frac{c_6}{u^2}\sqrt\delta.
 \tag{DL22}
\]

For the first bound, \(E[x\mathbf1_{\{x>\theta\delta\}}]\ge(1-\theta)\delta\), whose square is at most \(Q_f(x>\theta\delta)E x^2\). The second is Markov for \(x^2\). These probabilities are in the displayed original source law. They neither determine the complete loss distribution nor estimate the root-susceptibility prior.

## 4. Fixed-source infinite-volume passage

### Strictly subcritical original lattice

Fix \(0<\beta<\beta_c\), marks \(a,b\), and nonzero \(f\ge0\) in \(\ell^1(\mathbb Z^3)\). Exhaust by genuine free cubes \(H_n\), restricting the complete fixed source. Let \(W=\|f\|_1\). Source variables in the original graph and every induced hole are bounded in absolute value by \(W\).

EFNR18--20 construct the actual fixed-source integer currents and prove total variation convergence of the complete positive-union component vertex set. This keeps all count-zero cuts and positive even counts and uses finite susceptibility only at the fixed \(\beta\). It applies to each fixed pair here, including \(a=b\). No bound uniform as the marks move or \(\beta\uparrow\beta_c\) is taken from it.

For a fixed finite \(C\), free GKS exhaustion gives every original and induced-hole spin-product expectation. The expansion of \(X_f^p\) has summable ordered-mark majorant \(\prod_{r=1}^p f_{x_r}\), for each fixed \(p\le6\). All these moments thus converge, giving \(V_{H_n}\to V_\beta\), \(K_{H_n}\to K_\beta\), and

\[
 \Delta_{H_n,C}\longrightarrow\Delta_{\beta,C},\qquad
 \mathscr K_{H_n,C}\longrightarrow
   \mathscr K_{\beta,C}:=K_\beta-K_{\beta,\mathbb Z^3\setminus C}.
 \tag{DL23}
\]

There is no hole-uniqueness premise: the specified hole law is its free limit. Signs and DL12 pass from finite graphs. The common bounds are
\(0\le\Delta_{H_n,C}^2\le W^4\) and
\(0\le\mathscr K_{H_n,C}\le2W^4\).
Restrict to a finite collection of whole component sets carrying all but an arbitrarily small limiting probability. Use DL23 there and total variation for their probabilities, then bound the complement by these constants. Both component expectations in DL5 converge. The spin cumulant converges as its finite polynomial in moments. This proves DL5, DL9 and DL13 in the infinite state without differentiating an infinite partition function.

The source mixture also passes. Its pair prior has positive normalizer \(V_\beta\ge\sum_x f_x^2>0\), and converges in total variation on ordered pairs by summable numerators and the converging normalizer. Restrict to finitely many source pairs, use their whole-component convergence, and then bound the mark tail by \(W^4\) for \(\Delta_C^2\) and \(2W^4\) for \(\mathscr K_C\). This proves the infinite DL15 and DL19--22. If \(f^{(S)}=f\mathbf1_S\), a useful explicit tail bound is

\[
 |X_f^p-X_{f^{(S)}}^p|
       \le pW^{p-1}\|f-f^{(S)}\|_1,\qquad p\le6.
 \tag{DL24}
\]

It holds for every original or hole spin configuration. The full pair prior is restored when the cutoff is removed; source restriction deletes no edge. In particular, the infinite-volume Lee--Yang estimate is obtained solely by passing the finite inequalities DL18--19 through these convergent second, fourth and sixth moments. No infinite-volume product of zeros, interchange of zero lists, or Gaussian quadratic factor in a limiting Hadamard product is assumed.

### Critical fixed source

The same statements hold at each fixed nonnegative summable source in the prescribed critical free nearest-neighbor state on \(\mathbb Z^3\). Use ND Sections 3--5 for the actual critical count law and total variation convergence of the entire sourced-plus-vacuum component. ND proves component finiteness before this nonlocal passage by P331's reflected-current screen and the common free/torus local critical state. That result is adopted only at its stated fixed-mark scope. DL23--24 then extend the already paid variance passage to the fourth hole deficit and sixth spin moment by the same bounded finite-set argument.

No critical susceptibility row is defined. In particular \(\chi(\beta_c)\) is not inserted into a finite row normalization. The critical DL19--22 apply to the complete Gaussian \(f=w_R\) at each fixed real \(R\ge1\); \(R\) may then vary in the exact identities. This is not a simultaneous growing-box approximation, and supplies no component-exhaustion rate.

## 5. The exact original susceptibility-row budget

Retain LNR's quantities without changing the temperature, source, or normalizations:

\[
 w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,\quad
 W_R=\sum_xw_R(x),\quad C_R=E_cX_R^2,\quad
 \lambda_R=C_R/W_R,\quad
 \beta=\beta_R(s)=\beta_c-\frac{s}{6\lambda_R}\in(0,\beta_c).
 \tag{DL25}
\]

Fix any admissible real \(R\ge1,s>0\). All current, cumulant, and hole quantities in this section are at that same subcritical \(\beta\). Write

\[
 V=E_\beta X_R^2,\quad K=-\kappa_{4,\beta}(X_R),\quad
 \rho=V/C_R\in(0,1],\quad \epsilon=K/(2C_R^2),
\]
\[
 r(C)=\Delta_{\beta,C}(w_R)/C_R,\qquad
 k(C)=\mathscr K_{\beta,C}(w_R)/(2C_R^2).
 \tag{DL26}
\]

Here \(k\) uses the displayed critical denominator, distinguished from the \(V^2\) denominator in DL16. One has \(0\le k\le\epsilon\le\rho^2\) and \(C_R^{-1}\le r\le\rho\); the lower bound retains the root with \(w_R(0)=1\).

Use exactly the original finite measure

\[
 \nu(F)=\frac1{\lambda_R}\sum_yG_\beta(0,y)
         E_\beta^{0y,\varnothing}F(C_0^{12}),\qquad
 D=\nu(1)=\frac{\chi(\beta)}{\lambda_R}.
 \tag{DL27}
\]

The inverse row remains \(\mathcal J=\nu(r^{-1/2})\). Define

\[
 \mathcal S_6(R,s)=\frac1{\lambda_R C_R^2}
       \sum_y\kappa_{6,\beta}
           (\sigma_0,\sigma_y,X_R,X_R,X_R,X_R).
 \tag{DL28}
\]

This is absolutely convergent: DL13 bounds each nonnegative summand by \(16V^2G_\beta(0,y)\), summable at this fixed \(\beta\). For a direct free-cube passage, the same majorant follows from \(V_{H_n}\le V\) and \(G_{H_n}\le G_\beta\). Pass each fixed \(y\) by Section 4, then use dominated summation.

**Theorem 3.** At every fixed admissible pair in DL25,

\[
 \boxed{\quad \mathcal S_6=12\nu(r^2)+4\nu(k).\quad}
 \tag{DL29}
\]

Both terms are nonnegative in the unchanged measure of mass \(D\). The second coefficient is \(2\mathscr K_C/C_R^2=4k(C)\); no \(D,V,\lambda_R\) factor is omitted. In particular,

\[
 \begin{gathered}
 \nu(r^2)\le\mathcal S_6/12,\qquad
 \nu(k)\le\mathcal S_6/4,\qquad
 0\le\mathcal S_6\le16\rho^2D,\\
 \mathcal S_6\le6\nu(r^2)+12\rho\nu(r)
                      \le18\rho\nu(r),\\
 \mathcal S_6\ge12\frac{\nu(r)^2}{D}+4\nu(k).
 \end{gathered}
 \tag{DL30}
\]

The middle line is DL12 in the critical normalization. The last is Cauchy--Schwarz in the actual finite measure, retaining its denominator \(D\).

### A literal small-loss criterion from this budget

Put

\[
 \mu=\nu(r)/D>0,\qquad
 v=\frac{\mathcal S_6-4\nu(k)}{12D}-\mu^2\ge0,\qquad
 \bar v=\frac{\mathcal S_6}{12D}-\mu^2\ge v .
 \tag{DL31}
\]

Here \(v\) is exactly the variance of \(r\) under the probability \(\nu/D\). For \(0<\eta<\mu\), the one-sided variance inequality gives

\[
 \nu(r\le\eta)\le D\frac{v}{v+(\mu-\eta)^2}
        \le D\frac{\bar v}{\bar v+(\mu-\eta)^2}.
 \tag{DL32}
\]

For completeness, let \(Y=r-\mu\) under \(\nu/D\), with mean zero and variance \(v\), and \(a=\mu-\eta>0\). For \(t\ge0\), on \(Y\le-a\), \((Y-t)^2\ge(a+t)^2\); its probability is at most \((v+t^2)/(a+t)^2\). Taking \(t=v/a\) proves the first inequality, and the expression increases in \(v\). This elementary probability conversion has its exact Ising inputs in DL31.

Since \(r^{-1/2}\le\sqrt{C_R}\), splitting at \(\eta\) also gives

\[
 \mathcal J\le\frac D{\sqrt\eta}
      +\sqrt{C_R}\,D\frac{\bar v}{\bar v+(\mu-\eta)^2}.
 \tag{DL33}
\]

Likewise M9's saturated remainder, for \(\epsilon>0\), satisfies

\[
 \mathcal T_R(s)\le D\frac{\bar v}{\bar v+(\mu-\eta)^2}
                       +D e^{-3\eta^2/(2\epsilon)}.
 \tag{DL34}
\]

No uniform smallness of these right sides has been proved. A usable upper estimate needs the actual row mean and its relative variance at a suitable threshold, with the \(D\) and \(\sqrt{C_R}\) factors paid. The same-profile DL19 cannot provide that premise by deleting the endpoint density.

Indeed, under \(Q_{\beta,w_R}\), the probability row \(\nu/D\) has the already credited ND30 density

\[
 p(a,b,n,n^0)=\mathbf1_{\{a=0\}}
                   \frac{V}{\chi(\beta)w_R(b)}.
 \tag{DL35}
\]

It is unbounded in the endpoint. The pure \(\delta\) in DL19 at this coupling is
\(\delta_{\beta,R}=K/(2V^2)=\epsilon/\rho^2\),
not the critical \(\delta_R=-\kappa_{4,c}(X_R)/(2C_R^2)\).
Changing only the observable normalization in DL19 gives

\[
 E_{Q_{\beta,w_R}}r^2\le c_6\frac{\epsilon^{3/2}}\rho,\qquad
 E_{Q_{\beta,w_R}}k\le3c_6\frac{\epsilon^{3/2}}\rho.
 \tag{DL36}
\]

The probability remains \(Q_{\beta,w_R}\), not \(\nu/D\). The adopted raw comparison \(\epsilon\le\delta_R\) does not remove \(p,D,\rho\).

## 6. Deduplication, direct inputs, and remaining scope

For \(a=b=z\), put \(F_z=E X_f\sigma_z\), \(q_z=-\kappa_4(\sigma_z,X_f,X_f,X_f)\), and \(\Gamma_z=E_z^{00}\Delta_C^2\). The finite expansion \(m_z(tf)=F_zt-q_zt^3/6+O(t^5)\) and \(\operatorname{Var}_{tf}\sigma_z=1-m_z(tf)^2\) give \(\kappa_6(z,z,f^4)=8F_zq_z\). Thus DL5 reads

\[
 E_z^{00}(K-K_D)=4F_zq_z-6\Gamma_z.
 \tag{DL37}
\]

SB6--7 already identify this expression with \(2T_z\), the cleared collision mass. This special case is credited, rather than newly claimed double-vacuum square-loss calibration. BA's degree-six polynomial applies a fresh double-vacuum deletion generator in each induced graph and averages two root weights. DL29 instead has one sourced-plus-vacuum component and the original susceptibility endpoint prior. It supplies no sign for BA's remaining averaged generator.

Three similarly named older manuscripts were then freshly retrieved by their exact actual blobs and read in full. QL expands the actual Gaussian-channel likelihood \(\Xi_C(t)=\int(p'_t)^2/p_t\,d\gamma\), obtaining a fourth-order Hermite coefficient from fourth cumulants; QL10 expressly needs no sixth moment, and QL15 distinguishes the later order where one can first occur. ED bounds the Hilbert--Schmidt square of the weighted fourth-cumulant deletion tensor and its initial observation-channel production. Their source-pair prior and Gaussian observation rates are not inserted into DL25--29. The signed-cumulant response manuscript treats the fourth Binder deficit's centered source-weight score covariance and its Gaussian-dilation relative-spread reduction, not the fourth field derivative of the full-hole ratio producing a sixth spin cumulant. These full readings found no duplicate of the present DL5, DL15, or DL29; this is a bounded repository comparison, not a general novelty claim.

These complete repository mathematical bodies were read for this formation task; their whole reading is not a new independent review of their external ancestry.

| Direct source | Used scope and bounded comparison |
| --- | --- |
| [EFNR](https://github.com/TheorySwampland/ising-model/blob/e4236609a078861347aefa98b074bdb254950c81/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/exterior-field-normalizer-loss-and-subcritical-response.md), actual blob 33db3c7b16e49cdc48149081f70bf2f6e1fd7d93 | Complete main body. Full loss, actual ratio, and fixed-subcritical component passage in EFNR3--4, 14, 18--24. Its first-moment identity stays credited. |
| [LNR](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/log-normalizer-inverse-deletion-loss.md), actual blob cb700ef91476b08e23c8a2c00dae50aa509c39f6 | Complete main body. Adopted finite positive-source product and exact original row conventions. No new proof of its primary Lee--Yang theorem. |
| [M](https://github.com/TheorySwampland/ising-model/blob/80e2969926265851f53d26d7af094d17e7e9d9b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/monotone-magnetic-loss-envelope.md) and [D](https://github.com/TheorySwampland/ising-model/blob/80e2969926265851f53d26d7af094d17e7e9d9b9/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/magnetic-small-loss-and-vertex-envelope.md) | Both complete main bodies. Actual small-loss and inverse-row requirements. DL34 is the elementary insertion of DL32 into M12. |
| [ND](https://github.com/TheorySwampland/ising-model/blob/dc6a6f516a9ce0f60e74960741ea5f6bef78e5cb/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/source-averaged-component-deletion-loss.md) | Complete main body. Critical whole-component finiteness and fixed-source passage in Sections 3--5; explicit measure change in ND30. Its native/bare first-mean bridge is not an inverse-moment input. |
| [SB, “Clock monotonicity and the remaining variance-loss budget”](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/collision-mass-vacuum-square-remainder.md), actual blob 858e202d49151814556553d45359d31920710184 | Complete published blob freshly retrieved and read; the immutable path and exact blob identify the source. Section 2 reconstructs the fourth-deficit comparison; SB6--7 identify DL37's old repeated-pair specialization. The blob is the exact reading identifier. |
| [BA](https://github.com/TheorySwampland/ising-model/blob/070dcdf05c3784093e896738009e50a0c6670f56/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/averaged-vacuum-loss-calibration.md) | Complete main body, including appended Section 7. Its generator and finite calibration concern different observables. No old driver or output was executed or adopted as a proof here. |
| [QL, work/quartic-actual-deletion-likelihood-coefficient.md](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/quartic-actual-deletion-likelihood-coefficient.md), actual blob 27cd180dd4a2bb95f39571e3319a020af634d08c, 20,613 B /223 LF | Complete exact blob freshly read. QL10--15 concern finite Gaussian-output likelihood coefficients. Bounded deduplication only. |
| [ED, work/fourth-cumulant-deletion-difference-bound.md](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fourth-cumulant-deletion-difference-bound.md), actual blob 7c643681a59e23402ec7e63d1f915867ab496899, 20,069 B /234 LF | Complete exact blob freshly read. ED3, ED12, ED18 concern tensor-square bounds and initial observation-channel production. Its four-state fourth-order comparison is compatible with the separately adopted SB input; no all-order comparison is imported. |
| [work/signed-cumulant-current-response.md](https://github.com/TheorySwampland/ising-model/blob/c233313bef7baded9e03d888087008d5cdd4dbed/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/signed-cumulant-current-response.md), actual blob fafd932a14bc0fdf3802e24edbad2d1cff3b8357, 17,387 B /540 LF | Complete exact blob freshly read. Equations 3.2--3.4 and 5.8--5.9 concern the fourth standardized source response and Gaussian relative spread, a distinct observable. Bounded deduplication only. |

The exact EFNR and LNR objects just identified were fetched again at the displayed immutable commits. Their only difference from the earlier completely read local copies was one extra trailing blank line in each local copy; their mathematical bodies agree. Those exact published copies, SB, and the three comparison objects were retained beside the author manuscript for the completed review; the immutable published links and blobs identify the same bodies here. The formation author also read the DSS successor checkpoint to distinguish its averaged fourth-kernel positivity from an event-conditioned claim; that manuscript and DSS's external theorem are not inputs to DL5--37. A bounded web lookup for possible deletion interlacing and current-size tail results supplied no theorem adopted here.

All current counts are genuine factorial-law counts, all removed graphs are induced free graphs, and every infinite limit fixes the source and coupling first. The sixth budget strengthens the exact actual observables but has not estimated the original susceptibility-row variance sufficiently for DL33 or DL34 to close the magnetic argument. No positive Binder floor, fixed normalization exponent, full-law uniqueness, non-Gaussianity, OS package, or Möbius/SCT covariance has been proved. No mathematical program, current cutoff, numerical graph search, simulation, or formal checker was used; file operations recover sources and preserve text.
