# The quadratic cost of an absolute current estimate

Written 2026-10-12. This note studies an attempted upper bound for the combined angular response after its covariance contribution has vanished. It obtains a sharp obstruction to the particular positive-current envelope in [spherical response](spherical-response.md), including optimization over that envelope and its parameter. It does not improve the upper bound on the genuinely signed angular Fisher information.

Under the retained similarity-invariant field-limit hypotheses, every non-Gaussian candidate has normalized positive spherical sources of degree \(L\) on which the optimized envelope bound grows at least \(cL\). Its square therefore already costs \(cL^2\), the threshold that [angular posterior](angular-posterior.md) requires a successful information upper estimate to beat. This happens even if the candidate itself is conformally invariant and its actual angular score is zero.

This is stronger than saying that a positive fourth amplitude need not vanish: it identifies the cutoff growth of the already available upper expression and shows that changing its positive envelope or tuning its parameter cannot remove that growth. It is not a lower bound for the actual signed response and does not exclude a different current estimate that preserves cancellation.

## Retained setting and the expression being tested

Assume exactly the compactified limiting framework of [spherical Ward](spherical-ward.md): an actual critical Ising field limit with full-law Euclidean and scale covariance, covariance

\[
Q(h,k)=\iint_{S^3\times S^3}h(u)k(v)|u-v|^{-2\Delta}\,dV(u)dV(v),
\qquad 0<\Delta<3/2,
\tag{1}
\]

and the inherited mixed moment bounds and current inequalities. The target range is \(1/2<\Delta<1\). Assume in this note that the candidate is non-Gaussian; this is a branch hypothesis, not a proved fact about the target.

Let \(J\) be the chosen sphere rotation generator and write

\[
\mathcal C_4(h_1,h_2,h_3,h_4)
=-\kappa_4(\Psi(h_1),\Psi(h_2),\Psi(h_3),\Psi(h_4)),
\qquad K(H)=\mathcal C_4(H,H,H,H).
\tag{2}
\]

The inherited positive-envelope inequality, after the covariance term has vanished, reads

\[
\left|\mathbb E[\Psi(Jh)e^{i\Psi(h)}]\right|
\le
\frac{K(H)}{24r}\exp\{Q(H,H)/2\},
\quad r>0,\quad H\ge |h|+r|Jh|.
\tag{3}
\]

The genuine lattice formula and its passage to this selected limit were proved in the cited note. Here \(H\) may be any smooth nonnegative envelope. The analysis concerns the right side of (3), not an assumption that (3) is sharp.

For a nonnegative source \(h\), define the optimally chosen expression

\[
\mathfrak B(h)=
\inf_{\substack{r>0,\ H\in C^\infty(S^3),\ H\ge0\\
H\ge h+r|Jh|}}
\frac{K(H)}{24r}e^{Q(H,H)/2}.
\tag{4}
\]

Every admissible pair in (4) gives an upper bound in (3). We prove that a fixed positive constant \(c\) and explicit sources \(h_n\) of degree \(L_n\) satisfy

\[
Q(h_n,h_n)=1,\qquad
\liminf_{n\to\infty}\frac{\mathfrak B(h_n)}{L_n}\ge c>0.
\tag{5}
\]

## A positive fourth measure

The Ising current identity makes \(\mathcal C_4\) positive on four nonnegative sources. The fourth Wick upper bound gives, on such sources, domination by the Gaussian Wick moment functional. Thus \(\mathcal C_4\) is represented on the compact sphere by a finite positive measure \(\mu_4\), dominated by the Wick measure with density

\[
|u_1-u_2|^{-2\Delta}|u_3-u_4|^{-2\Delta}
+|u_1-u_3|^{-2\Delta}|u_2-u_4|^{-2\Delta}
+|u_1-u_4|^{-2\Delta}|u_2-u_3|^{-2\Delta}.
\tag{6}
\]

For example, the measure assertion follows by positive product partitions of unity, followed by uniform approximation of continuous functions. The domination then extends from products to all nonnegative continuous functions. In particular, \(\mu_4\) is absolutely continuous with respect to \(dV^{\otimes4}\).

The inherited positive-source Gaussianity criterion implies

\[
\mu_4\ne0
\tag{7}
\]

