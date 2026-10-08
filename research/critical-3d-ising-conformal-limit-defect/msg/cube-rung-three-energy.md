# Signed three-rung comparison on a cube family

Research date: 2026-10-08. Consider two identical ferromagnetic four-cycle layers, with common intralayer tangent \(t\in[0,1)\), joined by four rungs with tangents \((h,h,h,-h)\), \(h\in[0,1)\). For every triple of distinct rung energies, the absolute third cumulant is bounded by the eight Gaussian triangle contractions in the positive absolute-coupling reference.

This proves the comparison on the complete two-parameter family, not on general signed cubes. The proof reduces all probe choices to one explicit polynomial with a 79-coefficient nonnegative certificate. A separate exact calculation at the prescribed critically admissible point \(t=h=1/5\) checks the moment formulas. No parameter scan or general signed-energy re-audit is used.

## Layer trace and rung partition

Number the vertices of each square layer cyclically by \(0,1,2,3\), with negative rung \(3\). For one isolated positive layer, put

\[
a=\frac{t(1+t^2)}{1+t^4},
\qquad
b=\frac{2t^2}{1+t^4}.
\]

Its adjacent two-point function is \(a\), while its opposite two-point and four-point functions both equal \(b\). They satisfy

\[
a^2=\frac{b(1+b)}2,\qquad 0\le b<1.
\tag{1}
\]

Before specializing the four rung tangents \(z_0,z_1,z_2,z_3\), their normalized partition factor relative to the two independent layers is

\[
\begin{aligned}
D(z)
={}&1+a^2(z_0z_1+z_1z_2+z_2z_3+z_3z_0)\\
&+b^2(z_0z_2+z_1z_3)
+b^2z_0z_1z_2z_3.
\end{aligned}
\tag{2}
\]

Indeed, expand the four rung factors \(1+z_i\sigma_i\tau_i\). Odd layer moments vanish; each even source set contributes the square of its layer moment.

At \(z=(h,h,h,-h)\), all quadratic terms cancel. With \(w=h^2\),

\[
D_-=1-b^2w^2>0.
\tag{3}
\]

For three distinct rungs, the mixed coupling derivative of the full log partition is

\[
\operatorname{cum}(E_i,E_j,E_k)
=(1-w)^3\,
\partial_{z_i}\partial_{z_j}\partial_{z_k}\log D(z)
\big|_{z=(h,h,h,-h)}.
\tag{4}
\]

The individual rung \(\log\cosh\) factors have zero mixed derivative. It is essential that the three independent rung derivatives are taken before the common-magnitude specialization.

## Probe classes and domination

There are three geometric probe classes in this two-parameter family:

* \(A\): probes \(0,1,2\), omitting the negative rung.
* \(B\): probes \(0,2,3\), omitting the positive rung opposite the negative one.
* \(C\): probes \(1,2,3\), or its reflection \(0,1,3\), omitting an adjacent positive rung.

Direct differentiation of the multilinear polynomial (2) gives

\[
K_A=-M F_A,\qquad K_B=M F_B,\qquad K_C=M F_C,
\qquad
M=\frac{hb^2(1-w)^3}{D_-^3},
\tag{5}
\]

where

\[
\begin{aligned}
F_A&=(1+b)^2(1-bw)^2,\\
F_B&=(1+b)\left[
(1-3b)(1+b^2w^2)
+2b(1-b+2b^2)w
\right],\\
F_C&=-2b(1+b)(1-bw)^2.
\end{aligned}
\tag{6}
\]

These three classes need not have equal cumulants, but the first controls their magnitudes. Clearly \(|F_C|\le F_A\). The two exact identities

\[
F_A-F_B
=4b(1+b)(1-w)(1-b^2w)\ge0,
\tag{7}
\]

\[
F_A+F_B
=2(1-b^2)\left[(1-b^2)+b^2(1-w)^2\right]\ge0
\tag{8}
\]

show \(|F_B|\le F_A\). Thus every distinct-rung third cumulant has absolute value at most

\[
M F_A
=
\frac{hb^2(1-w)^3(1+b)^2}
{(1-bw)(1+bw)^3}.
\tag{9}
\]

All factors divided out in (9) are positive for finite \(t,h\).

## Positive-reference triangle

Define

\[
\begin{aligned}
P&=1+(2b+4b^2)w+b^2w^2,\\
S&=1+(1+5b)w+bw^2,\\
V&=1+3(1+b)w+bw^2,\\
C&=1+b+2bw,\\
E&=3+b+(1+3b)w.
\end{aligned}
\tag{10}
\]

Here \(P>0\) is the positive-reference normalized rung partition factor. The same layer-source expansion as in (2) yields the positive cube propagators

\[
G_{\mathrm{same},1}=\frac{aS}{P},
\qquad
G_{\mathrm{same},2}=\frac{bV}{P},
\qquad
G_{\mathrm{cross},1}=\frac{2ahC}{P},
\qquad
G_{\mathrm{cross},2}=\frac{hbE}{P}.
\tag{11}
\]

The subscript is the cyclic separation of the rung positions; “same” and “cross” indicate the two layers. Any three distinct rung positions have two adjacent separations and one opposite separation. Counting the eight labeled Gaussian triangle matchings therefore gives

\[
\begin{aligned}
\mathcal T_+
={}&2G_{\mathrm{cross},2}
\left(G_{\mathrm{same},1}^2+G_{\mathrm{cross},1}^2\right)\\
&+4G_{\mathrm{same},1}G_{\mathrm{cross},1}G_{\mathrm{same},2}\\
={}&\frac{hb^2(1+b)H}{P^3},
\end{aligned}
\tag{12}
\]

where

