# A larger admissible amplitude on the physical slab

Research date: 2026-10-08. The signed energy product bound controls the entire geometric coupling path, rather than only its derivative at the straight state. This substantially enlarges the amplitude window in which a long segment becomes invisible to its complete midpoint slab. At a single physical plane, total variation tends to zero for coupling amplitude \(\theta_N=o((\log N)^{-1/2})\); both relative entropies tend to zero for \(\theta_N=o((N\log N)^{-1/4})\).

The sources below soften the original negative folded rungs, with \(0\le\theta\le1\). The proof retains the physical spin orientations. It uses no central limit theorem, infinite-boundary Markov identity, or pressure derivative after an infinite-length limit.

## Statement

Use the canonical straight critical twist state \(\mu_0\), \(\beta=\beta_c\), and the folded rung energies \(\alpha_{q_k}=\sigma_{q_k}\tau_{q_k}\) at \(q_k=(0,1,k)\). Set

\[
a_k=\alpha_{q_k}-\mu_0(\alpha_{q_k}),
\qquad
B_N=2\beta\sum_{k=-N}^{N}a_k,
\qquad
M_N(\theta)=\mathbb E_0 e^{\theta B_N}.
\tag{1}
\]

For integers \(N\ge1\) and \(0\le h<N\), put

\[
m=2N+1,\qquad p=2h+1,\qquad n=N-h.
\tag{2}
\]

Let \(P_{N,h,\theta}\) be the marginal on all physical spins in \(|z|\le h\) under the finite tilt \(e^{\theta B_N}/M_N(\theta)\), and let \(P_{0,h}\) be the original complete slab law. The corresponding rung coupling is \(-\beta+2\beta\theta\). Define

\[
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K_{\rm IR}^2\right),
\qquad
V_{N,h}=\frac12C_Ep
+16(e-1)\beta^2K_{\rm IR}^2\log(2n).
\tag{3}
\]

For fixed model constants, \(V_{N,h}\) is comparable to \(h+\log(2N)\), uniformly over the stated range of \(h,N\).

**Theorem.** For every \(0\le\theta\le1\),

\[
\boxed{\quad
1-\mathcal A(P_{N,h,\theta},P_{0,h})
\le\theta^2V_{N,h},
\qquad
\operatorname{TV}(P_{N,h,\theta},P_{0,h})
\le\theta\sqrt{2V_{N,h}}.
\quad}
\tag{4}
\]

The trivial upper bounds one may also be imposed. For entropy, suppose \(0<\theta\le1/2\), and set

\[
\varepsilon=4\theta^2V_{N,h},
\qquad
A=2C_E m\theta^2.
\tag{5}
\]

If \(\varepsilon\le1/(4e)\), then

\[
\boxed{\quad
D(P_{N,h,\theta}\Vert P_{0,h})
\le
\varepsilon\left[
3+4A+4\log\frac1{4\varepsilon}
\right],
\quad}
\tag{6}
\]

\[
\boxed{\quad
D(P_{0,h}\Vert P_{N,h,\theta})
\le\varepsilon(5+A).
\quad}
\tag{7}
\]

At \(\theta=0\), both entropies vanish.

Consequently, for any sequence \(h_N<N\), total variation and affinity converge to their unperturbed values if

\[
\theta_N^2[h_N+\log(2N)]\longrightarrow0.
\tag{8}
\]

Both relative entropies vanish under the sufficient condition

\[
N\theta_N^4[h_N+\log(2N)]\longrightarrow0.
\tag{9}
\]

These conclusions are uniform over intervals \(0\le\theta\le b_N\) when the respective condition holds with \(b_N\) in place of \(\theta_N\). For a single plane, (8) allows \(\theta_N=o((\log N)^{-1/2})\), and (9) allows \(\theta_N=o((N\log N)^{-1/4})\). The second assertion is stronger than the earlier entropy window of order \(\sqrt{\log N/N}\).

Neither condition includes a fixed positive coupling change on a segment of diverging length. No unit-strength deformation through the observed slab, or positive overlap of the two entire translated straight-line states, is asserted.

## Uniform energy variance along the path

The [signed energy product theorem](signed-energy-product.md) is uniform over every deterministic zero-field coupling field with \(|\kappa_e|\le\beta_c\). In particular, for distinct longitudinal rung positions,

