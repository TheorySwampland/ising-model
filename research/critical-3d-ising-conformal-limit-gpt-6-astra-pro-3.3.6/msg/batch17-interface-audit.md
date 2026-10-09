# B17 interface audit

Unit: Ising 3.3.6. Coordinator: Lacia. Date: 2026-10-09 UTC. The complete original problem remains unresolved. This audit accompanies the frozen BC, EE and CM manuscripts; their complete review verdicts are recorded separately.

## Original object

The target law is the prescribed infinite-volume free critical nearest-neighbor Ising law on the full cubic lattice with unit coupling and zero external field. Its required field uses one fixed pure-power exponent and one fixed positive constant. Every real mesh, every real Schwartz mixed moment, the full OS and clustering package, smooth separated normalized kernels and full admissible Möbius covariance remain explicit obligations.

The Gaussian source used in these estimates is an auxiliary family of test observables in that original law. Its weights are never cut off and then silently renormalized. The bounds hold through all sufficiently large real source scales where stated. A finite auxiliary graph, source-free cycle refinement or varying star family is not a realization of the original cubic critical field.

## BC: a lower certificate has its own upper bound

The original source has \(C_R=EX_R^2\), \(q_R=C_R/W_R^2\) and \(\delta_R=(3C_R^2-EX_R^4)/(2C_R^2)\). The local free cube kernel \(Q_L\) is a comparison coefficient. Its row sum \(\kappa_L\) is not the infinite-volume truncated susceptibility by definition; BC14 proves their two-sided comparison by an actual free-box row argument.

The magnetic field is dimensionless in the Gibbs exponent. The plus boundary becomes finite nonnegative boundary fields before GHS is applied. The homogeneous lower response is used only at sufficiently small positive fields. It gives \(b_L^{-2}\le C\kappa_L\), not an upper bound on \(b_L\).

The actual response inequality gives
\[
\delta_R\ge \mathcal D_R(L)
=3H(B_{R,L}/C_R)^2q_R/b_L^2.
\]
BC2 supplies an upper bound for this explicit quantity \(\mathcal D_R(L)\). The direction cannot be reversed to bound \(\delta_R\). The conditional statement about \(\chi(R_j)=o(R_j^{3/2})\) asserts no such sequence for the original model.

The radius family includes every positive integer \(L\), every positive source field, their pointwise infimum and probability averages of the same scalar affine upper functions. It excludes site-dependent radii, a nonlinear plus-box curve and additional spatial information. The tail bound \(1-B_{R,L}/C_R\le CR/L\) comes from the already proved same-domain retention; monotone convergence without a rate would not suffice.

The all-ratio sliding input concerns the original homogeneous covariance, in \(d>2\) and \(\beta\le\beta_c\). Its factor \((L/\ell)^2\) and fixed inverse-temperature convention are retained. The known intermediate printed scale mismatch is not copied into the new proof. An absolute upper bound on \(\chi(L)\) alone would lose the required \(\chi(R)\) factor.

For a realized ordinary free domain, the actual variance is \(C_{S,R}\). BC34 uses the conservative common \(W_R,B_{R,L}\) with the retention threshold \(\eta C_R\). Its upper bound does not control the sharper certificate built from both actual \(W_{S,R}\) and actual \(B_{R,L}(S)\). The existing variance-retention probability on the original one-current domain stays unchanged.

## EE: spin geometry, actual local channels and the centered source

The two replicas are independent original ordinary free spins. The channels act on \(q_i=\sigma_i\tau_i\) at distinct physical sites. Their conditional noises are independent and their reference amplitude laws are symmetric. Same-site records must be grouped before applying the geometric hypothesis. A hard local record is a pin; it is included.

The off-diagonal matrix \(A\) has zero diagonal. The actual spin covariance is \(I+A\), while the actual overlap covariance is \(I+A\circ A\). The row and trace budgets belong to \(A\). No Gaussian variable with covariance \(A\) is introduced.

The numerator for the even posterior is genuinely centered:
\[
\beta_B=E(\sigma_B)\operatorname{Cov}(X^2,\sigma_B)/C.
\]
The old DL bound applies to that covariance directly. Subtracting an upper bound on \(EX^2E\sigma_B\) from another Wick upper bound is not a valid substitute. The marked-path proof retains the endpoint channel factors, its orientation factor one half, the actual density denominator and the all-degree cycle contribution.

