# Fourth contact response without a residual-tail premise

Batch 11, 2026-10-07 UTC / 2026-10-08 Asia/Shanghai. Author: root. Status: complete candidate proof, awaiting independent review. The actual state, finite conditional block construction and physical outgoing source convention are exactly those of [nonlinear-contact-response.md](nonlinear-contact-response.md) (NC). The new input is the fixed-even-local moment theorem EM11/EM24 in [even-moment-response.md](even-moment-response.md).

The conclusion is an unconditional comparison of fourth derivatives at zero tilt in the prescribed critical free Ising state. It does not prove square uniform integrability of the raw bond field or its conditional mean, and it does not assert that either individual fourth response has a limit. The general sufficient condition NC27 remains correct; the actual new moment input makes that sufficient premise unnecessary for this particular comparison.

## 1. Statement and the retained physical experiment

Let \(h_1,\ldots,h_4\) be fixed real Schwartz vector tests. Use the same symmetric trace-free field and its exact bond realization:

\[
X_N(h)=N^{-3/2}\sum_x h(x/N)\cdot Q(x),\qquad
g_{N,j}(x)=\frac{N^{-3/2}}2
 \big[(Ph)_j(x/N)+(Ph)_j((x+e_j)/N)\big].
\tag{FC1}
\]

Here \(P=I-\mathbf1\mathbf1^T/3\), and \(N\ge1\) may be real. There is no second projection of the actual outgoing coefficients. Let \(\mathcal F_N\) be the exterior sigma algebra of the finite period-twelve two-site block family in NC3. Put

\[
M_i=\mathbb E[X_N(h_i)\mid\mathcal F_N],\qquad
V_{ij}=\operatorname{Cov}(X_N(h_i),X_N(h_j)\mid\mathcal F_N),
\qquad A_{ij}=V_{ij}-\mathbb EV_{ij}.
\tag{FC2}
\]

The conditional covariance in FC2 is exactly the sum of the independent block covariances; the exterior part of each source is conditionally deterministic. For a block of insertion labels \(B\) with \(|B|\ge3\), write \(C_B\) for the corresponding sum of conditional block cumulants, as in NC8. All conditional objects are functions of the same exterior record.

For a bounded \(\mathcal F_N\)-measurable observable \(F_N\), define

\[
R_{X,N}^{(m)}(F_N;h_1,\ldots,h_m)
=\left.\partial_{t_1}\cdots\partial_{t_m}
 \frac{\mathbb E[F_N e^{\sum_i t_iX_N(h_i)}]}
      {\mathbb E e^{\sum_i t_iX_N(h_i)}}\right|_{t=0}
=\kappa(F_N,X_1,\ldots,X_m),
\tag{FC3}
\]

and define \(R_{M,N}^{(m)}\) by replacing each \(X_i\) by \(M_i\). Every source is bounded at each fixed \(N\), so these finite derivatives exist. No uniform complex or real exponential neighborhood is assumed.

Write \(\ell_N=1+\log(2+N)\). The main assertion is

\[
\boxed{
\left|R_{X,N}^{(4)}(F_N;h_1,h_2,h_3,h_4)
      -R_{M,N}^{(4)}(F_N;h_1,h_2,h_3,h_4)\right|
\le C_h\|F_N\|_\infty
 \left[\frac{\ell_N}{N}+\frac{\ell_N^5}{N^{3/2}}\right]
\le C'_h\|F_N\|_\infty\frac{\ell_N}{N}.
}
\tag{FC4}
\]

The constants are independent of the bounded exterior observable, of \(N\), and of any prior law convergence. Thus FC4 holds for an arbitrary sequence of such observables. It applies to overlapping and repeated source tests; their contacts are explicitly retained in the proof. When the compact insertion supports are mutually separated and each is inserted once, the stronger exact all-order zero-tilt locality identity of NC remains available.

## 2. The actual local input and interpolation

The ordinary covariance estimate and conditional contraction already give

\[
\mathbb EM_i=0,\qquad
\|M_i\|_2\le C_{h_i},\qquad
\|M_i\|_\infty\le\|X_i\|_\infty\le C_{h_i}N^{3/2}.
\tag{FC5}
\]

The last assertion follows from the absolute Schwartz sampling sum and bounded spins. It is a finite-scale supremum bound, not a uniform moment bound.

