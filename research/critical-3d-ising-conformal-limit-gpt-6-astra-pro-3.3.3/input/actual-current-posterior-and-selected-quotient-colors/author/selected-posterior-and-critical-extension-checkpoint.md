# Actual hidden selection preserves the conditional physical colors

Working checkpoint by /root/positive_response_recovery, unit Ising 3.3.3. Written after the actual WMJ author acceptance froze at 2026-10-12T22:28:01.843882+00:00. The new conditional-independence idea had been hand-checked before that reception pause and was disclosed as unsaved and unproved in the reception ledger; the proof below was assembled after the pause. This is not an addition to WMJ, QRC or their reviews. It has no independent review vote and proves no positive J floor.

The earlier AP1–7 checkpoint was already saved before the pause. After it, I reread CFK's full 350 LF again in 4b4062 and 43d75e to check the critical contract rather than silently extending its displayed pair-source statement. The CQA 68-LF formation checkpoint had been personally read before WMJ formation; its finite conditional-color observation is credited, not claimed new here. I have not yet read any later CQA main or review, nor any new peer posterior/rank paper in this post-WMJ route.

## 1. The exact posterior on complete components

For a finite graph at positive couplings and a feasible even source A, let kappa_{A,Omega} be exactly the posterior of the two original integers described in AP section 2. It first samples a uniform A-boundary parity flow eta on Omega, then the actual edge integers with the modified even zero weight, then a uniform vacuum parity alpha on the actual positive support omega, and finally the original binomial allocation counts of n_2. No fresh current or replacement Bernoulli support is used.

AP1 gives a joint factor whose dependence on q at fixed Omega is confined to the closed q-agreement edges. Its remaining N factor and the allocation kernel do not depend on q. The first signs epsilon were appended after Omega and have the same fair component kernel for every N. Consequently, for the actual sourced-plus-vacuum construction,
\[
 {\cal L}(n_1,n_2\mid q,\Omega,\epsilon)
       =\kappa_{A,\Omega}.
 \tag{CS1}
\]
This is an independence statement about the hidden current posterior conditional on Omega. It is not independence of q colors conditional on Omega.

The posterior factors over Omega components: eta on each finite component has boundary A intersect that component; the edge integers have the stated independent conditional laws; alpha has independent uniform vacuum-flow restrictions on the distinct positive-support components. The parity spaces retain all cycles, and the vacuum restriction is not replaced by total parity.

## 2. Explicit critical completion for every fixed finite even A

CFK Section 5 supplies the actual critical base law B_c, local convergence from free boxes, and finiteness of every complete Omega component. Its complete-root conclusion also holds with the internal open-edge set retained: each specified finite connected subgraph with closed complete edge boundary is a local event, and these countable limiting states have total mass one. Jointly adjoining any fixed finite local observation preserves that total-variation conclusion.

Fix a finite even A before the outer-volume limit. Its critical spin correlation g_c(A) is strictly positive. One may pair its vertices, choose fixed finite joining paths, use the positive path lower bounds for each pair correlation, and apply the ferromagnetic product inequality to their spin monomials. This gives a positive constant c_A below g_Lambda(A) for every sufficiently large box containing those paths. Empty A has correlation one. This is a fixed-source constant; it is not uniform as A moves or its diameter grows.

The exact finite source output AP2 is B_{A,Lambda}=1_{F_A(Omega)} B_Lambda/g_Lambda(A). The event F_A depends only on the complete Omega components of the fixed roots A. Complete-root convergence, with the preceding uniform bound by 1/c_A, therefore gives the actual limit
\[
 B_{A,c}(dq,d\Omega,d\epsilon)
   =\frac{1_{F_A(\Omega)}}{g_c(A)}
        B_c(dq,d\Omega,d\epsilon).
 \tag{CS2}
\]
It also gives tight tails for the complete Omega clusters of every fixed finite set T under this source law. They are bounded by c_A^{-1} times the corresponding base tail. Thus every sourced output Omega component is finite; no scale-uniform tail rate has been inferred.

The same elementary calculation as CFK F15 applies to this fixed finite A, not only its stated empty/pair cases. For a finite edge set F and z_e in [0,1],
\[
 E_{\mathbf P^A_{\Lambda}}
       \prod_{e\in F}z_e^{n_e}
 =\frac{\langle \sigma_A
       \exp\{\sum_{e=uv\in F}J_e(z_e-1)\sigma_u\sigma_v\}
          \rangle_\Lambda}
        {\langle\sigma_A\rangle_\Lambda},
 \qquad
 E_{\mathbf P^A_\Lambda}n_e\le J_e/c_A .
 \tag{CS3}
\]
The numerator is a bounded local spin observable and the denominator has the preceding positive limit. Tightness and uniqueness of the finite-edge generating functions give the actual free current law P_c^A without an extraction choice. The pair of original independent currents converges locally to P_c^A tensor P_c^empty. All vertex source constraints pass because the lattice degree is finite.

