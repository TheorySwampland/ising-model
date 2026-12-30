# Physical FK column count and a polynomial variance remainder

Ising 3.3.9, batch 06. Author branch: cluster_tensor. Research date: 2026-10-09, Asia/Shanghai. The root repository guide and the complete own ENTRY.md, input/problem.md, and input/README.md were read; AGENTS2.md was not read. The [complete problem](../input/problem.md) remains unchanged. This note concerns ordinary physical zero-field FK clusters, not integer-current components.

## 1. Result and role

For every fixed nonzero nonnegative \(f\in C_c^\infty(\mathbb R^3)\), there are constants \(c_f>0\), \(B_f<\infty\), and \(L_f<\infty\) with the following property. For every integer \(k\ge1\), every **real** \(N\ge B_fk\), and every integer \(R\ge L_fN\), let
\[
 w_N(x)=f(x/N),\qquad
 V_{N,R}=E_{\beta_c,\Lambda_R}^{\rm f}
              \left(\sum_xw_N(x)\sigma_x\right)^2,\qquad
 W_N(C)=\sum_{x\in C}w_N(x).
\]
Order the ordinary physical FK cluster masses decreasingly, padding by zeros when necessary. Then
\[
\boxed{
 r_{k,N,R}(f):=
 1-\frac{E_{\phi_{\Lambda_R}^{\rm f}}
                     \sum_{j=1}^k W_{N,(j)}^2}
                {V_{N,R}}
 \ge c_fk^{-4}.
}
\tag{CT1}
\]
The same bound holds in the prescribed critical infinite free state, with its own variance \(V_N\) in the denominator. The constants do not depend on \(k,N,R\). The condition \(N\ge B_fk\) makes the smallest auxiliary probe contain uniformly many lattice sites.

The source \(f\) is fixed before \(k,N,R\) are chosen. Auxiliary subprobes depend on \(k\), which is allowed in the proof; neither the original source nor its weights are selected according to the FK configuration. The estimate holds for every edge-measurable selection of at most \(k\) physical clusters, because the largest \(k\) minimize the discarded squared mass.

This strengthens the earlier [four-lobe one-cluster restriction](fk-shape.md), FS1: the source can be any fixed positive compact smooth probe, and the number of retained clusters may grow linearly with the source radius. It gives a quantitative obstruction to approximating the magnetization by finitely many of its own physical FK colors in the natural \(L^2\) coupling.

CT1 does **not** prove a second macroscopic cluster, a positive fourth deficit, or a non-Gaussian scaling limit. The residual may be carried by arbitrarily many small clusters. An in-law approximation need not have an error bounded below by its coupled \(L^2\) error. Section 6 records the exact remaining fourth-order compensation.

## 2. A finite nonnegative-column inequality

Let \(H\) be any finite free zero-field Ising graph with finite nonnegative pair couplings. Its physical FK law has \(q=2\), \(p_e=1-e^{-2J_e}\), and all components, including isolated vertices, are retained. Take nonzero nonnegative source vectors \(w^{(1)},\ldots,w^{(m)}\), and write
\[
 M_i=\sum_xw_x^{(i)}\sigma_x,\quad
 V_i=EM_i^2,\quad C_{ij}=EM_iM_j,\quad
 S=\sum_i V_i,\quad C=\sum_{i<j}C_{ij}.
\tag{CT2}
\]
The sources may overlap. These are their raw, same-model variances and covariances; no equality of the \(V_i\) is assumed.

For each physical cluster \(D\), put \(a_{iD}=\sum_{x\in D}w_x^{(i)}\ge0\). Conditional Edwards--Sokal coloring gives
\[
 M_i=\sum_D a_{iD}\epsilon_D,\qquad
 Q_{ij}=\sum_Da_{iD}a_{jD},\qquad E_\phi Q_{ij}=C_{ij}.
\tag{CT3}
\]
The signs are conditionally independent and fair. Let \(\mathcal R\) be an edge-measurable family of at most \(k\) physical clusters, and define
\[
 \mathcal D_{\mathcal R}(u)
 =E_\phi\sum_{D\notin\mathcal R}
                   \left(\sum_{x\in D}u_x\right)^2,\qquad
 u=\sum_iw^{(i)}.
\tag{CT4}
\]
The selection may depend on a different, larger positive source.

