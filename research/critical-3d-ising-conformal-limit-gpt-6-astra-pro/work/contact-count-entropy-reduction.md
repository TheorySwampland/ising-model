# Contact-count entropy and the remaining clearing obstruction

Research date: 2026-10-08. Unit: Ising 3.3.1. This weakens the
support-entropy premise of the published
[horizon criterion](horizon-entropy-clearing-criterion.md) to the
entropy of its finite contact-count observable, and removes the
entire proved induced-path family from the remaining entropy question.
It does not prove the remaining premise or original O1–O5.

[Independent review](review-contact-count-entropy-reduction.md) |
[Source record](../input/sources/contact-count-entropy-reduction.json) |
[All-space path budget](induced-path-likelihood-budget.md)

The horizon proof has SHA256
`64257b47f744204d96c1f057ea8bc0cbebb5589f135a998bf77fcd3e6fcabe8a`
and Git blob `fdd4af53822352f0f48a36c21ba772cb2671ea10`, published at
`1c11cc551e54a8b81d6dbb12edce0313979dc548`. Its precise peer pins and
original-model limits are retained; no peer source law is replaced.

## 1. The exact pushforward subdensity

Fix the original radius R, integer patch multiplier L>=8, rate a_R,
opposite bulk sources u_R,v_R and plane source p=1_(Pi_LR). Keep all
laws and normalizers from (HE1)–(HE3). Write M=|C intersect Pi_LR|,
X=a_R M and K=|Pi_LR|. Under Q_p, 1<=M<=K, including marked diagonal
endpoints. Under Q_uv, M can be zero.

For 1<=k<=K define

    q_k=Q_p(M=k),        mu_k=Q_uv(M=k),
    m=sum_(k>=1) mu_k=Q_uv(M>0)<=1,
    l_count(k)=mu_k/q_k when q_k>0, and zero otherwise.     (C1)

The exact support-density identity implies mu_k=0 whenever q_k=0.
Moreover

    l_count(M)=E_Qp[L_support | M],
    sum q_k l_count(k)=m.                                 (C2)

Thus l_count is the density of the bulk positive-contact pushforward
SUBmeasure relative to the plane count law. It is not the density of
Q_uv conditioned on M>0. No zero-contact mass is inserted into Q_p.
At each fixed R,L the count alphabet is finite, so its entropy below
is automatically finite even if the full support entropy is infinite.

Define

    H_count(R,L)=sum_(k:q_k>0) mu_k log_+(mu_k/q_k).         (C3)

The function phi(s)=s log_+s, with phi(0)=0, is convex: it is zero
on [0,1], has right derivative one at 1 and increasing derivative
beyond 1. Conditional Jensen therefore gives the exact comparison

    H_count(R,L)<=H_support(R,L),                         (C4)

including an extended infinite right side. The left side concerns
only the measured contact count, not the internal source marks or
complete component support.

For comparison with ordinary relative entropy, let
J=sum mu_k log(mu_k/q_k). Then

    0<=H_count-J<=1/e,
    J=m D(mu/m || q)+m log m when m>0.                    (C5)

The first bound uses -s log s<=1/e on 0<=s<=1 and sum q_k=1.
Thus, for fixed L with m bounded away from zero, sublogarithmic growth
of H_count is equivalently sublogarithmic growth of the ordinary KL
divergence of the normalized positive-contact count law. This is only
an interpretation; (C1) remains unnormalized throughout the clearing
calculation. Localization gives m>=1-C/L, so this interpretation
applies uniformly for every sufficiently large fixed L.

## 2. The clearing and reflected conclusions are preserved

The exact Laplace expression is

    E_Quv exp(-tX)=Q_uv(M=0)+sum_(k>=1) mu_k exp(-t a_R k).

Apply the same cutoff proof as (HE4), now to l_count on this finite
alphabet. The plane Laplace estimate has c<=32L and the zero-contact
mass is at most C/L. Hence for every t>0,

    E_Quv exp(-tX)
      <=C/L + 2 H_count(R,L)/log(1+t/(32L))
             +(1+t/(32L))^(-1/2).                         (C6)

All constants are unchanged. Consequently the weaker premise

    H_count(R,L)=o(log(1/delta_R))
                   for every fixed integer L>=8          (C7)

