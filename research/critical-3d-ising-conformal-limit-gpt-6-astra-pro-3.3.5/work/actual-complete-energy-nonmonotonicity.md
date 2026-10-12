# The actual complete fourth-tensor energy need not be monotone at all times

2026-10-12 UTC. Ising 3.3.5 research candidate. Sole derivation author: /root/review_sixth_curvature, now acting as author of this separate note. This is not part of that agent's earlier independent Z review. No repository path or other unit is changed. The candidate requires a separate nonauthor review before adoption.

## 1. Result and its precise limitation

There is a finite two-spin zero-field ferromagnetic Ising model, a strictly positive full source \(X=\sum_iw_i\sigma_i\), and rates of the form \(q=w/\max_iE[X\sigma_i]\), satisfying \(q_iE[X\sigma_i]\le w_i\), for which the actual **complete** energy

\[
\mathcal E_\varepsilon(t)
=E\sum_{i,j,k=1}^{2}q_iq_jq_k
  \kappa_{4,h(t)}(X_\varepsilon,\sigma_i,\sigma_j,\sigma_k)^2
\tag{AN1}
\]

strictly increases between two positive observation times. The expectation is over the actual spin and Gaussian-output law; all eight ordered observer triples, including repetitions, are retained.

An explicit choice proved below is

\[
r=\frac1{\sqrt3},\quad J=\operatorname{arctanh}r,\quad
\varepsilon=10^{-10},\quad
w=(1,\varepsilon),\quad
\lambda=1+\varepsilon r,\quad q=(1,\varepsilon)/\lambda.
\tag{AN2}
\]

At

\[
t_1=10^4\lambda,\qquad t_2=2\cdot10^4\lambda
\]

the strict quantitative inequality is

\[
\boxed{\quad
\mathcal E_\varepsilon(t_2)-\mathcal E_\varepsilon(t_1)
>7\cdot10^{-6}\,\varepsilon^2q_2^3>0.
\quad}
\tag{AN3}
\]

This excludes a general all-time monotonicity proof of the relative posterior upper bound. It does **not** disprove that upper bound, or monotonicity on a common sufficiently small interval. The construction has \(t=u/q_2\) with \(u>0\) fixed and \(q_2\) small; these times diverge as \(\varepsilon^{-1}\). The increase is of size \(\varepsilon^5\), whereas the initial energy remains of order one. The example is a finite ferromagnet satisfying the source/rate algebra, not the original critical cubic lattice with its full Gaussian source.

The mechanism is exact. At the displayed times the first spin is almost determined by its much stronger observation. Conditional on that spin, the second spin has prior magnetization \(r\), at which its fourth cumulant vanishes. Its subsequent weak observation creates a nonzero fourth cumulant. The estimates below remove every contribution from residual uncertainty in the first spin and prove the limit for the entire tensor.

## 2. The original experiment and adaptation

Let

\[
P(\sigma_1,\sigma_2)=\frac14(1+r\sigma_1\sigma_2),
\quad 0<r<1,\quad
X_\varepsilon=\sigma_1+\varepsilon\sigma_2,\quad 0<\varepsilon\le1.
\]

The covariance source vector is

\[
F=(1+\varepsilon r,\ r+\varepsilon).
\]

Since \(1+\varepsilon r-(r+\varepsilon)=(1-r)(1-\varepsilon)\ge0\), its maximum is \(\lambda=1+\varepsilon r\). Thus the rates \(q=w/\lambda\) obey

\[
q_1F_1=1=w_1,\qquad
q_2F_2=\frac{\varepsilon(r+\varepsilon)}{1+\varepsilon r}
\le\varepsilon=w_2.
\tag{AN4}
\]

All couplings are finite and nonnegative, and both source coefficients and both rates are positive. The usual weighted-row argument consequently also gives \(\|\sqrt QG\sqrt Q\|_{\rm op}\le1\). That operator bound is not needed in the counterexample proof.

At actual observation strength \(t\), use

