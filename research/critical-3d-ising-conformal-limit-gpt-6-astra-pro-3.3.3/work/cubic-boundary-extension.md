# Macro cubic prediction and the same-law four-point extension defect

Date: 2026-10-07. Investigator: audit_old_unit, unit Ising 3.3.3. The complete [non-author review](review-cubic-boundary-extension.md) approves CP1–CP28 within the stated conditional actual-law class. The review binds the frozen candidate before replacement of this status paragraph; all mathematical statements and proofs are unchanged. The main session also read the complete candidate and review and independently checked their core calculations before adoption.

## 1. Proposed conclusions and what remains open

Assume the actual two-point premises (P) and (R) of LP, with \(p=2\Delta\in(1,2)\), and choose one actual fixed-power field-law subsequence of those spacings. The existing trace theorem identifies its plane trace on that same subsequence. All moments below belong to that one joint actual law \(\mu\).

The first result is a finite four-/six-point certificate for improving the complete microscopic linear predictor. The second is a conditional characterization: an actual non-Gaussian law in this class necessarily has such a strictly improving fixed macroscopic odd cubic predictor for some nonnegative separated product bulk packet. Conversely, such a certificate rules out a Gaussian law. The new converse mechanism uses the previously audited separated analyticity and current four-point bound, together with a fractional Poisson extension; it does not assume a limiting Markov property.

Neither conclusion proves that one actual law is non-Gaussian. No critical fourth amplitude has been supplied. The (P), (R), same-subsequence and complete-linear-prediction inputs remain explicit. Nor does a positive cubic improvement prove that all microscopic nonlinear prediction energy can be approximated by macro polynomials, as SG4b requires.

## 2. Exact inherited setup

Use LP's symmetric free boxes \(\Lambda_N\), separating plane \(B_N\), fixed \(c>0\), and
\[
G(x)\le C_G(1+|x|_\infty)^{-p},\qquad
c^2a^{-p}G(x)\longrightarrow |ax|_2^{-p}
\]
locally uniformly away from zero, along a specified sequence \(a\downarrow0\). The first inequality is global. The second is (R), on that same sequence.

For a fixed real \(f\in C_c^\infty((0,\infty)\times\mathbb R^2)\), with a positive normal support gap, and fixed real \(h\in C_c^\infty(\mathbb R^2)\), put
\[
X_a=c a^{3-\Delta}\sum_{m,z}f(am,az)\sigma_{(m,z)},\qquad
T_a(h)=c a^{2-\Delta}\sum_z h(az)\sigma_{(0,z)}.
\tag{CP1}
\]
Let \(X_a^-\) be the reflected bulk packet,
\[
M_{a,N}=E_N[X_a\mid\sigma_{B_N}],\qquad
L_{a,N}=\operatorname{Proj}_{\operatorname{span}\{\sigma_z:z\in B_N\}}X_a.
\]
The complete microscopic linear coefficients can have either sign and depend on \(a,N\). LP already proves
\[
\lim_{a\downarrow0}\lim_{N\to\infty}
E_N|M_{a,N}-L_{a,N}|^2=d_f=V_f-\mathcal Q_f,
\tag{CP2}
\]
and the approximation of \(L_{a,N}\) by every fixed smooth plane test, with the complete Riesz regression norm. The finite identity is
\(E_N M_{a,N}^2=E_NX_aX_a^-\).
If \(f(\tau,z)=\rho(\tau)\psi(z)\), where \(\rho,\psi\ge0\) are nonzero smooth compactly supported functions and \(\rho\) has positive normal support gap, LP35 gives \(d_f>0\).

The outer free-box limit \(N\to\infty\) is always first. Then choose one field-law subsequence of the already specified spacings. The plane trace \(T(h)\), bulk variables \(X=\Phi(f)\), \(X^-=\Phi(f^-)\), and all of their joint moments are then identified on this same subsequence. No additional subsequence is chosen for a test, a degree, a geometric configuration or a cutoff.

