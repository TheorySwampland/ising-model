# Independent review of boundary saturation

Review date: 2026-10-06. Reviewed the complete [boundary saturation note](boundary-saturation.md), equations (1)–(27), including the final coefficient criterion (20a), against independent reconstructions of the association bound, best-linear-prediction comparison, centered-leaf influence bound and half-space scaling criterion. A delegated reviewer separately checked the sharp $\tanh\beta$ constant, and another checked the discrete tail including its diagonal and borderline exponent. The direct DSS finite-change statement and the source locators for the separated physics calibration were checked in primary sources. The final written note passes this review.

## Verdict

The exact finite response, posterior association and observation-risk inequalities pass. The patch estimate has no missing cross term or logarithm. The actual half-space bound with $q=2$ is sufficient for the claimed $C_f/\alpha+C_fR^{-2\Delta}$ saturation estimate, but remains an additional unproved premise. The existing bulk bound supplies only the insufficient numerical majorant with $q=2\Delta$. A bound with $q>2$ would contradict the stipulated positive reflected bulk covariance. Neither saturation nor Gaussian exclusion is established without an additional actual-model estimate.

## Association

Work first in a finite symmetric free box, with complete separating-plane spin vector $b$. Let $M(b)=\mathbb E[U\mid b]$ for a bulk source supported strictly on one side. Suppose deterministic numbers $\ell_i\ge0$ satisfy

\[
|M(b^{i,+})-M(b^{i,-})|\le2\ell_i
\]

for every coordinate and every fixed configuration of the other plane spins. Put $L(b)=\sum_i\ell_i b_i$. Both $L+M$ and $L-M$ are coordinatewise increasing, since their increments on flipping coordinate $i$ are $2\ell_i\pm\Delta_iM\ge0$.

For any actual diagonal Gaussian record $Y_i=\sqrt{s_i}b_i+Z_i$, the conditional spin system retains its ferromagnetic pair couplings and acquires only signed site fields. FKG association therefore applies to increasing functions of $b$ under every such posterior. It gives

\[
0\le\operatorname{Cov}(L+M,L-M\mid Y)
=\operatorname{Var}(L\mid Y)-\operatorname{Var}(M\mid Y).
\]

Thus $\operatorname{Var}(M\mid Y)\le\operatorname{Var}(L\mid Y)$ exactly. Signed source coefficients cause no difficulty: only the absolute coordinate oscillations enter. A dense Gaussian readout would change pair interactions through its quadratic likelihood term and is outside this association argument.

## Linear prediction

Let $G=\mathbb E(bb^{\mathsf T})$ in the zero-field prior, and let $A=\operatorname{diag}(\sqrt{s_i})$, permitting zero precisions. For each deterministic vector $v$, the conditional mean is the optimal predictor of $v^{\mathsf T}b$ in squared error. Comparing it with its best linear predictor from $Y=Ab+Z$ yields

\[
\mathbb E\operatorname{Cov}(b\mid Y)
\preceq G-GA(I+AGA)^{-1}AG.
\]

This is an average posterior covariance comparison, not a pointwise matrix order for covariance at arbitrary signed fields. The inverse exists because $I+AGA$ is positive definite. No Gaussianity of $b$ is assumed.

When every coordinate has the same positive precision $s$, the right side is $G(I+sG)^{-1}\preceq s^{-1}I$. Therefore

\[
\mathbb E\operatorname{Var}(M\mid Y)
\le s^{-1}\sum_i\ell_i^2.
\]

For a finite observed patch $I$, the unobserved coordinates cannot be discarded. A direct estimator gives a useful bound without a cross term. Predict $L$ by $\widehat L=\sum_{i\in I}\ell_iY_i/\sqrt{s_i}$, taking positive precisions on $I$. Then

\[
L-\widehat L
=\sum_{i\notin I}\ell_i b_i
-\sum_{i\in I}\frac{\ell_i}{\sqrt{s_i}}Z_i.
\]

The two terms are independent and centered, so

\[
\boxed{
\mathbb E\operatorname{Var}(M\mid Y_I)
\le\sum_{i\in I}\frac{\ell_i^2}{s_i}
+\ell_{I^c}^{\mathsf T}G\ell_{I^c}.
}
\]

In the last quadratic form, the vector is extended by zero on $I$. This estimate is valid in every finite free box, with all its unobserved plane vertices retained.

## Centered leaf

