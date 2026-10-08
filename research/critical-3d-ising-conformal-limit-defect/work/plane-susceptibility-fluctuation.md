# Averaged susceptibility fluctuation on a complete plane

Research date: 2026-10-08. This derivation proves a subextensive matching-law fluctuation bound for the actual conditional susceptibility of a finite reflected row source given the complete physical plane. Its \(L^2\) size is \(O_{\beta,K}(\sqrt N[1+\log(2N)]^{3/2})\), uniformly in the source amplitude and observation cardinality. The same bound controls transport to an actual mixed-source plane law in the direction covered by the existing outgoing order-two Rényi theorem.

The argument uses conditional independence only in reflection-symmetric finite free boxes. A conditional-variance comparison with finite observations passes the estimate to the canonical complete plane without asserting a canonical halfspace factorization. The resulting transport bound retains both the conditional-susceptibility law and the comparison law. It does not prove the requested logarithmic entropy between uniform endpoint plane laws.

The later [higher-moment theorem](plane-susceptibility-higher-moment.md) extends the matching-law bound to \(L^p\) for every finite \(p\ge2\), and proves absolute moment convergence under the actual mixed law when \(8\beta^2K^2|t-s|^2<1\). The [endpoint transport theorem](endpoint-susceptibility-transfer.md) keeps the defining susceptibility \(U_{N,s}\) under the opposite actual endpoint \(P_t\): its normalized absolute error vanishes when \(N|t-s|^4[\log(2N)]^2\to0\), or under \(N|t-s|^4\log(2N)\to0\) when both defining amplitudes stay in a fixed interior interval. Fixed-strength endpoint transport and an absolute logarithmic susceptibility error remain unresolved.

## Statement

Put \(\beta=\beta_c\), \(K=K_{\rm IR}\), and use raw row energies and their physical normalization

\[
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
E_i=2\beta X_i,\qquad
B_N=\sum_{i=-N}^{N}E_i,\qquad N\ge1.
\tag{1}
\]

Let \(\mu=\mu_{N,u}\), \(0\le u\le1\), be the actual reflected finite-segment law of the plane and slab transfer theorems. More generally, the proof applies to any reflection-symmetric nearest-neighbor zero-field background with \(|\kappa_e|\le\beta\), reflected by \(z\mapsto-z\), with the source in (1). Let \(\mathscr P\) be the sigma-field of all physical spins in the plane \(z=0\), let \(P=\mu|_{\mathscr P}\), and define the actual conditional susceptibility

\[
U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P).
\tag{2}
\]

All its moments exist because \(B_N\) is a bounded finite source. There is an explicit constant \(T_N\), defined in (5)–(8), such that

\[
\boxed{\quad
\|U_{N,u}-\operatorname{Var}_{\mu_{N,u}}B_N\|_{L^2(P)}\le T_N,
\qquad
\|U_{N,u}-P(U_{N,u})\|_{L^2(P)}\le T_N,
\quad}
\tag{3}
\]

\[
T_N=O_{\beta,K}\!\left(\sqrt N[1+\log(2N)]^{3/2}\right).
\tag{4}
\]

The same \(T_N\) bounds either norm when conditioning on any finite subset of the plane. It is uniform in the reflected background, source amplitude, finite box, and transverse width. The first comparison in (3) uses the deterministic unconditional variance; it does not assert that the mean conditional variance equals that variance.

Retain the outward-reference constants from [signed-spatial-third-response.md](signed-spatial-third-response.md):

\[
q=\sqrt{\pi^2/3-1},\qquad
b=\max\{1,2K\},\qquad
\rho=(8qb)^{-1},\qquad
A_*=8b^2q^2.
\tag{5}
\]

Define the following quantities; \(\log\) is natural and \(\log_2\) has base two:

\[
z_N=\log(2N),\quad
a_N=8b^2z_N,\quad
M_N=3A_*N,\quad
m_N=\max\{2,\lceil\log_2(M_N/a_N)\rceil\},\quad
R_N=\frac{8a_Nm_N^2}{\rho^2},
\]

