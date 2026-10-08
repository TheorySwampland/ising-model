# Gaussian source adaptation and the remaining spatial bridge

Unit: Ising 3.3.6. Batch 10. Developer: endpoint-bridge; the coordinator contributed the extension to all admissible diagonal choices in (SP9a). Complete nonparticipant review: **PASS**. The original critical nearest-neighbour, zero-field, free Ising state on the full cubic lattice is retained throughout. No scaling exponent or power envelope is assumed in the main result.

**Result.** For the original Gaussian source and its radius-\(R\) ball of observers, the best admissible diagonal coefficient, the previously defined Perron-adapted coefficient and the uniform coefficient are comparable with constants independent of the real scale \(R\ge1\):
\[
\sup_{u:\,D_ucD_u\preceq I} A(u)\asymp A_{\rm ad}\asymp A_{\rm unif}
\asymp\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\tag{SP1}
\]
Thus changing the diagonal observation weights on this same ball cannot remove this spatial loss within the stated normalization. This does not bound general observation schemes or filters using other observer sets. A separate exact calculation below shows why a standard current second-moment estimate reaches an enlarged collision event with the wrong comparison direction for the fourth deficit.

## 1. Original source, normalizations and frozen input

Write \(G(x)=E(\sigma_0\sigma_x)\), and, for each fixed real \(R\ge1\),
\[
w_R(x)=e^{-|x|^2/(2R^2)},\quad X_R=\sum_xw_R(x)\sigma_x,
\quad C_R=EX_R^2,\quad
\lambda_R=\sum_xw_R(x)G(x).
\]
The sums defining the physical source are over the full lattice. Put
\[
I_R=\{i\in\mathbb Z^3:|i|\le R\},\quad N_R=|I_R|,
\quad F_i=E(X_R\sigma_i),\quad s_i=F_i^2/C_R,
\]
\[
c_{ij}=G(i-j)^2,\qquad b_i=\sum_{j\in I_R}c_{ij},
\qquad B_I=\max_i b_i,\qquad
\mathcal B(r)=\sum_{|z|\le r}G(z)^2.
\tag{SP2}
\]
Here and below the norm in balls is Euclidean. The actual covariance is nonnegative, positive definite and invariant under coordinate permutations and independent coordinate reflections. These symmetries follow by taking the critical free limit of symmetric boxes. Also \(G(0)=1\). Its square is positive definite, for example as the covariance of the product of two independent original spin replicas.

The reviewed [Gaussian-source manuscript](weak-observation-gaussian-source.md), canonical SHA256 `0fbd8b4b89148c296f70a4780185a1bfe14edff27be1926a6e76e501030b7939`, gives uniformly on \(I_R\)
\[
s_i\asymp\lambda_R/R^3,
\qquad
A_{\rm unif}=\frac{\sum_i s_i^2}{B_I},
\qquad
A_{\rm ad}=\sum_i\frac{s_i^3}{(cs)_i}\ge A_{\rm unif}.
\tag{SP3}
\]
The choices are respectively \(u_i^2=1/B_I\) and \(u_i^2=s_i/(cs)_i\); both satisfy \(D_ucD_u\preceq I\). All \(s_i>0\). That manuscript proves the source comparison by Gaussian convolution, without radial monotonicity or a power law. This input is not re-counted as a new result here.

## 2. A positive-definite spatial mass lemma

Let \(f:\mathbb Z^d\to[0,\infty)\) be positive definite, with \(f(0)=1\), and write
\[
S_f(r)=\sum_{|x|\le r}f(x).
\]
There is a constant depending only on \(d\) such that, simultaneously for all \(r\ge1\) and \(a\ge1\),
\[
\boxed{S_f(ar)\le C_d(1+a)^d S_f(r).}
\tag{SP4}
\]
Neither reflection positivity nor coordinate monotonicity is used.

