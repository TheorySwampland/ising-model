# Exact OS vectors of finite-star polar sources

Status: complete author derivation, awaiting independent nonauthor review. The original critical non-Gaussian conformal scaling-limit problem remains open. This note concerns vacuum-to-state OS vectors of actual finite lattice observables; it constructs no continuum field or virial current.

All research-unit source readings below are fixed at repository commit `7ba29d5ef91d706ed84c3a845880e4b312dd9a67`. The exact star algebra and existing mixed-spin theorem are credited to [P3310, `work/virial-transfer.md`](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/virial-transfer.md), blob `2761dedb8b473de649439a063cc337978c26240a`. The normalization-to-bubble argument is credited to its [`work/bubble-from-spin-normalization.md`](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/bubble-from-spin-normalization.md), blob `eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f`. The new application here is the exact OS-null residual and its consequence for every normalized OS state, with the support condition and source budget explicit.

## 1. The actual model and its reflection form

Let \(\mu=\mu_\beta^{\mathrm f}\) be the infinite free, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\), with fixed \(0<\beta<\infty\). The finite-source statements below apply in particular at \(\beta=\beta_c\). Write
\[
G(z)=\mu(\sigma_0\sigma_z),\qquad
Q_R=\{z:|z|_\infty\le R\},\qquad
B_R=\sum_{z\in Q_R}G(z)^2.
\tag{OS1}
\]
The state is translation- and lattice-reflection-invariant. For a coordinate direction \(j\) and an integer \(\kappa\), let
\[
\theta x=x+(\kappa-2x_j)e_j,
\qquad H_+=\{x:x_j>\kappa/2\}.
\tag{OS2}
\]
Even \(\kappa\) gives a site plane; odd \(\kappa\) gives a bond plane. The positive algebra \(\mathcal A_+\) consists of complex cylinder functions of spins in this *strict* positive halfspace, including constants. Set
\[
(F,G)_\theta=\mu\!\left(\overline{F(\theta\sigma)}G(\sigma)\right),
\qquad \|F\|_\theta^2=(F,F)_\theta.
\tag{OS3}
\]
Reflection positivity makes this a positive semidefinite sesquilinear form. Its null quotient and completion are denoted \(\mathcal H_\theta\); brackets denote the resulting vector.

Here the reflection acts on the *spin function*. A contraction of vector components with deterministic profiles is one such scalar function. Any component signs induced by geometric reflection follow from this definition; none are separately inserted into (OS3).

For completeness, native reflection positivity can be obtained before taking the thermodynamic limit. For a reflection-symmetric finite free box and a site plane, condition on the plane spins. Nearest-neighbor interactions leave the two strict halfspaces conditionally independent, with mirrored conditional laws. The conditional reflected square is the squared modulus of a conditional expectation. For a bond plane, write each crossing-edge factor as
\[
e^{\beta\sigma_x\sigma_{\theta x}}
=\cosh\beta\,[1+\tanh\beta\,\sigma_x\sigma_{\theta x}].
\]
Expanding their product expresses the reflected square as a finite sum of squared moduli of positive-side spin sums, with nonnegative coefficients. Every fixed cylinder inequality passes to the infinite free state along such boxes. No continuum OS axiom or uniqueness of a scaling limit is used.

Ordinary Cauchy--Schwarz and reflection invariance give
\[
0\le\|F\|_\theta^2\le\mu(|F|^2).
\tag{OS4}
\]

## 2. The exact DLR residual is an OS-null vector

At a lattice site \(x\), put
\[
m_x=\tanh\!\left(\beta\sum_{y:|y-x|_1=1}\sigma_y\right).
\tag{OS5}
\]
The one-site DLR specification is exactly
\(\mu(\sigma_x\mid\sigma_{x^c})=m_x\).

**Lemma 1 (interior one-site null pairing).** Suppose \(g_x\) is a bounded cylinder function independent of \(\sigma_x\), and the whole support of
\[
E_x=(\sigma_x-m_x)g_x
\tag{OS6}
\]
is contained in \(H_+\), with \(x\in H_+\). Then
\[
(F,E_x)_\theta=0\quad(F\in\mathcal A_+),
\qquad [E_x]_\theta=0.
\tag{OS7}
\]

