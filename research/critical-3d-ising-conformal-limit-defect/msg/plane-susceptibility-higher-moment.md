# Higher moment of the actual plane susceptibility

Research date: 2026-10-08. The actual complete-plane conditional susceptibility has the higher-moment bound

\[
\boxed{\quad
\|U_{N,u}-\operatorname{Var}_{\mu_{N,u}}B_N\|_p
\le C_{\beta,K}p^2N^{1-1/p}[1+\log(2N)]^{3/p},
\qquad 2\le p<\infty.
\quad}
\tag{1}
\]

The constant is independent of \(p,N,u\), the observed cardinality, and transverse width. This improves the logarithmic cost obtained by interpolating the earlier \(L^2\) bound with the extensive source moments. The new ingredient is the small variance of an actual conditional exponential moment, obtained from the whole real family of cross-half covariances. Positivity of that exponential moment then controls the tail of a large conditional variance.

As a consequence, the normalized susceptibility converges in every finite \(L^r\) under the actual physical mixed observation law in the same fixed-amplitude window previously established only for its expectation. A separate actual endpoint-density estimate also gives every finite moment under the opposite uniform endpoint in an explicit shrinking amplitude window. These two transported laws and their amplitude regimes remain distinct.

## Actual law and inherited constant

Use the reflected finite-segment state \(\mu_{N,u}\), \(0\le u\le1\), of the [complete-plane susceptibility theorem](../work/plane-susceptibility-fluctuation.md). Thus

\[
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
E_i=2\beta X_i,\qquad
B_N=\sum_{i=-N}^{N}E_i,\qquad
U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P),
\tag{2}
\]

where \(\mathscr P\) is the sigma-field of the complete physical plane \(z=0\). Put \(P_u=\mu_{N,u}|_{\mathscr P}\), \(\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N\), and retain

\[
q=\sqrt{\pi^2/3-1},\qquad
b=\max\{1,2K\},\qquad
\rho=(8qb)^{-1},\qquad
A_*=8b^2q^2,\qquad A_*\rho^2=\tfrac18.
\tag{3}
\]

The result also holds in any original reflection-symmetric critically dominated signed background, with the same row source. The actual mixed-law consequence below uses the specified finite-segment family.

For exact constants, write

\[
z_N=\log(2N),\qquad
a_N=8b^2z_N,\qquad
M_N=3A_*N,\qquad
m_N=\max\{2,\lceil\log_2(M_N/a_N)\rceil\},
\]

\[
R_N=\frac{8a_Nm_N^2}{\rho^2},\qquad
d_*=8\beta^2K^2,\qquad
K_N^{\rm bd}=4\beta^2+\frac{2\pi^2}{3}d_*+2d_*z_N.
\tag{4}
\]

