# Entropy retained across a microscopic interface

Natural-budget slab observations leave an area-order amount of conditional mutual information between the complete microscopic configurations on the two sides of an interface. With probability tending to one, the posterior on a window straddling the interface also has total-variation distance tending to one from every left/right product law. Thus neither approximation can establish collective screening of the full microscopic state. These obstructions hold for the native nearest-neighbor Ising model, including actual pin colors and their induced signed fields. They do not give a lower bound for the conditional mutual information of fixed smooth source observables.

All logarithms and information quantities below use natural units.

## Interface estimate

Let \(\mu\) be the zero-field nearest-neighbor Ising law with coupling \(\beta>0\) in a finite rectangular subset of \(\mathbb Z^3\), with free boundary condition. Partition the box into \(L\) and \(R\) across a flat interface containing an \(N\times N\) square of crossing bonds. Put

\[
v_\beta=\operatorname{sech}^2(6\beta),
\qquad
c_\beta=\frac{\beta^2v_\beta^4}{2}.
\tag{1}
\]

Choose crossing bonds on one tangential checkerboard class. Their endpoints form an induced matching of size \(m\ge\lfloor N^2/2\rfloor\). Write \(M_L\subset L\), \(M_R\subset R\) for the two sets of endpoints and \(O=(L\setminus M_L)\cup(R\setminus M_R)\) for their complement.

For every observation record \(Y\) generated from the spin configuration,

\[
\boxed{
I_\mu(\sigma_L;\sigma_R\mid Y)
\ge m c_\beta-I_\mu(\sigma;Y).
}
\tag{2}
\]

In particular, the following bounds hold.

* For independent Gaussian observations \(Y_i=\sqrt{s_i}\,\sigma_i+Z_i\), with \(s_i\ge0\) and independent standard normal \(Z_i\),

    \[
    I_\mu(\sigma_L;\sigma_R\mid Y)
    \ge m c_\beta-\frac12\sum_i s_i.
    \tag{3}
    \]

* For an independent random set \(A\) of exact pins, with record \(Y=(A,\sigma_A)\),

    \[
    I_\mu(\sigma_L;\sigma_R\mid A,\sigma_A)
    \ge m c_\beta-(\log2)\,\mathbb E|A|.
    \tag{4}
    \]

Independence among individual pin indicators is unnecessary for (4); the random set only needs to be independent of the spins.

### Pair information

Conditioning on \(\sigma_O\) leaves independent two-spin blocks along the induced matching. Each block has law

\[
P_\beta^{h,k}(s,t)
=Z^{-1}\exp(\beta st+hs+kt),
\qquad s,t\in\{-1,1\},
\qquad |h|,|k|\le5\beta.
\tag{5}
\]

The bound on the fields follows because each endpoint has at most five neighbors outside its matching partner. Write

\[
\mathbb E[s\mid t]=a+bt,
\qquad
b=\frac{\tanh(h+\beta)-\tanh(h-\beta)}2
\ge\beta v_\beta.
\tag{6}
\]

Also,

\[
\operatorname{Var}(t)
\ge\mathbb E\operatorname{Var}(t\mid s)
\ge v_\beta.
\tag{7}
\]

Therefore \(\operatorname{Cov}(s,t)=b\operatorname{Var}(t)\ge\beta v_\beta^2\). For two binary variables, the \(\ell^1\) distance between their joint law and the product of their marginals is exactly \(|\operatorname{Cov}(s,t)|\). Pinsker's inequality gives

\[
I(s;t)
\ge\frac12\operatorname{Cov}(s,t)^2
\ge c_\beta.
\tag{8}
\]

### Chain rule

Set \(L_0=L\setminus M_L\) and \(R_0=R\setminus M_R\). The information chain rule gives

\[
\begin{aligned}
I(\sigma_L;\sigma_R)
={}&I(\sigma_{L_0};\sigma_R)
+I(\sigma_{M_L};\sigma_{R_0}\mid\sigma_{L_0})\\
&+I(\sigma_{M_L};\sigma_{M_R}\mid\sigma_O)\\
\ge{}&I(\sigma_{M_L};\sigma_{M_R}\mid\sigma_O)
\ge m c_\beta.
\end{aligned}
\tag{9}
\]

The final inequality uses the conditional product of pair laws and (8). Thus the lower bound concerns actual mutual information, rather than relative entropy to a particular cut reference.

For an arbitrary record,

\[
\begin{aligned}
I(\sigma_L;\sigma_R\mid Y)
&=I(\sigma_L;\sigma_R)
+I(\sigma_L;Y\mid\sigma_R)-I(\sigma_L;Y)\\
&\ge I(\sigma_L;\sigma_R)-I(\sigma;Y).
\end{aligned}
\tag{10}
\]

