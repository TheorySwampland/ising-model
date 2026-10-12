# The actual single-spin fourth energy: a positive Laplace representation and zero Taylor radius

2026-10-12 UTC. Author research for Ising 3.3.5.

**Authors:** `/root/advance_zero_field_hierarchy` and `/root`. The first author derived the Laplace representation and Taylor obstruction; root checked its Bayes and Fourier algebra as an author. No author-side check is an independent review. This body is to be frozen before nonauthor audit.

## 1. Exact model and result

Take one unbiased spin \(S\in\{-1,1\}\), original source \(X=S\), and original observation rate \(q=1\). The actual observation is

\[
dO(t)=S\,dt+dW(t),\qquad O(0)=0.
\tag{S1}
\]

For the posterior given the full observation record, define

\[
\mathcal E(t)=E\left[\kappa_4(S,S,S,S\mid O[0,t])^2\right].
\tag{S2}
\]

Here \(\alpha=\rho=1\) and \(T_0=\mathcal E(0)=4\). Put

\[
\lambda(\xi)=\frac{1+\xi^2}{2},\qquad
\nu(d\xi)=\frac1{40}(1+\xi^2)(\xi^4-6\xi^2+25)
\operatorname{sech}\!\left(\frac{\pi\xi}{2}\right)d\xi.
\tag{S3}
\]

The measure \(\nu\) is finite and strictly positive, with total mass four. The exact energy satisfies

\[
\boxed{\quad
\mathcal E(t)=\int_{\mathbb R}e^{-t\lambda(\xi)}\nu(d\xi),
\qquad t\ge0.
\quad}
\tag{S4}
\]

All right derivatives at zero exist. If

\[
D_n=(-1)^n\mathcal E^{(n)}(0)=\int\lambda(\xi)^n\nu(d\xi),
\tag{S5}
\]

then \(D_n>0\) and

\[
\boxed{\quad
\lim_{n\to\infty}\left(\frac{D_n}{n!}\right)^{1/n}=+\infty.
\quad}
\tag{S6}
\]

Thus the ordinary zero-time Taylor series has radius **zero in this one fixed finite experiment**. No passage through graph size, source scale or observation dimension is needed for the obstruction.

Nevertheless, this same model has the positive-time estimate

\[
0<\mathcal E(t)\le4e^{-t/2},\qquad t\ge0,
\tag{S7}
\]

and rigorous finite-order signed remainder bounds at every order. This distinguishes the failure of a convergent Taylor-series route from the separate possibility of a positive-time energy bound.

## 2. Actual Bayes density and posterior cumulant

The scalar likelihood of the record through time \(t\), given \(S=s\), is proportional to

\[
\exp\{sO(t)-\tfrac12s^2t\}.
\]

Since \(s^2=1\), the factor depending only on \(t\) cancels in the posterior. Hence the endpoint \(h=O(t)\) is sufficient, and the posterior mean is \(\tanh h\). The fourth cumulant is

\[
U(h)=\frac{d^4}{dh^4}\log\cosh h
=4\operatorname{sech}^2h-6\operatorname{sech}^4h.
\tag{S8}
\]

For \(t>0\), write \(\varphi_t(h)=(2\pi t)^{-1/2}e^{-h^2/(2t)}\). The actual output is distributed as \(tS+\sqrt t\,Z\), with an independent standard Gaussian \(Z\). Therefore its density is exactly

\[
\frac12\varphi_t(h-t)+\frac12\varphi_t(h+t)
=e^{-t/2}\cosh h\,\varphi_t(h).
\tag{S9}
\]

In particular this is the signal-plus-noise average, not a centered-Gaussian substitute for the actual posterior law. Squaring S8 and multiplying by the likelihood factor gives

\[
\begin{aligned}
g(h)&=\cosh h\,U(h)^2\\
&=16\operatorname{sech}^3h-48\operatorname{sech}^5h
+36\operatorname{sech}^7h,\\
\mathcal E(t)&=e^{-t/2}\int_{\mathbb R}g(h)\varphi_t(h)\,dh.
\end{aligned}
\tag{S10}
\]

The last display extends continuously to \(t=0\), where \(g(0)=4\).

## 3. Fourier calculation, including the base formula

Use the convention

\[
\widehat g(\xi)=\int_{\mathbb R}e^{-i\xi h}g(h)\,dh,
\qquad
g(h)=\frac1{2\pi}\int_{\mathbb R}e^{i\xi h}\widehat g(\xi)\,d\xi.
\]

The base formula is