For clarity, the required extraction is available under (P); it does not impose a new law-convergence hypothesis beyond selecting an existing tangent. The normalized block scalar obeys
\[
[c a^{3-\Delta}\Gamma_{\lfloor a^{-1}\rfloor}]^2
\longrightarrow
\int_{[0,1]^3\times[0,1]^3}|x-y|^{-p}\,dx\,dy
\in(0,\infty).
\tag{CP3}
\]
Indeed this is its exact block-pair Riemann sum. The contribution of \(|a(x-y)|\le\epsilon\) is at most \(C(a+\epsilon)^{3-p}\) by (P); outside it (R) applies. The floor changes the physical cube side to \(a\lfloor a^{-1}\rfloor\to1\). Thus these fixed-power laws are constant multiples of the actual \(\Gamma\)-tangents already studied in AS. They inherit the established full Euclidean invariance, separated real analytic Schwinger kernels and same-law original point-kernel convergence.

There is no covariance contact under (P): its body diagonal budget is \(O((a+\epsilon)^{3-p})\), and its plane diagonal budget is \(O((a+\epsilon)^{2-p})\). The previously proved same-law trace passage is therefore consistent with exactly the plane Riesz covariance. Positive-source Wick bounds, with absolute-coefficient envelopes for signed tests, give common moments of every order. In particular every fixed polynomial moment used below converges. We do not put the true variance of an arbitrary signed linear combination into a GHS bound.

## 3. The positive Riesz regression kernel

Set
\[
s=1-\frac p2\in(0,\tfrac12),\qquad
\mathsf P_\tau(z)=\frac{s}{\pi}
\frac{\tau^{2s}}{(\tau^2+|z|^2)^{1+s}},\qquad \tau>0.
\tag{CP4}
\]
This \(\tau\) is a geometric normal height. It is neither GL's spatial random-walk heat time nor GF/LCF's planted-observation time.

Polar integration gives \(\int_{\mathbb R^2}\mathsf P_\tau=1\). For the LP tangential Fourier convention,
\[
\widehat{\mathsf P_\tau}(q)
=\frac{\tau^{2s}}{\Gamma(s)}
\int_0^\infty u^{s-1}e^{-u\tau^2-|q|^2/(4u)}\,du
=\frac{Q(q,\tau)}{Q(q,0)}.
\tag{CP5}
\]
To verify the last equality without a Bessel formula, use LP4 with \(p/2=1-s\):
\[
Q(q,\tau)=\frac{\pi}{\Gamma(1-s)}
\int_0^\infty u^{-1-s}e^{-u\tau^2-|q|^2/(4u)}\,du,
\quad
Q(q,0)=\frac{\pi\Gamma(s)}{\Gamma(1-s)}(|q|^2/4)^{-s}.
\]
In their ratio change variables \(u=|q|^2/(4\tau^2v)\). The first equality of CP5 follows from the Gamma integral for \((\tau^2+|z|^2)^{-1-s}\) and the two-dimensional Gaussian Fourier transform. The value at \(q=0\) follows by continuity and unit mass.

Define
\[
h_f(w)=\int_0^\infty\int_{\mathbb R^2}
f(\tau,z)\mathsf P_\tau(z-w)\,dz\,d\tau.
\tag{CP6}
\]
Then \(\widehat h_f=H_f\) in LP. If \(f\ge0\), \(h_f\ge0\). It is smooth, belongs to \(L^1\cap L^\infty\), and, for fixed \(f\),
\[
|h_f(w)|\le C_f(1+|w|)^{-(4-p)}.
\tag{CP7}
\]
The positive normal gap and bounded support of \(f\) justify differentiation and this tail.

The plane covariance norm is
\[
\|g\|_{\mathcal H}^2
=\iint g(z)g(w)|z-w|^{-p}\,dz\,dw
=\int|\widehat g(q)|^2Q(q,0)\frac{dq}{(2\pi)^2}.
\]
For signed \(g\) this denotes its positive quadratic form. Let
\(L_f=T(h_f)\), defined as the mean-square limit of compact smooth cutoffs. Fourier covariance with every compact smooth plane test proves
\[
L_f=\operatorname{Proj}_{\mathcal H_1}X,\qquad
\|L_f\|_2^2=\mathcal Q_f,
\tag{CP8}
\]
where \(\mathcal H_1\) is the closed linear span of all plane trace tests.

