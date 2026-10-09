# An actual variance payment for the equal-source interacting pair

2026-10-09 UTC. Ising 3.3.5. Development 39 author manuscript; adoption pending a new complete nonauthor review. Authors: root and complex_strip_author. Root proposed the fully observed interacting pair with its equal source, prescribed rates and original variance, required the explicit degeneracy and actual-law checks, and supplied the balanced conditional-source corollary with arbitrary hidden interactions. Complex_strip_author derived the fieldwise variance-weighted tensor estimate and its actual conditional-variance payment, and checked and wrote the corollary. Two_spin_variance_check39 provided an author-side partial handcheck, not an independent review vote.

The original three-dimensional non-Gaussian conformal scaling-limit problem remains OPEN. This manuscript proves a decaying actual relative budget for the specified interacting two-spin model and for a balanced two-observation marginal of a full spin-flip-invariant model. It does not assert complete monotonicity of the actual ratios.

## 1. The original interacting experiment and its normalization

Let \(0<\theta<1\), \(J=\operatorname{arctanh}\theta\), and
\[
 \mu_0(\sigma_1,\sigma_2)=\frac{1+\theta\sigma_1\sigma_2}{4},\qquad
 X=\sigma_1+\sigma_2,\qquad
 \lambda=1+\theta,\qquad q_1=q_2=q=\lambda^{-1}.
 \tag{EQ1}
\]
Both physical spins are observed through their actual Gaussian channels
\[
 Y_i(t)=\sqrt{tq}\,\sigma_i+Z_i,\qquad
 h_i(t)=\sqrt{tq}\,Y_i(t),\qquad i=1,2,
 \tag{EQ2}
\]
with independent standard Gaussian noises independent of the original coupled spins. Bayes' rule gives the same two-spin coupling with the fields \(h(t)\); its likelihood factor \(\exp(-tq)\) is spin independent. No independent spin law is substituted.

Here \(F_1=F_2=\lambda\), \(V=E_0X^2=2\lambda\), and \(q_iF_i=1=w_i\). The covariance matrix of \(s_i=\sqrt q\,\sigma_i\) has eigenvalues \(1\) and \((1-\theta)/(1+\theta)\), so \(\rho=1\). Indeed the orthonormal plus/minus coordinates are a mixture of two Rademacher axes, with original probabilities \((1+\theta)/2\) and \((1-\theta)/2\). This observation is only a normalization check; the proof does not replace the actual two-dimensional output by one of its axes.

Write \(K_{ijk}(h)=\kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)\), and keep every ordered triple:
\[
 \mathcal T(h)=q^3\{K_{111}^2+3K_{112}^2+3K_{122}^2+K_{222}^2\},
 \quad
 J_3=\frac{\mathcal T(0)}{6V},\quad
 \mathcal Q_4(t)=\frac{E\mathcal T(h(t))}{6V}.
 \tag{EQ3}
\]
At zero field, the spin quartet identities are
\[
 \kappa_4(\sigma_1,\sigma_1,\sigma_1,\sigma_1)=-2,\quad
 \kappa_4(\sigma_1,\sigma_1,\sigma_1,\sigma_2)=-2\theta,\quad
 \kappa_4(\sigma_1,\sigma_1,\sigma_2,\sigma_2)=-2\theta^2.
\]
They follow directly from the fourth moment minus its three pairings, with repeated physical occurrences retained. Therefore
\[
 K_{111}(0)=K_{222}(0)=-2\lambda,\qquad
 K_{112}(0)=K_{122}(0)=-2\theta\lambda,
\]
\[
 \mathcal T(0)=8q^3\lambda^2(1+3\theta^2)
              =\frac{8(1+3\theta^2)}{\lambda},\qquad
 J_3=\frac{2(1+3\theta^2)}{3\lambda^2}>0.
 \tag{EQ4}
\]
These agree with the original full \(X,V,q\), without a reduced-source variance.

## 2. A fieldwise estimate retaining the posterior variance

