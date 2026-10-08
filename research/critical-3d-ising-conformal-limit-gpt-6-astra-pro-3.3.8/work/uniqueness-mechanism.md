# Signed source Hessian and the unresolved law flow

Research unit: Ising 3.3.8. Written 2026-10-08 UTC. Read snapshot: remote main \(\mathtt{27f594bc58edea146ca5e5fe31786d3809807ef5}\). Status: a finite-source sixth-cumulant theorem in the original Ising family, an exact two-site imaginary-field matrix formula, a native obstruction to fully polarized sixth positivity, and an unproved partially diagonal extension candidate. This is not a proof of full-sequence field convergence, fixed pure-power normalization, or conformal covariance. No novelty claim relative to the historical correlation-inequality literature is made.

## 1. Why investigate this object

The prescribed field is \(c\,a^{3-\Delta_\sigma}\sum_x\sigma_xf(ax)\), in the infinite-volume free-box critical nearest-neighbor state on \(\mathbb Z^3\), with one fixed exponent and constant, every real mesh, every mixed Schwartz moment, non-Gaussianity, the OS axioms, and full Möbius covariance. All three input files and the repository AGENTS.md were read completely.

The inspected Lee–Yang reduction already identifies every positive scalar source shape with all of its ordered normalized root masses. A non-Gaussian anchor and separately standardized shape convergence already recover relative variances; neither assertion is a new result of this note. The missing task is an estimate on the actual centered dilation response.

A candidate way to obtain additional information is to study signed source directions through higher connected functions. Let \(H\) be a nonnegative linear combination of spins and let \(Z\) be an arbitrary signed linear combination. The fourth-order matrix inequality
\[
-\kappa_4(Z,Z,H,H)\ge0
\tag{1}
\]
is available. It makes the raw fourth cumulant functional convex on the positive cone, but it does not give a sign after variance normalization. This note proves the next signed inequality
\[
\kappa_6(Z,Z,H,H,H,H)\ge0
\tag{2}
\]
when \(H\) has at most three source sites, with \(Z\) allowed to involve the entire graph or an arbitrary summable source in the infinite state. The proof uses exact repeated-spin algebra and the established fourth-order matrix theorem. It does not differentiate a positive-cone inequality to infer a coefficientwise inequality.

The extension of (2) to a macroscopic positive \(H\) remains a candidate, supported only by the finite diagnostics in Section 7. Even that extension, if proved, would need a quantitative centered estimate to close the normalized law flow.

## 2. The established matrix input

For a finite zero-field Ising ferromagnet, write
\[
G_{ab}=\mathbb E\sigma_a\sigma_b,\qquad
D^{ab}(Z,W)=-\kappa_4(Z,W,\sigma_a,\sigma_b).
\tag{3}
\]
The matrix \(D^{ab}\), as a bilinear form in arbitrary signed spin sources, is positive semidefinite:
\[
D^{ab}(Z,Z)\ge0.
\tag{4}
\]
For clarity, the short deduction is reproduced. Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3, equation (1.4), states
\[
\operatorname{Cov}_{h}(\sigma_a,\sigma_b)\le G_{ab}
\]
for arbitrary real site fields \(h\). Put \(h=t r\), where \(Z=\sum_xr_x\sigma_x\). The real analytic left side has a maximum at \(t=0\); its second derivative there is \(\kappa_4(Z,Z,\sigma_a,\sigma_b)\). This proves (4). The same proof permits repeated marks. This is exactly the deduction already retained in the inspected peer matrix note.

Two identities needed below follow from spin-flip symmetry and \(\sigma_x^2=1\):
\[
D^{ab}(Z,Z)=G_{ab}\mathbb EZ^2
+2\,\mathbb E[Z\sigma_a]\mathbb E[Z\sigma_b]
-\mathbb E[Z^2\sigma_a\sigma_b],
\tag{5}
\]
\[
D^{ab}(\sigma_c,\sigma_c)=2G_{ac}G_{bc}.
\tag{6}
\]
In particular the latter is nonnegative. Positive semidefiniteness implies the usual Cauchy–Schwarz and square-completion inequalities for \(D^{ab}\), including degenerate forms.

