# Convex domination and polynomial moment control for local odd fields

Research note, 2026-10-06. The main application is the prescribed critical free nearest-neighbor Ising state on \(\mathbb Z^3\). The finite-volume comparison proved first holds on every finite zero-field ferromagnetic Ising graph. No critical exponent, mixing rate, or scaling limit is assumed.

This note improves the absolute Fourier–Walsh/GKS moment bound used in the local odd projection argument. An odd function is dominated in convex order by its positive linear coordinate-oscillation majorant. This replaces a local observable's potentially exponential sum of absolute Walsh coefficients weighted by inverse correlations by its sum of coordinate oscillations. For block majority the resulting moment bound has polynomial support-volume cost. It does not supply a quantitative current-IIC projection rate.

## 1. Finite-volume theorem

Let \(\mu\) be the Ising probability measure on a finite vertex set \(\Lambda\), with finite pair couplings \(J_{ij}\ge0\), and with zero external field. For a real spin function \(F\), define

\[
a_i(F)=\frac12\max_{\xi\in\{\pm1\}^{\Lambda\setminus\{i\}}}
|F(\xi,+1)-F(\xi,-1)|,
\qquad H_F(\sigma)=\sum_{i\in\Lambda}a_i(F)\sigma_i.
\tag{1.1}
\]

Thus \(a_i\) is one-half of the coordinate oscillation. For every pair of configurations,

\[
|F(\sigma)-F(\tau)|
\le\sum_i a_i(F)|\sigma_i-\tau_i|.
\tag{1.2}
\]

Write \(v_F=\operatorname{Var}_\mu H_F\).

**Odd-function convex comparison.** If \(F(-\sigma)=-F(\sigma)\), then, for every finite real convex function \(\Phi\),

\[
\boxed{\mathbb E_\mu\Phi(F)\le\mathbb E_\mu\Phi(H_F).}
\tag{1.3a}
\]

In particular, for every real \(s\),

\[
\boxed{
\mathbb E_\mu e^{sF}
\le\mathbb E_\mu e^{sH_F}
\le \exp(s^2v_F/2).
}
\tag{1.3}
\]

No coordinate monotonicity of \(F\) is required. In particular, the theorem applies to a signed spatial sum of local odd observables.

For an arbitrary real \(F\), without oddness, the related centered bound is

\[
\mathbb E_\mu e^{s(F-\mathbb E_\mu F)}
\le\left(\mathbb E_\mu e^{sH_F}\right)^2
\le\exp(s^2v_F).
\tag{1.4}
\]

The convex comparison and the first inequality in (1.3) use global spin-flip oddness. The proofs below handle arbitrary signs of the coefficients of \(F\).

## 2. Convex comparison by FKG, and an independent coupling proof

### 2.1 FKG proves convex order and exact even-moment domination

Put

\[
A=\frac{H_F+F}{2},\qquad B=\frac{H_F-F}{2}.
\]

By the coordinate bound (1.1), both \(A\) and \(B\) are increasing functions of the spins. They are also spin-flip odd. In particular, \(B\) and \(-B\) have the same law. FKG therefore gives, for every real \(u,v\),

\[
\begin{aligned}
\mu(A>u,B>v)
&\ge\mu(A>u)\mu(B>v)\\
&=\mu(A>u)\mu(-B>v)\\
&\ge\mu(A>u,-B>v).
\end{aligned}
\tag{2.0a}
\]

The last inequality uses the negative covariance of an increasing and a decreasing function, another direct form of FKG. The pairs \((A,B)\) and \((A,-B)\) have the same marginal laws.

For a smooth convex \(\Phi\), choose \(a_0,b_0\) below the ranges of \(A\) and of both \(B,-B\), respectively. The identity

\[
\begin{aligned}
\Phi(a+b)
={}&\Phi(a+b_0)+\Phi(a_0+b)-\Phi(a_0+b_0)\\
&+\int_{a_0}^{a}\int_{b_0}^{b}\Phi''(u+v)\,dv\,du
\end{aligned}
\]

shows, after taking expectations, that

