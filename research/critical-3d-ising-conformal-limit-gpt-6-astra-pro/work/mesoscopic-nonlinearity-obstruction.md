# Gaussian macroscopic sources with persistent microscopic nonlinear prediction

Research date: 2026-10-05. Starting remote main: `a4c37a67507c47c07168f750051d51ad120e9670`. Original obligation investigated: O3. The preceding cubic-excess batch is restored separately, with its one-way implication unchanged. The predecessor is read-only. No original obligation is completed.

This note closes a calibration question rather than proving a critical-lattice lower bound. It constructs connected, homogeneous, zero-field, free-boundary pair-Ising graphs of maximum degree four for which the variance-normalized source converges to a standard Gaussian, with every moment, while full weak Gaussian observations at inverse source-susceptibility strength retain an order-one advantage over optimal linear prediction. The same conclusion holds for binary observations and for erasures with the fixed-coefficient linear benchmark. A spatially concentrating witness of degree three already detects the advantage.

These graphs are chains of binary trees, not nearest-neighbour boxes in Z^3; the chosen coupling is not beta_c(Z^3). Their explicitly defined mean leaf susceptibility is not the original chi_N. The example does not refute the research target or the earlier Hilbert--Schmidt posterior theorem. It shows why a positive full microscopic prediction excess, by itself, cannot be used as an independent certificate of a non-Gaussian macroscopic limit. Bounded degree, fixed positive coupling, vanishing single-site influence, and the established weak-channel comparison mechanism do not repair that converse.

## 1. The connected model and its exact covariance

Fix t=7/8 and put J=atanh(t). Join k roots r_1,...,r_k by a path. At each root attach a complete binary tree of depth h, sharing no other vertices with the path or other trees. Every edge has the same coupling J; all fields vanish and the boundary is free. The graph is a tree, has k(2^(h+1)-1) vertices, and has maximum degree four. Only its n=2^h leaves per attached tree are observed. Let S_j be their spin sum and M=sum_j S_j. All internal and backbone spins remain in the underlying measure.

On a zero-field tree, choosing a fair root spin and independent edge signs xi_e with E xi_e=t gives exactly the Gibbs law: sigma_child=sigma_parent xi_e. This follows by expanding each transition probability as (1+t sigma_parent sigma_child)/2. In particular the backbone spins R_j form the stationary two-state Markov chain with E R_i R_j=t^|i-j|. Given these spins, the k branches are independent.

Set

\[
 a_h=(2t)^h,\qquad \lambda_h=a_h^2/n=(2t^2)^h,
 \qquad S_j=a_h R_j Z_{h,j}.                         \tag{1}
\]

The marks Z_(h,j) are independent copies of the root-plus normalized leaf sum, independent of the backbone. They can be negative; no positivity of the random marks is assumed. Their mean is one. Write mu_(r,h)=E Z_h^r, v_h=mu_(2,h), e_h=3v_h-mu_(3,h), and d_h=3v_h^2-mu_(4,h). Splitting at the first two edges gives the exact recursion

\[
 \mu_{r,h}=\frac1{(2t)^r}\sum_{l=0}^r {r\choose l}
 t^{(l\bmod2)+((r-l)\bmod2)}\mu_{l,h-1}\mu_{r-l,h-1}.
                                                               \tag{2}
\]

The initial moments are all one. In particular,

\[
 v_h=\frac{v_{h-1}}{2t^2}+\frac12,
 \quad e_h=\frac{e_{h-1}}{4t^2}+\frac32,
 \quad d_h=\frac{d_{h-1}}{8t^4}+\frac{e_{h-1}}{2t^2}+\frac34.
                                                               \tag{3}
\]

Consequently

\[
 1\le v_h\uparrow v_*:=\frac{49}{34},\qquad e_h\ge2,
 \qquad d_h\ge2,\qquad
 v_h=v_*+(1-v_*)(32/49)^h.                         \tag{4}
\]

For the last two inequalities start with e_0=d_0=2 and use t<1 in (3). Thus a single large branch has a uniformly non-Gaussian normalized leaf sum. The Gaussian limit below instead comes from averaging many branches.

Let G be the covariance on all kn observed leaves, w the all-one leaf source, and V=Var(M). Define the *mean leaf susceptibility*

\[
 b_{h,k}=v_h+2\sum_{d=1}^{k-1}(1-d/k)t^d,
 \quad V=k a_h^2 b_{h,k},\qquad
 \bar\chi_{h,k}=\frac{V}{kn}=\lambda_h b_{h,k}.       \tag{5}
\]

Here 1<=b_(h,k)<=b_*:=v_*+2t/(1-t)=525/34, and b_(h,k)->b_* when h,k->infinity. For any leaf i in branch j,

\[
 (Gw)_i=\lambda_h(v_h+s_j),\qquad
 s_j=\sum_{l\ne j}t^{|j-l|}.                         \tag{6}
\]

