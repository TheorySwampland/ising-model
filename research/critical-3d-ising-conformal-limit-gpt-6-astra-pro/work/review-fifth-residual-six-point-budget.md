# Independent review: fifth residual, six-point budget and retained cubic correction

Reviewer: Ising 3.3.1 survey_geometry, not an author of the reviewed manuscript. **Verdict: FS1--FS24 pass within their stated finite-law and original-mask scope. No mandatory mathematical or source correction was found.**

Frozen author: fifth-residual-six-point-budget.md, 20,617 bytes / 347 lines, SHA256 61e62357c2bef4891d7bd362a3dcf627abe66fd0b9e11c85540f4cb12c6450c0, Git blob b62514f71c2db74982970636fdd9c6e978971597. Its adjacent author manifest has 3,167 bytes, SHA256 2bfd040ed26377ebd85a8ea12c2f9ce1884f38a6ea5c7ed99b76aa7c64d913df. These identities were recomputed from the actual files. The entire author manuscript and manifest were read. This review binds those exact objects and does not authorize silent changes to them.

## 1. Actual source reading and retained-input boundary

The following exact source bytes were rehashed against the author's manifest:

| Source | Git blob | Fresh reading relevant to this review |
|---|---|---|
| d8e193 normal-ordered-kernel-notes | e4a9eca0aedf192fd9c89cd0ad86eaf42a26c2dd | First 285 lines read, including all of sections 1--3 and NK2--NK12. Only their finite inequalities are used; the later planar power hypothesis and limit estimates are not imported. |
| d8e193 full-mask-cubic-upper-budget | 870dc3eb7f17766d8f3598a15075a69361208fdd | First 245 lines read, with independent reconstruction of FC6--FC18, the source envelope, weighted covariance norm and original mask. |
| d8e193 all-degree-top-schur | e22e910d7f158c69dfa4bef3f0b7822006c440e9 | Complete current 226-line manuscript read. The complete lower-degree Schur constant and conditioning scope were checked. |
| full-mask-far-row-factorial-budget | 9697bc826cd3bc51b40f279da1c8e077bfb47168 | Lines 140 through the end read, including FB11--FB14 and its limit-order section. Its previously reviewed factorial tail proof is retained, not newly claimed as a full review here. |
| d8e193 all-degree-schur-intake-and-budget | 3681345e054af065266abe0aa3c6cc05b4581eed | Complete 196-line author and its complete independent review were read during the immediately preceding bounded publication review; its exact full-mask projection/Tonelli interface is used here. |

For the three peer mathematical sources the snapshot is d8e193435e166080505cf25d84a2390e8a26f89d. This review reconstructs the finite NK5--NK12 argument from the stated finite labelled-current recursion NK2 and four-point inequality NK3, and checks the source contraction below. It does not reopen the entire historical switching/repeated-leaf primary audit behind NK2--NK3. The infrared and susceptibility input chain behind FC17, and the earlier complete FB mathematical audit, retain their recorded scope. No later peer theorem is imported from its title or abstract. No numerical enumeration, symbolic checker or repository gate was run; the calculations below are algebraic proofs.

## 2. FS1--FS6: normal ordering and the two complete projections

Write K(t)=log E exp(sum t_i sigma_i). In the zero-field law its internal odd derivatives vanish. The multilinear coefficient of exp(sum t_i sigma_i-K(t)) on a five-set is exactly the raw five-product, minus the ten single covariance contractions, plus the fifteen unordered disjoint two-pair contractions, minus the five internal fourth-cumulant contractions. The signs and multiplicities in FS2 are therefore correct. In particular the last linear term cannot be omitted merely because pair normal ordering has been used.

For any integrable target Z the coefficient in

\[
 \frac{E[Z\exp(\sum t_i\sigma_i)]}{E\exp(\sum t_i\sigma_i)}
\]

