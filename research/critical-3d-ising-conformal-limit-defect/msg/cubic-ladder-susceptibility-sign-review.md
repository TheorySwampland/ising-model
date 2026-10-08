# Cubic ladder susceptibility sign review

Research date: 2026-10-08. Independent actual-file audit of [cubic-ladder-susceptibility-sign.md](cubic-ladder-susceptibility-sign.md), equations (1)–(14), including its admissibility and scope statements.

**Verdict: PASS.** All fourteen equations and both strict entropy comparisons reconstruct without correction. The example is a genuine nearest-neighbor cubic model with omitted edge couplings zero. It proves failure of a universal sign argument for deleting the opposite-endpoint susceptibility correction. It does not claim failure of the prescribed full critical model or of a logarithmic entropy bound.

## Graph and source

Equations (1)–(2) use six distinct cubic vertices, three horizontal rungs, and four vertical nearest-neighbor edges. Reflection across \(z=0\) exchanges the two hidden rungs. For every \(\theta\in[0,1]\), each rung coupling \(-\beta+2\beta\theta\) lies in \([-\beta,\beta]\), and the retained vertical couplings equal \(\beta\). With \(\beta=\beta_c\), all couplings therefore satisfy the stated critical domination condition. Zero omitted couplings decouple every other spin, so the infinite-volume law reduces exactly to the six-spin law times independent fair spins.

The derivative of the exponent with respect to \(\theta\) is precisely \(B=2\beta(X_{-1}+X_0+X_1)\). Thus this is the actual reflected row source with \(N=1\). The complete central plane retains the two orientations of each central product value with the same conditional probability \(1/2\), by global spin reversal. Every other observed plane spin has a common independent fair law. Removing these common conditional factors preserves endpoint relative entropy and Fisher information exactly.

## Half partition and conditional variance

Equation (3) follows by expanding each of its three edge factors into a hyperbolic cosine times \(1+\tanh(K)\sigma_i\sigma_j\). Summation over the two hidden spins retains only the empty term and the product of all three edge terms, which gives

\[
F_z(\kappa)=4\cosh^2\beta\cosh\kappa
\bigl[1+z\tanh^2\beta\tanh\kappa\bigr].
\]

With \(\tanh J=\tanh^2\beta\), the identity
\(\cosh\kappa[1+z\tanh J\tanh\kappa]=\cosh(\kappa+zJ)/\cosh J\)
verifies the alternate representation and its constant. The hidden halves are conditionally independent given the central pair. Their identical partition factors, multiplied by the central rung factor \(e^{\kappa z}\), give (4).

Taking the ratio of the two weights in (4) gives the displayed log odds in (5). Its derivative is strictly positive since \(J>0\) and \(\tanh\) is strictly increasing. The chain rule retains the factor \(2\beta\), so \(p_\theta'>0\) on the whole amplitude interval.

The first and second \(\kappa\)-derivatives of \(\log F_z\) are \(\tanh(\kappa+zJ)\) and \(\operatorname{sech}^2(\kappa+zJ)\), respectively. This proves (6). The central source term is measurable on the observed plane, while the two hidden source terms are conditionally independent and each carries coefficient \(2\beta\). Their two variances therefore sum to \(8\beta^2\operatorname{sech}^2(\kappa_\theta+ZJ)\), exactly (7).

For (8), the needed numerator identity is

\[
\cosh^2(\kappa-J)-\cosh^2(\kappa+J)
=-\sinh(2\kappa)\sinh(2J).
\]

Its denominator is strictly positive. Thus the difference \(\Delta U_\theta\) has sign opposite to \(\kappa_\theta\), vanishing only at \(\theta=1/2\). Equation (9) is the exact expectation change of a two-valued observable. Its susceptibility remains defined in the \(s\)-law, and the strict monotonicity of \(p\) proves the claimed transport signs.

## Entropy orientation and strict discrepancy

In (10), differentiation of the observed log density gives the conditional source mean minus the full source mean. Differentiating once more gives \(U_\theta-\mathcal V_\theta\). Total variance identifies the observed Fisher information as \(\mathcal V_\theta-P_\theta U_\theta\). The Bernoulli Fisher expression in (11) follows from the same score and has the stated \((2\beta)^2\) normalization.

For a fixed target \(t\), define \(f_t(s)=D(P_t\Vert P_s)\). Then

\[
f_t''(s)=\mathcal V_s-P_tU_s,
\qquad f_t(t)=f_t'(t)=0.
\]

Twice integrating from \(t\) to \(s\) gives
\(f_t(s)=\int_s^t(u-s)[\mathcal V_u-P_tU_u]\,du\).
Substitution of the total-variance identity proves (12), including the factor \(u-s\), its sign, and the direction \(D(P_t\Vert P_s)\).

For \(s<u<t\), its correction integrand is

\[
(u-s)(p_u-p_t)\Delta U_u.
\]

The first factor is positive and the second strictly negative. If \(1/2<s<t\le1\), the last factor is strictly negative throughout the open integration interval, so the correction is strictly positive. If \(0\le s<t<1/2\), it is strictly positive and the correction is strictly negative. This proves both strict inequalities in (13). In the first case every retained edge is ferromagnetic along the entire comparison interval, so no frustration is needed.

For (14), with \(t=s+d\) the correction is exactly

\[
\int_0^d a[p_{s+a}-p_{s+d}]\Delta U_{s+a}\,da.
\]

The finite-law analytic expansion, uniform for \(0\le a\le d\), is
\(p_{s+a}-p_{s+d}=p_s'(a-d)+O(d^2)\) and \(\Delta U_{s+a}=\Delta U_s+O(d)\).
Since \(\int_0^d a(a-d)\,da=-d^3/6\), the difference from the matching Fisher integral is
\(-p_s'\Delta U_s d^3/6+O(d^4)\).
Its coefficient is nonzero for every stated \(s\ne1/2\). The quadratic agreement therefore does not supply a finite-gap upper bound.

## Scope and verification record

The audit checked the actual six-spin construction, all fourteen numbered equations, complete-plane observation reduction, exact opposite-law susceptibility, both entropy signs, the ferromagnetic interval, and the cubic coefficient. No external theorem, numerical scan, old proof rerun, or unverified critical exponent is needed for these identities.

The source correctly separates this admissible sparse cubic background from the prescribed full critical cubic model and its straight defect. Its conclusion only excludes universal monotone-sign removal of the transported term in (12). It neither contradicts a logarithmic target entropy bound nor establishes a model-specific transport failure at large source length.

This review changes no source, canonical, or navigation file and makes no commit.
