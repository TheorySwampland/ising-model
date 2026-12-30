# Independent review: shared sourced-current avoidance affinity

Ising 3.3.3, SC continuation, 2026-10-08 UTC.

## 1. Verdict and review role

**PASS for the finite statements SC1–SC27.** The pointwise
geometric-mean identity between the three avoidance measures, its
partition-ratio representation, and its affinity and extra-event
consequences are correctly proved. SC28 follows with the credited
finite hard-pin and covariance inputs. SC29 is the correct
algebraic consequence under the actual stopping hypotheses of
SPC8. No unpaid estimate has been converted into a theorem.

The main author is foundation_audit. The research lead proposed the
application and wrote the primary exact checker. This reviewer
did not author that factorization or checker. The reviewer first
read and replayed the supplied code, then read the complete
manuscript when it became available, checked its old input
identities, and constructed the separate conditional-record
counterexample in Section 8 below as an audit of a possible
misinterpretation. That counterexample is not a dependency of
the author's main proof.

One source-label correction was requested during review:
"A18" did not identify the cited old correction accurately.
The author replaced it with the actual file names and equations.
The reviewer checked that this is the only change from the first
complete manuscript to the final mathematical freeze. It changes
no statement or derivation. No unresolved mathematical correction
remains.

This is an independent mathematical audit and an independent
execution of the author's checker. It is not formal verification,
a second independent implementation of the whole theorem, or an
independent audit of every ancestor result in the repository.

## 2. Frozen files and exact reading boundary

The complete proof, complete primary checker, and complete report
were statically read. The proof was first read in its initial
complete version, then its sole citation correction was inspected
against that version. The final objects are:

| Object | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| [Proof](../../../../../../../work/shared-current-avoidance-affinity.md) | 21,613 | 8b85a05b6cff24a4d761ff90407b378e1bcc5ad4ce1d3c40348785e6073fa5cd | bed1340885b5354cbc9d352d0eafa12940c9d95c |
| [Primary checker](../../../../../../../code/check_shared_current_avoidance.py) | 9,828 | ea135fd76d3a295869a7fdd05ef9312fdcfda930ad0e0c1cd0417bf345507699 | 63af49f4ac8de3832c7c761a7cf8b65b91dc4293 |
| [Primary report](../../../../../../../output/shared-current-avoidance-checks.json) | 13,727 | 16e8aa45097e82456cd99dab724a45a24886842f9da769486a70681894fd7262 | dcb8ad0e8717c2c1715b0222ca65fb3c1ba46144 |

The preceding 21,517-byte manuscript had SHA-256
8f8c5d87814a12e525f643ec1b253e96686c2fc2098a4481a7fad33a5538de36
and Git blob 0068666a9ce0c01ef91225753c2152d4eef015d4.
Its mathematical contents agree byte-for-byte with the final
version apart from the single explanatory source-citation line.

The following old repository sources were directly read at the
pinned main checkpoint
544dd1b0ef02e31d46094f32e09abb2e2819636d:

| Source | Reading scope | Git blob |
| --- | --- | --- |
| Unit 3.3.1, source-averaged-current-transfer.md | Complete; component recursion, squared-ratio correction, forest theorem and scope | edbc0fe9b40466c788cbda2c66021c358ae8aa7a |
| Unit 2, cyclic-augmentation.md | Complete; inherited correction and unresolved general comparison | a598280c5119f379e211bc7fbc05d1ff354c64ee |
| Unit 3.3.1, source-cluster-collision.md | Complete; original meeting and deletion identities | c7a751dc3f1f1d6d0ebea038ee4ec78cb8d7648a |
| Unit 2, four-current-switch.md | Complete; fixed-total and source-sector obstruction | 2481c267ac3820755968a3e304c482826babfa70 |
| Unit 2, four-current-switch-review.md | Complete; exact normalization and integrated source-sector refinement | 330e780eae420155b1e47b54c87c0200f1c81495 |
| Plain unit, current-hit-prediction.md | Complete; in particular the finite signed-field identity and equations (12)–(14) | 3c3876178ed92e47961d7ee0aaa6c2ab057ca9da |
| Own unit, stopped-core-capacity-and-odd-union-remainder.md | Sections 1–4 through SPC15, plus the opening of its limiting section | a637eb6992cb0c380ac1edc4a5c1e38517e2d18a |

