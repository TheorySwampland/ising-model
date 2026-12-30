# Complete independent review: nonnegative linear allocation optimization

Unit: Ising 3.3.6. Batch 11. Reviewer: thermal contributor, who did not participate in this manuscript's development. Verdict: **PASS** for VO1–VO14 and the complete stated scopes. No mathematical correction or definition clarification is required.

Reviewed manuscript: [exact optimization of nonnegative linear allocation observations](../work/batch11-positive-linear-optimization.md), Sections 1–5, complete mathematical freeze SHA256:

fb3a172b9bb4442633a90827d2aceb3453db63c3ab8be39ce745699e925d7373

This is a review of the complete new manuscript, including the matrix theorem, its physical application, the bounded logistic comparison, the forest consequence and the unbudgeted global critical consequence. It is not another review of the previously accepted forest or global-observer proof. The reviewed mathematical bytes have not been edited.

## 1. Read scope, dependencies and independence

The reviewer read the complete new manuscript and independently reconstructed all its arguments. The retained normalization and critical-state interfaces of QB were read, including its actual complete-allocation source identification. DL and LD were read completely for the formal-label coefficient comparison, tail formula, finite-energy input, source covariance and fixed summable-source passage. The relevant LC2 and LC23 interfaces were checked. The B10 spatial proof, LF and GO had already been read completely in this batch; their specified interfaces and current hashes were checked without replaying their completed reviews.

The seven dependency hashes in the manuscript match the current files:

| Retained input | Checked SHA256 |
|---|---|
| [QB](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md) | a9f3af045f852f2c87d4365bc8604020bc201e51a20cce74cce7cc3c7be43bca |
| [DL](../../../../near-complete-posterior-continuation/own109-intake/sources/peer336/work/allocation-directional-laplace.md) | 8e8690fa3dfc5496ce5eb97654b798e385b3c59b439d2e2f49170484f985ef36 |
| [LD](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/low-dimensional-allocation-observation.md) | dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c |
| [LC](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-logistic-source-covariance.md) | 2790daebf75a00e3621ee14eaf165ef44d1c224a680c0045a66d2f135fe9df97 |
| [B10 spatial](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch10-spatial-response-bridge.md) | 2248a84855dd6701be418bc702c27ccd382d76c7f1eec271f9d3fb4cc6df2ad3 |
| [LF](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch11-linear-forest-budget.md) | 109a26e0f3912989f2551167100f9eae3453a712ba91c834b52401774d028fd3 |
| [GO](../work/batch11-spatial-global-observers.md) | ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081 |

A spatial contributor supplied a separate read-only scope check of Section 3 and VO14 after the new manuscript froze. That check agreed with the critical finite-window, source-passage and GO5 restrictions. The complete reconstruction recorded here was performed by the thermal reviewer; the auxiliary scope check is not an additional independent review or another vote. No new external theorem, numerical scan or certificate is used in this review.

## 2. The three optimization problems and all first-order directions

For a finite symmetric positive-definite, entrywise nonnegative c and s nonnegative, the feasible linear ellipsoid is compact. The diagonal feasible set is also compact because its diagonal inequalities give \(u_i^2c_{ii}\le1\), and it is closed. The obstacle feasible set is nonempty and closed; the strictly convex, coercive objective has a unique minimizer. These arguments establish the required existence before using any optimizer.

The all-zero s case is correctly separated. Every objective then has value zero, and the displayed choice \(u=a=z=0\) avoids every quotient. An empty index set is included in this zero case. The physical application later chooses a nonempty window, which does not change any supremum after zero-valued empty windows are added.

For nonzero s, a nonnegative coordinate vector shows that the linear maximum \(\ell\) is positive. An optimizer \(a_*\) must have \(a_*^Tca_*=1\). Maximizing the square gives the same optimizer because \(a^Ts\) is nonnegative throughout the feasible set.

The normalized variation in coordinate i has derivative

\[
s_i-\ell(ca_*)_i.
\]

