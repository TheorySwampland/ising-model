# B54 independent review: an isolated original-RI trajectory with variance-scale leading mass

Reviewer: /root/critical_profile_quantitative.
Exact reviewed object: Git blob 2e9d09d04e47110bc38f561f81b0e5172b8d224a, 18063 UTF-8 bytes / 18063 characters / 290 LF.
Title: An isolated original-RI trajectory carrying variance-scale actual-domain leading mass.
Full original text was directly fetched and personally read. Complete independent reconstruction was finished at 2026-10-13 04:43:37 UTC.
Verdict: scoped PASS; zero mathematical R1 findings; one independent vote for this B54 object.

## R0. Independence, input authorship, and exact coverage

I did not propose, form, calculate, or edit the new B54 single-trajectory argument before its frozen invitation. I am the formation writer of the separate B51 actual-domain Gaussian/fresh-RI inputs cited by this candidate. That disclosed input authorship is not participation in the new T1-T18 Poisson extraction and full-loss formation. B51 is used here as an already proved input; this review supplies no additional independent B51 vote.

The B54 formation writer is /root/batch44_author_recovery, with /root also formation-side. They supply no independent votes on B54. My separate ladder review and B53 formation do not add votes or unstated hypotheses to B54.

I checked all 290 LF: Sections 1-7, T1-T18, every unnumbered estimate and paragraph, source definitions, source and trajectory restrictions, all-real-scale claims, limit and measurability issues, and provenance boundaries. I did not substitute the parent's or author's summaries for the original text. No correction to the frozen candidate is requested.

## R1. Original model, actual-domain marks, and the B51 input

The complete Gaussian remains the source throughout. Each V_D uses the actual induced domain's free correlation function and its restricted Gaussian coefficients. Domain comparison and 0<=G<=1 make these forms finite and give 0<=V_D<=V_R. The potential, good-set, neighbor and adapted-source definitions agree with the two exactly identified B51 blobs.

I matched T2-T4 to the proved B51 statements: c=3/4, a=exp(-3/2), C_w=(1+sqrt(2pi))^3, C_g=3pi/16, B_theta as printed, k_theta=theta c a^4/(768 gamma C_w), and probability p_0=1/(4B_theta). The radius threshold R_0=max(2,theta/gamma,48/a^2) is the same sufficient threshold.

For R>=R_0, every v in A_D has f_D(v)>=2/t>1, hence cannot be isolated. The deterministic retained neighbor b_v is therefore defined whenever it is used. It need not lie in the scale box or on the successful trajectory. The candidate expressly retains that distinction.

The mark is nonnegative, finite, supported on A_D inside Lambda_R, and computed on D before the increment. Measurability follows from free finite-box correlations and countable Gaussian sums, finite good-set tests, and the fixed neighbor ordering. Conditioning on the entire past freezes these objects. The fresh increment is independent of that whole past, exactly as required by B51. No sitewise conditional RI insertion probability is used.

## R2. RI convention and the box-hitting count

The process is the original Poisson process of whole doubly infinite transient trajectories modulo time shift. Restricting its marked intensity to W^*_(Lambda_R) times the new level interval gives a finite Poisson process with mean u nu(W^*_(Lambda_R))=u cap_g(Lambda_R). It counts one atom for each whole trajectory, including all of that trajectory's returns, not a separate atom per excursion or visit.

I checked the normalization independently against the weighted-network version of the primary RI construction. Unit edge conductances give vertex measure six. Thus normalized Green is the discrete visit Green divided by six, equal to the continuous-time occupation Green for jump rate one in each of the six directed directions. Equilibrium masses, capacity, and trajectory intensity are multiplied by six relative to the paper's initial discrete-time convention. The trajectory ranges are unchanged. This is consistent with g=(-Delta)^(-1), the stated level u, and the singleton formula used later.

Past conditioning leaves this Poisson law unchanged by the explicitly assumed independence. A trajectory that never enters Lambda_R has zero mark. The outside-box-avoiding process remains present; it is a restriction to a disjoint type set and is independent of the box-hitting process.

## R3. Dirichlet energy and capacity inequality, including its direction

