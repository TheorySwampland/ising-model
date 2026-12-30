# Finite plane weakening at a controlled likelihood cost

Ising **3.3.7**, batch **015**, 2026-10-12 UTC. Mathematical contributors:
`/root` and `/root/audit_scale`. **Complete author manuscript; independent
noncontributor review pending.** The original non-Gaussian conformal-limit
problem remains **OPEN**.

## 0. Result, prior result, and the new finite change

The original critical free-state plane can be weakened at arbitrarily many
nearest-neighbor edges, by nonuniform amounts up to complete deletion.
At a bounded chi-squared likelihood cost, this changes the annealed
conditional covariance of fixed macroscopic sources by a quantity tending
to zero under the explicitly unpaid two-point envelope below. In fact the
same estimate controls every fixed Schwartz mixed moment and every finite
complex-source transform on compact parameter sets.

The result concerns a **finite physical change**, including its exact
likelihood denominator. It is not another proof of local quadratic
infinitesimal-response invisibility. The latter, including growing pair
range and degree, is already proved by peer QR; general local-polynomial
and slowly growing-range versions belong to PL and PV. Their exact
scope and the duplicate check are recorded in Section 7.

Write
\[
 P=\{0\}\times\mathbb Z^2,\quad
 \theta(x_1,x_2,x_3)=(-x_1,x_2,x_3),\quad
 \mathcal B=\sigma(\sigma_i:i\in P),\quad
 \mu=\mu_{\beta_c}^{\mathrm f},\quad \pi=\mu|_{\mathcal B}.
 \tag{LPR1}
\]
Let \(\mathscr E_P\) be the set of unordered nearest-neighbor edges
contained in the plane. Fix a finitely supported vector
\[
 0\le t_e\le\beta_c\quad(e\in\mathscr E_P),\qquad
 W_{\mathbf t}=\sum_{e=\{i,j\}}t_e\sigma_i\sigma_j,\qquad
 \frac{d\mu_s}{d\mu}=L_s=
 \frac{e^{-sW_{\mathbf t}}}{\mu e^{-sW_{\mathbf t}}},\quad 0\le s\le2.
 \tag{LPR2}
\]
The physical interpolation is \(0\le s\le1\): its plane couplings are
\(\beta_c-st_e\ge0\). The auxiliary interval \(1<s\le2\) is used only
to price the squared likelihood. Some of its plane couplings can be
negative; Section 3 proves the needed variance estimate on that actual
signed interval without a ferromagnetic correlation inequality.

For finite real sources \(U=\sum_{x_1>0}u_x\sigma_x\),
\(V=\sum_{x_1>0}v_x\sigma_x\), define
\[
 v_{UV}=\operatorname{Cov}_\mu(U,V\mid\mathcal B),\qquad
 K_{UV}(s)=E_{\pi_s}v_{UV},\qquad \pi_s=\mu_s|_{\mathcal B},
 \tag{LPR3}
\]
and the original, untilted attachment fields
\[
 b_i(U)=\sum_x|u_x|G(x,i),\qquad G(x,y)=\mu(\sigma_x\sigma_y).
 \tag{LPR4}
\]
Put
\[
 \begin{split}
 H_e(U,V)&=b_i(U)b_j(V)+b_j(U)b_i(V),\\
 A_{\mathbf t}(U)&=\sum_{e=\{i,j\}}t_e b_i(U)b_j(U),\\
 \nu_\beta&=\operatorname{sech}^2(6\beta_c),\\
 c_\beta&=\nu_\beta^2/4,
 \qquad
 D_{\mathbf t}=\log(1+\chi^2(\pi_1\Vert\pi)).
 \end{split}
 \tag{LPR5}
\]
There is no source-variance normalization hidden in these quantities.
The basic finite-source conclusions are
\[
 \boxed{\quad
 |K_{UV}(1)-K_{UV}(0)|
 \le\sum_e t_eH_e(U,V),\qquad
 D_{\mathbf t}\ge c_\beta\sum_et_e^2.
 \quad}
 \tag{LPR6}
\]
For nonnegative source coefficients, the first difference is also
nonnegative. For arbitrary real coefficients only the absolute bound is
asserted. Consequently
\[
 |K_{UV}(1)-K_{UV}(0)|
 \le c_\beta^{-1/2}\|H(U,V)\|_{\ell^2(\mathscr E_P)}
                       \sqrt{D_{\mathbf t}}.
 \tag{LPR7}
\]