All statements pass to the prescribed infinite free state for fixed finite sources by free-box convergence of moments. Signed \(\ell^1\) sources \(Z\) then follow by deterministic uniform source truncation, since \(|\sigma_x|=1\). These passages use no large-scale or uniform boundary theorem.

## 3. Exact two-site sixth identity

Take two distinct sites \(a,b\), nonnegative numbers \(x,y\), and
\[
H=x\sigma_a+y\sigma_b,\qquad
g=G_{ab},\qquad s=\mathbb E[Z\sigma_a],\quad t=\mathbb E[Z\sigma_b].
\]
Then
\[
\begin{aligned}
\kappa_6(Z,Z,H,H,H,H)
={}&8xy(x^2+y^2+3gxy)D^{ab}(Z,Z)\\
&+16(x^4s^2+y^4t^2)\\
&+24gxy\big[(xs+yt)^2+x^2s^2+y^2t^2\big].
\end{aligned}
\tag{7}
\]
Every term on the right is nonnegative. The source \(Z\) need not be supported on \(a,b\), need not have nonnegative coefficients, and may overlap either source site.

Here is a derivation that retains all constants. With
\[
V=\mathbb EH^2,\quad c=\mathbb E[ZH],\quad A=\mathbb EZ^2,
\]
the cumulant partition formula and spin-flip symmetry give
\[
\begin{aligned}
\kappa_6(Z,Z,H^4)
={}&\mathbb E[Z^2H^4]-6V\mathbb E[Z^2H^2]
-8c\mathbb E[ZH^3]\\
&-A\mathbb EH^4+6AV^2+24c^2V.
\end{aligned}
\tag{8}
\]
The notation \(H^4\) inside the cumulant means four copies of \(H\). The coefficients \(6,8,1\) enumerate the \(4+2\) partitions of the six formal arguments; \(6,24\) enumerate twice the \(2+2+2\) partitions. Formula (8) therefore also holds with repeated physical spin labels.

Put \(P=\sigma_a\sigma_b\). Then
\[
H^2=x^2+y^2+2xyP,
\]
\[
H^3=x(x^2+3y^2)\sigma_a+y(y^2+3x^2)\sigma_b,
\]
\[
H^4=x^4+6x^2y^2+y^4+4xy(x^2+y^2)P.
\tag{9}
\]
Insert (9) into (8), then replace \(\mathbb E[Z^2P]\) using (5). All terms proportional to \(A\) cancel. The coefficient of \(D^{ab}(Z,Z)\) is \(8xy(x^2+y^2+3gxy)\); the remaining quadratic form is
\[
16(x^4s^2+y^4t^2)+48gxy(x^2s^2+y^2t^2+xy st),
\]
which is the last two lines of (7).

If one coefficient is zero, (7) reduces to the exact one-site identity \(16x^4s^2\), or its counterpart. Coincident source sites can be combined into one coefficient. No extension of the Ising model is required.

## 4. Three-site sixth positivity, including a lower bound

Let \(a_1,a_2,a_3\) be distinct sites, \(x_i\ge0\), and
\[
H=\sum_{i=1}^3x_i\sigma_{a_i},\qquad
g_{ij}=G_{a_i a_j},\qquad s_i=\mathbb E[Z\sigma_{a_i}],
\]
\[
T=\sum_{i<j}g_{ij}x_ix_j,\qquad c=\mathbb E[ZH]=\sum_i x_i s_i.
\tag{10}
\]
Then the following lower bound holds:
\[
\boxed{
\begin{aligned}
\kappa_6(Z,Z,H,H,H,H)\ge{}&
16\sum_i x_i^4s_i^2\\
&+12\sum_{i<j}g_{ij}x_ix_j
\big[x_i^2s_i^2+x_j^2s_j^2+2(x_is_i+x_js_j)^2\big]\ge0.
\end{aligned}}
\tag{11}
\]
This is uniform in the number of spins in \(Z\), in the source-site separation, in the finite graph, and in finite nonnegative pair couplings. All moments are in the unchanged zero-field state.

### Exact reduction

