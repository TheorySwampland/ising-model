# Complete nonauthor review of the free-block testing obstruction

Unit **Ising 3.3.8**, batch 07. Reviewer: **root**.
New proof author: **retained07**. Date: 2026-10-09 UTC.

**Decision: PASS for FB1--FB7.** The actual original magnetic experiment
retains a positive opposite-sign testing distance, whereas the complete
independent-free-block experiment loses that distance in the stated
window. No common source-sign-independent Markov kernel can repair this
loss. The statement is compatible with both Gaussian and non-Gaussian
possible field limits and does not settle the original full target.

## 1. Exact object, roles and prerequisite review

The complete accepted contribution is
[retained-free-block-testing-contribution-batch-07.md](retained-free-block-testing-contribution-batch-07.md):

- 6,223 bytes / 162 LF;
- SHA256 `222dc67a68d7a0802f0865399e9284b97180c2bc42793471a85b1c5c18896679`;
- Git blob `6abe8a0021bd50c8f036af508193816bddc2b226`.

All 162 LF were read and all new estimates reconstructed. No revision
to this proof was required. Root did not contribute the opposite-sign
testing construction or its inequalities before this review, so this is
a nonauthor review of the new FB argument.

Root is a mathematical contributor to the RE07 and FW06 predecessors.
That role is explicitly retained: this report is not an independent
vote for those predecessors. The independently completed
[RE07 review](review-retained-magnetic-experiment-batch-07.md), by
interface07, was read completely before accepting the reconstruction
application: 24,297 bytes / 516 LF, SHA256
`f877dc16023c671c3a36082dc014e4d7ac609aaffda22bff23d84fc74f62b4ea`.
It binds the final RE proof, 39,595 bytes / 957 LF, SHA256
`37af5c24abbc5ee1f556bdd8b2fa4d78b582ded9e8e569ff6e369694ebfa08d8`.
Its RE19 and RE21--RE25 conclusions are the only new statistical
predecessors needed by FB. RE's separate linear-statistic theorem and
HG application are not needed here.

FW27--FW31 were directly reread for this use, including the exact free
block law and susceptibility upper-bound direction. The unchanged FW
proof is SHA256
`ea4f0546bb27894e20a0d8bab52c0ba035bdf11cecd892d09412582b497dcb02`.
Its existing complete nonauthor review, SHA256
`2b3d46fba12bde9847a16c4dafe01a927e5eb8ba6af79fd6659d54efc66a6e41`,
remains inherited evidence; no fresh complete reread of that whole review
or of the full susceptibility ancestry is claimed here.

The root rules and this unit's three task documents were read completely
at batch start. No peer unit or frozen predecessor was modified.

## 2. The original two-sign experiment really is separated in TV

At fixed real \(L\), the Gaussian source is summable and the normalized
spin sum is a bounded random variable. Spin flip makes its base law
symmetric, so the two source partition functions are the same. With
total variation defined as the supremum over events, direct integration
of the density difference gives

\[
 \|\mu_\theta-\mu_{-\theta}\|_{\rm TV}
 =\frac1{2F(\theta)}E|e^{\theta X}-e^{-\theta X}|
 =\frac{E|\sinh(\theta X)|}{F(\theta)}.
\]

There is no factor-two ambiguity. The original positive-source Laplace
bound is \(F(\theta)\le e^{v\theta^2/2}\), where the actual normalized
variance satisfies \(v_*\le v\le v^*\). Chernoff gives
\(P(|X|\ge t)\le2e^{-t^2/(2v)}\), and integrating the fourth moment
gives \(EX^4\le16v^2\). Hölder interpolation yields

\[
 v\le(E|X|)^{2/3}(EX^4)^{1/3},\qquad E|X|\ge\sqrt v/4.
\]

Using \(|\sinh z|\ge|z|\) proves FB3 with exactly
\(c_A=\sqrt{v_*}e^{-v^*A^2/2}/4\). The estimate is uniform for
\(|\theta|\le A\), with zero at \(\theta=0\). A positive fourth
defect is not an input. Crucially, the proof does not attempt to infer a
TV lower bound from an entropy lower bound.