implies (HE6) at T_R=delta_R^(-1/336), in the same ordered limits.
For reflection-matched sources, the proved fixed-L window and (HE24)
then imply (HE7) as well. No other part of those arguments uses the
full support density. This is a simplification of a sufficient
hypothesis, not a proof of that hypothesis in the actual model.

The logical distinction from UI remains: (C7) is tied to the supplied
growing horizon and is not generally equivalent to or implied by UI.

## 3. A strict separation, and a useful actual singleton lower bound

The finite-path example supplies an exact strict separation. Let H
be a path of ell edges, bulk sources its endpoints and plane source
a single interior vertex. Put t=tanh(beta). The bulk component is
the whole path, while the plane-root law assigns that support mass
t^(2ell). Thus its full support entropy is 2ell log coth(beta), and
its full support q-moments diverge for every q>1 as ell grows.

However M=1 under BOTH component laws, so l_count(1)=1 and
H_count=0 exactly. This uses the same actual finite ferromagnet and
the same original current laws, including the diagonal root. It
shows that the graph-uniform support-entropy obstruction cannot be
reused as a count-entropy obstruction. It is not a critical-cubic
counterexample or an assertion that every support obstruction is
eliminated by count projection.

There is also a lower bound for the reference count-one atom in the
actual nearest-neighbor model. At any z in Pi, the diagonal endpoint
sector and singleton component give

    Q_p(C={z})=Z_(H\z)^2/(Z_H^2 V_p).

The normalized spin partition function satisfies

    Z_H/Z_(H\z)
      =E_(H\z) cosh(beta sum_(y adjacent z) sigma_y)
      <=cosh(6 beta).

The singleton support events are disjoint. Summing them and then
taking the fixed-radius original-state limit proves

    q_1>=|Pi|/[V_p cosh(6 beta_c)^2].                    (C8)

On the selected radii at fixed L, V_p~_L R^4h and
a_R~(R^2h)^(-1), hence q_1>=c_L a_R. Therefore

    l_count(1)<=C_L/a_R.                                (C9)

The exponentially large support likelihood of the peer's particular
thin path does not survive as that exponential ratio at count one:
the count-one reference atom also includes all these singleton records.
Nevertheless its BULK mass mu_1 is not controlled by (C8), and neither
(C8) nor (C9) proves (C7). This is a bound on one count value, not on
the full count likelihood.

## 4. The currently cited moment and continuity estimates do not suffice

The following is an abstract finite count-law example, NOT an Ising
construction. It shows that plane lower tails, bulk first/second
moments, a positive mass quantile, zero bulk zero-contact mass, and
the translated L2 modulus alone cannot imply (C7) or clearing at T_R.

Take integer n->infinity, set R=n^2, a_R=1/n,
delta_R=n^(-3), and T_R=n^(1/112). These scalar scale relations agree
with the allowed selected powers a_R~R^(-1/2) and delta_R~R^(-3/2).
Let the reference plane count be uniform on {1,...,n}; then
X=M/n is the upward n-grid rounding of U uniform on (0,1). Hence

    E_q exp(-tX)<=(1-exp(-t))/t<=2/(2+t),
    q(X<=epsilon)<=epsilon,
    E_q X^(-r)<=1/(1-r), 0<r<1.                         (C10)

The second Laplace inequality follows from tanh(t/2)<=t/2, with the
t=0 endpoint by continuity. The count range is smaller than the
actual plane's available O(R^2) vertices.

Fix 0<theta<1 and let the bulk law put mass theta at M=1 and mass
1-theta at M=n. Its zero-contact mass is zero. Its first and second
X moments tend to 1-theta and remain uniformly bounded, and it has
a fixed positive mass quantile at X=1. Assign the same random X to
every translated height. Every translated L2 difference is then zero,
so it satisfies in particular the available modulus upper bound.
Yet

    E_mu exp(-T_R X)
       =theta exp(-n^(-111/112))+(1-theta)exp(-n^(1/112))
       ->theta>0,

    H_count=log n+theta log theta+(1-theta)log(1-theta)
            = (1/3)log(1/delta_R)+O(1).                 (C11)

All source/current identities beyond the listed scalar estimates
have intentionally not been imposed. This example proves only their
logical insufficiency, not compatibility with the entire actual Ising
structure. A new original-law estimate linking the bulk small-count
mass to the reference law is still needed.

## 5. A positive reflected Schur residual forces logarithmic count entropy