\[
\begin{aligned}
&\mathbb E\Phi(A+B)-\mathbb E\Phi(A-B)\\
&\quad=\int_{a_0}^{a_1}\int_{b_0}^{b_1}
\Phi''(u+v)
[\mu(A>u,B>v)-\mu(A>u,-B>v)]\,dv\,du\ge0,
\end{aligned}
\tag{2.0b}
\]

where \(a_1,b_1\) are upper bounds for the same ranges. The single-marginal terms cancel. Since \(A+B=H_F\) and \(A-B=F\), this proves (1.3a) for smooth convex functions. Uniform approximation by smooth convex functions on the relevant compact interval proves it for every finite convex \(\Phi\).

For the moment application there is an even shorter independent verification. For every integer \(m\ge1\),

\[
\mathbb E H_F^{2m}-\mathbb E F^{2m}
=2\sum_{\substack{1\le j\le2m-1\\j\text{ odd}}}
\binom{2m}{j}\mathbb E[A^{2m-j}B^j]\ge0.
\tag{2.0c}
\]

Each exponent in the last expectation is odd. Both powered functions are increasing and spin-flip odd, so FKG bounds their product expectation below by the product of their zero means. Thus exact even-moment order follows directly, rather than being inferred from moment-generating-function order.

The exponential comparison in (1.3) also has a short direct FKG proof for \(s\ge0\):

\[
\mathbb E e^{sF}
=\mathbb E[e^{sA}e^{-sB}]
\le\mathbb E e^{sA}\,\mathbb E e^{-sB}
=\mathbb E e^{sA}\,\mathbb E e^{sB}
\le\mathbb E e^{sH_F}.
\tag{2.0d}
\]

Spin-flip symmetry covers negative \(s\). The FKG source and its Ising hypotheses are documented in Section 3.

### 2.2 A simultaneous heat-bath proof and the general centered extension

For a spin function \(W\), let \(\mu_{sW}\) denote the tilted probability measure with density proportional to \(e^{sW}\) with respect to \(\mu\). Fix \(s\ge0\). Set

\[
D_iF(\xi)=\frac{F(\xi,+1)-F(\xi,-1)}2,
\qquad |D_iF(\xi)|\le a_i(F).
\]

The one-site conditional probability under \(\mu_{sF}\) is

\[
\mu_{sF}(\sigma_i=+1\mid\sigma_{\Lambda\setminus\{i\}}=\xi)
=\frac{1+\tanh\!\left(\sum_{j\ne i}J_{ij}\xi_j+sD_iF(\xi)\right)}2.
\tag{2.1}
\]

This conditional formula is exact even if \(\mu_{sF}\) is not FKG. Ferromagnetism makes the original sum \(\sum J_{ij}\xi_j\) increasing in the outside configuration. Thus, whenever \(\xi^-\le\xi\le\xi^+\), the conditional probability in (2.1), or the analogous probability for \(\mu_{-sF}\), lies between the conditional probabilities of \(\mu_{-sH_F}\) at \(\xi^-\) and \(\mu_{sH_F}\) at \(\xi^+\).

Run four one-site heat-bath chains, one for each of

\[
\mu_{-sH_F},\quad\mu_{sF},\quad\mu_{-sF},\quad\mu_{sH_F},
\]

using a common site chosen uniformly from \(\Lambda\) and a common uniform random number. Start them so that the first configuration lies below both middle configurations and the last lies above both. The preceding conditional comparison preserves this ordering at every update. Each marginal chain is irreducible on its finite state space, since every site has positive update probability and all couplings and tilts are finite. A stationary joint law exists by averaging in time; its four marginal laws are the unique indicated Gibbs measures. Hence there is a simultaneous coupling with

\[
X^-\le X^F,X^{-F}\le X^+,
\tag{2.2}
\]

having the four respective marginal laws. No ordering between \(X^F\) and \(X^{-F}\), and no attractiveness of their own chains, is asserted or needed.

Equation (1.2) and this sandwich give

