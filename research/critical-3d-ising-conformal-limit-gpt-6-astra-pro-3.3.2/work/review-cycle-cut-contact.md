# Independent review: cycle-cut contact stability

## 0. Decision, independence, and exact scope

**Pass, with the finite and critical scopes kept separate.** I independently read the complete peer proof, its self-review, source record, exact checker and captured output. I reconstructed the normalizers, the deletion moment estimate, the DSS clipping argument and the critical feedback-deletion obstruction. The peer self-review is an object audited here, not a premise of this decision.

The peer input is the five-file snapshot at commit
`e9edc94d1622c33f8b807ad1bb9c20044298184e`.
Its main proof is blob `5ba1f810e458f993db2adbcf5912632229d13fc5`.
All five local files were independently checked against their Git blob hashes. The retained forest and field-curvature dependencies were read in full; the latter and the checker oracle were retrieved at the exact older commit named by the peer source. Detailed hashes and read scopes are in the companion source record.

The useful theorem is a finite common-source comparison with a genuine free-deletion error. It does **not** supply a small deletion cost on a critical cubic source region. Indeed the same work proves that every deterministic vertex deletion making such a region a forest has an actual hitting cost bounded away from zero. Section 8 below extends that obstruction to this unit's Gaussian source and every sufficiently large real scale. No fixed-amplitude convergence, all-scale Binder lower bound, or full field-law uniqueness follows.

All statements below concern finite free, zero-field, pair ferromagnets with finite nonnegative couplings until the explicit fixed-scale outer-volume passage. Sources are nonnegative, and repeated ordered source marks are retained.

## 1. Source law and the surviving variance

Write
\[
 M=\sum_x w_x\sigma_x,\quad V=\langle M^2\rangle>0,\quad
 F_z=\langle \sigma_z M\rangle,\quad
 \delta=\frac{3V^2-\langle M^4\rangle}{2V^2}.
\]
The original source-pair law is \(w_aw_bG_H(a,b)/V\). Given the ordered pair \((a,b)\), take a sourced current and one independent sourceless current; retain the complete rooted component record, including both marks, its vertex set, and both integer currents on all internal edges. The root is retained when \(a=b\), even if its component is a singleton. Denote this record law by \(\mathcal A_H\). Two independent such records meet with probability \(\Theta_H\).

Let \(S\) be deterministic, \(D=H\setminus S\) the free induced model and the remaining source \(w|_D\). Set
\[
 s=\frac{V_D}{V},\qquad \ell=1-s,\qquad
 h=\mathcal A_H(K\cap S\ne\varnothing),\qquad
 b=\min\left\{1,\sum_{z\in S}\frac{F_z^2}{V}\right\}.
 \tag{CC1}
\]
GKS gives \(0\le V_D\le V\). These are free induced-model variances, not conditional variances under pinned spins.

For a feasible full record \(R\) on \(T\subset D\), let \(I_w(R)\) be its internal integer-current weight times its two source weights. With the **current** vacuum partition function
\[
 Z_U=\sum_{\partial n=\varnothing}w(n)
     =2^{-|U|}Z_U^{\mathrm{spin}},
\]
direct exterior summation gives
\[
 \mathcal A_H(R)=\frac{I_w(R)}{V}
       \left(\frac{Z_{H\setminus T}}{Z_H}\right)^2,\qquad
 \mathcal A_D(R)=\frac{I_w(R)}{V_D}
       \left(\frac{Z_{D\setminus T}}{Z_D}\right)^2.
 \tag{CC2}
\]
The pair correlation in the mark law cancels the sourced-current partition denominator. Both exterior currents are sourceless. All crossing edges have zero current. This calculation keeps the complete integer record; it is stronger than a comparison of component vertex sets alone.