Choose a fixed smooth \(0\le\chi\le1\), equal to \(1\) on the unit disk and supported in the radius-two disk. For \(R\ge1\), set
\[
h_{f,R}(w)=\chi(w/R)h_f(w),\quad
L_{f,R}=T(h_{f,R}),\quad
\epsilon_{f,R}^2=\|h_f-h_{f,R}\|_{\mathcal H}^2.
\]
These are fixed smooth compact-support tests at every fixed \(R\). Moreover
\[
\epsilon_{f,R}^2\le C_f R^{p-4}.
\tag{CP9}
\]
For a direct proof, let \(\alpha=4-p>2\). The absolute double-integral majorant of the tail is
\[
C\iint_{|z|,|w|\ge R}|z|^{-\alpha}|w|^{-\alpha}
|z-w|^{-p}\,dz\,dw
=C R^{4-2\alpha-p} I.
\]
Here \(I<\infty\): the diagonal singularity is integrable because \(p<2\); a split into \(|w|<|z|/2\), comparable radii and \(|w|>2|z|\) bounds the inner convolution by \(C|z|^{-p}\), and \(\alpha+p=4\). This proves the stated exponent and mean-square definition of \(L_f\).

## 4. A finite cubic certificate, with its exact cost

Take one nonzero nonnegative \(h\in C_c^\infty(\mathbb R^2)\), let
\[
Y=T(h),\qquad v=E_\mu Y^2>0,\qquad
\mathsf C_h=Y^3-3vY,\qquad S_h=E_\mu\mathsf C_h^2.
\tag{CP10}
\]
The subtraction is Gaussian Wick normal ordering with the actual two-point variance. It is useful because, for every centered linear field variable \(Z\),
\[
E_\mu[Z\mathsf C_h]=\kappa_{4,\mu}(Z,Y,Y,Y).
\]
It does **not** make \(\mathsf C_h\) orthogonal to the actual linear trace space. In fact
\(E_\mu[Y\mathsf C_h]=\kappa_{4,\mu}(Y)\), which need not vanish.

Define the same-law fourth extension defects
\[
\begin{split}
b_{f,h,R}
&=\kappa_{4,\mu}(X,Y,Y,Y)
-\kappa_{4,\mu}(L_{f,R},Y,Y,Y),\\
b_{f,h}
&=E_\mu[(X-L_f)\mathsf C_h]
=\lim_{R\to\infty}b_{f,h,R}.
\end{split}
\tag{CP11}
\]
The limit uses only mean-square approximation and the sixth moment of \(Y\), not a moment bound for the growing microscopic regression coefficients. Cauchy–Schwarz gives the certified error
\[
|b_{f,h,R}-b_{f,h}|
\le\epsilon_{f,R}\sqrt{S_h}.
\tag{CP12}
\]

For real \(\lambda\), the proposed **fixed macroscopic** polynomial is
\[
P_{f,h,R,\lambda}
=T(h_{f,R})+\lambda\{T(h)^3-3vT(h)\}.
\tag{CP13}
\]
Its tests, \(R\), \(v\) and \(\lambda\) are fixed after selecting \(\mu\), before varying \(a,N\). Use exactly those coefficients in the lattice polynomial \(P_a\). In particular the Wick coefficient is the limiting \(v\), not a configuration-dependent or newly optimized coefficient at each lattice spacing.

The finite reflection identity, followed by local all-moment convergence, gives
\[
\begin{split}
\mathcal D_\mu(P)
&:=\lim_{a\downarrow0}\lim_{N\to\infty}
E_N|M_{a,N}-P_a|^2\\
&=V_f-2E_\mu[XP]+E_\mu P^2.
\end{split}
\tag{CP14}
\]
It is important that this is an actual-box prediction defect. It is not being identified with
\(\|E_\mu[X\mid T]-P\|_2^2\); that identification would omit the unresolved hidden boundary energy.

Since \(X-L_f\) is orthogonal to linear traces,
\[
\boxed{
\mathcal D_\mu(P_{f,h,R,\lambda})
=d_f+\epsilon_{f,R}^2
-2\lambda b_{f,h,R}+\lambda^2S_h.}
\tag{CP15}
\]
The same-law cumulant identity proves the cross term exactly. At a finite mesh the coefficient \(v\) may differ from \(E_NT_a(h)^2\), so the literal cumulant cancellation is only asserted after its moment limit; CP14 itself is exact before the limit.

