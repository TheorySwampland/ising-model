# A weighted native initial-magnetization budget and conditional channel comparison

Adopted in Ising 3.3.3, batch 49, after the [complete independent review](review-weighted-native-initial-magnetization.md). This controls the original native weighted initial-magnetization cost and compares additional complete channel gains after the same hard record. It does not prove native recovery. The frozen proof is unchanged; [exact sources and roles](../input/native-and-retained-source-audit.md).

2026-10-08 UTC. Ising 3.3.3 scratch manuscript, written by the old-unit investigator from a proof seed supplied by the coordinating root. This is an author contribution, not a nonauthor review. The root proposed the normalized-DSS/total-covariance inequality and its native weighted sum; this manuscript supplies the finite observation hypothesis, complete channel proof, target envelope, and ordered actual-law passages. Independent review is required before adoption.

The finite channel replacement and monotone half-jump mechanism are credited to published EG/BL and peer PI/NPR; the native full-posterior upper bound is NP/NPR, not a new current theorem. At the fixed peer checkpoint 3b4b2841bb510f558d2b5cb12cfe517d3673e23d, PI §10 explicitly leaves the weighted initial-native cost uncontrolled. We control that cost by the original fourth defect. We do not bound it by the zero-background square-row budget alone, and do not prove recovery from native sites.

## NI1. Finite local observations and the weighted covariance theorem

Let \(\mu\) be a finite, zero-field pair-Ising ferromagnet with finite nonnegative couplings. Put \(G_{ij}=E_\mu\sigma_i\sigma_j\). An admissible initial observation \(O\) means an observation of this original spin sample whose conditional law, for almost every observation value, is the same pair model with additional real single-site fields and signed hard pins. The spin marginal before observation remains exactly \(\mu\). Independent geometric metadata and a geometry-selected hard-spin record are included. A product of single-site likelihoods, including Gaussian or erasure observations, is another example. Arbitrary observations that generate multi-spin interactions are not included by this definition.

Set
\[
 m_i=E[\sigma_i\mid O],\qquad r_i=E m_i^2,\qquad
 R_{ij}=E(m_i m_j).
 \tag{NI1}
\]
For every \(i,j\),
\[
 \boxed{\quad G_{ij}\max\{r_i,r_j\}\le R_{ij}\le G_{ij}.\quad}
 \tag{NI2}
\]
In particular, for every deterministic \(w_i\ge0\), with
\[
 X_w=\sum_iw_i\sigma_i,\quad V_w=EX_w^2>0,\quad
 F_i=\sum_jw_jG_{ij},\quad
 P_w(O)=E|E[X_w\mid O]|^2,
\]
one has the exact coefficient-one budget
\[
 \boxed{\quad \sum_iw_iF_i r_i\le P_w(O)\le V_w.\quad}
 \tag{NI3}
\]
No Dobrushin condition, dimension, source separation, or small observation strength enters these finite statements. The positive coefficients \(w\) are essential to the stated summation; a signed source cannot replace this positive envelope.

### Proof of NI2 and NI3

Fix a realization of \(O\) at which \(i\) is not pinned. Let \(m_i(O)\) be its conditional mean. Binary regression gives
\[
 \operatorname{Cov}(\sigma_i,\sigma_j\mid O)
 =(1-m_i(O)^2)
 \frac{E[\sigma_j\mid O,\sigma_i=+1]
       -E[\sigma_j\mid O,\sigma_i=-1]}{2}.
 \tag{NI4}
\]
The original Ding--Song--Sun Theorem 1.1, with a nonnegative infinite perturbation only at \(i\), bounds the half-difference in NI4 by \(G_{ij}\). Its reference has zero field on the original graph. The background may have arbitrary signed fields and common signed pins elsewhere. Ferromagnetic monotonicity bounds the half-difference below by zero. If \(i\) is pinned the covariance vanishes, so the same bound holds without division. Thus
\[
 0\le\operatorname{Cov}(\sigma_i,\sigma_j\mid O)
 \le G_{ij}(1-m_i(O)^2).
 \tag{NI5}
\]
Original zero means and total covariance imply
\[
 G_{ij}=E\operatorname{Cov}(\sigma_i,\sigma_j\mid O)+R_{ij}.
\]
Averaging NI5 proves the \(r_i\) lower bound and the upper bound; symmetry gives the \(r_j\) bound. In particular, this is an entrywise assertion, not a claimed Loewner ordering by a nonsymmetric matrix. When \(\sigma_i\) is measurable in \(O\) for the whole experiment, \(R_{ij}=G_{ij}\); if it is pinned only on some random branches, this equality is not asserted after averaging all branches.

