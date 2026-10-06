# Cycle-cut stability of common-source contact and its critical-lattice obstruction

Ising 3.3.1. Research date: 2026-10-07. Read baseline: `a2348651e1403e2863734533c96b49d9e2af8236`. Original obligation investigated: O3. The prescribed non-Gaussian conformal-limit proposition remains unresolved.

The preceding common-source theorem applies to forests. This note extends a vanishing contact comparison to arbitrary finite ferromagnets whose cycles can be intercepted at small ORIGINAL source occupation cost. The graph can have overlapping cycles and need not be series-parallel. A new variance-loss fourth-moment estimate and the surviving-variance factor in the exact current record comparison avoid both a source-volume penalty and a small-denominator problem. In particular a uniformly bounded feedback vertex number gives a uniform vanishing modulus.

The same analysis also proves an obstruction in the actual critical cubic lattice: any deterministic vertex deletion that makes a macroscopic positive-source cube acyclic is hit by the original augmented source component with probability bounded away from zero, at every sufficiently large source scale. Thus this finite-topology theorem does not justify replacing a critical box by a forest with vanishing error. The nonzero hitting statement does not assert a positive physical fourth defect.

[Source record](../input/sources/cycle-cut-contact-stability.json) | [Exact checker](../checks/check_cycle_cut_contact.py) | [Self-review](review-cycle-cut-contact-stability.md)

## 1. Model and theorem

Let H be a finite free zero-field pair Ising ferromagnet with arbitrary finite nonnegative couplings. Fix w>=0, w nonzero, and write

\[
 M_H=\sum_xw_x\sigma_x,\quad V=E_HM_H^2,\quad F_z=E_H[M_H\sigma_z],\quad
 \delta_H=\frac{3V^2-E_HM_H^4}{2V^2}.
 \tag{1}
\]

The original common-source pair law is w_a w_b G_H(a,b)/V. A sampled augmented component consists of an ab-sourced current and an independent sourceless current, both on H, with a retained root at a. Let A_H denote its complete marked-component record law and Theta_H the probability that TWO independent such components intersect. Four independent currents are used for Theta_H. The physical two-sourced-current meeting probability is delta_H. Repeated source marks remain present, and infeasible pairs have zero mass.

Choose a DETERMINISTIC vertex set S and let D=H\S be the free induced graph. Its source is the restriction w|D, without any further normalization of its coefficients. Put

\[
 V_D=E_DM_D^2,\qquad s=V_D/V,\qquad \ell=1-s,\qquad
 h=A_H(K\cap S\ne\varnothing),\qquad
 b=\min\left\{1,\sum_{z\in S}\frac{F_z^2}{V}\right\}.
 \tag{2}
\]

For V_D>0 define delta_D and Theta_D with their own true V_D. For V_D=0, expressions s^2 delta_D and s^2 Theta_D are defined to be zero; the deleted record is one cemetery state and has zero occupation.

Define Psi(x)=x log(3/x) for x>0, Psi(0)=0. It is continuous at zero and increasing on [0,1].

**Theorem 1 (finite deletion transfer).** For arbitrary S, not necessarily a cycle cut,

\[
 0\le\ell\le h\le b\le1,
 \tag{3}
\]
\[
 \boxed{\Theta_H\le 2h-h^2+s^2\Theta_D,\qquad
 s^2\delta_D\le\delta_H+12\Psi(\ell).}
 \tag{4}
\]

If removing S and all its incident edges leaves a forest after zero couplings are omitted, the preceding common-source forest theorem gives

\[
 \boxed{\delta_H\le\Theta_H\le
 \min\{1,\ 2\delta_H+2h-h^2+24\Psi(\ell)\}
 \le\min\{1,\ 2\delta_H+2b-b^2+24\Psi(b)\}.}
 \tag{5}
\]

All quantities h,b,ell in this display refer to the ORIGINAL graph or to an explicitly specified free deletion. The cut may be chosen using H,w and their deterministic correlations; it must not be chosen after observing the sampled current.

**Corollary 2 (bounded cycle core).** If H has a feedback vertex set of size at most k, put r=min{1,k sqrt(delta_H)}. Then

