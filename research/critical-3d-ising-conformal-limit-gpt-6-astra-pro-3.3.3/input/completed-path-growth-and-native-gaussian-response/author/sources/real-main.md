# Mesoscopic magnetic saturation and a boundary-amplitude certificate

Ising 3.3.9. Research date: 2026-10-09, Asia/Shanghai. Read-only baseline: `27f594bc58edea146ca5e5fe31786d3809807ef5`. The model and limit quantifiers are those in the complete problem. This note concerns non-Gaussianity; it proves neither the pure-power normalization nor the full scaling limit.

## Result and relation to the existing work

For a nonnegative source in the actual infinite-volume critical free state, the magnetization at a positive source field is bounded by a mesoscopic plus-boundary magnetization, plus a local linear-response term. Combining that bound with the all-zero Lee–Yang response inequality gives

\[
\frac{D_w}{V_w^2}\ge
\frac89(1-r_R(w))^3
\frac{V_w}{W_w^2 b_R^2},\qquad r_R(w)<1.
\tag{1}
\]

Here \(D_w=-\kappa_4(M_w)\), \(V_w=E M_w^2\), \(W_w=\sum_xw_x\), \(b_R\) is the zero-field center magnetization in the radius-R cube with plus boundary, and \(r_R\) is an explicitly defined local susceptibility fraction. A sharper coefficient is given below. The factor \(b_R^{-2}\) replaces the single-spin saturation scale in the earlier bound.

For every fixed nonzero \(f\ge0\) in \(C_c^\infty(\mathbb R^3)\), set \(w_{N,x}=f(x/N)\), where N ranges over all positive real numbers. There are constants \(c_f,\alpha_f>0\) and \(N_f\) such that, with

\[
\chi_N=\sum_{\|z\|_\infty\le N}G(z),\qquad
R_N=\lfloor\alpha_f\sqrt{\chi_N}\rfloor,
\]

(so \(\chi_N=\chi_{\lfloor N\rfloor}\) and \(R_N\) is an integer),

\[
\boxed{\quad
\frac{D_N}{V_N^2}\ge
c_f\frac{\chi_N}{N^3 b_{R_N}^2},\qquad N\ge N_f.
\quad}
\tag{2}
\]

Critical continuity gives \(b_{R_N}\to0\). Thus (2) amplifies the microscopic saturation certificate by a factor tending to infinity. This is an unconditional bound expressed in terms of an original-model boundary response. It is not a positive uniform lower bound: there is no proved upper bound here on \(N^3b_{R_N}^2/\chi_N\).

The earlier unit's [Lee–Yang route](../../../component-small-ball-response/review/quantitative/preparation/source-copies/research/critical-3d-ising-conformal-limit/work/lee-yang-route.md) already used the basic upper bound \(m_c(h)\le b_R+h\chi_R\). Unit 3.3.1 proved the all-zero lower response and the microscopic saturation estimate in [magnetic saturation](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-saturation-mesoscopic-defect.md), and improved its prefactor by pinned GHS in [magnetic resolvent persistence](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/magnetic-resolvent-defect-persistence.md). The present combination retains the mesoscopic boundary amplitude for the actual compact source. It does not claim to dominate every native-current lower bound in the repository or to be a new literature theorem.

## 1. Source, field convention, and local quantity

Throughout, expectations without another label are in the zero-field critical infinite-volume free state on \(\mathbb Z^3\). Its covariance is

\[
G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\mathrm f}.
\]

Fix a nonzero finitely supported source \(w\ge0\). Write

\[
M_w=\sum_xw_x\sigma_x,\quad
W=\sum_xw_x,\quad A=\max_xw_x,\quad
V=E M_w^2>0,\quad D=3V^2-E M_w^4.
\tag{3}
\]

The source-field tilt is \(d\mu_{h,w}=e^{hM_w}d\mu/E e^{hM_w}\), with \(h\ge0\). Thus the Gibbs exponent is \(\beta_c\sum_{\langle xy\rangle}\sigma_x\sigma_y+h\sum_xw_x\sigma_x\); no factor \(\beta_c\) is hidden in h. Set

\[
L_w(h)=E e^{hM_w},\qquad
m_w(h)=\frac{d}{dh}\log L_w(h)=E_{h,w}M_w.
\tag{4}
\]

