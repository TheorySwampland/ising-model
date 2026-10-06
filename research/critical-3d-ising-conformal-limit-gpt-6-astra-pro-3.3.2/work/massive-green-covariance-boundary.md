# A massive lattice Green comparison with oscillating scale ratios

Research date: 2026-10-06. Ising unit 3.3.2, thirteenth batch. This is a comparison of explicitly listed covariance conditions. It is not a counterexample to the critical nearest-neighbor Ising scaling-limit conjecture. No Ising Gibbs specification, unit-spin identity, critical-temperature family, random-current law, or four-point inequality is asserted for the constructed covariance.

The starting scalar construction is [envelope-information-boundary.md](envelope-information-boundary.md), equations (EB1)–(EB21). Its proof is retained separately. The construction below preserves coordinate and diagonal lattice reflection positivity, as well as the displayed two-point infrared, monotonicity and critical lower-bound conditions. Nevertheless it has no regularly varying Gaussian susceptibility and no positive finite pure-power variance amplitude. The proof uses the nearest-neighbor massive Green function; every kernel estimate used below is derived here.

## 1. Statement and the scalar input

Put \(\Lambda_n=[-n,n]^3\cap\mathbb Z^3\). There exists a translation-invariant covariance \(G_*(x-y)\), \(G_*(0)=1\), with the following properties.

* \(G_*(x)>0\), \(G_*(x)\to0\), and \(G_*\) is invariant under signed coordinate permutations.
* It is positive definite, and its covariance reflection form is positive for coordinate site and bond reflections and for diagonal site reflections \(x_i=\pm x_j+c\), \(c\in\mathbb Z\).
* For \(q_*(n)=G_*(ne_1)\), \(q_*\) is nonincreasing and
  \[
  q_*(\|x\|_1)\le G_*(x)\le q_*(\|x\|_\infty)
  \le \frac{C}{1+\|x\|_\infty}.
  \tag{MG1}
  \]
* Its nonnegative Fourier density is coordinatewise nonincreasing on \([0,\pi]^3\), satisfies \(\widehat G_*(k)\le C/\omega(k)\), where \(\omega(k)=2\sum_i(1-\cos k_i)\), and \(u^2\widehat G_*(ue_1)\) is nondecreasing for \(0<u\le\pi\).
* With \(\chi_*(n)=\sum_{\Lambda_n}G_*(x)\) and \(J_*(n)=\sum_{k=0}^n(k+2)q_*(k)\), there is a fixed \(c>0\) such that
  \[
  q_*(n)\,[\chi_*(4n)+nJ_*(4n)]\ge c,\qquad n\ge1.
  \tag{MG2}
  \]
  This is the displayed critical lower-bound form used by the Gaussian memory argument. The comparison kernel is not assigned an Ising inverse temperature.
* The exact Gaussian sum
  \[
  H_*(N)=\sum_xG_*(x)e^{-|x|^2/(4N^2)}
  \tag{MG3}
  \]
  is analytic for all real \(N>0\), is a completely monotone Laplace transform in \(1/(4N^2)\), and has \(0\le d\log H_*/d\log N\le3\). It satisfies the all-ratio sliding upper bound \(H_*(M)/M^2\le C H_*(N)/N^2\) for \(M\ge N\ge1\).
* Both \(H_*(N)\) and \(\chi_*(\lfloor N\rfloor)\) have logarithmic exponent \(3/2\) and grow faster than \(N^{4/3}\). For every fixed \(\eta>0\),
  \[
  \lim_{T\to\infty}\frac1T
  \left|\{t\in[0,T]:H_*(e^t)e^{-3t/2}\ge\eta\}\right|=\frac23,
  \tag{MG4}
  \]
  while \(\liminf H_*(N)/N^{3/2}=0\) and \(\limsup H_*(N)/N^{3/2}=\infty\).
* For every fixed \(\lambda>1\), two sequences tending to infinity satisfy respectively
  \[
  \frac{H_*(\lambda N_j)}{H_*(N_j)}\longrightarrow\lambda^2,
  \qquad
  \frac{H_*(\lambda N'_j)}{H_*(N'_j)}\longrightarrow1.
  \tag{MG5}
  \]

