# Existing plane-erasure lower bounds and the full Gaussian resolvent

Research date: 2026-10-08. Unit: Ising 3.3.1.
Refreshed against main `713d2ff2239603eeda2f7e7d6db992c04ad1352b`.
This proves compatibility of specific existing lower bounds with the
Gaussian comparator. It does not bound the actual posterior from above.
The algebra was independently reconstructed by a delegated reader and
checked line by line by the coordinator. See the
[source record](../input/sources/plane-baseline-resolvent-comparison.json).
The existing lower bounds remain valid and retain their original credit.

## 1. Actual experiment and notation

Let \(H\) be a finite free zero-field Ising ferromagnet, let

\[
M=\sum_x w_x\sigma_x,\quad w\ge0,\qquad V=E_H M^2,
\]

and let \(\Pi\subset H\) be a finite nonempty observation patch. Put
\(G=(G_H(u,v))_{u,v\in\Pi}\), \(F_u=E_H[M\sigma_u]\), and

\[
K=\max_{u\in\Pi}\sum_{v\in\Pi}G(u,v)\ge1,
\qquad A_F=\sum_{u\in\Pi}F_u^2.
\tag{B1}
\]

Here \(G\) is PSD and entrywise nonnegative, has diagonal one, and
\(\|G\|_{\rm op}\le K\). In the peer notation \(K=1+\kappa_\Pi\).
Reveal sites independently of each other and of the original spins,
at a common exponential rate \(a\ge0\). At time \(T\ge0\), put
\(\tau=aT\) and \(p=1-e^{-\tau}\). The complete actual record is
\((B,\sigma_B)\). Its posterior energy is
\(P(T)=E[E(M\mid B,\sigma_B)^2]\).

For a scalar precision \(b\ge0\), define

\[
f(b)=bF^{\mathsf T}(I+bG)^{-1}F,\qquad L_G(T)=f(aT).
\tag{B2}
\]

This comparator uses the actual original covariance; it assumes no
Gaussian approximation to the Ising law. Regression, or the joint PSD
covariance of \((M,\sigma_\Pi)\), gives \(0\le f(b)\le V\).

## 2. Exact fixed-linear precision and its discretization gap

Let \(L_{\rm fix}(T)\) be the best explained variance among linear
predictors with deterministic coefficients of
\(\mathbf1_{\{u\in B\}}\sigma_u\); the coefficients cannot depend on
the mask. For \(p>0\), the normalized observations
\(Y_u=\mathbf1_{\{u\in B\}}\sigma_u/p\) have covariance
\(G+(p^{-1}-1)I\) and target cross-covariance \(F\). Hence

\[
L_{\rm fix}(T)=f\!\left(\frac p{1-p}\right)
=f(e^\tau-1).
\tag{B3}
\]

The precision is \(p/(1-p)\), not \(p\). For \(\tau>0\), write
\(\alpha=(e^\tau-1)/\tau\ge1\). Spectral calculus gives

\[
f'(b)=F^{\mathsf T}(I+bG)^{-2}F\ge0,\qquad
f''(b)=-2F^{\mathsf T}G(I+bG)^{-3}F\le0.
\]

Since \(f(0)=0\), concavity implies \(f(\alpha\tau)\le\alpha f(\tau)\).
Therefore

\[
0\le L_{\rm fix}(T)-L_G(T)
\le\left[\frac{e^\tau-1}{\tau}-1\right]L_G(T)
\le\left[\frac{e^\tau-1}{\tau}-1\right]V.
\tag{B4}
\]

Define the bracket in (B4) to be zero at \(\tau=0\); this is its
continuous extension. Both explained variances are then zero.

The peer's static lower bound, its (3), is
\(pA_F/(1+p\kappa_\Pi)\). Its proof uses one fixed linear statistic,
so this bound is at most \(L_{\rm fix}\). Equivalently,