**Proof.** The reflected support of \(F\) is in \(H_-\), hence excludes \(x\). Therefore \(\overline{F(\theta\sigma)}g_x\) is measurable with respect to all spins except \(x\). Conditioning on that sigma-algebra gives
\[
\mu\!\left[\overline{F(\theta\sigma)}g_x(\sigma_x-m_x)\right]
=\mu\!\left[\overline{F(\theta\sigma)}g_x\,
\mu(\sigma_x-m_x\mid\sigma_{x^c})\right]=0.
\]
In particular, take \(F=E_x\), which is permitted by the positive-support assumption. Thus \(\|E_x\|_\theta=0\). Reflection positivity gives the Hilbert null quotient, and continuity extends its zero pairing to every vector of the completion. Finite linear combinations of such residuals are also exactly null, whatever their finite coefficients. \(\square\)

The whole-star support hypothesis below is a simple uniform way to guarantee the assumption. For (OS2), every nonzero source center will satisfy
\[
x_j\ge\lfloor\kappa/2\rfloor+2.
\tag{OS8}
\]
Then all seven sites \(x,x\pm e_1,x\pm e_2,x\pm e_3\) lie strictly in \(H_+\). For the planes \(x_j=0\) and \(x_j=1/2\), the same convenient center condition is \(x_j\ge2\). Profiles involving stars that cross the plane are outside this theorem unless their actual support is separately proved positive after exact cancellations; merely retaining positive centers is insufficient.

This is a vector/null-pairing identity. The null space is not an ideal of the cylinder algebra, and it is not the zero space of ordinary \(L^2(\mu)\). For example \(R_x=\sigma_x-m_x\) obeys the lemma for an interior star, whereas
\[
\mu(\sigma_xR_x)=\mu(1-m_x^2)>0.
\tag{OS9}
\]
Hence multiplication by the positive-side observable \(\sigma_x\) need not preserve null vectors. The vacuum pairing in (OS9) already proves \([\sigma_xR_x]_\theta\ne0\). In particular no equality of multiplication operators, and no rule for discarding a residual in an overlapping positive-side product, follows from (OS7).

## 3. Credited exact six-to-two source map

Use the P3310 basis, translated to \(x\). Suppressing \(x\), write
\[
c=\sigma_x,\quad d_i=\sigma_{x+e_i}-\sigma_{x-e_i},\quad
s_i=\sigma_{x+e_i}+\sigma_{x-e_i},\quad
u_i=\sigma_{x+e_i}\sigma_{x-e_i}.
\]
For distinct \(i,j,k\),
\[
\begin{aligned}
A_{0,i}&=cd_i,&A_{1,i}&=cd_i(u_j+u_k),&
A_{2,i}&=cd_i u_ju_k,\\
A_{3,i}&=cd_i s_js_k,&B_{0,i}&=d_i(s_j+s_k),&
B_{1,i}&=d_i(s_ju_k+s_ku_j).
\end{aligned}
\tag{OS10}
\]
P3310, Proposition 2.1, proves that these are precisely the six globally spin-even cubic-polar multiplets on the seven-point star. We use that finite classification and its Theorem 3.2 as input, rather than claiming a new classification.

Let \(h_{\alpha i}(x)\), \(0\le\alpha\le5\), \(1\le i\le3\), be arbitrary real finite signed profiles, in the order
\((A_0,A_1,A_2,A_3,B_0,B_1)\). Define the actual source
\[
V(h)=\sum_{x,i}\left[\sum_{\alpha=0}^3h_{\alpha i}(x)A_{\alpha,i}(x)
+h_{4i}(x)B_{0,i}(x)+h_{5i}(x)B_{1,i}(x)\right].
\tag{OS11}
\]
Put \(t=\tanh(2\beta)\), and define two transformed profiles pointwise by
\[
\begin{pmatrix}p_i\\q_i\end{pmatrix}
=M_\beta\begin{pmatrix}h_{0i}\\h_{1i}\\h_{2i}\\h_{3i}\\h_{4i}\\h_{5i}\end{pmatrix},
\quad
M_\beta=
\begin{pmatrix}
1&-2/t^2&-(1+2/t^2)&-4/t^2&0&-4(1+t^2)/t^3\\
0&1/t&1/t&2/t&1&(2+t^2)/t^2
\end{pmatrix}.
\tag{OS12}
\]
Specifically, P3310 equations (3.5), (3.7) give the exact configuration identity
\[
V(h)=D(p,q)+\sum_{x,i}\left[(h_{0i}-p_i)E_{0,i}
+h_{1i}E_{1,i}+h_{2i}E_{2,i}+h_{3i}E_{3,i}\right](x),
\tag{OS13}
\]
where
\[
D(p,q)=\sum_{x,i}[p_i(x)A_{0,i}(x)+q_i(x)B_{0,i}(x)],
\quad E_{\ell,i}(x)=(\sigma_x-m_x)A_{\ell,i}(x)/\sigma_x.
\tag{OS14}
\]
Each residual coefficient multiplying \(\sigma_x-m_x\) is independent of the center spin. Equations (OS12)--(OS14) can also be checked simply by substituting the four identities in P3310 (3.7); no asymptotic matching is involved.

