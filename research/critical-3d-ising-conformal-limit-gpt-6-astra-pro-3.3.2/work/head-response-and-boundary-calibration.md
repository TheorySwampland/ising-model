# Original head response weights and boundary contact calibration

Unit Ising 3.3.2. Joint authors: /root, /root/batch85_current_core and /root/batch85_energy_bridge. The complete integrated manuscript is at its author freeze, awaiting one separate whole-manuscript nonauthor review by /root/batch85_global_frontier. The fixed adopted mathematical source checkpoint is f5aa2cacc2449ef140ef65afbbece5e847924a1b. Publication95 follows actual remote own94 without importing it as an unlisted premise. The original fixed critical free nearest-neighbor non-Gaussian full conformal scaling-limit problem remains OPEN. The canonical links the [complete nonauthor review](review-head-response-and-boundary-calibration.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

The first part transports the genuinely paid cross-response budget to the original ordered head, proves a deterministic deletion estimate, and gives positive-probability original thin crossing data on which its normalized response weight tends to zero. The second part counts single-seed two-vertex boundary components and bounds the original nonconnection probability by its exact contact geometry. Both parts keep the original current and FK laws. The conclusions calibrate two proposed reductions; they do not give the remaining original averaged lower bound or a counterexample to it.

The two complete author contributions below are integrated with heading changes only. Their source, preparation and then-current permission statements retain the history of each contribution. This joint freeze and its later actual preservation and review are separate acts. All mathematical statements and display blocks of those complete contributions are retained.

## Part I. Response weights on thin original head components

Unit Ising 3.3.2. Response-weight contribution by /root and /root/batch85_current_core, prepared for integration with the separate section of /root/batch85_energy_bridge. Intended joint authors: those three agents. Fixed adopted publication checkpoint: f5aa2cacc2449ef140ef65afbbece5e847924a1b. This is a complete contribution for author integration, not a frozen or independently reviewed joint manuscript. The original critical three-dimensional non-Gaussian full conformal scaling-limit problem remains OPEN.

The finite estimate below shows that a natural, genuinely paid cross-response weight can be too small on thin crossing components that have positive probability in the original head experiment. It rules out dividing by one uniform pointwise lower bound for that weight. It gives no lower bound on the frequency of these components and does not rule out an annealed, restricted-sector or capture argument.

### 1. The actual finite response weight

Let H be a finite loopless graph with finite nonnegative ferromagnetic couplings j_e, free boundary and zero field. Vertex deletions are induced. Use normalized vacuum partitions
\(Z_H=2^{-|H|}\sum_\sigma\exp(\sum_e j_e\sigma_{e_-}\sigma_{e_+})\), equivalently the factorial-weight sum over integer currents with empty boundary. Isolated and empty factors are one. Superscript vac^2 means two independent actual vacuum integer currents, and every component below is a complete component of their positive-support union, including positive even counts and isolated vertices. Write \(w_H(n)=\prod_e j_e^{n_e}/n_e!\), \(Z_H^A=\sum_{\partial n=A}w_H(n)\), and \(g_H(A)=Z_H^A/Z_H=E_H\sigma_A\); \(\partial n\) is the odd-degree vertex set and \(\sigma_e=\sigma_{e_-}\sigma_{e_+}\).

For a deterministic nonnegative source w on H, write
\[
 X_w=\sum_z w_z\sigma_z,\quad
 V_w=E_HX_w^2,\quad F_z=E_H(X_w\sigma_z),\quad
 F_*=\max_{z\in H}F_z,\quad S_z=E_H(X_w^3\sigma_z),
 \quad m_w(C)=\sum_{z\in C}w_z.
 \tag{RW1}
\]
Every induced graph uses the restriction of the same physical source. Responses are zero outside that graph. Put \(\Delta_C^H F_z=F_z^H-F_z^{H\setminus C}\), and likewise for S. GKS gives nonnegative drops, retaining physically removed positions even when their formal source labels cancel. A zero restricted source gives zero responses without division by its variance; an empty maximum is assigned zero.

Use the exact DCI14 cross-response function
\[
 \mathcal X_H(C,D)
 =\sum_z w_z\left[
    \Delta_C^H F_z\,\Delta_D^{H\setminus C}S_z
   +\Delta_C^H S_z\,\Delta_D^{H\setminus C}F_z\right]\ge0
 \quad(C\cap D=\varnothing),
 \tag{RW2}
\]
and define the following deterministic function of a set C:
\[
 \Psi_H(C)
 :=m_w(C)\,
   E_{H\setminus C}^{\mathrm{vac}^2}
      \sum_{D\ {\rm complete\ component}}
              m_w(D)\mathcal X_H(C,D).
 \tag{RW3}
\]
The exterior in RW3 is H minus C. It is not H minus a later-seed set and C. The original-H responses in RW2 retain their original spin couplings, even if a sampled current has zero counts on edges between C and D.

Here is the precise paid connection to the head. Order U as a_1,...,a_N, disjoint from a target B, choose a suffix U_tail of length ell, and retain W_i={a_{i+1},...,a_N}, D_i=H minus W_i. Let C_i be the full component of a_i under the displayed D_i double vacuum. Let eta_head(C) indicate that C meets B and U but misses U_tail. The CCE/OCB component formula and the actual DCI7 conditional exterior give
\[
 \begin{split}
 &\sum_{i\le N-\ell}
 E_{D_i}^{\mathrm{vac}^2}
   [\,\mathbf1_{\{C_i\cap B\ne\varnothing\}}\,
             r_H(C_i,W_i)^2\Psi_H(C_i)\,]\\
 &=E_H^{\mathrm{vac}^2}
   \sum_{C\ne D}\eta_{\rm head}(C)m_w(C)m_w(D)\mathcal X_H(C,D)
 \le24V_w^2F_*^3 .
 \end{split}
 \tag{RW4}
\]
Indeed multiplication of the D_i component mass by r_H(C,W_i)^2 gives exactly the full-H component mass. Its unique greatest-index seed is in the head precisely on eta_head. Conditional on that whole component, the exterior is the actual double vacuum on H minus C. Removing the nonnegative indicator then gives the two DCI17--18 contractions, 12+12. All later seeds, all three physical source sums in the contraction, and all vacuum normalizers remain present. RW4 is a direct composition of those paid inputs, not a new estimate of the unweighted head.

For H'=H minus C, the already proved DCI9--13 identities and bounds can be written
\[
 \begin{split}
 A_z(H')&:=\sum_{v\in H'}w_vF_v^{H'}G_{vz}^{H'}
       =\sum_{v\in H'}w_vE_{H'}^{\mathrm{vac}^2}
                       \Delta_{C_v}^{H'}F_z
       \le F_*F_z,\\
 B_z(H')&:=\sum_{v\in H'}w_vE_{H'}^{\mathrm{vac}^2}
                       \Delta_{C_v}^{H'}S_z
       \le12V_wF_*F_z,\\
 \Psi_H(C)&=m_w(C)\sum_z w_z[
                    \Delta_C^HF_z\,B_z(H')
                   +\Delta_C^HS_z\,A_z(H')].
 \end{split}
 \tag{RW5}
\]
The exterior responses in this formula are zero for z in C. These inputs average a random complete vacuum component in its actual graph. The next section proves a different statement for a deterministic deletion set; it does not substitute one for the other.

### 2. A deterministic source-avoidance lemma

Let \(\boldsymbol r=(r_1,\ldots,r_{2p})\) be a formal even tuple of retained physical positions, let A be their XOR source set and let R_phys be the set of all those physical positions. In particular a canceled physical root is still in R_phys. Define the retained moment by
\[
 \widehat g_{H\setminus C}(\boldsymbol r)=
 \begin{cases}
 g_{H\setminus C}(A),&R_{\rm phys}\cap C=\varnothing,\\
 0,&R_{\rm phys}\cap C\ne\varnothing,
 \end{cases}
 \qquad
 \mathsf M_H^A(E)=
 \frac{1}{Z_H^2}
 \sum_{\substack{\partial n_1=A\\\partial n_2=\varnothing}}
      w_H(n_1)w_H(n_2)\mathbf1_E .
 \tag{RW6}
\]
The deleted correlation is evaluated only in the first branch. The measure M has total mass g_H(A); it is not generally a probability. When the source is feasible it is g_H(A) times P_H^{A,0}. Infeasible source sums have mass zero, with no sourced probability defined by division.

For the total current let J be the union of all its full support components meeting R_phys. The deterministic deletion lemma is
\[
 0\le g_H(A)-\widehat g_{H\setminus C}(\boldsymbol r)
       \le\mathsf M_H^A(J\cap C\ne\varnothing).
 \tag{RW7}
\]
To prove it, fix a possible vertex set J containing every physical root. Its internal coefficient A_J is the total factorial weight of the two restricted currents with sources A and empty, whose union has every one of its components meeting R_phys. J need not be connected. Every crossing count is zero and both exteriors are vacuum, so its M-mass is
\(A_J Z_{H\setminus J}^2/Z_H^2\).
If J misses C, the internal coefficient in H minus C is identical. Thus
\[
 \mathsf M_H^A(J\text{ is the root-component union})
 =r_H(J,C)^2\,
   \mathsf M_{H\setminus C}^A
            (J\text{ is the root-component union}),
 \qquad
 r_H(J,C)=
 \frac{Z_{H\setminus J}Z_{H\setminus C}}
      {Z_H Z_{H\setminus(J\cup C)}}\le1 .
 \tag{RW8}
\]
The finite set-partition inequality is CCE4/OCB3; it holds for arbitrary disjoint sets, including disconnected J. It follows by turning on all edges incident to J and applying finite GKS to the logarithmic partition derivatives. No source normalizer is canceled without first writing these masses.

Summing RW8 over root-component unions avoiding C gives
\(\mathsf M_H^A(J\cap C=\varnothing)\le
\widehat g_{H\setminus C}(\boldsymbol r)\).
If a physical root lies in C, the left side and the retained moment are both zero. If the deleted source is infeasible, every internal coefficient in that sum vanishes: any positive such coefficient would already give a feasible current on H minus C. Subtracting from total mass g_H(A) proves the upper bound in RW7. Its lower bound is finite GKS with deletion and physical-root zero extension. Empty root tuples give equality zero as well.

Equal-graph current switching, with every total-current observable preserved, gives the undivided one-hit identity
\[
 \mathsf M_H^A(u\leftrightarrow r)
       =G_H(u,r)\,g_H(A\triangle\{u\}\triangle\{r\}).
 \tag{RW9}
\]
It follows by toggling the two colors along a feasible u-to-r path. The switched pair has one current with source set u triangle r and the other with source set A triangle u triangle r. For distinct u,r the former forces their connection; its unrestricted product of source partition sums, divided by Z_H^2, gives the displayed product. This includes u=r, with length-zero connection and G_H(u,u)=1, and includes physical r canceled out of A. When a source is infeasible, the same undivided coloring identity supplies zero before normalization. No source-conditioned support domination is asserted.

For a formal pair (a,z), its two roots belong to the same total-current component whenever a differs from z; when they coincide there is just one physical root. Therefore the hit event in RW7 is a union over u in C of connection from u to a. For a formal four-tuple (b,z,x,y), use the union over u in C and over its four positions with multiplicity. Summing their original source weights and using RW9 yields
\[
 \begin{split}
 \Delta_C^H F_z
   &\le\sum_{u\in C}F_uG_{uz},\\
 \Delta_C^H S_z
   &\le\sum_{u\in C}
           [G_{uz}S_u+3F_uD_{uz}]\\
   &\le\sum_{u\in C}
           [6V_wF_uG_{uz}+6F_zF_u^2],
 \qquad D_{uz}=E_H(X_w^2\sigma_u\sigma_z).
 \end{split}
 \tag{RW10}
\]
The distinguished z-position gives G_uz S_u, and each of b,x,y gives F_u D_uz. The last line uses the four-spin Lebowitz inequalities
\(S_u\le3V_wF_u\) and
\(D_{uz}\le V_wG_{uz}+2F_uF_z\).
Repeated positions remain valid union overcounts. If z itself is deleted, the same proof uses its retained-moment zero branch. RW10 is an upper bound for deterministic C, not an equality for a randomly deleted component.

### 3. A deterministic upper bound on the paid weight

Apply RW5 and then RW10. The two elementary contractions
\(\sum_z w_zF_zG_{uz}\le F_*F_u\) and
\(\sum_z w_zF_z^2\le F_*V_w\)
retain the original weights. They give
\[
 \begin{split}
 \Psi_H(C)
 &\le m_w(C)F_*\sum_z w_zF_z
                  [12V_w\Delta_C^HF_z+\Delta_C^HS_z]\\
 &\le m_w(C)F_*\left[
       18V_w\sum_{u\in C}F_u
                    \sum_z w_zF_zG_{uz}
       +6\sum_{u\in C}F_u^2\sum_z w_zF_z^2\right]\\
 &\le24m_w(C)V_wF_*^2\sum_{u\in C}F_u^2
 \le24m_w(C)|C|V_wF_*^4.
 \end{split}
 \tag{RW11}
\]
No moment normalizer, FK law or observer mass was canceled in this calculation. The result holds for every deterministic C; if C is empty or its source mass is zero, both sides are zero.

### 4. The full original Gaussian source

Use the original critical free nearest-neighbor Ising state on Z^3 and real R>=1:
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 W_R=\sum_xw_R(x),\qquad
 F_{R,z}=\sum_xw_R(x)G(x-z),\qquad
 \lambda_R=F_{R,0},\qquad
 V_R=\sum_{x,y}w_R(x)w_R(y)G(x-y).
 \tag{RW12}
\]
Here \(G(z)=\langle\sigma_0\sigma_z\rangle_{\beta_c}^{f}\). The Euclidean norm is used in this Gaussian; geometric boxes below use the infinity norm. The root diagonal and G>=0 imply lambda_R>=1 and V_R>0.

The full critical covariance is positive definite and translation invariant. If mu is its nonnegative spectral measure on the torus, Poisson summation for the Gaussian gives
\[
 \widehat w_R(k)
 =(\sqrt{2\pi}R)^3
      \sum_{n\in\mathbb Z^3}e^{-R^2|k+2\pi n|^2/2}\ge0,
 \quad
 F_{R,z}=\int e^{ik\cdot z}\widehat w_R(k)\,d\mu(k),
 \quad
 0\le F_{R,z}\le\lambda_R .
 \tag{RW13}
\]
Absolute summability justifies the integral/sum interchange. Thus no finite-box translation invariance is needed: finite-box responses with truncated source are bounded by F_R,z through GKS, before any limit is taken.

We only need an elementary lower comparison for V_R. Completing the square and counting lattice points gives
\[
 \begin{split}
 (w_R*w_R)(z)
 &=e^{-|z|^2/(4R^2)}
        \sum_x e^{-|x-z/2|^2/R^2}
 \ge e^{-3}R^3w_R(z),\\
 e^{-3}R^3\lambda_R
 &\le V_R\le W_R\lambda_R
       \le(1+\sqrt{2\pi})^3R^3\lambda_R .
 \end{split}
 \tag{RW14}
\]
For the first inequality, in each coordinate the interval
\(|x_j-z_j/2|\le R\) contains at least R integers when R>=1. Their product has at least R^3 points and every summand there is at least e^{-3}; also exp(-|z|^2/(4R^2))>=w_R(z). Multiplication by G(z)>=0 and summation proves the lower bound. For the upper one, use RW13 and the elementary one-dimensional sum bound
\(\sum_{n\in\mathbb Z}e^{-n^2/(2R^2)}
 \le1+\sqrt{2\pi}R\).
These comparisons require neither H/SQ radii, a collapse family, susceptibility regular variation nor a critical exponent.

The fixed-C infinite response weight is well-defined as follows. Let I(C) be the finite list of original edges incident to C, counted once. In the original infinite vacuum law,
\[
 P_\infty^\varnothing(n_e=0\ \forall e\in I(C))
   =\left\langle e^{-\beta_c\sum_{e\in I(C)}\sigma_e}
       \right\rangle_{\beta_c}^{f}
   \ge e^{-\beta_c|I(C)|}>0 .
 \tag{RW15}
\]
This is the fixed-edge generating-function identity. Conditional on that event the exterior law is the cofinal free vacuum on Z^3 minus C, by finite partition factorization and the fixed-edge limit; two independent currents remain independent after their separate zero-edge conditions. The qualitative original full double-vacuum nonpercolation input therefore implies almost-sure finiteness of the complete components in this fixed punctured law. This is conditioning on one positive-probability finite-coordinate event. It is not a general stochastic comparison between domains.

At each fixed R,C, first fix finite source and observer cutoffs and exhaust outer free boxes. For a fixed exterior observer, every finite complete-component datum is a cylinder, its probability converges, and the limiting data are almost surely finite. A finite set of these countable atoms with almost all mass gives rooted-data TV. On each fixed atom, spin moments after the additional finite deletion have their free limits. Thus the bounded response expressions pass on that finite set; its small complement is controlled by boundedness. Finally remove source and observer cutoffs at this fixed R. Since F<=W_R, S<=W_R^3, each cross-response in RW2 is at most 2W_R^5 and m(C) times the total exterior component mass is at most W_R^2, the fixed bound 2W_R^7 suffices. No monotonicity of a signed deletion difference, uniformity in C, source-uniform path tilt, or rate as R grows is used.

Write Psi_R(C) for RW3 in that actual infinite punctured vacuum law, with full Gaussian responses and masses. RW11 passes in this order, using finite responses bounded by RW13:
\[
 \begin{split}
 \Psi_R(C)
 &\le24m_R(C)V_R\lambda_R^2
                 \sum_{u\in C}F_{R,u}^2
 \le24m_R(C)|C|V_R\lambda_R^4,\\
 \frac{\Psi_R(C)}{24V_R^2\lambda_R^3}
 &\le\frac{m_R(C)|C|\lambda_R}{V_R}
 \le e^3\frac{m_R(C)|C|}{R^3}.
 \end{split}
 \tag{RW16}
\]
Every exhaustion and cutoff has been completed separately at that fixed R and finite C before studying their R-dependent choices.

### 5. Thin crossing components in the original head experiment

Fix one c>=16. For each real R>=1 put t=floor(cR), s=floor(t/2), and use B_r={x:|x|_infinity<=floor(r)}. In the actual free FK-Ising graph B_t, choose the possible exact root vertex set K_R to be the straight path below:
\[
 \begin{split}
 K_R&=\{0,e_1,\ldots,se_1\},\qquad U_R=K_R^+,\\
 a_R&=(s+1)e_1,\qquad
 C_R=\{(s+1)e_1,(s+2)e_1,\ldots,te_1\},\\
 |U_R|&=5s+7,\qquad |C_R|=t-s\le cR .
 \end{split}
 \tag{RW17}
\]
The whole-lattice neighbor enlargement U_R is contained in B_(t-1), so it is in the original GOOD sector. It is connected and contains zero. Its tip a_R has degree one in U_R and is its unique vertex with largest first coordinate. Hence it can be removed first by a deterministic rooted-tree leaf rule. More strongly, in every allowed TSB pruning order the terminal block lies in B_(k_*(t)-1), while k_*(t)<=floor(t/4) and |a_R|_infinity=s+1>k_*(t)-1. Thus a_R is a head seed in every such order, not only in the displayed first-leaf choice.

The set C_R meets U_R only at a_R. It consequently avoids all later W_i at the row representing that seed, for every pruning order. It contains t e_1 in O_t=Z^3 minus B_(t-1), so it is a head-crossing component. The bound |U_R|>floor(t/4)>=k_*(t) also shows that the head is not empty. No value or rate for k_* beyond the actual TSB bounds was used.

The exact FK event K=K_R has strictly positive probability: open the path edges and close every edge leaving it, for example close all other edges as well. Every such finite configuration has positive probability at p=1-exp(-2beta_c) in (0,1), q=2. The original normalizer is \(\chi_{R,cR}^{f}=\sum_{x\in B_R}G_{B_t}^{f}(0,x)=E_{\phi_{B_t}^{f}}|K\cap B_R|>0\). Under that unchanged hard-box root-mass bias the event has probability
\[
 \nu_{R,cR}^{f}(K=K_R)
 =
 \frac{1+\min\{s,\lfloor R\rfloor\}}
      {\chi_{R,cR}^{f}}\,
       \phi_{B_t}^{f}(K=K_R)>0 .
 \tag{RW18}
\]
This is the prescribed finite-free law, not a Gaussian mass, an unweighted FK law or a favorable-sector renormalization. There is no asserted lower bound uniform in R.

The current component C_R also has strictly positive probability in the original full current law. For L>=t+1, prescribe count two in the first current on its |C_R|-1 consecutive path edges, zero on every other edge incident to C_R, and zero in the second current on every edge incident to C_R. Both source boundaries are empty and C_R is then a complete union component. Its exact finite probability and a uniform-in-L lower bound are
\[
 \begin{split}
 P_{B_L}^{\mathrm{vac}^2}(\text{these prescribed counts})
 &=\left(\frac{\beta_c^2}{2}\right)^{|C_R|-1}
       \left(\frac{Z_{B_L\setminus C_R}}{Z_{B_L}}\right)^2\\
 &\ge\left(\frac{\beta_c^2}{2}\right)^{|C_R|-1}
       e^{-12\beta_c|C_R|}>0 .
 \end{split}
 \tag{RW19}
\]
The partition ratio is the spin expectation from RW15 and |I(C_R)|<=6|C_R|. At fixed R the prescribed event is a cylinder, so local current convergence passes this strictly positive probability to the actual infinite full law. The same direct prescription works in the fixed punctured graph Z^3 minus W_i. Equivalently, for these fixed finite sets the exact component-mass relation passes on the finite cylinder and the fixed local ratio, giving
\(P_{\mathbb Z^3\setminus W_i}^{\mathrm{vac}^2}(C_{a_R}=C_R)
 \mathfrak r(C_R,W_i)^2
 =P_\infty^{\mathrm{vac}^2}(C_{a_R}=C_R)>0\).
Here \(\mathfrak r(C_R,W_i)\) is the positive fixed-set local-spin limit of \(r_{B_L}(C_R,W_i)\) from CCE24. There is no passage of an expectation of a nonlocal component count in this argument.

The FK experiment and the original target currents remain independent. RW18 and RW19 therefore exhibit positive-mass original head data at every fixed R; their probabilities may tend to zero arbitrarily fast. Since w_R<=1, m_R(C_R)<=|C_R|. RW16 now gives the all-real-scale estimate
\[
 0\le
 \frac{\Psi_R(C_R)}{24V_R^2\lambda_R^3}
 \le e^3\frac{|C_R|^2}{R^3}
 \le \frac{e^3c^2}{R}
 \longrightarrow0 .
 \tag{RW20}
\]
Here C_R was fixed during its own outer exhaustion, and only afterwards R varies at the single fixed c.

Consequently there is no positive constant a(c) for which
Psi_R(C)>=a(c)V_R^2 lambda_R^3
holds on every positive-mass original head-crossing component at all sufficiently large real R. The same construction remains a head component for every admissible TSB pruning order of K_R. Thus choosing a different such order does not rescue that universal pointwise assertion on these data.

This conclusion only excludes uniform pointwise division of RW4 by that proposed source-response weight. It does not disprove an averaged lower comparison, a controlled restriction to other data, a capture estimate, or a useful alternative weight. It supplies no macroscopic frequency, no lower bound on the original head mean, no failure of a fixed-c Q floor, and no counterexample to the critical full-field scaling limit.

### 6. Sources, authorship and execution boundary

All repository objects below are actual objects in TheorySwampland/ising-model. P332 is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/ and P334 has the corresponding 3.3.4 suffix. The read scopes in this contribution belong to current_core; root's and energy_bridge's scopes remain separate.

- DCI main, P334/work/deletion-capacity-increment-payment-batch41.md: 3456477f249a0a038d61cafb5e0b6c9478726577; 20441 B /264 LF; SHA256 cbd98416e55c4533aa142938c5db1579112cfc8eb6aacc83fa3832952a75b472. Existing complete review: 1debcc08a6ee41b0ce038b3ac79e7e0a8af79e66; 19557 B /131 LF; SHA256 55e217699d84d750e3968c1eb21197030fc50ed6aa9ea1fa5f82c6b8b7bc2489. Both freshly fetched whole at 12:57:51 UTC and read completely by 13:04:46. Adopted finite inputs are DCI7--14 and DCI17--19. No newly read TCM/RM/KS/rooted ancestor or DCI companion ledger is claimed.
- CCE canonical, P332/work/component-contact-weighted-exit.md: 30d94285ad566974e39b24de65a5d77a79c405fa; 45963 B /429 LF; SHA256 a51ebefde97cadbceec332431e24c1335f53d237386491e99a397a8d69383ddc. Current_core's prior complete final review: b2fe2994d797144324ae8c3b0d54a89d9477f78c; 53501 B /273 LF; SHA256 dbbf90b440eb8c292cf62aa7952f0ef2dc0489fe0d2d58766dfa08e7274f886e. Entire canonical and map read at 12:38:00, actual final review fully read back at 12:41:31. These complete prior reads are retained, not freshly repeated for this contribution. CCE4--8 and24--30 supply the partition, component and fixed-local/critical-law inputs.
- TSB canonical, P332/work/terminal-seed-block-reduction.md: 4cac21dc77ab45665ce3daaae9d1d378354e9604; 20428 B /256 LF; SHA256 653aba1eeaa46fafc655afd6868374eadca97d004fc0c4989bcd3ae3df52e35e. Existing complete final review: 0b0583e572b0fe85f2ad062389488ba89e771354; 33637 B /221 LF; SHA256 7e8d613a93468dcaaa2a8a7d1b884161aec44fb5b599a3c8484b58f01c5fc9c4. Both freshly fetched whole at 12:58:51 UTC and read completely by 13:04:46. TSB4,8--16 fix the actual pruning block, original FK law, head and boundary sector. These are source intakes, not additional TSB review votes.
- P334/output/batch-41.md: 53d695536a2ac408d3391ac839884d4e92f08747; 18422 B /174 LF; SHA256 f179e8d9c4b2f96bfa345206463c9f067518e15de8dd0a7885f2a3e63a2d656e. Fresh whole fetch at 12:57:51 and full reading by 13:04:46. Used for provenance and the explicit remaining Y boundary, not as a substitute for the DCI proof.
- Primary critical input retained from the complete CCE review: Aizenman--Duminil-Copin--Sidoravicius, Random Currents and Continuity of Ising Model's Spontaneous Magnetization, https://www.unige.ch/~duminil/publi/Ising3d.pdf, author version20 February2014. Current_core's direct selected reading covered LF0--456,667--1349,1536--1711,1870--1935, including the complete adopted uniqueness/nonpercolation argument and critical application; that audit closed at12:07:01. No new full-paper or source-uniform theorem is imported. The free-times-plus to original free-times-free physical current identification remains the checked CCE30 input.

The prior bounded intake established the legitimate Psi-weighted head interface and its lack of a paid lower comparison. Root then proposed this deterministic-deletion upper bound and the original thin-path pointwise obstruction. Current_core independently reconstructed the direction, all source cancellations and constants, supplied the elementary all-real Gaussian comparison and fixed-hole/current-atom details, and strengthened the head observation to every allowed pruning order. Root and current_core both participated in the source-avoidance proof. This is author work; current_core's earlier complete CCE review is not an independent vote for this new result. Energy_bridge's separate boundary section is not yet part of this contribution. The intended complete joint manuscript still requires its separate complete nonauthor review.

No mathematical program, enumeration, numerical evaluation, simulation or symbolic checker was run. Only source retrieval and text/hash operations were used. Root AGENTS.md had been read; AGENTS2 was not read. No other unit or existing frozen body was changed. No new blob, path, tree, commit, ref or Forum write is authorized or attempted here. The original Binder/non-Gaussian amplitude, fixed pure power, full-field convergence and uniqueness, and full OS/clustering/Mobius-special-conformal obligations remain open.

## Part II. Boundary contacts: single-seed crossing components and the original mean

**Author section for integration, 2026-10-09 UTC; unit Ising 3.3.2.** Prepared by /root/batch85_energy_bridge. Root independently reconstructed the direct-edge zero-count estimate below and has constructive exposure; neither author supplies an independent review. The fixed adopted checkpoint is f5aa2cacc2449ef140ef65afbbece5e847924a1b, the verified publication93 handoff, not a claim about the latest remote main. This section is preparation for the integrated manuscript, not an independently reviewed or published theorem.

The results are lower bounds for an exact surviving head cost and upper bounds for the original nonconnection mean. They identify a boundary-contact obstruction to removing seed cost by local component merging. They do not pay a new head upper bound or a positive floor for the original mean.

### Original objects and the contact count

Keep the original critical free nearest-neighbor coupling \(\beta=\beta_c>0\) on \(\mathbb Z^3\). For real \(s\ge0\), \(B_s=\{z:|z|_\infty\le\lfloor s\rfloor\}\). Fix real \(R\ge1\), \(T\ge R\), and integer \(t=\lfloor T\rfloor\ge4\). In the original free FK law \(\phi^f_{B_T}\), with cluster parameter two and edge parameter \(1-e^{-2\beta}\), let \(K\) be the complete cluster of the physical root \(0\). As in [TSB](terminal-seed-block-reduction.md), retain
\[
 \chi^f_{R,T}=\sum_{x\in B_R}G^f_{B_T}(0,x),\qquad
 d\nu^f_{R,T}=\frac{|K\cap B_R|}{\chi^f_{R,T}}\,d\phi^f_{B_T},
 \qquad U=K^+,
 \tag{BCT1}
\]
where \(K^+\) includes all nearest neighbors in the whole lattice. The root diagonal makes the numerator and denominator positive. Independently of this FK sample, use the original infinite critical free double-vacuum current pair. Write \(O_t=\mathbb Z^3\setminus B_{t-1}\), \(q_T(K)=P_\infty^{\mathrm{vac}^2}(U\not\leftrightarrow O_t)\), and \(Q_{R,T}=E_{\nu^f_{R,T}}q_T(K)\). Connections allow a path of length zero. Thus \(\mathrm{GOOD}=\{U\subset B_{t-1}\}\), \(\mathrm{BAD}=\mathrm{GOOD}^c\), and \(q_T(K)=0\) on BAD.

For any fixed finite connected \(U\ni0\) with \(U\subset B_{t-1}\), define
\[
 \partial B_t=B_t\setminus B_{t-1},\qquad
 E_t(U)=\{av:a\in U,\ v\in\partial B_t,\ a\sim v\},\qquad
 M_t(U)=|E_t(U)|,
 \qquad
 c_\beta=\sinh^2\beta\,e^{-22\beta}>0,\quad
 \kappa_\beta=\operatorname{sech}^2\beta\in(0,1).
 \tag{BCT2}
\]
Each edge in \(E_t(U)\) is counted once, with its unique endpoint in \(U\) written first. This count is used only on GOOD when \(U=K^+\).

### A lower bound for every surviving exact head

Use any TSB rooted spanning-tree pruning order \(a_1,\ldots,a_N\) of \(U\), ending at \(0\). Let \(1\le\ell\le\min(N,\lfloor t/4\rfloor)\), and let \(V=\{a_{N-\ell+1},\ldots,a_N\}\) be its terminal suffix. TSB4 gives \(V\subset B_{\ell-1}\). This includes TSB's choice \(\ell=\min(k_*(t),N)\). Put \(W_i=\{a_{i+1},\ldots,a_N\}\); all original later seeds, including \(V\), remain in every head deletion.

For an integer outer radius \(L\ge t\), let \(H_L=B_L\), \(D_i=H_L\setminus W_i\), and \(B^{\mathrm{tar}}_{L,t}=B_L\setminus B_{t-1}\). All vertex deletions are induced with inherited coupling \(\beta\). Normalize \(Z_H=2^{-|H|}\sum_\sigma\exp(\beta\sum_{e\in E(H)}\sigma_{e_-}\sigma_{e_+})\); isolated vertices and the empty graph contribute one. Use the established ratio \(r_H(C,W)=Z_{H\setminus C}Z_{H\setminus W}/(Z_HZ_{H\setminus(C\cup W)})\). The exact head is
\[
 \mathcal H_{L,\pi,\ell}(U,t)=
 \sum_{i=1}^{N-\ell}
 E_{D_i}^{\mathrm{vac}^2}
 \left[
  \mathbf1_{\{C_{D_i}(a_i)\cap B^{\mathrm{tar}}_{L,t}\ne\varnothing\}}
  r_{H_L}(C_{D_i}(a_i),W_i)^2
 \right].
 \tag{BCT3}
\]
The components in these expectations are sampled under their displayed cavity laws. This is the exact nonnegative head underlying TSB, with no replacement by a common sample on \(H_L\).

Fix \(e=av\in E_t(U)\), and set \(C_e=\{a,v\}\). Since \(|a|_\infty=t-1\), the vertex \(a\) cannot lie in \(V\subset B_{\ell-1}\); it is a head seed. Also \(C_e\cap U=\{a\}\), so \(C_e\) misses the later set \(W_i\) belonging to this seed.

On the induced two-vertex graph \(C_e\), each vacuum current has even multiplicity on its one edge and total partition \(\cosh\beta\). Their union is connected exactly when the two counts are not both zero. Its connected internal weight is therefore \(\cosh^2\beta-1=\sinh^2\beta\). The complete-component factorization from OCB11/TSB2 gives
\[
 P_{H_L}^{\mathrm{vac}^2}(C_{H_L}(a)=C_e)
 =\sinh^2\beta\left(\frac{Z_{H_L\setminus C_e}}{Z_{H_L}}\right)^2
 \ge c_\beta.
 \tag{BCT4}
\]
Here is the uniform finite proof of the last step. An adjacent pair in a graph of maximum degree six has at most eleven incident edges. At each fixed configuration outside \(C_e\), the normalized sum over its two spins of the incident interaction exponential is at most \(e^{11\beta}\). Integrating the exterior spins gives \(Z_{H_L}\le e^{11\beta}Z_{H_L\setminus C_e}\). No lower bound for an auxiliary response, current-law monotonicity, or numerical value of \(\beta_c\) is used.

The same internal connected weight occurs in \(D_i\). Exact division of the two component probabilities yields
\[
 \begin{aligned}
 &E_{D_i}^{\mathrm{vac}^2}
 \left[\mathbf1_{\{C_{D_i}(a_i)=C_e\}}r_{H_L}(C_e,W_i)^2\right]
 =P_{H_L}^{\mathrm{vac}^2}(C_{H_L}(a_i)=C_e)\ge c_\beta,\\
 &\hspace{25mm}
 \mathcal H_{L,\pi,\ell}(U,t)\ge c_\beta M_t(U).
 \end{aligned}
 \tag{BCT5}
\]
For a fixed seed, the different two-vertex component events are disjoint. Different seeds cannot specify the same pair, because each such pair has exactly one vertex in \(U\). Hence summing the displayed contributions is legitimate; no independence of these events is asserted. They are already complete components and each has only one seed contact. The squared ratio and the actual cavity probability combine into the displayed full-graph probability. Looking only at attenuation of the ratio would omit the accompanying change of component law.

For each fixed \(U,t,\pi,\ell\), every finite first-exit head estimate used in TSB dominates BCT3. Its cut lists are finite, and its second spin correlations converge in the fixed finite-hole free exhaustion. Passing those finite upper estimates to \(L\to\infty\), and then taking TSB's finite infimum over admissible orders and head sets, preserves BCT5. In the notation of TSB14–15 this proves
\[
 h_T(K)\ge c_\beta M_t(K^+)\quad(K\in\mathrm{GOOD}),\qquad
 \int_{\mathrm{GOOD}}\min\{1,h_T(K)\}\,d\nu^f_{R,T}
 \ge
 \int_{\mathrm{GOOD}}\min\{1,c_\beta M_t(K^+)\}\,d\nu^f_{R,T}.
 \tag{BCT6}
\]
If the head is empty then all vertices lie in \(B_{\ell-1}\), so \(M_t(U)=0\), consistently with this bound. No infinite full-component count is passed through exhaustion. For the selected two-vertex events one could also use their finite incident-edge cylinder descriptions once \(L\ge t+1\), together with TSB6.

### The joint nonconnection event retains the same obstruction

A joint-event estimate does not make the boundary-contact sector small automatically. In \(H_L\), failure of every connection from \(U\) to \(B^{\mathrm{tar}}_{L,t}\) requires both current counts to vanish on every edge of \(E_t(U)\). Therefore
\[
 P_{H_L}^{\mathrm{vac}^2}
   (U\not\leftrightarrow B^{\mathrm{tar}}_{L,t})
 \le
 \left(\frac{Z_{H_L\setminus E_t(U)}}{Z_{H_L}}\right)^2
 \le \kappa_\beta^{M_t(U)} .
 \tag{BCT7}
\]
Deletion in the middle expression is edge deletion on the common vertex set. To prove its last inequality, add the deleted edges one at a time. In each intervening zero-field ferromagnetic graph \(G\), the exact single-edge formula is
\[
 \frac{Z_{G+e}}{Z_G}
 =\cosh\beta\,\bigl[1+\tanh\beta\,G_G(e_-,e_+)\bigr]
 \ge\cosh\beta .
 \tag{BCT8}
\]
The correlation is nonnegative, including disconnected endpoints. Multiplication over the \(M_t(U)\) edges proves BCT7. This proof does not assume that their zero-count events are independent.

At fixed \(U,t\), first exit identifies the connection event in BCT7 with a cylinder on \(E(B_t)\); the simultaneous zero-count event is another finite cylinder. The actual local-current convergence in TSB6 passes the finite inequality to the original infinite double-vacuum law. At fixed \(R,T\) the FK sample has only finitely many possible root sets. Apply the result to each GOOD set and then average in the unchanged original bias, retaining zero on BAD:
\[
 q_T(K)\le\kappa_\beta^{M_t(K^+)}
 \quad(K\in\mathrm{GOOD}),\qquad
 Q_{R,T}\le
 \int_{\mathrm{GOOD}}\kappa_\beta^{M_t(K^+)}\,d\nu^f_{R,T}.
 \tag{BCT9}
\]
This is an upper bound for \(Q_{R,T}\). A proposed positive floor for \(Q_{R,T}\) would require a positive lower bound for this same original spatial average; BCT9 does not supply one. Neither GOOD nor its complement has been renormalized.

### A supported calibration and the remaining scope

For each \(t\ge4\), the exact FK root set \(K_t=B_{t-2}\) has strictly positive probability in the actual finite free FK law on \(B_t\). One witnessing configuration opens all edges internal to \(B_{t-2}\) and closes its entire cut; every prescribed finite FK configuration has positive weight since \(0<1-e^{-2\beta}<1\). The original root-mass multiplier \(|K_t\cap B_R|/\chi^f_{R,T}\) is also positive for every allowed \(R\), because the physical root belongs to both sets. Thus \(K_t\) has positive mass in the original \(\nu^f_{R,T}\) at each fixed scale.

Its lattice enlargement \(U_t=K_t^+\) is a connected GOOD set. The vertices of \(U_t\) adjacent to \(\partial B_t\) are exactly its six faces with normal coordinate \(\pm(t-1)\) and two remaining coordinates between \(-(t-2)\) and \(t-2\). These face lists are disjoint and each vertex contributes one outward edge. Consequently
\[
 M_t(U_t)=6(2t-3)^2,\qquad
 h_T(K_t)\ge6c_\beta(2t-3)^2,\qquad
 q_T(K_t)\le\kappa_\beta^{\,6(2t-3)^2}.
 \tag{BCT10}
\]
The exact head grows on this geometry and the actual joint crossing probability tends to one. This distinguishes a genuine single-contact obstruction from a mere overcount that disappears on merging repeated contacts.

No lower bound uniform in scale has been proved for \(\nu^f_{R,T}(K=K_t)\), or for any larger sector with large \(M_t(K^+)\). The example is inside the support at each finite scale, not a counterexample to an original averaged floor or a constructed collapse family. Nor does it exclude a useful joint estimate on a sufficiently deep-interior subfamily after that subfamily has been paid in the original bias. The statements here give no new upper payment of the surviving head or BAD probability, no Binder floor, and no non-Gaussian conformal scaling limit.

The order of limits remains fixed \(R,T,K\) and finite head choices, then outer current exhaustion, then the finite original FK average, and only afterward any all-real-scale \(R\to\infty\) with one fixed \(T=cR\). No quantitative exhaustion rate or infinite partition quotient is introduced.

**Sources and construction roles.** At the fixed adopted checkpoint, TSB is actual canonical blob 4cac21dc77ab45665ce3daaae9d1d378354e9604, 20,428 B /256 LF, SHA256 653aba1eeaa46fafc655afd6868374eadca97d004fc0c4989bcd3ae3df52e35e; energy_bridge personally read its complete current body. The retained complete [OCB](ordered-seed-vacuum-cavity-bound.md) source is 22d9c2ca86489a9ea126eb287dfcda978c2ecca3, 36,435 B /321 LF, SHA256 85947cc56ac4e8e125f7338e28aefb16acd9ce9686c739a9d9adc13599a6ee77. Their exact component ratios, finite first-exit comparison, local-current passage and original FK bias are credited inputs. No new primary-paper read or unread CCE formula is adopted here. Energy_bridge constructed the single-contact pair bound and its head and support consequences; root independently reconstructed the direct-edge zero-count bound before receiving that derivation. Both are construction contributors, not independent reviewers. All mathematics is hand derived; only source/text/identity handling has used tools. This complete section and independent backups are held in memory; no external write is authorized by it.

## Joint scope and review boundary

The response upper bound excludes a uniform positive pointwise divisor on every supported original thin head component. The contact calculation is a lower bound on the exact head and an upper bound on Q. Each supported configuration has strictly positive probability at its own fixed scale; no scale-uniform mass for either geometry is proved. Consequently neither example refutes an annealed, controlled-sector or capture estimate. BAD probability, the surviving original head average or another valid original Q-floor route, and the separate fixed-normalization/full-field/conformal requirements remain unpaid.

Root has read the complete integrated body, and all three contributors retain their constructive roles. No author's source intake or prior review of a different manuscript counts as an independent review of this manuscript. The full raw is prepared for a separate nonauthor review; any later canonical copy may append explicit preservation/history navigation while leaving every mathematical assertion and display intact. No mathematical program, enumeration, simulation or symbolic/formal checker was run. All preparation and identity operations are distinct from proof review and from any subsequent path/tree/commit/ref publication. This final paragraph records the original author freeze and its then-current source/execution scope. The exact raw was subsequently saved as 2b9874656a47dbb2b019c66b3ca64013b78fd7fb and fully read back at 2026-10-09 13:41:36 UTC. Its separately actual complete raw-review prefix is 325f377691ebd873333f37c70c11da26ff792d59, 36187 B /264 literal LF, SHA-256 450f48035acce68abac80ff0f36d956a1a5ac676d3491e8b1b28861fa4f0d67b, read back at 2026-10-09 14:05:31 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
