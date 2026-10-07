# A native obstruction to positive dipole-translation kernels

Research date: 2026-10-07 UTC. Author: flow branch, independent Ising unit 3.3.2, batch 17. Root's remote mathematical checkpoint is `24ec79bc14b0d014a86616548f0d9550ccb45df8`. Existing repository files are read-only. This manuscript is an analytical scratch proof awaiting independent reconstruction.

The model in every theorem is the prescribed infinite-volume free-box, zero-field, nearest-neighbor Ising state on \(\mathbb Z^3\), with unit coupling and \(\beta=\beta_c\). The argument does not change that microscopic state. The original fixed pure-power, full-sequence, non-Gaussian conformal-field proposition remains open.

## 1. The proposed mechanism and the result

The actual pair-Palm scale equation retains a bounded interaction observable under one pair-sourced current and the complete even spectator law. At spectator order two, its conditional expectation is the contact probability of two pair-sourced currents. A possible way to control the remaining source-position response would be to translate one source block relative to the other, then use a nonnegative Fourier spectrum or a positive self-adjoint semigroup representation for that interaction kernel.

The required positive definiteness fails in the actual model already for two copies of one fixed dipole. More precisely, put

\[
q_L=G(Le_1),\qquad
\mathcal K_L(z)
=-\kappa_4(\sigma_0,\sigma_{Le_1},\sigma_z,\sigma_{z+Le_1}),
\qquad L\in\mathbb N.
\tag{DT1}
\]

The kernel is real, even, translation invariant in its block displacement, and nonnegative at every displacement. Let \(h=Le_1\), and set

\[
c_L=2q_L^2,\qquad d_L=\mathcal K_L(2h).
\]

Then

\[
\boxed{
\mathcal K_L(0)=\mathcal K_L(h)=c_L>0,\qquad
0\le d_L\le2q_{2L}^2<c_L.
}
\tag{DT2}
\]

Consequently its matrix at three translated dipoles has the explicit negative direction

\[
\mathsf A_L
=
\begin{pmatrix}
c_L&c_L&d_L\\
c_L&c_L&c_L\\
d_L&c_L&c_L
\end{pmatrix},
\qquad
(1,-2,1)\mathsf A_L(1,-2,1)^T
=2(d_L-c_L)<0,
\tag{DT3}
\]

and

\[
\boxed{\det\mathsf A_L=-c_L(c_L-d_L)^2<0.}
\tag{DT4}
\]

Thus \(\mathcal K_L\) is not a positive-definite function on the translation group \(\mathbb Z^3\), even after division by the actual positive source normalizer \(2q_L^2\). The same conclusion holds for the physical pair-current contact kernel and its four-label pair-Palm observable.

The obstruction is not confined to a fixed microscopic dipole. For every \(\vartheta\in(1/2,1)\), there are arbitrarily large dyadic integers \(L\) for which

\[
\frac{q_{2L}}{q_L}\le\vartheta.
\tag{DT5}
\]

At those scales the normalized quadratic form in DT3 is at most \(-2(1-\vartheta^2)\). This is a nonvanishing obstruction for resolved dipoles and translations of the same order \(L\). It is not a conclusion about a Gaussian integral over all internal displacements or a limiting continuum contact term.

## 2. Critical axial strictness without an exponent

The native inputs are positivity \(q_n>0\), an axial positive spectral representation, and the infrared decay \(q_n\le C/(1+n)\). Positivity can be checked by retaining only the length-\(n\) nearest-neighbor path: GKS gives \(q_n\ge(\tanh\beta_c)^n>0\). None assumes an exponent, regular variation, or the claimed scaling limit.

For clarity, the axial spectral input at the critical point can be obtained in two equivalent ways. The positive transfer-matrix construction gives a probability measure \(\nu\) on \([0,1]\) such that

\[
q_n=\int_{[0,1]}t^n\,d\nu(t),\qquad n=0,1,\ldots,\quad q_0=1.
\tag{DT6}
\]

