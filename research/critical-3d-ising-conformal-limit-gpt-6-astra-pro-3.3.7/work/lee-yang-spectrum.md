# A sharp fourth-deficit floor created by critical quadratic tilting

**Unit:** Ising 3.3.7. **Batch:** 009. **Author:** lee_yang009.  
**Date:** 2026-10-09 UTC. **Status:** author proof; independent review pending at author freeze.

The complete repository AGENTS.md and this unit's ENTRY.md, input/problem.md and input/README.md were read. The fixed problem is the original critical, free, zero-field, unit nearest-neighbor Ising model on \(\mathbb Z^3\), with one fixed pure-power field normalization, all real meshes, all real Schwartz mixed moments, a non-Gaussian limit, the full OS package and full Möbius covariance. That problem remains **OPEN**.

## 1. Result and its direction

Let \(X\) be a nonconstant positive-source magnetization in a finite zero-field ferromagnetic Ising system, standardized **in the original law** so that \(EX=0\), \(EX^2=1\). For \(s\geq0\), define a new law and its actual variance and fourth deficit by
\[
\frac{dP_s}{dP_0}=\frac{e^{sX^2/2}}{H_s},
\qquad H_s=E_0e^{sX^2/2},
\qquad V_s=E_sX^2,
\qquad D_s=3-\frac{E_sX^4}{V_s^2}.
\tag{LYS1}
\]
The same definitions and results hold for a fixed nonzero nonnegative absolutely summable source in the specified infinite critical free state; Section 7 proves the passage.

Write
\[
r_0=\sqrt{D_0/3},\qquad b(r)=(1-r)(1-3r/2).
\tag{LYS2}
\]
The main estimate is
\[
\boxed{\quad
0<D_0\leq\frac43
\quad\Longrightarrow\quad
D_s\geq\frac{D_0}{[1-sb(r_0)]^2},
\qquad 0\leq s\leq1 .
\quad}
\tag{LYS3}
\]
If \(D_0\geq4/3\), then \(D_s\geq4/3\) for every \(s\geq0\). For all original deficits and \(0\leq s<1\),
\[
D_s\leq \frac{D_0}{(1-s)^2}.
\tag{LYS4}
\]
Consequently the critical value \(s=1\) has the dimension-independent floor
\[
\boxed{\quad
D_1\geq
\min\left\{\frac43,\frac{12}{(5-\sqrt{3D_0})^2}\right\}
\geq\frac{12}{25}.
\quad}
\tag{LYS5}
\]
The final constant \(12/25\), and the complete lower bound LYS3, are sharp in the actual Lee–Yang probability class with a Lee–Yang quadratic-tilt path described in Section 5. Sharpness is **not** asserted within finite Ising graphs, or within the original critical cubic model. The extremizing family is the Gaussian-polynomial probability law already constructed in the unit's earlier zero-spectrum note.

In field-theory terms, a critical separable ferromagnetic interaction necessarily creates an order-one standardized connected four-point amplitude for its own collective coordinate. This theorem concerns the **changed** law \(P_1\). It supplies no lower bound on \(D_0\) in the original three-dimensional critical model. Section 6 gives a direct finite-Ising obstruction to that inference.

At every fixed \(s<1\), small original deficits instead remain small and have the asymptotic amplification
\[
D_s\sim \frac{D_0}{(1-s)^2}\qquad(D_0\downarrow0).
\tag{LYS6}
\]
The same asymptotic holds for varying \(s<1\) whenever \((1-s)/\sqrt{D_0}\to\infty\). At \(1-s\) of order \(\sqrt{D_0}\), the lower bound becomes order one. No unique crossover function is asserted.

## 2. Exact Ising deformation and the classical input

Start on a finite vertex set with pair interactions \(J_{xy}\geq0\), counted once for \(x<y\), and a source \(w_x\geq0\), not identically zero. Set
\[
S=\sum_xw_x\sigma_x,\qquad v=E_0S^2,\qquad X=S/\sqrt v.
\]
The quadratic factor in LYS1 changes the pair interactions to
\[
J_{xy}(s)=J_{xy}+\frac{s w_xw_y}{v}\qquad(x<y).
\tag{LYS7}
\]
The diagonal contribution is constant because \(\sigma_x^2=1\). Thus every \(s\geq0\) is still an actual zero-field ferromagnetic Ising law, usually with added long-range interactions. The \(v\) in LYS7 is the **original** variance; it is not replaced by the moving variance \(vV_s\).

