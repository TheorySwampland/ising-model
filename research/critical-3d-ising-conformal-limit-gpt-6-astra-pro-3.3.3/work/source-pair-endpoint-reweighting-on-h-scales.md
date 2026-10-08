# Weak-L2 endpoint reweighting of the original source pairs

2026-10-08 UTC. Ising 3.3.3 continuation; new author manuscript, pending complete nonauthor review. Authors/contributions: root supplied the endpoint near-pair counting, outer-region moment, and fixed-product Gamma-domination route; new_unit_intake verified that route and wrote this complete continuation, including the bounded-observable cutoff calculation and hidden-record tail argument. This author work began after the independent PR v1 review was completed and frozen. It neither changes that manuscript/review nor retroactively makes its reviewer an author of PR v1.

The reciprocal likelihood \(r_R=d\pi_R/d\nu_R\) from PR has a uniform weak-\(L^2\) bound on the same H-envelope scale family. Consequently replacing the original pair prior by two independent original endpoint marginals, while keeping the conditional experiment identical, loses at most a square root in the reverse event or bounded-mean comparison. For a fixed number \(m\) of independent pair priors the same argument gives the explicitly stated logarithmic loss. No different source-pairing kernels are compared and no positive mean capacity is established.

## 1. Unchanged source, priors and adopted estimates

Take exactly PR's actual critical nearest-neighbor cubic free Ising state, full Gaussian source

\[
w_R(a)=e^{-|a|_2^2/(2R^2)},\quad
F_R=Gw_R,\quad \lambda_R=F_R(0),\quad
V_R=\sum_a w_R(a)F_R(a),\quad R\ge1,
\]
\[
\pi_R(a,b)=\frac{w_R(a)w_R(b)G(a-b)}{V_R},
\qquad \rho_R(a)=\frac{w_R(a)F_R(a)}{V_R},
\qquad \nu_R=\rho_R\otimes\rho_R,
\qquad r_R=\frac{d\pi_R}{d\nu_R}
=\frac{V_RG(a-b)}{F_R(a)F_R(b)}.
\tag{PRW1}
\]

Every ordered pair and every repeated physical mark is retained. The probabilities and densities are strictly positive at every pair. The auxiliary prior \(\nu_R\) is the product of the actual original marginal, not a bare Gaussian prior. Original deterministic quantities \(G,F_R,V_R\) are not recomputed after changing the sampling prior.

The same family \(\mathcal H\subset[1,\infty)\) satisfies, with one fixed \(A\),

\[
G(z)\le
\begin{cases}
A\lambda_RR^{-3/2}(1+|z|_\infty)^{-3/2},&|z|_\infty\le R,\\
A\lambda_RR^{-3},&|z|_\infty>R.
\end{cases}
\tag{PRW-H}
\]

P25 and PR specify which existing H/SQ lists meet this antecedent. No arbitrary real scale or new Gaussianizing subsequence is added. All constants below may depend on the fixed model and this fixed envelope; those indexed by \(m\) may also depend on that fixed positive integer.

Adopt PR4 and PR8:

\[
\rho_R(a)\le C R^{-3}e^{-|a|_2^2/(2R^2)},
\tag{PRW2}
\]
\[
r_R(a,b)\le C
 e^{C(|a|_1+|b|_1)/R}
\left[1+\left(\frac{R}{1+|a-b|_\infty}\right)^{3/2}\right].
\tag{PRW3}
\]

PRW2 holds at all real \(R\ge1\); PRW3 uses PRW-H. The latter rests on P25's original-lattice exponential covariance lower bound and PR7's full-space lower row envelope. Those inputs are retained with their original scope; no deleted graph is substituted.

PR already proves \(E_{\nu_R}r_R^q\le C_q\) for each \(1\le q<2\) and the upper bound \(E_{\nu_R}r_R^2\le C(1+\log(2+R))\). The new estimate below concerns a weak endpoint norm. It does not prove a uniformly bounded strong second moment, actual second-moment divergence or optimality.

## 2. Uniform weak-L2 tail for one original pair

**Theorem PRW-A.** There is one \(A_2\ge1\) such that for every \(R\in\mathcal H\) and every \(s>0\),

\[
\boxed{\qquad
\nu_R\{r_R>s\}\le \min\{1,A_2s^{-2}\}.
\qquad}
\tag{PRW4}
\]

In particular \(\sup_{R\in\mathcal H}\sup_{s>0}s^2\nu_R\{r_R>s\}\) is finite. The measure in this assertion is the auxiliary prior \(\nu_R\), exactly the denominator law of \(r_R\).

**Near-pair part.** Put \(d=|a-b|_\infty\le R\). Then
\(|b|_1\le |a|_1+3R\). Also \(R/(1+d)\ge R/(1+R)\ge1/2\), so the term one in PRW3 can be absorbed into its other term. There are fixed \(B,D>0\) such that