Finally \(P_w(O)=\sum_{i,j}w_iw_jR_{ij}\), since \(EX_w=0\). Multiply the \(r_i\) part of NI2 by \(w_iw_j\), sum, and use projection contraction. This proves NI3. All diagonal terms, including \(G_{ii}=1\), are retained.

The primary setup and Theorem 1.1/(1.3) were directly reopened at https://arxiv.org/html/2107.09243v3, introduction lines 48--66, on this date. This checks the signed infinite-pin scope used above. The theorem's primary proof retains its previously audited status; no new proof audit of all of DSS is claimed.

## NI2. The weighted cost for a general initial observation

Assume a positive constant \(\lambda\) satisfies \(F_i\le\lambda\) for all observation sites and let \(0\le\pi_i\le\alpha w_i/\lambda\). Set \(d_i=F_i/\sqrt{V_w}\). NI3 gives
\[
 \boxed{\quad
 \sum_i\pi_i d_i^2r_i
 \le\frac{\alpha}{\lambda V_w}\sum_iw_iF_i^2r_i
 \le\frac{\alpha}{V_w}\sum_iw_iF_i r_i
 \le\alpha\,\frac{P_w(O)}{V_w}.
 \quad}
 \tag{NI6}
\]
For a finite source one can always choose \(\lambda\ge\max_iF_i\); the actual Gaussian-source calibration below has exactly its prescribed \(\lambda\). Zero weights cause no division: their observation probabilities are zero.

This is not a sitewise smallness theorem for \(r_i\). Already observed sites can have \(r_i=1\). Nor does it bound the cost by \(\beta_i=\sum_{j\ne i}\pi_jG_{ij}^2\) alone. Its new control is the original source's complete initial posterior energy.

## NI3. Full erasure/Gaussian comparison after an initial observation

Let \(\Phi\) be any deterministic real target satisfying the weighted spin-Lipschitz bound
\[
 |\Phi(\sigma)-\Phi(\tau)|\le\sum_x b_x|\sigma_x-\tau_x|,
 \qquad b_x\ge0,\qquad A_i=\sum_xb_xG_{xi}.
 \tag{NI7}
\]
Take a finite set \(I\) of additional observation sites. Independently of all initial-observation randomness and spins, sample independent flags \(B_i\) and independent standard Gaussian noises \(Z_i\). Use
\[
 \mathsf E=(B_i,B_i\sigma_i)_{i\in I},\quad
 \mathsf G=(\sqrt{s_i}\sigma_i+Z_i)_{i\in I},\quad
 s_i=\frac{\pi_i}{1-\pi_i},\quad 0\le\pi_i\le\tfrac12 .
 \tag{NI8}
\]
Every Gaussian coordinate in \(I\) is present. The erasure record retains all flags, including failures. \(O\) is available in both experiments. Define the energy increment beyond the same initial observation by
\[
 \mathcal J_\bullet(\Phi\mid O)
 =E\left|E[\Phi\mid O,\mathsf\bullet]-E[\Phi\mid O]\right|^2.
 \tag{NI9}
\]
With \(r_i\) from NI1 and \(\beta_i=\sum_{j\in I,\ j\ne i}\pi_jG_{ij}^2\), the finite theorem is
\[
 \boxed{\quad
 -\sum_{i\in I}\pi_i s_iA_i^2
 \le\mathcal J_E(\Phi\mid O)-\mathcal J_G(\Phi\mid O)
 \le\sum_{i\in I}\pi_iA_i^2r_i+
       2\sum_{i\in I}\pi_iA_i^2\beta_i.
 \quad}
 \tag{NI10}
\]
The same difference equals the difference of the total centered posterior energies given \((O,\mathsf E)\) and \((O,\mathsf G)\), or of their uncentered squared posterior means. The common initial squared posterior and prior mean square cancel exactly. No assumption \(E\Phi=0\) is needed.

### Normalized target half-jump

Condition on the initial record and any partial hybrid record. Its posterior is still the original pair model with real fields and signed pins: each Gaussian likelihood is a single-site field, because \(\sigma_i^2=1\). At an unpinned next site, couple its plus/minus conditional spin laws monotonically by common heat-bath updates. In this coupling NI7 and normalized DSS give
\[
 |a_i|:=
 \left|\frac{E[\Phi\mid\mathrm{past},\sigma_i=+1]
             -E[\Phi\mid\mathrm{past},\sigma_i=-1]}2\right|
 \le A_i.
 \tag{NI11}
\]
An already pinned spin has no new channel gain and is assigned \(a_i=0\). Common pins of either sign do not break the ordered coupling. No lower bound on a conditional spin variance is needed.