The constant $\tanh\beta$ is valid. A direct integration of DSS over a field interval of length $2\beta$ would give only the weaker coefficient $\beta$; the sharp constant uses an extra centering step.

Fix all boundary spins except $b_i$, and let $y=i+e_1$ be its sole neighbor in the positive half-space graph $H$. Other pinned plane spins induce arbitrary finite signed fields $h$ on $H$. Add a leaf spin $s$ joined only to $y$ with coupling $\beta$, initially with zero leaf field. Conditional on $s=\pm1$, the law on $H$ is exactly the law for the two boundary configurations being compared.

Writing $t=\tanh\beta$, summing out the zero-field leaf leaves the original law on $H$ unchanged and gives $m_s=t m_y$. Now put the signed field

\[
r_*=-\operatorname{arctanh}(m_s)
\]

on that leaf. This makes its mean zero. It does not change either conditional law on $H$ given the leaf value, because the added field is constant after that conditioning. For

\[
D_x=\mathbb E[\sigma_x\mid s=+1]
-\mathbb E[\sigma_x\mid s=-1],
\]

the centered-leaf law therefore satisfies $\operatorname{Cov}(\sigma_x,s)=D_x/2$. Ferromagnetic monotonicity gives $D_x\ge0$. DSS covariance domination at arbitrary signed fields on the augmented finite graph gives

\[
\frac{D_x}{2}
\le G_{H+\mathrm{leaf},0}(x,s)
=tG_H^{\mathrm f}(x,y).
\]

The last equality again follows by summing out a zero-field leaf. Hence the actual coordinate oscillation obeys

\[
\boxed{
\ell_i=\tanh\beta\sum_{x\in H}|w_x|G_H^{\mathrm f}(x,i+e_1),
\qquad
|\Delta_iM|\le2\ell_i.
}
\]

The comparison is exactly the signed-field statement in [Ding–Song–Sun, arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/abs/2107.09243v3), checked in the primary source. No Loewner covariance domination is used. Applying DSS before centering the leaf would leave a factor $1/(1-m_s^2)$ and would not establish the claimed constant. With zero other fields, equality holds for the one-spin response, confirming the sharp coefficient over this finite-graph field class.

The canonical note instead invokes the shorter direct finite-change proof. This is also correct: DSS Theorem 1.1, equation (1.3), compares the difference at arbitrary background $g\pm h$ with the difference at $\pm h$ for every nonnegative field vector $h$. Taking $h=\beta\delta_y$ gives its equation (6); expanding the one-site exponential tilt in the symmetric zero-field half-box gives $\langle\sigma_x\rangle_{\pm\beta\delta_y}=\pm\tanh\beta\,G_H^{\mathrm f}(x,y)$. The centered-leaf argument is an independent check that uses only the covariance corollary.

## Scale criterion

For a bulk source $w_{a,x}=c a^{3-\Delta}f(ax)$ separated from the plane, let $\ell_{a,i}$ be the preceding actual half-space envelope. At natural surface precision

\[
s_a=\alpha c^2a^{2-2\Delta},
\]

the precise sufficient inputs are an $\ell^2$ estimate and a finite-patch tail estimate:

\[
\limsup_{a\downarrow0}
a^{2\Delta-2}\sum_{i\in P}\ell_{a,i}^2<\infty,
\]

\[
\lim_{R\to\infty}\limsup_{a\downarrow0}
\ell_{a,\{|ai|>R\}}^{\mathsf T}
G_P\ell_{a,\{|ai|>R\}}=0.
\]

These imply an error bounded by $C/\alpha$ plus a term tending to zero with $R$. The tail condition matters: control of the complete-plane squared coefficient sum alone does not justify replacing that record by a finite physical patch.

One concrete, stronger hypothesis is a uniform decay bound for the **actual free half-space** covariance,

\[
G_H^{\mathrm f}(x,i+e_1)
\le C(1+|x-(i+e_1)|)^{-q},
\qquad q\ge2,
\]

together with the bulk plane envelope $G_P(i,j)\le C(1+|i-j|)^{-2\Delta}$, where $1/2<\Delta<1$. Source separation and compact support give, uniformly for sufficiently small $a$,

\[
\ell_{a,i}\le C_f a^{q-\Delta}(1+|ai|)^{-q},
\qquad
\sum_i\ell_{a,i}^2\le C_fa^{2q-2\Delta-2}.
\]