Only the transverse delta-vector specialization is used. Alternatively, apply the subcritical axial representation, use monotone continuity of the prescribed free two-point state, and take a weakly convergent subsequence of the probability measures on the compact interval \([0,1]\). Here the needed left continuity has a direct elementary proof. For any exhaustion by finite free boxes \(\Lambda_k\), GKS domain monotonicity and finite-volume analyticity give

\[
\begin{aligned}
\sup_{\beta<\beta_c}G^{{\rm f}}_\beta(0,x)
&=\sup_{\beta<\beta_c}\sup_kG^{{\rm f}}_{\Lambda_k,\beta}(0,x)\\
&=\sup_k\sup_{\beta<\beta_c}G^{{\rm f}}_{\Lambda_k,\beta}(0,x)
=\sup_kG^{{\rm f}}_{\Lambda_k,\beta_c}(0,x)
=G^{{\rm f}}_{\beta_c}(0,x).
\end{aligned}
\tag{DT6a}
\]

Thus the polynomial moments converge to \(q_n\), and the limiting measure gives DT6 for exactly the prescribed critical free state. This second passage allows an atom at \(t=0\); it does not lose mass by using the noncompact variable \(-\log t\). DT6a was supplied as an independent simplification during the sequence branch's review; no equality with another critical-state prescription is required.

Since \(q_n\to0\), bounded convergence gives \(\nu(\{1\})=0\). Positivity of \(q_L\) implies positive \(\nu\)-mass in \((0,1)\). Therefore

\[
\boxed{
q_L-q_{2L}
=\int_{(0,1)}t^L(1-t^L)\,d\nu(t)>0
\quad(L\ge1).
}
\tag{DT7}
\]

This is the strictness needed in DT2. There is no asserted numerical lower bound uniform in \(L\).

For DT5, suppose instead that \(q_{2L}>\vartheta q_L\) at every sufficiently large dyadic \(L\). Iteration from one such \(L_0\) would give

\[
q_{2^jL_0}>\vartheta^j q_{L_0},
\]

whereas the infrared bound gives \(q_{2^jL_0}\le C2^{-j}/L_0\). These inequalities are incompatible as \(j\to\infty\), because \(2\vartheta>1\). Thus there are infinitely many dyadic exceptions, establishing DT5. This uses only the upper infrared power; no lower critical exponent is imported.

## 3. Four-point sign, repeated marks, and the exact normalizer

For an ordered list of four marks, write

\[
\mathcal K(a,b,c,d)
=G(a-b)G(c-d)+G(a-c)G(b-d)+G(a-d)G(b-c)
-\langle\sigma_a\sigma_b\sigma_c\sigma_d\rangle.
\tag{DT8}
\]

The current switching identity on a finite free graph gives

\[
\mathcal K(a,b,c,d)
=2G(a-b)G(c-d)\,
\mathbb P^{\{a\}\triangle\{b\},\,\{c\}\triangle\{d\}}
(a\leftrightarrow c\text{ in the original two-current total}).
\tag{DT9}
\]

Every current has its original integer factorial weight, and each current is normalized by its own source partition function. No extra vacuum is added. For distinct marks, DT9 follows by splitting the source-even total configurations according to their pairing components and applying the finite switching bijection. The signed cumulant receives twice the all-four-connected mass. Permuting the pairing in this same identity gives

\[
0\le\mathcal K(a,b,c,d)
\le2\min\{G(a-b)G(c-d),G(a-c)G(b-d),G(a-d)G(b-c)\}.
\tag{DT10}
\]

These finite spin inequalities pass directly to the specified free-state correlations. Thus DT10 needs no weak-continuity assertion for an infinite connectivity event. The interpretation of DT9 in the retained infinite current laws uses the fixed finite-source passage already established in this unit; its bounded four-mark spin ratio is sufficient for every numerical kernel identity here.

Repeated marks in DT8 are literal spin occurrences. In particular, \(\sigma_x^2=1\) gives