Set
\[
d=-\kappa_4(Z,\sigma_{a_1},\sigma_{a_2},\sigma_{a_3}).
\]
For any permutation \(\{i,j,k\}=\{1,2,3\}\), cumulant symmetry gives
\[
d=D^{a_i a_j}(Z,\sigma_{a_k}),
\]
\[
\mathbb E[Z\sigma_{a_1}\sigma_{a_2}\sigma_{a_3}]
=g_{12}s_3+g_{13}s_2+g_{23}s_1-d.
\tag{12}
\]
The value of \(d\) may have either sign.

Apply (8), expand the powers of \(H\) using \(\sigma_{a_i}^2=1\), and use (5) and (12). The exact result is
\[
\begin{aligned}
\kappa_6(Z,Z,H^4)
={}&\sum_{i<j}C_{ij}D^{a_i a_j}(Z,Z)
+48x_1x_2x_3 c\,d\\
&+16\sum_i x_i^4s_i^2\\
&+48\sum_{i<j}g_{ij}x_ix_j
(x_i^2s_i^2+x_j^2s_j^2+x_ix_js_is_j),
\end{aligned}
\tag{13}
\]
where
\[
C_{ij}=8x_ix_j A_{ij},\qquad A_{ij}=x_i^2+x_j^2+3T.
\tag{14}
\]
A convenient independent way to check the expansion is to note that \(H^2\) and \(H^4\) contain only the identity and the three pair monomials, while \(H^3\) contains the three singleton monomials and \(6x_1x_2x_3\sigma_{a_1}\sigma_{a_2}\sigma_{a_3}\). The coefficients of \(\mathbb EZ^2\) cancel exactly. The explicit algebra checker preserves this derivation without floating-point assumptions.

### Absorbing the signed term

For each pair \(i<j\), let \(k\) be the remaining index. The common signed term in (13) splits as
\[
48x_1x_2x_3c\,d
=\sum_{i<j}48x_ix_jx_k^2s_k
D^{a_i a_j}(Z,\sigma_{a_k}).
\tag{15}
\]
When \(C_{ij}>0\), complete the square in the positive semidefinite form \(D^{a_i a_j}\), using (6):
\[
\begin{aligned}
&C_{ij}D^{a_i a_j}(Z,Z)
+48x_ix_jx_k^2s_kD^{a_i a_j}(Z,\sigma_{a_k})\\
&\qquad\ge
-\frac{144x_ix_jx_k^4g_{ik}g_{jk}}{A_{ij}}s_k^2.
\end{aligned}
\tag{16}
\]
If \(x_i x_j=0\), both terms on the left vanish and can be omitted.

Put \(u=g_{ik}x_i+g_{jk}x_j\). Since \(A_{ij}\ge3x_k u\) and \(4x_ix_jg_{ik}g_{jk}\le u^2\),
\[
\frac{144x_ix_jx_k^4g_{ik}g_{jk}}{A_{ij}}
\le12x_k^3(g_{ik}x_i+g_{jk}x_j).
\tag{17}
\]
When \(x_k u=0\), the numerator is zero and the same inequality is interpreted directly; no division by zero is used.

For an entirely polynomial certificate of the loss bound, the difference of the two cross-multiplied sides is
\[
\begin{aligned}
&12x_k^3u A_{ij}-144x_ix_jx_k^4g_{ik}g_{jk}\\
&\quad=12x_k^3\big[u(x_i^2+x_j^2+3g_{ij}x_ix_j)
+3x_k(g_{ik}x_i-g_{jk}x_j)^2\big]\ge0.
\end{aligned}
\]

Summing (16)–(17) loses at most twelve of the forty-eight units in each diagonal \(g_{ij}x_ix_j\) term in the last line of (13). Its remaining quadratic form is
\[
36(u_i^2+u_j^2)+48u_i u_j
=12\big[u_i^2+u_j^2+2(u_i+u_j)^2\big],
\quad u_i=x_i s_i.
\]
This proves (11).

The proof never assumes a sign for \(d\), never uses a higher-cumulant coupling monotonicity theorem, and never replaces a scalar positive-cone inequality by a coefficientwise statement. The two-site and one-site cases follow directly or by setting source coefficients to zero.

## 5. Exact imaginary-field matrix comparison for two sites

The same fourth-order matrix gives a stronger analytic calibration for a two-site imaginary source.

