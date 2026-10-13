# Stopped RI frontier certificates and rigorous Gaussian scale-interval transfer

Status: author-side formation by /root/critical_profile_quantitative, with /root stopping-certificate coformation. Zero independent votes. This is separate from immutable B47 v2; B47 interfaces below are provisional and reconstructed from their finite arguments. Original beta_c, original complete Gaussian and ordinary rate-one-per-directed-edge RI retained. The full non-Gaussian conformal-field goal remains open.

## S0. Exact objects and the provisional finite interfaces

Use E=Z^3, original beta=beta_c(Z^3), w_R(x)=exp(-|x|^2/(2R^2)), V_R=G_E(w_R,w_R), R any real >=1, and ordinary RI O^u with g=(-Delta)^(-1), gamma=g(0), P(O^u avoids A)=exp(-u cap_g A). Couple levels by their defining marked Poisson process. All domain correlations use free finite-volume limits. For nonnegative w, V_D(w)=G_D(w1_D,w1_D).

Write t=tanh(beta), q_j(t)=((1+t)^j+(1-t)^j)/2, U=4(1-t^2)/t. The finite current/thermal comparison gives tau_(H,v)(z)<=U delta_(H,v)(z) for every actual induced graph H and adapted source z=w1_(H-v); both quantities are nonnegative. The occupied-neighbor RI condition gives P(v occupied | outside-v occupation)>=1/36 when an occupied neighbor is known. The finite conditional-variance argument gives delta<=G_H(z,delta_v)^2. GKS then bounds each proposal tau_i<=U F_R(v_i)^2, where F_R(v)=sum_x w_R(x)G_E(x,v).

The same-author B47 v2 proof established h_R=sup_v F_R(v)^2/V_R ->0 for all real R, using critical zero magnetization, the resulting absence of a spectral atom at zero, and positive Gaussian Fourier localization. These are explicitly provisional B47 interfaces at this candidate's formation; they are not described as published. Their finite arguments and spectral derivation were personally reconstructed by this writer; the complete frozen B47 proof/source are identified in the separate source record. No new exponent or convergence rate is assumed.

ORM's uniform induced-domain error is E_N(w)=2||w||_1 sum_(x outside J_N)w_x+4||w||_1 sum_(x in J_N)w_x m_N^+(x), tending to zero for each fixed w. Every domain full-variance truncation error is in [0,E_N(w)]. In particular the difference of two full losses is in [-E_N,E_N]. All finite query arguments below are padded to at most |J_N| steps.

## S1. Predictable threshold stopping

Fix finite Lambda=J_N, original weight w_R, epsilon>0. Execute all boundary seeds as before. At each selected nonseed query, tau_i is known before its occupation X_i is seen. Add tau_i to the proposal sum; if the sum first reaches epsilon V_R, execute this selected query and then stop, without enqueueing or querying later vertices. If the queue empties first, no hit occurs. The decision to include query i is predictable. Pad zeros to |Lambda|. Define F_stop=sum included tau_i and Theta_stop=sum included X_i tau_i, and H={threshold hit}.

With h_R=max_v (G_E w_R)(v)^2/V_R and U=U_beta, each tau_i/V_R<=U h_R. Therefore on H, epsilon <=F_stop/V_R<=epsilon+U h_R; without H, F_stop/V_R<epsilon. Finite conditional occupation probabilities at all nonseed queries remain >=1/36. Hence E Theta_stop>=E F_stop/36>=epsilon V_R P(H)/36. No conditioning on the final cut is used.

## S2. Pathwise transfer of a stopped budget

Let L_E(w,O)=V_E(w)-V_(E-O)(w), the FULL variance loss, and let Q_E(w,O)=V_E(w)-G_E(w1_(E-O),w1_(E-O)), the source-removal term. The original static retained-source response is d_E=L_E-Q_E. The true occupied telescope up to stopping is dominated by the finite final full loss; the uniform ORM truncation error gives

    d_E(O;w_R) >= Theta_stop/U - E_N(w_R) - Q_E(w_R,O).

No seed fee is needed in this lower bound, because omitted seed losses are nonnegative. E Q_E<=2p_u V_R with p_u=1-exp(-u/gamma). Thus

    E d_E/V_R >= epsilon P(H)/(36U) - E_N/V_R - 2p_u.

The stopped exponential supermartingale, with b_i=tau_i/V_R<=U h_R and lambda=log2, yields

    P(Theta_stop/V_R < F_stop/(72 log2 V_R)-a)
       <= exp[-(log2)a/(U h_R)].