The current partition function is log-supermodular under vertex inclusion. A convenient finite proof inserts one vertex:
\[
 \frac{Z_{U\cup\{v\}}}{Z_U}
 =\left\langle\cosh\!\left(\sum_{x\in U}K_{vx}\sigma_x\right)\right\rangle_U
 =\prod_{x\in U}\cosh K_{vx}
   \sum_{\substack{A\subset U\\|A|\ {\rm even}}}
      \left(\prod_{x\in A}\tanh K_{vx}\right)\langle\sigma_A\rangle_U.
\]
Adding vertices and ferromagnetic edges increases each pre-existing term by GKS; new terms are nonnegative and new cosh factors are at least one. Iteration yields
\[
 Z_{H\setminus T}Z_D\le Z_H Z_{D\setminus T}.
\]
Consequently
\[
 \mathcal A_H(R)\le s\,\mathcal A_D(R),\qquad T\subset D.
 \tag{CC3}
\]
Summing gives \(1-h\le s\), hence \(\ell\le h\). In the common record space \(\mathcal A_H-\mathcal A_D\) is nonpositive on records contained in \(D\), and all its positive mass, of total \(h\), lies outside. Under the probability-distance convention \(\sup_E|\mu(E)-\nu(E)|\),
\[
 \|\mathcal A_H-\mathcal A_D\|_{\rm TV}=h.
 \tag{CC4}
\]
For two independent records the probability that at least one hits \(S\) is exactly \(2h-h^2\). Applying (CC3) to both records on the complementary event gives
\[
 \Theta_H\le 2h-h^2+s^2\Theta_D.
 \tag{CC5}
\]
Thus the factor is \(s\) for **one** record and \(s^2\) for **two** records. Replacing the first by \(s^2\) is false even on a single edge.

If \(V_D=0\), every positive source weight lies in \(S\), since the diagonal contribution is \(\sum_{x\in D}w_x^2\). Then \(\ell=h=1\). A cemetery law may be used for \(\mathcal A_D\), with \(s^2\Theta_D=s^2\delta_D=0\). No division by zero is needed.

The finite one-visit switching identity is
\[
 \mathbb P^{ab,\varnothing}_H(z\leftrightarrow a)
       =\frac{G_H(a,z)G_H(z,b)}{G_H(a,b)}.
\]
Averaging the original mark law gives \(\mathcal A_H(z\in K)=F_z^2/V\), including repeated marks; the union bound completes
\[
 0\le\ell\le h\le b\le1.
 \tag{CC6}
\]

## 2. Genuine free-deletion fourth-moment estimate

Use the finite Edwards–Sokal expansion with \(p_e=1-e^{-2K_e}\) and cluster weight 2. The usual one-edge conditional opening probabilities are \(p_e\) when its endpoints are already connected and \(p_e/[p_e+2(1-p_e)]\) otherwise. Shared-uniform heat-bath updates therefore couple the full model and the model with every edge touching \(S\) forced closed so that \(\omega_D\subset\omega_H\). Give vertices in \(S\) source weight zero in the latter; their isolated cluster factors are constants, leaving exactly the free law on \(D\).

For each full cluster of source mass \(a\), let the surviving subcluster masses be \(b_1,b_2,\ldots\). They are nonnegative and \(\sum b_j\le a\). Define
\[
 Q_H=\sum a^2,\quad Q_D=\sum b_j^2,\quad R=Q_H-Q_D\ge0.
\]
Conditional independent cluster signs give
\[
 \mathbb E Q_H=V,\qquad \mathbb E Q_D=V_D,\qquad
 \mathbb E R=\ell V,\qquad
 m_4=3Q^2-2\sum a^4.
 \tag{CC7}
\]
Merging two nonnegative masses increases every even moment: coefficientwise,
\(\cosh(t(a+b))-\cosh(ta)\cosh(tb)=\sinh(ta)\sinh(tb)\ge0\).
Adding a nonnegative mass has the same property. Also
\(\sum a^4\ge\sum b_j^4\). These facts show, for each coupled pair of partitions,
\[
 0\le m_{4,H}-m_{4,D}
 \le3(Q_H^2-Q_D^2)\le6Q_H R.
 \tag{CC8}
\]
This compares conditional expectations over signs; no incompatible pathwise coupling of independent sign assignments is asserted.

