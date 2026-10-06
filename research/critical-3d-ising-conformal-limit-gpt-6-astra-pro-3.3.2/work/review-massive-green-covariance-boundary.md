# Independent review of the massive Green covariance comparison

Research date: 2026-10-06. Reviewer: amplitude branch of Ising 3.3.2, batch 13. This new scratch review leaves both reviewed inputs, all canonical files, and every other unit unchanged. No simulation, numerical checker, or unexamined heat-kernel theorem is used.

## 1. Exact inputs and result of the review

The complete input MG is batch13-massive-green-covariance-boundary.md. The fully read original draft had SHA256 39774b01e64b06a1a21c135460774b8bf918ba77b7dd2b82e55993ba821a5b25 and 19,611 bytes. The final version has SHA256 **610d31682e90e3309ef717f495fc889c75312b1bec1380cd5dae5dabd96739e6**, 19,624 bytes, Git blob a3dc81b713e50e8b0baf19b5d947350a71fa4d20.

The final change adds the explicit condition \(t>0\) to the sentence asserting positivity of the one-dimensional Poisson-difference sequence. Reversing that single 13-byte addition exactly reconstructs the old SHA256 and byte count. No other byte differs. This resolves the degenerate \(t=0\) endpoint, which has a delta sequence and does not affect any time integral.

The scalar source EB, batch13-envelope-information-boundary.md, was read in full at SHA256 922950e23854262b67bc55d76b623afb604fa4eb66940ba0f92ef7b5e87a792e, 8,977 bytes, Git blob 32dc7012433ea6627e4672c5ecc4de3a6cad6f78. Its EB1–EB21 were independently checked. No self-review is used as authority.

**Verdict: MG1–MG34 pass, with exactly the comparison-kernel scope stated in the manuscript.** In particular:

* The massive Gaussian and box crossovers are uniform for real widths and masses in the specified range.
* The Poisson log-concavity argument, all listed covariance reflection forms, Fourier properties, and the displayed critical lower-bound form are valid.
* The two distinct scale-ratio limits follow from isolated dominant masses and exact endpoint constants. Comparability alone is not being used to infer them.
* The construction is not an Ising counterexample. It verifies a finite, explicitly listed set of covariance conditions; no Ising Gibbs specification, unit-spin moments, critical-temperature family, random currents, or positive fourth defect has been supplied.

Before reading MG, this reviewer independently derived the requested Gaussian crossover, both endpoint limits, and the axis lower bound. The independent axis proof below uses a transverse Fourier representation and avoids the factorial estimate used in MG. Sections 2–10 audit the full construction; Section 11 proves two additional comparison-kernel properties requested by root, without changing MG.

## 2. The massive kernel from elementary Poisson walks

Use the same Laplacian convention as MG:
\[
(-\Delta f)(x)=\sum_{i=1}^3[2f(x)-f(x+e_i)-f(x-e_i)],
\quad
\omega(k)=2\sum_i(1-\cos k_i),
\quad C_R=(R^{-2}-\Delta)^{-1},\ R\ge1.
\]

Let the three coordinates of \(X_t\) be independent differences of independent Poisson variables of mean \(t\). Its characteristic function is
\[
Ee^{ik\cdot X_t}=e^{-t\omega(k)},
\]
and Fourier inversion on the lattice gives
\[
p_t(x)=P(X_t=x)
=(2\pi)^{-3}\int_{[-\pi,\pi]^3}e^{-t\omega(k)}e^{-ik\cdot x}\,dk.
\]
The elementary Laplace integral therefore yields
\[
C_R(x)=\int_0^\infty e^{-t/R^2}p_t(x)\,dt,\qquad
\widehat C_R(k)=\frac1{R^{-2}+\omega(k)}.
\tag{A1}
\]
Positivity of the probability kernel and nonnegative spectral density prove pointwise positivity and positive definiteness, respectively. Every lattice displacement has positive probability for \(t>0\). Tonelli and the variance of independent Poisson differences give
\[
\sum_x C_R(x)=R^2,\qquad E|X_t|^2=6t.
\tag{A2}
\]

