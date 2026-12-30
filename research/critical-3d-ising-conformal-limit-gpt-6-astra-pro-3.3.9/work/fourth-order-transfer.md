# Linear fourth-order transfer and fixed-geometry zero certificates

**Unit:** Ising 3.3.9. **Batch:** 07. **Author:** root. **Date:** 2026-10-09 UTC. The [complete original problem](../input/problem.md) remains open. The proof and attribution below are to be read with the separate nonauthor review, once available.

The new ingredient adopted in this batch is Defect's self-contained finite four-state clock proof of fourth-Ursell coupling monotonicity. It is not a new theorem of this unit. Combining that result with ordinary GKS and the already proved physical variance comparison gives a linear fourth-order error, and transfers a finite positive fourth deficit multiplicatively. In particular the depth needed for a scalar Lee–Yang amplitude certificate no longer has to increase with its normalized zero radius. A positive plateau argument also permits a fixed macroscopic free patch, with a smaller but scale-independent variance fraction.

These are transfer theorems. No bounded first zero or positive limiting fourth amplitude for growing three-dimensional boxes is proved here. The raw first-zero order and a general-order cumulant order are not used or adopted.

## 1. The exact finite input and its independent reconstruction

The source is Defect, [signed-energy-product.md](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md), blob `4b31d0e121b4678328a042b8ca4518afc62bb4b0`, especially equations (2)–(16). Its [written review](https://github.com/TheorySwampland/ising-model/blob/c70b75741b7c07cd559acbfcfb434bf24c40c240/research/critical-3d-ising-conformal-limit-defect/msg/signed-energy-product-review.md), blob `ea7d2b39e8d9b95ac7eef359b0dc595babf773ef`, was also read completely. Root and `cycle_remainder` separately reconstructed the finite proof in this batch. The infinite signed-state uniqueness and conditioned-current phase corollaries in that source are not premises here.

On a finite vertex set, with zero field and free boundary, let the pair coefficients obey
\[
0\le J_e^-\le J_e^+<\infty.
\]
Edges absent from a graph have coefficient zero. Write
\[
U_J(x_1,x_2,x_3,x_4)
=E_J\prod_{i=1}^4\sigma_{x_i}
-\sum_{\pi\in\mathcal P_2(4)}
       \prod_{\{i,j\}\in\pi}G_J(x_i,x_j).
\]
There are three pairings in \(\mathcal P_2(4)\). Repeated vertices are retained, with their usual spin products. The adopted result is
\[
\boxed{0\le -U_{J^-}(x_1,x_2,x_3,x_4)
                 \le -U_{J^+}(x_1,x_2,x_3,x_4).}
\tag{FT1}
\]

For completeness, the essential finite proof is reproduced with the same credit. For independent uniform \(\theta,\phi\in(\mathbb Z/4\mathbb Z)^V\), regard their coordinates as multiples of \(\pi/2\) and put \(f_q(\theta)=\cos(q\cdot\theta)\). For arbitrary integer charges, repetitions and choices of signs,
\[
E\prod_{j=1}^m[f_{q_j}(\theta)+\varepsilon_jf_{q_j}(\phi)]\ge0.
\tag{FT2}
\]
Indeed sample \(a,b\in(\mathbb Z/8\mathbb Z)^V\) uniformly with equal coordinate parities, and set \(\theta=\pi(a+b)/4\), \(\phi=\pi(a-b)/4\). At each vertex the domain has 32 points, the target has 16 points, and each fiber has exactly two points. This gives the required independent uniform pair. If there are \(r\) differences, the trigonometric sum/difference formulas turn the expectation into
\[
\frac{2^m(-1)^r}{32^{|V|}}
\sum_{p\in\{0,1\}^V}
\left(\sum_{a\equiv p\ (2)}
 \prod_{\varepsilon_j=1}\cos(\pi q_j\cdot a/4)
 \prod_{\varepsilon_j=-1}\sin(\pi q_j\cdot a/4)\right)^2.
\tag{FT3}
\]
For even \(r\) this is nonnegative. For odd \(r\), inversion within each parity class makes every inner sum zero.

The clock Gibbs density is proportional to
\(\exp(2\sum_eJ_e\cos(\theta_{e_-}-\theta_{e_+}))\).
In the product of its \(J^+\) and \(J^-\) measures, decompose the exponent using the nonnegative coefficients \(J_e^++J_e^-\) and \(J_e^+-J_e^-\). Inserting a target sum or difference and expanding the exponential gives nonnegative integrated terms by FT2. The normalizer is the mixed product \(\mathcal Z_{J^+}\mathcal Z_{J^-}>0\). Thus every real character has ordered expectation, and its expectation at nonnegative coefficients is nonnegative (apply the same comparison against zero coefficients).

Two independent Ising replicas are exactly this clock law under
\[
e^{i\theta_x}=
\frac{\sigma_x+\tau_x}{2}+i\frac{\tau_x-\sigma_x}{2},
\qquad
2\cos(\theta_x-\theta_y)=\sigma_x\sigma_y+\tau_x\tau_y.
\tag{FT4}
\]
Expanding the real character with charge \(\sum_{i=1}^4\mathbf1_{x_i}\) gives
\[
\left\langle\cos\left(\sum_{i=1}^4\theta_{x_i}\right)\right\rangle_J^{\rm clk}
=-\tfrac12 U_J(x_1,x_2,x_3,x_4).
\tag{FT5}
\]
This identity is algebraic even when labels coincide. Ordered character expectations prove FT1. Every series is absolutely convergent on a finite spin space. No order of a current connectivity event is inferred.

## 2. A fourth-order interval controlled only by the second-order change

Let \(w\ge0\) be a nonzero source on the common vertex set. Put
\[
M=\sum_xw_x\sigma_x,\quad
v=E_-M^2>0,\quad V=E_+M^2,\quad q=v/V\in(0,1],
\]
\[
D_\pm=-\kappa_{4,\pm}(M),\qquad
K_-=D_-/v^2,\quad K_+=D_+/V^2.
\tag{FT6}
\]
Here \(q\) is a variance ratio, not a current law or FK parameter. Both models use their own variance in \(K_\pm\).

FT1, contracted against four copies of the same nonnegative source, gives \(D_+\ge D_-\). Ordinary GKS gives \(E_+M^4\ge E_-M^4\): expand the source sum, reduce any repeated spin labels, and use the monotonicity of every even spin product. Since
\[
D_+-D_-=3(V^2-v^2)-(E_+M^4-E_-M^4),
\]
the two nonnegative fourth-order changes satisfy the exact budget
\[
\boxed{
0\le D_+-D_-\le3(V^2-v^2),\qquad
0\le E_+M^4-E_-M^4\le3(V^2-v^2).
}
\tag{FT7}
\]
Dividing the first interval by \(V^2\) proves
\[
\boxed{q^2K_-\le K_+
       \le q^2K_-+3(1-q^2).}
\tag{FT8}
\]
The Lebowitz sign and Jensen give \(0\le K_\pm\le2\). In particular
\[
-(1-q^2)K_-\le K_+-K_-
                       \le(1-q^2)(3-K_-),
\]
\[
\boxed{|K_+-K_-|\le\min\{2,3(1-q^2)\}
                           \le6(1-q).}
\tag{FT9}
\]
No monotonicity of the separately normalized \(K\) is asserted. FT8, rather than a false normalized order, is the useful comparison.

The same statements hold if the smaller source is \(0\le w^-\le w^+\), with \(M_\pm\), \(v,V\) formed from their respective sources. The normalized formulas require \(v>0\), equivalently a nonzero smaller source. The unnormalized FT7 remains valid at complete source extinction, with \(v=D_-=E_-M_-^4=0\). First increase coefficients at fixed \(w^-\), then increase source weights. Both \(-U_J\) and the even raw spin correlations have nonnegative coefficients in those source polynomials. This proves the two monotonicities and the same identity FT7. Isolated extra vertices can therefore be assigned zero smaller-source weight without changing its law.

There is also a mixed version. For four nonnegative sources, let \(C_{ij}^\pm=E_\pm M_iM_j\), \(A_\pm=E_\pm M_1M_2M_3M_4\), and
\[
P_\pm=\sum_{\pi\in\mathcal P_2(4)}
                  \prod_{\{i,j\}\in\pi}C_{ij}^\pm,
\qquad \mathcal D_\pm=P_\pm-A_\pm.
\]
Exactly the same argument gives
\[
\boxed{0\le\mathcal D_+-\mathcal D_-\le P_+-P_-,\qquad
       0\le A_+-A_-\le P_+-P_-.}
\tag{FT10}
\]
The sources may overlap. If instead the four sources \(b_i\) have arbitrary real signs, with \(|b_i(x)|\le c_iw(x)\), take absolute values in the coefficientwise nonnegative difference tensors. This gives
\[
\boxed{
|\kappa_{4,+}(M_{b_1},\ldots,M_{b_4})
 -\kappa_{4,-}(M_{b_1},\ldots,M_{b_4})|
\le3\Big(\prod_i c_i\Big)(V^2-v^2),
}
\tag{FT11}
\]
and the identical bound for the difference of the raw mixed fourth moments. FT11 uses one common positive reference envelope and one common normalization if it is divided by a variance. It does not silently normalize four distinct probes separately.

## 3. Passage to the specified state and the improved physical errors

Fix \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), nonzero, and let \(N\) be real. Keep
\[
w_N(x)=f(x/N),\quad M_N=\sum_xw_N(x)\sigma_x,
\quad V_N=E_{\mu_{\beta_c}^{\rm f}}M_N^2.
\tag{FT12}
\]
For sufficiently large \(N\), the source is nonzero and finite. In a genuine finite free box containing it, let \(v_{N,R}\) and \(K_{N,R}^{\rm f}\) use exactly the same weights and coupling \(\beta_c\).