Here is a self-contained route to the moment bound needed for the entropy step. Ordinary finite-current switching yields, for any even labelled tuple,
\[
 \langle\sigma_{x_1}\cdots\sigma_{x_{2j}}\rangle
 \le\sum_{k=2}^{2j}G(x_1,x_k)
       \left\langle\prod_{i\ne1,k}\sigma_{x_i}\right\rangle.
\]
If \(x_1\) is repeated, the term pairing equal marks already equals the left side. Otherwise its sourced-current component contains another odd source; take a union bound and switch that pair to the other current. This proves the inequality also with repeated labels and zero couplings. Iteration, followed by nonnegative source summation, gives
\[
 \mathbb E M^{2j}\le(2j-1)!!\,V^j.
\]
Conditional Jensen then yields \(\mathbb E Q_H^j\le\mathbb E M^{2j}\). With \(X=Q_H/V\),
\[
 \mathbb E e^{tX}\le(1-2t)^{-1/2},\qquad
 \mathbb E Xe^{tX}\le(1-2t)^{-3/2},\quad 0\le t<1/2.
 \tag{CC9}
\]
The second inequality follows by the coefficient series and the moment bound at \(j+1\), not by differentiating an inequality of functions.

Put \(Y=R/V\); then \(0\le Y\le X\) and \(\mathbb EY=\ell\). For \(\ell>0\), Jensen under the probability density \(Y/\ell\) and (CC9) at \(t=1/4\) give
\[
 \exp\!\left(\frac{\mathbb E XY}{4\ell}\right)
 \le\frac{\mathbb E[Ye^{X/4}]}{\ell}
 \le\frac{2\sqrt2}{\ell}<\frac3\ell.
\]
Thus, with \(\Psi(u)=u\log(3/u)\) for \(u>0\) and \(\Psi(0)=0\),
\[
 0\le\langle M_H^4\rangle-\langle M_D^4\rangle
 \le24V^2\Psi(\ell).
 \tag{CC10}
\]
For \(\ell=0\), \(R=0\) almost surely proves the same conclusion directly.

Subtract the **unnormalized** fourth defects before dividing:
\[
 2V_D^2\delta_D-2V^2\delta_H
 =-3(V^2-V_D^2)
   +\langle M_H^4\rangle-\langle M_D^4\rangle
 \le24V^2\Psi(\ell).
\]
Therefore
\[
 s^2\delta_D\le\delta_H+12\Psi(\ell).
 \tag{CC11}
\]
The constants \(24\), \(12\), and the retained factor \(s^2\) are consistent. A comparison of \(V_D\)-normalized fourth moments without this factor would lose the useful cancellation.

## 3. Forest input and physical-to-augmented contact

The retained finite common-source forest proof was read in full. If \(t_e=\tanh K_e\), removing a tree edge splits the source responses at its two ends into \(a_e,b_e\ge0\). Its exact identities are
\[
 \delta V^2
 =\sum_xw_xF_x^3+
   \sum_e t_e(1-t_e^2)a_eb_e(a_e^2+b_e^2),
\]
\[
 (\Theta-\delta)V^2
 =2\sum_e t_e^2(1-t_e^2)a_e^2b_e^2.
 \tag{CC12}
\]
The first follows by the two-state tree recursion for spin cumulants; the second by the current corridor parity classification, retaining zero-length corridors and repeated marks. Their positive remainder is immediate: for \(\tau=\max(\{0\}\cup\{t_e:e\in E\})\),
\[
 [(1+\tau)\delta-\Theta]V^2
 =\tau\sum_xw_xF_x^3+
 \sum_e t_e(1-t_e^2)a_eb_e
  [\tau(a_e-b_e)^2+2(\tau-t_e)a_eb_e]\ge0.
\]
Hence \(\Theta_D\le2\delta_D\) on every finite forest (isolated vertices included). This theorem is used only after the deletion has removed all positive-coupling cycles.

For general finite graphs the lower bound \(\delta_H\le\Theta_H\) uses the physical four-current identity together with the finite disentangling inequality of Aizenman–Duminil-Copin, Corollary A.2, (A.4). The original physical contact is in the sum of the two sourced currents; it is not pathwise the contact of two separately augmented components. A.4 first replaces one sourced partner by an independent vacuum for the first component; adding a second independent vacuum to the other component then increases the event pathwise. Averaging uses the original four \(G\)-weighted marks. This is the valid direction.

Combining (CC5), (CC11) and (CC12) gives
\[
 \delta_H\le\Theta_H\le
 \min\{1,\;2\delta_H+2h-h^2+24\Psi(\ell)\}.
 \tag{CC13}
\]
Since both \(2u-u^2\) and \(\Psi(u)\) are increasing on \([0,1]\), (CC6) gives the advertised estimate with \(h,\ell\) both replaced by \(b\).

## 4. DSS clipping, including the hidden site