All locally read source bytes matched those source blobs. The
source-averaged correction is equation (10) of the transfer note
and equation (1) of the cyclic-augmentation note. The transfer
note's equation (18) is its forest estimate, a different statement.

For the covariance input, the reviewer directly checked the
finite setup, Theorem 1.1, Corollary 1.3 and both displayed
derivations of that corollary in
[Ding–Song–Sun, arXiv:2107.09243v3](https://arxiv.org/html/2107.09243v3),
version dated 28 March 2022. The full proof of its Theorem 1.1
was not newly audited. The later response-height/cycle and P24
manuscripts were not independently audited here; neither is
used to derive SC1–SC29.

## 3. Ordered physical marks and current normalization

For each ordered pair, multiplication of its source probability
by its conditional current density gives

\[
\frac{w_aw_b G(a,b)}{V}\,
\frac{\omega(n_1)}{Z_{ab}}
=\frac{w_aw_b}{VZ_G}\,\omega(n_1)
\]

on the stated source sector. Adding an independent vacuum gives
another factor \(Z_G^{-1}\). For two pairs and one vacuum the
denominator is therefore exactly \(V^2Z_G^3\), as in SC12.
There is no missing pair-correlation factor or extra partition
function.

If \(a=b\), the current is vacuum but the physical vertex \(a\)
remains its root. If a pair correlation is zero, the
unnormalized source-sector sum has zero mass. Neither the
manuscript nor the computation divides by such a correlation.
Overlap between the two pairs forces collision whenever a
shared physical mark would have to lie in both claimed
disjoint components.

The weight \(B_w(S)\) contains every ordered pair in \(S\),
including every diagonal pair, with its actual internal root.
The condition that the two-current union component equals
the whole of \(S\) is essential. It makes the complement
factor exactly two vacuum partitions. This proves SC7 and
SC8 with the current-vacuum convention \(Z_\varnothing=1\).
No spin partition factor \(2^{|S|}\) is missing.

## 4. The three avoidance factorizations

The three laws share a finite coordinate space of ordered,
nonempty, disjoint vertex sets. They are not the same
pathwise component record. The definitions distinguish

\[
S_2=C_a(n_1+n_3),\qquad S_3=C_a(n_1+n_2).
\]

For a fixed record \((S,T)\), set \(R=G\setminus(S\cup T)\).
After extracting the common factor \(B_w(S)B_w(T)/V^2\),
the three avoidance densities are:

| Law | Exterior current factors | Global partition denominator |
| --- | --- | --- |
| \(\nu_2\) | \(Z_R^2\) | \(Z_G^2\) |
| \(\nu_3\) | \(Z_R Z_{G\setminus S}Z_{G\setminus T}\) | \(Z_G^3\) |
| \(\nu_4\) | \(Z_{G\setminus S}^2Z_{G\setminus T}^2\) | \(Z_G^4\) |

For \(\nu_2\), both original currents vanish on all edges
leaving either complete component. Their inside sectors
are pair/vacuum on \(S\), and vacuum/pair on \(T\).
Exchanging the color names in the second internal sum
produces the same \(B_w(T)\). Both exterior currents
are vacuum on \(R\). This proves SC9.

For \(\nu_4\), the independent \(Q_w\) laws give the product
of their full component probabilities. The remaining
vacuum currents live on two overlapping complements;
independence is between replicas, so this overlap causes
no difficulty. This proves SC10.

For \(\nu_3\), the first sourced current cannot cross
between any two of \(S,T,R\). The second current cannot
cross the boundary of \(S\), but it can connect \(T\)
with \(R\). The third cannot cross the boundary of \(T\),
but it can connect \(S\) with \(R\). Its three exterior
pieces therefore live on \(R\), \(G\setminus S\), and
\(G\setminus T\), respectively. They must not be split
into separate currents on each of the three regions.

The constraints inside \(S\) involve colors 1 and 2;
those inside \(T\) involve colors 1 and 3. All their
edge domains are disjoint after the stated exterior
pieces are removed. The permitted pieces glue
bijectively to the complete component events. This
verifies SC13, including its unequal exterior domains.

The table gives \(\nu_3^2=\nu_2\nu_4\) term by term.
Zero internal weights cause no problem. This is an
identity of the actual avoidance measures, not merely
an agreement of their total masses.

The three-current construction shares the sourced
first color. Its second component has not been
assigned a \(Q_w\) marginal. That distinction is
correctly retained throughout the manuscript.

## 5. Partition ratio and scalar consequences

The vertex-insertion proof of \(r(S,T)\ge1\) is valid.
The zero-field insertion ratio has a product of
hyperbolic-cosine factors and an even-spin expansion
with nonnegative coefficients. Enlarging the old
domain increases its old even correlations by GKS,
retains every old term, adds nonnegative terms, and
does not decrease the hyperbolic factors.

Inserting the vertices of \(S\) in the same order
into \(R\) and into \(R\cup T\) yields
\(Z_G/Z_{G\setminus S}\ge Z_{G\setminus T}/Z_R\).
This is exactly SC15. Direct \(S\)-to-\(T\) interactions
are included; no unproved current-support association
is used.

Thus \(\nu_2=r^2\nu_4\) and \(\nu_3=r\nu_4\) have the
claimed order on their avoidance space. Their masses
give \(\delta\le\rho\le A\). In the natural three-current
coupling the native event \(a\in T_3\) has probability
\(\delta\), is independent of the added vacuum as an
event, and implies \(S_3\cap T_3\ne\varnothing\).
Its complement inside that collision event is exactly
SC20, including diagonal marks.

The square identity is an exact expansion:

\[
\mathcal D_C=\sum\nu_4(r-1)^2
=(1-\delta)-2(1-\rho)+(1-A)
=2\rho-A-\delta.
\]

For \(h=1-r^{-1}\), reweighting to \(\nu_2\) gives
the first two moments in SC23. Jensen then yields
\(\mathcal D_C\ge\epsilon_C^2/(1-\delta)\).
The normalized affinity formula and SC24 follow
without changing the component law.

The equality condition in SC24 is also correct:
\(h\), equivalently \(r\), must be constant on the
positive avoidance support. Affinity one does not
force the unnormalized square remainder to vanish,
because the two avoidance measures can have
different total masses.

Since the graph is finite and all vacuum partitions
are positive, the densities have the same support.
Consequently \(\delta<1\) implies \(A<1\), and the
normalizations in SC22–SC24 are legitimate. The
separate \(\delta=1\) branch correctly gives
\(A=\rho=1\) and \(\epsilon_C=\mathcal D_C=0\),
without evaluating a zero denominator.

## 6. Relation to the old odd union and the prediction interface

The old SPC10 joint current law equals SC12 after
matching its color names. Its marked odd-union
component is contained in \(S_3\), while its
\(K_{13}\) is the present \(T_3\). The excluded native
event is identical. Thus the assertion
\(\epsilon_T\le\epsilon_C\) follows under the actual
common coupling. No independence between those
sets is needed.

For a deterministic observed set \(C\), the exact
hard-pin identity in current-hit-prediction.md,
equations (12)–(14), gives

\[
P_G(C)\le V\,Q_w(C'\cap C\ne\varnothing)
\]

for an independent \(Q_w\) component \(C'\). Its
partition-ratio variance remainder is entrywise
nonnegative and can be summed against this
nonnegative source. Averaging \(C\) under \(Q_w\)
gives \(\bar b_C\le A\). The original spin law is
independent of the geometry throughout this step.

For the other direction, the cited DSS corollary
applies to the possibly signed fields induced after
fixing the spins in \(C\), on the induced graph
\(G\setminus C\). Its entrywise covariance bound,
summed with nonnegative coefficients, gives
\(\operatorname{Var}(X\mid\sigma_C)\le V_{G\setminus C}\).
Total variance therefore yields
\(P_G(C)\ge V-V_{G\setminus C}\).
The old deletion identity, source-cluster-collision.md
(13), averages this last loss to \(\delta V\).
This verifies the two sides of SC28. It uses neither
Loewner domination nor equality of a pinned law
with a free deleted law.

SC29 must retain SPC8's own stopping setup: the
original query rule and its stopped record, its
active pool and potential threshold, and in that
source the uniform coupling \(J>0\) with
\(p=\tanh^2J\). Under those hypotheses,
\(A_\beta\subset C\) gives \(b_G\le\bar b_C\le A\).
Combining with \(\delta+pb_G\ge p\kappa_U/4\)
indeed gives

\[
(1+p)\delta+2p\epsilon_C-p\mathcal D_C
\ge p\kappa_U/4.
\]

This is a conditional use of the already specified
SPC interface. It is not a new theorem for arbitrary
stopping rules or an extension of the SPC query
estimate to an undeclared law.

The old fixed-total four-current ratio
\((L+3)/3\) and its summed four-leaf source-sector
refinement were checked in their stated sources.
They are consistent with the same-source forest
bound after all source sectors are summed.
The new avoidance identity does not remove that
distinction.

## 7. Primary checker: static audit and independent replay

The reviewer independently executed the frozen
primary checker with Python 3.12.14 through uv:

    uv run /workspace/scratch/028fc82c1e64/averaged-transport-application/check_shared_current_avoidance.py --output /workspace/scratch/028fc82c1e64/shared-avoidance-review/independent-replay.json

Execution began at
2026-10-08T19:17:16.265859+00:00 and finished at
2026-10-08T19:17:16.325647+00:00. It exited with
code zero and empty standard error. The output
was byte-for-byte identical to the frozen
13,727-byte report, with the SHA-256 and Git
blob listed in Section 2.

The compression sums every integer count exactly
into zero, positive even, and odd classes. For
\(\exp J=a/b\), multiplication by \(2ab\) gives
the weights \(2ab,(a-b)^2,a^2-b^2\).
Parity and support are retained for each current,
so all displayed source and component events can
be evaluated without a count cutoff.

The source aggregation was checked carefully.
For a distinct pair, reversing its order does
not change any tested component: its own pair
current connects the two roots. Combining those
two orders with factor two is therefore valid.
Each diagonal pair retains its separate physical
root and its weight \(w_a^2\). The code does not
replace every vacuum source sector by an
unmarked event.

The induced-partition calculation keeps the same
full-graph common edge multiplier. A missing
edge is constrained to the zero class, whose
weight is \(2ab\); dividing by the common product
therefore leaves the true induced current
partition, with no leftover factor on deleted
edges. This agrees with the normalization used
to compute \(r\).

| Fixture | Direct aggregated three-current records | Checks replayed |
| --- | ---: | --- |
| Single edge, repeated marks | 32 | Direct meeting and shared collision, exact partitions, spin moments and prediction |
| Uniform triangle | 4,608 | Same checks; nonconstant disjoint-component ratios |
| Nonuniform triangle | 4,608 | Same checks with unequal source weights and couplings |
| Nonuniform square | 65,536 | Same checks on a cyclic graph |
| Disconnected zero-edge graph | 72 | Same checks with zero current classes and zero pair weights retained correctly |

The two-point values are exactly
\(\delta=7/8\), \(A=23/25\), \(\rho=9/10\),
\(\epsilon_C=1/40\), and \(\mathcal D_C=1/200\).
The uniform-triangle values in SC26–SC27 and its
strict affinity square \(289/292\) agree with the
report. The reported original-spin prediction
values also agree with direct finite conditioning.

There is a precise implementation boundary:
the code's endpoint boundary update uses the
bitwise union of the endpoint bits. This is
correct on all five loopless fixtures; a
self-loop input would require parity cancellation
instead. The program is not certified here as
a general self-loop simulator. This does not
affect any executed fixture or the finite
factorization proof. The additional prediction
assertions in the code are likewise checks on
those fixtures, not a new general proof obtained
from computation.

## 8. Independent conditional-record counterexample

The manuscript correctly warns that \(h=1-1/r\)
is not automatically the conditional probability
of the extra event under the natural three-current
coupling. The following exact reviewer example
shows that the distinction is substantive.

Use a triangle with vertices \(0,1,2\), coupling
\(\exp J=2\) on each edge, and the positive source
\(w=(1,1,1)\). Take the physical occurrences
\(a=b=0\) and \(c=d=1\), and condition the original
two-current record on

\[
(S_2,T_2)=(\{0\},\{1\}).
\]

This is an event of positive original measure.
The component constraints force both original
currents to have zero count on every triangle
edge. The added vacuum \(n_2\) is still
independent. The actual conditional extra event
is therefore precisely
\(\{0\leftrightarrow1\text{ in }n_2\}\).

The triangle vacuum partition is \(19/8\).
For a vacuum current avoiding this connection,
all edge parities must be even, the \(01\)
count must vanish, and at most one of the
other two edges can have positive count.
Their positive-even weight is
\(\cosh J-1=1/4\). Hence the avoidance
weight is \(1+1/4+1/4=3/2\), and

\[
P(\text{extra event}\mid S_2=\{0\},T_2=\{1\})
=1-\frac{3/2}{19/8}=\frac7{19}.
\]

In contrast, for these same set coordinates,

\[
r=\frac{19/8}{(5/4)^2}=\frac{38}{25},
\qquad h=1-r^{-1}=\frac{13}{38}.
\]

The two numbers differ by \(1/38\).
Thus the event probability is not the
Radon–Nikodym difference at the original
component record. This does not contradict
any SC identity: \(\nu_3\) evaluates its first
set using \(n_1+n_2\), a different record.

A separate reviewer program checked all 27
single-current support/parity classes exactly.
With common scale \(4^3\), its vacuum mass
is 152 and its connecting mass is 56,
giving \(56/152=7/19\). Its frozen objects are:

| Reviewer diagnostic | Bytes | SHA-256 | Git blob |
| --- | ---: | --- | --- |
| check_conditional_record_boundary.py | 2,404 | 0e69dfa63ec3456bb51aa0de13f6d5584a39d76df4a563c9d7c199a04c766bfc | 7b87ba9b9ca829dd89a534753f98ddd43c239524 |
| conditional-record-boundary.json | 581 | 32b90702be600cd08d191ad854d82e75db984599502292be25ae90fda49d8763 | ef14cffed6d1cddf3a26e28100fdb1d278282324 |

This is a targeted audit of an excluded
interpretation, not a search for a counterexample
to the new measure identity or to the original
critical-lattice conjecture.

## 9. What the accepted result establishes

The new contribution is an actual shared-source
three-current law realizing the geometric mean
of two old avoidance measures. Its full
component factorization makes the normalized
affinity and extra-event moment relations exact.
The older squared-ratio correction, component
recursion, hard-pin estimate and deletion
identity retain their prior attribution.

The result does not pay \(\epsilon_C\), or
\(2\epsilon_C-\mathcal D_C\), by the fourth
defect. It therefore does not establish
\(A\le2\delta\), a positive critical defect
floor, or the missing original-graph stopped
prediction budget. A lower capacity estimate
for the full component cannot be transferred
to its stopped subset by inclusion.

All accepted SC identities here are finite
volume. The review does not certify a
complete-record infinite-volume limit for
the new shared law. The original fixed
pure-power normalization, full real-mesh
random-distribution and Schwartz-moment
convergence, non-Gaussianity, and complete
conformal/OS requirements remain open.