To compare with the original state, first hold \(N,R\) fixed, pad the smaller model by isolated vertices inside a larger free box, and apply FT7–FT11 there. Then exhaust the lattice by these larger boxes. All source observables are bounded functions of finitely many spins. Their moments converge by the definition of the prescribed free state, so every displayed inequality passes to the limit. This argument requires no infinite-volume clock or random-current construction. Only after this passage does \(N\) vary.

Use the already proved constants from [boundary-scale.md](boundary-scale.md), BS2 and BS16–BS19:
\[
d_{N,R}=1-v_{N,R}/V_N\le C_fN/R,
\quad N\ge N_f\text{ real},\quad R\ge L_fN\text{ integer}.
\tag{FT13}
\]
Equations FT8–FT9 now give
\[
\boxed{
(1-d_{N,R})^2 K_{N,R}^{\rm f}\le K_N,
\qquad
|K_N-K_{N,R}^{\rm f}|\le\min\{2,6C_fN/R\}.
}
\tag{FT14}
\]
Thus the fourth-deficit error in the actual free-box comparison is linear in \(N/R\). This strengthens the earlier valid \(\Psi(d)=12d[1+\log(2/d)]\) bound for this ordered pair of Ising models. It does not improve an arbitrary martingale-coupled pair of laws, or the fourth-moment error of deleting chosen physical FK colors: those operations need not be an ordered Ising coupling change.