The exact primary theorem used here is DSS Corollary 1.3 for arbitrary real external fields on a finite ferromagnet:
\[
 \operatorname{Cov}_g(\sigma_a,\sigma_b)\le G_0(a,b).
 \tag{CC14}
\]
I re-read its complete proof route: Theorem 1.1 is proved by induction on vertex count and the support of the nonnegative field increment; the common effective field in Lemma 2.1 is obtained from a two-fraction inequality, rather than by assuming simultaneous equality of two mixture decompositions. Its infinitesimal increment gives (CC14). Infinite pins are limits of finite fields. No high-temperature mixing theorem is used at criticality.

For every fixed \(a,b\), the scalar function in (CC14) has a global maximum at \(g=0\). Its negative Hessian is therefore positive semidefinite in arbitrary signed field directions. Contracting the fixed \(a,b\) legs with \(w_aw_b\ge0\) yields the matrix
\[
 T_{ij}=-\kappa_4(\sigma_i,\sigma_j,M,M)\succeq0.
\]
Write \(D_z=-\kappa_4(\sigma_z,M,M,M)\). Direct repeated-spin algebra gives
\[
 T_{zz}=2F_z^2,\qquad w^\mathsf TTw=2\delta V^2,\qquad
 (Tw)_z=D_z,
\]
so
\[
 D_z^2\le4F_z^2\delta V^2.
 \tag{CC15}
\]
Pinning \(\sigma_z=+1\) creates nonnegative fields on the remaining graph. The pinned GHS inequality, which also follows from the retained DSS ghost-matrix argument, gives
\[
 0\ge\kappa_{3,+}(M)=-D_z+2F_z^3.
\]
Indeed \(\mathbb E_+M=F_z\), \(\mathbb E_+M^2=V\), and
\(\mathbb E_+M^3=\mathbb E[\sigma_zM^3]\), so this identity requires no approximation. As \(F_z\ge0\), (CC15) gives, including \(F_z=0\),
\[
 F_z^4\le\delta V^2,\qquad
 \frac{F_z^2}{V}\le\sqrt\delta.
 \tag{CC16}
\]
This holds even when \(w_z=0\); ignoring source-free hidden vertices would be an error. For a deterministic feedback set with \(|S|\le k\), one obtains \(b\le\min(1,k\sqrt\delta)\). Together with (CC13) this is a uniform vanishing contact modulus for fixed \(k\), or for sequences with \(k_N\sqrt{\delta_N}\to0\).

The DSS argument concerns magnetic fields. It is not a covariance Loewner order under deletion or under varying edge couplings. The moment transport in Section 2 is supplied independently by FK partitions.

The star check is consistent with this limitation. With zero source at the centre, source 1 on \(n\) leaves, and common edge \(t\),
\[
 V=n+n(n-1)t^2,\quad F_o=nt,
\]
\[
 \delta V^2=n+4n(n-1)t^2+n(n-1)(n^2+n-3)t^4.
\]
Putting \(n=m^6,t=m^{-4}\) gives
\((F_o^2/V)^2/\delta\to1\). This demonstrates sharpness of the hidden-site \(\sqrt\delta\) budget; the star already is a forest, so it establishes neither optimality of the full deletion modulus nor a critical-lattice counterexample.

## 5. Primary current proof audit and a harmless printed label error

The finite proofs of ADC Lemma A.1, Corollary A.2 and Proposition A.3 were checked directly. A.1 follows by summing exterior integer currents conditional on the complete rooted cluster record; GKS bounds the residual-domain correlation ratio by one. A.2 then expands a no-contact event, enlarges the removed cluster by an independent vacuum, and applies A.1 again. No current-support FKG order is available or used.

For the optional two-visit route, A.3 gives exactly a two-step chain. Its printed proof (A.14)–(A.16) contains inconsistent vertex names \(0y\), \(0x\) after (A.13), whose actual source pairs are \(0u\) and \(ux\). The intended finite proof is directly recovered as follows. Let \(E=\{u\not\leftrightarrow v\}\), \(C=C(v)\), and
\[
 r(C)=G_{H\setminus C}(u,x)/G_H(u,x).
\]
On \(E\), neither source of a \(ux\) current is in \(C\). Exterior summation gives
\[
 P^{0u,0}(E)-P^{0u,ux}(E)
 =E^{0u,0}[1_E(1-r(C))].
\]
The integrand is nonnegative and depends only on the cluster record; applying A.1 to remove the \(0u\) sources bounds it above by
\[
 E^{0,0}[1_E(1-r(C))]
 =P^{0,0}(E)-P^{0,ux}(E).
\]
Rearrangement gives (A.13). Switching once at \(u\), then using the two one-visit identities, gives (A.11). This repairs the labels without strengthening the theorem. No \(k>2\) visiting chain is adopted.

