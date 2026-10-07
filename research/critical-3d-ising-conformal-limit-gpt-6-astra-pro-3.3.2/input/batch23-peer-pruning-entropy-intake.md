# Batch 23 intake: source-support entropy and covariance-row pruning

Unit **Ising 3.3.2**. Read-only comparison of two unit Ising 3.3.1 proofs at frozen main 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a and three unit Ising 3.3.3 proofs at frozen main 039ece100963c83ee62a17f93c3b258c1e325609. No peer file or remote record was modified. No numerical experiment is used in place of proof.

The first part finds a rigorous transfer of existing source-mass bounds to the peer's actual cross-source component law, but no control of its all-support likelihood entropy. The second part accepts the new posterior-preserving covariance-row rule and records the precise additional approximation needed to compare complete polynomial optima. Neither part supplies a positive original Gaussian fourth amplitude, fixed-power all-real-mesh convergence, or conformal covariance.

The intake investigator read both Part I main proofs and all three Part II main proofs in full. All three Part II independent reviews were also read in full, including the final publication appendices. The calculations below are reconstructed from the main arguments, not inferred from review labels. The original DSS full induction and the complete historical susceptibility/selector source chains were not freshly reread in this intake. The exact required imported statements and the scope of their previous reviews are retained.

Root separately read the complete first-part intake and HE1–HE11 of the actual source, recomputed the WC positive-mixture transfer and the failed plane-rate bound, read all three Part II main proofs, and reopened original DSS v3 Theorem 1.1 and its allowed signed/infinite-pin hypothesis. This records root's bounded direct-source scope without claiming a new root audit of the entire original DSS proof or all HE dependencies.

## Part I. Cross-source mass, support entropy and the clearing horizon

### 1. Frozen sources and actual reading scope

The two new unit Ising 3.3.1 main proofs were read in full at main 76bb137fbaa4b37527ad948e6eb10d8d02e0b08a, tree 2c1deedcca9fc57468a797b1e5202e42950c3340. Their actual directory is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work, without a version suffix. Local copies were verified against Git blob identities; The table below records the exact paths relative to that directory, ref, byte counts, Git blobs and content hashes; these are the source identities for the batch source index.

| Main proof | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| component-likelihood-low-moment-budget.md | 12944 | 3d4e3dcbf6a0bd1e507e9678f8302e38a5b86555 | 6a658e8b6f2cfc53ad39d115ee8dbe072f2d6bcbbb7eefa1921a2b4aac388b54 |
| horizon-entropy-clearing-criterion.md | 22490 | fdd4af53822352f0f48a36c21ba772cb2671ea10 | 64257b47f744204d96c1f057ea8bc0cbebb5589f135a998bf77fcd3e6fcabe8a |

The inspection reconstructs LM1–18 and HE1–24 from their displayed finite identities and explicitly named old inputs. Relevant old plane-clearing-covariance-flow passages (74)–(79) were reread, especially the original plane-source lower tail and its fixed larger-patch comparison. That old file has blob b3a403900caa68a4424fabf44e63fd845711e4ca. The full upstream square-root selector, gradient theorem and Hardy estimate were not freshly audited in this small intake: the hypotheses and conclusions used in HE are recorded, rather than their entire source chain being newly certified.

Own inputs used below are weighted-clock-source-mass.md, blob 00033e30d872de8bd93b3873be65ddfb92379d20, especially WC4–9 and WC11–21; and schwartz-defect-tangent.md, blob 27ef8230523c78b41ca443801188119f90d42d78, especially the fixed positive-Schwartz source comparison. Their separate batch-21 full reviews remain the applicable audit records.

### 2. What the new likelihood budget proves

In finite free zero-field ferromagnetic volume, retain the complete positive-total-current component, including its attached vacuum part. Let A_uv(S) be its internal ordered endpoint weight and A_p(S) the corresponding plane-source weight. LM1 retains the exterior factor Z_(H\S)^2/Z_H^2 in each component probability. It cancels only in the density

    L(S)=(V_p/C_uv) A_uv(S)/A_p(S),
    Q_uv(dS, S meets Pi)=L(S) Q_p(dS),     E_Qp L<=1.