\[
\mathcal K(a,b,a,b)=2G(a-b)^2,\qquad
\mathcal K(a,b,b,c)=2G(a-b)G(b-c).
\tag{DT11}
\]

They also agree with the current picture: if both pairs coincide or share an endpoint, their source-connecting components necessarily meet. Their source sets are reduced modulo two, while the four occurrences remain in the record.

Apply DT11 to \((0,h,0,h)\) and \((0,h,h,2h)\). It gives the first two entries in DT2. For \((0,h,2h,3h)\), use the alternative pairing \((0,2h),(h,3h)\) in DT10 to get \(d_L\le2q_{2L}^2\). Strictness follows from DT7.

There is a second way to check the strict sign independently of the sharp pairing bound. GKS gives

\[
\langle\sigma_0\sigma_h\sigma_{2h}\sigma_{3h}\rangle\ge q_L^2.
\]

Substitution into DT8 shows

\[
d_L\le q_{2L}^2+q_Lq_{3L}<2q_L^2,
\tag{DT12}
\]

since the spectral representation gives \(q_{3L}\le q_{2L}<q_L\). This proves the negative direction using only the elementary GKS product comparison and the spectral input. DT10 gives the stronger normalized gap used in DT5.

The matrix calculation can also be checked directly. The antisymmetric vector \((1,0,-1)\) has eigenvalue \(c_L-d_L>0\). The other two eigenvalues are

\[
\lambda_\pm
=\frac{2c_L+d_L\pm\sqrt{d_L^2+8c_L^2}}2.
\tag{DT13}
\]

Because \(d_L<c_L\), \(\lambda_-<0<\lambda_+\). Their product with \(c_L-d_L\) gives DT4. The simpler vector in DT3 has norm squared six, so

\[
\lambda_-(\mathsf A_L/c_L)
\le-\frac{1-d_L/c_L}{3}.
\tag{DT14}
\]

For example, \(\vartheta=3/4\) in DT5 gives an infinite scale sequence with this normalized eigenvalue at most \(-7/48\).

## 4. Embedding in the actual pair-Palm probability

Use the original variance-one Gaussian source \(f_N=w_N/\sqrt{V_N}\), with

\[
w_N(x)=e^{-|x|^2/(2N^2)},\qquad
M_N(z)=\langle e^{zf_N\cdot\sigma}\rangle.
\]

In the retained probability \(\Pi_{N,z}\), the first ordered pair has law \(f_N(a)f_N(b)G(a-b)\). The independent even spectator list has its full Taylor denominator \(M_N(z)\). Conditional on spectator order \(\ell=2\), its ordered pair has precisely the same normalized pair law, because \(\langle(f_N\cdot\sigma)^2\rangle=1\). The unconditional mass of this sector is

\[
\boxed{\Pi_{N,z}(\ell=2)=\frac{z^2}{2M_N(z)}.}
\tag{DT15}
\]

The current laws in this sector are exactly those in DT9. For the unwired original root component, let \(K_a\) count the other three occurrences in the component of \(a\). It is one if the two pair components do not meet and three if they do. Consequently

\[
1-\frac1{K_a}
=\frac23\,\mathbf1_{\{a\leftrightarrow c\}},
\qquad
\mathbb E\!\left[1-\frac1{K_a}\,\middle|\,a,b,c,d\right]
=\frac{\mathcal K(a,b,c,d)}{3G(a-b)G(c-d)}.
\tag{DT16}
\]

The formula covers coincident or shared pair endpoints and preserves all four occurrence labels.

For two translated \(L\)-dipoles the physical contact probability is \(\mathcal K_L(z)/(2q_L^2)\), while the pair-Palm observable has conditional expectation \(\mathcal K_L(z)/(3q_L^2)\). Both denominators are positive and independent of block displacement. Thus both kernels inherit DT3–DT4. The four-label obstruction is present in the actual pair-Palm construction, without replacing its source normalization.

