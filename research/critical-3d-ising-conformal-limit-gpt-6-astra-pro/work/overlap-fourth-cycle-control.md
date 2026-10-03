# Full-coordinate fourth cumulants controlled by a covariance cycle trace

Research date: 2026-10-03. This complements the [finite-degree prediction hierarchy](polynomial-cumulant-hierarchy.md). It concerns the fourth cumulant of the overlap field itself, not the mixed cumulant with a source-square insertion. It supplies a uniform finite-graph tensor estimate and an explicit conditional critical-scale application without assuming cumulant coupling monotonicity.

## 1. Finite-graph statement

Use a finite zero-field ferromagnetic Ising model, two independent matched replicas, and any selected set D. Write G_ij=E sigma_i sigma_j, X_i=sigma_i sigma'_i, C=G circ G, B=||C||, and

\[
 U_{ijkl}=\kappa(X_i,X_j,X_k,X_l).
\]

The Frobenius tensor norm sums over all ordered quadruples, including repeated labels. Let U^{[2]} denote the n^2 by n^2 matrix with row index (i,j) and column index (k,l).

**Theorem.**

\[
 \boxed{\|U\|_F^2\le36\operatorname{tr}(C^4),\qquad
 \|U^{[2]}\|_{2\to2}\le6B^2.}
 \tag{1}
\]

The matricization U^{[2]} need not be positive semidefinite. The first bound retains the entire eigenvalue distribution of C, not just nB^4. No tree, degree, small-coupling, or scaling-limit assumption is imposed.

### Four-point proof

For each ordered quadruple put T=E sigma_i sigma_j sigma_k sigma_l and a=G_ij G_kl, b=G_ik G_jl, c=G_il G_jk. Finite GKS and the four-point upper Wick inequality give

\[
 \max(a,b,c)\le T\le a+b+c,\qquad a,b,c\ge0.
\]

They include repeated labels, with G_ii=1. Replica independence gives U=T^2-a^2-b^2-c^2. The upper bound on T shows U<=2(ab+ac+bc). For the other sign, take a to be the largest of a,b,c after relabeling. Then -U<=b^2+c^2<=ab+ac. Thus

\[
 \boxed{|U_{ijkl}|\le2(ab+ac+bc).}
 \tag{2}
\]

Each product is a four-edge cycle of the spin two-point function. Squaring (2) and using (ab+ac+bc)^2<=3[(ab)^2+(ac)^2+(bc)^2] gives

\[
 \sum_{ijkl}U_{ijkl}^2
 \le12\sum_{ijkl}[(ab)^2+(ac)^2+(bc)^2]
 =36\operatorname{tr}(C^4).
\]

Each sum on the middle line equals the same four-cycle trace, including its coincident-index configurations. This proves the first assertion of (1). For the second, the three symmetric nonnegative cycle kernels ab, ac and bc each have norm at most B^2 by the weighted Schur estimates (13)--(14) of [the quadratic proof](quadratic-overlap-information.md). Taking absolute values of a signed pair-index test before applying (2) proves the stated bound. This uses operator estimates for the diagrams, not an invalid signed entrywise-to-Loewner inference.

The source of the finite-spin inequalities is the finite switching/Wick discussion in Aizenman--Duminil-Copin, arXiv:1912.07973v4, equation (6.44), together with GKS. Its four-dimensional limiting theorem is not used. The quadratic proof's matrix argument was reread directly at baseline `69835d3bed129b90ca9bb188ff2d9663e23b08df`.

## 2. The complete Gaussian output, without selecting finitely many probes

Let Y_s=sqrt(s)X+Z with an independent standard Gaussian in all coordinates of D. Cumulants add for independent sums, and the fourth cumulant of Z vanishes. Hence

\[
 \kappa_4(Y_s)=s^2 U,
 \qquad
 \boxed{\|\kappa_4(Y_s)\|_F^2\le36s^4\operatorname{tr}(C^4).}
 \tag{3}
\]

