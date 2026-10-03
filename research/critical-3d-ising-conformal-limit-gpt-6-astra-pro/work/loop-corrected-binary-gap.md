# Loop-corrected full binary gaps, including edge-sharing squares

Research date: 2026-10-03. This continues the [Bochner transfer](discrete-bochner-even-gap.md) and [forest theorem](tree-binary-even-gap.md). The new positive result treats actual cyclic replica-overlap laws by a bounded reweighting of a pairwise Ising law. It covers arbitrary source-bearing and observed tree attachments without an attachment-size penalty. The total loop factor is not uniform in a growing critical cubic box; that limitation is proved below.

## 1. Exact loop correction of the overlap law

Let G=(V,E) be a finite simple graph, with finite K_e>=0, zero field, free boundary, and matched independent replicas. Set

\[
 t_e=\tanh K_e,\quad v_e=\tanh(2K_e)=\frac{2t_e}{1+t_e^2},
 \qquad \beta_e=\tfrac12\log\cosh(2K_e)=\operatorname{atanh}(t_e^2).
\]

Let mu be the law of X_i=sigma_i sigma'_i, and let nu be the PAIRWISE zero-field Ising law on the same graph with couplings beta_e. For an edge subset F, partial F denotes its odd-degree vertex set. Define

\[
 W(x)=\sum_{F\subseteq E:\,\partial F=\varnothing}
      \left(\prod_{e\in F}v_e\right)
      \prod_{\{i,j\}\in F}{\bf1}_{\{x_i=x_j\}},
\]

\[
 \Xi=\sum_{F\subseteq E:\,\partial F=\varnothing}\prod_{e\in F}v_e.
 \tag{1}
\]

Then the exact density relation is

\[
 \boxed{\mu(x)=\nu(x)\frac{W(x)}{\mathbb E_\nu W},
 \qquad1\le W(x)\le\Xi.}
 \tag{2}
\]

**Proof.** At fixed x, the first replica has couplings K_e(1+x_i x_j), namely 2K_e on agreeing-color edges and zero elsewhere. Its spin partition sum is

\[
 2^{|V|}\prod_e\cosh(2K_e)^{{\bf1}_{\{x_i=x_j\}}}\,W(x).
\]

The hyperbolic-cosine product is a constant times exp(sum_e beta_e x_i x_j), while the remaining finite high-temperature expansion is exactly (1). Normalizing gives (2). This keeps every even edge subset, including unions and overlaps of cycles; no spanning-tree approximation is used. QED.

Write C^0_ij=E_nu X_i X_j and C_ij=E_mu X_i X_j=G(i,j)^2. The following entrywise comparison is also valid:

\[
 \boxed{0\le C^0_{ij}\le C_{ij}.}
 \tag{3}
\]

Each indicator product in W has a nonnegative Walsh expansion, using 1_{x_i=x_j}=(1+x_i x_j)/2. The ordinary zero-field GKS covariance inequality for the pairwise law nu gives Cov_nu(X_i X_j,W)>=0. Combining with (2) proves (3). This is an entrywise comparison, not a Loewner covariance ordering and not a domination statement after arbitrary overlap fields.

## 2. Transfer to complete binary-output gaps

Observe any subset D through independent binary channels of reliabilities theta_i=sqrt(q_i)<1. Let p and p^0 be the output laws from mu and nu. The same channel applied to (2) gives

\[
 \frac{p(u)}{p^0(u)}
 =\frac{\mathbb E_\nu[W(X)\mid U=u]}{\mathbb E_\nu W}.
\]

With Z=E_nu W, this proves p^0/Z<=p<=Xi p^0/Z. The arithmetic Dirichlet form is linear in its probability measure, and variance is the minimum over centering constants. Hence for every f,

\[
 \mathcal E_p(f)\ge Z^{-1}\mathcal E_{p^0}(f),\qquad
 \operatorname{Var}_p f\le (\Xi/Z)\operatorname{Var}_{p^0}f.
 \tag{4}
\]

The normalizer Z cancels in the quotient. Both output laws are even. Therefore their complete full/even gaps satisfy

\[
 \lambda_{\rm full}(p)\ge\lambda_{\rm full}(p^0)/\Xi,\qquad
 \lambda_{\rm ev}(p)\ge\lambda_{\rm ev}(p^0)/\Xi.
 \tag{5}
\]

This is a comparison of the actual probability-weighted forms and variances, not a claim that the two generators have identical transition rates.

On D let

\[
 \Lambda(q)=\|\operatorname{diag}(\sqrt q)C\operatorname{diag}(\sqrt q)\|,
 \qquad q_*=\max_i q_i,
 \qquad\varepsilon_q=\frac{\Lambda(q)}{(1-\sqrt{q_*})^3}.
\]

By (3), Perron monotonicity makes the corresponding nu covariance norm at most Lambda(q). Apply the pairwise-Ising application of the Bochner theorem to p^0, then (5):

**Theorem.** On every finite zero-field ferromagnetic graph, whenever epsilon_q<1,

\[
 \boxed{\lambda_{\rm full}^{\rm bin}\ge\frac{1-\varepsilon_q}{\Xi},
 \qquad
 \lambda_{\rm ev}^{\rm bin}\ge\frac{2(1-\varepsilon_q)}{\Xi}.}
 \tag{6}
\]

This is unconditional as a finite-graph inequality. Its positive lower bound need not exceed one. It covers complete even functions with arbitrary polynomial degree, all observation marginals, and any source locations.

A useful sufficient regime is Xi<2. Since q_*<=Lambda(q), the explicit condition

