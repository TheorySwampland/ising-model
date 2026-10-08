# Opposite endpoint susceptibility sign on a cubic ladder

Research date: 2026-10-08. An exact reflected six-spin example shows that the transported conditional-susceptibility correction can have either sign, even on an admissible nearest-neighbor cubic background. In one amplitude interval, dropping this correction strictly underestimates the actual endpoint relative entropy. The discrepancy persists at arbitrarily small positive amplitude gaps and has an explicit nonzero cubic coefficient.

The construction has zero coupling on every omitted cubic edge. It belongs to the critically dominated signed-background class, but it is not the prescribed full critical cubic model or its straight defect state. It obstructs a universal sign argument for deleting the transported term. It does not disprove a logarithmic entropy bound for the target model or a different upper bound using additional spatial information.

The six-spin mechanism was derived by the `tilted_slab_gluing` branch. The coordinating lattice-response author independently reconstructed its central odds, strict sign, and entropy implication before this source was written. The completed [independent actual-file review](cubic-ladder-susceptibility-sign-review.md) passed all fourteen equations, the ferromagnetic strengthening, and the stated scope without correction. The source author and coordinating author read that complete review.

## Admissible reflected background

Fix \(\beta=\beta_c>0\). The calculation below is valid for every \(\beta>0\). For \(j\in\{-1,0,1\}\), let

\[
a_j=(0,0,j),\qquad b_j=(1,0,j),\qquad
X_j=\sigma_{a_j}\sigma_{b_j},\qquad
\kappa_\theta=-\beta+2\beta\theta,
\quad 0\le\theta\le1.
\tag{1}
\]

Give the three rungs \(a_jb_j\) coupling \(\kappa_\theta\), and give the four vertical edges \(a_{-1}a_0,a_0a_1,b_{-1}b_0,b_0b_1\) coupling \(\beta\). Every other edge of \(\mathbb Z^3\) has coupling zero. There is no external field. Thus every coupling has magnitude at most \(\beta_c\), and reflection in \(z=0\) preserves the model. Its Gibbs law is the finite six-spin Gibbs law times independent fair spins on all remaining sites.

Write \(\mu_\theta\) for this actual law, and define

\[
B=2\beta(X_{-1}+X_0+X_1),\qquad
\mu_\theta=\frac{e^{\theta B}}{\mu_0(e^{\theta B})}\mu_0.
\tag{2}
\]

Let \(\mathscr P\) observe the complete physical plane \(z=0\), and put \(P_\theta=\mu_\theta|_{\mathscr P}\). The independent spins outside \(a_0,b_0\) have the same law at every amplitude. The central pair retains both physical orientations; global spin reversal makes its two configurations with the same product equiprobable. Consequently all the endpoint entropies and Fisher information below equal those of the actual central product \(Z=X_0\). This reduction uses a common conditional law, not a change of the observed model.

## Exact central law

For fixed central spins \(A=\sigma_{a_0}\), \(B_0=\sigma_{b_0}\), and product \(z=AB_0\), the upper conditional half partition function is

\[
\begin{aligned}
F_z(\kappa)
&=\sum_{u,v=\pm1}\exp\{\kappa uv+\beta Au+\beta B_0v\}\\
&=4\cosh^2\beta\,\cosh\kappa
\left(1+z\tanh^2\beta\,\tanh\kappa\right).
\end{aligned}
\tag{3}
\]

Set

\[
J=\operatorname{arctanh}(\tanh^2\beta)>0,\qquad
C_\beta=\frac{4\cosh^2\beta}{\cosh J}.
\]

Then \(F_z(\kappa)=C_\beta\cosh(\kappa+zJ)\). The lower half is identical, and the two halves are independent given the central pair. Including the central rung, the exact product probability is

\[
p_\theta:=P_\theta(Z=+1),\qquad
P_\theta(Z=z)
=\frac{e^{\kappa_\theta z}\cosh^2(\kappa_\theta+zJ)}
{\displaystyle\sum_{w=\pm1}e^{\kappa_\theta w}\cosh^2(\kappa_\theta+wJ)}.
\tag{4}
\]

In particular, writing \(\Phi(\kappa)=\log[p_\theta/(1-p_\theta)]\) when \(\kappa=\kappa_\theta\),

\[
\Phi(\kappa)
=2\kappa+2\log\cosh(\kappa+J)-2\log\cosh(\kappa-J),
\]

\[
\Phi'(\kappa)
=2+2\bigl[\tanh(\kappa+J)-\tanh(\kappa-J)\bigr]>0,
\qquad
p_\theta'=2\beta\,p_\theta(1-p_\theta)\Phi'(\kappa_\theta)>0.
\tag{5}
\]

All inequalities are strict because \(\beta,J>0\) and both product probabilities lie strictly between zero and one. Thus the actual observed product law is strictly increasing with amplitude throughout the admissible interval.

## Conditional susceptibility and transport

Differentiating \(\log F_z\) in \(\kappa\) gives the conditional mean and variance of a hidden raw rung:

\[
\mu_\theta(X_1\mid\mathscr P)=\tanh(\kappa_\theta+ZJ),\qquad
\operatorname{Var}_{\mu_\theta}(X_1\mid\mathscr P)
=\operatorname{sech}^2(\kappa_\theta+ZJ).
\tag{6}
\]

The lower half has the same variance and is conditionally independent of the upper half. Since the central rung is observed, the actual full-source conditional susceptibility is therefore