For the stated generator, the Fourier symbol is ell(k)=2 sum_j(1-cos k_j). The energy <q,(-Delta)q> is exactly the sum of squared differences over unoriented nearest-neighbor edges, each counted once. No extra factor 1/2 or six belongs in that displayed energy.

For a probability mu supported on J_n, q_n=1 there, so <q_n,mu>=1. Fourier Cauchy-Schwarz gives 1<=E(q_n,q_n) E_g(mu). The first factor is finite because q_n has finite support; the second is finite because mu has finite support and 1/ell is locally integrable in three dimensions.

For clarity, the Green variational identity in this convention follows from the finite equilibrium vector e, with G e=1 on J_n. Writing b=sum e and mu_*=e/b gives E_g(mu_*)=1/b. For any other probability mu on J_n, the cross term E_g(mu-mu_*,mu_*) is zero because mu-mu_* has total mass zero; positivity of the Green quadratic form then proves E_g(mu)>=1/b. Thus cap_g(J_n)=1/inf_mu E_g(mu).

Since every such energy is at least 1/E(q_n,q_n), its infimum has the same lower bound. Taking reciprocals gives cap_g(J_n)<=E(q_n,q_n), in the candidate's direction.

## R4. Exact shell count and the constant 56

An edge across the boundary of J_k has one endpoint in J_k and the other in J_(k+1). Choosing its outward coordinate direction and the other two coordinates gives exactly 6(2k+1)^2 edges. Edges at corners are counted once for each distinct outward edge, as they should be; no one edge is counted twice.

The test function changes only across shells k=n,...,2n-1, and each such difference has absolute value 1/n. Direct summation gives

sum_(k=n)^(2n-1) (2k+1)^2=(28n^3-n)/3,

so E(q_n,q_n)=6/n^2 times that sum=56n-2/n. The formula includes the last transition from radius 2n-1 to 2n, and works also for n=1. Since n=floor(R)<=R and R>=R_0>=2, cap_g(Lambda_R)<=56R. The nonempty finite box has positive capacity. Hence 0<lambda_R<=56theta=lambda_* exactly as in T6, uniformly in D and in each real R in the theorem's range.

## R5. Poisson extraction lemma without moment assumptions

For a finite-intensity Poisson sample and nonnegative marks, S<=sum_i X_i gives the samplewise chain

1_(S>=A)<=min(S/A,1)<=min(sum_i X_i/A,1)<=sum_i min(X_i/A,1).

Campbell's identity follows directly by conditioning on the finite Poisson count and then using its mean. It applies to the bounded mark min(X/A,1), whose integral is finite because total intensity is finite. No integrability or second-moment bound on X itself is needed.

With T={X>=rA}, the integrand is at most r on T's complement and at most one on T. Consequently the sharper bound r(lambda-mu)+mu holds, and the candidate's coarser bound r lambda+mu follows. This proves T7. Inclusion of equality in the definition of T does not cause a boundary error.

Taking r=p/(2lambda_*)<1 and lambda<=lambda_* gives mu>=p-r lambda>=p/2. Independent Poisson restrictions to T and its complement yield

P(N_T=1,N_(T^c)=0)=mu exp(-mu) exp[-(lambda-mu)]=mu exp(-lambda).

This proves T8 and its lower bound. If total intensity were zero, the hypothesis p>0 could not hold; no division by a zero actual intensity is used. In B54 lambda_*>0 because theta>0.

## R6. Actual trajectory marks and threshold arithmetic

Each X_D(omega^*) is a finite sum over distinct marked vertices visited by the complete trajectory. Repeated visits within a trajectory count a mark once. Summing over different trajectories may count a shared marked vertex several times; since marks are nonnegative, this gives exactly S_D(I)<=sum_i X_D(omega_i^*) in T10.

Apply the extraction lemma conditionally on the whole past with A=k_theta V_R and p=p_0. The constants simplify to

r_theta=1/(448theta B_theta),
kappa_theta=c a^4/(344064 gamma C_w B_theta).

I checked 2 times 56 times 4=448 and 448 times 768=344064. Also theta B_theta>=8C_g/c^(1/3)=3pi/(2c^(1/3))>1, so r_theta<1 with no numerical estimate for beta_c or gamma.

