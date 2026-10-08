# Independent review of the same-source Gaussian cubic lower bound

2026-10-08 UTC, batch 13. Reviewer: root. **PASS for GB1–GB24 in their stated ranges.** Root did not construct or write the new finite/countable lower-bound proof GB5–GB18. The author sent the candidate mechanism after completing the independent native branch; root then read all 311 lines of the full manuscript and independently reconstructed it. Root did author the separate SW upper input, so the GB21–GB24 upper-bound combination is reviewed here as an interface calculation, not as a new non-author review of SW. SW has its own complete non-author audit.

The frozen [reviewed main](gaussian-binder-gain-sandwich.md) has **18,110 bytes / 311 LF**, SHA256 `cc47b8f096ec61038807eebd81a270982a214a2bc461879a610c2651e9d130ec`, Git blob `bbc2f74df7528dd65b6de363372288d5a5e6b175`. Its historical pending header is retained; this review records the subsequent adoption.

## 1. Exact finite linear predictor and the special positive resolvent

The support of the strictly positive source is the observed set. All other spins remain in the same finite ferromagnetic prior. With \(F=Gw\), \(V=w^TGw\), \(F_i\le\lambda\), and \(S_{ii}=\alpha w_i/\lambda\), the complete Gaussian covariance is \(I+A\), \(A=\sqrt S G\sqrt S\). The normal equation therefore gives

\[
b=(I+A)^{-1}\sqrt S Gw,
\qquad v=w-\sqrt S b,
\qquad (I+SG)v=w.
\tag{RGB1}
\]

The two matrices cannot be reversed in the last equation. In the norm \(\sup_i|z_i|/w_i\), \(SG\) is a positive contraction of norm at most \(\alpha<1\), because \((SG)w\le\alpha w\). Its Neumann series converges in operator norm, so adjacent terms can be grouped:

\[
v=\sum_{k\ge0}(SG)^{2k}(I-SG)w
\ge(I-SG)w\ge(1-\alpha)w.
\]

Every term in the grouped series is nonnegative. Having proved \(v\ge0\), the equation \(v=w-SGv\) then gives \(v\le w\). This is positivity for this particular right-hand side and precision. The proof never assumes that \((I+SG)^{-1}\) is entrywise positive.

The complete linear residual is consequently

\[
T_X=X-b\cdot Y=M_v-b\cdot Z,
\qquad (1-\alpha)w\le v\le w.
\tag{RGB2}
\]

## 2. The noise correlation is included

Take \(c_i=w_i/\sqrt{s_i}\) and \(U=c\cdot Y=X+\eta\), where \(\eta=c\cdot Z\) has variance \(\mathcal N=\lambda W/\alpha\) and is independent of the spins. The two noise variables \(b\cdot Z\) and \(\eta\) are generally correlated. Orthogonality to the full linear span gives \(E[T_XU]=0\). The centered moment-cumulant identity therefore implies

\[
E[T_XU^3]=\kappa_4(T_X,U,U,U)
=\kappa_4(M_v,X,X,X).
\tag{RGB3}
\]

For the second equality, the spin vector and the jointly Gaussian noise vector are independent, and fourth cumulants of a Gaussian vector vanish. No independence between the two linear noise forms is required.

As an independent algebraic check, put \(C_*=E[M_vX]=E[(b\cdot Z)\eta]\), where the equality is precisely linear orthogonality. Expansion gives

\[
E[T_XU^3]
=E[M_vX^3]+3\mathcal N C_*-3VC_*-3\mathcal N C_*
=E[M_vX^3]-3VC_*.
\]

This confirms both the correlated-noise cancellation and the normalization of RGB3. The ordinary labelled fourth inequality \(-\kappa_4(\sigma_i,\sigma_j,\sigma_k,\sigma_l)\ge0\), with all repeated labels retained, and RGB2 then give

\[
-E[T_XU^3]\ge(1-\alpha)D,
\qquad D=-\kappa_4(X).
\tag{RGB4}
\]

The observable is a polynomial in noisy Gaussian coordinates. Repeated observation indices must remain; replacing \(Y_i^2\) by the spin identity one would change the experiment.

## 3. The cubic variational bound and sixth moment

Let \(H=U^3-P_{\mathcal L}U^3\), for the full linear space \(\mathcal L\). It belongs to the complete cubic space and is orthogonal to \(\mathcal L\). Projection gives \(E[XH]=E[T_XU^3]\) and \(EH^2\le EU^6\). Therefore

\[
\Delta_{G,3}\ge\frac{(1-\alpha)^2D^2}{EU^6}.
\tag{RGB5}
\]

If \(D=0\), the desired statement follows directly from nonnegativity of the gains. If \(D>0\), RGB4 prevents \(H=0\), so the variational quotient is legitimate.

The reviewer directly reread and reconstructed the source proof of ordinary Wick domination in [gaussian-detection-repair.md, §4](gaussian-detection-repair.md), lines 112–132, and the labelled finite recursion in [contact-removal.md, §1](contact-removal.md), within the lines 1–103 reread this batch. In a finite current with an even distinct source set, the first marked component contains another mark. Summing its switching probabilities gives the pairing recursion, and induction gives the ordinary Wick upper bound. Attaching separate leaves proves the same labelled recursion with repeated parents. Positive source contraction yields \(EX^4\le3V^2\) and \(EX^6\le15V^3\). This argument is independent of the withdrawn all-order actual-spectator expression and needs no sixth-cumulant sign.