### One-site comparison and the initial term

Let \(m=E[\sigma_i\mid\mathrm{past}]\) and \(v=1-m^2\). Binary regression identifies an additional spin-\(i\) channel's target gain as \(a_i^2\) times its spin gain. The erasure spin gain is \(\pi_i v\). For the Gaussian spin gain write \(M(s,m)=E(m_s-m)^2\), using the innovation equation \(dm_t=(1-m_t^2)dW_t\). Itô isometry and \(E(1-m_t^2)=v-M(t,m)\) give \(M(s,m)\le sv\). The scalar optimal linear Gaussian predictor gives \(M(s,m)\ge sv^2/(1+sv)\). At \(s=\pi/(1-\pi)\),
\[
 -\pi s\le\pi v-M(s,m)
 \le\frac{\pi v m^2}{1+sv}\le\pi m^2.
 \tag{NI12}
\]
This reproduces the credited EG/PI/LG local mechanism, now started with \(O\).

For the hybrid background excluding \(i\), reveal the other channels after \(O\). A spin-\(j\) erasure increases the prediction energy for \(\sigma_i\) by at most \(\pi_jG_{ij}^2\), and a Gaussian coordinate by at most \(s_jG_{ij}^2\). The normalized DSS bound is uniform over the initial fields and pins. Martingale orthogonality therefore gives
\[
 E|E[\sigma_i\mid O,\mathrm{other\ hybrid\ channels}]|^2
 \le r_i+2\beta_i.
 \tag{NI13}
\]
Only one channel of either type occurs at each \(j\). No additional survival factor is needed; pins merely make the corresponding gain zero. Adjacent hybrid experiments have identical background marginals. Apply NI12, use \(|a_i|\le A_i\), average NI13, and telescope. This proves NI10. The random half-jump, initial magnetization and background are not assumed independent.

## NI4. Signed vector targets and the native source budget

For a finite vector of deterministic signed sources \(v_{\ell,x}\), put
\[
 T_\ell=\frac{\sum_xv_{\ell,x}\sigma_x}{\sqrt{V_w}},
 \qquad |v_{\ell,x}|\le C_\ell w_x .
\]
If \(f\) is globally \(L\)-Lipschitz for the Euclidean norm, then \(\Phi=f(T)\) satisfies NI7 with
\[
 b_x=\frac{L}{\sqrt{V_w}}
       \left(\sum_\ell v_{\ell,x}^2\right)^{1/2}
 \le \frac{B w_x}{\sqrt{V_w}},\qquad
 B=L\left(\sum_\ell C_\ell^2\right)^{1/2}.
 \tag{NI14}
\]
Consequently \(A_i\le B d_i\). Constants in \(f\) have no effect. Data-dependent targets or source coefficients are not covered.

For a finite zero-field model and nonzero \(w\ge0\), sample the original ordered source pair with mass \(w_aw_bG_{ab}/V_w\), including \(a=b\), then its original sourced current. Let \(C\) be its complete marked odd-edge component record and \(S(C)\) its vertex set. At a repeated mark the parity source is empty but the physical root is retained; it may be isolated. This is precisely the original native law \(Q_w\). The physical spin sample and all channel randomness are independent of \(C\). Define the hard record
\[
 H=\sigma(C,\sigma_{S(C)}),\qquad
 \delta_w=-\frac{\kappa_4(X_w)}{2V_w^2},\qquad
 \theta_w=2\delta_w-\delta_w^2 .
 \tag{NI15}
\]
The adopted NP1--NP15/NPR8 theorem gives \(0\le\delta_w\le1\) and
\[
 \frac{P_w(H)}{V_w}\le\theta_w.
 \tag{NI16}
\]
Its full posterior bound, not only its optimal linear Schur energy, is required. It uses the physical two-sourced-current meeting defect; two augmented components are not substituted for this law.

