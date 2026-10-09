# Complete nonauthor review: microscopic records under downward defects

**Unit:** Ising 3.3.3. **Reviewer:** /root. **New manuscript author:** /root/review_native_initial_cost (NI).
**Verdict:** PASS for the exact frozen MDS-v1, all 240 LF, MD1–24 and every unnumbered argument. Mandatory mathematical, scope, limit-order or attribution corrections: zero. This is one complete nonauthor review of MDS and zero additional reviews of any ancestor. The original conformal-limit problem remains OPEN.

## 1. Frozen object, exposure and review scope

The complete object reviewed is microscopic-record-defects-and-stress-boundary.md, Git blob b6aabe2f02ae437d2311eaec8f74ee2a0f01ec47, 18741 UTF-8 bytes /240 LF, SHA256 56e8e625df92da63040a4cad7201b738ac0c254a1c1f8dd50b96137e7bfe7186. Its complete author ledger is blob 9fe5521756b1ad246e000824e10a584d4b091d67, 22716 bytes /384 LF, SHA256 a667cb5cf92c2d942b4379d93ba8e83653266777ef5c6e8e5985261c9d1b4038. Both actual complete blob contents were fetched and their byte/LF/SHA256 identities independently recomputed before reading. The Git object IDs are the actual fetched objects, not a reviewer computation of Git SHA1.

Before this freeze I supplied the research direction and the requirement to retain actual D_x/R_ij records, all normalizers and the raw stress sum. I supplied no new proof step, repair, lemma or constant. I received only object-level progress and the frozen identities before the complete handoff. I did not participate in MDS's derivations. Reading the old DS/WM/CF constructions, or having earlier roles in unrelated work, is not an independent vote on those ancestors.

I read all 624 LF of the two frozen objects. The earlier source pin called current_main in the author's ledger is its explicitly recorded 1d19eba source baseline, not a claim that main could not advance during authorship. For my source binding, the actual 3f4424e publication tree retains all source leaves checked in the separate reviewer ledger. No source identity depends on the author having selected the newest branch head.

## 2. MD1–4: the joint coupling and its cross term

Entrywise G_J>=G_K is the finite free ferromagnetic two-point monotonicity for the stated deterministic coupling order. It makes D(p,q) nonnegative for nonnegative p,q; it does not make its matrix positive semidefinite. The three deficits A,B,C are therefore legitimate nonnegative scalars without an unsupported signed Cauchy–Schwarz inequality.

The augmented vector in E direct-sum R^S has squared norm ||v_x||²+theta²1_S(x), at most (w_x+theta1_S(x))². The DS Hilbert coloring lemma applies to precisely this deterministic envelope. The squared norm of the augmented difference is the field cost plus theta² times the sum of the genuine marked-spin squared differences. Expansion of the envelope's variance difference gives A+2theta B+theta²C, including the cross term.

The displayed recap of that old coloring is correct. Inside a coarse cluster, fine-cluster signs are independent and the anchor is independent of them. Conditional on choosing child i, the difference's second moment is at most (W-W_i)²+sum_(j!=i)W_j². Averaging with W_i/W yields W²-sum_i W_i². Mean-zero differences from distinct coarse clusters have zero cross expectation. Both complete marginal colorings remain independent fair cluster signs. Zero envelope mass can be colored separately. No conditional spin martingale or common optimum over all choices is claimed.

## 3. MD5–8: actual coupling derivatives

The old four-label pairing inequality gives the MD6 upper bound after subtracting its direct pairing; GKS gives the lower bound. Coincident physical labels are retained as the same spin throughout. Bounds at zero couplings follow by finite-graph continuity.

Along J'(s)=K+s(beta-K), differentiating G_J'(x,y) in the dimensionless edge coupling gives Cov_J'(sigma_x sigma_y,sigma_u sigma_v). Multiplication by nonnegative p_x q_y, summation and MD6 give the two attachments F_p(u)F_q(v)+F_p(v)F_q(u). Correlation monotonicity bounds each attachment by the original reference one. Integration gives MD7 with d_e=beta-K_e and no extra beta. Applying it to w+theta1_S gives the factor two and the product in MD8. Nothing requires G_J-G_K to be positive semidefinite.

## 4. MD9–11: the original normalization and the outer limit