\[
 \boxed{\Theta_H\le
 \min\{1,\ 2\delta_H+2r-r^2+24r\log(3/r)\}.}
 \tag{6}
\]

The last term is zero at r=0. This is uniform in graph size, degree, coupling strength and source shape. Hence, on every sequence with bounded feedback vertex number, delta_N tends to zero if and only if Theta_N tends to zero. More generally delta_N->0 and k_N sqrt(delta_N)->0 suffice for Theta_N->0. The bound is logarithmic times sqrt(delta) at fixed nonzero k, not a proved linear cyclic comparison. It is not claimed optimal.

Theorem 1 itself needs no Ding--Song--Sun (DSS) input. DSS is used only to convert the explicit source cost in (2) into the cardinality bound (6).

## 2. Full current records retain the variance factor

Use current partitions Z_U=sum_(partial n=empty) product_e K_e^(n_e)/n_e!. They include all cosh factors. GKS implies that Z_U is log-supermodular as a function of its vertex set. A direct proof is to add a vertex v: the ratio is

\[
 \frac{Z_{U\cup\{v\}}}{Z_U}
 =E_U\cosh\!\left(\sum_{x\in U}K_{vx}\sigma_x\right)
 =\prod_{x\in U}\cosh K_{vx}
   \sum_{A\subset U,\ |A|\ {\rm even}}
       \prod_{x\in A}\tanh K_{vx}\ E_U\sigma_A.
 \tag{7}
\]

Every coefficient is nonnegative. Enlarging U increases old even correlations by GKS and adds nonnegative terms and cosh factors. The vertex insertion ratio is therefore increasing. Iteration gives the stated log-supermodularity.

A complete augmented record R retains ordered marks a,b, its full component T, and both internal integer currents. All crossing counts out of T are zero in both currents. Let I_w(R) be the raw internal current weight times w_a w_b. For T contained in D,

\[
 A_H(R)=\frac{I_w(R)}{V}\left(\frac{Z_{H\setminus T}}{Z_H}\right)^2,
 \qquad
 A_D(R)=\frac{I_w(R)}{V_D}\left(\frac{Z_{D\setminus T}}{Z_D}\right)^2.
 \tag{8}
\]

The G(a,b) in the source-pair probability has canceled its sourced-current denominator. Disjoint S,T and (7) show that the H partition ratio is no larger than the D ratio. Consequently the submeasure inequality is

\[
 \boxed{ A_H(R)\le s A_D(R)\quad(T\subset D).}             \tag{9}
\]

This is not an arbitrary support stochastic-order statement. It follows from full-record factorization, and includes isolated marked vertices and repeated labels. It immediately implies 1-h<=s, hence ell<=h. Since A_D has no escaping records, it also yields ||A_H-A_D||_TV=h with the cemetery convention at V_D=0. Here probability TV is the supremum over events.

For TWO independent A_H records, the probability that at least one hits S is exactly 2h-h^2. On the event both avoid S, their product submeasure is bounded by s^2 A_D tensor A_D, by (9). Restrict to the contact event. This proves the first inequality in (4). Retaining s^2 rather than discarding it is important: it will cancel the deleted fourth-defect denominator. The one-record factor is s, not s^2.

The one-visit switching identity, summed over the ORIGINAL source law, is A_H(z in K)=F_z^2/V. Union bounding the sites of S proves h<=b. If V_D=0 every source mark lies in S, so h=ell=1 and all claims have their stated zero-source interpretation.

## 3. A fourth-moment deletion estimate without a volume penalty

We prove, on every finite graph and for every S,

\[
 \boxed{0\le E_HM_H^4-E_DM_D^4
       \le24V^2\ell\log(3/\ell).}                         \tag{10}
\]

This compares genuine free induced-graph spin laws. It does not identify deletion with Gaussian conditioning or with masking the original covariance.

### 3.1 Nested FK geometry

The finite Edwards--Sokal expansion represents Ising spins by independent fair signs on free FK clusters, with edge parameter p_e=1-exp(-2K_e) and cluster weight two. It follows directly by expanding the product of the edge factors and summing compatible signs.

