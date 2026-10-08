# Four-site source curvature and the exterior parity response

Research unit: **Ising 3.3.8**. Batch 02, 2026-10-08 UTC. Read-only remote snapshot supplied by the research lead: `74cbd4b46942c393345d1d760e64bcfbc5b38af8`. The complete own `ENTRY.md`, `input/problem.md`, and `input/README.md`, the repository `AGENTS.md`, and the complete batch-01 source manuscript and independent review were read before this work. Existing files were kept unchanged.

**Status.** This note proves an exact four-site signed sixth Hessian and local curvature of the variance-normalized fourth and sixth cumulants at an equal-weight tetrahedral source in the prescribed critical state. It also gives an exact identity for an arbitrary exterior signed direction and identifies the remaining parity/vacancy response. The macroscopic positive-source Hessian is neither proved nor refuted. There is no physical-scale contraction, fixed pure-power amplitude, full-sequence uniqueness, non-Gaussian scaling-limit theorem, or conformal-covariance conclusion here. No claim of historical novelty is made.

The extra source sites are real: the result is not a rederivation of the previous at-most-three-site theorem. Its restriction is different and explicit: the base has four exchangeable sites and equal coefficients, and the proved signed positivity initially allows directions supported on those same four sites. Section 5 treats exterior directions by an identity rather than an inequality.

## 1. Hypothesis and exact native realization

Let \(\sigma_1,\ldots,\sigma_4\in\{-1,1\}\) have a globally spin-flip-symmetric, permutation-invariant joint law. Set
\[
g=\mathbb E\sigma_i\sigma_j\quad(i\ne j),\qquad
q=\mathbb E\sigma_1\sigma_2\sigma_3\sigma_4,\qquad
H=\sigma_1+\sigma_2+\sigma_3+\sigma_4.
\tag{1}
\]
For the positive assertions assume precisely
\[
0\le g\le1,\qquad g^2\le q\le3g^2.
\tag{2}
\]
The first lower bound in (2) is the four-point instance of GKS; the upper bound is the nonpositivity of the fourth truncated correlation. These hold for a marginal of a zero-field Ising ferromagnet. They do not require the marginal itself to have a pair-interaction Hamiltonian.

For each integer \(R\ge1\), take the four actual lattice sites
\[
T_R=\{(R,R,R),(R,-R,-R),(-R,R,-R),(-R,-R,R)\}.
\tag{3}
\]
Every coordinate permutation, followed by any coordinate sign change whose three signs have product \(+1\), permutes these four sites. There are 24 such lattice isometries; their faithful action is the full permutation group of the quartet. Symmetric free boxes, their zero-field measures, and the prescribed infinite free-box limit are invariant under these isometries. Consequently the marginal on \(T_R\) is exchangeable and spin-flip symmetric, at the original \(\beta_c\), with unit nearest-neighbor coupling. Both inequalities in (2) pass from the finite boxes to this marginal by convergence of its finitely many spin moments.

Thus every theorem below applies in the original critical state for every \(R\). There is no tuning of couplings, replacement Gibbs state, or use of a four-dimensional scaling theorem. The argument does not say that \(R\mapsto g_R,q_R\), or any macroscopic block observable, has a scaling limit.

## 2. Four-spin moment algebra

Put \(V=\mathbb EH^2\), \(m_4=\mathbb EH^4\), \(m_6=\mathbb EH^6\). Spin parity gives
\[
V=4+12g,\qquad m_4=40+192g+24q,\qquad
m_6=544+3072g+480q.
\tag{4}
\]
For example, the pointwise expansions underlying these identities are
\[
H^2=4+2\sum_{i<j}\sigma_i\sigma_j,
\qquad
H^4=40+32\sum_{i<j}\sigma_i\sigma_j+24Q,
\quad Q=\sigma_1\sigma_2\sigma_3\sigma_4.
\tag{5}
\]
Alternatively \(H\in\{-4,-2,0,2,4\}\), and the three probabilities for \(|H|=4,2,0\) are
\[
p_4=\frac{1+6g+q}{8},\qquad
p_2=\frac{1-q}{2},\qquad
p_0=\frac{3(1-2g+q)}8.
\tag{6}
\]
Equation (4) follows by summing these three possibilities. In particular,
\[
q-2g+1=\frac83\mathbb P(H=0)\ge0.
\tag{7}
\]
This last inequality uses only marginal positivity, and is useful before invoking GKS.