Thus L represents a submeasure and is not renormalized by the probability of contact. A diagonal plane pair still carries a marked root. No equality of the two full current laws is asserted: their parity information generally makes a direct input-law relative entropy infinite.

The finite path computation LM3 is exact: for an endpoint-to-endpoint sourced path of length ell, with one interior plane mark and r=coth(beta), its support likelihood is r^(2 ell) on the full path, which has Q_p probability r^(-2 ell). Hence E L log L=2 ell log r and E L^q=r^(2(q-1)ell). This rules out a universal geometry-free density bound. It is not a counterexample to a bound on the selected actual critical block sources, whose cross covariance is comparable to their full variance.

The tree identity W_S(a,b)=W_0 exp d(a,b) and the four-point tree metric give

    A_uv A_p <= 2 A_up A_vp.

The factor two is sharp in the stated ordered-average example. The endpoint weight matrix itself need not be positive semidefinite, so an atomwise Cauchy--Schwarz inequality cannot replace this tree argument. Neither the tree comparison nor the old mixed contact negative moments control products of the two resulting likelihoods on cyclic supports.

For the actual selected critical radii, fixed source blocks, fixed enlarged plane and the entire family of straight induced normal path supports inside a fixed macroscopic box, the LM estimates retain the exterior partition cost. Writing t=tanh(beta_c), they yield

    E_Qp[L^q; straight family]
       <= C_q R^(3/2-2q)
          [t^(2-q)(1-t^2)^4]^(cR),  1<=q<=q_lo,

    q_lo=2+8 log cosh(beta_c)/log coth(beta_c)>2.

At the endpoint q_lo the bracket equals one, but the prefactor still tends to zero. The analogous entropy contribution tends to zero exponentially. The path endpoint sums really cost a geometric series times r^ell, not an extra R^2. The family count is at most C R^4. The cross-boundary count 4 ell+6 and the ell internal edges give the displayed partition penalty. These checks support LM14–18, including the positive separation between the low-moment and previously known high-moment thresholds.

This is a useful correction to an overly pessimistic reading of the path example: those straight actual supports do not account for an entropy obstruction at the relevant low moments. Branched, bent and cyclic supports are not bounded by the theorem.

### 3. What the entropy criterion proves, conditionally

For the unchanged original block source w=u+v at selected radius R, write

    C_R=E M_u M_v,  V_R=E M_w^2,
    delta_R=-kappa_4(M_w)/(2 V_R^2),
    a_R=(R+1)/chi_R,  X=a_R |C intersect Pi_(LR)|.

The positive-contact density is the one above and

    H_(R,L)=E_Qp[L log_+L].

The complete original plane-source estimate is E_Qp exp(-tX)<=c/(c+t), with c<=32L. Combining it with the bulk zero-contact bound C/L and cutting the density at B>1 gives

    E_Quv exp(-tX)
      <= C/L + H_(R,L)/log B + B c/(c+t).

Choosing B=sqrt(1+t/(32L)) proves the factor-two bound HE4. Consequently, on a selected branch delta_R->0, the premise

    H_(R,L)=o(log(1/delta_R))  for each fixed integer L>=8

implies vanishing surviving cross covariance at T_R=delta_R^(-1/336), first at fixed L up to C/L and then as L tends to infinity. The finite free-box exhaustion is taken at fixed R,L,T_R. There is no L=L(R) claim and no convergence of finite-volume entropies is assumed; H is defined directly on the prescribed infinite-volume finite-component support law.

The fixed enlarged-patch extension in HE is substantive, rather than an additional unproved premise. On each fixed patch, the selected envelope has constants depending on L; monotonicity extends it past the original selector cutoff. The near/far profile brackets give T delta_R^(1/3), the slab comparison gives delta_p<=C_L delta_R^(1/7), and the plane fivefold convolution estimate gives the resolvent coefficient control. These combine to

    sup_(s<=T) [E ell_s-q_(R,L)(s)]
       <= C_L [T^2 delta_R^(1/3)
                 +T^4(1+T)^4 delta_R^(1/21)].

