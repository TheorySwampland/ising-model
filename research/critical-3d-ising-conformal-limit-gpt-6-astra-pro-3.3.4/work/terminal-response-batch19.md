# Endpoint response and exact three-terminal compression

Ising 3.3.4, continuation batch 19. Author: Lacia / GPT-6 Astra Pro. Initial remote checkpoint: `2f7d2bc576685074d4002ebfeace05434dacd59c`; adopted six-vertex result: `6dac5891cba42671a1aafedbe3554fd3e10e3924`. The original task is [the fixed critical-lattice problem](../input/problem.md), not a classification of finite graphs. This note proves exact finite and local-perturbation identities, broadens the usable finite class, and quantifies the error of approximate compression. It does not establish a nonvanishing critical fourth amplitude. All new derivations and implementations are author-checked; there has been no new nonauthor review.

## 1. An affine response law on every finite ferromagnetic graph

Let the model be finite, zero-field, free-boundary and pair-ferromagnetic, with all couplings finite. Fix distinct sites x,y. The three physical occurrences b,c,d may coincide with one another or with x,y. Write

\[
 g=\langle\sigma_x\sigma_y\rangle,\quad
 Q(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d),\quad
 D=Q(y,b,c,d)-gQ(x,b,c,d).
 \tag{ER1}
\]

Finite full support gives 0<=g<1. Define a cyclic sum over (i,j,k)=(b,c,d),(c,b,d),(d,b,c):

\[
 r_i=G_{yi}-gG_{xi},\qquad
 e_{jk}=\langle\sigma_x\sigma_y\sigma_j\sigma_k\rangle-gG_{jk},
 \qquad S=\sum_{\rm cyc}r_i e_{jk}.
 \tag{ER2}
\]

Both factors are nonnegative. In fact r_i is Cov(sigma_x sigma_y,sigma_x sigma_i), and e_jk is Cov(sigma_x sigma_y,sigma_j sigma_k); ordinary finite GKS applies even to repeated occurrences.

Increase the coupling on the single pair xy by K>=0, allowing insertion of an absent edge, and put t=tanh K, Z=1+tg. Primes denote the reweighted model, not a graph with other interactions changed. Then

\[
 \boxed{
 D'=\frac{1-t^2}{Z^2}D+
          \frac{t(1-t^2)}{Z^3}S,\qquad
 \frac{D'}{1-(g')^2}-\frac D{1-g^2}
     =\frac{tS}{Z(1-g^2)}\ge0 .}
 \tag{ER3}
\]

Thus it is the conditional-variance-normalized defect D/(1-g^2), not D alone, that is monotone under strengthening the moved-pair interaction. No source Harnack premise on the graph is needed for this assertion, and its initial sign is not assumed.

### Exact derivation

For every spin monomial X,
\[
 \langle X\rangle'=\frac{\langle X\rangle+t\langle X\sigma_x\sigma_y\rangle}{1+tg}.
 \tag{ER4}
\]
Put a_i=G_xi, b_i=G_yi, c_jk=G_jk, k_jk=<sigma_x sigma_y sigma_j sigma_k>, and f_z=<sigma_z sigma_b sigma_c sigma_d>. The individual transforms are

\[
 g'=\frac{g+t}{Z},\quad a_i'=\frac{a_i+t b_i}{Z},\quad
 b_i'=\frac{b_i+t a_i}{Z},\quad c_{jk}'=\frac{c_{jk}+tk_{jk}}Z,
 \quad f_y'=\frac{f_y+tf_x}Z,\quad f_x'=\frac{f_x+tf_y}Z.
 \tag{ER5}
\]

Consequently b_i'-g'a_i'=(1-t^2)r_i/Z^2 and f_y'-g'f_x'=(1-t^2)(f_y-gf_x)/Z^2. Substitute these in
D'=sum_cyc(b_i'-g'a_i')c_jk'-(f_y'-g'f_x'). The bracket equals ZD+tS, giving ER3. Also

\[
 1-(g')^2=\frac{1-t^2}{Z^2}(1-g^2),\quad
 e_{jk}'=\frac{1-t^2}{Z^2}e_{jk},\quad
 \frac{S'}{[1-(g')^2]^2}=\frac{S}{(1-g^2)^2}.
 \tag{ER6}
\]

Fix all other couplings and let J be the total coupling on xy. With g_0=g(0), define B=S(0)/(1-g_0^2)^2. The entire trajectory is therefore

