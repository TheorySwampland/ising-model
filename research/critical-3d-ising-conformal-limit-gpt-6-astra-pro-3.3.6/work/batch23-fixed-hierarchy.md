# A fixed hierarchical scalar profile with large peaks and vanishing valleys

Unit Ising 3.3.6. Date 2026-10-12 UTC. Joint development: `/root` proposed the hierarchy, scale choices, and main peak/valley mechanism; `/root/peer_survey_early` checked all estimates and wrote this bounded proof. This is a development manuscript, not an independent review or a claim of literature novelty. The earlier amplitude manuscript with SHA-256 `709d558ec8061d9d61437b94a4accce293b1b2fa901195ff900142d0f1c06682` is unchanged.

## 1. Purpose and boundary

The original equal-status unit already constructed a two-mass *family* in [susceptibility-bound.md](https://github.com/TheorySwampland/ising-model/blob/7ba29d5ef91d706ed84c3a845880e4b312dd9a67/research/critical-3d-ising-conformal-limit/work/susceptibility-bound.md), Git blob `4e52753101323f8d104c95965d2e9829aebdff97`. That family rules out one uniform scalar interpolation inference across the family; it expressly does not refute a model-dependent eventual bound for one fixed profile. The present construction joins that credited mechanism into one fixed profile.

It concerns only an explicitly listed scalar comparison system. No spatial covariance, Gibbs measure, reflection-positive spatial field, or Ising realization is constructed. In particular the geometric reflected inequality (1.12) of Duminil-Copin–Panis is not simulated. A scalar analogue of the denominator inequality (1.13) is verified directly, not imported as a theorem about this auxiliary object. No claim is made that every exact-model input reduces to this scalar system.

## 2. Definition and elementary properties

For integers \(j\ge0\), put

\[
 w_j=2^{-3^j},\qquad L_j=w_j^{-4},\qquad
 W=\sum_{j=0}^{\infty}w_j,
 \qquad
 g(n)=\frac1{W(n+1)}\sum_{j=0}^{\infty}w_j e^{-n/L_j}
 \quad(n\in\mathbb Z_{\ge0}).
 \tag{HS1}
\]

Thus \(w_{j+1}=w_j^3\), \(L_{j+1}=w_j^{-12}\), \(L_0=16\), and \(1/2\le W\le2/3\). All \(L_j\) and the later \(N_j=w_j^{-5}\) are integers. Define

\[
 F_N=\sum_{k=0}^N(k+1)^2g(k),\qquad
 H_N=\sum_{k=0}^N(k+2)g(k).
 \tag{HS2}
\]

All constants below are fixed numbers for this one profile, independent of \(j,n,N\). Nonnegative summands justify each interchange of sums.

The sequence is normalized, positive, decreasing, and obeys

\[
 g(0)=1,\qquad 0<g(n)\le\frac1{n+1},\qquad
 (n+1)g(n)\longrightarrow0.
 \tag{HS3}
\]

The last assertion follows by dominated convergence in the summable weights: every \(L_j\) is finite. The complete monotonicity is also exact:

\[
 g(n)=\frac1W\sum_jw_j\int_0^1(te^{-1/L_j})^n\,dt.
 \tag{HS4}
\]

This is the moment sequence of a positive probability measure on \([0,1]\), so \((-1)^r\Delta^rg(n)\ge0\) for all integers \(r,n\ge0\). In addition \(a_n=(n+1)g(n)\) is itself decreasing.

Monotonicity of \(g\) gives the scalar shell consequence used in the amplitude argument:

\[
 g(N)\le\frac{3F_N}{(N+1)^3},
 \tag{HS5}
\]

because \(F_N\ge g(N)\sum_{k=0}^N(k+1)^2\ge g(N)(N+1)^3/3\).

## 3. Uniform weighted-sum estimates and sliding comparison

For an integer \(L\ge1\), let
\(A_L(N)=\sum_{k=0}^N(k+1)e^{-k/L}\) and
\(B_L(N)=\sum_{k=0}^N[(k+2)/(k+1)]e^{-k/L}\).
With \(m=N+1\),

\[
 \frac1{2e}\min(m^2,L^2)\le A_L(N)\le4\min(m^2,L^2),
 \qquad
 \frac1e\min(m,L)\le B_L(N)\le4\min(m,L).
 \tag{HS6}
\]

For the lower bounds restrict to the first \(\min(m,L)\) terms, on which the exponential is at least \(e^{-1}\). For the upper bounds use the direct finite sum when \(m\le L\); otherwise use
\(\sum_{k\ge0}e^{-k/L}\le2L\) and
\(\sum_{k\ge0}(k+1)e^{-k/L}\le4L^2\).
The latter follow from \(1-e^{-1/L}\ge1/(2L)\). Hence, uniformly in every integer \(N\ge0\),

\[
 F_N\asymp\frac1W\sum_jw_j\min((N+1)^2,L_j^2),
 \qquad
 H_N\asymp\frac1W\sum_jw_j\min(N+1,L_j).
 \tag{HS7}
\]

In fact the sliding comparison needs no unspecified multiplicative constant. Set \(S_N=\sum_{k=0}^N(k+1)=(N+1)(N+2)/2\). Since \(a_k=(k+1)g(k)\) decreases, \(F_N/S_N\) is a decreasing weighted running average. Also
\(S_N/N^2=1/2+3/(2N)+1/N^2\) decreases for \(N\ge1\). The product therefore gives

\[
 \boxed{\frac{F_L}{L^2}\le\frac{F_K}{K^2}\quad(L\ge K\ge1).}
 \tag{HS8}
\]

Consequently \(F_{\lfloor AN\rfloor}\le A^2F_N\) for every real \(A\ge1\), integer \(N\ge1\). The same argument with \(S_N/(N+1)^2\) shows \(F_N/(N+1)^2\) decreases including \(N=0\). HS7 and dominated convergence further imply

\[
 \frac{F_N}{(N+1)^2}\longrightarrow0.
 \tag{HS9}
\]

Thus the profile obeys both the infrared power upper bound and a vanishing amplitude at that power, together with the paid sliding comparison direction in an exact scalar form.

## 4. The scalar denominator inequality

Fix \(n\ge L_0\) and choose the unique \(j\) with \(L_j\le n<L_{j+1}\). Keeping component \(j+1\) in \(g\), and the first \(L_j\) terms of component \(j\) in \(H_n\), gives

\[
 g(n)\ge\frac{e^{-1}w_{j+1}}{W(n+1)},\qquad
 H_n\ge\frac{e^{-1}w_jL_j}{W}.
 \tag{HS10}
\]

Since \(w_{j+1}w_jL_j=w_j^3w_jw_j^{-4}=1\),

\[
 \boxed{n g(n)H_n\ge\frac{e^{-2}}{2W^2}>0\quad(n\ge L_0).}
 \tag{HS11}
\]

The finite set \(1\le n<L_0\) has strictly positive products; reducing one constant includes it. Since \(H_{4n}\ge H_n\), this proves the scalar analogue

\[
 \boxed{g(n)\ge\frac{c}{F_{4n}+nH_{4n}}\quad(n\ge1).}
 \tag{HS12}
\]

There is also a uniform classical scalar lower bound \(g(n)\ge c/(n+1)^2\). On the above interval, HS10 and
\(w_{j+1}(n+1)\ge w_j^3L_j=w_j^{-1}\ge2\) prove it; finitely many smaller values are absorbed in the constant.

## 5. Peaks, valleys, and failure of Hardy absorption

The weight ratios obey \(w_{j+1}/w_j=w_j^2\le1/4\). Geometric domination, including the reversed ratios of the growing inverse powers, gives

\[
 \sum_{i\ge j+1}w_i\le\frac43w_j^3,\qquad
 \sum_{i\le j}w_iL_i^2=\sum_{i\le j}w_i^{-7}\le2w_j^{-7},\qquad
 \sum_{i\le j}w_iL_i\le2w_j^{-3}.
 \tag{HS13}
\]

At the peak scales \(N=L_j\), the single \(j\)-th summand in HS7 yields

\[
 \frac{F_{L_j}}{L_j^{3/2}}\ge c\frac{w_jL_j^2}{L_j^{3/2}}
 =c w_j^{-1}\longrightarrow\infty.
 \tag{HS14}
\]

At the valley scales \(N_j=w_j^{-5}\), one has \(L_j<N_j+1<L_{j+1}\). For \(F\), the indices \(i\le j\) contribute at most \(Cw_j^{-7}\); the rest contribute at most
\(C(N_j+1)^2w_j^3\le C'w_j^{-7}\). Component \(j\) also gives the matching lower bound. For \(H\), the first part is at most \(Cw_j^{-3}\), and the tail at most \(C(N_j+1)w_j^3\le C'w_j^{-2}\le C'w_j^{-3}\), again with a matching lower bound from component \(j\). Therefore

\[
 F_{N_j}\asymp w_j^{-7},\qquad
 H_{N_j}\asymp w_j^{-3},\qquad
 \frac{F_{N_j}}{N_j^{3/2}}\asymp w_j^{1/2}\longrightarrow0,
 \qquad
 \frac{N_jH_{N_j}}{F_{N_j}}\asymp w_j^{-1}\longrightarrow\infty.
 \tag{HS15}
\]

It follows that this one fixed profile has

\[
 \boxed{\limsup_{N\to\infty}\frac{F_N}{N^{3/2}}=\infty,
 \qquad
 \liminf_{N\to\infty}\frac{F_N}{N^{3/2}}=0.}
 \tag{HS16}
\]

No constant, even one depending on this fixed profile, gives \(H_N\le C F_N/N\) eventually. At the same valley scales \(F_{N_j}/N_j^{3/2}\asymp N_j^{-1/10}\), so a fixed logarithmic loss in a proposed all-scale \(3/2\) lower bound does not repair that scalar implication.

## 6. Compatibility with the already paid strict growth

The preceding example also satisfies the strict \(4/3\) growth used in B16. For every \(L_j\le N<L_{j+1}\), HS7 applied to components \(j\) and \(j+1\) gives, with \(m=N+1\),

\[
 F_N\ge c\left(w_j^{-7}+w_j^3m^2\right).
\]

Set \(x=mw_j^5>0\). Then

\[
 \frac{F_N}{m^{4/3}}
 \ge c w_j^{-1/3}\left(x^{-4/3}+x^{2/3}\right)
 \ge c w_j^{-1/3}.
 \tag{HS17}
\]

As \(N\to\infty\), its interval index \(j\to\infty\), proving \(F_N/N^{4/3}\to\infty\) along all integer scales. Thus the obstruction does not discard that previously established strict scalar constraint.

For completeness, the scalar bubble also diverges. On \(L_j/2\le n\le L_j\), component \(j\) gives \((n+1)g(n)\ge e^{-1}w_j/W\), and hence

\[
 \sum_{n=\lceil L_j/2\rceil}^{L_j}(n+1)^2g(n)^2
 \ge c w_j^2L_j=c w_j^{-2}\longrightarrow\infty.
 \tag{HS18}
\]

## 7. Exact inference boundary

The fixed construction satisfies normalization, positivity, monotonicity, complete monotonicity, the pointwise infrared upper bound with vanishing \((n+1)g(n)\), a classical scalar lower bound, the scalar shell consequence HS5, exact sliding and fixed-factor doubling, the scalar denominator inequality HS12, strict all-scale \(4/3\) growth, and scalar bubble divergence. Within that listed system, an infinite upper limsup can coexist with arbitrarily small normalized values at other scales of the same profile.

This is compatible with the preceding amplitude proposition: its finite-limsup hypothesis fails here. It strengthens the *method boundary* of the credited two-mass family by settling the single-profile quantifier, while leaving the original model untouched. It neither asserts that actual cubic Ising correlations have these valleys nor rules out a proof using the full reflected geometry, other spatial identities, or stronger Ising information. It supplies no non-Gaussianity, scaling-limit, or conformal conclusion.

The directly relevant original susceptibility note and its refinement/adoption review were already read completely in this bounded source chain. No fixed hierarchical construction was located there; targeted local routing supplied no additional match. This is limited deduplication, not a repository-wide or literature-wide novelty claim. No numerical experiment, enumeration, fit, or parameter scan was used.