\[
Y_i=\sqrt{tq_i}\,\sigma_i+Z_i,\qquad
Z_1,Z_2\ \hbox{independent standard normals},
\]

with the original spin pair independent of the noises. Its posterior field is \(h_i=\sqrt{tq_i}\,Y_i\), and its posterior expectation will be denoted by \(\langle\cdot\rangle_Y\). Fix \(u>0\) and set \(t=u/q_2\). Then exactly

\[
tq_2=u,\qquad tq_1=u/\varepsilon.
\tag{AN5}
\]

No altered posterior law is substituted for this experiment.

## 3. An exponential payment for the unresolved first spin

Write

\[
D(Y)=\operatorname{Var}(\sigma_1\mid Y_1,Y_2),\qquad
\delta_\varepsilon(u)=E D(Y).
\]

Adding \(Y_2\) to the observation cannot increase the averaged conditional variance. The marginal first spin is unbiased, and its own channel strength is \(v=u/\varepsilon\). If \(p_+\) and \(p_-\) are the standard-normal densities centered at \(+\sqrt v\) and \(-\sqrt v\), Bayes' formula gives

\[
E\operatorname{Var}(\sigma_1\mid Y_1)
=2\int_{\mathbb R}\frac{p_+(y)p_-(y)}{p_+(y)+p_-(y)}\,dy
\le\int_{\mathbb R}\sqrt{p_+(y)p_-(y)}\,dy=e^{-v/2}.
\]

Therefore

\[
\boxed{\quad
0\le\delta_\varepsilon(u)\le e^{-u/(2\varepsilon)}.
\quad}
\tag{AN6}
\]

This bound concerns the actual two-coordinate record, even though it is proved by discarding information for an upper bound.

For later use, any conditional fourth cumulant containing an observed argument \(\sigma_1\) satisfies

\[
\left|\kappa_{4,Y}(X_\varepsilon,\sigma_i,\sigma_j,\sigma_k)\right|
\le52\sqrt{D(Y)}
\quad\hbox{if at least one of }i,j,k\hbox{ is }1.
\tag{AN7}
\]

Indeed shift that occurrence by its conditional mean; a joint cumulant of order at least two is unchanged by this shift. In the partition formula, the sum of the absolute coefficients at order four is
\(1+7+12+6=26\). In the block containing the centered occurrence use
\(E[|\sigma_1-\langle\sigma_1\rangle_Y|\mid Y]\le\sqrt{D(Y)}\).
Every other spin factor has absolute value at most one, and
\(|X_\varepsilon|\le1+\varepsilon\le2\). The bound follows, including all repeated occurrences and regardless of which block contains the source.

Since \(q_i\le1\), the seven ordered triples other than \(222\) therefore contribute at most

\[
7\cdot52^2\delta_\varepsilon(u)=18928\delta_\varepsilon(u)
\tag{AN8}
\]

to the complete expected energy. They have not been omitted from AN1.

## 4. The remaining triple and its correct conditional limit

For any spin \(S\in\{-1,1\}\) with mean \(m\), put

\[
g(m)=\kappa_4(S,S,S,S)=-2+8m^2-6m^4.
\]