For the scale conclusion assume precisely
\[
 (\mathrm E_\Delta)\qquad
 0\le G(x,y)\le C_0(1+|x-y|)^{-2\Delta},
 \qquad \tfrac12<\Delta<1,
 \tag{LPR8}
\]
with one fixed \(c>0\) in
\(\Phi_a(f)=c a^{3-\Delta}\sum_x f(ax)\sigma_x\).
For fixed compact smooth real \(f,g\) supported strictly above the plane,
and **every** finite vector \(\mathbf t_a\) as in LPR2,
\[
 \boxed{\quad
 |K_{\Phi_a(f),\Phi_a(g)}(1)-K_{\Phi_a(f),\Phi_a(g)}(0)|
 \le C_{f,g}a^{2\Delta-1}\|\mathbf t_a\|_2
 \le C_{f,g}c_\beta^{-1/2}a^{2\Delta-1}\sqrt{D_{\mathbf t_a}}.
 \quad}
 \tag{LPR9}
\]
The support of the perturbation can vary arbitrarily with the mesh. It
need not stay in a fixed physical patch. A uniformly bounded chi-squared
cost, or more generally
\(a^{4\Delta-2}D_{\mathbf t_a}\to0\), therefore forces the finite
response to vanish. No H2 covariance limit, Gaussian branch, unknown
surface exponent, or positive response premise is used.

## 1. The actual law and unchanged conditional kernels

At fixed finite \(\operatorname{supp}\mathbf t\), LPR2 is a bounded,
strictly positive cylinder density with its exact normalizer. It is the
limit of the correspondingly tilted reflection-symmetric free boxes.
It also directly satisfies the original NN DLR specification with only
the displayed finite list of plane couplings changed. These assertions
hold on the whole interval \([0,2]\), including its possible signed
couplings, because they follow by multiplication by that finite density.

Since \(L_s\) is \(\mathcal B\)-measurable, the conditional law of all
off-plane spins given \(\mathcal B\) is unchanged. In particular the
original reflection-conditionally-iid half-space input used in CC14
continues to give
\[
 E_{\mu_s}\left[\tfrac12(U-\theta U)(V-\theta V)
                    \mid\mathcal B\right]=v_{UV}.
 \tag{LPR10}
\]
This is an identity for the same function of the same original plane
configuration, not a comparison of independently chosen boundary kernels.
Reflection and global spin-flip symmetry are preserved by LPR2.

At every fixed mesh the source supports are finite in the conditional
covariance application. All source variables, W, and their products are
bounded. Thus differentiation in s and passage from the fixed-support
free boxes are legitimate before varying the mesh. No simultaneous
uncontrolled box, support, and scaling limit is used.

The squared likelihood on the whole configuration space equals that on
the plane:
\[
 1+\chi^2(\mu_1\Vert\mu)
 =E_\mu L_1^2=E_\pi L_1^2
 =1+\chi^2(\pi_1\Vert\pi).
 \tag{LPR11}
\]
The result is not about a likelihood on a different revealed record or a
source-biased experiment.

## 2. Finite response along the ferromagnetic weakening path

For \(0\le s\le1\), write \(G_s(x,y)=\mu_s(\sigma_x\sigma_y)\).
Finite-volume GKS, followed by the finite-cylinder passage just described,
gives
\[
 0\le G_s(x,y)\le G(x,y).
 \tag{LPR12}
\]
This comparison is used only on the physical interval. It has not been
extended to \(s>1\).