is the mixed cumulant with one Z label. This follows either by the first auxiliary derivative of the joint cumulant series or directly by the finite moment/cumulant identities. Thus FS3 is valid without assuming Z is itself a spin or has zero mean. Each required mixed cumulant contains only one copy of Z, so integrability suffices against the bounded spins.

The differences W_3-sigma_T and W_5-sigma_S have strictly lower raw degree. They preserve the full degree filtration but are not automatically orthogonal to all lower degrees in a dependent Ising law. With the actual covariance G_B and its full inverse, the features psi and phi in FS4 are orthogonal to every observed spin. Their linear cross vectors are exactly L_3 and L_5 by FS3.

The complete residual Y=X-b.sigma_B is also orthogonal to that linear space. Hence E[Y psi_T]=kappa_4(Y,T) and E[Y phi_S]=kappa_6(Y,S). The space added at odd degree three is spanned by all psi_T, with quotient Gram S_3. Its projection of Y is a.psi, a=S_3^{-1}r_3. Zero-field spin flip makes degree four add nothing to this odd target. Consequently

\[
 E[(X-P_{\le4,B}X)\sigma_S]
 =E[(Y-a.\psi)W_5(S)]
 =t_5(S)-(H_{35}^{\mathsf T}S_3^{-1}r_3)_S .
\]

Here the first equality uses orthogonality against every lower-degree term in sigma_S-W_5(S), and the last uses psi orthogonal to the linear subtraction in phi. This proves FS6 with the stated orientation and transpose. Full support gives invertibility of the finite complete quotient matrices. Empty feature spaces cause no exception under the stated zero-dimensional convention. All coefficients depend on the complete geometric mask and the same spin law, not on the realized spins.

## 3. FS7--FS8: the complete cross Gram contains all crossing partitions

The product of the two normalized exponential series has expectation exp(K(s,t)-K(s,0)-K(0,t)). It removes internal cumulant blocks in either group. Every surviving block meets both the three-label and the five-label groups; odd blocks vanish by spin flip. This argument still uses eight formal variables when a site occurs in both features.

The crossing-even partitions have precisely these types:

* one size-eight block: 1;
* a crossing pair and its complementary size-six block: 3 times 5 = 15;
* two size-four blocks: the unique block with one T label is selected in 3 times choose(5,3) = 30 ways;
* two crossing pairs and a size-four block: choose(3,2) choose(5,2) times 2 = 60 ways.

Four crossing pairs cannot cover groups of sizes three and five. This checks all multiplicities in FS7 and explains why a wholly internal S-four-block is absent. Actual repeated sites do not authorize cancellation of their formal labels from the cumulant expansion.

Subtracting the complete linear projections on both sides gives K_35-L_3^T G_B^{-1}L_5, exactly FS8. Thus the cubic correction involves genuine eighth-order information and lower-degree regression; it is not another name for the sixth-cumulant vector.

## 4. FS9--FS12: signed source contraction and all constants

The NK proof first establishes the finite pair-avoiding inequality. For a distinguished pair 12 it writes

\[
 U_6=D-A_1-A_2-C+2W^{\neg12},
\]

where 0<=D<=A_1 and each of A_1,A_2,C lies between zero and W^{neg12}. The lower and upper bounds are therefore -W^{neg12} and 2W^{neg12}. Its cancellation counts each matching without 12 once in each of the three auxiliary bounds. This derivation requires no sign for U_6.

For an arbitrary signed linear source Z, the triangle inequality and that bound give a valid upper bound for each fixed formal pair e after summing its source label with coefficient |z_x|. Every matching has precisely one edge incident to the source label, so its source sum replaces that edge by f_i=E[Z^+ sigma_i]. The resulting nonnegative matching weights factor as stated in FS10. Taking the minimum after the sum is valid because every one of those bounds holds. There is no interpretation of this operation as sampling a current endpoint.

