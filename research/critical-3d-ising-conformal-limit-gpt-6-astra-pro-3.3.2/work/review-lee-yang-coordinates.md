# Independent audit of the full-sequence Lee–Yang reduction

Reviewed 2026-10-06 by the source-audit research task.

## Verdict and review boundary

The mathematical reduction in [lee-yang-coordinates.md](lee-yang-coordinates.md) passes this independent review, subject to two minor scope/wording corrections listed below. The constants in the finite-root approximation, the quadratic root-mass response, the Wasserstein estimate, and the general-positive-probe tail estimate are correct. The proof of the reused local Lee–Yang response was independently checked from the finite-graph Lee–Yang input through the infinite-state derivative and differentiation of the infinite product.

The reviewed file had SHA-256 `74530155f5a8d24f5fcb2a344d274d04bf0aff59c0be635b42ba74ab2a0503b4`. The inherited repository files were read at baseline commit `f0b3f4bdf6165b10c6b543626709258e0f2dc13d`; they were not modified.

Corrections:

1. Replace “a countable dense real subspace” in Section 5 by “a countable dense set of real-valued compact smooth functions”, or by “a countable dense rational vector subspace of the real-valued compact smooth functions”. Every nonzero vector space over the reals is uncountable. Either replacement supports the existing cone construction.
2. For a general nonzero compact probe \(f\), qualify nonvanishing of the sampled weight, the lower relative-variance bound, and definitions involving \(V_f^{-1}\) by \(t\ge T_f\), for a threshold depending on \(f\). A small positive bump can miss the lattice at early scales. No common threshold over the countable cone is needed. All integrals and limits are asymptotic, so this does not change any theorem.

The report certifies a conditional reduction of full field convergence and pure-power amplitude convergence, together with unconditional finite-scale formulas. It certifies neither the required three-dimensional drift integrals nor non-Gaussianity nor conformal covariance. No arbitrary-tangent radiality theorem, strict exponent endpoint, or higher-cumulant coupling monotonicity is used.

## 1. Primary inputs and precise adoption