Fix arbitrary finite real fields \(h_1,h_2\). Set \(y=\tanh h_2\). Conditioning the second physical spin on the first gives
\[
 E_h[\sigma_2\mid\sigma_1]=\alpha+\beta\sigma_1,\quad
 \alpha=\frac{(1-\theta^2)y}{1-\theta^2y^2},\quad
 \beta=\frac{\theta(1-y^2)}{1-\theta^2y^2}.
 \tag{EQ5}
\]
In particular \(0\le\beta\le\theta\), and direct algebra gives
\[
 \partial_{h_2}\beta=-2\alpha\beta,\qquad
 \alpha^2=(1-\beta/\theta)(1-\theta\beta)
          \le1-\beta/\theta .
 \tag{EQ6}
\]
The coefficient \(\alpha\) may have either sign; no restriction on the signs of the two fields is imposed. The derivative identity also follows by differentiating
\(\beta=[\tanh(h_2+J)-\tanh(h_2-J)]/2\).
There is no division by a posterior covariance.

Let \(m=E_h\sigma_1\), \(v_1=1-m^2\), and \(c=1+\beta\). Summing the conditional mean in EQ5 gives
\[
 E_hX=\alpha+cm,\qquad
 m=\tanh\{h_1+\operatorname{arctanh}(\theta y)\},\qquad
 \partial_{h_1}m=v_1,\quad\partial_{h_2}m=\beta v_1.
\]
Three field derivatives, including the derivative of \(c\), therefore give
\[
 K_{111}=2cv_1(3m^2-1),\qquad
 K_{112}=2\beta v_1\{c(3m^2-1)+2\alpha m\}.
 \tag{EQ7}
\]
For example \(K_{112}=\partial_{h_2}[c(-2mv_1)]\); EQ6 supplies its \(4\alpha\beta mv_1\) term. The mixed-direction term has not been dropped.

The following elementary inequality retains a square root of the variance:
\[
 \sqrt{1-x}\,(|3x-1|+x)\le1,\qquad 0\le x\le1.
 \tag{EQ8}
\]
For \(x\le1/3\), the left side is \(\sqrt{1-x}(1-2x)\le1\). For \(x\ge1/3\), its squared complement is exactly
\(1-(1-x)(4x-1)^2=x(4x-3)^2\ge0\).
Young's inequality \(2|\alpha m|\le cm^2+\alpha^2/c\), followed by EQ8, yields
\[
 \sqrt{v_1}\,
 |c(3m^2-1)+2\alpha m|
 \le c+\alpha^2/c.
\]
The remaining coefficient is paid by the same conditional-spin relation:
\[
 \frac{\beta\alpha^2}{c}
 \le\frac{\beta(\theta-\beta)}{\theta(1+\beta)}
 \le\theta-\beta,\qquad
 \beta(c+\alpha^2/c)\le\theta+\beta^2\le\theta\lambda.
 \tag{EQ9}
\]
For the fixed \(0<\theta<1\) and finite \(h_2\), one in fact has \(\beta>0\). The algebraic bounds are continuous on \(0\le\beta\le\theta\): at the limiting value \(\beta=0\), \(c=1\), \(\alpha^2=1\), and EQ7 gives \(K_{112}=0\) directly. EQ9 divides only by the fixed positive \(\theta\) and by \(c\), so it has no singularity at \(\beta=0\). This is a boundary check on the fieldwise estimate, not the addition of either coupling endpoint \(\theta=0\) or \(\theta=1\) to the theorem.

Since \(c\le\lambda\), EQ7–9 and coordinate exchange prove
\[
 |K_{111}|\le2\lambda\sqrt{v_1},\quad
 |K_{112}|\le2\theta\lambda\sqrt{v_1},\quad
 |K_{122}|\le2\theta\lambda\sqrt{v_2},\quad
 |K_{222}|\le2\lambda\sqrt{v_2},
 \qquad v_i=\operatorname{Var}_h(\sigma_i).
\]
Thus the complete fieldwise tensor satisfies the sharper bound
\[
 \boxed{\qquad
 \mathcal T(h)\le\frac{\mathcal T(0)}2(v_1+v_2)
                 \le\mathcal T(0)
 \qquad(h\in\mathbb R^2).
 \qquad}
 \tag{EQ10}
\]
The factor \(1/2\) follows from the full \(1,3,3,1\) occurrence multiplicities in EQ3. The equal source in EQ1 is essential to this proof.