For \(S_h>0\), the optimal displayed coefficient is \(\lambda=b_{f,h,R}/S_h\), and the improvement over the **complete microscopic linear baseline** is
\[
\boxed{
\mathcal I_{f,h,R}
=\frac{b_{f,h,R}^2}{S_h}-\epsilon_{f,R}^2,\qquad
\mathcal D_\mu(P)=d_f-\mathcal I_{f,h,R}.}
\tag{CP16}
\]
Every quantity in this test uses the known Riesz two-point covariance, finitely many actual fourth moments, and one actual sixth moment. The linear cutoff error is deterministic and explicitly bounded by CP9. A nonzero fourth coefficient alone at a poor cutoff is insufficient; the subtraction of \(\epsilon_{f,R}^2\) is essential.

For fixed \(f,h\),
\[
b_{f,h}\ne0
\quad\Longleftrightarrow\quad
\mathcal I_{f,h,R}>0\text{ for some finite }R.
\tag{CP17}
\]
If \(b_{f,h}=0\), CP12 gives \(b_{f,h,R}^2\le\epsilon_{f,R}^2S_h\) for every \(R\). If \(b_{f,h}\ne0\), choose \(R\) so that
\(\epsilon_{f,R}\sqrt{S_h}\le|b_{f,h}|/4\); then
\[
\mathcal I_{f,h,R}\ge\frac{b_{f,h}^2}{2S_h}>0.
\tag{CP18}
\]
Such a finite \(R\) follows explicitly from CP9. No passage \(R=R(a)\) is involved.

### 4.1 Uniform nondegeneracy of this positive-source cubic

There are useful universal bounds
\[
\boxed{\frac14v^3\le S_h\le18v^3.}
\tag{CP19}
\]
Here the positive-source hypothesis is essential for the adopted Lee–Yang inequality.

Write \(m_j=E_\mu Y^j\) and \(q=3v^2-m_4\ge0\).
The ordinary Wick bound is \(m_6\le15v^3\), while Cauchy gives \(m_4\ge v^2\). Thus
\(S_h=m_6-6vm_4+9v^3\le18v^3\).
The fixed positive-source Lee–Yang repair, its (3.2) at \(m=3\), gives
\(m_6\ge15v^3-15vq\); hence
\[
S_h\ge6v^3-9vq.
\]
Also \(m_6\ge m_4^2/v\), so \(S_h\ge q^2/v\).
If \(q\le v^2/2\), the first lower bound is at least \(3v^3/2\). Otherwise the second is at least \(v^3/4\). This proves CP19.

Consequently the signal can never be accompanied by a vanishing or ill-defined denominator in this positive-probe class. In CP18 one may replace its right side by \(b_{f,h}^2/(36v^3)\). The inequality \(0\le\mathcal D_\mu(P)\) also forces every certified improvement to be at most \(d_f\).

## 5. Relation to the complete microscopic residual

The signal is the limit of a covariance in the actual boxes:
\[
\lim_{a\downarrow0}\lim_{N\to\infty}
E_N[(X_a-L_{a,N})\mathsf C_{h,a}]
=b_{f,h},
\qquad
\mathsf C_{h,a}=T_a(h)^3-3vT_a(h).
\tag{CP20}
\]
Since \(\mathsf C_{h,a}\) is plane-measurable, \(X_a\) can equally be replaced by \(M_{a,N}\) here.

A direct fixed-\(a\) justification of the inner limit uses LP's finite-energy graph-core result. Write \(L_{a,N}=g_{a,N}\cdot\sigma_{B_N}\), extended by zero to \(\ell^2(\mathbb Z^2)\). That result gives \(g_{a,N}\to g_a\) in \(\ell^2\) at each fixed \(a\). For the finite-support polynomial \(\mathsf C_{h,a}\), let
\(b_N(z)=E_N[\sigma_z\mathsf C_{h,a}]\), also extended by zero. The four-spin Wick inequality and absolute weights give
\[
|b_N(z)|\le C_{a,h}\sum_{y\in K_{a,h}}G((0,z-y)).
\]
The finite set \(K_{a,h}\) and constant are fixed at this stage. Each translate is in \(\ell^2(\mathbb Z^2)\) under (P), since \(p>1\). Local free-volume moment convergence and dominated convergence therefore imply \(b_N\to b_\infty\) in \(\ell^2\); the scalar product with \(g_{a,N}\) converges. Thus the inner limit in CP20 exists.

