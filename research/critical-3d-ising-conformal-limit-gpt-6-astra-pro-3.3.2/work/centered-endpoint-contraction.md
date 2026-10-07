# A positive contraction on centered source-endpoint scores

Research date: 2026-10-07 UTC. Author: root, independent Ising unit 3.3.2, batch 17. Mathematical checkpoint: 24ec79bc14b0d014a86616548f0d9550ccb45df8. The companion flow branch first established the exact additive-endpoint identity and the negative direction of the unrestricted source-pair operator. The contraction below was then derived by root and independently reconstructed by that branch, including its completed \(L^2\) domain. It is not a claim of a renormalization-group contraction.

The main conclusion is an actual-model bound \(0\le T_f\le\tfrac12 I\) for a precisely defined orthogonal compression of the physical two-current contact operator. It includes the exact centered Gaussian scale score. The operator need not preserve that subspace before compression. A bounded inverse of \(I-T_f\) does not supply the missing equation identifying the true scale derivative. The original pure-power, full-sequence, non-Gaussian conformal-limit target remains open.

## 1. One original model and the pair probability

Initially take a finite free zero-field pair Ising ferromagnet with finite nonnegative couplings. The same definitions will pass to the prescribed critical free state on \(\mathbb Z^3\). Write \(G_{ab}=\langle\sigma_a\sigma_b\rangle\), and use a nonnegative source \(f\), normalized only by its actual variance:
\[
X=M_f=\sum_a f_a\sigma_a,\qquad
V_f=\langle X^2\rangle=1.
\tag{AC1}
\]
For the infinite state assume \(f\in\ell^1\), as holds for each fixed real Gaussian source scale. Define
\[
\pi_f(a,b)=f_af_bG_{ab},\qquad
\nu_f(a)=\sum_b\pi_f(a,b)=f_a(Gf)_a.
\tag{AC2}
\]
Both are probability measures. The ordered occurrences \(a,b\) are retained, including \(a=b\). Zero-\(G\) channels have zero mass and are removed before division. In a finite ferromagnet, \(G_{ab}=0\) means that \(a,b\) belong to distinct positive-coupling components: a positive path would otherwise give \(G_{ab}\ge\prod_{e\text{ on path}}\tanh J_e>0\) by GKS. Those components are independent. Any fourth cumulant with occurrences in two independent components is zero, so deleting these channels loses no term when denominators are canceled in AC12. In the prescribed critical cubic state every \(G_{ab}\) is positive.

Let
\[
D(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d),\qquad
p((a,b),(c,d))=\frac{D(a,b,c,d)}{2G_{ab}G_{cd}}.
\tag{AC3}
\]
Finite current switching identifies \(p\) with the probability that the two original pair-sourced components meet in their total. There is no added vacuum current. The complete four-occurrence convention and repeated-source formulas are those proved in the companion [native-dipole-translation.md](native-dipole-translation.md). In particular \(0\le p\le1\), and \(p\) is symmetric between its two pair arguments.

The spin ratio in AC3 suffices for all infinite-state operator statements. Fixed finite-spin expectations pass under the prescribed free exhaustion. Thus no interchange of a global current-connectivity event with weak convergence is required to define the kernel. The retained finite-source current result supplies the probabilistic interpretation separately.

On \(L^2(\pi_f)\) put
\[
(P_f\psi)(A)=\sum_B\pi_f(B)p(A,B)\psi(B).
\tag{AC4}
\]
Symmetry makes \(P_f\) self-adjoint. Since \(0\le p\le1\) and \(\pi_f\) has mass one,
\[
\|P_f\|_{\mathrm{HS}}^2=\sum_{A,B}\pi_f(A)\pi_f(B)p(A,B)^2
\le\sum_{A,B}\pi_f(A)\pi_f(B)p(A,B)=\delta_f,
\tag{AC5}
\]
where
\[
\delta_f=\frac{D(f,f,f,f)}2.
\]
In particular \(P_f\) is a bounded compact operator and \(\|P_f\|\le1\). Entrywise nonnegativity is not positive semidefiniteness: the companion native dipole proof gives a centered negative direction in this same \(L^2(\pi_f)\) for every actual Gaussian source.

## 2. The correct additive subspace and its domain

