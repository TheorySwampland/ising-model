# Signed scale response and amplitude drift

Date: 2026-10-12. Status: proved native identities, a weaker sufficient amplitude certificate, and a further unconditional curvature budget. The [full problem](../input/problem.md) remains unresolved. The main missing estimate is stated explicitly below.

The entry was reread in full. This note continues [axial response](axial-response.md) using its scoped transfer representation and native envelopes, without an independent review of inherited results. The Markdown style skill remains in use. Other research units are read-only inputs.

## Result

Let \(q_n=G(ne_1)\), and retain

\[
h_n=n\left(1-\frac{q_{n+1}}{q_n}\right),\qquad
K_n=n^2\frac{q_{n-1}-2q_n+q_{n+1}}{q_n}.
\tag{1}
\]

Fix \(p>0\), put \(k=p(p+1)\), and define \(e_n=K_n-k\). The following sufficient certificate is weaker than the preceding absolute-summability certificate:

\[
\boxed{
\sum_n\frac{e_n}{n}\text{ converges in }\mathbb R,
\qquad
\sum_n\frac{e_n^2}{n}<\infty
\quad\Longrightarrow\quad
q_n\sim A n^{-p},\quad 0<A<\infty.
}
\tag{2}
\]

The first series in (2) is signed; absolute convergence is not required. Native positivity supplies a positive backward kernel that converts the second condition into square summability of \(h_n-p\).

A more precise separation holds. If the signed series \(\sum e_n/n\) converges, then

\[
h_n\longrightarrow p,\qquad
\frac{q_{\lfloor\lambda n\rfloor}}{q_n}\longrightarrow\lambda^{-p}
\quad(\lambda>0),
\tag{3}
\]

and \(n^p q_n\) has an extended limit in \((0,\infty]\). Under this signed-series hypothesis,

\[
\boxed{
0<\lim_n n^p q_n<\infty
\quad\Longleftrightarrow\quad
\sum_n\frac{(h_n-p)^2}{n}<\infty.
}
\tag{4}
\]

If the square series in (4) diverges, the amplitude tends to \(+\infty\). Thus signed convergence of the bare curvature is not itself the amplitude certificate: the accumulated quadratic fluctuation has a definite sign and must also be controlled. Equations (2)–(4) do not assert that the actual Ising curvature satisfies either hypothesis.

The underlying finite-scale identity is quantitative. For all sufficiently large \(M>N\),

\[
\begin{aligned}
(2p+1)\log\frac{M^p q_M}{N^p q_N}
={}&-\sum_{n=N}^{M-1}\frac{K_n-p(p+1)}n
+\sum_{n=N}^{M-1}\frac{(h_n-p)^2}n\\
&-h_M+h_N+\varepsilon_{N,M},
\qquad
|\varepsilon_{N,M}|
\le C_p\frac{(1+\log N)^3}{N}.
\end{aligned}
\tag{5}
\]

The remainder is uniform in \(M\). Its construction below is a sum of absolutely summable errors and vanishing endpoint errors, so for fixed \(N\) it has a finite limit as \(M\to\infty\).

There is also an unconditional first moment bound for square-root curvature:

\[
\limsup_{M\to\infty}
\frac1{\log M}\sum_{n=m}^M\frac{\sqrt{K_n}}n\le\sqrt6,
\qquad
\liminf_{M\to\infty}
\frac1{\log M}\sum_{n=m}^M\frac{\sqrt{K_n}}n\le\frac{\sqrt{15}}2.
\tag{6}
\]

The second bound uses critical bubble divergence. Its saturation defect has an exact nonnegative decomposition that gives a sufficient criterion for exponent stabilization, but the existing native estimates do not bound that defect. Even a finite saturation defect does not fix the amplitude, as the explicit transfer-positive comparison at the end shows.

## Continuous response

Use the native positive axial transfer measure,

\[
Q(t)=\int_{[0,\infty)}e^{-ts}\,d\mu(s),\qquad
Q(n)=q_n\ (n\ge1),\qquad
ct^{-2}\le Q(t)\le Ct^{-1}
\tag{7}
\]

for sufficiently large \(t\). Write

