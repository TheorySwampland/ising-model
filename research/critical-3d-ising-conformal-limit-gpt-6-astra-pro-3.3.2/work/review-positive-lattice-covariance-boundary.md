# Independent review of the product-exponential comparison kernel

**Complete independent review — passes within its explicitly stated covariance scope.** Date: 2026-10-06. Ising 3.3.2, thirteenth batch. The full frozen author manuscript, `batch13-radial-positive-lattice-boundary.md`, was read from its title through Section 9, including LK1–LK47 and all prose, at SHA256 `03501b67ad8d1e11bf4cddb5aa678f81a0c40e99318c9dd6487cfb3a575f9814`, 25,348 bytes. Its complete input record was also read. The independent calculations below were first reconstructed from the proposed construction and the complete scalar envelope proof, then compared against that exact frozen manuscript. No correction to the author manuscript is required by this review.

This construction concerns a comparison covariance on \(\mathbb Z^3\). It is not the specified critical nearest-neighbor Ising covariance. In fact Section 8 proves that it fails a diagonal reflection-positivity condition of that model. The assertion of coordinate reflection positivity must retain its coordinate qualifier throughout; the frozen author manuscript does so.

## 1. The scalar source and its exact cycle parameters

The complete [envelope-information-boundary.md](envelope-information-boundary.md) was read at SHA256
\(\mathtt{922950e23854262b67bc55d76b623afb604fa4eb66940ba0f92ef7b5e87a792e}\), 8,977 bytes. Its solved ODE, junction conditions and occupation counts pass a direct check. In particular,
\[
 t_1=0,\quad t_{j+1}=t_j+4s_j,\qquad
 j\le s_j\le j+\tfrac12\log(2+e^{-2j}),
\]
\[
 s_j=j+\tfrac12\log2+O(e^{-j}),\qquad
 t_j=2j^2+O(j).
\tag{KR1}
\]
At the falling phase the product \(yW\) is strictly decreasing to zero, so its first hit of one is unique; the formula for \(s_j\) follows without choosing a different root. At recovery \(W=y+(1-v_j^2)/y\), and the next defect is \(1-v_j^2\in(0,1)\).

For any fixed threshold \(\eta>0\), every sufficiently late cycle spends
\[
 \tfrac83(j-\log\eta)
\]
above it. The total cycle length is \(4s_j=4j+O(1)\). Summing gives \(2/3\) at cycle endpoints; one partial cycle costs \(O(j)\) against elapsed time \(O(j^2)\), so the full density holds at arbitrary real times.

Define
\[
 a_j=e^{-t_j/2},\qquad R_j=e^{t_j+2j},\qquad A_j=a_jR_j^2.
\tag{KR2}
\]
Then exactly
\[
 \frac{a_{j+1}}{a_j}=e^{-2s_j},\quad
 \frac{R_{j+1}}{R_j}=e^{4s_j+2},\quad
 \frac{A_{j+1}}{A_j}=e^{6s_j+4}.
\tag{KR3}
\]
In particular \(\sum_j a_j<\infty\), \(\sum_j a_j\log R_j<\infty\), whereas \(A_j\) increases without bound. For example \(a_j\le e^{-j(j-1)}\), and \(\log R_j=O(j^2)\).

The native variance-density envelope manuscript was also read completely to check the interface. Its actual Gaussian \(H_N\) has logarithmic slope in \([0,3]\); the tighter envelope slope is obtained only after taking the future supremum. This distinction must not be lost when replacing the scalar example by an analytic Gaussian transform.

## 2. The normalized covariance, its positive spectrum and coordinate RP