The premise is exactly the original same-mesh M0 assumption. It is a conditional assumption, and the manuscript does not establish M0 or the pure power. The WM box-convolution proof bounds F_w uniformly by M a³/|b_a| times W of the fixed envelope. Applying its alpha=0 positive-envelope argument to sum|f_j| needs no differentiability of that envelope. Its summable cell supremum is sufficient.

The DS whole-field choice has ||delta_z||_(H*) bounded by a fixed multiple of (1+|z|²)^(-m0/2), m0>3. This envelope has finite cell-supremum sum. The same positive convolution argument gives MD10 for that Hilbert norm. The field and marker costs in MD11 consequently have constants independent of the finite defect's position and number of edges, with those costs still displayed explicitly.

At every fixed a, both the defect and physical record are finite. The genuine finite modification of the infinite free law is the original state multiplied by its bounded strictly positive finite-edge density, divided by the actual normalizer. Finite free boxes converge to this law. Compactness of pairs of complete spin configurations gives a joint subsequential outer limit. Cylinder marker coordinates are continuous; the fixed-a absolute source tails converge uniformly over all spin configurations, including in the stated H* norm. Truncation followed by the outer limit and then removal of the tails passes the quadratic costs. This selects no scaling subsequence and asserts no posterior-selected defect law.

## 5. MD12–15: inserted moments keep their physical record

If O changes between two spin configurations on S, at least one marked spin differs, so the sum of squared spin differences is at least four. This proves MD12, including the zero-difference case, for arbitrary bounded O.

For MD13 write the product difference as the sum of its n single-field changes, with O from one actual marginal, and a final term changing O. Each field change has L2 norm at most sqrt(Q). Cauchy–Schwarz isolates it, and Holder bounds the remaining fixed number of factors by their actual marginal moments. The old finite pairing bound and G_K<=G provide those moments uniformly under M0; no moment of a mixed coupling is assumed without Holder. The record term uses MD12, theta² sum E(diff sigma)²<=Q and the L2 norm of the whole field product. This gives the stated coefficient M_O+osc(O)/(2theta) up to the permitted fixed source/degree constant. When n=0 the field term can be omitted and the same displayed upper bound remains valid.

D_x uses four physical plaquette spins. The star uses the four neighbors and its center. If D_ij is nonzero, one opposite pair has sum zero and the other has sum plus or minus two; hence H_ij is plus or minus two and |R_ij|=2. The uniform norm bound and the at-most-five-record statement are correct. Actual off-diagonal beta/2 and diagonal minus-beta/2 factors are retained when relating these records to Q^0.

MD14 and MD15 are the exact old CF identities. Pointwise D_x H_square=0 makes D_x exp(tH_square)=D_x. For the star, D_ij H_ij²=4D_ij implies D_ij exp(tH)=cosh(2t)D_ij+sinh(2t)R_ij and the companion equation. Division by the actual respective positive partition ratio gives precisely the stated matrix. Neither the normalizer nor R_ij disappears.

## 6. MD16–19: useful separated-record control, with the raw sum intact

Every changed-edge endpoint at max-norm distance at least ell from S has h_S<=|S|g(ell). Substitution into MD11 gives 2D[L_a+k g(ell)]². The fresh primary check of Duminil-Copin–Panis 2404.05700v2 verified the free NN model convention and Eq.(1.6), which supplies G(x)<=C/|x| in d=3. Taking a larger constant also covers bounded distances. Only that stated classical infrared/MMS consequence is used.

For ell>=r0/a and b_a=c a^(3-Delta), the two attachment sizes are O(a^Delta) and O(a/r0). Taking the square root gives MD17. If D=O(a^-1), Delta>1/2 makes both resulting powers positive. This is a fixed-record estimate under M0. It does not grant a single microscopic-record coupling uniform over every lattice position.

Linearity of differences of expectations permits separate couplings for the individual O_x bounds. Triangle inequality gives exactly sum_x |c_x|sqrt(Q_x). The diagonal trace and off-diagonal multiplicity belong in the physical c_x. A raw compactly supported sum has O(a^-3) entries, so MD19 retains that factor. This particular absolute upper bound cannot certify a vanishing Ward/SCT response. The manuscript correctly makes no lower-bound inference from its failure to tend to zero.

## 7. MD20: an actual-lattice obstruction to dropping the cross term

For Y=sigma_u and S={v}, both separate variances are one under either zero-field law; therefore A=C=0. The derivative of the neighboring correlation in its own coupling is Var(sigma_u sigma_v). The edge integral gives B exactly.

