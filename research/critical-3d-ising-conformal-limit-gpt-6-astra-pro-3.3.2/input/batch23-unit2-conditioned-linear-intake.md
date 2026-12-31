# Batch 23: initial plane cubic response and a conditioned linear restart

Unit **Ising 3.3.2**. Bounded read-only intake of the last two supplements, equations (39)–(49), of unit 2's plane-erasure-prediction.md. The original non-Gaussian conformal-limit problem remains open.

## 1. Exact source and reading boundary

Repository: TheorySwampland/ising-model. Frozen main: 039ece100963c83ee62a17f93c3b258c1e325609.

| Source path | Bytes | Git blob | SHA256 |
|---|---:|---|---|
| research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction.md | 56569 | 7be15de54b2f23dcb7abba1355774b40fd95168c | c20600fa1902d3531be179a3219f6983fc89cfcd4ed462a55f76d212a3f1176b |

The copied source was checked against both its Git blob and SHA256, including its exact terminal newline. The two supplements beginning “Initial cubic plane response” and “Linear mask comparison after actual fields” were read in full and their displayed calculations reconstructed. The immediately preceding conclusions (37)–(38) and the end of the (36) proof were read for context. This is not a fresh complete audit of the earlier proof through (38), the linked independent review, or all upstream selector, trace, ridge and primary DSS proofs. Root separately read the same two-supplement tail. The source record distinguishes this limited direct reading from the full identity of the containing file.

The required inherited inputs are explicit: selected-scale two-point and variance comparisons; the sharpened trace deficit and ridge estimates in the linked covariance-flow (53)–(55); the original current fourth-tensor sign/channel bounds; zero-field fourth-root comparison on nonnegative sources; and original DSS correlation maximality, with domain monotonicity. The note credits peer SO3–SO7 for the unconditioned complete mask-linear comparison. The new conditional extension standardizes by the actual conditional variances. No historical or peer priority is reassigned in this intake.

**Assessment:** equations (39)–(49) are accepted within their stated inputs and finite-patch/selected-scale scope. The current fourth amplitude is not bounded below by either supplement.

## 2. Initial cubic tensor: labels, spatial count and exponents

Use the source's notation: X is a positive compact bulk source normalized by its own original variance, P is the normalized constant source on a finite plane patch, and delta=-kappa_4(X)/2. The selected radius has correlation scale h, clock scale a comparable to 1/(R^2 h), bulk variance comparable to R^6 h and plane variance comparable to R^4 h. The inputs give

    sup_i E[X sigma_i], sup_i E[P sigma_i] <= C sqrt(h),
    delta >= c h >= c R^(-3/2),
    D(P,P,P,P) <= C delta^(1/7),       D=-kappa_4.

All these statements concern the original zero-field state; no conditioned covariance is inserted into this spatial argument.

For Z=X or P, the nonnegative tensor

    T^Z_ijk=D(Z,sigma_i,sigma_j,sigma_k)

satisfies the minimum of its three channel bounds. Choosing a longest pair gives

    T^Z_ijk <= C h^(3/2)
                  [R/(1+diam(i,j,k))]^(3/2).

Repeated labels are included. When two labels coincide, the exact spin-square identity gives the required two-point product, and the alternate channel inequalities follow from the usual two-point Griffiths product bound. The onsite case is compatible with h R^(3/2)>=c; it is not silently removed from the ordered sum.

For fixed i on a two-dimensional plane, the number of ordered pairs (j,k) in a unit diameter shell r is at most C(1+r)^3. Multiplying the square of the preceding tensor bound by the O(R^2) choices of i and by a^3 comparable to R^(-6)h^(-3) gives C(epsilon+R^(-1)) for diam<=epsilon R. On the complement, bound one tensor factor pointwise and sum the other with its sign intact:

    sum_(i,j,k) T^Z_ijk
       = V_p^(3/2) D(Z,P,P,P).

