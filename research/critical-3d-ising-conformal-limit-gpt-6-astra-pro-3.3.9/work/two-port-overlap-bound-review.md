# Independent review: closed-port overlap under series and parallel composition

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Author:** /root/repeated_sector_bounds.  
**Designated reviewer:** /root/source_split_review; nonauthor, nonblind.  
**Status:** complete designated review; PASS for TPA1–TPA17, with the nonmathematical rule-attribution clarification in Section 10.

## 1. Exact object, formation isolation and source reading

This review binds the complete frozen two-port-overlap-bound-attempt.md:

| Property | Frozen identity independently checked before the first main-file read |
| --- | --- |
| UTF-8 bytes | 26,042 |
| LF / lines | 343 |
| SHA-256 | e7a666322e4b239ec8290c5e788ab8333e71a59c5b5f716988e7109153f51b46 |
| Git blob | 86525e222a20595249b556535ab1c679c0ffaf00 |
| Assertions | TPA1–TPA17, with all surrounding proofs, examples and limitations |

The author and root each supplied this exact freeze before I first opened the new main file. Before freeze I read only the previously frozen SOR main, its designated review and actual-author reception. I did not open the unfinished TPA candidate, send a new composition formula or proof step, or participate in its formation. The author is /root/repeated_sector_bounds. Root reports assigning the direction and receiving synopses without providing a new derivation; the same formation statement appears in the candidate. This is a nonblind proof review after freeze, not independent discovery of the result.

The following old objects were read completely during the immediate preparation, and their byte counts and SHA-256 hashes were verified:

| Old object | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| same-source-overlap-revisit.md | 33,577 | d1a78146d5979570206f6c40c5aa07d9880ab5fa508063af727c464065e426c0 | 79851db16751bad231740225e0c1405f0baaf86b |
| same-source-overlap-revisit-review.md | 28,793 | c628268551a3bddf478882f14efc9c78b448e3be1cdc843b8f6fdfe8fb553e48 | 7682b7200faa8dae713b7f199523344eee3ad9b6 |
| same-source-overlap-revisit-acceptance.md | 3,647 | 94ce0617e771140930319d0e75c2e129da8f53a01972216cd191b8a5bb6640a1 | 77f340b75f73d9eff8bcec983af39f5ed3fce64a |

That reading includes SOR1–SOR33, the complete designated review Sections 1–13, and the complete actual-author acceptance with both adoption interpretations. The old reviewer is /root/overlap_subdivision_review, and the receiving author is /root/repeated_sector_bounds. My adoption reading is not counted as an additional designated SOR review. The source ledger in two-port-overlap-bound-review-intake.md records that pre-freeze boundary.

The inherited mathematical inputs used here are exactly the finite current weights, fixed-mark switching probability \(q^2\), SOR's two-port projection and closed-port overlap convention, SOR12's partition-interaction comparison, the already credited path formula, and the one-port invariance. Their CO/DG/VR/CY ancestry keeps the earlier detailed reading and attribution boundaries. I did not freshly reopen all those ancestors for this review.

The entire new TPA main, including its exploratory obstacle examples and external-reading record, has now been read. Its two external coupling papers are not premises of TPA4–TPA17. Their reported reading scope is treated as the author's provenance statement; this review does not claim a fresh primary-paper audit or adopt an additional coupling theorem through those citations.

The repository AGENTS at blob 0f0b092d419aeb62b1cccce22a8c66929b38e05a and own ENTRY, complete README, original problem and input instructions were already fully read in this continuation. Their unit-only write scope remains in force; AGENTS2 was not read. Only this scratch review is being written for the main review. No mathematical program, simulation, current enumeration, symbolic checker or received program is being executed.

For an additional post-freeze check, /root/source_split_review/tpa_algebra_check was assigned only the algebra in TPA11–TPA16. That bounded analytic corroboration is separate from this actor's complete current-law and proof reconstruction. It supplies no formation contribution and is not a second complete designated TPA review. Its completed PASS and exact source boundary are recorded in Section 11.

## 2. Definitions, normalizers and both closure conditions

**Verdict: PASS for TPA1–TPA3.**

The finite current weight and partition conventions are consistent with the accepted SOR convention. In particular \(Z_B\) is the vacuum current partition, equivalently the spin partition divided by \(2^{|V|}\). The factorial weights are summed over the actual integer counts. No count normalization is hidden in the port correlation

\[
q_B=Z_B^{\{u,v\}}/Z_B.
\]

Every partition sum is finite because it is bounded by the product of unrestricted edge exponential series. \(Z_B>0\) includes the zero current. Laws with vanishing source partitions are not normalized.

The endpoint statements are correct. Nonnegative current weights give \(q_B\ge0\). If the terminals are connected by positive-coupling edges, putting count one on a simple joining path and zero elsewhere gives a positive \(\{u,v\}\)-source term, so \(q_B>0\). Conversely any such source current must have both sources in one finite positive-support component, which implies a path in the positive-coupling graph. Thus \(q_B=0\) is exactly the disconnected-terminal case. Since all couplings and the graph are finite, every spin configuration has positive weight, including configurations with opposite terminal signs. Therefore \(q_B<1\). No \(q=1\) conditional law is used.

The experiment has four independent vacuum currents, grouped into two independent double vacua. Their roots are different specified physical terminals. The fixed-mark switching input gives probability \(q_B^2\) for either double vacuum to connect its terminals. The two closure events in TPA2 concern separate pairs of currents, so their joint probability is exactly