For \(r\ge4\sqrt d\), choose \(L=\lfloor r/(4\sqrt d)\rfloor\ge1\), \(Q_L=[-L,L]^d\cap\mathbb Z^d\), and the finite autocorrelation
\[
\psi(z)=|Q_L\cap(Q_L+z)|
=\prod_{k=1}^d(2L+1-|z_k|)_+.
\]
Its support lies inside the radius-\(r\) ball, \(\psi\le(2L+1)^d\), and \(\psi\ge(L+1)^d\) on \(Q_L\). By the spectral representation of a positive-definite lattice function and the nonnegative Fourier polynomial \(\widehat\psi=|\widehat{1_{Q_L}}|^2\),
\[
T(a_0)=\sum_z f(z)\psi(z-a_0)
\quad\hbox{is positive definite in }a_0,
\quad |T(a_0)|\le T(0).
\]
Consequently, for every lattice translate,
\[
\sum_{z\in a_0+Q_L}f(z)
\le\frac{T(a_0)}{(L+1)^d}
\le2^d S_f(r).
\tag{SP5}
\]
The radius-\(ar\) ball can be covered by at most \(C_d(1+a)^d\) such translates: use the tiling by cubes of side \(2L+1\), noting \(L\ge r/(8\sqrt d)\). Summing (SP5) proves (SP4). If \(1\le r<4\sqrt d\), use \(0\le f\le f(0)=1\), the elementary lattice point bound \(S_f(ar)\le C_d(1+a)^d\), and \(S_f(r)\ge1\). This completes the proof, including nonintegral radii.

One useful consequence applies to the full Gaussian convolution, not just its compact truncation. Put \(\chi_E(R)=\sum_{|x|\le R}G(x)\). Then
\[
\boxed{\lambda_R\asymp\chi_E(R),\qquad
\mathcal B(aR)\asymp_a\mathcal B(R)\quad(a\ge1\hbox{ fixed}).}
\tag{SP6}
\]
The first lower bound is \(\lambda_R\ge e^{-1/2}\chi_E(R)\). For its upper bound, decompose into shells \(nR<|x|\le(n+1)R\), apply (SP4) to \(G\), and sum the convergent series \(\sum_{n\ge1}e^{-n^2/2}(n+2)^d\). The second assertion applies (SP4) to \(G^2\). These mass comparisons are upper doubling estimates; they assert no lower growth rate in \(R\).

## 3. Every row in the ball has comparable mass

For any nonnegative function \(f\) with the cubic symmetries just stated, and every \(i\in I_R\),
\[
\sum_{j\in I_R}f(j-i)\ge\frac1{24}S_f(R/3).
\tag{SP7}
\]
If \(|i|\le R/2\), the row contains all displacements of length at most \(R/2\), so the assertion holds directly. Otherwise choose \(k\) with \(|i_k|=\max_j|i_j|\ge R/(2\sqrt3)\). Consider displacements \(z\) satisfying:

- \(|z|\le R/3\);
- each coordinate of \(z\) has the sign opposite to the corresponding nonzero coordinate of \(i\), with any fixed choice when that coordinate is zero;
- \(|z_k|=\max_j|z_j|\).

Then
\[
i\cdot z\le-|i_k||z_k|\le-R|z|/6,
\qquad |i+z|^2\le |i|^2-R|z|/3+|z|^2\le R^2.
\]
Thus the whole selected sector contributes to the row. Coordinate permutation symmetry implies that its specified maximum-coordinate sector has at least one third of \(S_f(R/3)\); independent reflections give at least one eighth of that sector's mass in the chosen closed orthant. Ties and zero coordinates merely create overlaps in these covers and do not invalidate either lower bound. This proves (SP7).

Apply (SP7) to \(f=G^2\), and then (SP4) with ratio six when \(R\ge3\). The bounded interval \(1\le R<3\) uses the diagonal term \(b_i\ge1\) and the bounded number of displacements of length at most six. We obtain a numerical \(c_b>0\) such that
\[
\boxed{c_b\mathcal B(2R)\le b_i\le\mathcal B(2R)
\quad\hbox{for every }i\in I_R,\ R\ge1.}
\tag{SP8}
\]
This proof covers sites on the ball boundary without a power envelope or a radial monotonicity assertion. It uses spatial positive definiteness and all coordinate symmetries, not just an axial sequence.

## 4. Diagonal observation weights cannot improve the order