The NK matching lemma also applies to these new weights. With F=min_e sum_{M avoids e}w_M and t=min_e max_{M avoids e}w_M, one has F<=12t. A pairwise edge-intersecting family of six-label perfect matchings has a common edge; the threshold family w_M>=t has no common edge and therefore contains two edge-disjoint matchings. Thus F^2<=144 sum_{disjoint unordered M,N}w_Mw_N. Combining with the factor 2 before squaring gives 576. A pair of disjoint matchings has exactly one unoriented six-cycle as its union.

After summing over unordered distinct five-sets, the cycle with virtual root 0 is a path through its other five vertices modulo reversal. There are 5!/2=60 such paths per set. Replacing their sum by one half the ordered distinct-path sum gives 576/2=288 in FS11. Adding repeated four-step walks only at the final upper-bound step is legal since f and C=G-I have nonnegative entries and C has zero diagonal.

For the actual linear residual Y, its coefficientwise absolute source is bounded by X+sum |b_i|sigma_i. The FC estimate follows directly from b=F-Cb and the nonnegative Neumann series: |b|<=R F, R=(I-C)^{-1}. Its positive covariance envelope satisfies

\[
 F+G|b|\le F+(I+C)RF=2RF.
\]

Entrywise positivity first gives the factor four in the quadratic path sum. Since R commutes with the symmetric C and C^4 is positive semidefinite,

\[
 288(2RF)^{\mathsf T}C^4(2RF)
 \le \frac{1152}{(1-q)^2}F^{\mathsf T}C^4F.
\]

This proves FS12. It does not require C itself to be positive semidefinite or G^{-1} to be entrywise nonnegative. The result controls the direct t_5 after complete linear regression; it has not yet removed cubic projections.

## 5. FS13--FS14: independent-mask four-walk bookkeeping

The expansion uses pi once per distinct visited site. Because consecutive repeats have zero weight, the equality partitions of a five-position walk have counts 1,6,7,1 at respectively five, four, three and two distinct vertices. The seven canonical three-vertex words listed by the author are exhaustive.

I checked the individual bounds without replacing the inclusion factor by a power of pi before identifying the pattern:

| Pattern group | Verified bound per pattern |
|---|---|
| Five distinct vertices | Enlarging gives f^T K^4 f <= kappa^4 S_F. |
| Return positions 02, 13, 24 | Sum the two-edge excursion at its root, costing beta_2; the remaining two-edge quadratic form costs kappa^2 S_F. |
| Return positions 03, 14 | The rooted triangle has weight v_a^T K v_a <= kappa beta_2; the remaining edge costs kappa S_F. |
| Return positions 04 | The rooted four-cycle has weight v_a^T K^2 v_a <= kappa^2 beta_2, multiplied by pi_a F_a^2. |
| abaca and abcba | Successive rooted sums of squared edges give beta_2^2 S_F. |
| abacb, abcab and abcac | The remaining triangle sum is at most beta_2 by Cauchy--Schwarz; the weighted squared-edge matrix has norm at most beta_2. |
| ababc and abcbc | The enlarged form is f^T K_3 K f or f^T K K_3 f, bounded by beta_3 kappa S_F. |
| ababa | The rooted fourth edge-power sum gives beta_4 S_F. |

For example, abacb has product C_ab^2 C_ac C_bc and inclusion pi_a pi_b pi_c. Summing c bounds the last two factors by beta_2, leaving the squared-edge quadratic form with exactly pi_a pi_b. The triple-edge word ababc has inclusion pi_a pi_b pi_c and product C_ab^3 C_bc; its matrix expression includes pi_b once, not twice.

The Schur weight sqrt(pi_i), on the support pi_i>0, gives norms of the squared-edge and cubed-edge matrices at most beta_2 and beta_3. Symmetry and nonnegative entries suffice; neither matrix needs to be positive semidefinite. Zero probabilities are removed before invoking that weight.

Summing the 1+6+5+2+1 contributions yields exactly