Within its branch the row sum is lambda_h v_h by leaf transitivity. Each other branch contributes n t^(2h+|j-l|)=lambda_h t^|j-l|. This proves (5)--(6), with no change of marginal law.

## 2. Gaussian aggregation, including fixed smooth probes

As h,k->infinity, with no required relation between their rates,

\[
 \boxed{M/\sqrt V\ \Longrightarrow\ N(0,1),
        \quad\hbox{with every fixed moment}.}         \tag{7}
\]

Here is a direct argument. Decompose M/a_h=sum_j R_j+sum_j R_j(Z_(h,j)-1). For the root sum, eta_j=R_j-tR_(j-1) is a bounded martingale difference with conditional variance 1-t^2. The identity

\[
 (1-t)\sum_{j=1}^k R_j=\sum_{j=2}^k\eta_j+R_1-tR_k
\]

and the conditional characteristic-function Taylor expansion give the Gaussian limit with variance rho=(1+t)/(1-t)=15 after division by sqrt(k). The expansion error is O(k^(-1/2)): each centered conditional factor is 1-u^2(1-t^2)/(2k)+O_u(k^(-3/2)), uniformly in the preceding roots.

For the second sum, condition on the entire backbone. Its summands are independent and centered with common variance v_h-1. Their third absolute moments are uniformly bounded. Indeed finite positive-source Ising Wick domination gives E Z_h^(2m)<= (2m-1)!! v_*^m; conditioning the root changes no even moment. Thus the conditional characteristic function tends uniformly in the roots to exp[-u^2(v_h-1)/2]. This proves asymptotic independence of the two sums. Their limiting variances add to rho+v_*-1=b_*, as required by (5).

The same argument gives joint Gaussian limits for any finite list of fixed C^1 functions f on [0,1]:

\[
 \Psi_{h,k}(f)=\frac1{a_h\sqrt k}\sum_j f(j/k)S_j
 \ \Longrightarrow\ \sqrt{b_*}\,W(f),
 \qquad E W(f)W(g)=\int_0^1 f(x)g(x)\,dx.             \tag{8}
\]

For a weighted root sum, summation by parts introduces only bounded endpoint and total-variation errors before division by sqrt(k); the martingale variance becomes (1-t^2)k^(-1)sum f(j/k)^2. Conditional mark-noise expansion is unchanged. Cramer--Wold proves the joint assertion. Positive-envelope Wick bounds control every fixed absolute moment uniformly, so all joint moments converge. Equation (8) is a statement about this explicitly indexed branch coordinate; it is not a field on the target R^3 geometry.

The fourth defect also has a uniform quantitative bound. For X_j=S_j/a_h, the four-point cumulants are explicit. At four distinct ordered indices i<j<l<m,

\[
 \kappa_4(X_i,X_j,X_l,X_m)=-2t^{l-i+m-j}.
\]

At patterns (j,j,j,l), (j,j,l,l), and (j,j,l,m) they are, respectively,

\[
 -e_h t^{|j-l|},\qquad -2t^{2|j-l|},\qquad
 -2t^{|j-l|+|j-m|};                                  \tag{9}
\]

the one-index value is -d_h. These formulas follow by conditioning on roots and using the independent marks. Here 0<=d_h<=2v_*^2 follows from E Z_h^4>=v_h^2, while (3) gives 2<=e_h<=49/22<2v_*^2. Thus C_0=2v_*^2 bounds every coefficient. Each absolute cumulant is bounded by C_0 t^(max index-min index).

For fixed minimum index and span d>=1 there are at most 12d^2+2 ordered quadruples with that exact minimum and maximum. The span-zero count is one. Therefore D_(h,k):=-kappa_4(M)<=C_t k a_h^4, where C_t=C_0[1+12t(1+t)/(1-t)^3+2t/(1-t)] is fixed. Hence

\[
 \boxed{0\le\delta_{h,k}:=D_{h,k}/(2V^2)\le C_t/(2k).} \tag{10}
\]

This is a genuine vanishing fourth defect, not merely a vanishing lower certificate.

## 3. An order-one nonlinear advantage for complete weak observations

Observe every leaf through independent BSC signs Y_i=sigma_i epsilon_i with E epsilon_i=sqrt(q), where

\[
 q=\alpha/\bar\chi_{h,k},\qquad\alpha>0\text{ fixed}.   \tag{11}
\]

For large h, q<1. Write R_q=(1-q)I+qG, M_q=(R_qw)^T sigma. For any centered source U, let

\[
 {\cal N}_q(U)=E|E[U\mid Y]-\ell_U(Y)|^2
\]

where ell_U is the best linear predictor using every Y_i. This is the advantage of the complete posterior mean over the full covariance-based linear rule, not over a deliberately restricted baseline.