\[
(1-q_B^2)^2>0.
\]

They are not two closure tests inside one current or one double-current configuration. Conditioning separately preserves independence between the two double-current experiments; it need not preserve arbitrary independence inside either experiment unless that is proved later.

When \(q_B=0\), positive-support components started at the two terminals lie in disjoint deterministic positive-coupling components. They cannot intersect, even across independent samples. Thus the literal value \(\alpha_B=0\) is valid. Positive even counts are retained throughout this reasoning; all support events concern the complete union support.

Either opposite-port hit forces an intersection at that physical terminal, since the other experiment's root is always present. Independence gives hit-union probability \(2q_B^2-q_B^4\). On its complement both closures hold, yielding

\[
I_B^{\rm vac}=2q_B^2-q_B^4+(1-q_B^2)^2\alpha_B.
\]

This proves TPA3. Swapping terminals swaps the two independent experiments and changes no coefficient. This vacuum-root quantity is not the same-source SOR overlap \(I\), nor SSG's response-root single-current contact.

## 3. Parallel composition: parity environment and conditional product law

**Verdict: PASS for TPA4–TPA6.**

The graph hypotheses supply disjoint edge sets as well as disjoint interiors. Networks share only the two distinct terminals, no other retained vertex or internal entrance, and a direct terminal edge is not duplicated. Requiring the union to be simple avoids an ambiguity about identifying two current coordinates on the same edge.

Consider first one global vacuum current. Every internal branch vertex is even. In each branch the two terminal parities must therefore agree, because a finite graph has an even number of odd-degree vertices. Let that common parity be \(\eta_i\). The global vacuum constraint is precisely that the sum of the \(\eta_i\)'s is even. For a global \(\{u,v\}\)-source current the same sum is odd. The raw branch masses in those two local sectors are \(Z_i\) and \(q_iZ_i\).

Consequently the even and odd subset sums are

\[
E=\sum_{\substack{A\subseteq\{1,\ldots,m\}\\|A|\text{ even}}}\prod_{i\in A}q_i,
\qquad
O=\sum_{\substack{A\subseteq\{1,\ldots,m\}\\|A|\text{ odd}}}\prod_{i\in A}q_i.
\]

Their product formulas in TPA4 follow by adding and subtracting \(\prod_i(1+q_i)\) and \(\prod_i(1-q_i)\). The full raw partitions are exactly \((\prod_i Z_i)E\) and \((\prod_i Z_i)O\). There is no factor two from the shared terminal spins: these are direct current sums with the common vertex constraints already imposed. In particular the unconditioned global vacuum does not consist of independent branch vacua; nonzero even collections of odd branches contribute to \(E\).

The terminal correlation is \(q_B=O/E\). Since

\[
\frac{1+q_B}{1-q_B}
=\frac{E+O}{E-O}
=\prod_i\frac{1+q_i}{1-q_i},
\]

and every \(q_i<1\), the stated \(\tanh(\sum_i\operatorname{arctanh}q_i)\) identity holds, including zero transmissions. \(E\ge1\), and all denominators are positive.

For one double vacuum, its global terminals connect if and only if some branch union connects its local terminals. A simple global \(u\)-to-\(v\) path cannot switch branches except at \(u,v\), and cannot revisit \(u\) or pass through \(v\) before its endpoint. Thus its interior stays within one branch. This proves the nontrivial implication without a tree assumption inside that branch.

If either individual current restriction has odd terminal parity in a branch, that finite current has exactly the two terminals as sources and connects them. Global closure therefore forces every branch restriction of each of the two currents to be vacuum. On this event the remaining branch condition is exactly closure of its two independent local vacua. Its raw mass is
\(Z_i^2(1-q_i^2)\). Multiplying over branches and dividing by the true global double-vacuum partition yields

\[
P(\text{global closure})
=\frac{\prod_i Z_i^2(1-q_i^2)}
 {(\prod_i Z_i)^2E^2}
=\frac{\prod_i(1-q_i^2)}{E^2}.
\]

The identity \(E^2-O^2=(E+O)(E-O)=\prod_i(1-q_i^2)\) proves that this is \(1-q_B^2\), as required by switching. This independent normalization check is essential: imposing independent local vacua before the global closure would omit the \(E^2\) denominator.

Conditional on global closure, the complete constrained current measure does factor. Its raw numerator is the product of the branch double-vacuum measures with their local closure indicators, and its normalizer is the product of those raw masses. Thus the branch restrictions are independent local double vacua, each under its own closure condition. This proves a full conditional count-law assertion, not merely matching edge marginals.

Apply that conditional product identity separately to the two independent global experiments. Both terminal intersection points are excluded: the first root component does not contain \(v\), and the second does not contain \(u\). In a fixed branch, the first global root component restricts to the local component of \(u\), and the second to the local component of \(v\). An excursion outside that branch can return only through the same accessible port and cannot provide an additional internal entrance. Therefore their possible intersection in that branch has exactly probability \(\alpha_i\).

The resulting branch experiments are independent across \(i\). An intersection somewhere is their union, so

\[
\alpha_B=1-\prod_i(1-\alpha_i),
\]

