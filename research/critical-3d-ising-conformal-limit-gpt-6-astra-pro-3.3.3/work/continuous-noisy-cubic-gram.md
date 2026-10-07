# Complete continuous linear/cubic Gram for a noisy Ising trace

2026-10-07, Ising 3.3.3. CG1–CG25 have passed a [complete non-author review](review-continuous-noisy-cubic-gram.md). The root read the entire author manuscript and review before adoption.

This note concerns the already constructed continuous noisy record of one fixed actual joint field law. Its new point is a full, deterministic lower bound for the combined degree-one and Gaussian-normal-ordered degree-three Gram. Conditional expectation onto the independent noise preserves exactly the first and third noise chaoses. The lower bound therefore controls the full inverse, not just the highest-degree quotient.

The note does not prove a microscopic cubic projection limit. The separate lattice tasks concerning shared-mask quadratures, source residuals, and uniform integrability remain necessary. All covariance and cumulant operators below belong to the same actual trace law.

## 1. Fixed-law inputs, Hilbert spaces, and the factor six

Fix a bounded observation window and a nonzero nonnegative profile \(\rho\in C_c^\infty(\mathbb R^2)\). Put

\[
\mu(dz)=\rho(z)\,dz,\qquad
H=L^2(\mu;\mathbb R),\qquad H_3=\operatorname{Sym}^3H\subset H^{\otimes3}.
\tag{CG1}
\]

The inner product of \(H_3\) is the ordinary ordered-product inner product \(\int h k\,d\mu^3\), with no factor \(1/6\) incorporated into the norm. Let \(\mathscr D\) be restrictions of smooth compactly supported functions, and let \(\mathscr D_3\) be their finite symmetric tensor span. Both are dense in the corresponding Hilbert spaces. The measure may vanish on part of the window; all spaces use equivalence modulo \(\mu\)-null sets.

Let

\[
T(f)=\tau(\rho f),\qquad f\in\mathscr D,
\]

be the plane trace of one fixed actual centered spin-flip law. Its fixed-test joint moments through order six exist. Assume its covariance has the regular kernel \(g\), and its fourth and sixth cumulants have the same-law densities \(u_4,u_6\), with the operator bounds specified in §2. This is an assertion about full trace moments, not a definition obtained by choosing an unrelated separated-kernel limit.

In the intended actual application, the premises are the previously fixed \((P)+(R)\) branch, \(1<p<3/2\), the same-law trace passage, and the all-order original point-kernel convergence in CP3/AS16. NK supplies the four- and six-cycle domination. No exponent, unique law, or non-Gaussianity is proved by assuming this branch. The moment and kernel passages needed to reach it are kept distinct from the operator theorem proved here.

Define the covariance operator by

\[
E[T(f)T(k)]=\langle f,Ck\rangle_H,
\qquad (Ck)(x)=\int g(x,y)k(y)\,\mu(dy).
\tag{CG2}
\]

The operator \(C\) is positive and self-adjoint because it is the actual covariance. Under \(0\le g(x,y)\le C_0|x-y|^{-p}\), \(p<2\), its absolute row integrals are bounded; Schur's inequality gives a bounded operator on \(H\). Thus \(T\) has a unique continuous linear extension into \(L^2\) from all of \(H\). Its higher moments are only invoked initially on the smooth finite-dimensional core.

Let \(W\) be an isonormal Gaussian field over \(H\), independent of the whole original field law. Fix \(\alpha>0\) and set

\[
A(f)=\alpha T(f)+\sqrt\alpha W(f),\qquad
V:=\operatorname{Cov}(A)=\alpha I+\alpha^2C.
\tag{CG3}
\]

This is \(A=\alpha Z_\alpha\) in SL14. In particular \(V\ge\alpha I\). The identity part is an operator on \(L^2(\mu)\); writing a delta density divided by \(\rho\) is unnecessary and would be inappropriate on the zero set of \(\rho\).

For \(h\in\mathscr D_3\), define

\[
Q(h)=\frac16\, :A^{\otimes3}:_V(h).
\tag{CG4}
\]

On a symmetric elementary tensor this means the symmetric trilinear extension of