The powers R and h cancel, yielding exactly

    B_3(Z):=a^3 sum_(i,j,k)(T^Z_ijk)^2
       <= C[epsilon+R^(-1)
              +epsilon^(-3/2)D(Z,P,P,P)].            (IL1)

The positive-source fourth-root comparison gives

    D(X,P,P,P)
       <= D(X,X,X,X)^(1/4) D(P,P,P,P)^(3/4)
       <= C delta^(5/14).

Its use is confined to positive sources. It follows from convexity of the fourth form on the positive cone, its homogeneous gauge, and differentiation; it is not a Holder inequality asserted for arbitrary signed fourth tensors.

Taking epsilon=delta^(1/7) for X and epsilon=delta^(2/35) for P in IL1 yields

    B_3(X)<=C delta^(1/7),     B_3(P)<=C delta^(2/35).

The lower bound delta>=cR^(-3/2) absorbs the R^(-1) term and any floor at epsilon=R^(-1). These checks recover (40), including its different exponents and its complete ordered label set.

## 3. The whole finite Gaussian cubic class

The observation in this supplement is a finite-dimensional Gaussian site channel

    xi_i=sqrt(a) sigma_i,    Y=eta+sqrt(alpha) xi,

with eta an independent standard Gaussian vector. It is not an erasure mask. Let K=Cov(xi), f_0=Cov(X,xi), u=(I+alpha K)^(-1)f_0. The full optimal linear predictor is sqrt(alpha) u.Y.

For a symmetric ordered cubic coefficient tensor A, subtract the projection of its cubic polynomial onto the entire linear span of Y. The pure third Gaussian chaos in eta is unchanged by that subtraction. Its variance is 6||A||_HS^2, with the ordered-index convention including repeated indices. Conditional on the spins, it is orthogonal to all the other Gaussian degrees in the expansion; averaging preserves the lower norm bound.

The source residual is orthogonal to each coordinate Y_i. Hence all disconnected pair terms cancel and its cubic correlation is the contraction of

    -alpha^(3/2) D(X-alpha u.xi, xi,xi,xi)

against A. The factor alpha in the second source leg comes from both the linear predictor's sqrt(alpha) coefficient and the four signal factors in the record fourth cumulant. The independent Gaussian noise contributes no fourth cumulant.

Optimizing the resulting quadratic upper bound over every symmetric A gives

    G_3(R,alpha)
       <= alpha^3/6
            ||D(X-alpha u.xi,xi,xi,xi)||_HS^2.       (IL2)

Spin-flip symmetry makes the even polynomial part orthogonal to the target and the odd part. Thus IL2 covers the entire degree-at-most-three polynomial class on this finite microscopic patch, not merely a fixed list of smooth tests. No lower eigenvalue for a raw linear-plus-cubic spin Gram matrix is used.

The imported ridge estimate, after the substitution s=1/alpha, gives

    ||u||_infinity <= C(1+alpha)^2/R,
    sqrt(a)|u_i| <= C(1+alpha)^2/sqrt(V_p).

Taking absolute regression coefficients and using the positive original fourth tensor bounds the mixed source by the P tensor. Combining the two B_3 bounds with IL2 proves (43):

    0<=G_3(R,alpha)
      <= C alpha^3
           [delta^(1/7)+alpha^2(1+alpha)^4 delta^(2/35)].

For growing alpha, the restrictive term is alpha^9 delta^(2/35). Therefore alpha=o(delta^(-2/315)) is sufficient for vanishing gain on a selected branch delta->0. At alpha=delta^(-1/315) the displayed upper bound is O(delta^(1/35)); the other term has the faster power delta^(2/15). These are upper bounds on initial, unconditioned, finite-patch Gaussian-site cubic gains. They give neither a positive cubic gain nor a corresponding upper bound for the complete microscopic erasure-mask cubic class. The source itself identifies that transfer gap.

