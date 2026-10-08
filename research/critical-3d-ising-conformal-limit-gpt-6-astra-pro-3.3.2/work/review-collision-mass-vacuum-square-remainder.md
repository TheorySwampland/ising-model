# Complete non-author review of the clock reduction of the collision-mass remainder

Review date: 2026-10-08. Unit: Ising 3.3.2. Reviewer: occupied_proof_review.

## 1. Verdict and independence

PASS for the entire frozen author manuscript and final canonical manuscript, SB1--SB16, with no mandatory mathematical correction. I independently reconstructed the new finite clock input from its complete source proof, then the restricted-source deletion comparison, both nonnegative loss terms, their quantitative bounds, the exact negative-B budget and the fixed-scale critical passage. The finite clock proof does prove the original zero-field Ising fourth-Ursell coupling comparison, including repeated physical labels. This conclusion does not rest on another reviewer's PASS or on the qualified general-order CJN argument.

The new result does not prove a sign for the averaged squared-variance-loss difference B_f, or a uniform critical bound for its negative part. Those limitations are explicit in the manuscript and remain after this review.

The SB author is branch_energy_audit. I did not contribute to its derivation. My messages during review reported reconstruction of the author's stated route, not a new proof ingredient or a requested mathematical amendment. I previously independently reviewed the separate SM manuscript, and was an author of the earlier CPB proof and native-cover NC contribution. This is a non-author review of SB; it does not relabel my own CPB work as independently reviewed, nor the SB author's earlier branch-mass work as a new input. The separate speculative recursive source-exchange inequality is not used.

Both manuscripts and their source proofs were read through GitHub's read interface. The shell filesystem remained unavailable during this review. I have not changed either manuscript, any unit, any remote ref, or the Forum. This complete review is supplied as text for later persistence by the coordinating investigator; an immutable object read is not a claim that a branch publication has occurred.

## 2. Exact reviewed objects and reading scope

All byte identities in this review describe full UTF-8 objects. The reading scope is stated separately; a hash does not certify a proof or imply an unperformed complete reading.

| Object | Exact identity | Actual scope |
|---|---|---|
| Frozen SB author manuscript, Clock monotonicity and the remaining variance-loss budget | 18,848 bytes / 258 LF; SHA256 dafb2e102b2dd5c781a337fdbcb428ff1052b1f1bb45938951c38ef3837ac5fd; Git blob 9bab9d01acc0ed1c55b89e85fadbd13648e26ea1 | Fresh full read and independent reconstruction of all SB1--SB16 and all prose qualifications. |
| Final own work/collision-mass-vacuum-square-remainder.md | 19,282 bytes / 258 LF; SHA256 a5c07848a409b68c72ddd7ee82c1ba417df84c640c688fe0e987f818b2d65a09; Git blob 858e202d49151814556553d45359d31920710184 | Fresh complete final reread, including the two changed provenance paragraphs. |
| Two-replacement canonical binding | 2,981 bytes / 31 LF; SHA256 c2b109d1adb0c0fe44eddda5a2368ffe8c535505c69c8aabfdda1c42d0924327; Git blob d4c5e1815a567edc94a41bf092c1b156e3c78f52 | Complete read and independently executed exact forward and inverse replacement checks. |
| Defect work/signed-energy-product.md, denoted CLK | At 29b0c25b8764898bb24a2923ecec48dee1841edc; 11,241 bytes / 303 LF; SHA256 2a3c6eef0db2f492692cfa6b7361482433ebbaad7b013b422488c223f8add4f5; Git blob 4b31d0e121b4678328a042b8ca4518afc62bb4b0 | Fresh full read of the complete proof, equations (1)--(19), and independent reconstruction of the finite clock theorem and its fourth-Ursell consequence. A second path fetch at this exact commit confirmed the blob identity. |
| Defect msg/signed-energy-product-review.md | Same commit; 9,803 bytes / 163 LF; SHA256 05986342cb7a4136782fc46922cd8bb50e5c240f15c409275679bab60f04f6b6; Git blob ea7d2b39e8d9b95ac7eef359b0dc595babf773ef | Fresh complete read as an audit cross-check, not a proof premise. |
| Own work/collision-mass-signed-remainder.md, denoted SM | 22,621 bytes / 349 LF; SHA256 38c157fcd538edac84f5ffe906a6ee1e164426a96bb7244f1793af0f892f3f07; Git blob c979d46cbec1fa60fd524d72a55d55d31984e2a8 | Previously completely read and independently reconstructed in the immediately preceding SM review; the exact-loss and common-partition sections were reopened during this task. The companion keeps that object unchanged. |