\[
F_1(\xi):=\int_{\mathbb R}\frac{e^{-i\xi h}}{\cosh h}\,dh
=\pi\operatorname{sech}\!\left(\frac{\pi\xi}{2}\right).
\tag{S11}
\]

Here is a direct proof. Integrate \(e^{-i\xi z}/\cosh z\) on the positively oriented rectangle with vertices \(-R,R,R+i\pi,-R+i\pi\). Its only enclosed pole is \(i\pi/2\), whose residue is \(e^{\xi\pi/2}/i\). The vertical contributions vanish as \(R\to\infty\), for every fixed real \(\xi\), because \(\cosh(\pm R+iy)\) grows exponentially in \(R\) uniformly away from that interior pole. On the top side,
\(\cosh(h+i\pi)=-\cosh h\) and \(e^{-i\xi(h+i\pi)}=e^{\xi\pi}e^{-i\xi h}\); reversing its orientation therefore gives the contribution \(e^{\xi\pi}F_1(\xi)\). The residue theorem yields

\[
(1+e^{\xi\pi})F_1(\xi)=2\pi e^{\xi\pi/2},
\]

which is S11. Both vertical decay and passage to the horizontal limits are justified by the absolute exponential decay of the integrands for fixed \(\xi\).

For \(u_p(h)=\operatorname{sech}^p h\), direct differentiation gives

\[
u_p''=p^2u_p-p(p+1)u_{p+2}.
\]

All derivatives decay exponentially, so integration by parts has no boundary term. Consequently

\[
F_{p+2}(\xi)=\frac{p^2+\xi^2}{p(p+1)}F_p(\xi),
\quad F_p=\widehat{u_p}.
\tag{S12}
\]

In particular

\[
\begin{aligned}
F_3&=\frac{1+\xi^2}{2}F_1,\\
F_5&=\frac{(1+\xi^2)(9+\xi^2)}{24}F_1,\\
F_7&=\frac{(1+\xi^2)(9+\xi^2)(25+\xi^2)}{720}F_1.
\end{aligned}
\]

Substitution into S10 gives

\[
\boxed{\quad
\widehat g(\xi)=\frac\pi{20}(1+\xi^2)(\xi^4-6\xi^2+25)
\operatorname{sech}\!\left(\frac{\pi\xi}{2}\right).
\quad}
\tag{S13}
\]

The polynomial is positive because \(\xi^4-6\xi^2+25=(\xi^2-3)^2+16\). Both \(g\) and its transform are integrable. Gaussian convolution and Fourier inversion are therefore legitimate, and

\[
\mathcal E(t)=\frac{e^{-t/2}}{2\pi}
\int e^{-t\xi^2/2}\widehat g(\xi)\,d\xi
=\int e^{-t\lambda(\xi)}\nu(d\xi).
\]

This proves S4 for \(t>0\), and dominated convergence proves it at zero. The total mass is \(g(0)=4\), by the same Fourier inversion.

## 4. All initial derivatives and the zero-radius conclusion

For every fixed integer \(n\ge0\), \(\lambda^n\nu\) has finite mass: its density is a polynomial times \(\operatorname{sech}(\pi\xi/2)\). For \(t\ge0\), the derivative integrands are bounded in absolute value by that integrable function. Differentiation under the integral and dominated convergence therefore prove all right derivatives, including their continuity at zero:

\[
(-1)^n\mathcal E^{(n)}(t)
=\int\lambda(\xi)^n e^{-t\lambda(\xi)}\nu(d\xi)>0.
\tag{S14}
\]

In particular the energy is completely monotone. The integral is holomorphic for \(\operatorname{Re}t>0\); this positive-time analyticity does not give analyticity across the endpoint zero.

To prove S6 without an asymptotic approximation, set \(a=\pi/2\). For \(x\ge0\),

\[
\operatorname{sech}(ax)\ge e^{-ax},\qquad
x^4-6x^2+25\ge16,\qquad
(1+x^2)^{n+1}\ge x^{2n}.
\]

Using evenness in S5 gives

\[
\begin{aligned}
D_n
&=\frac1{40\,2^n}\int_{\mathbb R}(1+x^2)^{n+1}
(x^4-6x^2+25)\operatorname{sech}(ax)\,dx\\
&\ge\frac4{5\,2^n}\int_0^\infty x^{2n}e^{-ax}\,dx
=\frac4{5\,2^n}\frac{(2n)!}{a^{2n+1}}.
\end{aligned}
\tag{S15}
\]

Since \((2n)!/n!=\prod_{j=n+1}^{2n}j\ge n^n\),