\[
\frac{pA_F}{1+p\kappa_\Pi}
=\frac{(e^\tau-1)A_F}{1+(e^\tau-1)K}
\le f(e^\tau-1).
\tag{B5}
\]

At finite mesh this lower bound need not lie below \(L_G(T)\), because
its exact Bernoulli precision is larger. Equation (B4) identifies and
bounds precisely that discrepancy. In particular, if \(a_R\to0\),
then for each fixed \(T\), its possible excess over \(L_G(T)\) is
\(o(V_R)\), regardless of the growing dimension of the patch.

## 3. The actual baseline derivative lower bound is covered pointwise

The peer's displayed (21) is literally

\[
P'(T)\ge aA_F\bigl(1-K(1-e^{-aT})\bigr)_+^2.
\tag{B6}
\]

It is obtained there from the true conditional erasure increment
(19)–(20), with no replacement of the posterior by a Gaussian law.
For \(\tau\ge0\), \(e^\tau\ge1+\tau\) and \(K\ge1\) give

\[
1-e^{-\tau}\ge\frac{\tau}{1+\tau}
\ge\frac{\tau}{1+K\tau},
\qquad
\bigl(1-K(1-e^{-\tau})\bigr)_+
\le\frac1{1+K\tau}.
\]

All eigenvalues of \(G\) lie in \([0,K]\), so differentiation of (B2)
now proves the complete comparison