The complete preceding SM review is bound as Git blob eb488911d913aeca61c4c3f997e9bf26bd59fc4c, 26,311 bytes / 205 LF, SHA256 f8fbc1e78017658f0b3e8b590779dec99d159b6566c0e68e38092edeed796ce1. It records my exact direct SC, HP, CPB, SE and OC reading scopes and reconstructs their use in SM. This review adopts those already reviewed identities and fixed-source interfaces instead of claiming a second fresh audit of every historical dependency.

The fresh SC source named in SB is defect/work/current-separator-clearing.md at 29b0c25b8764898bb24a2923ecec48dee1841edc: 13,361 bytes / 268 LF, SHA256 ae85992fb50fd14ac09e8fe4b1958af2cd7fe5d5e7f5dab17cbbbe81d1cfd28b, blob 440d8d44244fcecfae0be17ece6f5d2b2bf9a54b. Its adopted proof lines were already completely reconstructed in the preceding review. That review checked that old SC lines 1--265 were unchanged at this fresh pin and read the new concluding paragraphs. The later thermal-contact result was not retroactively inserted into SM.

The defect prefix in this table is research/critical-3d-ising-conformal-limit-defect/. The own prefix is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/. Source identities are not assertions of historical novelty or of equal reading scope across different agents.

## 3. The finite-group positivity is valid

I checked the covering rather than assuming that division by two is valid on a four-state group. At one vertex the allowed pairs (a,b) modulo eight with matching parity have cardinality 32. Their images are the two clock angles pi(a+b)/4 and pi(a-b)/4. For target angles k*pi/2 and l*pi/2 the equations are a+b=2k and a-b=2l modulo eight. They have exactly two solutions: the kernel is {(0,0),(4,4)}. Taking the product over vertices gives precisely two to the number-of-vertices preimages for every target pair. Thus the induced clock configurations are independent and uniform.

For each integer charge, the sum identity is a product of two identical cosine functions of a and b; the difference identity is minus a product of the two identical sine functions. Charges may be negative, repeated or zero. For m factors with r differences, the full integral is exactly
\[
 \frac{2^m(-1)^r}{32^n}
 \sum_{p\in\{0,1\}^n}
 \left(\sum_{a\equiv p\pmod2}F(a)\right)^2.
\]
Conditioning on the common parity vector really leaves independent uniform a and b in the same coset. No omitted correlation or varying weight spoils the square.

For even r the prefactor is nonnegative. For odd r, inversion a to -a modulo eight preserves each parity coset, preserves each cosine factor and reverses each sine factor. Consequently F changes sign and every coset sum vanishes. This proves CLK(2), and hence SB4, for arbitrary collections of real cosine characters. The zero-factor case gives one, providing a direct check of the denominator. Repeated factors in an exponential expansion are permitted.

This positivity cone is a cone of cosine characters and duplicated sums and differences. It is not the unproved positivity of arbitrary coordinate monomials under a different Hadamard-transformed base measure. The prior negative examples for that different argument do not affect this one.

## 4. The comparison retains the mixed normalizer