Set
\[
 K_R(x)=\int_{1/R}^1e^{-u\|x\|_1}\,du,\quad
 Z_*=\sum_j a_j(1-R_j^{-1}),\quad
 G_*(x)=Z_*^{-1}\sum_j a_jK_{R_j}(x).
\tag{KR4}
\]
All \(R_j\ge e^2\), so \(0<Z_*<\infty\). Thus \(G_*(0)=1\), \(0<G_*(x)\le1\), and the pointwise sum converges uniformly. Write \(q(n)=G_*(ne_1)\). Since \(G_*(x)=q(\|x\|_1)\) and \(q\) decreases, the axis monotonicity and the usual MMS sandwich
\[
 q(\|x\|_1)\le G_*(x)\le q(\|x\|_\infty)
\]
hold; the first inequality is equality here.

For \(u>0\), the one-dimensional exponential covariance has Fourier density
\[
 P_u(k)=\frac{\sinh u}{\cosh u-\cos k}
 =\sum_{n\in\mathbb Z}e^{-u|n|}e^{ikn}.
\]
The three-dimensional product is positive definite. Positive integration and summation therefore prove positive definiteness of \(G_*\), with spectral density
\[
 F(p)=Z_*^{-1}\sum_j a_j
 \int_{1/R_j}^1\prod_{\ell=1}^3P_u(p_\ell)\,du.
\tag{KR5}
\]
Tonelli gives \((2\pi)^{-3}\int_{\mathbb T^3}F=1\); no atom at zero is inserted.

For a coordinate site reflection \(\theta(x_1,x_\perp)=(-x_1,x_\perp)\), with \(x_1,y_1\ge0\),
\[
 e^{-u\|x-\theta y\|_1}
 =e^{-ux_1}e^{-uy_1}e^{-u\|x_\perp-y_\perp\|_1}.
\]
The last factor is a positive definite transverse covariance, so the reflection quadratic form is nonnegative. For a coordinate bond reflection \(x_1\mapsto1-x_1\), on \(x_1\ge1\), the corresponding formula has the additional positive factor \(e^u\). Integrating and summing proves coordinate site/bond *covariance* reflection positivity. Translation and cubic symmetry give the corresponding coordinate planes.

These statements do not assert a nearest-neighbor Gibbs law, a spin-valued law, current switching or full spin reflection positivity.

### Fourier monotonicity and infrared bound

On \(0\le k\le\pi\), \(P_u(k)\) decreases, while \(k^2P_u(k)\) increases. The latter follows because
\[
 2(\cosh u-\cos k)-k\sin k
 \ge2(1-\cos k)-k\sin k\ge0,
\]
using \(\tan(k/2)\ge k/2\). The same monotonicities pass to \(F(k,p_\perp)\) with the transverse argument fixed.

For \(0<u\le1\) and principal \(p\in[-\pi,\pi]^3\), choose a coordinate of largest absolute value. The elementary estimates \(\sinh u\le Cu\) and \(\cosh u-\cos p_\ell\ge c(u^2+p_\ell^2)\) imply
\[
 \prod_{\ell=1}^3P_u(p_\ell)
 \le\frac{C}{u\|p\|_\infty^2}.
\]
Consequently
\[
 F(p)\le\frac{C\sum_j a_j\log R_j}{Z_*\|p\|_\infty^2}
 \le\frac{C_*}{|p|^2},\qquad p\ne0.
\tag{KR6}
\]
The constant is finite by (KR3). This is a covariance bound with some finite constant, not the identification of a physical inverse temperature.

## 3. Uniform Gaussian and susceptibility crossover

For \(N\ge1\), let
\[
 H_R(N)=\sum_{x\in\mathbb Z^3}
 e^{-|x|^2/(4N^2)}K_R(x).
\]
The sum factorizes before integrating:
\[
 H_R(N)=\int_{1/R}^1 S_N(u)^3\,du,\qquad
 S_N(u)=\sum_{k\in\mathbb Z}e^{-k^2/(4N^2)}e^{-u|k|}.
\tag{KR7}
\]
For \(0<u\le1\) and \(N\ge1\),
\[
 c\min(N,u^{-1})\le S_N(u)\le C\min(N,u^{-1}).
\tag{KR8}
\]
The upper bounds separately sum the Gaussian and the geometric series. For the lower bound retain \(|k|\le c\min(N,u^{-1})\), where both exponential factors have a fixed lower bound. The compact endpoint range is covered by the \(k=0\) term.

