# B11: exact optimization of nonnegative linear allocation observations

Unit: Ising 3.3.6. Developer: linear-source contributor. Date: 2026-10-09, Asia/Shanghai. Independent review: pending. The separate forest manuscript remains frozen.

The diagonal-weight observation class already attains the optimum over all nonnegative, variance-normalized linear allocation statistics on the same finite window. This is a finite matrix theorem, so it also applies directly to the actual critical cubic allocation. It does not prove that the original fourth deficit dominates that optimum.

## 1. Matrix theorem

Let \(c\) be a real symmetric positive-definite matrix with entrywise nonnegative entries, indexed by a finite set \(I\), and let \(s\ge0\). Define

\[
\begin{aligned}
\mathcal A(c,s)
&=\sup_{u\ge0:\,D_ucD_u\preceq I}\sum_i u_i^2s_i^2,\\
\mathcal L(c,s)
&=\max_{a\ge0:\,a^Tca\le1}(a^Ts)^2,\\
\mathcal O(c,s)
&=\min_{z\ge s}z^Tc^{-1}z.
\end{aligned}
\tag{VO1}
\]

**Theorem.** All extrema are attained, and

\[
\boxed{\mathcal A(c,s)=\mathcal L(c,s)=\mathcal O(c,s).}
\tag{VO2}
\]

If \(s=0\), all values are zero, and \(u=a=z=0\) realizes them without any quotient. Suppose \(s\ne0\). Let \(a_*\ge0\) maximize the linear functional \(a^Ts\) over \(a^Tca\le1\), and let \(\ell=a_*^Ts>0\). Then

\[
a_*^Tca_*=1,\qquad z_*:=\ell ca_*\ge s,
\qquad (a_*)_i(z_{*,i}-s_i)=0.
\tag{VO3}
\]

For the support \(S=\{i:(a_*)_i>0\}\), the following weights realize the diagonal optimum:

\[
\boxed{\quad
u_{*,i}^2=
\begin{cases}
\displaystyle\frac{(a_*)_i}{(ca_*)_i},&i\in S,\\
0,&i\notin S.
\end{cases}
\quad}
\tag{VO4}
\]

Every denominator in (VO4) is positive. With these weights, the original source-aligned coefficient vector is exactly the optimum:

\[
\frac{D_{u_*}^2s}{\sqrt{\mathcal A(c,s)}}=a_*.
\tag{VO5}
\]

Only the optimum is asserted to have this aligned realization. There is no assertion that every given nonnegative coefficient vector of variance one is the aligned coefficient of some admissible diagonal weights. If \(s\ne0\) has some zero coordinates, the optimizer and the constructed weights vanish at all those coordinates, as the proof below shows.

The obstacle minimizer also has a nonnegative charge:

\[
c^{-1}z_*\ge0,
\qquad (c^{-1}z_*)_i(z_{*,i}-s_i)=0.
\tag{VO6}
\]

The unmodified vector \(z=s\) is the obstacle minimizer if and only if \(c^{-1}s\ge0\). In that case the common value in (VO2) is \(s^Tc^{-1}s\).

## 2. Proof, including support and matrix feasibility

Positive definiteness makes the feasible set for \(a\) compact. Since some \(s_i>0\), its linear maximum is positive, and any maximizing vector must have \(a^Tca=1\), since otherwise it can be scaled up. Maximizing its square is equivalent because the linear functional is nonnegative on this set. The diagonal feasible set is also compact: each \(u_i^2c_{ii}\le1\), all \(c_{ii}>0\), and the matrix constraint is closed. The obstacle objective is strictly convex and coercive on its nonempty closed feasible set, so its minimizer is unique. The construction below identifies all three attained values explicitly.

The first-order optimality conditions in (VO3) can be checked without assuming that the optimizer has full support. For a small positive \(h\), the vector

\[
\frac{a_*+he_i}{\sqrt{(a_*+he_i)^Tc(a_*+he_i)}}
\]

is feasible. The derivative of its linear objective at \(h=0\) is \(s_i-\ell(ca_*)_i\), which must be nonpositive. If \((a_*)_i>0\), negative \(h\) is also allowed, and that derivative must vanish. This gives (VO3). Nonnegativity of c and its positive diagonal imply \((ca_*)_i\ge c_{ii}(a_*)_i>0\) on S. In particular \(s_i>0\) there.

