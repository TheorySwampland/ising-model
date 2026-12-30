# A local response budget from nonuniform current dilution

2026-10-07 UTC. Ising 3.3.3. The complete non-author [review](review-weighted-dilution-local-budget.md) accepts WD1–WD11 and the fixed-source thermodynamic consequence. This is a finite original-graph comparison; the scale-uniform positive fourth amplitude remains open.

The direct finite source is the **defect unit's** [smooth-bulk-response.md](https://github.com/TheorySwampland/ising-model/blob/545da60a15bcc9aa5bd01447194c144b2afbd353/research/critical-3d-ising-conformal-limit-defect/work/smooth-bulk-response.md), blob `4572aada6509f7402ae488ee53060e42696040f6`, SHA-256 `da474c22abd23964c105b8b4dabc876a40de8a7b6fd15e759f5497f76a53090c`. Both author and non-author reviewer read that 311-line source completely and directly read the required pointwise Appendix B.7–B.39 of [Liu–Panis–Slade, arXiv:2405.17353v2](https://arxiv.org/html/2405.17353v2). The torus susceptibility conclusion is not transferred to the critical free state.

A concurrent-source refresh establishes that the defect unit's [CA1–CA2](https://github.com/TheorySwampland/ising-model/blob/f374f14f1588dfbe447269fb54a6a61a99896505/research/critical-3d-ising-conformal-limit-defect/msg/collective-route-audit.md), blob `0eb2e1f6bbcadf72f2684dada547b680290fa3f1`, already includes WD3 through its stronger endpoint-maximum and variable-amplitude inequality. **WD3 is reuse and reconstruction of that antecedent.** The further deductions here are the explicit symmetric-row optimization WD4–WD9 and the exact native two-current avoidance representation WD10–WD11. The [source audit](../input/local-response-source-audit.md) records the bounded comparison and actual reading scopes; no repository-wide priority claim is made.

## 1. Unchanged original finite law

Let H be a finite free ferromagnetic zero-field Ising graph with
nonnegative dimensionless couplings K_e. Work first with positive
couplings on a connected graph. Let w_1,...,w_4 be nonnegative finite
source arrays with pairwise disjoint supports, put M_i=sum_x w_i(x)sigma_x,
and set

    D=-kappa(M_1,M_2,M_3,M_4)>=0,
    F_i(x)=E[M_i sigma_x],
    R_34(e)=Cov(M_3M_4,sigma_u sigma_v), e={u,v}.

Every expectation and source normalization in this note belongs to
this same original H. Fix a finite set of edges E_0. For e={u_1,u_2},
f={v_1,v_2}, write bar1=2, bar2=1 and define

    P_12(e,f)=sum_(i,j=1)^2 G(u_i,v_j)
                       [F_1(u_i)F_2(v_j)+F_2(u_i)F_1(v_j)],
    Q_34(e,f)=sum_(i,j=1)^2 G(u_bari,v_j)
                       [F_3(u_i)F_4(v_barj)+F_4(u_i)F_3(v_barj)],
    a_e=(K_e/2)[F_1(u_1)F_2(u_1)+F_1(u_2)F_2(u_2)]R_34(e),
    b_ef=K_e K_f P_12(e,f)Q_34(e,f), e!=f;  b_ee=0.       (WD1)

All these numbers are nonnegative; a_e uses GKS for the original
energy covariance. The symmetric matrix s=(b+b^T)/2 has nonnegative
entries but is not claimed positive semidefinite. Define its row sum

    r_e=sum_f s_ef.                                       (WD2)

## 2. Independent nonuniform dilution

For every deterministic vector p=(p_e) with 0<=p_e<=1,

    D >= 2 sum_e p_e a_e - 2 sum_(e,f) p_e p_f b_ef
      = 2 a.p - 2 p^T s p.                              (WD3)

The finite proof is the peer's cluster-deletion interpolation with
independent Bernoulli edge indicators of means p_e, independent of
the currents. Its linear term averages to sum p_e a_e. The repeated-
edge second derivative is -2<E_e>Cov(M_3M_4,E_e)<=0 and is discarded.
For e!=f the indicator product has mean p_e p_f. The same original
propagator bounds therefore give exactly b_ef from (WD1). No identical-
distribution assumption is used. These statements follow directly
from the primary pointwise formulas B.19, B.34 and B.35 before spatial
summation, as contracted in the peer's (10)–(14).