For a signed coefficient vector \(z\in\mathbb R^4\), let
\[
Z=\sum_i z_i\sigma_i,
\qquad a=\frac14\sum_i z_i,
\qquad u=z-a\mathbf1,
\qquad U=\sum_i u_i\sigma_i.
\tag{8}
\]
Then \(Z=aH+U\), \(\sum_i u_i=0\), and
\[
\mathbb E[UH]=0,\qquad
\mathbb EU^2=(1-g)\|u\|_2^2.
\tag{9}
\]
Conditioning on \(H\), permutation symmetry gives
\[
\mathbb E[U\mid H]=0,\qquad
\mathbb E[U^2\mid H]
=\frac{\|u\|_2^2}{12}(16-H^2).
\tag{10}
\]
Indeed the conditional off-diagonal spin correlation is \((H^2-4)/12\), and \(\sum_{i\ne j}u_i u_j=-\|u\|_2^2\). Thus (10) requires no Ising inequality.

For any two odd observables in a spin-flip-symmetric state, the six-label partition formula specializes to
\[
\begin{aligned}
\kappa_6(Z,Z,H,H,H,H)={}&\mathbb E[Z^2H^4]
-6V\mathbb E[Z^2H^2]
-8c\mathbb E[ZH^3]\\
&-A m_4+6AV^2+24c^2V,
\qquad A=\mathbb EZ^2,\quad c=\mathbb EZH.
\end{aligned}
\tag{11}
\]
This identity also permits repeated physical spin labels. Its combinatorial coefficients are the same as in batch 01; its use in the new four-site symmetry reduction is different.

## 3. Signed sixth Hessian at the tetrahedral source

Define
\[
C_6=\kappa_6(H,H,H,H,H,H)
=32\big[2+51g+540g^2+1620g^3-(30+135g)q\big],
\tag{12}
\]
\[
P=(2+21g)(q-2g+1)+6g(1-g)(18g+1).
\tag{13}
\]
The exact identity is
\[
\boxed{\kappa_6(Z,Z,H,H,H,H)=a^2C_6+8\|u\|_2^2 P.}
\tag{14}
\]

To prove it, permutation symmetry makes \(\kappa_6(U,H,H,H,H,H)=0\). Formula (10), inserted into (11) with \(c=0\), gives
\[
\kappa_6(U,U,H,H,H,H)
=\frac{\|u\|_2^2}{12}\big[-m_6+7Vm_4-6V^3\big].
\tag{15}
\]
The expression in brackets equals
\[
96\big[2+23g+60g^2-108g^3+(2+21g)q\big]=96P.
\tag{16}
\]
The ordinary sixth cumulant formula \(C_6=m_6-15Vm_4+30V^3\) and (4) give (12). This proves (14).

Already (7), \(0\le g\le1\), and scalar \(C_6\ge0\) imply the required signed positivity. The Ising inequalities (2) give a stronger and fully explicit conclusion without a higher Lee–Yang input. The upper bound \(q\le3g^2\) yields
\[
C_6\ge32\big[2+51g+450g^2+1215g^3\big]>0.
\tag{17}
\]
The other coefficient has the useful decomposition
\[
P=(2+21g)(q-g^2)+(1-g)(2+25g+87g^2).
\tag{18}
\]
Combining (9), (14), (17), and (18) gives the covariance-metric bound
\[
\boxed{\kappa_6(Z,Z,H,H,H,H)\ge16\,\mathbb EZ^2.}
\tag{19}
\]
For the radial term, (17) is at least \(16V\); for the transverse term, (18) is at least \(2(1-g)\). The two sectors are orthogonal in covariance. Equality is attained in (19) for four independent spins, so its constant cannot be improved under just the stated hypotheses.

The background source in (19) has unit coefficients. Multiplying it by \(b\ge0\) multiplies both the left side and the right side by \(b^4\). A nonconstant background coefficient vector, an exterior direction, or a sum of several tetrahedral sources is not covered by this theorem.