Combining NI6, NI10 and NI14 yields
\[
 \boxed{\quad
 \sum_i\pi_i d_i^2 r_i^{\rm nat}\le\alpha\theta_w,\qquad
 -B^2\sum_i\pi_i s_i d_i^2
 \le\mathcal J_E(\Phi\mid H)-\mathcal J_G(\Phi\mid H)
 \le B^2\alpha\theta_w+
       2B^2\sum_i\pi_i d_i^2\beta_i .
 \quad}
 \tag{NI17}
\]
This closes the particular weighted starting-magnetization cost isolated in PI §10. It does not discard that cost or replace the hard native record by an independent product mask.

## NI5. Actual critical law, all real widths, and the SQ refinement

Use the prescribed infinite critical free nearest-neighbor Ising state on \(\mathbb Z^3\). At every fixed real \(N\ge1\), keep its original full Gaussian source and actual variance normalization:
\[
 w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
 F_i=\sum_xw_xG(i,x),\quad \lambda=F_0,\quad
 V=\sum_{i,j}w_iw_jG(i,j),\quad d_i=F_i/\sqrt V.
 \tag{NI18}
\]
The discrete Gaussian has a nonnegative Fourier series. Multiplying it by the positive covariance spectral measure shows that \(F\) is positive definite, so \(0\le F_i\le F_0=\lambda\). This is the all-real-width Gaussian convolution fact already used in PI16 and own Gaussian-source work. Also \(\lambda\ge1\).

Take \(s_i=\alpha w_i/\lambda,\ \pi_i=s_i/(1+s_i)\), with \(0<\alpha\le\alpha_0\le1\). Then \(\pi_i\le1/2\). Weighted Schur and \(dd^\top\preceq G\) give
\[
 \sum_i\pi_i d_i^2\le\alpha,\qquad
 \beta_*:=\sup_i\sum_{j\ne i}\pi_jG_{ij}^2\le\alpha,\qquad
 \sum_i\pi_i s_i d_i^2\le\alpha^2/\lambda .
 \tag{NI19}
\]
The square-row bound uses \(G_{ij}^2\le G_{ij}\) and \(F_i\le\lambda\). It is not a new susceptibility or exponent input.

Sample exactly the infinite native \(C_N\) under the same ordered-source law, independently of the infinite spin sample and channel randomness. Keep \(H_N=(C_N,\sigma_{S_N})\), all erasure flags and all Gaussian coordinates. The finite statements pass as detailed below, giving at every real width
\[
 \boxed{\quad
 -B^2\frac{\alpha^2}{\lambda_N}
 \le \mathcal J_E(f(T)\mid H_N)-\mathcal J_G(f(T)\mid H_N)
 \le B^2\alpha\theta_N+2B^2\alpha\beta_*,
 \quad
 \sum_i\pi_i d_i^2r_i^{\rm nat}\le\alpha\theta_N.
 \quad}
 \tag{NI20}
\]
In particular the crude all-real upper error is \(B^2(\alpha\theta_N+2\alpha^2)\). There is no Binder-smallness premise for this inequality.

On the original SQ list, the separately proved GLM9--GLM10 square budget gives \(\beta_*\le C\alpha\sqrt{1+\log N}/N\). Hence
\[
 \boxed{\quad
 -B^2\alpha^2/\lambda_N
 \le \mathcal J_E-\mathcal J_G
 \le B^2\alpha\theta_N+
       CB^2\alpha^2\frac{\sqrt{1+\log N}}N .
 \quad}
 \tag{NI21}
\]
GLM10 also includes the diagonal and hence bounds \(\pi_*\) by the same \(C\alpha\sqrt{1+\log N}/N\). Since \(s_i\le2\pi_*\), NI19 bounds the magnitude of the negative term by \(CB^2\alpha^2\sqrt{1+\log N}/N\) as well. Thus, for fixed \(\alpha>0\), along any Binder-vanishing subsequence of this same SQ list, the difference tends to zero. Such a subsequence is not asserted to exist. If one divides by \(\alpha_N^3\), these displayed estimates require both \(\theta_N/\alpha_N^2\to0\) and \(\alpha_NN/\sqrt{1+\log N}\to\infty\); plain \(\delta_N\to0\) does not imply the first requirement for a vanishing strength schedule.

## NI6. Ordered passages and what is actually conditioned on

The finite identities need no limiting argument. For the actual critical theorem, the native law itself is the already constructed law in NP §7: first free outer exhaustion at fixed source marks, then summable source mixtures at fixed width. Its complete finite marked odd component is obtained through the adopted fixed-source current localization; an auxiliary vacuum may justify finiteness but is integrated out. It does not enter the physical spin observation.

