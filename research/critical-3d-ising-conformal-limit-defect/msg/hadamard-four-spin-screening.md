# Four-spin comparison under exact pair screening

Research date: 2026-10-08. The proposed comparison

\[
|U_4^\kappa(0,1,2,3)|\le -U_4^{|\kappa|}(0,1,2,3)
\tag{1}
\]

was the open target when this focused route was investigated. The later [general clock theorem](../work/signed-energy-product.md) proves it on every finite signed graph. This note retains an independent proof for an arbitrary-size family of frustrated hidden-spin models whose signed terminal two-point functions all vanish exactly. The proof uses a multiplicatively closed family of boundary weights and a concave quadratic inequality. It does not use a parameter scan or a partition-function ratio between the complete signed and positive systems.

Here

\[
U_4=m_{0123}-m_{01}m_{23}-m_{02}m_{13}-m_{03}m_{12}
\]

is the zero-field four-spin cumulant at four distinct terminals.

## Hidden block

Take four terminals and four hidden spins, with all sixteen terminal-hidden edges present and no other edges. Give the edges common magnitude \(h\ge0\) and sign matrix

\[
H=
\begin{pmatrix}
1&1&1&1\\
1&1&-1&-1\\
1&-1&1&-1\\
1&-1&-1&1
\end{pmatrix}.
\tag{2}
\]

Rows label hidden spins and columns label terminals. Summing a hidden spin gives a factor \(2\cosh(h(H\sigma)_r)\); the common factor \(2^4\) is irrelevant to the terminal law.

The eight terminal vectors of even parity are precisely the four rows of \(H\) and their negatives. Since \(HH^{\mathsf T}=4I\), their transformed vectors have one coordinate \(\pm4\) and three zero coordinates. Every odd-parity terminal vector has all four transformed coordinates equal to \(\pm2\). Therefore the normalized terminal law depends only on parity, with unnormalized weights

\[
W_{\mathrm{even}}=\cosh(4h)=d,\qquad
W_{\mathrm{odd}}=\cosh^4(2h)=\frac{(d+1)^2}{4}.
\tag{3}
\]

The second equality follows from \(\cosh^2(2h)=(d+1)/2\). In particular, every signed two-point function vanishes exactly, while the four-point function is nonzero whenever \(h>0\). This is an induced four-spin interaction with complete pair screening, rather than a four-terminal pair-interaction model.

## Closed trace family

Use \(m\) independent copies of the hidden block, all attached to the same four terminals. Their magnitudes \(h_1,\ldots,h_m\) may differ arbitrarily. There are no edges between distinct hidden blocks. Put

\[
a=\prod_{k=1}^m d_k,\qquad
b=\prod_{k=1}^m\frac{(d_k+1)^2}{4},
\qquad d_k=\cosh(4h_k)\ge1.
\tag{4}
\]

After tracing the hidden spins, the signed terminal weights are \(a\) on even parity and \(b\) on odd parity. Thus

\[
m_{ij}^\kappa=0\quad(i\ne j),\qquad
U_4^\kappa=\frac{a-b}{a+b}.
\tag{5}
\]

The allowed weights obey the useful interval constraint

\[
\boxed{\qquad
1\le a\le b\le\frac{(a+1)^2}{4}.
\qquad}
\tag{6}
\]

The lower bound follows factorwise from \((d+1)^2\ge4d\). To prove the upper bound, observe that

\[
\frac{1+r}{2}\frac{1+s}{2}
\le\frac{1+rs}{2},
\qquad r,s\ge1,
\]

because the difference of the right and left sides is \((r-1)(s-1)/4\). Induction gives

\[
\prod_k\frac{1+d_k}{2}\le\frac{1+\prod_kd_k}{2},
\]

and squaring proves (6). Consequently this family of admissible normalized traces is closed under multiplying independent block factors.

The theorem also allows an independent terminal gauge in each block. Such a gauge can interchange the two parity weights, while preserving their positive-reference magnitudes and keeping all pair correlations zero. Its induced four-spin coupling changes sign. The absolute value of the combined four-spin coupling is at most the sum of the absolute block couplings. Since \(\tanh\) is increasing, the coherent choice in (5) maximizes \(|U_4^\kappa|\) among these block gauges. It is therefore enough to prove (1) for the weights \(a,b\) above.

## Positive reference