\[
:A(f_1)A(f_2)A(f_3):_V
=A(f_1)A(f_2)A(f_3)
-V(f_1,f_2)A(f_3)-V(f_1,f_3)A(f_2)-V(f_2,f_3)A(f_1).
\tag{CG5}
\]

In particular \(Q(f^{\otimes3})=[A(f)^3-3V(f,f)A(f)]/6\). The factor \(1/6\) corresponds to a coefficient indexed by an unordered triple: a symmetric integral over three distinct ordered labels counts that triple six times. The lower bound below will consequently be \(\alpha^3\|h\|^2/6\). If one instead equips the cubic coefficient space with the unordered norm \(\|h\|^2/6\), the corresponding lower coefficient is \(\alpha^3\).

## 2. Sufficient cumulant-operator inputs

Use the unscaled trace cumulants in the operators

\[
\begin{split}
(U_{1,3}h)(x)&=\int u_4(x,y_1,y_2,y_3)h(\mathbf y)\,d\mu^3(\mathbf y),\\
(U_{2,2}k)(x_1,x_2)&=\int u_4(x_1,x_2,y_1,y_2)k(y_1,y_2)\,d\mu^2(\mathbf y),\\
(U_{3,3}h)(\mathbf x)&=\int u_6(\mathbf x,\mathbf y)h(\mathbf y)\,d\mu^3(\mathbf y).
\end{split}
\tag{CG6}
\]

The domain of \(U_{1,3}\) is \(H_3\); restrictions to the symmetric subspace are implicit for \(U_{3,3}\). Symmetry of the actual cumulants gives the required adjoint relations and self-adjointness.

In the intended \(1<p<3/2\) application, under the stated same-law density premises, NK gives

\[
u_4\in L^2(\mu^4),\qquad u_6\in L^2(\mu^6).
\tag{CG7}
\]

Thus \(U_{1,3},U_{2,2}\) are bounded, with Hilbert–Schmidt norm at most \(\|u_4\|_{L^2(\mu^4)}\), and \(U_{3,3}\) is Hilbert–Schmidt with norm at most \(\|u_6\|_{L^2(\mu^6)}\). Restriction to a symmetric subspace cannot increase these norms.

There is also a useful weaker input for \(U_{2,2}\). The actual four-point inequality, applied to the two cross pairings, gives

\[
|u_4(x_1,x_2,y_1,y_2)|
\le g(x_1,y_1)g(x_2,y_2)+g(x_1,y_2)g(x_2,y_1).
\tag{CG8}
\]

Applying the nonnegative right-hand-side operator to \(|k|\) and then its \(L^2\) norm proves

\[
\|U_{2,2}\|\le2\|C\|^2.
\tag{CG9}
\]

This is a bound on arbitrary signed tensors. It is not a positive-semidefinite comparison of fourth-cumulant forms. Since its two covariance factors use separate labels, the tensor-product operator is well defined. Truncating its nonnegative kernel and then using the bounded positive operator gives the same estimate if an initial integral needs approximation.

For clarity, the continuous cubic upper bound below requires only \(C,U_{2,2},U_{3,3}\) bounded, actual finite-core moment identities, and the independent Gaussian noise. The explicit Hilbert–Schmidt representation of the linear/cubic block uses the stronger \(u_4\in L^2(\mu^4)\). Without that stronger premise, boundedness of the linear/cubic block still follows from Cauchy–Schwarz after the cubic map is constructed. Thus the continuous operator argument itself is not the source of the lattice restriction \(p<3/2\).

For example, under the actual cross bound CG8 and the same-law sixth-cumulant density premise, NK's sixth-cycle estimate for \(p<5/3\) already suffices for continuous cubic boundedness. This observation does not extend any microscopic quadrature or kernel-convergence result to that larger range.

## 3. Exact bounded Gram on the finite tensor core

Let \(S_3\) denote the orthogonal symmetrization projection of \(H^{\otimes3}\) onto \(H_3\). Independence and Gaussianity of \(W\) imply

\[
\kappa_4(A(f_1),\ldots,A(f_4))=\alpha^4\kappa_4(T(f_1),\ldots,T(f_4)),
\]
\[
\kappa_6(A(f_1),\ldots,A(f_6))=\alpha^6\kappa_6(T(f_1),\ldots,T(f_6)).
\tag{CG10}
\]