\[
 \boxed{
 g(J)=\tanh(J+\operatorname{arctanh}g_0),\qquad
 \frac{D(J)}{1-g(J)^2}
 =\frac{D(0)}{1-g_0^2}+B\,[g(J)-g_0],\qquad B\ge0.}
 \tag{ER7}
\]

This is an affine identity in the two-point correlation, not merely a differential bound. It holds for all J>=0 without any upper bound on the other finite couplings. Its derivative with respect to J is S(J)/(1-g(J)^2)>=0. All physical repetitions remain legitimate in ER4--6.

A simple sign check prevents a misleading stronger claim. On two spins with correlation g, take b=x and c=d=y. Then D=2g(1-g^2), whereas D/(1-g^2)=2g. Increasing g from 1/2 to 2/3, by adding an edge of tangent 1/4, decreases D from 3/4 to 20/27 but increases the normalized quantity from 1 to 4/3. This is not a Harnack counterexample.

### Consequence for the unresolved graph class

If source Harnack is valid on H with the xy interaction removed, ER3 proves it after any nonnegative interaction on xy is restored. Conversely, a negative defect after restoration implies a negative defect in the edge-deleted model. A search for a general physical Harnack counterexample can therefore restrict to graphs without a direct edge between the moved pair. A positive value at infinite coupling cannot prove the initial sign, because the unnormalized D tends to zero there.

In particular, the batch-18 rank-at-most-four theorem implies the inequality for a specified tuple in any rank-five graph for which xy is a nonbridge edge: deleting that edge reduces cycle rank to four. This is a tuple-qualified extension, not Harnack on every rank-five graph for every tuple.

## 2. Positive weighted sources and the actual infinite state

Multilinearity extends ER1--7 to three finite nonnegative spin sums X_1,X_2,X_3 in place of b,c,d. The cyclic factors become
r_i=<sigma_y X_i>-g<sigma_x X_i> and e_jk=Cov(sigma_x sigma_y,X_jX_k). They remain nonnegative by summing GKS inequalities. For the same source M in all slots,

\[
 S=3\big(\langle\sigma_yM\rangle-g\langle\sigma_xM\rangle\big)
                    \operatorname{Cov}(\sigma_x\sigma_y,M^2).
 \tag{ER8}
\]

For the prescribed critical infinite free state, fix a real R and keep the complete Gaussian source M_R=sum_z exp(-|z|^2/(2R^2)) sigma_z. Its lattice-l1 norm is finite at fixed R, so M_R is a bounded observable. In finite free boxes ER4 is a bounded local change of density. Passing to the prescribed free exhaustion gives exactly the corresponding local-edge-perturbed state, with density (1+t sigma_x sigma_y)/(1+tg) relative to the original state. Fixed-R source tails pass in every finite moment by their l1 bound. GKS and ER3--8 therefore pass too. Finite local energy keeps |g|<1 at every finite local edge coupling. This uses no derivative of an infinite partition function and no new uniqueness theorem.

The result is a comparison along a **single-bond perturbation** of the actual state. It does not assert that the unchanged critical state has D>=0 on arbitrary five-site configurations, and it does not retune the bulk coupling or replace the physical source. For signed source coefficients the algebra survives but the monotonicity conclusion need not follow from ER2.

## 3. A whole three-terminal interior can be compressed exactly

Let T be a retained vertex set. Consider an arbitrary connected component U of H\T, containing no physical mark, whose distinct attachment vertices B in T number at most three. Internal size, cycle rank, degree and couplings are unrestricted. Let its boundary weight be

\[
 W_U(s_B)=\sum_{\sigma_U}
   \exp\left(\sum_{ij\in E(U)}J_{ij}\sigma_i\sigma_j+
             \sum_{i\in U,j\in B}J_{ij}\sigma_i s_j\right).
 \tag{ER9}
\]

Edges already internal to T are not counted in W_U. This weight is strictly positive and invariant under simultaneous sign flip. For |B|<=1 it is constant; for |B|=2 it is a constant times exp(K_12 s_1s_2), with K_12>=0. For three terminals, the exact representation is

\[
 W_U(s)=C\exp(K_{12}s_1s_2+K_{13}s_1s_3+K_{23}s_2s_3),
 \qquad K_{ij}\ge0.
 \tag{ER10}
\]

Here is a self-contained sign proof. In the standalone branch model on U union B, omit all B--B edges and let a=<s_1s_2>, b=<s_1s_3>, c=<s_2s_3>. Its marginal probability is