The [preceding cubic identity](cubic-nonlinear-excess.md) gives for distinct observation labels a,b,c

\[
 E[(M_q-\sqrt q(Gw)^TY)Y_aY_bY_c]
   =q^{3/2}(1-q)\kappa_4(M,\sigma_a,\sigma_b,\sigma_c).
                                                               \tag{12}
\]

For completeness, E[sigma_iY_aY_bY_c]=q^(3/2)E[sigma_i sigma_a sigma_b sigma_c]. In E[Y_iY_aY_bY_c] the factor is q^2 off these three labels and q times the remaining pair correlation on them. Substituting R_qw=(1-q)w+qGw cancels the off-label terms and leaves (12). The displayed linear rule is optimal because its covariance normal equations are R_q sqrt(q)Gw=Cov(Y,M_q).

Let T_j be the sum of the noisy leaves in branch j, A_h=E T_j^2=n(1-q)+q a_h^2 v_h, and use the *sum of local cubic scores*

\[
 H=\sum_{j=1}^k H_j,\qquad H_j=T_j^3-3A_hT_j.         \tag{13}
\]

Repeated labels in T_j^3 give a linear function of Y and vanish against the residual in (12). The contact-corrected defect within one branch is exactly

\[
 D_h^{[3]}=a_h^4d_h-6n(\lambda_hv_h)^2+4n\lambda_hv_h
          \ge a_h^4\quad(h\ge4),                      \tag{14}
\]

using (4) and 2-6v_*^2/2^h>=1. Lebowitz's entrywise -U4>=0, including hidden spins and repeated target labels, then gives

\[
 |E[(M_q-\ell_{M_q})H]|\ge q^{3/2}(1-q)k a_h^4.       \tag{15}
\]

Only the target is summed over other branches; the three observation legs in each term remain in one branch. This is not the cube of the total observed sum.

Each T_j is a positive-source marginal of a ferromagnet obtained by attaching observation leaves. Wick domination yields E H_j^2<=18 A_h^3. Given the roots, H_j are independent; spin flip gives E[H_j|R_j]=beta_h R_j. Thus Cov(H_j,H_l)=beta_h^2 t^|j-l| and beta_h^2<=E H_j^2. As A_h<=n(1+alpha),

\[
 E H^2\le18\rho k n^3(1+\alpha)^3,\qquad\rho=15.
\]

Cauchy--Schwarz, (5), and (11)--(15) imply

\[
 \frac{{\cal N}_q(M_q)}V\ge
 \frac{\alpha^3(1-q)^2}
 {18\rho b_{h,k}^4(1+\alpha)^3}.                       \tag{16}
\]

### The target correction becomes only a scalar

No changed target is hidden in the conclusion. Set c=1-q+alpha. By (6), the difference M_q-cM has branch weights d_j=(alpha/b_(h,k))(s_j-average(s)). The exact boundary profile is

\[
 s_j=\frac{2t}{1-t}-\frac{t^j+t^{k-j+1}}{1-t},\qquad
 \sum_j(s_j-\bar s)^2\le C_s:=\frac{4t^2}{(1-t)^2(1-t^2)}.
\]

The covariance of (S_j/a_h)_j is (v_h-1)I+(t^|i-j|) and has norm at most b_*. Consequently

\[
 \frac{\operatorname{Var}(M_q-cM)}V
 \le \frac{b_* C_s\alpha^2}{k}.                        \tag{17}
\]

The map U -> E[U|Y]-ell_U is an orthogonal projection in the joint L2 space and has norm at most one. Therefore

\[
 c\sqrt{{\cal N}_q(M)/V}\ge
 \sqrt{{\cal N}_q(M_q)/V}-\sqrt{b_*C_s}\,\alpha/\sqrt k.
\]

Combining (16)--(17) proves the main calibration theorem for the ORIGINAL source:

\[
 \boxed{\liminf_{h,k\to\infty}\frac{{\cal N}_{\alpha/\bar\chi_{h,k}}(M)}V
 \ge\frac{\alpha^3}{270(525/34)^4(1+\alpha)^5}>0.}       \tag{18}
\]

The lower bound is uniform when alpha ranges over a fixed positive compact interval. No relative growth condition on h and k occurs. Constants have not been optimized.

## 4. Ordinary Gaussian noise and rare exact reveals

The same obstruction holds for Z_i=sqrt(s)sigma_i+N_i, with independent standard Gaussian noises and s=alpha/bar chi. It uses the ordinary best linear predictor from all Z_i.