For a real \(r\in L^2(\nu_f)\) set
\[
(J_fr)(a,b)=r(a)+r(b).
\tag{AC6}
\]
First suppose \(r\) is bounded with finite support. Define
\[
Y=M_{fr},\qquad
A_r=\sum_a\nu_f(a)r(a)^2,\qquad
B_r=\langle Y^2\rangle,\qquad
C_r=\langle XY\rangle=\sum_a\nu_f(a)r(a).
\tag{AC7}
\]
The native covariance is positive semidefinite, hence \(B_r\ge0\). The nonnegative pair probability gives
\[
A_r-B_r=\frac12\sum_{a,b}\pi_f(a,b)(r(a)-r(b))^2\ge0.
\tag{AC8}
\]
Direct expansion also gives
\[
\|J_fr\|_{L^2(\pi_f)}^2=2A_r+2B_r,\qquad
\mathbb E_{\pi_f}J_fr=2C_r.
\tag{AC9}
\]
Thus
\[
2\|r\|_{L^2(\nu_f)}^2\le\|J_fr\|_{L^2(\pi_f)}^2
\le4\|r\|_{L^2(\nu_f)}^2.
\tag{AC10}
\]

These identities extend to all \(r\in L^2(\nu_f)\) without requiring \(fr\in\ell^1\). Truncate \(r\) on increasing finite sets and, if desired, in value. By AC8 applied to a difference, the corresponding spin sums are Cauchy in spin \(L^2\). Their limit defines \(Y=M_{fr}\). The covariance and pair expressions converge to AC7–AC10. Since \(X\) is bounded by \(\|f\|_1\), the additional product satisfies
\[
\mathbb E[X^2(Y_k-Y)^2]\le\|f\|_1^2\mathbb E[(Y_k-Y)^2]\longrightarrow0.
\]
Consequently \(\mathbb E[X^2Y_k^2]\to\mathbb E[X^2Y^2]\). No uniform-in-scale bound on \(\|f\|_1\), or hidden fourth-moment assumption on \(Y\), enters this fixed-source extension.

Let
\[
L_0^2(\nu_f)=\{r:\mathbb E_{\nu_f}r=0\},\qquad
\mathcal H_f=J_f L_0^2(\nu_f).
\tag{AC11}
\]
The lower bound in AC10 makes \(J_f\) injective with a bounded inverse on its range. That range is closed, and so is \(\mathcal H_f\). Every member of \(\mathcal H_f\) has \(\pi_f\)-mean zero. Let \(Q_f\) be the orthogonal projection of \(L^2(\pi_f)\) onto \(\mathcal H_f\).

The condition in AC11 is centering under the actual root marginal \(\nu_f\). Centering under the counting measure or under an arbitrarily normalized profile is not equivalent.

## 3. Exact compression and the uniform factor

For bounded finite probes, cancel the two pair-correlation denominators in AC3 and use symmetry of the four-linear form:
\[
\begin{aligned}
\langle J_fr,P_fJ_fs\rangle_{\pi_f}
&=\frac12\sum_{a,b,c,d}f_af_bf_cf_dD(a,b,c,d)
[r(a)+r(b)][s(c)+s(d)]\\
&=2D(f,f,fr,fs).
\end{aligned}
\tag{AC12}
\]
This is the additive-endpoint identity derived in the companion flow proof. Its infinite summation and completed-domain version follow first by finite support, then by the boundedness of \(P_f,J_f\) and the product limit in Section 2.

The retained Ding–Song–Sun Hessian inequality gives
\[
D(f,f,h,h)\ge0
\tag{AC13}
\]
for signed \(h\), because the two fixed sources \(f,f\) are nonnegative. The primary theorem and this precise contraction were proved and audited in [fourth-cumulant-matrix-and-field-comparison.md](fourth-cumulant-matrix-and-field-comparison.md); the present result does not count that old PSD statement as new.

The upper bound follows from a different, elementary identity. For \(r\in L_0^2(\nu_f)\), \(C_r=0\), so the ordinary cumulant formula yields
\[
D(f,f,fr,fr)=B_r-\mathbb E[X^2Y^2].
\tag{AC14}
\]
Combining AC8, AC9, AC12 and AC14 gives the exact nonnegative defect
\[
\boxed{
\frac12\|J_fr\|_{\pi_f}^2
-\langle J_fr,P_fJ_fr\rangle_{\pi_f}
=(A_r-B_r)+2\mathbb E[X^2Y^2]\ge0.
}
\tag{AC15}
\]
The first term is the pair Dirichlet expression in AC8. The second is an actual nonnegative spin moment. Both use the original state.

