# The budget of joint cut interpolation

Research date: 2026-10-08. Baseline: `a81a17cea1464bfdb981bac0187b58c197eee28f`. This note keeps the original four disjoint nonnegative smooth profiles and the exact source-excluding collar \(W_R\). Simultaneously scaling many charged cuts gives a higher vanishing order and a valid response certificate with the exact clock partition ratio retained. Nevertheless, the numerical value of this certificate is exponentially small in the total cut volume. Every positive batching and edge packing of these certificates over the original collar cuts remains bounded above by \(CR e^{-\gamma R^2}\).

This is a bound on a specified family of lower-bound certificates, **not an upper bound on the actual response**. The single-cut response theorem is not reproved or weakened. Information about the normalized covariance beyond its minimum Taylor degree could escape this obstruction.

## Joint vanishing order

First work in a finite free zero-field ferromagnetic graph \(H\), with finite nonnegative physical couplings \(J_e\), and a feasible clock charge \(q\). Let \(B_1,\ldots,B_m\) be pairwise edge-disjoint complete cuts, with \(B_i=\partial_H U_i\), and suppose their net charges
\(Q_i=\sum_{v\in U_i}q(v)\pmod4\)
are nonzero. Set

\[
C=\bigcup_{i=1}^mB_i,\qquad
L=\sum_{i=1}^m h(Q_i),\qquad
J_e(\lambda)=\begin{cases}\lambda J_e,&e\in C,\\J_e,&e\notin C,\end{cases}
\quad 0\le\lambda\le1,
\tag{1}
\]

where \(h(0)=0\), \(h(1)=h(3)=1\), and \(h(2)=2\). Write \(c(\lambda)=c_q(H,J(\lambda))\), and let \(Z(\lambda)\) denote the positive-reference clock partition function normalized by the uniform spin measure.

Every feasible residue flow has degree at least \(h(Q_i)\) on the complete cut \(B_i\), by conservation and the triangle inequality for \(h\). The cuts share no edge, so its total degree on \(C\) is at least \(L\). In the finite residue partition function, each changed tangent is \(\tanh(\lambda J_e)=O(\lambda)\). The vacuum partition function stays positive at zero. Thus

\[
c(\lambda)=O(\lambda^L)\qquad(\lambda\downarrow0).
\tag{2}
\]

This remains valid when some \(J_e=0\): zero-weight flows do not contribute, and the surviving configurations still obey conservation.

Let \(f_q(\theta)=\cos(q\cdot\theta)\), \(g_e(\theta)=\cos(\theta_a-\theta_b)\), and form the aggregate unnormalized covariance

\[
N(\lambda)=\sum_{e\in C}J_eZ(\lambda)^2
\operatorname{Cov}_{J(\lambda)}(f_q,g_e)
=\frac12 Z(\lambda)^2c'(\lambda).
\tag{3}
\]

