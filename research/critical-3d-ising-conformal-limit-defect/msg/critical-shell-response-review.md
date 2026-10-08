# Critical shell response review

Review date: 2026-10-08. This independently checks the complete written theorem in [critical-shell-response.md](critical-shell-response.md), including the explicit infrared-constant convention and the subsequent numerator-gap and capped-staircase additions (8a) and (17a). The reviewed target has SHA-256 386d2e4a31e3b2e8738583205811485c7cf8c005464f1f7254d49b15f16f45a7. The reviewer did not author or edit the target file.

**Verdict: pass.** The positive cavity representation, exact endpoint transport, variance identity, spatial \(CR^4\) bound, fixed-volume passage, and finite curvature examples are valid. For the published capped staircase, inserting its guaranteed logarithmic loss and the \(CR^4\tau_R^2\) allowance makes the explicit certificate (17) eventually zero. A positive critical-endpoint estimate using the exact loss and exact vacuum cost remains open.

## Cavity polynomial

Deleting the finite edge set \(W\) leaves a ferromagnetic reference measure. The expansion of \(H\) in (4) is multiaffine before the common substitution \(t_e\mapsto zt_e\). Every subset coefficient is nonnegative by GKS I, \(H(0)=1\), and its degree after substitution is at most \(m=|W|\).

The clock edge identity in the manuscript has the correct factors \(1,2zt_e,z^2t_e^2\). The numerator's factor two agrees with the established identity \(-U_4=2\langle f_{\boldsymbol x}\rangle^{\rm clk}\). Every coefficient in (5) is a nonnegative linear combination of expectations of cosine characters in the positive deleted-edge clock law. Products of cosine characters close under that positive linear combination, including repeated charges. The four nonnegative source weights only form another positive sum; their four coordinates remain independent.

The deleted clock measure consists of two independent deleted Ising measures. After removing the common edge \(\cosh^2\) factors, its partition ratio is exactly \(H(z)^2\). Thus (3) has the stated denominator, and \(P\) has nonnegative coefficients and degree at most \(2m\). The assumption \(Q(J)>0\) implies \(P(1)>0\); coefficient positivity then implies \(P(z)>0\) for every \(z>0\), justifying all later logarithms.

## Endpoint transport

The two laws in (6) are normalized coefficient laws with the stated finite supports. In particular, \(X\) is the size of a subset sampled with the positive weights in (4). Its construction does not condition on spin energies, which would not give positive Bernoulli parameters in general.

The tangent parameter satisfies

\[
\left.\frac{dJ_e(e^{-\tau})}{d\tau}\right|_{\tau=0}
=-\frac{t_e}{1-t_e^2}=-a_e.
\]

Consequently \(\delta_W=\mathbb EY-2\mathbb EX=\sum_ea_e\partial_{J_e}\log Q\), with the sign in (7). Fourth-deficit monotonicity gives \(\delta_W\ge0\).

Jensen gives \(-\log\mathbb E e^{-\tau Y}\le\tau\mathbb EY\). Writing the denominator transform as \(\log\mathbb E e^{-\tau X}=-\tau\mathbb EX+\mathcal B_W(\tau)\) yields

\[
L(\tau)\le\tau\delta_W+2\mathcal B_W(\tau).
\]

This proves (8), including its factor two and positive part. Differentiating the finite transforms gives \((\log Q_u)''=\operatorname{Var}(Y_u)-2\operatorname{Var}(X_u)\). The centered vacuum transform and its first derivative vanish at zero, so integrating its second derivative gives exactly (9).