For four fixed real compactly supported smooth probes, choose a common nonnegative smooth compact envelope \(f\), with \(|f_i|\le f\). Then FT11 divided by \(V_N(f)^2\) gives an \(O_f(N/R)\) bound for the raw mixed fourth moment and connected fourth tensor in this common normalization. This is a four-point statement; no new all-order moment modulus is asserted.

The same finite comparison applies to the actual thermal schedule already studied in [thermal-scale.md](thermal-scale.md), TS1–TS5. With
\[
s_N(\beta)=(\beta_c-\beta)\chi_{\lceil N\rceil},
\qquad0\le\beta\le\beta_c,
\]
that manuscript proves
\[
1-\frac{v_{N,R}(\beta)}{V_N}
\le\min\{1,C_f[N/R+s_N(\beta)R/N]\},
\]
and \(1-V_N(\beta)/V_N\le\min\{1,C_f\sqrt{s_N(\beta)}\}\).
Consequently, with each law's own variance,
\[
\boxed{
|K_N-K_{N,R}^{\rm f}(\beta)|
\le\min\{2,6C_f[N/R+s_N(\beta)R/N]\},
}
\]
\[
\boxed{|K_N-K_N(\beta)|
\le\min\{2,6C_f\sqrt{s_N(\beta)}\}.}
\tag{FT15}
\]
The constants may be enlarged to match the predecessor's common constants. This reuses its independently proved susceptibility-scale window; it does not prove a thermal critical exponent or a positive deficit in that window.