\[
\begin{aligned}
\mathbb E_{sF}F-\mathbb E_{-sF}F
&=\mathbb E[F(X^F)-F(X^{-F})]\\
&\le\sum_i a_i(F)\,\mathbb E|X_i^F-X_i^{-F}|\\
&\le\sum_i a_i(F)\,\mathbb E[X_i^+-X_i^-]\\
&=\mathbb E_{sH_F}H_F-\mathbb E_{-sH_F}H_F.
\end{aligned}
\tag{2.3}
\]

When \(F\) is odd, zero-field spin-flip symmetry gives

\[
\mathbb E_{-sF}F=-\mathbb E_{sF}F,
\qquad
\mathbb E_{-sH_F}H_F=-\mathbb E_{sH_F}H_F.
\]

Divide (2.3) by two and integrate from zero to \(s\). This proves

\[
\log\mathbb E e^{sF}\le\log\mathbb E e^{sH_F}.
\tag{2.4}
\]

Both moment-generating functions are even, so the inequality holds for all real \(s\). This proves the first half of (1.3).

For completeness, replacing the middle law \(\mu_{-sF}\) in the construction by the original \(\mu\) gives, for arbitrary \(F\),

\[
\mathbb E_{sF}F-\mathbb E F
\le2\mathbb E_{sH_F}H_F.
\]

Integration gives the first inequality of (1.4) for \(s\ge0\); application to \(-F\) gives negative \(s\).

The second halves of (1.3)–(1.4) need only the ordinary zero-field Ising pairing bound for the nonnegative linear source \(H_F\):

\[
\mathbb E H_F^{2m}\le(2m-1)!!\,v_F^m.
\tag{2.5}
\]

Expand its even moment-generating function and use
\((2m-1)!!/(2m)!=1/(2^m m!)\). The resulting series is \(\exp(s^2v_F/2)\). This is the already audited spin pairing input, not a pairing inequality for the nonlinear function \(F\).

## 3. Covariances and moments

There is also an elementary covariance comparison. If \(F,K\) are arbitrary real spin functions, then \(H_F\pm F\) and \(H_K\pm K\) are increasing coordinatewise, by (1.1). Apply FKG to the two pairs with opposite signs and add; then do the same with equal signs. The cross terms cancel, yielding

\[
\boxed{
|\operatorname{Cov}_\mu(F,K)|
\le\operatorname{Cov}_\mu(H_F,H_K)
=\sum_{i,j}a_i(F)a_j(K)\mathbb E_\mu[\sigma_i\sigma_j].
}
\tag{3.1}
\]

In particular,

\[
\operatorname{Var}_\mu F\le v_F.
\tag{3.2}
\]