For the subsequent spacing limit, compare \(L_{a,N}\) with the **fixed** smooth \(T_a(h_{f,R})\). LP6, Cauchy and the common sixth moment give, after \(N\), then \(a\),
an error at most \(\epsilon_{f,R}\sqrt{S_h}\). The remaining fixed polynomial cross moment converges to \(b_{f,h,R}\). Finally take \(R\to\infty\) and use CP12. No sixth-moment estimate for \(L_{a,N}\) was assumed.

In particular
\[
|b_{f,h}|^2\le d_f S_h
\tag{CP21}
\]
by finite-box Cauchy and CP2/CP20. This is a constraint on the same actual fourth/sixth moments. It gives no lower bound on \(b_{f,h}\).

## 6. A proposed completeness theorem for cubic detection

**Theorem.** In the conditional actual-law class fixed in §2, the following are equivalent.

1. The body-field law \(\mu\) is non-Gaussian.
2. Some nonnegative separated product packet \(f=\rho\otimes\psi\) and some nonzero nonnegative compact smooth plane test \(h\) have \(b_{f,h}\ne0\).
3. Some fixed odd cubic polynomial CP13, with such \(f,h\) and a finite \(R\), strictly improves the complete microscopic linear prediction in CP2 along this same actual law subsequence.

The equivalence between 2 and 3 is CP17. A Gaussian body law has its same-law mean-square linear trace jointly Gaussian; then every cumulant in CP11 is zero. The new direction 1 implies 2 is proved next. It uses the actual analytic fourth kernel, not Gaussian closure, and supplies no positive numerical critical amplitude.

### 6.1 Actual connected kernel bounds on a fixed plane

Let \(U_4(x_1,x_2,x_3,x_4)\) be the separated connected fourth density of \(\mu\). AS supplies its analyticity and Euclidean invariance on \(\operatorname{Conf}_4(\mathbb R^3)\).

The finite random-current identity ADC v4 (3.11), with each of its three pairings, and same-law original point-kernel convergence give
\[
-2\min_{\{ij\}\{kl\}}
\{|x_i-x_j|^{-p}|x_k-x_l|^{-p}\}
\le U_4(x_1,x_2,x_3,x_4)\le0.
\tag{CP22}
\]
Only the probability bound by one is used. No augmented-component comparison or positive intersection probability is imported.

Fix three distinct plane points \(y_1,y_2,y_3\in\mathbb R^2\). For \(z\notin\{y_1,y_2,y_3\}\), define
\[
u(z)=U_4((0,z),(0,y_1),(0,y_2),(0,y_3)).
\]
Then \(u\) is analytic off the three points, is globally bounded there, and is \(O(|z|^{-p})\) at infinity. Near \(z=y_j\), use in CP22 a pairing in which \(z\) is paired with a different source. Both its factors remain bounded. Away from the three points a compactness bound applies, and at infinity every pairing gives the displayed decay. Arbitrary values at the three points give a bounded measurable function with the same distribution.

No point spin or pointwise plane trace random variable is being introduced. These are separated Schwinger densities. Its integrals against fixed plane tests equal the joint trace cumulants. To check the latter, first use disjoint compact supports away from all diagonals, where the original kernel passage identifies the trace density. The omitted pair-diagonal neighborhoods are controlled by the ordinary Wick pairing majorant and the two-dimensional Riesz integrability \(p<2\). Each pairing has disjoint labels, and its paired singularity integrates as \(O(\epsilon^{2-p})\); equality between labels from different pairs has zero mass under the locally integrable product majorant. Hence there is no hidden contact when the neighborhoods are removed. The same argument works for mixed bulk/plane tests; the bulk gap avoids cross-plane collisions.

### 6.2 Universal cubic invisibility forces Poisson extension