**Finite column-count bound.**
\[
\boxed{
 \mathcal D_{\mathcal R}(u)
 \ge S-C-\sqrt{k\sum_i EM_i^4}
 \ge S-C-\sqrt{3k\sum_iV_i^2}.
}
\tag{CT5}
\]
Negative right-hand sides may be replaced by zero. If \(w\ge u\) pointwise, the same right-hand side bounds \(\mathcal D_{\mathcal R}(w)\) below.

### Proof

For each retained column \(D\), choose an index \(j(D)\) where \(a_{iD}\) is maximal, with deterministic tie breaking. Nonnegativity gives
\[
 \sum_i a_{iD}^2-a_{j(D),D}^2
 \le a_{j(D),D}\sum_{i\ne j(D)}a_{iD}
 \le\sum_{i<j}a_{iD}a_{jD}.
\tag{CT6}
\]
Let \(B_i=\sum_{D\in\mathcal R:\,j(D)=i}a_{iD}^2\). At most \(k\) of the \(B_i\) are nonzero, and \(0\le B_i\le Q_{ii}\). Thus, first pointwise and then by Cauchy--Schwarz,
\[
 E\sum_iB_i
 \le\sqrt{k\,E\sum_iB_i^2}
 \le\sqrt{k\sum_i EQ_{ii}^2}
 \le\sqrt{k\sum_i EM_i^4}.
\tag{CT7}
\]
The last inequality is conditional Jensen, since \(Q_{ii}=E(M_i^2\mid\omega)\). Summing CT6, and using
\(E\sum_{D\in\mathcal R}a_{iD}a_{jD}\le C_{ij}\), bounds the expected retained diagonal mass by \(\sqrt{k\sum_i EM_i^4}+C\). The discarded total-source square dominates its diagonal part:
\[
 \mathcal D_{\mathcal R}(u)
 \ge E\sum_{D\notin\mathcal R}\sum_i a_{iD}^2
 =S-E\sum_{D\in\mathcal R}\sum_i a_{iD}^2.
\]
This proves the first inequality in CT5. The ordinary fourth-spin Lebowitz bound contracted with nonnegative weights gives \(EM_i^4\le3V_i^2\), proving the second. The comparison for \(w\ge u\) follows cluster by cluster before expectation.

The proof uses a factorization with at most \(k\) **nonnegative physical columns**. It is not a statement about the ordinary matrix rank of \(EQ\); that averaged matrix can have full rank. No Lee--Yang theorem is applied to a projected observable.

For separately variance-normalized probes, CT5 reads
\[
 \frac{\mathcal D_{\mathcal R}(\sum_iw^{(i)})}
      {\operatorname{Var}(\sum_iM_i)}
 \ge
 \frac{m-\sqrt{3km}-\sum_{i<j}\rho_{ij}}
      {m+2\sum_{i<j}\rho_{ij}},
 \qquad V_i=1,\quad\rho_{ij}=EM_iM_j.
\tag{CT8}
\]
The raw form CT5 is used below so that no \(N\)-dependent variance factors enter the fixed target source.

## 3. The inherited all-real spatial input

Write \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{\rm f}\) and
\(\chi_n=\sum_{\|z\|_\infty\le n}G(z)\) for integer \(n\ge1\). The already proved and reviewed [boundary-scale.md](boundary-scale.md), BS11 and BS16--BS18, supply
\[
 \frac{\chi_b}{b^2}\le C_{\rm IR}\frac{\chi_a}{a^2}
 \quad(b\ge a\ge1),\qquad
 G(z)\le C\frac{\chi_a}{a^2\|z\|_\infty}
 \quad(\|z\|_\infty\ge6a),
\tag{CT9}
\]
the six-image free-box covariance comparison, and
\[
 V_N(f)\le C_{\rm var}(f)N^3\chi_{\lceil N\rceil}
 \quad(N\text{ sufficiently large and real}).
\tag{CT10}
\]
The primary attribution remains that of that manuscript: the reflected-image input and the Aizenman--Duminil-Copin sliding infrared comparison. No exponent or regular-scale extraction is added here.

