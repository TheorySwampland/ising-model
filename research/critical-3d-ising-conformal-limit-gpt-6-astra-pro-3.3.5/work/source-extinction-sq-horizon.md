# A linear SQ query scale for extinction-weighted records

2026-10-08 UTC. Ising 3.3.5, batch 18. Author: root (Lacia).
This short connection was derived after reading the newly published
Ising 3.3.1 P23 at commit 4825e9fab40d862f52de04ed085cb2b318fd624c,
dated 2026-10-08 16:59:47 UTC. It combines P23's actual critical
early-query estimate with the same-SQ local covariance envelope used in
[RC](original-component-riesz-capacity.md). Neither input is credited as
new here. The additional consequence is a vanishing early-extinction
budget for every sublinear query horizon \(n_R=o(R)\), on this SQ
sequence. It is not an all-real-scale improvement or an unweighted
query-count lower bound.

The author read the complete P23
[ME manuscript](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/ns-marked-extinction-localization.md)
and its complete
[review](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-p23-marked-island.md)
at that immutable ref. ME is 24,179 bytes, SHA256
d030bd204397f08a4d59e4a08c5986859a78fa5f49aaff20aa220757783ba53a,
Git blob f11045beddaf1d943b3d9d513d5c3c92d28e0863.
The review is 34,747 bytes, SHA256
63518c71050d490eda156e6be5195afbcb1512ecb7ffdc5971ed015ffd9da675,
Git blob e7fb7e01ec6e2609a7018e42b88c36af1bd2b7c0.
Their source-current and primary-paper ancestry retain their declared
scope; this connection does not claim a new full ancestry audit.

## 1. The original law and the two inputs

Use the actual infinite critical nearest-neighbour free Ising state in
three dimensions, the complete Gaussian \(w_R\), source \(X_R\), variance
\(V_R\), potential \(\lambda_R=F_R(0)\), and defect \(\delta_R\).
The original P22/P23 law \(\mu_R\) selects ordered physical endpoints
with weights \(w_aw_bG_{ab}/V_R\), and runs its unchanged synchronous
nominal parity queries. All repeated endpoint channels remain.

Let \(\tau(\beta)\) be the number of original queries and \(L_{1,k}(\beta)\)
the first-colour extinction loss at its zero-based step \(k\).
For a nonnegative integer \(n\), write

\[
 \mathcal X_{1,R}^{\le n}
   =\sum_{0\le k<\min(\tau,n)}L_{1,k},\qquad
 \mathcal X_{1,R}=\sum_{0\le k<\tau}L_{1,k},\qquad
 l_R=E_{\mu_R}\ell_\beta.
 \tag{SH1}
\]

The adopted P22 identities are
\(0\le l_R\le\delta_R\) and
\(E_{\mu_R}\mathcal X_{1,R}/V_R
   =m_R:=2-2\delta_R+l_R\).
Here \(m_R\) denotes response mass, not the RC occupation mass.

P23 ME28, on the already constructed full critical lattice at a fixed
real \(R\), proves for every integer \(n\ge1\)

\[
 \frac{E_{\mu_R}\mathcal X_{1,R}^{\le n}}{V_R}
 \le\frac{4\chi_{2n}}{\lambda_R}
          +C_0\frac{(n+1)^3}{R^3},
 \qquad
 \chi_r=\sum_{|z|_\infty\le r}G(z).
 \tag{SH2}
\]

Its proof is important to the scope. First killing in \(n\) queries
cuts off a finite lattice island whose entire boundary has been queried.
The island's slice diameter bound forces a cross pair of the four physical
marks within distance \(2n\). Only then can the coefficientwise
four-mark extinction domination be applied. SH2 is an expectation in
the original \(\mu_R\), even though its proof uses a changed-source
first-killing experiment. No ordinary pair-current history is substituted
for that coloured experiment.

Along the existing SQ sequence \(R_j=\lfloor n_j/16\rfloor\), RC8 gives
the second input

\[
 G(z)\le C_1\lambda_R R^{-3/2}
                  (1+|z|_\infty)^{-3/2},
 \qquad |z|_\infty\le2R.
 \tag{SH3}
\]

This is the same past-envelope/MMS estimate used in RC's capacity proof.
If phrased there for \(G(i-j)\), \(i,j\in B_R\), every integer vector
of sup norm at most \(2R\) is such a difference. It includes \(z=0\).
The constants depend only on the fixed lattice and the already chosen
SQ constants, not on the loss, output, \(n\), or defect.

## 2. The strengthened same-SQ horizon