with no orientation or branch multiplicity factor. This establishes TPA6. A zero-transmission branch has \(\alpha_i=0\), contributes one to the appropriate closure product and is handled without division by \(q_i\). Disconnected vacuum decorations merely supply partition factors that cancel.

## 4. Series composition: actual four-block law and all intersection cases

**Verdict: PASS for TPA7–TPA10.**

### 4.1 Factorization before conditioning

Let \(B_1\) have ports \(u,s\) and \(B_2\) have ports \(s,v\). Their only shared vertex is \(s\), and there are no edges between their exclusive vertices. For a global vacuum current, the restriction to \(B_1\) is even at every vertex other than possibly \(s\). The handshake identity forces even parity at \(s\) as well. The same argument applies to \(B_2\). Thus both restrictions are vacuum, and conversely a pair of local vacua gives a global vacuum.

For a global \(\{u,v\}\)-source current, the \(B_1\) restriction is odd at \(u\), even at all other exclusive vertices, and consequently odd at \(s\). Its sources are exactly \(\{u,s\}\); the other restriction has sources exactly \(\{s,v\}\). Conversely those two restrictions produce a global \(\{u,v\}\)-source current, since the two odd parities at \(s\) cancel. Hence the raw sums give

\[
Z_B=Z_1Z_2,\qquad
Z_B^{\{u,v\}}=Z_1^{\{u,s\}}Z_2^{\{s,v\}},\qquad
q_B=q_1q_2.
\]

The global vacuum law is the independent product of the two local vacuum laws. There is no shared-spin multiplicity factor in these current identities. Each raw source identity remains valid when a local source partition vanishes; a nonexistent normalized sourced law is not needed. This is TPA7.

### 4.2 Reconstruction of the numerator in TPA8

Put \(p_i=q_i^2\). Use \(\mathcal A_i\) for the double-vacuum restriction of the first global experiment to block \(i\), and \(\mathcal B_i\) for the restriction of the second global experiment to that block. TPA7 implies that the four block double-vacuum experiments \(\mathcal A_1,\mathcal A_2,\mathcal B_1,\mathcal B_2\) are independent before any conditioning. Their terminal-hit probabilities are \(p_1,p_2,p_1,p_2\), respectively. These are four pairs of local currents, arising from the four global currents, not four additional independent global samples.

Let \(X\) be the event that the first root \(u\) reaches \(s\) in \(\mathcal A_1\), and let \(Y\) be the event that the second root \(v\) reaches \(s\) in \(\mathcal B_2\). Thus \(P(X)=p_1\) and \(P(Y)=p_2\). Write \(F\) for the two required global closures together. The first global terminal hit is exactly the intersection of the block-hit events in \(\mathcal A_1\) and \(\mathcal A_2\); the second is the analogous event in \(\mathcal B_1,\mathcal B_2\).

The following table gives the raw probability of an intersection together with \(F\), before dividing by any conditioning probability.