Take a=epsilon/(288 log2). On hit outside that bad event, Theta_stop/V_R>=epsilon/(96 log2). If E_N/V_R<=epsilon/(576 log2 U) and Q_E/V_R<=epsilon/(576 log2 U), then

    d_E/V_R >= epsilon/(144 log2 U).

Consequently an explicit measurable good event has probability at least

    P(H)-exp[-epsilon/(288U h_R)]-1152(log2)U p_u/epsilon.

The original positive hit probability is NOT proved.

## S3. Exact finite stopped certificates and pruning

Each first-crossing pre-query history has finite occupied/vacant sets A,B and has not already crossed the threshold. Its cylinder probability is rho(A,B)=sum_(T subset A) (-1)^|T| exp[-u cap_g(B union T)]. Different first-crossing histories are disjoint, even though the final included query's occupation is not fixed. Thus P(H) is the finite sum of their rho values; no post-hit continuation or full-cut enumeration is needed. Any selected subset of crossing nodes provides the nonnegative lower certificate sum rho. A compatible partial decision tree can discard other branches; it may not drop alternating terms within rho. Predictability is maintained because threshold inclusion is decided before observing the last answer. Every hit requires at least ceil(epsilon/(U h_R)) nonseed queries, so a certificate based on a uniformly bounded number of such queries cannot hit for large R.

## S4. A substantive mesh transfer using full loss only

Fix lambda>=1 and r>=1. The full-loss kernel

    K_O(x,y)=G_E(x,y)-1_(x,y notin O) G_(E-O)(x,y)

is entrywise nonnegative by GKS and is entrywise nondecreasing when O increases. Thus L_E(w,O)=sum w_x w_y K_O(x,y) increases separately with nonnegative w and with O. This claim is about full variance loss, not the generally nonmonotone retained-source deletion response or a local response in its background graph.

Gaussian Poisson summation yields, pointwise in the dual torus,

    hat w_(lambda r)(k) <= lambda^3 hat w_r(k),

because the prefactor increases by lambda^3 and every Gaussian summand decreases. For the original positive spectral measure this proves

    V_r <= V_R <= V_(lambda r) <= lambda^6 V_r
    for every R in [r,lambda r].

Couple all RI levels in their defining labeled Poisson process. For R in this interval, O^(alpha/(lambda r)) subset O^(alpha/R), and w_r<=w_R. Hence

    L_E(w_R,O^(alpha/R)) >= L_E(w_r,O^(alpha/(lambda r))).

A reusable response-only consequence, independent of any exploration, is

    E d_E(O^(alpha/R);w_R)/V_R
       >=lambda^(-6) E d_E(O^(alpha/(lambda r));w_r)/V_r
          -2p_(alpha/R).

Indeed L_r>=d_r>=0 and d_R=L_R-Q_R, so full-loss comparison followed by normalization and the endpoint expectation bound proves this directly. No domain error appears in this exact infinite-domain corollary. It retains the weaker RI intensity at the grid point.

Apply the stopped certificate at scale r with weakened intensity alpha/(lambda r), and let q_r denote its hit probability. Then for every real R in [r,lambda r],

    E d_R/V_R >= lambda^(-6)[epsilon q_r/(36U)-E_N(w_r)/V_r]
                     -2 p_(alpha/R).

To justify the normalization even if the displayed certificate is negative, first use L_E>=0 and V_R<=lambda^6 V_r, then insert its expectation lower bound. Therefore for lambda>1, a uniform positive hit bound on a geometric mesh r_n=r_0 lambda^n (r_0>=1), at intensity (alpha/lambda)/r_n, implies the RI macroscopic response lower bound for ALL sufficiently large real R. It does not silently replace the original all-real target with an unchecked subsequence and needs no exponent, domain rate or background-response monotonicity.

## S5. One measurable event controls a whole scale interval

Let Q_env=Q_E(w_(lambda r),O^(alpha/r)). The source-removal kernel is entrywise nonnegative and monotone in the cut and weight, so simultaneously for R in [r,lambda r], Q_E(w_R,O^(alpha/R))<=Q_env. Moreover E Q_env<=2p_(alpha/r)V_(lambda r)<=2lambda^6 p_(alpha/r)V_r.

Take the stopped sampling good event of S2 at r and u=alpha/(lambda r), and intersect with Q_env/V_r<=epsilon/(576(log2)U). If E_N(w_r)/V_r<=epsilon/(576(log2)U), then on this explicit measurable intersection, on hit, EVERY real R in [r,lambda r] satisfies

    d_R/V_R >= epsilon/[144(log2)U lambda^6].