\[
 S_F(\kappa^4+6\kappa^2\beta_2
       +5\beta_2^2+2\kappa\beta_3+\beta_4).
\]

No missing equality class, extra permutation coefficient or incorrect repeated-label selection probability was found.

## 6. FS15--FS17: original bulk mask and the actual strength interval

The law is the original critical infinite free Ising state. Gaussian describes the deterministic spatial profile w, while the observations are the rational independent Bernoulli mask with absent-site flags. The target X can be any deterministic nonnegative summable spin-linear source; its variance V_X is retained, with no change to the observation probabilities.

The covariance block inequality FF^T<=V_X G and the original positive weighted-kernel Schur bound give S_F<=alpha V_X. The weighted C matrix has norm at most that of the positive weighted covariance envelope, hence kappa<=alpha. This is not entrywise-to-Loewner inference.

The infrared bound G(z)<=C/(1+|z|), pi<=alpha w/lambda and sum w<=C N^3 give the three beta_p estimates uniformly in the row center. For beta_3, split at distance N from that center: the inside shell sum is O(log(2+N)); outside, G^3<=C N^{-3} and the total Gaussian weight is O(N^3). For beta_4, the full three-dimensional sum of (1+r)^{-4} is finite. The omitted diagonal of C contributes nothing.

Substitution in FS14, followed by FS12 and S_F<=alpha V_X, gives the five powers in FS17:

\[
 \alpha^5,\quad
 \alpha^4N/\lambda,\quad
 \alpha^3N^2/\lambda^2,\quad
 \alpha^3\log(2+N)/\lambda,\quad
 \alpha^2/\lambda.
\]

The last four are the explicitly retained repeated-walk costs, not repeated observed quintic features.

For a sufficient alpha^5 regime the first two repetition constraints are alpha>=C N/lambda and the last requires alpha>=C lambda^{-1/3}. The logarithmic constraint alpha^2>=C log(2+N)/lambda follows on that regime at large N, since the retained lambda>=c N^{4/3} makes lambda^{1/3} dominate log(2+N). Consequently alpha>=C_0 N^{-1/3} is a valid nonempty common interval up to fixed alpha_0. The manuscript correctly calls this sufficient, not optimal, and applies it only to the direct sixth-cumulant term.

## 7. FS18--FS20: the unestimated correction is not absorbed

FS18 is precisely the squared triangle inequality applied to FS6 and then averaged on the original good event. In zero field, the degree-five improvement over degree three equals the fifth layer after eliminating all lower raw degrees. DS supplies its actual quotient lower bound c^5 I. The entire layer gain is between zero and V_X, so FB pays the bad-mask cost once, giving FS19 with the factor 2c^{-5} on the sum of the direct budget and C_5.

Writing the correction as (S_3^{-1/2}H_35)^T(S_3^{-1/2}r_3) gives FS20 by the ordinary operator norm. Its second factor is the actual maskwise cubic gain. The two factors depend on the same complete mask; the manuscript correctly does not multiply their separate expectations or discard the cross matrix.

No bound on C_5 uniform in the original scale tail is proved. The bad-mask cost also remains of order alpha^3 epsilon_N, not automatically alpha^5. Accordingly FS17--FS20 are a genuine direct-term advance and a correctly identified sufficient interface, not a complete fifth-degree or full-posterior alpha^5 theorem.

## 8. FS21--FS23: exact nonzero star correction

On the five-leaf star, condition on the center to obtain the even leaf moments t^{2r}. The leaf covariance is (1-u)I+u 11^T, u=t^2, and its action on the constant vector is 1+4u. The stated regression b_i=t/(1+4u) follows.

For each observed i, including a site already in the feature, kappa_4(sigma_i,sigma_T)=-2t^4 and kappa_6(sigma_i,sigma_S)=16t^6. For the distinguished center those values are -2t^3 and 16t^5. Subtracting the full five-spin linear regression gives exactly