For nonnegative upper sources U,V and a plane pair \(e=\{i,j\}\), the
CC folded sign proof applies at each s: the coupling system remains
reflection symmetric and nonnegative, there is still no edge directly
joining the two open halves, and the plane interaction is counted once.
Together with CC15 it gives
\[
 \begin{split}
 B_{e,s}(U,V)
 &:=-\operatorname{Cov}_{\pi_s}(v_{UV},\sigma_i\sigma_j)\\
 &=\operatorname{Cov}_{\mu_s}(U\theta V,\sigma_i\sigma_j)
   -\operatorname{Cov}_{\mu_s}(UV,\sigma_i\sigma_j)\\
 &\ge0.
 \end{split}
 \tag{LPR13}
\]
The second covariance on the right is nonnegative by GKS and the
nonnegative source coefficients. The ordinary zero-field Lebowitz bound
on the first covariance therefore proves
\[
 0\le B_{e,s}(U,V)
 \le b_{i,s}(U)b_{j,s}(V)+b_{j,s}(U)b_{i,s}(V)
 \le H_e(U,V).
 \tag{LPR14}
\]
Here \(b_{i,s}(U)=\sum_x|u_x|G_s(x,i)\), and reflection fixes i,j so
\(b_{i,s}(\theta V)=b_{i,s}(V)\). All-label versions of GKS and
Lebowitz include source coincidences; a diagonal source pair has the
appropriate constant spin product.

For arbitrary real U,V, expand LPR13 bilinearly over their finite source
coefficients. Each single-source kernel with nonnegative coefficients
obeys LPR14. Taking absolute values and summing proves
\[
 |B_{e,s}(U,V)|\le H_e(U,V)
 \tag{LPR15}
\]
without asserting a sign for the signed-source response.

Differentiating the exact tilted expectation yields
\[
 K_{UV}'(s)
 =-\operatorname{Cov}_{\pi_s}(v_{UV},W_{\mathbf t})
 =\sum_et_eB_{e,s}(U,V).
 \tag{LPR16}
\]
Integrating LPR14 or LPR15 over the interval of length one proves the
first part of LPR6. All factors on its right belong to the original
untilted two-point function. Complete deletion \(t_e=\beta_c\) is
allowed at the endpoint; no inverse deleted-edge correlation is used.

## 3. A uniform cost through the signed doubled-likelihood interval

The needed finite-energy extension of the NP method is elementary and is
proved here. Let a NN Gibbs state, possibly with signed couplings, have
\(\sum_{y\sim x}|J_{xy}|\le6\beta_c\) and no external field. For a
finite set of plane spins and a real squarefree polynomial W of total
degree at most d, condition on every spin except one plane checkerboard
class I in its support. There is no physical NN edge within I. Its
conditional law is a product, with means m_i and variances
\[
 v_i=1-m_i^2\ge\nu_\beta.
 \tag{LPR17}
\]
This conclusion uses the full three-dimensional exterior, including both
normal neighbors of each plane spin. It never treats the plane marginal
as an autonomous two-dimensional NN measure.

For that fixed exterior, expand W in centered products
\(\prod_{i\in A}(\sigma_i-m_i)\), \(|A|\le d\). Orthogonality of the
complete product family gives exactly
\[
 \sum_{i\in I}v_iE[(D_iW)^2\mid\mathcal F_I]
 =\sum_{\varnothing\ne A\subset I}|A|c_A^2\prod_{i\in A}v_i
 \le d\operatorname{Var}(W\mid\mathcal F_I).
 \tag{LPR18}
\]
The coefficients may depend on the conditioned exterior. The derivative
\(D_iW=[W(\sigma^{i,+})-W(\sigma^{i,-})]/2\) is independent of the
spin at i. Averaging and using total variance for each of the two colors
separately gives
\[
 \operatorname{Var}W\ge\frac{\nu_\beta}{2d}
                       \sum_iE(D_iW)^2.
 \tag{LPR19}
\]
No ferromagnetic inequality, zero-field correlation sign, or independence
of overlapping pair observables has entered LPR17--19. This is the NP
conditional-derivative argument with its actual required bounded-field
hypothesis stated on the signed interval.

At d=1, LPR19 implies that the raw spin second-moment matrix on every
finite set S satisfies \(G_S\succeq(\nu_\beta/2)I\), since a second
moment bounds the variance. At d=2, for a symmetric zero-diagonal A,
\[
 \begin{split}
 \operatorname{Var}(\sigma^TA\sigma/2)
 &\ge\frac{\nu_\beta}{4}\operatorname{tr}(AG_SA)\\
 &\ge\frac{\nu_\beta^2}{8}\operatorname{tr}(A^2)
  =c_\beta\sum_{i<j}A_{ij}^2.
 \end{split}
 \tag{LPR20}
\]
This noncancellation estimate keeps all coefficients at once. No
induced-matching restriction or sign on those coefficients is needed.