These statements refer to this constructed covariance and to the listed necessary conditions only. They do not assert that every necessary condition on an Ising two-point function has been preserved.

Here is the scalar input in the notation needed for the proof. The EB construction starts its \(j\)-th cycle at time \(t_j\), with \(t_1=0\), \(y(t_j)=1\), \(W(t_j)=1+\delta_j\), \(0\le\delta_j\le1\), and peak \(P_j=e^j\). Its falling interval ends at the unique \(s_j>0\) satisfying
  \[
  1=(2e^{2j}+\delta_j)e^{-2s_j}-e^{2j}e^{-3s_j}.
  \tag{MG6}
  \]
The subsequent recovery lasts \(r_j=3s_j-2j\), and \(t_{j+1}=t_j+4s_j\). In particular
  \[
  s_j=j+\tfrac12\log2+O(e^{-j}),\quad
  t_j=2j^2+O(j),\quad
  e^{2j-2s_j}\ge\frac13.
  \tag{MG7}
  \]
The last bound follows directly from (MG6), since \(1\le(2e^{2j}+\delta_j)e^{-2s_j}\).

Set
  \[
  a_j=e^{-t_j/2},\qquad R_j=e^{t_j+2j},\qquad A_j=a_jR_j^2.
  \tag{MG8}
  \]
Then
  \[
  \frac{a_{j+1}}{a_j}=e^{-2s_j},\qquad
  \frac{A_{j+1}}{A_j}=e^{6s_j+4},\qquad
  a_ja_{j+1}R_j=e^{2j-2s_j}\ge\frac13.
  \tag{MG9}
  \]
All sums of \(a_j\) converge. With \(\mathsf H(e^t)=e^{3t/2}y(t)\), the EB construction gives exactly
  \[
  \mathsf H(N)=\max_{j\ge1}\min(a_jN^2,A_j),\qquad N\ge1,
  \tag{MG10}
  \]
and consequently
  \[
  \mathsf H(N)\le\sum_{j\ge1}a_j\min(N^2,R_j^2)
  \le C\mathsf H(N).
  \tag{MG11}
  \]

For completeness, between \(R_j\) and \(R_{j+1}\), earlier summands in the maximum have reached heights at most \(A_j\), and later unsaturated summands have slopes at most \(a_{j+1}\). Thus the maximum is \(\max(A_j,a_{j+1}N^2)\); its transition occurs at \(\log N=t_j+2j+s_j\), exactly the end of the falling EB interval. On \([1,R_1]\) it is \(a_1N^2\). Past heights and future slopes form uniformly summable geometric sequences by (MG9), which proves (MG11). This also proves that the maximum, divided by \(N^2\), is nonincreasing.

## 2. The massive nearest-neighbor kernel

Let
  \[
  (-\Delta f)(x)=\sum_{i=1}^3[2f(x)-f(x+e_i)-f(x-e_i)],
  \quad C_R=(R^{-2}-\Delta)^{-1},\qquad R\ge1.
  \tag{MG12}
  \]
Its translation-invariant kernel is
  \[
  C_R(x)=\int_0^\infty e^{-t/R^2}p_t(x)\,dt,\qquad
  \widehat C_R(k)=\frac1{R^{-2}+\omega(k)}.
  \tag{MG13}
  \]
Here \(p_t\) is the law of the continuous-time walk with generator \(\Delta\): its coordinates are independent differences of two independent Poisson variables of mean \(t\). The Fourier formula follows from their characteristic functions and the elementary Laplace integral. It also establishes positive definiteness. In particular,
  \[
  \sum_xC_R(x)=R^2,\qquad
  E|X_t|^2=6t,\qquad
  p_t(x)\le p_t(0)\le C(1+t)^{-3/2}.
  \tag{MG14}
  \]
The final bound follows in one dimension by integrating \(e^{-2t(1-\cos u)}\) over \([-\pi,\pi]\), using \(1-\cos u\ge c u^2\), and then taking the product. The pointwise maximum at zero also follows from the absolute value of the one-dimensional Fourier integral.

