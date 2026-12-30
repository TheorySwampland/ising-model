# Gaussian-source information over all diagonal observation sets

Unit: Ising 3.3.6. Batch 11. Date: 2026-10-09, Asia/Shanghai. Developers: spatial contributor; the coordinator proposed the complete trace-budget optimization in Section 6. Status: complete mathematical draft, ready for a separate nonparticipant review. The original critical nearest-neighbour, zero-field, unit-coupling Ising free state on the full cubic lattice is retained.

## 1. Result and exact quantities

For every fixed real \(R\ge1\), use the same full Gaussian source as before:

\[
w_R(x)=e^{-|x|^2/(2R^2)},\qquad
X_R=\sum_xw_R(x)\sigma_x,\qquad
C_R=EX_R^2,
\]

\[
\lambda_R=\sum_xw_R(x)G(x),\qquad
F_R(i)=E(X_R\sigma_i),\qquad
s_i=\frac{F_R(i)^2}{C_R},\qquad
\mathcal B(r)=\sum_{|x|\le r}G(x)^2.
\tag{GO1}
\]

All spatial norms in this manuscript are Euclidean unless marked otherwise. For a finite set \(I\subset\mathbb Z^3\) and strengths \(u_i\ge0\), put

\[
M_{ij}=u_i u_jG(i-j)^2,\qquad
A(I,u)=\sum_{i\in I}u_i^2s_i^2,\qquad
r_2(I,u)=\operatorname{Tr}(M^2).
\tag{GO2}
\]

Define the supremum over finite observer sets of unrestricted location and cardinality:

\[
\mathfrak A_R(\tau)=
\sup_{\substack{I\subset\mathbb Z^3\ {\rm finite},\ u_i\ge0\\
M\preceq I,\ r_2(I,u)\le\tau}} A(I,u),
\qquad \tau\ge0.
\tag{GO3}
\]

The identity matrix in the condition \(M\preceq I\) has the dimension of the chosen finite set. The empty set is allowed with value zero. This supremum does not define or presume an infinite-dimensional observation experiment.

The new conclusion is

\[
\boxed{
\mathfrak A_R(\tau)\asymp
\min\left\{
\frac{\lambda_R^2}{R^3\mathcal B(2R)},
\frac{\sqrt{\tau}\lambda_R^2}{R^{9/2}}
\right\}.
}
\tag{GO4}
\]

The constants are uniform in \(R\ge1\) and \(\tau\ge0\); at \(\tau=0\) both sides equal zero. In particular,

\[
\boxed{
\sup_{\substack{I\ {\rm finite}\\M\preceq I}}A(I,u)
\asymp
\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
}
\tag{GO5}
\]

Thus the order previously proved optimal on the original observer ball remains optimal after varying the finite observer set throughout the full lattice. Uniform strengths on the original ball, scaled by one number when a trace budget is imposed, attain the order in (GO4). The conclusion concerns this specific diagonal covariance normalization and the original Gaussian source. It is not an upper bound on arbitrary nonlinear or nonlocal observation schemes.

The proof has three ingredients: a source-relative spatial tail obtained from the classical sliding-scale infrared estimate; local Gram constraints on the total diagonal strength in each spatial block; and a fourth-power summability calculation. A self-contained reconstruction of the particular sliding-scale estimate used here appears in Section 2, with the external spectral statements and their precise version kept explicit.

## 2. A credited sliding-scale input, with its needed normalization reconstructed

The retained Gaussian-source proof, WS4–WS6, gives

\[
F_R(i)\le\lambda_R\quad(i\in\mathbb Z^3),\qquad
C_R\asymp R^3\lambda_R,\qquad
s_i\asymp\lambda_R/R^3\quad(|i|\le R).
\tag{GO6}
\]

The retained [positive-definite mass proof](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md), SP4–SP6, gives

\[
\lambda_R\asymp\chi_E(R),\qquad
\chi_E(R)=\sum_{|x|\le R}G(x),\qquad
\mathcal B(aR)\asymp_a\mathcal B(R)
\quad(a\ge1\ {\rm fixed}).
\tag{GO7}
\]

These are prior reviewed inputs, not new results of this batch.