The exact expansion of a two-site conditional covariance uses eleven incident physical edges and ten exterior spins. It is a fixed spin-flip-even function of those exterior spins, of Walsh degree at most ten, multiplied by deterministic products of the coefficients in FC1. The moment theorem EM24 therefore gives

\[
\boxed{
\|A_{ij}\|_p\le C_h\left[\frac pN+
                              \frac{p^5}{N^{3/2}}\right],
\qquad 2\le p<\infty.
}
\tag{FC6}
\]

This uses the exact centered contact, not a Taylor approximation to its mean. The finite-free exhaustion and removal of the source cutoff are proved in the EM theorem. Its coefficient comparison is under the original state, and its Gaussian fields are comparison devices only. In particular FC6 is not a uniform estimate for a family of tilted Ising measures.

Here is the interpolation that makes the new input sufficient. Put \(q=p/(p-1)\). For \(p\ge2\),

\[
\begin{aligned}
\|M_kM_l\|_q
&\le\|M_k\|_{2q}\|M_l\|_{2q}\\
&\le\prod_{i\in\{k,l\}}
 \|M_i\|_2^{1/q}\|M_i\|_\infty^{1-1/q}
\le C_hN^{3/p}.
\end{aligned}
\tag{FC7}
\]

Hölder and FC6 now prove, with constants independent of \(p\),

\[
\mathbb E|A_{ij}M_kM_l|
\le C_h N^{3/p}\left[\frac pN+\frac{p^5}{N^{3/2}}\right].
\tag{FC8}
\]

Choose \(p=\max\{4,3\log(2+N)\}\). Then \(N^{3/p}\le e\), up to an irrelevant improvement on the bounded interval where \(p=4\), and \(p\le C\ell_N\). Hence

\[
\boxed{
\mathbb E|A_{ij}M_kM_l|
\le C_h\left[\frac{\ell_N}{N}+\frac{\ell_N^5}{N^{3/2}}\right].
}
\tag{FC9}
\]

The second term is bounded by a constant times the first for all \(N\ge1\), since \(\ell_N^4/\sqrt N\) has a finite supremum. Already the nonoptimized choice \(p=4\) proves an \(O(N^{-1/4})\) vanishing bound. The logarithmic choice recovers the stronger rate without assuming any residual moment beyond FC5.

## 3. Every fourth-response contact term

Conditional cumulance gives the exact formula NC25:

\[
\begin{aligned}
R_X^{(4)}-R_M^{(4)}={}&
 \sum_{\{i,j\}\subset[4]}\kappa(F_N,V_{ij},M_k,M_l)\\
&+\sum_{\{\{i,j\},\{k,l\}\}}\kappa(F_N,V_{ij},V_{kl})\\
&+\sum_{|B|=3}\kappa(F_N,C_B,M_{[4]\setminus B})
 +\operatorname{Cov}(F_N,C_{1234}).
\end{aligned}
\tag{FC10}
\]

The sums have six, three, and four terms, respectively. This identity can be obtained by partitioning the four source labels in the law of total cumulance. Because \(F_N\) is exterior-measurable, only partitions with its label in a singleton conditional block survive. A singleton source block contributes \(M_i\), a pair contributes \(V_{ij}\), and larger blocks contribute \(C_B\). This also explains why changing the conditioning record midway would be invalid.

Let \(F_0=F_N-\mathbb EF_N\). Centering \(V_{ij}\) in the first line and using \(\mathbb EM_i=0\) gives

\[
\begin{aligned}
\kappa(F_N,V_{ij},M_k,M_l)
={}&\mathbb E[F_0 A_{ij}M_kM_l]
 -\mathbb E[F_0 A_{ij}]\mathbb E[M_kM_l]\\
&-\mathbb E[F_0M_k]\mathbb E[A_{ij}M_l]
 -\mathbb E[F_0M_l]\mathbb E[A_{ij}M_k].
\end{aligned}
\tag{FC11}
\]

The first term is bounded by twice \(\|F_N\|_\infty\) times FC9. Each of the three remaining terms is \(O_h(\|F_N\|_\infty N^{-1})\), by FC5 and the \(p=2\) case of FC6. There is no hidden fourth moment in any of these estimates.

The second line of FC10 has the simpler centered expression

\[
\kappa(F_N,V_{ij},V_{kl})
=\mathbb E[F_0 A_{ij}A_{kl}],
\qquad
|\kappa(F_N,V_{ij},V_{kl})|
\le C_h\|F_N\|_\infty N^{-2}.
\tag{FC12}
\]