Couple the FK model on H with the one having every edge incident to S forced closed. Keep all original vertices but assign source weight zero on S in the second observable. The open-edge conditional probability is p_e if the endpoints are otherwise connected, and p_e/[p_e+2(1-p_e)] otherwise. These probabilities are increasing in connectivity and p_e. Common-uniform finite heat-bath updates, followed by a stationary limit, therefore give a nested coupling omega_D subset omega_H. Zero parameters cause no difficulty: those edges stay closed. On D the second marginal is exactly free FK, because the extra isolated vertices contribute only a constant cluster factor.

For each full H cluster let a be its total original w mass; its D subclusters have nonnegative restricted masses b_j with sum_j b_j<=a. Define

\[
 Q_H=\sum_{\text{H cluster}}a^2,\qquad
 Q_D=\sum_{\text{D cluster}}b^2,\qquad R=Q_H-Q_D\ge0.
 \tag{11}
\]

The marginals give E Q_H=V, E Q_D=V_D and E R=ell V. This Q is an FK quadratic cluster mass, not the current record law A_H.

For independent cluster signs, the conditional fourth moment is 3Q^2-2 sum a^4. Removing source mass or splitting a cluster cannot increase an even Rademacher moment: adding a positive independent mass multiplies the mgf by cosh, and merging masses a,b replaces cosh(ta)cosh(tb) by cosh(t(a+b)), whose difference is sinh(ta)sinh(tb) with nonnegative coefficients. Also sum_H a^4>=sum_D b^4. Therefore the two conditional fourth moments obey

\[
 0\le m_{4,H}-m_{4,D}
 \le3(Q_H^2-Q_D^2)\le6Q_H R.                             \tag{12}
\]

We compare these conditional expectations, not a fictitious simultaneously independent choice of all H and D cluster signs.

### 3.2 Exponential control of the quadratic mass

Ordinary finite Ising Wick domination for a nonnegative source says E M_H^(2j)<=(2j-1)!! V^j. One finite derivation is the switching recursion that pairs the first labeled occurrence with an occurrence in its total-current component; summing possible partners and inducting gives the Wick upper sum, including repetitions. This is the ordinary upper hierarchy, NOT the previously rejected quantitative moment-deficit formula.

Conditional Jensen for M_H^2 gives E Q_H^j<=E M_H^(2j). Thus for X=Q_H/V,

\[
 E e^{tX}\le(1-2t)^{-1/2},\qquad
 E[X e^{tX}]\le(1-2t)^{-3/2}\quad(0\le t<1/2).
 \tag{13}
\]

The derivative bound is obtained termwise from the nonnegative moment series, not by differentiating a pointwise inequality. In particular E[X e^(X/4)]<=2sqrt(2)<3.

Set Y=R/V, so 0<=Y<=X and E Y=ell. When ell>0, Jensen under the probability measure with density Y/ell gives

\[
 \exp\left(\frac{E[XY]}{4\ell}\right)
 \le\frac{E[Y e^{X/4}]}{\ell}\le\frac3\ell,
 \qquad E[XY]\le4\ell\log(3/\ell).                       \tag{14}
\]

If ell=0 then Y=0 almost surely and the conclusion is zero. Averaging (12) and using (14) proves (10). No factor involving sum w or the number of observed vertices occurs.

Finally,

\[
 2V_D^2\delta_D-2V^2\delta_H
 =-3(V^2-V_D^2)+(E_HM_H^4-E_DM_D^4)
 \le24V^2\Psi(\ell),                                    \tag{15}
\]

including V_D=0 by the unnormalized convention. This proves the second part of (4). If D is a forest, Theta_D<=2delta_D is the preceding common-source theorem. Substituting in (4) proves (5); Psi is increasing because log(3/x)-1>0 on [0,1]. The lower inequality delta_H<=Theta_H is the usual finite current disentangling comparison, not a reversed inequality asserted here.

## 4. Convert the source cost to a feedback vertex count

The original hidden-site bound is

\[
 \boxed{F_z^4\le\delta_H V^2\quad\text{for every vertex }z.} \tag{16}
\]

It was previously derived in this unit from DSS. The needed derivation is recalled to fix its scope. DSS Corollary 1.3 states that Cov_g(sigma_a,sigma_b)<=G_H(a,b) for every signed magnetic field g on a finite ferromagnet. The Hessian at its zero-field maximum is the fourth cumulant. Hence -kappa4(sigma_a,sigma_b,.,.) is positive semidefinite. A nonnegative w_a w_b contraction gives