Now define the weights in (VO4), and on S set

\[
v_i=\sqrt{(a_*)_i(ca_*)_i}>0.
\]

For \(M=D_{u_*}cD_{u_*}\), one has \(u_{*,i}v_i=(a_*)_i\), so

\[
(Mv)_i=u_{*,i}(ca_*)_i=v_i\qquad(i\in S).
\tag{VO7}
\]

All rows and columns of M outside S vanish. On S, entrywise nonnegativity and the elementary weighted square inequality give, for every real vector x,

\[
x^TMx\le |x|^TM|x|
\le\sum_i x_i^2\frac{(Mv)_i}{v_i}
=\sum_i x_i^2.
\]

For the middle inequality, apply \(2|x_i x_j|\le x_i^2v_j/v_i+x_j^2v_i/v_j\) and use the symmetry of M. Since M is also positive semidefinite by congruence, this proves \(0\preceq M\preceq I\). It does not require irreducibility or a positive coefficient outside S.

On S the equality in (VO3) gives \((ca_*)_i=s_i/\ell\). Consequently

\[
\sum_i u_{*,i}^2s_i^2
=\ell\sum_i(a_*)_is_i=\ell^2,
\]

and (VO5) follows coordinatewise. This proves \(\mathcal A\ge\mathcal L\), with attainment.

For the reverse inequality, start with any allowed \(u\) whose value \(A=\sum_i u_i^2s_i^2\) is positive, and use its original aligned vector

\[
a=\frac{D_u^2s}{\sqrt A}.
\]

It is nonnegative, satisfies \(a^Ts=\sqrt A\), and has

\[
a^Tca
=\frac{(D_us)^T(D_ucD_u)(D_us)}{A}\le1.
\tag{VO8}
\]

Thus \(A\le\mathcal L\). The zero-value case is immediate, proving the first equality in (VO2).

For any \(z\ge s\) and nonnegative \(a\) with \(a^Tca\le1\), positive-definite Cauchy–Schwarz gives

\[
a^Ts\le a^Tz
\le\sqrt{a^Tca}\sqrt{z^Tc^{-1}z}
\le\sqrt{z^Tc^{-1}z}.
\]

Hence \(\mathcal L\le\mathcal O\). The feasible vector \(z_*=\ell ca_*\) from (VO3) has energy \(z_*^Tc^{-1}z_*=\ell^2\), proving equality and attainment. Equation (VO6) follows from \(c^{-1}z_*=\ell a_*\).

Finally, if \(c^{-1}s\ge0\), every \(z=s+h\) with \(h\ge0\) has

\[
z^Tc^{-1}z-s^Tc^{-1}s
=2h^Tc^{-1}s+h^Tc^{-1}h\ge0.
\]

Conversely, if \((c^{-1}s)_i<0\), increasing only that coordinate by a sufficiently small positive amount strictly decreases the energy. This proves the final assertion of Section 1.

## 3. Application to the original Ising source and bounded logistic signal

For a finite free zero-field ferromagnetic Ising model with finite nonnegative couplings, or for the prescribed zero-field nearest-neighbor critical cubic free state, retain a fixed finite nonempty window I and an original nonnegative nonzero source \(X=\sum_xw_x\sigma_x\), with \(C=EX^2>0\). For the critical state, require \(w\in\ell^1\), at each fixed source separately. Let \(\tau\) be an independent original replica, \(X'=\sum_xw_x\tau_x\), \(q=\sigma\tau\), and \(d=E(XX'/C\mid q)\). Then

\[
c_{ij}=G_{ij}^2=E(q_iq_j),\qquad
s_i=\frac{(EX\sigma_i)^2}{C}=E(dq_i).
\tag{VO9}
\]

At a finite source these are the reviewed original replica identities. For a fixed summable source they follow by the explicit source approximation below. Global flip of one replica gives \(Eq_i=0\), so c is the covariance as well as the second-moment matrix of q. Its finite marginal has full support. Indeed, for every sign pattern \(\eta\) on I, independence gives

