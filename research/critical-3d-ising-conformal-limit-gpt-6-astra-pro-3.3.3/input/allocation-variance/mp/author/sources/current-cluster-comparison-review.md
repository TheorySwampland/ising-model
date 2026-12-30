# Nonparticipant review: the current augmentation correction and the common even mode

Unit: Ising 3.3.6. Review date: 2026-10-09.

## Decision and audited object

**PASS.** The complete proof (NC1)–(NC28), its original source conventions, the finite certificate, and the stated failure boundary in [current-cluster-comparison.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md) were read and independently reconstructed. There are no pending mathematical corrections.

The original submission had SHA256

\[
\texttt{f8cd88dbbd4a2e3054ca04a2eef043df770b15b6ad349a86275479b92c01a00a}.
\]

During review the author added one definition-domain clarification after (NC6): zero-mass ordered pairs are omitted from conditional current sampling, and the fixed-mark ratio (NC9) is used only for positive original two-point denominators. The reviewer checked this addition. The resulting mathematical freeze has SHA256

\[
\texttt{24b53705fd90145e90491894e4b3678076de8ea9347213fd5ce489ce0962274b}.
\]

The clarification does not change any equation, counterexample, or claimed scope. It covers zero couplings and disconnected finite graphs; repeated marks with positive source weight remain present.

The reviewer is the query-bridge contributor and did not participate in developing this comparison. The reviewer's prior authorship of the allocation-source identities, and separate review of the current-color source construction, are dependencies. They are not counted as independent reviews of themselves. The new component-conditioned likelihood kernels and the original-source path comparison were audited separately here. No development scan or numerical search was repeated.

## 1. Frozen inputs and provenance

The finite current-color input was read at the final canonical SHA256

\[
\texttt{24da9c6e407f2de5de428c34322a5eda527beb3ccbc50b7560e47d560530b5fa}.
\]

Its separate complete review reconstructs the integer splitting count, the original mark normalization, and the three output densities. Only its finite statement is needed for the present comparison. The underlying source coupling remains credited to Hansen, Jiang and Klausen; the comparison does not claim a new coupling.