Mixed noise cumulants and higher Gaussian cumulants vanish. These formulas are finite-dimensional cumulant algebra, not a Gaussian assumption on the trace.

The same normal-ordering expansion as TC19 gives six fully cross Gaussian pairings, nine cross \(V\kappa_4(A)\) terms, and one sixth cumulant. The two factors \(1/6\) in CG4 supply a total prefactor \(1/36\). For symmetric test tensors, all six Gaussian pairings give the same bilinear form and all nine distinguished cross-pair terms give the same bilinear form after permuting the input and output labels. Hence

\[
\boxed{
D_3
=\frac16 V^{\otimes3}\big|_{H_3}
 +\frac{\alpha^4}{4}S_3(V\otimes U_{2,2})S_3\big|_{H_3}
 +\frac{\alpha^6}{36}U_{3,3}.}
\tag{CG11}
\]

The factor \(1/4\) is \(9/36\). In the middle term, \(V\) acts on one coordinate and \(U_{2,2}\) on the other two. The noise identity in \(V\) therefore uses different labels from the fourth cumulant. This is a tensor product of bounded operators; it does not take a diagonal trace of \(u_4\), multiply overlapping distributions, or evaluate a singular noise covariance at a point.

The finite moment identity and the operator bounds give

\[
E|Q(h)|^2\le M_3\|h\|_{H_3}^2,
\]
\[
M_3:=\frac16\|V\|^3
 +\frac{\alpha^4}{4}\|V\|\|U_{2,2}\|
 +\frac{\alpha^6}{36}\|U_{3,3}\|<\infty.
\tag{CG12}
\]

Although the middle and last displayed operators need not be positive individually, their sum is the actual covariance on the finite core. The estimate uses operator norms and therefore remains valid for signed or complexified test tensors. Positivity is preserved by the bounded extension.

CG11 is initially the Gram form on the finite tensor core. CG12 constructs a unique continuous linear map \(Q:H_3\to L^2\). This avoids assuming that an arbitrary \(L^2\) cubic kernel can be substituted into an unnormal-ordered random distribution. Smooth finite-rank tensors are first used, and their normal-ordered features converge in \(L^2\). The finite-core identity then extends as the bounded operator identity \(Q^*Q=D_3\).

The exact linear/cubic cross block is

\[
\langle g,Kh\rangle_H=E[A(g)Q(h)],\qquad
\boxed{K=\frac{\alpha^4}{6}U_{1,3}.}
\tag{CG13}
\]

Here the Gaussian pairings cancel against the three complete-covariance subtractions, leaving the fourth cumulant. Under CG7, \(\|K\|\le\alpha^4\|u_4\|_{L^2(\mu^4)}/6\). Under only CG12, Cauchy–Schwarz instead gives \(\|K\|\le\|V\|^{1/2}M_3^{1/2}\); the core cumulant form has this unique bounded extension.

Thus the combined map

\[
\mathcal F:H\oplus H_3\longrightarrow L^2,\qquad
\mathcal F(g,h)=A(g)+Q(h)
\]

is bounded and has the bounded, self-adjoint positive Gram

\[
\boxed{\Gamma=\mathcal F^*\mathcal F
=\begin{pmatrix}V&K\\K^*&D_3\end{pmatrix}.}
\tag{CG14}
\]

For example \(\|\Gamma\|\le\|V\|+2\|K\|+M_3\) is a sufficient finite upper bound. This construction is entirely within the selected continuous law.

## 4. Exact projection onto the independent noise

The following calculation is the additional simplification. Let \(P_W\) be conditional expectation onto the sigma-field generated by the independent Gaussian field \(W\). It is an ordinary \(L^2\) orthogonal projection; the noise need not be observable separately from \(A\) for this proof to use it.

For a finite family \(f_1,f_2,f_3\), write \(T_i=T(f_i)\), \(W_i=W(f_i)\), \(C_{ij}=\langle f_i,Cf_j\rangle\), and \(I_{ij}=\langle f_i,f_j\rangle\). Since the trace is centered and spin-flip symmetric,

\[
E[T_i]=0,\qquad E[T_iT_j]=C_{ij},\qquad E[T_1T_2T_3]=0.
\]

Conditioning on \(W\) and integrating out the trace gives