Let \(s_-=\min_i s_i\), \(s_+=\max_i s_i\), \(b_-=\min_i b_i\). Equations (SP3) and (SP8) give uniform bounds on \(s_+/s_-\) and \(B_I/b_-\). Hence
\[
A_{\rm ad}
\le\frac{s_+}{s_-b_-}\sum_i s_i^2
=\frac{s_+}{s_-}\frac{B_I}{b_-}A_{\rm unif}
\le C A_{\rm unif}.
\tag{SP9}
\]
The opposite inequality is in (SP3). Moreover,
\[
\sum_i s_i^2\asymp R^3(\lambda_R/R^3)^2,
\qquad B_I\asymp\mathcal B(2R),
\]
which proves the comparison for the two stated choices. In particular this is stronger than the earlier one-sided lower bound, while giving a limitation rather than the desired positive macroscopic deficit.

In fact all admissible diagonal choices satisfy the same upper bound. This extension was contributed by the coordinator and independently checked by the endpoint contributor before inclusion. Let \(a_i=u_i^2\), \(T=c^{1/2}D_u\). Since \(T^*T=D_ucD_u\preceq I\), the operator norm of \(T\) is at most one, so \(TT^*\preceq I\). Sandwiching by \(c^{1/2}\) gives
\[
cD_a c\preceq c,\qquad
\sum_i a_i b_i^2\le\sum_i b_i.
\]
This argument also covers singular \(c\) and zero weights. By (SP8),
\[
\sum_i u_i^2\le
\frac{\sum_i b_i}{(\min_i b_i)^2}
\le C\frac{N_R}{\mathcal B(2R)},\qquad
A(u)\le s_+^2\sum_i u_i^2
\le C\frac{\lambda_R^2}{R^3\mathcal B(2R)}.
\tag{SP9a}
\]
Together with the feasible uniform choice, this proves the remaining assertion of (SP1). Nonnegative weights suffice: signs conjugate the normalized covariance by a diagonal orthogonal matrix and leave \(A(u)\) unchanged.

The spatial gap can now be expressed precisely as an \(L^2\) concentration question for a probability on the same ball. Define
\[
\nu_R(x)=\frac{G(x)}{\chi_E(R)}\,1_{\{|x|\le R\}}.
\]
By (SP6) and \(N_R\asymp R^3\),
\[
\frac{\lambda_R^2}{R^3\mathcal B(2R)}
\asymp\frac{\chi_E(R)^2}{N_R\mathcal B(R)}
=\frac1{N_R\sum_x\nu_R(x)^2}.
\tag{SP10}
\]
The desired positive lower bound is therefore equivalent, up to constants, to \(\sum_x\nu_R(x)^2\le C/N_R\). Ordinary Cauchy–Schwarz gives the reverse inequality. The newly proved finite-ratio mass doubling does not supply this reverse Cauchy estimate.

## 5. What the inspected sharp lower bound does and does not supply