## 4. Local variance-normalized curvature

For \(h\in\mathbb R^4\) near \(\mathbf1\), write \(H_h=\sum_i h_i\sigma_i\), and define
\[
B_4(h)=\frac{-\kappa_4(H_h,H_h,H_h,H_h)}{\operatorname{Var}(H_h)^2},
\qquad
B_6(h)=\frac{\kappa_6(H_h,H_h,H_h,H_h,H_h,H_h)}{\operatorname{Var}(H_h)^3}.
\tag{20}
\]
Both are degree-zero homogeneous smooth functions near \(\mathbf1\), since \(V\ge4\). Permutation symmetry makes their gradients at \(\mathbf1\) parallel to \(\mathbf1\); homogeneity makes the same gradients orthogonal to \(\mathbf1\). Therefore both first derivatives vanish. Differentiating the Euler identity shows that the Hessians kill the radial direction at this point. It suffices to evaluate their second derivatives on \(u\) from (8).

The exact answers are
\[
\boxed{
D^2B_4(\mathbf1)[z,z]
=\frac{64\|u\|_2^2}{V^3}
\left[(1-g)(1+6g-3g^2)+3(1+g)(q-g^2)\right]\ge0,
}
\tag{21}
\]
\[
\boxed{
\begin{aligned}
D^2B_6(\mathbf1)[z,z]
=\frac{192\|u\|_2^2}{V^4}
\big[&4(1-g)(2+26g+75g^2-45g^3)\\
&+20(2+12g+9g^2)(q-g^2)\big]\ge0.
\end{aligned}
}
\tag{22}
\]
The signs use only \(0\le g\le1\) and \(q\ge g^2\):
\(1+6g-3g^2\ge1+3g>0\), and
\(2+26g+75g^2-45g^3\ge2+26g+30g^2>0\).
For \(g<1\), these Hessians are strictly positive on every nonzero transverse coefficient direction. Thus equal coefficients form a strict local minimum of both normalized cumulants on, for example, the fixed-sum coefficient slice \(\sum_i h_i=4\). This conclusion concerns local source redistribution at one quartet, not physical-scale monotonicity.

For completeness, the derivative computation retains the normalization terms. Let \(A=\mathbb EU^2\) and
\[
D_4=-\kappa_4(U,U,H,H)
=\frac{\|u\|_2^2}{12}(m_4-V^2),
\qquad K_6=\kappa_6(U,U,H,H,H,H).
\]
Since \(\mathbb EUH=0\), differentiating at \(s=0\) along \(H+sU\) gives
\[
\frac{d^2}{ds^2}B_4(\mathbf1+su)\Big|_0
=\frac{12D_4}{V^2}-\frac{4C_4 A}{V^3},
\quad C_4=3V^2-m_4,
\tag{23}
\]
\[
\frac{d^2}{ds^2}B_6(\mathbf1+su)\Big|_0
=\frac{30K_6}{V^3}-\frac{6C_6 A}{V^4}.
\tag{24}
\]
Substitution of (4), (9), and (15) gives (21)–(22). In particular the positive results are not inferred from raw cumulant convexity while discarding variance derivatives.

## 5. Exact exterior identity and the remaining estimate

Keep the exchangeable quartet but now let \(Z\) be an arbitrary signed finite spin source in the complete original model, subject only to the covariance-centering condition
\[
\mathbb EZH=0.
\tag{25}
\]
Signed summable sources are allowed by deterministic truncation. Set
\[
A=\mathbb EZ^2,\quad s_i=\mathbb EZ\sigma_i,\quad
\overline D=\frac16\sum_{i<j}D^{ij}(Z,Z),
\quad D^{ij}(Z,Z)=-\kappa_4(Z,Z,\sigma_i,\sigma_j)\ge0.
\tag{26}
\]
The last inequality is the already checked DSS consequence retained in batch 01, with arbitrary real field directions. It is not a new claim here.