The added centered numerator transform satisfies \(\mathcal B_P(\tau)=\log\mathbb E e^{-\tau Y}+\tau\mathbb EY\ge0\). Substituting the two centered transforms into the exact ratio gives \(L(\tau)=\tau\delta_W+2\mathcal B_W(\tau)-\mathcal B_P(\tau)\), with precisely the sign in (8a). For either coefficient law \(\pi_0\), its cooled law is \(\pi_\tau(k)=\pi_0(k)e^{-\tau k}/\mathbb E e^{-\tau k}\). Their supports agree for finite \(\tau\), and direct substitution gives \(D(\pi_0\Vert\pi_\tau)=\tau\mathbb E_{\pi_0}k+\log\mathbb E_{\pi_0}e^{-\tau k}\). This verifies both relative-entropy interpretations and the orientation of the arguments. The estimate (8) discards exactly the nonnegative numerator gap.

## Variance

For the multivariate coefficient law, \(t_e\partial_{t_e}\log H=\mathbb E I_e\). Differentiating the normalized spin partition formula removes the individual \(\cosh J_e\) term and gives

\[
p_e=a_e(G_e-t_e).
\]

The assertion \(p_e\in[0,1]\) follows from its subset-indicator interpretation, not from a new spin inequality. For distinct edges, a second logarithmic tangent derivative differentiates only the physical correlation, giving \(a_ea_f\operatorname{Cov}(E_e,E_f)\). The diagonal contribution is exactly \(p_e(1-p_e)\). This proves (11), with the off-diagonal sum correctly taken over ordered pairs.

The final target explicitly chooses \(K_{\rm IR}\ge1\) with \(G_c(x,y)\le K_{\rm IR}/(1+\|x-y\|_\infty)\), including coincident endpoints. Both crossing products in the energy covariance bound are therefore at most \(K_{\rm IR}^2/(1+d(e,f))^2\). Also \(a_e(u)\le a_c\) throughout cooling, and every diagonal indicator variance is at most \(1/4\). These facts give (12) with its displayed coefficient \(2a_c^2K_{\rm IR}^2\).

For the shell, at most \(O((1+r)^2)\) cubic edges lie at distance \(r\) from a fixed edge. All shell edges are within distance \(O(R)\) of one another. The inner sum of \((1+d)^{-2}\) is consequently \(O(R)\), and multiplication by \(|W_R|=O(R^3)\) gives \(O(R^4)\). This count is uniform in outer volume and in \(u\ge0\).

Integrating a constant variance envelope gives \(\mathcal B_W(\tau)\le\tau^2\mathcal V_W/2\). The two in (8) cancels this one-half, giving exactly the cost \(\tau^2\mathcal V_W\) in (13) and \(CR^4\tau^2\) in (16). There is no missing factor from the ordered edge sum.

## Critical passage

At a homogeneous critical endpoint, cooling to \(\beta_c-s\) requires

\[
\tau(s)=\log\frac{\tanh\beta_c}{\tanh(\beta_c-s)}
=\frac{s}{a_c}+O(s^2).
\]

The current-multiplicity parameter \(\log[\beta_c/(\beta_c-s)]\) is different and is correctly kept separate. Since all endpoint coefficients \(a_e\) equal \(a_c\), dividing (8) by \(a_c\) gives the first inequality of (16); the variance estimate gives the second.

The shell theorem supplies \(L(\tau_R)\ge4\log R-\log C\). Substitution gives (17). The added statement (17a) correctly proves that this particular certificate is eventually zero: the exact published cap \(n_R\le\lfloor R\rfloor\le R\) implies \(s_R=\beta_c/(2n_R)\ge\beta_c/(2R)\). Since \(a(\beta)=\sinh\beta\cosh\beta\) increases for positive \(\beta\),

\[
\tau(s)=\int_0^s\frac{du}{a(\beta_c-u)}
\ge\frac{s}{a_c},
\qquad
CR^4\tau_R^2\ge\frac{C\beta_c^2}{4a_c^2}R^2.
\]

For any fixed positive envelope constant \(C\), this allowance exceeds \(4\log R-\log C\) for all sufficiently large \(R\). Thus the positive part displayed in (17), rather than merely an available proof of its positivity, is zero eventually.