The fixed primary [Duminil-Copin–Panis v2](https://arxiv.org/pdf/2404.05700v2), 10 January 2025, supplies its critical \(d=3\) estimate on PDF p. 8, \(1.40\):
\[
G(ne_1)\ge\frac{c}{n^{3/2}\sqrt{B^{\Box}_{4n}}},
\quad B^{\Box}_r=\sum_{x\in[-r,r]^3\cap\mathbb Z^3}G(x)^2.
\tag{SP11}
\]
It follows there from Theorem 1.3 by Cauchy–Schwarz. PDF (1.40) is HTML (1.41). The MMS comparison is specified in the same paper's introduction, footnote 1. The declared scope is the free nearest-neighbour Ising state on the full lattice, \(0<\beta\le\beta_c\), and sufficiently large integer \(n\le L(\beta)\); at criticality \(L(\beta_c)=\infty\). The source check read the complete proof of Theorem 1.3, (1.14)–(1.19), and the complete Cauchy–Schwarz reduction in the proof of Theorem 1.8, PDF (1.36)–(1.40), including the cube/axis MMS comparison. It did not repeat a full independent audit of the reflected-current proof of the underlying Theorem 1.2. Accordingly (SP12) is explicitly an application of that published theorem, not a new proof of its external input. The proof of (SP1) has no dependence on this section.

For \(n=\lceil3R\rceil\) and \(|x|\le R\), MMS gives \(G(x)\ge G(ne_1)\). The cube in (SP11) lies in a Euclidean ball of radius at most \(28R\). Equation (SP4) for \(G^2\) therefore gives
\[
\lambda_R\ge e^{-1/2}N_R G(ne_1)
\ge\frac{cR^{3/2}}{\sqrt{\mathcal B(2R)}},
\qquad
\boxed{\frac{\lambda_R^2}{R^3\mathcal B(2R)}
\ge\frac{c}{\mathcal B(2R)^2}.}
\tag{SP12}
\]
Finite small scales are absorbed into the constant. This is a repackaging of an established estimate through the new spatial comparison, not an improved critical exponent or a nonvanishing ratio. The classical infrared upper bound gives \(\mathcal B(2R)\le CR\), so it also yields the coarse lower bound \(cR^{-2}\).

The same primary's Theorem 1.5 assumes existence of the exponent to conclude \(\eta\le1/2\); its bubble divergence theorem does not control (SP10). A marginal power profile of order \(r^{-3/2}\) is compatible with the numerical directions of Theorem 1.3 and bubble divergence, while the previously reviewed conditional diagnostic gives a ratio of order \(1/\log R\). This checks the limitation of those displayed bounds; it is not an actual Ising covariance construction, an assumption of a power law, or a claim that every other structural condition is satisfied. No inspected sharp inequality closes (SP10).

## 6. The exact current collision quantity reached by second moments

This section fixes a tempting but invalid route from a familiar current inequality to \(\delta\ge cA\). It first works on a finite zero-field ferromagnetic graph, with any nonnegative source \(X=\sum_xw_x\sigma_x\), \(C=EX^2>0\). Draw ordered marks with
\[
\pi(x,y)=w_xw_yG_{xy}/C,
\]
then independently draw currents with sources \(\{x,y\}\) and \(\varnothing\), where repeated marks mean empty parity. Zero-mass mark pairs are omitted. Let \(K\) be the component of \(x\) in the sum of these two currents. This is the same source-current-plus-vacuum object completed in [current-fk-completion.md](current-fk-completion.md); no new cluster construction or completion theorem is claimed.

The classical switching and two-visit estimates give
\[
P(i\in K)=s_i=F_i^2/C,
\qquad
P(i,j\in K)\le\frac{2G_{ij}F_iF_j}{C}
=2G_{ij}\sqrt{s_i s_j}.
\tag{SP13}
\]
For provenance, these are the source mixture of Aizenman–Duminil-Copin, [author's 18 June 2020 PDF](https://www.unige.ch/~duminil/publi/20194dising.pdf), Appendix A.2, Proposition A.3, (A.10)–(A.11), printed pp. 49–50. The source law cancels the \(G_{xy}\) denominator, including repeated marks. The short independent finite-volume reconstruction is as follows.

With marks fixed and positive correlations, switching gives
\[
G_{xy}P^{xy,\varnothing}(i,j\in K_x)
=G_{xi}G_{iy}P^{xi,iy}(i\leftrightarrow j).
\]
Expose the \(j\)-component under two vacuum currents on the event it excludes \(i\). Its two exterior correlation ratios, for \(\{x,i\}\) and \(\{i,y\}\), are \(\alpha,\beta\in[0,1]\), set to zero when a required exterior mark lies in that component. Complete component conditioning identifies the three avoidance probabilities with integrals of \(\alpha\beta,\alpha,\beta\) against the vacuum measure; GKS gives the interval bounds. The inequality \(\alpha\beta\ge\alpha+\beta-1\) yields
\[
P^{xi,iy}(i\leftrightarrow j)
\le P^{xi,\varnothing}(i\leftrightarrow j)
+P^{\varnothing,iy}(i\leftrightarrow j)
-P^{\varnothing,\varnothing}(i\leftrightarrow j).
\]
The one-visit switching identity and omission of the last nonnegative term give
\[
G_{xy}P^{xy,\varnothing}(i,j\in K_x)
\le G_{xj}G_{ji}G_{iy}+G_{xi}G_{ij}G_{jy}.
\]
Summing with \(w_xw_y/C\) proves (SP13). Empty source sets have ratio one; coincident observer labels use the immediate bound \(s_i\le2s_i\). If a denominator vanishes, the corresponding weighted term is zero and can be removed before switching. Thus no distinct-mark assumption is introduced.

For two independent copies \(K,K'\), and an arbitrary finite observer set \(I\), take any \(u_i\ge0\) such that \(M=D_ucD_u\preceq I\), \(c_{ij}=G_{ij}^2\). Let
\[
Z=\sum_{i\in I}u_i^2 1_{\{i\in K\cap K'\}},
\qquad A=\sum_i u_i^2s_i^2.
\]
Independence and (SP13) give
\[
EZ=A,\qquad
EZ^2\le4\sum_{i,j}u_i^2u_j^2c_{ij}s_i s_j
=4(us)^T M(us)\le4A.
\]
If \(A>0\), Cauchy–Schwarz therefore proves
\[
\boxed{P(K\cap K'\cap I\ne\varnothing)\ge A/4.}
\tag{SP14}
\]
For \(A=0\) the conclusion is immediate. This algebraic use of the admissible information normalization is a calibration of the classical two-visit estimate, not a new random-current inequality attributed to the primary paper.

Crucially, the physical fourth deficit is
\[
\delta=\frac{3C^2-EX^4}{2C^2}
=E_{\pi\otimes\pi}\!\left[P^{xy,zt}
   (x\leftrightarrow z\text{ in }n_1+n_2)\right].
\tag{SP15}
\]
The classical disentangling comparison, in the same primary (2.13)–(2.14), printed pp. 10–11, has direction
\[
\boxed{\delta\le P(K\cap K'\ne\varnothing),}
\tag{SP16}
\]
where the probability on the right includes two added independent vacuum currents. A lower bound on that enlarged event does not lower-bound \(\delta\). Neither (SP14) nor the existing FK containment reverses (SP16). A uniform reverse comparison would be additional mathematics and is not assumed. The original source normalization is the same on both sides; the obstruction is the event and law comparison, not a changed amplitude.

## 7. Limits, research boundary and provenance

Equations (SP1)–(SP12) are directly statements about the full critical two-point function and the full Gaussian source at each fixed real \(R\). No limit in \(R\) was interchanged with a conditional infinite-volume limit. For the critical conclusions of Section 6, first use finite graphs and a fixed finitely supported source, then take the outer free-box limit. The already reviewed source-current-plus-vacuum completion supplies total variation of the complete finite component record. Its fixed nonnegative \(\ell^1\)-source extension then passes to the full Gaussian at that fixed \(R\). Taking two independent records preserves this passage, including the whole-component collision in (SP16). The left side \(\delta\) passes by spin moments; (SP15) is used at finite volume, so this argument requires no additional convergence assertion for a two-sourced-current component. For the finite-observer moments, the corresponding correlation formulas provide the same limit directly. Only after these steps is \(R\) varied. No uniform-in-\(R\) source-tail rate is claimed.

The present work contributes the elementary positive-definite mass comparison, its cubic boundary-row consequence, and the unconditional comparison of the two specified information coefficients. The coordinator's additional linear algebra gives the upper bound for every admissible diagonal choice. Both contributors are therefore developers of this manuscript; its full nonparticipant review must come from another contributor. The old convolution comparison, admissibility, cluster completion and classical random-current identities remain credited inputs. The classical two-visit proof was reconstructed above because its law and inequality direction are essential to the proposed bridge, not to claim a new theorem of that type.

The bounded literature window directly checked the relevant fixed Duminil-Copin–Panis displays and the Aizenman–Duminil-Copin appendix/upper comparison. It found no additional same-source lower bound \(\delta\ge cA\) or uniform reverse Cauchy estimate. This is a retrieval boundary, not evidence of nonexistence. The previously unverified Aizenman–Graham 1983 full text was not searched again. The axial spectral example and earlier endpoint decrement calculation were not rerun. The new forum direction on separated planes was not adopted without its proof; it does not resolve the coefficient calculation established here.

The remaining tasks are separate: a physical even-mode estimate or another legitimate fourth-deficit lower bridge, and an actual critical spatial anti-concentration bound such as (SP10). None of the results above proves either task, an exact scaling exponent, uniqueness of the full-mesh scaling limit, or conformal covariance required by the original problem.

The query contributor's [complete nonparticipant review](../msg/batch10-spatial-response-review.md) passed (SP1)–(SP16), including (SP9a), at clarified mathematical freeze SHA256 0641de02966e56c4564150dd681b2bc580c459b22399727fdb7cf0dc1f738403. It independently reconstructed the full proofs, checked the stated primary-source scope and the actual fixed-source completion interface, and requested no mathematical change. The initial mathematical freeze 7dc941967e0078c8df1d5dd4ea29fc7f5270df44b7ca26745296a863cb2b32fb is preserved in the review history. Subsequent changes only record review metadata. No numerical experiment was needed.