\[
H=E(S^2+4wC^2)+4SCV.
\tag{13}
\]

This is the same positive-reference envelope for all three signed probe classes.

For \(b,h>0\), comparing (9) and (12) and clearing positive denominators reduces the theorem to

\[
\boxed{
R(b,w):=
H(1-bw)(1+bw)^3
-(1-w)^3(1+b)P^3
\ge0.
}
\tag{14}
\]

Zero layer or rung coupling follows directly from (5), (12), or by continuity.

## One exact polynomial certificate

The polynomial (14) has degree \(7\) in \(b\) and degree \(9\) in \(w\). Set

\[
b=\frac{u}{1+u},\qquad
w=\frac{v}{1+v},
\qquad u,v\ge0,
\]

and clear denominators:

\[
Q(u,v)=(1+u)^7(1+v)^9
R\!\left(\frac{u}{1+u},\frac{v}{1+v}\right).
\tag{15}
\]

The following table gives every coefficient of \(Q\); row \(i\), column \(j\) is the coefficient of \(u^iv^j\).

| \(i\backslash j\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 6 | 92 | 538 | 1696 | 3274 | 4076 | 3302 | 1688 | 496 | 64 |
| 1 | 46 | 810 | 5280 | 18260 | 38254 | 51266 | 44420 | 24160 | 7520 | 1024 |
| 2 | 150 | 2982 | 21504 | 81180 | 183846 | 264350 | 244292 | 141024 | 46400 | 6656 |
| 3 | 270 | 5972 | 47296 | 193852 | 472234 | 724944 | 710888 | 433280 | 149888 | 22528 |
| 4 | 290 | 7048 | 60826 | 269244 | 701920 | 1143320 | 1180352 | 752128 | 270336 | 41984 |
| 5 | 186 | 4914 | 45792 | 217776 | 604776 | 1037984 | 1115264 | 729600 | 265216 | 40960 |
| 6 | 66 | 1878 | 18684 | 94856 | 279520 | 502080 | 552448 | 358400 | 122880 | 16384 |
| 7 | 10 | 304 | 3184 | 17024 | 53056 | 99328 | 109568 | 65536 | 16384 | 0 |

All 79 nonzero coefficients are positive. The table is produced by exact integer polynomial arithmetic in the [retained checker](../work/cube-rung-three-energy-certificate.py), with the raw and transformed coefficients retained in [its output](../work/cube-rung-three-energy-certificate.json). Explicitly, if \(R(b,w)=\sum r_{ij}b^iw^j\), then

\[
[u^rv^s]Q
=
\sum_{\substack{i\le r\\j\le s}}
r_{ij}\binom{7-i}{r-i}\binom{9-j}{s-j}.
\tag{16}
\]

Thus the table is a finite exact certificate on the whole continuous domain, not a set of sampled inequalities. Since the multiplier in (15) is positive and the substitution covers \([0,1)^2\), equations (14)–(16) prove the claimed comparison for every finite pair of coupling magnitudes.

The proof also allows any larger ferromagnetic reference \(J\ge|\kappa|\): every propagator in its triangle envelope is at least the corresponding absolute-reference propagator by ferromagnetic monotonicity.

## Prescribed-point calibration

At \(t=h=1/5\), a separate direct sum over the \(256\) spin configurations agrees exactly with (5) and (11). The three cumulants are

\[
K_A=-\frac{632736}{483736625},
\qquad
K_B=\frac{5874912}{6288576125},
\qquad
K_C=-\frac{3744}{19349465},
\]

and their common positive triangle envelope is

\[
\mathcal T_+=\frac{1333919816}{106833793625}.
\]

All three absolute cumulants are smaller than that envelope. The magnitudes correspond to \(\operatorname{atanh}(1/5)\), which is at most the cubic critical coupling by the degree-six tree lower bound. Hence this specified point is a critically dominated cubic calibration.

This single exact point checks the source normalization and probe classes; the all-magnitude theorem is supplied by the polynomial proof above.

## Execution provenance

From the repository root, the retained checker was executed as

~~~sh
uv run research/critical-3d-ising-conformal-limit-defect/work/cube-rung-three-energy-certificate.py
~~~

The process exited with code \(0\) and reported:

~~~text
Certified signed cube family: 79 nonnegative coefficients, degree (7, 9), minimum 6.
Coefficient SHA256: e6f640c85a50b682e0554a62908ddb32f7002d88a0ecd6a50f15ba84ccff5256
Script SHA256: a4fc76ded4b0e654e07ea04f2e85acb8dfa83844f9af34b779803d0166bc48b9
~~~

The script hash is computed from the executed file itself and is also stored in the output. No script edits followed that successful run. The coefficient hash uses ASCII compact JSON of the lexicographically sorted list of exponent pairs and nonzero integer coefficients. Only standard-library integer arithmetic is required.

## Scope

The graph is the actual cubic cube, with one negative rung and uniform positive couplings within each of the two classes of edges. It has several frustrated cycles and three disjoint rung probes with six distinct endpoints. The calculation excludes this structured two-parameter family as a counterexample.

It does not prove the arbitrary-signed Gaussian-triangle inequality on general multicyclic graphs, on a cube with unrestricted inhomogeneous couplings, or on an infinite frustrated row. Those conclusions do not follow from this certificate.

## Review

An independent reviewer checked the actual proof and retained script: the three signed probe classes and their derivatives, the positive layer-source numerators, the eight matching terms, the domination identities (7)–(8), every canceled positive factor, and the dictionary and binomial-transform implementation. The displayed 79-coefficient table agrees with the retained JSON, and selected corner coefficients were checked independently. The review passed without a rerun, parameter scan, or mathematical correction.