Suppose conclusion 2 fails for every nonnegative product \(f\) and positive \(h\). Equivalently, all such \(b_{f,h}\) vanish. Multilinear polarization on the open positive coefficient cone gives
\[
E_\mu[(X-L_f)
\{Y_1Y_2Y_3-C_{12}Y_3-C_{13}Y_2-C_{23}Y_1\}]=0,
\tag{CP23}
\]
for all nonnegative smooth \(h_1,h_2,h_3\), \(Y_i=T(h_i)\), \(C_{ij}=E_\mu Y_iY_j\). Indeed the coefficient of \(t_1t_2t_3\) in \(b_{f,\sum t_i h_i}\) is six times this expression. Linearity in \(f\) and density of products then give the identity for arbitrary test \(f\) at positive normal distance. There is no use of \(h\mapsto T(h)\) as a pointwise map.

Use CP6 to insert the exact regression kernel. For \(h_i\) supported in mutually disjoint small neighborhoods, the trace-density identification and Fubini give, in tensor-test form,
\[
U_4((\tau,z),(0,y_1),(0,y_2),(0,y_3))
=(\mathsf P_\tau*u)(z),\qquad \tau>0.
\tag{CP24}
\]
The fixed-source bounds in CP22 justify the unbounded \(w\)-integral from \(h_f\) and its cutoff removal. Locally in a separated triple of \(y_i\), they give a common global bound on \(u(w)\) and a common polynomial tail. The integrand converges pointwise except on finitely many null points as the \(y_i\) vary. Thus dominated convergence makes the right side continuous jointly with those source positions. The left side is analytic. The tensor-test identity therefore holds at every such separated configuration, not only almost everywhere.

### 6.3 The boundary extension is forced to be fractionally harmonic

Take \(z\) away from the three sources. Analyticity across \(\tau=0\), with all four labels still separated, gives
\[
U_4((\tau,z),(0,y_1),(0,y_2),(0,y_3))-u(z)=O(\tau).
\]
Reflection in the plane actually gives \(O(\tau^2)\), but the weaker bound suffices since \(2s<1\).

The exact positive Poisson formula gives
\[
\frac{(\mathsf P_\tau*u)(z)-u(z)}{\tau^{2s}}
=\frac{s}{\pi}\int_{\mathbb R^2}
\frac{u(w)-u(z)}{(\tau^2+|w-z|^2)^{1+s}}\,dw.
\tag{CP25}
\]
The left side tends to zero by CP24 and the preceding analytic estimate. On the right, local \(C^1\) regularity at \(z\) gives an integrable \(O(|w-z|^{-1-2s})\) majorant, with planar radial measure; its radial integral is \(\int_0^1r^{-2s}\,dr<\infty\). The far part is integrable by boundedness of \(u\). Dominated convergence therefore gives
\[
(-\Delta)^s u(z)=0,\qquad z\notin\{y_1,y_2,y_3\}.
\tag{CP26}
\]
Here the fractional Laplacian is a fixed positive normalization of
\(\int[u(z)-u(w)]|z-w|^{-2-2s}\,dw\).
For these exponents the integral is absolutely convergent at every such \(z\). This calculation is the needed portion of the classical Caffarelli–Silvestre boundary formula, explicitly checked in the present regularity class. There is no exchange of a mesh limit with a normal derivative.

### 6.4 Boundedness removes every possible point source

Define the distribution \(F=(-\Delta)^s u\) by
\(\langle F,\varphi\rangle=\langle u,(-\Delta)^s\varphi\rangle\).
For bounded \(u\), this is legitimate for compact smooth \(\varphi\):
\((-\Delta)^s\varphi\in L^1\), using the difference integral locally and its \(O(|z|^{-2-2s})\) tail. It is a continuous distribution. The pointwise computation CP26, with Fubini on a compact set separated from the three sources, identifies this distribution there. Thus its support is contained in those three points.