\[
P_W[A_1A_2A_3]
=\alpha^{3/2}W_1W_2W_3
 +\alpha^{5/2}\sum_{\{i,j,k\}=\{1,2,3\},\ i<j}C_{ij}W_k.
\tag{CG15}
\]

On the other hand, \(P_W A_k=\sqrt\alpha W_k\) and \(V_{ij}=\alpha I_{ij}+\alpha^2C_{ij}\). Subtraction in CG5 cancels exactly the \(\alpha^{5/2}C_{ij}W_k\) terms and leaves

\[
P_W[:A_1A_2A_3:_V]
=\alpha^{3/2}
 \left(W_1W_2W_3-\sum_{\{i,j,k\}=\{1,2,3\},\ i<j}I_{ij}W_k\right).
\tag{CG16}
\]

The right side is the third homogeneous Gaussian chaos. Let \(I_3(h)\) be its linear extension to a symmetric tensor \(h\). Finite Gaussian Wick expansion leaves only the six bijective cross pairings, proving

\[
E[I_3(h)I_3(k)]=6\langle h,k\rangle_{H_3},\qquad
E[W(g)I_3(h)]=0.
\tag{CG17}
\]

These identities first define the isometry on the finite tensor core and then its unique Hilbert completion. There is no pointwise white-noise product in the completed definition.

From CG4 and CG16,

\[
\boxed{P_W\mathcal F(g,h)
=\sqrt\alpha W(g)+\frac{\alpha^{3/2}}6I_3(h).}
\tag{CG18}
\]

This is first proved on the finite core. Boundedness of \(\mathcal F\), contraction of \(P_W\), and the isometries of \(W,I_3\) then extend it to every \((g,h)\in H\oplus H_3\).

It is essential to use the complete covariance \(V\) in CG5. Subtracting only \(\alpha^2C\) would leave the first-chaos contractions of the noise in the cubic feature, and would not give CG16 or CG18. Likewise, the statement concerns centered spin-flip trace moments through degree three; one may not extrapolate the same diagonal noise projection to arbitrary higher Gaussian-normal-ordered degrees. At degree five, for example, a nonzero trace fourth cumulant can leave an additional first Gaussian chaos.

## 5. Full coercivity and the complete inverse

The norm of the right side of CG18 is

\[
\|P_W\mathcal F(g,h)\|_2^2
=\alpha\|g\|_H^2+\frac{\alpha^3}{6}\|h\|_{H_3}^2.
\]

By orthogonal projection,

\[
\boxed{
E|A(g)+Q(h)|^2
\ge\alpha\|g\|_H^2+\frac{\alpha^3}{6}\|h\|_{H_3}^2,
\qquad
\Gamma\ge\begin{pmatrix}\alpha I&0\\0&\alpha^3I/6\end{pmatrix}.}
\tag{CG19}
\]

Indeed the stronger exact decomposition is

\[
\Gamma=
\begin{pmatrix}\alpha I&0\\0&\alpha^3I/6\end{pmatrix}
+\mathcal F^*(I-P_W)\mathcal F.
\tag{CG20}
\]

The remainder is a positive covariance operator. This proves the full coefficient lower bound without estimating the linear/cubic cross block or assuming that it vanishes. It also contains the highest-degree bound after arbitrary linear cancellation. In contrast to a purely finite Ising Gram, the explicit independent noise here provides both diagonal lower bounds in the chosen normal-ordered coordinates.

Since \(\alpha>0\) is fixed, CG19 gives a bounded inverse on the whole Hilbert direct sum. For \(r=(r_1,r_3)\), the variational formula for the inverse quadratic form gives

\[
\begin{split}
\langle r,\Gamma^{-1}r\rangle
&=\sup_{(g,h)}\{2\langle r_1,g\rangle+2\langle r_3,h\rangle
                  -\langle(g,h),\Gamma(g,h)\rangle\}\\
&\le\alpha^{-1}\|r_1\|_H^2+6\alpha^{-3}\|r_3\|_{H_3}^2.
\end{split}
\tag{CG21}
\]

In particular

\[
\boxed{\|\Gamma^{-1}\|\le\max\{\alpha^{-1},6\alpha^{-3}\}.}
\tag{CG22}
\]