Multiplication by the original positive sector mass DT15 cannot change the sign of this resolved-kernel matrix. This is not an assertion that its negative vector survives the complete source-position sum. The Gaussian pair law sums over all internal dipoles, including the diagonal pair, and over all relative translations; the full Taylor law also contains every higher even spectator order. In particular the coefficients \((1,-2,1)\) are a signed block-translation test, not the original radial score \(a_N(u)\).

The actual scale derivative remains

\[
\partial_{\log N}\log M_N(z)
=-z^2\operatorname{Cov}_{\Pi_{N,z}}
\!\left(a_N(u),1-\frac1{K_u}\right).
\tag{DT17}
\]

This is the retained exact unwired equation, with \(a_N(u)=|u|^2/N^2-\frac12\partial_{\log N}\log V_N\) centered under the actual linear pair law. The present result rejects a positive-definiteness assertion for its conditional four-label translation kernels. It does not assign a sign or a decay rate to the fully averaged covariance in DT17.

### The original Gaussian pair weights retain a negative operator direction

There is also an operator statement with the complete Gaussian pair weights retained. On the countable space of ordered source pairs \(X=(a,b)\), write

\[
\pi_N(X)=f_N(a)f_N(b)G(a-b),\qquad
\mathsf P(X,Y)=
\frac{\mathcal K(a,b,c,d)}{2G(a-b)G(c-d)}
\quad(Y=(c,d)).
\tag{DT17a}
\]

The kernel is symmetric and lies in \([0,1]\). It defines a bounded self-adjoint integral operator on \(L^2(\pi_N)\); for example its Hilbert–Schmidt norm is at most one. For the three pairs \(X_i=(ih,(i+1)h)\), \(i=0,1,2\), all probabilities \(\pi_i=\pi_N(X_i)\) are strictly positive. Define

\[
\psi(X_i)=\frac{v_i}{\pi_i},\qquad
v=(1,-2,1),\qquad
\psi(X)=0\text{ at every other ordered pair}.
\tag{DT17b}
\]

It has exactly zero mean under the actual pair law, and finite squared norm \(\sum_i v_i^2/\pi_i\). Direct cancellation of the same pair weights gives

\[
\boxed{
\mathbb E_{\pi_N}\psi=0,\qquad
\langle\psi,\mathsf P\psi\rangle_{L^2(\pi_N)}
=\sum_{i,j}v_i v_j\frac{\mathsf A_L(i,j)}{c_L}
=2(d_L/c_L-1)<0.
}
\tag{DT17c}
\]

This holds for every fixed real Gaussian width \(N>0\) and integer dipole length \(L\ge1\). Symmetrizing \(\psi(a,b)\) in the pair orientation preserves its mean and its quadratic form, because \(\mathsf P\) is separately invariant under reversing each pair. The negative direction therefore does not come from the arbitrary ordering convention.

Under the full probability \(\Pi_{N,z}\), multiply DT17c by the actual order-two spectator mass \(z^2/(2M_N(z))\) and by \(2/3\) from DT16. Thus

\[
\mathbb E_{\Pi_{N,z}}
\!\left[
\psi(U,V)\psi(q_1,q_2)\Big(1-\frac1{K_U}\Big);
\ell=2
\right]
=\frac{z^2}{3M_N(z)}\,2(d_L/c_L-1)<0.
\tag{DT17d}
\]

Every current and source denominator remains the original one. The squared norm of \(\psi\) can increase with \(N\) and \(L\). Neither DT17c nor DT17d supplies a scale-uniform negative eigenvalue for this weighted operator, or a negative contribution of comparable size to the particular radial covariance.

## 5. A physical bond observable exceeds its Gaussian comparison

Let \((\varphi_x)\) be a centered Gaussian field with covariance \(G(x-y)\). Existence follows from positive definiteness of the actual spin covariance; this Gaussian field is a comparison law only. Define the two stationary bilinear fields

\[
B_x=\sigma_x\sigma_{x+h},\qquad
B_x^{\rm G}=\varphi_x\varphi_{x+h}.
\]

Both means are \(q_L\). Wick's identity and DT8 give exactly