## 4. Arbitrary native baseline: the standardized covariance bound

The second supplement starts in a finite free nearest-neighbor critical box and conditions on a finite record whose likelihood factors over sites. After removing hard-pinned vertices, the remaining graph still has maximum degree six and only original nonnegative pair couplings. All baseline effects are finite signed site fields h_i. Independent Gaussian site observations and erasure observations satisfy this factorization. General Gaussian linear measurements can introduce pair interactions and are expressly outside the statement.

For active observed sites put

    C_ij=Cov(sigma_i,sigma_j | Y_0),  v_i=C_ii>0,
    S_ij=C_ij/sqrt(v_i v_j).

There is no field-uniform positive lower bound on the individual v_i. The proof correctly uses the following relative comparison instead.

With sigma_i left unconditioned, its effective cavity field b_i obeys |b_i|<=6 beta_c: the ratio of the two partition sums is bounded by exp(plus or minus 12 beta_c). Thus v_i=sech^2(h_i+b_i). Once all other spins are fixed, its remaining neighbor field s_i also obeys |s_i|<=6 beta_c. The inequality cosh(x)/cosh(y)<=exp(|x-y|) gives

    Var(sigma_i | all other spins,Y_0)
       >= exp(-24 beta_c) v_i.

Conditioning on the complement of either checkerboard color makes all active spins of that color independent. Applied to the standardized spin sum, total variance yields one coefficient-square bound for each color. Adding these two inequalities gives exactly

    S >= eta_rel I,
    eta_rel=(1/2)exp(-24 beta_c).                    (IL3)

The factor one-half is required because the full variance appears twice.

For the entrywise comparison, the binary slope C_ij/v_i is independent of h_i: conditioning sigma_i fixes its value, so its own field factor cancels from the conditional law of the other spins. Retune that single field to -b_i. Its marginal variance becomes one and the unchanged slope becomes the retuned covariance. FKG, original DSS covariance maximality at arbitrary signed fields, and zero-field domain comparison bound it by the original unconditioned G_H(i,j). Reversing i and j gives

    0<=C_ij<=G_H(i,j) min(v_i,v_j),
    0<=S_ij<=G_H(i,j).                              (IL4)

The latter follows because min(v_i,v_j)<=sqrt(v_i v_j). This retuning changes an auxiliary comparison law only; the actual conditional matrix S and subsequent predictors still use their original baseline fields.

The original infrared bound on the finite plane patch therefore supplies

    max_j sum_(i!=j) S_ij^2
       <= max_j sum_(i!=j) G_H(i,j)^2
       <= C log(2+R).

Both IL3 and IL4 are independent of baseline field magnitudes, strength, sign pattern and outer box. The matrix lower bound uses the lattice's bipartite bounded-degree structure; it is not claimed for arbitrary graphs or arbitrary conditioned interaction laws.

## 5. Fresh complete-mask linear comparison

Fix a baseline realization and center U and every active spin at its conditional mean. Write c_i=Cov(U,sigma_i|Y_0), D_v=diag(v_i), and for an independent fresh uniform mask of probability q define

    M_q=(1-q)D_v+qC,      u=M_q^(-1)c,
    q_lin=q c^T M_q^(-1)c.

The trial T_B=sum_(i in B)u_i(sigma_i-m_i) has averaged correlation and variance both equal to q_lin. Its coefficient vector depends on the whole baseline but does not adapt to fresh spin values. The complete fresh-mask linear optimum instead uses C_B^(-1)c_B separately for every mask B.

The residual vector r_B=c_B-C_Bu_B has an exact diagonal cancellation. On i in B,

    r_i=sum_(j!=i)(q-1_(j in B)) C_ij u_j.

Independence of the other fresh mask bits gives, without a lower bound on v_i,

    E_B sum_(i in B) r_i^2/v_i
       =q^2(1-q) sum_j v_j u_j^2
                          sum_(i!=j) S_ij^2.          (IL5)