For a test \(\varphi_\epsilon(z)=\varphi((z-y_j)/\epsilon)\), with small enough support to exclude the other points, scaling gives
\[
|\langle F,\varphi_\epsilon\rangle|
\le\|u\|_\infty\|(-\Delta)^s\varphi_\epsilon\|_1
=\|u\|_\infty\epsilon^{2-2s}
\|(-\Delta)^s\varphi\|_1\longrightarrow0.
\tag{CP27}
\]
A distribution supported at one point is a finite linear combination of Dirac derivatives. Applied to the rescaled tests, those terms are constants times \(\epsilon^{-|\alpha|}\partial^\alpha\varphi(0)\). Choosing a smooth test with any prescribed finite Taylor jet makes CP27 exclude every coefficient, including the undifferentiated Dirac mass. Doing this separately at the three points gives \(F=0\) globally.

For completeness, global bounded fractional harmonicity here implies constancy without a separate probabilistic Liouville theorem. If a Schwartz test has Fourier support away from zero, divide its Fourier transform by \(|q|^{2s}\). Testing \(F=0\) against the inverse transform shows that \(\widehat u\) is supported at zero. The same point-support theorem makes \(u\) a polynomial distribution. Boundedness makes it constant, and \(u(z)=O(|z|^{-p})\) makes that constant zero. This reasoning uses the fractional operator only on test functions; no undefined multiplication of an arbitrary distribution by a nonsmooth multiplier at \(q=0\) occurs.

Consequently \(u=0\) and CP24 gives \(U_4=0\) whenever three separated labels lie in the plane and the fourth is off it. Every nondegenerate tetrahedral configuration can be moved into this geometry by a Euclidean isometry. Collinear or coplanar degeneracies follow by continuity on the separated configuration space. Hence the actual connected kernel vanishes on all of \(\operatorname{Conf}_4\).

The no-contact statement in §2, or the earlier general connected-contact theorem, then makes the complete fourth cumulant distribution zero. The already audited positive-source Lee–Yang repair proves that this forces the actual field law to be Gaussian. This is the contrapositive of 1 implies 2 and completes the theorem.

The constructive extraction of nonnegative tests is also explicit at the qualitative level: a nonzero continuous defect kernel has one nonzero pairing against nonnegative \(f=\rho\otimes\psi\) and three separated nonnegative \(h_i\). The cubic polynomial in positive coefficients used in CP23 is then not identically zero, so some positive combination \(h=\sum_i t_i h_i\) has \(b_{f,h}\ne0\). CP9 and CP18 select a finite cutoff \(R\), and CP16 selects a fixed \(\lambda\). No numerical lower bound on this signal is obtained from analyticity alone.

## 7. What this does and does not say about the hidden boundary energy

Let \(\mathcal T\) be the sigma algebra generated by a fixed countable dense family of smooth trace tests, and put \(m_f=E_\mu[X\mid\mathcal T]\). Fixed trace polynomials are dense in \(L^2(\mathcal T)\). One proof uses the common exponential moments: if an \(L^2\) variable is orthogonal to all polynomials of a fixed finite trace vector, its corresponding signed measure has an analytic Laplace transform with every Taylor coefficient zero; uniqueness of the Fourier transform makes its conditional expectation zero. Increase the number of coordinates and use martingale convergence. Even/odd symmetry allows odd polynomials for this odd \(X\).

For every fixed polynomial, CP14 is nonnegative. Optimizing a scalar multiple first and then using the stated density proves \(\|m_f\|_2^2\le V_f\). As \(L_f\) is its linear projection,
\[
d_f=
\underbrace{\|m_f-L_f\|_2^2}_{\text{macro nonlinear energy}}
+
\underbrace{V_f-\|m_f\|_2^2}_{\text{unresolved hidden energy}},
\qquad \text{both terms }\ge0.
\tag{CP28}
\]
The cubic theorem implies that for a non-Gaussian \(\mu\), the first term is strictly positive for at least one selected product packet, with CP16 a measurable lower certificate. It does not force the second term to vanish, for that packet or for all packets.

If \(\mu\) is Gaussian, \(m_f=L_f\), so the entire positive LP deficit \(d_f\) can remain in the second term. Thus the existence of \(d_f>0\) and the present cubic characterization do not contradict a hypothetical Gaussian actual tangent. They locate precisely the still-missing alternative. SG4b requires the hidden term to vanish in the appropriate stronger quantifiers; that has not been proved.

## 8. Optional exact observation interpretation

