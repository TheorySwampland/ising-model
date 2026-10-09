# Euclidean zero-free tubes: finite analytic audit

Author-side exploratory note, development 34, 2026-10-09 UTC. Authors/contributors: root proposed the centered-characteristic-function Euclidean tube, its replica numerator extension, directional Cauchy bounds and the operator-versus-Hilbert–Schmidt warning; scale_review24 checked the physical coordinates, repeated directions, source norms, effective-coordinate Schur consequence and the explicit limitation examples. Root also clarified the real-output/tube distinction and the scope of the two-spin example. This is a finite analytic note, not an independent review or an adoption amendment to any frozen manuscript. Original three-dimensional scaling-limit problem: **OPEN**.

## 1. Coordinates and the real covariance bound

Use the finite ferromagnetic pair-Ising law of own CS1, finite couplings and arbitrary finite real physical fields. Let \(I\) be a finite observation set, \(q_i\ge0\), and
\[
 s_i=\sqrt{q_i}\sigma_i,\quad D=D_{\sqrt q},\quad
 A=\operatorname{Cov}_0(s)=D G_I D,\quad \rho=\|A\|_{\mathrm{op}}.
 \tag{ET1}
\]
Zero-rate coordinates may be kept as literal zero random variables or removed. All Euclidean norms of complex vectors use absolute squares. Write the physical complex field as
\[
 z=h+D\theta,\qquad h\in\mathbb R^{\mathcal V},\quad\theta\in\mathbb C^I,
 \tag{ET2}
\]
with the perturbation extended by zero off \(I\). Thus the imaginary physical field is \(D\,\operatorname{Im}\theta\), not \(\operatorname{Im}\theta\) itself. Covariances at complex fields are analytic bilinear cumulants, without conjugating a spin observable or a vector coefficient.

For every real physical field \(r\), DSS Corollary 1.3 and nonnegativity of real spin covariances give
\[
 0\le C_r(i,j):=\operatorname{Cov}_r(s_i,s_j)\le A_{ij}.
\]
The lower inequality can also be obtained directly from the positive replica formula CS14–15 at real fields. For real \(b\),
\[
 b^T C_r b\le |b|^T A|b|\le\rho\|b\|_2^2.
 \tag{ET3}
\]
Since \(C_r\) is a real covariance matrix, \(0\preceq C_r\preceq\rho I\). No order \(C_r\preceq A\) is asserted or used.

## 2. The entire tube and complex covariance bounds

Set \(b=\operatorname{Im}\theta\), \(r=h+D\operatorname{Re}\theta\), and \(S=b\cdot s\) under \(\mu_r\). Multiplication by the unit phase \(e^{-iE_rS}\) and the elementary inequality \(\cos x\ge1-x^2/2\) imply
\[
 \frac{|Z(h+D\theta)|}{Z(r)}
 =|E_r e^{i(S-E_rS)}|
 \ge\operatorname{Re}E_r e^{i(S-E_rS)}
 \ge1-\tfrac12\rho\|b\|_2^2.
 \tag{ET4}
\]
For \(\rho>0\), the open tube \(\rho\|\operatorname{Im}\theta\|_2^2<2\) is zero free. The closed inner tube
\[
 \mathscr T_\rho=\{\theta:\sqrt\rho\|\operatorname{Im}\theta\|_2\le1\}
 \tag{ET5}
\]
has denominator lower bound \(1/2\). Its real parts are completely unrestricted. Every compact subset of the closed inner tube has a neighborhood free of zeros, so closed Cauchy contours within it are legitimate.

The exact numerator identity CS12–15, for arbitrary imaginary fields, gives
\[
 |N_{xi}(r+iDb)|\le N_{xi}(r)
 =Z(r)^2\operatorname{Cov}_r(\sigma_x,\sigma_i).
 \tag{ET6}
\]
This precedes division: the \(D\)-disagreement coefficients \(K_D(x,i)\) are nonnegative, while each remaining complex partition sum has modulus bounded by its real-field sum. The identity and sign do not require a strip bound or distinct \(x,i\).