**Theorem 2 (exact star OS vector).** If every nonzero profile center obeys the whole-star condition (OS8), then
\[
\boxed{[V(h)]_\theta=[D(p,q)]_\theta.}
\tag{OS15}
\]
It holds at every fixed mesh and every fixed finite signed profile, with no coefficient bound, spin exponent, bubble smallness or moment hypothesis.

**Proof.** Every term of the residual sum in (OS13) satisfies Lemma 1. Both sides are positive-side cylinder functions. Apply the null quotient to the exact identity. \(\square\)

The statement includes the actual tetrahedral observable \(A_3\) and the Meneses lattice probe \(8A_0-2A_1\), as identified in P3310 (4.1)--(4.2). It does not enlarge the star sector to arbitrary finite or growing support.

## 4. A complete finite signed-source bound

For a finite profile define its coordinate Dirichlet energy by
\[
\mathscr D(f)=\sum_{x\in\mathbb Z^3}\sum_{k=1}^3|f(x+e_k)-f(x)|^2.
\tag{OS16}
\]

**Theorem 3 (explicit source budget).** In addition to (OS8), suppose every nonzero \(h_{\alpha i}\) is supported in one translate \(z_0+Q_R\), \(R\ge1\) an integer. Then
\[
\boxed{
\|V(h)\|_\theta^2
\le30B_{2R+4}\sum_i[\mathscr D(p_i)+8\mathscr D(q_i)]
\le240B_{2R+4}\sum_i[\mathscr D(p_i)+\mathscr D(q_i)].
}
\tag{OS17}
\]
The numerical constant is independent of \(\beta\) after the explicit transformation (OS12). In terms of the original profiles one convenient bound is
\[
\|V(h)\|_\theta^2
\le C_\beta B_{2R+4}\sum_{\alpha,i}\mathscr D(h_{\alpha i}),
\quad C_\beta=240\left(4+\frac{30}{t^2}+\frac{60}{t^4}+\frac{16}{t^6}\right).
\tag{OS18}
\]
Neither constant is claimed optimal.

### 4.1 Exact finite summation by parts

Introduce three nearest-neighbor and twelve labelled diagonal bilinear primitives:
\[
Q_i(x)=\sigma_x\sigma_{x+e_i},\qquad
Q_{ij\varepsilon}(x)=\sigma_{x+e_i}\sigma_{x+\varepsilon e_j},
\quad j\ne i,\quad\varepsilon\in\{-1,1\}.
\tag{OS19}
\]
The algebra in P3310 (2.3)--(2.4) gives
\[
A_{0,i}(x)=Q_i(x)-Q_i(x-e_i),
\]
\[
B_{0,i}(x)=\sum_{j\ne i,\varepsilon}
[Q_{ij\varepsilon}(x)-Q_{ij\varepsilon}(x-e_i-\varepsilon e_j)].
\tag{OS20}
\]
Consequently, finite reindexing gives
\[
D(p,q)=\sum_{x,i}a_i(x)Q_i(x)
+\sum_{x,i,j\ne i,\varepsilon}b_{ij\varepsilon}(x)Q_{ij\varepsilon}(x),
\tag{OS21}
\]
where
\[
a_i(x)=p_i(x)-p_i(x+e_i),\qquad
b_{ij\varepsilon}(x)=q_i(x)-q_i(x+e_i+\varepsilon e_j).
\tag{OS22}
\]
Every coefficient profile sums to zero, so each primitive in (OS21) can be centered by subtracting its translation-invariant mean. The equality is exact, and \(\mu(D)=0\).