\[
\boxed{\quad
U_\theta(Z):=\operatorname{Var}_{\mu_\theta}(B\mid\mathscr P)
=8\beta^2\operatorname{sech}^2(\kappa_\theta+ZJ).
\quad}
\tag{7}
\]

Its difference between the two observed product values is

\[
\begin{aligned}
\Delta U_\theta
&:=U_\theta(+1)-U_\theta(-1)\\
&=-\frac{8\beta^2\sinh(2\kappa_\theta)\sinh(2J)}
{\cosh^2(\kappa_\theta+J)\cosh^2(\kappa_\theta-J)}.
\end{aligned}
\tag{8}
\]

Hence \(\Delta U_\theta\) is positive for \(\theta<1/2\), zero at \(1/2\), and negative for \(\theta>1/2\). For every \(s<t\), the exact change of expectation is

\[
\boxed{\quad
P_t(U_s)-P_s(U_s)=(p_t-p_s)\Delta U_s.
\quad}
\tag{9}
\]

By (5), its sign is positive when \(s<1/2\) and negative when \(s>1/2\). The susceptibility in (9) is always computed in the \(s\)-law. Thus this is a sign change of genuine opposite-endpoint transport, rather than a comparison of \(U_s\) with \(U_t\) in their respective matching laws.

## Exact entropy correction

Put \(\mathcal V_\theta=\operatorname{Var}_{\mu_\theta}B\), and let \(\ell_\theta\) and \(I_\theta\) be the score and Fisher information of the complete plane law. Finite normalized differentiation and total variance give

\[
\ell_\theta=\mu_\theta(B\mid\mathscr P)-\mu_\theta B,\qquad
\partial_\theta\ell_\theta=U_\theta-\mathcal V_\theta,\qquad
I_\theta=\mathcal V_\theta-P_\theta U_\theta.
\tag{10}
\]

These are identities for the actual observed laws. Their Fisher information can also be read directly from (5):

\[
I_\theta
=\frac{(p_\theta')^2}{p_\theta(1-p_\theta)}
=(2\beta)^2p_\theta(1-p_\theta)[\Phi'(\kappa_\theta)]^2.
\tag{11}
\]

For fixed \(t\), differentiate \(D(P_t\Vert P_s)\) twice with respect to \(s\). The value and first derivative vanish at \(s=t\), while the second derivative is \(\mathcal V_s-P_tU_s\). Integrating twice yields

\[
\boxed{\quad
D(P_t\Vert P_s)
=\int_s^t(u-s)I_u\,du
+\int_s^t(u-s)\bigl[P_uU_u-P_tU_u\bigr]\,du.
\quad}
\tag{12}
\]

By (9), the integrand in the second term has the sign opposite to \(\Delta U_u\) for every \(s<u<t\). Therefore

\[
\boxed{\quad
\begin{array}{ll}
\displaystyle D(P_t\Vert P_s)>\int_s^t(u-s)I_u\,du,
&\displaystyle \tfrac12<s<t\le1,\\[2mm]
\displaystyle D(P_t\Vert P_s)<\int_s^t(u-s)I_u\,du,
&\displaystyle 0\le s<t<\tfrac12.
\end{array}
\quad}
\tag{13}
\]

Strictness follows from \(p_t>p_u\), the strict sign of \(\Delta U_u\), and positivity of \(u-s\) on the integration interval. In particular the Fisher integral alone is not a universal upper bound, nor does the transported correction have a universal favorable sign in this admissible cubic class.

The upper-bound failure in the first line already occurs on an entirely ferromagnetic interpolation: all its rung couplings satisfy \(\kappa_u>0\), the vertical couplings equal \(\beta\), and the other couplings are zero. It therefore does not require frustration or a sign change along that comparison interval.

The failure is visible in arbitrarily short intervals. Fix \(s\in(0,1)\setminus\{1/2\}\), put \(t=s+d\), and let \(d\downarrow0\) with \(s+d\le1\). Analyticity of the finite probabilities in (4) gives

\[
\boxed{\quad
\lim_{d\downarrow0}\frac{D(P_{s+d}\Vert P_s)
-\displaystyle\int_s^{s+d}(u-s)I_u\,du}{d^3}
=-\frac{p_s'\Delta U_s}{6}\ne0.
\quad}
\tag{14}
\]

Indeed the exact correction is \(\int_0^d a[p_{s+a}-p_{s+d}]\Delta U_{s+a}\,da\), and \(\int_0^d a(a-d)\,da=-d^3/6\). Thus equality at quadratic order does not justify dropping the correction at finite gap.

## Scope

Every interaction in the example is a genuine cubic nearest-neighbor edge with magnitude at most \(\beta_c\); all omitted interactions are zero. The source has the same reflected row form and physical normalization as the endpoint calculations, here with \(N=1\), and the observation is the complete physical plane. The background satisfies the structural hypotheses of critically dominated signed-background arguments, while its central observation and hidden halves are explicitly solvable.

This example rules out a universal monotone-sign removal of the second integral in (12). It does not give a lower bound contradicting the desired logarithmic entropy estimate, and it does not establish failure of endpoint cancellation in the prescribed nonzero-coupling critical model. Any such model-specific conclusion still requires an additional spatial estimate. No canonical theorem, navigation file, old verification, numerical scan, or commit is changed by this derivation.