\[
r_R(a,b)\le B e^{D|a|_1/R}
          \left(\frac{R}{1+d}\right)^{3/2}
\qquad(d\le R).
\tag{PRW5}
\]

For a fixed \(a\), \(r_R(a,b)>s\) in this region forces

\[
1+d<L_a,\qquad
L_a=R\left(\frac{B e^{D|a|_1/R}}s\right)^{2/3}.
\tag{PRW6}
\]

If \(L_a<1\), there is no such lattice point. The same is true at \(L_a=1\), because the inequality is strict. For \(L_a\ge1\), the total number of possible \(b\), even before imposing \(d\le R\), is at most \(C L_a^3\). Indeed every coordinate lies in an interval centered at \(a\) of length at most \(2L_a\), and \((2L_a+1)^3\le27L_a^3\).

Use PRW2 for \(\rho_R(a)\) and the bound \(\rho_R(b)\le CR^{-3}\) for each counted \(b\). Including the empty case by the same nonnegative upper bound yields

\[
\begin{aligned}
\nu_R\{r_R>s,\ |a-b|_\infty\le R\}
&\le C R^{-6}\sum_a e^{-|a|_2^2/(2R^2)}L_a^3\\
&\le C s^{-2}R^{-3}
 \sum_a e^{-|a|_2^2/(2R^2)+2D|a|_1/R}
\le C s^{-2}.
\end{aligned}
\tag{PRW7}
\]

The last inequality follows by absorbing the linear exponent into half the Gaussian exponent, then summing the remaining Gaussian, uniformly for all real \(R\ge1\). This argument keeps the diagonal \(a=b\) and the possible range \(L_a<1\). It does not approximate a lattice ball by a positive-volume continuum ball below lattice scale. Discarding only the \(b\)-Gaussian upper factor in a bound does not truncate the source.

**Far-pair part.** If \(d>R\), the bracket in PRW3 is at most two. The complete Gaussian product upper bound therefore gives

\[
E_{\nu_R}\!\left[r_R^2\mathbf1_{\{d>R\}}\right]
\le C R^{-6}\sum_{a,b}
 e^{-(|a|_2^2+|b|_2^2)/(2R^2)
       +2C(|a|_1+|b|_1)/R}
\le C.
\tag{PRW8}
\]

Markov's inequality pays its contribution to \(\nu_R\{r_R>s\}\) by \(Cs^{-2}\). Add PRW7 and PRW8 and enlarge the fixed constant to at least one; the probability bound by one gives PRW4 for every \(s>0\). \(\square\)

This is a tail estimate for the actual full-Gaussian pair law on the specified scale family, not a bound for a selected macroscopic endpoint sector.

## 3. One-pair square-root comparison on complete records

Let \(K_R(a,b;d\omega)\) be any common probability kernel for the complete experiment conditional on the physical marks. Define exactly as in PR

\[
\mathbb P_R=\pi_R K_R,\qquad
\widetilde{\mathbb P}_R=\nu_R K_R.
\tag{PRW9}
\]

The marked-record density \(d\mathbb P_R/d\widetilde{\mathbb P}_R\) is \(r_R(a,b)\); its tail under the auxiliary marked law is exactly PRW4 because every conditional kernel has mass one.

For every common measurable \(0\le U\le1\), put
\(\epsilon=\widetilde E_R U\). Nonnegative layer cake gives

\[
E_RU=\widetilde E_R[r_RU]
=\int_0^\infty \widetilde E_R[U\mathbf1_{\{r_R>s\}}]\,ds
\le\int_0^\infty \min\{\epsilon,A_2s^{-2}\}\,ds
=2\sqrt{A_2}\sqrt{\epsilon}
\tag{PRW10}
\]

when \(0<\epsilon\le1\), splitting at \(s=\sqrt{A_2/\epsilon}\). If \(\epsilon=0\), \(U=0\) auxiliary-almost surely and absolute continuity gives \(E_RU=0\); no infinite cutoff needs to be evaluated. Thus

\[
\boxed{\qquad
E_RU\le\min\{1,2\sqrt{A_2}\sqrt{\widetilde E_RU}\}.
\qquad}
\tag{PRW11}
\]

In particular \( \mathbb P_R(E)\le
2\sqrt{A_2}\sqrt{\widetilde{\mathbb P}_R(E)}\) for every complete-record event \(E\), including an event depending on a later current history. Only the initial sampling prior changes; the conditional current experiment is identical.