\[
 \boxed{\Xi<2,\quad \Lambda(q)\le\frac{2-\Xi}{16}
 \quad\Longrightarrow\quad
 \lambda_{\rm ev}^{\rm bin}\ge1+\frac{2-\Xi}{2\Xi}>1.}
 \tag{7}
\]

follows as follows. Set zeta=2-Xi in (0,1]. Then q_*<=1/16, so epsilon_q<=4 zeta/27<=zeta/4. Substitute this in (6). The constants in (7) are deliberately unoptimized.

## 3. A genuine overlapping-loop application

An even edge subset cannot contain a bridge: summing its degrees on either side of the bridge makes the number of occupied crossing edges even. Thus adding arbitrary trees at any vertices changes neither Xi nor the loop factor on the core. The added trees may have arbitrary finite couplings, sources and observations, and arbitrarily many source-bearing branching junctions. The covariance norm in (6) remains that of the FULL observed graph; it is not replaced by the smaller core norm.

For a unicyclic graph with unique cycle C,

\[
 \Xi=1+\prod_{e\in C}\tanh(2K_e)<2.
 \tag{8}
\]

Consequently (7) gives a full even-gap window for every fixed finite-coupling cycle, independent of all attached tree depths. This includes homogeneous finite critical-coupling cycles, but not a graph with the many cycles of a cubic box.

Consider next two four-cycles sharing an edge, with all seven core edges having tanh K=1/3. Its even edge subsets are empty, the two squares, and their symmetric-difference six-cycle. Hence

\[
 \Xi=1+2(3/5)^4+(3/5)^6=\frac{20404}{15625}.
\]

At Lambda(q)<=1/16, epsilon_q<=4/27, giving the explicit result

\[
 \boxed{\lambda_{\rm ev}^{\rm bin}
 \ge\frac{46/27}{20404/15625}
 =\frac{359375}{275454}>1.}
 \tag{9}
\]

This holds with arbitrarily many observed and source-bearing tree attachments and arbitrary nonnegative source weights. Two edge-sharing squares are exactly a geometry on which the earlier fully calibrated coefficient-one partition representation failed. There is no contradiction: (9) is a spectral inequality in a small-noise window, with the loop factor retained; it is not that all-prior coefficient-one partition representation.

## 4. Why sharp forest covariance domination cannot be used instead

Even the particular punctured binary fields needed by the Bochner argument can increase cyclic overlap covariances. On a four-cycle labeled 0,1,2,3 with tanh K=1/4, put

\[
 a=C_{01}=\frac{4624}{66049},\qquad
 b=C_{02}=\mathbb E X_0X_1X_2X_3=\frac{1024}{66049}.
\]

Observe outputs at sites 2,3 with equal reliability sqrt(q), and condition on U_2=U_3=+1. This is the overlap field h_2=h_3=atanh(sqrt(q)), h_0=h_1=0. The latent conditional covariance is exactly

\[
 \operatorname{Cov}_h(X_0,X_1)
 =\frac{a-2qab+q(b-b^2)+q^2ab}{(1+qa)^2}.
 \tag{10}
\]

Subtracting a gives

\[
 \frac{q[b-b^2-2a^2-2ab]+q^2 a(b-a^2)}{(1+qa)^2}>0
 \quad(0<q<1).
 \tag{11}
\]

Both bracketed coefficients are positive; the first is exactly 14352896/4362470401. Thus the sharp pairwise-Ising replacement fails even at arbitrarily small qB. At q=1/16 the actual conditional covariance is 77249700/1100182561, with excess 15021273236/72665957971489>0. The finite comparison (6) still supplies a complete even gap greater than one for this example, as the checker independently verifies.

This is a counterexample to that sharp auxiliary conditional-covariance domination, not a counterexample to a bounded enlargement, the new spectral theorem, or the infinite critical model.

## 5. Explicit obstruction to the global loop-cost approach on critical boxes

In a homogeneous N-by-N-by-N cubic box with fixed K>0, let v=tanh(2K)>0. Choose m_N=N floor(N/2)^2 edge-disjoint plaquettes. Every union of these plaquettes is an even edge subset, and their edges are disjoint. All coefficients of (1) are nonnegative, so

\[
 \boxed{\Xi_N\ge(1+v^4)^{m_N}.}
 \tag{12}
\]

At the finite positive critical coupling this grows exponentially in volume. Therefore the total bounded-density cost in (6) is not a volume-uniform bridge to the critical cubic model. Reducing q does not remove Xi from this particular comparison. Applying it to disjoint independent components is also unnecessarily costly; exact parity tensorization can treat such components separately. Correlated and overlapping macroscopic cycles are the unresolved case.

A local or averaged replacement for the global loop factor would need a different estimate. Neither a conditional covariance supremum nor (12) is silently identified with a critical source-information bound. The original non-Gaussianity and full CFT obligations remain open in this unit.

## 6. Exact checks and evidence

The [checker](../checks/check_loop_gap_comparison.py) separately enumerates original spin pairs and even edge subsets; it compares the complete overlap density with (2), verifies (3) and output-density bounds, and checks covariance/Dirichlet PSD inequalities on the complete even and odd Walsh spaces. It includes a triangle, squares, source-capable tree decorations, two edge-sharing squares, a complete graph, an actual cubic cell observed through a proper marginal, and zero couplings. The punctured-field guard is checked against the original output law, not only its rational formula.

The [report](../output/loop-gap-checks.json) records 11 models, 548 exact density atoms, 267 correlation comparisons, 408 output-density inequalities and 66 full parity form certificates, with hashes of the checker and its rational helper. The all-size statements and (12) rest on the written proofs, not those finite tests. Computation ran locally, not in Actions. There is no independent-agent, proof-assistant or literature-wide novelty claim.