The conditional increment bounds in NC give

\[
\|C_B\|_\infty\le C_hN^{-3/2}\quad(|B|=3),
\qquad
\|C_{1234}\|_\infty\le C_hN^{-3}.
\tag{FC13}
\]

Consequently,

\[
\begin{aligned}
\kappa(F_N,C_B,M_l)
&=\mathbb E[F_0(C_B-\mathbb EC_B)M_l],\\
|\kappa(F_N,C_B,M_l)|
&\le C_h\|F_N\|_\infty N^{-3/2},\\
|\operatorname{Cov}(F_N,C_{1234})|
&\le C_h\|F_N\|_\infty N^{-3}.
\end{aligned}
\tag{FC14}
\]

Adding the finitely many terms proves FC4. A complex bounded exterior observable is covered by linearity, or by its real and imaginary parts. For real exterior observables the proof is exactly as displayed.

The current actual comparison is therefore:

| Zero-tilt source derivative | Difference from the conditional-mean response |
| --- | --- |
| First | Exactly zero |
| Second | \(O_h(\|F_N\|_\infty N^{-1})\) |
| Third | \(O_h(\|F_N\|_\infty N^{-1})\) |
| Fourth | \(O_h(\|F_N\|_\infty N^{-1}\log(2+N))\) |

Only the fourth row is new here; the second and third rows are EL10 and NC22–NC24. Neither the table nor its proof constructs a limit for an individual response.

## 4. The logarithmic interpolation cost can be real

The following is an abstract calibration of the norm argument, not an Ising model. It prevents declaring an \(O(N^{-1})\) bound solely from FC5 and even the stronger contact estimate \(\|A_N\|_p\le Cp/N\).

Take a standard Gaussian \(Z\), an independent symmetric sign \(\zeta\), and, for large real \(N\), choose \(q_N\) so that

\[
E_N=\{Z^2>q_N\},\qquad \Pr(E_N)=N^{-3}.
\]

The elementary Gaussian tail integral gives \(q_N\asymp\log N\), and \(q_N<N\) for sufficiently large \(N\). Put

\[
A_N=\frac{\min\{Z^2,N\}-\mathbb E\min\{Z^2,N\}}N,
\qquad
M_N=N^{3/2}\zeta\mathbf1_{E_N}.
\tag{FC15}
\]

Then \(\mathbb EM_N=0\), \(\mathbb EM_N^2=1\), and \(\|M_N\|_\infty=N^{3/2}\). Also

\[
\|A_N\|_p\le N^{-1}(\|Z^2\|_p+\mathbb EZ^2)
\le Cp/N,
\qquad |A_N|\le1,
\tag{FC16}
\]

with the last bound valid for \(N\ge1\). Since the numerator of \(A_N\) is positive and at least \(q_N-1\) on \(E_N\),

\[
\mathbb E|A_N|M_N^2
\ge\frac{q_N-1}N
\asymp\frac{\log N}N.
\tag{FC17}
\]

FC8 with the stronger bound FC16 gives the matching upper order. One can also see the same cost in the actual algebraic cumulant under this auxiliary law. With \(F_N=\mathbf1_{E_N}\), sign symmetry makes \(\mathbb E[F_0M_N]=\mathbb E[A_NM_N]=0\), and FC11 reduces to

\[
\kappa(F_N,A_N,M_N,M_N)
=(N^3-2)\mathbb E[A_N\mathbf1_{E_N}]
\asymp\frac{\log N}N.
\tag{FC18}
\]

The elementary comparison \(V_N=1+A_N\ge1-1/N\) can make the calibrated contact positive as well. This example asserts no realizability by the actual local Ising projection. It shows that improving the actual rate beyond FC4 needs information about that joint law beyond the separate norm budgets used here.

## 5. Even the new contact tail does not remove a finite real tilt

The preceding actual theorem concerns derivatives at zero. Here is a strengthened version of NC28 which satisfies a contact bound stronger than FC6, while retaining its finite-tilt failure. Again this is explicitly an abstract calibration, not a counterexample to the Ising assertion.

Let \(I_N\) be Bernoulli with \(p_N=e^{-N}\), and set

\[
M_N=N(I_N-p_N),\qquad V_N=v+bI_N,
\qquad v,b>0.
\tag{FC19}
\]