For \(0\le\theta_a,\theta_b<\pi/2\), put
\[
F=\mathbb E e^{i(\theta_a\sigma_a+\theta_b\sigma_b)}
=\cos\theta_a\cos\theta_b-g\sin\theta_a\sin\theta_b,
\]
and assume \(F>0\). Write \(u=\tan\theta_a\), \(v=\tan\theta_b\), so \(guv<1\). Define the algebraic tilted covariance by
\[
\operatorname{Cov}_{i\theta}(Z,Z)=
\frac{\mathbb E[Z^2e^{i(\theta_a\sigma_a+\theta_b\sigma_b)}]}{F}
-\left(
\frac{\mathbb E[Ze^{i(\theta_a\sigma_a+\theta_b\sigma_b)}]}{F}
\right)^2.
\]
It is not a variance under a positive probability law. Spin-flip symmetry makes the displayed quantity real. Direct expansion gives
\[
\boxed{
\operatorname{Cov}_{i\theta}(Z,Z)-\mathbb EZ^2
=\frac{uv}{1-guv}D^{ab}(Z,Z)
+\frac{u^2s^2+v^2t^2+2gu^2v^2st}{(1-guv)^2}\ge0.
}
\tag{18}
\]
The final quadratic form has matrix
\[
\begin{pmatrix}u^2&gu^2v^2\\ gu^2v^2&v^2\end{pmatrix}.
\]
Its determinant is \(u^2v^2[1-(guv)^2]\ge0\), and its diagonal entries are nonnegative. Together with (4), this proves (18), including zero phase coordinates.

Equivalently, the negative Hessian of the full logarithmic characteristic function, at such a two-site phase field, dominates the zero-field covariance matrix in Loewner order. The direction \(Z\) may include all graph sites. For a positive two-site ray and a phase strictly before its first positive zero, the phase assumptions hold directly: at \(t_* = \pi/(2\max\{x,y\})\), the explicit function \(F(tx,ty)\) is nonpositive, so its first positive zero is at most \(t_*\). Pointwise matrix positivity in an imaginary-field interval would not by itself give signs for all Taylor coefficients at the origin.

This comparison is not asserted on the whole connected real component of the zero-free set. There is a strict two-spin counterexample to that extension. For \(0<g<1\),
\[
F(t,-t)=\frac{1+g}{2}+\frac{1-g}{2}\cos(2t)>0
\quad(t\in\mathbb R).
\]
Thus the complete signed line lies in the origin's real zero-free component. At \(t=\pi/2\),
\[
\frac{d^2}{dt^2}\log F(t,-t)=\frac{2(1-g)}{g}>0.
\tag{19}
\]
The negative logarithmic Hessian therefore has a negative direction there. The conjectural positive-source region must remain explicitly restricted.

## 6. The macroscopic candidate and the exact missing step

For an arbitrary finite nonnegative source \(w\), define
\[
H_w=\sum_xw_x\sigma_x,\qquad
\mathcal C_{2n}(w)=(-1)^{n-1}\kappa_{2n}(H_w,\ldots,H_w).
\]
The candidate is
\[
(-1)^{n-1}\kappa_{2n}(Z,Z,H_w,\ldots,H_w)\ge0
\quad\text{for every signed }Z,\quad n\ge3.
\tag{20?}
\]
Its sixth-order case says precisely that the homogeneous polynomial \(\mathcal C_6(w)=\kappa_6(H_w)\) is convex on the positive cone:
\[
D^2\mathcal C_6(w)[r,r]
=30\kappa_6(H_r,H_r,H_w,H_w,H_w,H_w).
\]
Section 4 proves this local Hessian assertion at base sources supported on at most three sites, including directions outside that support; it does not establish convexity on the complete macroscopic source cone.

There is a specific algebraic obstruction to declaring the argument complete. At three source sites, every even monomial in \(H^4\) reduces to the identity or a pair. With four or more source sites, the additional term
\[
24\sum_{i<j<k<\ell}w_iw_jw_kw_\ell\,
\mathbb E[Z^2\sigma_i\sigma_j\sigma_k\sigma_\ell]
\]
survives. The fourth-order matrix theorem does not identify the needed sign of the resulting centered matrix. The missing contribution involves four distinct base-source sites and two arbitrary signed direction labels. The three-site argument must not be polarized to assign it a sign.

### A native counterexample to coefficientwise positivity