\[
P(q_I=\eta)\ge P(\sigma_I=+1)P(\tau_I=\eta)>0.
\]

Each finite spin cylinder is positive by finite-temperature finite energy, both in the finite free model and in the actual critical free state, as checked in the reviewed LD finite-pin argument. Thus if \(a^Tca=E(a^Tq)^2=0\), the linear form vanishes at every sign configuration; changing just one sign proves that each coefficient is zero. This proves strict positive definiteness of every finite c. Entrywise nonnegativity of c and s is explicit in (VO9).

Thus (VO2) holds directly with the actual critical finite-window correlations. It requires no critical exponent or infinite inverse covariance matrix. In particular,

\[
\boxed{\quad
\sup_{u:\,D_uc_ID_u\preceq I}A(u)
=\max_{a\ge0:\,\operatorname{Var}(a^Tq_I)\le1}(E[d\,a^Tq_I])^2.
\quad}
\tag{VO10}
\]

There is also a uniform comparison with bounded logistic signals. For any nonnegative \(a\) with \(a^Tca\le1\), write \(T=a^Tq\), \(\ell_a=E(dT)=a^Ts\), and \(b_\theta(a)=E[d\tanh(\theta T)]\). The original allocation association and parity yield the reviewed tail inequality

\[
0\le b_\theta(a)\le\theta\ell_a.
\]

Here is the exact tail mechanism with this general coefficient vector. Both T and the original d are increasing, \(Ed=0\), and \((d,T)\) has the same law as \((-d,-T)\). Hence \(H_a(r)=E[d\,1_{\{T>r\}}]\ge0\) for \(r\ge0\). At finite I, T is bounded, and

\[
b_\theta(a)=2\theta\int_0^\infty
\operatorname{sech}^2(\theta r)H_a(r)\,dr,
\qquad
\ell_a=2\int_0^\infty H_a(r)\,dr.
\]

These identities prove the upper bound for every \(\theta\ge0\). They require neither pointwise \(dT\ge0\) nor association of the observed posterior.

For clarity, the source third coefficient is proved in the stated general ferromagnetic scope; no forest property is used. GKS and the first-root four-spin inequality give

\[
0\le E(X\sigma_i\sigma_j\sigma_k)
\le F_iG_{jk}+F_jG_{ik}+F_kG_{ij}.
\]

The first-root inequality is DL7 with one source position and three formal observation positions. It includes repeated labels: a matching repeated label supplies the trivial allowed pairing after parity cancellation, and all remaining pairing terms are nonnegative. Replica independence gives \(E[dq_iq_jq_k]=C^{-1}[E(X\sigma_i\sigma_j\sigma_k)]^2\). Squaring the displayed nonnegative upper bound and summing with the nonnegative coefficients \(a_i a_j a_k/C\), including repeated indices, gives

\[
0\le E(dT^3)\le3\operatorname{Tr}(B^2)e^TBe+6e^TB^3e
\le9(a^Tca)\ell_a\le9\ell_a,
\]

Here \(B=G^{1/2}D_aG^{1/2}\succeq0\), \(e=G^{1/2}w/\sqrt C\), \(\operatorname{Tr}(B^2)=a^Tca\), \(e^TBe=\ell_a\), and \(\|e\|=1\). For a source extending outside I, G is the correlation matrix on the finite union of its support and I, with a extended by zero. The three squared terms each sum to \(\operatorname{Tr}(B^2)e^TBe\); each of the six cross terms sums to \(e^TB^3e\). Since \(B\succeq0\), \(\|B\|_{\rm op}^2\le\operatorname{Tr}(B^2)\) and \(B^3\preceq\operatorname{Tr}(B^2)B\), which proves the second inequality. This homogeneous bound also passes through a free-volume limit without requiring the finite-volume variance constraint to equal its limiting value.

The tail argument, \(E(dT^3)=6\int_0^\infty r^2H_a(r)\,dr\), and \(\operatorname{sech}^2x\ge1-x^2\) therefore give \(b_\theta(a)\ge\theta\ell_a-\theta^3E(dT^3)/3\), and imply