Let \(\Lambda_R=\{z:\|z\|_\infty\le R\}\), with integer \(R\ge1\). Define the finite-box quantities

\[
b_R=\langle\sigma_0\rangle_{\Lambda_R,\beta_c,0}^{+}>0,
\]

\[
Q_R(z)=
\begin{cases}
\langle\sigma_0\sigma_z\rangle_{\Lambda_R,\beta_c,0}^{\mathrm f},&z\in\Lambda_R,\\
0,&z\notin\Lambda_R,
\end{cases}
\]

\[
B_R(w)=\sum_{x,y}w_xw_y Q_R(y-x),\qquad r_R(w)=B_R(w)/V.
\tag{5}
\]

These two finite-box quantities are comparison devices; the law defining \(V,D,L_w\) remains the prescribed infinite-volume free law. GKS and free-volume monotonicity give

\[
0\le B_R(w)\le V,\qquad
B_R(w)\le A W\chi_R.
\tag{6}
\]

The exact \(B_R\) can be smaller than the last upper bound. All later statements remain valid if \(B_R\) is replaced by any proved larger constant less than V.

## 2. The actual-source magnetic upper bound

**Lemma 1.** For every \(h\ge0\),

\[
\boxed{\quad m_w(h)\le W b_R+h B_R(w).\quad}
\tag{7}
\]

**Proof.** First work in an enclosing finite free box containing every translate \(x+\Lambda_R\) with \(w_x>0\). Condition on the spins outside one such translate. FKG monotonicity in the boundary spins bounds the conditional mean at x from above by the mean in \(x+\Lambda_R\) with plus boundary and fields \(h w_y\) inside. The conditioned boundary may have both signs; it is replaced by the maximal boundary before using GHS.

In this finite comparison box, plus boundary is represented by fixed nonnegative fields on its inner boundary. At zero source field the mean at x is \(b_R\), by translation. Along the ray \(h w\),

\[
\frac{d}{dh}\langle\sigma_x\rangle^+_{x+\Lambda_R,hw}
=\sum_{y\in x+\Lambda_R}w_y
\operatorname{Cov}^+_{x+\Lambda_R,hw}(\sigma_x,\sigma_y).
\tag{8}
\]

GHS says each pair covariance decreases when any nonnegative field increases. Lowering both the boundary fields and the source fields to zero therefore bounds the covariance in (8) by \(Q_R(y-x)\). Integration from zero to h gives

\[
\langle\sigma_x\rangle_{h,w}
\le b_R+h\sum_{y\in x+\Lambda_R}w_yQ_R(y-x).
\tag{9}
\]

Multiply by \(w_x\) and sum. This proves (7) in each sufficiently large enclosing free box. With the finite source and R fixed, the finite-box source moments and tilted expectations converge under genuine free-box exhaustion: \(M_w\) is bounded and \(L_w(h)>0\). The same inequality follows in the actual critical free state. No finite-to-infinite comparison of fourth cumulants is used. QED.

