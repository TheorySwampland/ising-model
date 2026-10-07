# Independent review of the finite-strength entropy estimate

Research date: 2026-10-08. **Verdict: PASS.** The abstract entropy argument below is valid with uniform explicit constants. It uses a squared Hellinger estimate, a second moment of the likelihood, and a conditional lower estimate for its logarithm. The last input is needed only for reverse entropy. The final written review additionally checks the entropy section and its application in [finite-amplitude-slab-response.md](../work/finite-amplitude-slab-response.md), specifically (5)–(9) and (22)–(32), including the uniform asymptotic conclusions. No correction is required. The geometric path and Fisher-information inputs are covered separately by the path review.

## Usable lemma

Let \(P,Q\) be probability measures with \(R=dQ/dP>0\) \(P\)-almost surely and \(\mathbb E_PR=1\). Write

\[
h=\mathbb E_P(\sqrt R-1)^2
=2\bigl(1-\mathcal A(Q,P)\bigr).
\tag{1}
\]

Suppose, for constants \(A,B\ge0\), a real number \(\theta\), and \(\ell\in L^2(P)\), that

\[
\mathbb E_PR^2\le e^A,
\qquad
-\log R\le B-\theta\ell
\quad P\text{-almost surely}.
\tag{2}
\]

Put \(J=\theta^2\mathbb E_P\ell^2\) and \(C_*=8\log2-3<3\). If \(0<h\le1/(4e)\), then

\[
\boxed{
\operatorname{Ent}(Q\mid P)
\le C_*h+4h\left[A+\log\frac1{4h}\right].
}
\tag{3}
\]

For every \(h\ge0\), without a smallness restriction,

\[
\boxed{
\operatorname{Ent}(P\mid Q)
\le(C_*+4B)h+2\sqrt{Jh}.
}
\tag{4}
\]

Both entropies are zero when \(h=0\), so (3) extends there by continuity. No centering assumption on \(\ell\) is required. More generally, the second inequality in (2) can have any finite constant on its right-hand side in place of \(B\); taking its nonnegative part gives the stated version.

In particular, if

\[
h\le\varepsilon,\qquad
J\le\varepsilon,\qquad
0<\varepsilon\le\frac1{4e},
\tag{5}
\]

the following convenient bounds hold:

\[
\begin{aligned}
\operatorname{Ent}(Q\mid P)
&\le\varepsilon\left[3+4A+4\log\frac1{4\varepsilon}\right],\\
\operatorname{Ent}(P\mid Q)
&\le\varepsilon(5+4B).
\end{aligned}
\tag{6}
\]

Thus \(B\le A/4\) gives reverse entropy at most \(\varepsilon(5+A)\); the weaker \(B\le A\) gives at most \(\varepsilon(5+4A)\). If the inputs instead satisfy \(h\le c_0\varepsilon\), \(J\le c_1\varepsilon\) for fixed constants, apply (6) with \(\max\{1,c_0,c_1\}\varepsilon\). For sufficiently small \(\varepsilon\), this proves

\[
\operatorname{Ent}(Q\mid P)
\le C\varepsilon\left[1+A+\log\frac1\varepsilon\right],
\qquad
\operatorname{Ent}(P\mid Q)
\le C\varepsilon(1+A),
\tag{7}
\]

where \(C\) depends only on \(c_0,c_1\) and the fixed factor bounding \(B\) by \(A\).

## Pointwise comparison

Use the nonnegative centered entropy functions

\[
f(r)=r\log r-r+1,\qquad
g(r)=-\log r+r-1.
\tag{8}
\]

They obey

\[
\begin{aligned}
f(r)&\le C_*(\sqrt r-1)^2
&& (0<r\le4),\\
g(r)&\le C_*(\sqrt r-1)^2
&& (r\ge1/4).
\end{aligned}
\tag{9}
\]

For completeness, set

\[
F(x)=\frac{2x^2\log x-x^2+1}{(x-1)^2}.
\]

The removable value at \(x=1\) is \(2\), and

\[
F'(x)=\frac{2(x^2-1-2x\log x)}{(x-1)^3}\ge0.
\tag{10}
\]