A positive variation is allowed even when \((a_*)_i=0\), so this derivative must be nonpositive in every coordinate. At a positive coordinate, both signs of a sufficiently small variation are permitted, so the derivative is zero. Therefore

\[
z_*=\ell ca_*\ge s,\qquad
(a_*)_i(z_{*,i}-s_i)=0.
\]

In particular the inactive inequality has the correct direction. It has not been replaced by an equality on the whole window. On the active support S, entrywise nonnegativity and the positive diagonal give \((ca_*)_i\ge c_{ii}(a_*)_i>0\). Active complementarity then implies \(s_i>0\). Thus every coordinate with \(s_i=0\) is inactive, including partial-zero source vectors.

For any obstacle-feasible z and linear-feasible a, the order \(z\ge s\), the sign \(a\ge0\) and positive-definite Cauchy–Schwarz give

\[
a^Ts\le a^Tz\le\sqrt{z^Tc^{-1}z}.
\]

The vector \(z_*=\ell ca_*\) is feasible and has energy \(\ell^2\). This proves the linear/obstacle equality and identifies the nonnegative obstacle charge \(c^{-1}z_*=\ell a_*\), with its stated complementary slackness.

The criterion for the unmodified obstacle \(z=s\) is also exact. If \(c^{-1}s\ge0\), the energy increment for any feasible displacement \(h\ge0\) is

\[
2h^Tc^{-1}s+h^Tc^{-1}h\ge0.
\]

If a component of \(c^{-1}s\) is negative, a sufficiently small positive displacement in that component strictly lowers the energy. This proves both directions of the criterion without assuming an entrywise sign for the inverse matrix itself.

## 3. Diagonal feasibility and the precise aligned realization

The construction \(u_i^2=(a_*)_i/(ca_*)_i\) on S has positive denominators, and sets u to zero elsewhere. With \(v_i=\sqrt{(a_*)_i(ca_*)_i}>0\) on S,

\[
u_iv_i=(a_*)_i,\qquad
(D_ucD_uv)_i=v_i.
\]

Outside S every row and column of \(D_ucD_u\) vanishes. On S, the weighted square inequality and symmetry prove

\[
x^TD_ucD_ux
\le |x|^TD_ucD_u|x|
\le \sum_i x_i^2\frac{(D_ucD_uv)_i}{v_i}
=\sum_i x_i^2.
\]

Congruence supplies the nonnegative lower bound. This verifies the entire operator constraint. It does not infer a Perron bound from a vector that vanishes inside the retained matrix; the proof first restricts to S, where v is strictly positive. Reducibility, zero off-diagonal entries and inactive coordinates cause no omission.

Complementarity on S gives \((ca_*)_i=s_i/\ell\). Consequently the diagonal value is

\[
\sum_i u_i^2s_i^2
=\ell\sum_i(a_*)_is_i
=\ell^2,
\]

and \(D_u^2s/\ell=a_*\) holds on S and on its complement. Thus VO5 has the correct normalization.

Conversely, any allowed u with positive A gives the nonnegative aligned vector \(a=D_u^2s/\sqrt A\). It has \(a^Ts=\sqrt A\), while

\[
a^Tca
=\frac{(D_us)^T(D_ucD_u)(D_us)}{A}
\le1.
\]

The zero-A case contributes nothing and needs no aligned quotient. This proves the reverse inequality and hence all of VO1–VO8.

The manuscript correctly limits the converse realization statement to an optimizing direction. It does not assert that every prescribed nonnegative unit-variance vector is the aligned vector of some feasible diagonal choice. It also does not claim that the optimizing diagonal construction preserves a separate squared-trace budget.

## 4. Actual finite and critical covariance, with finite windows

For the original two independent replicas, the identities

\[
c_{ij}=E(q_iq_j)=G_{ij}^2,\qquad
s_i=E(dq_i)=F_i^2/C
\]

retain the original full-source variance C. Global flip of one replica gives \(Eq_i=0\), so c is indeed the covariance matrix. No centering term is missing.