For completeness, a bounded self-adjoint operator bounded below by a positive multiple of the identity has closed range and trivial kernel; the orthogonal complement of its range is its kernel. It is therefore onto, so no finite-dimensional or compactness assumption is hidden in CG21–22.

The exact cubic Schur complement is also well defined:

\[
S=D_3-K^*V^{-1}K.
\]

Minimizing the full quadratic form over \(g\), or using the actual orthogonal projection onto \(A(H)\), gives

\[
\langle h,Sh\rangle
=\inf_gE|A(g)+Q(h)|^2
\ge\frac{\alpha^3}{6}\|h\|^2.
\tag{CG23}
\]

The linear covariance remains exactly \(V=\alpha I+\alpha^2C\); the cross block remains exactly CG13. The lower bound has not replaced either block by its Gaussian value.

## 6. Dense finite tests, a closed cubic prediction space, and scope

The density assertion in CG1 can be checked without a positive lower bound on \(\rho\). Truncate an arbitrary \(f\in L^2(\mu)\) to a bounded representative supported in one finite box containing \(\operatorname{supp}\rho\). The truncations converge in \(L^2(\mu)\). Each bounded truncation belongs to ordinary Lebesgue \(L^2\) on that box and admits smooth compactly supported approximations there. Their \(L^2(\mu)\) errors are at most \(\|\rho\|_\infty^{1/2}\) times their Lebesgue \(L^2\) errors. A diagonal choice proves density of \(\mathscr D\) in \(H\). Finite tensor spans of a dense subspace are dense in \(H^{\otimes3}\); applying the bounded symmetrization projection proves density of \(\mathscr D_3\) in \(H_3\).

The coefficient-to-feature map \(\mathcal F\) is bounded below by CG19. Its image is therefore a closed subspace of \(L^2\): a Cauchy sequence of images has a Cauchy sequence of coefficients, which converges in \(H\oplus H_3\), and boundedness of \(\mathcal F\) identifies the image limit. Since smooth finite-rank tensors are dense, this image is exactly the closure of finite smooth-test linear and normal-ordered cubic polynomials.

It is also the closure of finite smooth-test odd polynomials of degrees one and three in \(A\). On every finite family, raw cubics differ from CG5 by a linear polynomial with fixed coefficients, so the two finite spans agree. This equality of closed spans does not define an unnormal-ordered cubic integral for an arbitrary kernel in \(H_3\); such an integral can have unbounded internal contractions. The bounded coordinates are the complete-covariance normal-ordered ones.

For any fixed target \(X\in L^2\) on the same joint probability space, define \(b=\mathcal F^*X\in H\oplus H_3\). The unique coefficient pair for its projection onto this closed degree-one/three space is \(\Gamma^{-1}b\). Its explained variance is \(\langle b,\Gamma^{-1}b\rangle\). This uses only Hilbert-space projection after the feature space has been constructed; no complete posterior convergence is required.

Writing \(b=(b_1,b_3)\), the exact improvement over the complete continuous linear projection is

\[
\langle b,\Gamma^{-1}b\rangle-\langle b_1,V^{-1}b_1\rangle
=\left\langle b_3-K^*V^{-1}b_1,
 S^{-1}(b_3-K^*V^{-1}b_1)\right\rangle.
\tag{CG24}
\]

This formula does not prove that the residual source is nonzero for any actual critical law. It supplies the bounded, invertible continuous variational problem once the source is identified. A fixed smooth approximation to an optimal Hilbert coefficient is chosen after the law and \(\alpha\) are fixed. Its equivalence class is not evaluated directly at lattice sites.

A useful independent normalization check is available before involving any spin correlations. For the actual sparse mask of SL12, put \(q_a=a^{p/2}/c\). For fixed smooth coefficients,

\[
E_B\sum_{i\in B}q_a^2g(ai)^2\longrightarrow\alpha\|g\|_H^2,
\]
\[
E_B\sum_{S\in\binom B3}q_a^6h(aS)^2
\longrightarrow\frac{\alpha^3}{6}\|h\|_{H_3}^2.
\tag{CG25}
\]