Before reviewing the new manuscript, the reviewer fetched and read the equal-standing Ising 3.3.1 [source-averaged current transfer note](https://github.com/TheorySwampland/ising-model/blob/58f69d8277dea1d611613445dac54b24bf2ee52d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/source-averaged-current-transfer.md) at commit
`58f69d8277dea1d611613445dac54b24bf2ee52d`, blob
`edbc0fe9b40466c788cbda2c66021c358ae8aa7a`.
The reviewer also read the [retained-cover obstruction](https://github.com/TheorySwampland/ising-model/blob/58f69d8277dea1d611613445dac54b24bf2ee52d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/retained-cover-fusion-obstruction.md), blob
`8d7c0c6b41ec8d0a08c1d3b97da634e4a5380f78`, and the source-cluster collision input at the same commit. These reads checked the meanings of the native two-current event, the completed four-current collision, and the partition correction. They did not import a false termwise fusion estimate.

The reviewer independently opened Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), and read the finite current conventions, equation (3.11), Lemma A.1 with its component-factorization proof, and the first equality of (A.7). Their normalizers and deletion direction agree with the manuscript. The four-dimensional theorem of that paper is not an input to this finite calculation or to any three-dimensional claim.

The inherited deletion formula and forest connector calculation are correctly attributed. The new claim being reviewed is the comparison with the actual allocation even variance.

## 2. Original source law and complete-component factorization

With the manuscript's factorial weights, the joint mass of one original-source marked current pair is

\[
\begin{aligned}
&\pi(a,b)\,
\frac{\mathsf w_J(n_1)}{\mathcal Z_{a\triangle b}(V)}
\frac{\mathsf w_J(n_2)}{\mathcal Z_\varnothing(V)}\\
&\hspace{15mm}=
\frac{w_aw_b\,\mathsf w_J(n_1)\mathsf w_J(n_2)}
     {C\,\mathcal Z_\varnothing(V)^2}.
\end{aligned}
\]

This equality is used only on admissible source pairs. It exhibits the cancellation of exactly one original two-point factor and confirms the normalization in (NC6). The diagonal case has parity boundary empty and still has a marked vertex.

If its entire marked support component is (S), every current count on an edge from (S) to its complement is zero. Both marks lie in (S). Each exterior current restriction is therefore sourceless. The joint weight splits into an internal marked connected-spanning factor and two unrestricted vacuum current factors on the free induced complement. Summing the internal marks does not alter this factorization. Conditional on (K=S), the two exterior currents consequently have their normalized independent vacuum laws on (V\setminus S).

In the native nonconnection experiment, the same internal factor occurs, while the exterior boundaries are instead (\varnothing) and (c\triangle d). The two component probabilities displayed before (NC9) follow directly. Dividing them gives

\[
\mathbf1_{\{c,d\notin S\}}
\frac{\mathcal Z_{c\triangle d}(V\setminus S)}
     {\mathcal Z_\varnothing(V\setminus S)}
\frac{\mathcal Z_\varnothing(V)}
     {\mathcal Z_{c\triangle d}(V)}.
\]

This is exactly (NC9). The denominator is positive for every sampled second pair. If a deleted mark makes the exterior source inadmissible, its contribution is zero, as required.

Source averaging then gives (NC10) with both original component laws in the expectation and with the full retained (R). The induced-partition log-supermodularity used in (NC8) concerns the original free induced graph. The vacuum normalizers have not been discarded. Subtracting the disjoint-component probability from (NC10) proves (NC11), with the correct nonnegative sign.

The distinction between two native currents and four independently augmented currents is maintained throughout. The definitions do not condition away repeated labels.

## 3. Independent audit of the coloring kernels

The component-exterior factorization above proves that, after forcing the marked component (S) to be positive, the remaining allocation has law (\mu_{G\setminus S}). Thus (NC12) is a normalized probability density: summing it against (\mu_G) leaves exactly the sum of the complement law. The negative-sign case is identical. Finite allocation probabilities are strictly positive for finite couplings, including zero couplings, so the quotient is well-defined.

Applying the finite current-color source identity to the original, unchanged (Q_w) law yields (NC13). No reweighting of (K), no two-point square in the mark law, and no replacement by a different source component is used.

For the kernel calculation, write (Z_J(U)=Z^{\rm spin}_{G[U],J}). Directly substituting (\tau=q\sigma) into the original replica weight gives

\[
\mu_G(q)=\frac{Z_{H(q),2J}}{Z_J(V)^2}.
\]

For disjoint (S,T), the common prefactor in the overlap sum is

\[
\frac{Z_J(V)^2}
     {Z_J(V\setminus S)^2Z_J(V\setminus T)^2},
\]

and its summand is

\[
\frac{Z_{H(q)\setminus S,2J}
      Z_{H(q)\setminus T,2J}}
     {Z_{H(q),2J}}.
\]

### Opposite colors

Fix (S) positive and (T) negative. Write (P_+) and (P_-) for the two full color classes. The numerator and denominator factor into their two color partitions. The quotient reduces exactly to

\[
Z_{P_+\setminus S,2J}\,
Z_{P_-\setminus T,2J}
=Z_{H(q)\setminus(S\cup T),2J}.
\]

The exterior allocation ranges freely, so summing this last expression gives (Z_J(V\setminus(S\cup T))^2). Therefore the overlap is precisely the spin-partition version of (R(S,T)).

The conversion (Z_J(U)=2^{|U|}\mathcal Z_\varnothing(U)) introduces exponent

\[
2\bigl[|V|+|V\setminus(S\cup T)|
      -|V\setminus S|-|V\setminus T|\bigr]=0
\]

for disjoint sets. Hence there is no extra factor of two. If (S\cap T\ne\varnothing), the prescribed colors are incompatible and the overlap is zero. This proves all of (NC15), including singleton components and complements with no vertices. The ratio (R) is only needed on disjoint pairs.

### Same color on disjoint sets

When (S,T\subset P_+), the negative-color partition cancels down to (Z_{P_-,2J}). The positive-color contribution is

\[
\frac{Z_{P_+\setminus S,2J}Z_{P_+\setminus T,2J}}
     {Z_{P_+,2J}}.
\]

Induced-vertex partition log-supermodularity, now at the retained nonnegative couplings (2J), bounds this above by (Z_{P_+\setminus(S\cup T),2J}). Summing the exterior allocation with the same prefactor yields (\Gamma(S,T)\le R(S,T)). This proves (NC16) with the correct inequality direction. It is a partition inequality, not an asserted stochastic monotonicity of one random current.

### Variance and collision subtraction

Global color reversal sends (F_S^+\) to (F_S^-\). Consequently

\[
\mathbb E_\mu m^2
=\frac12\mathbb E_{Q_w\otimes Q_w}(\Gamma+\Lambda).
\]

Substituting (NC15) and (\mathbb E m=1) proves (NC17). Independently,

\[
\begin{aligned}
B_{\rm col}-J_{\rm col}
&=\mathbb E\Gamma-\mathbb E\Lambda\\
&=\mathbb E_\mu f^2-\mathbb E_\mu(fg)\\
&=\operatorname{Var}_\mu(f)+\delta\\
&=2[\delta+\operatorname{Var}_\mu(m)].
\end{aligned}
\]

This verifies every sign and factor in (NC18). In particular, the intersection term is weighted by a same-color likelihood overlap; replacing it by the unweighted collision probability (A) would change the quantity. The exact kernel formulas supply no such replacement.

## 4. Direct audit of the path experiments

On a free path, the original spin edge products are independent with mean (t). Thus (\langle\sigma_0\sigma_L\rangle=T=t^L). Since (X=\sigma_0+\sigma_L), direct expansion gives

\[
C=2(1+T),\qquad \langle X^4\rangle=8(1+T).
\]

This proves (NC19), and substitution into the prescribed source law gives precisely the four entries in (NC20). Their total repeated-pair mass is (d_0=(1+T)^{-1}); the two distinct orientations together have mass (T/(1+T)).

On a tree, the vacuum parity constraint fixes every edge parity to even, and the factorial weights then factor across edges. A vacuum current assigns zero count to a fixed edge with probability (1/\cosh J). Two independent vacuum currents leave it absent with probability (1/\cosh^2J=1-t^2). Hence their union is independent edge percolation with parameter (q=t^2), exactly as in (NC21). This computation includes all positive even multiplicities.

If either native source pair is distinct, one source current has an odd, hence positive, count on every path edge. Meeting is certain. Otherwise the two repeated marks are independent fair endpoint choices. Same-end choices meet trivially; opposite-end choices meet precisely when all (L) edges of the two-vacuum union are present. Thus the native nonmeeting probability is

\[
\frac{d_0^2}{2}(1-q^L).
\]

Subtracting this from one gives (NC22), equal to the directly calculated physical (\delta).

For the augmented experiment with opposite repeated endpoints, let the left percolation run have exactly (i<L) edges. Its probability is (q^i(1-q)). The independent right run must then contain at least (L-i) edges, with probability (q^{L-i}), to include the left run's final vertex. The disjoint alternative that the left run already spans all edges has probability (q^L). Summing gives

\[
q^L+\sum_{i=0}^{L-1}(1-q)q^i q^{L-i}
=[1+L(1-q)]q^L.
\]

This checks (NC23), including collision at one vertex. Mixing with exactly the same source probabilities proves (NC24)–(NC25). The augmentation correction is strictly positive for every finite (L\ge1) and (0<t<1), so the ratio used later is legitimate.

## 5. Independent allocation variance and the divergent ratio

For two original free-path replicas, their edge products are independent in each copy. The overlap edge products (\kappa_i) are therefore independent, with

\[
\mathbb P(\kappa_i=+1)=p=(1+t^2)/2.
\]

Conditioning on the full overlap gives coupling (2J) on agreement edges and zero on disagreement edges. The endpoint correlation is consequently zero if any intervening edge disagrees, and otherwise is (a^L), with (a=\tanh(2J)=t/p). The two diagonal source labels always contribute two, irrespective of the endpoint colors. Hence

\[
Cm=2+2Z,\qquad Z=a^L\prod_i\mathbf1_{\{\kappa_i=+1\}}.
\]

This proves (NC26) directly from the physical replicas. Its two moments are (\mathbb EZ=t^L=T) and (\mathbb EZ^2=(t^2/p)^L=v^L). Dividing the variance by the original (C^2=4(1+T)^2) gives (NC27).

Taking its ratio with (NC25) cancels only the strictly positive factor (T^2/(1+T)^2), leaving

\[
\frac{\operatorname{Var}(m)}{A-\delta}
=\frac{2(p^{-L}-1)}{L(1-t^2)}.
\]

For fixed (0<t<1), (p<1), so this expression diverges. Also (v<1), (T\to0), and (LT^2\to0), proving every limit in (NC28). Thus the family disproves every finite universal constant in the proposed bound by (A-\delta), while its fourth deficit converges to (1/2). This is not a small-deficit counterexample to a bound by (\delta) or by (A).

## 6. Exact finite certificate without repeating an enumeration

The three-vertex certificate was checked by substituting (L=2,t=1/2) into the independently derived formulas and by reconstructing the five possible complete-component masses. The masses are

\[
3/10,\quad 3/40,\quad 3/10,\quad 3/40,\quad 1/4,
\]

in the order in the manuscript's table. They sum to one. The disjoint ordered pairs have mass

\[
2(3/10)^2+4(3/10)(3/40)=27/100.
\]

Therefore (A=73/100). The original spin and native calculations both give (\delta=7/10), so (A-\delta=3/100). The allocation variance is

\[
\frac{(2/5)^2-(1/4)^2}{(1+1/4)^2}
=\frac{39}{625}.
\]

Thus the ratio is (52/25), and the excess over twice the correction is (3/1250>0), as stated.

The exact edge-state weights displayed in the development-check record also have the right multiplicity sums: the positive even-even weight is (\cosh^2J-1=\sinh^2J), the odd-odd weight is (\sinh^2J), and each mixed-parity weight is (\sinh J\cosh J). Their expressions in (t) match the table. This audit does not rely on the reported enumeration or treat its development PASS as an independent review. No current cutoff or approximate value of (J) is involved.

## 7. Scope and completion

The path really is a finite induced subgraph of the cubic lattice, at a single homogeneous positive finite edge coupling. The universal comparison by (A-\delta) therefore fails even after fixing that coupling in advance. The same statement remains valid when the fixed coupling equals the cubic critical value.

The measure in this family is nevertheless the free path measure: its surrounding cubic edges are absent, and its source is supported on two endpoints. The manuscript does not identify it with the full critical cubic state or with a smooth bulk field. No infinite-component limiting event is exchanged with finite-volume convergence; the entire new comparison is finite.

The established forest relation between (A) and (\delta) remains compatible with all these formulas. The result does not refute (\operatorname{Var}(m)\le K\delta), (\operatorname{Var}(m)\le KA), or the peer's source-averaged collision candidate. It excludes the separate attempted payment by the augmentation correction and identifies the additional same-color likelihood term that a current-color bridge would have to control.

All mathematical statements (NC1)–(NC28) and the explicit finite certificate pass. The only requested clarification was the zero-source conditional-law convention, now included and checked. No further numerical checks are required.

## Final metadata

The author changed only the closing review-status section after the revised mathematical freeze. The reviewer read that final metadata and verified the canonical SHA256 of [current-cluster-comparison.md](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/current-cluster-comparison.md):

\[
\texttt{2fbeeb89339dfcb9766c31511dee72bd7beb35c43d0dbf87a659a59e36ba7b85}.
\]

The independently audited mathematical freeze remains
\(\texttt{24b53705fd90145e90491894e4b3678076de8ea9347213fd5ce489ce0962274b}\).
The original-submission hash and the single domain clarification are recorded at the start of this review. All (NC1)–(NC28) equations and their scope are unchanged after the revised mathematical freeze. This review is complete and frozen.