For a symmetric one-coordinate experiment let q be its mean squared reliability. Binary regression conditional on all other outputs gives gain c^2 E[A/(1-m^2A)], with A in [0,1] and E A=q. Convexity puts a BSC_q below every such product channel. For Gaussian noise q_*(s)=E tanh^2(s+sqrt(s)N) lies between s/(1+s) and s. Thus its complete prediction information is at least the BSC_(q_*) information. For any source u, the Gaussian linear information is L(s), whereas BSC linear information is L(q_*/(1-q_*)), with L(z)=z(Gu)^T(I+zG)^(-1)Gu increasing in z. Since q_*/(1-q_*)>=s, the Gaussian nonlinear advantage is at least the BSC advantage for the SAME target u. These finite comparison steps are also proved in the preceding cubic note; they do not use Gaussianity of the spin prior.

Now q_*(alpha/bar chi)bar chi -> alpha. The uniform form of (18) therefore gives the same strictly positive limiting lower bound for Gaussian observations of M, while (7)--(10) still hold. Independent erasures at probability alpha/bar chi have the same second moments as BSC after standardizing B_i sigma_i by sqrt(q); their full information is larger. Thus (18) also holds for erasures against that fixed-coefficient linear benchmark. A mask-dependent linear rule is a different benchmark and is not included.

## 5. The obstruction is spatial, even at degree three

This example also has the small single-site-bias budget used in the native channel comparison. A leaf's squared-correlation row sum obeys, with r=2t^4=2401/2048>1,

\[
 \sum_l G_{il}^2
 \le1+\tfrac12\sum_{d=1}^h r^d
           +r^h\frac{2t^2}{1-t^2}
 \le C_B r^h,\qquad C_B=\frac{115793}{10590}.           \tag{19}
\]

The within-branch count at distance 2d is 2^(d-1); another branch contributes n t^(4h+2|j-l|). Hence

\[
 \max_i\sum_l G_{il}^2/\bar\chi_{h,k}\le C_B t^{2h}\to0,
 \qquad\max_i\frac{(Gw)_i}{\sqrt V}\to0.              \tag{20}
\]

Also sum_i[(Gw)_i/sqrt(V)]^2<=C bar chi, by the row bound (6). Thus the finite Ising erasure/binary/Gaussian gap in `native-channel-universality.md` tends to zero here too. Channel agreement is entirely compatible with the positive excess in (18).

What fails is compactness of the entire normalized observation covariance. Compress G to vectors constant on each branch's leaves. The resulting k by k matrix is exactly lambda_h[(v_h-1)I+(t^|i-j|)]. The Toeplitz matrix is a covariance and hence positive semidefinite. For h>=1 this supplies k eigenvalues of G/bar chi at least

\[
 c_*=\frac{v_1-1}{b_*}=\frac{17}{1715}>0.
\]

On the other hand (19) and 2r=(2t^2)^2 give the matching upper bound

\[
 \boxed{k c_*^2\le\operatorname{tr}[(G/\bar\chi)^2]\le C_B k.}
                                                               \tag{21}
\]

The divergence is not forced by microscopic diagonal cells inside one branch: 2^h/lambda_h^2=(2048/2401)^h->0. Rather, there are k surviving branch modes. This explicitly violates the strong Hilbert--Schmidt premise of the earlier Gaussian-branch posterior theorem, while each fixed branch-averaged smooth probe has the Gaussian limit (8).

Moreover the witness (13) already has degree three. Its spatial coefficient kernel concentrates triples in the same shrinking branch interval j/k. Merely retaining a fixed polynomial degree does not make it a fixed continuous smeared observable. Any proposed reverse implication from full prediction excess to non-Gaussianity must exclude this spatial concentration or otherwise prove sufficiency of a tight family of macroscopic observables. The counterexample does not show that such concentration occurs in the actual critical cubic lattice.

## 6. Verification and route consequence

The checker independently enumerates integer Gibbs weights on the small connected trees and compares all leaf moments with the edge-parity formula. It separately evaluates every binary output record, solves the complete linear normal equations, and verifies the summed local cubic identity, score-variance bound, and target-correction estimate. Exact branch and marked-backbone moment recursions check the uniform constants and spectral compression. Large-depth recurrence checks are not claims of exhaustive large-graph spin enumeration or proofs of a limit theorem.

The general argument uses finite Lebowitz/Wick inequalities as declared in the [source record](../input/sources/mesoscopic-nonlinearity-obstruction.json), and otherwise the elementary broadcast representation, recursions, and characteristic-function proof above. No simulation at beta_c, independent-agent review, proof-assistant certification, or literature-priority claim is made.

The preceding cubic bound remains a correct ONE-WAY implication from a positive original fourth defect to a microscopic excess. This batch rules out reversing it using only Gaussian source convergence, weak native observations, fixed coupling, bounded degree, or vanishing individual influences. The next O3 step needs a macroscopic localization/tightness estimate, a controlled nonlinear observable at fixed separated continuum locations, or a direct critical current-meeting lower bound. Another positive microscopic prediction computation alone does not discharge O3. O1, O2, O4 and O5 remain separately open.