For \(|u|\le\pi\), \(1-\cos u\ge c u^2\). The absolute one-dimensional Fourier integral is consequently at most \(C(1+t)^{-1/2}\). Taking products gives
\[
0\le p_t(x)\le p_t(0)\le C(1+t)^{-3/2}.
\tag{A3}
\]
This is a direct integral bound, not an imported heat-kernel theorem. It is enough for all time-integral upper bounds below. The zero-jump event also gives \(p_t(0)\ge e^{-6t}\), and hence
\[
\frac17\le C_R(0)\le C\int_0^\infty(1+t)^{-3/2}dt<\infty
\qquad(R\ge1).
\tag{A4}
\]
Thus the later mixture normalization is uniformly nondegenerate.

## 3. Independent Gaussian and box bounds, and exact limiting constants

Write
\[
F_N(t)=E e^{-|X_t|^2/(4N^2)},\quad
H_R(N)=\int_0^\infty e^{-t/R^2}F_N(t)\,dt.
\]
The Gaussian lattice sum is at most \(CN^3\) for real \(N\ge1\), by factoring coordinates and comparing their tails with Gaussian integrals. A3 therefore gives
\[
F_N(t)\le\min\{1,CN^3(1+t)^{-3/2}\}.
\tag{A5}
\]
Its integral over \([0,N^2]\) is at most \(N^2\), and over the remaining times is at most \(CN^2\). Together with \(F_N\le1\),
\[
H_R(N)\le \min\{R^2,CN^2\}.
\]

Jensen's inequality applies to the convex function \(e^{-v}\), and A2 gives
\[
F_N(t)\ge e^{-3t/(2N^2)},\qquad
H_R(N)\ge
\frac1{R^{-2}+3/(2N^2)}
\ge\frac25\min(R^2,N^2).
\tag{A6}
\]
This proves the Gaussian part of MG19, with no lower heat-kernel estimate.

For the box \(\Lambda_n\), \(n=\lfloor N\rfloor\ge N/2\), the same upper bound follows from A3 and \(|\Lambda_n|\le CN^3\). For the lower bound,
\[
P(X_t\notin\Lambda_n)\le P(|X_t|^2>n^2)\le6t/n^2.
\]
Thus \(P(X_t\in\Lambda_n)\ge1/2\) for \(t\le N^2/48\). Integrate over
\([0,\min(R^2,N^2/48)]\), where the killing factor is at least \(e^{-1}\), to obtain the matching box lower bound. This explicitly includes bounded \(N,R\), and proves
\[
H_R(N)\asymp\chi_R(\lfloor N\rfloor)\asymp\min(N^2,R^2)
\tag{A7}
\]
with constants independent of both real parameters.

For the small-ratio endpoint, the Fourier representation of a Gaussian is
\[
e^{-|x|^2/(4N^2)}
=\pi^{-3/2}\int_{\mathbb R^3}e^{-|u|^2}e^{iu\cdot x/N}\,du.
\]
The integrable Gaussian permits taking the walk expectation inside. At \(t=N^2s\),
\[
F_N(N^2s)=\pi^{-3/2}\int_{\mathbb R^3}
e^{-|u|^2}e^{-N^2s\omega(u/N)}\,du
\longrightarrow(1+s)^{-3/2}.
\tag{A8}
\]
Here \(N^2\omega(u/N)\to|u|^2\) by the elementary cosine expansion, and the integrand is dominated by \(e^{-|u|^2}\). There is no local central-limit theorem hidden in the argument.

A5 supplies the second, time-integrable domination
\[
F_N(N^2s)\le\min(1,Cs^{-3/2}),\qquad N\ge1.
\]
Consequently, if \(N\to\infty\) and \(N/R\to0\),
\[
\frac{H_R(N)}{N^2}
=\int_0^\infty e^{-(N/R)^2s}F_N(N^2s)\,ds
\longrightarrow\int_0^\infty(1+s)^{-3/2}ds=2.
\tag{A9}
\]
The two dominated-convergence steps have different integration variables and different majorants; both are needed.

At the other endpoint, \(1-e^{-v}\le v\) gives
\[
0\le R^2-H_R(N)
\le\frac{3}{2N^2}\int_0^\infty t e^{-t/R^2}\,dt
=\frac{3R^4}{2N^2}.
\tag{A10}
\]
This proves MG22 without needing \(R\to\infty\). For any fixed \(\lambda>0\), A9 gives ratio \(\lambda^2\) when \(N/R\to0\), \(N\to\infty\), while A10 gives ratio one when \(R/N\to0\). Dividing all kernels at a fixed \(R\) by \(C_R(0)\) would not change either ratio and would preserve A7 by A4.