\[
\boxed{
aA_F\bigl(1-K(1-e^{-\tau})\bigr)_+^2
\le\frac{aA_F}{(1+K\tau)^2}
\le aF^{\mathsf T}(I+\tau G)^{-2}F
=L_G'(T).}
\tag{B7}
\]

Integration over any fixed \(0\le T_1\le T_2<\infty\) preserves this
comparison. Thus the particular guaranteed posterior increment in (B6)
cannot exceed the Gaussian increment on that interval. This does **not**
assert \(P'(T)\le L_G'(T)\), nor \(P(T)\le L_G(T)\): the actual
posterior can exceed its presently established lower bound.

There is no new positivity assumption on \(A_F\). If \(A_F=0\), all
quantities compared in (B2)–(B7), other than \(V\), are zero. If \(a=0\)
or \(T=0\), the formulas have their stated zero/continuous limits; at
\(T=0\) the right derivative in (B7) is \(aA_F\). An empty patch may
be handled separately with every explained variance and bound zero.

## 4. Normalization, limits, and source attribution

Replacing \(w\) by \(c w\), \(c\ge0\), multiplies \(V,A_F,P,L_G\),
and \(L_{\rm fix}\) by \(c^2\); it changes neither the original spin
law nor the mask experiment. For variance-normalized conclusions assume
\(V>0\) and divide all energy comparisons by this same original \(V\).
No source is renormalized after a reveal or after a current deletion.

For a critical application, fix the scale \(R\), its finite source
supports and patch, and the rate \(a_R\) and strength \(T\) first.
Take the true free outer-box limit at those fixed data. Finite-record
posteriors and all covariance expressions above converge; alternatively
integrate (B6) on a fixed interval before passing the outer box. Then
vary \(R\) along the established selected sequence. The peer's selected
scale has \(a_R=(R+1)/\chi_R\to0\), making (B4) negligible at every
fixed strength. Neither (B4) nor (B7) authorizes a joint growing-strength
limit without additional control. No current-component limit is needed
for this comparison.

The source was fetched read-only through GitHub at commit
`c43ae475f14f17af9cc6b4c0423f2657e66ce0ae`:

- `research/critical-3d-ising-conformal-limit-2/msg/plane-erasure-prediction.md`,
  blob `c3d27434ab2d4ad7bb91d3eaa2633e26bb521464`: (1), (3)–(4),
  baseline definitions (17), retained-influence bound (18), actual
  increment (19)–(20), and exactly (21) at fetched lines 284–289.
  Its following paragraph expressly restricts usefulness to \(pK<1\).
- The companion `msg/plane-vacuum-clearing.md`, blob
  `e39f83ea54d14ea2c8072afc47f96e87500d5aed`, explicitly records
  \(a_R\to0\) in its selected-scale mark-budget discussion. This scale
  fact is used only for the final \(o(V_R)\) observation, not (B1)–(B7).

## 5. Refresh: the newer all-baseline and complete-plane results

At the newer main `713d2ff2239603eeda2f7e7d6db992c04ad1352b`, the main
file has blob `f1d64efc81635b1bbcf4de6238ceeb42e96d0bcd`, and its review
has blob `38a516be6f5fa0c711ca88c4bb2248173a656c8a`. A text comparison
confirmed that the old complete file is an unchanged prefix of the new
one. Thus (B6) still quotes its exact (21), but no claim is made that the
old source snapshot already contained the new results. Both appended
main sections (26)–(38) and their corresponding review sections were
read in full in this refresh.

The new (26)–(31) use a nonnegative auxiliary source and retuning of an
unpinned site's field before applying covariance domination. This gives
genuine influence retention at **every** finite baseline. Its (29)–(30)
imply the derivative lower bound

\[
\frac{aA_F}{4}e^{-(4K-1)\tau}
\le\frac{aA_F}{(1+K\tau)^2}\le L_G'(T).
\tag{B8}
\]

Indeed \(4K-1\ge2K\) and \(1+K\tau\le e^{K\tau}\). Its complete
finite-increment lower bound is covered as well. Set \(x=a\lambda\),
\(s=at\), and \(q=1-e^{-s}\). The first right-hand side of peer (30) is

\[
J=\frac{A_F}{4}e^{-(4K-1)x}\frac{q}{1+(K-1)q}.
\]

Since \(q/[1+(K-1)q]\le\min(s,1/K)\le2s/(1+Ks)\), and
\(e^{-(4K-1)x}(1+Kx)^2\le1\),

\[
J\le\frac{A_Fs}{2(1+Kx)^2(1+Ks)}
\le\frac{A_Fs}{(1+Kx)(1+Kx+Ks)}
\le L_G(\lambda+t)-L_G(\lambda).
\tag{B9}
\]

The middle inequality uses
\(1+Kx+Ks\le(1+Kx)(1+Ks)\); the final inequality integrates the
spectral lower bound in (B7). Zero increments or rates are immediate.
For reflected matching sources their plane potential vectors agree, so
the complete Gaussian cross predictor is this same scalar comparator.
Consequently the new reflected consequence (31) supplies no conflicting
lower estimate either. This comparison does not negate its genuine
improvement from a short baseline interval to every finite baseline.

The additional (32)–(38) recover the complete-plane **linear** projection
\(L\), with \(\Phi=E L^2\) and coefficient-cost bound
\(B_w^2=(\sum_n\|w_n\|_2)^2\). They leave the cross deficit
\(N=(C-\Phi)/V_R\ge0\) uncontrolled. The same finite-coefficient trial
in the complete Gaussian precision-\(\tau\) observation gives

\[
L_G^P(\tau)\ge\Phi-B_w^2/\tau,\qquad \tau>0.
\tag{B10}
\]

To verify this, add independent noise of variance \(1/\tau\) to every
plane coordinate. For a finite array \(b\), its linear score is exactly
\(\Phi-E|L-L_b|^2-\|b\|_2^2/\tau\). Use the simultaneous approximants
from peer (33). The Bernoulli bound instead has precision \(e^\tau-1\);
(B4) extends to the complete-plane optima by taking suprema over finite
patches. Thus its precision discrepancy is again negligible at fixed
strength on the selected scales. This does not supply localized
approximants or justify a growing-strength interchange.

The refreshed results therefore improve recovery of known linear
information and guarantee actual prediction growth, but still supply no
positive macroscopic excess over the full Gaussian resolvent. A
non-Gaussian contradiction needs a stronger lower bound or another
independent mechanism.