There is a stronger reason to keep the partially diagonal formulation of (20?). Even the fully polarized sixth kernel with four nonnegative singleton base sources need not be positive semidefinite in its two signed direction labels. For any two sites \(a,b\), write \(g=G_{ab}\), \(A=\sigma_a\), and \(B=\sigma_b\). Spin-flip symmetry fixes their pair moment generating function exactly:
\[
\mathbb E e^{zA+wB}=\cosh z\cosh w+g\sinh z\sinh w.
\]
The logarithm is \(\log\cosh z+\log\cosh w+\log(1+g\tanh z\tanh w)\). Taking its indicated Taylor coefficients yields
\[
\kappa_6(A,A,A,A,B,B)=16g^2,\qquad
\kappa_6(A,A,A,B,B,B)=4g+12g^3.
\]
Consequently multilinearity gives the exact identity
\[
\boxed{\kappa_6(A-B,A-B,A,A,B,B)
=8g(1-g)(3g-1).}
\tag{20a}
\]
It is strictly negative for \(0<g<1/3\). This does not require an artificial measure or a change of temperature: in the prescribed critical state take \(a=0\), \(b=Le_1\). GKS monotonicity compared with a finite positive-coupling nearest-neighbor path gives \(g\ge(\tanh\beta_c)^L>0\). The critical infrared bound combined with the Messager–Miracle-Solé inequalities gives \(g\le C/L\), hence \(g<1/3\) for every sufficiently large \(L\). The bound used here is the dimension-three case of (1.11) in [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1); no high-dimensional susceptibility conclusion from that paper is used.

Thus a proof of macroscopic partially diagonal positivity, if it exists, must retain cancellations between the base-source monomials. Already for two source sites the coefficient of \(x^2y^2\) in the nonnegative polynomial (7) can be negative in a signed direction. Formula (20a) neither refutes (2) nor refutes the full partially diagonal candidate (20?). It rules out the stronger tensor positivity that would otherwise have permitted a termwise extension from small source supports.

### Conditional consequences and the remaining scale derivative

If all of (20?) held, the raw functionals \(\mathcal C_{2n}^{1/(2n)}\) would be convex on the positive cone by the same homogeneous-sublevel-set argument used for the established fourth cumulant. Spatial convolution by a probability kernel would then contract each raw cumulant root. Taking the large-order root in the canonical Lee–Yang product would also give a convex first inverse-zero functional, provided all limit steps were justified. These are conditional consequences, not theorems of this note.

Even full raw convexity would leave variance normalization. For \(t=\log N\), \(H_t=\sum_x f(e^{-t}x)\sigma_x\), \(V_t=\mathbb EH_t^2\), \(k_t=\tfrac12\partial_t\log V_t\), and \(Y_t=H_t/\sqrt{V_t}\),
\[
\partial_t\kappa_{2n}(Y_t)
=2n\,\kappa_{2n}(\dot Y_t,Y_t,\ldots,Y_t),\qquad
\dot Y_t=V_t^{-1/2}(\dot H_t-k_tH_t).
\tag{21}
\]
A sign for the quadratic form with two copies of \(\dot Y_t\) does not fix the sign of this one-direction derivative and does not prove a summable scale error.

The concrete next missing estimate is therefore twofold: first establish or refute the macroscopic signed-Hessian assertion, starting with its four-distinct-base contribution; then seek a quantitative inequality that controls the centered source derivative in (21), or the signed Lee–Yang cluster resolvent, with summable error on logarithmic scales. There is no estimate of that strength here. Fixed pure-power amplitude additionally needs a finite signed normalization integral and is unaffected by the present local theorem.

## 7. Diagnostic and failure record

The algebraic proof is independent of numerical searches. The reproducible checker in `check/uniqueness_hessian.py` includes:

* exact rational finite-graph enumeration for the sixth identity and the three-site lower bound, using rational high-temperature edge parameters and all spin configurations;
* exact formal polynomial identities for the two- and three-site expansions and a coefficient check of (17);
* a reproducible floating-point diagnostic of the unproved positive-source signed Hessian for cumulant orders six, eight, ten, and twelve on small finite ferromagnets;
* an exact independent cumulant-partition check of (20a), enumerating all 203 set partitions of six formal argument labels at three rational correlations;
* a positive-ray imaginary-field Hessian diagnostic, using a phase below the first sign crossing detected on a 1001-point grid. This is a heuristic root bracket and does not certify that every sampled phase precedes the first zero.