The \(O(aA_e)\) estimate is an energy estimate for the centered even posterior. The odd energy can be controlled for \(0<\rho<1\) with the stated trace constraint. The older \(L^2\) posterior-function approximation has its different domain; EE does not enlarge that old theorem by assertion. The star lower example shows that a uniform \(O(a^2A_e)\) bound fails in the stated broad finite-graph class.

The local allocation record satisfies
\[
0\le\delta_Y=\mathcal J-V_m\le\delta.
\]
Two separate signs are proved. Conditional FKG controls the residual covariance. Sequential one-coordinate monotonicity makes the revealed deficit nonnegative, including signed external fields and hard pins. An arbitrary compression, nonlocal likelihood or adaptive cross-site record is not covered by that argument.

Countable records are constructed at a fixed source scale using consistent actual density martingales and \(L^2\) conditional expectations. The source scale then tends to infinity. The critical grid conclusion includes the complete even subtraction, but its fraction of the physical deficit still tends to zero. A positive lower certificate of size \(A_e\) is not a positive macroscopic Binder floor.

On a realized current domain, the theorem applies to the ordinary free spin experiment with its own source and variance. No current observation likelihood has been identified with this record by EE.

## CM: original positive source and the full precision hypothesis

All couplings in the finite graph are finite and nonnegative. After zero edges are deleted, cycle and bridge blocks refer to the actual positive-edge graph. The overlap covariance \(c=G\circ G\) is SPD by full support, and the M-matrix sign is an explicit full-graph hypothesis. It is already proved on finite cacti; no such sign is claimed on the cubic lattice.

For a two-position source, the source expansions use its actual two-sign law. The endpoint charge bound follows from \(Qc=I\) and nonpositive off-diagonal precision entries. It needs neither balanced arcs nor a lower spectral gap uniform in graph size.

The raw remainder is
\[
2K-\mathcal E-D_0
=g(1-g^2)\alpha\gamma(\alpha-\gamma)^2
+2B_{ab}\alpha^2\gamma^2.
\]
It is nonnegative, and strictly positive for \(0<g<1\) with both weights positive. All zero cases are handled before normalization. Arbitrary observer windows are allowed because their actual inverse quadratic form is at most the full one; source positions may be omitted.

Every cycle block uses the effective source obtained by summing actual exterior responses at its attachment vertices. This may have more positions than the original source restricted to that cycle. The theorem requires at most two positive effective positions on every cycle block. The matching articulation terms cancel in both retained residuals. Independently prescribing each block's response would change the original source and is not allowed.

The B16 physical counterexample is untouched. The new necessary three-effective-position condition does not assert a three-position counterexample. The arbitrary-source retained coefficient two is still false, while a uniform larger compensated coefficient remains unproved. The bare-cycle and unicycle theorems have their original different inequalities.

The pinned third-cumulant kernel is a finite-cycle identity, including repeated occurrences. Its positive source expansion does not permit coefficientwise comparison with the energy residual. A zero mixed-square coefficient on one side already defeats that proof route. The successful two-source proof uses compensation between monomials.

The continuous circle calculation is a source-free refinement envelope of finite positive cycles. The physical relation between log lengths and transmissions must be retained. A negative formal mixed coefficient with independent symbols is not a physical counterexample. The finite matrix theorem proves the required physical sign by refinement.

## Review and preservation boundary

The exact main hashes and complete reviewer roles belong to the three review records. Root's complete read and formation help do not count as an additional independent theorem review. Source identity checks establish byte correspondence; they do not convert a routing read into a full semantic proof read.

The 3.3.9 real-response historical review mismatch remains disclosed. B16's reviewed adoption and direct reading of the actual relevant proof are the dependency chain. Other units remain read-only and have equal evidentiary standing. No new result is adopted merely from a unit label, abstract or Forum assertion.

The three new successful mathematical executions are preserved with the one missing-import failure. The upgraded cactus check reads the already saved rational moments. It reconstructs its endpoint remainder from those moments; it does not independently re-enumerate spins or independently solve the endpoint charge again. Old successful checkers need no repetition.

Only explicitly selected new unit files and five navigation files are eligible for this batch. All previous proof and source bytes, concurrent work and unselected local changes are retained. The publication receipt must name the actual resulting commit and therefore is saved after publication under the established subsequent-batch convention.
