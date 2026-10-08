# Four-leg bond-response review

Review date: 2026-10-08. Independent audit of [the four-leg bond-response note](four-leg-bond-response.md) passes. The established normalized signed fourth-cumulant comparison is accepted as an input; this review checks its application, the new finite-response algebra, constants, and limiting scope. No numerical scan, test, or re-audit of the clock comparison was performed.

## Exact tilt

Binary reweighting by \(e^{\lambda E}\), \(E^2=1\), gives the stated affine raw-moment coordinate

\[
r=\frac{\tanh\lambda}{1+g\tanh\lambda}.
\]

The denominator is positive for every finite real \(\lambda\). Zero field preserves vanishing one-leg means, including after a signed tilt. Expanding the fourth cumulant therefore gives exactly \(Q(\lambda)=Q+rD_e+r^2B_e\): the raw four-leg moment is affine, each pair product is quadratic, and \(r'(0)=1\) identifies the linear coefficient with the coupling derivative.

The argument retains all four fixed linear smearings. For nonnegative weights, multilinearity and the triangle inequality extend pointwise normalized signed cumulant domination to the smeared \(Q\), even if supports overlap. No fusion of legs or differentiation of the weights is involved.

## Lower bound and deletion

The full sign flip has coordinate \(-R_e\). Its one-sided comparison \(Q_{J^{e,-}}\le Q_J\) is sufficient to obtain \(D_e\ge R_eB_e\) when \(J_e>0\). Continuity yields \(D_e\ge0\) at zero coupling. Positive-baseline GKS gives every \(c_{ij}\ge0\), hence \(B_e\ge0\).

For deletion, \(p_e=\gamma_eR_e\) and direct elimination of \(D_e\) gives

\[
p_eD_e-p_e^2B_e
=\gamma_e(R_eD_e-R_e^2B_e)
+\gamma_e(1-\gamma_e)R_e^2B_e.
\]

Since \(\Delta_e^-C_{ij}=R_ec_{ij}\), this is precisely equation (12), with no missing normalization or factor. Ferromagnetic comparison to the isolated edge gives \(t\le g<1\), and

\[
\gamma_e=\frac12-\frac{t(g-t)}{2(1-tg)}
\in\left[\frac{1-t}{2},\frac12\right].
\]

The function \(\gamma(1-\gamma)\) increases on this interval, so its lower bound is \((1-t^2)/4=\operatorname{sech}^2(J_e)/4\). Equation (13) follows with the stated constant. At \(J_e=0\), deletion and sign flip are identical to the baseline and their responses vanish. No division by \(R_e\) is needed; if equation (12) is extended to that endpoint, its explicit rational expression gives the continuous value \(\gamma_e=1/2\).

The signed-interval caution is correct. Equation (8) compares intermediate weakenings to the positive starting point; it does not establish monotonicity along the entire path ending at a negative coupling.

## Sequential budget

Every successive deletion leaves a nonnegative-coupling background, so the preceding argument remains applicable at each step. Distinct edges retain their original coupling until their own deletion. Telescoping consequently proves (14). The lower bound on the coefficients for \(J_e\le\beta_c\), together with \(Q_{J^{(m)}}\ge0\), gives exactly the factor \(4\cosh^2\beta_c\) in (15).

The responses on the right belong to the successively depleted backgrounds. The note correctly supplies no replacement by responses measured in the original graph, and no conclusion that an individual response survives a long depletion sequence.

## Critical passage

For fixed finite source supports, fixed finite weights, and a fixed finite edge window, all displayed quantities are functions of finitely many spin moments and finite local tilt factors. The established critical local convergence therefore passes the identities and inequalities to the canonical state. The derivative \(D_e\) may be passed using its explicit covariance formula (4), or defined through the analytic local one-edge tilt; a global interchange of a derivative and a thermodynamic limit is unnecessary.

The retained limitation is essential: these facts do not give a uniform continuum lower bound, control a growing deletion window, or prove continuum non-Gaussianity. The new result is the normalized four-leg response inequality and its positive sequential budget.