## 3. Paying the variance under the actual double observation

All the following expectations use the original joint law of \((\sigma_1,\sigma_2,Y_1,Y_2)\). Conditional variance gives, for each \(i\),
\[
 E\operatorname{Var}(\sigma_i\mid Y_i)
 =
 E\operatorname{Var}(\sigma_i\mid Y_1,Y_2)
 +E\{E[\sigma_i\mid Y_1,Y_2]-E[\sigma_i\mid Y_i]\}^2.
 \tag{EQ11}
\]
The first posterior variance on the right is precisely \(E v_i(h(t))\). Hence it is bounded by the actual one-coordinate prediction error. Using fewer observations only supplies an upper bound in EQ11; it does not change the target double-observation experiment.

The marginal \(\sigma_i\) is fair. Put \(u=tq=t/\lambda\), and define its single-channel error
\[
 b(u)=E\operatorname{sech}^2(uS+\sqrt u Z)
     =e^{-u/2}E\operatorname{sech}(\sqrt u Z)
     \le e^{-u/2},\qquad b(0)=1.
 \tag{EQ12}
\]
Here \(S\) is a fair spin independent of \(Z\). The equality retains the exact actual field density
\(e^{-u/2}\cosh h\,\varphi_u(h)\), so one factor of \(\operatorname{sech}h\) remains after integration. At \(u=0\) use the direct value, not a variance-zero density.

Averaging EQ10, applying EQ11–12, and dividing by the unchanged \(6V\), proves the all-strength actual budget
\[
 \boxed{\qquad
 \frac{\mathcal Q_4(t)}{J_3}
 \le b(t/\lambda)
 \le \exp\{-t/(2\lambda)\}
 \le e^{-t/4},
 \qquad t\ge0,\quad0<\theta<1.
 \qquad}
 \tag{EQ13}
\]
The constants are uniform in the coupling parameter. The ratio equals one at zero, is strictly below one for every positive strength, and tends to zero as \(t\to\infty\). No derivative of this ratio is assigned a sign.

## 4. A balanced observed pair with the full original source and hidden interactions

Let the entire original spin law be invariant under global spin flip and let \(X\) be its bounded odd full observable. There may be arbitrary hidden interactions and unobserved source contributions. Suppose the whole observation set is \(I=\{a,b\}\), with distinct physical spins, and
\[
 \theta=E_0[\sigma_a\sigma_b]\in(0,1),\qquad
 F_a=E_0[X\sigma_a]=F_b=E_0[X\sigma_b]=F>0,\qquad
 q_a=q_b=r>0,\qquad V=E_0X^2.
 \tag{EQ14}
\]
The original common rate \(r\) is fixed as given, with no spectral or adaptation requirement. \(F>0\) implies \(V>0\).

Spin flip gives the exact pair marginal
\[
 P_0(\sigma_a=\varepsilon_a,\sigma_b=\varepsilon_b)
 =\frac{1+\theta\varepsilon_a\varepsilon_b}{4}.
\]
All four probabilities are positive. The conditional mean of \(X\) on these two bits is an odd function, so it has the form \(A\sigma_a+B\sigma_b\). Pairing with each bit gives
\(F_a=A+\theta B\) and \(F_b=\theta A+B\).
Their equality and \(1-\theta>0\) give
\[
 \boxed{\qquad
 E_0[X\mid\sigma_a,\sigma_b]
 =c(\sigma_a+\sigma_b),\qquad c=\frac{F}{1+\theta}>0.
 \qquad}
 \tag{EQ15}
\]
Tilting by fields supported on \(I\) preserves this conditional mean. Consequently every joint moment containing one occurrence of \(X\) and any product of observed spins agrees with its effective pair version. The cumulant polynomial is linear in that one source occurrence. For every ordered \(i,j,k\in I\), including repeated labels,
\[
 \kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)
 =c\,\kappa_{4,h}^{\rm pair}
            (\sigma_a+\sigma_b,\sigma_i,\sigma_j,\sigma_k).