The classical additional input is the sliding-scale infrared bound of Aizenman–Duminil-Copin, [fixed arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Theorem 5.6, (5.24), printed pp. 28–29:

\[
\chi^\Box(L)\le C(L/r)^2\chi^\Box(r),\qquad L\ge r\ge1,
\tag{GO8}
\]

at the fixed critical inverse temperature; \(\chi^\Box\) uses lattice cubes. Its dimension range is \(d>2\), so the statement applies to \(d=3\), despite the four-dimensional title of the paper. The constant \(1/\beta\) in that theorem is absorbed at \(\beta=\beta_c>0\). No power asymptotic is assumed.

The complete proof of the cited theorem and the proofs of its Fourier monotonicity inputs were read. Because its displayed final Fourier conversion (5.35) does not retain the needed \(L^d\) and \(r^d\) normalization, the following reconstruction keeps those factors and the Gaussian Fourier profile explicit. It proves the precise critical Gaussian version used below from the paper's stated Fourier inequalities, rather than treating that intermediate display as an extra premise.

At \(\beta<\beta_c\), let \(h_\beta(p)=\widehat G_\beta(p)\ge0\) on the torus. The external facts used in the reconstruction are:

* The paper's Proposition 5.4(1) says \(h_\beta\) is decreasing in each \(|p_j|\).
* Proposition 5.4(2) says \(t^2h_\beta(te_1)\) is increasing for \(0\le t\le\pi\).
* Corollary 5.5, (5.22), gives \(h_\beta(q)\ge h_\beta(\|q\|_1e_1)-C/\beta\) in its small-momentum domain. Below \(\|q\|_1\le\pi/4\), so its axial argument is also within the stated torus domain.
* The ordinary infrared estimate gives \(h_\beta(p)\le C/(\beta|p|^2)\) away from \(p=0\). Its lattice dispersion and \(|p|^2\) are comparable on the torus.

These facts concern the homogeneous infinite-volume model. The transfer-matrix representation underlying Proposition 5.4 remains a credited external result; reading and reconstructing the displayed application is not counted as a new independent proof of the full transfer-matrix theorem. The full proofs of Proposition 5.4 and Corollary 5.5, their dimension scope, and the subcritical state statement in Proposition 5.2 were checked.

For the chosen Gaussian profile, Poisson summation gives

\[
\widehat w_L(p)=(2\pi)^{3/2}L^3
\sum_{m\in\mathbb Z^3}e^{-L^2|p+2\pi m|^2/2}
\asymp L^3e^{-L^2|p|^2/2},\qquad p\in[-\pi,\pi]^3,\ L\ge1.
\tag{GO9}
\]

For completeness, in one coordinate
\((p+2\pi m)^2-p^2\ge4\pi^2|m|(|m|-1)\) when \(|p|\le\pi\). The sum of the corresponding Gaussian ratios is bounded uniformly for \(L\ge1\); the three-coordinate statement follows by a product. The nearest term supplies the lower bound. Therefore

\[
\lambda_L(\beta)\asymp
L^3\int_{[-\pi,\pi]^3}e^{-L^2|p|^2/2}h_\beta(p)\,dp.
\tag{GO10}
\]

The Fourier normalization constant is absorbed into the comparison constants. Positivity of \(h_\beta\) is essential here.

Fix \(\beta\in[\beta_c/2,\beta_c)\), \(L\ge r\ge1\), and set \(a=L/r\). In the region \(\|p\|_\infty\le\pi/(12a)\), put \(q=ap\), \(t=\|p\|_\infty\), \(v=\|q\|_1\). For \(p\ne0\), \(t\le v\le3at\) and \(v\le\pi/4\). The three Fourier inequalities give

\[
h_\beta(p)\le h_\beta(te_1)
\le(v/t)^2h_\beta(ve_1)
\le9a^2\bigl(h_\beta(ap)+C/\beta\bigr).
\tag{GO11}
\]

The point \(p=0\) can be discarded in these Lebesgue integrals. With \(q=ap\), its contribution to the right side of (GO10), including the factor \(L^3\), is at most

\[
Ca^2r^3\int_{\|q\|_\infty\le\pi/12}
e^{-r^2|q|^2/2}\bigl(h_\beta(q)+C/\beta\bigr)\,dq
\le Ca^2\bigl(\lambda_r(\beta)+1/\beta\bigr).
\tag{GO12}
\]

For the complementary region, the infrared envelope and \(z=Lp\) give

\[
\begin{aligned}
L^3\int_{\|p\|_\infty>\pi/(12a)}
e^{-L^2|p|^2/2}h_\beta(p)\,dp
&\le \frac{CL^2}{\beta}
\int_{|z|>\pi r/12}e^{-|z|^2/2}|z|^{-2}\,dz\\
&\le \frac{CL^2}{\beta r^2}
=Ca^2/\beta.
\end{aligned}
\tag{GO13}
\]

The last tail bound holds uniformly for \(r\ge1\), by spherical integration and the boundedness of a polynomial times a Gaussian. Since \(\lambda_r(\beta)\ge G_\beta(0)=1\), (GO12)–(GO13) prove

\[
\lambda_L(\beta)\le C(L/r)^2\lambda_r(\beta)
\tag{GO14}
\]

with a constant uniform over the stated interval of \(\beta\).

To pass to the prescribed critical free state, it suffices to use monotonicity of free finite-volume two-point functions both in \(\beta\) and in the enclosing volume. For each fixed separation, interchange the two suprema over finite free boxes and \(\beta<\beta_c\); continuity in \(\beta\) in each finite box gives
\(\sup_{\beta<\beta_c}G_\beta(x)=G_{\beta_c}^{\rm f}(x)\).
The Gaussian sums then pass by dominated convergence. This argument does not require a new assertion about the critical Fourier density. Applying (GO7) yields the exact form needed below:

\[
\boxed{
\lambda_L\le C(L/r)^2\lambda_r,\qquad
\chi_E(L)\le C(L/r)^2\chi_E(r)
\quad(L\ge r\ge1).
}
\tag{GO15}
\]

Thus (GO15) is an explicitly reconstructed application of the published sliding-scale mechanism, with the original full Gaussian and free-state limit retained.

## 3. A source-relative tail throughout the lattice

The real-space MMS statement in the same fixed source, Proposition 5.1, (5.3), has direction

\[
G(\|x\|_1e_1)\le G(x)\le G(\|x\|_\infty e_1),
\]

and its axial sequence is decreasing. Consequently, for every \(|x|\ge1\),

\[
G(x)\le C\frac{\chi_E(|x|)}{|x|^3}.
\tag{GO16}
\]

Indeed, put \(m=\|x\|_\infty\ge |x|/\sqrt3\). Every \(y\) with \(|y|\le |x|/3\) satisfies \(\|y\|_1\le |x|/\sqrt3\le m\). Hence \(G(y)\ge G(me_1)\ge G(x)\). There are at least \(c|x|^3\) such lattice points; a smaller numerical constant covers \(1\le|x|\le3\). Summing proves (GO16). This uses the inward comparison, not an assertion of rotational symmetry.

For \(|x|\ge R\), (GO15)–(GO16) give

\[
G(x)\le C\frac{\lambda_R}{R^2|x|}.
\tag{GO17}
\]

Now take \(i\in\mathbb Z^3\), \(r=|i|\ge2R\), and write
\(F_R(i)=\sum_zG(z)w_R(i-z)\).
On \(|z|\ge r/2\), (GO17) and \(\sum_yw_R(y)\asymp R^3\) bound this contribution by \(C\lambda_RR/r\). On \(|z|<r/2\), use

\[
w_R(i-z)\le e^{-r^2/(8R^2)},\qquad
\sum_{|z|<r/2}G(z)\le C(r/R)^2\lambda_R.
\]

The contribution is at most \(C\lambda_R(r/R)^2e^{-r^2/(8R^2)}\le C\lambda_RR/r\). For \(r<2R\), (GO6) supplies \(F_R(i)\le\lambda_R\). Therefore

\[
\boxed{
F_R(i)\le C\lambda_R\frac{R}{R+|i|},\qquad
s_i\le C\frac{\lambda_R}{R^3}
\left(1+\frac{|i|}{R}\right)^{-2}
\quad(i\in\mathbb Z^3).
}
\tag{GO18}
\]

The amplitude in this tail is the actual \(\lambda_R\), rather than its coarser infrared upper bound \(CR^2\). This distinction permits a matching optimization result even when the actual susceptibility grows more slowly than \(R^2\).

For every fixed real \(p>3/2\), (GO18) and the lower bound on the source ball in (GO6) give

\[
\boxed{
\sum_{i\in\mathbb Z^3}s_i^p
\asymp_p \frac{\lambda_R^p}{R^{3p-3}}.
}
\tag{GO19}
\]

For the upper bound, the ball \(|i|\le R\) contributes at most \(CR^3\), and the shell \(2^kR<|i|\le2^{k+1}R\) contributes at most \(CR^3\,2^{(3-2p)k}\) to the sum of \((1+|i|/R)^{-2p}\). The geometric series converges for \(2p>3\). The lower bound uses the \(cR^3\) sites of \(I_R\) and \(s_i\ge c\lambda_R/R^3\). In particular, \(\sum s_i^2\asymp\lambda_R^2/R^3\) and \(\sum s_i^4\asymp\lambda_R^4/R^9\). No pointwise correlation exponent is used.

## 4. Global optimization of the diagonal information coefficient

Let \(\ell=\lceil R\rceil\), and partition \(\mathbb Z^3\) into the disjoint cubes

\[
Q_z=\ell z+\{0,\ldots,\ell-1\}^3,\qquad z\in\mathbb Z^3.
\]

For every finite observer set and admissible strength choice,

\[
\boxed{
\sum_{i\in I\cap Q_z}u_i^2
\le C\frac{R^3}{\mathcal B(2R)}
\quad\hbox{for every }z.
}
\tag{GO20}
\]

To prove this, restrict \(M\preceq I\) to its principal block on \(I\cap Q_z\). Pad that block with zero strengths on the full lattice ball of radius \(\rho=2\sqrt3\,\ell\) centered at the lattice point \(\ell z\). Its operator norm remains at most one. The argument (SP9a) of the retained spatial manuscript, independent of its source profile, gives

\[
\sum_{i\in I\cap Q_z}u_i^2
\le C\frac{\rho^3}{\mathcal B(2\rho)}
\le C\frac{R^3}{\mathcal B(2R)}.
\]

Here translation invariance gives the same covariance on the translated ball; \(\rho\asymp R\), and \(\mathcal B(2\rho)\ge\mathcal B(2R)\). To recall the exact linear algebra: on the padded ball \(c_{ij}=G(i-j)^2\), \(D_ucD_u\preceq I\) implies \(cD_{u^2}c\preceq c\). Testing the all-ones vector yields \(\sum_i u_i^2b_i^2\le\sum_i b_i\), and the already proved cubic boundary-row comparison bounds every \(b_i\) between constant multiples of \(\mathcal B(2\rho)\). No density assumption on the observed sites is made.

For \(i\in Q_z\), \(|i|\ge\ell|z|-\sqrt3\,\ell\). Thus (GO18), with a larger constant for finitely many small \(z\), gives

\[
\sup_{i\in Q_z}s_i^2
\le C\frac{\lambda_R^2}{R^6}(1+|z|)^{-4}.
\]

Combining this with (GO20) and summing the convergent three-dimensional series \(\sum_z(1+|z|)^{-4}\) proves

\[
A(I,u)\le C\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\tag{GO21}
\]

The uniform strength \(u_i^2=1/\mathcal B(2R)\) on \(I_R\) is admissible by its covariance row sums. Equation (GO6) gives \(A(I_R,u)\ge c\lambda_R^2/[R^3\mathcal B(2R)]\). This proves (GO5), including its full finite-set quantifier.

## 5. A global trace bound and its exact order

Every finite choice of strengths, without requiring admissibility, satisfies

\[
r_2=\sum_{i,j\in I}u_i^2u_j^2G(i-j)^4\ge\sum_{i\in I}u_i^4.
\]

By Cauchy–Schwarz and (GO19) at \(p=4\),

\[
\boxed{
A(I,u)\le C\frac{\lambda_R^2}{R^{9/2}}\sqrt{r_2},
\qquad
r_2\ge c\frac{R^9}{\lambda_R^4}A(I,u)^2.
}
\tag{GO22}
\]

The bound is independent of the location and cardinality of \(I\). The ordinary infrared upper envelope gives \(\lambda_R\le CR^2\), so

\[
A(I,u)\le C\sqrt{r_2/R},
\qquad r_2\ge cR\,A(I,u)^2.
\tag{GO23}
\]

This strengthens the previous [trace compatibility result](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-trace-spatial-compatibility.md), TC6–TC7, from the original ball to every finite observer set throughout the lattice. In particular, making the set have order \(R^4\), or still larger cardinality, cannot evade the bounded-trace loss in this diagonal channel.

For the matching construction, define

\[
u_i^{(0)\,2}=\frac{1}{\mathcal B(2R)}\quad(i\in I_R),\qquad
A_0=A(I_R,u^{(0)}),\qquad r_{2,0}=r_2(I_R,u^{(0)}).
\]

The infrared bound \(G(x)\le C/(1+|x|)\) implies
\(K_4:=\sum_{x\in\mathbb Z^3}G(x)^4<\infty\).
Consequently

\[
\frac{N_R}{\mathcal B(2R)^2}
\le r_{2,0}
\le \frac{K_4N_R}{\mathcal B(2R)^2},
\qquad
A_0\asymp\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\tag{GO24}
\]

The lower trace bound is its diagonal; the upper bound sums each covariance-fourth-power row by \(K_4\). Thus the trace scale of this actual admissible construction is \(R^3/\mathcal B(2R)^2\), and its ratio \(A_0/\sqrt{r_{2,0}}\) matches (GO22) up to constants.

## 6. Matching under every trace budget

For \(\tau>0\), choose

\[
t=\min\{1,\sqrt{\tau/r_{2,0}}\},
\qquad
u_i^2=t\,u_i^{(0)\,2}.
\]

Then \(M=tM_0\preceq I\), \(r_2=t^2r_{2,0}\le\tau\), and \(A=tA_0\). Equation (GO24) gives

\[
A\ge c\min\left\{
\frac{\lambda_R^2}{R^3\mathcal B(2R)},
\frac{\sqrt{\tau}\lambda_R^2}{R^{9/2}}
\right\}.
\tag{GO25}
\]

The opposite inequality follows by taking the minimum of (GO21) and (GO22). At \(\tau=0\), \(r_2=0\) forces every strength to vanish. This proves (GO4) for all budgets. The coordinator suggested assembling these ingredients into this complete optimization statement and is a co-developer of the manuscript.

One equivalent interpretation is useful for the research decision. To obtain a fixed positive fraction of the largest possible diagonal coefficient, every finite observation scheme must spend a trace of order at least

\[
\frac{R^3}{\mathcal B(2R)^2};
\]

the uniform ball construction spends that same order. The coarse infrared estimate \(\mathcal B(2R)\le CR\) makes this necessary cost at least \(cR\). This statement remains informative when the best coefficient itself tends to zero: it concerns relative efficiency as well as an absolute positive signal.

## 7. Provenance, failure record and remaining target

The source is the full Gaussian at each fixed real \(R\); no compact-source substitution is used. All matrix manipulations use finite sets, and the supremum over their choice is taken only after the same constants have been proved for each. No critical infinite-volume thermal derivative, quenched posterior limit, or countably infinite observation channel is introduced.

The new ingredients relative to Batch 10 are the source-relative tail (GO18), its full-space moment comparison (GO19), the all-location diagonal optimization (GO21), and the exact all-budget tradeoff (GO4). The elementary first exploration had only used the ordinary infrared envelope to obtain \(F_R(i)\le C\min\{\lambda_R,R^3/(R+|i|)\}\), which already gives the all-space coarse bound (GO23). The sliding-scale input improves its amplitude and enables the matching theorem; that weaker preliminary route was not mistaken for the final result.

The original source comparison, positive-definite spatial mass lemma, boundary-row lemma, and Gram implication remain credited to their frozen earlier manuscripts. Real-space MMS and the Fourier spectral inequalities are applied from Aizenman–Duminil-Copin v4 at the exact scopes identified above. The previous author-hosted June 2020 PDF was initially consulted, but its proposition numbering differs. The adopted source here is the fixed v4: real-space MMS is Proposition 5.1, the Fourier monotonicity is Proposition 5.4 and Corollary 5.5, and the sliding-scale theorem is Theorem 5.6. The source inspection and normalization reconstruction are not a claim to have newly discovered the published sliding-scale theorem.

No numerical experiment is required by these proofs. No other unit's new spatial theorem is used. In particular, a selection of some regular scales does not supply the uniform source-mass lower growth needed for a nonvanishing coefficient. That separate issue is characterized in the companion [growth-criterion manuscript](batch11-spatial-growth-criterion.md).

The results leave the physical fourth-deficit lower bridge and the actual spatial anti-concentration estimate open. They show that, within the specified diagonal normalization, changing finite observation geometry or using many more sites cannot improve their spatial coefficient or evade the trace cost quantified above. They prove no exact critical exponent, full-mesh scaling limit, non-Gaussian continuum law, or Möbius covariance.