Fix \(g\in C_c^\infty([-1,1]^3)\), \(0\le g\le1\), with a positive plateau in a smaller cube. If
\[
 w_{s,z}(x)=b\,g((x-z)/s),\qquad b>0,\quad z\in\mathbb R^3,
\]
then there are constants \(s_0\ge1\), \(a_*>0\), \(b_*<\infty\), independent of \(s,z,b\), such that for every real \(s\ge s_0\),
\[
 a_*b^2s^3\chi_{\lceil s\rceil}
 \le V_\infty(w_{s,z})
 \le b_*b^2s^3\chi_{\lceil s\rceil}.
\tag{CT11}
\]
For the lower bound, each integer displacement in a fixed smaller cube of radius proportional to \(s\) has at least a fixed multiple of \(s^3\) lattice pairs in the plateau. This count is uniform in the fractional parts of \(z\). CT9 compares the smaller susceptibility to \(\chi_{\lceil s\rceil}\). For the upper bound there are \(O(s^3)\) source sites, bounded weights, and pair displacements of size \(O(s)\); CT9 compares the larger susceptibility to \(\chi_{\lceil s\rceil}\). These are the real-center arguments already used in [fk-shape.md](fk-shape.md), FS24--FS25; no noninteger lattice translation is assumed.

If two such sources of common width \(s\) have centers with
\(\|z_i-z_j\|_\infty=Ds h\), \(D\ge32\), \(h\ge1\), CT9 and their \(O(bs^3)\) total masses give
\[
 0\le E_\infty M_iM_j
 \le \frac{C_*}{Dh}\,b^2s^3\chi_{\lceil s\rceil}.
\tag{CT12}
\]
Every pair in their supports has separation at least
\((Dh-2)s\ge Dh s/2\ge6\lceil s\rceil\). Finite free cross covariances obey the same upper bound by GKS.

There is a common finite-volume lower version of CT11 for the probes below. Their supports lie in one fixed physical cube scaled by \(N\), with \(s\le N\). For \(R\ge L_fN\), choose \(L_f\) so large that every reflected pair has separation at least a fixed multiple of \(R\), and at least \(6\lceil s\rceil\). The six-image comparison yields
\[
 0\le V_\infty(w_{s,z})-V_{\Lambda_R}^{\rm f}(w_{s,z})
 \le Cb^2s^3\chi_{\lceil s\rceil}\frac{s}{R}.
\tag{CT13}
\]
Increasing \(L_f\) once, independently of \(s,k,N,R\), makes this at most half the lower bound in CT11. Constants \(a_0=a_*/2>0\) and \(b_0=b_*\) therefore work simultaneously in the infinite state and in all actual finite free cubes \(R\ge L_fN\):
\[
 a_0\mathcal B_s\le V_i\le b_0\mathcal B_s,\qquad
 \mathcal B_s=b^2s^3\chi_{\lceil s\rceil}.
\tag{CT14}
\]
Every finite graph has the actual critical parameter \(\beta_c\); no boundary wiring or field tilt is introduced.

## 4. Packing subprobes inside a fixed source

Fix \(f\) from Section 1. Choose \(x_0\in\mathbb R^3\), \(0<r_0\le1\), and \(b>0\) so that \(f\ge b\) on \(x_0+[-r_0,r_0]^3\). Such a cube exists by continuity and nontrivial nonnegativity.

Choose fixed constants
\[
 A\ge\max\{1,12b_0/a_0\},\qquad
 d_0\ge\max\{32,52C_*/a_0\}.
\tag{CT15}
\]
For an integer \(k\ge1\), put
\[
 \ell=\lceil(Ak)^{1/3}\rceil,\quad m=\ell^3,\quad
 D=d_0\ell^2,\quad s=\frac{r_0N}{2d_0m}.
\tag{CT16}
\]
Thus \(Ak\le m\le8Ak\). Index \(m\) probes by \(j\in\{1,\ldots,\ell\}^3\), with
\[
 z_j=Nx_0+
 Ds\left(j-\frac{\ell+1}{2}(1,1,1)\right),\qquad
 w_j(x)=b\,g((x-z_j)/s).
\tag{CT17}
\]
The center displacement from \(Nx_0\) is less than \(r_0N/4\) in each coordinate. Since \(s\le r_0N/(2d_0)\), each support lies strictly inside the plateau cube scaled by \(N\). Distinct supports are disjoint because \(D\ge32\). Therefore
\[
 \sum_jw_j(x)\le f(x/N)\quad\text{for every lattice site}.
\tag{CT18}
\]
For each fixed \(k\), the center divided by \(N\) and the width \(s/N\) are fixed real numbers. The construction does not round source positions or restrict \(N\) to integers.

