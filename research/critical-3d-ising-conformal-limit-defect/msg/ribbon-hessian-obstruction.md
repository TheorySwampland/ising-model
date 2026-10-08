# A rectangle cost compatible with the present Hessian bounds

Research date: 2026-10-08. This note gives an explicit scalar counterexample to deriving a logarithmic strip pressure from the currently stated rectangular cost and curvature estimates alone. It is not an Ising model, a counterexample to a physical ribbon theorem, or an assertion that the example extends to a disorder free energy on every lattice cycle.

The example satisfies symmetry, nonnegativity, monotonicity, separate concavity and subadditivity, an area upper bound, a perimeter lower bound, the available perimeter-times-logarithm-squared upper bound, both aspect-ratio-sensitive pure second-difference bounds, a uniformly bounded mixed second difference, and a bounded fixed-width endpoint remainder. Nevertheless its strip pressure grows as the square of a logarithm.

## Construction

For real \(x,y\ge0\), put

\[
f(r)=\log^2(e+r)-1,
\qquad
\mathcal F(x,y)=(x+y)f\!\left(\frac{xy}{x+y}\right),
\tag{1}
\]

with \(\mathcal F(0,0)=0\). In particular \(\mathcal F(0,y)=\mathcal F(x,0)=0\). Every logarithm is natural. Write

\[
T=x+y,\qquad r=xy/T.
\]

The elementary derivative facts are

\[
f(0)=0,\qquad
f'(r)=\frac{2\log(e+r)}{e+r}>0,
\qquad
f''(r)=\frac{2[1-\log(e+r)]}{(e+r)^2}\le0.
\tag{2}
\]

Thus \(f\) is increasing and concave. The two bounds used below are

\[
0\le f'(r)\le\frac2e,
\qquad
0\le-rf''(r)\le\frac2e
\quad(r>0).
\tag{3}
\]

For the second, use \(\log(e+r)-1=\log(1+r/e)\le r/e\), giving \(r|f''(r)|\le2r^2/[e(e+r)^2]\le2/e\). The formula is smooth on the positive quadrant; the derivative bounds extend to its axes by limits. At the origin, \(\mathcal F(x,y)=(2/e)xy+O((x+y)^4)\), so the second derivatives needed here extend continuously there as well.

## Cost and strip pressure

Symmetry and nonnegativity are immediate. Since concavity and \(f(0)=0\) give \(f(r)\le(2/e)r\),

\[
0\le\mathcal F(N,M)\le\frac2e NM.
\tag{4}
\]

For integers \(N,M\ge1\), \(r\ge1/2\), so the perimeter lower bound is

\[
\mathcal F(N,M)\ge f(1/2)(N+M),
\qquad f(1/2)>0.
\tag{5}
\]

The global upper estimate is even a little more specific than the required one:

\[
\mathcal F(N,M)
\le(N+M)f(\min\{N,M\})
\le(N+M)\log^2(e+N+M).
\tag{6}
\]

In particular \(\mathcal F(N,N)/N^2\to0\). Multiplying \(\mathcal F\) by any fixed positive constant preserves every qualitative conclusion and changes only the constants in the displayed bounds.

The strip pressure is explicit:

\[
\boxed{\quad
\tau(M):=\lim_{N\to\infty}\frac{\mathcal F(N,M)}N
=f(M)=\log^2(e+M)-1.
\quad}
\tag{7}
\]

It is positive, increasing, and concave, and \(\tau(M)/M\to0\). But \(\tau(M)/\log(2+M)\to\infty\). Thus it does not obey an \(O(\log M)\) upper bound.

## Monotonicity and subadditivity

Direct differentiation gives

\[
\begin{aligned}
\mathcal F_x&=f(r)+\frac{y^2}{T}f'(r),&
\mathcal F_y&=f(r)+\frac{x^2}{T}f'(r),\\
\mathcal F_{xx}&=\frac{y^4}{T^3}f''(r),&
\mathcal F_{yy}&=\frac{x^4}{T^3}f''(r).
\end{aligned}
\tag{8}
\]

Consequently \(\mathcal F\) is increasing and separately concave. A nonnegative concave function \(g\) on \([0,\infty)\) with \(g(0)=0\) is subadditive: concavity gives \(g(a)\ge a g(a+b)/(a+b)\) and the analogous inequality for \(b\). Apply this separately in each side length to obtain

\[
\begin{aligned}
\mathcal F(N_1+N_2,M)&\le\mathcal F(N_1,M)+\mathcal F(N_2,M),\\
\mathcal F(N,M_1+M_2)&\le\mathcal F(N,M_1)+\mathcal F(N,M_2).
\end{aligned}
\tag{9}
\]

The same formulas imply the expected local area-cost control:

\[
0\le\mathcal F_x(x,y)\le\frac2e y,
\qquad
0\le\mathcal F_y(x,y)\le\frac2e x.
\tag{10}
\]