| \(X\) | \(Y\) | Consequences of the two global closures, and possible intersection | Contribution to \(P(C_u\cap C'_v\ne\varnothing,F)\) |
| --- | --- | --- | --- |
| 0 | 0 | Neither root reaches \(s\). The components remain in disjoint exclusive sides. | \(0\) |
| 1 | 0 | \(\mathcal A_2\) must be closed. \(\mathcal B_2\) is closed by \(Y=0\). The only possible intersection is the local closed-port intersection in block 2. \(\mathcal B_1\) is unrestricted. | \(p_1(1-p_2)^2\alpha_2\) |
| 0 | 1 | \(\mathcal B_1\) must be closed. \(\mathcal A_1\) is closed by \(X=0\). The only possible intersection is the local closed-port intersection in block 1. \(\mathcal A_2\) is unrestricted. | \(p_2(1-p_1)^2\alpha_1\) |
| 1 | 1 | The components already intersect at \(s\). Global closure requires \(\mathcal A_2\) closed and \(\mathcal B_1\) closed. | \(p_1p_2(1-p_1)(1-p_2)\) |

For example, in the second row \(\mathcal A_1\)'s open event supplies \(p_1\). The two independent block-2 closure indicators supply \((1-p_2)^2\), and under precisely those two closures their rooted components have overlap probability \(\alpha_2\). Nothing is conditioned in \(\mathcal B_1\). This explains why the coefficient has two closure factors for block 2 and no extraneous factor from block 1. The third row is the corresponding reversed situation. In the fourth row there is no additional overlap probability: the single physical articulation vertex already belongs to both root components.

These four cases are disjoint and exhaustive. Other disconnected support components, including components containing positive even edges, do not create entrances across the articulation and do not alter this decomposition.

By TPA7 the hit probability of either full double vacuum is \(p_1p_2\). The two full experiments are independent, so

\[
P(F)=(1-p_1p_2)^2.
\]

Consequently

\[
\begin{aligned}
(1-p_1p_2)^2\alpha_B
={}&p_1(1-p_2)^2\alpha_2
 +p_2(1-p_1)^2\alpha_1\\
 &+p_1p_2(1-p_1)(1-p_2),
\end{aligned}
\]

exactly TPA8. The denominator is the two actual global closure probabilities. It is neither one, nor the product of all four local closure probabilities. If \(p_1=0\), then \(\alpha_1=0\) by the literal zero-transmission case, and the whole numerator is zero; the same holds with the indices reversed. Thus TPA8 handles zero transmissions directly.

### 4.3 Additive quantity and finite chains

For \(p=q_B^2>0\), define

\[
A_B=\frac{(1-p)^2}{p}\alpha_B,\qquad
L_B=1-p+A_B.
\]

Dividing TPA8 by \(p_1p_2\) gives

\[
A_B=A_1+A_2+(1-p_1)(1-p_2).
\]

The elementary identity

\[
1-p_1p_2+(1-p_1)(1-p_2)
=(1-p_1)+(1-p_2)
\]

then gives \(L_B=L_1+L_2\), proving TPA9. This derivation checks both the constant term and the powers of \(p_i\); they cannot be dropped when iterating.

For a finite chain of positive-transmission blocks, \(P=\prod_i p_i\) and repeated addition therefore imply

\[
\frac{(1-P)^2}{P}\alpha_{\rm chain}
=\sum_i\frac{(1-p_i)^2}{p_i}\alpha_i
 +\sum_i(1-p_i)-(1-P).
\]

Solving for \(\alpha_{\rm chain}\) gives TPA10 with exactly its displayed coefficient \(P/(1-P)^2\). The formula also returns the original \(\alpha_i\) when the chain has one block. Its extra constant term is nonnegative because \(1-\prod_i p_i\le\sum_i(1-p_i)\). For single-edge blocks, \(\alpha_i=0\) and the formula reduces precisely to SOR's path expression, with \(p_i\) equal to the squared edge transmission. At a zero transmission \(L_B\) is not defined; the unsimplified TPA8 already gives the correct value zero for the whole chain. No limiting definition or division by zero is used.

## 5. Preservation of every finite comparison constant \(C\ge1\)

**Verdict: PASS for TPA11–TPA13.**

TPA11 is the explicit induction hypothesis \(0\le\alpha_i\le Cq_i\), not an assertion that arbitrary networks already satisfy it for a universal \(C\). The restriction \(C\ge1\) is used in both operations and is necessary for the stated uniform composition class in view of TPA16.

### 5.1 Parallel step and the probability-square restriction

For two branches put \(x=q_1,y=q_2\) and

\[
q=\frac{x+y}{1+xy},\qquad 0\le x,y<1.
\]

Direct subtraction gives

\[
q-x=\frac{y(1-x^2)}{1+xy}\ge0,\qquad
q-y=\frac{x(1-y^2)}{1+xy}\ge0,\qquad
1-q=\frac{(1-x)(1-y)}{1+xy}>0.
\]

If \(Cq\ge1\), the ordinary probability bound \(\alpha\le1\) settles the step, including equality at \(Cq=1\). If \(Cq<1\), then \(Cx,Cy<1\). Only in this second case do both proposed coordinate bounds lie inside \([0,1]\). Since \(g(a,b)=a+b-ab\) is coordinatewise increasing on that square, TPA6 implies

\[
\alpha\le Cx+Cy-C^2xy.
\]

The exact difference is

\[
\begin{aligned}
Cq-(Cx+Cy-C^2xy)
&=\frac{Cxy[C(1+xy)-x-y]}{1+xy}\\
&=\frac{Cxy[(C-1)(1+xy)+(1-x)(1-y)]}{1+xy}
\ge0.
\end{aligned}
\]

This proves TPA12. In particular it does not apply monotonicity at an input greater than one. The same argument covers \(x=0\), \(y=0\) and both zero. Iterating binary parallel operations gives the finite-branch result because their transmissions remain strictly below one. The monotonicity here is a fact about a two-variable polynomial; no current FKG, support association or stochastic domination is used.

### 5.2 Series step and a hand check of the polynomial identity

For positive \(x=q_1,y=q_2<1\), the coefficients of \(\alpha_1,\alpha_2\) in TPA8 are nonnegative. Substitution of TPA11 first gives

\[
\begin{aligned}
(1-x^2y^2)^2\alpha
\le{}&C x^2y(1-y^2)^2
     +C xy^2(1-x^2)^2\\
&+x^2y^2(1-x^2)(1-y^2).
\end{aligned}
\]

Since \(C\ge1\), multiplying the final nonnegative term by \(C\) yields the upper bound

\[
Cxy\{x(1-y^2)^2+y(1-x^2)^2+
xy(1-x^2)(1-y^2)\}.
\]

No probability-square condition on \(Cx\) or \(Cy\) is needed in this series substitution: it uses linear nonnegative coefficients. The required denominator comparison is exactly TPA13.

I checked its factorization by hand, rather than relying only on the displayed equality. Set

\[
\begin{aligned}
D(x,y)={}&(1-x^2y^2)^2-x(1-y^2)^2-y(1-x^2)^2\\
&-xy(1-x^2)(1-y^2),\\
F(x,y)={}&1-2xy+xy(x^2+y^2)+x^2y^2(x+y)+x^3y^3.
\end{aligned}
\]

Expansion of the first line gives

\[
\begin{aligned}
D(x,y)={}&1-x-y-xy+2xy^2+2x^2y+x^3y+xy^3\\
&-2x^2y^2-xy^4-x^4y-x^3y^3+x^4y^4.
\end{aligned}
\]

Expansion of \((1-x-y+xy)F(x,y)\) gives the same terms with the same coefficients; the higher mixed terms cancel. Thus

\[
D(x,y)=(1-x)(1-y)F(x,y)
\]

is an identity, not an inequality needing an unmentioned parameter restriction. For \(x,y\ge0\),

\[
F(x,y)\ge1-2xy+2x^2y^2
=(1-xy)^2+x^2y^2>0,
\]

using \(x^2+y^2\ge2xy\) and retaining the remaining terms as nonnegative. Since \(x,y<1\), the two outer factors are positive. This proves the required nonnegative difference throughout the stated domain. Dividing by the positive \((1-x^2y^2)^2\) gives

\[
\alpha\le Cxy=Cq.
\]

If \(x=0\) or \(y=0\), the original numerator already vanishes, as checked above, so those cases also preserve the bound. The endpoints \(x=1\) or \(y=1\) are outside the finite-coupling hypothesis; in particular no conditional probability at the zero-denominator endpoint \(x=y=1\) is assigned.

The additional bounded post-freeze check independently obtained the same factorization by using \(h=x+y\) and \(k=xy\). It expressed both sides as

\[
1-h+(-1+2h+h^2-h^3)k+(3h-4)k^2-k^3+k^4.
\]

That corroboration agrees with this complete review's direct expansion. Its deliberately limited source boundary is recorded in Section 11.

## 6. Finite composition, the seed ceiling and the exact graph class

**Verdict: PASS for TPA14–TPA15.**

For a finite collection of seed networks, each positive-transmission ratio \(\alpha_i/q_i\) is finite because \(\alpha_i\le1\) and \(q_i>0\). The proposed

\[
C_*=\max\left(1,\max_{i:q_i>0}\frac{\alpha_i}{q_i}\right)
\]

is therefore an admissible finite constant for all seeds. Assigning a zero-transmission seed the value zero for this maximum is only a convention for the maximum; it does not define \(0/0\) as a probability ratio. Such a seed already satisfies \(\alpha_i=0\).

A finite composition tree has seeds at its leaves and one of the proved operations at each internal node. Both children at a node satisfy the same chosen \(C_*\) inequality; Sections 5.1 and 5.2 show that its parent satisfies that inequality with no enlargement. Finite induction proves TPA14. The constant depends only on the initial seed ceiling and the floor one, not on the tree depth, branching or operation order. Consequently a family with varying finite size or depth retains a uniform bound when its seed ratios have a uniform bound. The theorem does not convert an unbounded family of seed ratios into a bounded one.

The floor one is substantive. The statement does not assert preservation of every smaller initial constant: even two single edges, each of ratio zero, create a positive closed overlap when placed in series. The later sharpness example precludes a universal constant below one for the full single-edge-generated class.

TPA defines the two-terminal series-parallel class by the actual finite construction from single edges, with distinct ports and the required disjointness at each step. Every intermediate graph must remain simple. A general graph-theoretic characterization of that class is not invoked or needed. In particular the argument cannot be applied to a proposed decomposition with additional interior entrances, cross-edges, or duplicated direct edges.

For a single edge under the two separate closures, neither double vacuum has a positive count on that edge. Each rooted component is its own singleton terminal, so the two components are disjoint and \(\alpha=0\). This statement also covers zero coupling. Thus all single-edge seeds satisfy the \(C_*=1\) hypothesis and TPA14 gives TPA15:

\[
\alpha_B\le q_B
\]

for every member of the precisely defined finite class, with arbitrary finite nonnegative couplings.

The one-port extension is also valid and has the required narrower topology. In any finite decoration attached through exactly one retained vertex, each restriction of a vacuum current is even on its exclusive vertices. The handshake identity forces even parity also at the attachment, so its raw vacuum partition is a factor independent of the retained current. Conversely every retained vacuum and decoration vacuum combine to a global vacuum. This proves the original retained vacuum law after normalization. The same reasoning in the \(\{u,v\}\)-source partition keeps those sources on the retained graph, so the factor cancels in \(q_B\) as well.

Since both roots are retained terminals, reaching any vertex in such a decoration requires entering through its unique attachment. If the two root components intersect there, they both contain that retained attachment vertex already. Conversely an intersection in the retained graph remains an intersection after adding the decoration. The two opposite-port hit events are unchanged for the same reason. Their positive closure normalizer is consequently unchanged, and hence so is \(\alpha_B\). This is the accepted SOR one-port identity in the present vacuum specialization, with an explicit current-law verification. Disconnected zero-source components cancel from the partitions and are never reached by these roots.

Thus arbitrary finite zero-source one-port decorations may be added to the class without affecting the bound. This is not permission to attach a network through two extra entrances, put sources at new interior vertices in the SOR use, or replace the required two-terminal decomposition by an arbitrary graph.

## 7. Sharpness at large transmission

**Verdict: PASS for TPA16.**

For a two-edge path with edge transmission \(t\in(0,1)\), TPA7 gives terminal transmission \(s=t^2\). In TPA8 each block has \(p_i=t^2=s\) and \(\alpha_i=0\). Therefore

\[
\alpha_{\rm path}
=\frac{s^2(1-s)^2}{(1-s^2)^2}
=\frac{s^2}{(1+s)^2}
=:a.
\]

The cancellation is valid because \(s<1\), and \(0<a<1/4\). This also checks the fourth power of \(t\) in the original expression; \(s\) is the path transmission, not its square.

Take \(m\) copies with distinct internal vertices and common terminals. Their union is exactly the simple graph \(K_{2,m}\), including the two-edge path at \(m=1\). Each copy is an allowed series composition and their union is an allowed parallel composition. The construction never identifies two direct edge coordinates. Every edge has the same fixed finite coupling \(\operatorname{arctanh}t\), independent of \(m\).

TPA4 and TPA6 give

\[
q_m=\tanh(m\operatorname{arctanh}s),\qquad
\alpha_m=1-(1-a)^m.
\]

For a direct limit check, put \(r=(1-s)/(1+s)\in(0,1)\). Then

\[
q_m=\frac{1-r^m}{1+r^m}\longrightarrow1,
\qquad
\alpha_m\longrightarrow1.
\]

The denominator \(q_m\) is positive for every finite \(m\). Hence \(\alpha_m/q_m\to1\), and every proposed constant \(C<1\) is exceeded by that ratio for sufficiently large finite \(m\). This proves the optimality of one over the entire class specified in TPA15.

The conditioning event still has strictly positive probability \((1-q_m^2)^2\) at every finite \(m\). That probability tends to zero as \(m\) grows, but all displayed quantities are already exactly normalized finite-graph formulas. There is no law at \(q=1\), no conditioning on a zero-probability event, and no need for convergence of a current measure. The varying graph size and growing terminal degrees are allowed in the auxiliary class; no direct bounded-degree lattice conclusion is drawn from this example.

The sharpness direction is solely \(q_m\to1\). The ratio stays bounded by one and tends to one; it does not tend to infinity. Thus the example does not instantiate SOR's sufficient divergent-ratio mechanism, does not decide an optimal small-\(q\) asymptotic, and is not a counterexample to a same-source inequality on the original lattice.

## 8. The exact SOR substitution and its source restrictions

**Verdict: PASS for TPA17.**

The current experiment used for TPA17 is the accepted SOR experiment itself. For the finite coarse graph \(H\) and nonzero nonnegative retained weight \(w\),

\[
V=E M_w^2>0,\quad
D=-\kappa_4(M_w)/2,\quad
\delta=D/V^2,
\]

and \(Q_{H,w}\) first chooses the ordered physical marks \((a,b)\) with probability

\[
\frac{w_aw_bG_H(a,b)}{V}.
\]

It then uses a current with sources \(a\triangle b\) and an independent vacuum, rooted at the retained physical mark \(a\). A zero-weight mark sector contributes no normalized source law. The diagonal sectors have \(G_H(a,a)=1\), empty current sources and the actual root \(a\); they are retained. The second \(Q_{H,w}\) experiment uses the same \(w\) and independent randomness. Its \(I_H\) concerns intersection of the full positive-support root components from these two sourced-plus-vacuum pairs, not the unconditional four-vacuum quantity in TPA3.

In particular the full normalized fourth deficit is \(2\delta\), not \(\delta\). The factor one half in the definition of \(D\) is unchanged by the new result.

SOR supplies the preservation of \(V,D,\delta\) and of the projected \(Q\) law when each coarse edge is replaced by a genuine two-port network of matching transmission, with disjoint interiors and source zero at every new interior vertex. The overlap contribution of an edge is then expressed through exactly the separately closed local vacuum experiments reviewed here. The inherited SOR inequality is

\[
I_{\widetilde H}
\le \delta+(1+b_*)(I_H-\delta),\qquad
b_*=\max_{e:q_e>0}
\frac{\alpha_e(1-q_e^2)}{q_e^2},
\]

with zero contribution from zero-transmission networks and unexpanded edges. The sign \(I_H-\delta\ge0\) is part of the accepted SOR comparison. No new assumption of a coarse upper bound on \(I_H/\delta\) enters this inequality.

For every contributing edge satisfying the new hypothesis \(\alpha_e\le Cq_e\), direct substitution gives

\[
0\le
\frac{\alpha_e(1-q_e^2)}{q_e^2}
\le C\frac{1-q_e^2}{q_e}
=C(q_e^{-1}-q_e).
\]

Since \(I_H-\delta\ge0\), replacing \(b_*\) by this upper bound preserves the direction of the comparison. This proves precisely TPA17, including its leading one:

\[
I_{\widetilde H}\le
\delta+\left[1+
C\max_{e\ {\rm contributing},\,q_e>0}(q_e^{-1}-q_e)\right]
(I_H-\delta).
\]

Edges with \(\alpha_e=0\) may be omitted from the maximum; keeping additional potentially contributing edges only weakens the upper bound. The defined empty maximum is zero. A zero-transmission edge has literal \(\alpha_e=0\) and contributes zero through the unsimplified formula, not through \(q_e^{-1}\).

For a nonempty contributing set, a positive transmission floor can be taken as \(q_0\in(0,1)\). The function \(q^{-1}-q\) decreases on this interval, so \(q_e\ge q_0\) gives exactly the coefficient

\[
1+C(q_0^{-1}-q_0).
\]

For no contributing edges the earlier empty-maximum convention gives coefficient one directly. For the series-parallel class and its allowed decorations, \(C=1\). The new bound improves the local use of \(\alpha_e\le1\), but does not remove the possible small-transmission loss or the need to supply any desired coarse same-source bound.

The same-source requirement, complete current supports, all ordered mark multiplicities and all original retained source weights remain intact. The source-zero condition applies to genuinely new replacement interiors. It does not allow deleting nonzero weights at old lattice sites or substituting a different source normalization.

Finally TPA14 excludes a divergent \(\alpha/q\) sequence within any uniformly bounded seed family closed under the permitted operations, including TPA15's class. This excludes SOR's sufficient counterfamily premise in that class. It does not prove that every possible failure of universal CO1 must be realized by SOR's sufficient construction. Universal two-port comparison and universal same-source CO1 therefore remain open.

## 9. The three obstacle examples and unused external couplings

The manuscript's obstacle examples are accurate within their stated scopes. I reconstructed them explicitly.

On the three-edge path \(u-x-y-v\), its specified \(n_1\) has count two on \(ux\) and \(yv\), while \(n_3\) has count two on \(xy\); \(n_2,n_4\) are zero. Every vertex has even degree in each individual current, so these are actual vacuum configurations. With positive finite edge couplings, every specified count pattern has positive weight and therefore positive probability. In the first double vacuum the component of \(u\) is \(\{u,x\}\), while in the second the component of \(v\) is \(\{v\}\). Both port closures hold and the specified components are disjoint, although the four-current union contains the whole path. Thus four-current union connectivity cannot replace the TPA2 event. Intersection of the specified components does imply that larger connectivity event, but the exhibited converse fails through multiple changes between the two configurations.

On one edge, either double vacuum has only a singleton root component or the full pair of terminals, and both closures force the singleton case. Hence \(\alpha=0\) and TPA3 gives \(I_B^{\rm vac}=2q^2-q^4\). At the admissible finite-coupling value \(q=9/10\), this is \(9639/10000>9/10\). This disproves only the proposed unconditional \(I_B^{\rm vac}\le q\) shortcut. It leaves the closed-port inequality intact and supplies no large closed ratio.

For the arbitrary random-partition example, call its two equiprobable partitions \(P_1=\{u,x\}\mid\{v\}\) and \(P_2=\{u\}\mid\{x,v\}\). Neither partition connects \(u\) with \(v\), so the two port closures are automatic. For independent samples, the first root component and second root component intersect exactly when the first sample is \(P_1\) and the second is \(P_2\); their intersection is then \(x\). This event has probability \(1/4\). The example is explicitly outside the Ising current class and only shows that a port-connection probability for a general partition law cannot by itself establish the desired comparison. No Ising counterexample is claimed or obtained.

The two cited primary coupling papers have a different role. The candidate reports a complete extracted-text reading of the Klausen ALEA paper, with figures and numerical displays excluded from independent verification; for the Hansen–Jiang–Klausen preprint it reports the specified abstract, proposition, appendices and proof sections, not a full-paper audit. Those are author-reported reading records. I did not freshly open either paper for this review, so this review does not independently certify their complete statements, current publication status, or any open-question status.

No new TPA theorem depends on either external coupling. The finite-weight factorizations, the already adopted fixed-mark switching probability and the explicitly checked algebra supply all proof premises above. In particular no independent Bernoulli addition from an external coupling is replaced by an independent current in this review. Current-support association, FK domination of complete supports and domination of the rooted component partition are neither assumed nor established. The external-source prose is kept as exploratory provenance, not promoted to an additional adopted theorem.

## 10. Rule-attribution clarification and execution record

There is one nonmathematical attribution point to record explicitly. The candidate's Section 8 refers to a repository rule forbidding unrelated numerical checks. The accepted AGENTS object and this unit's ENTRY do not provide a general prohibition of mathematical programs or numerical work. Their actual instructions include the use of uv for Python, attention to evidence and the avoidance of redundant verification where it supplies no new evidence. Those requirements must not be expanded into a general repository ban.

For adoption, that sentence is read only as the author's factual report that the listed computations were not used in this investigation and as the particular route choice for this round. The present review task was separately instructed not to run mathematical programs or received programs. That task-specific choice is the reason for this review's execution boundary; it is not attributed to an invented general AGENTS rule. Root also explicitly called attention to this distinction during review.

This clarification concerns the attribution of a work restriction, not any mathematical premise or inference. It requests no change to the frozen TPA mathematical object and does not change the TPA1–TPA17 verdicts. An author reception should preserve the clarification instead of citing the sentence as evidence of a general repository prohibition.

I personally performed the complete proof reconstruction analytically. No simulation, current enumeration, floating-point scan, symbolic checker, existing mathematical checker or received program was run in this review. The bounded algebra reviewer separately reports the same execution boundary for its own check. This is an attestation to the actual review work and that received report, not an independent retrospective audit of every author-side process. File reading, writing this review and checking byte counts, hashes and document integrity are administrative operations; any administrative Python in this continuation uses uv.

The candidate was not edited. No frozen predecessor, sibling unit, shared repository file or root instruction file was modified. No commit, external publication or author reception was performed by this reviewer. The review artifact is prepared in scratch for delivery to the actual candidate author.

## 11. Actual review actors and the bounded corroboration

The complete designated review is by /root/source_split_review. I read the full frozen TPA manuscript and the full old SOR main, designated review and actual-author acceptance, and I independently reconstructed all definitions, current laws, parity sectors, normalizers, event cases, algebra, finite induction, sharpness and SOR substitution reported here. I did not participate in forming the new TPA candidate.

After the new manuscript was frozen, I assigned /root/source_split_review/tpa_algebra_check a bounded analytic corroboration of TPA11–TPA16. That actor independently verified the supplied main-file byte count, LF count, SHA-256 and Git blob against the exact identity in Section 1. Its substantive file reading was only candidate Sections 4–5, lines 173–272. Its initial navigation search incidentally exposed the title, headings and the two narrative cross-reference sentences at lines 305 and 341; it reports that those outside-scope hits were not used as proof premises.

The bounded checker did not reconstruct the conditional-current laws from their sources. I supplied the explicit TPA8 identity

\[
(1-p_1p_2)^2\alpha
=p_1(1-p_2)^2\alpha_2+
p_2(1-p_1)^2\alpha_1+
p_1p_2(1-p_1)(1-p_2),
\]

and it treated that identity, together with the stated parallel recurrence and single-edge input, as stipulated inputs to its algebra check. This main review supplies their complete probabilistic reconstruction in Sections 2–4 and 6.

The bounded report returned PASS. It checked the \(Cq\ge1\) parallel split and the probability-square condition in the other case, the exact TPA12 subtraction, all nonnegative coefficients and the use of \(C\ge1\) in the series substitution, the independent symmetric-polynomial expansion recorded in Section 5.2, positivity of the residual factor, zero transmissions, finite-coupling endpoint exclusions, finite induction, and the exact \(K_{2,m}\) recurrences and limit. It found no algebraic repair.

I received and read that bounded report in full before freezing this complete review. The actor did not modify files, run a mathematical program or Python, read AGENTS2, communicate with the candidate author, or read other candidate or source bodies. This is one bounded post-freeze corroboration within the designated review, not a second complete designated TPA review and not a formation contribution.

The actual new-result author remains /root/repeated_sector_bounds. Root's direction assignment and packaging role are not mathematical coauthorship of this derivation. Neither delivery of this report to root nor the earlier SOR reception constitutes actual-author reception of this new review. That reception remains for /root/repeated_sector_bounds after reading the frozen review itself.

## 12. Per-assertion verdict and final boundary

| Assertion | Verdict | Independently checked content and limit |
| --- | --- | --- |
| TPA1 | PASS | Full factorial current weights, convergent partitions, positive-partition normalization, zero couplings, and \(0\le q_B<1\). |
| TPA2 | PASS | Four independent vacua, two separate actual closure events with probability \((1-q_B^2)^2\), full supports, physical roots, and literal \(\alpha_B=0\) at \(q_B=0\). |
| TPA3 | PASS | Opposite-port hit union and exact unconditional/conditional decomposition, with coefficient \(2q_B^2-q_B^4\). |
| TPA4 | PASS | All even and odd branch parity sectors, exact \(E,O\), raw partition multiplicities and the finite parallel transmission. |
| TPA5 | PASS | Global closure forces local vacuum sectors; raw constrained product divided by \(E^2\); complete conditional product law. |
| TPA6 | PASS | Branch-interior intersection union under both closures and exact product complement, including zero branches. |
| TPA7 | PASS | Series vacuum/source factorization by articulation parity, independent local current laws and \(q_B=q_1q_2\). |
| TPA8 | PASS | All four incoming-root cases, every local closure factor, no outside-block multiplicity, and division by the two actual global closure probabilities. |
| TPA9 | PASS | Positive-transmission additive \(L\), including the extra constant term; no definition at zero transmission. |
| TPA10 | PASS | Finite-chain coefficient and sums, original path formula recovered, zero case routed through TPA8. |
| TPA11 | PASS | Correctly stated common \(C\ge1\) induction hypothesis; no universal arbitrary-graph bound is asserted by this hypothesis. |
| TPA12 | PASS | Same-constant parallel preservation with the essential \(Cq\ge1\) split and exact nonnegative subtraction. |
| TPA13 | PASS | Same-constant series preservation, full polynomial identity and positive residual, with all admissible endpoints handled. |
| TPA14 | PASS | Finite seed/composition induction under the exact graph operations; uniformity requires a uniform seed ceiling. |
| TPA15 | PASS | Single-edge-generated finite two-terminal series-parallel bound \(\alpha\le q\), plus the stated source-free one-port decorations. |
| TPA16 | PASS | Exact finite \(K_{2,m}\) formulas, fixed finite edge couplings, and optimal constant one only through \(q_m\to1\); no divergent ratio. |
| TPA17 | PASS | Exact SOR substitution, factor \(1+C\max(q^{-1}-q)\), sign and empty/zero conventions, retained original source law and transmission-floor limitation. |

**Final mathematical verdict: PASS for the complete frozen TPA1–TPA17 object identified in Section 1. No mathematical repair is required.** The sole adoption clarification is the nonmathematical rule-attribution issue in Section 10. This verdict does not independently endorse unexamined external-paper content, establish a universal arbitrary-network bound, or count the bounded algebra corroboration as another complete review.

All identities used for the new proof concern finite graphs and the actual integer-current laws. The only varying-graph limit in TPA16 is taken in exact scalar formulas. No infinite-volume law, approximation of full supports by cylinder events, current weak-limit continuity, interchange with a scaling limit, positive contact amplitude or critical exponent is assumed.

The prescribed critical three-dimensional non-Gaussian conformal scaling-limit problem remains **OPEN**. This review does not establish its fixed pure-power normalization, positive fourth amplitude, full real-mesh limit, all real Schwartz mixed moments, non-Gaussian field, complete scalar OS axioms or clustering, smooth separated kernels, or finite-image Möbius/SCT covariance. It supplies a rigorously checked finite-network result and a restriction on one conditional counterexample route, with the original normalization and target unchanged.
