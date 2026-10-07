# Fixed-count summation does not close the tree source-product bound

Scratch research note, 2026-10-07 UTC. This is a bounded investigation of
one possible source comparison. It is not a claim about the unresolved
contact-count entropy in the full three-dimensional critical model.
No repository file or peer unit is changed by this note.

The precise conclusion is that summing the connected-support tree
comparison over all supports at a fixed plane count does **not** permit
replacing the product of support likelihoods by the product of their
count projections. The failure already occurs on a finite induced
cubic-lattice tree, with uniform positive coupling, a genuine separating
coordinate plane, and reflected sources. Its ratio is unbounded as the
observing path grows. The missing term is an exactly computable positive
conditional covariance. In this same example the count-one likelihood
remains bounded: the obstruction is to the proposed proof step, not to
the desired original-model entropy estimate.

## 1. Complete component weights and all four normalizers

Let H be a finite connected graph, with zero field and positive edge
couplings. Write Z_H for its sourceless-current partition function
(equivalently the normalized spin partition function). For connected
induced S contained in H and a,b in S, let W_S(a,b) be the internal
connected-spanning two-current activity with boundaries
(a triangle b, empty). Diagonal marks a=b remain marked roots.

For nonnegative sources f,g, define

    A_fg(S)=sum_(a,b in S) f_a g_b W_S(a,b),
    C_fg=sum_(a,b in H) f_a g_b G_H(a,b),
    e_H(S)=Z_(H minus S)^2/Z_H^2.                         (FC1)

All endpoint sums are ordered. The full source-averaged current
component law, when C_fg>0, is exactly

    Q_fg(C=S)=A_fg(S)e_H(S)/C_fg.                         (FC2)

Indeed, all boundary edges from S to its complement carry zero
current, the component inside S is connected and contains the marks,
and the two exterior currents are independent and sourceless. This
derives the full exterior factor in FC2; no exterior term is dropped.

Fix a set P in a coordinate plane and put p=1_P, V_p=C_pp,
M(S)=|S intersect P|. For k>=0 set

    K_k(f,g)=sum_(S connected induced in H, M(S)=k)
                                  A_fg(S)e_H(S).          (FC3)

Thus K_k(f,g)=C_fg Q_fg(M=k), and sum_k K_k(f,g)=C_fg.
Use the abbreviations C_uv, C_up, C_vp and V_p for the four separate
normalizers. They must not be interchanged. For k>=1 the plane count
law and original bulk positive-contact submeasure have masses

    q_k=K_k(p,p)/V_p,
    mu_k=K_k(u,v)/C_uv,
    l_uv(k)=mu_k/q_k=(V_p/C_uv)K_k(u,v)/K_k(p,p).          (FC4)

Likewise l_up(k) and l_vp(k) have prefactors V_p/C_up and V_p/C_vp.
These are projections of the corresponding support likelihoods.
The bulk measure is not renormalized by its positive-contact mass.

The natural summed-port candidate is

    K_k(u,v)K_k(p,p) <= c K_k(u,p)K_k(v,p).               (FC5)

The tree support inequality has c=2 before summation. We prove that
no finite graph-uniform c works in FC5, even at fixed uniform beta.

## 2. Exact tree law, with the exterior weights retained

Suppose H is a finite tree and every edge has coupling beta>0. Put

    t=tanh(beta) in (0,1),        s=t^2.

On a tree, a current of boundary a triangle b is odd on the unique
path [a,b] and even elsewhere. This includes the empty path when a=b.
The even and odd edge sums are cosh(beta) and sinh(beta), so

    Z_H=cosh(beta)^|E(H)|,       G_H(a,b)=t^d(a,b).

For a connected induced S containing a,b, let ell=|E(S)|,
d=d(a,b), and b_H(S) be the number of H-edges from S to H minus S.
The connected-spanning activity is

    W_S(a,b)=(sinh(beta)cosh(beta))^d
                                      sinh(beta)^(2(ell-d)).

Substituting the exterior factor, including all edges outside S,
gives the exact identity

    W_S(a,b)e_H(S)
             = t^d s^(ell-d)(1-s)^b_H(S).                (FC6)

After division by G_H(a,b)=t^d, this is the component law obtained
by forcing every edge of [a,b] occupied and occupying every other
edge independently with probability s. In particular, the two-vacuum
marked-root component has ordinary independent Bernoulli(s) edges.
Formula FC6 proves this representation with the complete exterior
weights; it is not a restriction to a selected support or an omission
of the unobserved part of H.

## 3. A coordinate-plane separator and its exact count-one sums

