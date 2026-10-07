# Spatial folding gives a summable straight-line response

Research date: 2026-10-08. This note proves a product-propagator bound for the actual critical straight twist vector. It avoids the global partition-function loss of [the signed independent-replica comparison](signed-replica-response.md) by folding the two spatial halves into identical ferromagnetic layers. The remaining frustration is an on-site coupling between those layers and becomes a modular field for their allocation variable.

Write \(\beta=\beta_c\), \(v=\sinh(2\beta_c)/q\), with the positive bulge normalization \(q\) of [vector-response.md](vector-response.md). Let \(G_c\) be the critical ferromagnetic bulk spin two-point function and \(K_{\rm IR}\) the constant in the proved bound \(G_c(z)\le K_{\rm IR}/(1\vee\|z\|_\infty)\). The main result is

\[
\boxed{\quad
0\le C(n)\le v^2\big[G_c(0,0,n)^2+G_c(0,1,n)^2\big]
\le\frac{2K_{\rm IR}^2v^2}{n^2},\qquad n\ge1.
\quad}
\tag{1}
\]

Here \(G_c(a,b,c)\) denotes \(G_c\) at that displacement, not a three-point function. In particular the actual vector susceptibility is finite. The later [clock comparison](signed-energy-product.md) proves the uniform energy product bound for arbitrary signed backgrounds as well. The folding proof here retains its separate allocation positivity and sharper structure for the vector channel.

## Two-layer theorem

Let \(H=(W,E_H)\) be a finite graph. Put a spin \(\sigma_a\) and a spin \(\tau_a\) at each \(a\in W\), with joint probability proportional to

\[
\exp\left[
\sum_{ab\in E_H}J_{ab}(\sigma_a\sigma_b+\tau_a\tau_b)
+\sum_{a\in W}h_a\sigma_a\tau_a
\right],
\qquad J_{ab}\ge0,\quad h_a\in\mathbb R.
\tag{2}
\]

There is no external field linear in either spin. The two layers need not be independent: \(h_a\) is an arbitrary signed on-site interlayer coupling. Define

\[
B_{ab}=\frac{\sigma_a\sigma_b-\tau_a\tau_b}{2},
\qquad L(a,b)=\mathbb E(\sigma_a\sigma_b).
\tag{3}
\]

For four distinct sites \(a,b,c,d\),

\[
\boxed{\quad
\mathbb E B_{ab}=0,\qquad L(a,b)\ge0,
\qquad
0\le\mathbb E(B_{ab}B_{cd})
\le L(a,c)L(b,d)+L(a,d)L(b,c).
\quad}
\tag{4}
\]

The factors \(L\) are normalized correlations in the original two-layer law (2), at the original intralayer couplings \(J\). There is no partition-ratio prefactor. In particular (4) is not a comparison to an unrestricted ferromagnet at \(2J\).

### Allocation law

Set

\[
s_a=(\sigma_a+\tau_a)/2,\qquad
d_a=(\sigma_a-\tau_a)/2,\qquad
A=\{a:s_a\ne0\}.
\]

Substitution in (2) yields

\[
2\sum_{ab\in E_H}J_{ab}(s_as_b+d_ad_b)
+\sum_a h_a(s_a^2-d_a^2).
\tag{5}
\]

Conditional on \(A\), the nonzero \(s\) spins on \(A\) and \(d\) spins on \(A^c\) are independent zero-field ferromagnets, with free boundary on their induced graphs and couplings \(2J\). Thus the allocation probability is proportional to

\[
w(A)=Z_{H[A],2J}\,Z_{H[A^c],2J}
\exp\left(2\sum_{a\in A}h_a\right).
\tag{6}
\]

The omitted factor \(\exp(-\sum_a h_a)\) is independent of \(A\).

The allocation law satisfies the FKG lattice condition for **every** choice of the signs of \(h_a\):

\[
w(A)w(D)\le w(A\cup D)w(A\cap D).
\tag{7}
\]

Here is a proof of the partition-function fact needed for (7). Work on the fixed vertex set \(W\), and let \(\mathcal Z(\theta)\) be its ferromagnetic Ising partition function with edge couplings \(\theta_e\ge0\), allowing zero couplings. GKS gives

\[
\partial_e\log\mathcal Z\ge0,\qquad
\partial_e\partial_f\log\mathcal Z
=\operatorname{Cov}(\sigma_e,\sigma_f)\ge0.
\]

Integrating these mixed derivatives shows that \(\log\mathcal Z\) is supermodular in the vector of edge couplings. For \(\theta_e(A)=2J_e\mathbf1_{e\subset A}\), one has

\[
\theta(A)\wedge\theta(D)=\theta(A\cap D),\qquad
\theta(A)\vee\theta(D)\le\theta(A\cup D).
\]