## 4. A first-zero certificate at depth independent of its radius

For either finite positive-source law, or the original state at one fixed finite positive source, the previously adopted Lee–Yang product and its moment sums give
\[
L(z)=Ee^{zM/\sqrt{\operatorname{Var}M}}
    =\prod_j(1+z^2/y_j^2),\quad
\sum_j y_j^{-2}=\tfrac12,\quad K=12\sum_jy_j^{-4}.
\tag{FT16}
\]
Zeros are counted with multiplicity. These bounded, nonconstant sources have a first positive imaginary zero. The established implications are
\[
\frac{12}{y_1^4}\le K\le\frac6{y_1^2}.
\tag{FT17}
\]
This is exactly the source-qualified product already used in [zero-boundary-transfer.md](zero-boundary-transfer.md), ZB5–ZB7. A raw magnetic zero \(\rho_1\) is related by \(y_1=\sqrt{\operatorname{Var}M}\rho_1\).

For any ordered finite models and positive sources as in Section 2, FT8 and FT17 imply
\[
\boxed{
y_{1,-}\le T\quad\Longrightarrow\quad
K_+\ge\frac{12q^2}{T^4},\qquad
y_{1,+}\le\frac{T^2}{\sqrt2\,q}.
}
\tag{FT18}
\]
In particular, for the original compact source and its actual finite free box,
\[
\boxed{
y_{1,N,R}^{\rm f}\le T,\quad R/N\ge\max\{L_f,4C_f\}
\quad\Longrightarrow\quad
K_N\ge\frac6{T^4},\qquad y_{1,N}\le T^2.
}
\tag{FT19}
\]
Indeed FT13 gives \(q\ge3/4>1/\sqrt2\). The sharper threshold \(C_f/(1-1/\sqrt2)\) could replace \(4C_f\), but no optimal constant is claimed. Unlike the previous sufficient threshold \(10C_fT^4\log(4T)\), this one is independent of \(T\). The old theorem remains valid as a proof that did not use FT1.

Fix one \(L\ge\max\{L_f,4C_f\}\) and set \(R_N=\lceil LN\rceil\). A bound \(y_{1,N,R_N}^{\rm f}\le T<\infty\) on all sufficiently large real \(N\) would prove \(K_N\ge6/T^4\) on those same scales. A bound only on a specified subset gives only that subset conclusion. FT18 is also pointwise valid with \(T=T_N\); a diverging \(T_N\) does not produce a positive limiting amplitude.

These statements make no claim that raw or normalized first zeros are monotone. Increasing a box changes its variance and need not preserve an assumed numerical bound for its normalized zero. Instead, FT18 transfers the fourth amplitude directly from the box that was actually certified.

## 5. Any fixed macroscopic free patch meeting a positive plateau

The depth condition in FT19 gives explicit constants in terms of the known boundary bound. There is a more flexible qualitative version requiring no large aspect ratio.

Fix \(L>0\) such that some point \(x_0\in(-L,L)^3\) has \(f(x_0)>0\). In the genuine critical free box
\(H_N=\Lambda_{\lceil LN\rceil}\), use the restricted original source
\[
M_{N,L}^{\rm patch}=\sum_{x\in H_N}f(x/N)\sigma_x,
\quad v_{N,L}^{\rm patch}=E_{H_N}^{\rm f}(M_{N,L}^{\rm patch})^2.
\tag{FT20}
\]
The original target probe remains \(f\). If this box contains its whole support, FT20 is simply the same source in a smaller free box. Otherwise the restriction is explicitly part of the auxiliary finite certificate.