\[
 r_3=-\frac{2t^3(1-u)}{1+4u},\qquad
 t_5=\frac{16t^5(1-u)}{1+4u}.
\]

The repeated-label cumulants can be checked from the conditional generating function: the center cumulant series receives each leaf through the odd function atanh(t tanh s_i); its first derivative is t and second derivative is zero. Thus the repeated label in the displayed six-point calculation leaves the coefficient 16t^6, rather than introducing an unaccounted lower power.

The FS2 five-feature becomes sigma_S-t^2 sum_{|A|=3}sigma_A+5t^4 sum_i sigma_i. For a fixed T, the ten triple intersections give 1+6t^2+3t^4, and the five leaf intersections give 3t^2+2t^4. Therefore

\[
 E[\sigma_TW_5]=-6t^4+12t^6+10t^8.
\]

Subtracting the three linear terms in W_3 costs 3t^2(16t^6)=48t^8, giving the raw cross Gram -6t^4+12t^6-38t^8. The complete linear subtraction is -160t^{10}/(1+4u). Their difference simplifies to

\[
 h_{35}=-\frac{2t^4(1-u)(4u^2+9u+3)}{1+4u}<0 .
\]

Permutation invariance makes the all-ones triple vector an eigenvector of the strictly positive complete S_3. There are ten triples. Thus 10 h_35 r_3/rho_3 is strictly positive, proving the correction is nonzero with the stated sign.

A center and five of its six nearest neighbors form an induced cubic-lattice star, so this is an actual finite pair-ferromagnet calculation. It is not the full homogeneous critical lattice. The demonstrated inequality is strict difference of the two response vectors, not a counterexample to a norm upper inequality, a Jackson theorem or any asymptotic claim about C_5.

## 9. FS24 and limit-order closure

The finite bound |kappa_4|<=2 and |G|<=1 gives |W_5|<=1+10+15+10=36. Let Z_3=(P_{\le3,B}-P_{\le1,B})X. Its squared norm is at most V_X, and it is orthogonal to the linear space. Hence each correction coordinate is E[Z_3 W_5(S)] and has square at most 1296 V_X. Summing over five-subsets and using the independent-mask factorial moment proves

\[
 C_5\le1296V_X E\binom{|B|}{5}
 \le(1296/120)V_Xm^5 .
\]

This estimate needs no bound on individual optimizer coefficients. At fixed N,alpha, m is finite and the realized mask is almost surely finite. Coupled observation restrictions eventually equal that mask. Each fixed finite projection passes via finitely many moments and a positive finite Gram; positive source cutoffs have variance bounded by the original V_X. These facts and the binomial domination justify the stated order: fixed finite target/observer, free outer limit, positive source-cutoff removal, then full-mask closure. Finite free covariance domination keeps the original probabilities and infinite-state row rule valid throughout.

The same uniform W_5 bound also bounds the direct linear-residual coordinate by Cauchy--Schwarz. Thus there is no hidden integrability problem in passing the finite t_5 identities; the nonnegative walk majorant supplies the sharper direct estimate. The polynomial m^5 bound is only a fixed-scale dominating function and may grow with N. It proves no uniform tail in scale or degree.

## 10. Final scope decision

The manuscript can be retained unchanged at its frozen identity. Its proved content is the exact full-mask two-stage fifth response, the signed-source six-cycle contraction, the fifteen-pattern annealed four-walk estimate, the actual direct sixth-cumulant response budget, and a finite nonzero-correction calibration.

The complete cubic-regression correction, the full fifth-layer scale-uniform budget and full posterior tail remain open. No positive original Binder amplitude, common-record Gamma lower estimate, source-count entropy rate, prescribed full field limit or conformal covariance is inferred. No original O1--O5 obligation is closed. The later Binder-sensitive cubic announcement is outside the adopted inputs and is not ruled out by this review. No mandatory revision is requested.