On \([-1,1]\), \(|g|\le2\) and \(|g'|\le8\); hence \(g^2\) is Lipschitz with constant \(32\). Let

\[
M=E[\sigma_2\mid Y_1,Y_2],\qquad
N=E[\sigma_2\mid \sigma_1,Y_2].
\]

The Markov structure gives
\(N=E[\sigma_2\mid \sigma_1,Y_1,Y_2]\) and \(M=E[N\mid Y_1,Y_2]\).
For fixed \(Y_2\), \(N\) is an affine function \(a(Y_2)+b(Y_2)\sigma_1\), with \(|b|\le1\). Consequently

\[
E|M-N|^2\le\delta_\varepsilon(u).
\tag{AN9}
\]

The only source error in the \(222\) triple is

\[
\kappa_{4,Y}(X_\varepsilon,\sigma_2,\sigma_2,\sigma_2)
=\varepsilon g(M)+R(Y),\qquad
R(Y)=\kappa_{4,Y}(\sigma_1,\sigma_2,\sigma_2,\sigma_2).
\]

The exact repeated-spin identity gives

\[
R=-2(1-3M^2)\operatorname{Cov}(\sigma_1,\sigma_2\mid Y),
\qquad |R|\le4\sqrt{D(Y)}.
\tag{AN10}
\]

Thus

\[
\left|
\frac1{\varepsilon^2}E[\varepsilon g(M)+R]^2
-E g(M)^2
\right|
\le\frac{16}{\varepsilon}\sqrt{\delta_\varepsilon(u)}
+\frac{16}{\varepsilon^2}\delta_\varepsilon(u).
\tag{AN11}
\]

Now put \(J=\operatorname{arctanh}r\), and define the one-spin **actual** energy

\[
H_J(u)=E\,g\!\left(\tanh(J+uS+\sqrt u\,Z)\right)^2,
\quad P(S=\pm1)=\frac{1\pm r}{2},
\quad Z\sim N(0,1)\ \hbox{independent of }S.
\tag{AN12}
\]

Conditional on \(\sigma_1=+1\), the posterior of \(\sigma_2\) from \(Y_2\) has precisely this prior and channel. The case \(\sigma_1=-1\) gives the same squared energy by spin/noise reversal and the evenness of \(g\). Therefore \(E g(N)^2=H_J(u)\), exactly. The Lipschitz bound and AN9 give

\[
|E g(M)^2-H_J(u)|\le32\sqrt{\delta_\varepsilon(u)}.
\tag{AN13}
\]

Combining AN6–AN13 proves the complete-tensor comparison

\[
\boxed{\begin{split}
\left|
\frac{\mathcal E_\varepsilon(u/q_2)}{\varepsilon^2q_2^3}
-H_J(u)
\right|
\le \mathfrak D_\varepsilon(u)
:={}&(32+16/\varepsilon)e^{-u/(4\varepsilon)}\\
&+16\varepsilon^{-2}e^{-u/(2\varepsilon)}
+151424\varepsilon^{-5}e^{-u/(2\varepsilon)}.
\end{split}}
\tag{AN14}
\]

Here the last coefficient uses \(\lambda^3\le8\), since
\(\varepsilon^2q_2^3=\varepsilon^5/\lambda^3\).
In particular, for every fixed \(u>0\),

\[
\frac{\mathcal E_\varepsilon(u/q_2)}{\varepsilon^2q_2^3}
\longrightarrow H_J(u)\quad(\varepsilon\downarrow0).
\tag{AN15}
\]

This is convergence of the full source and all eight ordered tensor entries after the stated normalization. It uses no exchange between a chosen component and the full energy, and no alternate output averaging.

## 5. Two explicit positive strengths for the biased one-spin channel

Choose \(r=1/\sqrt3\). Let \(M_u\) be the posterior mean of the biased spin in AN12, under its actual observation filtration. The elementary innovation calculation gives

\[
dM_u=(1-M_u^2)\,dW_u,\qquad M_0=r.
\]

For a polynomial in \(m\), its generator is therefore

\[
\mathscr L=\tfrac12(1-m^2)^2\frac{d^2}{dm^2}.
\]

With \(f=g^2=4-32m^2+88m^4-96m^6+36m^8\), direct differentiation gives

\[
\begin{split}
\mathscr Lf={}&-32+592m^2-2528m^4+4416m^6-3456m^8+1008m^{10},\\
\mathscr L^2f={}&592-16352m^2+97168m^4-244416m^6\\
&+305136m^8-187488m^{10}+45360m^{12}.
\end{split}
\tag{AN16}
\]

Since \(f(r)=0\), \(\mathscr Lf(r)=256/27\), and the sum of the absolute coefficients in the second line is \(896512\), two applications of Dynkin's formula give, for every \(u\ge0\),

\[
\left|H_J(u)-\frac{256}{27}u\right|
\le\frac{896512}{2}u^2.
\tag{AN17}
\]

All polynomials and generator terms are bounded on \([-1,1]\), so this is a justified integral-remainder bound for the actual biased channel, not an assumption about a Taylor radius. In particular \(H_J'(0)=256/27>0\), but a derivative alone is not used to assert the explicit finite example.

Take

\[
u_1=10^{-6},\qquad u_2=2\cdot10^{-6}.
\]

The two remainders in AN17 imply

\[
H_J(u_2)-H_J(u_1)
\ge\frac{256}{27}10^{-6}-\frac52\,896512\,10^{-12}
>7.2\cdot10^{-6}.
\tag{AN18}
\]

These are two strictly positive strengths.

## 6. Explicit finite counterexample and its scale

Use \(\varepsilon=10^{-10}\). At \(u_1\), the exponents in AN14 are \(2500\) and \(5000\); they are larger at \(u_2\). For example, \(e>2\) and \(2^{10}>10^3\) imply
\(e^{-2500}<10^{-750}\) and \(e^{-5000}<10^{-1500}\).
Substitution in the explicit polynomial prefactors of AN14 gives

\[
\mathfrak D_\varepsilon(u_1),\mathfrak D_\varepsilon(u_2)<10^{-100}.
\]

Therefore AN14 and AN18 give AN3 at
\(t_j=u_j/q_2\), which are exactly the two times in section 1.
Every parameter and every error bound belongs to one fixed finite two-spin model. No numerical integration is used to certify the inequality.

To compare its scale with the original initial payment, the \(111\) entry is exactly

\[
-\kappa_4(X_\varepsilon,s_1,s_1,s_1)
=2(1+\varepsilon r)q_1^{3/2}=\frac2{\sqrt\lambda}.
\]

Thus \(\mathcal E_\varepsilon(0)\ge4/\lambda\), and in fact
\(\mathcal E_\varepsilon(0)\to4\) as \(\varepsilon\downarrow0\).
On the other hand \(H_J(u)\le4\), so AN14 gives
\(\mathcal E_\varepsilon(u/q_2)\le
\varepsilon^5\lambda^{-3}(4+\mathfrak D_\varepsilon(u))\).
The late increase occurs in a very small residual energy, after the strongly observed source direction has been learned.

Accordingly, the conclusion is only that the actual complete energy is not generally nonincreasing for all observation strengths. The construction neither makes
\(\mathcal E_\varepsilon(t)/\mathcal E_\varepsilon(0)\) large nor places the increase in a fixed small time interval. It cannot be cited as a counterexample to the original fixed-positive-small-time relative upper, its PM cumulative form, or the critical cubic-lattice scaling target.

## 7. Provenance and checking boundary

The proof above is a self-contained finite Bayes/cumulant calculation. It does not assume the new Z sixth-tensor estimate, the MT multilayer comparison, any positive-field coupling-monotonicity statement, or a replica limit. The general task direction was supplied by /root: test actual full-energy monotonicity or a legitimate comparison, while preserving the source, rates, and actual output law. The two-spin biased-channel mechanism, the complete-tensor estimate AN14, and the explicit finite parameter choice were derived by this author.

Before this construction, a scratch Gaussian-quadrature probe in energy_probe.py checked 40 two-/three-spin parameter samples over strengths from zero to twelve and found no increase on those sampled grids. That finite negative search is not evidence for a monotonicity theorem and is not used anywhere in this proof. The explicit example lies at strengths near ten thousand and twenty thousand. No full-source counterexample was inferred from the already known single-entry PM obstruction or the old AO source-order obstruction.

The root AGENTS.md was read for the review task that preceded this derivation; AGENTS2.md was not read. Existing own-unit files and the reviewed Z/MT candidates were available as background, but no uncommitted prior-session proof was presumed to exist. This candidate has not yet received a separate independent nonauthor review.
