# Clock derivative-bound review

Review date: 2026-10-08. Independent actual-file audit of [the derivative-bound note](clock-derivative-bound.md) passes. The normalized clock-character comparison is an accepted input; the audit checks the new derivative comparison, positive cavity polynomial, constants, weakening direction, current normalization, sharp example, and limiting scope. No numerical scan or test was performed.

## Normalized derivative

The factor convention is \(Q=2c_p\) and the clock exponent has coupling \(2L_e\cos(q\cdot\theta)\). Hence

\[
D_eQ_L=2c_{p+q}(L)+2c_{p-q}(L)-4c_p(L)c_q(L)
=4\operatorname{Cov}^{\mathrm{clk}}_L(f_p,f_q).
\]

Raw character domination, including the product of the two normalized expectations, gives exactly

\[
|D_eQ_\kappa|\le D_eQ_J+8c_p(J)c_q(J)
=D_eQ_J+4G_eQ_J.
\]

No partition ratio appears. The two-clock difference-product integral equals twice the covariance; positive-reference covariance nonnegativity then supplies the lower derivative sign. The author clarified this factor convention in the positivity paragraph after the audit.

## Cavity polynomial

Deleting the response edge leaves a positive reference model. The two-replica identity

\[
e^{2J_eg}=\cosh^2J_e(1+2tg+t^2h)
\]

is exact, with \(t=\tanh J_e\), \(g=\cos(q\cdot\theta)\), and \(h=\cos(2q\cdot\theta)\). Replica independence gives the denominator \(1+2mt+m^2t^2=(1+mt)^2\), with \(m=G_0(u,v)\).

The numerator coefficients \(\langle f\rangle_0\), \(2\langle fg\rangle_0\), and \(\langle fh\rangle_0\) are nonnegative because each product is a positive linear combination of cosine characters. This is sufficient coefficient positivity; no stronger cone property is needed.

For this degree-two polynomial \(P\), \(P'/P\le2/t\) at positive \(t\) whenever \(P>0\). Combining the derivative of the common denominator with \(G_e=(m+t)/(1+mt)\) gives exactly

\[
D_e\log Q_J\le\frac{2(1-t^2)}{t(1+mt)}
=2(\coth J_e-G_e).
\]

The additional bound \(4/\sinh(2J_e)\) follows from \(G_e\ge t\). Adding the response correction \(4G_eQ_J\) yields \(2(\coth J_e+G_e)Q_J\), with the stated sign and factor.

## Weakening and zero case

For \(0<s\le t\), each monomial of degree at most two obeys \(s^k\ge(s/t)^2t^k\). Thus equation (12) has the correct lower-bound direction and the correct cavity factor

\[
\left[\frac{s}{t}\frac{1+mt}{1+ms}\right]^2.
\]

The factor \((1+mt)/(1+ms)\ge1\) strengthens the simpler tangent-ratio bound. Monotonicity supplies the upper bound. At complete deletion, the lower factor may tend to zero and makes no survival assertion.

When \(J_e>0\) and \(Q_J=0\), nonnegative polynomial coefficients force all three coefficients to vanish. The positive derivative is then zero, and the undivided signed comparison forces the signed derivative to vanish as well. The note's alternative analytic-interval argument is also valid. At \(J_e=0\), a zero deficit can have a nonzero derivative; the note correctly retains only the undivided bound in that case.

## Current normalization and sharpness

The current identity \(Q_J=2I_J/z_J^2\) gives

\[
\mathbb E_{\nu_J^{\mathrm{conn}}}N_e
=J_e[D_e\log Q_J+2G_e],
\]

because \(D_e\log z_J=G_e\). Both bounds in (14) therefore have the correct normalization. This statement requires a nonzero connected-source numerator, as specified.

For the tree with two source leaves on each hub, the within-hub pairing equals the four-spin moment, while each cross pairing contributes \(r_1r_2r_3r_4\tanh^2J_e\). Consequently \(Q_J=2r_1r_2r_3r_4\tanh^2J_e\), proving the claimed simultaneous sharpness of the logarithmic and current-intensity upper bounds.

## Source and limit scope

Repeated labels remain integer clock charges, so they do not change the response algebra. Fixed nonnegative four-leg smearings sum nonnegative numerator coefficients over a common denominator, preserving every displayed constant and zero-deficit convention. The current-law subsection separately restricts itself to four distinct terminals.

For fixed finite sources and a fixed response edge, the derivatives are finite combinations of local spin moments. Local convergence and the exact bounded one-edge tilt pass the undivided identities and inequalities to the canonical state; logarithmic forms require a positive limiting deficit. The note correctly makes no claim about growing source supports, geometric domination of the conditioned current cluster, or a macroscopic response lower bound.