Alternatively construct a joint critical law by sampling CS2 and, on its finite Omega components, the product kernel kappa_{A,Omega}. For any finite collection of current edges and physical sites, this kernel depends only on the finitely many complete Omega subgraphs meeting their endpoints (and on A through the source inside those subgraphs). It is a probability kernel on each countable finite-subgraph state; the possible integer multiplicities need not be bounded because total-variation comparison contracts through a probability kernel. The complete-subgraph convergence therefore passes this full posterior joint law from the finite boxes. Its current marginal must coincide with the product law just identified by CS3.

Since omega is contained in Omega, every actual current component is finite under this joint law. Its complete raw-component records with internal integer counts have the same countable-state convergence: finite specified complete records are local and their limiting masses sum to one, using the Omega tail. Passing the original fair raw-color kernel through those records, then the original local augmentation coins, identifies the joint law with the actual CFK current coloring and physical augmentation. Finally the fair first signs pass through the complete Omega records. Thus CS1 holds on the genuine critical completed construction as well.

This extends the displayed CFK argument by writing the fixed-even-source proof explicitly. It does not claim priority for broad current completion; CFK itself identifies older FE/ID work with broader source scopes. It makes no assertion of total variation for a whole infinite current configuration. Its use here is to identify the conditional posterior on the already finite complete components.

## 3. Full Gaussian four-mark costs without a source inverse

Fix a real R and its complete original Gaussian w, V and lambda. All sums below retain four ordered physical labels and the original normalization. CS2 passes AP3–5 to each fixed marked source. Summing the actual marks is legitimate by positivity; alternatively truncate w with the original V held fixed and use the deterministic tail bound (W^4-W_K^4)/V^2. The original probability retains both independent pi priors and currents with sources (a triangle b, empty). The proper finite measure retains weight w_a w_b w_x w_y g_c(a triangle b triangle x triangle y)/V^2 and its own actual first source. It is not normalized into the original P.

Its unmarked output density is exactly rho_4=3rho^2-2T4, as in AP4. It is also the conditional first-replica fourth sign moment divided by V^2. Conditional Jensen and the original nonnegative-source eighth-moment bound give the actual paid estimate
\[
 E_{B_c}\rho_4^2\le \frac{\mu_c(M_w^8)}{V^4}\le105 .
 \tag{CS4}
\]
For any fixed finite T, inclusion of the actual current support in Omega now gives a source-averaged completed-root exit bound for the unnormalized proper finite measure:
\[
 N_{\rm proper}\{\exists v\in T:C_v(n_1+n_2)
                        \not\subseteq B_L\}
 \le\sqrt{105}\,
       B_c\{\exists v\in T:C_v(\Omega)
                        \not\subseteq B_L\}^{1/2}.
 \tag{CS5}
\]
The same bound holds as a finite-volume limsup after the fixed-R construction. The output source mixture has total mass 3-2delta, not one. CS4–5 pay the fixed-R source average without a hidden inverse g_c(A), but they give no growing-R tail rate and no original response lower bound. Any ordinary policy applied to these identified currents must still be its actual policy; CS5 alone does not identify two different stopped transcript laws.

## 4. The actual selected record retains the color conditional

Now use only the original P experiment, with marks M=(a,b,x,y), sources A=a triangle b, actual ordinary completed record beta and actual precolor selector j. Allow an original precolor random seed by including its actual independent-of-physical-kernel law in the record kernel; do not add a new seed or policy. Write the actual record kernel R_M(d beta | n_1,n_2), including the original completion and all original process parameters. A deterministic ordinary policy is its point-mass special case.

Define the finite record kernel
\[
 S^j_M(d\beta\mid\Omega)
   =\int \kappa_{a\triangle b,\Omega}(dn_1,dn_2)\,
       R_M(d\beta\mid n_1,n_2)\,
       j(M,n_1,n_2,\beta).
 \tag{CS6}
\]
If additional hidden precolor seed data enters j, it is retained inside this same integral. This definition uses the full true integer posterior, including its second vacuum flow, and the actual j. It is not a new freely chosen density. The genuine RPF/CMU rows obey 0 <= j <= xi(M), so S^j_M <= xi(M) S^1_M as finite measures. No pointwise source-independent bound on the resulting Omega density is asserted.