The successful type set is past-measurable, contained in the finite-intensity box-hit type set, and has mass mu_D=u nu(T_D)>=1/(8B_theta) under the stated small-loss hypothesis. Thus the exact isolation probability is exp(-lambda_R)mu_D, and its stated lower bound is

delta_theta=exp(-56theta)/(8B_theta)>0.

All inequalities are conditional on the entire past and only asserted on the small-loss event. Empty good sets or domains outside that event create no contradictory claim. These are estimates for each real R>=R_0, not a claim of one event that holds simultaneously at all uncountably many scales.

## R7. What the isolated event does and does not isolate

On E_iso, precisely one fresh whole trajectory hits Lambda_R, and it belongs to T_D. Every marked vertex occupied by the new increment is then visited by that trajectory, so S_D(I)=X_D(omega^*) and the latter is at least kappa_theta V_R.

A whole trajectory may exit and return many times. Its finite trace inside the box can have several components in the induced box. The theorem does not replace that trace by a killed walk, an excursion, a prescribed finite path, or independent vertex occupations. It also imposes no occupancy requirement on the retained neighbors b_v used in the mark.

Trajectories avoiding Lambda_R are unrestricted outside. Statistical isolation therefore removes additional box-hitting trajectories only. The candidate states this scope correctly and does not claim full-space isolation.

## R8. Finite trace full-loss increment and monotonicity

K_R is a finite subset of the box. It can include vertices already absent from D, which simply have no additional effect. The quantity J_R=V_D-V_(D\K_R) uses the complete Gaussian restricted to each displayed domain, so it includes both removed source coefficients and changes of retained correlations. It is not the retained-source response.

For nested domains D_1 subset D_2, nonnegative source coefficients and entrywise ferromagnetic correlation comparison give V_(D_1)<=V_(D_2). This extends to the adopted free infinite-domain limits by taking finite boxes. Hence 0<=J_R<=V_D<=V_R.

On E_iso, K_R subset I and D\I subset D\K_R, proving V_D-V_(D\I)>=J_R. The conclusion remains valid with all outside-box trajectories included. No monotonicity of a difference of local responses, or of a thermal derivative under background deletion, is inferred.

## R9. Exact single-point Poisson integral

Conditional on the past, T_D and the bounded measurable function J_R(D,.) are fixed. The one-point Janossy formula for the finite box-hitting process is

E[1_(M_R=1,omega^* in T_D) J_R(D,omega^*) | past]
 =exp(-lambda_R) int_(T_D) J_R(D,omega^*) u nu(domega^*).

One may derive it by conditioning on M_R=1: its probability is lambda_R exp(-lambda_R), and its one type has probability measure u nu/lambda_R. The lambda_R factors cancel. This gives T16, including its factor u and its exponential.

The integrand is at most V_R and nu(T_D)<=cap_g(Lambda_R)<infinity. Measurability follows from the finite trace, and free-domain variances as countable limits of finite correlation functions. The outside-box-avoiding Poisson restriction integrates to one. The variable is set to zero off E_iso, so no unassigned trajectory is used there.

## R10. Endpoint source fee: unconditional use is essential and correct

For the independent two increments of level theta/R with theta=alpha/2, their union is original RI at total level alpha/R. The final source restriction is identical in the definitions of Q_fin and d_fin, and direct addition gives V_R-V_(D_fin)=Q_fin+d_fin.

Q_fin has kernel expansion

sum_xy w_R(x)w_R(y)G_E(x,y)
       1_(x or y belongs to I_1 union I_2).

The occupation probability of each endpoint at the total level is p_R=1-exp[-alpha/(gamma R)]. The union bound gives E Q_fin<=2p_R V_R, using Tonelli for the nonnegative complete Gaussian sum. The diagonal is harmless: its true endpoint probability is p_R and is still bounded by 2p_R.

This is an unconditional bound over both increments. It is not automatically valid conditional on the earlier domain, the small-loss event, or the isolated successful trajectory. T17 is stated unconditionally and T18 subtracts it only after the full average; the candidate does not commit that conditioning error.