The second relation uses three distinct mask labels and \(3!\) ordered versions of each unordered triple. Its bounded-test diagonal omission is an ordinary lower-dimensional Riemann-sum error. It verifies the coefficient normalization only. It does not settle the covariance quadrature when two triples overlap or identify all optimal finite-mask coefficients.

The continuous theorem is applied after the free outer-box limit and after selection of one actual same-law field/trace subsequence. Intensity, profile, support, and the law are fixed. The inverse estimate diverges as \(\alpha\downarrow0\); it is not a uniform positive-strength-to-zero estimate. To infer a complete microscopic degree-three projection limit still requires the source and Gram normal equations for fixed smooth trials, their shared-mask error bounds, a bad-mask argument, and the final ordered approximation by a dense family. Those tasks are not consequences of CG19 alone.

Neither a strict non-Gaussian amplitude, full boundary sigma-field recovery, an all-degree polynomial approximation, nor the original fixed-power conformal limit follows from this Gram construction.

## 7. Source and verification record

- Own SL, `work/sparse-plane-linear-observation.md`: 15,560 bytes / 263 lines, SHA-256 `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19`, blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`. SL12–14 supply the actual mask normalization and the independent Gaussian noise on the same field law. The whole file was independently reviewed previously; the exact bytes and the noise/normalization sections were reread here. No full likelihood or posterior convergence is imported.
- Own CP, `work/cubic-boundary-extension.md`, 28,859 bytes / 411 lines, SHA-256 `e89224c39a582d2e88160604b25efddcf5535b6d6d3e9e80b73e1e723e98d411`, blob `910a56868c377a7b703ca44ea9fa8c5c299e6457`, CP3 and the same-law trace paragraphs: the fixed-power/block normalization and inherited original point kernels are reused. Own AS, `work/analytic-four-point-shape.md`, 25,648 bytes / 478 lines, SHA-256 `10b95972f27d16601bd30eb6979bf45e7ea31ad06c600a574643f0c0fb172d39`, blob `07d7f877d516caddc64304a0c5ff2853f8e9c58a`, AS16, supplies original point-kernel convergence for every fixed degree on separated compact sets. These interfaces were independently reviewed earlier; their exact bytes and relevant statements and scope were rechecked here. The historical analytic/rotation proof chain is not newly recertified in this note.
- Frozen NK candidate, `audit-mixing/sparse-cubic-probe/normal-ordered-kernel-notes.md`, 21,197 bytes / 524 lines, SHA-256 `772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51`, blob `93dc5cace74b63ef73d407937f148d9cff052f6f`. Its finite repeated-label inequalities, four-cycle/six-cycle bounds, and regular normal-ordered operator were fully independently reviewed immediately before this task. This note uses the actual trace cumulant operator inputs stated in §§1–2; strong lattice kernel convergence is a separate interface.
- Frozen TC candidate, `audit-mixing/sparse-cubic-probe/top-degree-coercivity.md`, SHA-256 `946460d967d38fef26a5f2d2a1cb8bf0a7c2caf9bc9761a77ec48b1109dddf8e`, blob `0d4faac4f9abaabb042ddbfd07ad4f5507d2b107`, TC17–19. Its finite algebra motivates the same normal-ordering convention. The continuous lower bound CG19 is proved here by the independent-noise projection; the finite Ising coercivity theorem is not used to prove it.
- The Gaussian identities needed here are the finite Wick contractions derived in CG15–17 and their Hilbert completions. No Gaussian assumption on the critical trace, no Gaussian closure of Ising cumulants, and no conjectural reflection-sector estimate enters.

This scratch derivation was prepared independently after completing the SR nonauthor review. The complete-covariance convention and the unordered coefficient factor were coordinated with the separate W/D quadrature investigation; its unpublished estimates are not proof dependencies of this note.


## Publication note

The preceding mathematical text is the reviewed frozen author object with only its opening status changed. Historical scratch paths and hashes identify the inputs used during derivation. The same-batch [continuous Gram](continuous-noisy-cubic-gram.md), [both cross actions](linear-cubic-cross-quadrature.md), [Wick/fourth actions](wick-fourth-action.md) and [trial-score passage](sparse-trial-score-stability.md) retain separate hypotheses and complete reviews. The full microscopic variational synthesis remains a separate result. No original fixed-power existence, strict non-Gaussian amplitude or conformal covariance is asserted here.