**Patch variance lemma.** There exist \(q_{f,L}>0\) and \(N_{f,L}<\infty\), independent of \(N\), such that
\[
\boxed{q_{f,L}\le v_{N,L}^{\rm patch}/V_N\le1
       \qquad(N\ge N_{f,L}\text{ real}).}
\tag{FT21}
\]

**Proof.** By continuity choose \(b>0\) and a fixed \(d>0\) so that \(f\ge b\) on \(x_0+[-2d,2d]^3\), and this cube lies in \((-L,L)^3\). Fix once a nonzero \(g\in C_c^\infty((-1,1)^3)\), \(0\le g\le1\), with a positive plateau. The already proved BS18 and BS2 for this fixed probe give constants \(a_g>0\) and \(A_g<\infty\) such that its variance in a centered free cube of radius \(\lceil A_gs\rceil\) is at least
\(a_gs^3\chi_{\lceil s\rceil}\) for every sufficiently large real \(s\). For example choose \(A_g\ge\max\{1,L_g,2C_g\}\), retaining at least half the infinite variance.

Choose a fixed \(0<\alpha<1/2\) sufficiently small that \(A_g\alpha<d/2\), and put \(s=\alpha N\). Let \(z_N\in\mathbb Z^3\) be a coordinatewise nearest integer to \(Nx_0\). For all sufficiently large real \(N\),
\[
B_N=z_N+\Lambda_{\lceil A_gs\rceil}\subset H_N,
\qquad
u_N(x)=b\,g((x-z_N)/s)\le f(x/N)\mathbf1_{H_N}(x).
\tag{FT22}
\]
All rounding errors are bounded by constants while the margins have order \(N\). The shift \(z_N\) is an integer, so translation of the finite and infinite models here is exact. No noninteger translation symmetry is assumed.

Ferromagnetic domain and source monotonicity for the variance imply
\[
v_{N,L}^{\rm patch}\ge V_{B_N}^{\rm f}(u_N)
             \ge a_gb^2s^3\chi_{\lceil s\rceil}.
\]
For \(N\) large enough, \(1\le\lceil s\rceil\le\lceil N\rceil\). The already adopted sliding inequality BS16 gives
\[
\chi_{\lceil s\rceil}
\ge C_{\rm IR}^{-1}
 \frac{\lceil s\rceil^2}{\lceil N\rceil^2}\chi_{\lceil N\rceil}
\ge\frac{\alpha^2}{4C_{\rm IR}}\chi_{\lceil N\rceil}.
\tag{FT23}
\]
On the other hand BS18 gives \(V_N\le C_{\rm var}(f)N^3\chi_{\lceil N\rceil}\). Their ratio is at least
\(a_gb^2\alpha^5/[4C_{\rm IR}C_{\rm var}(f)]\).
Reduce this constant to at most one if necessary. The upper bound in FT21 is ordinary domain and positive-source comparison. This proves the lemma on the full real scale. \(\square\)

Apply FT8 to the smaller source in FT20 and then use the fixed-source exhaustion from Section 3. If its own variance-normalized first zero satisfies \(y_{1,N,L}^{\rm patch}\le T_N\), then
\[
\boxed{
K_N\ge q_{f,L}^{2}K_{N,L}^{\rm patch}
       \ge\frac{12q_{f,L}^{2}}{T_N^4},
\qquad
y_{1,N}\le\frac{T_N^2}{\sqrt2\,q_{f,L}}.
}
\tag{FT24}
\]
The patch, its coupling, and the truncated source are all actual finite Ising data. No normalization is re-tuned during the comparison. The constant may be small and has not been numerically evaluated; its positivity is proved independently of a Binder or zero bound.

Consequently any uniform finite-zero certificate on a fixed such macroscopic free patch would suffice for the original positive probe. There is no remaining requirement to enlarge that patch until its own function \(T(L)\) obeys the old depth-versus-zero inequality. What is still missing is the finite-zero certificate on the chosen patch itself.

## 6. Actual real-field response also transfers on a fixed geometry