The p_e may be chosen as any deterministic functions of the original
finite spin expectations. They may not be chosen from the sampled
currents or from the realized diluted graph. Zero couplings and zero
source correlations are handled by continuity of the final finite
spin-only quantities, without defining a zero-denominator current law.

## 3. Explicit local optimization with no inverse matrix assumption

For a>=0,r>=0 define

    Psi(a,r)=
       a^2/(2r),           r>0 and a<=2r;
       2a-2r,              r>0 and a>=2r;
       2a,                 r=0.                         (WD4)

The two positive-r definitions agree at a=2r. In particular Psi(0,0)=0.
This function is continuous on the closed nonnegative quadrant: near
(0,0) it lies between 0 and 2a; near (a,0) with a>0 the second branch
applies eventually. It is increasing in a and decreasing in r.

Nonnegativity and symmetry of s give the exact elementary comparison

    p^T s p <= sum_e r_e p_e^2,                         (WD5)

because 2p_e p_f<=p_e^2+p_f^2 term by term. Thus (WD3) gives a
separable lower estimate. Choose

    p_e=min{1,a_e/(2r_e)} when r_e>0,
    p_e=1 when r_e=0 and a_e>0,
    p_e=0 when r_e=a_e=0.

These are deterministic admissible probabilities. Direct maximization
of 2a p-2r p^2 on [0,1] proves the explicit certificate

    D >= sum_(e in E_0) Psi(a_e,r_e).                    (WD6)

It follows in particular that

    D >= sum_(e:r_e>0) min{a_e,a_e^2/(2r_e)}
                          +sum_(e:r_e=0)2a_e.           (WD7)

No PSD, invertibility or diagonal regularization of s was required.
The diagonal r_e matrix is a quadratic majorant on all real vectors;
the original s is only used through its nonnegative entries.

This bound dominates the complete optimized uniform-p certificate,
not merely its coarser minimum version. Indeed for every constant p,

    sum_e Psi(a_e,r_e)
       >= 2p sum_e a_e - 2p^2 sum_e r_e,
    sum_e r_e=sum_(e!=f)b_ef.                            (WD8)

Taking the maximum over p in [0,1] recovers the peer's exact uniform
optimization on the right. Equality need not hold when response-to-
row-cost ratios vary in space. This comparison proves a genuine
finite lower-bound improvement, but does not prove that it is strict
or scale-uniform in any particular critical window.

If deterministic upper bounds R_e>=r_e are available, replacing r_e
by R_e preserves (WD6). Similarly one may insert any proved lower
response coefficients 0<=A_e<=a_e. The resulting sum of Psi(A_e,R_e)
is a valid, possibly weaker, directly checkable certificate.

## 4. The original Binder ratio

Let w be a fixed nonnegative source satisfying w>=w_1+...+w_4, set
M_w=sum w_x sigma_x, V_w=E M_w^2>0 and

    delta_w=-kappa_4(M_w)/(2 V_w^2).

Ferromagnetic four-point tensor nonnegativity and multilinearity give
-kappa_4(M_w)>=24D: the four distinct source slots have 24 permutations,
and all remaining nonnegative-source terms are nonnegative. Hence

    delta_w >= (12/V_w^2) sum_(e in E_0)Psi(a_e,r_e).    (WD9)

This is an actual original-law lower bound with no Gaussian or power-
law premise. The quantities a_e,r_e are each of degree four under a
common rescaling of all four source arrays, and Psi(lambda a,lambda r)
=lambda Psi(a,r) for lambda>=0. Thus (WD9) retains the original fourth-
order normalization without a hidden extra variance factor.

For the critical free nearest-neighbor model, at each fixed lattice
mesh or bulk scale all source supports and the chosen edge window
are finite. Apply (WD6)/(WD9) in sufficiently large true free boxes.
Their finite spin moments and covariances converge. Since Psi is
continuous even at a zero row, the finite sum converges without a
singular quotient assumption. This gives the same estimate in the
prescribed original infinite state. Only then may the scale or window
vary. No derivative of an infinite susceptibility, interchange of a
growing volume, or uniform field-law convergence is used.