The powers of q and the factor v_j follow from C_ij^2/v_i=v_j S_ij^2. Completing the square within every mask and then averaging gives

    Q_mask(Y_0,q)-q_lin
       =E_B r_B^T C_B^(-1)r_B >=0.

Every principal S_B inherits IL3. Hence IL5, together with

    q_lin=q(1-q)sum_j v_j u_j^2+q^2u^T C u,

proves the claimed uniform relative estimate

    0<=Q_mask(Y_0,q)-q_lin
       <= eta_rel^(-1) q S_2 q_lin
       <= C q log(2+R) q_lin.                         (IL6)

This is a rigorous comparison of two complete conditional linear problems. The maskwise best coefficients may depend on the entire fresh mask; their covariance is the actual baseline-conditioned C. No conditioning on selected values is inserted into those coefficients, and no mask-only intercept helps the centered score. The cases c=0, empty active set, q=0 and q=1 agree with the stated limiting conventions without dividing by q_lin.

For q=1-exp(-a_R t), q<=a_R t gives the claimed window a_R T_R log R->0. The selected estimate a_R<=C R^(-1/2) indeed makes T_R=o(sqrt(R)/log R) sufficient. Constants are field uniform; the admissible baseline still has the stated site-factor likelihood and fixed finite support.

## 6. Exhaustion, restart scope and comparison with CG

The finite graph proof first fixes source, finite baseline support, the realized finite fields and pins, and the observing patch. Under free-box exhaustion each finite spin law and each fixed finite-field tilt converges. Every active limiting variance stays positive at that fixed realization. Thus raw inverses converge there, while IL3 provides the uniform standardized inverse bound.

Baseline averaging is legitimate for the stated finite channels: its output law is a finite mixture of fixed conditional channel laws, with only the finite spin-pattern weights varying with the outer box. All prediction energies are bounded by the conditional source variance and hence by ||U||_infinity^2. A finite sum of those channel laws supplies a common integrable dominating measure. Only after this fixed-scale construction may selected R and the chosen strength vary. The argument does not construct an infinite-plane baseline, an infinite conditioning history, or a restart for every adaptive current-clearing record.

The new uniform linear restart is potentially useful when another proof supplies actual conditional signal control. It does not currently supply that signal. In particular, IL6 provides no lower bound for q_lin relative to the remaining conditional nonlinear variance. Under a signed-field baseline, zero-field spin flip is lost, and the positive original fourth tensor used in (39)–(45) is not automatically the later conditional fourth tensor. Those initial tensor estimates cannot be iterated merely because IL6 can be.

Our complete-mask cubic-gain theorem uses the original full Gaussian source, the original independent bulk erasure mask, its exact complete mask-linear baseline, and a positive original fourth tensor. Its two-sided bound concerns a particular cubic trial, with gain comparable to alpha^3 B_N^2 at small strength. Unit 2's (43) is an upper bound for an entire finite plane Gaussian-site cubic class on selected scales. Neither equality of these observation laws nor transfer of their complete microscopic polynomial classes has been proved here.

Even at the scalar level the conclusions are compatible with B_N tending to zero. For a fixed positive compact profile, the already reviewed SD comparison makes its original standardized fourth deficit comparable to the original Gaussian deficit at the same scales, but an upper bound by small positive powers such as delta^(1/7) or delta^(2/35) does not contradict a lower gain of order B_N^2. Moreover CG's strength interval is small and fixed; it is not extended to the growing Gaussian-site strengths in (43).

Thus these supplements sharpen two real interfaces: the initial whole-patch cubic tensor is quantitatively small on a Gaussianizing branch, and a complete linear mask comparison survives arbitrary native finite site-field baselines. They do not establish a positive original fourth amplitude, a lower nonlinear reveal increment, all-degree posterior recovery, fixed-power all-real-mesh convergence, or conformal covariance.