\[
H(t)=-\frac{tQ'(t)}{Q(t)},\qquad
\mathcal K(t)=\frac{t^2Q''(t)}{Q(t)},\qquad
x=\log t.
\tag{8}
\]

These continuous quantities are defined from the actual transfer measure, not from a freely chosen interpolation of \(q_n\). The measure has positive mass at positive \(s\), since \(Q\) is positive and tends to zero, so \(H(t)>0\). Differentiation under the integral is valid at every positive \(t\). With the tilted probability \(d\mu_t=e^{-ts}d\mu/Q(t)\),

\[
H(t)=\mathbb E_{\mu_t}(ts),\qquad
\mathcal K(t)=\mathbb E_{\mu_t}(ts)^2,\qquad
\mathcal K(t)\ge H(t)^2.
\tag{9}
\]

The spectral tail estimate from the preceding note extends to real \(t\):

\[
\mathbb P_{\mu_t}(ts>u)
\le Ct e^{-u/2},\qquad
\mathbb E_{\mu_t}(ts)^j\le C_j(1+\log t)^j
\quad(j\ge1).
\tag{10}
\]

In particular all following integrals with exponentially decaying kernels converge absolutely. Direct differentiation gives the exact Riccati identity

\[
\frac{dH(e^x)}{dx}=H(e^x)+H(e^x)^2-\mathcal K(e^x).
\tag{11}
\]

Let

\[
\delta(x)=H(e^x)-p,\qquad
e(x)=\mathcal K(e^x)-p(p+1),\qquad a=2p+1.
\tag{12}
\]

Then

\[
\boxed{e(x)=a\delta(x)+\delta(x)^2-\delta'(x).}
\tag{13}
\]

Since \(d\log(e^{px}Q(e^x))/dx=-\delta(x)\), integration gives

\[
a\log\frac{e^{pv}Q(e^v)}{e^{pu}Q(e^u)}
=-\int_u^v e(x)\,dx+\int_u^v\delta(x)^2\,dx-\delta(v)+\delta(u).
\tag{14}
\]

The quadratic term is therefore part of the exact signed response, not an error that can be discarded.

## Positive backward kernel

Rewrite (13) as

\[
\delta'(x)=[H(e^x)+p+1]\delta(x)-e(x).
\tag{15}
\]

The coefficient \(b(x)=H(e^x)+p+1\) is at least \(p+1\). Solving backwards from \(v>x\) gives

\[
\delta(x)=e^{-\int_x^v b(w)\,dw}\delta(v)
+\int_x^v e^{-\int_x^y b(w)\,dw}e(y)\,dy.
\tag{16}
\]

By (10), \(\delta(v)=O_p(1+v)\), so the endpoint term tends to zero. Hence

\[
\boxed{
\delta(x)=\int_x^\infty B(x,y)e(y)\,dy,
\quad
B(x,y)=e^{-\int_x^y b(w)\,dw}
\le e^{-(p+1)(y-x)}.
}
\tag{17}
\]

Suppose first that the signed improper integral \(\int_{x_0}^\infty e(y)\,dy\) converges. Its tail \(F(x)=\int_x^\infty e(y)\,dy\) tends to zero. Integrating (17) by parts gives

\[
\delta(x)=F(x)-\int_x^\infty b(y)B(x,y)F(y)\,dy.
\tag{18}
\]

Because \(\int_x^\infty b(y)B(x,y)\,dy=1\),

\[
|\delta(x)|\le2\sup_{y\ge x}|F(y)|\longrightarrow0.
\tag{19}
\]

This proves stabilization of the first-difference exponent under a signed curvature hypothesis, with no square-integrability assumption yet. Integrating \(-H(t)/t\) on a fixed multiplicative interval then proves regular variation of \(Q\) at exponent \(-p\).

By (14), signed convergence and \(\delta(v)\to0\) imply that \(e^{pv}Q(e^v)\) has a limit in \((0,\infty]\), and this limit is finite if and only if \(\int_{x_0}^\infty\delta(x)^2dx<\infty\). Divergence of this nonnegative integral forces the amplitude to \(+\infty\).

If additionally \(E_2(x)=\int_x^\infty e(y)^2dy<\infty\), (17) and Cauchy–Schwarz give

\[
|\delta(x)|\le\sqrt{\frac{E_2(x)}{2(p+1)}},\qquad
\int_x^\infty\delta(y)^2dy\le\frac{E_2(x)}{(p+1)^2}.
\tag{20}
\]

For the second estimate, use \(\delta(y)^2\le(p+1)^{-1}\int_y^\infty e^{-(p+1)(z-y)}e(z)^2dz\) and Tonelli. Thus the two hypotheses in (2) imply a finite positive amplitude. They also give a quantitative continuous tail estimate:

\[
\left|\log\frac{A}{e^{px}Q(e^x)}\right|
\le\frac1{2p+1}
\left[
|F(x)|+\frac{E_2(x)}{(p+1)^2}
+\sqrt{\frac{E_2(x)}{2(p+1)}}
\right].
\tag{21}
\]

Here (14) has been used with the terminal endpoint sent to infinity. The signed tail \(F\), rather than the absolute integral of \(e\), is the quantity required in the first term.

## Return to the lattice

The continuous statements transfer to the original three-point observable with summable errors. At an integer \(n\), (9) and the native discrete definitions give

\[
0\le H(n)-h_n
\le\frac{\mathbb E_{\mu_n}(ns)^2}{2n}
\le C\frac{(1+\log n)^2}{n},
\tag{22}
\]

using \(0\le s-(1-e^{-s})\le s^2/2\). Also

\[
0\le K_n-\mathcal K(n)
\le\frac{Cn^2}{q_n}\int s^4e^{-(n-1)s}\,d\mu(s)
\le C/n.
\tag{23}
\]

For the last bound, \(s^4e^{-(n-1)s/2}\le Cn^{-4}\), \(Q((n-1)/2)\le C/n\), and \(q_n\ge c/n^2\) suffice. Differentiating the tilted moments gives

\[
\frac{d\mathcal K(e^x)}{dx}
=2\mathcal K(e^x)+H(e^x)\mathcal K(e^x)
-\mathbb E_{\mu_{e^x}}(e^xs)^3.
\tag{24}
\]

Consequently, by (10)–(11),

\[
|H'(t)|\le C\frac{(1+\log t)^2}{t},\qquad
|\mathcal K'(t)|\le C\frac{(1+\log t)^3}{t}.
\tag{25}
\]

Equations (22)–(25), followed by integration over each \([n,n+1]\), prove

\[
\begin{aligned}
\left|\int_N^M\frac{\mathcal K(t)-k}{t}\,dt
-\sum_{n=N}^{M-1}\frac{K_n-k}{n}\right|
&\le C_p\frac{(1+\log N)^3}{N},\\
\left|\int_N^M\frac{(H(t)-p)^2}{t}\,dt
-\sum_{n=N}^{M-1}\frac{(h_n-p)^2}{n}\right|
&\le C_p\frac{(1+\log N)^3}{N}.
\end{aligned}
\tag{26}
\]

These errors are sums of absolutely summable per-interval bounds \(C_p(1+\log n)^3/n^2\). The same calculation with \((\mathcal K-k)^2\) gives an error bounded by a constant times \(\sum_{n\ge N}(1+\log n)^5/n^2\), also finite. Thus signed convergence and square integrability of the discrete curvature series are equivalent to their continuous versions. The square summability of \(h_n-p\) is likewise equivalent to that of \(\delta\).

Substitution in (14), including the endpoint approximation (22), proves (5). It also proves all discrete assertions (2)–(4). The possible exponent is automatically restricted to \(1\le p\le3/2\): the native upper envelope excludes \(p<1\), and regular variation with \(p>3/2\), MMS, and shell counting would contradict critical bubble divergence. At \(p=1\), the native bound \(nq_n\le C\) additionally excludes the infinite-amplitude alternative in (4).

For comparison, the already available signed first-difference variable

\[
R_n=(1+1/n)^p\frac{q_{n+1}}{q_n}-1
=\frac{(n+1)^p q_{n+1}}{n^p q_n}-1
\tag{27}
\]

satisfies \(|R_n|\le C_p(1+\log n)/n\). For large \(N\), \(|R_n|\le1/2\) for \(n\ge N\), so

\[
0\le\sum_{n=N}^{M-1}R_n
-\log\frac{M^pq_M}{N^pq_N}
\le C_p\frac{(1+\log N)^2}{N}.
\tag{28}
\]

This follows from \(0\le r-\log(1+r)\le Cr^2\) for \(|r|\le1/2\). Hence ordinary signed convergence of \(\sum R_n\) is equivalent to the constant-amplitude limit. This is a useful quantitative linearization of the existing logarithmic-series criterion, but provides no independent estimate on its signed sum. The new second-order identity (5) identifies the curvature contribution and the nonnegative fluctuation term separately.

## Curvature stabilization

For this native transfer-positive sequence, finite convergence of \(K_n\) is equivalent to axial regular variation at some exponent. More precisely,

\[
K_n\longrightarrow p(p+1)
\quad\Longleftrightarrow\quad
\frac{q_{\lfloor\lambda n\rfloor}}{q_n}\longrightarrow\lambda^{-p}
\quad\text{for every }\lambda>0,
\tag{29}
\]

and either condition automatically gives \(1\le p\le3/2\).

For the forward direction, (23)–(25) extend discrete curvature convergence to \(\mathcal K(t)\to p(p+1)\). The positive kernel (17) then gives

\[
|H(t)-p|
\le\frac1{p+1}\sup_{u\ge t}|\mathcal K(u)-p(p+1)|\longrightarrow0.
\tag{30}
\]

Integration of \(-H(t)/t\) proves regular variation. Any finite curvature limit must correspond to such a \(p>0\): the preceding native endpoint bounds \(\limsup K_n\ge2\) and \(\liminf K_n\le15/4\) put that limit in \([2,15/4]\).

Conversely, monotonic interpolation extends axial regular variation to \(Q\). Under the tilt in (9), for every fixed \(z>-1\),

\[
\mathbb E_{\mu_t}e^{-zts}
=\frac{Q((1+z)t)}{Q(t)}\longrightarrow(1+z)^{-p}.
\tag{31}
\]

For \(z\ge0\), uniqueness of Laplace transforms gives convergence to the gamma distribution with shape \(p\) and unit rate. A fixed \(z\in(-1,0)\) provides a uniform positive exponential moment, so the first two moments also converge. Thus \(H(t)\to p\), \(\mathcal K(t)\to p(p+1)\), and (23) proves the reverse implication in (29).

This equivalence identifies a local stabilization question, but does not prove stabilization from the available native curvature budget. Even (29) leaves the slowly varying amplitude undetermined.

## Square-root budget

Let \(g(u)=\sqrt{u(1+u)}\), \(F_0(u)=\operatorname{arsinh}\sqrt u\), and fix \(T>S>0\). Set

\[
L=\log(T/S),\qquad
A=\log\frac{Q(S)}{Q(T)}=\int_S^T H(t)\,\frac{dt}{t},\qquad
\bar H=A/L.
\tag{32}
\]

Equation (11), the identity \(F_0'(u)=1/(2g(u))\), and a direct square completion give

\[
\sqrt{\mathcal K(t)}
=g(H(t))
-\frac{dF_0(H(t))}{d\log t}
-\frac{(\sqrt{\mathcal K(t)}-g(H(t)))^2}{2g(H(t))}.
\tag{33}
\]

The function \(g\) is strictly concave, with \(g''(u)=-1/(4g(u)^3)\). Integrating (33) and applying Jensen's inequality yields

\[
\boxed{
\int_S^T\sqrt{\mathcal K(t)}\,\frac{dt}{t}
\le\sqrt{A(A+L)}+F_0(H(S))-F_0(H(T)).
}
\tag{34}
\]

The native envelopes give \(\limsup A/L\le2\), so for fixed \(S\), the upper logarithmic average is at most \(\sqrt6\). Bubble divergence gives \(\liminf A/L\le3/2\), so the lower logarithmic average is at most \(\sqrt{15}/2\). The nonpositive term \(-F_0(H(T))\) can be dropped for these upper estimates.

To recover the discrete statement (6), use \(|\sqrt u-\sqrt v|\le\sqrt{|u-v|}\), (23), and (25). The difference between \(\sum_{n=N}^{M-1}\sqrt{K_n}/n\) and \(\int_N^M\sqrt{\mathcal K(t)}dt/t\) is a sum of errors bounded in absolute value by

\[
C\sum_{n\ge N}\frac{(1+\log n)^{3/2}}{n^{3/2}}
\le C\frac{(1+\log N)^{3/2}}{\sqrt N}.
\tag{35}
\]

Thus its contribution vanishes after division by \(\log M\).

There is more information in the deficit of (34). Define

\[
\begin{aligned}
D(S,T)={}&Lg(\bar H)+F_0(H(S))-F_0(H(T))
-\int_S^T\sqrt{\mathcal K(t)}\,\frac{dt}{t}\\
={}&J(S,T)+E(S,T),\\
J(S,T)={}&Lg(\bar H)-\int_S^Tg(H(t))\,\frac{dt}{t},\\
E(S,T)={}&\int_S^T
\frac{(\sqrt{\mathcal K(t)}-g(H(t)))^2}{2g(H(t))}\,\frac{dt}{t}.
\end{aligned}
\tag{36}
\]

Both terms are nonnegative. For \(\mu>0\), the tangent gap has the exact expression

\[
G_\mu(h):=g(\mu)+g'(\mu)(h-\mu)-g(h)
=\frac{[\sqrt{(\mu+1)h}-\sqrt{\mu(h+1)}]^2}{2g(\mu)}.
\tag{37}
\]

Consequently \(J=\int_S^T G_{\bar H}(H(t))dt/t\). Rationalizing the square in (37), applying Cauchy–Schwarz, and using \(\int H=\bar HL\) give

\[
\left(\int_S^T|H(t)-\bar H|\,\frac{dt}{t}\right)^2
\le8Lg(\bar H)^3J(S,T).
\tag{38}
\]

Thus \(D(S,T)=o(L)\) forces logarithmic mean concentration about \(\bar H\), although this mean may still drift with \(T\).

A stronger, still unproved native hypothesis would select an exponent:

\[
\sup_{T>S}D(S,T)<\infty
\quad\Longrightarrow\quad
H(t)\longrightarrow p\text{ for some }p\in[1,3/2].
\tag{39}
\]

To prove this implication, choose a sequence \(T_j\to\infty\) along which \(\bar H\to p\); the native envelopes keep these averages in a compact subset of \((0,\infty)\). Equation (37), nonnegativity, and Fatou imply \(\int_S^\infty G_p(H(t))dt/t<\infty\). By (9) and (11), \(dH/d\log t\le H\). Hence an excursion above \(p+\varepsilon\) forces an interval of fixed positive logarithmic length immediately before it on which \(H\ge p+\varepsilon/2\). An excursion below \(p-\varepsilon\), for \(0<\varepsilon<p\), forces such an interval immediately after it on which \(H\le p-\varepsilon/2\). On either interval \(G_p\) has a fixed positive lower bound. Infinitely many excursions give disjoint intervals and contradict integrability. Thus \(H\to p\). Regular variation and then (29) follow; the native exponent restrictions give \(p\in[1,3/2]\).

No bound on \(\sup_T D(S,T)\), or even an estimate \(D=o(L)\), is supplied by the current native inputs. Equation (39) identifies the precise additional saturation estimate that would convert this unsigned budget into curvature stabilization.

## Comparison at the boundary

The following examples are positive Laplace transforms, not Ising correlations. They test the logical strength of the scalar transfer and envelope arguments only. No spatial correlation family, current representation, or counterexample to the original problem is asserted.

### Signed curvature without finite amplitude

Fix \(1<p<3/2\), and set

\[
b=\frac{|\Gamma(p-i)|}{\Gamma(p)},\qquad
\gamma=\frac{b^2}{2(2p+1)}>0.
\tag{40}
\]

Choose \(c_*>0\) to make the following spectral density have total mass one:

\[
Q_*(t)=c_*\int_0^{e^{-4}}e^{-ts}s^{p-1}
\bigl(\log(1/s)\bigr)^\gamma
\left[1+\bigl(\log(1/s)\bigr)^{-1/2}\cos\bigl(\log(1/s)\bigr)\right]ds.
\tag{41}
\]

The bracket is at least \(1/2\), and the density is integrable. Thus \(Q_*\) is completely monotone and has a positive transfer measure. Put \(u=\log t\), \(v(u)=\log(e^{pu}Q_*(e^u))\), and \(\phi=\arg\Gamma(p-i)\). Direct Laplace asymptotics give

\[
\begin{aligned}
v(u)&=\gamma\log u+\log(c_*\Gamma(p))
+bu^{-1/2}\cos(u+\phi)+O(u^{-1}),\\
v'(u)&=-bu^{-1/2}\sin(u+\phi)+O(u^{-1}).
\end{aligned}
\tag{42}
\]

These derivative estimates can be justified without differentiating an unspecified error term. For fixed real \(\alpha,\eta\), define

\[
I_{\alpha,\eta}(u)=\int_0^{e^{u-4}}e^{-r}r^{p-1-i\eta}(u-\log r)^\alpha dr.
\tag{43}
\]

Split the integral at \(e^{-u/2}\) and \(e^{u/2}\). On the middle interval, Taylor expansion and the integrability of \(e^{-r}r^{p-1}|\log r|\) give

\[
I_{\alpha,\eta}(u)=u^\alpha\Gamma(p-i\eta)+O(u^{\alpha-1}).
\tag{44}
\]

The lower tail is exponentially small in \(u\); the upper tail is superexponentially small. This remains true for negative \(\alpha\), since \(u-\log r\ge4\) on the whole integration domain. With \(E=e^{u-4}\), exact differentiation gives

\[
I_{\alpha,\eta}'(u)
=\alpha I_{\alpha-1,\eta}(u)+e^{-E}E^{p-i\eta}4^\alpha.
\tag{45}
\]

Now use \(e^{pu}Q_*(e^u)=c_*[I_{\gamma,0}(u)+\operatorname{Re}(e^{iu}I_{\gamma-1/2,1}(u))]\). Equations (44)–(45) prove both assertions in (42).

Consequently,

\[
\int_{u_0}^U v'(u)^2du
=\frac{b^2}{2}\log U+C+O(U^{-1/2}).
\tag{46}
\]

Indeed, the square in (42) is \(b^2\sin^2(u+\phi)/u+O(u^{-3/2})\); the oscillatory cosine integral has a convergent tail. The exact curvature identity for this comparison is

\[
\frac{t^2Q_*''(t)}{Q_*(t)}-p(p+1)
=v''(u)-(2p+1)v'(u)+v'(u)^2.
\tag{47}
\]

After integration, the logarithmic divergences from (42) and (46) cancel because \((2p+1)\gamma=b^2/2\). Therefore

\[
\int_{t_0}^T\left[\frac{t^2Q_*''(t)}{Q_*(t)}-p(p+1)\right]\frac{dt}{t}
=C_*+O((\log T)^{-1/2}),
\qquad
t^pQ_*(t)\sim c_*\Gamma(p)(\log t)^\gamma\longrightarrow\infty.
\tag{48}
\]

The square response integral diverges as \((b^2/2)\log\log T\), exactly as (14) requires. Since \(1<p<3/2\), the sampled sequence \(q_n^*=Q_*(n)\) satisfies \(cn^{-2}\le q_n^*\le Cn^{-1}\) and \(\sum n^2(q_n^*)^2=\infty\). The summable discretization estimates (23)–(26) apply to it, so its discrete signed curvature series converges as well. This demonstrates that signed curvature convergence alone cannot supply a finite amplitude from these scalar inputs.

### Finite saturation deficit without amplitude normalization

A simpler comparison separates the saturation criterion from normalization. For \(a_0>0\) and \(1<p<3/2\), let

\[
Q_0(t)=(1+t)^{-p}[1+\log(1+t)]^{-a_0}
=\frac1{\Gamma(a_0)}\int_0^\infty
u^{a_0-1}e^{-u}(1+t)^{-(p+u)}du.
\tag{49}
\]

Every integrand is a positive Laplace transform: for \(v>0\),
\((1+t)^{-v}=\Gamma(v)^{-1}\int_0^\infty e^{-ts}e^{-s}s^{v-1}ds\).
Thus (49) has a positive probability transfer measure. It satisfies the same scalar polynomial envelopes and divergent axial bubble series, but

\[
t^pQ_0(t)\sim(\log t)^{-a_0}\longrightarrow0.
\tag{50}
\]

Its continuous response satisfies \(H_0(t)=p+a_0/\log t+O((\log t)^{-2}+t^{-1})\). In logarithmic time, \(H_0'=O((\log t)^{-2})\), so \(G_p(H_0)=O((\log t)^{-2})\) and the integrand defining \(E\) in (36) is \(O((\log t)^{-4})\). Both are integrable against \(dt/t\). Replacing \(Lg(\bar H)\) in (36) by its tangent line at \(p\) only increases the deficit, and gives exactly \(\int G_p(H_0)dt/t+E\). Hence \(\sup_TD(S,T)<\infty\), despite (50).

This example does not satisfy the convergent signed curvature hypothesis in (2)–(4), so the zero amplitude in (50) is consistent with the positive-or-infinite alternative there.

## Remaining native estimate

The actual progress is the distinction between three levels of control. A bounded square-root saturation deficit would prove exponent and curvature stabilization. Signed curvature convergence would additionally force the normalized amplitude to have a positive extended limit. Square summability of the response, or the stronger square summability of the curvature in (2), would make that amplitude finite.

The available Ising inputs prove the unsigned budgets, the logarithmic local bounds, and the finite-scale identities. They do not establish any of these three additional conditions. In particular, they give no cancellation estimate for \(\sum(K_n-p(p+1))/n\), no finite bound for its quadratic correction, and no bounded saturation deficit. The comparison examples explain why the weaker conclusions cannot silently discharge these missing requirements. Even a successful amplitude estimate would still leave full-law uniqueness, non-Gaussianity, and special-conformal covariance to be proved.
