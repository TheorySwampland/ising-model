# From fixed local odd projection to source response: a bridge and a native obstruction

Written 2026-10-06. Model: the critical free nearest-neighbor Ising state on \(\mathbb Z^3\). This note continues the proved local odd projection and Lee–Yang coordinate arguments. It proves that the fixed-local projection passes through every fixed-order geometric source derivative and every compact complex phase window. It then proves, within the prescribed lattice state, that this kind of entire-function response convergence need not pass to individual low-root velocities when zeros merge. A contour formula identifies the signed response of a separated cluster as the stable object.

No failure of the requested fixed smooth-probe scale limit is asserted. The obstruction concerns a proposed inference from local projection and entire response comparison to individual zero velocities, with constants uniform over growing source supports.

## 1. Inputs and normalization

Write \(G(x)=\mathbb E\sigma_0\sigma_x\). For each fixed local odd observable \(F\), the already proved current-IIC argument gives a real number \(L(F)\) such that

\[
\frac{\mathbb E[F\,\tau_x H]}{G(x)}\longrightarrow L(F)L(H)
\tag{1.1}
\]

for every other fixed local odd \(H\). In particular \(L(\sigma_0)=1\). The local support and coefficients are fixed before \(|x|\) tends to infinity.

The external current input is [Panis, arXiv:2406.15243v1, Theorems 2.4 and 3.1](https://arxiv.org/html/2406.15243v1#S3.SS1). Theorem 2.4 fixes the inner observation radius before selecting its outer radius; its following discussion explicitly relinquishes the quantitative higher-dimensional estimate in dimension three. The extension from bounded cylinder events to local factorial observables uses the uniform exponential bounds proved in [local odd field projection](local-odd-field-projection.md), not an unstated growing-support version of that theorem.

Fix a nonzero \(f\in C_c^\infty(\mathbb R^3)\), \(f\ge0\), and put

\[
t=\log N,\qquad Ag(u)=-u\cdot\nabla g(u),\qquad
V(t)=\mathbb E\left[\sum_x\sigma_x f(e^{-t}x)\right]^2,
\]
\[
b(t)=V(t)^{-1/2},\qquad
k(t)=\frac12\partial_t\log V(t).
\tag{1.2}
\]

All normalized expressions are on \(t\ge T_f\), chosen so that the sampled source is nonzero. For a fixed real compact smooth test \(g\), define

\[
U_t(g)=b(t)\sum_x\sigma_xg(e^{-t}x),\qquad
W_t^F(g)=b(t)\sum_x\tau_xF\,g(e^{-t}x),
\]
\[
R_t^F(g)=W_t^F(g)-L(F)U_t(g).
\tag{1.3}
\]

The fixed-local theorem and positive-probe variance comparison give

\[
\|R_t^F(g)\|_{L^p}\longrightarrow0
\quad\text{for every fixed }F,g\text{ and }p<\infty.
\tag{1.4}
\]

The parity-toggle moment proof also gives uniform Gaussian moment envelopes. If \(H=\sum_{B\text{ odd}}c_B\sigma_B\) is fixed, set

\[
D_H=\sum_{B\text{ odd}}\frac{|c_B|}{g(B\triangle\{0\})},
\qquad g(C)=\mathbb E\sigma_C.
\]

For each fixed test \(g\), a constant \(C_g<\infty\), independent of \(t\), satisfies

\[
\mathbb E|W_t^H(g)|^{2m}
\le D_H^{2m}(2m-1)!!\,C_g^m.
\tag{1.5}
\]

The spin version has \(D_{\sigma_0}=1\). These bounds hold also for each \(A^j g\), with constants depending on the fixed derivative order. They imply

\[
\sup_{t\ge T_f}\mathbb E e^{r|W_t^H(g)|}<\infty
\quad(r<\infty),
\tag{1.6}
\]

by spin-flip symmetry and the even moment expansion. None of the constants in this original coefficient formulation is asserted uniform over a varying \(H\). The subsequent [convex-moment theorem](lipschitz-local-odd-moment-comparison.md) permits replacing \(D_H\) by the sum of coordinate oscillations \(A_H\); this supplies uniform moment constants whenever those sums remain bounded. It gives no additional projection-error rate.

## 2. Projection survives every fixed geometric derivative

**Proposition 2.1.** For every fixed local odd \(F\), real compact smooth \(g\), integer \(r\ge0\), and finite \(p\ge1\),

\[
\boxed{\|\partial_t^r R_t^F(g)\|_{L^p}\longrightarrow0.}
\tag{2.1}
\]

Every fixed geometric derivative of \(U_t(g)\) and \(W_t^F(g)\) has uniformly bounded finite moments.

**Proof.** On a compact \(t\)-interval, all contributing sites belong to one finite set. Smoothness of the compactly supported tests therefore justifies ordinary differentiation of the finite sums. The flatness of a smooth test at its support boundary causes no additional term.

For every \(r\ge0\),

\[
V^{(r)}(t)=
\sum_{j=0}^r\binom rj
\mathbb E\!\left[
S_t(A^j f)S_t(A^{r-j}f)\right],
\quad S_t(g)=\sum_x\sigma_xg(e^{-t}x).
\tag{2.2}
\]

The common covariance envelope, Cauchy–Schwarz, and the lower comparison of \(V_f\) with the reference variance give \(|V^{(r)}(t)|\le C_rV(t)\). Differentiating \(b=V^{-1/2}\) shows that \(b^{(r)}/b\) is a fixed polynomial in \(V^{(j)}/V\), \(j\le r\), and is uniformly bounded. In particular every fixed derivative of \(k\) is bounded.

Leibniz's rule gives the exact identity

\[
\partial_t^rR_t^F(g)=
\sum_{j=0}^r\binom rj
\frac{b^{(r-j)}(t)}{b(t)}R_t^F(A^jg).
\tag{2.3}
\]

Each residual on the right tends to zero by (1.4). Its coefficient is bounded. The same formula, without the subtraction, and (1.5) give the moment assertions. \(\square\)

In particular,

\[
\partial_tR_t^F(g)=R_t^F(Ag)-kR_t^F(g).
\tag{2.4}
\]

This conclusion differentiates an exact identity and reapplies the fixed-local theorem to finitely many fixed tests. It does not differentiate an unspecified \(o(1)\) remainder.

### Phase insertions

Let \(P_t\) be any fixed polynomial in finitely many of the normalized fields above and their fixed-order geometric derivatives. Hölder and (2.1) give

\[
\boxed{
\sup_{\lambda\in\mathbb R}
\left|\mathbb E\!\left[
(\partial_t^rR_t^F(g))P_t e^{i\lambda U_t(f)}\right]\right|
\longrightarrow0.
}
\tag{2.5}
\]

The supremum is over all real phases, including phases depending on \(t\): their exponential has modulus one. Extra derivatives in the phase merely insert more factors of \(U_t(f)\), so (2.5) applies to them too. Derivatives in \(t\) of the whole phase expression introduce powers of \(\lambda\); compact phase windows then suffice.

## 3. Entire source-response comparison, including own normalization

For fixed local odd \(F\), fixed \(g_1,\ldots,g_d\), and complex \(\mathbf z\), define

\[
Z_t^F(\mathbf z)=
\mathbb E\exp\!\left(\sum_{i=1}^d z_iW_t^F(g_i)\right),
\]
\[
Z_t^\sigma(L(F)\mathbf z)=
\mathbb E\exp\!\left(L(F)\sum_{i=1}^d z_iU_t(g_i)\right).
\]

**Proposition 3.1.** For every fixed integer \(r\ge0\), multiindex \(\alpha\), and compact \(K\subset\mathbb C^d\),

\[
\boxed{
\sup_{\mathbf z\in K}
\left|\partial_t^r\partial_{\mathbf z}^{\alpha}
\left[Z_t^F(\mathbf z)-Z_t^\sigma(L(F)\mathbf z)\right]\right|
\longrightarrow0.
}
\tag{3.1}
\]

**Proof.** Each displayed derivative is a finite sum of an exponential multiplied by a polynomial in fixed normalized fields and their geometric derivatives. Subtract corresponding expressions. Polynomial differences telescope into terms containing at least one residual derivative. For exponential differences, use

\[
|e^u-e^v|\le |u-v|e^{|u|+|v|}.
\]

On a compact phase set, the residual factor tends to zero in every finite \(L^p\), by Proposition 2.1. All polynomial factors have uniform moments, and all exponential factors have uniformly bounded fixed powers by (1.6) and Hölder. Another application of Hölder proves uniform convergence. \(\square\)

If \(L=L(F)\ne0\), put

\[
Q_F(t)=\mathbb E[W_t^F(f)^2],\qquad
\widehat Y_t^F=\frac{W_t^F(f)}{\sqrt{Q_F(t)}},\qquad
Y_t=U_t(f).
\]

The moment case of (3.1) gives

\[
Q_F(t)\to L^2,\qquad
Q_F^{(r)}(t)\to0\quad(r\ge1).
\tag{3.2}
\]

The positive square root is thus defined on a tail, and Proposition 2.1 plus the chain rule imply

\[
\|\partial_t^r(\widehat Y_t^F-\operatorname{sgn}(L)Y_t)\|_{L^p}\to0
\tag{3.3}
\]

for each fixed \(r,p\). All compact entire source jets for the two separately standardized variables therefore agree asymptotically. Spin-flip symmetry removes the sign from their scalar generating functions.

There is no assertion that a nonlinear local odd \(F\) itself has the Lee–Yang property. Proposition 3.1 is an entire-function and moment statement. Any claim about the location or ordering of its zeros would require another argument.

## 4. What an individual normalized zero velocity divides by

For the original spin probe \(f\), write

\[
Y_t=U_t(f),\qquad Z_t=U_t(Af),\qquad
\dot Y_t=Z_t-kY_t,\qquad k=\mathbb E[Y_tZ_t].
\tag{4.1}
\]

The last equality follows from \(\mathbb EY_t^2=1\). Let

\[
\varphi_t(\lambda)=\mathbb E\cos(\lambda Y_t).
\]

At finite \(t\), the positive-source simplicity result in [Lee–Yang coordinates](lee-yang-coordinates.md) gives simple ordered positive zeros \(\lambda_j(t)\). They are the raw zeros multiplied by \(\sqrt{V(t)}\). Set

\[
p_j(t)=\frac2{\lambda_j(t)^2},\qquad
v_j(t)=-\partial_t\log\lambda_j(t)=\ell_j(t)-k(t).
\]

Differentiating the zero equation gives the exact identity

\[
\boxed{
v_j=
\frac{\mathbb E[(Z_t-kY_t)\sin(\lambda_jY_t)]}
{\mathbb E[Y_t\sin(\lambda_jY_t)]},
\qquad
\dot p_j=2p_jv_j.
}
\tag{4.2}
\]

Indeed,
\(\partial_t\varphi_t(\lambda)=-\lambda\mathbb E[\dot Y_t\sin(\lambda Y_t)]\)
and
\(\partial_\lambda\varphi_t(\lambda)=-\mathbb E[Y_t\sin(\lambda Y_t)]\).
Their chain rule at a root gives (4.2), with the indicated sign.

Propositions 2.1–3.1 control errors in the numerator and denominator caused by replacing the spin by a fixed local odd representative. They do not lower-bound the denominator at a moving root. With a uniform nonzero root slope and bounded root location, the implicit-function estimates would transfer the velocity too. Without such a bound, an \(o(1)\) numerator error may be comparable with the whole numerator and denominator.

Even when transfer is well conditioned, replacing the observable does not make \(v_j\) zero. At leading order it multiplies both the raw spin insertion and its geometric derivative by the same \(L(F)\). After own normalization, that factor cancels. Thus the theorem identifies microscopic representatives of the same unknown scale response. It supplies no new identity annihilating that response.

The next section shows that the denominator issue occurs for positive sources in the exact prescribed state, and can persist despite convergence of every fixed entire response derivative.

## 5. Native two-endpoint sources: small slopes and a discontinuous velocity limit

Let \(x_L=Le_1\) and \(g_L=G(x_L)\). Positive couplings give \(g_L>0\), and the critical infrared/MMS bound gives \(g_L\to0\); the latter bound is recorded, with dimension scope, in [Panis v1, equation (1.11)](https://arxiv.org/html/2406.15243v1#S1.SS3).

Spin-flip symmetry determines the two-spin marginal exactly:

\[
\mathbb P(\sigma_0=s,\sigma_{x_L}=t)=\frac{1+g_Lst}{4}.
\tag{5.1}
\]

All calculations below are therefore exact for this three-dimensional critical Ising state. Write \(g=g_L\).

### 5.1 Equal positive weights: no uniform root slope

For

\[
Y_g=\frac{\sigma_0+\sigma_{x_L}}{\sqrt{2(1+g)}},
\]

one has

\[
\varphi_g(z)=
\frac{1-g}{2}+\frac{1+g}{2}
\cos\!\left(z\sqrt{\frac2{1+g}}\right).
\tag{5.2}
\]

The first positive zero and its slope are

\[
\lambda_1(g)=\sqrt{\frac{1+g}{2}}\,
\arccos\!\left(\frac{g-1}{g+1}\right)
\longrightarrow\frac{\pi}{\sqrt2},
\]
\[
\boxed{
|\varphi_g'(\lambda_1(g))|
=\sqrt{\frac{2g}{1+g}}\longrightarrow0.
}
\tag{5.3}
\]

Meanwhile

\[
\mathcal B(Y_g)=3-\mathbb EY_g^4
=\frac{1+3g}{1+g}\longrightarrow1.
\tag{5.4}
\]

The limiting characteristic function is \(\cos^2(z/\sqrt2)\), with a double first positive zero. Bounded first zero and a positive non-Gaussian deficit therefore do not imply a support-uniform slope lower bound, even for positive sources in the prescribed state.

This observation alone is not a velocity counterexample. At equal source weights, symmetry gives \(a_{j,0}=a_{j,x_L}=1/2\) for every raw zero. For an arbitrary infinitesimal weight direction \((d_0,d_1)\), both the raw zero response and the half-variance response equal \((d_0+d_1)/2\). Thus \(v_j=\ell_j-k=0\) exactly at equal weights. Numerator and denominator cancellations can protect the velocity despite the small slope.

### 5.2 An imbalance of order \(\sqrt g\) resolves that cancellation

Consider the positive weights

\[
S_{g,\epsilon}=(1+\epsilon)\sigma_0+(1-\epsilon)\sigma_{x_L},
\quad |\epsilon|<1,
\]
\[
\operatorname{Var}S_{g,\epsilon}=2v(g,\epsilon),
\qquad
v(g,\epsilon)=(1+g)+(1-g)\epsilon^2.
\tag{5.5}
\]

Its standardized characteristic function is

\[
\varphi_{g,\epsilon}(z)=
\frac{1+g}{2}\cos\!\left(z\sqrt{\frac2v}\right)
+\frac{1-g}{2}\cos\!\left(\epsilon z\sqrt{\frac2v}\right).
\tag{5.6}
\]

Write \(s=2\rho=\lambda\sqrt{2/v}\). The raw root equation is

\[
H(s,\epsilon,g):=(1+g)\cos s+(1-g)\cos(\epsilon s)=0.
\tag{5.7}
\]

For small \(g>0\), \(\epsilon=c\sqrt g\), the first two positive roots are the two roots near \(\pi\). With
\(D(c)=\sqrt{4+\pi^2c^2}\),

\[
s_1=\pi-\sqrt g\,D(c)+O_C(g),\qquad
s_2=\pi+\sqrt g\,D(c)+O_C(g),
\tag{5.8}
\]

uniformly for \(|c|\le C\).

Here is a direct uniform justification. The root equation can be written, with \(\delta=s-\pi\),

\[
(1+g)(1-\cos\delta)
=2g+(1-g)(1-\cos(\epsilon(\pi+\delta))).
\tag{5.9}
\]

Uniform convergence of \(H\) first puts its two nearby zeros in a fixed small neighborhood of \(\pi\). In that neighborhood \(H_{ss}\ge1/2\) for sufficiently small \(g\) and \(|c|\le C\). Since \(H(\pi)<0\) and \(H\) is positive at the two endpoints of the neighborhood, there is exactly one zero on each side, and no earlier positive zero outside it. Equation (5.9) implies \(\delta^2\le C_Cg\). Dividing its Taylor expansion by \(g\) then gives
\(\delta^2/g=4+\pi^2c^2+O_C(\sqrt g)\).
The two signs of \(\delta\) prove (5.8). Convexity also makes the zeros simple.

Implicit differentiation gives the exact formula

\[
\partial_\epsilon s=
-\frac{(1-g)s\sin(\epsilon s)}
{(1+g)\sin s+(1-g)\epsilon\sin(\epsilon s)}.
\tag{5.10}
\]

The half-variance response in the \(\partial_\epsilon\) direction is

\[
k_\epsilon=\frac{(1-g)\epsilon}{v(g,\epsilon)}.
\tag{5.11}
\]

Using (5.8) in (5.10), uniformly for \(|c|\le C\),

\[
\partial_\epsilon s_1
=-\frac{\pi^2c}{D(c)}+O_C(\sqrt g),\qquad
\partial_\epsilon s_2
=\frac{\pi^2c}{D(c)}+O_C(\sqrt g).
\tag{5.12}
\]

The denominators are respectively
\(\sqrt gD(c)+O_C(g)\) and
\(-\sqrt gD(c)+O_C(g)\); since \(D(c)\ge2\), division is uniform. Consequently the centered responses of the normalized roots satisfy

\[
\boxed{
-\partial_\epsilon\log\lambda_1(g,c\sqrt g)
\longrightarrow\frac{\pi c}{\sqrt{4+\pi^2c^2}},
\quad
-\partial_\epsilon\log\lambda_2(g,c\sqrt g)
\longrightarrow-\frac{\pi c}{\sqrt{4+\pi^2c^2}}.
}
\tag{5.13}
\]

At \(\epsilon=0\) both responses are exactly zero. For any fixed \(c\ne0\), (5.13) gives different nonzero limiting responses.

### 5.3 Entire response comparison does not detect the root derivative difference

Define two source paths, for \(u\) in a fixed neighborhood of zero,

\[
\Phi_L^{(c)}(u,z)=\varphi_{g_L,u+c\sqrt{g_L}}(z),
\qquad
\Phi_L^{(0)}(u,z)=\varphi_{g_L,u}(z).
\]

For every fixed derivative orders \(r,m\), every \(u_0<1/2\), and every compact complex \(z\)-set \(K\),

\[
\sup_{|u|\le u_0,\ z\in K}
|\partial_u^r\partial_z^m
(\Phi_L^{(c)}-\Phi_L^{(0)})(u,z)|\longrightarrow0.
\tag{5.14}
\]

Indeed, the explicit function (5.6) is analytic jointly in \(\epsilon,z\), uniformly for \(0\le g\le1/2\) and \(\epsilon\) in a fixed complex neighborhood of \([-u_0,u_0]\). Its denominator has no zero there. The shift \(c\sqrt g\) tends to zero, so the fundamental theorem of calculus, or Cauchy estimates on a slightly larger neighborhood, gives (5.14), even with an \(O_{c,r,m,K,u_0}(\sqrt g)\) bound.

Nevertheless the first normalized zero's centered \(u\)-velocity at \(u=0\) tends to the nonzero first value in (5.13) for \(c\ne0\), and is identically zero for the comparison path. Thus convergence of all fixed entire response derivatives is insufficient to transfer an individual ordered zero's velocity near a merging pair.

This does not show failure of low-root coordinate convergence: both first coordinates here converge. It also does not show failure of an integrated variation budget along the geometric scale path of a fixed smooth probe. The source supports and the comparison paths vary with \(L\). It does show that passing from an \(o(1)\) entire-response comparison to individual root velocities requires information not supplied by that comparison.

The cancellation can be seen directly in the root budget. Both \(p_1,p_2\) tend to \(4/\pi^2\), while their limiting velocities are opposite. Hence

\[
p_1^2v_1+p_2^2v_2\to0,\qquad
p_1^2|v_1|+p_2^2|v_2|
\to\frac{32|c|}{\pi^3\sqrt{4+\pi^2c^2}}.
\tag{5.15}
\]

Signed cluster response can be small while the absolute individual response remains appreciable.

## 6. A stable bridge for separated zero clusters

Let \(\Gamma\) be a positively oriented smooth simple closed contour whose closed interior lies in the open right half-plane, and with \(\varphi_t\) nonzero on the contour. If \(h\) is holomorphic on a neighborhood of the closed interior, then the sum over enclosed zeros, counted with multiplicity, is

\[
C_h(t)=\sum_{\lambda_j\text{ inside }\Gamma}h(\lambda_j)
=\frac1{2\pi i}\oint_\Gamma
h(z)\frac{\partial_z\varphi_t(z)}{\varphi_t(z)}\,dz.
\tag{6.1}
\]

The zero count remains fixed as long as the contour is zero free. Differentiation and integration by parts along the closed contour give

\[
\boxed{
\dot C_h(t)=
-\frac1{2\pi i}\oint_\Gamma
h'(z)\frac{\partial_t\varphi_t(z)}{\varphi_t(z)}\,dz.
}
\tag{6.2}
\]

This formula has no division by an individual root slope. It is valid through mergers of zeros inside \(\Gamma\).

Suppose \(\widetilde\varphi_t\) is another entire family, both boundary moduli are at least \(\delta>0\), and \(|\partial_t\varphi_t|\le B\) on the boundary. Then

\[
|\dot{\widetilde C}_h-\dot C_h|
\le\frac{\operatorname{length}(\Gamma)}{2\pi}
\sup_\Gamma|h'|
\left[
\frac{\sup_\Gamma|\partial_t\widetilde\varphi_t-\partial_t\varphi_t|}{\delta}
+\frac{B\,\sup_\Gamma|\widetilde\varphi_t-\varphi_t|}{\delta^2}
\right].
\tag{6.3}
\]

Thus Proposition 3.1 transfers the signed response of each such separated cluster between fixed microscopic representatives. Taking \(h(z)=(2/z^2)^q\), \(q=1,2,\ldots\), gives cluster sums of powers of the normalized zero masses. For the spin zeros,

\[
\dot C_h(t)=2q\sum_{\lambda_j\text{ inside }\Gamma}p_j^qv_j.
\tag{6.4}
\]

Although a general local odd representative need not have real Lee–Yang zeros, its enclosed zeros can still be counted in (6.1), and the analytic transfer remains valid.

There is also a subsequential version with no full law limit assumed. Entire compactness lets one choose a scalar-law subsequence \(\varphi_{t_n}\to\varphi_*\). Around any finite cluster of nonzero zeros of \(\varphi_*\), choose \(\Gamma\) whose boundary has no limiting zero. Compact convergence supplies a uniform boundary lower bound along that subsequence. Uniform first geometric moment bounds supply \(B\). The local-odd source-response comparison then applies in (6.3). It identifies representative-independent clustered responses; it does not make those responses converge or vanish.

For the native example in Section 5, one contour enclosing the first pair remains uniformly separated from all other zeros. Its signed response tends to zero, consistently with (5.14) and (5.15), although the two separate velocities have distinct nonzero limits.

## 7. The remaining support and scale quantifiers

The derivative theorem in Section 2 leaves the microscopic \(F\) fixed. It enlarges only the finite list \(g,Ag,\ldots,A^rg\) of fixed continuum test functions. It cannot be applied to an observable with scale-dependent support or unbounded coefficients merely by calling that observable local at each separate scale.

Even a fixed-support example shows why amplifying a vanishing local projection changes the question. Let \(F_v=\sigma_v-\sigma_0\), where \(v\) is a fixed lattice vector. Then \(L(F_v)=0\), and exact reindexing gives, with \(a=e^{-t}\),

\[
R_t^{F_v}(g)
=U_t(g(\,\cdot-av)-g)
=-a\,U_t(v\cdot\nabla g)+O_{L^p}(a^2)
\tag{7.1}
\]

for every finite \(p\), by Taylor's formula and the common moment envelope. The unamplified field vanishes. After multiplication by \(a^{-1}\), the leading term is the still unknown spin field evaluated on a derivative test. The fixed-local theorem alone cannot declare that term zero.

For growing supports, the separate [growing-block analysis](growing-block-normalization.md) gives a stronger native distinction. For its fixed positive reference probe \(\psi\), symmetric linear blocks have projection-error norm comparable to \(\min\{1,(R/N)^2\}\) in every fixed finite \(L^p\), uniformly in integer \(R\ge1\) and large real \(N\). The microscopic upper bound applies to every Schwartz test. At \(R/N\to\infty\), the reference-probe residual variance tends to one. Thus a macroscopic blocking operation cannot be replaced by fixed-local spin projection. The absolute-coefficient estimate for nonlinear majority has exponential constants, but the subsequent [convex-moment theorem](lipschitz-local-odd-moment-comparison.md) replaces them by polynomial constants. This improves moment control without supplying the growing-support covariance-cancellation rate.

The current IIC theorem supplies no rate turning (2.1) or (3.1) into an integrable geometric-scale error. A qualitative \(o(1)\) statement would not supply such a rate even with a uniformly simple low root. When zeros may merge, Section 5 shows that individual velocity transfer can fail before integrability is considered.

## 8. Research consequence

The useful positive bridge is now precise: fixed local odd projection is compatible with all fixed-order normalized geometric source jets and with the signed response of every separated finite zero cluster. This is stronger than equality of fixed scalar limits and requires no full spin-field limit.

The proposed shortcut to low individual root velocities has two separate gaps. A fixed local replacement reproduces the unknown spin dilation response; it does not cancel it. In addition, entire response errors do not survive division by the slope of a merging individual zero. Section 5 proves that second obstruction for explicit positive sources in the exact critical cubic state.

A further argument based on IIC would therefore have to produce new information about the spin family's macroscopic signed source response, retaining cluster cancellations or proving the needed relative numerator control. Reapplying fixed-local projection to increasingly large blocks, or differentiating its unquantified error, does not provide that information. No full-sequence limit, fixed pure-power amplitude, non-Gaussian limiting anchor, or conformal invariance is established in this note.
