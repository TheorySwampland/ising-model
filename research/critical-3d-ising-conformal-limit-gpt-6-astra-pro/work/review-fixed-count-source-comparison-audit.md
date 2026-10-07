# Independent review of the fixed-count source-product obstruction

Ising 3.3.1, scratch review, 2026-10-07 UTC. Reviewer role: non-author of the candidate note; independent finite-current derivation preceded receipt of the frozen manuscript. No repository file was changed. This is a mathematical review, not formal verification.

## Review object and verdict

The complete 307-line author manuscript [fixed-count-source-comparison-audit.md](fixed-count-source-comparison-audit.md) was read. Frozen SHA256:

`f54b1d519be51f01e8209388729d4c641a7024ddb8e3f778704c7ed044317bb8`.

The hash was independently recomputed. Formulas FC1–FC16 pass the checks below. No correction is required.

The conclusion is narrowly valid and useful: no graph-uniform finite constant can make the proposed fixed-count product comparison hold, even on uniform ferromagnetic induced lattice trees with a separating coordinate plane and, if desired, reflection-matched geometry and sources. Summing every support with the specified count does not remove the missing conditional covariance. This is neither a counterexample in the full critical cubic state nor a count-entropy blow-up.

## 1. Current activity, exterior weights, and normalization

Let `H` be a finite tree with uniform coupling `beta>0`; write `t=tanh(beta)` and `s=t^2`. The sourceless-current partition function is `Z_H=cosh(beta)^|E(H)|`, and `G_H(a,b)=t^d(a,b)`, including `G_H(a,a)=1`.

For a connected induced `S` containing the ordered marks `a,b`, put `ell=|E(S)|`, `d=d(a,b)`, and `b_H(S)=|E(S,H\S)|`. Parity on a tree forces the sourced current to be odd on the unique `a`–`b` path and even elsewhere. The vacuum current is even everywhere. For each path edge, the sourced-plus-vacuum weight is `sinh(beta)cosh(beta)`. For an off-path edge required to belong to the connected total support, it is

`cosh(beta)^2-1=sinh(beta)^2`.

Thus the exact internal activity is

`W_S(a,b)=(sinh beta cosh beta)^d sinh(beta)^(2(ell-d))`.

The complement contains `|E(H)|-ell-b_H(S)` edges, so the full exterior factor is `cosh(beta)^(-2(ell+b_H(S)))`. Multiplication gives

`W_S(a,b) Z_(H\S)^2/Z_H^2 = t^d s^(ell-d)(1-s)^b_H(S)`.

This verifies FC6 with every multiplicity already summed and every exterior factor retained. The diagonal case has `d=0` and is the ordinary marked double-vacuum component. The singleton case has `ell=0`; no diagonal mass is omitted.

Dividing by `G_H(a,b)=t^d` identifies the whole component law with the following exact finite construction: force the endpoint path open and make every other tree edge independently open with probability `s`. Summing all exterior configurations is intrinsic to this construction; it is not a selected-support approximation.

For general finite `H`, the factorization underlying FC1–FC3 is also correct: all current edges from a complete component to its complement must vanish; both exterior currents are sourceless, giving `Z_(H\S)^2`. Ordered source weights then give

`K_k(f,g)=C_fg Q_fg(M=k)`, and `sum_k K_k(f,g)=C_fg`.

The four normalizers `C_uv,C_up,C_vp,V_p` must remain separate, as they do in the manuscript. The count density for `k>=1` is the density of the unrenormalized positive-contact submeasure. No conditioning on positive contact is silently introduced.

## 2. All-support count-one computation

The author's graph consists of the plane path `P_n={(0,j,0):-n<=j<=n}` and two normal arms attached at the origin. It is an induced nearest-neighbor tree: diagonal arm/path pairs have lattice distance at least two and create no extra edge. The coordinate plane `x_1=0` genuinely separates the two source arms. Equal arm lengths with reflected coefficients give the advertised reflection-matched special case.

Let `m=2n+1`, `u,v` be nonzero nonnegative sources on the separate arms, and set

`F_u=sum u_a t^d(a,0)`, `F_v=sum v_b t^d(b,0)`,

`h_n=1+2 sum_(j=1)^n t^j`, `a_0=(1-s)^2`,

`J_n=(m-2)(1-s)^2+2(1-s)`.

Tree distances give exactly

`C_uv=F_u F_v`, `C_up=F_u h_n`, `C_vp=F_v h_n`,

`V_p=m+2 sum_(j=1)^(m-1)(m-j)t^j`.

The attached arms do not modify plane correlations in a zero-field tree. There is no omitted arm contribution to `V_p`.

For any endpoint pair drawn from `u,v`, the forced path contains the origin. Its plane count is one precisely when both incident plane edges are closed, an event of probability `a_0`. All remaining normal edges may be arbitrary and are summed. For mixed endpoints from `u,p`, count one requires the plane endpoint to be the origin; every other plane endpoint forces at least two plane vertices. The same applies to `v,p`.

For `p,p`, count one requires a diagonal ordered pair `(z,z)`. Every plane vertex contributes, and its contribution is `(1-s)^deg_P(z)`. In particular, the endpoint vertices of the plane path contribute `1-s`, whereas the internal vertices contribute `(1-s)^2`. This checks the potentially delicate diagonal and boundary terms:

`K_1(u,v)=a_0 F_u F_v`,

`K_1(u,p)=a_0 F_u`, `K_1(v,p)=a_0 F_v`, `K_1(p,p)=J_n`.

Consequently the proposed product ratio is

`K_1(u,v)K_1(p,p)/(K_1(u,p)K_1(v,p))=J_n/a_0=m-2+2/(1-s)`.

At `m=3` this is strictly greater than three for every `beta>0`, so factor two already fails. At fixed positive beta it diverges with m, excluding every finite graph-uniform replacement constant. No numerical coupling estimate is used.

## 3. Exact conditional covariance and the projection error

The likelihood normalization is `L_fg=(V_p/C_fg)A_fg/A_p`. On `M=1`, under `Q_p`, the unique plane vertex is the origin with probability `r_n=a_0/J_n`. Other choices produce zero for all three likelihoods `L_up,L_vp,L_uv`, since those supports cannot contain a source arm while containing only that other plane vertex.

Conditioned on the unique plane vertex being the origin, the normal arms are independent Bernoulli(s) edge processes. For

`U(S)=sum_(a in S intersect A_+) u_a t^-d(a,0)`,

`V(S)=sum_(b in S intersect A_-) v_b t^-d(b,0)`,

their conditional means are `F_u,F_v`, respectively: reaching distance d has probability `s^d`, and `s^d t^-d=t^d`. They are independent under this further conditioned law. Tree activity factorization gives `A_up/A_p=U`, `A_vp/A_p=V`, and `A_uv/A_p=UV`.

It follows independently that

`E[L_up | M=1]=E[L_vp | M=1]=r_n V_p/h_n`,

`E[L_up L_vp | M=1]=r_n V_p^2/h_n^2`,

`Cov(L_up,L_vp | M=1)=r_n(1-r_n)V_p^2/h_n^2`.

Thus

`E[L_up L_vp | M=1]/(E[L_up | M=1]E[L_vp | M=1])=1/r_n=J_n/a_0`.

There is no claim of independence given `M=1`: mixing the origin-root sector with all other plane-root sectors creates precisely this positive association. The manuscript makes this distinction correctly.

Indeed, on this entire count sector the support comparison is already the exact factor-one equality

`L_uv=(h_n^2/V_p)L_up L_vp`.

After conditional expectation, its covariance term cannot be discarded. At fixed beta, that covariance grows like m, while `h_n^2/V_p` decays like `1/m`, leaving an order-one contribution. Hence even a supportwise equality does not justify the proposed product of projected marginals. This is the mechanism of the counterexample, independently of any cyclic-support obstruction.

For general finite graphs, FC14 is a valid algebraic decomposition with

`c_0=2C_up C_vp/(C_uv V_p)` and `R=(V_p/C_uv)[A_uv/A_p-2A_up A_vp/A_p^2]`.

The two terms are separately meaningful wherever `q_k>0`; finite graphs make their moments finite. A sign bound on the support remainder does not bound the conditional covariance. The earlier cyclic-sign failure is contextual evidence from a separately proved result, not needed for the finite-tree counterexample reviewed here.

## 4. Count entropy and original-model scope

The count-one probabilities are `mu_1=a_0`, `q_1=J_n/V_p`, and `l_uv(1)=a_0 V_p/J_n`. As `n` grows at fixed beta,

`V_p/m -> c_t=(1+t)/(1-t)`, `J_n/m -> a_0`, and `h_n -> c_t`.

Therefore `l_uv(1)->c_t` and both mixed count-one likelihoods tend to one. In fact the elementary bounds `V_p<=m c_t` and `J_n/a_0>=m` give `l_uv(1)<=c_t` for every n. Thus the count-one entropy contribution is at most `a_0 log(c_t)`, uniformly in n. This establishes only the stated bounded contribution; it does not compute or bound the complete count entropy.

The finite tree can use the same numerical coupling as the actual cubic critical coupling, but its Gibbs law is still that of the finite tree. Embedding it as an induced cubic-lattice subgraph does not turn it into a free cubic box or an atomwise assertion for the original infinite state. Exterior edges in the full lattice are absent from this graph. Restricting fixed smooth source profiles to the arms preserves the exact source values and formulas but not their three-dimensional support volume or normalizer scaling.

Accordingly the manuscript correctly rejects a graph-uniform proof shortcut, while leaving open a genuinely full-lattice fixed-count comparison with additional geometry, the actual dense-branching count-entropy estimate, and the original O1–O5 goals. No original outer-volume or macroscopic limit is taken in the proof, and none is implicitly obtained.

## Reading and verification boundary

The review used the frozen scratch author manuscript in full and independent finite tree edge/current calculations. The earlier scratch component-likelihood/tree-port and contact-count notes were read for definitions and normalization context. The author's listed published-source blobs at `e539912cf0114839dc64fb69c521e57ed8b36bd0` were not independently re-fetched during this bounded review; no conclusion here requires a new theorem from those files. Their bibliographic pins are treated as the author's provenance record, not an additional fresh source audit.

No simulation, finite enumeration, or new checker was needed: the identities sum all current multiplicities exactly and all possible component supports through independent tree edges. No code was run as a substitute for this argument. The review finds no missing diagonal sector, source renormalization, exterior factor, covariance term, or overclaim about the actual critical model.