The weighted Lee–Yang theorem and paired canonical product give, at each \(s\),
\[
E_s\exp\left(z\frac{X}{\sqrt{V_s}}\right)
=e^{g_sz^2/2}\prod_j\left(1+\frac{p_{j,s}z^2}{2}\right),
\quad
g_s\geq0,\quad p_{j,s}>0,\quad
g_s+\sum_jp_{j,s}=1.
\tag{LYS8}
\]
Multiplicity is included in the list. For a bounded source the Gaussian factor is actually zero, but this is not needed. Allowing \(g_s>0\) is essential for the sharpness family and weak limits.

For the sharpness statement, the **abstract comparison class** consists of actual symmetric variance-one laws such that \(H_{1+\epsilon}<\infty\) for some \(\epsilon>0\), and such that every tilted moment generating function for \(s\in[0,1]\) has only imaginary zeros. The extra square-exponential moment gives all differentiated moments and an entire moment generating function of order at most two at each such \(s\), so Newman's product applies. The proof below uses only these facts; hence LYS3–LYS5 also hold throughout this class. The bounded Ising sources belong to it. The family in Section 5 is verified directly to belong to it. Statements for all \(s\geq0\) concern the bounded Ising paths; an abstract path is only asserted on its stated domain.

The classical input is already adopted and reviewed in [zero-spectrum.md](zero-spectrum.md), equations (2)–(4), with its fixed-source infinite-volume passage. In this batch the author also read Newman's 1975 paper, Section 1 and Section 2 through Theorem 7 and their displayed proofs. The weighted statement is Theorem 1, the product is Proposition 2, and the cumulant formulas follow in Theorem 3. The original general Lee–Yang theorem is cited by Newman; this note does not claim a new proof of that theorem. Precise primary-source and overlap scopes are in Section 9.

There is no differentiation of a labeled zero or an infinite zero trajectory. Only the moment functions, analytic in \(s\) for bounded \(X\), are differentiated. At each \(s\), expand LYS8 near \(z=0\):
\[
D_s=3P_{2,s},\qquad
\frac{\kappa_{6,s}(X)}{V_s^3}=30P_{3,s},
\qquad P_{k,s}=\sum_jp_{j,s}^k.
\tag{LYS9}
\]
Elementary inequalities give
\[
P_{2,s}^2\leq P_{3,s}\leq P_{2,s}^{3/2}.
\tag{LYS10}
\]
For the first, Cauchy–Schwarz gives
\((\sum p_j^2)^2\leq(\sum p_j^3)(\sum p_j)\leq\sum p_j^3\).
For the second, every \(p_j\leq\sqrt{\sum p_i^2}\); multiply by \(p_j^2\) and sum. Finite partial sums followed by monotone convergence justify both arguments for infinite lists.

For an actual probability law,
\[
0\leq D_s\leq2.
\tag{LYS11}
\]
The upper bound is \(E_sX^4\geq V_s^2\). The lower follows from LYS9. If \(D_s=0\), LYS8 has no positive zero mass and the standardized variable is Gaussian. A bounded nonconstant variable cannot have that law. The tilted finite or absolutely summable Ising source remains bounded and nonconstant, so \(D_s>0\) throughout. This avoids division by zero in the logarithms below.

The abstract class also has \(D_s>0\): if a tilted law were Gaussian, multiplication by \(e^{-sX^2/2}\) would make the original law Gaussian as well. Its original variance is one, contradicting \(H_{1+\epsilon}<\infty\). All moment differentiations below are therefore valid in that class too.

## 3. Cumulant flow and a comparison quantity