Combining ET4–6 with DSS yields, on \(\mathscr T_\rho\),
\[
 |\operatorname{Cov}_{h+D\theta}(s_i,s_j)|\le4A_{ij},\qquad
 |v^T\operatorname{Cov}_{h+D\theta}(s)u|
 \le4|v|^T A|u|\le4\rho\|v\|_2\|u\|_2
 \tag{ET7}
\]
for complex \(u,v\). This is the usual matrix operator norm bound too: the complex bilinear supremum equals the Hermitian operator-norm supremum after replacing a test vector by its conjugate. The covariance itself remains analytic and bilinear.

For a nonnegative source \(w\), a deterministic \(0\le a\le w\), and the original zero-field quantities
\[
 X_a=\sum_xa_x\sigma_x,\quad F_i=\sum_x w_xG_{xi},\quad
 f_i=\sqrt{q_i}F_i,\quad V_w=E_0X_w^2,
\]
ET6 also gives
\[
 g_a(\theta)_i:=\operatorname{Cov}_{h+D\theta}(X_a,s_i),\qquad
 |g_a(\theta)_i|\le4f_i,\qquad \|g_a(\theta)\|_2\le4\|f\|_2.
 \tag{ET8}
\]
All source bounds retain the original \(w,F,f,V_w\); there is no replacement by a source-dependent posterior variance.

## 3. Higher directional cumulants, including repeated directions

Let the base \(\theta_0\) be real and \(d_1,\ldots,d_r\in\mathbb C^I\), \(r\ge1\). If a direction vanishes, the corresponding derivative vanishes. Otherwise assign independent complex auxiliary variables \(\zeta_\ell\) with radii
\[
 R_\ell=\frac{1}{r\sqrt\rho\|d_\ell\|_2}.
\]
On their product of closed discs,
\[
 \sqrt\rho\left\|\operatorname{Im}\sum_{\ell=1}^r
                           \zeta_\ell d_\ell\right\|_2
 \le\sqrt\rho\sum_\ell|\zeta_\ell|\|d_\ell\|_2\le1.
\]
Iterated Cauchy integration differentiates once in each auxiliary variable. For all complex observer directions \(u,v\),
\[
 \left|\kappa_{r+2,h+D\theta_0}
       (v\cdot s,u\cdot s,d_1\cdot s,\ldots,d_r\cdot s)\right|
 \le4r^r\rho^{1+r/2}\|v\|_2\|u\|_2\prod_\ell\|d_\ell\|_2,
 \tag{ET9}
\]
\[
 \left|\kappa_{r+2,h+D\theta_0}
       (X_a,u\cdot s,d_1\cdot s,\ldots,d_r\cdot s)\right|
 \le4r^r\rho^{r/2}\|f\|_2\|u\|_2\prod_\ell\|d_\ell\|_2.
 \tag{ET10}
\]
Equivalently the \(r\)-th Fréchet derivative of \(g_a\), valued in \(\ell^2(I)\), has multilinear operator norm at most \(4r^r\rho^{r/2}\|f\|_2\). One may prove the vector statement by duality against every complex unit \(u\), avoiding any coordinatewise summation.

Directions may coincide, be linearly dependent, or use repeated physical labels. The auxiliaries remain distinct, so their multi-index factorial is one. For a single direction repeated \(r\) times, the one-variable Cauchy formula also gives the sharper bound with \(r!\) in place of \(r^r\). There is no claim about a Hilbert–Schmidt norm in ET9–10.

In particular, for the injective norm (supremum over three or four unit observer directions),
\[
 \|\kappa_{4,h}(X_a,s,s,s)\|_{\mathrm{inj}}
 \le16\rho\|f\|_2,\qquad
 \|\kappa_{5,h}(X_a,s,s,s,s)\|_{\mathrm{inj}}
 \le108\rho^{3/2}\|f\|_2.
 \tag{ET11}
\]
Here \(h\) may be any real physical field, including fields off \(I\).