Monotonicity then gives

\[
\mathcal Z(\theta(A))\mathcal Z(\theta(D))
\le\mathcal Z(\theta(A\cup D))\mathcal Z(\theta(A\cap D)).
\]

Since \(\mathcal Z(\theta(A))=2^{|W|-|A|}Z_{H[A],2J}\), the isolated-spin factors cancel. This proves supermodularity of \(A\mapsto Z_{H[A],2J}\). Apply the same inequality to complements, and multiply the two inequalities. The exponential in (6) is log-modular, even with negative coefficients \(h_a\), and therefore preserves (7). The finite FKG theorem now gives positive association for the allocation variable.

These are ordinary ferromagnetic GKS and FKG ingredients. The duplicated-spin construction and the partition-function lattice argument have a primary antecedent in [Lebowitz, “GHS and other Inequalities,” §2](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/jll.pub_101.pdf). The signed on-site terms here do not enter the ferromagnetic color Hamiltonians; they only multiply the allocation weight by a modular factor.

### Correlation proof

For sites \(a,c\), let

\[
f_{ac}(A)=\mathbf1_{a,c\in A}\,
\langle s_as_c\rangle_{H[A],2J}.
\]

This function is nonnegative and increasing in \(A\). The latter follows by adding vertices as initially isolated spins and then turning on their nonnegative edges, using ferromagnetic correlation monotonicity. The analogous function

\[
g_{bd}(A)=\mathbf1_{b,d\notin A}\,
\langle d_bd_d\rangle_{H[A^c],2J}
\]

is nonnegative and decreasing. Conditional independence and allocation FKG imply

\[
0\le\mathbb E(s_as_c d_bd_d)
=\mathbb E[f_{ac}(A)g_{bd}(A)]
\le\mathbb E(s_as_c)\,\mathbb E(d_bd_d).
\tag{8}
\]

Conditional on \(A\), each color spin law has global spin-flip symmetry. Hence \(\mathbb E(s_ad_b)=0\) for every \(a,b\), and

\[
L(a,b)=S(a,b)+T(a,b),
\qquad S(a,b)=\mathbb E(s_as_b)\ge0,
\quad T(a,b)=\mathbb E(d_ad_b)\ge0.
\tag{9}
\]

Also \(B_{ab}=s_ad_b+d_as_b\), so \(\mathbb E B_{ab}=0\). Expand its two-point function into four terms and apply (8) to each:

\[
\begin{aligned}
0\le\mathbb E(B_{ab}B_{cd})
\le{}&S(a,c)T(b,d)+T(a,c)S(b,d)\\
&+S(a,d)T(b,c)+T(a,d)S(b,c)\\
\le{}&[S(a,c)+T(a,c)][S(b,d)+T(b,d)]\\
&+[S(a,d)+T(a,d)][S(b,c)+T(b,c)].
\end{aligned}
\]

Equation (9) proves (4). All discarded terms in the last inequality are nonnegative. \(\square\)

## Exact fold of the straight twist

Use the original sign convention of the vector note: the negative bonds are exactly

\[
\{(x,0,z),(x,1,z)\},\qquad x\ge1.
\tag{10}
\]

First restrict to a finite free box symmetric about \(x=1/2\), for example

\[
\Lambda_{R,L}=\{-R,\ldots,R+1\}
\times\{-R,\ldots,R+1\}\times\{-L,\ldots,L\}.
\]

Its left and right halves are indexed by the same graph

\[
H_{R,L}=\{(r,y,z):0\le r\le R,\ -R\le y\le R+1,\ -L\le z\le L\}.
\]

Let \(\omega\) denote the original spin, and put

\[
\sigma_{r,y,z}=\omega_{-r,y,z},\qquad
\tau_{r,y,z}=\gamma_y\omega_{1+r,y,z},\qquad
\gamma_y=\begin{cases}+1,&y\le0,\\-1,&y\ge1.\end{cases}
\tag{11}
\]

The gauge factor in the right half removes every negative internal bond there; the left half already has positive couplings. Every intralayer nearest-neighbor edge consequently has coupling \(J=\beta_c\). The original bonds crossing \(x=1/2\) become the on-site interlayer couplings

\[
h_{r,y,z}=\beta_c\gamma_y\,\mathbf1_{r=0}.
\tag{12}
\]

Thus the finite signed Ising law becomes exactly (2). There are no boundary fields because the original box has free boundary. The negative signs in (12) do not invalidate allocation FKG: they enter only the modular factor in (6).

For the folded sites \(p_k=(0,0,k)\), \(q_k=(0,1,k)\), the right physical bond satisfies

\[
\omega_{1,0,k}\omega_{1,1,k}=-\tau_{p_k}\tau_{q_k},
\]