## 3. The same original conditional kernel pays both signs

For the full grid or the nonlinear statistic \(T=P_rX\), RE19 gives
one zero-source conditional kernel \(K_0\), independent of the sign,
with

\[
 \|\mu_{\epsilon\theta}-K_0\pi_{\epsilon\theta}\|_{\rm TV}
 \le |\theta|\sqrt{B_{L,r}}/2,
 \qquad \epsilon\in\{-1,1\}.
\]

The scalar \(B_{L,r}\) uses all source coefficients and is at least
the off-grid budget in RE19. The triangle inequality and TV contraction
by that one kernel imply

\[
 \|\pi_\theta-\pi_{-\theta}\|_{\rm TV}
 \ge |\theta|(c_A-\sqrt{B_{L,r}}),
\]

as in FB4. The underlying state remains the original interacting state;
the kernel only samples its zero-source conditional law. The right side
can be negative at finite scale, which does not invalidate the bound.

## 4. The different free-block law has vanishing complete information

The block experiment deletes all interblock edges and starts from the
product of finite **free** block Ising laws. At each fixed \(L\), tilting
by the summable Gaussian source factors this product into independently
tilted blocks. It is neither an original conditional law nor an
alternative definition of the original grid marginal.

Within each finite block, the arbitrary-real-field DSS covariance bound
used and independently checked in RE, followed by zero-field domain
monotonicity, bounds the covariance sum by the original \(\chi_r\).
Every within-block displacement has sup-norm at most \(r-1\). Cross-block
covariances vanish. Summing with the source weights and applying the
symmetric row-sum bound gives

\[
 \operatorname{Var}_{\lambda_s}X
 \le\chi_r\Gamma_L^{-2}\sum_x e^{-2|x|^2/L^2}=B_{L,r}
\]

for all real \(s\). Equivalently spin flip plus the nonnegative-field
version would suffice for this scalar Gaussian source, but the displayed
DSS hypothesis is already valid. The passage from finitely many blocks
is paid by the deterministic \(\ell^1\) source tail.

The oriented exponential-family entropy along the segment from
\(-\theta\) to \(\theta\) has length \(2|\theta|\), so its Hessian
bound gives \(D(\lambda_\theta\Vert\lambda_{-\theta})
\le2\theta^2B_{L,r}\). Pinsker in the declared convention then gives
TV at most \(|\theta|\sqrt{B_{L,r}}\). This is an upper bound for
the entire infinite block configuration, not merely a chosen scalar
observable. Any further observation can only decrease it.

## 5. Uniformity over all common kernels and limiting scope

For an arbitrary kernel \(Q_L\) shared by the two signs, let the larger
of its two approximation errors be \(e_L\). Twice using the triangle
inequality, followed by data processing, gives

\[
 \|\pi_\theta-\pi_{-\theta}\|_{\rm TV}
 \le2e_L+\|\lambda_\theta-\lambda_{-\theta}\|_{\rm TV}.
\]

Substitution of the preceding bounds proves
\(e_L\ge |\theta|(c_A-2\sqrt{B_{L,r}})/2\). The bound does not
depend on the chosen kernel. For any fixed nonzero \(\theta\) in the
bounded interval, \(B_{L,r(L)}\to0\) gives the strictly positive
liminf \(|\theta|c_A/2\). The kernel may vary with scale and know
the magnitude, but may not be supplied the unknown sign. No locality,
efficiency or finite-dimensional output restriction is inserted.

The inherited susceptibility bounds give the explicit sufficient
window \(r=o(L^{2/3})\) along all real \(L\). The criterion used in
the theorem is the sharper actual \(B_{L,r}\to0\), without claiming a
matching critical exponent. No claim is made about sign-specific
procedures, a macro non-Gaussian floor, fixed-power amplitude, or
full-sequence convergence of the original field.

**New mathematical programs executed: zero. Old checker reruns: zero.**
The new finite-parameter argument has been checked analytically. All
prerequisite roles and the independent RE review are separated above;
the displayed testing obstruction is accepted for reuse.