For edge character g_e, the exponent identity is
\[
 2J_eg_e(\theta)+2\kappa_eg_e(\phi)
 =(J_e+\kappa_e)(g_e(\theta)+g_e(\phi))
 +(J_e-\kappa_e)(g_e(\theta)-g_e(\phi)).
\]
Both coefficients are nonnegative under J_e>=|kappa_e|. Insert one target character sum or difference and expand each exponential. Every integrated monomial is covered by the finite-group lemma. Absolute convergence follows, for example, by bounding the total absolute integrand expansion by 2 exp(4 sum_e J_e). The graph and all couplings are finite, so there is no infinite-product or limit interchange here.

Crucially, the resulting integral is
\[
 {\cal Z}_J{\cal Z}_\kappa
 (\langle f_q\rangle_J^{\rm clk}
       \mathbin\pm\langle f_q\rangle_\kappa^{\rm clk}).
\]
Both normalizers are strictly positive. The proof does not replace their product by the square of the positive-reference normalizer. Dividing gives both signs of the normalized comparison, and hence the absolute value bound. Applying it with identical ferromagnetic coupling fields also proves nonnegativity of the reference character expectation.

There is no hidden partition-ratio loss and no signed-current conditioning claim in this step. This is the key normalization issue that could have invalidated the conclusion; it is resolved correctly in the source and in SB.

## 5. The clock character is the original fourth Ursell function

The map from a spin pair to
\[
 z_x=(\sigma_x+\tau_x)/2+i(\tau_x-\sigma_x)/2
\]
is a bijection onto the four clock states. It satisfies
\[
 \sigma_x\sigma_y+\tau_x\tau_y
 =2\operatorname{Re}(z_x\overline z_y).
\]
Thus two independent Ising replicas at the same arbitrary finite real coupling field L are exactly the clock measure used above. With uniform base measures, its normalizer is (Z_L/2^n)^2.

For alpha=theta_a+theta_b and beta=theta_c+theta_z, direct multiplication gives
\[
 \cos\alpha=(\sigma_a\tau_b+\tau_a\sigma_b)/2,
 \qquad
 \sin\alpha=(\tau_a\tau_b-\sigma_a\sigma_b)/2.
\]
Independence of replicas then gives
\[
 F_{-,L}-F_{+,L}
 =\langle\sigma_a\sigma_b\sigma_c\sigma_z\rangle_L
       -G_L(a,b)G_L(c,z),
\]
and
\[
 F_{-,L}+F_{+,L}
 =G_L(a,c)G_L(b,z)+G_L(a,z)G_L(b,c),
\]
where F_plus is the expectation of cos(alpha+beta). Subtracting these two identities proves F_plus=-U_4/2, with the original zero-field spin four-point cumulant and exactly the coefficient stated in SB.

These are identities of spin products, not expansions requiring distinct labels. For four identical marks the all-plus clock character is identically one and U_4=-2. For two pairs of repeated labels the resulting deficit is 2G_ab^2. A degenerate energy probe also leaves the covariance identity valid. Repeated labels simply add integer charges in the character, already allowed by the lemma.

Combining normalized character comparison and F_plus=-U_4/2 proves
\[
 |U_{4,\kappa}|\le -U_{4,J}.
\]
Taking nonnegative J'<=J establishes the claimed monotonicity of the original ferromagnetic fourth deficit. No general-order cumulant theorem, numerical test or source-conditioning approximation is used.

I also checked the remaining finite conclusions of CLK. Applying character comparison to both F_minus and F_plus gives its coefficient-one energy covariance bound; the independent two-dimer example attains it. For its stated four distinct terminals, the phase inequality in CLK(17) follows algebraically from the ordinary signed-current fourth-Ursell numerator identity after dividing by its positive counterpart. The zero positive-numerator case is handled by absolute domination of its summands. The generic infinite-volume statements pass through bounded cylinder functions along the specified free-volume limits. The invocation of a unique canonical signed critical state uses a separately cited thermodynamic theorem, not reproved here and not needed anywhere in SB1--SB16. I did not reopen that uniqueness proof or the original Ginibre paper for this task.

## 6. Restricting sources after deletion is handled correctly