\]
Moreover the actual two-output law is exactly that of the displayed pair marginal at the unchanged rate \(r\), because its likelihood depends only on these two physical spins.

Define
\(\mathcal T_I(h)=r^3\sum_{i,j,k\in I}
 \kappa_{4,h}(X,\sigma_i,\sigma_j,\sigma_k)^2\),
where the sum is over ordered triples and all fields outside \(I\) are zero.
The fieldwise algebra EQ5–10 did not use the special rate calibration in EQ1. Applying its equal-rate tensor sum with the source factor \(c\) therefore gives
\[
 \mathcal T_I(0)=8c^2r^3(1+\theta)^2(1+3\theta^2)
                =8F^2r^3(1+3\theta^2),\qquad
 \mathcal T_I(h)\le
 \frac{\mathcal T_I(0)}2
       \{\operatorname{Var}_h\sigma_a+\operatorname{Var}_h\sigma_b\}.
 \tag{EQ16}
\]
Define the two original budgets using the full \(V\):
\[
 J_{3,I}=\frac{\mathcal T_I(0)}{6V}
        =\frac{4F^2r^3(1+3\theta^2)}{3V},\qquad
 \mathcal Q_4(t;I)=\frac{E\mathcal T_I(h(t))}{6V}.
\]
EQ11–12 on this actual probability space now prove
\[
 \boxed{\qquad
 \frac{\mathcal Q_4(t;I)}{J_{3,I}}
 \le b(tr)\le e^{-tr/2},\qquad t\ge0.
 \qquad}
 \tag{EQ17}
\]
The variance decomposition is
\(V=2c^2(1+\theta)+E\operatorname{Var}(X\mid\sigma_a,\sigma_b)\).
The full source variance therefore can differ from the effective pair value; it remains \(V\) throughout. The effective pair quantity \(1+\theta\) does not recalibrate the original common rate \(r\).

Here is the precise conditional original-Gaussian application. Keep the original summable source
\(X_R=\sum_z w_R(z)\sigma_z\), its full \(V_R=E_0X_R^2\), and the original prescription \(q_R=w_R/\lambda_R\).
For the even Gaussian weights \(w_R(x)=w_R(-x)\), suppose the designated zero-field state \(\mu_{\beta_c}^{f}\) is invariant under global spin flip and under \(x\mapsto-x\). Then \(F_R(x)=F_R(-x)\), and the unchanged prescription gives
\(q_R(x)=q_R(-x)=w_R(x)/\lambda_R\).
For \(x\ne0\) satisfying \(F_R(x)>0\) and \(0<G(x,-x)<1\), EQ17 yields
\[
 \frac{\mathcal Q_{4,R}(t;\{x,-x\})}{J_{3,R,\{x,-x\}}}
 \le b(tq_R(x))\le e^{-tq_R(x)/2}.
\]
These symmetry and nondegeneracy facts are explicit hypotheses of this application, not newly imported critical-lattice facts. The source and \(V_R\) are complete original quantities, but the entire observed set here is exactly this pair. It is not a statement about a pair of entries under an observation record containing more sites.

## 5. The precise limitation of the direct two-dimensional Fourier attempt

For the standalone pair in EQ1 with the same fixed \(0<\theta<1\), the normalized zero-field moment generating function is
\[
 z_\theta(h_1,h_2)
 =\cosh h_1\cosh h_2+\theta\sinh h_1\sinh h_2.
\]
The actual field density gives
\[
 E\mathcal T(h(t))
 =e^{-tq}E\{g_\theta(\sqrt{tq}\,Z_1,\sqrt{tq}\,Z_2)\},
 \qquad
 g_\theta(h)=z_\theta(h)\mathcal T(h).
 \tag{EQ18}
\]
Although this Gaussian integral is finite, the nonnegative function \(g_\theta\) is not integrable against two-dimensional Lebesgue measure. Here is a direct obstruction to using this particular function in the singleton \(L^1\) Fourier calculation.