Under the actual \(\mu_s\), \(0\le s\le2\), every modified coupling
lies in \([-\beta_c,\beta_c]\), and all unmodified couplings equal
\(\beta_c\). Thus LPR20 applies uniformly to \(W_{\mathbf t}\).
Set \(F(s)=\log\mu e^{-sW_{\mathbf t}}\). At fixed finite support,
\[
 F''(s)=\operatorname{Var}_{\mu_s}W_{\mathbf t}
       \ge c_\beta\|\mathbf t\|_2^2,
 \qquad 0\le s\le2.
 \tag{LPR21}
\]
The exact second difference is
\[
 \begin{split}
 D_{\mathbf t}
 &=F(2)-2F(1)+F(0)\\
 &=\int_0^1\int_0^1F''(r+s)\,dr\,ds
 \ge c_\beta\|\mathbf t\|_2^2.
 \end{split}
 \tag{LPR22}
\]
This proves the remaining part of LPR6 and hence LPR7. Centering W by a
constant changes neither its normalized likelihood nor this cost.
\(\mathbf t=0\) gives zero cost and zero response; no division by that
cost is made in the theorem.

## 4. Full-plane summation at the original pure power

The full-plane estimate in WC26 is
\[
 b_i(\Phi_a(f))\le C_fa^\Delta(1+|ai|)^{-2\Delta},
 \qquad 0<a\le1, i\in P,
 \tag{LPR23}
\]
for every fixed real Schwartz f, with absolute source coefficients used
in b. For clarity, its elementary ingredients are the uniform lattice
convolution bound
\[
 a^3\sum_x|f(ax)|(a+|ax-z|)^{-2\Delta}
 \le C_f(1+|z|)^{-2\Delta}
\]
and \((1+|x-i|)^{-2\Delta}=a^{2\Delta}
(a+|ax-ai|)^{-2\Delta}\). The local singularity is integrable because
\(2\Delta<3\); the remote bound uses Schwartz decay. These bounds
also apply to the nonsmooth positive envelope \(\sum_k|f_k|\), since
only absolute decay and boundedness enter. This is an assumed original
two-point-envelope consequence, not a new proof of that envelope.

Because \(8\Delta>2\), a two-dimensional lattice shell sum gives
\[
 \|b(\Phi_a(f))\|_{\ell^4(P)}^2
 \le C_f a^{2\Delta-1}.
 \tag{LPR24}
\]
Orient each plane edge once in the positive second or third coordinate
direction. Holder and translation invariance of counting measure imply
\[
 \begin{split}
 \Big(\sum_{e=\{i,j\}} b_i(U)^2b_j(U)^2\Big)^{1/2}
 &\le\sqrt2\|b(U)\|_4^2,\\
 \|H(U,V)\|_{\ell^2(\mathscr E_P)}
 &\le2\sqrt2\|b(U)\|_4\|b(V)\|_4.
 \end{split}
 \tag{LPR25}
\]
All sums here are over the entire plane, not the changing perturbation
support. Cauchy--Schwarz with \(\mathbf t\), followed by LPR24--25,
proves LPR9. This is why no physical patch restriction or support-size
budget appears in that finite-change conclusion.

In particular, a fixed nonzero response \(\eta\) along a mesh family
would necessarily require
\[
 \|\mathbf t_a\|_2\ge c_{f,g}\eta a^{1-2\Delta},\qquad
 D_{\mathbf t_a}\ge c_{f,g,\beta}\eta^2a^{2-4\Delta}.
 \tag{LPR26}
\]
Thus \(1+\chi^2\) would grow at least exponentially in this displayed
diverging power cost. This is a necessary likelihood cost for a positive
response in this weakening class, not a sufficient response mechanism or
a claim that the lower cost is sharp. Even complete deletion of a bounded
number of plane edges is covered and has vanishing macroscopic response.

## 5. A source-flow estimate for the actual finite magnetic transform