\[
\operatorname{Cov}(B_0^{\rm G},B_z^{\rm G})
-\operatorname{Cov}(B_0,B_z)
=\mathcal K_L(z).
\tag{DT18}
\]

Thus both terms on the left are genuine positive-definite covariance kernels, but their entrywise nonnegative difference is not positive definite. In particular, for

\[
F_L=B_0-2B_h+B_{2h},\qquad
F_L^{\rm G}=B_0^{\rm G}-2B_h^{\rm G}+B_{2h}^{\rm G},
\]

the coefficients sum to zero and DT3 yields

\[
\boxed{
\operatorname{Var}(F_L)-\operatorname{Var}(F_L^{\rm G})
=2(c_L-d_L)
\ge4(q_L^2-q_{2L}^2)>0.
}
\tag{DT19}
\]

At the infinitely many scales in DT5, the variance excess divided by \(2q_L^2\) is at least \(2(1-\vartheta^2)\). No claim of convergence for either normalized variance is made.

This identifies the exact obstruction to the possible Gaussian-domination repair: linear-spin covariance positivity and the entrywise Lebowitz inequality do not give a covariance order for these quadratic observables. The latter order would be needed for a Fourier-positive kernel of the form DT18.

### Compatibility with fourth-cumulant slice positivity

The new peer manuscript `two-source-deletion-stability.md` was read in full from the exact archived source supplied by root. Write \(M_a=\sum_xa_x\sigma_x\). Its first section derives from Ding–Song–Sun that, for fixed nonnegative \(a,b\), the matrix

\[
T(a,b)_{xy}=-\kappa_4(M_a,M_b,\sigma_x,\sigma_y)
\]

is positive semidefinite. This statement fixes the first two source slots and varies the last two linearly. It does not assert positive semidefiniteness on a space of pairs of sources.

The matrix in DT3 has entries

\[
-\kappa_4(\sigma_{ih},\sigma_{(i+1)h},
          \sigma_{jh},\sigma_{(j+1)h}),\qquad i,j=0,1,2.
\]

Here all four slots change with the two block indices. This is a matrix on translated source pairs, and is outside the fixed-slice assertion. It obeys the applicable scalar and positive-cone bounds while violating the stronger matrix claim. There is no contradiction with DSS or with the peer's fourth-source Hölder estimate.

The peer explicitly gives a different full-tensor obstruction on a single-edge model for a matrix of source squares. The present certificate concerns translated mixed dipoles inside the original homogeneous critical \(\mathbb Z^3\) state. Its proof was obtained independently before that peer comparison was read; the peer warning is retained as the closely related boundary. No newly proved DSS inequality is claimed in this manuscript.

There is a useful exact positive subspace in the Gaussian-weighted operator from DT17a. Define the symmetric multilinear form

\[
\mathcal D(f_1,f_2,f_3,f_4)
=-\kappa_4\!\left(\sum_xf_1(x)\sigma_x,\ldots,
                  \sum_xf_4(x)\sigma_x\right),
\]

and let \(Jr(a,b)=r(a)+r(b)\). For finite-support real \(r,s\), cancellation of the four source weights and the two pair denominators in DT17a gives

\[
\boxed{
\langle Jr,\mathsf P Js\rangle_{L^2(\pi_N)}
=2\,\mathcal D(f_N,f_N,r f_N,s f_N).
}
\tag{DT19a}
\]

There are four equal terms in the expansion of \((r(a)+r(b))(s(c)+s(d))\); the factor \(1/2\) in DT17a leaves the coefficient two. Fixed-slice positivity implies that DT19a is nonnegative when \(s=r\). Thus \(\mathsf P\) is positive as a quadratic form on this additive endpoint subspace, despite the full-space obstruction DT17c.

To check the hypothesis directly, on any finite graph the DSS inequality says that \(t\mapsto\operatorname{Cov}_{t v}(\sigma_a,\sigma_b)\) has a maximum at zero for every signed field direction \(v\). Differentiating the finite analytic log partition twice gives

\[
\mathcal D(e_a,e_b,v,v)\ge0.
\]

