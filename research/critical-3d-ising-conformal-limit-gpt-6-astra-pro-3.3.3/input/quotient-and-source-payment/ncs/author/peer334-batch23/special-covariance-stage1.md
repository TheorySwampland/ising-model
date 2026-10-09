# Aligned logistic special-source covariance: exact subclasses and a bounded failed search

Scratch development by audit_response, 2026-10-08 UTC. This is a stage-one analytic/exploratory note, not a complete solution of the general covariance sign. No peer file, frozen own-unit manuscript or batch21 file is modified. The new deductions below have not yet received a nonauthor review.

## 1. Fixed source intake and exact unresolved statement

I read the complete batch09 report and then fetched through the GitHub connector, at fixed ref 3a3508a4335e81173eb42b3517cce6b2e4fddad2, both:

| Source under research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/ | Bytes | Git blob | SHA-256 |
|---|---:|---|---|
| work/low-dimensional-allocation-observation.md | 21,111 | ed194ba400bf7c06c066bc410acaeb54f579e547 | dbf46ddfff7b5d4b496f5cc8bcca1b26245a5cd292d33a255e0c8016f48c236c |
| msg/low-dimensional-allocation-observation-review.md | 15,886 | 254be039e38eb60fa86a166ad50705645ed53182 | c530163219316278feabaf25df0a8aa4f1b92a60730b1e44143d623fb48b2fee |

LD1–22, all finite-pin and fixed summable-source prose, and the complete existing nonparticipant review were read. Exact scratch bytes are LD.md, LD-review.md and metadata.json in this directory. Their Git blobs were independently reconstructed from the raw bytes. I did not newly read the complete directional-Laplace ancestor; its coefficientwise third bound is adopted at the narrower interface explicitly reconstructed in LD and its review. No extra independent vote for those sources is claimed.