\[
 T_{ij}=-\kappa_4(\sigma_i,\sigma_j,M_H,M_H)\succeq0,
 \quad T_{zz}=2F_z^2,\quad w^TTw=2V^2\delta_H.
\]

Writing D_z=-kappa4(sigma_z,M_H,M_H,M_H), positive-semidefinite Cauchy--Schwarz gives D_z^2<=4F_z^2V^2delta_H. GHS in the state with sigma_z pinned plus gives 2F_z^3<=D_z. Alternatively this scalar GHS follows from the same DSS slice on a ferromagnetic ghost extension: its ghost Schur complement is -kappa3 in a nonnegative field; pass the field at z to infinity. This retains a finite-graph magnetic-field statement, not a bond/deletion order. Combining and treating F_z=0 separately proves (16).

Thus b<=min{1,|S|sqrt(delta_H)}. Equations (5) and monotonicity prove (6). Sources may vanish at the deleted vertices; (16) still applies. A graph with one vertex intercepting all cycles can contain arbitrarily many overlapping cycles, and is covered by this corollary. A fixed feedback count is sufficient, not necessary: the actual cost sum_S F_z^2/V can be much smaller than its cardinality estimate.

The square-root scale of this site budget is unavoidable for general finite ferromagnets. Take a star with n leaves, common leaf source one and center weight zero, with t=tanh K on every edge. Conditional on the center, the leaf edge spins are independent. Direct moments give

\[
 V=n+n(n-1)t^2,\quad F_o=nt,
\]
\[
 \delta V^2=n+4n(n-1)t^2+n(n-1)(n^2+n-3)t^4.               \tag{17}
\]

For n=m^6 and t=m^-4, delta~m^-4 while A_H(o in K)=F_o^2/V~m^-2. Consequently [F_o^2/V]^2/delta->1. This is an explicit finite Ising family, not a Gaussian model or a cubic critical example. It calibrates (16), not the optimality of the cycle-cut contact modulus. The star itself is already a forest.

## 5. An actual critical obstruction to small-error forest deletion

The extension above might suggest deleting a cleverly chosen cycle-intercepting set from a genuine critical box. That route has a uniform obstruction.

**Theorem 3 (dense-set hitting at the prescribed critical point).** Fix a nonzero nonnegative f in C_c^infinity(R^3) and w_(N,x)=f(x/N). There is a fixed positive-source cube I_N=z_N+Lambda_(floor(alpha N)), with alpha>0 and z_N a rounded translate, and c_f>0 such that the following holds for every sufficiently large integer N. In every sufficiently large genuine free outer box H_R, uniformly over ALL deterministic T subset I_N,

\[
 \boxed{A_{H_R,w_N}(K\cap T\ne\varnothing)
          \ge c_f |T|/N^3.}                              \tag{18}
\]

The outer-box threshold can depend on N,f but is independent of T. Therefore any S_R whose deletion makes the graph on I_N\S_R a forest satisfies