**Theorem 1.** The orthogonal compression
\[
T_f=Q_fP_f|_{\mathcal H_f}:\mathcal H_f\longrightarrow\mathcal H_f
\]
is self-adjoint and satisfies
\[
\boxed{0\le T_f\le\tfrac12 I_{\mathcal H_f}.}
\tag{AC16}
\]
The bound holds for every finite free zero-field ferromagnet and, under the stated \(\ell^1\) source hypothesis, the actual infinite critical state. It is uniform in the source scale and uses no power law, regular variation, or positive Binder anchor.

Self-adjointness and the two quadratic inequalities prove AC16. They do not say that \(P_f\mathcal H_f\subset\mathcal H_f\). Omitting \(Q_f\) would assert an unproved and unnecessary invariance.

Consequently every \(g\in\mathcal H_f\) has a unique compressed Poisson solution
\[
u=(I-T_f)^{-1}g=\sum_{j=0}^{\infty}T_f^jg,\qquad
\boxed{\|u\|_{\pi_f}\le2\|g\|_{\pi_f}.}
\tag{AC17}
\]
The series converges in norm; its tail after \(m\) terms is at most \(2^{1-m}\|g\|\). From AC5 one also has \(\|T_f\|\le\min\{\tfrac12,\sqrt{\delta_f}\}\), but no limiting assertion about \(\delta_f\) is made.

### Sharpness and strictness

On two independent spins take \(f=(1,1)/\sqrt2\) and \(r=(1,-1)\). Then \(A_r=B_r=1\), while \(XY=(\sigma_1^2-\sigma_2^2)/2=0\). The ratio in AC16 is exactly \(1/2\). Thus its constant cannot be lowered uniformly over all finite ferromagnets and sources.

For a fixed actual critical Gaussian source, \(f_a>0\) and \(G_{ab}>0\) for every pair. AC8 is then strictly positive for every nonconstant \(r\) in \(L^2(\nu_f)\). A nonzero centered \(r\) is nonconstant, so equality in the upper bound cannot occur on a nonzero vector. Compactness from AC5 implies that the norm at each fixed scale is strictly less than \(1/2\): a nonzero compact positive operator attains its norm at an eigenvector, which would otherwise contradict AC15. This supplies no uniform improvement below \(1/2\) as the source scale diverges.

## 4. The actual Gaussian scale score belongs to this space

In the prescribed critical free state set
\[
w_N(a)=e^{-|a|^2/(2N^2)},\qquad
V_N=\langle M_{w_N}^2\rangle,\qquad
f_N=w_N/\sqrt{V_N},\qquad N\ge1.
\]
With \(\tau=\log N\), define
\[
k_N=\tfrac12\partial_\tau\log V_N,\qquad
a_N(a)=|a|^2/N^2-k_N.
\tag{AC18}
\]
At each fixed scale, the absolutely convergent source and variance derivatives give
\[
\partial_\tau f_N=a_Nf_N,\qquad
\mathbb E_{\nu_{f_N}}a_N=0,\qquad
\partial_\tau\pi_{f_N}(a,b)=\pi_{f_N}(a,b)
[a_N(a)+a_N(b)].
\tag{AC19}
\]
The last expression is the exact logarithmic density score of the original pair law. No theta-sum approximation is used in its centering.

Every fixed-scale polynomial Gaussian moment is finite, so \(a_N\in L_0^2(\nu_{f_N})\) and
\[
s_N=J_{f_N}a_N\in\mathcal H_{f_N}.
\]
The uniform Gaussian radial-moment bound already retained in the pair-Palm and Gaussian-tail proofs also gives \(\sup_{N\ge1}\|s_N\|_{\pi_{f_N}}<\infty\). Its proof uses broadening of the source and the actual covariance bounds, not the unknown exponent. The contraction theorem itself only needs membership, not this uniform estimate.

Therefore AC16–AC17 apply to the real radial source score at every \(N\). The negative three-dipole test of the full operator is outside this additive subspace. It cannot be used to reject positivity for the actual centered endpoint score.

## 5. Why this is not yet a scale-convergence estimate