## 4. Poisson total positivity and the real-space comparison

The following supplies the support and infinite-convolution details in MG's log-concavity argument. Put \(a_n=t^n/n!\) for \(n\ge0\) and \(a_n=0\) otherwise, with \(t>0\). Its positive successive ratios \(t/(n+1)\) decrease.

For a Toeplitz matrix \(T(a)_{ij}=a_{j-i}\), a minor with row difference \(d>0\), column difference \(e>0\), and smallest index \(h\), is
\[
a_{h+d}a_{h+e}-a_h a_{h+d+e}.
\tag{A11}
\]
If \(h<0\), its second product is zero, so the minor is nonnegative. If \(h\ge0\), the ratio comparison
\[
\frac{a_{h+d}}{a_h}\ge
\frac{a_{h+d+e}}{a_{h+e}}
\]
proves the same sign. Thus all order-two minors are nonnegative, including zeros caused by the support boundary. Reflection \(a_n\mapsto a_{-n}\) transposes its Toeplitz matrix, preserving the property.

For a finite set of intermediate indices, the determinant of a two-row, two-column product is the sum, over ordered pairs of distinct intermediate indices, of the products of the corresponding two minors. Every term is nonnegative. Increasing the finite index set, each convolution entry converges to its finite nonnegative infinite sum, so its two-by-two determinant also has a nonnegative limit. This justifies the two-row Cauchy–Binet step for these infinite Toeplitz matrices without an exchange of conditionally convergent determinants.

The Poisson-difference sequence \(b_t\) is the convolution of the positive and reflected Poisson sequences, multiplied by \(e^{-2t}\). Hence it is strictly positive, even, and log-concave. From \(b_t(0)^2\ge b_t(-1)b_t(1)=b_t(1)^2\), its first nonnegative-side ratio is at most one; all later ratios decrease. Thus \(b_t\) is nonincreasing on the nonnegative integers. For integer \(a,b\ge0\), multiplication of its first \(b\) ratios and those starting at \(a\) gives
\[
b_t(a)b_t(b)\ge b_t(a+b)b_t(0).
\tag{A12}
\]
For \(p_t(x)=\prod_i b_t(x_i)\), iteration yields
\[
p_t(\|x\|_1e_1)\le p_t(x)\le p_t(\|x\|_\infty e_1).
\]
Positive time integration proves MG16 and monotonicity of the axis kernel. The excluded \(t=0\) endpoint is harmless and the corresponding non-strict inequalities hold there as well.

### An exact Fourier alternative for the axis lower bound

This derivation is independent of the Stirling-bound route in MG. Put
\[
A(k_\perp)=R^{-2}+2(1-\cos k_2)+2(1-\cos k_3),
\quad
\cosh\tau(k_\perp)=1+A(k_\perp)/2.
\]
For \(\tau>0\), summing two geometric series gives
\[
\sum_{\ell\in\mathbb Z}e^{-|\ell|\tau}e^{i\ell u}
=\frac{\sinh\tau}{\cosh\tau-\cos u}.
\]
Extracting the \(n\)-th Fourier coefficient of the one-dimensional resolvent therefore proves
\[
C_R(ne_1)=\frac1{(2\pi)^2}
\int_{[-\pi,\pi]^2}\frac{e^{-n\tau(k_\perp)}}{2\sinh\tau(k_\perp)}
\,dk_\perp,\qquad n\ge0.
\tag{A13}
\]
This is an exact formula, with no asymptotic heat-kernel input.

For \(1\le n\le R\), restrict to \(|k_2|,|k_3|\le1/n\). Since \(2(1-\cos u)\le u^2\),
\[
A(k_\perp)\le3/n^2,\qquad
\tau(k_\perp)\le\sqrt{A(k_\perp)}\le\sqrt3/n.
\]
The second bound follows from \(\cosh\tau\ge1+\tau^2/2\). Also
\(\sinh\tau\le(\sinh\sqrt3)/n\) on this region. Thus its integrand is at least
\[
\frac{n e^{-\sqrt3}}{2\sinh\sqrt3}.
\]
The integration square has area \(4/n^2\), so
\[
C_R(ne_1)\ge
\frac{e^{-\sqrt3}}{2\pi^2\sinh\sqrt3}\,\frac1n
\qquad(1\le n\le R).
\tag{A14}
\]
This directly proves MG17 with a universal explicit lower constant. MG's Poisson-convolution argument also works: restricting to \(c\sqrt t\) central terms makes both Poisson masses at least \(c/\sqrt t\), and then integrating over \([n^2,2n^2]\) gives the same scale. Formula A13 supplies a fully elementary alternative avoiding the factorial estimate.