This proves (2). If \(\gamma\) is the product standard normal law, the Gaussian channel satisfies

\[
I(\sigma;Y)
\le\mathbb E_\mu D\bigl(\mathcal L(Y\mid\sigma)\Vert\gamma\bigr)
=\frac12\sum_i s_i.
\tag{11}
\]

For the exact-pin record, \(I(\sigma;A,\sigma_A)=H(\sigma_A\mid A)\le(\log2)\mathbb E|A|\). This proves (3) and (4) without bounding the random fields of the posterior.

## Natural observation budget

Let \(a=N^{-1}\), and let \(p\) be the two-point decay exponent. On a fixed physical slab, the natural Gaussian precision and pin probability are of order \(\alpha N^{-(3-p)}\) per site. Consequently,

\[
\sum_i s_i=O(\alpha N^p),
\qquad
\mathbb E|A|=O(\alpha N^p).
\tag{12}
\]

For \(p<2\), (3) and (4) imply

\[
I_\mu(\sigma_L;\sigma_R\mid Y)=\Omega(N^2)
\tag{13}
\]

at every fixed \(\alpha\). The same conclusion holds for \(\alpha=\alpha_N\) satisfying \(\alpha_N=o(N^{2-p})\), including sufficiently slowly diverging strengths.

Conditional mutual information is exactly the expected relative entropy from the posterior to the product of its own left and right marginals. Thus (13) rules out a vanishing full-state product approximation even when the product reference is chosen optimally after seeing the record. Coarse graining can discard all of the interface contribution; (13) gives no lower bound for \(I(U_+;U_-\mid Y)\) when \(U_\pm\) are smooth macroscopic source observables supported away from the interface.

## Infinite Gibbs state

The actual-information bound also holds directly in any infinite-volume Gibbs state for the zero-field nearest-neighbor specification, including the critical state. Choose a finite window \(W=W_L\cup W_R\) containing the matching endpoints and all their nearest neighbors. Conditional on all remaining spins of \(W\), the matching pairs again have the independent laws (5). Indeed, the local DLR conditional law depends only on those already conditioned neighbors; integrating out the spins outside \(W\) does not change it. Consequently,

\[
I_\mu(\sigma_{W_L};\sigma_{W_R})\ge m c_\beta.
\tag{13a}
\]

The observations may lie anywhere, including outside \(W\). For any finite collection of observations, apply (10) to the two window configurations and use

\[
I(\sigma_W;Y)\le I(\sigma;Y),
\tag{13b}
\]

where \(\sigma\) now denotes the entire infinite configuration. The bounds (11) and (4) on this last information still apply: the observation channel only sees its selected coordinates. Therefore (3), (4), and (13) hold with \(L,R\) replaced by \(W_L,W_R\). Summable infinite Gaussian precision follows by increasing finite observation sets. No spin-flip symmetry of the infinite Gibbs state is required for these actual-information estimates. The cut-reference relative-entropy statement below is asserted only for the finite-box laws specified there.

## Typical observation record

An area-order lower bound holds with probability tending to one over the observation record when its budget is \(o(m)\). This strengthens the averaged assertion (13).

Allow both Gaussian observations with deterministic precisions \(s_i\) and an exact-pin set \(A\) chosen independently of the spins and the Gaussian noises. The Gaussian posterior field at an observed site is

\[
H_i=\sqrt{s_i}Y_i=s_i\sigma_i+\sqrt{s_i}Z_i.
\]

Mark a selected matching endpoint bad if it is pinned, if \(s_i>1\), or if \(|H_i|>1\). Let \(B(Y)\) count bad endpoints. Since \(\mathbb E H_i^2=s_i+s_i^2\), Markov's inequality gives

\[
\mathbb E B(Y)
\le 2\sum_{i\in M_L\cup M_R}s_i
+\mathbb E|A\cap(M_L\cup M_R)|.
\tag{13c}
\]

For a given record, retain only matching pairs with two good endpoints. There are at least \((m-B(Y))_+\) such pairs. After conditioning on all other window spins, their laws still factor, their coupling is \(\beta\), and their fields have absolute value at most \(5\beta+1\). The pair-information argument and the same chain rule therefore give the pointwise posterior bound

\[
J(Y):=I_{\mu(\cdot\mid Y)}(\sigma_{W_L};\sigma_{W_R})
\ge c_{\beta,1}(m-B(Y))_+,
\qquad
c_{\beta,1}=\frac{\beta^2}{2}\operatorname{sech}^8(6\beta+1).
\tag{13d}
\]