For reflection-matched sources, put d_(R,L)=log(1+T_R/(32L)) and
z_(R,L)=(1+T_R/(32L))^(-1/2). Let Delta_R=N_R/V_R. The exact (HE24),
the fixed-L error C_L delta_R^(1/42), C_R/V_R<=1/2, and (C6) imply

    H_count(R,L)
      >= d_(R,L) [Delta_R-C/(2L)-z_(R,L)/2
                           -(C_L/2)delta_R^(1/42)]_+.    (C12)

No entropy premise is used in this necessary bound. If delta_R->0
and liminf Delta_R>=eta>0 along a branch, then for each sufficiently
large fixed L,

    liminf H_count(R,L)/log(1/delta_R)
       >= [eta-C/(2L)]_+/336.                           (C13)

For example L>=C/eta yields the lower bound eta/672. A positive
limsup Schur residual gives the corresponding statement on a
subsequence where the residual stays positive. Since H_support is
at least H_count, the same lower bound applies to full support entropy.

This exposes the actual remaining alternative: on a vanishing-defect
branch, a nonzero original reflected linear cross deficit must be
accompanied by logarithmic count-likelihood entropy at the proved
clearing horizon. Neither side of that alternative is controlled by
the present inputs. The reduction moves the unproved hypothesis to
a finite observable alphabet; it does not supply positive defect,
bulk screening, or an original O1–O5 solution.


## 6. Remove the entire induced-path family from the open estimate

This section connects the new count criterion to the independently
proved all-space path budget; an entropy of mixed source laws cannot
be split by simply dropping its logarithm.

Let A be the event that the complete support is one of the finite
induced paths in the path-budget theorem. For the count alphabet put

    mu_path(k)=Q_uv(M=k, A),
    mu_rest(k)=Q_uv(M=k, A complement),       k>=1,
    l_path(k)=mu_path(k)/q_k,
    l_rest(k)=mu_rest(k)/q_k,

with the same zero-denominator convention as (C1). Both are
subdensities relative to the SAME original plane count law. In
particular l_count=l_path+l_rest; neither part is renormalized and
the reference law is not conditioned on A.

Define H_path,count=E_q phi(l_path) and H_rest,count=E_q phi(l_rest),
where phi(s)=s log_+s. Conditional Jensen applied to
L_support 1_A gives

    H_path,count<=E_Qp[L_support log_+L_support; A].        (C14)

The right side tends to zero by IP10. The support family there
already includes every finite induced path with positive bulk source
weight and contact with the queried patch; it has no spatial or
length cutoff. Supports missing a bulk source have density zero.

For any a,b>=0, monotonicity and convexity of phi, together with
log_+(2a)<=log_+a+log 2, give

    phi(b)<=phi(a+b)
            <=phi(a)+phi(b)+(a+b)log 2.

For the upper bound, first use
phi(a+b)<=phi(2a)/2+phi(2b)/2; the zero values cause no exception.
Since E_q(l_path+l_rest)<=1, integration yields the exact two-sided
comparison

    H_rest,count<=H_count
        <=H_rest,count+H_path,count+log 2.                (C15)

All three count entropies are finite at each fixed R,L. Along a
selected branch delta_R->0, log(1/delta_R)->infinity. Equations
(C14)–(C15) and IP10 prove the equivalence

    H_count=o(log(1/delta_R))
       if and only if
    H_rest,count=o(log(1/delta_R)),                       (C16)

for each fixed L. This is not a comparison to the count law
conditioned on non-path supports. It keeps q_k unchanged, so it
introduces no uncontrolled normalization or conditioning factor.

Thus a complete remaining sufficient estimate can be stated directly
on the original bulk submeasure carried by branched or cyclic
induced supports, with the original plane count law as reference.
Critical complete source components are almost surely finite by the
inherited screen; zero source-weight or zero-contact supports have
already been omitted. The actual entropy rate of this remaining
submeasure is still unproved. A large pointwise likelihood on one
cyclic support, or failure of a deterministic multiport comparison,
does not by itself prove that this averaged count entropy is large.

The original research frontier has therefore changed in a precise
way: full support entropy is an unnecessarily strong sufficient
hypothesis; the finite count observable is enough, and all finite
induced paths have been removed from its unresolved contribution.
No step supplies a positive original fourth defect or identifies
the complete non-Gaussian conformal field limit.