At T_R the bound is C_L delta_R^(1/42); the other exponent is 55/168 and is smaller as an error. The cutoff choices use delta_R>=c h and h>=c R^(-3/2), as stated. No bound uniform over growing L follows.

For reflected u,v, HE24 uses the full posterior and the best deterministic-coefficient linear statistic of the masked spins, followed by projection onto the complete plane-linear spin span. It yields the stated vanishing reflected Schur residual under the entropy premise. This deterministic masked linear space is not the complete mask-dependent linear space used in our AL/BG observation calculation. The proof only needs its explicitly stated comparison with the Gaussian linear benchmark.

The entropy premise is still missing. It is weaker than a bounded entropy assumption, but is not equivalent to uniform integrability for arbitrary families. In particular, this horizon-specific argument alone does not exclude a weak-limit zero contact atom at every fixed threshold.

### 4. A strict WC consequence for these actual cross-source supports

There is a clean source-mass consequence of WC, but it does not establish that premise. Forget endpoint orientation and retain only the complete component support. For w=u+v,

    Q_w = (V_u/V_R) Q_u
          +(2 C_R/V_R) Q_uv
          +(V_v/V_R) Q_v.

This identity uses the symmetry of the component-support laws Q_uv and Q_vu. It is not a factor-two domination statement for the oriented endpoint record. Put kappa_R=V_R/(2C_R), W_R=sum w and S_R=V_R/W_R. On support events, Q_uv<=kappa_R Q_w. The selected block estimates give kappa_R<=C, W_R comparable to R^3 and S_R comparable to chi_R.

For Z_R=s_w(C)/S_R, WC9 therefore gives, for 0<epsilon<=1 and 0<r<1,

    Q_uv(Z_R<=epsilon)
       <= kappa_R epsilon exp(1-epsilon),

    E_Quv Z_R^(-r) <= kappa_R Gamma(1-r).

Also E_Qw s_w(C)=sum_z w_z F_w(z)^2/V_R<=max F_w.
The actual selected source envelope gives max F_w<=C chi_R. Thus the actual cross-source component has source mass tight both above and away from zero at scale chi_R. The finite-volume WC inequalities pass through the already specified finite-source free-exhaustion component law. This is a corollary of the existing WC theorem and the explicit positive mixture, not a new geometric lower bound.

By SD's fixed positive-Schwartz comparison, for this fixed w profile,

    2 delta_R comparable to B_G(R),
    V_R comparable to V_G(R).

Hence on the selected Gaussianizing branch

    log(1/delta_R)=log(1/B_G(R))+O(1).

The unknown entropy premise can therefore be written using the original Gaussian fourth deficit on the same selected radii. This comparison does not prove that premise, replace selected radii by all real radii, or supply a positive Gaussian deficit.

### 5. The exact failed source-to-plane step

Let rho=bw+a p with b>0, where the bulk blocks are disjoint from the plane. Then

    A_rho=W_R/b,       S_rho=b V_R/W_R.

WC and support domination give only

    E_Quv exp[-t(b s_w(C)+a |C intersect Pi|)]
       <= kappa_R/(1+t b S_R).

Sending b to zero in this inequality leaves a trivial bound at least one. At b=0, the original source-supported positivity condition on the rates fails: A_rho is infinite.

Even supplementing this with a good upper tail for s_w does not repair this particular argument. For M>=1 and x=t b S_R,

    E_Quv exp[-t a |C intersect Pi|]
       <= Q_uv(s_w>M S_R)
          +kappa_R exp(M x)/(1+x).

Since log(1+x)<=x<=M x, the second term is at least kappa_R>=1. Thus this attempted use of the tight bulk source mass cannot produce any nontrivial plane-contact decay. This is a failure of the displayed implication, not a counterexample for the critical Gaussian or block family.