The critical argument below can use only the first mark, so the two-visit estimate is not a necessary input to its conclusion.

## 6. Actual critical cubic feedback deletion

For the prescribed critical free state on \(\mathbb Z^3\), take a fixed \(f\ge0\), nonzero, smooth and compactly supported, and \(w_N(x)=f(x/N)\). Choose a source-scale cube \(I_N\) inside a strictly larger region where \(f\) is bounded below. Let
\(\chi_N=\sum_{|x|_\infty\le N}G(x)\), with immaterial integer rounding.

The fixed-ratio susceptibility comparison from ADC Theorem 5.6, (5.24), applies at \(\beta_c\) in \(d>2\). Its hypotheses and complete proof were audited in this unit before this review. It yields the source estimates
\[
 V_N\asymp N^3\chi_N,\qquad
 F_N(x)\asymp\chi_N\quad(x\in I_N).
 \tag{CC17}
\]
These are fixed-ratio comparisons, not regular variation or a claimed susceptibility exponent.

Fix \(N\) first and let a genuine free outer box \(H_R\) exhaust the lattice. The source is finitely supported, so all finitely many needed spin correlations converge to the free critical state. There is an \(R_0(N,f)\) such that, uniformly for \(x\in I_N\) and \(R\ge R_0\),
\[
 \mathcal A_{N,R}(a=x)
 =\frac{w_N(x)F_{N,R}(x)}{V_{N,R}}\ge\frac{c_f}{N^3}.
 \tag{CC18}
\]
This threshold does not depend on the subset of vertices later selected. Since the rooted component contains its first mark, for **every** deterministic \(T\subset I_N\),
\[
 h_{N,R}(T)\ge
 \mathcal A_{N,R}(a\in T)\ge c_f|T|/N^3.
 \tag{CC19}
\]
This is an actual event lower bound, not a lower bound on its union upper bound.

There are at least \(cN^3\) vertex-disjoint unit square plaquettes in \(I_N\): use alternating coordinate pairs in each horizontal layer. Every vertex set \(S\) whose deletion makes the induced positive-edge graph of \(I_N\) a forest must contain a vertex of each such square. Hence
\[
 |S\cap I_N|\ge cN^3,\qquad
 h_{N,R}(S)\ge c_f'>0.
 \tag{CC20}
\]
The constants are uniform for all sufficiently large source scales and all deterministic cuts satisfying the geometric condition. Taking an infimum over such cuts before the fixed-\(N\) outer-volume liminf is legitimate because (CC18) was simultaneous for the finite plateau. The cut may depend on \(N,R\), but not on the sampled currents. No infinite-current total-variation convergence is asserted.

Thus deterministic induced-forest deletion cannot make the error in (CC13) vanish on this cubic source region. It does not prove that \(\Theta_N\) or \(\delta_N\) is bounded below: the event in (CC20) concerns one component visiting a dense deleted set.

## 7. What the finite computation establishes

I read both checker files completely and verified the SHA256 of the imported oracle against the hard-coded pin. I also verified the captured output's checker hash and the five-file Git blob manifest. I did not rerun the checker: all relevant mathematical issues above were resolved analytically, and the requested new work has no remaining numerical gate.

The existing output reports seven graphs, 188 deletions, 818 inside-component comparisons, 168 forest cuts, 330 FK masks, and 1,790 sign-partition refinement/source-deletion comparisons. Those are the peer's recorded execution results, not a new execution by this reviewer.

The oracle sums all integer current multiplicities exactly through zero/positive-even/odd classes, uses exact integer OR convolution, and checks partitions against independent spin enumeration. It does not impose a finite current-count cutoff. The deletion checker keeps the original source weights and compares the actual free deleted model; its logarithm lower bounds are rational positive-term series, so passing their stronger inequalities is valid.