All new anchors lie in \(z_0+Q_{R+1}\). The positive support has not been lost: if a term in \(a_i(x)\) comes from the center \(x\), its endpoints are in that center's star; if it comes from the center \(x+e_i\), both endpoints are in that star. For \(b_{ij\varepsilon}\), the second possible source center is \(x+e_i+\varepsilon e_j\), and its two endpoints relative to that center are \(-\varepsilon e_j\) and \(-e_i\). Thus every nonzero bilinear term uses endpoints from the original union of positive stars. No separate assumption about a fictitiously enlarged observable support is needed.

### 4.2 Ordinary covariance controls the reflected form

The zero-field ferromagnetic GKS and four-spin Lebowitz inequalities give, for arbitrary endpoints, including repetitions,
\[
0\le\operatorname{Cov}(\sigma_u\sigma_v,\sigma_r\sigma_s)
\le G(u-r)G(v-s)+G(u-s)G(v-r).
\tag{OS23}
\]
The lower bound is GKS. For four distinct endpoints the upper bound is precisely nonpositivity of the fourth Ursell function, obtained by the random-current switching identity; see [Aizenman--Duminil-Copin, §3.2, (3.11)](https://arxiv.org/html/1912.07973v4). Coinciding labels can either be reduced using \(\sigma_x^2=1\), or obtained in the general finite correlation inequality. For one overlap the covariance is \(G(v-s)-G(u-v)G(u-s)\), which is at most the displayed nonnegative upper bound; identical pairs give \(1-G(u-v)^2\le1+G(u-v)^2\); an internally repeated pair is constant. The inequalities hold in finite free boxes and pass to the specified infinite free state. Primary attribution and exact reading scope are recorded below.

Label the fifteen primitives by \(\rho\). Their endpoint offsets \(u_\rho,v_\rho\) have \(\ell^\infty\) norm at most one. For fixed labels \(\rho,\lambda\) and an anchor \(x\in z_0+Q_{R+1}\), (OS23), \(2uv\le u^2+v^2\), and injectivity of the map \(y\mapsto x-y+w\) give
\[
\sum_{y\in z_0+Q_{R+1}}
\operatorname{Cov}(Q_\rho(x),Q_\lambda(y))
\le2B_{2R+4}.
\tag{OS24}
\]
Indeed every shifted argument has norm at most \(2(R+1)+2=2R+4\), and each of the two products in (OS23) contributes at most one such bubble. Summing over all fifteen possible \(\lambda\) bounds every row of the nonnegative symmetric covariance matrix by \(30B_{2R+4}\). The elementary symmetric Schur bound, or \(2|uv|\le|u|^2+|v|^2\) summed over its entries, therefore yields
\[
\operatorname{Var}D(p,q)
\le30B_{2R+4}\left[\sum_i\|a_i\|_2^2
+\sum_{i,j\ne i,\varepsilon}\|b_{ij\varepsilon}\|_2^2\right].
\tag{OS25}
\]
This argument includes all cross-covariances between shapes and all signs of the profiles. Duplicate labelled shapes cause no problem.

### 4.3 The coefficient energies and conclusion

Clearly \(\sum_i\|a_i\|_2^2\le\sum_i\mathscr D(p_i)\). Telescoping the two-coordinate displacement and using the triangle-square bound gives
\[
\|q_i-\tau_{e_i+\varepsilon e_j}q_i\|_2^2
\le2\|\nabla_iq_i\|_2^2+2\|\nabla_jq_i\|_2^2.
\]
For each \(i\), summing its four terms gives
\[
\sum_{j\ne i,\varepsilon}\|b_{ij\varepsilon}\|_2^2
\le8\|\nabla_iq_i\|_2^2+4\sum_{j\ne i}\|\nabla_jq_i\|_2^2
\le8\mathscr D(q_i).
\tag{OS26}
\]
By (OS15), (OS4), exact centering, and (OS25)--(OS26),
\(\|V(h)\|_\theta^2=\|D(p,q)\|_\theta^2\le\operatorname{Var}D(p,q)\), proving (OS17). Finally, apply the pointwise matrix bound to every coordinate difference of \(h\). The squared Frobenius norm of \(M_\beta\) is
\[
\|M_\beta\|_{\mathrm F}^2
=4+30t^{-2}+60t^{-4}+16t^{-6},
\]
which proves (OS18). \(\square\)

In particular, Hilbert-space Cauchy--Schwarz gives the full normalized-state conclusion
\[
\sup_{\|\xi\|_{\mathcal H_\theta}\le1}
|\langle\xi,[V(h)]_\theta\rangle|
=\|V(h)\|_\theta
\le\sqrt{240B_{2R+4}\sum_i[\mathscr D(p_i)+\mathscr D(q_i)]}.
\tag{OS27}
\]
No ordinary \(L^2\) or higher-moment bound is required for the test states \(\xi\). The norm here is the OS norm, which can be much smaller than ordinary \(L^2\).

## 5. One bounded spin variance pays the OS budget

From now on take \(\beta=\beta_c\) in the exact critical free state. Let \(\mathcal A\) be any set of meshes accumulating at zero, and let \(b_a\ne0\). Suppose one fixed nonnegative compact smooth bump \(f_0\), bounded below by a positive constant on a cube, satisfies
\[
\sup_{a\in\mathcal A}\mu\!\left[\left(b_a\sum_x f_0(ax)\sigma_x\right)^2\right]\le M<\infty.
\tag{OS28}
\]

P3310's fixed-bump pair count and MMS dilation proof, (2.3) and (3.3) of the pinned bubble note, establish for every fixed \(K>0\)
\[
\chi(K/a):=\sum_{|x|_\infty\le K/a}G(x)
\le C_{K,f_0,M}\,a^3/|b_a|^2,
\quad a\in\mathcal A\text{ sufficiently small}.
\tag{OS29}
\]
This is a same-mesh bound, including arbitrarily sparse sequences. It uses neither a limit of the variance nor a bound at an unobserved neighboring mesh.

For clarity, the short proof consists of discarding all but positive pairs whose first point is in an inner cube where \(f_0\) is positive and whose displacement lies in a smaller cube of radius \(r/a\). There are at least \(c a^{-3}\) choices of first point, so (OS28) bounds \(b_a^2a^{-3}\chi(r/a)\). MMS gives \(G(x)\le G(Re_1)\) for \(|x|_\infty\ge R\), and \(G(y)\ge G(Re_1)\) for \(|y|_\infty\le\lfloor R/3\rfloor\). Hence \(G(Re_1)\le C R^{-3}\chi(R)\), and each fixed-radius dilation obeys \(\chi(LR)\le C_L\chi(R)\). This proves (OS29) at the desired \(K/a\), without changing the normalization or mesh.

The established actual critical real-space infrared bound is
\(G(x)\le C/(1+|x|_\infty)\); its exact model and range, together with the MMS input above, are stated in [Duminil-Copin--Panis, §1, footnote 1 and (1.6)](https://arxiv.org/html/2404.05700v2). Splitting the bubble at \(1\le H\le R\) gives
\[
B_R\le CH+C\chi(R)/H.
\tag{OS30}
\]
It follows, uniformly for \(R\ge1\), that
\[
B_R\le C\sqrt{\chi(R)}.
\tag{OS31}
\]
To see the endpoint cases explicitly, \(\chi(R)\ge G(0)=1\). If \(\sqrt{\chi(R)}\le R\), use \(H=\sqrt{\chi(R)}\), rounding by a fixed factor. If \(\sqrt{\chi(R)}>R\), the infrared bound by itself gives \(B_R\le CR\le C\sqrt{\chi(R)}\). Thus no upper bound on \(|b_a|/a^2\) is needed to use (OS31).

Combining the credited same-mesh bound (OS29) with (OS31) gives
\[
\boxed{aB_{K/a}\le C_{K,f_0,M}\frac{a^{5/2}}{|b_a|}.}
\tag{OS32}
\]
The normalization-to-bubble mechanism is already P3310's input. The point specific to this OS application is that it requires only its bubble part, because the residual in (OS15) is zero exactly.

Let \(h=(h_1,h_2,h_3)\in C_c^\infty(\{u_j>0\};\mathbb R^3)\), and choose a polar family
\[
V_i^a=\sum_{\alpha=0}^5 c_\alpha(a)S_{\alpha i},
\qquad (S_0,\ldots,S_5)=(A_0,A_1,A_2,A_3,B_0,B_1).
\]
The dimension-two source is
\[
\mathcal V_a(h)=a\sum_{x,i}h_i(ax)\,\tau_xV_i^a.
\tag{OS33}
\]
Its physical support has a fixed positive distance from the continuum plane, so (OS8) holds for every sufficiently small \(a\), for the native site plane at zero and also the native bond plane at \(a/2\). Define the two effective coefficients
\[
(u_a,v_a)^{\mathsf T}=M_{\beta_c}(c_0(a),\ldots,c_5(a))^{\mathsf T},
\qquad K_a^2=|u_a|^2+|v_a|^2.
\tag{OS34}
\]
Then \(p_i(x)=a u_a h_i(ax)\), \(q_i(x)=a v_a h_i(ax)\), and a first-derivative sampling estimate gives
\[
\sum_i[\mathscr D(p_i)+\mathscr D(q_i)]\le C_h a K_a^2.
\tag{OS35}
\]
For example each unit-coordinate difference of \(a h_i(ax)\) is bounded by \(a^2\|\partial_k h_i\|_\infty\), and only \(O_h(a^{-3})\) anchors occur. The same constant is uniform on a fixed compact support and a bounded \(C^1\) set of tests.

Therefore, without any field-limit or higher-moment hypothesis,
\[
\boxed{
\|\mathcal V_a(h)\|_\theta
\le C_h K_a\sqrt{aB_{C_h/a}}
\le C_{h,f_0,M}K_a\frac{a^{5/4}}{\sqrt{|b_a|}}.
}
\tag{OS36}
\]
If \(K_a\) is bounded, the sufficient normalization condition is just
\[
\frac{a^{5/2}}{|b_a|}\longrightarrow0\quad(a\in\mathcal A).
\tag{OS37}
\]
More generally the precise sufficient effective-coefficient budget is
\(K_a^2a^{5/2}/|b_a|\to0\), or directly \(aK_a^2B_{C/a}\to0\). Coefficients in the kernel of \(M_{\beta_c}\) are exactly OS-null and can be arbitrarily large at each fixed mesh. The general source theorem (OS17), rather than raw coefficient size, is the sharper statement when sources vary in space.

For the target normalization \(b_a=c_\Phi a^{3-\Delta_\sigma}\), \(1/2<\Delta_\sigma<1\), the conditional same-sequence rate for bounded \(K_a\) is
\[
\|\mathcal V_a(h)\|_\theta
\le C_h a^{(2\Delta_\sigma-1)/4}\longrightarrow0.
\tag{OS38}
\]
The only scaling assumption in this corollary is (OS28) at that prescribed candidate normalization. It has not been proved for an exponent in the target interval. The additional condition \(|b_a|/a^2\to0\), and the bounded higher spin moments used for P3310's overlapping mixed-spin contact estimate, are unnecessary for (OS36)--(OS38). This does not remove them from the separate mixed-spin theorem or from a general Ward calculation with contacts.

If (OS28) holds on every sufficiently small mesh with the target pure power, P3310's directly read MMS proof also gives \(G(x)\le C(1+|x|_\infty)^{-2\Delta_\sigma}\). The resulting stronger norm rates are the same bilinear rates already in P3310/P333: \(a^{2\Delta_\sigma-1}\) for \(1/2<\Delta_\sigma<3/4\), and \(\sqrt{a\log(1/a)}\) at \(\Delta_\sigma=3/4\). We do not need this full-mesh strengthening for the OS conclusion and infer no additional restriction on the target exponent here.

## 6. The exact additional closure obligation for a virial application

An OS estimate for the complete fixed star does not prove that an actual conformal-breaking insertion belongs to that sector. A sufficient uniform closure hypothesis can be stated without an operator-spectrum ansatz.

Fix a compact \(K\Subset\{u_j>0\}\) and an integer \(m\ge1\). Let \(\mathcal T_{K,m}\) be the vector tests supported in \(K\) whose derivatives through order \(m\) have sup norm at most one. Suppose an *independently constructed actual candidate* \(W_a(h)\in\mathcal A_{+,a}\) is linear in \(h\), with its intended dimension-two normalization and the required current/Ward role separately justified. A sufficient approximation package is:

1. For every integer \(n\), there is a linear star-source map \(h\mapsto h^{a,n}[h]\), whose nonzero centers are contained in \(z_{a,n}+Q_{R_{a,n}}\) and whose complete stars lie strictly in the positive halfspace. Put \(S_{a,n}(h)=V(h^{a,n}[h])\) and transform its profiles to \(p^{a,n},q^{a,n}\) by (OS12).
2. At every fixed \(n\), the actual uniform source budget vanishes:
   \[
   \lim_{a\to0}\sup_{h\in\mathcal T_{K,m}}
   B_{2R_{a,n}+4}\sum_i[\mathscr D(p_i^{a,n}[h])+\mathscr D(q_i^{a,n}[h])]=0.
   \tag{OS39}
   \]
3. The approximation error is small in the *same reflected norm*, uniformly in cutoff and tests:
   \[
   \lim_{n\to\infty}\limsup_{a\to0}
   \sup_{h\in\mathcal T_{K,m}}
   \|W_a(h)-S_{a,n}(h)\|_{\theta_a}=0.
   \tag{OS40}
   \]

All limits can be restricted to the same prescribed mesh set. The native plane \(\theta_a\) can be the site plane, or the bond plane viewed at physical scale \(a\). No common continuum Hilbert-space embedding is presumed.

**Theorem 4 (uniform OS closure consequence).** Under (OS39)--(OS40),
\[
\lim_{a\to0}\sup_{h\in\mathcal T_{K,m}}
\|W_a(h)\|_{\theta_a}=0,
\tag{OS41}
\]
and hence all its pairings against lattice OS vectors of norm at most one vanish uniformly on this test set.

**Proof.** For fixed \(n\), use the triangle inequality and (OS17). The \(\limsup_{a\to0}\) of the star norm is zero by (OS39). Its remaining upper bound is the approximation error from (OS40). Now send \(n\to\infty\). \(\square\)

For approximants whose effective coefficients are bounded at each fixed \(n\), with smooth sampled sources and \(R_{a,n}=O_n(a^{-1})\), the single-bump hypothesis (OS28) and (OS37) supply precisely (OS39), uniformly on bounded \(C^1\) test sets. They do not supply (OS40), do not construct \(W_a\), and do not identify its current or Ward normalization. The criterion admits growing-support or coefficient-dependent candidates only after their approximation error and transformed source budget are actually proved.

If a joint continuum construction preserves the reflected pairings of such a \(W_a\), (OS41) forces its resulting vacuum-to-state vectors to be zero. Turning that into an identity of a local continuum operator requires the relevant reconstruction, domain, locality and separating-vacuum arguments, which are additional input. The finite lattice null-space calculation does not make multiplication by a residual a zero operator, as (OS9) already demonstrates. Nor does the argument prove stress existence, a trace improvement, integration of infinitesimal Ward identities, or full admissible Möbius covariance.

## 7. Scope relative to the already saved results

The complete P3310 star algebra, tetrahedral/Meneses identification, contact formula and one-bump mixed-spin theorem are inputs already proved by that unit. P333's `running-bilinear-vector-bound.md` already proves ordinary \(L^2\) bounds for much more general running bilinear differences, including unrestricted offset growth with a paid displacement-weighted coefficient budget. The present ordinary bilinear estimate is an explicit finite signed-profile implementation, not a claim that the bilinear suppression mechanism is newly discovered.

P335's `energy-descendant.md`, especially (ED7), (ED1) and (ED42), already gives finite energy-source variance, all fixed covariance derivatives, and a Dirichlet reflected bound for its specifically improved energy fields. We have not repeated that spectral/derivative mechanism. Defect's selected `vector-coboundary`, `vector-energy-bound` and `vector-contact-response` notes concern the signed straight-twist line and its transfer or ordinary contact quantities; their state, support and normalization differ from this bulk positive-star claim.

The concrete additional statement is (OS15) together with the fully normalized-state estimate (OS27): the actual star's DLR part is null *exactly* for a positive-side source. Its conditional dimension-two norm consequence requires only the bubble part of the existing one-bump argument. The remaining virial obligation is (OS40) plus construction and Ward identification, with no claim that the finite-star sector exhausts the theory.

## 8. Source and verification record

The companion [source ledger](../input/batch22-os-source-ledger.md) records exact immutable blobs and distinguishes full manuscript reading, selected-section reading, primary-source reading, and merely routed references. All source inspection was read-only. The local `AGENTS.md` and own unit `ENTRY.md` were read; `AGENTS2.md` was not read. All files from this subtask were written only to the scratch directory `conformal-bridge-investigation/`.

Development consisted of direct conditional expectation for (OS7), exact application of the credited source matrix, finite source integration by parts, a fifteen-shape covariance row sum with its explicit radius, and a two-limit Hilbert closure argument. The one-bump pair count, MMS dilation and infrared split were directly read in the pinned P3310 source and checked here for the weaker OS-only normalization requirement. These author checks and source discussions are not independent review. No numerical fit, continuum assumption, or computer enumeration is evidence for a missing scaling limit.