\[
|\operatorname{Cov}_{\kappa}(\alpha_{q_i},\alpha_{q_j})|
\le\frac{2K_{\rm IR}^2}{|i-j|^2},
\qquad i\ne j,
\tag{10}
\]

while each diagonal variance is at most one. For any finite set \(J\) of rung positions, therefore,

\[
\operatorname{Var}_{\kappa}
\left(2\beta\sum_{j\in J}\alpha_{q_j}\right)
\le C_E|J|.
\tag{11}
\]

The off-diagonal sum per site is at most
\(4K_{\rm IR}^2\sum_{r\ge1}r^{-2}=2\pi^2K_{\rm IR}^2/3\).
Centering the source has no effect on its variance.

Let \(B_J\) be centered using its original-state mean. The finite-source log moment \(\psi_J(s)=\log\mathbb E_0 e^{sB_J}\) satisfies

\[
\psi_J(0)=\psi_J'(0)=0,\qquad
0\le\psi_J''(s)\le C_E|J|,
\qquad 0\le s\le1.
\]

The derivative identity holds under the actual finite tilt; every intermediate rung stays within \([-\beta,\beta]\). Integrating gives

\[
\boxed{\quad
\log\mathbb E_0 e^{sB_J}
\le\frac12C_E|J|s^2,
\qquad 0\le s\le1.
\quad}
\tag{12}
\]

The bounds (10)–(11) also hold when other disjoint rung subsets have already been softened by arbitrary amounts in \([0,1]\); no stationarity of that modified background is needed. The Laplace bound (12) holds after centering the source in its chosen initial state. In particular, a source centered in \(\mu_0\) need not retain zero mean after an exterior tilt.

## Two exterior boundaries

Separate the full source into its central and exterior parts:

\[
B_c=2\beta\sum_{k=-h}^{h}a_k,\qquad
B_+=2\beta\sum_{k=h+1}^{N}a_k,\qquad
B_-=2\beta\sum_{k=-N}^{-h-1}a_k.
\tag{13}
\]

Let \(Q_\theta\) be the complete physical slab law under the exterior tilt \(e^{\theta(B_++B_-)}\), with its own normalization.

For either exterior block, reflect its source through its neighboring boundary plane. The two source supports are disjoint. Integrating the energy covariance over their two coupling parameters, each from zero to \(\theta\), gives the normalized connected ratio bound

\[
0\le\Gamma_\pm(\theta)
\le8\beta^2K_{\rm IR}^2\theta^2
\sum_{i,j=1}^{n}\frac1{(i+j)^2}
\le g,
\qquad
g=8\beta^2K_{\rm IR}^2\theta^2\log(2n).
\tag{14}
\]

All intermediate couplings remain in the critical dominated range. This is a finite-amplitude bound in the tilted backgrounds, not an extrapolation of the original-state covariance.

The [physical two-boundary projection theorem](slab-shape-response.md) then gives

\[
\operatorname{TV}(Q_\theta,P_{0,h})
\le\sqrt{2(e^g-1)},\qquad
1-\mathcal A(Q_\theta,P_{0,h})\le e^g-1.
\tag{15}
\]

It is useful to combine the second bound with the trivial bound one:

\[
1-\mathcal A(Q_\theta,P_{0,h})
\le\min\{1,e^g-1\}\le(e-1)g.
\tag{16}
\]

For \(0\le g\le1\), the last inequality is convex interpolation of \(e^g\) between its endpoints; for \(g\ge1\), it follows from \(1\le g\). Thus (16) is uniform for the entire amplitude interval.

The physical projection is first justified on finite transverse strips, where conditioning on the complete slab separates the two exterior half-lines. The normalized conditional boundary weights have variances bounded by \(e^{\Gamma_\pm}-1\). Their product gives the slab density there. Passing to each finite observed spin set and then exhausting the slab preserves the resulting distance bounds. No factorization across infinite physical boundaries is assumed.

## Turning on the central source

Keep the exterior amplitude fixed at \(\theta\), and turn on \(B_c\) with parameter \(s\in[0,\theta]\). All affected couplings still have magnitude at most \(\beta_c\). For

\[
f(s)=\log Q_\theta(e^{sB_c}),
\]

