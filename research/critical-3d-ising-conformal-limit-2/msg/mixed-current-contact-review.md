# Mixed-current contact review

Date: 2026-10-06. This is a fresh independent review of [mixed-current contact](mixed-current-contact.md), equations (1)–(20), including the final logarithmic denominator \(4\sqrt{B_H}\log(16A_H/A)\).

**Verdict: pass.** The component-sign law, mixed cubic bound, Gaussian bilinear comparison, rooted exponential estimate, and actual conditional Bernoulli attachment bounds are valid. The proof retains the deleted-domain correlation \(G_D\). It proves neither the pointwise mixed triangle inequality nor a positive critical native-meeting probability.

## Domain and sign law

Fix the finite graph and induced subgraph in the note. The relevant components use only edges of \(D\), even though the second current is sampled on all of \(H\). Conditional on the total link configuration, a simultaneous change of the two color boundaries by \(L\subseteq D\) is possible exactly when each restricted component has even \(L\)-parity.

This is a common-domain switch: the recolored paths lie in \(D\), and every link outside \(D\) keeps its second color. On the side with first-current boundary \(L\), the parity condition is automatic, since each first-current component has an even number of its source vertices. Thus the unnormalized identity (5) is valid without conditioning away second-current excursions outside \(D\).

Independent fair component signs have conditional \(L\)-moment equal to that parity indicator. Dividing the switching identity by the two sourceless partition functions gives

\[
 \mathbb E q_L=G_D(L)G_H(L).
\]

These are the full Fourier coefficients of a finite sign field, so they prove the asserted equality in law with the product of independent \(D\)- and \(H\)-Ising fields. This identifies the sign field; it does not identify the restricted current components with components of a spin-product configuration.

Odd \(L\) gives zero on both sides. Repeated physical labels reduce by symmetric difference. In particular, \(u=x\) gives probability one rather than a missing diagonal term. Isolated vertices and zero edge couplings satisfy the same argument. Equation (6), including \(\mathbb EZ=A\), follows.

## Wick input and cubic estimate

The finite ferromagnetic Wick upper bound needed here does not require an infinite-volume or critical assumption. For a set of distinct even source labels containing a chosen root, that root must connect to another source in a current with these sources. A union bound over that other source, followed by switching with an independent sourceless current, gives

\[
 G_U(x_1,\ldots,x_{2n})
 \le
 \sum_{j=2}^{2n}G_U(x_1,x_j)
 G_U(x_2,\ldots,\widehat{x_j},\ldots,x_{2n}).
\]

Iteration gives the sum over pairings. If labels repeat, remove an equal pair and apply induction; the Wick sum contains the pairing of that equal pair, whose covariance factor is one, and every other term is nonnegative. This proves the version with repeated labels used throughout the note.

With nonnegative component masses \(z_K\), independent component signs give exactly

\[
 \mathbb E_{\rm sign}[q_uX^3]
 =Z^3+3Z\sum_{K\ne K_u}z_K^2.
\]

After applying the sign law, separate Wick bounds in the two replicas produce nine pairing products. The three equal-pairing products contribute \(3AB\); relabeling the three query indices shows that the six unequal-pairing products contribute \(6C\). This verifies the first bound in (8), including all coincident query indices.

Replacing \(G_D\) by \(G_H\) is an upper bound only. Each equal-pairing contribution is \(A_HB_H\). For each unequal-pairing contribution, weighted Cauchy–Schwarz gives

\[
 \sum_z h_z
 \left(\sum_xh_xG_H(u,x)G_H(x,z)\right)^2
 \le A_HB_H.
\]

Thus \(\mathbb EZ^3\le9A_HB_H\). The inequality \(\mathbb EZ^2\le\sqrt{\mathbb EZ\,\mathbb EZ^3}\) is Cauchy–Schwarz applied to \(Z^{1/2}\) and \(Z^{3/2}\), and proves the remaining parts of (8). The separate bound \(\mathbb EZ^2\le B\) uses the valid inclusion that two root-component vertices connect to each other inside \(D\), followed by the exact mixed pair identity.

## Unrooted exponential comparison

The nonnegative weights permit termwise comparison of each even spin-product moment with the corresponding bilinear Gaussian moment. Both odd moment sequences vanish. For independent centered Gaussian vectors with covariances \(G_D\) and \(G_H|_{D\times D}\), conditioning on one vector and integrating the other gives

\[
 \mathbb E\exp\left(t\sum_xh_xg_{D,x}g_{H,x}\right)
 =\det(I-t^2M_DM_H)^{-1/2}.
\]

The nonzero eigenvalues of \(M_DM_H\) are nonnegative, and their sum is \(B\). Hence \(t^2B<1\) suffices for the Gaussian integral and for the determinant comparison in (13). The elementary product bound is

\[
 \prod_i(1-t^2\lambda_i)
 \ge1-t^2\sum_i\lambda_i=1-t^2B.
\]