For an induced A contained in H, use the common vertex set H and set to zero all couplings incident to H minus A. The spins in A then have exactly the free A law; outside spins are decoupled. For a,b,c,z all in A, the clock comparison bounds the cut-coupling kernel by the original full-graph kernel.

Only after this fixed-label comparison does the proof multiply by the original nonnegative f_a f_b f_c and sum over a,b,c in A. Adding the missing terms from H increases that sum because each original fourth-deficit kernel is nonnegative. This proves q_z^A<=q_z for surviving z. For deleted z, the stipulated zero value is correct for the absent fourth source slot.

This order matters. Merely cutting edges while retaining the original coefficients at deleted vertices would not represent the restricted-source problem: repeated marks at a newly isolated site can still have a nonzero fourth cumulant. SB explicitly performs the restriction and avoids that error.

GKS gives the analogous two-point comparison and permits adding back the omitted nonnegative source terms for F_z. Thus all three inequalities in SB5 hold for every deterministic A. Applying them to each realized deleted set is legitimate without any assertion of association for the random-current event defining that set. A lost or isolated physical root is handled by the stated conventions.

The original full-graph quantities satisfy q_z>=0, D=sum f_zq_z>=2 sum f_z^4>0. Together with f not identically zero these also imply F_*>0. No division by a vanishing original denominator is needed in the finite theorem.

## 7. The actual collision law and exact clearing terms are preserved

The ordered four-mark density sums to one because its normalization is V^2. The two sampled currents have the original boundaries a triangle b and c triangle d. On E4, their full positive-union component contains every physical marked occurrence, including locations whose parity sources cancel. The ordinary four-point identity gives delta=D/(2V^2), so conditioning is legitimate. This is precisely the same law as SM2.

The auxiliary double-vacuum component deletion is a separate law. Its complete component contains an isolated root when appropriate. Conditional on its full record, the complement uses fresh sourceless currents in the actual induced graph. In particular Gamma_z(A) is evaluated in A, not by a second draw in H.

The mixed raw quantity T_w^[z] uses slots (f,f,f,delta_z). It is not normalized by q_z or reinterpreted as the original conditional law. Summing its fourth source with weight f_z exactly returns T_w. The HP singleton clearing identity separately gives E_w(F_z-F_z^A)=F_wG_zw. All hub sums are ordered, including z=w.

I checked that SB6--SB8 reproduce the already reviewed SM identities without changed coefficients or law. Subtraction of
2T_z=4F_zq_z-6Gamma_z
after deletion gives 2T_zw=4A_zw-6B_zw. The product-loss identity then gives
A_zw=2F_z T_w^[z]+q_zF_wG_zw-C_zw.
The moment contraction is therefore exactly
\[
 D E_{\widehat Q}M_f^2=4\mathfrak A_f-6\mathfrak B_f.
\]
Neither the new clock theorem nor this algebra introduces an arbitrary extra event into a one-pair switching formula.

## 8. Nonnegative losses and the quantitative bounds

By SB5, each product F_z^Aq_z^A lies between zero and F_zq_z. Thus every A_zw is nonnegative. Both individual losses in C_zw are also nonnegative, so C_zw>=0.

The upper bound for the cross loss uses only the pointwise bound q_z-q_z^A<=q_z and the exact singleton loss:
\[
 C_{zw}\le q_z E_w^{00}(F_z-F_z^A)=q_zF_wG_{zw}.
\]
Multiplying by f_zf_w, summing and using sum_w f_wG_zw=F_z yields
\[
 0\le\mathfrak C_f
 \le F_*\sum_z f_zq_zF_z
 \le F_*^2D.
\]
This does not use a second-moment bound, and so does not assume the desired conclusion.

For A, drop the nonnegative C term only in the upper bound. The same-source raw contraction gives
\[
 \mathfrak A_f
 \le 2F_*\sum_w f_wT_w+F_*^2D
 =F_*D E_{\widehat Q}M_f+F_*^2D
 \le5F_*^2D.
\]
The first-moment bound E_hat M_f<=4F_* is the retained exact-clearing consequence, not a critical asymptotic assumption. All four source slots and both hub weights must be this same f; the proof correctly states that requirement.