Choose integers n>=1 and d_+,d_->=1. The vertex set is

    P_n={(0,j,0): -n<=j<=n},
    A_+={(i,0,0): 1<=i<=d_+},
    A_-={(-i,0,0): 1<=i<=d_-},
    H=P_n union A_+ union A_- .

Take every induced nearest-neighbor edge. The resulting graph is
exactly the union of one plane path and two normal arms, joined only
at o=(0,0,0). There are no extra chords. Its plane is {x_1=0}; its
intersection with that plane is precisely P_n. Deleting the plane
separates the two arms. Set p=1_(P_n), m=|P_n|=2n+1, and let u,v
be arbitrary nonzero nonnegative sources on A_+,A_-, respectively.
Reflected sources are allowed but are unnecessary for the computation.

Define

    F_u=sum_(a in A_+) u_a t^d(a,o),
    F_v=sum_(b in A_-) v_b t^d(b,o),
    h_n=sum_(z in P_n) t^d(o,z)=1+2 sum_(j=1)^n t^j,
    a_0=(1-s)^2,
    J_n=sum_(z in P_n)(1-s)^deg_(P_n)(z)
                          =2(1-s)+(m-2)(1-s)^2.          (FC7)

The four exact source normalizers are

    C_uv=F_u F_v,
    C_up=F_u h_n,       C_vp=F_v h_n,
    V_p=m+2 sum_(j=1)^(m-1)(m-j)t^j.                     (FC8)

Integrating the normal arms does not alter covariances between plane
vertices: equivalently, their tree distance lies entirely in P_n.