### 2.1 The required monotonicity and lower estimate

For \(t>0\), the one-dimensional sequence \(b_t(n)=P(\operatorname{Pois}(t)-\operatorname{Pois}(t)=n)\) is positive, even and log-concave in \(n\). An elementary verification is as follows. The sequence \(t^n/n!\), supported on nonnegative integers, has decreasing successive ratios. Its Toeplitz matrix has nonnegative minors of order two: after cancelling positive factors, this is precisely the comparison of products of successive ratios between two separated intervals. Reflection of the sequence has the same property. Products of these Toeplitz matrices preserve all order-two minors by the two-row Cauchy–Binet identity. Truncate the summation indices, apply that finite identity and then pass to the limit through nonnegative terms. The convolution of the positive and reflected Poisson sequences is therefore log-concave. The exponential normalizers do not alter these inequalities.

It follows that \(b_t(n)\) decreases for \(n\ge0\), and
  \[
  b_t(a)b_t(b)\ge b_t(a+b)b_t(0),\qquad a,b\ge0.
  \tag{MG15}
  \]
Indeed, \(b_t(n+1)/b_t(n)\) decreases, so the product of its first \(b\) ratios is at least the product starting at \(a\). Since \(p_t(x)=\prod_i b_t(x_i)\), iteration of (MG15), followed by positive integration, gives
  \[
  C_R(\|x\|_1e_1)\le C_R(x)\le C_R(\|x\|_\infty e_1).
  \tag{MG16}
  \]
The axis kernel is nonincreasing.

For \(t\ge1\) and \(|n|\le\sqrt t\), one also has \(b_t(n)\ge c/\sqrt t\). To verify it directly, express it as the convolution of two Poisson mass functions. Restrict the first integer to an interval of length \(c\sqrt t\) centered at \(t-n/2\). Both Poisson arguments then differ from \(t\) by at most \(C\sqrt t\). The usual factorial bounds
\(\sqrt{2\pi k}(k/e)^k\le k!\le C\sqrt{k}(k/e)^k\) give a lower bound \(c/\sqrt t\) for each Poisson mass when \(t\) is larger than a fixed constant; the finitely bounded range is covered by positivity and continuity. There are at least \(c\sqrt t\) terms. Their sum proves the claim.

For \(1\le n\le R\), integrate \(p_t(ne_1)\ge c t^{-3/2}\) over \(t\in[n^2,2n^2]\). The killing factor is at least \(e^{-2}\), so
  \[
  C_R(ne_1)\ge c/n,\qquad 1\le n\le R.
  \tag{MG17}
  \]
There are also constants \(0<c<C<\infty\) with
\(c\le C_R(0)\le C\) for all \(R\ge1\): retain \(t\in[0,1]\) for the lower bound, and integrate (MG14) for the upper bound.

### 2.2 Uniform Gaussian and box crossover estimates

Write
  \[
  H_R(N)=\sum_x C_R(x)e^{-|x|^2/(4N^2)},\qquad
  \chi_R(n)=\sum_{\Lambda_n}C_R(x).
  \tag{MG18}
  \]
For all \(R,N\ge1\), with \(n=\lfloor N\rfloor\),
  \[
  c\min(N^2,R^2)\le H_R(N),\ \chi_R(n)
  \le C\min(N^2,R^2).
  \tag{MG19}
  \]
The upper bound \(R^2\) is (MG14). For the other upper bound, (MG14) and the Gaussian sum bound \(\sum_xe^{-|x|^2/(4N^2)}\le CN^3\) give
  \[
  E e^{-|X_t|^2/(4N^2)}
  \le\min(1,CN^3(1+t)^{-3/2}).
  \]
Integrating the right side over \(t\ge0\) gives \(CN^2\). Replacing the Gaussian sum by the number of sites in \(\Lambda_n\) proves the box upper bound.

