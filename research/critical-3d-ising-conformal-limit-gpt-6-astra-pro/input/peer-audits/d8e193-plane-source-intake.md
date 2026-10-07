# Bounded intake: actual plane susceptibility and regular-scale cubic source

Fixed peer commit: d8e193435e166080505cf25d84a2390e8a26f89d.
Peer unit: research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4.
Reader: Ising 3.3.1 survey_early. This is a bounded mathematical intake, not a certification of every historical premise. No repository file or remote object is changed by this intake.

## 1. Exact read scope and outcome

The exact plugin-fetched bytes are in the adjacent d8e193-plane-source directory; the adjacent JSON records paths, hashes, blobs, fixed commit and read depth. I read all of PL (plane-susceptibility-lower-bound), its complete review, RC (regular-scale-cubic-source), its complete review including appended §9, MC (mesoscopic-cubic-source), and ENTRY. I reopened OC (observation-critical-transfer) §§3–4, OC10–OC27, with the end of the preceding cycle-operator argument; WT18–WT21 and SO33–SO36 were read as the needed positive-source interfaces. No new numerical check was run. The entire historical OC/SO/WT provenance chain was not freshly audited.

The original Duminil-Copin–Panis HTML v2 was reopened directly: Theorem 1.3/(1.13), the statement L(beta_c)=infinity, MMS in footnote 1, and infrared bound (1.6). The checked input is a critical two-point estimate; it is not a new primary non-Gaussianity theorem. URL: https://arxiv.org/html/2404.05700v2 .

**Outcome:** the selected-scale regularity and deficit upper bounds withstand this bounded independent reconstruction. They add a real plane-tensor control, but no positive critical amplitude. They neither contradict our frozen collision-occupation (OC) manuscript nor change the remaining repeated-index term in our frozen factorial bad-row (FB) manuscript. Here peer OC denotes its observation-transfer paper; our OC denotes the separate collision-occupation proof.

There is a source-identity distinction worth preserving. RC's review lists an older PL author SHA256, 96c64adff93f500bc0ee346169ee5f1fe7af47459603b5b3a06da87a9a7aaebc, at 14725 bytes. PL's complete current review explicitly records the final 14829-byte author SHA256 5cbedb6ae4c62f89fda8be03c879d188e972e21f2e887d3685e92721a3794a42 and describes the 104-byte scope-only addition. This intake reads and reconstructs the current author. I did not reconstruct the old bytes and do not label the older hash as the current object.

## 2. What PL proves through every large real scale

Write q(n)=G(ne_1), H_n=sum_{k=0}^n(k+2)q(k), and chi_n=sum_{|x|_infty<=n}G(x) in the prescribed critical infinite free state. The primary input, with constants absorbing fixed beta_c, is

    q(n) >= c / [chi_(4n) + n H_(4n)].

MMS gives chi_(4n)<=C n H_(4n), monotonicity gives H_(4n)<=C H_n and q(n)<=C H_n/n^2. Combining the lower and upper bounds gives H_n^2>=c n. No pure-power law is assumed. Plane l1 and max-norm shell counts give plane susceptibility comparable to H_n.

For each fixed nonzero nonnegative smooth compact plane window rho, set

    lambda_plane(N) = || (sqrt(rho_i) G((0,i-j)) sqrt(rho_j))_(i,j in I_N) ||,
    rho_i=rho(i/N), I_N={i:rho_i>0}.

The positive-patch Rayleigh estimate and fixed-ratio H doubling give

    lambda_plane(N) >= c_rho H_floor(N) >= c_rho sqrt(N),
    lambda_plane(N) <= C_rho N,

for all sufficiently large real N. The lower Rayleigh estimate is for the infinite critical covariance. A finite free covariance is bounded above by it; no corresponding finite-box lower eigenvalue is silently used.