The forward bounds from P25/PR are still available: for every fixed \(p>1\),
\(\widetilde E_RU\le C_p(E_RU)^{1-1/p}\).
PRW11 improves the reverse exponent to its weak endpoint. It does not preserve an asserted linear \(O(\delta_R)\) rate, and it does not establish positivity of either mean without another input.

## 4. Fixed products of source-pair priors

Fix a positive integer \(m\). Replace the initial priors by \(\pi_R^{\otimes m}\) and \(\nu_R^{\otimes m}\), allowing any common probability kernel \(K_{R,m}\) conditional on all \(2m\) physical marks. Denote the resulting laws by \(\mathbb P_{R,m}=\pi_R^{\otimes m}K_{R,m}\) and \(\widetilde{\mathbb P}_{R,m}=\nu_R^{\otimes m}K_{R,m}\). Set

\[
\mathcal R_{R,m}=\prod_{j=1}^m r_R(a_j,b_j).
\tag{PRW12}
\]

This is the marked-record RN density in the reverse direction. Its factors are independent under the auxiliary *prior*. Conditional experiments need not be independent once the marks are given. Coincident physical labels across different pairs are not removed.

For \(Y_j=\log\max\{1,r_R(a_j,b_j)\}\), PRW4 gives, for \(y\ge0\),

\[
\Pr(Y_j>y)\le\min\{1,A_2e^{-2y}\}.
\tag{PRW13}
\]

Put \(a_2=\tfrac12\log A_2\ge0\). The right side is the tail of \(a_2+Z_j\), where \(Z_j\) is exponential of rate two. Consequently \(Y_j\) is stochastically dominated by \(a_2+Z_j\). Since the \(Y_j\) are independent, their sum is dominated by \(ma_2+\sum_{j=1}^mZ_j\) with independent \(Z_j\). One justification uses independent uniform quantile couplings for these scalar distributions. This is a probability bound on the independent prior factors, not a coupling claim for the current geometries.

For \(s\ge1\), the event \(\mathcal R_{R,m}>s\) implies \(\sum_jY_j>\log s\). If \(\log s>ma_2\), the exact Gamma tail gives

\[
\Pr\{\mathcal R_{R,m}>s\}
\le A_2^m s^{-2}
 \sum_{j=0}^{m-1}\frac{[2(\log s-ma_2)]^j}{j!}
\le D_m s^{-2}(1+\log s)^{m-1}.
\tag{PRW14}
\]

For \(1\le s\le e^{ma_2}\), the probability bound one is paid by \(A_2^m s^{-2}\). For \(0<s<1\), the bound one suffices again. For example one may take
\(D_m=A_2^m\sum_{j=0}^{m-1}2^j/j!\), so altogether

\[
\boxed{\qquad
\widetilde{\mathbb P}_{R,m}\{\mathcal R_{R,m}>s\}
\le \min\{1,D_m s^{-2}(1+\log_+s)^{m-1}\},
\qquad s>0.
\qquad}
\tag{PRW15}
\]

Here \(\log_+s=\max\{0,\log s\}\). The tail equals its prior tail before applying a common kernel. No assertion uniform in growing \(m\), no sharp lower-tail example, and no optimality of the logarithmic exponent is made.

## 5. Product event and bounded-mean comparison

Write \(k=m-1\). For every \(S\ge1\), integration by parts gives

\[
\begin{aligned}
\int_S^\infty s^{-2}(1+\log s)^k\,ds
&=S^{-1}\sum_{j=0}^k
 \frac{k!}{(k-j)!}(1+\log S)^{k-j}\\
&\le B_k S^{-1}(1+\log S)^k,
\end{aligned}
\tag{PRW16}
\]

where \(B_k=\sum_{j=0}^k k!/(k-j)!\), including \(B_0=1\).

For any common \(0\le U\le1\), let
\(\epsilon=\widetilde E_{R,m}U\in(0,1]\), \(t=\log(1/\epsilon)\), and choose

\[
S=\epsilon^{-1/2}(1+t)^{k/2}\ge1.
\tag{PRW17}
\]

The same layer-cake estimate used in PRW10, now with PRW15, gives

\[
E_{R,m}U
\le \epsilon S+
D_mB_kS^{-1}(1+\log S)^k.
\]

Since \(\log S=t/2+(k/2)\log(1+t)\), the elementary bound
\(1+\log S\le(k+1)(1+t)\) is valid for every \(k\ge0,t\ge0\). Substitution proves, for a fixed \(C_m\),

\[
\boxed{\qquad
E_{R,m}U\le
\min\!\left\{1,\,
C_m\sqrt{\epsilon}
 [1+\log(1/\epsilon)]^{(m-1)/2}\right\}.
\qquad}
\tag{PRW18}
\]

For \(\epsilon=0\), define the right side as zero and use absolute continuity as before. Its displayed expression tends to zero as \(\epsilon\downarrow0\). At \(\epsilon=1\), the separate bound one covers the endpoint. Taking \(U=\mathbf1_E\) is the event comparison.