\[
d_*=8\beta^2K^2,\qquad
Q_N=(2\beta)^4NR_N,\qquad
V_N=\sqrt{Q_N+2d_*^2z_N^2}.
\tag{6}
\]

For the score interpolation set

\[
p_N=2\lceil z_N\rceil+4,\qquad
\vartheta_N=\frac{p_N-4}{2(p_N-2)},\qquad
W_N=\left([2e^{1/16}p_N!]^{1/p_N}\frac{2\beta\sqrt N}{\rho}\right)^2,
\]

\[
G_N=(d_*z_N)^{\vartheta_N}W_N^{1-\vartheta_N},\qquad
K_N^{\rm bd}=4\beta^2+\frac{2\pi^2}{3}d_*+2d_*z_N.
\tag{7}
\]

Here \(K>0\) is the fixed standing infrared constant. One admissible constant in (3) is

\[
\boxed{\quad
T_N=2V_N+2G_N+K_N^{\rm bd}+(4\beta+2\sqrt{G_N})^2.
\quad}
\tag{8}
\]

These constants are not optimized.

## Inherited input

The proof uses three established interfaces, without differentiating a Fisher inequality or repeating their original derivations.

First, the [signed energy comparison](signed-spatial-third-response.md#positive-outward-comparison) and critical infrared estimate give, in every original critically dominated background,

\[
|\operatorname{Cov}(E_i,E_j)|\le\frac{d_*}{|i-j|^2}\quad(i\ne j),
\qquad \operatorname{Var}E_i\le4\beta^2.
\tag{9}
\]

Second, for every finitely supported real unit row vector \(v\), the finite-volume auxiliary tilt \(\kappa+xv\) is defined for \(|x|\le\rho\), including outward tilts at saturated original couplings. Its row covariance satisfies

\[
|\operatorname{Cov}_{\kappa+xv}(X_i,X_j)|\le8b^2(1+|i-j|)^{-2}.
\tag{10}
\]

Its centered complex normalization has modulus at least \(15/16\) on \(|x+iy|\le\rho\), by the zero-free disk proved in [the complex covariance estimate](signed-spatial-third-response.md#complex-covariance-and-differentiation). The covariance operator bound following from (10) is \(A_*\), and \(A_*\rho^2=1/8\).

Third, the established [uniform score moment](signed-spatial-third-response.md#uniform-score-moment) gives, for every real finite row vector \(d\) and integer \(p\ge1\),

\[
\left\|\sum_i d_i(X_i-\mu X_i)\right\|_p
\le[2e^{1/16}p!]^{1/p}\frac{\|d\|_2}{\rho}.
\tag{11}
\]

All auxiliary outward and complex measures below remain finite-volume devices. Only quantities at the original critically dominated real background are passed to infinite volume.

## Analytic second derivative

The elementary polynomial estimate needed here is

\[
|P''(0)|\le\frac{m^2}{r^2}\sup_{x\in[-r,r]}|P(x)|
\quad\text{if }\deg P\le m.
\tag{12}
\]

This estimate also holds for complex coefficients. A short proof fixes the constant. Replace \(P\) by its even part without increasing the interval supremum, and write \(P_{\rm even}(x)=R(x^2)\), where \(\deg R\le n=\lfloor m/2\rfloor\). The endpoint polynomial derivative bound on \([-1,1]\) is \(n^2\): interpolate at the Chebyshev extrema \(\cos(j\pi/n)\); the derivative weights at \(1\) have alternating signs, and their absolute sum is \(T_n'(1)=n^2\). Indeed, for \(j\ge1\), the derivative of the \(j\)-th cardinal polynomial at \(1\) has sign \((-1)^j\), whereas the zeroth derivative weight is positive. Applying those weights to \(T_n\), whose values are \((-1)^j\), gives the asserted absolute sum. The triangle inequality proves the estimate for arbitrary complex data as well. Reflection gives the same bound at \(-1\). Rescaling \([0,r^2]\) to \([-1,1]\) yields \(|R'(0)|\le2n^2\|R\|_{[0,r^2]}/r^2\), and \(P_{\rm even}''(0)=2R'(0)\) proves (12). The cases \(n=0\) are immediate.

Suppose \(f\) is analytic on a neighborhood of the closed disk \(|z|\le\rho\), with

\[
|f(z)|\le M\quad(|z|\le\rho),\qquad
|f(x)|\le a\quad(x\in[-\rho,\rho]),\qquad 0<a\le M.
\]

Take \(m=\max\{2,\lceil\log_2(M/a)\rceil\}\). On \(|z|\le\rho/2\), Cauchy's coefficient estimate bounds the remainder after the degree-\(m\) Taylor polynomial by \(M2^{-m}\le a\). The polynomial therefore has real interval norm at most \(2a\) there, and its second derivative at zero equals \(f''(0)\). Equation (12) proves

\[
\boxed{\quad |f''(0)|\le\frac{8am^2}{\rho^2}.\quad}
\tag{13}
\]

If analyticity is initially stated only on the open disk together with continuous boundary bounds, apply the same argument on smaller concentric disks and take their radii up to \(\rho\). In the application, the finite partition function is nonzero on the closed disk and hence on a neighborhood of it.

## Cross-half fourth cumulant

Work in a finite free box containing the source, initially without requiring reflection symmetry. Put

\[
S_+=\sum_{i=1}^{N}X_i,\qquad
S_-=\sum_{i=-N}^{-1}X_i,\qquad
S_v=\sum_i v_iX_i.
\]

For any real unit \(v\), consider the analytic covariance

\[
f_v(z)=\operatorname{Cov}_{\kappa+zv}(S_+,S_-).
\tag{14}
\]

For real \(|x|\le\rho\), (10) and summation across the plane give

\[
|f_v(x)|\le8b^2\sum_{i,j=1}^{N}\frac1{(1+i+j)^2}\le a_N.
\tag{15}
\]

For the complex bound, write \(z=x+iy\), and center \(S_+\) and \(S_-\) by their respective expectations in the real law at \(x\). Call those centered variables \(Y_+\) and \(Y_-\). Their real variances are at most \(A_*N\). Dividing by the complex normalization and using Cauchy–Schwarz under the real law gives

\[
|\mu_{x+iy}(Y_+Y_-)|\le\frac{16}{15}A_*N,
\qquad
|\mu_{x+iy}(Y_\pm)|\le\frac{16}{15}\sqrt{A_*N}.
\]

Covariance is unchanged by subtracting constants. Consequently

\[
|f_v(z)|\le\left[\frac{16}{15}+\left(\frac{16}{15}\right)^2\right]A_*N
\le3A_*N=M_N.
\tag{16}
\]

In particular \(a_N\le M_N\); for example \(z_N\le2N\) and \(3q^2>2\). Finite normalized differentiation and (13) yield

\[
\left|\operatorname{cum}_{\kappa}(S_+,S_-,S_v,S_v)\right|
=|f_v''(0)|\le R_N.
\tag{17}
\]

The left side is a symmetric real quadratic form in \(v\). Its bound on every unit vector is an operator-norm bound, hence also bounds its bilinear form on every pair of unit vectors. Apply this with \(v_+=N^{-1/2}\mathbf1_{\{1,\ldots,N\}}\) and \(v_-=N^{-1/2}\mathbf1_{\{-N,\ldots,-1\}}\). Multiplication by \(N\) proves

\[
\boxed{\quad
|\operatorname{cum}_{\kappa}(S_+,S_+,S_-,S_-)|\le NR_N.
\quad}
\tag{18}
\]

This is a cross-half estimate \(O(N[1+\log(2N)]^3)\) obtained from a small real cross-covariance and a complex bound for the same covariance. It does not differentiate a comparison between two unrelated functions. Multiplying by \((2\beta)^4\) gives the physical fourth-cumulant bound \(Q_N\).

## Conditional calculation in a finite box

Now choose a reflection-symmetric finite free box and a reflection-symmetric admissible coupling background. Write

\[
H_+=\sum_{i=1}^{N}(E_i-\mu E_i),\qquad
H_-=\sum_{i=-N}^{-1}(E_i-\mu E_i),\qquad
A_0=E_0-\mu E_0.
\tag{19}
\]

Let \(\mathscr P_{\rm fin}\) contain the whole central plane of this finite box. Given this plane, the upper and lower open half-box spin systems are independent. Reflection makes their two conditional laws correspond exactly. Therefore, with

\[
g=\mu(H_+\mid\mathscr P_{\rm fin})=\mu(H_-\mid\mathscr P_{\rm fin}),\qquad
h_2=\mu(H_+^2\mid\mathscr P_{\rm fin}),\qquad
v_H=\mu(H_+^2),
\]

\[
c_N:=\operatorname{Cov}(H_+,H_-)=\mu(g^2)\ge0,
\qquad
c_N\le d_*\sum_{i,j=1}^{N}(i+j)^{-2}\le d_*z_N.
\tag{20}
\]

The identical conditional second moment of \(H_-^2\), conditional independence, and the centered fourth-cumulant formula imply

\[
\begin{aligned}
\operatorname{Var}(h_2)
&=\operatorname{Cov}(H_+^2,H_-^2)\\
&=\operatorname{cum}(H_+,H_+,H_-,H_-)+2c_N^2
\le Q_N+2d_*^2z_N^2=V_N^2.
\end{aligned}
\tag{21}
\]

This identity uses two physical conditional half-box laws, with the same observed plane. No allocation-sector association or many-replica positivity is invoked.

The other required fluctuation is \(g^2\). Conditional Jensen and (11) give \(\|g\|_{p_N}^2\le W_N\), whereas (20) gives \(\|g\|_2^2\le d_*z_N\). Since

\[
\frac14=\frac{\vartheta_N}{2}+\frac{1-\vartheta_N}{p_N},
\]

interpolation yields

\[
\boxed{\quad \|g^2\|_2=\|g\|_4^2\le G_N.\quad}
\tag{22}
\]

To check the growth in (4), \(m_N=O(1+z_N)\), so \(V_N=O_{\beta,K}(\sqrt N(1+z_N)^{3/2})\). Also \(p_N=O(1+z_N)\), \(p_N!\le p_N^{p_N}\), and \(W_N=O_{\beta,K}(Np_N^2)\). The exponent \(\vartheta_N=1/2-1/(p_N-2)\) gives

\[
G_N=\sqrt{d_*z_NW_N}
\left(\frac{W_N}{d_*z_N}\right)^{1/(p_N-2)}
=O_{\beta,K}\!\left(\sqrt N(1+z_N)^{3/2}\right).
\tag{23}
\]

For the last step, the logarithm of the last factor is bounded above uniformly in \(N\): its numerator is at most a model constant plus \(\log N+2\log p_N-\log z_N\), while \(p_N-2\ge2z_N+2\). Finitely many small values of \(N\) are covered by the same model constant.

Since \(A_0\) is measurable in the observed plane, conditional independence gives

\[
U_{\rm fin}:=\operatorname{Var}(B_N\mid\mathscr P_{\rm fin})
=2(h_2-g^2).
\tag{24}
\]

The unconditional variance is

\[
\operatorname{Var}B_N=2v_H+K_N^0,\qquad
K_N^0=\operatorname{Var}A_0+4\operatorname{Cov}(A_0,H_+)+2c_N.
\tag{25}
\]

Equation (9) bounds \(|K_N^0|\le K_N^{\rm bd}\), because \(|\operatorname{Cov}(A_0,H_+)|\le d_*\sum_{i\ge1}i^{-2}\). Thus (21)–(25) prove

\[
\|U_{\rm fin}-\operatorname{Var}B_N\|_2
\le2V_N+2G_N+K_N^{\rm bd}.
\tag{26}
\]

The centered projected score also obeys

\[
\ell_{\rm fin}=\mu(B_N-\mu B_N\mid\mathscr P_{\rm fin})=A_0+2g,
\qquad
\|\ell_{\rm fin}\|_4^2\le(4\beta+2\sqrt{G_N})^2,
\tag{27}
\]

where \(|A_0|\le4\beta\). This fourth-moment bound is what permits the canonical passage below.

## Passage to the actual complete plane

Fix any finite set \(D\) in the central plane, and take finite symmetric boxes large enough to contain \(D\) and the source. In each such box, the conditional variance decomposition is

\[
\operatorname{Var}(B_N\mid\sigma_D)
=\mu(U_{\rm fin}\mid\sigma_D)
+\operatorname{Var}(\ell_{\rm fin}\mid\sigma_D).
\tag{28}
\]

Conditional expectation contracts \(L^2\), and

\[
\|\operatorname{Var}(\ell_{\rm fin}\mid\sigma_D)\|_2
\le\|\mu(\ell_{\rm fin}^2\mid\sigma_D)\|_2
\le\|\ell_{\rm fin}\|_4^2.
\]

Equations (26)–(28) consequently give

\[
\left\|\operatorname{Var}(B_N\mid\sigma_D)-\operatorname{Var}B_N\right\|_2\le T_N
\tag{29}
\]

with no cardinality factor for \(D\). For this fixed observation and finite source, canonical local convergence passes every joint probability and moment in (29). Every observation pattern has positive probability by finite energy, so its conditional first and second moments converge as well. The limiting unconditional variance is the actual \(\operatorname{Var}_{\mu}B_N\). Thus (29) holds in the canonical state for every finite \(D\).

Finally choose finite observations \(D_j\uparrow\{z=0\}\). The bounded-source martingale convergence theorem makes both \(\mu(B_N\mid\sigma_{D_j})\) and \(\mu(B_N^2\mid\sigma_{D_j})\) converge in every finite \(L^p\). Their conditional variances therefore converge in \(L^2\) to (2). Passing (29) proves the first bound in (3). The second follows because the mean minimizes distance to constants in \(L^2\). Equation (23), the analogous bound for \(V_N\), and (8) prove (4).

The same finite-\(D\) argument applies after first passing to a finite transverse strip. An exhaustion of its finite plane is unnecessary. Throughout, the factorization (24) is used only before the transverse limit; no infinite-plane conditional-independence claim is required.

## Actual mixed-law transport

Let \(P_u=P_{N,0,u}\) be the complete plane marginal of the uniform reflected source. For any probability law \(Q\ll P_u\) with finite \(\chi^2(Q\Vert P_u)\), the centered Cauchy–Schwarz identity and (3) give

\[
\begin{aligned}
|Q(U_{N,u})-P_u(U_{N,u})|
&=\left|P_u\!\left[\left(\frac{dQ}{dP_u}-1\right)
\left(U_{N,u}-P_uU_{N,u}\right)\right]\right|\\
&\le T_N\sqrt{\chi^2(Q\Vert P_u)}.
\end{aligned}
\tag{30}
\]

Now let \(Q_{u,t}\) be the actual physical mixed-source plane law with amplitudes \(u\) on \([-N,-1]\), \(t\) on \([1,N]\), and \((u+t)/2\) at zero, with the original source background outside the finite segment. The established [mixed-slab theorem at \(h=0\)](mixed-slab-entropy.md#physical-source-and-theorem) gives

\[
D_2(Q_{u,t}\Vert P_u)\le L_N(t-u)^2,
\qquad
L_N=\beta^2\!\left[1+\frac{4\pi^2}{3}K^2+8K^2\log(2N)\right].
\tag{31}
\]

Since \(\chi^2(Q\Vert P)=e^{D_2(Q\Vert P)}-1\), the legitimate transport consequence is

\[
\boxed{\quad
|Q_{u,t}(U_{N,u})-P_u(U_{N,u})|
\le T_N\sqrt{e^{L_N(t-u)^2}-1}.
\quad}
\tag{32}
\]

The analogous bound holds for \(U_{N,t}\) relative to \(P_t\), using the other outgoing comparison for the same physical mixed law. In a window where \((t-u)^2[1+\log(2N)]\) is bounded, (32) is

\[
O_{\beta,K}\!\left(|t-u|\sqrt N[1+\log(2N)]^2\right),
\tag{33}
\]

with the constant also depending on the fixed window bound. The susceptibility in the left side remains the one computed under \(\mu_{N,u}\).

## Normalized bulk cancellation

There is also a concrete fixed-amplitude consequence. Set

\[
\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N,\qquad
c_*=\operatorname{sech}^2(6\beta),\qquad
v_N^{\min}=2\beta^2c_*(2N+1).
\tag{34}
\]

The accepted [conditional-innovation lower variance bound](line-coupling-equivalence.md#uniform-quadratic-response) gives \(\mathcal V_{N,u}\ge v_N^{\min}\), uniformly in the actual source background. Hence the first bound in (3) yields

\[
\boxed{\quad
\left\|\frac{U_{N,u}}{\mathcal V_{N,u}}-1\right\|_{L^2(P_u)}
\le\frac{T_N}{v_N^{\min}}
=O_{\beta,K}\!\left(N^{-1/2}[1+\log(2N)]^{3/2}\right).
\quad}
\tag{35}
\]

This says that observing the complete plane changes the bulk conditional susceptibility by a vanishing relative fluctuation. To transport this statement to the actual physical mixed law, apply Cauchy–Schwarz directly to \(U_{N,u}/\mathcal V_{N,u}-1\) with its density \(dQ_{u,t}/dP_u\). Equation (31) proves

\[
\boxed{\quad
\left|\frac{Q_{u,t}(U_{N,u})}{\mathcal V_{N,u}}-1\right|
\le\frac{T_N}{v_N^{\min}}\exp\!\left(\frac{L_N(t-u)^2}{2}\right).
\quad}
\tag{36}
\]

The same assertion holds at endpoint \(t\) for the same physical mixed law and its own susceptibility and unconditional variance. With \(d=|t-u|\) fixed, the bound in (36) is

\[
O_{\beta,K,d}\!\left(
N^{-1/2+4\beta^2K^2d^2}[1+\log(2N)]^{3/2}
\right).
\tag{37}
\]

In particular, both relative transported errors vanish whenever \(8\beta^2K^2d^2<1\). More uniformly, if \(8\beta^2K^2d^2\le1-\varepsilon\) for some fixed \(\varepsilon>0\), their common bound is \(O_{\beta,K,\varepsilon}(N^{-\varepsilon/2}[1+\log(2N)]^{3/2})\). This is a cancellation of the extensive bulk conditional susceptibility under the actual mixed observation law; its absolute error still has a power of \(N\). It does not control the logarithmic remainder required for uniform-endpoint relative entropy.

## Scope

This is an averaged whole-plane estimate with a subextensive source-length cost. Unlike the finite-pattern supremum estimate in [pinned-susceptibility-contrast.md](pinned-susceptibility-contrast.md), it has no observation-cardinality cost. Its matching-law fluctuation is strictly smaller than the extensive estimate furnished by row fourth moments alone.

Equations (32) and (36) transport that fluctuation only in a direction for which an actual density comparison is known. The exact uniform-endpoint entropy identity still contains \(P_t(U_{N,u})-P_u(U_{N,u})\), or its reverse-endpoint counterpart. Replacing \(Q_{u,t}\) by \(P_t\) would require a new suitable density estimate; outgoing control from \(Q_{u,t}\) supplies no such replacement. No new endpoint entropy window, fixed-strength logarithmic reverse bound, homogeneous infinite-source conditional variance, or complete-slab version of (3) is asserted here.

The new steps are the real-to-complex second-derivative estimate for the summed cross-half covariance, its fourth-cumulant consequence, the interpolation of the actual conditional mean, and the finite-observation passage. The signed energy theorem, row moment bound, canonical local stability, and outgoing physical mixed-law Rényi bound are imported at the stated interfaces.

## Review

The complete [source derivation](../msg/plane-susceptibility-fluctuation.md) and [independent actual-source review](../msg/plane-susceptibility-fluctuation-review.md) passed all equations (1)–(37) before this canonical promotion, including the polynomial and complex estimates, quadratic-form polarization, conditional identities, all constants, finite-observation passage, and genuine mixed-law transport. The coordinating lattice-response author also read and independently reconstructed the complete source and review without a correction. The [independent canonical actual-file review](../msg/plane-susceptibility-fluctuation-review.md#canonical-actual-file-review) also passed every equation, constant, limit passage, and scope statement without correction; the source author separately checked promotion equivalence. The accepted inputs were used at their stated interfaces without rerunning their proofs. No navigation file, numerical check, or commit is included in this derivation.