equation (11) gives \(f''(s)\le C_Ep\). This statement is legitimate on the physical slab because \(B_c\) is slab-measurable: its exponential moments under the slab law equal those under the full exterior-tilted Gibbs state.

The usual exponential-tilt identities and the midpoint convexity gap yield

\[
D(P_{N,h,\theta}\Vert Q_\theta),\;
D(Q_\theta\Vert P_{N,h,\theta})
\le\frac12C_Ep\theta^2,
\tag{17}
\]

\[
-\log\mathcal A(P_{N,h,\theta},Q_\theta)
=\frac{f(0)+f(\theta)}2-f(\theta/2)
\le\frac18C_Ep\theta^2.
\tag{18}
\]

The initial derivative \(f'(0)\) need not vanish; it cancels in (17) and (18). This step needs no covariance monotonicity and no centered-mean assumption under the exterior tilt.

Since \(\sqrt{1-\mathcal A}\) is a metric up to a fixed normalization, (16) and (18) imply

\[
\begin{aligned}
1-\mathcal A(P_{N,h,\theta},P_{0,h})
&\le
\left(\theta\sqrt{C_Ep/8}+\sqrt{(e-1)g}\right)^2\\
&\le\theta^2\left[
\frac14C_Ep+
16(e-1)\beta^2K_{\rm IR}^2\log(2n)\right]
\le\theta^2V_{N,h}.
\end{aligned}
\tag{19}
\]

The inequality \(\operatorname{TV}\le\sqrt{1-\mathcal A^2}\) completes the proof of (4).

## Physical score and density moment

Let \(\mathscr S_h\) be the complete physical slab sigma-algebra, and put

\[
\ell_{N,h}=\mathbb E_0[B_N\mid\mathscr S_h],
\qquad I_{N,h}=\mathbb E_0\ell_{N,h}^2.
\]

There is a uniform bound

\[
I_{N,h}\le2C_Ep+
64\beta^2K_{\rm IR}^2\log(2n)
\le4V_{N,h}.
\tag{20}
\]

For verification, on a finite transverse strip the projected exterior score is

\[
2\beta\sum_{j=1}^{n}
\left[K^ja(S_h)+K^ja(S_{-h})\right].
\]

Each of its two terms has variance at most
\(8\beta^2K_{\rm IR}^2\sum_{i,j=1}^{n}(i+j)^{-2}\).
The variance of their sum is at most \(32\beta^2K_{\rm IR}^2\log(2n)\). The central score has variance at most \(C_Ep\). Applying \(\operatorname{Var}(X+Y)\le2\operatorname{Var}X+2\operatorname{Var}Y\) gives (20). The finite-observed-set limit followed by \(L^2\) martingale convergence passes this bound to the actual complete slab.

Write

\[
R=\frac{dP_{N,h,\theta}}{dP_{0,h}}
=\frac{\mathbb E_0[e^{\theta B_N}\mid\mathscr S_h]}
{M_N(\theta)}.
\tag{21}
\]

At fixed \(N,h,\theta\), this is a strictly positive bounded density with bounded inverse. Centering gives \(M_N(\theta)\ge1\). For \(0\le\theta\le1/2\), conditional Jensen and (12) give

\[
\mathbb E_0R^2
\le M_N(2\theta)
\le e^{2C_E m\theta^2}=e^A,
\qquad
\log M_N(\theta)\le\frac12C_E m\theta^2=\frac A4.
\tag{22}
\]

The endpoint \(2\theta\le1\) matters here: this estimate never doubles a source beyond the critical dominated coupling interval.

Conditional Jensen also supplies the lower-likelihood control

\[
-\log R
\le\log M_N(\theta)-\theta\ell_{N,h}
\le A/4-\theta\ell_{N,h}.
\tag{23}
\]

Finally, (4) and (20) imply

\[
\mathfrak h:=\mathbb E_0(\sqrt R-1)^2
=2(1-\mathcal A)\le\varepsilon,
\qquad
J:=\theta^2 I_{N,h}\le\varepsilon,
\tag{24}
\]

for the \(\varepsilon\) in (5).

## Entropy from the likelihood tails

Here is the elementary information estimate used in (6)–(7). Suppose \(R>0\), \(\mathbb ER=1\), and

\[
\mathbb E(\sqrt R-1)^2=\mathfrak h,\qquad
\mathbb ER^2\le e^A,\qquad
-\log R\le B-\theta\ell,\qquad
\theta^2\mathbb E\ell^2=J,
\tag{25}
\]

with \(A,B\ge0\). The centered entropy integrands obey

\[
r\log r-r+1\le3(\sqrt r-1)^2
\quad(0<r\le4),
\tag{26}
\]

\[
-\log r+r-1\le3(\sqrt r-1)^2
\quad(r\ge1/4).
\tag{27}
\]

One way to check both constants is to set \(r=x^2\): the first ratio increases up to \(8\log2-3<3\) on \(x\le2\), and the second is obtained from the first by the substitution \(r\mapsto1/r\).

On the upper tail \(E=\{R\ge4\}\), its mass under the new law is

\[
q=\mathbb E[R\mathbf1_E]\le4\mathfrak h.
\]

If \(q>0\), Jensen under the probability measure \(R\mathbf1_E\,dP/q\) gives

\[
\mathbb E[R\log R\,\mathbf1_E]
\le q\log\frac{\mathbb E[R^2\mathbf1_E]}q
\le q\left[A+\log\frac1q\right].
\tag{28}
\]

For \(q=0\), the term vanishes. If \(0<\mathfrak h\le1/(4e)\), the function \(q[A+\log(1/q)]\) is increasing for \(0<q\le4\mathfrak h\). Since the centered forward integrand is at most \(R\log R\) on this tail, (26)–(28) prove

\[
D(Q\Vert P)
\le3\mathfrak h+
4\mathfrak h\left[A+\log\frac1{4\mathfrak h}\right].
\tag{29}
\]

On the lower tail \(F=\{R<1/4\}\), its base probability is at most \(4\mathfrak h\), and the reverse integrand is at most \(-\log R\). Equation (25) and Cauchy–Schwarz give

\[
D(P\Vert Q)
\le(3+4B)\mathfrak h+2\sqrt{J\mathfrak h}.
\tag{30}
\]

Thus, if \(\mathfrak h,J\le\varepsilon\le1/(4e)\), monotonicity of the right side in (29) yields

\[
D(Q\Vert P)\le
\varepsilon\left[3+4A+4\log\frac1{4\varepsilon}\right],
\qquad
D(P\Vert Q)\le\varepsilon(5+4B).
\tag{31}
\]

For the actual slab density, (22)–(24) give these assumptions with \(B=A/4\). Equations (6)–(7) follow. The forward bound uses the small new-law mass of the large-likelihood tail; it does not claim that the full second moment itself tends to one.

## Asymptotic regime and review

The sum of (6)–(7) is at most

\[
\varepsilon\left[
8+5A+4\log\frac1{4\varepsilon}
\right].
\tag{32}
\]

Since \(V_{N,h}=O(h+\log(2N))\), the nonlogarithmic product \(\varepsilon A\) is
\(O(N\theta^4[h+\log(2N)])\).
Condition (9) also implies \(\varepsilon\to0\): \(h+\log(2N)=O(N)\), so
\[
\theta^2[h+\log(2N)]
\le C\sqrt{N\theta^4[h+\log(2N)]}.
\]
The remaining term \(\varepsilon\log(1/\varepsilon)\) then vanishes. This proves (9), and (8) follows directly from (4).

The input controlling the enlarged window is the energy variance bound uniformly along admissible softened couplings. The entropy tail argument preserves the distinction between total variation convergence and entropy convergence. It does not resolve a fixed nonzero-amplitude long segment near the slab, and it makes no claim about negative amplitudes that strengthen the original rung beyond critical magnitude.

The independent [entropy review](../msg/finite-strength-entropy-review.md) passed the likelihood-tail lemma and its canonical application, including constants, integrability, monotonicity, and the zero-tail limit. The independent [path review](../msg/admissible-slab-path-review.md) passed the signed-energy variance, exterior interpolation, central path, complete-slab limit, and Fisher constants. Their final written-theorem checks cover all (1)–(32), the asymptotic implications, and the uniform amplitude intervals. The root agent also reconstructed the full proof. The requested clarifications of the folded rung coordinates and of centering in a modified initial state were incorporated.