This section does not require a half-space support or a conditional
product theorem. Let \(U=\sum_xu_x\sigma_x\) have nonnegative,
absolutely summable coefficients on the full lattice, and let
\[
 M_s(q)=E_{\mu_s}e^{qU},\qquad
 \mu_{s,q}(d\sigma)=e^{qU}\mu_s(d\sigma)/M_s(q).
 \tag{LPR27}
\]
First take a finite source. On \(0\le s\le1\) the interactions are
ferromagnetic. For \(q\ge0\), GKS and the positive-field truncated
comparison give
\[
 \begin{split}
 0&\le E_{\mu_{s,q}}(\sigma_i\sigma_j)-G_s(i,j),\\
 0&\le C_{s,q}(i,j)\le G_s(i,j),\\
 0&\le m_{s,q}(i)
   =\int_0^q\operatorname{Cov}_{\mu_{s,r}}(\sigma_i,U)\,dr
   \le q\,b_{i,s}(U).
 \end{split}
 \tag{LPR28}
\]
The second line follows either from the finite positive-field GHS proof
in TSc13 or the finite DSS comparison adopted in WC12. All external
fields used for the first line and the GHS version are nonnegative.
No signed-field four-point or thermal-score inequality is invoked.
Combining the second and third lines with
\(E\sigma_i\sigma_j=C_{ij}+m_im_j\) yields
\[
 0\le E_{\mu_{s,q}}(\sigma_i\sigma_j)-G_s(i,j)
    \le q^2b_{i,s}(U)b_{j,s}(U)
    \le q^2b_i(U)b_j(U).
 \tag{LPR29}
\]
Global flip symmetry supplies the same statement for real negative q.

Differentiate the two exact normalizers in LPR27:
\[
 \partial_s\log M_s(q)
 =-\sum_et_e\{E_{\mu_{s,q}}(\sigma_i\sigma_j)-G_s(i,j)\}.
 \tag{LPR30}
\]
Consequently, at every real q,
\[
 \boxed{\quad
 0\le\log M_0(q)-\log M_1(q)
 \le q^2A_{\mathbf t}(U).
 \quad}
 \tag{LPR31}
\]
In particular, integrating the positive-field covariance bound twice in
q at s=0 gives \(M_0(q)\le e^{q^2\mu U^2/2}\), and
\[
 0\le M_0(q)-M_1(q)
 \le q^2e^{q^2\mu U^2/2}A_{\mathbf t}(U).
 \tag{LPR32}
\]
For an absolutely summable source, its finite truncations converge
uniformly as spin functions. At fixed q and finite \(\mathbf t\),
the normalized magnetic densities and the transforms therefore converge
uniformly; their denominators remain positive. The attachment sums
increase to their full nonnegative values. This passes LPR28--32 to the
stated infinite source without defining a nonsummable field or mixing
the source truncation with a scaling limit.

## 6. Every fixed mixed moment and the complex finite-source transform

On the physical weakening interval, GKS also implies for every finite
spin tuple \((x_1,\ldots,x_n)\)
\[
 d(x_1,\ldots,x_n)
 :=\mu(\sigma_{x_1}\cdots\sigma_{x_n})
   -\mu_1(\sigma_{x_1}\cdots\sigma_{x_n})\ge0.
 \tag{LPR33}
\]
Repeated labels are first reduced by \(\sigma_x^2=1\). Odd tuples
have zero difference by symmetry, including after reduction.

For a nonnegative source U, its even moment differences are thus
nonnegative. At any fixed \(q>0\), the absolutely convergent expansion
of LPR32 gives for \(n\ge1\)
\[
 0\le \mu U^{2n}-\mu_1U^{2n}
 \le(2n)!q^{2-2n}e^{q^2\mu U^2/2}A_{\mathbf t}(U).
 \tag{LPR34}
\]
This extracts a nonnegative coefficient from an actual transform
difference; it does not infer a derivative inequality from an arbitrary
upper bound on an analytic function.