Strict positive definiteness on each finite window follows directly from finite-temperature finite energy. Every finite spin cylinder has positive probability, including in the specified critical free state. Independence of the replicas therefore gives positive probability to every sign configuration of \(q_I\). If a linear form has zero squared expectation, it vanishes on every such configuration; changing one sign at a time forces every coefficient to vanish.

This proves strict positivity for each finite matrix c, not a uniform lower eigenvalue as windows grow. It requires neither an inverse operator on the infinite lattice nor any quenched uniqueness statement. It applies to every finite window used in VO10, and the squares in the displayed identities supply entrywise nonnegativity.

The actual monotonicity and parity of d are retained QB/LD inputs for the complete allocation. Their critical meaning comes from the already identified physical source, not from an unsupported passage of complete conditional independence through increasing volumes. VO10 consequently uses the same original allocation and source on both sides of its equality.

## 5. General nonnegative probes and the bounded logistic comparison

For any nonnegative a with \(a^Tca\le1\), both T and d are increasing, \(Ed=0\), and their joint law is invariant under simultaneous sign reversal. Original allocation association gives

\[
H_a(r)=E[d\,1_{\{T>r\}}]\ge0.
\]

The finite-window T is bounded. The layer-cake identities therefore give

\[
b_\theta=2\theta\int_0^\infty
\operatorname{sech}^2(\theta r)H_a(r)\,dr,
\qquad
\ell_a=2\int_0^\infty H_a(r)\,dr.
\]

This independently verifies the upper bound \(0\le b_\theta\le\theta\ell_a\). It uses neither the pointwise sign of dT nor association of the posterior.

The third-moment comparison is valid in the stated general ferromagnetic class, without a tree hypothesis. GKS and the first-root four-spin bound give the nonnegative upper expression

\[
E(X\sigma_i\sigma_j\sigma_k)
\le F_iG_{jk}+F_jG_{ik}+F_kG_{ij}.
\]

Formal repeated labels remain present. A repeated source or observation position supplies the trivial allowed pairing after parity cancellation, while the other pair terms remain nonnegative. Replica independence then gives the square of the spin expectation, divided by the same C.

The coefficient count has been independently expanded. In the sum over all ordered i,j,k, each of the three square terms gives

\[
\left(\sum_i a_iF_i^2/C\right)
\left(\sum_{jk}a_ja_kG_{jk}^2\right)
=\ell_a\operatorname{Tr}(B^2).
\]

Each of the six cross terms gives \(e^TB^3e\), after relabeling the three dummy positions. Thus

\[
0\le E(dT^3)
\le3\operatorname{Tr}(B^2)e^TBe+6e^TB^3e.
\]

The identities \(e^TBe=\ell_a\), \(\operatorname{Tr}(B^2)=a^Tca\) and \(\|e\|=1\) follow on the finite union of the source support and I, with a extended by zero. Positivity of B gives \(B^3\preceq\operatorname{Tr}(B^2)B\). The resulting homogeneous estimate is

\[
E(dT^3)\le9(a^Tca)\ell_a.
\]

In particular the argument did not first assume unit variance on the full source support or on every approximating finite volume.

Finally \(E(dT^3)=6\int r^2H_a(r)\,dr\) and \(\operatorname{sech}^2x\ge1-x^2\) yield

\[
b_\theta\ge\theta\ell_a-\frac{\theta^3}{3}E(dT^3)
\ge\theta(1-3\theta^2)\ell_a.
\]

At \(\theta=1/3\), the lower coefficient is \(2/9\) and the upper coefficient is \(1/3\). Squaring and optimizing gives precisely \(4\mathcal A/81\) and \(\mathcal A/9\) in VO12. The particular matrix optimizer supplies the lower certificate, without being asserted to maximize the nonlinear logistic expectation exactly. If \(\ell_a=0\), the tail upper bound gives \(b_\theta=0\); the zero cases are compatible with the statement.

## 6. Fixed-source critical passage