For every real \(p\ge2\),

\[
\begin{aligned}
\|V_N-\mathbb EV_N\|_p
&\le b(e^{-N/p}+e^{-N})\\
&\le Cb\,p/N.
\end{aligned}
\tag{FC20}
\]

The second inequality follows from \(xe^{-x}\le e^{-1}\), applied to \(x=N/p\) and \(x=N\). Moreover \(\|M_N\|_\infty\le N\), and \(M_N\to0\) in every fixed \(L^p\). Thus its square is uniformly integrable and all the separate reference-law moment conclusions are stronger than needed in FC4.

Conditionally on \(I_N\), take \(n_N=\lceil N^3\rceil\) independent symmetric signs and define their sum \(E_N\) with increments \(\sqrt{V_N/n_N}\). Put \(X_N=M_N+E_N\). The conditional variance is \(V_N\), every increment is \(O(N^{-3/2})\), and all fixed conditional cumulants satisfy the same size bounds as the NC block innovation. Conditional finite-dimensional Gaussian moment convergence, together with the exponentially rare exceptional event, proves

\[
X_N\Longrightarrow\mathcal N(0,v)
\quad\hbox{with every fixed polynomial moment.}
\tag{FC21}
\]

At real tilt one, however, the pure conditional-mean exterior probability is exactly

\[
\Pr_{e^{M_N}}(I_N=1)
=\frac{p_Ne^N}{1-p_N+p_Ne^N}
=\frac1{2-p_N}\longrightarrow\frac12.
\tag{FC22}
\]

The conditional innovation factor is

\[
\mathbb E[e^{E_N}\mid I_N]
=\cosh\big(\sqrt{V_N/n_N}\big)^{n_N}
=\exp\{V_N/2+O(n_N^{-1})\},
\tag{FC23}
\]

uniformly on the two possible values of \(V_N\). It follows that

\[
\Pr_{e^{X_N}}(I_N=1)
\longrightarrow\frac{e^{b/2}}{1+e^{b/2}}>\frac12.
\tag{FC24}
\]

The exterior marginals therefore remain a positive total-variation distance apart. Their quadratic action with the **random** \(V_N\) is still correct. A deterministic quadratic contact cancels from a normalized exterior law and cannot reproduce FC24. The mechanism survives all the polynomial contact estimates FC20; a genuine coupled tilted-tail estimate is still required for that different task. Replacing \(M_N\) by \(N(I_N-p_N)/t_0\) places the same example at any prescribed fixed \(t_0>0\).

## 6. Range of the improvement

FC4 closes the actual fourth contact-comparison gap left in NC25–NC27 and open-estimates §4.14. It does not settle the raw-field or dynamical-residual UI question in DR44. At fifth response order the quadratic contact is paired with three residual factors, and the same known norm interpolation no longer gives a vanishing bound. A new cancellation or residual moment estimate is needed there.

The source in FC1 is at the contact normalization. For an unnormalized physical source \(N^{3/2}X_N\), an m-fold source derivative acquires \(N^{3m/2}\). In particular FC4 does not become a small fourth error at that stronger normalization: the displayed upper bound would have order \(N^5\log N\). This bookkeeping is essential when reusing the result in a stress/Ward argument.

The original proof requirements remain the same: a nonzero fixed-power full spin-field law for every real mesh, a strict non-Gaussian amplitude for that law, and higher Möbius covariance on every finite admissible configuration. None follows from the fourth contact comparison alone. The value of the new estimate is that one previously conditional nonlinear step is now supported by a fixed-model moment theorem, leaving the remaining obstruction in a more precise place.

## 7. Source and verification

The finite conditional cumulance identities, source convention, and higher conditional-cumulant bounds are from this unit's NC proof and its independent review at the preceding published batch. Their six-spin exact check already verifies the multiplicities in FC10 and is not rerun as evidence for a new limiting claim. EM supplies the new local moment theorem; its proof and primary-source derivation are reviewed separately. FC7–FC14 are a new explicit interpolation and cumulant application. FC15–FC24 are analytic calibrations of the precise norm and tilt inferences, with no finite-size evidence used to assert a critical theorem.

The key review points are the exponent \(3/p\) in FC7; the exterior measurability in total cumulance; the four terms of FC11; retention of the centered random contact; the order and constants in FC20–FC24; and the absence of any raw residual fourth-moment premise. An independent written review will be linked before publication.