\[
\theta(1-3\theta^2)\ell_a\le b_\theta(a)\le\theta\ell_a
\quad(0\le\theta<1/\sqrt3).
\tag{VO11}
\]

These are the already reviewed DL/LD coefficient and tail mechanisms, with the linear source signal left explicit. They are not assumptions of posterior association.

The critical passage is at a fixed finite I and a fixed source. First use a finitely supported w. The original replica moments, GKS and the first-root comparison pass through the prescribed enclosing free-box limit. The homogeneous third-moment inequality just proved and the bounded local two-replica expressions give the limiting inequalities; alternatively the reviewed actual-allocation order properties give the tail argument directly. Next let a fixed nonnegative \(\ell^1\) source be approximated by increasing finite support truncations \(w^{(n)}\). The spin sums converge uniformly, since \(|X-X^{(n)}|\le\sum_{x\notin\operatorname{supp}w^{(n)}}w_x\to0\). Retaining one positive source term makes \(C_n\) bounded below. Thus \(X_nX'_n/C_n\to XX'/C\) uniformly, and conditional expectation on the same complete q gives uniform convergence of \(d_n\) to d. The even source functions pass in the same way when needed for the output covariance. Keep the final coefficient vector a fixed during this passage. Then c and its variance constraint are unchanged by source truncation, while \(F_i,s_i,\ell_a\) and the bounded logistic expectations converge. The final optimizing a from (VO3) is just one such deterministic fixed vector. No uniform source-tail rate as a scale or window varies, and no exchange with a supremum over windows, is needed.

At \(\theta=1/3\), optimize over all nonnegative variance-normalized linear probes. Equations (VO2) and (VO11) give

\[
\boxed{\quad
\frac4{81}\mathcal A(c,s)
\le\sup_{a\ge0:\,a^Tca\le1}b_{1/3}(a)^2
\le\frac19\mathcal A(c,s).
\quad}
\tag{VO12}
\]

The lower bound is attained as a bound by the particular aligned statistic of the optimal diagonal weights (VO4). The statement does not assert that this same direction maximizes the nonlinear logistic signal exactly.

## 4. Forest corollary, critical-window consequence and remaining gap

On a finite forest, the separately developed [forest budget](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-linear-forest-budget.md) proves \(c^{-1}s\ge0\) and \(\delta\le s^Tc^{-1}s\le2\delta\) for the full finite vertex set. Combining that input with (VO2) yields

\[
\boxed{\quad
\delta\le\sup_u A(u)=s^Tc^{-1}s\le2\delta.
\quad}
\tag{VO13}
\]

The corresponding optimal weights are \(u_i^2=(c^{-1}s)_i/s_i\) on the positive source-response support, with zero weight elsewhere. This is just (VO4), using the forest's positive charge. A forest component with zero source has both s and its charge zero, so it requires no division. The equality in (VO13) is stated for the full finite vertex set; the general window theorem (VO2) retains its obstacle form. The forest input has its own [complete independent review](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/msg/batch11-linear-forest-review.md); the new content here is the exact variational identification.

For the actual critical state, take \(w_R(x)=e^{-|x|^2/(2R^2)}\) on the full lattice at each real \(R\ge1\), with \(\lambda_R=\sum_xw_R(x)G(x)\) and \(\mathcal B(r)=\sum_{|x|\le r}G(x)^2\). B10 proved for the original radius-R observation ball

\[
\sup_u A(u)\asymp
\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\]

Thus (VO10)–(VO12) extend that already established optimal quantity to every nonnegative variance-normalized linear statistic on the same window, and to the optimized fixed weak logistic signal up to universal constants. The precise B10 source, window and free critical state remain unchanged. This is a direct application of the [reviewed spatial proof](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md), not a newly assumed two-point asymptotic.

The separately proved B11 [global-observer theorem](batch11-spatial-global-observers.md), GO5, has the same order after a supremum over every finite observation set of arbitrary location and cardinality. Apply (VO2) to each such finite set, then take those suprema. Together with (VO12), this gives