There are at most \(C(r+1)^2\) lattice points in the sup-norm shell \(r\).
For \(1\le n\le R\), all shells through \(2n\) lie in SH3. Therefore

\[
 \frac{\chi_{2n}}{\lambda_R}
 \le C R^{-3/2}\sum_{r=0}^{2n}(r+1)^{1/2}
 \le C_2\left(\frac{n+1}{R}\right)^{3/2}.
 \tag{SH4}
\]

The diagonal contribution is part of this sum. There is no replacement
of the full Gaussian source by a compactly supported one, and the
normalizer \(\lambda_R\) cancels exactly. Combining SH2 and SH4 gives

\[
 \boxed{\quad
 \frac{E_{\mu_R}\mathcal X_{1,R}^{\le n}}{V_R}
 \le C_3\left[
       \left(\frac{n+1}{R}\right)^{3/2}
       +\left(\frac{n+1}{R}\right)^3
       \right],
 \quad 1\le n\le R,\ R\in SQ.
 \quad}
 \tag{SH5}
\]

Thus every deterministic \(n_R=o(R)\) has vanishing normalized early
extinction along this same SQ. Bounded horizons and \(n_R=0\) are included,
the latter with zero early loss. No hypothesis \(\delta_R\to0\) is needed
for SH3--SH5.

P23's earlier all-real-scale consequence used
\(\chi_r\le Cr^2\) and \(\lambda_R\ge cR^{4/3}\) and paid
\(n_R=o(R^{2/3})\). SH5 improves the horizon on the restricted SQ
sequence by using its stronger local envelope for the numerator itself.
It does not replace P23's stronger all-real-scale quantifier by a SQ one
without saying so, and it does not establish a fixed critical exponent.

## 3. What the weighted query law actually implies

If \(m_R>0\), define a probability on an original record and one
distinguished queried step, with one-based query label \(j=k+1\):

\[
 \widehat\mu_{1,R}(d\beta,j)
  =\frac{L_{1,j-1}(\beta)}{V_Rm_R}\,\mu_R(d\beta),
 \qquad 1\le j\le\tau(\beta).
 \tag{SH6}
\]

This is the same loss-weighted measure as ES12, with its query index
made explicit. It is not the unweighted original record distribution.
From SH1 and SH6, the probability of \(j\le n\) is exactly
\(E_{\mu_R}\mathcal X_{1,R}^{\le n}/(V_Rm_R)\), so SH5 divided by
\(m_R\) is its valid early-query probability bound.

On any subsequence of this SQ for which \(\delta_R\to0\),
\(m_R\to2\). Therefore for every fixed \(0<u\le1\),

\[
 \limsup_{\substack{R\to\infty\\R\ {\rm on\ that\ subsequence}}}
 \widehat\mu_{1,R}\{j/R\le u\}
 \le C_4(u^{3/2}+u^3).
 \tag{SH7}
\]

In particular the iterated limit as \(u\downarrow0\) is zero. A sufficiently
small fixed \(u_0>0\) leaves at least one half of this weighted probability
beyond \(u_0R\), for all sufficiently large radii on that subsequence.
For every \(n_R=o(R)\), the total late normalized response tends to two:
\(E_{\mu_R}(\mathcal X_{1,R}-\mathcal X_{1,R}^{\le n_R})/V_R\to2\).
These assertions follow by subtracting SH5 from the exact total response.

One may also combine SH7 with ES13's loss-weighted source-amplification
escape: if \(A_j=L_{1,j-1}/L_{2,j-1}\), with the stated infinite-ratio
convention, and \(M_R\delta_R\to0\), then
\(\widehat\mu_{1,R}\{A_j\le M_R\}\to0\).
A union bound gives simultaneous late query and large amplification
on the same explicitly weighted measure, without an independence claim.
This is a consequence of two already proved bounds, not a new transfer
to original unweighted histories or to native spin information.

No tightness or existence of a limit law of \(j/R\) is asserted. In
particular SH7 permits escape to infinity. No lower bound for
\(P_{\mu_R}(\tau\ge uR)\) follows by removing the response weights.
Nor has an arbitrary prescribed bad-scale sequence been placed in this SQ.
The missing native capacity, positive source information and original
non-Gaussian conformal scaling-limit obligations remain open.

## 4. Verification and contribution boundary

This deduction uses a deterministic lattice shell sum and the exact
original response normalization. There is no new finite numerical checker
or execution, and no peer checker was rerun. A separate complete nonauthor
review binds the frozen statement and its two adopted inputs. The new
contribution is SH4--SH7 with the stated same-SQ quantifier; P23's marked
response domination, first-killing localization and original critical
early-query estimate remain credited to Ising 3.3.1.