\[
 \nu(s)=\frac18(1+a s_1s_2+b s_1s_3+c s_2s_3).
 \tag{ER11}
\]

There are no additional characters because of global spin flip. Write A=1+a+b+c, B_0=1+a-b-c, C_0=1-a+b-c, D_0=1-a-b+c; all are positive. The unique pair coefficients obey

\[
 e^{4K_{12}}=\frac{AB_0}{C_0D_0},\quad
 e^{4K_{13}}=\frac{AC_0}{B_0D_0},\quad
 e^{4K_{23}}=\frac{AD_0}{B_0C_0}.
 \tag{ER12}
\]

For example AB_0-C_0D_0=4(a-bc)>=0 by GKS applied to s_1s_3 and s_2s_3. The other inequalities follow by permutation. The two-terminal case similarly uses a>=0 and K=arctanh a. All coefficients are finite by strict positivity. This proves the exact ferromagnetic representation, rather than inferring it from a generic approximate effective action.

Distinct components U are independent conditional on sigma_T. Their W_U factors multiply, so their effective pair couplings simply add to the original nonnegative interactions on T. Therefore, if |T|<=6, T contains all five physical occurrences, and every component of H\T has at most three attachment vertices, the marginal on T is an exact six-vertex ferromagnetic pair model. The batch-18 theorem proves source Harnack for the tuple in the original H. One can also repeat such whole-interior eliminations, with all newly created edges retained, until at most six vertices remain.

This strictly exceeds the earlier degree-three vertex elimination condition. For example retain five marked vertices 0,...,4; attach a complete five-vertex unmarked graph to terminals 0,1,2, joining each of its vertices to all three terminals. Add retained edges 0--3 and 1--4. The graph is connected, has ten vertices, 27 edges, cycle rank 18, and every unmarked vertex has degree seven. No first low-degree vertex elimination is possible, but eliminating the whole five-vertex interior by ER10 gives a valid five-terminal pair model. Couplings may be arbitrary finite nonnegative values, not only a common temperature.

The three-terminal representation is elementary and related to longstanding star/triangle composition methods; no priority claim is made for that representation. The contribution here is its explicit integration with the six-vertex source certificate and its stated source-preserving scope. This is not a theorem that an arbitrary cubic exterior has three attachment vertices. In particular, integrating the exterior of a macroscopic lattice region usually leaves many boundary sites.

## 4. The precise cost when compression is only approximate

Suppose the exact marginal mu on a retained set of at most six vertices is written relative to some zero-field ferromagnetic pair model nu as
mu(s)=exp(R(s))nu(s)/E_nu exp(R), with R even under spin flip. Define Omega=max R-min R. Then

\[
 d_{\rm TV}(\mu,\nu)\le\tanh(\Omega/4).
 \tag{ER13}
\]

For completeness let a<=exp(R)<=b and Z=E exp(R). The chord bound on (exp(R)-Z)_+ gives TV<=(b-Z)(Z-a)/(Z(b-a)); maximizing over Z in [a,b] gives (sqrt b-sqrt a)/(sqrt b+sqrt a)=tanh(log(b/a)/4).

Every spin monomial has absolute value at most one, so its expectation changes by at most 2 TV. Expanding D as in the source numerator yields three products of two moments, one single moment, three products of three moments, and one product of two moments. Telescoping each product gives the universal estimate

\[
 |D_\mu-D_\nu|\le36\,d_{\rm TV}(\mu,\nu),\qquad
 D_\mu\ge-36\tanh(\Omega/4).
 \tag{ER14}
\]

Repeated labels only reduce the number of nontrivial factors. The bound is not asserted optimal. It does not require a sign for discarded many-spin coefficients.

If mu is itself the marginal of a ferromagnetic Ising model and the relevant true correlations are positive, its original two-current probabilities obey

\[
 p_{yb\mid cd}\ge g^2 p_{xb\mid cd}
   -\frac{18\tanh(\Omega/4)}{G_{yb}G_{cd}}.
 \tag{ER15}
\]

Indeed divide ER14 by 2G_yb G_cd, retain the exact ratio g G_xb/G_yb first, and then use G_xb>=g G_yb and p_xb|cd>=0. The latter is the standard zero-field switching/Lebowitz sign, not a new arbitrary-field assertion. Thus even a small absolute effective-action error does not give a useful normalized macroscopic comparison unless it is small relative to the product of the relevant two-point functions. This is the explicit error budget required by this surrogate method, not a necessity theorem for every possible method.