For CP13, all polynomial coefficients are fixed and its degree is three. PO's late-time estimate therefore applies with the same planted observation experiment and
\[
T_a=8(2+p+\varepsilon)\log(1/a).
\]
Its complete or retained response energy tends, in PO's explicit finite-box liminf/limsup enclosure sense, to \(d_f-\mathcal I_{f,h,R}\). LCF applies to \(X_a-L_{a,N}\) on this longer common observation interval as well: \(a^{p-2}e^{-T_a/8}=a^{2p+\varepsilon}\), so its remaining tail is \(O(a^{2p+\varepsilon}+1/\log(1/a))\), and its response energy tends to \(d_f\). Thus the difference of the two retained energies tends to the certified improvement.

No sign is claimed for the difference of the integrands at each time. No limiting stochastic process, common fixed observation time, or exchange of the spacing limit and time integration is assumed. This interpretation is optional; CP15–CP27 do not depend on GF/PO/LCF.

## 9. Sources and exact reading boundary

- Own LP: work/linear-plane-projection.md, 35,906 bytes, SHA256 c75fb71f4946c257384f6c3c776b93c54cacfc96fe99f94472f9b983a989af40, Git blob 30228b0357c27b2d89bfae101f172be9f104b99b. Its whole proof was independently reviewed previously; this exploration reread the setup, regression/graph-core scope, LP6–8, LP30–39 and remaining-gap discussion.
- Own AS: work/analytic-four-point-shape.md, SHA256 10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39, Git blob 07d7f877d516caddc64304a0c5ff2853f8e9c58a. Earlier complete independent review supplies the actual tangent/point-kernel interfaces; AS1–AS24 and the corresponding review's analytic/contact/Gaussian sections were reread here. CP3 explicitly supplies the additional fixed-power normalization conversion needed in the present class. No historical rotation proof is claimed newly proved.
- Peer 3.3.5 plane-trace.md at f245ef496b4de1c8fba44871c6b1f1f2afa9163c, Git blob 85c4847484ba2473271f08ded4e16c8fd7ce9fbd, 9,448 bytes, SHA256 cff4c8e976e90f1eae5aaf528b5c28fd5fd96b1879c9ca985756b81221f148b3. Full 225-line note reread; its prior same-law trace and all-moment theorem is reused, not newly claimed.
- Peer 3.3.4 gaussian-detection-repair.md at the same f245ef4 pin, Git blob c8033128742b87b2667aa6690c7bfe916492bdbe, 12,247 bytes, SHA256 d8119733217ec92d8f1391115229e0d54c41573e9e4f56e5b676f3b22fbb250d. The full proof was reread. Its finite positive-source factorization, coefficient/occupancy inequality (3.2), ordinary Wick positivity and positive-envelope all-moment passage are the exact adopted mechanism. An existing scratch copy had one extra trailing newline (blob 444901844d37b06f3a30ea8b97411a831c525d9e); direct GitHub-plugin retrieval and a complete diff confirmed this was the only difference. The original fixed object is saved alongside this candidate. The withdrawn actual-spectator high-order bound is not used.
- Peer contact-removal.md §§1–4 were reread for the connected/contact scope; the simpler direct (P) diagonal budget suffices here. Its remaining RP/Gaussian regular-covariance sections were not newly needed.
- Primary ADC, arXiv:1912.07973v4, §3.2, exact (3.11), was reopened directly. Its dimension-independent four-point current identity supplies CP22. No four-dimensional asymptotic result is imported.
- Primary Caffarelli–Silvestre, arXiv:math/0608640v2, §2.4 (2.3), §3.1 (3.1)–(3.6), was opened and read directly in the PDF. The HTML endpoint failed. The positive Poisson formula and its fractional boundary relation are existing analysis; CP5 and CP25 reconstruct the exact normalization and needed bounded/punctured regularity case. Their application to actual Ising cubic invisibility, the point-source removal, and CP15–CP19 are the new interfaces proposed here.
- Own PO and LCF are reused only in §8. Their mathematics and limit orders were independently reviewed in the existing session. That optional interpretation is not an input to the cubic/analytic proof.

At the time of this scratch draft, no finite-source lower bound for \(b_{f,h}\), no non-Gaussian actual tangent, no hidden-energy extinction, no full fixed-power law, and no special conformal identity has been established by this exploration.