Indeed, the numerator factor \(a(x)=x^2-1-2x\log x\) satisfies \(a(1)=0\) and \(a'(x)=2(x-1-\log x)\ge0\). Its sign therefore agrees with \(x-1\), as does the sign of the denominator in (10). For \(x\le2\), \(F(x)\le F(2)=C_*\), proving the first comparison. The identity \(g(r)=rf(1/r)\) proves the second. The constant \(C_*\) is the sharp common constant for these stated ranges.

The tail controls are also pointwise:

\[
R\mathbf1_{\{R>4\}}
\le4(\sqrt R-1)^2,
\qquad
\mathbf1_{\{R<1/4\}}
\le4(\sqrt R-1)^2.
\tag{11}
\]

Consequently,

\[
q:=Q(R>4)\le4h,\qquad
p:=P(R<1/4)\le4h.
\tag{12}
\]

The definition (1) is important: if the input variable denotes the affinity deficit itself, the right-hand sides of (12) are eight times that variable.

## Forward entropy

The moment assumption ensures integrability of \(R\log R\); its negative part is bounded and its positive part is bounded by \(R^2\). Thus normalization permits the centered representation

\[
\operatorname{Ent}(Q\mid P)=\mathbb E_Pf(R).
\]

On \(\{R\le4\}\), use (9). On \(T=\{R>4\}\), the inequality \(f(R)\le R\log R\) gives, when \(q>0\),

\[
\begin{aligned}
\mathbb E_P[f(R)\mathbf1_T]
&\le q\,\mathbb E_{Q(\cdot\mid T)}\log R\\
&\le q\log\left(\frac{\mathbb E_P[R^2\mathbf1_T]}q\right)\\
&\le q\left[A+\log\frac1q\right].
\end{aligned}
\tag{13}
\]

The middle line is Jensen under the conditional probability \(Q(\cdot\mid T)\), with its normalization retained. For \(0<q\le1/e\), the function

\[
q\longmapsto q\left[A+\log\frac1q\right]
\]

is increasing because its derivative is \(A+\log(1/q)-1\ge0\). The assumption \(h\le1/(4e)\), together with \(q\le4h\), therefore bounds (13) by \(4h[A+\log(1/(4h))]\). This proves (3). When \(q=0\), the tail integral vanishes; the expression in (13) is interpreted by its continuous limit \(q\log(1/q)\to0\). There is no uniformity gap at a disappearing tail.

For the first assertion of (6), the same monotonicity applies directly to \(q\le4\varepsilon\), while the contribution below four is at most \(C_*\varepsilon<3\varepsilon\).

## Reverse entropy

The logarithmic estimate in (2) gives

\[
(-\log R)_+\le B+|\theta|\,|\ell|,
\]

which is integrable. Also, \((\log R)_+\le R\) is integrable. Hence reverse entropy is finite and can be centered:

\[
\operatorname{Ent}(P\mid Q)=\mathbb E_Pg(R).
\]

On \(\{R\ge1/4\}\), use (9). On \(S=\{R<1/4\}\), use \(g(R)\le-\log R\), followed by (2) and Cauchy–Schwarz:

\[
\begin{aligned}
\mathbb E_P[g(R)\mathbf1_S]
&\le Bp-\theta\mathbb E_P[\ell\mathbf1_S]\\
&\le Bp+|\theta|\sqrt{\mathbb E_P\ell^2}\sqrt p\\
&\le4Bh+2\sqrt{Jh}.
\end{aligned}
\tag{14}
\]

This proves (4) and the second assertion of (6). The argument remains valid when \(p=0\).

## Conditional likelihood input

For a projected exponential tilt

\[
R=\frac{\mathbb E_P[e^{\theta X}\mid\mathscr S]}M,
\qquad
M=\mathbb E_Pe^{\theta X},
\qquad
\ell=\mathbb E_P[X\mid\mathscr S],
\tag{15}
\]

conditional Jensen gives

\[
\log R\ge\theta\ell-\log M.
\tag{16}
\]

Therefore any nonnegative upper bound \(B\ge\log M\) supplies precisely the second assumption in (2). If \(X\) is centered, \(M\ge1\) by Jensen, so \(\log M\ge0\). The relevant projected-score input is \(\theta^2\mathbb E_P\ell^2\); there is no need to bound the full score variance in (14).

This derivation requires the moment of the actual projected density, \(\mathbb E_PR^2\), in (2). A bound on separate conditional factors does not automatically give that moment for a normalized product density. Such an application must establish (2), for example by conditional Jensen applied to (15), before invoking this lemma.

## Canonical theorem application

The final written version of [finite-amplitude-slab-response.md](../work/finite-amplitude-slab-response.md) uses \(\mathfrak h\) for the squared Hellinger distance and \(h\) for the slab half-width. Its likelihood formula (21) is an ordinary conditional expectation of a bounded positive finite-source tilt. In particular, at each fixed source size the density and its inverse are bounded, so every entropy identity in the application is already integrable.

The first bound in canonical (22) follows from

\[
\mathbb E_0R^2
\le\frac{M_N(2\theta)}{M_N(\theta)^2}
\le M_N(2\theta),
\]

because the centered source has \(M_N(\theta)\ge1\). The source estimate (12), evaluated at \(2\theta\), then gives exactly \(A=2C_E m\theta^2\). Its use is admissible on \(0\le\theta\le1/2\). The same estimate at \(\theta\) gives \(\log M_N(\theta)\le A/4\), as required. Canonical (23) is (16) above with the correctly centered projected score.

Canonical (4) in fact yields \(\mathfrak h\le2\theta^2V_{N,h}=\varepsilon/2\). The stated weaker bound \(\mathfrak h\le\varepsilon\) in (24) is valid. The separate Fisher bound (20) gives \(J\le4\theta^2V_{N,h}=\varepsilon\). Thus the two inputs to the same deterministic \(\varepsilon\) in (5) have consistent constants.

Canonical (25)–(30) coincide with the abstract lemma reviewed above. The use of \(\{R\ge4\}\), rather than \(\{R>4\}\), in its upper-tail split causes no change: the pointwise tail bound and the estimate \(f(R)\le R\log R\) both hold at \(R=4\). The reciprocal explanation after (27) is justified by the exact identities

\[
g(r)=r f(1/r),
\qquad
r\bigl(\sqrt{1/r}-1\bigr)^2=(\sqrt r-1)^2.
\]

Thus the common constant three is valid on both stated intervals; no unaccounted factor of \(r\) is introduced.

The replacement of \(\mathfrak h\) by \(\varepsilon\) in canonical (31) is also valid. At fixed \(A\), the derivative of the right-hand side of (29), viewed as a function of \(x=\mathfrak h>0\), is

\[
\frac{d}{dx}\left(3x+4Ax+4x\log\frac1{4x}\right)
=4A-1+4\log\frac1{4x}
\ge3+4A
\quad\left(0<x\le\frac1{4e}\right).
\]

The right-hand side of (30) is increasing in its two nonnegative variables \(\mathfrak h,J\). At \(\mathfrak h=0\), \(R=1\) almost surely and both entropies vanish. These facts check every case of (31), and substituting \(B=A/4\) proves the exact constants in (6)–(7). Adding them gives \(8+5A+4\log(1/(4\varepsilon))\) in (32).

For the asymptotic assertion, let \(s_N=h_N+\log(2N)\). The geometric input gives \(V_{N,h_N}\le Cs_N\), while \(h_N<N\) implies \(s_N\le C'N\). If

\[
t_N=N\theta_N^4s_N\longrightarrow0,
\]

then

\[
\theta_N^2s_N
=\sqrt{t_N}\sqrt{\frac{s_N}{N}}
\longrightarrow0.
\]

Consequently \(\varepsilon_N\to0\), and

\[
\varepsilon_N A_N
=8C_E(2N+1)\theta_N^4V_{N,h_N}
\le C''t_N\longrightarrow0.
\]

The same condition implies \(\theta_N\to0\), since \(Ns_N\) diverges. Hence the restrictions \(\theta_N\le1/2\) and \(\varepsilon_N\le1/(4e)\) hold eventually. Equation (32), together with \(x\log(1/x)\to0\), proves (9). Terms with \(\theta_N=0\) have zero entropy and need no logarithm evaluation. Condition (8) follows immediately from (4).

The uniform interval assertion is correct as well. Apply these implications with \(b_N\). For all sufficiently large \(N\), the entire interval \(0\le\theta\le b_N\) lies in the permitted amplitude and small-\(\varepsilon\) ranges. Both displayed entropy bounds increase with \(\theta\) on this interval: \(\varepsilon\) and \(A\) increase with \(\theta\), and the forward expression is increasing in each of these variables on the stated range. Thus evaluating at \(b_N\) controls the interval. The affinity and total-variation bounds are directly increasing in \(\theta\).

At a single plane, the two displayed windows become \(\theta_N=o((\log N)^{-1/2})\) and \(\theta_N=o((N\log N)^{-1/4})\), respectively. The latter scale exceeds \(\sqrt{\log N/N}\) by the diverging factor \(N^{1/4}/(\log N)^{3/4}\); the comparison with the earlier entropy window is correct. No fixed positive amplitude is included.

## Review scope

The entropy conversion, its integrability, the factors two and four, the threshold \(1/(4e)\), both zero-tail limits, and its complete canonical application have been checked. A separate calculation independently confirmed the sharp pointwise constant in (9) and both tail inequalities. There is no mathematical gap requiring a counterexample. No existing algebra program was rerun, and no canonical theorem, navigation file, or commit was changed.