This proof does not apply Jensen to the function
\(\sqrt{\epsilon}[1+\log(1/\epsilon)]^{(m-1)/2}\), which need not have the required concavity on the whole interval. The integral estimate directly handles every bounded observable. For \(m=1\) the sharper constant in PRW11 is available.

Thus the fixed-product reverse comparison still transfers vanishing bounded means to vanishing means, with the stated power/logarithm. Combined with the already proved forward comparison it retains mutual contiguity on every sequence in the same scale family. It supplies no missing positive mean by itself.

## 6. Hidden records and conditional densities

If marks or other variables are forgotten through a common measurable observation \(Y\), event and bounded-mean bounds above pass immediately by testing their pullbacks on the complete record. Their constants need not change for that use.

The numerical hidden reverse density is

\[
\overline{\mathcal R}(Y)
=E_{\widetilde{\mathbb P}_{R,m}}
       [\mathcal R_{R,m}\mid Y],
\tag{PRW19}
\]

in the usual RN/conditional-expectation sense. It is not asserted to equal the unobserved product density.

For one pair, the event bound alone controls its weak endpoint tail with an explicit possible loss in the constant. If
\(e=\widetilde{\mathbb P}_R\{\bar r>s\}>0\), then

\[
se<
E_{\widetilde{\mathbb P}_R}
[\bar r\mathbf1_{\{\bar r>s\}}]
=\mathbb P_R\{\bar r>s\}
\le2\sqrt{A_2}\sqrt e.
\]

Therefore

\[
\widetilde{\mathbb P}_R\{\bar r>s\}
\le \min\{1,4A_2s^{-2}\}.
\tag{PRW20}
\]

The case \(e=0\) is immediate. This is not a claim that conditional expectation contracts the weak-\(L^2\) quasi-norm with constant one.

For the fixed-product version a direct truncation avoids inverting a logarithmic event bound. For \(s\ge2\), decompose the density at \(L=s/2\). The conditional expectation of its part at or below \(L\) is at most \(L\). Consequently Markov gives

\[
\begin{aligned}
\widetilde{\mathbb P}_{R,m}\{\overline{\mathcal R}>s\}
&\le \frac2s
 E_{\widetilde{\mathbb P}_{R,m}}
 [\mathcal R_{R,m}\mathbf1_{\{\mathcal R_{R,m}>s/2\}}]\\
&\le C_m s^{-2}(1+\log s)^{m-1}.
\end{aligned}
\tag{PRW21}
\]

The last step uses
\(E[\mathcal R\mathbf1_{\{\mathcal R>L\}}]
=L\Pr(\mathcal R>L)+\int_L^\infty\Pr(\mathcal R>u)\,du\),
PRW15 and PRW16. For \(0<s<2\), enlarge the constant and use the bound one. Thus the product tail form also persists on hidden observations, with an explicitly allowed constant change. No nonexistent strong \(L^2\) bound is invoked.

## 7. Actual-law limits, author roles and remaining gap

All kernel comparisons operate directly on the actual fixed-source critical kernels already adopted by PR. For a fixed \(R\), both priors are countable probabilities and their finite source cutoffs have vanishing omitted mass. In particular PRW2 controls each marginal tail of the independent prior. The established order, when starting from finite boxes, remains fixed physical marks, free outer exhaustion, then full source mixing at the fixed scale. The new counting and Gaussian sums apply only after the actual infinite-state \(G,F,V\) and priors have been restored. No uniform-in-source whole-current convergence, infinite partition function, or interchange of the growing-\(R\) limit with outer exhaustion is required.

The estimates concern only an identical conditional kernel under two priors. Exchangeability of the auxiliary independent marks still does not compare kernels with different source pairings. A source-response-selected law also has an additional history-dependent density or altered conditional kernel; PRW4 and PRW15 do not control that density. Late response height, actual positive capacity/capture, and the original non-Gaussian conformal-limit problem remain unpaid.

The sources directory preserves the exact adopted PR v1, its independent review, and P25 IM/main review identities. PR1–18 and both relevant P25 texts were previously read completely in this continuation, with their applicable formulas rechecked here. This manuscript is a later author continuation. Its writer's earlier PR review is historical evidence for the adopted PR theorem, not an independent review vote for this new proof. Root's endpoint counting and product-tail lead is an author-side contribution. The eventual complete nonauthor review must come from an agent who did not supply these deductions.

No new numerical scan, symbolic program, finite-model enumeration, simulation or proof assistant was run. The evidence is the analytic argument above. Any byte checks are source-identity operations and count as zero mathematical tests. No unrelated frozen packet or other unit has been edited.