More generally take finitely many real absolutely summable sources
\(U_k=\sum_xu_{k,x}\sigma_x\), \(1\le k\le m\), and complex
parameters \(z=(z_1,\ldots,z_m)\). Define the positive source
\[
 U_{|z|}=\sum_x\Big(\sum_k|z_k|\,|u_{k,x}|\Big)\sigma_x.
 \tag{LPR35}
\]
Expand both endpoint exponentials into their spin-tuple series. Each
term's difference is the nonnegative number LPR33. Taking its coefficient
absolute value is bounded by replacing \(\sum_kz_ku_{k,x}\) with
\(\sum_k|z_k||u_{k,x}|\). Absolute convergence justifies termwise
subtraction and domination. Hence
\[
 \boxed{\quad
 \left|\mu e^{\sum_kz_kU_k}-\mu_1e^{\sum_kz_kU_k}\right|
 \le \mu e^{U_{|z|}}-\mu_1e^{U_{|z|}}
 \le e^{\mu U_{|z|}^2/2}A_{\mathbf t}(U_{|z|}).
 \quad}
 \tag{LPR36}
\]
No GKS or GHS assertion is made at a complex field. They were used only
at the real positive field in Section 5; the complex conclusion is a
coefficient domination under the two original zero-field endpoint laws.

Now let \(U_{k,a}=\Phi_a(f_k)\) for arbitrary fixed real Schwartz
functions on \(\mathbb R^3\); they may cross or meet the plane. Under
\(\mathrm E_\Delta\), the same lattice convolution proof as in WC
gives \(\mu U_{|z|,a}^2\le C_{f,\mathcal K}\) uniformly for z in
any fixed compact \(\mathcal K\subset\mathbb C^m\). LPR24--25 give
\(A_{\mathbf t_a}(U_{|z|,a})\le
C_{f,\mathcal K}a^{2\Delta-1}\|\mathbf t_a\|_2\). Thus
\[
 \boxed{\quad
 \sup_{z\in\mathcal K}
 \left|\mu e^{\sum_kz_k\Phi_a(f_k)}
       -\mu_1e^{\sum_kz_k\Phi_a(f_k)}\right|
 \le C_{f,\mathcal K}a^{2\Delta-1}\|\mathbf t_a\|_2
 \le C_{f,\mathcal K}c_\beta^{-1/2}
             a^{2\Delta-1}\sqrt{D_{\mathbf t_a}}.
 \quad}
 \tag{LPR37}
\]
Each fixed-mesh transform is entire: the Schwartz source is absolutely
summable and hence is a bounded spin function at that fixed mesh.
Cauchy's integral formula on a fixed larger polydisc consequently gives
the same rate, with an order-dependent constant, for every fixed mixed
derivative. In particular, for every fixed n and every real Schwartz
\(f_1,\ldots,f_n\),
\[
 \boxed{\quad
 \left|\mu\prod_{k=1}^n\Phi_a(f_k)
       -\mu_1\prod_{k=1}^n\Phi_a(f_k)\right|
 \le C_{f_1,\ldots,f_n,n}a^{2\Delta-1}\|\mathbf t_a\|_2.
 \quad}
 \tag{LPR38}
\]
For odd n the difference is exactly zero. A direct alternative to Cauchy
is to bound the absolute mixed coefficient using LPR33 by the nth moment
difference of the positive source \(\sum_k|u_{k,x}|\), and then use
LPR34. This also retains every source coincidence.

The conclusion is equality of all fixed limiting moments and finite-source
transforms **if such limits exist**, under the displayed small-cost
condition. The original fixed pure power is not selected or proved here.
No complete field law, non-Gaussian amplitude, OS stress, or conformal Ward
identity is inferred from perturbation stability. A full random-distribution
transfer would additionally state and use the appropriate field-tightness
argument; it is not silently replaced by this finite-source result.

## 7. Exact attribution, duplicate boundary, and remaining route

All remote references in this section were fixed at
`93a401730c0d8262bf7eeeee05d8dd5cc145657a`. No peer file was changed.

