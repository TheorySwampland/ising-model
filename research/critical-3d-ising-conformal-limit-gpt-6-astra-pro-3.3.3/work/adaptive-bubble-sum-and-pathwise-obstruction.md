# An adaptive bubble sum and an actual pathwise obstruction

Adopted in Ising 3.3.3, batch 54, after the [complete independent review](review-adaptive-bubble-sum-and-pathwise-obstruction.md). The frozen mathematical text is unchanged. [Subsequent peer42 intake](../input/adaptive-bubble-peer42/intake.md) records the substantive VC overlap without claiming priority; it is not retroactively a pre-freeze premise. [Sources and roles](../input/adaptive-bubble-source-audit.md).

Unit **Ising 3.3.3**. Author: current_six_degree_continuation. Date: 2026-10-08 UTC. Author draft for a separate complete non-author review.

**Core judgment.** The seed union bound in the peer's same-source stopping-core theorem can be replaced by a sum of ordinary two-point bubble potentials evaluated successively in the actual induced remainders. This new sum has exactly the original mass mean, and its normalized second-moment budget is equivalent to the original mass budget once the retained original-law mean estimate is used. The missing second-moment estimate is not proved.

A direct deterministic route is ruled out on the actual critical cubic lattice: for every large scale there is a positive-probability event in the original collision-conditioned law on which this adaptive sum is at least \(cR^3\), whereas \(\chi_R\le CR^2\). The event is allowed to be very rare; it does not contradict a susceptibility-scale averaged second moment. The ordinary variance-decrease telescoping argument has an explicit larger-scale bound and does not remove this gap.

## 1. Source law and the new random sum

The complete canonical CK author manuscript, its complete review and its query-response intake were fetched and read at Ising 3.3.2 research commit 5281cc01a33f6b227efb4aa4b03ed82f7fa21659. The initially truncated review output was completed by reading its entire missing middle. Exact identities and actual reading scopes are in the companion source index.

CK6--CK14 prove the following finite disintegration for the ORIGINAL same-source four-occurrence pair-pair law conditioned on all four physical marks joining. Given its full auxiliary stopping record \(\alpha\), let \(H=\mathcal G\setminus F\) be the edge-deleted graph, \(A\) its mandatory connected core, and \(T\) the core with the independently included optional seeds. Conditional on \(\alpha,T\), the original marked component \(K\) is the union of the complete components touching \(T\) in two fresh original vacuum currents on \(H\). This replacement preserves the physical marks and total current, not the two original individual colors. All coincidences, including an all-coincident singleton core, are retained. The original conditioning factor is still \(D_f/(2V_f^2)\).

The construction below uses exactly this conditional kernel. First work on any fixed finite free ferromagnetic graph \(H\), with a fixed finite geometric seed set \(T\) and an arbitrary nonnegative observer \(g\). Let
\[
 \Lambda=\|\operatorname{diag}(\sqrt g)G_H
                         \operatorname{diag}(\sqrt g)\|,\qquad
 B_g^D(t)=\sum_{z\in D}g_zG_D(t,z)^2 .
\]
Order \(T\) deterministically. Begin with \(D_1=H\). At seed \(t_j\), skip it if it was removed earlier; otherwise expose its COMPLETE double-vacuum component in the current induced domain, remove that component and continue with fresh vacuum currents on the true remainder. Let
\[
 X_j=M_g(C_{t_j}^{00}(D_j)),\qquad
 b_j=B_g^{D_j}(t_j),\qquad
 \mathcal A_g=\sum_j b_j,\qquad M_g=\sum_j X_j .                   \tag{AB1}
\]
Both \(X_j,b_j\) are zero at skipped seeds. There are at most \(|T|\) steps. Complete-component factorization, or DS1--DS3, identifies \(M_g\) with the mass of the original union of components touching \(T\). This is a genuine fresh-remainder exploration. No independence is assumed for a random partition merely because a single-time marginal is known.

The sum \(\mathcal A_g\) depends on the revealed residual components as well as on \(\alpha,T\). It is not a function of the initial stopping record alone. All roots and observer coefficients are restricted to the actual descendant domains.

## 2. Exact mean, variance and a one-sided tail

Let \(\mathcal F_{j-1}\) be the complete exploration history before the next component. Singleton switching gives
\(E[X_j\mid\mathcal F_{j-1}]=b_j\).
The original double-vacuum three-visit estimate CK16 and its Gram calculation CK18 give
\[
 E[X_j^2\mid\mathcal F_{j-1}]
       \le 2\Lambda_{g}(D_j)b_j\le2\Lambda b_j.                  \tag{AB2}
\]
The last inequality is ordinary GKS comparison of the nonnegative two-point matrices, followed by their spectral comparison. It assumes no current-event FKG or domain monotonicity for a multihit probability. CK20 also gives \(0\le b_j\le\Lambda\), including a root with \(g_{t_j}=0\).