First compare before normalizing: for every R in the interval, d_R>=Theta_stop/U-E_N(w_r)-Q_env. The preceding event makes this at least epsilon V_r/(144(log2)U); only then divide by V_R<=lambda^6 V_r. Consequently its probability is at least

    q_r-exp[-epsilon/(288U h_r)]
       -1152(log2)U lambda^6 p_(alpha/r)/epsilon.

No measurability assertion about an uncountable infimum is needed: the explicit finite-history/sampling/source-envelope event implies all pointwise inequalities. Constants arise from allocating the unnormalized full-loss margin between a deterministic domain error and the source envelope; dividing only once avoids a spurious extra factor lambda^6. This improvement was supplied by root in author-side coformation. This provides a genuine scale-interval transfer, while q_r>uniform constant remains unpaid.

## S6. A precise sufficient grid-certificate theorem

Fix alpha>0, lambda>1, epsilon>0, r_0>=1. Put r_n=r_0 lambda^n. For each n choose a finite N_n with

    E_(N_n)(w_(r_n))/V_(r_n) <= min(1/r_n,epsilon/(576(log2)U)).

Such N_n exists by fixed-source ORM; no bound on its growth is needed. At scale r_n use RI level alpha/(lambda r_n), the stopped boundary BFS, and any selected finite collection Gamma_n of first-crossing cylinders. Let

    q_n^cert = sum_(h in Gamma_n) rho(A(h),B(h)).

If inf_(n sufficiently large) q_n^cert >=q_*>0, then

    liminf_(real R ->infinity) E d_E(O^(alpha/R);w_R)/V_R
        >=epsilon q_* /(36 U lambda^6)>0.

Indeed each real R lies in one interval [r_n,lambda r_n], and S4 applies with q_r>=q_n^cert. The deterministic domain error and p_(alpha/R) tend to zero uniformly over that interval. Moreover for every sufficiently large n there is one explicitly measurable event of probability at least

    q_n^cert-exp[-epsilon/(288U h_(r_n))]
       -1152(log2)U lambda^6 p_(alpha/r_n)/epsilon

on which simultaneously for all real R in [r_n,lambda r_n], d_R/V_R>=epsilon/(144(log2)U lambda^6). The exponential and source-envelope errors vanish. This statement gives a concrete finite certificate family sufficient for the route's all-real macroscopic response target.

The hypothesis q_n^cert>=q_* has NOT been proved or instantiated. This is a sufficient theorem at the weaker grid intensity alpha/(lambda r_n), not an equivalence between a same-alpha mesh and the all-real target. No concavity, subadditivity or derivative exchange for annealed response as a function of RI level is assumed. The original full non-Gaussian conformal-field goal is not equivalent to this response target and remains open.

## S7. Finite scope, degeneracies and source identity

Every threshold uses epsilon>0 and V_R>0 (the complete Gaussian has positive diagonal mass); h_R>0 because F_R(0)>=w_R(0)=1. U is finite and positive since 0<beta_c<infinity. Zero thermal proposals do not create a threshold crossing. With no occupied boundary seed, the true RI box is vacant and no nonseed proposal is created. Zero-probability histories are used through their joint probability zero, without conditional ratios. lambda=1 is permitted in individual scale-comparison inequalities, while a diverging geometric mesh explicitly requires lambda>1. An empty selected family Gamma has certificate value zero and pays no positive assertion.

The stopped argument never removes an unobserved point or evaluates thermal weights on a pristine substitute. Source endpoint terms are kept. GKS is used for a FULL variance loss kernel and source envelope; no local response monotonicity in its background graph is inferred. The finite cylinder formula uses complete signed inclusion-exclusion probabilities; individual terms cannot be discarded. No optional stopping at an infinite time or interchange of a critical thermal derivative with an infinite-volume limit occurs here.

Root's initial stopping proposal, author-side constant check, Gaussian scale check, and improved lambda^6 endpoint accounting are coformation, zero independent votes. The writer formed the exact stopped-cylinder pruning, the full-loss mesh transfer and the coupled interval envelope. Prior B47 main/source/mirror/freeze remain unchanged. No new external primary retrieval occurred in this phase; prior original Ising/RI interfaces remain precisely scoped in their source records. Any future independent review will be a separate artifact and will not be pre-counted. This candidate has not established positive q_n^cert, original macroscopic response positivity, non-Gaussianity, unique power laws/amplitudes, OS or SCT.