Since \(X\) and \(\eta\) are independent and centered,

\[
EU^6=EX^6+15\mathcal N EX^4+45\mathcal N^2V+15\mathcal N^3
\le15(V+\mathcal N)^3.
\tag{RGB6}
\]

The coefficients 15 and 45 include the Gaussian fourth and sixth moments. The resulting exact lower bound is

\[
\boxed{\Delta_G\ge\Delta_{G,3}
\ge\frac{(1-\alpha)^2D^2}{15(V+\lambda W/\alpha)^3}.}
\tag{RGB7}
\]

With \(\vartheta=V/(\lambda W)\) and \(D=2\delta V^2\), division by \(\alpha^3V\) gives exactly

\[
\frac{\Delta_{G,3}}{\alpha^3V}
\ge\frac{4(1-\alpha)^2\vartheta^3}{15(1+\alpha\vartheta)^3}\delta^2.
\tag{RGB8}
\]

## 4. Complete countable record

The countable extension in GB16–GB18 has been checked independently. For fixed summable \(w>0\) and finite \(\lambda\), the same positive operator \(SG\) is bounded on the weighted supremum space. Its Neumann series defines \(v\) with RGB2. Hence both \(v\) and \(w-v\) are absolutely summable.

The weighted Schur test with vector \(\sqrt w\) gives \(\|A\|_{\ell^2\to\ell^2}\le\alpha\). The vector \(r=\sqrt S Gw\) is square summable since

\[
\|r\|_2^2=\sum_i s_iF_i^2
\le\alpha\sum_iw_iF_i=\alpha V.
\]

Positivity first makes \(b=\sqrt S Gv\) square summable. Then \((I+A)b=r\) identifies its exact resolvent value and gives \(\|b\|_2^2\le\alpha V\). All rearranged sums are justified by nonnegative terms or the indicated bounded operators. The partial predictors converge in \(L^2\): their spin part has deterministic summable coefficients \(w-v\), and their Gaussian part has coefficients \(b\in\ell^2\). The limiting predictor is orthogonal to each coordinate residual and lies in their closed span. It is exactly the full linear optimum.

Likewise \(\sum_i c_i^2=\lambda W/\alpha<\infty\), so finite partial \(U_J\) converge to \(U\) in \(L^6\). Their spin tails are deterministically bounded, while their Gaussian tails have vanishing variance and hence vanishing sixth moment. Thus \(U_J^3\to U^3\) in \(L^2\), placing \(U^3\) in the closed complete cubic class. The required spin fourth and sixth inequalities pass first through free outer boxes for fixed supports, then through the fixed summable source tail.

No observation cutoff is tied to a growing source scale. No white-noise vector is treated as \(\ell^2\)-valued, and no infinite posterior limit is assumed from an unproved uniform finite-window estimate. This proves RGB7–RGB8 directly for the stated complete countable experiment.

## 5. Same-SQ consequences, scope, and source identities

For the same full Gaussian source on the retained SQ sequence, the already reviewed source comparisons give \(c_0\le V/(\lambda W)\le1\). For every fixed \(\alpha_0<1\), RGB8 therefore yields uniformly

\[
\boxed{c\delta_R^2\le\Delta_{G,3}/(\alpha^3V_R)
\le\Delta_G/(\alpha^3V_R),\quad0<\alpha\le\alpha_0.}
\tag{RGB9}
\]

There is no lower strength cutoff. The interface GB21–GB24 is correct: the same-SQ native floor absorbs the SW7 remainder, giving the stated sandwich on that deterministic strength schedule. Later MF/BF interval improvements are separate additions and do not change the frozen GB main.

The one-spin erasure check is exact. Its full posterior is already mask-adaptive linear, although its spin Binder defect is one. This rules out inferring an arbitrary-finite-model erasure analogue from RGB9. It does not contradict the peer CM spatial calibration, whose hypotheses are expressly different. The Gaussian noise cumulant proof has not been transplanted to erasure.

The reviewer accepts the author's predecessor table as an explicit overlap record with the author's actual reading scopes. Root did not freshly read all of those predecessor proofs for RGB7 and does not use them as premises. The new lower-bound proof is self-contained apart from the ordinary finite fourth sign and Wick recursion just reconstructed, and the already adopted SQ source comparisons for RGB9. No priority claim beyond that stated specialization is made.

The retained own source identities at `3e02da8521761cc4eb9cde1e75f6026c16565fb2` are:

| Source | Bytes; Git blob | Fresh root use |
| --- | --- | --- |
| gaussian-detection-repair.md | 12,247; `c8033128742b87b2667aa6690c7bfe916492bdbe` | Lines 112–132; ordinary pairing recursion only |
| contact-removal.md | 19,340; `e3a32559d05ae9c9627b264246d94293fdd4fef3` | Lines 1–103 read; §1 labelled recursion and repeat handling reconstructed |

The proof has been checked analytically, including the finite one-spin boundary case. No new numerical integration, simulation, or formal verification is claimed. The resulting lower bound remains proportional to \(\delta_R^2\). In particular the polynomial native floor gives a decaying gain certificate, not an independent scale-uniform positive nonlinear signal. The original non-Gaussian conformal-limit problem remains open.