For the Gaussian lower bound, Jensen gives
\(E e^{-|X_t|^2/(4N^2)}\ge e^{-3t/(2N^2)}\). Integrate over \(0\le t\le c\min(N^2,R^2)\). For the box lower bound, \(n\ge N/2\), and Markov's inequality with \(E|X_t|^2=6t\) gives \(P(X_t\in\Lambda_n)\ge1/2\) when \(t\le cN^2\). Integrate over the same shortened interval. These arguments include bounded \(N,R\).

The box upper bound and (MG16) now give \(C_R(ne_1)\le C/(1+n)\), uniformly in \(R\). For \(n\ge6\), every point of \(\Lambda_{\lfloor n/3\rfloor}\) has \(\ell^1\) distance at most \(n\), so that box contains at least \(cn^3\) terms no smaller than \(C_R(ne_1)\). Its total is at most \(Cn^2\). Bounded \(n\) follows from \(C_R(0)\le C\). This proves the uniform real-space infrared bound without importing an off-diagonal heat-kernel estimate.

### 2.3 Exact limiting constants at the two ends

If \(N\to\infty\) and \(N/R\to0\), then
  \[
  H_R(N)/N^2\longrightarrow2.
  \tag{MG20}
  \]
Set \(t=N^2s\) in (MG13), and write \(F_N(s)=E e^{-|X_{N^2s}|^2/(4N^2)}\). The exact Fourier representation of the Gaussian gives
  \[
  F_N(s)=\pi^{-3/2}\int_{\mathbb R^3}
  e^{-|u|^2}e^{-N^2s\omega(u/N)}\,du
  \longrightarrow (1+s)^{-3/2}.
  \tag{MG21}
  \]
The first convergence is dominated by \(e^{-|u|^2}\). Also
\(F_N(s)\le\min(1,Cs^{-3/2})\) for \(N\ge1\), by (MG14). This bound is integrable on \(s>0\), so a second dominated-convergence argument proves (MG20), since \(\int_0^\infty(1+s)^{-3/2}ds=2\).

At the opposite end there is an explicit bound, valid without taking \(R\to\infty\):
  \[
  0\le1-\frac{H_R(N)}{R^2}
  \le\frac32(R/N)^2.
  \tag{MG22}
  \]
Use \(1-e^{-v}\le v\) and \(E|X_t|^2=6t\), then integrate \(e^{-t/R^2}\). Thus \(H_R(N)/R^2\to1\) whenever \(R/N\to0\).

## 3. Reflection positivity, including diagonal planes

Only covariance reflection positivity is needed: for each allowed reflection \(\theta\), and every finitely supported real family \(c_x\) in one closed half lattice,
  \[
  \sum_{x,y}c_xc_y C_R(x-\theta y)\ge0.
  \tag{MG23}
  \]
Here is a finite Gaussian proof, which also specifies the geometry. In a large reflection-invariant box, take zero Dirichlet exterior and quadratic energy
  \[
  \frac12 R^{-2}\sum_x\phi_x^2+
  \frac12\sum_{\{x,y\}}(\phi_x-\phi_y)^2.
  \tag{MG24}
  \]
The edge sum includes edges to the fixed zero exterior. Its covariance is the killed-walk version of (MG13).

For a coordinate site reflection, or a diagonal site reflection \(x_i=\pm x_j+c\) with integer \(c\), every edge joining the two strict sides would have to change the integer defining that plane by at least two. A nearest-neighbor edge changes it by at most one. Hence no such edge exists. Conditional on the field on the fixed plane, the two strict-side fields are independent and have reflected laws. For a linear test \(F\) of one side, the reflection form is therefore \(E[(E(F\mid\phi_{\rm plane}))^2]\ge0\). Tests using points on the plane obey the same conditional identity.

For a coordinate bond reflection, crossing edges form matched pairs \(x,\theta x\). Split (MG24) into two reflected half energies and a cross term \(-\sum_x\phi_x\phi_{\theta x}\). Expanding
\(\exp(\sum_x\phi_x\phi_{\theta x})\) gives a sum of products of identical half integrals, each a square divided by positive factorials. The expansion is justified absolutely: \(|ab|\le(a^2+b^2)/2\), while the strictly positive mass leaves an integrable Gaussian factor after this bound. This proves the same reflection inequality. Exhaust the lattice through such symmetric boxes. The killed-walk kernels increase to \(C_R\); fixed finite reflection forms converge entry by entry. Equation (MG23) follows.