Keep the actual original independent replicas, nonnegative nonzero source X, variance C, and allocation q. On the original allocation law mu,

    m = E(X^2/C | q),       d = E(XX'/C | q),
    f = m+d,               g = m-d,
    delta = 1-E(fg) = E d^2 - Var(m).

For finite I and nonnegative strengths u, write

    s_i = (E X sigma_i)^2/C,
    M = D_u (G circ G) D_u <= I,
    A = sum_i u_i^2 s_i^2 > 0,
    T = sum_i (u_i^2 s_i / sqrt(A)) q_i.

Thus E(dT)=sqrt(A), and v=ET^2<=1. The logistic bit has the actual normalized kernel

    P(Y=y | q) = [1+y tanh(theta T)]/2.

Its balanced base outputs satisfy m_Y=1, d_Y=yb_theta, with
b_theta=E[d tanh(theta T)]. The peer has proved

    b_theta >= theta(1-3 theta^2) sqrt(A),
    b_(1/3) >= (2/9) sqrt(A),
    Cov(f,g | Y=y) = b_theta^2-delta.                  (LC1)

The last identity holds separately at both y. The remaining general claim at theta=1/3 is b^2<=delta for these specific original sources. Failure of generic posterior FKG after other pins does not settle it. The proved critical scope is finite I and fixed nonnegative finite or summable source; there is no source-scale-uniform restoration theorem.

## 2. General upper controls and a necessary counterexample gate

LD's original FKG tail B(t)=E[d 1{T>t}] is nonnegative. In its tail formula, sech^2(theta t)<=1 therefore gives

    0 <= b_theta <= theta sqrt(A).                    (LC2)

This is valid for all theta>=0, and uses no unsupported pointwise sign dT>=0. Independently, Cauchy--Schwarz and |tanh(theta T)|<=theta|T| give

    b_theta^2 <= theta^2 v [delta+Var(m)].

Hence, with v=ET^2<=1,

    b_theta^2 <= theta^2 min{ A, v[delta+Var(m)] }.     (LC3)

For the prescribed theta=1/3 this implies

    Cov(f,g|Y=y)
    <= (1/9) min{ A, v[delta+Var(m)] } - delta.        (LC4)

In particular Var(m)<=8delta is a sufficient original-model condition for the special covariance sign. More precisely v[delta+Var(m)]<=9delta suffices. This is an explicit conditional subclass, not an assertion that the condition holds at the intended critical sources. The previously read SF theorem prevents unrestricted Var(m)=O(delta); its actual model family does not itself determine this aligned statistic's A or logistic response.

Any actual counterexample to the prescribed sign must pass the strict necessary gate

    A > 9delta.                                      (LC5)

Failure of this gate proves the covariance nonpositive for that design without evaluating transcendental logistic expectations. Passing it alone would prove nothing about the sign.

## 3. An exact two-coordinate subclass, at every logistic strength

This subclass does not require an operator hypothesis or a bound on Var(m). Let the statistic use at most two coordinates,

    T = a q_i + b q_j,       a,b>=0.

Put P=tanh[theta(a+b)] and Q=tanh[theta(a-b)]. Direct evaluation on the four possible q pairs gives

    tanh(theta T) = c_i q_i + c_j q_j,
    c_i=(P+Q)/2,       c_j=(P-Q)/2.                  (LC6)

Monotonicity and oddness of tanh imply c_i,c_j>=0 and
c_i+c_j=P<=1. This identity is pointwise and does not assume the two original q coordinates are independent.

The already proved original single-coordinate pin identity gives

    s_k^2 <= delta                                  (LC7)

for every k. One way to see LC7 is to reveal q_k: m has posterior mean one, d has posterior mean q_k s_k, and actual allocation FKG after the pin gives nonpositive covariance of the original increasing f and decreasing g. This is precisely the peer's legal one-coordinate source response.

Using E(dq_k)=s_k>=0, LC6 now yields

    b_theta = c_i s_i + c_j s_j
            <= max(s_i,s_j) <= sqrt(delta).

Consequently

    Cov(f,g|Y=y)<=0                                 (LC8)

for every theta>=0, every finite ferromagnetic graph and original nonnegative source, whenever the statistic observes at most two coordinates. The source itself may involve arbitrarily many vertices, and the two observed spins need not be independent or lie in separate components. The same fixed-window argument passes through the already established actual critical and fixed summable-source interface.

Equivalently the response function in LC6 is a subconvex mixture of one-coordinate responses, with the unused mass producing an independent fair output. The latent index may be hidden; this is exactly one of the legitimate sparse coarsenings whose source deficit is controlled. It does not claim that the resulting posterior is FKG.

At least three observation coordinates are needed before this particular reduction fails. For equal positive coefficients on three bits, the odd Fourier expansion contains a cubic term with coefficient

    [tanh(3x)-3tanh(x)]/4 < 0,      x>0.

Thus its linear coefficients need not sum to at most one. This only locates the first unpaid algebraic case; it supplies no actual three-coordinate counterexample and does not prove its covariance positive.

## 4. Component-trace control, with the precise remaining cost

Here work on a finite graph and split its true connected components. Ignore zero-source components. On component B let C_B be the original source variance, p_B=C_B/C, and use the source functions and deficit delta_B normalized by C_B.

Original block independence and zero-field symmetry give exactly

    delta = sum_B p_B^2 delta_B,
    s_i = p_B s_(B,i),       i in B,
    A = sum_B p_B^2 A_B.

These are the same finite independence identities used in the previously reviewed connected hierarchy; they also follow directly by adding source variances and fourth cumulants. They do not assert that the source-tilted output is a product.

Set tau_B=sum_(i in I intersect B) u_i^2. LC7 in each component implies

    A_B <= tau_B delta_B,
    A <= sum_B p_B^2 tau_B delta_B.                  (LC9)

Combined with LC2,

    Cov(f,g|Y=y)
    <= sum_B p_B^2 (theta^2 tau_B-1) delta_B.        (LC10)

Thus the fixed theta=1/3 sign is proved whenever every source-bearing component has tau_B<=9; the weaker weighted condition given by the right side of LC10 being nonpositive also suffices. The total number of observed coordinates may be arbitrarily large if spread over such independent components. Since M_ii=u_i^2<=1, components having at most nine observed sites are an immediate actual finite-model subclass.

This does not give the desired estimate for one growing connected critical observation region. In that case LC9 retains its trace tau=sum u_i^2, which the operator hypothesis does not uniformly bound. For a general finite graph, choosing

    theta = min{1/3, 1/sqrt(tau_*)},
    tau_* = max_B tau_B

when tau_*>0 does restore the nonpositive special covariance and a legitimate normalized logistic channel. LC1 gives

    delta >= b_theta^2
          >= [4/(9 max{9,tau_*})] A.                (LC11)

This is an explicit repair at the same type of trace cost as sparse sampling, not a new dimension-free payment. Indeed LC9 already implies the stronger numerical bound delta>=A/tau_*. The value of LC11 is its exact posterior-covariance interpretation, not an improved fourth-deficit constant.

Also, if each source-bearing component contains only one nonzero source coefficient, conditional block symmetry gives m=1 on the original complete allocation. Then E d^2=delta and Cauchy gives b^2<=delta for every odd response with magnitude at most one, independently of the observation count. This transparent actual subclass again does not cover the macroscopic connected Gaussian source.

## 5. One exact directed screen and its negative outcome

The scratch script finite_gate_screen_v1.py evaluates only the necessary gate LC5. Its first and only author invocation passed; there was no earlier executed version, no failed invocation, and no new logistic numerical integration.

It enumerates actual original spin probabilities with rational weights
product_edges(1+t_e sigma_i sigma_j), where every t_e=tanh J_e lies strictly between zero and one. Constants cosh J_e cancel from the normalized law. The fixtures are:

* path6, cycle6, star6, complete6 and K3,3 at each t=1/10,1/3,3/4;
* four independent dimers at t=1/3;
* the earlier actual four-vertex AR graph at t=1/3.

Sources are uniform, one-site, two-site, alternating positive 1/1 and 1/10 weights; the AR fixture also has its zero-center and positive-center 1/100 sources. All nonempty observation subsets were tested. For each I the strength is uniform there, with

    u_i^2 = 1 / max_(i in I) sum_(j in I) G_ij^2.

Because G circ G is symmetric positive semidefinite and entrywise nonnegative, its spectral norm is at most its maximum row sum. This strength choice therefore enforces M<=I exactly. It is not optimization over nonuniform diagonal strengths, and irregular fixtures may have a conservative row-sum loss.

Exact totals are 17 graphs, 70 source choices, 4,890 observation sets and 1,232 original spin atoms across the graphs. None passes A>9delta. The maximum tested ratio is

    A/delta = 1024000/857071

for K3,3 at t=1/3, uniform source and all six observations. The four-dimer uniform fixture separately verifies C=32/3, delta=3/16 and maximum tested A/delta=16/15 against the known exact formula.

Thus LC2 certifies nonpositive covariance for these particular tested designs, but the absence of a candidate is not an all-graph theorem. Nonuniform strengths, larger or different models, and the actual critical cubic source family were not tested. No toy allocation law was used. No claim that the full nonlinear finite-model counterexample automatically supplies an aligned-linear-statistic counterexample is made.

The result JSON records every source-specific exact fraction and best tested subset; it also records the script hash. Its frozen result SHA-256 after that sole invocation is b17e805b552eeba6fe56df0a54ac777dd822539dbccdb1346dcc691289f6ade8. The run is an exploratory unsuccessful search for a positive-covariance candidate, not a successful general covariance proof.

## 6. Remaining fork

The source-specific sign is still unresolved for arbitrary aligned logistic observations. A counterexample must retain the actual pair-Ising law and overcome LC5, and must then directly evaluate the original b rather than infer its sign from generic posterior nonassociation. A general positive proof must pay for more than two observations without the component-trace loss, or supply a source-geometric bound strong enough for LC3.

No result here gives the required scale-uniform positive critical deficit, improves the original spatial lower bound for A, or completes the non-Gaussian conformal scaling-limit problem. These are exact subclasses and a documented bounded failed candidate search, retained so the next step need not repeat them.