Indeed, substitute \(f(r)\le(2/e)r\) and \(f'\le2/e\) into (8).

## Pure curvature

Using (3) in (8), for \(x,y>0\),

\[
|\mathcal F_{yy}(x,y)|
\le\frac2e\frac{x^3}{y(x+y)^2}
\le\frac2e\min\left\{\frac xy,\frac{x^2}{y^2}\right\}.
\tag{11}
\]

For the second inequality, the first bound follows from \((x+y)^2\ge x^2\), while the second follows from \(xy\le(x+y)^2\). Interchanging \(x,y\) gives the other aspect-ratio bound. Both pure curvatures are nonpositive, not merely bounded in absolute value.

For an explicit lattice convention, define the forward second difference by

\[
\Delta_M^2\mathcal F(N,M)
=\mathcal F(N,M+2)-2\mathcal F(N,M+1)+\mathcal F(N,M),
\quad N\ge1,\ M\ge0.
\]

It is the integral of \(\mathcal F_{yy}\) against the unit-mass triangular kernel on \([M,M+2]\). For \(M\ge1\), every argument is at least \((M+1)/2\); equation (11) therefore gives a constant \(8/e<3\). For \(M=0\), use \(|f''(r)|\le2r/e^3\), \(r\le y\le2\), and \(N^4/(N+y)^3\le N\), to get \(|\mathcal F_{yy}(N,y)|\le4N/e^3\). Hence the uniform bound is

\[
\boxed{\quad
|\Delta_M^2\mathcal F(N,M)|
\le3\min\left\{\frac{N}{M+1},\frac{N^2}{(M+1)^2}\right\}.
\quad}
\tag{12}
\]

The identical assertion holds after interchanging \(N,M\). For the centered convention \(\mathcal F(N,M+1)-2\mathcal F(N,M)+\mathcal F(N,M-1)\), \(M\ge1\), the same denominator \(M+1\) works with constant 8: for \(M\ge2\), the integration interval is bounded below by \((M+1)/3\), giving \(18/e<8\); the \(M=1\) case follows from the same near-axis estimate. Thus the example matches either convention without changing the required powers or aspect-ratio dependence.

## Mixed curvature

The mixed derivative is

\[
\mathcal F_{xy}(x,y)
=f'(r)+\frac{x^2y^2}{T^3}f''(r)
=f'(r)+\frac{r^2}{T}f''(r).
\tag{13}
\]

Moreover,

\[
\frac{-rf''(r)}{f'(r)}
=\frac{r}{e+r}\left(1-\frac1{\log(e+r)}\right)\le1,
\qquad r/T\le1/4.
\]

Therefore

\[
0\le\frac34f'(r)\le\mathcal F_{xy}(x,y)
\le f'(r)\le\frac2e.
\tag{14}
\]

Integrating on a unit rectangle proves

\[
\boxed{\quad
0\le\Delta_N\Delta_M\mathcal F(N,M)\le\frac2e,
\quad N,M\ge0.
\quad}
\tag{15}
\]

This meets a uniform mixed-corner bound and therefore also any weaker \(C\log(2+\min\{N,M\})\) bound. A more restrictive, quantitatively decaying mixed response would be additional information; it is not assumed or refuted here.

## Fixed-width remainder

For every fixed integer \(N\ge1\), define

\[
b(N)=Nf(N)-N^2f'(N)\ge0.
\]

Concavity gives the exact all-length estimate

\[
\boxed{\quad
0\le\mathcal F(N,M)-M\tau(N)\le b(N),
\qquad M\ge0.
\quad}
\tag{16}
\]

For the lower bound, use \(f(r)\ge(r/N)f(N)\); for the upper bound, use the tangent inequality \(f(r)\le f(N)+(r-N)f'(N)\), with \(r-N=-N^2/(N+M)\). Taylor expansion also gives

\[
\mathcal F(N,M)=Mf(N)+b(N)+O_N(M^{-1}).
\tag{17}
\]

Thus a fixed-width \(O_N(\log M)\) endpoint remainder is satisfied with the stronger \(O_N(1)\) bound. That control still coexists with \(\tau(N)\asymp\log^2N\).

## Consequence and scope

The two pure curvature estimates, even when supplemented by nonnegative costs, separate concavity and subadditivity, symmetry, perimeter and area bounds, a uniform mixed-corner bound, and a bounded fixed-width endpoint remainder, do not force \(\tau(M)=O(\log M)\). For this example,

\[
\tau(2M)-\tau(M)\sim2\log2\,\log M,
\]

so a uniform bound on dyadic strip-pressure increments would be genuinely stronger than those premises. A sufficiently sharp decaying mixed response could also exclude the example, but must be established for the actual ribbon before being used.

For example, suppose an actual rectangle cost has its strip limits and satisfies

\[
|\Delta_N\Delta_M F(N,M)|\le\frac{C}{M+1}
\qquad\text{for every }N\ge M\ge1.
\tag{18}
\]

Telescope this difference in \(N\) and divide by \(N\). The finitely many initial terms vanish in the strip limit, giving \(|\tau(M+1)-\tau(M)|\le C/(M+1)\); summation then proves \(\tau(M)=O(\log M)\). A corresponding long-\(N\) Cesàro bound suffices as well. The example violates this stronger input, since \(\mathcal F_{xy}(N,M)\to f'(M)\sim2\log M/M\) as \(N\to\infty\).

This is an obstruction to the stated scalar deduction, not a constructed physical Gibbs state. In particular no extension of \(\mathcal F\) to all mod-two lattice cycles, all defect compositions, or all higher response identities is being claimed. The actual normalized correlation formulas may impose additional constraints absent from this list.