while the corresponding left bond is \(\sigma_{p_k}\sigma_{q_k}\). The exact vector formula therefore reads

\[
\boxed{\quad
V_x(k)=\frac v2
\big(\sigma_{p_k}\sigma_{q_k}-\tau_{p_k}\tau_{q_k}\big)
=v B_{p_kq_k}.
\quad}
\tag{13}
\]

The normalization \(v\) is held at its infinite-state value; using that same fixed constant in every finite box is legitimate for local convergence. Equation (4) shows that the finite-box mean of (13) is already zero, without needing an asymptotic centering correction.

Apply (4) with \((a,b,c,d)=(p_0,q_0,p_n,q_n)\). In (11) the left spins undergo no gauge change, so every \(L(a,b)\) is an original signed-model spin two-point function. The finite-free raw-moment comparison and ferromagnetic domain monotonicity give

\[
0\le L(a,b)\le G_c(a^{\rm left}-b^{\rm left}).
\tag{14}
\]

Both statements are the already checked inputs of [fk-domination.md](fk-domination.md) and [critical-modulus.md](critical-modulus.md). The original coupling magnitude is \(\beta_c\), so no \(2\beta_c\) comparison has been introduced in (14).

Equations (4), (13), and (14), with the reflection symmetries of the homogeneous \(G_c\), prove the finite-box version of (1), uniformly in \(R,L\). The uniqueness and exhaustion theorem of [thermodynamic-limit.md](thermodynamic-limit.md) sends these finite free boxes to the specified infinite straight-twist state. For each fixed \(n\), local convergence passes the inequality and the zero means. No infinite allocation measure or exchange of a width limit with a conditional expectation is needed. The previously established transverse gauge-compensated square symmetry equates the two vector diagonal correlations, so (1) holds for either component.

## Susceptibility and spectral consequence

The exact contact identity in [vector-energy-bound.md](vector-energy-bound.md) is \(C(0)=v^2/2\). Therefore (1) proves

\[
\boxed{\quad
\sum_{n=0}^{\infty}C(n)
=\int_{[0,1]}\frac{d\rho(\lambda)}{1-\lambda}
\le v^2\left(\frac12+\frac{\pi^2K_{\rm IR}^2}{3}\right)<\infty.
\quad}
\tag{15}
\]

The equality follows from the positive longitudinal spectral representation and Tonelli. Thus the first inverse-gap moment, previously left open by the \(O(n^{-1})\) estimate, is finite for the actual vector. The two-sided susceptibility obeys

\[
\chi_V:=\sum_{n\in\mathbb Z}C(|n|)
\le v^2\left(\frac12+\frac{2\pi^2K_{\rm IR}^2}{3}\right).
\tag{16}
\]

For \(0<\varepsilon\le1/2\), set \(n=\lfloor\varepsilon^{-1}\rfloor\). As before, \(\lambda^n\ge1/4\) on \([1-\varepsilon,1]\), and \(n\ge(2\varepsilon)^{-1}\). Thus

\[
\boxed{\quad
\rho([1-\varepsilon,1])
\le32K_{\rm IR}^2v^2\varepsilon^2.
\quad}
\tag{17}
\]

Layer cake then proves \(\int(1-\lambda)^{-\alpha}d\rho<\infty\) for every \(0<\alpha<2\). No endpoint claim for \(\alpha=2\) follows from this upper tail. Since \(-\log\lambda\ge1-\lambda\), the corresponding energy measure has finite inverse-energy moments of every order below two.

For the line average \(\overline V_{i,N}=N^{-1}\sum_{k=1}^NV_i(k)\), positivity and stationarity give the stronger bound

\[
\operatorname{Var}(\overline V_{i,N})\le\frac{\chi_V}{N}.
\tag{18}
\]

This is a variance estimate, not a central limit theorem. Covariance summability alone does not supply the required higher-order control.

## Planar closed-line corollary

Place an arbitrary finite dual plaquette patch \(\Sigma\) in the plane \(x=1/2\), and flip the primal \(x\)-bonds crossing that patch. Its boundary \(L=\partial\Sigma\) is a planar closed twist configuration. Reflection about \(x=1/2\) preserves the full signed model. Both open spatial halves have only ferromagnetic couplings, while the crossing bonds give arbitrary signed on-site rungs in the fold. Thus the two-layer theorem applies directly, with no right-half gauge change required.

For a concrete local geometry, a dual boundary segment parallel to \(z\) at transverse coordinate \((1/2,y+1/2)\) has the mirrored primal bonds

\[
e_{\rm L}=\{(0,y,z),(0,y+1,z)\},\qquad
e_{\rm R}=\{(1,y,z),(1,y+1,z)\}.
\tag{19}
\]