By CS1 and the exact original marked output in AP3, the selected full-field-and-record measure is
\[
 \begin{split}
 d\mathfrak F^j(M,\beta,q,\Omega,\epsilon)
  ={}&\frac{w_aw_bw_xw_yG_c(x,y)}{V^2}
       1_{\{a\leftrightarrow b\ {\rm in}\ \Omega\}}\,
       S^j_M(d\beta\mid\Omega)\,
       B_c(dq,d\Omega,d\epsilon).
 \end{split}
 \tag{CS7}
\]
Every source price and every hidden dependence is explicit. The finite measure has the same mass m=E_P j<=3 as WMJ; a new source normalization is not introduced. At a zero posterior mass, conditional probabilities are simply not formed.

Equation CS7 proves, on supported selected conditionals, that given (Omega,M,beta), the law of (q,epsilon) is exactly its old B_c conditional given Omega. Hiding M preserves the same statement. In particular epsilon remains the original independent fair component signs and q retains its actual B_c conditional law. This is now an actual precolor-selected/ordinary-record statement, not just the old unselected rho B marginal. Omega remains latent and is not added to the original Gaussian observer.

For j=1 and beta hidden, summing CS7 over x,y and a,b recovers precisely rho B_c. With general actual j one must retain S^j_M and the original priors. Their cancellation is not licensed by the unselected marginal identity.

## 5. What this really transfers to the original matrix

Let L_j(dOmega,d beta) be the exact marginal in CS7 after hiding all marks and physical colors. On B_c's finite components define r_C=W_C^2/V and
\[
 A_{CD}(\Omega)=E_{B_c}[q_Cq_D\mid\Omega].
\]
In finite volume the already observed CQA conditional color law follows directly by factoring AP1's closed-edge term: it has density proportional to exp(-sum_{C<D} J^Omega_{CD} q_Cq_D), where J^Omega_{CD} sums original edges between C and D. Its normalizer must be retained. In the infinite critical law the symbol A means the actual conditional expectation; this checkpoint does not replace it by an infinite partition function or assert uniqueness of an arbitrary conditional Gibbs specification.

The first-sign expansion used in WMJ7 now gives, after the actual q conditional average,
\[
 c_{zt}(\Omega)=
 \begin{cases}
  \displaystyle\sum_D A_{CD}(\Omega)r_D,
        & z,t\in C,\\[2mm]
  \displaystyle\frac{W_CW_D}{V}(1+A_{CD}(\Omega)),
        & z\in C,\ t\in D,\ C\ne D.
 \end{cases}
 \tag{CS8}
\]
Summable Gaussian masses justify every sum, since absolute conditional correlations are at most one. The actual hidden-j matrix is exactly E_{L_j}[c_{zt}(Omega) | beta] on positive selected record mass. This follows from CS7, not an arbitrary replacement of its latent Omega distribution.

Write P_C(beta,Omega)=sum_{z in E_beta intersect C} w_z. The same original scalar, with no change to its observer or scale, therefore satisfies
\[
 {\cal J}=\int
 \frac{
   \displaystyle\sum_C P_C^2\sum_D A_{CD}r_D
   +\displaystyle\sum_{C\ne D}
        P_CP_D\frac{W_CW_D}{V}(1+A_{CD})
      }{\lambda W_{E_\beta}}\,
       L_j(d\Omega,d\beta).
 \tag{CS9}
\]
There is no extra rho factor outside L_j, and no deletion of hidden j from its definition. In CS8 different-component terms are nonnegative, but a same-component term can be negative. For a finite two-vertex graph conditioned on Omega empty, A_12=-tanh J. Weights a,b give c_11=(a^2-b^2 tanh J)/V, negative whenever b^2 tanh J>a^2. This is a hand finite conditional calibration, not an asymptotic retained-row example. WMJ's nonnegative entry is recovered only after the entire actual latent distribution has been averaged.

Thus the selected-current conditional interface is available at exact cost, but a lower bound still has to estimate the actual L_j and the signed same-component terms together. One cannot replace L_j by a new FK law, an arbitrary convenient reweighting, or the unselected rho B law. The actual vacuum rank factor AP6–7 remains inside S^j_M for ordinary two-current answers. No positive term in CS9 has yet been shown to dominate the negative conditional terms at original macroscopic scale.

## 6. Current status and provenance

CS1 and CS6–9 are the proposed exact selected-posterior bridge. CS2–5 spell out the critical and source-average costs using the already read CFK/CCS mechanism and the original sign-moment estimate. They are handwritten proofs requiring complete independent review before adoption. The finite CQA conditional-color observation and WMJ's first-sign identity are credited inputs or directly reconstructed elementary formulas at the scopes just stated; no CQA review vote is inherited.

This working file was written before reading a later formal CQA result or any new peer source-posterior paper. The positive original J, the positive restoration part and the original non-Gaussian conformal-limit goal remain OPEN. No mathematical program, numerical enumeration, received-code execution, remote mutation or other-unit edit occurred.