## R11. Two-branch lower interface T18

Let H_event denote the candidate's event H={L_D<=epsilon_0 V_R}, to distinguish it from a graph. On its complement, V_R-V_(D_fin)>=L_D>epsilon_0 V_R. On H_event, nonnegative L_D and T15 give

V_R-V_(D_fin)>=1_(E_iso) J_R(D,omega^*).

Since the two branches are disjoint, combining them, taking expectations, and applying conditional T16 only to the H_event branch gives

E[V_R-V_(D_fin)]/V_R
 >=epsilon_0 P(H_event^c)
   +E[1_(H_event) exp(-lambda_R) (u/V_R)
                    int_(T_D) J_R(D,omega^*) nu(domega^*)].

Subtracting the unconditional source-fee bound from R10 proves T18 with exactly the printed constants and total-level p_R. There is no double counting between the branches, no omitted past-domain loss with a negative sign, and no conditional replacement of the endpoint fee.

T18 is a rigorous lower interface, not an equality for the final response. Although T12 pays intensity of T_D, it supplies no positive lower bound for J_R on that type set. The candidate explicitly retains this missing comparison.

## R12. Macro scope and limits of the result

T13 is a paid positive-probability event for a single original RI trajectory carrying a variance-scale actual pre-increment leading mark. Its isolation cost is independent of R at fixed theta. Positivity of the constants is not uniform as theta tends to zero or infinity, and no such assertion is made.

The mark is a product of adapted potentials, not a thermal covariance. Nor does deleting one complete trajectory leave the graph or source unchanged during a sequential decomposition. No bound J_R>=constant X_D, positive conditional average version, or original macroscopic retained-response lower bound has been proved here. The full non-Gaussian conformal-field goal remains open.

The main theorem only needs the received B51 input, the original RI construction and normalization, finite Poisson calculus, and full-variance domain monotonicity. No arbitrary-graph KS extension, critical exponent assumption, inverse-covariance property, or iid approximation appears.

## R13. Primary reading actually performed for this review

I freshly retrieved A.-S. Sznitman, Vacant set of random interlacements and percolation, arXiv:0704.2560v3, https://arxiv.org/pdf/0704.2560. The actual displayed open ranges personally read were 48-203 in turn357view1; 1151-1289 in turn357view2; 1231-1407 in turn357view0; and 387-917 in turn358view0. Additional disjoint find-result snippets were displayed; they are not claimed as a whole-paper read. This bounded intake was completed by 2026-10-13 04:43:04 UTC.

Operative interfaces checked were the trajectory space and intensity at 70-102, the equilibrium/Green equations at 476-511, the trajectory measure statement at 716-776, the Poisson construction/Laplace law at 1169-1214, Proposition 1.3, and the normalization modifications in Remark 1.4 at 1261-1292. The avoidance and singleton formulas at 1351-1396 were also checked. I do not claim independent reconstruction of the entire trajectory-measure construction or a full 45-page reading. Campbell and the one-point integral were independently derived in R5 and R9.

The B51 inputs are exactly the two frozen blobs identified in T4. My formation authorship and actual prior complete readings of those inputs are disclosed in R0; they are not a new independent B51 audit. The B54 author's reports of prior B37/B43/B47 readings are accepted as provenance statements in this manuscript, not inherited as my own new readings or used to replace the proof. Those overlap objects are not required premises for T5-T18, and this review does not certify every novelty claim against unreceived historical text.

## R14. Final judgment and delivery boundary

All Sections 1-7 and T1-T18, including unnumbered source/trajectory qualifications and provenance, have been examined. Full scoped PASS on exact blob 2e9d09d04e47110bc38f561f81b0e5172b8d224a; zero mathematical R1 requests, no mandatory correction.

This is one new independent B54 vote by /root/critical_profile_quantitative. Formation credit stays with the named writer and root. No earlier vote is duplicated, no B51 statement is upgraded, and no author/root reception or publication is prefilled. This review changes no candidate, frozen object, repository branch, shared index, other unit, or Forum. Its own exact creation and complete readback times will be reported after those acts occur.