For finitely supported w and fixed I, the third-moment quantities and the bounded logistic expectations are ordinary local two-replica expectations. They pass through the prescribed enclosing free-box limit. The homogeneous form just checked avoids a hidden need to impose the limiting variance normalization anew on each finite box.

For a fixed nonnegative summable source, the spin sums under support truncation converge uniformly. Retaining one positive source term keeps the variance denominators bounded below; the original nonnegative correlations justify this bound. It follows that \(X_nX'_n/C_n\) converges uniformly to \(XX'/C\). Conditioning on the same complete allocation yields uniform convergence of \(d_n\), and the corresponding even source functions converge in the same manner.

The coefficient vector a is held fixed during this passage. The source-free covariance c does not depend on the truncation, so its final variance constraint is unchanged. All finitely many source coefficients and bounded logistic expectations then converge. Choosing the final optimizer and holding it fixed is legitimate; no convergence of optimizing vectors is needed.

The proof applies separately to each fixed source and window. It asserts no uniform truncation rate as R or I grows, and it does not exchange a window supremum with a source limit. These are the necessary orders of operations for the complete Gaussian source at every fixed R.

## 7. Derived forest and global critical conclusions

For the full finite forest vertex set, LF2 and LF13 provide exactly the additional sign \(c^{-1}s\ge0\) and the comparison

\[
\delta\le s^Tc^{-1}s\le2\delta.
\]

The obstacle criterion therefore gives VO13. Its weights are \(u_i^2=(c^{-1}s)_i/s_i\) where \(s_i>0\), and zero elsewhere. Source-free forest components have both zero response and zero charge, so no division by zero is taken. A restricted observer window retains the general obstacle formula; the manuscript does not assert that a principal-window inverse inherits the full forest charge sign.

For the critical Gaussian source, the already proved B10 original-ball optimum supplies its stated fixed-window consequence. GO5 then supplies the same optimized order over all finite observation sets. Applying VO2 and VO12 separately to each finite set and only then taking suprema proves

\[
\sup_{I,a\ge0,\ a^Tc_Ia\le1}(E[d\,a^Tq_I])^2
\asymp
\sup_{I,a\ge0,\ a^Tc_Ia\le1}b_{1/3}(I,a)^2
\asymp\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\]

The constants are uniform for real \(R\ge1\), because the finite matrix equality is exact and the bit constants are numerical. GO5 is used with the same full Gaussian source, original C, critical free state and all-finite-set quantifier. No assumed power law or exponent is inserted.

This implication uses GO5 without an extra trace budget. The optimizing map has not been proved to preserve GO4's constraint on \(\operatorname{Tr}(M^2)\), and the manuscript explicitly does not transfer that constraint. Nor does it assert an attained infinite-window optimizer or a countably infinite observation experiment.

The exact parity formula for either bit output is

\[
\operatorname{Cov}(f,g\mid Y=y)=b_{1/3}(a)^2-\delta.
\]

It retains the original source deficit and the already established physical source functions. The sufficient condition \(\delta\ge\mathcal O(c,s)/9\) follows from VO12, but it is not proved in the critical cyclic class. The manuscript distinguishes the obstacle value from \(s^Tc^{-1}s\) unless the required charge sign is available. Signed linear probes and nonlinear odd observations remain outside the variational/bit conclusion.

## 8. Verdict and binding

**PASS** for the full frozen VO1–VO14 manuscript, with no requested changes. The matrix proof handles inactive constraints and all zero-coordinate cases; the physical extension uses strictly positive finite covariances and the original source normalization; the bit comparison is proved for general nonnegative finite probes before taking the critical and summable-source passages. The LF and GO consequences use precisely their retained interfaces and do not form a circular dependency.

This review supplies one complete nonparticipant review of the seventh new manuscript. It does not add votes to the six earlier manuscripts, revise their mathematics, or establish the remaining source-deficit comparison, positive-time even-response estimate, spatial lower growth or original conformal scaling-limit proposition.