For the new spin-channel passage, fix \(N,\alpha\) and this exact independently sampled infinite record \(C_N\). Set \(S_L=S_N\cap\Lambda_L\). At fixed \(L\), conditioning on the metadata makes \(S_L\) one of finitely many subsets of \(\Lambda_L\). Each hard-spin posterior is an ordinary finite pin conditioning of the prescribed spin state.

First fix finite target/source support and finite added-channel set \(I\), as well as \(L\), and exhaust the free outer spin boxes. For every possible \(S_L\), finite-spin atom probabilities converge and their limiting pin denominators are positive by finite energy. Gaussian observations involve a fixed finite mixture of means. On compact observation sets their densities stay positive, and uniformly Gaussian tails dominate the bounded finite-target posterior energies. Thus all energies in NI3 and NI10 pass. The finitely many sets \(S_L\) and their independently supplied probabilities cause no change of spin law. This proof does not resample a finite-volume native current to approximate \(C_N\).

Next remove deterministic target and positive-source cutoffs at fixed \(N,L,I\). For \(w\in\ell^1\) and the envelope NI14, target errors are bounded uniformly over configurations by
\[
 \frac{B}{\sqrt V}\sum_{x\notin J}w_x\longrightarrow0.
 \tag{NI22}
\]
The same deterministic tail controls \(X_w\), \(F_i\), and \(V_w\). Conditional expectations contract \(L^2\), so the posterior energies converge. One may first prove NI3 with the truncated positive source, then take this limit; no finite-box claim about the maximum of a truncated convolution is needed. The inequality \(F_i\le\lambda_N\) is used only after reaching the prescribed infinite state and full source.

Now increase \(L\). The sigma-fields \((C_N,\sigma_{S_L})\) increase to \(H_N\); their conditional expectations converge in \(L^2\), both alone and after any fixed added-channel record. In particular \(r_i^{(L)}\uparrow r_i^{\rm nat}\) and the positive weighted sums pass by monotone convergence. The full NP bound NI16 applies to the limit and bounds every earlier projected energy as well. This avoids an unsupported interchange of a growing-source current limit with a scale limit.

Finally increase \(I\) to \(\mathbb Z^3\). Couple all flags and noises once. Increasing sigma-fields give convergence of the complete centered posteriors and hence of the increments NI9. Their common \(H_N\) term remains fixed. All right-hand budgets are bounded by the full deterministic sums already proved. At fixed \(N\), \(\sum_i\pi_i<\infty\), but all failure flags remain part of the record; the full Gaussian noise sequence need not be \(\ell^2\)-valued. Only after these passages is \(N\) varied, or restricted to SQ.

The same route extends NI3 to countably generated local-channel observations whenever increasing finite admissible observation sigma-fields generate the declared record: bounded spin martingales and source \(\ell^1\) tails suffice. No general theorem for arbitrary infinite multi-spin conditioning is asserted.

## NI7. Source roles, scope and open recovery problem

The proof seed NI2--NI6 and its application to the PI §10 cost are credited to the coordinating root. This author's contribution is the complete finite theorem, conditional channel reconstruction, actual-law limit proof and target/scope statement. The original normalized-DSS theorem, the EG one-site calculation, BL ordered coupling, peer PI5/NPR4--NPR8, and NP full native prediction theorem retain their original authorship.

The fixed source identities accompany this draft. Fresh readings for this manuscript were the full own LG, peer PI §10 and its relevant finite/actual-law definitions, NPR §§2--3, NP §§2--4 and §7, and GLM9--GLM13. Their previous complete audits are retained; no fresh review of NP's entire ancestral current chain or GLM's full spatial history is claimed. The normalized DSS setup and main theorem were directly reopened. The earlier complete fixed-3b4b peer intake identifies exactly which primary and ancestor scope was previously checked.

Before writing, the visible repository and these exact peer caches were searched for the weighted initial/native and total-covariance formula. The fixed PI §10 explicitly leaves this cost uncontrolled. GitHub code-search queries returned no hits even for the known PI filename, so those empty results are not evidence of global absence. We claim the displayed rigorously derived continuation of this checked interface, not historical first discovery of a general covariance observation.

This compares two complete weak channels after the same original hard native observation. It does not estimate the gain from adding the hard native observation to a full weak channel, does not upper-bound deletion loss of the full Gaussian channel outside native sites, and does not identify the hard native record with a mask. Small native energy and large complete bulk energy are compatible with NI20. The native recovery upper bound, positive critical fourth amplitude, original retained-boundary CP17, fixed-power full-limit uniqueness and complete conformal covariance remain open.