The covariance statement follows directly from the pointwise GHS inequality \(\partial_{H_z}\operatorname{Cov}(\sigma_x,\sigma_y)=\kappa_3(\sigma_x,\sigma_y,\sigma_z)\le0\) for nonnegative fields. Its required domain is ferromagnetic pair interactions. A primary statement is J. L. Lebowitz, *GHS and other Inequalities*, CMP **35** (1974), (1.8), [author-hosted original](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_101.pdf), DOI [10.1007/BF01646608](https://doi.org/10.1007/BF01646608).

## 3. Lee–Yang lower response and optimized certificate

The positive-source Lee–Yang theorem and the boundedness \(|M_w|\le W\) give the paired product

\[
L_w(z)=\prod_j(1+q_jz^2),\quad q_j>0,\quad
\sum_jq_j=V/2,\quad\sum_jq_j^2=D/12.
\tag{10}
\]

The possible Gaussian factor vanishes for a bounded nonconstant variable. The positive weighted ray, factorization, and fixed-source free-volume passage are recorded with primary references in unit 3.3.5's [Lee–Yang certificate](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lee-yang-certificate.md). In particular, this passage does not replace the infinite-state marginal by an isolated free-box marginal. The bounded variable has a nonempty zero set, so \(D>0\).

For clarity, the response bound is derived again. With probability weights \(2q_j/V\), Jensen for the convex function \(q\mapsto(1+h^2q)^{-1}\) gives

\[
\boxed{\quad
m_w(h)=2h\sum_j\frac{q_j}{1+h^2q_j}
\ge\frac{Vh}{1+D h^2/(6V)}.\quad}
\tag{11}
\]

The countable Jensen step is valid because its weighted first moment is \(D/(6V)<\infty\). One may equally use finite Cauchy–Schwarz sums and pass to the limit. The coarser inequality

\[
m_w(h)\ge Vh-Dh^3/6
\tag{12}
\]

also follows either from the exact sum or from (11).

Define, for \(0\le r<1\),

\[
H(r)=\max_{s\ge0}\left\{\frac{s}{1+s^2}-rs\right\}.
\tag{13}
\]

This number is positive, nonincreasing, and has the explicit form

\[
y(r)=\frac{2(1-r)}{1+2r+\sqrt{1+8r}},\qquad
H(r)=\frac{2y(r)^{3/2}}{(1+y(r))^2}.
\tag{14}
\]

In particular \(y(0)=1\) and \(H(0)=1/2\). To verify (14), put \(y=s^2\); the unique positive maximizer solves \(r=(1-y)/(1+y)^2\), with \(0<y\le1\). The displayed rationalized solution avoids division by r at zero.

**Theorem 2.** Whenever \(r=B_R(w)/V<1\),

\[
\boxed{\quad
\frac D{V^2}\ge
6H(r)^2\frac V{W^2b_R^2}
\ge\frac89(1-r)^3\frac V{W^2b_R^2}.
\quad}
\tag{15}
\]

**Proof of the exact optimization of these two response bounds.** Combine (7) and (11), put \(k=D/(6V)>0\), and set \(s=\sqrt{k}\,h\). For every \(s\ge0\),

\[
Wb_R\ge\frac V{\sqrt{k}}
\left(\frac{s}{1+s^2}-rs\right).
\]

Take the supremum over s and square. The result is \(D\ge6V^3H(r)^2/(W^2b_R^2)\).

For the elementary second bound, combine (7) and (12):

\[
Wb_R\ge (V-B_R)h-Dh^3/6.
\]

At \(h=\sqrt{2(V-B_R)/D}\), the right side is \((2/3)(V-B_R)\sqrt{2(V-B_R)/D}\). Squaring gives \(D\ge8(V-B_R)^3/(9W^2b_R^2)\), which is (15). This optimization uses an identity for every h and does not assume a lower bound on D. QED.

For the convenient cutoff \(B_R\le V/2\), evaluation at \(s=1/\sqrt3\) gives \(H(r)\ge1/(4\sqrt3)\). Thus the useful rational-constant consequence is

\[
\boxed{\quad D/V^2\ge V/(8W^2b_R^2).\quad}
\tag{16}
\]

The microscopic saturation argument would use the upper response \(m_w(h)\le W\). Equation (7) retains a smaller intercept and a controlled slope. The improvement is useful precisely when that slope consumes less than the full zero-field variance.

## 4. An unconditional scale choice for the fixed smooth source

Let \(w_{N,x}=f(x/N)\) with fixed nonzero \(f\ge0\) in \(C_c^\infty\), and let N tend to infinity through all positive real values. The actual infinite critical covariance satisfies, with constants depending on f and the fixed model,

\[
c_VN^3\chi_N\le V_N\le C_VN^3\chi_N,\qquad
W_N\le C_WN^3,\qquad A_N\le\|f\|_\infty,
\]

\[
\chi_R\le C_{\rm IR}(R+1)^2,\qquad\chi_N\longrightarrow\infty.
\tag{17}
\]

The source comparison is obtained from a positive plateau of f, displacement counting, and the fixed-ratio susceptibility comparison; the complete derivation is in Section 5 of the read-only unit 3.3.1 magnetic saturation note. The same argument applies directly to real N, since the plateau contains order \(N^3\) lattice sites and all radial covariance sums use the integer floor of their radius. Fixed-ratio comparison absorbs these floors for large N. The upper susceptibility bound is the nearest-neighbor infrared bound. Only divergence, not an exponent, is needed here.

By (6) and (17),

\[
\frac{B_R(w_N)}{V_N}\le
\frac{\|f\|_\infty C_W C_{\rm IR}}{c_V}
\frac{(R+1)^2}{\chi_N}.
\tag{18}
\]

Choose a fixed \(\alpha_f>0\) sufficiently small and put \(R_N=\lfloor\alpha_f\sqrt{\chi_N}\rfloor\). For all sufficiently large N, \(R_N\ge1\) and \((R_N+1)^2\le4\alpha_f^2\chi_N\). Consequently (18) is at most \(1/2\). Substituting into (16) proves (2).

The same small choice may ensure \(R_N\le N\), by the upper bound on \(\chi_N\), although the local comparison does not require that restriction. Also \(R_N\to\infty\). For the specified nearest-neighbor critical model, spontaneous magnetization is zero, and the decreasing plus-box means satisfy

\[
b_R\downarrow\langle\sigma_0\rangle_{\beta_c}^{+}=0.
\tag{19}
\]

The primary input for (19) is Aizenman–Duminil-Copin–Sidoravicius, *Random Currents and Continuity of Ising Model's Spontaneous Magnetization*, CMP **334** (2015), 719–742; [author-hosted original](https://www.unige.ch/~duminil/publi/Ising3d.pdf), Section 1.4, Corollary 1.4 and its nearest-neighbor application, [arXiv:1311.1937](https://arxiv.org/abs/1311.1937). This is used only as qualitative critical continuity, without an invented decay rate for finite-box \(b_R\).

Equations (2) and (19) imply the unconditional consequence

\[
\boxed{\quad
\frac{D_N}{V_N^2}\,\frac{N^3}{\chi_N}
\longrightarrow\infty.
\quad}
\tag{20}
\]

Other repository methods may already imply this consequence; the boundary-response expression (2) is the retained mechanism. No comparison with a stronger native-capacity lower bound is asserted without evaluating its actual boundary-amplitude dependence.

A peer strict susceptibility estimate \(\chi_N/N^{4/3}\to\infty\), proved and independently adopted in the read-only [susceptibility refinement](../../../../../critical-3d-ising-conformal-limit/work/susceptibility-growth-refinement.md) and [adoption review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/review-susceptibility-growth-adoption.md), would additionally give \(R_N/N^{2/3}\to\infty\). That refinement is not needed for Theorem 2 or (2), and is not a claim of a new exponent here.

## 5. Separation of the fourth defect

Let

\[
U_4(x_1,x_2,x_3,x_4)
=E\sigma_{x_1}\sigma_{x_2}\sigma_{x_3}\sigma_{x_4}
-G_{12}G_{34}-G_{13}G_{24}-G_{14}G_{23}.
\]

Set \(\delta_w=D/(2V^2)\), and retain the original denominator in

\[
\delta_w^{\rm sep}(s)=\frac1{2V^2}
\sum_{\min_{i<j}\|x_i-x_j\|_\infty>s}
\left(\prod_{i=1}^4w_{x_i}\right)(-U_4(x_1,x_2,x_3,x_4)).
\tag{21}
\]

Write \(F_x=\sum_yG(y-x)w_y\), \(p_x=w_xF_x/V\). The exact free-state four-point bound for every pairing is

\[
0\le -U_4\le2\min\{G_{12}G_{34},G_{13}G_{24},G_{14}G_{23}\}.
\tag{22}
\]

For the bad event \(\|x_1-x_2\|_\infty\le s\), use the crossed pairing \(G_{13}G_{24}\) in (22), then sum the other two marks. Its contribution to \(\delta_w\) is at most \(\sum_{\|x-y\|_\infty\le s}p_xp_y\). There are six marked pairs, so

\[
\delta_w^{\rm sep}(s)\ge
\delta_w-6\sum_{\|x-y\|_\infty\le s}p_xp_y.
\tag{23}
\]

This is the existing separation budget from unit 3.3.1, rederived to expose the denominator. It includes repeated labels and does not condition on separation.

For the smooth source, the same covariance and plateau comparison as in (17) gives \(\max_xp_{N,x}\le C_f/N^3\). Thus (2) and (23) yield constants \(c_f,C_f>0\) such that

\[
\boxed{\quad
\delta_N^{\rm sep}(s)\ge
\frac{[c_f\chi_N/b_{R_N}^2-C_f(2s+1)^3]_+}{N^3}.
\quad}
\tag{24}
\]

The admissible separation budget is amplified from \(\chi_N\) to \(\chi_N/b_{R_N}^2\). It is legitimate to take any sequence with \((2s_N+1)^3\le c_f\chi_N/(2C_fb_{R_N}^2)\); then the right side is at least \(c_f\chi_N/(2N^3b_{R_N}^2)\). This statement alone does not say that \(s_N\) is a fixed positive fraction of N, and no continuum separated-point amplitude is inferred from it.

## 6. The missing boundary input and its physical meaning

For the unit-variance source \(X_N=M_N/\sqrt{V_N}\), write

\[
a_{N,R}=\frac{W_Nb_R}{\sqrt{V_N}},\qquad
\mathfrak m_N(t)=\frac{m_{w_N}(t/\sqrt{V_N})}{\sqrt{V_N}}.
\]

Equations (7) and (11) become

\[
\frac{t}{1+(D_N/V_N^2)t^2/6}
\le\mathfrak m_N(t)\le a_{N,R}+r_R(w_N)t.
\tag{25}
\]

If for some sequence of radii \(R=R(N)\), independent evidence gives

\[
r_R(w_N)\le\theta<1,\qquad a_{N,R}\le a_*<\infty,
\tag{26}
\]

then (15) supplies a positive uniform fourth-defect amplitude. Equivalently, taking the fixed normalized field \(t_*=2a_* /(1-\theta)\) when \(a_*>0\), the upper bound in (25) gives a fixed fractional loss from Gaussian linear response. The case \(a_*=0\) is incompatible with positive variance and \(\theta<1\), by the same lower response at small positive t.

Condition (26) is a one-point boundary-to-bulk comparison, rather than a restatement that the fourth cumulant is positive. Conversely, (15) proves that any Gaussianizing sequence \(D_N/V_N^2\to0\) must have

\[
a_{N,R(N)}^2\ge
\frac{6H(\theta)^2}{D_N/V_N^2}\longrightarrow\infty
\tag{27}
\]

for every radius choice with \(r_R\le\theta<1\). A Gaussian limit would therefore require the plus boundary's induced magnetization to overwhelm the root mean-square critical fluctuation at these mesoscopic radii.

For the proved choice \(R_N\asymp\sqrt{\chi_N}\), the still-unproved sufficient input is

\[
b_{R_N}^2\le C_f\chi_N/N^3.
\tag{28}
\]

Qualitative \(b_R\to0\) does not imply (28). Even a separate pure power for \(b_R\) would require its exponent and radius to be matched to the actual susceptibility. This is the remaining scale control in the real-response route.

The subsequent [magnetic-scale note](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/magnetic-scale.md) sharpens this choice of next target. Under hypothetical matching powers with \(\Delta>1/2\), condition (28) at \(R_N\asymp\sqrt{\chi_N}\) is stronger than those powers would allow. The useful unconditional amplification above remains valid. For a scale-matched amplitude test, the later note instead proves \(r_{\lfloor\lambda N\rfloor}\le1/2\) at a fixed \(\lambda>0\) on a set of real scales of positive lower logarithmic density; its open boundary estimate is made at that fixed physical fraction.

## 7. Verification and source scope

The full finite-source proof fixes the source and local radius, proves the inequalities in finite free outer boxes, and only then exhausts the outer volume. Source scale N is sent to infinity afterward. The plus boundary appears solely in an upper comparator; no target boundary condition is changed. The actual positive-field observable is the local source tilt, not a global magnetic field introduced before the thermodynamic limit.

The elementary maximization, constants, GHS monotonicity direction, translation of the finite cube, and normalization in the separation budget have been checked in the derivation above. The coefficient \(6H(r)^2\) is the exact optimization of the two retained response bounds; it is not claimed optimal among all true Ising inequalities. This draft has not itself been certified by a proof assistant or an external referee. A separate adoption review should specify its actual checked scope.

The external magnetic-response investigation also inspected the author-hosted Aizenman–Fernández 1986 [original paper](https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf), Section 1.1. Its bubble-dependent upper magnetization bound requires a divergence regime that the paper explicitly does not obtain for the nearest-neighbor model in dimension three. It is not imported as an independent 3D positive amplitude. The Newman 1979 and Shlosman source audit is handled separately and supplies no hidden hypothesis to this note.

The next decisive question is whether a genuine critical boundary estimate can bound \(a_{N,R}\) at a radius retaining \(r_R<1\). Until such an input or another positive nonlinearity mechanism is proved, the original non-Gaussian continuum claim remains open, together with the rest of the full target.