For every \(0<\eta<1\), the event \(J(Y)\ge c_{\beta,1}(1-\eta)m\) consequently has probability at least \(1-\mathbb E B(Y)/(\eta m)\). The sufficient condition here involves only observations at the selected endpoints. For bounded natural-precision profiles, their total precision and expected pin count are \(O(\alpha_N N^{p-1})\), so the probability tends to one whenever \(\alpha_N=o(N^{3-p})\). The finite-energy argument retains the actual posterior fields and pin colors; no uniform bound on all Gaussian observation values is assumed. This result has the same microscopic scope as (13).

## Total variation from a product law

The good matching pairs also yield a direct total-variation estimate. This uses affinity of probability laws rather than a converse to Pinsker's inequality. Set

\[
H=5\beta+1,
\qquad
d_\beta=\frac{\sinh\beta}{2e^{\beta+2H}},
\qquad
\rho_\beta=
\sqrt{\frac{1+\sqrt{1-4d_\beta^2}}2}<1.
\tag{13e}
\]

For every record covered by the previous section, write \(\pi_Y=\mu(\sigma_W\in\cdot\mid Y)\). Then, with total variation normalized to lie in \([0,1]\),

\[
\boxed{
\inf_{Q_L,Q_R}
\operatorname{TV}(\pi_Y,Q_L\otimes Q_R)
\ge 1-\rho_\beta^{(m-B(Y))_+}.
}
\tag{13f}
\]

The infimum includes arbitrary probability laws on the two window configurations, and these laws may depend on the record.

To prove this, consider a good conditional pair with law (5), now with \(|h|,|k|\le H\), and form the \(2\times2\) matrix \(M(s,t)=\sqrt{P_\beta^{h,k}(s,t)}\). Its Frobenius norm is one, while

\[
\det M=\frac{2\sinh\beta}{Z(\beta;h,k)}
\ge d_\beta,
\qquad
Z(\beta;h,k)\le4e^{\beta+2H}.
\]

The two squared singular values sum to one and have product \((\det M)^2\), so \(\|M\|_{\mathrm{op}}\le\rho_\beta\). For \(q\) independent conditional pairs, the square-root probability matrix is the tensor product of their matrices. If \(Q_X\otimes Q_Z\) is any product law across the left and right endpoint vectors, its affinity with that conditional pair law is therefore at most

\[
\operatorname{Aff}(P,Q_X\otimes Q_Z)
=\bigl(\sqrt{Q_X}\bigr)^{\mathsf T}
\left(\bigotimes_{j=1}^q M_j\right)\sqrt{Q_Z}
\le\rho_\beta^q.
\tag{13g}
\]

Here \(\operatorname{Aff}(P,Q)=\sum_x\sqrt{P(x)Q(x)}\), and the two vectors in (13g) have Euclidean norm one. No independence within either endpoint vector is required of the product reference.

Fix the record, retain its good pairs, and split their complement as \(O=(O_L,O_R)\). Under any full-window product reference \(Q_L\otimes Q_R\), the conditional law of the retained endpoints given \(O\) remains a product across the two sides. Conditional affinity is bounded by (13g), uniformly in every complement value with nonzero weight. Disintegration and Cauchy–Schwarz give

\[
\operatorname{Aff}(\pi_Y,Q_L\otimes Q_R)
\le\rho_\beta^q
\sum_o\sqrt{\pi_Y(O=o)Q(O=o)}
\le\rho_\beta^q.
\tag{13h}
\]

Complements with zero reference weight contribute zero. Since \(q\ge(m-B(Y))_+\) and \(\operatorname{TV}(P,Q)=1-\sum_x\min\{P(x),Q(x)\}\ge1-\operatorname{Aff}(P,Q)\), this proves (13f).

In particular, for \(0<\eta<1\),

\[
\mathbb P\!\left(
\inf_{Q_L,Q_R}\operatorname{TV}(\pi_Y,Q_L\otimes Q_R)
\ge1-\rho_\beta^{(1-\eta)m}\right)
\ge1-\frac{\mathbb E B(Y)}{\eta m}.
\tag{13i}
\]

Thus the infimum tends to one in probability whenever the matching-endpoint budget is \(o(m)\), in particular for bounded natural profiles with \(\alpha_N=o(N^{3-p})\). The conclusion applies to the native infinite Gibbs state through the same finite-window DLR argument. It concerns microscopic window laws; coarse source observables may discard this dependence.

## Comparison with a cut Gibbs law

Return to the finite-box zero-field law \(\mu\) with free boundary condition from the first section. Let \(\nu\) be obtained by deleting every bond crossing the interface. A separate, stronger constant is available for the prior relative entropy to this specific reference:

\[
D(\mu\Vert\nu)
\ge \frac{m\beta^2v_\beta}{2}.
\tag{14}
\]

Indeed, after conditioning on \(\sigma_O\), the \(\mu\) and \(\nu\) blocks have identical fields \(h,k\), and respective couplings \(\beta\) and zero. For

\[
f(t)=\log\sum_{s,u=\pm1}\exp(tsu+hs+ku),
\]

one has

\[
D(P_\beta^{h,k}\Vert P_0^{h,k})
=\int_0^\beta t f''(t)\,dt,
\qquad
f''(t)=\operatorname{Var}_t(su)
\ge v_\beta.
\tag{15}
\]

The variance bound follows by conditioning on \(u\), because \(|h+tu|\le6\beta\). Relative-entropy chain rule and conditional factorization prove (14).

For the same observation channel \(K\) applied to both priors, let \(P_Y=\mu K\) and \(Q_Y=\nu K\). Bayes' rule gives exactly

\[
\mathbb E_{Y\sim P_Y}
D\bigl(\mu(\cdot\mid Y)\Vert\nu(\cdot\mid Y)\bigr)
=D(\mu\Vert\nu)-D(P_Y\Vert Q_Y).
\tag{16}
\]

For the Gaussian channel, joint convexity and the independent coupling of \(\mu\) and \(\nu\) give

\[
D(P_Y\Vert Q_Y)
\le\frac12\sum_i s_i
\mathbb E_{\mu\otimes\nu}(\sigma_i-\tau_i)^2
=\sum_i s_i,
\tag{17}
\]

where the equality uses spin-flip symmetry of both zero-field priors. The bound \(2\sum_i s_i\) holds without this symmetry. For the exact-pin record, finite energy gives

\[
D(P_Y\Vert Q_Y)
\le\mathbb E|A|\log(1/q_\beta),
\qquad
q_\beta=(1+e^{12\beta})^{-1}.
\tag{18}
\]

To see (18), expose the selected spins in any deterministic order. Under \(\nu\), each next color has conditional probability at least \(q_\beta\), even after any previous colors have been exposed. Equations (14)–(18) give an area-order lower bound for the full posterior relative entropy to the cut Gibbs posterior at the natural budget.

## Conditional information of smooth sources

A separate general inequality translates a nonzero averaged posterior covariance into a quantitative lower bound on conditional mutual information. Let \(U,V\) have finite fourth moments, let \(Y\) be any record, and put

\[
r=\mathbb E\operatorname{Cov}(U,V\mid Y).
\]

Then

\[
\boxed{
I(U;V\mid Y)
\ge\frac{r^2}{4\sqrt{\mathbb E U^4\,\mathbb E V^4}}.
}
\tag{19}
\]

The assertion is immediate if the information is infinite; when the denominator is zero, \(r=0\) and only the trivial bound is needed. Otherwise let \(P=\mathcal L(U,V,Y)\) and \(Q=P_Y P_{U\mid Y}P_{V\mid Y}\). Then \(D(P\Vert Q)=I(U;V\mid Y)\) and \(\mathbb E_P UV-\mathbb E_Q UV=r\). Hellinger–Cauchy–Schwarz gives

\[
r^2
\le2D(P\Vert Q)
\left[\mathbb E_P(U^2V^2)+\mathbb E_Q(U^2V^2)\right]
\le4D(P\Vert Q)\sqrt{\mathbb E U^4\,\mathbb E V^4}.
\tag{20}
\]

The first step uses \(\int(\sqrt{dP}-\sqrt{dQ})^2\le D(P\Vert Q)\); the second uses Cauchy–Schwarz and conditional Jensen under \(Q\).

For nonnegative linear spin sources in the spin-flip symmetric zero-field ferromagnetic law, Lebowitz's inequality gives \(\mathbb E U^4\le3(\operatorname{Var}U)^2\), and similarly for \(V\). Hence

\[
I(U;V\mid Y)
\ge\frac{r^2}{12\operatorname{Var}U\operatorname{Var}V}.
\tag{21}
\]

Thus an established positive Gaussian-branch posterior covariance residual also yields a positive coarse conditional-information residual, with no separate entropy-convergence argument. A native upper bound forcing that coarse information to vanish would still be needed for a contradiction. The microscopic area bound (13) cannot provide such an upper bound.

Independent review: [pass](entropy-interface-review.md), covering (1)–(21), including the infinite-state, typical-record, and direct-affinity statements (13a)–(13i). The affinity strengthening received a fresh independent proof check.