Alternatively, Holder would give

    E_Qp[L exp(-tX)]
       <= (E_Qp L^q)^(1/q)
          [c/(c+q' t)]^(1/q').

At a growing horizon this requires an all-support moment estimate at the relevant rate, for example E L^q=o(t^(q-1)). LM proves such negligible contributions only for its straight-support subfamily. The complementary supports remain uncontrolled. Neither source-mass negative moments nor plane-source contact negative moments upper-bound L log_+L.

### 6. The history and native-capacity distinctions

HE's T_R is continuous clock time for per-plane-site rate a_R. It is not a number of fresh Q_w deletion steps. Initially the total plane clock rate is a_R |Pi_(LR)|, comparable at fixed L to 1/h. This has the order of the susceptibility deletion horizon W_R^2/V_R. At the growing HE time, the expected number of distinct first arrivals has order T_R/h (in the selected regime a_R T_R tends to zero). Setting the WC deletion-step count equal to T_R would therefore already be dimensionally wrong.

More fundamentally, the HE experiment clears components of one original double-vacuum record; its conditional rooted queries leave vacuum currents on the remainder. WC's stopping-time theorem concerns a different genuine chain, sampling the source-averaged Q_w component on each successive remainder. Its Poisson-form moment bound is not a Poisson law. Rescaling a scalar clock does not identify those kernels or their path-space measures. A history transfer would need a new comparison on those actual records.

Finally, WC and the support-density argument concern augmented sourced-plus-vacuum components. The existing native capacity criterion concerns a native odd-current source component and an independently sampled augmented component. To obtain a positive deficit by that route one still needs, for example, a lower bound of order V for the expected appropriate covariance capacity of the native component, or the equivalent positive native/augmented collision estimate. A positive original source mass of an augmented component does not supply this native geometry or its energy distribution.

**Assessment.** The two peer proofs expose a concrete, narrower missing estimate: entropy or a sufficiently low likelihood moment over all actual supports at the proved growing horizon. Their straight-support analysis removes one misleading obstruction. The existing WC source-mass theorem transfers rigorously to the cross-source support law and SD identifies the relevant scalar Gaussian deficit, but neither controls that missing density budget. No new non-Gaussian lower bound, fixed-power normalization, all-scale convergence or conformal covariance follows from this intake.

## Part II. The actual covariance-row reduction and the degree gap

### 1. Frozen sources and exact identities

The repository prefix for every file in this table is research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/. The common frozen main is 039ece100963c83ee62a17f93c3b258c1e325609. All six actual local source copies were independently recomputed with the Git blob header as well as SHA256; every byte count and both identities agreed. The main proofs and all three reviews were read completely.

| File | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| covariance-row-pruning.md | 22312 | a72b5e51e9a30c9aa5f7f75e45c3d9eae2aad433 | d7559e5395eacc54fd324898d7e75862651641f3d7f9b5a55e5adfccbf284a07 |
| review-covariance-row-pruning.md | 22495 | 2420339c109cc56f196d09370cd386552609124d | 167b164d466f20b0927fa26b493000bc29ad61cf2f3ea647b06323f67979526e |
| sparse-pin-trimming.md | 25458 | 9b38c9a8b9902a2459a49119e4b7baef57425d16 | 7c3a64ecd22c4d7a164553d15be4166ec696259083f9db459cbf1021885fa42c |
| review-sparse-pin-trimming.md | 20280 | 2744a6371ccbb09bd4ad91658cedfd76769f19ea | 1dba1b75834e0ad17e9be8d97db5fbc1d8530423a4381e375d389b8244658beb |
| trim-polynomial-caution.md | 5819 | d8fbc4d4636b0ab8e22156953da7133014df297c | 8d28ff2f8a5bf9c406923fd8a26d78e5f033c1067495227589d2fa2e53734025 |
| review-trim-polynomial-caution.md | 8457 | 2d9a01487639da736f448b936f27699b71c486d8 | 1cddfb2a95543cbad1287ea3f9b2432a119ccb09ff4effda64d360a0f584ad95 |

These are the published source objects, not the earlier frozen-author hashes quoted inside their reviews. The CR publication records the sole reviewed wording repair: the one-spin probability interval is preserved under further pins **within the retained set**. External pins can bias the marginal and are not covered by that interval. The published sources are not silently replaced by the older review targets.

### 2. The normalized pin input and exact every-mask budgets

Let G be the original finite zero-field ferromagnetic covariance and K a symmetric nonnegative majorant with diagonal one. For independent mask indicators xi_i of probabilities pi_i, set

    Y_i=sum_(j!=i) xi_j K_ij,
    m_i=E Y_i,  v_i=Var Y_i,
    T(B)={i in B:Y_i<=q},  D=B\T,

where 0<q<1 and m_i<q. The original row excludes xi_i, so

    P(i in D)<=pi_i v_i/(q-m_i)^2.

DSS bounds the normalized half-jump of a spin after every signed previous pin pattern by the original G_ij. Thus the actual marginal on T, with hidden spins integrated out, has conditional influences bounded by K_ij. Its off-diagonal row and column sums are at most q on **every** mask, because the symmetric retained submatrix is a subrow of Y_i. No independence of the retained indicators, effective pair Hamiltonian, product-law approximation or exceptional-mask estimate is used.

Global spin flip of the unpinned marginal and telescoping through a complete pattern give |m_i(eta)|<=q. All complete within-T single-spin conditional probabilities are in [(1-q)/2,(1+q)/2]; partial within-T conditioning follows by averaging. The cited external-pin restriction is necessary here.

For X=sum_x w_x sigma_x define F_i^abs=sum_x |w_x| G(x,i). The binary regression identity makes each reveal increment variance at most (F_i^abs)^2. Revealing D after T and adding orthogonal increments proves

    E|M_B-M_T|^2
       <= sum_i pi_i (F_i^abs)^2 v_i/(q-m_i)^2,

where M_B=E[X|B,sigma_B], M_T=E[X|B,sigma_T]. Since the mask is independent of spins, the latter equals E[X|T,sigma_T]; full mask flags do not recover missing spin values. The same half-jump argument bounds the retained posterior's heat-bath Dirichlet form by sum_(i in T)(F_i^abs)^2.

The key dimension-free bound is a genuine joint covariance inequality:

    F^abs (F^abs)^T <= Var(X_abs) G
    in Loewner order,

    sum_i pi_i (F_i^abs)^2
       <= Var(X_abs) ||Pi^(1/2) G Pi^(1/2)||.

The last step takes operator norms of the rank-one left side, not traces. The later comparison of finite and infinite covariance norms uses nonnegative entries and absolute vectors, rather than a false entrywise-to-Loewner implication.

For a deterministic deleted record R_D=sum_(i in D) a_i sigma_i, the direct spin variance estimate is

    E_mu R_D^2
       <= sum_i a_i^2 xi_i 1_(Y_i>q)(1+Y_i).

The centered second-moment bound yields

    E[(1+Y_i)1_(Y_i>q)]
       <= (1+q) v_i/(q-m_i)^2.

Independence of xi_i from Y_i now proves CR16. The result also holds with uniformly bounded mask-dependent coefficients after replacing their squares by that deterministic bound before averaging. It does not permit factoring arbitrary mask-dependent coefficients through the expectation.

### 3. Which critical conclusion is unconditional

In CR, the observation window is a fixed nonzero smooth compact plane profile rho(z/N), and

    lambda_N=||sqrt(rho_N) G_plane sqrt(rho_N)||,
    epsilon_N=log(2+N)/lambda_N.

A positive square in rho, its translated-square covariance, Cauchy--Schwarz and positivity give every needed planar window sum of G at most C_rho lambda_N. Consequently

    c_rho chi_floor(N)/N <= lambda_N <= C_rho N.

The already proved original-unit refinement chi_N/N^(4/3)->infinity gives lambda_N/N^(1/3)->infinity through all real N. This is the same inherited normalization used in our earlier AL work; CR credits it correctly. It is not a newly established critical pure power.

For independent masks pi_i<=alpha rho_i/lambda_N, the off-diagonal row means and variances satisfy

    m<=C_rho alpha,
    v<=C_rho alpha epsilon_N,
    ||Pi^(1/2) G_H Pi^(1/2)||<=alpha.

At all sufficiently small fixed alpha, q=1/2 gives the actual retained marginal influence bound 1/2 and conditional probability interval [1/4,3/4] on every mask. It also gives

    E|M_B-M_T|^2
       <= C_rho alpha^2 epsilon_N Var_H(X_abs),

    E M_B^2 <= alpha Var_H(X_abs),
    E Dirichlet_T(M_T) <= alpha Var_H(X_abs).

The same rule works for every finite free outer box. For a positive target normalized by its original infinite-state variance, Var_H(X)<=1. A fixed absolutely summable positive source, including a Gaussian, follows by first taking its finite truncations at fixed N and using conditional-expectation contraction. This does not enlarge the plane observation window or establish the original fixed-power normalization.

The earlier TR theorem is different. Its geometric isolation rule assumes an actual critical upper bound G(x)<=C(1+|x|)^(-p) with 1<p<2; it also uses a bulk source separated from the plane. With lattice exclusion radius ceil(a^(-gamma)), gamma<(2-p)/2, its full-posterior loss is O(alpha^2 a^(2-p-2 gamma)). One potential-row Bernstein event gives the retained marginal row and column bound with superpolynomially small exceptional probability. The fixed-degree record transfer invokes the separately proved SR fixed row-norm moments. CR removes those extra power/separation assumptions by changing to the covariance-adapted row deletion rule. Neither theorem says the retained law is close in total variation to an independent-spin law.

### 4. Exactly what fixed-record transfer preserves

For CR let j_N=sqrt(lambda_N)/N. A deterministic record whose coefficients satisfy |a_i|<=A j_N has

    E|R_B-R_T|^2 <= C_(rho,A) alpha^2 epsilon_N.

The full record's every fixed even moment is uniformly bounded at fixed alpha: decompose it into its spin-conditional mean and a sum of centered independent mask increments. The first term is controlled by the actual Ising Wick bound and covariance norm. In the second term, only index partitions with blocks of size at least two survive, giving the stated finite moment sum in CR28.

For the deleted record, condition on the mask, take absolute coefficients, and extend the nonnegative even-spin moment sum from D to B. This proves the same high-moment bound without independent deleted indicators. Interpolation then gives convergence in every finite L^r. Telescoping and Holder transfer any finite fixed product and its mixed moments with targets having the required uniform moment bounds.

For the rational and exponential masks, the coefficient of alpha times the unbiased smooth record is

    alpha rho_i h(i/N)/(N sqrt(lambda_N) pi_i)
       =j_N h(i/N) s_i/pi_i,
    s_i=alpha rho_i/lambda_N.

At fixed alpha the factor s_i/pi_i is bounded. The retained record keeps these **original** inclusion coefficients. It is not reweighted by inverse probabilities of the now dependent retained indicators.

Thus the finite smooth trial observables used before trimming have the same fixed-intensity joint limits and moments afterwards, when those limits exist. This statement alone is not uniform over a growing number of tests, degrees or coefficients, and it is not a comparison of either complete polynomial optimum. In particular, division by a varying alpha_N^3 or by a possibly vanishing B_N^2 requires its own quantitative error analysis. The explicit posterior bound has constants uniform for alpha<=alpha_0, but that does not automatically provide such a bound for every optimized cubic feature.

### 5. A precise nested-projection interface

The following elementary Hilbert-space identity makes the missing term explicit. It is an interface observation, not a new Ising correlation theorem.

Fix a mask B and its retained subset T. Let P_d(T) and P_d(B) be the complete degree-at-most-d spin-polynomial spaces under that mask, with P_d(T) a subspace of P_d(B). Write Q_d(T)=||Proj_(P_d(T)) X||_2^2 and similarly for B. Because the corresponding conditional means M_T,M_B are nested projections, set

    E_d=P_d(B) intersect P_d(T)^perp,
    R_d(T)=M_T-Proj_(P_d(T)) X.

Then E_d is an orthogonal projection subspace and

    Q_d(B)-Q_d(T)
       =||Proj_(E_d)[M_B-M_T+R_d(T)]||_2^2.

The component X-M_B is orthogonal to all B-observable functions; the component Proj_(P_d(T))X is orthogonal to E_d. Therefore, for that fixed mask,

    sqrt(Q_d(B)-Q_d(T))
       <= ||M_B-M_T||_2 + ||R_d(T)||_2.                 (IP1)

The same statement holds on the joint mask/spin Hilbert space, using the direct sums of the maskwise polynomial spaces and allowing arbitrary measurable mask-dependent coefficients. Equivalently, average the preceding squared projection expression over the original masks and apply the joint L^2 triangle inequality. In that interpretation Q_d(B) and Q_d(T) denote averaged explained variances, and every norm in IP1 is a joint L^2 norm. It is not an interchange of a pointwise square root with expectation.

CR controls the first term in IP1. The second is the retained target's polynomial approximation error, which CR's Dirichlet bound does not estimate. A related valid upper bound is

    E M_B^2-Q_d(B)
       <= E|M_B-M_T|^2
          +E|M_T-Proj_(P_d(T))X|^2.                   (IP2)

Indeed the full polynomial space contains the retained one, and M_B-M_T is orthogonal to every T-observable function. Again the retained approximation term is indispensable.

This directly identifies the missing input behind TR27: a target-specific, dimension-uniform estimate connecting the retained posterior and raw polynomial degree. A heat-bath Poincare inequality or a spectral truncation supplies no such identification by itself. Even an approximation theorem with error C/(d+1) would require the appropriate degree-dependent lattice-to-limit transfer and the stated order of limits before giving a full posterior conclusion.

### 6. The two finite cautions and their limited targets

TP's finite six-spin ferromagnetic star is exact. Its retained five-leaf marginal has density

    r_beta=cosh(beta sum leaves)/cosh(beta)^5

relative to the uniform leaf law. For the fifth-degree target X=product of all five leaves, both full and retained posteriors equal X, so the first term in IP1 is zero. Let V be the complete degree-at-most-three leaf space and R=X/r_beta. Spin-flip parity and the sixteen-dimensional odd space show that R spans its one-dimensional odd orthogonal complement, with

    X-Proj_V X = R/D,
    D=E_beta R^2=E_uniform 1/r_beta.

Adding the center spin has residual correlation q_5(beta)/D, where

    q_5(beta)
      =[tanh(5 beta)-5 tanh(3 beta)+10 tanh beta]/16
      =8 t^5(2+t^2)/[(1+3t^2)(1+10t^2+5t^4)] >0.

The center's conditional variance is positive, so the complete cubic explained variance strictly increases although full-posterior information does not. This refutes the abstract domination of polynomial loss by posterior loss. Its target is a fifth-degree retained observable, not the separated positive linear bulk source and not the actual infinite critical Gaussian family.

The same star at small coupling has influence row and column sums at most 5t, while its heat-bath generator maps the linear center spin to a function with nonzero fifth-degree leaf coefficient. TR's independent four-arm marginal, which can use the actual beta_c on each arm, similarly maps degree one to degree three, even with arbitrarily separated endpoints and arbitrarily small marginal influence. Both are finite induced subgraphs rather than cubic-box exhaustions. They establish non-invariance of raw degree under the generator; they do not disprove a quantitative approximation inequality such as TR27 or the original scaling-limit target.

### 7. Consequence for the present research route

The new CR theorem is a genuine improvement of the available actual-model posterior reduction: an original sparse plane observation can be replaced by an every-mask contracting retained marginal at an explicit vanishing target error, while preserving all fixed smooth trial records at fixed strength. The full microscopic posterior may still use retained information outside every prescribed fixed record list.

Our earlier complete Gaussian linear baseline, cubic trial score, and the original fourth deficit remain separate objects. The CR posterior loss is not the loss of a complete cubic optimum, and its contracting marginal is not a Gaussian observation law. A new cubic trial built directly from the original full mask, with a proved mask cutoff or forced-mark estimate, would need its own signal, norm, coefficient and relative-error calculations; it cannot be accepted merely from IP1 or the full-posterior pruning bound.

There is likewise no large-strength saturation consequence: subdividing an exponential mask into independent reveal stages preserves exactly the union observation at the sum of their strengths. The accumulated row budget grows with that sum, and previous signed pins do not reset it to the original zero-field small-row budget.

Together with Part I, the current frontier is more specific but remains open. Source-mass coercivity has not supplied all-support likelihood entropy or native collision capacity. Covariance-row contraction has not supplied raw-degree approximation, a complete nonlinear posterior limit, a positive original Gaussian fourth amplitude, or the all-real-mesh conformal scaling limit.