Finally, for \(n\ge6\) each point of \(\Lambda_{\lfloor n/3\rfloor}\) has \(\ell^1\) norm at most \(n\). By MG16 its kernel value is at least \(C_R(ne_1)\). The box has at least \(cn^3\) points and, by A7, total mass at most \(Cn^2\). Hence
\[
C_R(ne_1)\le C/n.
\tag{A15}
\]
A4 covers the bounded \(n\) range. This certifies the whole of MG1 for each kernel, before positive mixing.

## 5. Every listed covariance reflection form

The finite-volume argument in MG is valid for exactly its stated planes. Here are the details needed to check the geometry and the bond expansion.

Take a finite reflection-invariant set, impose zero exterior values, and use the Gaussian energy
\[
E(\phi)=\frac{R^{-2}}2\sum_x\phi_x^2+
\frac12\sum_{\{x,y\}}(\phi_x-\phi_y)^2,
\tag{A16}
\]
including edges from the set to its fixed zero exterior. Its positive Hessian is \(R^{-2}-\Delta_D\), and completing a finite-dimensional Gaussian integral gives covariance \((R^{-2}-\Delta_D)^{-1}\). Its Laplace representation is the continuous-time walk killed on leaving the set. This follows either from the finite matrix exponential or the same Poisson walk series with every exiting path removed.

For a coordinate site plane, or a diagonal plane \(x_i=\pm x_j+c\) with integer \(c\), the integer linear form defining the two sides changes by at most one on each nearest-neighbor edge. There is therefore no edge directly between the two strict sides. Conditional on the field on the fixed plane, the two strict-side fields are independent, with reflected conditional laws. For a linear test \(F\) supported in one closed half,
\[
E[F\,\theta F]=E\bigl[(E[F\mid\phi_{\rm plane}])^2\bigr]\ge0.
\tag{A17}
\]
Terms of \(F\) on the plane are measurable under the conditioning and cause no change in the identity.

For a coordinate bond plane, crossing edges are precisely pairs \(x,\theta x\). Splitting their energies gives
\[
E(\phi)=E_+(\phi_+)+E_+(\theta\phi_-)
-\sum_{x\ {\rm crossing}}\phi_x\phi_{\theta x}.
\]
Each half energy includes one half-square \(\phi_x^2/2\) for its crossing bond. Expanding the cross exponential yields terms whose two half integrals agree after reflection. Each term in \(E[F\,\theta F]\), before division by the partition function, is a square times positive inverse factorials.

Absolute interchange is justified rather than assumed: the absolute series is bounded by
\(\exp(\sum_x|\phi_x\phi_{\theta x}|)\), and
\[
|\phi_x\phi_{\theta x}|\le
\tfrac12(\phi_x^2+\phi_{\theta x}^2).
\]
This cancels at most the crossing half-squares. The positive mass term in each half remains and controls all polynomial factors from the linear tests and finite-dimensional integrals. Thus the square expansion is absolutely integrable.

Choose increasing finite sets symmetric under the desired affine reflection and exhausting the lattice. For fixed \(x,y,t\), killed-walk probabilities increase to \(p_t(x-y)\): every continuous-time sample path has finitely many jumps on a bounded interval and eventually lies inside an exhaustion set. Positive Laplace integration passes the corresponding covariance kernels increasingly to \(C_R\). For each finite test, the finitely many entries of its reflection form converge, so its nonnegative limit proves
\[
\sum_{x,y}c_xc_y C_R(x-\theta y)\ge0.
\tag{A18}
\]
Signed coordinate permutations preserving a cubic lattice hyperplane reflection yield exactly the coordinate and diagonal types stated by MG. No reflection through an arbitrary continuum plane is inferred. Positive mixtures preserve every reflection form A18, which completes the diagonal as well as coordinate covariance audit.

## 6. The complete scalar cycle input and the capped-power representation