As \(h_1\to+\infty\), uniformly for \(h_2\) in a fixed compact interval, \(\sigma_1\) becomes pinned at \(+1\), while \(\sigma_2\) has the one-spin field \(h_2+J\). The uniformity follows directly from the ratio of the two \(\sigma_1\) conditional partition sums, which is \(e^{-2h_1}\cosh(h_2-J)/\cosh(h_2+J)\). Thus
\[
 K_{222}(h_1,h_2)\longrightarrow
 k_4(h_2+J),\qquad
 k_4(z)=-2(1-\tanh^2z)(1-3\tanh^2z).
\]
On a sufficiently small fixed interval about \(h_2=-J\), the absolute value of the limit is at least \(3/2\). For all sufficiently large \(h_1\), uniform convergence then gives \(\mathcal T(h)\ge q^3\) on that strip. Meanwhile
\[
 z_\theta(h)\ge
 \tfrac12e^{h_1}(\cosh h_2+\theta\sinh h_2)
 \ge c_\theta e^{h_1}
\]
on the same compact interval, for a positive \(c_\theta\). Consequently its strip integral diverges. This proves only the \(L^1\) obstruction for the displayed raw heat integrand. It does not exclude a different positive spectral representation or disprove complete monotonicity of the actual averaged ratio. The proof of EQ13 uses the variance payment instead.

## 6. Comparison and precise remaining scope

The old [SW4–6](posterior-weighted-star-budget.md) already give a nonsharp all-field star budget that includes a two-vertex star with both spins observed. The old [TP5](tree-path-source-payment.md) gives a nonsharp actual budget on arbitrary adapted trees. [PM25–30](posterior-martingale-budget.md) already contain the initial dissipative slope, and PM31–34 obstruct a universal same-entry bound for a different, unequal two-spin source. None of those statements is counted anew here. EQ10–13 supply the stronger variance-weighted field estimate and its decaying actual payment for the specified equal source; they do not contradict the unequal-source example.

The positive spectral formula of frozen development 37 concerned a singleton observation set. Its SB3–4 already used the preservation of the full one-source conditional mean under an observed-coordinate tilt; that mechanism is not counted anew in EQ15. EQ13 and EQ17 are upper bounds; they do not prove a positive Laplace representation or complete monotonicity of the actual interacting two-coordinate ratios. EQ14–17 allow an arbitrary full odd source only under the displayed balance and equal-rate hypotheses, with exactly two observed physical spins. They do not pay an unbalanced source, a larger observed tensor, a growing observation set, the original complete-observation critical-lattice relative budget or a positive scaling-limit amplitude. In the standalone equal-pair model of EQ1, \(J_3-\tfrac12=(3\theta-1)^2/[6(1+\theta)^2]\ge0\), so that specific denominator stays uniformly positive. In the full-source corollary the original denominator and normalization are retained without any such lower bound, but the observation set remains a pair.

The correlation endpoints \(\theta=0,1\) are outside EQ1–18. The corollary's effective source is equal precisely because of EQ14–15; no equal-source replacement is assumed for a general observed pair.

All displayed results are analytic calculations with the original prior and posterior; the standalone model has two spins, and the corollary has two observed spins in an otherwise arbitrary original model. No mathematical programs, enumeration, simulation, symbolic/numerical checks, or old checker replays have been run. The root AGENTS.md has been read; AGENTS2.md has not. A first attempted followup to the old single_site_spectral_check37 thread was rejected with “agent thread limit reached” and produced no check. A later new agent, two_spin_variance_check39, read only AGENTS.md and handchecked the candidate normalization, conditional regression, scalar inequality, complete tensor count and actual variance payment. In a further successful followup it handchecked the balanced full-source corollary, its unchanged general rate and full variance, and the precise two-observation scope of the conditional Gaussian application. It wrote no file and did not review the final EQ18 section or the final manuscript/source pair. These actual and rejected checks are retained separately in the source record. No author-side check supplies a complete independent review vote.

Only new batch39 author artifacts are written; no repository, remote, other-unit or previous frozen-file write is part of this task. This exact main body and its source record require a new complete nonauthor review before adoption. The original problem remains OPEN.