Contraction against the nonnegative first two sources proves the fixed-slice assertion used in DT19a. Fixed-source free exhaustion and then the absolutely convergent Gaussian sums pass it to the present state. The primary DSS proof and both limiting differentiations needed for its scalar corollary were freshly read; no arbitrary signed-field Loewner ordering is used.

The original radial \(a_N\) is allowed in DT19a by Gaussian summability. The additive pair score \(Ja_N\) has zero \(\pi_N\)-mean, by the exact variance centering. It therefore belongs to this protected subspace. The negative \(\psi\) in DT17b cannot belong to it as an \(L^2(\pi_N)\) equivalence class.

For orientation, if \(B_N=\mathcal D(f_N,f_N,f_N,f_N)\), exact differentiation gives

\[
\partial_{\log N}B_N
=4\mathcal D(a_Nf_N,f_N,f_N,f_N).
\]

Cauchy–Schwarz for the positive form restricted to the span of \(Ja_N\) and \(1=J(1/2)\) yields

\[
|\partial_{\log N}B_N|^2
\le16 B_N\,\mathcal D(f_N,f_N,a_Nf_N,a_Nf_N).
\tag{DT19b}
\]

This is a consistency consequence of the retained slice theorem, not a new integrable drift estimate. In particular, positive definiteness on this subspace gives no sign to its off-diagonal pairing of \(Ja_N\) with the constant function. A specialized radial mechanism remains possible and still needs its own estimate.

## 6. Failure of a nonnegative spectral heat representation

Restrict the normalized kernel to the dipole direction:

\[
p_L(j)=\frac{\mathcal K_L(jh)}{c_L},\qquad j\in\mathbb Z.
\]

Then \(0\le p_L\le1\), \(p_L(-j)=p_L(j)\), \(p_L(0)=p_L(1)=1\), and \(p_L(2)=r_L:=d_L/c_L<1\).

Let \(S_t\) be the continuous-time nearest-neighbor walk on \(\mathbb Z\), jumping at rate one in each direction, and set

\[
\mathcal H_L(t)=\mathbb E\,p_L(S_t).
\tag{DT20}
\]

This auxiliary walk averages translations of the same physical source dipole. It changes neither Ising couplings nor temperature. Its bounded generator is \(\Delta f(j)=f(j+1)+f(j-1)-2f(j)\), so the semigroup Taylor expansion is valid on bounded functions at \(t=0\). It gives

\[
\mathcal H_L(0)=1,\qquad
\mathcal H_L'(0)=\Delta p_L(0)=0,
\]

\[
\boxed{
\mathcal H_L''(0)
=\Delta^2p_L(0)
=2(r_L-1)<0.
}
\tag{DT21}
\]

Therefore this actual interaction average has no representation

\[
\mathcal H_L(t)=\int_{[0,\infty)}e^{-t\lambda}\,d\rho_L(\lambda)
\quad(t\ge0)
\tag{DT22}
\]

with a nonnegative finite measure \(\rho_L\). Such a representation is convex on \(t>0\), and its midpoint inequality extends to \(t=0\) by continuity, contradicting DT21. Equivalently, it cannot have the form \(\langle v,e^{-tA}v\rangle\) for a nonnegative self-adjoint operator \(A\).

The negative curvature is bounded away from zero on the normalized large-scale sequence in DT5. Complete monotonicity is the rejected property. DT21 is compatible with \(\mathcal H_L\) decreasing over an interval, and does not disprove ordinary monotonicity of every translated-current average.

## 7. What this resolves and what it leaves

The independent pair and spectator positions in \(\Pi_{N,z}\) genuinely permit an exploration by relative block translations. The conditional interaction after the currents are drawn does not inherit a nonnegative Fourier spectrum from that independence. DT3 is an exact counterexample inside the original state, and DT16 places it in the first nonzero spectator sector of the native flow. DT17c retains the original Gaussian pair measure and an exactly centered negative test. DT19 and DT21 give two further useful failures of proposed stronger inputs. The additive endpoint subspace DT19a remains positive by the retained DSS theorem, so this obstruction has not invalidated every possible radial construction.