Thus the noise part of the natural-strength error is at most $C_f\alpha^{-1}a^{2q-4}$. The sufficient threshold for this numerical majorant is exactly $q\ge2$. This does not make $q\ge2$ necessary for the actual coefficient norm: a loose upper envelope with a smaller exponent can coexist with stronger decay. A bulk covariance envelope with exponent $2\Delta$ does not by itself supply the stronger half-space bound.

For completeness, the discrete tail quadratic form obeys, for $R\ge2$,

\[
\ell_{a,\{|ai|>R\}}^{\mathsf T}
G_P\ell_{a,\{|ai|>R\}}
\le C_fa^{2q-4}R^{4-2q-2\Delta}.
\]

One way to verify uniformity in $a$ is to decompose the physical plane into annuli of radii $2^mR$. On comparable annuli, the discrete row sum of the kernel $(a+|z-z'|)^{-2\Delta}$ is $O((2^mR)^{2-2\Delta})$, since $2\Delta<2$. For separated annuli of radii $r\ll t$, their contribution is bounded by $Cr^{2-q}t^{2-q-2\Delta}$. Summing gives the displayed power; at $q=2$ the inner annulus count contributes only a summable geometric-series factor. The diagonal term is included in the row sum.

At the borderline $q=2$, the resulting finite-patch error is therefore

\[
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})
\le C_f\bigl(\alpha^{-1}+R^{-2\Delta}\bigr).
\]

The stronger range $q>2$ gives an additional vanishing factor $a^{2q-4}$. It is not an innocuous strengthening under a nondegenerate bulk scaling hypothesis: association with no record already gives $\mathbb E M_a^2\le\ell_a^{\mathsf T}G_P\ell_a=O(a^{2q-4})$. For reflected sources this would force their covariance to vanish, contrary to a positive limiting reflected bulk covariance. The compatible borderline sufficient case is therefore $q=2$ when such a positive bulk limit is assumed.

## Limit order

All coordinate and association arguments are finite-box statements. The free half-space envelope bounds finite positive half-box correlations by the usual ferromagnetic domain comparison. The resulting coefficient and tail estimates are therefore uniform in the symmetric outer box.

For each fixed $a,R,\alpha$, pass the finite source and finite record to the prescribed infinite free marginal. Their nonlinear explained variance passes with the finite spin marginal: the source is bounded at fixed $a$, so its squared-loss predictors can be restricted to its bounded range. Reflection and conditional independence identify the finite-box residual as the reflected source covariance minus that explained variance. Those two quantities have well-defined outer-box limits, without choosing a conditional version on arbitrary infinite plane configurations.

Only after this passage take $a\downarrow0$, followed by enlargement of $R$ and increase of $\alpha$. The uniform estimate above permits either order for the last two parameters. It does not reverse a fixed-lattice noiseless limit and the scaling limit. The half-space envelope or the weaker coefficient-and-tail criterion remains an additional substantive hypothesis.

## Calibration

The inherited image inequality has the direction recorded in the canonical note. Conditional covariance on a half-box is bounded above by its zero-field free covariance; the covariance of the conditional means is the reflected full-box correlation. Total covariance consequently gives $G_{\mathrm{full}}(x,y)-G_H^{\mathrm f}(x,y)\le G_{\mathrm{full}}(x,\theta y)$. Domain monotonicity gives the other side. This yields a lower bound on $G_H^{\mathrm f}$ by an image difference, not the upper bound that would prove the missing decay.

The numerical paragraph is clearly separated from the proof. Under boundary conformal scaling, the bulk-to-boundary two-point form in [Zhou–Zou, equation (2)](https://arxiv.org/html/2407.15914v2) scales as $r^{-\Delta-\Delta_1}$ when the bulk depth and total separation are comparable. Thus its exponent conversion is correct. [Hasenbusch's primary abstract](https://arxiv.org/abs/1012.4986) identifies the improved Blume–Capel simulation and gives $y_{h_1}=0.7249(6)$, whose boundary-dimension conversion is $\Delta_1=1.2751(6)$. The conventional bulk value near $0.518$ is supported, for example, by the numerical bootstrap result in [Kos–Poland–Simmons-Duffin–Vichi](https://arxiv.org/abs/1603.04436). Combining these numerical values gives the stated value near $1.793$, below the sufficient threshold. Neither universality transfer nor the boundary scaling hypothesis is promoted to an exact-lattice theorem in the note.

The written reduction passes the mathematical review with the distinction between the sufficient coefficient norm and its pointwise majorant retained. The remaining half-space estimate is a real input, not a consequence of the inequalities proved here.