Affine signed-permutation reflections preserving the cubic nearest-neighbor lattice have precisely these coordinate or diagonal plane types. It is enough for the conclusions to retain the explicit list above; no continuous rotation or arbitrary continuum-plane reflection is inferred.

## 4. Forming the mixture and checking the listed conditions

Define
  \[
  D=\sum_{j\ge1}a_j C_{R_j}(0),\qquad
  G_*(x)=D^{-1}\sum_{j\ge1}a_j C_{R_j}(x).
  \tag{MG25}
  \]
The constant \(D\) is finite and strictly positive, by (MG9), (MG14) and (MG17)'s onsite counterpart. The series converges uniformly in \(x\). Positivity, cubic symmetry, positive definiteness, all reflection forms (MG23), (MG1) and decay follow by positive summation. In particular, adding diagonal reflection positivity does not destroy the scalar scale oscillations.

The Fourier density is the nonnegative \(L^1\) function
  \[
  \widehat G_*(k)=D^{-1}\sum_j
  \frac{a_j}{R_j^{-2}+\omega(k)}
  \le \frac{D^{-1}\sum_j a_j}{\omega(k)}
  \quad(k\ne0).
  \tag{MG26}
  \]
It is integrable in dimension three, and the mixture/transform interchange is justified by positivity of these spectral densities and finite onsite mass. Each denominator increases with every \(|k_i|\) in \([0,\pi]\). For \(u\in(0,\pi]\),
\(u^2/(m^2+2(1-\cos u))\) increases: its derivative has the sign of
\[
  2m^2+4(1-\cos u)-2u\sin u
  =2m^2+4\sin(u/2)[2\sin(u/2)-u\cos(u/2)]\ge0.
\]
This verifies both stated Fourier monotonicities.

By (MG19) and (MG11),
  \[
  H_*(N)\asymp\chi_*(\lfloor N\rfloor)
  \asymp\sum_j a_j\min(N^2,R_j^2)
  \asymp\mathsf H(N),\qquad N\ge1.
  \tag{MG27}
  \]
Constants include the single fixed \(D\). The all-ratio sliding inequality follows because every function \(\min(N^2,R_j^2)/N^2\) is nonincreasing.

The analyticity and complete Laplace monotonicity in (MG3) follow from its positive Gaussian series, locally normally convergent when the real part of \(1/(4N^2)\) is positive. Its logarithmic derivative is nonnegative. For the upper bound, the periodized Fourier formula is
  \[
  \frac{H_*(N)}{N^3}
  =\pi^{-3/2}\int_{\mathbb R^3}
  e^{-N^2|k|^2}\widehat G_*(k\bmod2\pi)\,dk.
  \tag{MG28}
  \]
The constant follows from Poisson summation with the Fourier convention in (MG13). The integrand is nonnegative, and differentiation is justified locally by Gaussian domination and the integrable periodic singularity. Thus \(H_*(N)/N^3\) decreases and \(d\log H_*/d\log N\le3\). No pointwise slope bound of two is transferred from the nonsmooth scalar model to this analytic kernel.

To check (MG2), take an integer \(n\) with \(R_j\le n<R_{j+1}\). Equation (MG17) for the next mass gives
\(q_*(n)\ge c a_{j+1}/n\). For the previous mass, retain integers \(k\in[R_j/2,R_j]\), which lie below \(4n\). Equation (MG17) gives
\(J_*(4n)\ge c a_jR_j\). Hence
  \[
  q_*(n)\,nJ_*(4n)\ge c a_ja_{j+1}R_j\ge c/3.
  \tag{MG29}
  \]
There are finitely many positive integers below \(R_1=e^2\); their strictly positive products supply the same assertion after reducing \(c\). The additional term \(\chi_*(4n)\) is nonnegative. This proves the exact displayed lower-bound form for every \(n\ge1\).

