# The actual boundary gluing norm and limits of source truncation

Written 2026-10-07 by the current-mixing investigator, unit Ising 3.3.3. The source checkpoint is [f245ef496b4de1c8fba44871c6b1f1f2afa9163c](https://github.com/TheorySwampland/ising-model/commit/f245ef496b4de1c8fba44871c6b1f1f2afa9163c). All peer sources were read only.

The microscopic separating-plane prediction error has an exact zero-field gluing norm: the random boundary-field partition denominator cancels after squaring against the true plane marginal. This gives a concrete original-model remainder, with its norm and source coefficients retained. A positive source-order truncation of its numerator captures exponentially little of that numerator's norm. Separately, an actual source-plus-vacuum component has at least order \(R^{1/3}\) plane contacts with fixed positive probability on a deterministic sequence of critical record scales, without a power-law or field-limit premise.

These conclusions identify two limits of using the newly available small-source local current theorem in the Markov route. Neither positive truncation result estimates the signed gluing residual. No microscopic-plane sufficiency, Gaussian exclusion, non-Gaussian field limit, trace construction or conformal covariance is proved.

## 1. A zero-field gluing norm for the actual conditional remainder

Let \(\Gamma=\Lambda_N\) be a finite free nearest-neighbor box symmetric about \(x_1=0\), at a fixed homogeneous \(\beta>0\). Write \(H=\Gamma\cap\{x_1>0\}\), \(B=\Gamma\cap\{x_1=0\}\), and \(\theta H\) for the other half. A site \(z\in B\) has one neighbor \(z^\uparrow=z+e_1\) in \(H\). Put \(t=\tanh\beta\).

Let \(\mu_H^0,\mu_B^0\) denote the free zero-field Ising laws on the induced half-box and plane respectively. They do not include the normal bonds. For \(b\in\{\pm1\}^B\), define two actual finite polynomials

\[
\begin{aligned}
V(b)&=E_H^0\prod_{z\in B}(1+t b_z\sigma_{z^\uparrow})
 =\sum_{\substack{S\subset B\\ |S|\ {\rm even}}}
t^{|S|}g_H(S^\uparrow)b_S,\\
U_X(b)&=E_H^0\left[X\prod_{z\in B}(1+t b_z\sigma_{z^\uparrow})\right]
 =\sum_{\substack{S\subset B\\ |S|\ {\rm odd}}}
t^{|S|}E_H^0[X\sigma_{S^\uparrow}]b_S.
\end{aligned}
\tag{SG1}
\]

Here \(X=\sum_{x\in H}w_x\sigma_x\), with \(w_x\ge0\), not all zero. Repeated spin locations inside a coefficient are reduced by symmetric difference. Every displayed coefficient is nonnegative by GKS. Although the Walsh values \(b_S\) have signs, \(V(b)>0\) pointwise: it is the half-box partition function with fields \(\beta b_z\) on \(z^\uparrow\), divided by \(Z_H^0(\cosh\beta)^{|B|}\).

Expanding each normal bond as
\(e^{\beta b_z\sigma_{z^\uparrow}}=\cosh\beta(1+t b_z\sigma_{z^\uparrow})\)
and integrating the two halves gives exactly

\[
d\mu_B(b)=\frac{V(b)^2}{E_B^0V^2}\,d\mu_B^0(b),
\qquad
m(b):=E_\Gamma[X\mid\sigma_B=b]=\frac{U_X(b)}{V(b)}.
\tag{SG2}
\]

Reflection makes the two half partition functions equal. Thus the factor is a square; it is not a first power or an independently chosen boundary density.

For every real plane observable \(P(b)\),

\[
\boxed{
E_\Gamma|m-P|^2
=\frac{\|U_X-PV\|_{L^2(\mu_B^0)}^2}
{\|V\|_{L^2(\mu_B^0)}^2}.
}
\tag{SG3}
\]

In particular, for any given finite-dimensional space \(\mathcal P\) of functions of the finite plane spins, its orthogonal regression defect is

\[
D_{\Gamma,\mathcal P}(X)
=
\frac{1}{\|V\|_0^2}
\inf_{P\in\mathcal P}\|U_X-PV\|_0^2.
\tag{SG4}
\]

This is an actual zero-field half-box/plane expression. The random-field partition denominator disappears from its quadratic norm. The remaining question is whether the difference \(U_X-PV\), with its signed coefficient cancellations, can be made small by a fixed collection of smooth plane statistics and a bounded degree, uniformly in the lattice scale.

If \(P(b)=\sum_A p_A b_A\), the coefficient vector of \(PV\) is the XOR convolution

\[
(p*v)_S=\sum_Ap_Av_{S\triangle A},
\qquad
v_S=t^{|S|}g_H(S^\uparrow)\mathbf1_{\{|S|\ {\rm even}\}}.
\tag{SG5}
\]

The plane Gram form is

\[
\|F\|_0^2
=\sum_{S,T}f_Sf_T\,g_B(S\triangle T).
\tag{SG6}
\]

All entries in this Gram matrix are nonnegative; it is positive definite on the full Walsh basis because the finite plane law has full support. Signed cancellations in SG3 cannot be discarded when bounding the infimum.


### 1.1 The strong approximation required by the original route

The original unit's [markov-non-gaussian-route.md](../../critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md), (3)–(7), requires a uniform approximation as the lattice spacing decreases. To state its quantifiers without presupposing a scaling limit, fix prospective normalization parameters \(c>0\), \(1/2<\Delta<1\), a real nonnegative \(f_+\in C_c^\infty(\{x_1>0\})\), and a fixed linearly independent countable family of compactly supported smooth plane tests \(h_1,h_2,\ldots\). Their span is dense in the plane Schwartz topology. Define the finite spin sums

\[
X_a=c\,a^{3-\Delta}\sum_x f_+(ax)\sigma_x,\qquad
T_a(h)=c\,a^{2-\Delta}\sum_{z\in\mathbb Z^2}h(az)\sigma_{(0,z)}.
\]

These are definitions for candidate constants, not an assertion that the model has this exponent or normalization. For \(M\ge1\), let \(\mathcal P_{a,M}\) be the space of polynomials of degree at most \(M\) in \(T_a(h_1),\ldots,T_a(h_M)\). The probes and degree cutoff are fixed independently of \(a\). Once a symmetric finite box contains their supports, this is a fixed finite-dimensional space of spin functions at that \(a\); coincident monomials are identified as functions.

For every fixed \(a,M\), the outer-volume limit

\[
D_{a,M}^{\infty}
:=
\lim_{N\to\infty}
\frac{\displaystyle
\inf_{P\in\mathcal P_{a,M}}
\|U_{X_a,N}-P V_N\|_{L^2(\mu_{B_N}^0)}^2}
{\|V_N\|_{L^2(\mu_{B_N}^0)}^2}
\tag{SG4a}
\]

exists in the prescribed critical free state. Here is the required finite proof. Use a basis of \(\mathcal P_{a,M}\) that is linearly independent as functions on its fixed finite support. The exact reflection/DLR identity gives \(\|m_{a,N}\|_2^2=E_N[X_aX_a^-]\). If \(b_N\) is the vector of mixed moments with \(X_a\) and \(G_N\) is that basis's Gram matrix, then the finite defect equals \(E_N[X_aX_a^-]-b_N^{\mathsf T}G_N^{-1}b_N\). Every entry involves finitely many spin moments. Their free-volume limits exist. Finite energy gives full support to the limiting marginal on this fixed finite spin set, so its Gram matrix is positive definite. Its inverse therefore converges as well. This proves SG4a without postulating a limiting conditional law given an infinite plane.

The unproved strong approximation target is precisely

\[
\boxed{
\lim_{M\to\infty}\limsup_{a\downarrow0}
D_{a,M}^{\infty}
=
\lim_{M\to\infty}\limsup_{a\downarrow0}\lim_{N\to\infty}
\frac{\displaystyle
\inf_{P\in\mathcal P_{a,M}}\|U_{X_a,N}-P V_N\|_0^2}
{\|V_N\|_0^2}
=0.
}
\tag{SG4b}
\]

If one studies a hypothetical Gaussian scaling subsequence instead, both occurrences of \(a\downarrow0\) in SG4b are restricted to that very subsequence; separate joint trace passage is still required there. No common bulk/trace sequence or convergence law is supplied by SG1–SG4b.

The infimum allows regression coefficients to depend on \(a,N\). This is the original finite-space projection formulation. It is not, by definition alone, a theorem about a decoder with coefficients fixed before changing the mesh. Under the original route's additional joint Gaussian moment hypothesis, a fixed finite limiting Gram matrix is positive definite, and that separate fact passes the regression to a fixed Gaussian projection. Without such a hypothesis or another uniform approximation argument, the decoder quantifiers cannot be exchanged. SG4a only exchanges the outer volume with a fixed finite regression problem, where its proof is valid.

## 2. The positive norm expansion is an original current law

For an odd \(S\subset B\), put

\[
u_S=t^{|S|}\sum_{x\in H}w_xg_H(\{x\}\triangle S^\uparrow).
\]

Then

\[
\|U_X\|_0^2
=\sum_{S,T\ {\rm odd}}u_Su_Tg_B(S\triangle T).
\tag{SG7}
\]

This is a positive sum. Its normalization defines a probability on \((S,T)\).

For fixed \(x,y\in H\), apply the high-temperature expansion to the original source-current parity law on \(\Gamma\), with source set \(\{x,\theta y\}\). The odd normal bonds from \(B\) to \(H\) form \(S\), and those from \(B\) to \(\theta H\) form \(T\). The remaining parity constraints are

\[
\partial\eta_H=\{x\}\triangle S^\uparrow,\qquad
\partial\eta_{\theta H}=\{\theta y\}\triangle\theta T^\uparrow,\qquad
\partial\eta_B=S\triangle T.
\tag{SG8}
\]

Summing the parity weights in each of the three induced subgraphs yields a source-independent product of their vacuum high-temperature partitions, times

\[
t^{|S|+|T|}
g_H(\{x\}\triangle S^\uparrow)
g_H(\{y\}\triangle T^\uparrow)
g_B(S\triangle T).
\]

Thus the normalized positive expansion in SG7 is precisely the crossing-parity law under the original single-current mixture

\[
\mathbb Q_X
=\sum_{x,y\in H}
\frac{w_xw_yG_\Gamma(x,\theta y)}
{E_\Gamma[XX^-]}\,
\mu_{\{x,\theta y\}}^\Gamma,
\qquad X^-=\theta X.
\tag{SG9}
\]

The weights sum to one. No sourceless augmentation is used in SG8–SG9. The full integer-current law is retained; its parity marginal was summed exactly via cosh/sinh.

The analogous normalized positive expansion of \(\|V\|_0^2\) is the crossing-parity law of the original vacuum current \(\mu_\varnothing^\Gamma\), with both \(S,T\) even.

## 3. A low-order positive surface expansion has exponentially small norm

Fix an integer \(R\ge1\), and assume \(\Gamma\) contains the two layers
\(\{0,1\}\times[-R,R]^2\). For
\(j=0,\ldots,R-1\) and \(\ell=-R,\ldots,R\), choose the plaquette with vertices

\[
(0,-R+2j,\ell),\quad
(0,-R+2j+1,\ell),\quad
(1,-R+2j+1,\ell),\quad
(1,-R+2j,\ell).
\tag{SG10}
\]

There are \(m_R=R(2R+1)\) vertex-disjoint plaquettes. Each contains exactly two upward normal bonds. Under any feasible source-current law, the exact parity marginal has weights proportional to \(t^{|\eta|}\) in one fixed boundary sector.

Partition the parity configurations into orbits generated by toggling these disjoint cycles. Conditional on an orbit, the toggles are independent, and both values of each toggle have probability at least

\[
\varepsilon_\beta=\frac{t^4}{1+t^4}.
\tag{SG11}
\]

Indeed, the weights of the two possible cycle configurations are \(t^q,t^{4-q}\), \(q\in\{0,1,2,3,4\}\).

For each selected pair of upward normal bonds, let \(Z_i\) indicate that at least one of their parities is odd. If the two reference parities differ then \(Z_i=1\) always; if they agree, toggling switches the pair from \(00\) to \(11\) or conversely. Conditional on the orbit, the \(Z_i\) are independent and \(P(Z_i=1)\ge\varepsilon_\beta\). Therefore the upward crossing-source cardinality satisfies

\[
|S|\ge\sum_{i=1}^{m_R}Z_i,\qquad
\boxed{
\mu_A^\Gamma\!\left(|S|<\frac{\varepsilon_\beta m_R}{2}\right)
\le e^{-\varepsilon_\beta m_R/8}.
}
\tag{SG12}
\]

One can prove the last estimate directly by applying exponential Markov to \(e^{-\sum Z_i}\); the exponent uses \(1/2-e^{-1}>1/8\). The bound is uniform in the graph beyond the selected patch, every feasible source set \(A\), and its cardinality. This is the same exact orbit mechanism as peer 3.3.2 [full-current-boundary-source.md](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-current-boundary-source.md), CP7–CP15, here applied to the actual normal-bond parity source set in SG8 rather than the source set created by revealing a cube.

Let \(U_X^{\le K}\) retain only the terms in SG1 with \(|S|\le K\), and take \(K<\varepsilon_\beta m_R/2\). Positivity and SG9 identify

\[
\frac{\|U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
=\mathbb Q_X(|S|\le K,\ |T|\le K),
\qquad
\frac{\langle U_X,U_X^{\le K}\rangle_0}{\|U_X\|_0^2}
=\mathbb Q_X(|T|\le K).
\tag{SG13}
\]

Use SG12 and its reflected version in each current component of the mixture. It follows that

\[
\boxed{
\frac{\|U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
\le e^{-\varepsilon_\beta m_R/8},\qquad
\frac{\|U_X-U_X^{\le K}\|_0^2}{\|U_X\|_0^2}
\ge1-2e^{-\varepsilon_\beta m_R/8}.
}
\tag{SG14}
\]

The same assertions hold with \(U_X\) replaced by \(V\).

Thus fixed source order, and in particular \(K=o(\log R)\), cannot approximate the positive numerator or vacuum surface expansion in its own exact gluing norm. This holds in the actual model for every fixed \(\beta>0\). It does not exclude a low-degree predictor \(P\): \(PV\) retains the extensive vacuum factor and can cancel with \(U_X\). It rules out the specific step of discarding all high-order positive surface terms before performing that cancellation.

## 4. Even the marked total component can have polynomially many plane contacts

This section specializes to the prescribed critical free model on \(\mathbb Z^3\), with original full integer currents. It uses the already established all-scale bound

\[
\chi_R=\sum_{|z|_\infty\le R}G(z)\ge c_\chi R^{4/3}
\tag{SG15}
\]

and the MMS comparisons
\(g(|z|_1)\le G(z)\le g(|z|_\infty)\), where \(g(r)=G(re_1)\) is nonincreasing.

Fix \(q\in(5/3,2)\), for example \(q=11/6\). The sequence \((r+1)^qg(r)\) is unbounded. Otherwise \(g(r)\le C(r+1)^{-q}\), and the three-dimensional shell sum would give \(\chi_R\le CR^{3-q}=o(R^{4/3})\), contradicting SG15.

Choose record locations \(n_j\to\infty\) satisfying

\[
(n_j+1)^qg(n_j)
=\max_{0\le r\le n_j}(r+1)^qg(r),
\qquad R_j=\lfloor n_j/16\rfloor.
\tag{SG16}
\]

After removing repetitions and small initial values, \(R_j\to\infty\). Write \(R=R_j\), \(h_j=g(n_j)\). The record property gives

\[
g(r)\le h_j\left(\frac{n_j+1}{r+1}\right)^q
\quad(0\le r\le n_j).
\tag{SG17}
\]

The three-dimensional shell count, \(q<3\), and the lower MMS comparison imply

\[
\chi_R\asymp_q (R+1)^3h_j.
\tag{SG18}
\]

For the lower bound, every \(z\in\Lambda_R\) satisfies \(|z|_1\le3R\le n_j\), hence \(G(z)\ge h_j\). For the upper bound, sum SG17 over shells up to \(R\), and use \((n_j+1)/(R+1)\le16\).

The crucial two-dimensional sum uses the stricter \(q<2\):

\[
\chi^{\rm pl}_{2R}:=
\sum_{\substack{z_1=0\\|z|_\infty\le2R}}G(z)
\le C_qh_j(n_j+1)^q
\sum_{r=0}^{2R}(r+1)^{1-q}
\le C_q(R+1)^2h_j.
\tag{SG19}
\]

The \(r=0\) contribution is retained. No pointwise all-scale exponent is assumed.

Let

\[
A_R^\pm=\pm3Re_1+\Lambda_R,\qquad
\Pi_R=\{0\}\times[-R,R]^2.
\]

For arbitrary \(x\in A_R^+\), \(y\in A_R^-\), sample the original independent pair \((\mathbf n_1,\mathbf n_2)\sim\mu_{\{x,y\}}\otimes\mu_\varnothing\). Let \(C_x\) be its total component of \(x\), and

\[
M_R=|C_x\cap\Pi_R|.
\]

Every distance from \(x\) or \(y\) to \(z\in\Pi_R\), and the source separation \(x-y\), has \(\ell^1\) norm at most \(12R\le n_j\), and \(\ell^\infty\) norm bounded below by a fixed positive multiple of \(R\). MMS and SG17 give

\[
G(x-z)\asymp_q h_j,\qquad
G(y-z)\asymp_q h_j,\qquad G(x-y)\asymp_q h_j.
\tag{SG20}
\]

The exact current one-hit identity and two-hit inequality are

\[
P(z\in C_x)=\frac{G(x-z)G(y-z)}{G(x-y)},
\]

\[
P(z,v\in C_x)\le
\frac{G(x-z)G(z-v)G(v-y)+G(x-v)G(v-z)G(z-y)}
{G(x-y)}.
\tag{SG21}
\]

They are [ADC, arXiv:1912.07973v4, Proposition A.3, (A.10)–(A.11)](https://arxiv.org/html/1912.07973v4#A1.SS2). The repeated-marker case is bounded by the same right side. Equations SG19–SG21 imply

\[
E M_R\asymp_q(R+1)^2h_j\asymp_q\chi_R/(R+1),
\qquad
E M_R^2\le C_q[(R+1)^2h_j]^2.
\tag{SG22}
\]

For the second moment, sum \(C_qh_jG(z-v)\) over \(z,v\in\Pi_R\), use \(|\Pi_R|\le C(R+1)^2\), and then SG19.

Paley–Zygmund now proves an actual lattice statement: there are fixed \(c_1,c_2>0\) such that, uniformly over the displayed endpoints,

\[
\boxed{
P^{xy,\varnothing}\!\left(
M_{R_j}\ge c_1\frac{\chi_{R_j}}{R_j+1}
\right)\ge c_2
\quad\text{for every sufficiently large }j.
}
\tag{SG23}
\]

In particular the threshold is at least \(cR_j^{1/3}\). Using the separately established strict \(\chi_R/R^{4/3}\to\infty\), it is \(R_j^{1/3}\) times a factor tending to infinity. That strict improvement is optional; SG15 suffices for SG23.

The statement also holds for every deterministic probability mixture of these endpoint pairs. In particular, let \(w^+,w^-\) be deterministic nonnegative arrays supported respectively in \(A_R^+,A_R^-\), neither identically zero. The normalized mixture weights

\[
q_{xy}=\frac{w_x^+w_y^-G(x-y)}
{\displaystyle\sum_{u\in A_R^+}\sum_{v\in A_R^-}
w_u^+w_v^-G(u-v)}
\tag{SG23a}
\]

sum to one and preserve SG23. No smoothness, reflection matching or additional geometric assumption on these weights is needed; weights selected using the sampled current are not covered by this assertion.

The component is the total of an original pair current and an independent vacuum current. It may include vacuum paths attached to the source component; the assertion is not for the original pair-current component alone. Components disjoint from both sources have been discarded. Thus discarding those unmarked components still leaves a natural marked-total record with polynomially many plane contacts with a fixed positive probability on the record subsequence. Retaining every such contact cannot be approximated, with an error tending to zero, by retaining only \(o(\log R_j)\) contacts.

The probability lower bound is a positive constant, not a probability tending to one. The theorem is asserted on the deterministic record sequence \(R_j\), not at every sufficiently large radius. It yields neither concentration around its mean nor a full scaling law for the contact number.

Plane contacts are vertex visits, and are not automatically the sources of a conditional current law. SG23 does not rule out a more selective backbone/first-entry record or an integration of many contacts. It precisely obstructs only the strategy retaining every marked-component plane contact while using a uniformly small source count.

The primary finite proof of SG21 uses finite free graphs. At each fixed \(R_j,x,y\), choose their boxes large enough that the finitely many positive correlations in the first moment and the source denominator are within fixed factors of their infinite values; finite correlations are bounded above by the infinite ones. The estimates SG22–SG23 then hold uniformly in all sufficiently large boxes. In the prescribed infinite current law they pass by the usual finite-source construction; at criticality the fixed-source total component is almost surely finite, so closed-component records provide the required finite truncation. No rate uniform in \(R_j\) for the volume exhaustion is claimed.

## 5. Why total tangential momentum is insufficient

For a \(d\)-fold boundary polynomial written with a kernel \(K_d(z_1,\ldots,z_d)\), simultaneous tangential translation differentiates by \(\sum_i\nabla_{z_i}\). Its Fourier multiplier is the total momentum \(k_1+\cdots+k_d\). A smoothing estimate in that variable does not suppress large individual momenta with small sum.

The elementary cubic identity makes this concrete. In a finite Fourier basis on a tangential array,

\[
\sum_z h(z)\sigma_z\sigma_{z+e}\sigma_{z+f}
\quad\text{has multiplier}\quad
\widehat h(-(k_1+k_2+k_3))
e^{i(k_2\cdot e+k_3\cdot f)},
\tag{SG24}
\]

up to the fixed Fourier normalization. The phase has modulus one for the entire microscopic Brillouin zone. Frequencies \(k_1=K,\ k_2=-K,\ k_3=0\) pass every total-momentum cutoff, even with \(K\) of order inverse lattice spacing.

This algebra does not prove a surviving nonlinear composite: the original unit's fixed local odd projection theorem in fact removes the renormalized spin component of every fixed local odd observable. To pass from that result to strong \(L^2\) plane sufficiency requires control uniform in the support, polynomial degree, relative-frequency kernels, and their coefficient/Gram norms. The new [\(k=o(\log N)\) theorem](logarithmic-source-cardinality.md) controls finite remote source sets in the original homogeneous current, not that supremum. For a bounded parity insertion its TV estimate can be applied after multiplication by the insertion's actual oscillation. A Walsh sum incurs its coefficient-weighted insertion norm. Neither that norm nor the inverse Gram norm of all microscopic plane polynomials is uniformly bounded by the theorem.

The exact gluing residual SG3 is one way to keep the required norm visible. Bounds for positive Taylor averages with a bounded normalized source parameter can control their own source-order tails; SG12–SG14 show that the fixed microscopic boundary couplings in this conditional problem have an entirely different positive source-order distribution. Neither the positive-tail bound nor control of \(k_1+\cdots+k_d\) estimates the signed quotient residual \(U_X-PV\).

## 6. Provenance, proof scope and review record

Every immutable repository source below is identified at the initial remote-main checkpoint f245ef496b4de1c8fba44871c6b1f1f2afa9163c. These source paths are relative to the repository root. Review status in another unit was not treated as a proof in itself.

| Source path | Git blob | Reading and use |
|---|---|---|
| research/critical-3d-ising-conformal-limit/work/markov-non-gaussian-route.md | 695c16a17507d62f26aa7a051770ab11c870bdd8 | Complete finite-plane projection criterion, reversed-limit obstruction, trace-vs-germ distinction |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/boundary-response.md | 622088025b787697c1551857dc269369bb8f55ed | Complete actual DSS response, deleted-graph martingale, sparse-query budgets, and record construction |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/review-boundary-response.md | d8d0fffc64cc293c36f372e427b90bdd67f9f716 | Sections 1–7 and the opening of Section 8, finite-graph and volume-limit checks; no inference of plane sufficiency |
| research/critical-3d-ising-conformal-limit/work/boundary-regression-bound.md | 8869d7cf49d1b57d023c80f8ea7dc925467c58b4 | Complete mixed-field fourth-cumulant remainder, actual collapsed odd composites and retained norm obstruction |
| research/critical-3d-ising-conformal-limit/work/boundary-regression-obstruction.md | 9162ad31f6d595ffc49f70bb62cc9fc6494bfa26 | Sections through the finite cubic regression and nearest-neighbor cell, including the increasing-Gram-dimension problem |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/full-current-boundary-source.md | c409a10e3dc66e9f5a43d6a271b9a6dbdec89108 | Complete CP1–CP16; exact integer-to-parity and plaquette-orbit calculation reused in SG10–SG12 |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/regular-annuli-susceptibility-upgrade.md | c952f5895a4d4627b8a140022169b56ca6ddb574 | Complete prior reading; Section 2 fixes the actual all-scale susceptibility premise and its source provenance |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/susceptibility-tangent-budget.md | 6aad6cd5c57294c671387475d03064ef6e244fff | Previously adopted susceptibility proof; Section 1 retains all-scale quantifiers |
| research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md | 4e52753101323f8d104c95965d2e9829aebdff97 | The original \(\chi_R\ge cR^{4/3}\) input, adopted through the complete own-unit source chain above |
| research/critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md | 291f4e8547cb2201c2b0be9a8de993ea032d4d8b | The optional strict \(\chi_R/R^{4/3}\to\infty\), through that same source chain |
| research/critical-3d-ising-conformal-limit/work/current-boundary-comparison.md | 763f60aee4eaa5778228597fa431cd8b34b97379 | Finite source convention, one/two-hit identities and bulk cluster-mass argument; plane calculation proved separately here |
| research/critical-3d-ising-conformal-limit/work/local-odd-projection.md | 40cf3fb0a2a7ea00f7eb6ac4f6a7415c2bc98bdd | Fixed local odd response, finite parity score and separated factorization |
| research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/local-odd-cluster-source-channel.md | 41eafa7271c43aad16f3ea91eda8871e404ea3f0 | Sections 7–8, finite source surgery, local response and growth of its spin-sup-norm operator norm |

The original susceptibility source pair was already fixed in the own-unit adoption at [21bffd256553e5c1d07b0ba5a71c80418b238a84](https://github.com/TheorySwampland/ising-model/commit/21bffd256553e5c1d07b0ba5a71c80418b238a84); its blobs agree with the present checkpoint. No new exponent is postulated in SG15–SG23.

Primary sources reopened in this investigation were [Ding–Song–Sun, arXiv:2107.09243v3, Theorem 1.1 and Corollary 1.3](https://arxiv.org/html/2107.09243v3#S1), to verify the limits of the mixed-field comparison, and [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Proposition A.3 and its finite proof](https://arxiv.org/html/1912.07973v4#A1.SS2), for SG21. The current identities are dimension-independent statements in their finite proof, and their use here does not import a four-dimensional critical conclusion.

The new calculation is the exact zero-field gluing norm together with its positive-expansion truncation bound, and the plane-contact lower bound on critical record scales. The latter adapts peer 3.3.5's record method: the stronger available susceptibility forces unbounded records with \(5/3<q<2\). The range \(q<2\) is exactly what makes the plane susceptibility sum SG19 finite at the required order. Neither the record method nor the plaquette mechanism is claimed as a new general technique.

The initial SG1–SG14 scratch calculation received independent review of the normal-bond expansion, source-mixture normalization and plaquette estimate. Root separately reconstructed the record and Paley–Zygmund chain. The present complete file has added the fixed outer-volume proof SG4a and the strong-approximation quantifiers SG4b; final-file independent reviews are to cover these exact additions and SG15–SG23. No simulation, count truncation or automated proof claim is involved. All old files and peer units remained unchanged.