Thus \(Z=\sum_j(X_j-b_j)=M_g-\mathcal A_g\) is the terminal value of a finite square-integrable martingale. Orthogonality gives
\[
 \boxed{\displaystyle
 E\mathcal A_g=EM_g=\mu,\qquad
 E(M_g-\mathcal A_g)^2
    \le2\Lambda\mu-E\sum_jb_j^2\le2\Lambda\mu.}                 \tag{AB3}
\]
Pathwise GKS also gives
\[
 0\le\mathcal A_g\le S_T:=\sum_{t\in T}B_g^H(t).                 \tag{AB4}
\]
The original seed union bound can overcount one residual component many times; AB1 removes each discovered component once. Equality of the means in AB3 is unavailable for the unscreened \(S_T\).

For \(\Lambda>0\), the elementary inequality
\(e^{-\lambda x}\le1-\lambda x+\lambda^2x^2/2\) for \(x\ge0\),
with \(\lambda=1/(2\Lambda)\), and AB2 imply
\[
 E\exp\left\{\frac{\mathcal A_g}{4\Lambda}
                       -\frac{M_g}{2\Lambda}\right\}\le1,
 \qquad
 P(\mathcal A_g>2M_g+u)\le e^{-u/(4\Lambda)}.                    \tag{AB5}
\]
Indeed the conditional expectation of each exponential increment is at most
\(e^{b_j/(4\Lambda)}(1-b_j/(4\Lambda))\le1\).
No higher current moment or cumulant sign is used. When \(\Lambda=0\), \(g=0\) and all these masses vanish.

A useful check on the scale is available without AB2. Put \(W_g=\sum_zg_z\) and \(\mathcal A_j=\sum_{i\le j}b_i\). Since \(\mathcal A_j\) is known before \(X_j\),
\[
 E[\mathcal A_g^2+\sum_jb_j^2]
   =2E\sum_j\mathcal A_jX_j
   \le2E(\mathcal A_gM_g)\le2W_g\mu.                            \tag{AB6}
\]
This bound is valid but remains at the volume-times-mean scale.

## 3. Composition with the same original stopping law

Condition on each positive-probability \(\alpha,T\) in CK, apply AB1--AB6 there, and then average the independently chosen seeds and the actual original record law. For the unscreened CK potential,
\[
 E_I S_T^2=\overline S_g(\alpha)^2+
 \sum_{u\in U\setminus A}\pi_u(1-\pi_u)B_g^H(u)^2
 \le\overline S_g(\alpha)^2+\Lambda_g(H)\overline S_g(\alpha).
\]
Consequently CK25 implies the new adaptive second-moment budget, but no converse to that comparison is claimed. The new cost has the correct first mean without requiring integrability of the number of seeds.

Here are the details needed to use the construction at the actual critical infinite-volume law, rather than only naming a cylinder limit. Fix \(R\) first, so \(g=f_R\) has finite support. CK supplies total-variation convergence of the full finite original marked-component record and its auxiliary stopping record. For a fixed record atom \(\alpha\), the deleted edge set \(F\) and the sets \(A,U,T\) are finite.

For the vacuum law on \(H=\mathbb Z^3\setminus F\), condition an original double-vacuum pair on both currents being zero on \(F\). The finite-volume conditional law is exactly the edge-deleted law, and
\[
 P^{00}(n_1|_F=n_2|_F=0)\ge e^{-2\beta_c|F|}>0.                 \tag{AB7}
\]
The inequality follows by deleting those couplings in the normalized spin partition functions. The fixed-source complete-record theorem FE applies to the enlarged marked set \(T\cup V(F)\). Its record determines the event in AB7, so record total variation passes after conditioning. Its localized components remain finite. Sequentially removing the finitely many seed components is a measurable function of that complete record, with fresh-complement factorization at every removal; it therefore has the same complete-history passage.

For any fixed such finite history, all further removed vertex sets are finite. The two-point functions on its induced domains converge by the ordinary finite local spin tilt and free exhaustion. The observer support is fixed finite, hence every \(b_j\) converges. The bounds \(M_g\le W_g\) and \(\mathcal A_g\le |T|\Lambda_g(H)\le |T|W_g\) are uniform on the fixed \(\alpha,T\) atom. Therefore AB3--AB6 pass on that atom, with no assumption about the average number of queries or seed vertices. The CK conditional cloud kernel and its original component record have the same finite-volume joint limit, so this is an extension of the same original conditioned law. Averaging its nonnegative conditional bounds is legitimate even before any unbounded seed cost is known integrable.