Integrating the cube of (KR8) gives, uniformly for \(N\ge1\) and \(R\ge e^2\),
\[
 H_R(N)\asymp\min(N^2,R^2).
\tag{KR9}
\]
For \(N\le R\), split at \(u=1/N\); for \(N\ge R\), integrate \(u^{-3}\). The compact range \(1\le N\le2\) is harmless because \(1-1/R\) stays bounded below. The same proof with the truncated geometric sum over \(|k|\le\lfloor N\rfloor\) proves
\[
 \sum_{\|x\|_\infty\le N}K_R(x)\asymp\min(N^2,R^2).
\tag{KR10}
\]
Thus the constants are independent of both the component scale and the observation width.

Let \(H_*(N)\) be the Gaussian transform of \(G_*\), and define
\[
 T(N)=\sum_j a_j\min(N^2,R_j^2).
\]
Then
\[
 H_*(N)\asymp T(N)\asymp\chi_*(N).
\tag{KR11}
\]
The function \(T(N)/N^2\) is nonincreasing. Hence (KR11) gives an all-ratio sliding comparison with a single constant for \(H_*\) and for \(\chi_*\). It need not identify \(H_*(N)/N^2\) itself as an exactly monotone function.

## 4. Why the full sum is comparable to the scalar envelope

If \(R_j\le N<R_{j+1}\), then exactly
\[
 T(N)=\sum_{i\le j}A_i+N^2\sum_{i\ge j+1}a_i.
\tag{KR12}
\]
The geometric bounds in (KR3) imply
\[
 T(N)\asymp A_j+a_{j+1}N^2
 \asymp\max(A_j,a_{j+1}N^2).
\tag{KR13}
\]
The two terms cross at \(N=R_je^{s_j}\), exactly the valley time of the scalar construction. On this interval its \(\mathsf H\) is \(A_j\) before that crossing and \(a_{j+1}N^2\) afterwards. For \(1\le N<R_1\), both are comparable to \(a_1N^2\). Therefore
\[
 H_*(e^t)e^{-3t/2}\asymp y(t)
 \quad\text{uniformly for }t\ge0.
\tag{KR14}
\]
This is sufficient for every stated density and amplitude assertion.

Indeed, fixed positive multiplicative comparison constants sandwich a superlevel set of the left side between two fixed-threshold superlevel sets of \(y\). Both have density \(2/3\). The peak and valley subsequences also remain divergent and vanishing. Since \(\log y(t)=o(t)\), (KR14) gives
\[
 \frac{\log H_*(N)}{\log N}\to\frac32,\qquad
 H_*(N)/N^{4/3}\to\infty.
\tag{KR15}
\]
The same conclusions hold for \(\chi_*\) by (KR11).

Any actual Gaussian-smeared variance formed from this covariance differs from \(\pi^{3/2}N^3H_*(N)\) by the usual uniform exponentially small Poisson factor: positivity permits comparison term by term after square completion. Thus its logarithmic exponent is \(9/2\), while its quotient by \(N^{9/2}\) has lower limit zero and upper limit infinity. No finite nonzero fixed pure-power amplitude exists for that comparison covariance.

### Analyticity, the exact spectral formula, and the memory interface