Equations (5) and (11), together with \(\sum_i s_i=0\), give the exact identity
\[
\boxed{
\kappa_6(Z,Z,H,H,H,H)
=24\operatorname{Cov}(Z^2,Q)
+96(1+9g)\overline D
+16(1+9g)\sum_i s_i^2.
}
\tag{27}
\]
To check the constants, put \(\overline B=\frac16\sum_{i<j}\mathbb E[Z^2\sigma_i\sigma_j]\). Direct substitution first gives
\[
24\operatorname{Cov}(Z^2,Q)
+96(1+9g)(gA-\overline B),
\]
and \(gA-\overline B=\overline D+\frac16\sum_i s_i^2\). No exchangeability assumption on \(Z\) or on its support is used.

There is also a vacancy version. With \(I_0=\mathbf1_{\{H=0\}}\), the pointwise identity
\[
Q=\frac13\sum_{i<j}\sigma_i\sigma_j-1+\frac83 I_0
\tag{28}
\]
turns (27) into
\[
\boxed{
\kappa_6(Z,Z,H,H,H,H)
=64\operatorname{Cov}(Z^2,I_0)
+48(1+18g)\overline D
+8(1+18g)\sum_i s_i^2.
}
\tag{29}
\]
Here vacancy means the event that this four-spin sum is zero; it is not a deleted Ising site.

If \(Z\) is covariance-orthogonal to each of the four marked spins, the last terms in (27) and (29) vanish. Positivity would then be equivalent to either of the concrete estimates
\[
-\operatorname{Cov}(Z^2,Q)\le4(1+9g)\overline D,
\tag{30?}
\]
\[
-\operatorname{Cov}(Z^2,I_0)\le\frac34(1+18g)\overline D.
\tag{31?}
\]
Neither is proved in this note. Orthogonal projection of an exterior linear source onto the four marked spin variables keeps it a linear signed source; it does not remove the mixed sixth terms between that projection and its residual. Thus (30?) alone is not silently promoted to the complete uncentered exterior theorem.

Translation-averaging (19) merely yields a positive sum of quadratic forms whose direction legs are each restricted to their own quartet. The Hessian for an averaged or macroscopic base source also has terms in which its four base legs lie in different quartets. Those terms, and the exterior parity response (27), do not occur in the averaged theorem. No polarization or averaging argument identifying the two quadratic forms is valid as presently available.

## 6. A strict obstruction to using only the fourth-order matrix family

This example is deliberately **outside the pair-Ising model** and does not refute the original problem or the macroscopic Ising Hessian candidate. Its purpose is to separate the additional pair-interaction input that a proof would have to use.

On six spins \((\sigma_1,\ldots,\sigma_4,\eta_1,\eta_2)\), take
\[
\nu_\varepsilon(\sigma,\eta)
=2^{-6}\left(1+\varepsilon\sigma_1\sigma_2\sigma_3\sigma_4\eta_1\eta_2\right),
\qquad 0<\varepsilon<1.
\tag{32}
\]
Equivalently the Hamiltonian has one positive six-body coupling with \(\tanh K=\varepsilon\). Every proper spin marginal is uniform and independent. Consequently every spin moment of total degree at most four, including repeated marks, agrees with independent spins. For all ordered mark pairs \(a,b\), the whole signed matrix \(D^{ab}\) agrees with the independent-spin matrix: it is zero if \(a\ne b\), and \(D^{aa}=2e_a e_a^{\mathsf T}\). In particular every fourth-order PSD assumption used by the batch-01 proof holds exactly.

The full GKS sign and subset-covariance inequalities hold here as well, directly: a subset moment is 1 for the empty set, \(\varepsilon\) for the complete set of six spins, and zero for every other subset. For any subsets \(A,B\), checking whether their symmetric difference is empty, complete, or proper gives
\(\mathbb E\sigma_{A\triangle B}\ge\mathbb E\sigma_A\mathbb E\sigma_B\).

Nevertheless, for the four-site positive-coefficient base and exterior signed direction
\[
H=\sigma_1+\sigma_2+\sigma_3+\sigma_4,
\qquad Z=\eta_1-\eta_2,
\]
one has
\[
\mathbb EZ\sigma_i=0,\quad \overline D=0,
\quad \operatorname{Cov}(Z^2,Q)=-2\varepsilon,
\qquad
\boxed{\kappa_6(Z,Z,H,H,H,H)=-48\varepsilon<0.}
\tag{33}
\]
Indeed \(Z^2=2-2\eta_1\eta_2\), while the only new mixed moment is
\(\mathbb E[Q\eta_1\eta_2]=\varepsilon\). Formula (27) or the complete cumulant partition sum gives (33). Equivalently \(\operatorname{Cov}(Z^2,I_0)=-3\varepsilon/4\), since \(I_0\) implies \(Q=1\) and \(\mathbb P(I_0)=3/8\).