The covariance-normalized output (I+sC)^(-1/2)Y_s satisfies the same upper bound, since the whitening operator is a Euclidean contraction applied to each tensor leg. More generally any deterministic output contraction does. No conclusion about arbitrary nonlinear predictors, total variation, or the full even Poincare gap follows from (3) alone.

The distinction from the source hierarchy is important: Gamma_4 in (6) of the polynomial note is kappa(M^2-V,X_i,X_j,X_k,X_l), with one extra target insertion. Equation (1) does not bound that tensor, and replacing it by U would discard the source response.

## 3. An explicit three-dimensional cycle sum

Here is a conditional geometric application with its hypothesis stated separately. Suppose D is contained in an L by L by L cubic box and its actual spin correlations obey

\[
 0\le G(x,y)\le\frac{K}{1+\|x-y\|_\infty}\qquad(x,y\in D).
 \tag{4}
\]

This section does not prove (4) for the critical model. It describes what this specific pointwise input yields, without substituting merely smeared convergence or a subcritical exponential bound for it.

For w(x)=(1+||x||_infty)^(-2) on Z^3, the absolutely convergent convolution satisfies

\[
 (w*w)(r)\le\frac{1320}{1+\|r\|_\infty}.
 \tag{5}
\]

One explicit proof is as follows. Let R=||r||_infty>=1. In the region ||x||<=R/2 the second factor is at most 4/(1+R)^2, and the sum of the first factor is at most 24(1+R), giving 96/(1+R). The region ||x-r||<=R/2 has the same bound; overlap only makes this an upper bound. In the remaining region with ||x||<=2R both factors are at most 4/(1+R)^2, and there are at most 64(1+R)^3 sites, giving 1024/(1+R). For ||x||>2R, w(x-r)<=4w(x). The shell of radius q has 24q^2+2<=26q^2 sites, so the tail is at most 104 sum_{q>2R}(1+q)^(-2)<=104/(1+R). The three bounds sum to 1320/(1+R). At R=0 the sum is at most 27, which is smaller than the displayed constant. The shell estimate sum_{||x||<=m}w(x)<=1+24m was used above.

Equation (4) and nonnegativity imply (C^2)_{xy}<=K^4(w*w)(x-y). Also sum_{y in D}(1+||x-y||)^(-2)<=24L. Consequently

\[
 \boxed{\operatorname{tr}(C^4)=\sum_{x,y\in D}(C^2)_{xy}^2
 \le24\cdot1320^2 K^8 L^4.}
 \tag{6}
\]

At s=alpha/L, the full-coordinate bound (3) is therefore at most 36*24*1320^2 K^8 alpha^4, independent of the number of observed lattice sites. If, in addition, B>=bL with b>0, the same conclusion at s=alpha/B has an extra factor b^(-4). Constants are intentionally loose. The power L^4 comes from the convergent four-cycle convolution, not from counting all |D|^4 quadruples separately.

Equations (3)--(6) provide full-tensor control at the candidate inverse-bubble scale under the stated pointwise input. They do not establish a uniform series bound at all cumulant orders. The single-edge divergence of the unresummed mixed-cumulant majorant remains an independent warning, and the critical nonquadratic source remainder remains unbounded here.

## 4. Verification and scope

[The exact checker](../checks/check_overlap_fourth_cycle.py) uses original single-spin enumeration and, separately, original two-replica tables. Across nine graphs it checks 2,868 ordered-quadruple inequalities, the complete Frobenius trace bound, and 18 signed operator PSD certificates. The operator checks use a lower Rayleigh bound on B in the tested RHS, making them stronger than a rounded-eigenvalue test. It checks 947 original replica moments and 1,894 Gaussian-output fourth cumulants. Three finite lattice-kernel examples check the discrete formulas, while the all-size estimate is proved by the shell argument above.

[The report](../output/overlap-fourth-cycle-checks.json) hashes both this checker and its exact-arithmetic helper. The helper's PSD elimination and moment routines were separately checked in the polynomial batch; it does not import an unverified continuum theorem. This work has a written proof, self-review and exact regression tests, not independent-agent review or a proof-assistant certificate. Literature-wide novelty is not asserted. All original fixed-model continuum obligations remain open in this unit.