\[
\left(\frac{D_n}{n!}\right)^{1/n}
\ge\left(\frac4{5a}\right)^{1/n}\frac n{2a^2}
\longrightarrow\infty.
\]

This proves S6. The coefficient magnitudes \(D_n/n!\) have infinite \(n\)-th root limit, so the ordinary Taylor series diverges at every nonzero argument, positive or negative.

## 5. Exact finite-order remainders and small-order checks

The integral representation gives more information than the failure of analytic summation. For every integer \(N\ge0\) and every \(t\ge0\), Taylor's integral identity for \(e^{-t\lambda}\) gives

\[
\begin{aligned}
\mathcal E(t)&=\sum_{n=0}^N\frac{(-1)^nD_n}{n!}t^n+R_N(t),\\
R_N(t)&=\frac{(-1)^{N+1}t^{N+1}}{N!}
\int\lambda^{N+1}\left[\int_0^1(1-u)^N e^{-ut\lambda}\,du\right]d\nu.
\end{aligned}
\tag{S16}
\]

The inner integrand is nonnegative, and it is bounded by \((1-u)^N\lambda^{N+1}\), which is integrable. Tonelli's theorem and the finite moment \(D_{N+1}\) justify the formula. Consequently

\[
\boxed{\quad
0\le(-1)^{N+1}R_N(t)
\le\frac{D_{N+1}}{(N+1)!}t^{N+1},
\qquad N\ge0,\ t\ge0.
\quad}
\tag{S17}
\]

Thus each finite-order expansion is legitimate even though the infinite series diverges. The constants in S17 are explicit for this single model and grow too quickly for a nonzero Taylor radius. Since \(\lambda\ge1/2\) and \(\nu(\mathbb R)=4\), S7 follows immediately.

As an algebraic check on the normalization, write \(m=\tanh h\). The actual posterior-field generator is \(L=\tfrac12\partial_h^2+\tanh h\,\partial_h\). On a polynomial \(p(m)\), the first-derivative terms cancel, giving

\[
Lp(m)=\tfrac12(1-m^2)^2p''(m).
\tag{S18}
\]

Here

\[
p(m)=U(h)^2=(-2+8m^2-6m^4)^2
=4-32m^2+88m^4-96m^6+36m^8.
\]

The constant coefficient of \(Lp\) is \(-32\); the coefficients of \(m^2,m^4\) in \(Lp\) are \(592,-2528\). Therefore

\[
\mathcal E(0)=4,\qquad
\mathcal E'(0)=-32,\qquad
\mathcal E''(0)=592,\qquad
\mathcal E'''(0)=6(-2528)-2(592)=-16352.
\tag{S19}
\]

The first two derivatives agree with the sharp already reviewed initial-energy constants. S17 supplies, for example, the fully justified single-spin statement

\[
\mathcal E(t)=4-32t+296t^2+R_2(t),
\qquad -\frac{8176}{3}t^3\le R_2(t)\le0,
\quad t\ge0.
\tag{S20}
\]

## 6. Consequence for the research route, and exact provenance

This calculation establishes a concrete limitation of an all-order initial-jet strategy: a family-wide nonzero **ordinary Taylor radius** cannot be obtained from such jets when the family already contains S1. A uniform positive-time relative upper bound remains compatible with this example; S7 proves one for this model. A semigroup estimate, a direct integral argument, or a finite-order remainder controlled uniformly for the original family can still be relevant; none of those general-family statements is proved here.

The original source and rate in this counterexample are held fixed, and the average is the exact actual output law. The example changes neither the status of the established relative lower direction nor the unresolved general positive-time relative upper direction for the original Ising experiment. It proves no three-dimensional scaling or conformal statement.

The repository `AGENTS.md`, the own-unit original problem, the full frozen sixth-tensor/curvature author manuscript and its full independent review were read as recorded in the companion `zero-field-eighth-tensor.md`. This proof uses only the explicit single-spin Bayes calculation, differentiation, an elementary Fourier contour calculation and its recurrence, and standard integral identities whose complete needed steps are displayed above. It does not rely on CJN monotonicity, a general signed-field cumulant comparison, or a general higher-tensor bound. No primary paper's uninspected proof is adopted.

All mathematics in this body was derived analytically. No numerical quadrature or symbolic computer output is a proof premise. All newly written files are confined to `/workspace/scratch/d781838df207/zero_field_hierarchy_research/`; no repository, peer unit or previously frozen body was changed. The separate freeze record supplies the exact bytes to be independently reviewed.