If \(\rho=0\), then \(A_{ii}=q_i=0\) for every \(i\). Thus \(s=0\), \(D=0\), all observer cumulants and \(f\) vanish, and \(Z(h+D\theta)=Z(h)>0\) for all \(\theta\). Treat this case directly; never divide by \(\sqrt\rho\).

## 4. What adaptation does pay

This is reused source/Schur algebra, not a new linear-algebra result. Own UC8–9 already give the source norm and \(Af\le f\); PM17 and complete-moving-source CM4/CM10 use the same subeigenvector and resolvent argument. Own SL Section 3 and FD23 already apply the weighted Schur test to the original Gaussian rates, while RC5/RC10 record and use \(q_iF_i\le w_i\). The restricted positive-vector calculation below makes its effective-coordinate scope explicit for this tube application; it does not amend any frozen response theorem.

Assume \(q_iF_i\le w_i\). Immediately,
\[
 \|f\|_2^2=\sum_{i\in I}q_iF_i^2
 \le\sum_{i\in I}w_iF_i\le V_w.
 \tag{ET12}
\]
More generally, without adaptation, covariance Cauchy–Schwarz gives \(|u^Tf|^2\le V_w u^TAu\) for every real \(u\), hence \(\|f\|_2^2\le\rho V_w\), as already stated in UC8. These bounds concern the original source variance.
On the effective set \(I_*=\{i:q_i>0,F_i>0\}\), \(f_i>0\), and
\[
 (A_*f)_i
 =\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
 \le\sqrt{q_i}\sum_{x\in\mathcal V}G_{ix}w_x=f_i.
 \tag{ET13}
\]
The nonnegative symmetric weighted Schur bound now gives \(\rho_*=\|A_*\|\le1\). Explicitly,
\(2|x_ix_j|\le x_i^2 f_j/f_i+x_j^2 f_i/f_j\), multiplied by \(A_{ij}\) and summed, implies
\[
 |x|^T A_*|x|\le\sum_i x_i^2(A_*f)_i/f_i\le\|x\|_2^2.
 \tag{ET14}
\]
This does not bound rates or operator norm on coordinates with \(F_i=0\). Own CS25 shows that the source fourth tensor is independent of those real-field coordinates; they can be ignored in evaluating it, keeping the same original experiment. Thus the relevant tube has radius at least one and ET11 is bounded by \(16\sqrt{V_w}\) and \(108\sqrt{V_w}\) on effective coordinates. Neither conclusion pays the full tensor square by its zero-field value.

## 5. Two distinct limitations and the actual-output norm

A dimension-free holomorphic bound on a Euclidean ball does not control all coefficient squares without further structure. For example,
\[
 P_n(z)=\sum_{j=1}^n z_j^2,\qquad
 \sup_{\|z\|_2\le1}|P_n(z)|\le1,\qquad
 \|D^2P_n(0)\|_{\mathrm{op}}=2,\quad
 \|D^2P_n(0)\|_{\mathrm{HS}}=2\sqrt n.
 \tag{ET15}
\]
A tensor-order version is the holomorphic vector \(H_n(z)=(z_j^2)_j\), the gradient of \(\sum_j z_j^3/3\). Its norm is at most one on the unit ball, and its second derivative has multilinear operator norm two but Hilbert–Schmidt norm \(2\sqrt n\). These are counterexamples to generic analytic norm conversion only, not Ising counterexamples and not assertions that the additional entrywise replica structure is useless.