\[
 \boxed{\liminf_{R\to\infty}
 A_{H_R,w_N}(K\cap S_R\ne\varnothing)\ge c'_f>0,}         \tag{19}
\]

uniformly at every sufficiently large N. In particular one may take the infimum over all deterministic feedback vertex sets of H_R before the liminf. No two-point exponent, Gaussian-branch assumption, or normalization theorem is a premise.

### Proof

Let chi_N=sum_(x in Lambda_N) G(x) in the original infinite critical free state. The positive source plateau, compact support, and the d>2 sliding infrared comparison chi_(CN)<=C' chi_N imply

\[
 c_f N^3\chi_N\le V_N\le C_f N^3\chi_N,\qquad
 c_f\chi_N\le F_N(x)\le C_f\chi_N\quad(x\in I_N).          \tag{20}
\]

To check the lower estimates, take I_N strictly inside a larger positive plateau of f. Every x in I_N sees a radius cN positive source cube, so F_N(x)>=c chi_(cN)>=c'chi_N by the same fixed-ratio comparison. Summing w_N(x)F_N(x) on I_N gives the variance lower bound. The upper estimates follow by enclosing all source displacements in a fixed multiple of Lambda_N. These are all-scale susceptibility comparisons, not selected regular scales.

At fixed N, finite-source free exhaustion transfers both lower bounds in (20), with slightly smaller constants, to all sufficiently large H_R. The extrema over I_N are finite. GKS bounds each finite covariance above by G. Let Y=|K intersection T| under the original finite-box augmented source law. The checked one-/two-visit identities give

\[
 E Y\ge c_f |T|\chi_N/N^3,
\]
\[
 E Y^2\le\frac2{V_{N,R}}\sum_{x,y\in T}
    G_{H_R}(x,y)F_{N,R}(x)F_{N,R}(y)
 \le C_f |T|\chi_N^2/N^3.                                \tag{21}
\]

For the last step bound each row sum over T by chi_(C_fN)<=C'_f chi_N. Diagonal visits remain included. The second-moment inequality proves (18), with T=empty interpreted separately. All estimates are uniform over T, so T may vary deterministically with R. In this positive plateau, (18) also follows directly from the original first-mark marginal w_N(x)F_{N,R}(x)/V_{N,R}, which is at least c_f/N^3. Thus the no-go does not require a new path-intersection estimate; the second-moment argument is an alternative that makes the augmented occupation normalization explicit.

Inside I_N one can place at least c_alpha N^3 VERTEX-DISJOINT unit xy plaquettes: use even-spaced x,y starting coordinates and every allowed z level. A vertex deletion making I_N acyclic must meet each such plaquette. Hence |S_R intersection I_N|>=c_alpha N^3. Apply (18) to that intersection. This proves (19). Only finite-box current probabilities and fixed-source spin convergence were used; no assertion about TV convergence of infinite current laws is required.

The source-cost union bound in (2) is therefore not the only obstruction: the ACTUAL hitting probability h itself cannot tend to zero for these forest-producing deletions. A small fraction of removed vertices would not be the relevant criterion anyway. The result applies to deterministic deletions, not to a spanning tree chosen after seeing a current, whose law would require separate analysis. It does not exclude other ways of proving a common-source cyclic contact comparison.

## 6. Evidence, provenance and research decision

The finite fourth-moment entropy estimate (10), the variance-factor cancellation (4), and their feedback-vertex consequence are the new connection in this batch. Full-record factorization, ordinary Wick domination, the forest theorem, and the hidden-site DSS deduction are inherited inputs whose relevant arguments were inspected and reconstructed above. No new proof of the external DSS theorem is claimed. The critical part uses only ADC Proposition A.3 and its d>2 sliding infrared theorem, not its four-dimensional Gaussian scaling theorem.

The standalone extension checker imports the immutable source-fan oracle after checking its SHA-256. Independent spin sums give source moments; integer OR convolutions of exact current classes give original physical contact and independent augmented component laws. FK sums separately verify the quadratic and fourth cluster expressions. Every vertex deletion of seven small graphs is checked, including K4, overlapping triangles, a cycle with a tail, unequal couplings, zero edges, hidden source-free vertices and source extinction. Conditional partition refinements are also enumerated separately with exact Rademacher signs. Logarithmic upper bounds are checked against a rigorous rational LOWER approximation to log(3/ell), so no floating tolerance enters the inequalities. Large-star numbers are explicitly formula evaluations; their limiting assertion is proved analytically from (17).

The all-graph and critical statements rest on the written arguments, not on finite test counts. Evidence is proof self-review and independent finite oracles, not independent-agent review, a referee report or formal certification. No general Theta<=C delta on arbitrary graphs has been obtained. The common-source forest comparison now extends to controlled cyclic cores, while Theorem 3 prevents treating the full critical lattice as a negligible perturbation of that class. The next genuinely missing mechanism remains a source-preserving cycle interaction comparison or native spatial capacity spread. O1--O5 remain open.

Only new Ising 3.3.1 files belong to this batch. Peer units and repository instructions remain read-only and equal-status sources. Ordinary Git was attempted and failed local DNS. No complete checkout or repository-wide consistency run was obtained; no partial-inventory fallback or weakened verification rule is substituted. Central generated views are not claimed regenerated. Actual publication and read-back hashes are recorded separately after the branch operation.