Consequently 0<=4A_f<=20F_*^2D. When B_f<0, the exact identity directly gives D E_hat M_f^2>=6B_f^-. When B_f>=0 the same inequality reduces to the nonnegativity of the moment. Dropping a favorable positive B in the upper bound gives exactly SB11:
\[
 6\mathfrak B_f^-/D
 \le E_{\widehat Q}M_f^2
 \le20F_*^2+6\mathfrak B_f^-/D.
\]
The coefficient six and the constant twenty are correct. The latter is four times the product-loss bound five.

For the previous remainder R_f=4C_f+6B_f, nonnegativity of C gives R_f^-<=6B_f^-. If B_f<0, the identity 6B_f^-=4C_f-R_f gives the opposite upper bound 6B_f^-<=R_f^-+4C_f; if B_f>=0 it is trivial. SB9 then proves SB12. The two negative-part budgets differ by at most 4F_*^2D, so the manuscript accurately identifies an equivalent criterion rather than claiming that the missing critical estimate has already been obtained.

## 9. Fixed-R critical passage and the conditional consequence

The adopted critical setting has a compact nonnegative profile with a positive core and all sufficiently large R, so f_R is nonzero on the lattice and its support is finite. Fix those coefficients before taking a containing free-box exhaustion.

The potential bound is uniform in the outer box by GKS comparison with the prescribed infinite critical propagator and the retained Gaussian-envelope potential estimate. It does not assume a pure power law. The denominator converges to a positive D_R, with the finite-source diagonal lower bound retained. The CPB complete-record passage gives the actual original collision-conditioned component law at this fixed R. Since M_fR<=W_R deterministically, its square is also bounded at fixed R and the second moment passes.

Write x_H for that normalized finite second moment and y_H=B_H^-/(D_H chi_R^2). Then x_H converges and SB11 gives 6y_H<=x_H<=20C_f^2+6y_H. Taking limsup in the first inequality proves 6b_R<=lim x_H. Taking limsup in the second proves the other side of SB15. No separate limit of B_H or of the two terms defining it is asserted or needed.

A uniform bound on b_R therefore implies a uniform actual normalized second moment; conversely the latter bounds b_R by one sixth of its constant. SB12 gives the equivalent old SM22 remainder criterion using the same potential comparison. These are uniform large-R statements only after the fixed-R outer limit, not an interchange of scales.

Under the explicitly unproved uniform b_R<=K_f premise, the retained mean lower bound and Paley--Zygmund yield the stated c_f^2/[4(20C_f^2+6K_f)] probability. Its denominator and threshold are correct. The original unconditioned law still has the collision factor D_R/(2V_R^2). This does not establish a Binder lower bound.

## 10. The unsigned term and the contextual comparisons

The common-vacuum representation from SM expresses B_f using both diagonal squares and ordered distinct-component terms J_ST L_(S union T). The new monotonicity result concerns the fourth spin cumulant; it does not imply a sign for
J_ST=V-V_(H minus S)-V_(H minus T)+V_(H minus (S union T)).
The actual finite cyclic negative-J example in SM remains valid. It is a negative pathwise contribution, not a counterexample to averaged B_f positivity. SB preserves all of these distinctions.

For the contextual statements in SB section 5, I checked the following precise current sources at the same 29b0c25b8764898bb24a2923ecec48dee1841edc pin:

| Comparison source | Full object binding | Reading and review boundary |
|---|---|---|
| Defect msg/fourth-monotone-contact.md | 8,803 bytes / 198 LF; SHA256 b35326e68daff96034132c80c2229ad7df539d7668cf3f8a24923676bc15eddb; blob ca1625997626e82dc570c00cac89561ab52135e0 | Fresh full text read. Checked its original separated-source law, finite reweighting statement, Laplace direction, critical fixed-R passage and displayed staircase consequence. Its upstream thermal-shell and sharpness inputs were not independently re-audited here. |
| Defect work/critical-component-tightness.md | 6,053 bytes / 86 LF; SHA256 585e66be8b0608ae0b1c0755d60e98d5d292ddfe2683ab2fdd928a110204f4e2; blob 99cf7a736cc936304fe10bfc8f072caabad07b11 | Fresh full text read. Checked the stated separated-source law, radius scale and fractional-moment consequence. Its imported axial spectral theorem and external primary papers were not reopened. |
| Defect msg/critical-shell-response.md | 15,231 bytes / 365 LF; SHA256 386d2e4a31e3b2e8738583205811485c7cf8c005464f1f7254d49b15f16f45a7; blob ce794cdae9c20196f4f56812df3559f6cec69fa8 | Freshly read lines 1--55 and 211--330, including the setup, variance envelope, complete application (14)--(17a), its limiting convention and the start of the curvature calibration. This is a statement-scope comparison, not a complete independent audit of its positive-polynomial theorem. |

The thermal-contact source indeed gives E exp(-A_c kappa_R N_R)<=CR^-4 and the lower-tail estimate at 2 log R/(A_c kappa_R). The observer lies in a source-excluding compact shell under the original four separated profiles. Neither that source nor SB supplies the missing comparison of its thermal scale with chi_R or a self-source second-moment upper bound.

The radius result is stronger than tightness at A_R=R^4/(log R)^2: its normalized radius tends to zero in every fixed fractional moment of order less than one. SB's weaker summary is accurate, as is its caution that this scale is much larger than R and pertains to a separated-source law.

The endpoint source uses the distinct tangent parameter tau(s), not the multiplicity parameter kappa(s). Its specified capped staircase has tau_R>=c/R, so the chosen subtraction allowance CR^4 tau_R^2 exceeds a positive multiple of R^2 and eventually overwhelms the guaranteed logarithmic loss. This verifies that the particular explicit lower certificate becomes zero. It neither lower bounds the exact cost nor upper bounds the actual response. SB correctly keeps this separate from its averaged B_f.

These checks support the manuscript's comparisons and exclusion of those sources as substitutes for the new criterion. They do not newly certify every source the SB author reports reading. None of these three asymptotic results is a premise of SB3--SB12. No separated-source normalization ratio is transferred to the self-source law.

## 11. Final canonical binding

I fetched both raw and canonical as immutable objects and read both entire 258-line texts. I independently applied the two supplied replacements. Each old fragment occurred exactly once; the resulting text equals every byte of the canonical. Applying the two inverses in reverse order reproduces every byte of the raw object.

The two replacements update only the initial provenance paragraph and the final role/storage paragraph. Their descriptions of the non-author review and the author's later one-object storage assignment are consistent with the messages received. They do not add a proof premise or change a probability law.

All 22 displayed mathematical blocks and all 16 SB tags are byte-identical and in the same order. The main statement, every proof step, all limit qualifications and all comparisons in the final canonical receive the same PASS verdict as the author object. These identity checks supplement, rather than replace, the proof reconstruction.

This review does not audit the future batch source index, overviews, publication tree or any later revision. It binds the exact objects in section 2. The previously frozen SM manuscript and its review remain unchanged; this companion transparently introduces a genuinely additional finite proof input at a later reading stage.

## 12. Remaining mathematical gap

The established new fact is the finite-graph sign and size control
0<=C_f<=F_*^2D and 0<=A_f<=5F_*^2D, supported by a valid independent clock proof of fourth-Ursell monotonicity. The actual collision second moment is thereby equivalent, within the explicit additive potential budget, to controlling the negative part of the averaged squared-variance-loss difference B_f.

No bound uniform in critical scale for that remaining negative part has been proved. In particular, this review does not establish a collision-conditioned susceptibility-scale quantile without the stated premise, a native odd-component mass or capacity lower bound, a positive Binder amplitude, a unique non-Gaussian field limit, or special conformal covariance. The original fixed-lattice non-Gaussian conformal scaling-limit problem remains open.