The four-mark physical kernel \(p\) in AC3 is independent of \(N\); its integrating measure changes with \(N\). Write
\[
\delta_N=\langle1,P_{f_N}1\rangle_{\pi_{f_N}}
=\frac{D(f_N,f_N,f_N,f_N)}2.
\]
Differentiating the absolutely convergent source sum, with the exact AC19 score, gives
\[
\boxed{
\partial_\tau\delta_N
=2\langle s_N,P_{f_N}1\rangle_{\pi_{f_N}}
=2\langle s_N,g_N\rangle_{\pi_{f_N}},
\qquad g_N=Q_{f_N}P_{f_N}1.
}
\tag{AC20}
\]
There is a further exact bound on this forcing. The space \(\operatorname{span}\{1\}\oplus\mathcal H_{f_N}\) lies in the full additive range of \(J_{f_N}\), since \(1=J_{f_N}(1/2)\). DSS positivity and AC12 therefore give the positive compressed block
\[
\begin{pmatrix}
\delta_N & g_N^*\\
g_N & T_{f_N}
\end{pmatrix}\ge0.
\tag{AC20a}
\]
Its two-dimensional quadratic restrictions imply
\[
|\langle h,g_N\rangle|^2
\le\delta_N\langle h,T_{f_N}h\rangle
\quad(h\in\mathcal H_{f_N}).
\]
Taking the supremum over unit \(h\), then using AC16 and AC20, yields
\[
\boxed{
\|g_N\|^2\le\delta_N/2,\qquad
|\partial_\tau\delta_N|^2
\le4\delta_N\langle s_N,T_{f_N}s_N\rangle
\le2\delta_N\|s_N\|^2.
}
\tag{AC20b}
\]
This consequence was suggested and independently checked in the current branch's full review. It is a further use of the same retained DSS positivity, not a new assumed correlation inequality. It gives bounded variation speed for \(\sqrt{\delta_N}\) wherever \(\delta_N>0\), rather than integrability on an infinite scale interval.

The compression \(T_{f_N}\) controls a quadratic form with two centered additive inputs. The actual derivative involves one such input and the constant input. The vector \(g_N\) is not bounded by a decaying quantity merely from AC16 or AC20b, since no decay of \(\delta_N\) is established. A bounded solution of \((I-T_{f_N})u=s_N\) exists, but no actual scale transition, telescoping identity, or integrable forcing is supplied by that algebraic equation.

A small finite calibration makes this distinction exact. Keep two independent spins and take the variance-one positive source
\[
f_\theta=(\cos\theta,\sin\theta),\qquad 0<\theta<\pi/2.
\]
Its centered derivative score is \(r_\theta=(-\tan\theta,\cot\theta)\). Direct calculation gives
\[
\delta_\theta=\cos^4\theta+\sin^4\theta,\qquad
\frac{d\delta_\theta}{d\theta}=-\sin4\theta,\qquad
\|T_{f_\theta}\|=2\cos^2\theta\sin^2\theta\le\tfrac12.
\tag{AC21}
\]
At \(\theta=\pi/8\), the compressed norm is \(1/4\), while the derivative is \(-1\). Letting \(\theta(\tau)=\pi/8+\epsilon\sin\tau\), with \(0<\epsilon<\pi/8\), gives smooth strictly positive source laws with uniformly bounded scores and the same compression bound, but a nonconvergent periodic fourth defect. This is a finite comparison of a proposed inference, not a counterexample for the prescribed fixed Gaussian source or the critical cubic model.

The full Gaussian MGF equation has every even spectator order with its original \(M_N(z)\) denominator. AC20 only treats the fourth-order coefficient, corresponding to the first nonzero spectator sector. The factor \(z^2/(2M_N(z))\) and the inverse-component factor \(2/3\) retained in the companion proof remain necessary. Higher sectors cannot be replaced by \(P_{f_N}\).

Finally, AC16 uses variance-normalized source probabilities. Scalar multiplication of an unnormalized source cancels from these probabilities. Thus the contraction does not itself determine the separate pure-power amplitude or the limit of
\[
\log V_{e^\tau}-(6-2\Delta_\sigma)\tau.
\]
The source shape and all-mesh covariance remain the original fixed ones; no rescaled alternative is being proposed as a solution.

## 6. Evidence and next estimate

The proof uses the original finite switching identity, the previously audited DSS fourth-cumulant slice positivity, ordinary covariance positivity, and exact cumulant algebra. The infinite-source extension is proved in Section 2. The sharpness and nonconvergence calibrations are exact two-spin calculations, not numerical regressions. No source-coupling monotonicity, arbitrary-field Loewner statement, or critical exponent is imported.

The flow branch independently reconstructed AC8–AC17 before this draft was written, including the \(L^2\) extension. A full final-file review is recorded separately. Source and artifact hashes establish which text was inspected, not a formal proof certificate.

The positive half-contraction sharpens the research decision: unrestricted pair-kernel positivity fails, while the correct centered endpoint compression has a uniform algebraic bound. The unresolved step is a real scale-evolution identity with a controlled forcing or signed primitive, preserving all spectator orders and the exact Gaussian normalization. Such an identity is not inferred from the existence of the compressed inverse.