These are the constants already established in the plane theorem. Its finite-box cross-fourth-cumulant calculation gives the normalized variance bound used in (15) below. The other inputs are the outward real row covariance and centered logarithmic moment estimates of [signed-spatial-third-response.md](../work/signed-spatial-third-response.md#positive-outward-comparison), canonical local stability, and the outgoing physical mixed-law Rényi theorem. Their previous proofs are not rerun here.

## Conditional exponential moment

Begin in a finite reflection-symmetric free box. Let \(\mathscr P_{\rm fin}\) contain its entire central plane, and define raw normalized half scores centered in this actual original law:

\[
Y_+=\frac1{\sqrt N}\sum_{i=1}^{N}(X_i-\mu X_i),
\qquad
Y_-=\frac1{\sqrt N}\sum_{i=-N}^{-1}(X_i-\mu X_i).
\tag{5}
\]

Write

\[
\Gamma(s,t)=\log\mu e^{sY_++tY_-},\qquad
a=\rho/2.
\tag{6}
\]

For all \(|s|,|t|\le a\), the perturbation of the raw row couplings has squared \(\ell^2\) norm \(s^2+t^2\le\rho^2/2\). Thus the accepted real outward-reference covariance estimate applies throughout this entire square. Differentiating the finite normalized log moment gives

\[
\left|\partial_s\partial_t\Gamma(s,t)\right|
=|\operatorname{Cov}_{s,t}(Y_+,Y_-)|
\le\frac{8b^2}{N}
\sum_{i,j=1}^{N}(1+i+j)^{-2}
\le\frac{8b^2z_N}{N}.
\tag{7}
\]

The centered logarithmic moment estimate, in the same raw row normalization, also gives

\[
\Gamma(s,t)\le\frac{A_*}{2}(s^2+t^2).
\tag{8}
\]

Only these finite-volume auxiliary real tilts may leave the critically dominated class. No enhanced infinite-line Gibbs state is introduced.

Reflection identifies the conditional distributions of \(Y_+\) and \(Y_-\) given \(\mathscr P_{\rm fin}\), and the two are conditionally independent. Let

\[
M_s=\mu(e^{sY_+}\mid\mathscr P_{\rm fin}),\qquad
\Delta(s)=\Gamma(s,s)-2\Gamma(s,0).
\]

Then

\[
\mu M_s^2=e^{\Gamma(s,s)},\qquad
(\mu M_s)^2=e^{2\Gamma(s,0)},\qquad
\Delta(s)\ge0.
\tag{9}
\]

Since \(\Gamma(0,0)=0\) and reflection gives \(\Gamma(0,s)=\Gamma(s,0)\), integrating (7) on the square from zero to \(s\) yields

\[
0\le\Delta(s)\le\frac{8b^2s^2z_N}{N},
\qquad |s|\le a.
\]

The same calculation holds for negative \(s\): both integrals reverse orientation, so their product retains the stated absolute bound. Equations (8)–(9), together with \(1-e^{-x}\le x\) for \(x\ge0\), give

\[
\operatorname{Var}(M_{\pm a})
=e^{\Gamma(\pm a,\pm a)}(1-e^{-\Delta(\pm a)})
\le\varepsilon_N,\qquad
\varepsilon_N=2e^{1/32}b^2\rho^2\frac{z_N}{N}.
\tag{10}
\]

Indeed \(A_*a^2=1/32\). Define the actual positive conditional exponential moment

\[
W=\frac{M_a+M_{-a}}2
=\mu(\cosh(aY_+)\mid\mathscr P_{\rm fin}),\qquad
M_0=e^{1/64}.
\]

The \(L^2\) triangle inequality and (8) imply

\[
\boxed{\quad \mu W\le M_0,\qquad \operatorname{Var}W\le\varepsilon_N.\quad}
\tag{11}
\]

This is a variance estimate for a physical conditional observable. It does not introduce extra copies of a half-space.

## Tail of the conditional second moment

Set

\[
r=\mu(Y_+^2\mid\mathscr P_{\rm fin}),\qquad
v=\mu r=\mu Y_+^2\le A_*,\qquad
g=\mu(Y_+\mid\mathscr P_{\rm fin}).
\tag{12}
\]

The function \(x\mapsto\cosh(a\sqrt x)\) is convex on \(x\ge0\), as follows from its power series with nonnegative coefficients. Conditional Jensen therefore gives \(W\ge\cosh(a\sqrt r)\). Put

\[
r_0=\left(\frac{\log(4M_0)}a\right)^2,\qquad
C_p^{\rm tail}=16\left(\frac p{ea}\right)^{2p},
\qquad p\ge2.
\tag{13}
\]

Here \(r_0>A_*\), because \(r_0/A_*=32[\log(4M_0)]^2>1\). On \(r\ge r_0\),

\[
W-\mu W\ge\tfrac12e^{a\sqrt r}-M_0
\ge\tfrac14e^{a\sqrt r}.
\]

Since \(\sup_{x\ge0}x^pe^{-2a\sqrt x}=(p/(ea))^{2p}\), it follows pointwise that

\[
\boxed{\quad
r^p\mathbf1_{\{r\ge r_0\}}
\le C_p^{\rm tail}(W-\mu W)^2,\qquad
\mu[r^p\mathbf1_{\{r\ge r_0\}}]\le C_p^{\rm tail}\varepsilon_N.
\quad}
\tag{14}
\]

Thus a large conditional second moment has all its fixed tail moments bounded by the small variance in (11), with prefactor \(z_N/N\).

For its central fluctuation use the earlier cross-half fourth-cumulant estimate, in raw normalized variables. That accepted calculation gives

\[
\operatorname{Var}(r)\le\delta_N^2
:=
\frac{R_N}{N}+\frac{8K^4z_N^2}{N^2},
\qquad
\mu g^2=\operatorname{Cov}(Y_+,Y_-)
\le c_N:=\frac{2K^2z_N}{N}.
\tag{15}
\]

The first formula is the physical bound \((2\beta)^4NR_N+2d_*^2z_N^2\), divided by \((2\beta)^4N^2\). The second uses the original physical covariance estimate before any outward tilt.

On \(r\le r_0\), both \(r,v\) belong to \([0,r_0]\), so \(|r-v|^p\le r_0^{p-2}|r-v|^2\). On \(r\ge r_0\), \(|r-v|\le r\). Also \(g^2\le r\) by conditional Jensen. Splitting at \(r_0\), or at \(g^2=r_0\) for the second estimate, proves

\[
\boxed{\quad
\mu|r-v|^p\le
A_{p,N}:=r_0^{p-2}\delta_N^2+C_p^{\rm tail}\varepsilon_N,
\qquad
\mu(g^2)^p\le
G_{p,N}:=r_0^{p-1}c_N+C_p^{\rm tail}\varepsilon_N.
\quad}
\tag{16}
\]

These inequalities hold for every real \(p\ge2\), not merely even integers. In particular, with model constants independent of \(p,N\),

\[
A_{p,N}^{1/p}\le
C_{\beta,K}p^2N^{-1/p}(1+z_N)^{3/p},
\qquad
G_{p,N}^{1/p}\le
C_{\beta,K}p^2N^{-1/p}(1+z_N)^{1/p}.
\tag{17}
\]

Indeed \(R_N=O_{\beta,K}((1+z_N)^3)\), \(\delta_N^2=O_{\beta,K}((1+z_N)^3/N)\), and \(c_N,\varepsilon_N=O_{\beta,K}((1+z_N)/N)\). The fixed powers of \(r_0\) contribute bounded model factors after taking the \(p\)-th root, whereas \((C_p^{\rm tail})^{1/p}=16^{1/p}(p/(ea))^2=O_{\beta,K}(p^2)\), uniformly for \(p\ge2\).

## Actual susceptibility and canonical passage

Return to physical centered half scores \(H_\pm=2\beta\sqrt N\,Y_\pm\), and put \(A_0=E_0-\mu E_0\). In this finite reflected box,

\[
U_{\rm fin}=8\beta^2N(r-g^2),\qquad
\operatorname{Var}B_N=8\beta^2Nv+K_N^0,\qquad
|K_N^0|\le K_N^{\rm bd},
\tag{18}
\]

by the exact conditional-variance decomposition of the plane theorem. Define

\[
H_{p,N}=4\beta^2N A_{p,N}^{1/p},\qquad
B_{p,N}=4\beta^2N G_{p,N}^{1/p}.
\]

Equations (16) and (18) give

\[
\|U_{\rm fin}-\operatorname{Var}B_N\|_p
\le2H_{p,N}+2B_{p,N}+K_N^{\rm bd}.
\tag{19}
\]

The projected full-source score is \(\ell_{\rm fin}=A_0+4\beta\sqrt N\,g\). Since \(|A_0|\le4\beta\), Minkowski's inequality also gives

\[
\|\ell_{\rm fin}\|_{2p}^2
\le(4\beta+2\sqrt{B_{p,N}})^2.
\tag{20}
\]

For a finite observed set \(D\) in the plane, the exact tower identity is

\[
\operatorname{Var}(B_N\mid\sigma_D)
=\mu(U_{\rm fin}\mid\sigma_D)
+\operatorname{Var}(\ell_{\rm fin}\mid\sigma_D).
\tag{21}
\]

Conditional expectation contracts \(L^p\), and the second term has \(L^p\) norm at most \(\|\ell_{\rm fin}\|_{2p}^2\). Thus an explicit constant for the deterministic-variance comparison is

\[
\boxed{\quad
\mathcal T_{p,N}
=2H_{p,N}+2B_{p,N}+K_N^{\rm bd}
+(4\beta+2\sqrt{B_{p,N}})^2.
\quad}
\tag{22}
\]

Namely the norm in (19), and the corresponding norm conditioned on any finite \(D\), are at most \(\mathcal T_{p,N}\). At fixed source and finite \(D\), local canonical convergence and positive finite-energy observation probabilities pass these finitely many conditional moments. Exhausting the complete plane then passes the conditional first and second moments in every finite \(L^q\), because \(B_N\) is bounded at fixed \(N\). Their conditional variances converge in \(L^p\). Consequently

\[
\boxed{\quad
\|U_{N,u}-\mathcal V_{N,u}\|_{L^p(P_u)}
\le\mathcal T_{p,N},
\qquad
\|U_{N,u}-P_uU_{N,u}\|_{L^p(P_u)}
\le2\mathcal T_{p,N}.
\quad}
\tag{23}
\]

The factor two in the second bound is retained: the mean need not minimize \(L^p\) distance for \(p\ne2\). The same statements hold at finite transverse width and for finite observed subsets. No conditional half-space independence is asserted after the canonical limit.

Combining (17), (22), and \(K_N^{\rm bd}=O_{\beta,K}(1+z_N)\) proves (1). Uniformity of its prefactor in \(p\ge2\) follows also from \(N^{1-1/p}\ge\sqrt N\) and \(1+\log(2N)=O(\sqrt N)\), which absorb the deterministic central term.

## Every finite moment under the actual mixed law

The established lower variance bound is

\[
\mathcal V_{N,u}\ge v_N^{\min}
:=2\beta^2\operatorname{sech}^2(6\beta)(2N+1).
\tag{24}
\]

For any law \(Q\ll P_u\) with finite \(D_2(Q\Vert P_u)\), and every real \(r\ge1\), Hölder's inequality applied to the nonnegative fluctuation gives

\[
\begin{aligned}
Q\left|\frac{U_{N,u}}{\mathcal V_{N,u}}-1\right|^r
&\le
\left\|\frac{dQ}{dP_u}\right\|_{L^2(P_u)}
\left\|\frac{U_{N,u}}{\mathcal V_{N,u}}-1\right\|_{L^{2r}(P_u)}^r\\
&\le e^{D_2(Q\Vert P_u)/2}
\left(\frac{\mathcal T_{2r,N}}{v_N^{\min}}\right)^r.
\end{aligned}
\tag{25}
\]

The susceptibility in this formula is still computed in its original law \(\mu_{N,u}\).

Let \(Q_{u,t}\) be the actual physical mixed-source plane law, with lower amplitude \(u\), upper amplitude \(t\), and central amplitude \((u+t)/2\). The [outgoing mixed-law theorem](../work/mixed-slab-entropy.md#physical-source-and-theorem) gives

\[
D_2(Q_{u,t}\Vert P_u)\le L_Nd^2,\qquad
d=|t-u|,\qquad
L_N=\beta^2\left[1+\frac{4\pi^2}{3}K^2+8K^2z_N\right].
\tag{26}
\]

Therefore, for every fixed \(r\ge1\),

\[
\boxed{\quad
Q_{u,t}\left|\frac{U_{N,u}}{\mathcal V_{N,u}}-1\right|^r
\le C_{\beta,K,r}
N^{-1/2}(1+z_N)^{3/2}e^{L_Nd^2/2}.
\quad}
\tag{27}
\]

At fixed \(d\), the right side is \(O_{\beta,K,r,d}(N^{-1/2+4\beta^2K^2d^2}(1+z_N)^{3/2})\). It vanishes whenever \(8\beta^2K^2d^2<1\), uniformly under any fixed strict margin. Equivalently,

\[
\frac{U_{N,u}}{\mathcal V_{N,u}}\longrightarrow1
\quad\text{in }L^r(Q_{u,t})\text{ for every fixed }1\le r<\infty
\tag{28}
\]

in that window. The same physical mixed law has the corresponding conclusion for \(U_{N,t}/\mathcal V_{N,t}\), using its other outgoing density estimate. This is control of the absolute fluctuation in every finite moment, beyond cancellation of its first signed expectation.

## Opposite uniform endpoint

The separate [actual endpoint-density derivation](endpoint-density-susceptibility-transfer.md#variance-refinement) proves an upper Rényi budget for both physical endpoint directions, including saturated amplitudes. Retain its notation

\[
m=2N+1,\qquad
h_N=2\sum_{j=1}^{N+1}\frac1j-1,\qquad
d=|t-s|,\qquad
\eta_N(d)=8\beta b h_Nd,
\]

\[
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right),\qquad
c_3=(2\beta)^3C_{\rm sum}(2b).
\tag{29}
\]

Here \(C_{\rm sum}(2b)\) is the explicit inherited row third-cumulant constant used in the weighted response theorem. For every fixed \(1<\alpha\le2\), that actual source proves

\[
\boxed{\quad
D_\alpha(P_t\Vert P_s),\ D_\alpha(P_s\Vert P_t)
\le\widehat{\mathfrak D}_{N,\alpha}(d)
:=\frac{\alpha}{2}C_E m d^2
+\frac{\alpha(\alpha+1)}6c_3m d^3,
\qquad \eta_N(d)\le\tfrac14.
\quad}
\tag{30}
\]

This is a density bound between the actual uniform endpoint plane laws. It follows there first for complete physical configurations, then for every observation by conditional Jensen. Its finite-volume outward comparison is used only as an auxiliary estimate; the formula does not assume a canonical coupling field at amplitude \(2t-s\). The expansion with the baseline variance in that derivation concerns the full physical laws; (30) imports only the valid observed upper bound.

Let

\[
\kappa_\alpha=\frac{\alpha-1}{\alpha},\qquad
p=\frac r{\kappa_\alpha},\qquad r\ge1.
\]

Then \(p\ge2r\ge2\). Hölder with density exponent \(\alpha\), the actual susceptibility computed under \(s\), and the conjugate exponent \(1/\kappa_\alpha\) gives

\[
\begin{aligned}
P_t\left|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right|^r
&\le
\exp\!\left(\kappa_\alpha D_\alpha(P_t\Vert P_s)\right)
\left\|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right\|_{L^p(P_s)}^r\\
&\le
\exp\!\left(\kappa_\alpha\widehat{\mathfrak D}_{N,\alpha}(d)\right)
\left(\frac{\mathcal T_{p,N}}{v_N^{\min}}\right)^r\\
&\le
C_{\beta,K,r,\alpha}
m^{-\kappa_\alpha}(1+\log m)^{3\kappa_\alpha}
\exp\!\left(\kappa_\alpha\widehat{\mathfrak D}_{N,\alpha}(d)\right).
\end{aligned}
\tag{31}
\]

This controls an absolute \(r\)-th fluctuation under the opposite endpoint. The function \(U_{N,s}\) and its denominator \(\mathcal V_{N,s}\) both retain their defining \(s\)-law.

For any fixed \(\epsilon>0\), the explicit finite criterion

\[
\eta_N(d)\le\tfrac14,\qquad
\widehat{\mathfrak D}_{N,\alpha}(d)\le(1-\epsilon)\log m
\tag{32}
\]

implies

\[
\boxed{\quad
P_t\left|\frac{U_{N,s}}{\mathcal V_{N,s}}-1\right|^r
\le C_{\beta,K,r,\alpha}
m^{-\kappa_\alpha\epsilon}(1+\log m)^{3\kappa_\alpha}.
\quad}
\tag{33}
\]

The corresponding \(L^r(P_t)\) norm is the \(r\)-th root of this bound. The entire statement also holds with the endpoint roles exchanged.

There is a convenient sufficient amplitude regime with an explicit coefficient:

\[
\boxed{\quad
md_N^2\le\gamma\log m,\qquad
0\le\gamma<\frac{2}{C_E}.
\quad}
\tag{34}
\]

Choose a fixed \(1<\alpha\le2\) with \(\alpha C_E\gamma/2<1\); such an \(\alpha\) exists for every \(\gamma\) in (34). In this regime, \(\eta_N(d_N)=O((\log m)^{3/2}/\sqrt m)\to0\) and \(md_N^3=O((\log m)^{3/2}/\sqrt m)\to0\). Consequently \(\widehat{\mathfrak D}_{N,\alpha}(d_N)\le[\alpha C_E\gamma/2+o(1)]\log m\), and a fixed positive margin in (32) holds for all sufficiently large \(N\). Thus \(U_{N,s}/\mathcal V_{N,s}\to1\) in every fixed \(L^r(P_t)\), uniformly over the admissible endpoint amplitudes satisfying (34), and likewise for the reversed comparison.

Using only the order-two variance budget would require \(\gamma<1/C_E\). The higher susceptibility moments allow a fixed density exponent \(\alpha\) closer to one and yield (34). This is a larger coefficient within the same shrinking amplitude scale. The window remains smaller than the previously proved endpoint-entropy continuity window, and it gives relative bulk-susceptibility cancellation rather than an absolute logarithmic error.

## Scope and review

The new step is the real two-parameter conditional-exponential estimate (7)–(11), followed by its positive tail consequence (14). The existing cross-fourth-cumulant result controls the remaining bounded part of the conditional second-moment fluctuation. The proof uses two actual conditional halves in finite boxes, and the required projected \(L^{2p}\) term is retained before passing finite observations to the complete canonical plane.

Equation (25) is a density interface with a specified direction. Its application (27) uses the actual mixed law \(Q_{u,t}\), and its fixed-amplitude window is unchanged from the earlier mixed expectation theorem. The separate calculation (29)–(34) uses the actual uniform endpoint \(P_t\), with its own shrinking-window density bound. Both conclusions control absolute polynomial moments. No logarithmic endpoint entropy bound, fixed-amplitude uniform-endpoint transport, homogeneous infinite-source conditional variance, or slab extension is asserted here.

The independent [actual-file core review](plane-susceptibility-higher-moment-review.md) passed (1)–(28), including all constants, real-\(p\) uniformity, and the canonical passage. The coordinating lattice-response author also read and independently reconstructed that complete core. The separate [actual endpoint addendum audit](plane-susceptibility-higher-moment-review.md#actual-endpoint-addendum-audit) then passed (29)–(34) and the updated scope, after the imported [density variance refinement](endpoint-density-susceptibility-transfer-review.md#variance-refinement-audit) received its own actual-file review. No mathematical correction was needed. No canonical theorem, navigation file, old verification, numerical scan, or commit is changed by this derivation.

The result has been promoted to the [canonical higher-moment theorem](../work/plane-susceptibility-higher-moment.md). The source author read that complete actual canonical file and compared it with this reviewed source: all thirty-four equations, constants, proofs, and scope statements are unchanged; only dependency links and the review paragraph were adapted. This author promotion-equivalence check passed without a correction. The separate source and endpoint-addendum reviews above preceded promotion.