In the absolute reference, every terminal-hidden edge in block \(k\) has coupling \(+h_k\). If \(S=\sigma_0+\sigma_1+\sigma_2+\sigma_3\), its terminal factor is \(\cosh^4(h_kS)\). The product over blocks gives weights

\[
|S|=4:\ a^4,\qquad
|S|=2:\ b,\qquad
S=0:\ 1.
\tag{7}
\]

There are respectively two, eight, and six configurations in these classes. Put

\[
D=a^4,\qquad T=D+4b+3.
\]

Permutation symmetry makes every positive two-point function equal to \(q\), and direct spin summation gives

\[
q=\frac{D-1}{T},
\qquad
m_{0123}^+=\frac{D+3-4b}{T}.
\tag{8}
\]

Therefore

\[
-U_4^+
=3q^2-m_{0123}^+
=
\frac{2(D^2-6D-3+8b^2)}{T^2}.
\tag{9}
\]

All denominators in (5), (8), and (9) are strictly positive. The desired domination is exactly

\[
\frac{2(D^2-6D-3+8b^2)}{T^2}
\ge\frac{b-a}{b+a},
\qquad
a\le b\le\frac{(a+1)^2}{4}.
\tag{10}
\]

## Concave numerator

Multiplying (10) by the positive denominator \(T^2(a+b)\) gives the polynomial

\[
\begin{aligned}
N(a,b)
&=2(D^2-6D-3+8b^2)(b+a)-(b-a)(D+4b+3)^2\\
&=8(4a-a^4-3)b^2\\
&\quad+[a^8+(8a-18)a^4+24a-15]b
+3a(a^4-1)^2.
\end{aligned}
\tag{11}
\]

For \(a\ge1\), \(a^4+3\ge4a\); equivalently, the derivative of \(a^4-4a+3\) is nonnegative on this interval and its value at \(1\) is zero. Hence \(N(a,\cdot)\) is concave. Its minimum over the interval in (6) occurs at one of the two endpoints.

At the lower endpoint,

\[
N(a,a)=4a(a^2-1)^3(a^2+3)\ge0.
\tag{12}
\]

At the upper endpoint, write \(a=1+2r\) and \(b=(1+r)^2\), where \(r\ge0\). Exact expansion and factorization give

\[
\begin{aligned}
N(1+2r,(1+r)^2)
&=128r^3(1+r)^2\\
&\quad\times
(8+29r+48r^2+43r^3+20r^4+2r^5)
\ge0.
\end{aligned}
\tag{13}
\]

Thus (11) is nonnegative throughout (6). This proves (10), and therefore (1), for any number of the blocks with arbitrary finite magnitudes and independent terminal gauges. \(\square\)

The elementary expansion behind (13) has coefficient list

\[
(0,0,0,1024,5760,14592,21504,19712,10880,3072,256)
\]

in ascending powers of \(r\). One exact integer polynomial calculation checked this factorization; no coupling values were sampled.

## Consequence and limit

This family tests a specific screening mechanism that is absent from K4: the entire signed pair sector disappears, leaving a pure four-spin terminal interaction. The positive reference nevertheless controls that interaction after normalization, and the control survives multiplying arbitrarily many blocks of different strengths.

For a single weak block, put \(r=\cosh^2(2h)-1\). The two sides of (1) begin as

\[
|U_4^\kappa|=\frac12r^2-r^3+O(r^4),
\qquad
-U_4^+=\frac12r^2+7r^3+O(r^4).
\]

Thus the comparison is sharp to leading order, while the next term favors the positive reference. Equation (13) supplies its global sign for all finite \(h\), not only its small-coupling expansion.

This argument is a finite-graph theorem for the specified hidden-block construction. It does not itself establish a trace closure principle for arbitrary frustrated hidden components. The independent [general clock proof](../work/signed-energy-product.md) subsequently resolves the unrestricted comparison (1), its normalized current-phase form, and the coefficient-one energy bound; no hidden-block restriction is needed there.

## Review

The parent finite-audit agent independently checked the parity classes of the Hadamard block, all three positive-reference weight classes, the multiplicatively preserved interval, the independent terminal-gauge bound, and the concave-numerator reduction. The lower-endpoint factorization follows by setting \(z=a^2\) in \((z-1)^3(z+3)=z^4-6z^2+8z-3\). A separate exact integer expansion through `uv run` verified the degree-ten upper-endpoint identity (13) and its positive coefficient list. No coupling values were sampled. This review is independent of the later general theorem.