This is different from the retained Gaussian-convolution counterexample. That construction varies a positive sparse source cloud and compares normalized scalar fourth deficits before and after convolution. The present construction fixes one source dipole at each \(L\), uses its exact conditional pair-current contact kernel under translation, and produces a negative finite matrix. Neither result decides eventual monotonicity along the original single Gaussian source.

There is a crucial remaining integration issue. DT2 uses coincident marks at displacement zero and a shared endpoint at displacement \(h\). These are legitimate occurrence configurations and are indispensable to this short certificate. Under the complete smooth Gaussian source sum their relative mass can be small. The normalized large-\(L\) certificate is therefore a statement about resolved source configurations, not a lower bound on their contribution to a smooth macroscopic integral. Removing coincident marks or obtaining a nonvanishing negative contribution for the particular radial Gaussian score would require another argument. This limitation is compatible with DT17c: that operator witness already uses the complete Gaussian pair weights but may have a large norm and is not the radial score.

The complete Gaussian center identity from the earlier batch already controls translation of the whole source list. It is not counted as new here. No current estimate, selected-vacuum replacement, or far-event normalization is changed. A comparison that preserves the entire selected base still gives no decay for its source-position covariance.

The remaining original estimate is a cancellation or integrable bound under the complete native source weights in DT17, together with the separate centered variance primitive required for one fixed pure-power amplitude. Full mixed-test uniqueness, persistence of non-Gaussianity, and the final OS and Möbius requirements are still open.

## 8. Source and verification record

The repository guide, own `ENTRY.md`, own full `input/problem.md`, and the current sixteenth-batch status were read. The forbidden repository file was not opened. The full own manuscripts `pair-palm-signed-flow.md`, `mixing-normalization-interface.md`, and `native-gaussian-convolution-obstruction.md` were read. The common-center proof was inspected to prevent overlap; no new center-separation theorem is claimed.

The newly archived peer `two-source-deletion-stability.md` was read completely for the compatibility check in §5. Its reported finite checker was not run or certified by this branch. No deletion or FK coupling theorem from that manuscript is a premise of DT1–DT22.

The first primary source is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4). Fresh reading covered the complete current definitions and switching identity in §3.1, the four-point representation in §3.2 through (3.14), Proposition 5.1 and its surrounding reflection comparison, Proposition 5.3 and the complete transfer-matrix derivation in Appendix A.3, the critical continuity statement in Proposition 5.2 and the proof of Theorem 5.6, and the real-space infrared deduction (5.36)–(5.37). Only the transverse delta specialization of the spectral representation is used. The source's four-dimensional triviality theorem and dimension-specific current-mixing estimates are not premises. The retained unit had already corrected printed prefactor issues in the sliding-bound proof; this note uses the stated native infrared conclusion and does not import the printed (5.35) as an independent exact formula.

The second primary source is Ding–Song–Sun, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3), Theorem 1.1 and Corollary 1.3. Fresh reading covered the complete induction proof in §2 including Lemma 2.1, and both derivations of Corollary 1.3 in §3. Its two induction steps respectively remove an increment or a pinned vertex; FKG supplies the nonnegative conditional coefficients. In the elementary lemma the simultaneous rational bounds follow after the symmetry \((a,b,d)\mapsto(-b,-a,-d)\) from \((a+b)d+(2+a-b)d^2\ge0\). The scalar covariance maximum, followed by its zero-field Hessian, is the only adopted input. The high-temperature spatial-mixing corollary is not a premise at criticality.

The finite matrix, its negative vector, the direct GKS sign check, the physical bond comparison, the macroscopic dyadic subsequence, the exact four-label Palm factor, and the translation-walk curvature are derived here. No mathematical executable, Ising simulation, finite-current enumeration, or numerical evaluation of critical moments was used. Byte and source-identity records are metadata only. Independent reconstruction is requested before adoption.