The needed FKG statement is Proposition 1 of Fortuin–Kasteleyn–Ginibre, *Correlation Inequalities on Some Partially Ordered Sets*, Commun. Math. Phys. 22 (1971), 89–103, with the Ising verification in Section 3.1, pp. 98–99 ([primary paper](https://math.bme.hu/~balint/oktatas/perkolacio/percolation_papers/fortuin_kasteleyn_ginibre.pdf), DOI [10.1007/BF01651330](https://doi.org/10.1007/BF01651330)). Its assumptions and induction proof were inspected. For pair interactions its lattice condition requires \(J_{ij}\ge0\); it does not require the functions \(F,K\) themselves to be increasing, since FKG is applied only to the displayed increasing combinations.

For odd \(F\), (1.3) implies, by Chernoff's inequality,

\[
\mu(|F|\ge u)\le2\exp[-u^2/(2v_F)]
\qquad(u>0).
\tag{3.3}
\]

Tail integration gives, for every real \(p>0\),

\[
\boxed{
\mathbb E|F|^p
\le2(2v_F)^{p/2}\Gamma(1+p/2).
}
\tag{3.4}
\]

If \(v_F=0\), (3.2) and oddness give \(F=0\) almost surely, and the statements have the evident interpretation. For \(p=2m\), the convex comparison, or directly (2.0c), gives the sharper bound

\[
\boxed{\mathbb E F^{2m}\le\mathbb E H_F^{2m}
\le(2m-1)!!\,v_F^m.}
\tag{3.5}
\]

The moment-generating-function order in (1.3) does **not** by itself give coefficientwise even-moment order. Equation (3.5) instead uses the separate FKG proof of convex order or the explicit nonnegative expansion (2.0c). Equation (3.4) remains a valid tail-based bound for arbitrary real \(p>0\).

## 4. Passage to the free infinite state and weighted local fields

For a fixed finite-support spin function, apply the finite-volume theorem in free boxes containing its support and let the boxes grow. Both the nonlinear moment-generating function and the finitely supported linear-source covariance converge by local convergence of the free states. The inequalities therefore hold in the prescribed critical free state. This passage uses only finite-support tilts; no uniqueness assertion for a tilted infinite Gibbs specification is needed.

Let \(O\) be any fixed real local odd spin function. Define its coordinate oscillations and their sum by

\[
a_z(O)=\frac12\sup|O(\sigma_z=+1)-O(\sigma_z=-1)|,
\qquad A_O=\sum_z a_z(O)<\infty.
\tag{4.1}
\]

For finitely supported real weights \(w_x\), put

\[
F_w=\sum_x w_x\tau_xO.
\]

This function is globally odd, although the coefficients may have either sign. Its coordinate oscillation at \(y\) is at most

\[
c_y=\sum_z a_z(O)|w_{y-z}|.
\tag{4.2}
\]

The comparison theorem remains valid if the exact oscillations are replaced by these larger nonnegative bounds. Its linear majorant is

\[
H_c=\sum_z a_z(O)\sum_y|w_{y-z}|\sigma_y.
\]

Every inner sum is a lattice translate of \(\sum_y|w_y|\sigma_y\). Exact stationarity and the \(L^2\) triangle inequality therefore give

\[
\operatorname{Var}H_c
\le A_O^2\sum_{x,y}|w_x||w_y|G(x-y).
\tag{4.3}
\]

Consequently, for every real \(s\),

\[
\boxed{
\mathbb E\exp\!\left(s\sum_xw_x\tau_xO\right)
\le\exp\!\left[
\frac{s^2A_O^2}{2}\sum_{x,y}|w_x||w_y|G(x-y)
\right].
}
\tag{4.4}
\]

The support diameter of \(O\) does not enter this bound. Absolute summability extends it to Schwartz lattice weights: the local spin function \(O\) is bounded, so finite truncations of the weighted sum converge uniformly for each fixed mesh, and the corresponding linear covariance sums converge absolutely since \(0\le G\le1\).

The same convex-order argument applies to the linear majorant with coefficients \(c_y\), since these coefficients still make \(H_c\pm F_w\) increasing. Consequently there is also the exact even-moment bound

\[
\boxed{
\mathbb E\left|\sum_xw_x\tau_xO\right|^{2m}
\le(2m-1)!!\,A_O^{2m}
\left[\sum_{x,y}|w_x||w_y|G(x-y)\right]^m.
}
\tag{4.4a}
\]

Using the reference normalization \(b_N=V_\psi(N)^{-1/2}\) and

\[
Q_N^+(f)=b_N^2\sum_{x,y}|f(x/N)||f(y/N)|G(x-y),
\]

the common covariance bound gives, for every finite \(p\ge1\),

\[
\boxed{
\left\|b_N\sum_x\tau_xO\,f(x/N)\right\|_p
\le C_p A_O\,[Q_N^+(f)]^{1/2}
\le C_{p,s,\psi}A_O p_s(f),
}
\tag{4.5}
\]

uniformly for real \(N\ge2\). One may choose the middle constant from (3.4), or choose an even integer \(2m\ge p\) and use \(C_p=[(2m-1)!!]^{1/(2m)}\) by (4.4a). For \(p=2\), the constant is \(C_2=1\).

The theorem is uniform over varying local observables whenever their sums \(A_O\) are uniformly bounded. The observation is a moment and tightness statement, not a uniform IIC asymptotic statement.

## 5. Projection amplitudes and block majority

The fixed-local IIC theorem defines \(L(O)\) by

\[
\frac{\langle O\sigma_x\rangle}{G(x)}\longrightarrow L(O),
\]

and gives \(G(x-z)/G(x)\to1\) for every fixed \(z\). Apply (3.1) with \(K=\sigma_x\), divide by \(G(x)\), and pass to this limit. The result is

\[
\boxed{|L(O)|\le A_O.}
\tag{5.1}
\]

Thus the local spin-projection functional is bounded by this elementary oscillation seminorm. For the local residual \(O-L(O)\sigma_0\),

\[
A_{O-L(O)\sigma_0}\le A_O+|L(O)|\le2A_O.
\tag{5.2}
\]

All smeared local-spin projection moment and exponential-integrability conclusions can therefore be proved with this constant in place of the inverse-correlation Walsh constant. This does not replace the factorial-current uniform-integrability estimates used in the proof of the IIC projection itself. The cancellation of the spin covariance at large separation still comes from the fixed-local IIC theorem; (5.2) does not quantify that cancellation.

For majority on an odd cube \(B_R\) of volume \(m\), every coordinate can be pivotal, so

\[
A_{\operatorname{Maj}_{B_R}}=m.
\tag{5.3}
\]

The separately proved elementary amplitude bounds are \(1/m\le L(\operatorname{Maj}_{B_R})\le m\). Hence

\[
A_{\operatorname{Maj}_{B_R}/L(\operatorname{Maj}_{B_R})}
=\frac{m}{L(\operatorname{Maj}_{B_R})}\le m^2,
\]
\[
A_{\operatorname{Maj}_{B_R}/L(\operatorname{Maj}_{B_R})-\sigma_0}
\le m^2+1.
\tag{5.4}
\]

The resulting normalized field and residual moment constants are polynomial in the cube volume. This removes the exponential cost exhibited for the absolute Walsh/GKS coefficient method in [growing-block normalization](growing-block-normalization.md), Section 6. That earlier exponential calculation remains correct for its specified coefficient constant; it is not an intrinsic moment obstruction, and (4.4) now supplies an alternative estimate.

There remains a distinct support issue. For the linear cube average \(O_R=m^{-1}\sum_{z\in B_R}\sigma_z\), one has \(A_{O_R}=L(O_R)=1\), uniformly in every radius. Thus the strongest possible support-independent moment constants already hold for that family. Nevertheless the proved block theorem gives

\[
\|X_N(T_{R,N}\psi-\psi)\|_p
\asymp_{p,\psi}\min\{1,(R/N)^2\},
\qquad 1\le p<\infty.
\tag{5.5}
\]

Uniform Gaussian moment bounds and identical microscopic amplitudes therefore do not extend the local projection identity to a macroscopic block. The failure here is in the actual lattice and persists even after the exponential coefficient cost has been removed.

## 6. Research consequence and remaining estimate

The improved bound separates two questions that the earlier coefficient argument mixed together. Moments of a bounded local odd observable need not pay an exponential cost in its volume: coordinate oscillations and FKG convex comparison give the exact Gaussian even-moment envelope (4.4a) and the polynomial estimate (4.5). The independent finite-volume coupling proof also gives the exponential comparison and a centered nonodd extension. What remains unquantified is the rate at which the normalized far-field covariance approaches its spin projection as its support grows.

For a prescribed growing family \(O_N\), a useful next input would be a support-dependent covariance cancellation estimate strong enough to make

\[
b_N^2\sum_{x,y}f(x/N)f(y/N)
\operatorname{Cov}\left(\tau_xO_N-L(O_N)\sigma_x,
\tau_yO_N-L(O_N)\sigma_y\right)
\longrightarrow0
\]

in the intended microscopic relative-support regime. The present moment theorem would then upgrade that \(L^2\) information using polynomial constants, provided the error rate compensates those constants. It does not provide the covariance cancellation rate itself. At radius comparable with \(N\), even linear averaging instead requires retaining the macroscopic convolution in the state map, by (5.5).

No regular-variation theorem, fixed pure-power amplitude, full-sequence spin-field limit, or conformal invariance is asserted here.