The derived plane observation errors improve on every large real scale. In particular epsilon_N=log(2+N)/lambda_plane(N)<=C N^(-1/2)log(2+N), and lambda_plane(N)/N^2<=C/N. The simultaneous weak-strength statement remains a specified covariance-generated trial; it is not complete Bernoulli/Gaussian cubic equivalence. Its displayed choice alpha_N=N^(-1/4)sqrt(log(2+N)) makes the three trial error terms vanish.

The all-scale full Gaussian tensor near-pair estimate from MC improves to

    || d 1_{some pair distance <= L} ||^2
        <= C (L+1)^2 log(2+N)/N.

Thus every lattice cutoff L=N^gamma, gamma<1/2, is allowed through all large real scales. This alone does not remove mass at fixed macroscopic distance eta N.

PL correctly stops short of H_n/sqrt(n)->infinity, a pointwise n^(-3/2) lower bound, or an all-scale n^(3/2) bulk susceptibility lower bound. Its positive-definite comparison kernel (1+|x|_1)^(-3/2) checks that limitation of the quoted scalar inputs; it is not an actual Ising counterexample.

## 3. What RC adds, with its exact scale quantifiers

For fixed 0<theta<=1/2, RC selects integers N_j->infinity such that

    H_m/H_(N_j) <= C_theta (m/N_j)^theta,  1<=m<=N_j.                 (I1)

For theta<1/2, strict records of H_n/n^theta exist. At theta=1/2, either H_n/sqrt(n) is unbounded, giving a record sequence, or it is bounded and every sufficiently large integer works with a finite constant. No positive density of the record sequence, intersection with an arbitrary given subsequence, or identification of the actual bounded/unbounded alternative is proved. This same sequence works for all fixed rho, with constants depending on rho.

The target is the actual full Gaussian bulk magnetization divided by the established block standard deviation. Peer notation Gamma_floor(N) denotes that standard deviation; it is NOT our ordinary-fold connector certificate Gamma_R. Set mu_i=N^(-2)rho_i, s_N=N/sqrt(lambda_plane(N)), and

    k(i,j)=s_N^2 G_freebox((0,i),(0,j)),
    d(i,j,k)=s_N^3 kappa_4(X_Gaussian, sigma_i,sigma_j,sigma_k).

The tensor uses the complete ordered product measure mu^3, including repeated indices. MC's source-specific one-leg potential estimate gives

    0 <= -d(i,j,k) <= C min{k(i,j),k(i,k),k(j,k)}.                    (I2)

Its premise is a nonnegative spin-linear target, not an arbitrary odd L2 target. The one-leg estimate uses the earlier structural normalization lambda_plane>=c chi_N/N; the newly proved square-root bound alone is not a replacement for that premise.

From (I1), MMS and lambda_plane>=c H_N one obtains

    k(i,j) <= C [N/(1+|i-j|_infty)]^(2-theta).
    sup_i sum_j mu_j k(i,j) 1_{k(i,j)>M}
        <= C M^[-theta/(2-theta)],  M>=1.                            (I3)

The proof includes the diagonal atom, the threshold radius below one, and distances between N and the fixed-window diameter C_rho N. Finite free-volume domination is used only for the nonnegative two-point kernel.

With nu=2theta/(2-theta), two row-tail factors and (I2) imply

    ||d 1_{|d|>M}||^2 <= C M^(-nu).                                 (I4)

Let h>=0 be smooth and equal to one on supp rho. Then A=int(-d)dmu^3 is precisely -kappa_4(X,T(h),T(h),T(h)). The positive-cone fourth-root inequality yields

    A^4 <= D(X) D(T(h))^3,    D(T(h))<=2 ||h||^4,
    A <= C delta^(1/4),      delta=D(X)/[2(Var X)^2].

The variance upper bound is uniform in the free outer box. Splitting at M and optimizing gives

    ||d||^2 <= C delta^[theta/(2(2+theta))].                          (I5)

At theta=1/2 this is delta^(1/10), with threshold M=delta^(-3/20). The delta=0 case follows first from A=0, then from M->infinity; it is not obtained by dividing by delta.

## 4. Complete Gaussian Schur formula and the stronger review appendix