No negative candidate eigenvalue was found in the diagnostic run recorded in its JSON output. This is neither proof nor a uniform error certificate. The exact rational checks verify finitely many algebraic calibrations; the universal results are proved in Sections 3–5. The record retains seeds, sample counts, phase-bracketing rules, numerical thresholds, and the runtime environment. The analytic counterexample (20a) is logically separate from the positive-source diagnostic.

Two possible shortcuts were rejected. First, source-weight monotonicity of every raw Lee–Yang zero still leaves the centered velocities without a sign. Second, small characteristic-function errors do not control individual root velocities near a merging root. The inspected native two-endpoint example has a positive limiting Binder defect and a vanishing first-root slope, while the first two centered root velocities cancel in signed cluster sums. It directs a future estimate toward cluster responses or whole generating functions rather than requiring a uniform slope for every low ordered zero.

## 8. Source record

All peer files are read-only and retain the frozen main snapshot stated at the start.

| Source | Exact scope used |
|---|---|
| Own `ENTRY.md`, `input/problem.md`, `input/README.md`, repository `AGENTS.md` | Read completely; exact model, quantifiers, workspace, and publication rules. |
| Unit 3.3.2, `work/fourth-cumulant-matrix-and-field-comparison.md`, blob `0737ca3d32e3fbb2078b86e61830b2560bdb92c7` | Read complete text; only the fourth PSD theorem, repeated-mark identity, and valid signed square completion are mathematical inputs. |
| Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, equation (1.4) | Primary statement and hypotheses directly read; arbitrary real external fields are essential. The established paper's theorem is cited rather than claimed newly reproved. |
| Romain Panis, [arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), equation (1.11) | Primary infrared/Messager–Miracle-Solé estimate directly read; used only as \(G_{\beta_c}(0,Le_1)\le C/L\) in \(d=3\) for the native counterexample (20a). |
| Unit 3.3.2, `work/lee-yang-coordinates.md`, blob `e64f4b3b11d5f903731956b11d696d02ab1435d2` | Read completely; scalar coordinate reduction and the distinction between law shape, relative variance, and pure-power amplitude. |
| Unit 3.3.2, `work/fourth-moment-variance-reconstruction.md`, blob `f3d4960550d39e14c59c6864d57cd9a33fd62dad` | Read completely; already established non-Gaussian-anchor reconstruction, not counted as new. |
| Unit 3.3.2, `work/iic-lee-yang-response-bridge.md`, blob `bf4ec058b4987debd377401c779b8b10ca52753f` | Sections 4–8 inspected; native root-merger obstruction, cluster contour response, and remaining scale quantifiers. No IIC theorem is an input to Sections 3–5. |
| Unit 3.3.2, `work/sequence-scale-germ.md`, blob `dd9c09ba93a021e22f8db686d06c747068ec2876` | Sections 1–4 inspected; same-state cross-scale decorrelation and exact-record caveat. No uniqueness inference imported. |
| Unit 3.3.2, `work/native-gaussian-convolution-obstruction.md`, blob `4eae57179211bd18988db6198775a22d4c5444af` | Read completely; normalized convolution monotonicity fails across varying native source shapes. No claim about one fixed macroscopic profile. |
| Unit 3.3.3, `work/positive-root-herglotz-budget.md`, blob `3f63051f187edc33428151f090661dfeb5df479b` | Read completely; positive rooted scalar Herglotz representation is not a signed tensor inequality. Not a premise of the sixth theorem. |
| Plain unit, `work/cumulant-monotonicity-audit.md`, blob `91cb708419e5b4b7b8a2ce66a79022783cfa0ce6` | Read completely; disputed CJN auxiliary proof is not used. A false auxiliary lemma is not a disproof of coupling monotonicity itself. |

Additional peer texts were inspected for orientation: the first-zero covariance cone, source-weight zero comparison, Gaussian signed-energy note, Gaussian law-flow entropy/score note, and the root-source Palm obstruction. Their scale-closure gaps were retained. No literature search result or finite numerical example was used as a substitute for the proof of a universal assertion.