The finite-graph source is [Srivastava–Szegedy, arXiv:1407.5991v1, Theorem 2](https://arxiv.org/html/1407.5991v1). It applies to a connected finite graph with common activity \(0<b<1\); in the Ising convention here \(b=e^{-2J}\), with \(J=\beta_c>0\). Its inside/outside unit-circle nonvanishing includes boundary fugacities if at least one fugacity is strict. Lemma 3 proves that a pinned coefficient at unit fugacities is nonzero. The present local-response proof uses Theorem 2 and derives its own quantitative infinite-state statement.

[Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee–Yang Theorem*, CMP 41 (1975), pp. 1–9](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), Theorem 1 permits nonnegative scalar source coefficients, including zero coefficients, for the spin-\(\frac12\) model. Proposition 2 is the even Lee–Yang canonical product, including a possible Gaussian exponential. Theorems 3–5 give the corresponding cumulant and moment consequences. The bounded-source product below can also be obtained directly by paired Hadamard factorization.

[Biermé–Durieu–Wang, *Generalized random fields and Lévy's continuity theorem on the space of tempered distributions*](https://idpoisson.fr/bierme/Recherche/Publications/LevyTheorem.pdf), Lemma 5.2 and Theorem 5.1, give tightness and convergence for the strong topology on \(\mathcal S'\). Proposition 3.8 identifies the cylinder and strong Borel sigma fields. Consequently identifying every finite-dimensional distribution really does identify the field law used here.

The read-only inherited notes used in this audit are:

* [compactness-route.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/compactness-route.md);
* [lee-yang-route.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/lee-yang-route.md);
* [source-weight-zero-comparison.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/source-weight-zero-comparison.md);
* [local-lee-yang-response.md](https://github.com/TheorySwampland/ising-model/blob/f0b3f4bdf6165b10c6b543626709258e0f2dc13d/research/critical-3d-ising-conformal-limit/work/local-lee-yang-response.md).

The original unit's other theorems are not needed for the certified implication.

## 2. Infinite free-state scalar product

Fix a finite nonzero source \(w\ge0\), put \(S_w=\sum_xw_x\sigma_x\), \(W=\sum_xw_x\), and \(V=\mathbb ES_w^2\). Positivity of the covariance gives \(V\ge\sum_xw_x^2>0\); boundedness gives \(|S_w|\le W\).

In each finite free box containing the support, the scalar moment generating function has no zero with nonzero real part. For a complex scalar \(z\), the field fugacities have moduli \(e^{2w_x\operatorname{Re}z}\). When \(\operatorname{Re}z\ne0\), all lie on one side of the unit circle and at least one is strict. Thus zero source coordinates do not invalidate the finite-graph theorem.

At fixed finite support, convergence of the finite collection of spin probabilities gives locally uniform convergence of the entire moment generating functions to that in the infinite free state. Hurwitz's theorem on each open half-plane preserves nonvanishing; the limiting function is not identically zero because its value at zero is one. All zeros therefore remain imaginary.

The moment generating function is even and of exponential type at most \(W\). Pairing its zeros in Hadamard's factorization yields
\[
\mathbb E e^{zS_w}=\prod_{j\ge1}(1+z^2/\rho_j^2).
\]
The paired genus-one exponentials cancel and evenness removes the remaining linear exponential. Equivalently, Newman's possible factor \(e^{bz^2}\), \(b\ge0\), must have \(b=0\): on the positive real axis it would contradict the exponential-type bound if \(b>0\).

Differentiation at zero gives \(V=2\sum_j\rho_j^{-2}\). Hence
\[
p_j=\frac{2}{V\rho_j^2},\qquad
\sum_jp_j=1,\qquad
M_w(z)=\prod_j(1+p_jz^2/2),\qquad
|M_w(z)|\le e^{|z|^2/2}.
\]
There are infinitely many zeros. Otherwise this function would be a polynomial, whereas a nondegenerate symmetric bounded random variable has \(\mathbb E e^{tS_w}\ge c e^{st}\) for some \(c,s>0\). The positive zero distances can be ordered and tend to infinity.

The Gaussian coefficient must be allowed to reappear after normalization and taking a limit. This is a genuine distinction between each bounded local observable and a limit of such observables. The draft makes it correctly. It also correctly avoids asserting that the residual product by itself is the moment generating function of an independent random variable.

## 3. Full check of the local derivative theorem

### 3.1 Real stability and the edge inequality

For a finite zero-field Ising graph,
\[
P(t)=\mathbb E\prod_x(1+it_x\sigma_x)
\]
has real coefficients: odd spin moments vanish and even powers of \(i\) are real. The Cayley transform
\[
z_x=(1+it_x)/(1-it_x)
\]
maps the upper half-plane to the open unit disk. The finite multivariate Lee–Yang theorem thus makes \(P\) real stable. Disconnected graphs, including the graph obtained by deleting an edge, are handled component by component.

Real specialization preserves stability or gives the zero polynomial, by Hurwitz. For a nonzero real bivariate multiaffine polynomial \(a+bs+ct+dst\), its root in \(s\) has imaginary part
\[
-\frac{(bc-ad)\operatorname{Im}t}{|b+dt|^2}.
\]
Stability forces \(bc-ad\ge0\); the degenerate case \(b=d=0\) satisfies this too. With \(t_x=\tan\theta_x\), the characteristic function \(H\) satisfies
\[
H_xH_y-HH_{xy}\ge0.
\]
The factor converting the polynomial Rayleigh expression to this expression is a product of squares. Continuity covers vanishing cosines.

Remove an edge \(xy\) of strength \(J>0\), and normalize the deleted-edge characteristic sum by the original partition function. For \(c=\cosh J\), \(s=\sinh J\),
\[
F=cH-sH_{xy},\quad H=cF+sF_{xy},\quad
H_x=cF_x-sF_y,\quad H_y=cF_y-sF_x,
\quad H_{xy}=cF_{xy}+sF.
\]
These identities use \(\partial_x^2F=-F\). Substitution gives exactly
\[
F^2+F_x^2+F_y^2+F_{xy}^2
\le2\coth(2J)(F_xF_y-FF_{xy}).
\tag{A}
\]
The signs and coefficient \(2\coth(2J)\) are correct.

All entries are bounded local observables when the source has finite support. Thus (A) passes directly to the infinite free state, without having to approximate an infinite-state zero by finite-volume zeros.

### 3.2 Nonvanishing, simplicity, and crossing exclusion

For \(R_x=(F^2+F_x^2)^{1/2}\) and
\[
B=\begin{pmatrix}F&F_x\\F_y&F_{xy}\end{pmatrix},
\]
(A) says \(\|B\|_{\mathrm F}^2\le-2\coth(2J)\det B\). A nonzero matrix is therefore invertible, and its singular values obey
\[
s_1/s_2+s_2/s_1\le2\coth(2J)=\coth J+\tanh J.
\]
Since \(s_1/s_2\ge1\), this gives \(s_1/s_2\le\coth J\). Consequently
\[
R_y(\theta+\delta e_x)\le\coth J\,R_x(\theta),\qquad
R_x(\theta+\delta e_x)=R_x(\theta).
\]
The first inequality also holds when the matrix vanishes.

Choose a finite nearest-neighbor walk beginning at \(x\) and visiting the finite source support \(K\). Erase the phase at the current vertex before moving along the walk. The second identity preserves the current amplitude; the first bounds each transfer. At the end every phase is zero and the amplitude is one. If the walk has length \(m\),
\[
F(\theta)^2+F_x(\theta)^2\ge(\tanh J)^{2m}>0.
\tag{B}
\]
This proves a volume-independent, all-phase bound for fixed \(K\).

At any real zero \(F=0\), every \(F_x\) is nonzero by (B). Equation (A) forces neighboring derivatives to have the same sign and implies
\[
\tanh J\le F_x/F_y\le\coth J.
\tag{C}
\]
Connectedness extends the common sign through the lattice. Therefore
\[
\partial_rF(rw)=\sum_xw_xF_x(rw)\ne0
\]
at every radial real zero for every nonzero \(w\ge0\). All the scalar imaginary zeros are simple directly in the infinite free state. Finite-scale repeated roots therefore do not need to be differentiated through.

For fixed support \(K\), (B) gives a uniform lower bound on the derivative of the normalized characteristic function at its zeros. Since the absolute value of its second derivative is at most one, the normalized gaps are bounded below by twice that derivative lower bound. This can alternatively be used to exclude collisions. The constants deteriorate as \(K\) grows, so collisions or repeated root masses in a macroscopic limit remain allowed and are correctly retained by the compact coordinate space.

### 3.3 Source variation and changing support

Implicit differentiation gives
\[
\partial_{w_x}\rho_j=-\rho_j a_{j,x},\qquad
a_{j,x}=\frac{F_x(\rho_jw)}
{\sum_yw_yF_y(\rho_jw)}>0.
\]
Fix an anchor \(y\) with \(w_y>0\). Equation (C) yields
\[
a_{j,x}\le(\coth J)^{d(x,y)}/w_y.
\tag{D}
\]
For a continuously differentiable path with a finite common support on a compact time interval and with nonzero weights throughout that interval, this is uniform in \(j\) and locally uniform in time. One can cover the interval by positive-anchor neighborhoods, or use the positive minimum of \(W(t)\) and an anchor of maximal weight.

The bound controls every logarithmic root derivative. Thus roots cannot escape to zero or infinity in finite time; continuation and simplicity identify the local branches with the global ordered roots. In particular there are no crossings.

Uniform logarithmic derivative bounds also make \(\sum_j\rho_j^{-2}\) and its differentiated series locally uniformly summable. Differentiating the variance identity proves
\[
\sum_jp_ja_{j,x}=(Gw)_x/V.
\]
For \(\ell_j=\sum_x\dot w_xa_{j,x}\) and \(k=\dot w^{\mathsf T}Gw/V\), this gives
\[
-\partial_t\log\rho_j=\ell_j,\qquad
k=\sum_jp_j\ell_j,\qquad
\dot p_j=2p_j(\ell_j-k).
\tag{E}
\]

A nonnegative differentiable coordinate that is zero at an interior time has zero time derivative there. The analytic local root derivative in a source coordinate exists even at a zero weight, and (D) stays bounded using a different positive anchor. Therefore no expression \(\dot w_x/w_x\) is needed, and smooth source entry is legitimate. For \(w_x(t)=f(e^{-t}x)\), the support is finite on every compact time interval. All of (E) applies once the sampled source is nonzero.

For coordinatewise increasing weights, \(\ell_j\ge0\). General nonnegative probes can have \(\dot w_x\) of either sign, so the draft is correct to retain absolute values and not assume \(\ell_j\ge0\) for the determining cone.

## 4. Compact spectral parameters and admissibility

Let
\[
K=\{p_1\ge p_2\ge\cdots\ge0:\ \sum_jp_j\le1\}.
\]
This is a closed subset of the compact product \([0,1]^{\mathbb N}\), hence compact. Put \(g=1-\sum_jp_j\). The product
\[
M_p(z)=e^{gz^2/2}\prod_j(1+p_jz^2/2)
\]
is well defined, even, entire, and bounded by \(e^{|z|^2/2}\). The nonzero coordinates specify exactly its imaginary zeros, with multiplicity.

The whole space \(K\) is an analytic parameter space, not a space of probability laws. For example \(p=(1,0,\ldots)\) gives \(M_p(iu)=1-u^2/2\), which is not a characteristic function. The draft explicitly observes this and never invokes a probability law for an arbitrary \(p\) or for the finite-root approximation.

The map
\[
p\longmapsto \nu_p=g\delta_0+\sum_jp_j\delta_{p_j}
\]
is continuous and injective. Continuity follows by testing a Lipschitz \(h\) with \(h(0)=0\) and bounding the tail by
\[
\sum_{j>J}p_j|h(p_j)|\le\operatorname{Lip}(h)/(J+1).
\]
Injectivity follows because every atom \(x>0\) has mass \(x\) times the multiplicity of that coordinate. Thus the image is a closed compact subset of the probability measures on \([0,1]\). It is not all of that space: positive atom weights have the stated integer-multiplicity restriction, and there is no positive diffuse part.

If a sequence comes from actual laws, every coordinate limit is also admissible. Indeed the locally uniform entire-function convergence proved below gives pointwise convergence of the characteristic functions to a function continuous at zero. Lévy's theorem supplies a probability law. The uniform real exponential moment bounds identify its entire mgf with \(M_p\) and preserve variance one. This justifies use of compactness without an implicit positivity assumption on the ambient parameter space.

## 5. Constants, transformations, and limiting law

For \(u_j=p_jz^2/2\),
\[
|e^{u_j}-1-u_j|\le\tfrac12|u_j|^2e^{|u_j|}.
\]
Telescoping the replacements of tail factors by exponentials gives
\[
|M_p(z)-T_J(p;z)|
\le\frac{|z|^4}{8}e^{|z|^2/2}\sum_{j>J}p_j^2
\le\frac{|z|^4e^{|z|^2/2}}{8(J+1)}.
\]
The exponential bound includes the Gaussian coefficient and all product factors. It remains valid on complex compact sets and at zeros.

Fixing \(J\), passing coordinates to the limit, and then sending \(J\) to infinity proves locally uniform entire convergence. Conversely, compactness gives coordinate sublimits, and the zeros of the common entire limit identify their nonzero coordinates. The Gaussian coefficient is then determined by the retained variance. This proves the scalar equivalence among law convergence, entire-mgf convergence, coordinate convergence, and weak spectral convergence.

For real \(r\), the transform
\[
F_r(x)=\int_0^{r^2/2}(1+sx)^{-1}\,ds
\]
has Lipschitz constant at most \(r^4/8\). Therefore the log-mgf bound by \((r^4/8)W_1\) is correct. Expansion near zero yields
\[
\kappa_{2n}
=(-1)^{n-1}\frac{(2n)!}{n2^n}\int x^{n-1}\,d\nu_p(x),
\quad n\ge2.
\]
In particular \(3-\mathbb EX^4=3\int x\,d\nu_p\). For an actual variance-one limit, vanishing of this quantity is equivalent to \(\nu_p=\delta_0\), hence to the standard Gaussian law.

The independent-spin comparison is correct. The fixed-spin masses sum to \(\alpha\), the small-spin masses sum to \(1-\alpha\), and their square sum is \(2(1-\alpha)^2/(3N)\). Moving just the zero atom to those positive locations gives a stochastically ordered transport, so the claimed Wasserstein distance is exactly that square sum. The limit's fourth deficit is \(2\alpha^2\). This example properly demonstrates why convergence with escaping zero mass need not imply \(\ell^1\) coordinate convergence, even when the scalar limit is non-Gaussian.

## 6. Response, transport, and uniform tail control

Write
\[
L_f=\frac{\sum_x|\dot w_x|(Gw)_x}{V_f},\qquad
J_f=\sum_jp_j^2|\ell_j-k_f|.
\]
The barycenter and \(a_{j,x}>0\) give
\[
\sum_jp_j|\ell_j|\le L_f,\qquad |k_f|\le L_f.
\]
Thus \(\sum_j|\dot p_j|\le4L_f\), justifying the differentiated product locally.

The identity \(\sum_j\dot p_j=0\) is essential. Starting from the ordinary product derivative and subtracting the zero term \(M\sum_j\dot p_j\) gives
\[
\partial_tM(z)
=-\frac{z^4}{2}\sum_jp_j^2(\ell_j-k_f)
\prod_{i\ne j}(1+p_iz^2/2).
\]
No division by \(M\) occurs, so this is an entire identity, including at zeros. It implies exactly
\[
|\partial_tM(z)|\le
\frac{|z|^4}{2}e^{|z|^2/2}J_f.
\]

For a smooth one-Lipschitz \(h\) with \(h(0)=0\),
\[
\left|\partial_t\sum_jp_jh(p_j)\right|
\le2\sum_jp_j|\ell_j-k_f|\,
|h(p_j)+p_jh'(p_j)|
\le4J_f.
\]
Smooth approximations of arbitrary Lipschitz tests preserve this inequality after integration. Kantorovich duality then gives
\[
W_1(\nu_f(t_2),\nu_f(t_1))
\le4\int_{t_1}^{t_2}J_f(t)\,dt.
\]
The coefficient 4 is correct.

The tail estimate follows without a sign assumption on \(\ell_j\):
\[
\sum_{j>J}p_j^2|\ell_j-k_f|
\le\frac1{J+1}
\left(\sum_jp_j|\ell_j|+|k_f|\sum_jp_j\right)
\le\frac{2L_f}{J+1}.
\]
This is valid for every positive probe, including nonradial and nonmonotone probes.

Here is an explicit check of the claimed large-scale bound on \(L_f\). Choose \(\delta,r>0\) and a fixed cube \(Q\) on which \(f\ge\delta\). For all sufficiently small \(a\), \(a^{-1}Q\) contains an integer cube \(C_a\) of side comparable to \(r/a\). Then
\[
V_f\ge\delta^2\|B(C_a)\|_2^2,\qquad
B(C_a)=\sum_{x\in C_a}\sigma_x.
\]
A number of integer translates of \(C_a\), bounded independently of \(a\), covers the lattice support of \(\psi(a\cdot)\). Covariance positivity and the \(L^2\) triangle inequality, with exact lattice stationarity, give
\[
V_\psi\le \|\psi\|_\infty^2 N_f^2\|B(C_a)\|_2^2
\le C_fV_f.
\]
The one-test block bound also gives \(V_{|Af|}\le C_f'V_\psi\), interpreting absolute values as lattice weights or replacing them by a compact smooth majorant. Cauchy–Schwarz yields
\[
L_f\le\sqrt{V_{|Af|}/V_f}\le C_f''.
\]
This proves the required uniform bound using no critical exponent or continuum translation invariance.

Consequently \(J(t)=\lceil(1+t)^{1+\varepsilon}\rceil\) makes the omitted-root contribution integrable. The remaining low-root integral is still unproved for critical \(\mathbb Z^3\); the audit supplies no estimate on it.

## 7. Compactness, positive-cone determination, and amplitude

The inherited Ising pairing inequality includes repeated lattice sites: remove identical-site pairs using \(\sigma_x^2=1\) and keep the matchings pairing those removed labels together inside the nonnegative Wick sum. For signed lattice smears, replacing coefficients by absolute values gives
\[
\mathbb E|X(f)|^{2m}
\le(2m-1)!!\,[\mathbb EX(|f|)^2]^m.
\]
The reference-block estimate bounds the last variance by a common continuous Schwartz seminorm. Therefore every signed probe has uniform exponential moments; the bound need not use its own signed variance. Hölder controls products and gives uniform integrability of every mixed moment.

The converse one-test statement is also valid. If \(v=\mathbb EX(\psi)^2\), the fourth moment is at most \(3v^2\). Paley–Zygmund gives probability at least \(1/12\) above \(\sqrt{v/2}\). Scalar tightness therefore forces bounded reference variance. All subsequent mixed moment bounds then follow.

After correcting the countability wording, the cone construction works. Every generator \(g\) is the difference of \(\eta+g\) and \(\eta\), both nonnegative compact probes, so its real span is dense in Schwartz space. Rational nonnegative closure includes each finite subset sum used by the polarization identity.

For cone probes \(f_1,\ldots,f_n\), the polarization identity in the draft is exact, including repeated arguments. It recovers every joint moment from scalar moments of positive subset sums. The common moment seminorm bounds extend these limits continuously and uniquely to arbitrary real Schwartz arguments. Entire exponential moments imply scalar moment determinacy for every real linear combination of tests. Hence all possible subsequential field laws have the same finite-dimensional laws; Proposition 3.8 of Biermé–Durieu–Wang then identifies the strong-Borel field laws. Tightness completes full convergence. No signed-source Lee–Yang theorem is being assumed.

Necessity likewise holds: field convergence gives mixed moments by uniform integrability, the positive lower bounds keep each fixed \(v_f\) away from zero, and the scalar theorem recovers its root coordinates. Thus the whole-field criterion really is an equivalence, not merely a sufficient condition.

Finally, \(A_\psi=e^{-2\kappa t}V_\psi\) is exactly the variance of the pure-power reference probe. Pure-power field-law convergence forces \(A_\psi\) to have a finite limit by the scalar tightness converse and uniform integrability. If that limit were zero, the one-test envelope would force the entire field to vanish. Thus a nonzero limiting field requires a positive finite amplitude. Conversely a convergent positive amplitude multiplies the normalized field by a convergent deterministic scalar.

The signed drift integrals for \(\log A_\psi\) and \(\log v_f\) are exact; absolute integrability is stronger than necessary. The spectral integral is a sufficient condition and is correctly not claimed necessary. None of these facts supplies the still missing amplitude drift, relative-covariance convergence, or low-root control for the critical three-dimensional model.

## Final assessment

After the two minor qualifications at the beginning, the draft is mathematically suitable for adoption as an independently checked research batch. Its unconditional content is the exact local response, the compact scalar coordinates, the finite-root approximation, and the tail/transport estimates. Its full-sequence and pure-power conclusions remain conditional on explicitly displayed critical-scale information. The adopted proof has no dependency on unreviewed radiality, endpoint exclusion, general source-ratio conjectures, or coupling monotonicity.


## Final addendum and integration

Both requested corrections are incorporated: the determining subspace is rational and countable, and each source has its own sufficiently large lower time threshold. The sharper tail bound in (2.4a), the squared-mass ℓ¹ equivalence, the global entire comparison (2.6a), and the exact squared-mass variation (4.3a) were additionally checked after the first review. With x=p_{J+1}, the tail is at most x(1−Jx)≤1/(4J). In (2.6a), linear interpolation with its compensating Gaussian factor is justified by Σ|p_j−q_j|≤2, and integrating each interpolated p_j gives (p_j+q_j)/2, producing the stated constant 1/8. These are analytic comparisons; no admissibility of interpolated parameters as probability laws is presumed.

The integrated proof links to the independently reviewed fourth-moment theorem, which removes the separate relative-variance assumption in the presence of one non-Gaussian anchor. That strengthening does not prove the actual source-shape convergence or anchor, and does not remove the pure-amplitude requirement.