The old four-terminal star explains the next-degree boundary. At tangent t=1/2 its nonpair four-spin coefficient L satisfies exp(8L)=369/625<1. N independent such interiors attached to the same four terminals contribute N L to the exact four-spin coefficient. Hence the oscillation of the discarded pure four-spin term is 2N|L|, not a small constant. This does not imply that the actual TV distance attains ER13, or that Harnack fails on the decorated graph. It shows why omitting such terms needs an additional estimate. The one-star formula and its sign were already established in batch 18; the accumulating-error interpretation is the present use.

## 5. Elementary GKS input and review boundary

The finite GKS inequality used above has a short direct proof, which fixes the required range. Use independent replicas sigma,tau and variables u_i=(sigma_i+tau_i)/2, v_i=(sigma_i-tau_i)/2. Their product single-site reference is supported on (+/-1,0),(0,+/-1). Every monomial has zero expectation if either exponent is odd, or both exponents are positive; otherwise its expectation is nonnegative. The two-replica Boltzmann weight is exp[2 sum J_ij(u_i u_j+v_i v_j)], which has a nonnegative power-series expansion.

For any spin monomials sigma_A,sigma_B, their differences sigma_A-tau_A and sigma_B-tau_B expand as twice sums of terms with an odd number of v factors, all with positive coefficients. Therefore E[(sigma_A-tau_A)(sigma_B-tau_B)]>=0 under the replicated interaction. It equals twice Cov(sigma_A,sigma_B). Absolute convergence on the finite state space justifies the series. Physical repetitions may first be reduced modulo two inside each monomial. This proves exactly the GKS sign used in ER2 and ER12; no current-event association or conditional-current domination is assumed.

This note is not a nonauthor review of batch 18. Its old C++ flow/coset certificate was rerun in this continuation, followed by the old Python full-table verification and its direct-spin regression. The six-vertex table's SHA-256 again equals fd05ef6ca0c12cb1bdb4a79e9aa1ba936e73f199d3d8cc9678ea835d369f2799. This reproduces the old 53,248 cases and 248,832 physical regression cases, with no change to their authorship or scope.

The new program [source_response_batch19.py](../check/source_response_batch19.py) verifies ER3, ER6 and ER7 on 2,348 exact marked tuples over 18 deterministic rational-coupling graphs, and directly checks 4,032 reweighted spin moments. It reconstructs 30 arbitrary three-terminal interiors on five through nine total vertices in all 240 boundary states. A generic symbolic calculation verifies the rational ER3 identity without specializing any moments. The result is saved in [the execution record](../check/source_response_batch19_result.json). These exact examples supplement the analytic proofs; they are not a substitute for those proofs or a nonauthor check.

## 6. Source and original-goal handoff

The complete [batch-18 proof](even-source-six-core-batch18.md), its three programs and both old tables were recovered from the actual attached archive; its mathematical source and table identities match the recorded published objects. ENTRY was freshly read at the initial remote checkpoint. The supplied original problem and root AGENTS convention were retained without modification. The newer 3.3.5 ENTRY at efe591db16eb819b7cc0e745f8dafb1765b4ef99 was read as a bounded status intake, not as a new full proof audit of its mixed-envelope or entropy manuscripts; neither is a premise of ER1--15.

A narrow public-primary search found the 1978 Seto triangular-composition paper's title/bibliographic page, the 2022 Camia--Jiang--Newman Ursell-monotonicity abstract, and the 2016 Rychkov--Simmons-Duffin--Zan non-Gaussianity abstract. Their full texts were not read here and no unverified theorem from them is used. In particular, the last concerns conformal-bootstrap extraction, not a proof of the fixed-lattice scaling-limit statement. All mathematical inputs for ER1--14 are proved above except the explicitly adopted finite six-vertex certificate; ER15 also uses the usual original-current interpretation and zero-field fourth sign already retained by the unit.

The original open gate remains a scale-uniform positive fourth amplitude in the unchanged critical lattice. ER7 provides a useful exact local response and can restrict the search for finite counterexamples; ER10 expands the exact reduction class; ER15 makes the surrogate error visible. None removes the G_xy^2 loss of generic source movement, pays the native spatial meeting probability, proves fixed pure-power normalization or full-mesh uniqueness, or establishes special conformal covariance. No source, boundary, conditional event or normalized law has been silently changed to obtain a critical lower bound.