## 5. What the leading energy response actually measures

For clarity first take four distinct labelled vertices x,y,u,v. Write
mu^{A,B} for two independent currents with source sets A and B. Their
connection event refers to the support of their sum; no extra vacuum
current is added. Exact switching gives

    Cov(sigma_x sigma_y,sigma_u sigma_v)
       =G(x,u)G(y,v) mu^{xu,yv}(x not connected to y)
        +G(x,v)G(y,u) mu^{xv,yu}(x not connected to y).   (WD10)

Here is a finite proof that fixes the coefficient. In the (xyuv,empty)
sum, switching the pair uv converts the product Z_xy Z_uv to its
subsum on u connected to v. Subtracting leaves u not connected to v.
Every component has even total source parity, so that remaining event
is the disjoint union of the pair partitions (xu|yv) and (xv|yu).
Switching within each such pair partition gives the two normalized
source products on the right of (WD10), with coefficient one. All
external vacuum components are retained in both sides of this finite
partition sum.

The labelled identity also holds with coincidences, using the marked-
root convention. If x=y or u=v both sides vanish. If x=u, for example,
the second term's disconnection event is impossible, while the first
is the double-current one-visit complement and equals
G(y,v)-G(x,y)G(x,v). If x=u and y=v it is the double-vacuum complement
1-G(x,y)^2. Symmetry covers every remaining coincidence pattern.

For an edge e={u,v}, summing the nonnegative weights in (WD10) yields

    R_34(e)=F_3(u)F_4(v) A_34(u,v)
                         +F_3(v)F_4(u) A_34(v,u),       (WD11)

where, whenever the product normalizer is positive,

    A_34(u,v)=sum_xy [w_3(x)G(x,u)/F_3(u)]
                       [w_4(y)G(y,v)/F_4(v)]
                          mu^{xu,yv}(x not connected to y).

This is a probability between zero and one in the explicitly stated
two-source mixture. A term with zero normalizer is zero and is left
as its unnormalized sum. The profiles and coupling have not changed.
Equation (WD11) also explains the usual Lebowitz upper bound obtained
by replacing each A_34 by one.

## 6. The precise remaining amplitude condition

A positive lower limit of the right side of (WD9), for one choice of
four fixed macroscopic source pieces and deterministic finite windows,
would prove a positive original normalized fourth defect. The weighted
optimization reduces the required information to local response-to-
interaction-row budgets and can discard locations with poor ratios.
It does not supply that information.

In particular, (WD11) involves avoidance of two separately sourced
currents with nearby terminal vertices u,v and remote bulk marks.
It is not the already studied intersection probability of two
source-plus-vacuum components. Neither finite spin pin probabilities,
augmented contact lower moments, the spin-posterior CR bounds, nor
macroscopic separated-point Gaussianity alone supplies a uniform
lower bound for these fused-terminal avoidance probabilities.

No assertion that such probabilities do or do not vanish in the
actual model is needed for this distinction. Proving a useful
original-law sum of the responses remains the missing lattice input.
The common shortcut partial_beta chi>=c chi^2 is not assumed. The
present finite certificate is strictly more flexible than uniform
dilution, but it is not presented as a proof that the original
non-Gaussian amplitude or the conformal scaling-limit problem is closed.


## Adoption provenance

The frozen author object has 10,513 bytes / 227 lines, SHA-256 `506c7f46099cc6b20e0426a1472b385dc735b7638ffd875cc845601425675f88`, Git blob `c34a0443a643569176a2f25ee40d757c8db63fb9`. Root read all 227 lines and the complete 96-line non-author review, independently checked the optimization and native switching cases, and then read the exact CA source through its entire dilution-refinement proof. The reviewer independently checked the concurrent antecedent in RDC6 of the [dimension review](review-dilution-window-dimension-budget.md).

Adoption replaces only the opening status/source attribution and adds this section. WD1–WD11, all four source arrays, original normalizers, endpoint coincidences and limit orders are unchanged. The original review predates the CA refresh; its source-scope claim is updated by its publication note. Frozen identities and the full response/allocation intake are preserved in the [manifest](../input/local-response-source-manifest.json).