The normal convergence of \(\sum_xG_*(x)e^{-a|x|^2}\) on compact subsets of \(\operatorname{Re}a>0\) follows from \(G_*\le1\), including every derivative. Writing \(s=N^2\), Poisson summation gives exactly
\[
 \frac{H_*(\sqrt s)}{(4\pi)^{3/2}s^{3/2}}
 =\int_{[-\pi,\pi]^3}\sum_{\ell\in\mathbb Z^3}
 e^{-s|p+2\pi\ell|^2}\rho_*(dp).
\tag{KR15a}
\]
There is no removal of the nonzero Poisson terms. Positivity permits Tonelli, and derivatives are dominated by the same sum at a smaller positive parameter. Thus the right side is decreasing in \(s\), while the positive real-space sum is increasing in \(N\). Together these prove precisely \(0\le\partial_{\log N}\log H_*\le3\). The author does not replace this with the tighter piecewise-envelope slope.

For the variance, square completion leaves the translation theta sum
\[
 \sum_x e^{-|x-h/2|^2/N^2}
 =\pi^{3/2}N^3\left(1+
 \sum_{m\ne0}e^{-\pi^2N^2|m|^2}(-1)^{m\cdot h}\right).
\tag{KR15b}
\]
The error and its logarithmic derivative are uniformly exponentially small in the integer displacement \(h\). The weighted average defining the relative variance error has derivative equal to the average differentiated theta error plus its covariance with \(|h|^2/(2N^2)\). The latter nonnegative score has average \(\partial_{\log N}\log H_*\le3\), so the covariance is bounded by six times the uniform theta error. This verifies the author's differentiated error assertion as well as the undifferentiated formula. Fixed-threshold squeezing then gives density \(2/3\) for \(V_*(N)/N^{9/2}\).

The scalar memory solution is also retained with its initial constant. Put
\[
 W_\Phi(t)=e^{-t/2}+\int_0^t e^{-(t-r)/2}y_\Phi(r)\,dr.
\]
On charge, descent and recovery respectively, \(y_\Phi W_\Phi\) is \(e^u+\delta_j\), the strictly decreasing expression stopped at one in the cycle recursion, and \(y_\Phi^2+1-v_j^2\). The recovered endpoint is \(W_\Phi=1+\delta_{j+1}\), so this inductively proves \(y_\Phi W_\Phi\ge1\) for every cycle. If \(y_*\ge c y_\Phi\), then choosing the fixed initial coefficient \(z_0\ge c\) in
\[
 \mathcal Z_*(t)=z_0e^{-t/2}
   +\int_0^t e^{-(t-r)/2}y_*(r)\,dr
\]
gives \(\mathcal Z_*\ge cW_\Phi\) and \(y_*\mathcal Z_*\ge c^2\). This is the constructed-kernel memory inequality with a fixed initial value; its \(\mathcal Z_*\) must not be confused with the normalization constant \(Z_*\).

## 5. Direct pointwise critical-form inequality

For integer \(n\ge1\),
\[
 K_R(ne_1)=\frac{e^{-n/R}-e^{-n}}{n}.
\tag{KR16}
\]
If \(R_j\le n<R_{j+1}\), the \(j+1\) component yields
\[
 q(n)\ge c\,a_{j+1}/n.
\tag{KR17}
\]
Here \(n/R_{j+1}<1\), and \(n\) is eventually at least two. Define \(J_{4n}=\sum_{0\le k\le4n}(k+2)q(k)\). Retaining the \(j\) component and \(2\le k\le\lfloor R_j\rfloor\) gives
\[
 J_{4n}\ge c a_jR_j.
\]
Consequently
\[
 n q(n)J_{4n}\ge c a_ja_{j+1}R_j
 =c e^{2j-2s_j}\ge c/3.
\tag{KR18}
\]
The normalization \(Z_*^{-2}\) is a fixed positive constant included in \(c\). Finite small \(n\) can be covered by reducing \(c\). Since \(\chi_*(4n)\ge0\), this directly proves the functional shape
\[
 q(n)\ge\frac{c}{\chi_*(4n)+nJ_{4n}}.
\tag{KR19}
\]

[Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3, (1.13)](https://arxiv.org/html/2404.05700v2) was freshly reopened with its full displayed derivation. Its critical \(d=3\) denominator is exactly \(\chi_{4n}+nJ_{4n}\). The constructed kernel satisfies that numerical shape by (KR18); the Ising theorem is not applied to the synthetic kernel. No finite-domain reflected-current inequality or source partition identity is inferred from (KR19).

### Axial exponent and bubble check

Using \(e^{-s}\le C/s^2\) and (KR3), the earlier components satisfy
\[
 \sum_{i\le j}a_iK_{R_i}(ne_1)
 \le Cn^{-3}\sum_{i\le j}A_i
 \le C A_j/n^3\le C a_j/n.
\]
The later components contribute at most \(C a_{j+1}/n\). Together with (KR17),
\[
 c a_{j+1}/n\le q(n)\le C a_j/n
 \qquad(R_j\le n<R_{j+1}).
\tag{KR20}
\]
Since \(\log n=t_j+O(j)\) and \(s_j=O(j)\), this proves \(\log q(n)/\log n\to-3/2\). It also gives \(n^2q(n)/\log n\to\infty\): throughout the interval its lower bound is at least a fixed multiple of \(a_{j+1}R_j/\log R_{j+1}\), whose logarithm tends to infinity at order \(j^2\).

For \(2\le\|x\|_1\le R_j\), the \(j\) component gives \(G_*(x)\ge c a_j/\|x\|_1\). The \(\ell^1\) shell cardinality is comparable to \(r^2\), so
\[
 \sum_{\|x\|_1\le R_j}G_*(x)^2
 \ge c a_j^2R_j=c e^{2j}\to\infty.
\tag{KR21}
\]
This is direct divergence of the comparison kernel's bubble sum.

## 6. Exact component asymptotics, beyond mere comparability

Uniform comparability alone would not prove failure of regular variation. The two selected subsequences require the following limiting constants.

Suppose \(N\to\infty\), \(R\to\infty\) and \(N/R\to0\). Changing \(v=Nu\) in (KR7) gives
\[
 \frac{H_R(N)}{N^2}
 =\int_{N/R}^{N}
 \left[N^{-3}\sum_xe^{-|x/N|^2/4-v\|x/N\|_1}\right]\,dv.
\tag{KR22}
\]
For fixed \(v>0\), the bracket converges by a Riemann sum to
\(\int_{\mathbb R^3}e^{-|z|^2/4-v\|z\|_1}\,dz\).
For \(0<v\le N\), its uniform upper bound is \(C(1+v)^{-3}\): use the Gaussian sum for \(v\le1\) and the geometric sum for \(v\ge1\). This is integrable after extending the bracket by zero outside the integration interval. Dominated convergence gives the finite positive constant
\[
 C_{\rm ch}=\int_{\mathbb R^3}
 \frac{e^{-|z|^2/4}}{\|z\|_1}\,dz.
\]

If instead \(N/R\to\infty\), change \(v=Ru\):
\[
 \frac{H_R(N)}{R^2}
 =\int_1^R
 \left[R^{-3}\sum_x
 e^{-(R/N)^2|x/R|^2/4-v\|x/R\|_1}\right]\,dv.
\tag{KR23}
\]
The bracket is uniformly bounded by \(Cv^{-3}\) on \(1\le v\le R\), and its pointwise limit is
\(\int_{\mathbb R^3}e^{-v\|z\|_1}\,dz=8v^{-3}\).
Hence the plateau limit is exactly \(4\). A fixed positive multiplier of \(N\) preserves each of these two regimes.

## 7. Dominance on the two ratio subsequences

At \(N_j=R_je^{-j}\), the \(j\) component has order \(A_je^{-2j}\). The previous components' relative contribution is at most
\[
 C e^{2j}\frac{A_{j-1}}{A_j}
 =C e^{2j-6s_{j-1}-4}\longrightarrow0,
\]
and the later components' relative contribution is at most \(C a_{j+1}/a_j=C e^{-2s_j}\to0\). Equations (KR22)–(KR23) therefore give, for every fixed \(\lambda>0\),
\[
 H_*(\lambda N_j)/H_*(N_j)\longrightarrow\lambda^2.
\tag{KR24}
\]

At \(N'_j=R_je^{s_j/2}\), the \(j\) component has order \(A_j\). Earlier and later relative contributions are respectively at most
\(C e^{-6s_{j-1}-4}\) and \(C e^{-s_j}\). The plateau limit in (KR23) gives
\[
 H_*(\lambda N'_j)/H_*(N'_j)\longrightarrow1.
\tag{KR25}
\]
For \(\lambda\ne1\), these limits differ. This is an actual failure of a scale-ratio limit for the comparison covariance, proved with exact component asymptotics and vanishing mixing errors. It is not inferred from oscillatory upper and lower envelopes alone.

## 8. The actual mixture fails diagonal reflection positivity

This limitation should remain part of the accepted statement. Let \(\theta\) exchange the first two coordinates. For integer \(L\), take
\[
 x_1=(L,0,0),\quad x_2=(3L,0,0),\quad x_3=(3L,2L,0),
 \qquad c=(1,-3,1).
\]
All three points lie strictly in the half space \(x_1>x_2\). Their reflection quadratic form is
\[
 \sum_{i,k}c_ic_kG_*(x_i-\theta x_k)
 =2q(2L)+9q(6L)-10q(4L).
\tag{KR26}
\]
For one \(K_R\) component this equals
\[
 \frac{\psi(L/R)-\psi(L)}{L},\qquad
 \psi(s)=e^{-2s}+\tfrac32e^{-6s}-\tfrac52e^{-4s}.
\]
In particular
\[
 \psi(s)=-s+O(s^2),\qquad
 \psi(s)=\tfrac12e^{-2s}(1-e^{-2s})(2-3e^{-2s}).
\tag{KR27}
\]
Thus \(\psi(s)<0\) on \(0<s<\tfrac12\log(3/2)\), while \(\psi(L)>0\) for every integer \(L\ge1\).

Take \(L=\lfloor R_je^{-j}\rfloor\). For large \(j\), the \(j\) term in (KR26) is at most \(-a_j/(2R_j)\). Every future term is negative because its \(L/R_i\) is even smaller. The positive part from all past terms is at most
\[
 \frac{C}{L}\sum_{i<j}a_i e^{-2L/R_i}
 \le \frac{C}{L}e^{-2L/R_{j-1}}.
\]
After division by \(a_j/R_j\), this is bounded by
\[
 C\exp\{j+t_j/2-c e^{3j-2}\}\longrightarrow0,
\tag{KR28}
\]
using \(R_j/R_{j-1}=e^{4s_{j-1}+2}\), \(s_{j-1}\ge j-1\) and the harmless integer rounding. The normalization \(Z_*\) is positive. Hence (KR26) is strictly negative for all sufficiently large selected \(j\).

By contrast, the prescribed nearest-neighbor Ising covariance has nonnegative quadratic forms for this diagonal site reflection. In a finite free box invariant under \(\theta\), condition on the spins of the plane \(x_1=x_2\). No nearest-neighbor edge joins the two strict half spaces. Their conditional laws are independent and reflected copies, so the reflected expectation of a local linear spin function is the expectation of a squared conditional mean. It is nonnegative. Free-box convergence passes the inequality to the specified state.

Therefore the construction explicitly omits a known native two-point constraint. It shows an information boundary for the enumerated positive, coordinate-reflection, MMS, infrared and critical-form bounds, and does not show that all available native two-point information is insufficient. It is not a counterexample to the original Ising normalization conjecture.

## 9. Whole-manuscript comparison, source depth, and verdict

The author's LK19 proof uses a singular spatial Riemann sum instead of (KR22). Its discarded onsite and short-range terms are uniformly \(O(N^{-2})\); the inner singular contribution is \(O(\varepsilon^2+N^{-2})\), and the outer Gaussian tail is uniformly small. Each of these bounds follows from the exact sphere count \(4r^2+2\), so that alternative proof passes. The author's LK20 proof uses the exact total mass
\[
 \sum_xK_R(x)=4R^2+O(1+\log R)
\]
and \(\sum_x|x|^2K_R(x)\le CR^4\). Its Gaussian deficit is therefore at most \(CR^4/N^2\); after division by \(R^2\), it vanishes when \(N/R\to\infty\). This separately verifies its constant four, without relying on the alternative dominated-convergence proof (KR23).

The complete comparison is as follows.

| Author range | Independently checked content | Verdict |
| --- | --- | --- |
| LK1–LK8 | Unique cycle root, exact three adjacent ratios, sum/max comparison and identification of the scalar envelope | Pass |
| LK9–LK16 | Finite positive normalization, positive spectrum, coordinate site/bond covariance RP, stated MMS comparisons, coordinate Fourier monotonicities and ordinary IR | Pass with the stated coordinate and covariance qualifiers |
| LK17–LK25 | Uniform two-scale Gaussian/cube estimates, both limiting constants, analytic and complete positive spectral representation, slope in \([0,3]\) | Pass |
| LK26–LK30 | Every fixed-threshold density at arbitrary real terminal times, peak/valley transfer and logarithmic growth | Pass |
| LK31–LK36 | Direct critical-form product, initial memory term, axial exponent, pointwise superlogarithmic growth and divergent bubble | Pass; these are direct properties of this kernel |
| LK37–LK44 | Every past/future relative bound at each fixed multiplier, two distinct ratio limits, exact Gaussian variance with exponentially small error | Pass |
| LK45–LK47 and following paragraphs | Actual mixture's negative diagonal form, integer rounding, superexponential suppression of past terms, native nearest-neighbor diagonal RP | Pass; this proves a genuine limitation of the comparison |

The complete EB and variance-density-envelope inputs were read. The fresh primary reading for the critical-form comparison was Duminil-Copin–Panis, arXiv:2404.05700v2, Theorem 1.3 (1.13) and its complete displayed derivation (1.14)–(1.19), together with the adjacent Theorem 1.2 statement. This is not described as a new complete-paper or complete-random-current-proof audit. The DCP result is used only to identify the native functional form: the comparison inequality itself is proved in (KR16)–(KR19). No Ising theorem is transferred to the constructed covariance. The author's record of its own ADC section reading was inspected as provenance; this review does not relabel that other agent's reading as its own fresh primary reading. The required native diagonal reflection fact is proved directly here in finite nearest-neighbor boxes.

Collaboration provenance is explicit. Root proposed the cycle-based product mixture. This branch initially tested the missing diagonal reflection condition on a product kernel and supplied the three-point Gram test. The radial branch then derived the extension to the actual mixture using the charge subsequence and sent that calculation before freezing its manuscript. Section 8 independently reconstructs and verifies that extension; it is not claimed as a second independent discovery. All remaining comparisons above were independently calculated and then checked against the full frozen author text.

The accepted conclusion is the insufficiency of this explicitly enumerated set of covariance, infrared, monotonicity, memory and pointwise-growth constraints to imply regular variation or a fixed amplitude. The example fails an additional native diagonal covariance RP condition, so it cannot establish insufficiency of all native two-point information. It contains no Ising spin law, current law, source insertion identity or Binder reconstruction. Any separate proposed replacement by a massive lattice Green mixture is outside this review and is not used as an established result here.

No mathematical executable or numerical test was used in these calculations. Shell/Python use was confined to reading files and computing byte counts and fingerprints. All existing repo files and all other units remained read only. The original Ising fixed pure-power normalization, full-sequence, non-Gaussian and conformal problems remain open.