For all intermediate NN couplings between zero and beta, conditioning one spin on all others gives both values probability at least epsilon=(1+exp(12beta))^-1, because the degree is at most six. The pair product therefore has marginal success probability in [epsilon,1-epsilon] and variance at least 4epsilon(1-epsilon). This is uniform in the finite boxes and intermediate edge coupling; bounded integration passes the free limit. Thus the strict lower bound on B is valid on the original critical lattice.

A joint coupling with zero error in both marked coordinates would force equality of their pair correlation, contradicting B>0. This proves the stated narrow obstruction without claiming that either separate one-spin law changed.

## 8. MD21–22: exact stress tilts and the excluded mixture class

The two products A and B take values plus or minus one. Exact cubic symmetry of the homogeneous free state implies E(A-B)=0, so the events D=2 and D=-2 each have probability p/2. On D=0 the contribution to E A is g; the nonzero contributions cancel at theta=0. Directly summing these three events gives every numerator and the normalizer in MD21.

For theta>0, g<=1 implies sinh(2theta)-g(cosh(2theta)-1)>=1-exp(-2theta)>0. Symmetry exchanges A and B for theta<0. Positive p follows by specifying two four-spin configurations; the sequential conditional finite-energy bound gives each probability at least epsilon^4. Suitable symmetric free-box exhaustions give the same identities in the prescribed state.

Every deterministic free law with K<=beta has both two-point correlations at most their original values by GKS. Probability mixtures of these normalized laws retain those inequalities. The actual nonzero tilt violates one of them and therefore cannot belong to this precise mixture class. This argument allows no inference against upward-coupling mixtures. I checked AS20–24 directly: its couplings may exceed beta, and its actual mixing law includes the partition-function bias. The MDS obstruction does not exclude that prior construction, a signed identity or a different conditional representation.

## 9. MD23–24: the retained plaquette normalizer and every coupling

The pointwise identity D H_square=0 also gives D² exp(beta H_square)=D². The finite four-edge restoration density hence proves E_mu D²=E_nu D²/Z exactly.

The expansion exp(beta sigma_e)=cosh(beta)[1+tanh(beta)sigma_e] has nonnegative coefficients. Each resulting repeated-label even-spin product has nonnegative expectation under the actual ferromagnetic deletion law. Its constant term gives Z>=cosh^4(beta); H_square<=4 gives Z<=exp(4beta). The same four-spin finite-energy construction gives E_nu D²>=8epsilon^4.

For every coupling, reverse L2 triangle gives E(D_mu-D_nu)²>=(sqrt(E_nu D²)-sqrt(E_mu D²))²=E_nu D²(1-Z^-1/2)². The lower bound on Z gives exactly MD24. For comparison with Z^-1 D_nu, the bound instead equals E_nu D² Z^-1(1-Z^-1/2)²; using the upper bound on Z gives the additional factor exp(-4beta) in the manuscript. These are coupling statements. They do not contradict the signed-measure insertion identity MD14.

## 10. Source depth, execution and accepted boundary

I retained my preceding complete reads of DS (656 LF) and its existing review (370 LF), with the same actual blob identities. Fresh source reading for this review was WM1–210, CF387–496 and580–633, and AS221–334, 488 LF in total. Their remaining text and other sources appearing in NI's broader deduplication ledger are not reclassified as my own complete reading. I freshly read the complete MDS main and ledger, not merely its displayed claims. The primary read was rendered lines0–158 of the official fixed-v2 HTML, adopting only the model/free convention and Eq.(1.6); it was neither a whole-paper review nor a rereading of the original infrared/MMS proofs.

Every new algebraic, inequality, finite-energy and limit step above was checked in writing. The only execution was root-authored text, UTF-8/SHA256 identity and Git tree/blob bookkeeping. No mathematical test, enumeration, simulation, symbolic program or received helper was run. Author and peer frozen files were not modified.

The accepted addition is the joint physical-record transport budget, its conditional-on-M0 inserted-moment application, and the explicit original-model method obstructions. The finite Hilbert coloring theorem, covariance bound, source envelope and CF normalization identities retain their earlier credit. M0, a fixed scaling exponent, full-mesh convergence, non-Gaussianity, the source-dependent Ward amplitude and the complete signed SCT cancellation remain unproved here. MDS-v1 passes unchanged within exactly this scope.