\[
\boxed{\quad
\sup_{\substack{I\subset\mathbb Z^3\ {\rm finite},\ a\ge0\\a^Tc_Ia\le1}}
\big(E[d\,a^Tq_I]\big)^2
\asymp
\sup_{\substack{I\subset\mathbb Z^3\ {\rm finite},\ a\ge0\\a^Tc_Ia\le1}}
b_{1/3}(I,a)^2
\asymp\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\quad}
\tag{VO14}
\]

The constants are uniform in R. This uses only GO5, the result with no additional trace budget. The bound constrains every finitely supported nonnegative linear probe, including observers outside the source ball. It does not posit an attained infinite-window optimum or a countably infinite observation experiment. The optimizing transformation proved here has no proved preservation of GO4's extra constraint \(\operatorname{Tr}[(D_ucD_u)^2]\le\tau\); its trace-budget conclusion is not being transferred to a different class of linear probes.

For the normalized bit \(P(Y=y\mid q)=[1+y\tanh(T/3)]/2\), let \(m=E(X^2/C\mid q)\), \(f=m+d\), \(g=m-d\), and \(\delta=1-Efg=(3C^2-EX^4)/(2C^2)\). Parity gives the same exact physical covariance at either output: \(\operatorname{Cov}(f,g\mid Y=y)=b_{1/3}(a)^2-\delta\). The variational theorem does not bound this by zero on a graph with cycles. It shows that enlarging the search from diagonal-weight aligned probes to arbitrary nonnegative normalized linear probes cannot change the best available source-signal quantity on that same window. The sharper source-deficit target is now \(\delta\ge c_0\mathcal O(c,s)\) for a universal positive constant in the intended physical class. In particular \(\delta\ge\mathcal O(c,s)/9\) would suffice for the sign at strength one third for every such probe. Neither this comparison on the full critical graph nor the spatial nonconcentration estimate has been proved here.

For a general c, \(\mathcal O(c,s)\le s^Tc^{-1}s\), and equality requires the additional sign \(c^{-1}s\ge0\). That sign is proved in the forest input and is not assumed for the full critical model. Signed linear probes and nonlinear odd observations are outside (VO10)–(VO14).

## 5. Provenance and review status

The variational equality, optimizer construction and obstacle formulation were derived after the forest proof froze, while its independent review was pending. The coordinator was informed after that derivation and supplied no part of its matrix proof. The coordinator then requested the explicit GO5 consequence and the finite-window, zero-coordinate, trace-budget and source-passage scope clarifications. This interaction is development input and is not an independent-review vote.

The complete direct dependency list is below. The required assumptions, proof interfaces and normalizations were read and checked. The forest and GO proofs retain their separately assigned independent reviews; the reviewer of this new manuscript must review the new implication and scope, without counting the inherited proofs again.

| Input | Retained part | Read SHA256 |
|---|---|---|
| [Original allocation](../../../../allocation-variance/mp/author/sources/query-bridge.md) | Original source identities, association, monotonicity and actual critical source | `a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca` |
| Directional source proof | DL7 and DL10; first-root formal pairing and replica-square coefficient; fixed summable-source passage | `8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36` |
| [Bounded observation](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/low-dimensional-allocation-observation.md) | LD8–LD12 tail and output formulas; finite-energy pins and fixed source passage | `dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c` |
| [B10 logistic comparison](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-logistic-source-covariance.md) | LC2 and LC23; exact posterior covariance and upper tail estimate | `2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97` |
| [B10 spatial optimum](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md) | SP1–SP10 in the original Gaussian source window | `2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3` |
| [B11 forest input](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-linear-forest-budget.md) | LF2 and LF13, full finite forest positive charge and deficit comparison | `109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3` |
| [B11 global observers](batch11-spatial-global-observers.md) | GO5 only, with no trace budget, after checking its full proof and finite-set quantifier | `ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081` |

No newly introduced literature theorem or numerical experiment is a premise. GO5 carries its explicitly credited primary spectral input; this manuscript adopts the reviewed finite-set theorem at that interface. The new proof is finite convex optimization, positive matrix algebra and the explicitly reconstructed existing source coefficient comparison. The separate forest proof is not changed by this manuscript. Full independent review of VO1–VO14, the actual critical finite-window application, the stated forest corollary and the unbudgeted global consequence is pending.