The [proved coefficientwise clock covariance positivity](../work/stopping-residual-charge-bonus.md#charged-cut) makes every Taylor coefficient of \(N(\lambda)\) nonnegative. This uses the unnormalized covariance with two minus factors, not monotonicity of a normalized covariance. Equation (2) and the positive analytic normalizer show that its first possible nonzero power is \(\lambda^{L-1}\). Absolute convergence at \(\lambda=1\) therefore gives

\[
0\le N(\lambda)\le\lambda^{L-1}N(1).
\tag{4}
\]

Feasibility at one and (2) imply \(N(1)>0\). Integrating (3), with \(c(0)=0\), yields

\[
c(1)\le c'(1)I_{H,C,L},\qquad
I_{H,C,L}:=\int_0^1\lambda^{L-1}
\left[\frac{Z(1)}{Z(\lambda)}\right]^2\,d\lambda.
\tag{5}
\]

Consequently the physical-coupling dilation response satisfies

\[
\boxed{\sum_{e\in C}J_e\partial_{J_e}\log c_q(H)
\ge I_{H,C,L}^{-1}.}
\tag{6}
\]

The integral uses the exact partition ratio. No estimate of that ratio has yet been substituted. It is finite and strictly positive in finite volume. The higher order \(L\) is a genuine gain over a single-cut vanishing statement; whether it is useful depends on this retained normalization.

## Uniform critical tangent normalization

Now take the original critical coupling \(J_e=\beta_c\) on \(C\), with all other couplings as in the critical model, and put

\[
a_c=\frac{t_c}{1-t_c^2},\qquad t_c=\tanh\beta_c,
\qquad \varkappa_c=\frac{a_c}{\beta_c}>0.
\]

The tangent response and the physical dilation response differ by the fixed factor \(\varkappa_c\). Define the primitive certificate

\[
\boxed{\mathfrak J_H(C,L)=\varkappa_c I_{H,C,L}^{-1},
\qquad
\delta_q(H;C)\ge\mathfrak J_H(C,L).}
\tag{7}
\]

For the original endpoint tuples below, \(L\) is the same for every tuple and \(I_{H,C,L}\) does not involve its marks. Multiplying the undivided version of (6) by the original nonnegative endpoint weights and summing therefore proves the same lower bound for their partial response
\(\delta_R(0;C)=\sum_{e\in C}t_c\partial_{t_e}\log D_R\) at the critical coupling. It equals the original endpoint-law average of \(\delta_{p_{\boldsymbol x}}(H;C)\), and \(\delta_R(0;W_R)=\delta_R(0)\).

At fixed \(R\) and fixed finite \(C\), the exact ratio has a direct critical infinite-volume definition. The clock normalizer is the square of the ordinary Ising normalizer, so

\[
\lim_{\Lambda\uparrow\mathbb Z^3}
\left[\frac{Z_\Lambda(1)}{Z_\Lambda(\lambda)}\right]^2
=\left\langle
\exp\left[-(1-\lambda)\beta_c\sum_{e\in C}\sigma_e\right]
\right\rangle_{\beta_c}^{-4}.
\tag{8}
\]

Here the expectation is in the prescribed critical free state. It is a bounded positive local tilt; there is no infinite partition function in (8). Finite free exhaustion passes the expectation, its ratio, and the integral in (5), using bounds depending only on the fixed \(C\). The source-weighted derivative inequality passes before division by the positive original deficit. This defines the actual critical certificate \(\mathfrak J(C,L)\) at each fixed scale. No source/volume interchange is used.

## A lower bound on the normalizer loss

The partition ratio cannot be treated as close to one merely because the cuts are disjoint. Write \(Z_{\rm I}(\lambda)\) for the single-Ising normalizer, and \(n_C=|C|\). Ordinary GKS comparison with the one-edge graph gives, for every \(e\in C\),

\[
G_{J(s)}(e)\ge\tanh(s\beta_c),\qquad0\le s\le1.
\]

Integrating the exact derivative of \(\log Z_{\rm I}\) proves, uniformly in the finite outer volume,

\[
\log\frac{Z_{\rm I}(1)}{Z_{\rm I}(\lambda)}
=\int_\lambda^1\beta_c\sum_{e\in C}G_{J(s)}(e)\,ds
\ge n_C\log\frac{\cosh\beta_c}{\cosh(\lambda\beta_c)}.
\tag{9}
\]

No independence of the edge variables is used. Since the squared clock ratio in (5) is the fourth power of the Ising ratio, restrict that integral to \(\lambda\in[1/2,3/4]\). Put

\[
d_c=\log\frac{\cosh\beta_c}{\cosh(3\beta_c/4)}>0.
\]

Then

\[
I_{H,C,L}\ge2^{-(L+1)}e^{4d_cn_C},\qquad
\boxed{\mathfrak J_H(C,L)
\le\varkappa_c2^{L+1}e^{-4d_cn_C}.}
\tag{10}
\]

The same bounds hold for the limiting critical certificate (8). Equation (10) is an **upper** bound on the value of the valid lower certificate (7); it supplies no upper bound on \(\delta_q(H;C)\).

## Minimum area of the original collar cut

Use exactly the geometry already fixed in [the thermal-collar theorem](../work/fourth-monotone-response.md#fixed-source-excluding-geometry) and the [charged-cut endpoint construction](../work/stopping-residual-charge-bonus.md#endpoint-in-the-unchanged-thermal-collar):

\[
A_0=RP\cap\mathbb Z^3,\qquad g(x)=\operatorname{dist}_1(x,A_0),
\qquad A_i=\{g\le i\},\qquad B_i=\partial_{\mathbb Z^3}A_i,
\quad0\le i\le K=\lfloor\eta R\rfloor.
\tag{11}
\]

There are \(M=K+1\asymp R\) cuts. Their established properties are retained: they are complete, pairwise edge-disjoint, contained in the unchanged \(W_R\), and have net charge one for every original four-source tuple.

In addition, every cut has a deterministic area lower bound. Choose one fixed axis-parallel physical cube of side \(\ell>0\) contained in the existing \(P\). For sufficiently large \(R\), its dilation contains at least \(\ell R/2\) integer coordinates in each direction. For every pair of its transverse integer coordinates, the corresponding full coordinate line intersects \(A_0\), hence \(A_i\). The set \(A_i\) is finite, so that line has at least two boundary edges in \(B_i\). Different transverse pairs yield different edges. Therefore, with \(b_0=\ell^2/2>0\),

\[
\boxed{|B_i|\ge b_0R^2\qquad(0\le i\le K).}
\tag{12}
\]

This argument uses only a cube already inside \(P\), not a changed collar or source support. Free outer boxes are taken to contain \(A_{K+1}\), so all the counted edges are present and all cuts remain complete.

## Every positive batching stays exponentially small

For a nonempty subset \(A\subseteq\{0,\ldots,K\}\), let

\[
C_A=\bigcup_{i\in A}B_i,\qquad L_A=|A|,\qquad
\mathfrak J_A=\mathfrak J(C_A,L_A).
\]

The original charge is one in every cut, so (7) gives a valid lower certificate for the original source law on \(C_A\). Disjointness and (12) give \(|C_A|\ge b_0R^2|A|\). Define

\[
\gamma=4d_cb_0>0,\qquad \rho_R=2e^{-\gamma R^2}.
\]

Equation (10) now says

\[
\boxed{\mathfrak J_A\le2\varkappa_c\rho_R^{|A|}.}
\tag{13}
\]

In particular, the batch containing all \(M\) cuts has certificate at most \(C e^{-cR^3}\) for large \(R\), because \(M\ge\eta R\). Simultaneous vanishing order of order \(R\) does not offset the exact normalizer loss on order \(R^3\) changed bonds in this certificate.

Allow arbitrary nonnegative batch weights \(\lambda_A\) subject to the original edge-packing budget. Because the cuts are pairwise disjoint and nonempty, that budget is exactly

\[
\sum_{A\ni i}\lambda_A\le1\quad(0\le i\le K),
\qquad
\sum_A\lambda_A|A|\le M.
\tag{14}
\]

Nonnegative edge response makes \(\sum_A\lambda_A\mathfrak J_A\) a valid lower bound for \(\delta_R(0)\) on \(W_R\). For sufficiently large \(R\), \(0<\rho_R\le1\), and \(\rho_R^{|A|}\le|A|\rho_R\). Thus every such choice, including the optimum over all subsets and weights, satisfies

\[
\boxed{
0\le\sum_A\lambda_A\mathfrak J_A
\le2\varkappa_cM\rho_R
\le CR e^{-\gamma R^2}.}
\tag{15}
\]

At each fixed scale there are finitely many batches, and the bounds are uniform in their weights. The finite-volume argument and its critical limit therefore require no uncontrolled interchange with a growing optimization. The source coefficients have never changed; the mixture retains four independently summed legs.

## Interpretation and review

The primitive bound (7) is correct, and its joint degree \(L\) follows from the actual conserved charge. Nevertheless (15) proves that even the **exact** partition ratio and arbitrary positive batching of these particular primitives cannot produce a polynomial critical-endpoint lower bound. The loss is introduced when the positive aggregate covariance series is replaced by its minimum allowed power in (4). Further control of that numerator, its normalized response, or a different collective identity is not ruled out.

Some normalizer loss comes from explicit \(\cosh J\) factors, but stripping those factors does not preserve the coefficient comparison used here. On a single edge with residual dipole \(q=(1,-1)\), one has \(c_q=\tanh J\), \(Z_{\rm clk}=\cosh^2J\), and \(\operatorname{Cov}(f_q,g_e)=\tfrac12\operatorname{sech}^2J\). Thus the unnormalized covariance \(N_e=\tfrac12\cosh^2J\) has nonnegative Taylor coefficients, whereas

\[
N_e/\cosh^4J=\tfrac12\operatorname{sech}^2J
=\tfrac12-\tfrac12J^2+O(J^4)
\]

decreases and loses that property. This exact one-edge check only rejects an automatic reuse of (4) after removing the factors; it does not exclude a better renormalized representation. The collar budget itself was proved directly in the original critical model.

The existing endpoint lower \(cR e^{-CR^2}\) remains valid. The present theorem neither makes that bound optimal for the physical model nor upper-bounds the actual endpoint response. No high-coupling comparison, script, scan, source retuning, navigation edit, or commit is used. The quartic-response lane independently checked the joint-order derivation, tangent factor, normalizer lower bound, and batch budget before writing; the actual file is submitted for focused review.
