# Axial response and curvature budget

Date: 2026-10-12. Status: exact identities and proved native bounds for the critical free nearest-neighbor Ising state in the [problem](../input/problem.md). No exponent, regular variation, or scaling limit is assumed. The full target remains unresolved.

This note continues the [axial curvature route](scaling-route.md). It uses its already scoped native inputs: the positive axial transfer representation, the bounds \(cn^{-2}\le q_n\le Cn^{-1}\), MMS, and critical bubble divergence. Their provenance is recorded in the inherited [axial spectral route](../../critical-3d-ising-conformal-limit-2/msg/scale-conformal.md#provenance). No new certification of the inherited Euclidean tangent theorem is needed here.

## Result

Write \(q_n=\langle\sigma_0\sigma_{ne_1}\rangle\), and for integers \(n\ge2\) set

\[
h_n=n\left(1-\frac{q_{n+1}}{q_n}\right),\qquad
K_n=n^2\frac{q_{n-1}-2q_n+q_{n+1}}{q_n},\qquad
b_n=q_n(1+h_n)=(n+1)q_n-nq_{n+1}.
\tag{1}
\]

The denominator \(1+h_n\) adapts the curvature to the local first difference. Put \(r_n=K_n/(1+h_n)\). There are native constants \(C,n_0\) such that, for all \(M\ge N\ge n_0\),

\[
0\le
\sum_{n=N}^M\frac{r_n}{n}
-\log\frac{b_{N-1}}{b_M}
\le C\frac{(1+\log N)^2}{N}.
\tag{2}
\]

The local estimates underlying this summable remainder are

\[
0\le h_n\le C(1+\log n),\qquad
0\le K_n\le C(1+\log n)h_n+C/n,\qquad
0\le r_n\le C(1+\log n).
\tag{3}
\]

In particular, the earlier pointwise \(K_n=O((\log n)^2)\) is retained, while its response-adjusted version has a finite logarithmic budget. The endpoint quantity has the same polynomial envelopes as the original correlation:

\[
cn^{-2}\le b_n\le Cn^{-1}.
\tag{4}
\]

For any fixed \(m\ge n_0\), define

\[
A_m(M)=\sum_{n=m}^M\frac{r_n}{n},\qquad
s_M=-\frac{\log q_M}{\log M}.
\tag{5}
\]

Then

\[
\frac{A_m(M)}{\log M}
=s_M+O\left(\frac{1+\log\log M}{\log M}\right),
\qquad
1\le\liminf_M\frac{A_m(M)}{\log M}
\le\limsup_M\frac{A_m(M)}{\log M}\le2.
\tag{6}
\]

Critical bubble divergence further gives

\[
\liminf_M\frac{A_m(M)}{\log M}\le\frac32.
\tag{7}
\]

There is also a bound on the frequency of large unadjusted curvature. For every threshold parameter \(p>0\),

\[
\boxed{
\sum_{\substack{m\le n<N\\K_n\ge p(p+1)}}\frac1n
\le\frac1p\log\frac1{q_N}+O_{p,m}(1).
}
\tag{8}
\]

Consequently the upper logarithmic density of \(\{n:K_n\ge p(p+1)\}\) is at most \(\min\{1,2/p\}\), and its lower logarithmic density is at most \(\min\{1,3/(2p)\}\). In particular,

\[
\boxed{\liminf_{n\to\infty}K_n\le\frac{15}{4}.}
\tag{9}
\]

The lower-density qualifier in the bubble consequence is essential. No bound by \(3/(2p)\) on the upper density is asserted.

## Spectral estimate

The inherited transfer representation is

\[
Q(t)=\int_{[0,\infty)}e^{-ts}\,d\mu(s),\qquad
Q(n)=q_n\quad(n\ge1),\qquad \mu([0,\infty))\le1.
\tag{10}
\]

A possible zero-transfer atom is absent from this measure and does not affect positive integer separations. Monotonic interpolation of the native integer bounds gives \(ct^{-2}\le Q(t)\le Ct^{-1}\) for large real \(t\). Positivity makes \(q_n\) decreasing and discretely convex, so \(h_n,K_n\ge0\).

Tilt by \(e^{-ns}\): let \(d\mu_n(s)=e^{-ns}d\mu(s)/q_n\), and write \(U=ns\). Then

\[
h_n=\mathbb E_{\mu_n}[n(1-e^{-s})],\qquad
K_n=\mathbb E_{\mu_n}[n^2(e^s-2+e^{-s})].
\tag{11}
\]

The spectral tail satisfies

\[
\mathbb P_{\mu_n}(U>u)
\le e^{-u/2}\frac{Q(n/2)}{q_n}
\le Cn e^{-u/2}.
\tag{12}
\]

Integrating its minimum with one gives \(\mathbb E U\le C(1+\log n)\). Since \(n(1-e^{-s})\le ns\), this proves the first estimate in (3).

For the second estimate choose \(L=16\log n\) and take \(n\) large enough that \(L/n\le1\). On \(s\le L/n\),

\[
n^2(e^s-2+e^{-s})
=n^2(1-e^{-s})(e^s-1)
\le eL\,n(1-e^{-s}).
\tag{13}
\]

On the complementary interval, use \(e^s-2+e^{-s}\le e^s\) and \(n/2-1\ge n/4\):

\[
\begin{aligned}
\mathbb E_{\mu_n}
\left[n^2(e^s-2+e^{-s})\mathbf1_{\{ns>L\}}\right]
&\le\frac{n^2}{q_n}
\int_{s>L/n}e^{-(n-1)s}\,d\mu(s)\\
&\le n^2e^{-L/4}\frac{Q(n/2)}{q_n}
\le Cn^3e^{-L/4}=C/n.
\end{aligned}
\tag{14}
\]

Equations (13)–(14) give \(K_n\le eLh_n+C/n\). Division by \(1+h_n\) proves the remaining estimates in (3). No spectral density or threshold asymptotic is used.

## Exact budget

Direct subtraction gives

\[
b_{n-1}-b_n=n(q_{n-1}-2q_n+q_{n+1}),\qquad
\frac{b_{n-1}}{b_n}=1+\frac{r_n}{n}.
\tag{15}
\]

In particular \(b_n\) is positive and decreasing. Telescoping yields the exact identity

\[
\sum_{n=N}^M\log\left(1+\frac{r_n}{n}\right)
=\log\frac{b_{N-1}}{b_M}.
\tag{16}
\]

For \(x\ge0\), \(0\le x-\log(1+x)\le x^2/2\). By (3), the difference between the two sides of (2) is therefore nonnegative and at most

\[
\frac12\sum_{n=N}^M\frac{r_n^2}{n^2}
\le C\sum_{n\ge N}\frac{(1+\log n)^2}{n^2}
\le C\frac{(1+\log N)^2}{N}.
\tag{17}
\]

This proves (2), uniformly in the upper endpoint, including the limit \(M\to\infty\) for the remainder alone. Both the main sum and the endpoint logarithm diverge in that limit.

For (4), let \(d_n=q_n-q_{n+1}\). Discrete convexity makes \(d_n\) nonnegative and decreasing. With \(j=\lfloor n/2\rfloor\),

\[
q_j-q_n=\sum_{k=j}^{n-1}d_k\ge(n-j)d_n\ge\frac n2d_n.
\tag{18}
\]

Hence \(b_n=q_n+nd_n\le2q_j-q_n\le2q_j\le C/n\), while \(b_n\ge q_n\ge c/n^2\). This avoids a logarithmic loss in the upper envelope for \(b_n\).

For fixed \(m\), the remainder in (17) converges as \(M\to\infty\), with a tail of size \(O((1+\log M)^2/M)\). Thus there is a finite constant \(a_m\) such that

\[
A_m(M)
=-\log q_M-\log(1+h_M)+a_m
+O\left(\frac{(1+\log M)^2}{M}\right).
\tag{19}
\]

Here the sign of the final error is immaterial; the finite-interval error in (2) has the stated nonnegative sign. Since \(\log(1+h_M)=O(1+\log\log M)\), equation (19) proves the first assertion in (6). The envelopes (4), or those for \(q_M\), give the remaining assertions in (6).

For the first-difference response there is a parallel elementary identity. Since \(h_n/n=1-q_{n+1}/q_n\),

\[
\sum_{n=m}^{N-1}\frac{h_n}{n}
\le\sum_{n=m}^{N-1}-\log\left(1-\frac{h_n}{n}\right)
=\log\frac{q_m}{q_N}.
\tag{20}
\]

At large \(n\), (3) gives \(h_n/n\le1/2\), so the difference has a convergent tail bounded by \(C(1+\log N)^2/N\). In particular, for some finite constant \(c_m\),

\[
\sum_{n=m}^{N-1}\frac{h_n}{n}
=-\log q_N+c_m
+O\left(\frac{(1+\log N)^2}{N}\right).
\tag{21}
\]

Thus the logarithmic averages of \(h_n\) and \(r_n\) have the same accumulation values. Neither average is proved to converge.

## Density consequence

Fix \(p>0\), and put \(\alpha=p/(p+1)\). Whenever \(K_n\ge p(p+1)\), the arithmetic–geometric mean inequality gives

\[
\begin{aligned}
\alpha h_n+r_n
&\ge\alpha h_n+\frac{p(p+1)}{1+h_n}\\
&=\alpha(1+h_n)+\frac{p(p+1)}{1+h_n}-\alpha\\
&\ge2p-\alpha=\frac{p(2p+1)}{p+1}.
\end{aligned}
\tag{22}
\]

All summands are nonnegative. Sum (22) over the high-curvature set inside \([m,N)\), then enlarge the right-hand sum to all of \([m,N)\). By (2), (20), and \(b_{N-1}\ge q_{N-1}\ge q_N\),

\[
\begin{aligned}
\frac{p(2p+1)}{p+1}
\sum_{\substack{m\le n<N\\K_n\ge p(p+1)}}\frac1n
&\le\alpha\sum_{n=m}^{N-1}\frac{h_n}{n}
+\sum_{n=m}^{N-1}\frac{r_n}{n}\\
&\le(1+\alpha)\log\frac1{q_N}+O_{p,m}(1).
\end{aligned}
\tag{23}
\]

Since \(1+\alpha=(2p+1)/(p+1)\), cancellation proves (8). For a set of positive integers \(E\), its upper and lower logarithmic densities here mean the upper and lower limits of

\[
\frac1{\log N}\sum_{\substack{m\le n<N\\n\in E}}\frac1n.
\tag{24}
\]

The fixed starting index does not affect either density. The lower envelope \(q_N\ge cN^{-2}\) and (8) give the upper-density bound \(2/p\).

To use the bubble input, MMS and shell counting give

\[
\sum_{x\in\mathbb Z^3}G(x)^2
\le C\sum_{n\ge0}(n+1)^2q_n^2.
\tag{25}
\]

Since the left side diverges, the series on the right diverges. If \(\liminf s_N>3/2\), then for some \(\varepsilon>0\), eventually \(q_N\le N^{-3/2-\varepsilon}\), making that series finite. Therefore

\[
\liminf_{N\to\infty}s_N\le\frac32.
\tag{26}
\]

Equation (6) proves (7), and (8) divided by \(\log N\), along a subsequence realizing the lower limit of \(s_N\), proves the lower-density bound \(3/(2p)\). For every \(p>3/2\) that bound is strictly less than one, so \(K_n<p(p+1)\) occurs at infinitely many scales. Letting \(p\downarrow3/2\) proves (9).

More generally, if the weaker exponent statement \(q_N=N^{-s+o(1)}\) were established, (8) would give upper logarithmic density at most \(\min\{1,s/p\}\). This conditional consequence requires neither a constant amplitude nor full regular variation.

## Additional endpoint constraint

The signed Wronskian already derived in the [axial amplitude certificate](scaling-route.md#signed-version) gives the complementary native statement

\[
\limsup_{n\to\infty}K_n\ge2.
\tag{27}
\]

For completeness, suppose instead that \(\limsup K_n<2\). Choose \(p\in(0,1)\) with \(\limsup K_n<p(p+1)<2\), and put \(v_n=n^{-p}\). Since \(n^2\Delta^2v_n/v_n\to p(p+1)\), eventually

\[
e_p(n):=K_n-n^2\frac{\Delta^2v_n}{v_n}<0.
\tag{28}
\]

For \(W_n=q_{n+1}v_n-q_nv_{n+1}\), direct subtraction gives \(W_n-W_{n-1}=q_nv_ne_p(n)/n^2\). The sequence \(W_n\) tends to zero. Its increments are absolutely summable, because

\[
\sum_n\left|\frac{q_nv_ne_p(n)}{n^2}\right|
\le\sum_nv_n\Delta^2q_n+\sum_nq_n\Delta^2v_n<\infty.
\tag{29}
\]

The last inequality follows from positivity and summability of both second differences; finitely many initial terms can be discarded. Consequently

\[
W_n=-\sum_{k>n}\frac{q_kv_ke_p(k)}{k^2}\ge0
\tag{30}
\]

for all sufficiently large \(n\). It follows that \(q_n/v_n=n^pq_n\) is eventually nondecreasing and bounded below by a positive constant. This contradicts \(q_n\le C/n\), proving (27).

Neither (9) nor (27) asserts the convergence of \(K_n\), or that it remains between these two endpoint values. They constrain opposite limiting envelopes.

## Scope

All identities above concern the actual axial correlation and its two nearest neighboring separations. The bounds use positivity, transfer structure, the native polynomial envelopes, and, only for (7), (9), and the stronger lower-density statement, critical bubble divergence and MMS. They require no change of model and no comparison covariance.

The adaptive sum in (2) is unsigned and follows the total decrease of \(b_n\). It therefore controls the amount of large curvature on logarithmic scales, but does not select a single exponent or control cancellation around \(p(p+1)\). In particular it does not establish the logarithmic defect summability \(\sum_n|K_n-p(p+1)|/n<\infty\) needed by the sufficient amplitude certificate in the preceding note. The normalization, full-law uniqueness, non-Gaussianity, and special-conformal parts of the target remain open.