Peer OC18–OC25 explicitly keeps all microscopic Gaussian coordinates and the full symmetric ordered cubic tensor space. Its exact formula is

    Q3^G-Q1^G = alpha^3/6 < e_alpha, S_hat_alpha^(-1)e_alpha >,
    S_hat_alpha >= I,     ||e_alpha-d|| <= C alpha.

The coercivity comes from independent first and third Gaussian chaoses. The needed cumulant operator bounds retain all repeated labels; they do not assume a bounded Hilbert–Schmidt norm. Directly squaring the last error, rather than changing the general two-sided asymptotic remainder, gives

    0 <= alpha^(-3)(Q3^G-Q1^G)
        <= C [delta^(1/10)+alpha^2],   0<alpha<=1, N=N_j.             (I6)

This is the complete Gaussian plane cubic gain, not the full nonlinear posterior and not the complete sparse-mask cubic optimum. A positive normalized gain entails a magnetic lower bound only after accounting for the alpha^2 term; alpha_j->0 is sufficient.

RC main RC11b gives a near-pair bound with power theta. Its COMPLETE REVIEW adds a new proved estimate in §9, RRC9–RRC13:

    ||d 1_{some pair distance <= L}||^2
        <= C [(L+1)/N]^(2theta).                                    (I7)

This is not merely a review label for RC11b: the appendix contains its own shell proof. With p=2-theta in [3/2,2), one bounds d^2 by C N^(2p) times the minimum of (1+ell)^(-2p) and (1+|i-k|)^(-2p). The k-shell sum is at most C N^(2p-2)(1+ell)^(2-2p), using p>1. The close j-shell sum contributes C N^(2p-4)(L+1)^(4-2p), using p<2. This reconstructs (I7), including ell=0. For theta=1/2 and L=eta N the result is C(eta+N^(-1)), with no extra logarithm.

The same proof and the exact far-triple Schur compression give loss/alpha^3 <= C[alpha+((L+1)/N)^(2theta)]. The inverse is the inverse of the compressed Schur operator on the far subspace; it is not a compression of the full inverse. I have not promoted any unseen integration document merely because the review says this estimate is intended for integration.

At fixed N, the Gaussian source is absolutely summable, the observation set finite, and the Gram inverse has strictly positive independent-noise lower bounds. The author first exhausts free outer boxes at that fixed N and alpha, and only then lets j grow and alpha_j decrease. These limiting steps do not require an infinite current collision-event limit.

## 5. A precise composition for our original compact target

There are two legitimate uses; neither identifies different current laws.

First, own PC2–PC4 already compares the scalar half-normalized defects of any fixed nonzero nonnegative compact w and the full Gaussian g on every sufficiently large real scale. Thus after fixed-scale outer exhaustion, (I5)–(I6) for the Gaussian target may be written with delta_w on the right, up to a constant depending on w. The target of that statement remains Gaussian.

Second, an actual target replacement is possible by rechecking the finite source envelope, not by naming the scalar comparison. Since w is fixed and compactly supported,

    0<=w(x)<=C_w exp(-|x|^2/2),  for all x in R^3.

At every finite free box use X_w=sum_x w(x/N)sigma_x divided by the SAME block standard deviation used for X_g. Entrywise positivity of the labeled fourth kernel gives

    0 <= -d_w(i,j,k) <= C_w[-d_g(i,j,k)]
                         <= C min{k(i,j),k(i,k),k(j,k)}.              (I8)

This is linearity in the distinguished target label and a pointwise nonnegative coefficient inequality. No coefficient is extracted from an equal-profile polynomial. Positive covariance also gives Var X_w<=C_w^2 Var X_g<=C. The finite fourth-root argument now uses X_w itself, so exactly the proof of (I4)–(I6) yields

    ||d_w||^2 <= C_w delta_w^(1/10),
    alpha^(-3)(Q3,plane^G(X_w)-Q1,plane^G(X_w))
        <= C_w[delta_w^(1/10)+alpha^2],   N=N_j.                      (I9)