This is a counterexample to a universal deduction from binary spins, flip symmetry, GKS, and the full zero-field fourth-matrix family. It is not a model satisfying every known property of the original Ising family; in particular no Lee–Yang or all-order pairing property is claimed. Pair-interaction structure or some other additional original-model input is genuinely needed to control (30?)–(31?).

## 7. Check and failure record

`check/source_hessian_tetrahedron.py` uses the standard library and exact rational arithmetic. It independently enumerates all 203 set partitions of six formal argument labels, verifies (14) and (19) in 115 feasible exchangeable-marginal/source cases, and obtains the normalized derivatives through rational series division rather than by inserting (21)–(22). It checks all 24 tetrahedral permutations as lattice isometries. A separate six-spin calculation checks (33), all 36 fourth-order matrices, and all 4096 GKS subset covariance comparisons. Its result is recorded in `check/source-hessian-tetrahedron-result.json`. These are algebra checks, not measured critical correlations, a proof of all parameter cases by enumeration, or formal proof-assistant certification.

The targeted minimizer `check/source_hessian_extremal.py` and its JSON preserve the earlier failed counterexample search. It minimizes the sixth Hessian's least generalized eigenvalue in the covariance metric on four- and five-spin complete graphs, allowing zero nonnegative couplings and strictly positive source coefficients in explicitly recorded bounds. It made 30,111 and 45,166 objective evaluations respectively. No negative value was found. The minima, approximately \(2.33\cdot10^{-8}\) and \(1.30\cdot10^{-8}\), approach nearly isolated weak-source vertices. This behavior supplies no lower bound on the unrestricted problem. No additional broad random scan was run, and numerical absence of a counterexample is not used in any proof above.

The multivariate Lee–Yang/Cayley route was considered at the level of structure: for a strictly positive base source, real signed transverse translations preserve real-rootedness in the base-ray variable. Neither this observation nor stable-polynomial entrywise Rayleigh inequalities were converted into a signed Hessian proof. The false homogenization shortcut is excluded: already the two-spin Cayley polynomial \(1-gxy\) becomes \(1+gt^2\) on the signed line \((t,-t)\). This exploratory observation is not an input to the theorem.

## 8. Source and continuation

The only non-elementary Ising inputs of the proved four-site inequality are (2). Their precise finite-graph random-current forms were directly read in Aizenman–Duminil-Copin, [arXiv:1912.07973v4, Sections 3.1–3.2, equations (3.6)–(3.11)](https://arxiv.org/html/1912.07973v4#S3.SS2): equation (3.7) bounds the product of two even spin expectations by their joint expectation, and (3.11) makes the fourth truncated function nonpositive. These identities apply before the dimension-four estimates in the paper; no marginal-triviality conclusion is imported into dimension three. Alternatively both inequalities pass from finite boxes directly without invoking an infinite-volume current construction.

The exterior identity (26) uses the already reviewed fourth PSD consequence in own `work/uniqueness-mechanism.md`, Section 2, and `msg/review-uniqueness-mechanism.md`. Its primary source is Ding–Song–Sun, [arXiv:2107.09243v3, Corollary 1.3](https://arxiv.org/html/2107.09243v3). No unreviewed high-cumulant monotonicity statement, scalar convexity conjecture, or empirical root-motion sign is adopted.

The next potential original-model input is a bound for the vacancy or parity response in (30?)–(31?), ideally with a representation exposing how an exterior signed source couples to the quartet. The six-body witness shows exactly what information the fourth-order matrix family loses. Even if that estimate were proved, one would still need the other source-support configurations, centered first derivatives for normalized law drift, and a physical-scale summability or uniqueness mechanism. The complete original target and its fixed exponent and amplitude obligations remain unchanged.