Let \(L_s(z)=\log E_se^{zX}\) near zero. Direct differentiation of LYS1 gives
\[
\partial_sL_s(z)
=\frac12\{L_s''(z)+(L_s'(z))^2-V_s\}.
\tag{LYS12}
\]
This same identity was recorded in the earlier zero-spectrum note. Differentiating twice and four times in \(z\) now yields
\[
V_s'=V_s^2+\frac12\kappa_{4,s}(X)
=V_s^2(1-D_s/2),
\qquad
\kappa_{4,s}'=\frac12\kappa_{6,s}+4V_s\kappa_{4,s}.
\tag{LYS13}
\]
The factor \(4\) in the second equation comes from the \(z^4\) coefficient of \((L_s')^2\), namely \(V_s\kappa_{4,s}/3\), before multiplication by \(4!/2\).

Differentiate \(D_s=-\kappa_{4,s}/V_s^2\), then use LYS9:
\[
\boxed{\quad D_s'=V_s\{2D_s+D_s^2-15P_{3,s}\}.\quad}
\tag{LYS14}
\]
This is an exact identity on the changed Ising path, not a general thermal monotonicity statement. Its sign is not deduced by differentiating the sign of a fourth cumulant.

Define
\[
\alpha_s=V_s^{-1},\qquad r_s=\sqrt{D_s/3},
\qquad c(r)=1-\frac32r^2.
\]
Equations LYS10, LYS13 and LYS14 imply
\[
\alpha_s'=-c(r_s),\qquad
r_s'\geq \frac{r_sb(r_s)}{\alpha_s}.
\tag{LYS15}
\]
In particular,
\[
\alpha_s=1-s+\frac32\int_0^sr_u^2\,du\geq1-s.
\tag{LYS16}
\]
This last inequality will be used only on horizons at most one.

### 3.1. The barrier at \(4/3\)

When \(0<r_s<2/3\), one has \(b(r_s)>0\), so \(r_s'>0\). Once \(r_s\) reaches \(2/3\), it cannot cross back below \(2/3\): on every open interval where \(r_s<2/3\), it is strictly increasing, and such an interval cannot begin at a later time with value \(2/3\). Continuity handles the endpoints. Thus
\[
D_s\geq\min\{D_0,4/3\}\qquad(s\geq0).
\tag{LYS17}
\]
This proves the barrier when \(D_0\geq4/3\). It does **not** prove that \(D_s\) is globally nondecreasing above \(4/3\). The exploratory checks in Section 10 do not change this scope.

### 3.2. The sharper bound below the barrier

Fix \(T\in(0,1]\), and first suppose \(r_0<2/3\). If the trajectory reaches \(2/3\) before \(T\), its terminal value is at least \(2/3\), which dominates the claimed comparison because
\[
\frac{r_0}{1-Tb(r_0)}
\leq\frac{r_0}{1-b(r_0)}
=\frac{2}{5-3r_0}\leq\frac23.
\tag{LYS18}
\]
It remains to consider \(r_s<2/3\) for every \(0\leq s\leq T\). Put \(\tau_s=T-s\), and write
\[
r_s'=\frac{r_sb(r_s)}{\alpha_s}+u_s,\qquad u_s\geq0.
\]
Define
\[
F_s=\frac{\alpha_s r_s}{\alpha_s-b(r_s)\tau_s}.
\tag{LYS19}
\]
Its denominator is positive: LYS16 gives \(\alpha_s\geq1-s\geq\tau_s\), while \(0\leq b(r_s)<1\); at \(s=T\), the denominator is \(\alpha_T>0\).

Direct quotient differentiation, using \(b(r)-rb'(r)=c(r)\), gives the exact cancellation
\[
\boxed{\quad
F_s'=
\frac{\alpha_s[\alpha_s-c(r_s)\tau_s]}
{[\alpha_s-b(r_s)\tau_s]^2}\,u_s\geq0.
\quad}
\tag{LYS20}
\]
The numerator is nonnegative because \(c(r_s)\leq1\) and \(\alpha_s\geq\tau_s\). For an expanded verification, differentiate the numerator \(\alpha r\) as \(r(b-c)+\alpha u\), and multiply the denominator derivative by \(\alpha\) to obtain
\(\alpha(b-c)-b'(r)\tau(rb+\alpha u)\).
After subtracting the quotient terms, all terms independent of \(u\) cancel, leaving LYS20.

At the endpoints,
\[
F_0=\frac{r_0}{1-Tb(r_0)},\qquad F_T=r_T.
\]
Monotonicity proves LYS3 after squaring and multiplying by three. The case \(r_0=2/3\) follows from LYS17 with \(b(r_0)=0\). No comparison of individual zeros is required.

### 3.3. Upper growth bound

The other inequality in LYS10 gives
\[
D_s'\leq V_s(2D_s-\tfrac23D_s^2)\leq2V_sD_s.
\tag{LYS21}
\]
For \(s<1\), LYS16 yields \(V_s\leq(1-s)^{-1}\). Integrating the logarithmic derivative of \(D_s>0\),
\[
\log(D_s/D_0)\leq
2\int_0^s\frac{du}{1-u}=-2\log(1-s),
\]
which proves LYS4. This argument is not continued through \(s=1\).

At \(T=1\) and \(D_0\leq4/3\),
\[
1-b(r_0)=\frac{r_0}{2}(5-3r_0),
\qquad D_1\geq\frac{12}{(5-3r_0)^2}.
\]
Combining this with the barrier proves LYS5.

## 4. Subcritical and crossover consequences

Let a family of original positive-source Ising variables have \(D_0\to0\). Put \(\varepsilon=1-s>0\). Since
\[
1-sb(r_0)=\varepsilon+
s\left(\frac52r_0-\frac32r_0^2\right),
\]
the two inequalities imply
\[
\left[
1+\frac{s}{\varepsilon}
\left(\frac52r_0-\frac32r_0^2\right)
\right]^{-2}
\leq\frac{\varepsilon^2D_s}{D_0}\leq1.
\tag{LYS22}
\]
Thus \(\varepsilon/\sqrt{D_0}\to\infty\) gives LYS6, also for varying \(s\). At fixed \(s<1\), \(D_s\to0\) if and only if \(D_0\to0\): use LYS4 in one direction and LYS17 in the other.

For fixed \(\lambda\geq0\), take \(s=1-\lambda\sqrt{D_0}\geq0\). At \(\lambda=0\) this means exactly \(s=1\). LYS3 gives
\[
\liminf_{D_0\downarrow0}D_s
\geq\frac{1}{[\lambda+5/(2\sqrt3)]^2}
=\frac{12}{(2\sqrt3\lambda+5)^2}.
\tag{LYS23}
\]
For \(\lambda>0\), LYS4 and LYS11 also give
\(\limsup D_s\leq\min\{2,\lambda^{-2}\}\).
These are inequalities for the **actual standardized fourth deficit in the tilted law**. The earlier zero-spectrum crossover estimates were for \(H_s\), the quadratic partition ratio. Neither statement specifies a single crossover function for every Lee–Yang law.

More generally, if \((1-s)/\sqrt{D_0}\to0\), \(D_0\to0\), and \(0\leq s\leq1\), then LYS3 gives \(\liminf D_s\geq12/25\). A non-Gaussian amplitude near the critical tilt is compatible with an original deficit tending to zero.

## 5. Sharpness in the actual Lee–Yang class

Use the probability family already constructed in [zero-spectrum.md](zero-spectrum.md), equation (12). Its use here is new only as an exact extremizer for the fourth-deficit flow.

For \(0<p\leq2/3\), set \(g=1-p\), and let \(\varphi_g\) be the centered Gaussian density of variance \(g\). Define
\[
f_p(x)=\varphi_g(x)
\left(1-\frac{p}{2g}+\frac{p x^2}{2g^2}\right).
\tag{LYS24}
\]
The parenthesis is nonnegative because \(p\leq2g\). Its integral is one, and Gaussian integration gives
\[
M_p(z)=e^{gz^2/2}(1+pz^2/2),\qquad
E_pX^2=1,\qquad D_0=3p^2.
\]
This is an actual probability law with one positive zero mass \(p\), rather than a formal canonical product.

For \(0\leq s\leq1\), put \(a=1-sg>0\), \(c=a+ps/2\). Integrating the nonnegative density \(e^{sx^2/2}f_p(x)\) gives
\[
H_s=\frac{c}{a^{3/2}},\qquad
M_{p,s}(z)
=\exp\left(\frac{g z^2}{2a}\right)
\left(1+\frac{p z^2}{2ac}\right).
\tag{LYS25}
\]
This can also be obtained from the Gaussian heat identity; the density integral separately verifies positivity and integrability.

The unnormalized Gaussian variance and zero coefficient are
\[
G_s=g/a,\qquad A_s=p/(ac),\qquad V_s=G_s+A_s.
\]
The standardized positive zero mass is exactly
\[
r_s=\frac{A_s}{V_s}
=\frac{p}{1-s(1-p)(1-3p/2)}.
\tag{LYS26}
\]
There is still one positive atom, so \(P_{3,s}=P_{2,s}^{3/2}\), \(u_s=0\) in LYS20, and equality holds in LYS3 for every \(s\in[0,1]\). At \(s=1\),
\[
D_1=\frac{12}{(5-3p)^2}
\longrightarrow\frac{12}{25}\qquad(p\downarrow0).
\tag{LYS27}
\]
This proves sharpness over actual probability laws whose displayed tilt path has the Lee–Yang product. At \(p=2/3\), the standardized shape is invariant under quadratic tilting and \(D_s=4/3\), so the barrier value is attained.

This family has Gaussian tails and is unbounded. All integrals used for \(s\in[0,1]\) nevertheless converge because \(a\geq p>0\), and LYS25 directly proves the Lee–Yang property at every tilt. No general closure theorem for unbounded quadratic tilting is assumed. No finite-Ising realization, original critical Ising realization, or equality characterization outside this family is claimed.

## 6. What the critical floor cannot establish

For \(n\) independent fair Ising spins, set
\[
X_n=n^{-1/2}\sum_{j=1}^n\varepsilon_j.
\]
This is a finite ferromagnetic Ising system with zero couplings and a positive source. Exactly,
\[
D_{n,0}=2/n,\qquad
Ee^{zX_n}=\cosh(z/\sqrt n)^n\longrightarrow e^{z^2/2}
\]
locally uniformly in \(z\), by the Taylor expansion of \(\log\cosh z\) near zero. Thus the original standardized variables approach a Gaussian and all moments converge.

Their \(s=1\) laws have added pair interactions \(1/n\). Without importing the classical quartic Curie–Weiss limit, this theorem proves
\[
D_{n,1}\geq\frac{12}{(5-\sqrt{6/n})^2}\qquad(n\geq2).
\tag{LYS28}
\]
In particular, \(\liminf_nD_{n,1}\geq12/25\) while \(D_{n,0}\to0\). The qualitative nontransfer was explicitly recorded in the earlier zero-spectrum note. The new universal sharp floor and two-sided subcritical amplification identify why endpoint non-Gaussianity has no discriminating force by itself.

LYS14 also does not prove that \(D_s\) always increases. The proof establishes the barrier, strict increase below \(4/3\), and the stronger comparison on horizons at most one. The 9,000 exploratory examples in Section 10 found no negative derivative, but this is neither a theorem nor an assumption.

For perspective, if \(Y\) has the \(s=1\) scalar law and \(Z\) is an independent standard Gaussian, the Hubbard convolution identity is
\[
f_{Y+Z}(x)
=\frac{e^{-x^2/2}M_0(x)}{\sqrt{2\pi}H_1}.
\tag{LYS29}
\]
Hence \((\log f_{Y+Z})''(0)=0\). This identity and the old product envelope suggested a compactness proof of an unspecified positive floor. The flow argument replaces that preliminary idea by an explicit sharp constant. LYS29 is a classical Gaussian transform, already used by Camia–Jiang–Newman; no new correspondence is claimed.

## 7. Original critical state and every real source scale

For **every real** \(N\geq1\), in the state specified by the problem, define
\[
b_N(x)=e^{-|x|^2/(2N^2)},\qquad
S_N=\sum_{x\in\mathbb Z^3}b_N(x)\sigma_x,\qquad
v_N=E_{\mu_{\beta_c}^{\rm f}}S_N^2,\qquad
X_N=S_N/\sqrt{v_N}.
\tag{LYS30}
\]
At fixed \(N\), \(\sum_xb_N(x)<\infty\), so \(S_N\) is bounded with a deterministic uniform tail bound under source truncation. Also \(v_N>0\), by Griffiths positivity and \(b_N(0)=1\).

First keep a finite source fixed and take free-boundary boxes to infinity. Expectations of its bounded functions converge by the definition of the specified state. Then increase its support at fixed \(N\). Uniform convergence of the spin sum gives convergence of every moment and every moment generating function on compact complex sets. The variances converge to \(v_N>0\).

For a fixed compact interval of \(s\)'s, the factors \(e^{sX^2/2}\), their \(s\)-derivatives and the needed \(X\)-moments are uniformly bounded once the approximating original variance is bounded below. The same passage therefore applies to the normalized tilted laws. Every finite approximation is the ferromagnetic system LYS7. Hurwitz's theorem, with moment generating function value one at zero, preserves Lee–Yang half-plane nonvanishing. The canonical product applies in the fixed infinite state. All differentiations can also be performed directly under its bounded scalar law after this Lee–Yang identification.

Thus, for every real \(N\),
\[
\frac{d\mu_{N,s}}{d\mu_{\beta_c}^{\rm f}}
=\frac{\exp[sS_N^2/(2v_N)]}
{E_{\mu_{\beta_c}^{\rm f}}\exp[sS_N^2/(2v_N)]}
\]
is well defined, and its standardized source deficit obeys LYS3–LYS5. In particular,
\[
D_{N,1}\geq12/25\qquad\text{for every real }N\geq1.
\tag{LYS31}
\]
The altered pair interaction is
\(\beta_c{\bf1}_{|x-y|=1}+s b_N(x)b_N(y)/v_N\), with unordered pairs and the constant diagonal removed. This identifies the summable perturbation; it does not give a new phase diagram for a translation-invariant model.

The constants are independent of \(N\). No spatial estimate, exponent assumption or exchange of a moving-box limit with \(N\to\infty\) is used: the fixed-source limits are completed first. If an unproved sequence of real \(N\)'s had \(D_{N,0}\to0\), the standardized \(\mu_{N,s}\)-source would approach the Gaussian Lee–Yang law at each fixed \(s<1\), while its critical-tilt deficit would obey LYS31.

All scalar normalizations here are variance normalizations. They do not identify fixed \(c,\Delta_\sigma\), exclude slowly varying factors, or establish a full-mesh field limit.

## 8. Signed sources and the full field remain separate

The positive-source hypothesis is substantive. With signed weights, LYS7 can add negative pair interactions, so the Lee–Yang input is not automatic. On a single ferromagnetic edge with \(\tanh J=1/2\), the signed source \(S=\sigma_1-\sigma_2\) has
\[
P(S=0)=3/4,\quad P(S=2)=P(S=-2)=1/8,\quad
ES^2=1,\quad ES^4=4.
\]
Thus \(D=-1\), and \(Ee^{zS}=3/4+(1/4)\cosh(2z)\) has off-axis zeros. This is a scope calibration, not a new counterexample to positive-source Lee–Yang.

The theorem applies to any fixed nonnegative compact smooth or Schwartz probe once its sampled source is nonzero and summable. It does not prove convergence for signed Schwartz functions. If the original field and all its moments were independently constructed with nonzero variance for a positive probe, a positive **original** deficit would be a non-Gaussian witness; the automatic tilted floor does not strengthen that familiar conditional statement.

## 9. Sources, overlap and abandoned candidates

1. **Own prior proof, fully read:** [zero-spectrum.md](zero-spectrum.md), including its stopping condition and failed transfer, and [its handoff](../msg/zero-spectrum.md). The old note already contains canonical coordinates, the fourth-deficit identity, the quadratic heat equation, sharp \(H_1\) bounds, the \(H_s\) crossover, the same Gaussian-polynomial density and the qualitative Curie–Weiss nontransfer example. None is claimed anew. The present contribution is LYS14–LYS23, particularly LYS19 and the sharp standardized-deficit floor LYS5. Root explicitly authorized reopening for this quantitative distinction.
2. **Own targeted check:** the complete relevant Section 4 of [cluster-compensation.md](cluster-compensation.md), including its product characteristic-function estimate, and the index entries concerning [mixed-response.md](mixed-response.md) were inspected to avoid repeating a positive-field response criterion. No new theorem from those notes is a premise of LYS3–LYS5.
3. **Primary:** C. M. Newman, *Inequalities for Ising Models and Field Theories which Obey the Lee–Yang Theorem*, Commun. Math. Phys. 41, 1–9 (1975), [DOI](https://doi.org/10.1007/BF01608542), [PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf). Actual PDF text was read through Section 2, Theorem 7: weighted Lee–Yang, Proposition 2 and its Hadamard-product proof, and Theorems 3–7 with their proofs. Section 3/4 text also appeared in retrieval, but no new field-construction theorem from those sections is imported. The power-sum inequalities here are proved directly.
4. **Primary comparison:** F. Camia, J. Jiang, C. M. Newman, *Ising model with Curie–Weiss perturbation*, [arXiv:2111.05146v2](https://arxiv.org/html/2111.05146v2), J. Stat. Phys. 188, 5 (2022), [DOI](https://doi.org/10.1007/s10955-022-02935-1). Theorem 1's complete statement and hypotheses, equations (6)–(14), Section 2.1's Gaussian transform and proof, Section 2.2's stated classical product, and Lemma 3 with its complete proof and equations (43)–(48) were read. Theorem 1 classifies subsequential densities in specified original Gaussian regimes, including \(d\geq4\) criticality. Its later classification proof was not reread or adopted in this batch. The transform LYS29 and qualitative critical-tilt phenomenon are already there. The present work makes no literature-wide priority claim.
5. **Stopped initial candidates:** compact zero measures, Stieltjes transforms, first-zero/fourth-deficit equivalence and positive-field nonlinear-response criteria were independently considered, then stopped on reading the own-unit attribution to existing peer work. No new peer theorem is adopted and no fresh full reading of those peer proofs is claimed. Universal monotonicity of \(D_s\) above \(4/3\) remains unproved; the comparison LYS3 is the result used.

Exact source identities and read scopes at author freeze are in [the handoff](../msg/lee-yang-spectrum.md). Source browsing was on 2026-10-09 UTC.

## 10. Verification and research boundary

The written proofs establish the infinite-family statements. The new [checker](../check/lee_yang_spectrum.py) and [result](../check/lee_yang_spectrum.json) cover exact algebra and finite calibrations:

- the cleared-denominator polynomial identity behind LYS20;
- raw-moment differentiation versus the cumulant flow on finite ferromagnetic graphs;
- rational Gaussian-polynomial moments and equality along the extremizing path;
- the spectral power-sum inequalities on those finite Ising calibrations;
- the signed two-spin failure.

The saved result also preserves the **actual** earlier exploratory program and complete output. It used seed 337009 and 1,500 randomly selected finite ferromagnetic systems at each size \(3,4,5,6,7,8\), searching the floating-point derivative expression \(2m_4^2-m_6-m_4\) after variance normalization. None of these 9,000 values was below \(-10^{-7}\). This is no proof of global monotonicity, no infinite-family test, and no calculation at an asserted exact three-dimensional critical coupling. The exploration was not rerun. The exact checker has a separate single invocation and its own time and source identity.

The sharp constant distinguishes subcritical tilts preserving a vanishing deficit from a critical tilt manufacturing its own amplitude. The original positive four-current connection probability, original \(D_{N,0}\) floor, pure-power exponent, full field convergence, OS/clustering and Möbius covariance remain unresolved. A future use must control removal of the rank-one interaction or connect a bounded subcritical-tilt statistic to original spatial geometry; the endpoint floor supplies neither estimate.