One coverage distinction matters: the deletion checker compresses records to component vertex sets for the inequalities labelled “inside-record.” It does **not** enumerate every full internal integer-current record with both marks. The analytic exterior factorization (CC2)–(CC3), not that compressed finite check, proves the full-record assertion. The published source metadata calls these “inside-component comparisons,” which is accurate. No mathematical repair is required.

The output also includes useful negative guards: the false one-record \(s^2\) factor fails; free deletion differs from conditional variance; exact star substitutions illustrate the clipping order. None certifies an infinite-volume scaling statement.

## 8. Additional deduction here: Gaussian source, all real scales

The cubic obstruction extends to this unit's source
\[
 w_N(x)=e^{-|x|^2/(2N^2)},\qquad N\in[1,\infty),
\]
without an integer-scale restriction. Choose \(I_N=\Lambda_{\lfloor\alpha N\rfloor}\) for a fixed \(\alpha>0\). The retained Gaussian/susceptibility estimates imply
\[
 V_N\asymp N^3\chi_N,\qquad
 F_N(x)\asymp\chi_N\quad(x\in I_N),
\]
uniformly for all sufficiently large real \(N\). For clarity these can be reconstructed directly: the lower bound uses a ball of radius comparable to \(N\) where the Gaussian has a positive lower bound; the upper bound splits into dyadic shells, uses the at-most-quadratic fixed-ratio susceptibility growth, and sums the Gaussian tail. The variance is treated by the same shell argument or the retained Gaussian convolution identity. None requires a pure power for \(\chi_N\).

At fixed real \(N\), truncate the source to the finite free outer box. The full Gaussian source is in \(\ell^1(\mathbb Z^3)\), and \(|G|\le1\), so dominated summation proves \(V_{N,R}\to V_N\) and \(F_{N,R}(x)\to F_N(x)\) for each of the finitely many \(x\in I_N\). Thus (CC18)–(CC20) apply with a threshold \(R_0(N,\alpha)\), uniformly over all deterministic subsets of \(I_N\). The plaquette packing count remains \(cN^3\) for every sufficiently large real \(N\), despite the floor.

This is a simple new extension of the peer's integer compact-source formulation, not a new non-Gaussian anchor. It specifically closes a possible loophole in applying deterministic forest deletion to the present all-real Gaussian normalization program.

## 9. Consequences for the original objective

The finite transport theorem is adopted at its exact scope. It supplies a controlled comparison on graphs admitting a feedback set with small actual source cost \(b\), and the sharper form retains separate \(h\) and \(\ell\). The bounded-feedback-count corollary is also valid.

For the actual critical cubic problem, the proof supplies a genuine obstruction to obtaining such a comparison by deterministic forest deletion across a positive source-scale region. It does not furnish a contracting scale transition, regular variation, a Cauchy primitive for the effective exponent, or uniqueness of the full normalized field law. The additional all-real Gaussian extension has the same negative route-specific scope. The fixed pure-power amplitude and full-sequence targets remain open in this batch.

### Primary and retained references

- M. Aizenman and H. Duminil-Copin, *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi_4^4\) models*, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4): finite switching; Appendix A.1, Lemma A.1 and Corollary A.2; Proposition A.3; Theorem 5.6, (5.24). The general finite identities and the \(d>2\) susceptibility estimate are the adopted parts.
- J. Ding, J. Song and R. Sun, *A New Correlation Inequality for Ising models with external fields*, [arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3): Theorem 1.1, Lemma 2.1 with its complete induction proof, and Corollary 1.3 with its differentiation proof.
- Peer `work/common-source-forest-comparison.md`, blob `7f1034b2afd02738a1ad17dc2dfb6188e376d987`, retained read-only copy; exact finite forest comparison.
- Peer `work/field-curvature-and-pinning-budget.md`, blob `1a6895ed4bce411138b7625a74f3c589c77fe08c`, fetched read-only at its pinned commit; the necessary DSS Hessian, ghost and pinning algebra independently reconstructed above.
- Own `work/fourth-cumulant-matrix-and-field-comparison.md`, `work/gaussian-radius-memory.md`, `work/gaussian-radius-positive-moments.md`, and their relevant complete reviews: retained finite DSS and all-real Gaussian/susceptibility inputs. No review label substitutes for the checked proof.