For either model, put \(X=M/\sqrt{\operatorname{Var}M}\) and define its actual normalized-field response by
\[
m(t)=\frac{d}{dt}\log Ee^{tX},\qquad
\Delta(t)=t-m(t),\qquad S(t)=1-m'(t)=1-\operatorname{Var}_t(X).
\]
The tilt is exactly \(e^{tX}/Ee^{tX}\); its lattice magnetic coefficient at site \(x\) is \(t w_x/\sqrt{\operatorname{Var}M}\). Each compared model keeps this own-variance convention. In FT16 put \(\theta_j=y_j^{-2}\), so \(0<\theta_j\le1/2\). Logarithmic differentiation of the convergent positive product gives, for every real \(t>0\),
\[
\Delta(t)=2t^3\sum_j\frac{\theta_j^2}{1+t^2\theta_j},\qquad
S(t)=2t^2\sum_j\theta_j^2
                  \frac{3+t^2\theta_j}{(1+t^2\theta_j)^2}.
\tag{FT25}
\]
The nonnegative sums and \(\sum\theta_j<\infty\) justify the differentiations on compact real intervals. The first kernel decreases in \(\theta_j\); the second scalar kernel \((3+u)/(1+u)^2\) has derivative \(-(5+u)/(1+u)^3<0\). Therefore
\[
\frac{t^3K}{6(1+t^2/2)}\le\Delta(t)\le\frac{t^3K}{6},
\qquad
\frac{t^2K}{6}\frac{3+t^2/2}{(1+t^2/2)^2}
       \le S(t)\le\frac{t^2K}{2}.
\tag{FT26}
\]
Combining only these brackets with FT8 gives the finite-to-larger-model response comparisons
\[
\boxed{
\Delta_+(t)\ge\frac{q^2}{1+t^2/2}\Delta_-(t),\qquad
S_+(t)\ge q^2\frac{3+t^2/2}{3(1+t^2/2)^2}S_-(t).
}
\tag{FT27}
\]
They use the same numerical normalized field \(t\), not the same raw field coefficient. The fixed-source passage and the patch comparison above apply unchanged.

For example, an actual finite-patch estimate \(m_-(t)\le(1-\varepsilon)t\) at one fixed \(t>0\), with \(\varepsilon>0\), would give
\(K_N\ge6q_{f,L}^2\varepsilon/t^2\). An actual suppression \(S_-(t)\ge\varepsilon\) would give \(K_N\ge2q_{f,L}^2\varepsilon/t^2\). Neither estimate is proved for the growing original patches. FT27 transfers such a nonlinear response without requiring its margin to exceed an additive boundary error.

## 7. Scope and continuation

The main additions are FT7–FT15, the zero transfer FT18–FT19 with its improved geometric requirement, the patch variance/certificate FT21–FT24, and the actual response transfer FT27. The elementary Lee–Yang brackets FT25–FT26 are reproduced as previously available positive-source algebra, not claimed as a new magnetic mechanism. The inputs are the newly adopted, separately checked Defect finite theorem, ordinary finite GKS, the already reviewed BS variance/sliding estimates, the previously source-qualified Lee–Yang sums, and the already proved TS thermal window. A claim about the historical novelty of the finite clock theorem or its original Ginibre ancestor is neither needed nor made.

No old numerical checker was rerun. The clock proof, variance-ratio algebra, positive-plateau extraction and finite-source limit passage are analytic. The standard spin moment identities include all repeated labels, so a coincident-source exception is unnecessary.

The new order concerns coupling-comparable zero-field Ising models and nonnegative source polynomials. It must not be substituted for monotonicity of a marked-current law, random deletion event, conditional mixed-sign boundary measure, or a fourth-order tensor at nonzero field. It also does not supply the missing residual variance compensation in a physical FK cluster representation.

The fixed original pure-power normalization, full real-mesh field law without subsequences, all Schwartz mixed moments, non-Gaussian amplitude, OS axioms and clustering, smooth separated kernels and complete Möbius covariance remain unproved. The next direct use of FT24 would be an actual growing-free-box zero or positive-fourth-amplitude input at one fixed geometry; no such input is asserted in this note.