In particular CK23 supplies a deterministic \(\overline\Lambda_R=C_f\chi_R\) with \(\Lambda_{f_R}(H)\le\overline\Lambda_R\), uniformly over the record's deleted edges. If the retained original same-source mean estimate is used under its stated compact-profile/positive-core hypotheses,
\[
 E_{\widehat Q_R}M_{f_R}\le C_f'\chi_R,                           \tag{AB8}
\]
then AB3 gives
\[
 E\mathcal A_{f_R}=E_{\widehat Q_R}M_{f_R},\qquad
 \|M_{f_R}-\mathcal A_{f_R}\|_2
       \le\sqrt{2C_fC_f'}\,\chi_R .
\]
Thus
\[
 \boxed{\quad
 \sup_R\frac{E\mathcal A_{f_R}^{\,2}}{\chi_R^2}<\infty
 \quad\Longleftrightarrow\quad
 \sup_R\frac{E_{\widehat Q_R}M_{f_R}^{\,2}}{\chi_R^2}<\infty.
 \quad}                                                        \tag{AB9}
\]
This is an equivalence of the remaining budgets under AB8, not a proof of either bound. It follows directly from the triangle inequality for the two \(L^2\) norms. The probability space on the left is the exact ancillary extension just constructed. The same uniform choice \(\overline\Lambda_R\) may replace \(\Lambda\) in AB5 before averaging.

At every fixed \(R\), AB6 proves integrability of the new square even if the seed-count mean is unknown. With AB8 it gives only \(E\mathcal A_{f_R}^2\le C W_R\chi_R\), where \(W_R=\sum_zf_R(z)\asymp R^3\). The ratio \(W_R/\chi_R\) is at least of order \(R\) under the actual infrared upper bound. This is the concrete scale still lost by the immediate bounded-mass argument.

## 4. What the ordinary variance telescoping supplies

For the same actual sequential domains and observer \(f\), set
\[
 V_j=\langle X_f^2\rangle_{D_j},\qquad
 F_j=\langle X_f\sigma_{t_j}\rangle_{D_j},\qquad
 \mathcal P_f=\sum_jF_j^2 .
\]
At a skipped root take \(F_j=0\) and \(V_{j+1}=V_j\).
DS14, or its elementary singleton switching proof, gives exactly
\[
 E[V_j-V_{j+1}\mid\mathcal F_{j-1}]=F_j^2.                       \tag{AB10}
\]
The realized variance losses are nonnegative by GKS and source restriction, and their sum is at most \(V_1\). In particular, with \(c_0=1-e^{-1}\),
\[
 E\exp\{c_0\mathcal P_f/V_1\}\le e \qquad (V_1>0).               \tag{AB11}
\]
To verify this without a martingale theorem citation, use
\(e^{-x}\le1-c_0x\) for \(0\le x\le1\), condition each increment, and multiply the resulting supermartingale factors
\(\exp\{c_0F_j^2/V_1-(V_j-V_{j+1})/V_1\}\).
The telescoped total loss is at most \(V_1\). The zero-variance case is trivial. A deterministic upper bound on \(V_1\), such as the full-graph \(V_{f_R}\), can be used instead.

This controls a real potential budget, but on the full variance scale. A proposed termwise comparison
\(b_j\le C R^{-3}F_j^2\) would convert AB11 to the desired scale when \(V_{f_R}=O(R^3\chi_R)\). It cannot be a uniform finite-domain inequality: on an isolated surviving source root with coefficient bounded below independently of \(R\),
\(b_j=f_R(t_j)\) and \(F_j=f_R(t_j)\). Those are original finite-current values. A statement controlling the problematic descendants under the particular stopping law would need a separate proof. No general trace-to-rank-one comparison removing this local term has been proved. AB10 does not telescope the bubble sum pathwise.

## 5. A positive-probability obstruction on the original critical lattice

This obstruction concerns a deterministic per-record or per-sample bound, not the average in AB9. Let the fixed smooth profile be bounded below by \(\varepsilon>0\) on a box in its positive core. At each sufficiently large \(R\), choose a lattice rectangular box \(Q_R\) inside it, with \(N_R=|Q_R|\ge cR^3\), and a nearest-neighbor Hamiltonian snake path \(P_R\) through all its vertices. Let \(a,b\) be the two distinct endpoints and \(\ell_R=N_R-1\). The four physical occurrences are the allowed tuple \((a,a,a,b)\): the first pair has empty parity boundary and the second has boundary \(\{a,b\}\).

Let \(\mathcal E(Q_R)\) be the finite set of all lattice edges incident to \(Q_R\). In the original two sourced colors prescribe
\[
 n_1|_{\mathcal E(Q_R)}=0,\qquad
 n_2(e)=1\ (e\in P_R),\qquad
 n_2(e)=0\ (e\in\mathcal E(Q_R)\setminus P_R).
\]
Outside that set both currents are unconstrained vacuum currents. This event belongs to \(E_4\), and its original complete marked component is precisely \(P_R\).

For a finite containing free graph, direct original raw weights give its conditional probability
\[
 \frac{2f_R(a)^3f_R(b)}{D_{f_R}}\,
       \beta_c^{\ell_R}
       \left(\frac{Z_0(\mathcal G\setminus\mathcal E(Q_R))}
                    {Z_0(\mathcal G)}\right)^2
 \ \ge\
 \frac{2f_R(a)^3f_R(b)}{D_{f_R}}\,
       \beta_c^{\ell_R}e^{-2\beta_c|\mathcal E(Q_R)|}>0.          \tag{AB12}
\]
Here the numerator and denominator use the same finite graph. Deleting a coupling changes the spin partition factor by at most \(e^{\beta_c}\), which proves the inequality. Fixed-source local current convergence and \(D_{f_R}>0\) pass this positive lower bound to the actual infinite critical law at each fixed \(R\). No uniform-in-\(R\) lower probability is asserted.

In the residue lift, the path carries unit flow from \(a\) to \(b\), with divergence \(-p\) for multiplicities \(p_a=3,p_b=1\); all its other incident residues are zero. For any of the fixed legitimate query orders in CK, the exposed active edges grow as a prefix and suffix of this path. Querying a zero edge changes no charge; querying the next path edge advances one unbalanced frontier. Complete vertexwise charge cancellation occurs only when the two frontiers meet. Therefore the final mandatory core is all of \(Q_R\), with every path edge queried. This argument does not choose the query order after seeing the current.

All queried zero edges are actually empty on AB12, so no optional seed is added. All remaining current edges incident to \(Q_R\) are zero; in the exact CK vacuum replacement, every mandatory seed consequently has a singleton residual component. No original-color identity after replacement is needed for this zero-total-current statement. Along AB1 all these seeds are processed separately, and the diagonal correlation at each surviving root is one. Hence, on this same positive-probability extended original-law event,
\[
 \mathcal A_{f_R}\ge\sum_{z\in Q_R}f_R(z)
       \ge\varepsilon N_R\ge cR^3,\qquad
 \frac{\mathcal A_{f_R}}{\chi_R}\ge c'R.                         \tag{AB13}
\]
The last step uses the retained actual three-dimensional infrared bound \(\chi_R\le CR^2\). Even the initial CK cost has
\(\overline S_{f_R}(\alpha)\ge\sum_{z\in A}f_R(z)\ge cR^3\)
on this record. Thus neither adaptive nor unscreened cost admits a uniform deterministic \(C_f\chi_R\) bound over its actual supported records.

The probability in AB12 can be exponentially small in the box volume and may be harmless to AB9. This obstruction rules out only a proposed pathwise shortcut. It proves no failure of the desired averaged second moment, no negative \(B_f\), and no absence of a non-Gaussian limit.

## 6. Remaining boundary and roles

The gain over the unscreened CK25 quantity is exact component deduplication, a controlled original first mean, and the equivalent adaptive budget AB9. The unresolved estimate is still an average over the original source law. Neither the compensator identities, the ordinary variance telescope nor the rare path event closes that average. The native first-current odd component remains a different object from the total component represented in CK. The original Binder and conformal-limit obligations remain open.

This author read CK's full author/review/intake and reconstructed the finite conditional use and the new adaptive argument. CK's deeper HP, stopping-core and primary-paper audits retain their explicit inherited scope; they are not new full reads here. DS's full author and full review and this unit's FE full author/full review had been read earlier in the same continuation, with their exact identities retained. FE's relevant complete-record and infrared sections were reopened while writing this proof. The original mean bound in AB8 remains a separately adopted input under the stated WX assumptions.

The coordinator proposed checking a variance/potential telescope or a genuine per-record upper bound before freezing a routine compensator reformulation. Sections 4--5 are the resulting checks. This author supplied the adaptive construction, exact estimates, fixed-scale coupling details and original path-event obstruction; these are author contributions, not their own independent review. No numerical search or current truncation was used, and no peer file, frozen prior manuscript, repository object or Forum entry was modified.