Their dual plaquettes lie on opposite sides of the reflection plane and each contains that segment. Adding the corresponding plaquette modulo two replaces the segment by an elementary bulge in the negative or positive normal direction. A segment parallel to \(y\) similarly uses mirrored \(z\)-bonds. The usual three-edge-bulge description assumes that the added plaquette shares only the intended edge with the current line; in general the operation is still the exact modulo-two change of the defect boundary. A plaquette disjoint from \(L\) instead adds a separate small loop and must not be called an attached bulge.

Both bonds in (19) have positive coupling. Define their finite-flip weights, common reflection-invariant mean, and odd normal probe by

\[
Q_{e,\rm L}=e^{-2\beta_c\sigma_{e_{\rm L}}},\qquad
Q_{e,\rm R}=e^{-2\beta_c\sigma_{e_{\rm R}}},\qquad
q_e=\mu_\Sigma(Q_{e,\rm L})=\mu_\Sigma(Q_{e,\rm R})>0,
\]

\[
\mathcal N_e=\frac{Q_{e,\rm L}-Q_{e,\rm R}}{2q_e}.
\tag{20}
\]

For the corresponding folded edge \(ab\), (3) gives

\[
\mathcal N_e=-\frac{\sinh(2\beta_c)}{q_e}B_{ab},
\qquad \mu_\Sigma(\mathcal N_e)=0.
\]

For two such mirrored bond pairs with disjoint folded endpoint sets \(\{a,b\}\) and \(\{c,d\}\), the normal response therefore satisfies

\[
\boxed{\quad
0\le\mu_\Sigma(\mathcal N_e\mathcal N_f)
\le\frac{\sinh^2(2\beta_c)}{q_eq_f}
\big[G_c(a^{\rm L}-c^{\rm L})G_c(b^{\rm L}-d^{\rm L})
+G_c(a^{\rm L}-d^{\rm L})G_c(b^{\rm L}-c^{\rm L})\big].
\quad}
\tag{21}
\]

This is uniform in the planar patch and closed-line geometry. Each \(q_e\) lies in \([e^{-2\beta_c},e^{2\beta_c}]\), so the prefactor is uniformly bounded as well. If the left endpoint sets have sup-norm separation \(R\ge1\), (21) is at most \(2K_{\rm IR}^2e^{4\beta_c}\sinh^2(2\beta_c)/R^2\).

Expanding (20) shows that this correlation is exactly a signed sum of four normalized finite-deformation ratios, as in the straight-vector identity. It is not the mixed logarithm of one chosen pair of flips. The proof starts in free boxes symmetric about the plane and passes to the canonical signed state by uniqueness; reflection identifies the two means at each location, while \(q_e\) and \(q_f\) need not equal one another.

Straight-line translation and transverse \(D_4\) symmetry are unnecessary for (21). They are needed for the identification of both straight-vector components and the longitudinal scalar spectral consequences above. In particular, no stationary spectral measure for an arbitrary bent closed line is asserted here.

## Why the previous obstruction does not apply

The failed construction in [signed-replica-response.md](signed-replica-response.md) duplicates the **entire signed model**. Its allocation factors are partition functions of signed induced subgraphs, so the partition-function lattice condition can fail. The present construction pairs the **two spatial halves of this particular straight defect**, after a gauge transformation making both halves ferromagnetic. Their allocation factors satisfy the ferromagnetic lattice condition. All remaining signs are carried by the linear allocation field (12), which is log-modular and preserves that condition.

This is an exact geometric feature of the straight twist and the reflection-odd energy difference (13). It neither restores GKS for arbitrary signed energy observables nor proves the desired product estimate for every deterministic signed background. Remote frustrated cycles have not been discarded with a global partition bound; the folded probability law retains its exact normalization throughout.

## Review and next estimate

The agents `graphical_estimate/ginibre_product` and `graphical_estimate/even_fk_audit` independently checked the finite fold, the gauge sign on the right bond, the doubled color couplings, the arbitrary-sign modular allocation field, the partition supermodularity argument, the cross-color FKG inequality, and the passage from finite free boxes to the unique infinite state. The `ginibre_product` reviewer also independently checked the sharper grouping in (4), including the constant one for each cross pairing and the resulting factor two in (1). No historical novelty claim is made for the general two-layer inequality or the folding method.

The established progress is the actual straight-vector product bound, finite susceptibility, and quadratic cumulative spectral tail. The expected displacement behavior would require \(C(n)\) of order \(n^{-4}\), a nonzero amplitude, and a proved shape Ward normalization. Equation (1) does not establish those claims, force low-energy mass, or prove a bulk non-Gaussian limit. Its proof uses a positive grouping of the vector channel; extracting further transverse cancellation or sharper information about the folded allocation interface is a concrete next question.