The EB construction starts cycle \(j\) at \(t_j\), with \(y=1\), \(W=1+\delta_j\), \(0\le\delta_j\le1\), and peak \(P_j=e^j\). Direct substitution checks the increasing solution
\[
y=e^{u/2},\qquad W=e^{u/2}+\delta_j e^{-u/2}
\quad(0\le u\le2j)
\]
and the falling solution
\[
y=P_je^{-3s/2},\qquad
W=(2P_j+\delta_j/P_j)e^{-s/2}-P_je^{-3s/2}.
\]
Both obey \(W'=y-W/2\). During the falling phase the product is
\[
yW=(2e^{2j}+\delta_j)e^{-2s}-e^{2j}e^{-3s},
\]
whose derivative is strictly negative for \(s\ge0\), starts above one, and tends to zero. This proves uniqueness of \(s_j\) in MG6. The bounds
\[
j\le s_j\le j+\tfrac12\log(2+e^{-2j}),\qquad
s_j=j+\tfrac12\log2+O(e^{-j})
\tag{A19}
\]
follow directly, uniformly in \(\delta_j\).

At the valley \(v_j=e^{j-3s_j/2}<1\), the return solution is
\[
y=v_je^{r/2},\qquad W=y+(1-v_j^2)/y.
\]
It reaches \(y=1\) after \(r_j=3s_j-2j\), with next \(\delta_{j+1}=1-v_j^2\in(0,1)\). Hence
\[
t_{j+1}-t_j=4s_j,\quad
t_j=2j^2+O(j),\quad
\log v_j=-j/2-\tfrac34\log2+O(e^{-j}).
\tag{A20}
\]
The positivity and memory inequalities in EB hold throughout all three intervals by these explicit formulas.

Define \(a_j=e^{-t_j/2}\), \(R_j=e^{t_j+2j}\), \(A_j=a_jR_j^2\). Their exact ratios are
\[
\frac{a_{j+1}}{a_j}=e^{-2s_j},\qquad
\frac{A_{j+1}}{A_j}=e^{6s_j+4},\qquad
a_ja_{j+1}R_j=e^{2j-2s_j}\ge\frac13.
\tag{A21}
\]
The final inequality follows from
\(1\le(2e^{2j}+\delta_j)e^{-2s_j}\).
All \(a_j\) sum, and both earlier heights and future slopes form uniformly summable geometric tails, since \(s_j\ge j\ge1\).

On the rising part, \(\mathsf H(e^t)=e^{3t/2}y(t)\) has slope two in logarithmic coordinates. On the falling part it is constant \(A_j\). The next rise starts at \(t_j+2j+s_j\), precisely where \(A_j=a_{j+1}N^2\). Therefore
\[
\mathsf H(N)=\max_j\min(a_jN^2,A_j),\qquad N\ge1.
\tag{A22}
\]
Before \(R_1\) it equals \(a_1N^2\). Between \(R_j\) and \(R_{j+1}\), earlier capped terms are at most \(A_j\) and later uncapped slopes are at most \(a_{j+1}\), so the maximum is \(\max(A_j,a_{j+1}N^2)\). The geometric tails from A21 then give
\[
\mathsf H(N)\le\sum_j a_j\min(N^2,R_j^2)\le C\mathsf H(N).
\tag{A23}
\]
This verifies MG10–MG11 exactly; no smoothing of the scalar cycles is presumed.

For a fixed threshold \(\eta>0\), the sufficiently late \(j\)-th cycle spends exactly
\((8/3)(j-\log\eta)\) above it, while its duration is \(4s_j=4j+O(1)\). The first \(J\) cycles have total time \(2J^2+O(J)\) and high time \((4/3)J^2+O_\eta(J)\). An unfinished last cycle changes either count by only \(O(J)\). Thus every fixed threshold has full density \(2/3\), as EB states. Threshold equalities occur only at isolated phase times and have zero time measure.

The peaks \(e^j\) and valleys \(v_j\) prove the two amplitude extremes. On cycle \(j\), \(|\log y|\le Cj\), whereas \(t_j\asymp j^2\), so \(\log y=o(t)\). This proves the logarithmic exponent \(3/2\) and growth above \(N^{4/3}\), including every real scale.

## 7. Mixture, Fourier statements, Gaussian analyticity, and the critical form

Set
\[
D=\sum_j a_jC_{R_j}(0),\qquad
G_*(x)=D^{-1}\sum_j a_jC_{R_j}(x).
\]
A4 and summability of \(a_j\) make \(D\) finite and strictly positive. The series is uniform in \(x\), since \(0<C_R(x)\le C_R(0)\le C\). Positive summation preserves positive definiteness, cubic symmetry, A18, and the real-space bounds of Section 4. The uniform \(C/(1+\|x\|_\infty)\) bound implies decay to zero. Normalization gives \(G_*(0)=1\).

The nonnegative spectral density is
\[
\widehat G_*(k)=D^{-1}\sum_j\frac{a_j}{R_j^{-2}+\omega(k)}
\le\frac{D^{-1}\sum_j a_j}{\omega(k)}.
\tag{A24}
\]
The singularity \(1/\omega(k)\asymp|k|^{-2}\) is integrable in dimension three. Monotone integration also gives the correct finite onsite mass directly, so the transform interchange creates no atom at the origin. The density may be infinite at that single point, which is harmless for its \(L^1\) interpretation.

Every \(|k_i|\) increases its denominator on \([0,\pi]\). For \(0<u\le\pi\), differentiation of \(u^2/(m^2+2(1-\cos u))\) has the sign of
\[
2m^2+4\sin(u/2)\,[2\sin(u/2)-u\cos(u/2)]\ge0.
\]
For the last inequality, put \(v=u/2\) and note
\(\sin v-v\cos v\ge0\), since its derivative is \(v\sin v\ge0\). The positive mixture therefore has both Fourier monotonicities asserted in MG.

A7 and A23 prove
\[
H_*(N)\asymp\chi_*(\lfloor N\rfloor)
\asymp\sum_j a_j\min(N^2,R_j^2)\asymp\mathsf H(N).
\tag{A25}
\]
Every term \(\min(N^2,R_j^2)/N^2\) decreases, so the stated all-ratio sliding upper bound follows with one constant.

The Gaussian sum \(\sum_xG_*(x)e^{-s|x|^2}\) is locally normally convergent for \({\rm Re}\,s>0\), since \(G_*(x)\le1\). Its derivatives have alternating signs on positive real \(s\), by termwise differentiation of the positive series. This proves both real analyticity in \(N>0\) and complete Laplace monotonicity in \(s=1/(4N^2)\).

With the Fourier convention in A1, the exact periodized identity is
\[
\frac{H_*(N)}{N^3}
=\pi^{-3/2}\int_{\mathbb R^3}
e^{-N^2|k|^2}\widehat G_*(k\bmod2\pi)\,dk.
\tag{A26}
\]
The constant is checked by the Gaussian transform:
\((2\sqrt\pi N)^3/(2\pi)^3=\pi^{-3/2}N^3\).
The periodic singularity is integrable and the Gaussian controls its copies and all fixed local \(N\)-derivatives. The right side decreases with \(N\), while \(H_*\) itself increases. Hence
\[
0\le d\log H_*/d\log N\le3.
\]
This does not transfer the sharper piecewise slope-two bound of \(\mathsf H\) to the analytic Gaussian sum.

For the displayed critical inequality, choose \(j\) with \(R_j\le n<R_{j+1}\), \(n\) an integer. A14 for the next mass gives
\[
q_*(n)\ge cD^{-1}a_{j+1}/n.
\]
For \(J_*(4n)=\sum_{k=0}^{4n}(k+2)q_*(k)\), retain the integer interval \(R_j/2\le k\le R_j\). It lies below \(4n\), contains at least \(cR_j\) integers since \(R_j\ge e^2\), and each term from the \(j\)-th mass is at least \(cD^{-1}a_j\). Thus
\[
q_*(n)\,nJ_*(4n)\ge
cD^{-2}a_ja_{j+1}R_j\ge cD^{-2}/3.
\tag{A27}
\]
The finitely many \(1\le n<R_1\) have strictly positive products and can be included by reducing the constant. Adding the nonnegative susceptibility term proves exactly MG2. No inverse-temperature parameter or critical Ising family is assigned in this proof.

## 8. Transferring the density, exponents, and amplitude extremes

Let \(c\mathsf H\le H_*\le C\mathsf H\) denote the fixed constants in A25, and \(y(t)=e^{-3t/2}\mathsf H(e^t)\). For each \(\eta>0\),
\[
\{y>\eta/c\}\subseteq
\{e^{-3t/2}H_*(e^t)\ge\eta\}
\subseteq\{y\ge\eta/C\}.
\]
Both outside sets have full logarithmic-time density \(2/3\). This proves MG4 despite the fact that \(H_*\) need not equal a constant times \(\mathsf H\). The same comparability proves the logarithmic exponents and \(N^{4/3}\) growth of \(H_*\) and the box susceptibility. At EB valley times the upper comparison forces \(H_*/N^{3/2}\to0\), and at peak times the lower comparison forces it to infinity. These are the appropriate separate uses of the two inequalities.

Comparability does not establish a fixed-\(\lambda\) ratio limit. That stronger failure statement is checked next using the exact kernel limits.

## 9. Isolating the masses at both sequences

Fix \(\lambda>1\) and set
\[
N_j=e^{t_j+j},\qquad N'_j=R_je^{s_j/2}.
\]
Both tend to infinity. At \(N_j\), the \(j\)-th mass is in its small-ratio regime, since \(N_j/R_j=e^{-j}\). A9 gives its contribution
\[
a_jH_{R_j}(N_j)=2a_jN_j^2(1+o(1)),
\]
and the same formula holds at \(\lambda N_j\). The earlier masses sum to at most \(CA_{j-1}\), and the later ones to at most \(Ca_{j+1}N_j^2\), by A7 and the geometric tails in A21. The estimates hold at \(\lambda N_j\) with constants depending on \(\lambda\).

The previous cap crosses the next slope at \(t_j-r_{j-1}\), so
\[
A_{j-1}=a_je^{2(t_j-r_{j-1})},\qquad
\frac{A_{j-1}}{a_jN_j^2}=e^{-2(r_{j-1}+j)}\to0,
\quad
\frac{a_{j+1}}{a_j}=e^{-2s_j}\to0.
\tag{A28}
\]
Thus exactly one mass dominates both numerator and denominator, and
\[
\frac{H_*(\lambda N_j)}{H_*(N_j)}\to\lambda^2.
\tag{A29}
\]
The common normalization \(D\) cancels.

At \(N'_j\), the \(j\)-th mass is saturated: \(R_j/N'_j=e^{-s_j/2}\to0\), and A10 gives
\[
a_jH_{R_j}(N'_j)=A_j(1+o(1))
\]
at both \(N'_j\) and \(\lambda N'_j\). The normalized remainder bounds are
\[
\frac{A_{j-1}}{A_j}=e^{-(6s_{j-1}+4)}\to0,\qquad
\frac{a_{j+1}(N'_j)^2}{A_j}=e^{-s_j}\to0.
\tag{A30}
\]
Consequently
\[
\frac{H_*(\lambda N'_j)}{H_*(N'_j)}\to1.
\tag{A31}
\]
The two limits differ for every fixed \(\lambda>1\), proving failure of regular variation. No assumption about uniform errors in \(j\) beyond A9–A10 is missing: A9 applies along the actual sequence \(N_j\to\infty\), \(N_j/R_j\to0\), and A10 is already an explicit bound.

## 10. The quadratic variance and its pure-power obstruction

Let \(z=x-y\) in the double Gaussian variance. Completing the square gives
\[
\sum_x e^{-(|x|^2+|x-z|^2)/(2N^2)}
=e^{-|z|^2/(4N^2)}
\sum_xe^{-|x-z/2|^2/N^2}.
\]
Poisson summation makes the final sum
\[
\pi^{3/2}N^3
\sum_{k\in\mathbb Z^3}e^{-\pi^2N^2|k|^2}e^{-\pi i k\cdot z}
=\pi^{3/2}N^3[1+O(e^{-cN^2})].
\tag{A32}
\]
The error is uniform in \(z\), since its absolute value is bounded by the full nonzero Gaussian mode sum. Positivity of \(G_*(z)\) permits summation without a signed cancellation loss. This proves MG34:
\[
V_*(N)=\pi^{3/2}N^3H_*(N)[1+O(e^{-cN^2})].
\tag{A33}
\]
Its logarithmic exponent is \(9/2\). At that power its normalized amplitude has lower limit zero and upper limit infinity. A finite nonzero amplitude at any other power would contradict the logarithmic exponent. This establishes the actual quadratic-source statement of MG, not merely the analogous assertion for the nonsmooth scalar model.

## 11. Two further properties of this comparison covariance

These deductions are new review supplements requested by root; the frozen MG text is unchanged. They are properties of \(G_*\), with its single fixed normalization \(D\).

### 11.1 Axis logarithmic exponent and a stronger axis growth condition

For \(n\ge6\), the same box argument used in A15 yields
\[
q_*(n)\le
C\,\frac{\chi_*(\lfloor n/3\rfloor)}{n^3}.
\tag{A34}
\]
Since \(\log\chi_*(m)/\log m\to3/2\), this implies
\[
\limsup_{n\to\infty}\frac{\log q_*(n)}{\log n}\le-\frac32.
\]
For the lower bound choose \(R_j\le n<R_{j+1}\). A27's first estimate gives \(q_*(n)\ge c a_{j+1}/n\). If \(L=\log n\), then
\[
t_j+2j\le L<t_{j+1}+2(j+1),\qquad
t_{j+1}=t_j+4s_j,
\]
and A19 gives \(t_{j+1}\le L+2j+O(1)\). Therefore
\[
\log q_*(n)\ge -L-\tfrac12t_{j+1}+O(1)
\ge-\tfrac32L-j-O(1).
\tag{A35}
\]
As \(L\asymp j^2\), division by \(L\) proves the matching lower bound. Hence
\[
\boxed{\frac{\log q_*(n)}{\log n}\longrightarrow-\frac32.}
\tag{A36}
\]
In particular, for any fixed \(\varepsilon\in(0,1/2)\), eventually
\(q_*(n)\ge n^{-3/2-\varepsilon}\). It follows that
\[
\boxed{\frac{n^2q_*(n)}{\log n}\longrightarrow\infty.}
\tag{A37}
\]
This does not assert regular variation of the axis kernel; a logarithmic exponent is weaker.

### 11.2 Divergence of the bubble sum

Fix \(j\), and let \(r=\|x\|_1\) with \(1\le r\le R_j\). Retain only the \(j\)-th positive mass, then use the real-space comparison and A14:
\[
G_*(x)\ge D^{-1}a_j C_{R_j}(x)
\ge D^{-1}a_j C_{R_j}(re_1)
\ge cD^{-1}a_j/r.
\tag{A38}
\]
A three-dimensional \(\ell^1\) shell of radius \(r\) has at least \(cr^2\) lattice points. For example, already its nonnegative-coordinate part has \(\binom{r+2}{2}\) points. Summing the squared lower bound over shells gives
\[
\sum_{\|x\|_1\le R_j}G_*(x)^2
\ge cD^{-2}a_j^2\lfloor R_j\rfloor
\ge c'D^{-2}a_j^2R_j
=c'D^{-2}e^{2j}.
\tag{A39}
\]
Because \(R_j\to\infty\), these increasing-region partial sums are unbounded, and
\[
\boxed{\sum_{x\in\mathbb Z^3}G_*(x)^2=\infty.}
\tag{A40}
\]
The estimate uses one chosen mass at a time and no false inequality reversing a sum of squares. It strengthens the list of covariance properties preserved by the comparison. It still supplies neither an Ising realization nor Ising four-point/current identities.

## 12. Scope of the conclusion and provenance

The original Ising variance-density result remains a statement about the actual model. The MG construction now shows that the specified positive covariance, cubic symmetries, lattice coordinate and diagonal covariance reflection positivity, displayed infrared and monotonicity bounds, all-ratio sliding comparison, critical-form inequality, susceptibility growth, axis growth A37, and bubble divergence A40 can coexist with two distinct Gaussian scale-ratio limits and no finite positive pure-power quadratic variance amplitude.

This is a logical limitation of those listed conditions. It does not show that every consequence of an Ising Gibbs specification has been retained, or that a sharper consequence of the same specification cannot rule out the construction. In particular, a centered Gaussian realization has zero fourth cumulant and is incompatible with the native positive-Binder arguments; normalizing its covariance at zero does not turn its variables into unit spins. The review makes no claim that every non-Gaussian realization with this covariance is impossible.

All needed kernel estimates are proved in this review from Poisson variables, elementary Fourier and Gaussian integrals, positive finite Gaussian energies, and finite determinant algebra. The complete EB cycle formulas were independently checked above. No external heat-kernel bound, local central-limit theorem, reflection-positivity theorem, total-positivity theorem, or critical Ising theorem is invoked as an unchecked input. The factorial estimate in the main draft is bypassed by the exact Fourier lower bound A13–A14.

The accompanying source JSON preserves the final MG fingerprint, the verified one-sentence change from the completely read prior draft, the exact EB fingerprint, the independent derivation/read order, and the scope of the additional A36–A40 assertions. Executable use is confined to byte fingerprints and source metadata. No canonical edits, other-unit edits, or commits are made.