Take \(B_f\ge\max\{1,16d_0As_0/r_0\}\), enlarged to cover the threshold in CT10. Then \(N\ge B_fk\) implies \(s\ge s_0\). All preceding bounds apply.

The grid has the elementary shell estimate
\[
 \sum_{\substack{j'\in\{1,\ldots,\ell\}^3\\j'\ne j}}
       \frac1{\|j-j'\|_\infty}
 \le \sum_{h=1}^{\ell-1}\frac{24h^2+2}{h}
 \le13\ell^2.
\tag{CT19}
\]
The full lattice shell has \(24h^2+2\) points; a truncated grid has no more. Using CT12, \(D=d_0\ell^2\), and CT14--CT15 gives
\[
 C=\sum_{i<j}C_{ij}
 \le\frac{13C_*}{2d_0}m\mathcal B_s
 \le\frac18S,\qquad S\ge a_0m\mathcal B_s.
\tag{CT20}
\]
Also,
\[
 \sqrt{3k\sum_iV_i^2}
 \le\sqrt{3kb_0\mathcal B_sS}
 \le\frac12S,
\tag{CT21}
\]
because \(m\ge Ak\ge12b_0k/a_0\).

Apply CT5 to any selection of at most \(k\) clusters and then use CT18:
\[
\boxed{
 \mathcal D_{\mathcal R}(w_N)
 \ge\frac38S
 \ge\frac{3a_0b^2}{8}\,m s^3\chi_{\lceil s\rceil}.
}
\tag{CT22}
\]
This holds in every stated finite free cube, as well as in the infinite-state finite-support partition formulation.

## 5. Original normalization and the polynomial scale

Since \(s\le N\), CT9 gives
\[
 \chi_{\lceil s\rceil}
 \ge C_{\rm IR}^{-1}
      \frac{\lceil s\rceil^2}{\lceil N\rceil^2}
                          \chi_{\lceil N\rceil}
 \ge\frac1{4C_{\rm IR}}
          \left(\frac sN\right)^2\chi_{\lceil N\rceil}.
\tag{CT23}
\]
The last inequality uses \(N\ge1\). In a finite free cube,
\(V_{N,R}\le V_N(f)\le C_{\rm var}(f)N^3\chi_{\lceil N\rceil}\).
Dividing CT22 by this upper bound proves
\[
\begin{aligned}
 \frac{\mathcal D_{\mathcal R}(w_N)}{V_{N,R}}
 &\ge
 \frac{3a_0b^2}{32C_{\rm IR}C_{\rm var}(f)}
                    m\left(\frac sN\right)^5\\
 &=\frac{3a_0b^2}{32C_{\rm IR}C_{\rm var}(f)}
       \left(\frac{r_0}{2d_0}\right)^5m^{-4}
 \ge c_fk^{-4}.
\end{aligned}
\tag{CT24}
\]
The last constant can be the displayed fixed prefactor times \((8A)^{-4}\), reduced if desired. This proves CT1. The power four comes from five powers of the small-probe width ratio and \(m\) probes, with width ratio of order \(m^{-1}\). It is a proved lower bound, not a proposed sharp FK mass exponent.

At fixed \(N\), the source has finite support. Exhaust the lattice by genuine free boxes first. Under the monotone free FK coupling its induced finite-support partition stabilizes almost surely. The largest-\(k\) squared-mass sum and total squared-mass sum depend only on that partition and are bounded by \((\sum_xw_N(x))^2\). Bounded convergence, and convergence to the positive spin variance \(V_N\), pass CT1 to the prescribed infinite free state. Only after that passage are \(k,N\) varied under \(N\ge B_fk\). The all-real quantifier is preserved.

### A probabilistic consequence

Normalize physical cluster masses by the variance of their own finite or infinite model, and let
\[
 Q=\sum_Da_D^2,\qquad T_k=\sum_{j>k}a_{(j)}^2.
\]
Conditional Jensen and the ordinary fourth-moment bound give \(EQ=1\), \(EQ^2\le EX^4\le3\). CT1 and Paley--Zygmund imply
\[
\boxed{
 P\!\left(T_k\ge \frac{c_f}{2}k^{-4}\right)
 \ge \frac{c_f^2}{12}k^{-8}.
}
\tag{CT25}
\]
Indeed \(ET_k\ge c_fk^{-4}\), \(ET_k^2\le3\), and the displayed threshold is no larger than half its mean. This is a positive probability of **total quadratic residual**, not a lower bound on \(a_{(k+1)}\). No bound on the number of small discarded clusters is available for that conversion.

If \(Z_k=\sum_{j\le k}a_{(j)}\epsilon_{(j)}\) uses the original physical colors, then
\[
 E(X-Z_k)^2=ET_k=r_k\ge c_fk^{-4}.
\tag{CT26}
\]
The exact coupled \(L^2\) error is at least \(\sqrt{c_f}\,k^{-2}\). This does not lower-bound a characteristic-function difference or a distance between the marginal laws.

## 6. The tensor compensation that remains

For normalized positive probes \(X_i\), define
\[
 Q_{ij}=\sum_Da_{iD}a_{jD},\quad
 T_{ijkl}=\sum_Da_{iD}a_{jD}a_{kD}a_{lD},\quad
 EQ_{ij}=\rho_{ij}.
\]
Conditional independent coloring gives the exact finite identity
\[
\boxed{
 \kappa_4(X_i,X_j,X_k,X_l)
 =\operatorname{Cov}(Q_{ij},Q_{kl})
  +\operatorname{Cov}(Q_{ik},Q_{jl})
  +\operatorname{Cov}(Q_{il},Q_{jk})
  -2ET_{ijkl}.
}
\tag{CT27}
\]
Expand the conditional fourth moment into its three pairings minus twice the terms whose four labels lie on one cluster, then subtract the three unconditional covariance products. This is the vector form of the same-source identity already established in [magnetic-cluster.md](magnetic-cluster.md), MC19.

The all-one-cluster terms are a nonnegative sub-sum of the full conditional fourth moment. With \(EX_i^2=EX_j^2=1\), the ordinary Lebowitz bound gives
\[
 E\sum_Da_{iD}^3a_{jD}\le EX_i^3X_j\le3\rho_{ij},
\]
and the analogous bound with \(i,j\) exchanged. Cauchy--Schwarz on the FK measure times cluster counting measure yields
\[
 ET_{iijj}\le3\rho_{ij},\qquad
 \operatorname{Cov}(Q_{ii},Q_{jj})
       +2\operatorname{Var}(Q_{ij})
 \le2ET_{iijj}\le6\rho_{ij}.
\tag{CT28}
\]
The middle inequality is the mixed fourth-spin Lebowitz sign in CT27. Only the displayed sum of covariance terms is used; no separate covariance sign is needed. Small off-diagonal correlation controls this cross compensation, but gives no strict margin in the diagonal, one-source balance.

For a single variance-one positive source, let \(S_4=\sum_Da_D^4\). Its exact compensation remains
\[
 K=3-EX^4=2ES_4-3\operatorname{Var}Q.
\tag{CT29}
\]
If the largest \(k\) have residual \(r_k=1-E\sum_{j\le k}a_{(j)}^2\), Cauchy--Schwarz within those columns and then Jensen give
\[
\boxed{
 K\ge
 \left[\frac{2(1-r_k)^2}{k}
             -3\operatorname{Var}Q\right]_+.
}
\tag{CT30}
\]
Indeed \(S_4\ge k^{-1}(\sum_{j\le k}a_{(j)}^2)^2\). This is a corollary of the existing exact compensation identity, not an established positive amplitude. It requires an upper bound on \(r_k\) and a strict upper bound on the variance compensation.

For the same actual finite box as in [zero-boundary-transfer.md](zero-boundary-transfer.md), with original-source variance loss \(\delta_{N,R}\), the proved fourth-moment transfer gives
\[
 K_N^\infty\ge
 \left[
 \frac{2(1-r_{k,N,R})^2}{k}
 -3\operatorname{Var}_{\phi_{\Lambda_R}^{\rm f}}Q
 -\Psi(\delta_{N,R})
 \right]_+,\qquad
 \Psi(u)=12u[1+\log(2/u)],\quad\Psi(0)=0.
\tag{CT31}
\]
All finite FK masses and \(Q\) use \(V_{N,R}\), while the final cumulant uses \(V_N\). CT1 is a lower bound on \(r_k\), so it cannot supply the upper residual input in CT30--CT31.

The retained phase comparison likewise remains in its proved direction:
\[
 \left|Ee^{itX}
       -E_\phi\prod_{j\le k}\cos(t a_{(j)})\right|
 \le \frac12t^2r_k.
\tag{CT32}
\]
CT26 is not a reversal of CT32. A retained observable need not have an Ising or Lee--Yang law.

## 7. A separate root-mass boundary object

The full equal-status Ising 3.3.2 manuscript [fk-root-mass-boundary-remainder.md](https://github.com/TheorySwampland/ising-model/blob/608d4b0/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/fk-root-mass-boundary-remainder.md), blob b2aac4ce2837e5819dd7662f3d374d09bf049031, FBR1--FBR31, was read in this batch to identify its law and relevance. Its root is fixed at zero, and its confinement experiment uses
\[
 d\nu_R=\frac{|K(0)\cap B_R|}{\chi_R}\,d\phi.
\]
Its exact FBR26 separates deterministic free-box susceptibility loss from a new finite-free root-set Laplace factor:
\[
 \nu_R(K(0)\subset B_T)
 =(1-\delta_{R,T})E_{\nu_{R,T}^{\rm f}}e^{-L_T(K_{B_T})}.
\tag{CT33}
\]
The latter factor is not lower-bounded there. This complete containment event and root-mass bias differ from the unweighted physical FK expectation of squared source masses in CT1. The present proof only requires the finite-support partition for an outer-volume limit; it never infers containment of an entire cluster from a small source variance loss. It does not remove the peer's remainder.

The separate peer nonauthor review and CM/FRA ancestor proofs were not reread by this branch. No result requiring those ancestors is an input to CT1--CT32. CT33 records the actual neighboring interface and its scope, not a new independent theorem of this branch.

## 8. Failure record and continuation

The following distinctions determined the proof.

* The rank of \(EQ\) cannot replace a count of physical columns. A random matrix with few nonnegative columns can have a full-rank average. CT6--CT7 use the realization-wise count before expectation.
* Directly using the older normalized-probe bound for many noninteger translates would leave an \(N\)-dependent sum source. CT5 retains raw \(V_i\), and the uniform real-center comparison supplies their comparability. The target \(f\) stays fixed.
* Merely putting \(m\) probes in one macroscopic region does not make their total cross covariance small. The grid shell sum is of order \(\ell^2\) per probe. Taking \(D=d_0\ell^2\) pays this sum and forces \(s/N\) of order \(m^{-1}\).
* CT1 cannot be converted into a lower bound on the \((k+1)\)-st mass, a negative cosine product, a characteristic-function error, or the upper residual needed in CT30. The complete-graph Gaussian compensation already recorded in [zero-geometry.md](zero-geometry.md), ZG18--ZG24, still shows why mass information alone is insufficient across ferromagnets. No old calibration was rerun.
* A proposed universal improvement using only an ordinary low-rank covariance factor was stopped: the nonnegative physical-column hypothesis used above is stronger and different.

The new independent input is the polynomial all-real bound CT1 for the actual fixed source and physical FK law. A next non-Gaussian step must still control the fluctuation compensation in CT29 or a signed phase quantity under that same law. The present bound does not decide whether a limiting residual is carried by infinitely many visible cluster masses, a diffuse contribution, or both.

The full target's fixed pure-power normalization, all-real field convergence without subsequences, all Schwartz mixed moments, non-Gaussianity, OS and clustering, separated smooth kernels and full Möbius covariance remain unproved.

## 9. Verification boundary

The proof is analytic. Its new finite ingredients are CT6, CT7, and the packed-grid use of the audited all-real comparison. CT19 is the exact cubic shell count followed by a finite arithmetic sum. No simulation, fitted exponent, numerical value of \(\beta_c\), higher-Ursell monotonicity, or new external source theorem is used.

The complete own fk-shape.md, zero-geometry.md, and magnetic-cluster.md were read as the requested predecessor interface. Their previously passed mathematical reviews and calibration tests were not repeated without a new issue. This new manuscript requires a separate nonauthor review before canonical adoption.