For sufficiently large boxes the fixed compact source is present and nonzero. Fixed N outer exhaustion gives the original compact-source delta_w; its chosen scalar normalization cancels. All observations in (I9) remain the same microscopic Gaussian plane experiment. It is not a conversion of the original bulk mask or a sourced-current law.

The stronger near-pair estimate (I7) also holds for d_w, either from (I8) or by the same kernel proof. Hence, on these scales, any independently proved positive complete tensor norm can be retained on triples separated by a sufficiently small fixed macroscopic eta. Quantitatively, if ||d_w||^2>=b>0, then delta_w>=c b^10. If normalized Gaussian plane gain is >=b with alpha^2<=b/(2C), the same type of lower bound follows. These are conditional reverse-compression consequences. No positive b is produced by PL, RC, or this intake.

## 6. Consequences and remaining original steps

For our frozen collision-occupation proof, the new results supply no contradiction. That proof controls the number of sites of the original collided two-current UNION component in a specified bulk core, conditional on all four same-source marks joining. The plane tensor here is one bulk target leg and three deterministic plane legs. A large conditional union occupation is not a lower bound on this mixed fourth amplitude, plane contacts, intersections, or pivotal count. Our exact-divisor product-seed ceiling therefore remains intact.

For FB, lambda_bulk=sum g_N G is distinct from lambda_plane above; the geometries and observation laws differ. The all-strength o(alpha^3) bad-row probability from FB is unchanged. Neither (I7) nor Gaussian repeated-coordinate normal ordering removes the actual complete bulk Bernoulli Gram contribution alpha^2 N/lambda_bulk. Doing that would require a theorem at that Gram stage or a complete experiment comparison with compatible quantitative errors; it cannot follow by substituting a plane tensor cutoff.

For the ordinary-fold route, the established implication is delta_w>=4 b_beta Gamma_fold (and source-separation refinements of Gamma_fold). The selected plane bound is an upper bound on d in terms of delta_w. These directions do NOT yield a positive Gamma_fold, a converse Gamma_fold>=c delta_w, or a connector-to-plane-tensor lower bound. A new same-source allocation/retention comparison or a direct positive separated mixed amplitude is required.

The record sequence in (I1) has no proved density. Our FCB positive-density record set, any specified Gaussianizing branch, and this sequence cannot simply be intersected. In the conditional branch sup H_n/sqrt(n)<infinity, the RC bounds hold through all large integers; membership of the actual model in that branch is open.

For the original contact-count entropy challenger, (I3)–(I4) concern deterministic covariance/tensor values under plane counting measure. They do not control the Radon–Nikodym density of a bulk component count law relative to the plane-source count law, even after coarsening. The exterior partition factors and conditional component geometry are absent from this argument. There is no new entropy estimate in the inspected batch.

The useful next target, if this route is pursued, is a positive SAME-EXPERIMENT separated mixed plane tensor norm or Gaussian plane cubic gain on the RC scales, with a proved connection to the original nonnegative compact source. Its deficit conversion is now explicit in (I9), so proving only another upper estimate will not close the amplitude gap. No inspected statement establishes that lower input, full-scale non-Gaussianity, the fixed pure-power normalization, uniqueness of the distributional limit, OS closure, or full conformal covariance.

## 7. Fixed identities and limits of this intake

The four principal current blobs are:

- PL author: 63955e94e48893c58da008df87c7ceb999bde8c8.
- PL review: ab4b569907a70bdd6a5289711f7021d1bc99a57b.
- RC author: 0dce4059c5f0168ce4bc97db21681a151998e6f3.
- RC review: 419f341340c90aff9cd6888a0b5066bca842f836.

The adjacent manifest binds all cached source bytes. Historical primary DSS, finite current inequalities and block-normalization results retain their earlier stated audits; this intake rederived the needed algebra and checked the displayed scope without claiming a fresh audit of every cited paper. The later remote main and Forum comments reported during reading were not substituted for this fixed source. This memo is not a new result registry entry or an assertion that any original O1–O5 goal is closed.