For u,v endpoints the forced path passes through o. Count M=1 occurs
if and only if both plane edges incident to o are absent. All normal
arm edges outside the forced path may be arbitrary. For a mixed
endpoint pair (a,z), z in P_n, count one is possible only for z=o;
otherwise the forced path contains both o and z. For a plane pair
(z,z'), count one is possible only for its diagonal z=z'. At such a
diagonal root, all its incident plane edges must be absent, while
any normal arm edges at o are unrestricted. Summing over every
allowed support by FC6 therefore gives

    K_1(u,v)=F_u F_v a_0=C_uv a_0,
    K_1(u,p)=F_u a_0,
    K_1(v,p)=F_v a_0,
    K_1(p,p)=J_n.                                        (FC9)

The last equality includes every diagonal plane mark, not merely o.
There is no omitted off-diagonal contribution: each such pair has
at least two plane vertices in its forced path.

Consequently

    K_1(u,v)K_1(p,p)/(K_1(u,p)K_1(v,p))
          =J_n/a_0=m-2+2/(1-s).                          (FC10)

Already m=3 makes this greater than 3, so c=2 fails for every
beta>0. For any fixed beta>0 the ratio diverges linearly with m.
Thus FC5 admits no finite graph-uniform constant. The result includes
the numerical coupling beta=beta_c(Z^3), but the graph here is H,
not the full three-dimensional critical Gibbs system.

## 4. The missing conditional covariance is exact

On supports with M=1 define the three complete-support likelihoods
relative to Q_p by

    L_fg(S)=(V_p/C_fg)A_fg(S)/A_p(S),
                    fg=uv, up, vp.                       (FC11)

Let r_n=a_0/J_n. Under Q_p conditioned on M=1, the unique plane
vertex is o with probability r_n. All other choices give a singleton
plane component and L_up=L_vp=L_uv=0. Conditioned on the choice o,
the edge processes on the two normal arms are independent
Bernoulli(s), with the plane edges from o absent.

For such a component S set

    U(S)=sum_(a in A_+ intersect S)u_a t^(-d(a,o)),
    V(S)=sum_(b in A_- intersect S)v_b t^(-d(b,o)).

The exact tree activities yield A_up/A_p=U, A_vp/A_p=V,
A_uv/A_p=UV. The latter holds because every cross-arm path passes
through o. Under the conditional o-root law, U and V are independent
and have means F_u and F_v, since the probability of reaching a
vertex at distance d is s^d. Hence

    E_Qp[L_up | M=1]=E_Qp[L_vp | M=1]=r_n V_p/h_n,
    E_Qp[L_up L_vp | M=1]=r_n V_p^2/h_n^2,
    Cov_Qp(L_up,L_vp | M=1)
                              =r_n(1-r_n)V_p^2/h_n^2.    (FC12)

Here and below the conditioning includes only M=1 unless the
additional root o is explicitly stated. In particular FC12 does
not assert independence under that larger, mixed conditional law.

There is even a supportwise equality with factor one on this sector:

    L_uv=(h_n^2/V_p)L_up L_vp,      on {M=1}.

Its count projection is exactly

    l_uv(1)=(h_n^2/V_p)[l_up(1)l_vp(1)
                        +Cov_Qp(L_up,L_vp | M=1)].        (FC13)

Thus the difficulty is present even without the cyclic-support error
in the pointwise tree comparison. Replacing the bracket by the
product alone loses a factor 1/r_n. The covariance is of order m,
while its coefficient is of order 1/m, so its contribution remains
of order one. Multiplying the product by the tree constant two does
not repair that loss. Control of the two mixed count marginals alone
does not control this conditional joint term.

For comparison, in a general graph define

    c_0=2 C_up C_vp/(C_uv V_p),
    R(S)=(V_p/C_uv)[A_uv/A_p-2 A_up A_vp/A_p^2].

The algebraic identity valid for every k with q_k>0 is

    l_uv(k)=c_0[l_up(k)l_vp(k)
                     +Cov_Qp(L_up,L_vp | M=k)]
                                      +E_Qp[R | M=k].    (FC14)

On tree supports R<=0; on cyclic supports even that sign is false.
Neither assertion supplies an upper bound on the covariance in
FC14. This note supplies no estimate of that covariance in the
original full-lattice, high-branch-density remainder.

## 5. This is not an entropy blow-up or an original-model counterexample

The exact count-one probabilities are

    Q_uv(M=1)=a_0,
    Q_p(M=1)=J_n/V_p,
    l_uv(1)=a_0 V_p/J_n,
    l_up(1)=l_vp(1)=a_0 V_p/(h_n J_n).                   (FC15)

At fixed t in (0,1), as n tends to infinity,

    V_p/m -> (1+t)/(1-t)=c_t,
    J_n/m -> a_0,
    h_n -> c_t,
    l_uv(1) -> c_t,
    l_up(1)=l_vp(1) -> 1.                                (FC16)

In particular, the count-one entropy contribution
Q_uv(M=1) log_+ l_uv(1) stays bounded. No statement about the full
count entropy is needed or inferred. The ratio in FC10 diverges
because the product closure loses the conditional association of
the two mixed support likelihoods, not because this count atom has
an exponentially small reference mass.

The finite sources need not be singletons. One may fix nonnegative
smooth profiles supported near +3e_1 and -3e_1, positive on the
normal axis, sample them at scale R, and restrict them to arms of
length at least 4R. Taking n comparable to LR preserves these
deterministic profile values and reflected geometry; FC7–FC16 still
hold exactly. It does not preserve the original full-lattice state
or its three-dimensional source-normalizer scaling. Therefore:

- The obstruction concerns a graph-uniform summed-port inequality,
  and survives uniform coupling and genuine plane separation.
- It is not a counterexample to a claim restricted to full free
  cubic boxes or their original infinite critical state.
- It does not show that summing all full-lattice supports at fixed
  count fails to give some different averaged comparison.
- It neither controls nor disproves the required contact-count
  entropy estimate on the actual high-branch-density family.

The bounded attempt therefore rejects the direct product closure
FC5 and locates its missing conditional covariance exactly. It
does not provide a new original-law small-contact estimate and
does not close any original O1–O5 obligation.

## 6. Source and inspection boundary

The research checkout used here is the published commit
e539912cf0114839dc64fb69c521e57ed8b36bd0. The relevant own-unit
paths, relative to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro,
are:

- work/connected-support-separator-obstruction.md, blob
  e2218f4c065c20de88f7dc87c649df3b79135197: definitions CS3–CS6,
  complete color-count identity, and the separately proved cyclic
  failure of the pointwise tree comparison.
- work/contact-count-entropy-reduction.md, blob
  8379eadfc3330b215ed8f063ff2614a8b74eef64: the original count
  submeasure, its density and entropy, and the remaining premise.
- work/horizon-entropy-clearing-criterion.md, blob
  fdd4af53822352f0f48a36c21ba772cb2671ea10: original fixed profiles,
  full current support laws, source normalizers, and outer-limit order.
- work/low-branching-support-budget.md, blob
  8450dac03f86b39b0cc15fcb72c76109187a8665: the separate proof that
  low-branch supports have vanishing original bulk mass; this fact
  is context and is not an input to the finite counterexample.

FC1–FC16 were independently derived here from finite current edge
factorization. No numerical enumeration, asymptotic field hypothesis,
random-current FKG, coefficientwise positive semidefiniteness, or
outer-volume exchange is used in their proof. The note performs no
new read-only audit of unrelated peer claims.