Finally, conditioning on the components yields \(\mathbb E_{\rm sign}e^{tX}=\prod_K\cosh(tz_K)\ge\cosh(tZ)\ge e^{tZ}/2\). This proves every assertion in (13). No external-field Ising comparison or mixed connectivity monotonicity is involved.

## Rooted moment and tail

For each \(m\ge0\), the conditional expansion of \(q_uX^{2m+1}\) contains \(Z^{2m+1}\), and every surviving term is nonnegative. There are \(((2m+1)!!)^2\) pairs of Wick pairings after the two replica bounds.

For clarity, the weighted Cauchy–Schwarz step in (14) can be written explicitly. Let \(P\) and \(Q\) be two pairings of the root label and \(2m+1\) independently summed query labels, and let \(f_P\) denote the product of the full-domain correlations in \(P\). With weight \(w=\prod_{j=1}^{2m+1}h_{x_j}\),

\[
 \sum_{\boldsymbol x}w f_Pf_Q
 \le
 \left(\sum_{\boldsymbol x}w f_P^2\right)^{1/2}
 \left(\sum_{\boldsymbol x}w f_Q^2\right)^{1/2}
 =A_HB_H^m.
\]

Each squared pairing factors into one root pair and \(m\) disjoint query pairs. Repeated physical vertices are already included in these unrestricted finite sums. This verifies (14) coefficientwise.

The generating-series identity

\[
 \sum_{m\ge0}
 \frac{((2m+1)!!)^2}{(2m+1)!}s^m
 =(1-s)^{-3/2}
\]

proves the first estimate in (15). Termwise differentiation of this coefficientwise majorant proves the second estimate. It would not be valid to infer a derivative bound merely by differentiating an inequality between two scalar functions; the stronger coefficientwise argument is present here.

Set \(b=\sqrt{B_H}\), \(k=A_H/A\ge1\), and \(t=1/(2b)\). The coefficient in the derivative bound is

\[
 \frac{1+2(1/4)}{(1-1/4)^{5/2}}
 =\frac{16}{3\sqrt3}<4.
\]

For \(R=2b\log(16k)\), monotonicity of \(\cosh\) and \(\cosh s\ge e^s/2\) imply

\[
 \mathbb E[Z1_{\{Z>R\}}]
 \le
 \frac{\mathbb E[Z\cosh(tZ)]}{\cosh(tR)}
 \le8A_He^{-tR}=A/2.
\]

Consequently \(A\le R\mathbb P(Z>0)+A/2\), which gives precisely (16). The conventions for \(A=0\) and \(h=0\) avoid undefined logarithms and zero quotients. Nonzero \(h\) ensures \(B_H>0\) by its diagonal.

## Conditional native attachment

The application uses the exact exterior factorization established in [native decoration and capacity](native-decoration-capacity.md) and checked in its [independent review](native-decoration-capacity-review.md). The selected first-current crossing edges are distinct, have independent even Poisson counts, and are independent of the restricted exterior component. Their positive-support indicators therefore have the stated Bernoulli parameter \(p_0=1-\operatorname{sech}\beta\).

For deterministic \(h\) given the native record, the diagonal and off-diagonal Bernoulli expectations give exactly

\[
 \mathbb EY=p_0A,\qquad
 \mathbb EY^2=p_0(1-p_0)d+p_0^2\mathbb EZ^2.
\]

The off-diagonal pair-connectivity estimate bounds the latter second moment by \(R_0=p_0d+p_0^2(B-\sum_xh_x^2)\). The cubic estimate gives the alternative \(R_3\). Moreover, \(d\le\sum_xh_x^2\) and the off-diagonal part of \(B\) is nonnegative, so \(R_0\le p_0B\). The minimum in (18) and the second-moment lower bound (19) are therefore valid and retain the earlier capacity estimate.

On \(Z>0\), choose one visited vertex in \(\{h>0\}\) by a deterministic rule. Its selected crossing edge is positive with conditional probability \(p_0\), independently of the exterior sample. Thus attachment has probability at least \(p_0\mathbb P(Z>0)\), which proves (20). This argument imposes no upper bound on the nonnegative weights \(h_x\). Optimization over weights fixed given the native record is legitimate; adapting them to the exterior sample would not be.

## Scope

The complete finite proof passes, including its exact domain, repetition, zero-weight, and Bernoulli diagonal conventions. The estimates control fluctuations and contact in the actual conditional exterior experiment. Their numerator \(A=\sum_xh_xG_D(u,x)G_H(u,x)\) still measures the effect of deletion, and the logarithmic estimate retains the ratio \(A_H/A\).

No lower comparison between \(G_D\) and \(G_H\), pointwise mixed triangle bound, positive critical native-meeting probability, or Gaussian exclusion follows from this review. No simulation or finite enumeration is used as proof.