Even the scalar payment \(\rho^2\|f\|_2^2\le C\mathcal T_q(0;w)\) fails uniformly within the adapted class. Take two independent spins, \(0<\epsilon\le1\), \(w=(\epsilon^2,1)\), \(q=(1,\epsilon)\). Then \(G=I\), \(F=w\), adaptation holds, and
\[
 \rho=1,\quad \|f\|_2^2=\epsilon^4+\epsilon,\quad
 \mathcal T_q(0;w)=4(\epsilon^4+\epsilon^3).
 \tag{ET16}
\]
Their ratio tends to infinity like \(1/(4\epsilon^2)\). This only refutes that proposed payment. In fact every real-field spin mean \(m\) satisfies
\[
 \kappa_{4,h}(\sigma,\sigma,\sigma,\sigma)
 =-2(1-m^2)(1-3m^2),\qquad |\kappa_{4,h}|\le2.
 \tag{ET17}
\]
Independence persists under arbitrary real fields. All mixed-coordinate cumulants vanish, so this very family has
\(\mathcal T_q(h;a)\le\mathcal T_q(0;w)\) for every real \(h\) and \(0\le a\le w\). In its actual Gaussian experiment, \(E\mathcal T_q(h(u);a)\le\mathcal T_q(0;w)\). It is emphatically not a relative-budget counterexample.

For that experiment on any finite graph and finite \(u\ge0\), let \(n=|I|\). If the effective set alone is used, restrict every vector and take \(n=|I_*|\) throughout. Then
\[
 Y_i(u)=\sqrt u\,s_i+Z_i,\qquad
 h(u)=D\theta(u),\qquad \theta(u)=u s+\sqrt u\,Z.
 \tag{ET18}
\]
Every realized \(\theta(u)\) is real and therefore lies in the tube, whatever its magnitude. The identity
\[
 E\|\theta(u)\|_2^2=un+u^2\operatorname{tr}A
 \tag{ET19}
\]
describes a cost of a direct displacement estimate, not a failure of tube membership. For instance ET11 and the fundamental theorem of calculus imply
\[
 \big\|K_a(\theta(u))-K_a(0)\big\|_{L^2(\mathrm{inj})}
 \le108\rho^{3/2}\|f\|_2
                  \sqrt{un+u^2\operatorname{tr}A},
 \quad K_a(\theta)=\kappa_{4,D\theta}(X_a,s,s,s).
 \tag{ET20}
\]
This estimate uses the same original signal and Gaussian noises. Its norm is still injective, not the Hilbert–Schmidt norm whose square defines \(\mathcal T_q\). Direct Taylor expansion around the origin likewise requires control of the real displacement relative to its chosen complex ball. A uniform tube gives local analytic control at every real point, but does not by itself remove these displacement or tensor-summation costs.

## 6. Source boundary and conclusion

DSS [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Corollary 1.3, is the real covariance input. This task read the official setup, statement, field-ray cautions and the short differentiation derivation of that corollary; it did not read the entire induction proof of Theorem 1.1. The version header is 28 March 2022; a dynamic HTML title date does not change that pin. Own frozen CS was re-read completely (376 lines), with particular use of CS12–15, CS25 and its original experiment. Exact local identities and ranges are in the companion source record.

Previously fully read peer339 PR/EF and peer336 CM remain adjacent comparison inputs: PR/EF concern scalar real-field transfer, and CM uses a special exact Curie–Weiss allocation mixture. This task only performed a narrow keyword navigation over those three already cached mains; it undertook no new complete peer audit or broad novelty search. None is adopted as a premise of ET1–20. No global originality claim is made.

The verified increment is a uniform Euclidean imaginary tube and analytic operator/source-direction cumulant bounds, with already available source/Schur algebra applied on effective coordinates. It is a geometric and directional sharpening of CS's physical-coordinate \(\ell^1\) strip. No observation-count-independent Hilbert–Schmidt budget, no relative payment by the original \(\mathcal T_q(0;w)\), and no lattice scaling theorem has been obtained. All derivations above are analytic; no mathematical program, enumeration, simulation or checker was run. Only new batch34 scratch files were written.