The EB logarithmic exponent and the upper and lower threshold inclusions in (MG27) prove (MG4), the two amplitude extrema and the \(N^{4/3}\) growth assertions. In particular, for each fixed \(\eta\), the set in (MG4) is sandwiched between EB threshold sets at two different fixed positive thresholds; each of those has density exactly \(2/3\).

## 5. Two actual ratio limits, rather than only comparability

Set
  \[
  N_j=e^{t_j+j},\qquad N'_j=R_j e^{s_j/2}.
  \tag{MG30}
  \]
Then \(N_j/R_j=e^{-j}\to0\) and \(R_j/N'_j=e^{-s_j/2}\to0\). Fix \(\lambda>1\). For \(N=N_j\), all earlier terms in \(D H_*(N)\) are bounded by \(C A_{j-1}\), and all later terms by \(C a_{j+1}N^2\). The same bounds hold at \(\lambda N\), with a constant depending only on \(\lambda\). Their ratios to \(a_jN^2\) tend to zero:
  \[
  \frac{A_{j-1}}{a_jN_j^2}
  =e^{-2(r_{j-1}+j)}\longrightarrow0,\qquad
  \frac{a_{j+1}}{a_j}=e^{-2s_j}\longrightarrow0.
  \tag{MG31}
  \]
The first formula uses the preceding crossing location \(t_j-r_{j-1}\), where \(A_{j-1}=a_j e^{2(t_j-r_{j-1})}\); it concerns \(j\ge2\). By (MG20), the \(j\)-th term is \(2a_jN^2(1+o(1))\). This proves the first limit in (MG5).

At \(N=N'_j\), the \(j\)-th term is \(a_jR_j^2(1+o(1))=A_j(1+o(1))\), by (MG22), at both \(N\) and \(\lambda N\). The other terms are negligible since
  \[
  \frac{A_{j-1}}{A_j}=e^{-(6s_{j-1}+4)}\to0,\qquad
  \frac{a_{j+1}(N'_j)^2}{A_j}=e^{-s_j}\to0.
  \tag{MG32}
  \]
This proves the second limit. The two distinct limits establish failure of regular variation; the comparability statement (MG27) alone would not have established it.

If this covariance is used to define the quadratic Gaussian-source variance
  \[
  V_*(N)=\sum_{x,y}G_*(x-y)
  e^{-(|x|^2+|y|^2)/(2N^2)},
  \tag{MG33}
  \]
completion of the square and Poisson summation give
\[
  V_*(N)=\pi^{3/2}N^3H_*(N)
  [1+O(e^{-cN^2})].
  \tag{MG34}
\]
The relative error is uniform in every displacement, so positivity allows summation. Thus \(V_*\) has logarithmic exponent \(9/2\), but \(V_*/N^{9/2}\) has lower limit zero and upper limit infinity. A different power cannot yield a positive finite amplitude either, since such an amplitude would force its power to equal the logarithmic exponent.

## 6. Consequence for the research route

The original Ising variance-density theorem is a theorem about the actual model. Equations (MG1)–(MG34) are a separate logical boundary: Gaussian smoothing, positivity, the displayed infrared and monotonicity information, coordinate and diagonal covariance reflection positivity, susceptibility growth, and the particular critical lower-bound inequality do not together force regular variation or a fixed pure-power amplitude.

The covariance can of course define a centered Gaussian field. That observation does not provide a unit-spin Ising realization or the Ising four-point and current identities. In particular, a Gaussian realization has zero fourth cumulant and cannot be substituted into the native positive-Binder arguments. Conversely, no assertion is made here that every conceivable non-Gaussian realization with this covariance is impossible.

A successful proof for the original problem must therefore use additional structure or a sharper consequence of the model's existing structure. The actual signed scale primitive, the centered marked-current geometry, a quantitative multi-insertion cancellation, or a substantially sharper two-point theorem remain possible directions. This comparison does not choose among them or prove that only a four-point route can succeed. The original fixed normalization, full-sequence non-Gaussian limit and conformal covariance remain open.