| Source | Exact body and this author's reading/use |
|---|---|
| Owned [CC](conditional-cumulant.md), blob `0f31bc91afb452a16bf23c863f7caef3dbb7d0ac` | Entire main manuscript read; CC3--4, CC14--19 give the actual full-plane function, sign, and physical tilt derivative. CC40--42 already give the generic finite-change chi-squared interface and induced-matching likelihood lower cost. Those are prior results. |
| Peer [NP](https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-nonlocal-response.md), current blob `64bcc43bd398df5147c082b02137f5be4c543b68` | Entire main read; NP4/NP12/NP15 prove the two-color finite-degree lower variance and actual quadratic Gram. LPR17--20 reproduce that method with the signed-coupling bounded-field scope needed at doubled likelihood. No claim to invent the derivative mechanism. The existing review's opening identity/verdict was read, not newly fully audited. |
| Owned [WC](weak-channel.md), blob `d180a5478cda0df5ca1f3f59d9f7151a3be67430` | Sections 1, 3, and 5--6's explicit envelope/Schwartz convolution range read; WC12--16 give the finite DSS comparison and exact fixed-source passage; WC26--28 give LPR23--24 and Section 6's uniform moment scale. No new full independent audit of WC or DSS is claimed. |
| Owned [TSc](thermal-score.md), blob `996583be3ed60e859e04ef3fff855c8f1757d750` | Entire main read from its canonical remote path. TSc13 proves the needed positive-field GHS sign for arbitrary finite nonnegative couplings; TSc17 records the all-label zero-field pair-covariance bound. Its previous Riccati theorem remains its own result. |
| Peer [QR](https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-pair-coercivity.md), blob `a9567a4a5df502e379255cda5002241024ddaebe` | Sections 4--6 read fully for duplicate scope, not a new whole-manuscript review. QR13--17 already pay signed quadratic response invisibility, range \(r_a=o(a^{-(2\Delta-1)})\), degree \(D_a=o(a^{-(4\Delta-2)})\), and necessary effective pair count; QR explicitly identifies the CC conditional-covariance response. None is claimed new here. |
| Peer [PL](https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/plane-local-polynomial-response.md), blob `4cb8d1d89e65e82b48406d5a9f982c8592dd6166` | Sections 5--7 read; fixed-range arbitrary local-function sums and the CC interpretation are prior. PL does not make a finite exponential of an extensive local score a fixed-range polynomial. |
| Peer [PV](https://github.com/TheorySwampland/ising-model/blob/93a401730c0d8262bf7eeeee05d8dd5cc145657a/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch28-range-tracked-plane-projection.md), blob `94cc6f3b3690d1b07eac4194900b875fa3f1c322` | Sections 2--6 read; its explicit \(o(\sqrt{\log(1/a)})\) range and ordinary projection/error identity are prior and not imported as new mathematics. |

The initial local-quadratic/range candidate was abandoned as a new result
after this exact duplicate check. The physical finite-weakening path,
its use of \(G_s\le G_0\), and the idea to price the full nonuniform
coefficient vector through the doubled-likelihood interval were supplied
by root. `audit_scale` developed the signed finite-energy proof, complete
full-plane summation, and the positive-source transform extension. Root
also contributed the signed mixed-moment coefficient-domination
interpretation; `audit_scale` wrote its full complex-parameter version.
Both are mathematical contributors and neither should issue an
independent-review vote on this manuscript.

Targeted GitHub code searches for plane weakening/thinning/likelihood
combinations and for resolvent returned no matches through the available
search endpoint. They do not certify repository-wide novelty. The actual
duplicate judgment above rests on the stated source bodies and read
sections, not on those empty search results. No external priority claim
is made.

The finite theorem applies to weakening **actual original NN plane
couplings**, with nonnegative endpoint couplings. It does not establish
the same result for arbitrary bounded-chi-squared plane densities, a
general nonlinear local tilt, or positive strengthening. A finite
exponential of a local extensive score generally has long monomials,
which is why the finite path and its likelihood cost had to be proved.
Arbitrary nonlocal pair interactions are not freely inserted into the
signed-cost argument: their endpoint degree and incident-strength bounds
would change. Dense nonlocal plane observables, full conditional variance,
and the positive CC26 target outside the paid local classes remain open.

There was no mathematical program, enumeration, simulation, symbolic
checker, or old checker rerun. The proof is analytic. This author wrote
only this assigned new manuscript and its assigned message record; root
rules, other units, old main bodies, and old reviews were left unchanged.
The original fixed-power full-real-mesh non-Gaussian OS conformal-limit
problem has neither been solved nor strictly refuted.