This deduction only concerns the specified insertion of a guaranteed loss and a chosen variance allowance into that capped staircase. It gives no upper bound on the actual response or actual logarithmic loss, and it does not show that the exact vacuum cost is large: the variance allowance may be loose. It also does not exclude another vanishing weakening scale or a positive estimate from the exact-cost inequality in (16). These qualifications in the revised target are necessary and correct.

At each fixed \(R\), there are finitely many changed edges, finitely many source sites, and finitely many coefficients in the two cavity polynomials. Deleted and softened models are finite local perturbations of the unique critical state. Their local spin and two-replica expectations converge through free boxes. Coefficient positivity survives this passage, \(H(1)>0\), and \(P(1)=Q_R(0)H(1)^2>0\).

The limiting polynomial formulas therefore retain their normalized coefficient laws and derivatives. Equivalently, the same derivatives follow from bounded normalized local Gibbs tilts. No growing-window derivative or infinite partition function is differentiated. The volume-uniform variance envelope passes before the large-\(R\) limit, as stated.

## Curvature

For the two-hub tree, conditioning on the hubs reduces each source moment to its hub moment times the fixed tangents of the leaves present. The common factor in the fourth cumulant is \(c\), giving \(Q(J)=2c\tanh^2J\). Both derivatives in (18) are correct. A subdivided one-versus-three source leg instead gives \(Q(J)=2c\tanh J\), whose second derivative is strictly negative. The varied inner edge is disjoint from the source sites. Thus \(Q''\) has both signs even at common small positive couplings in finite cubic trees.

For the square with two source leaves at each of \(A,B\), series and parallel reduction give \(r=(a+t^3)/(1+at^3)\) and \(Q=2cr^2\). The direct-edge tangent \(a\) must remain fixed during differentiation. In particular,

\[
\frac{d}{dJ}\log Q
=\frac{6(1-a^2)t^2(1-t^2)}
{(a+t^3)(1+at^3)}.
\]

Differentiating this expression first and only then setting \(a=t\) yields exactly (19), including its prefactor. The resulting polynomial \(2-5v-2v^2-5v^3+2v^4\) decreases on \([0,1/4]\) and has value \(71/128\) at the upper endpoint. The sign and the cited square-lattice comparison consequently hold without numerical sampling. This example and the tree give opposite signs of physical-coupling logarithmic curvature.

For the final four-cycle, attaching one fixed source leaf at each cycle vertex multiplies the four-point cumulant by the product \(c\) of leaf tangents. The changed cycle edges therefore miss all four source vertices while preserving the claimed formula

\[
Q(t)=\frac{8ct^4}{(1+t^4)^2}.
\]

Deleting the cycle edges leaves independent hub spins, so \(H(z)=1+t_0^4z^4\) and \(P(z)=8ct_0^4z^4\). Thus \(Y\equiv4\), while \(X\) is zero or four. Equation (20) follows either by direct differentiation or from \(-2\operatorname{Var}(X_\tau)=-32p_\tau(1-p_\tau)\). This strictly negative logarithmic curvature excludes complete monotonicity of that tangent-cooling curve.

The deterministic numerator count makes Jensen an equality for every \(\tau\), proving (21). The vacuum law is nondegenerate, so \(\mathcal B_W(\tau)>0\) for \(\tau>0\). Replacing its coefficient two by any smaller universal coefficient would contradict this equality. This is an exact obstruction to removing or uniformly reducing the displayed correction, not an asymptotic claim about the infinite critical shell.

## Scope

The note proves an endpoint transport formula whose entire correction is source-free and exactly defined, together with a spatial variance bound for that correction. The explicit certificate (17) is eventually zero for the published capped staircase, with the restricted meaning just verified. The exact-cost endpoint estimate remains available, and its positivity at that scale is unresolved. The finite curvature examples supply no missing critical exponent, response asymptotic, or continuum fourth amplitude. These limits of the result are stated accurately.

The review used the written formulas and exact finite calculations. No numerical scan, new external research, repository navigation change, or commit was performed.