on the assumed non-Gaussian branch. Indeed \(\mu_4=0\) would give \(K(1)=0\), and the Ising Wick/Lee–Yang argument in [spherical response](spherical-response.md#spherical-specialization-and-gaussian-branch) would make the whole field Gaussian.

Stereographic transport gives the corresponding positive, locally finite Euclidean fourth measure, still absolutely continuous and dominated by the Euclidean Wick density. We continue to denote its contraction by \(\mathcal C_4\), indicating Euclidean sources when needed. For any nonnegative envelope \(H_0\) with finite Riesz quadratic form,

\[
\mathcal C_4(H_0,H_0,H_0,H_0)
\le 3Q_{\mathbb R^3}(H_0,H_0)^2<\infty.
\tag{8}
\]

Consequently dominated contractions below are legitimate even when a limiting source is obtained by covariance-continuous extension rather than belonging to the Schwartz space.

## Normalized positive caps and their Euclidean profile

Put \(k=3-\Delta\) and fix an integer \(p\ge8\). Let \(\theta\) be spherical distance to the north pole and define

\[
\eta_n(u)=
\left[
\frac{\sin((n+1)\theta)}
{2(n+1)\sin(\theta/2)}
\right]^{2p},
\qquad
h_n=\frac{\eta_n}{Q(\eta_n,\eta_n)^{1/2}},
\qquad L_n=2pn+p.
\tag{9}
\]

These are the positive polynomial caps from the preceding note, now centered exactly at the pole. Equivalently,
\(\eta_n=((1+\cos\theta)/2)^p[U_n(\cos\theta)/(n+1)]^{2p}\),
so their degree is at most \(L_n\). The pointwise bound
\(\eta_n\le C_p(1+n\theta)^{-2p}\)
retains no antipodal peak.

With

\[
F(w)=\left(\frac{\sin|w|}{|w|}\right)^{2p},
\qquad
D=\iint_{\mathbb R^3\times\mathbb R^3}
F(w)F(z)|w-z|^{-2\Delta}\,dw\,dz>0,
\]

the cap calculation gives

\[
Q(\eta_n,\eta_n)\sim n^{-2k}D.
\tag{10}
\]

Let \(f_n=\omega^kh_n\circ P\) be the actual Euclidean source. Write

\[
S_ng(x)=n^{-k}g(x/n),\qquad
f_n=S_ng_n,\qquad
g_n(z)=n^kf_n(nz).
\tag{11}
\]

Then \(g_n\) is radial and, for \(r>0\),

\[
\begin{aligned}
g_n(r)&=
c_n(r^2+n^{-2})^{p-k}
\sin^{2p}\left(2(n+1)\arctan\frac1{nr}\right),\\
c_n&\longrightarrow \frac{2^{k-2p}}{\sqrt D},\\
g(r):=\lim_n g_n(r)
&=\frac{2^k}{\sqrt D}\,r^{-2k}F(2/r).
\end{aligned}
\tag{12}
\]

This is an explicit source profile, not a new probability model.

The phase derivative in the first line is
\(-2(1+1/n)/(r^2+n^{-2})\).
For \(r\le1\), the powers \(p-k\) and \(p-k-1\) are positive, giving uniform bounds on \(g_n\) and \(g_n'\). For \(r\ge1\), use the additional bound on the sine by \(C/r\). Together these give

\[
|g_n(r)|\le C\langle r\rangle^{-2k},\qquad
|g_n'(r)|\le C\langle r\rangle^{-2k-1}.
\tag{13}
\]

They also give pointwise convergence of the first derivatives away from zero.

Use the Euclidean source generators

\[
P=\partial_1,\qquad
K=(2x_1x-|x|^2e_1)\cdot\nabla+2kx_1,
\qquad D_v=-\tfrac12(P+K).
\tag{14}
\]

Equations (13) imply that \(g_n,Pg_n,Kg_n\) share a fixed positive envelope

\[
H_0(x)=C\langle x\rangle^{1-2k}.
\tag{15}
\]

Its Riesz quadratic form is finite. One direct verification is to transfer it to the sphere: its spherical source grows only as inverse distance to the north pole, hence belongs to \(L^2(S^3)\); the kernel in (1) is a bounded \(L^2\) operator for \(2\Delta<3\). Equations (8) and (15) therefore dominate all fourth contractions used next.

## A strictly positive differentiated amplitude

Define

\[
E_n=\mathcal C_4(|Jh_n|,h_n,h_n,h_n).
\tag{16}
\]

The scalar weight \(\omega^k\) is positive, so the Euclidean source corresponding to \(|Jh_n|\) is \(|D_v f_n|\). The exact dilation identity is

\[
D_v S_n=-\tfrac12S_n(n^{-1}P+nK).
\tag{17}
\]

Full-law scaling, applied to the four slots, consequently gives

\[
\frac{E_n}{n}
=\frac12\mathcal C_4\bigl(
|n^{-2}Pg_n+Kg_n|,g_n,g_n,g_n
\bigr)
\longrightarrow
c_*:=\frac12\mathcal C_4(|Kg|,g,g,g).
\tag{18}
\]

Dominated convergence follows from (8), (13), and (15). This is the point where the full-law scaling assumption matters; covariance homogeneity alone would not give (18).

Moreover,

\[
c_*>0.
\tag{19}
\]

To check strictness, \(g(r)>0\) except at zero and a countable set of spheres. For a radial \(g\),

\[
Kg=x_1(rg'(r)+2kg(r)).
\]

Apart from a nonvanishing radial factor, the second factor is

\[
\sin^{2p-1}(2/r)
\left[\sin(2/r)-(2/r)\cos(2/r)\right].
\tag{20}
\]

It vanishes only on a countable set of radii; the extra factor \(x_1\) adds one hyperplane. Hence \(|Kg|\,g\,g\,g\) is strictly positive almost everywhere in the four Euclidean variables. The positive, nonzero measure in (7) is absolutely continuous, so its integral is strictly positive. Finiteness was already supplied by (8).

This argument needs non-Gaussianity and current positivity, but not conformal invariance or nonconformality. It applies on either interacting branch.

## Optimizing the envelope cannot beat the growth

Let \(r_n>0\) be arbitrary, and let any smooth nonnegative \(H_n\) satisfy
\(H_n\ge h_n+r_n|Jh_n|\).
Positivity and multilinearity give

\[
K(H_n)\ge
\mathcal C_4(h_n+r_n|Jh_n|,\ldots,h_n+r_n|Jh_n|)
\ge4r_n E_n.
\tag{21}
\]

The other terms in the expansion are nonnegative. Since \(e^{Q(H_n,H_n)/2}\ge1\),

\[
\frac{K(H_n)}{24r_n}e^{Q(H_n,H_n)/2}
\ge \frac{E_n}{6}.
\tag{22}
\]

This is uniform over all choices, including \(n\)-dependent \(r_n\) and optimized spatial envelopes. Taking the infimum and using \(L_n/n\to2p\) proves the explicit form of (5):

\[
\boxed{\qquad
\liminf_{n\to\infty}
\frac{\mathfrak B(h_n)}{L_n}
\ge\frac{c_*}{12p}>0.
\qquad}
\tag{23}
\]

Thus the square of this upper expression necessarily has order at least \(L_n^2\). The quadratic covariance insertion is already exactly zero, because \(Q(Jh_n,h_n)=0\). Removing that insertion before applying (3) does not change the conclusion.

Fixed matched Gaussian observation does not remove this cost. If
\(\zeta=\Psi+\varepsilon\Gamma\),
then \(Q(h_n,h_n)=1\) and \(Q(Jh_n,h_n)=0\) give exactly

\[
\mathbb E[\zeta(Jh_n)e^{i\zeta(h_n)}]
=e^{-\varepsilon^2/2}
\mathbb E[\Psi(Jh_n)e^{i\Psi(h_n)}].
\tag{24}
\]

Gaussian addition changes no fourth cumulant. Applying the native upper expression and then this identity only multiplies (23) by a fixed positive factor.

## What this excludes

The available information criterion requires \(I_L=o(L^2)\), at least along a subsequence. Such an estimate would imply a uniform \(o(L)\) bound on characteristic Ward responses of unit-\(Q\) sources in the degree-\(L\) record, by score duality. The optimized expression (4) cannot supply that source control, even on a conformally invariant non-Gaussian candidate.

This conclusion is limited to the specified absolute-envelope mechanism. It is not an impossibility theorem for all current methods, and it is not a lower bound on \(I_L\). A genuinely signed current estimate may still cancel the order-\(L\) differentiated amplitude; a method integrating the full posterior response must retain the cancellations that (21) discards.

The inherited complete-posterior fourth-tensor bounds and source-tail budgets were read within their stated scopes. Their vanishing estimates use an original Gaussian-defect branch or a separate unpaid all-degree budget; neither supplies the signed angular estimate on the present interacting branch. No ferromagnetic inequality has been applied to the harmonic posterior's negative quadratic tilt.

The combined angular upper bound remains \(O(L^5)\). No subquadratic improvement was obtained in this batch. The advance is the exclusion, at the exact \(L^2\) threshold, of one concrete optimized upper estimate after its quadratic contribution has already canceled.
