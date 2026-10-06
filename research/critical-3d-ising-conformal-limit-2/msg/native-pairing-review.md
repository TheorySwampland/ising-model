# Independent review of the native pairing theorem

Review date: 2026-10-06. Reviewed the complete [native pairing note](native-pairing.md), including its odd-component strengthening, retained remainder, repeated marks, sharpness example, original current weights, source contraction and critical outer-volume scope. The added actual infinite-current passage, equations (10)–(12), is included in this review. The injection was reconstructed from the problem statement before reading the canonical draft. A delegated independent audit examined the same inversion and repeated-source issue. This review is an analytic verification; finite enumeration is not used as proof.

## Verdict

The finite theorem and its stated corollaries pass. On a fixed total-current multigraph connecting all four marked vertices, at least two thirds of the allocations across the three formal pairing fibers have intersecting individual marked odd components. The constant is sharp. Consequently, for the original physical endpoint law associated with one nonnegative source, the direct odd-component intersection mass satisfies

\[
2M_{\mathrm{odd}}
\le -\kappa_4(M_w)
\le 3M_{\mathrm{odd}}.
\]

This supplies the proposed pairing-averaged comparison, including the stronger odd-component witness. It does not supply a positive lower bound on that witness at critical growing scales. Both the finite-free-box statement and the added passage to actual infinite sourced currents are valid; the latter explicitly uses the cited critical absence of infinite positive-current paths and a local escape estimate.

## Fiber

Fix a total current $m$, replacing each edge of multiplicity $m_e$ by $m_e$ distinguishable links. The red indicators form a vector in $\mathbb F_2^{E(m)}$, and their source set is its image under the mod-two incidence map. This map has rank $|V(m)|-k(m)$, including isolated vertices in the component count. Every feasible boundary fiber is an affine translate of its kernel, so its size is

\[
N(m)=2^{|E(m)|-|V(m)|+k(m)}.
\]

If all distinct marks belong to one total component, every red-pair boundary is feasible. The empty-red-boundary fiber is feasible without any connectivity assumption. Thus all three input fibers and the common target fiber have the required equal cardinality. Components containing no marks contribute the same independent incidence factor to every fiber.

Parallel links cause no difficulty: they are distinct coordinates of this incidence map. The source parity of an original edge after collapsing links is the parity of its red or blue multiplicity, exactly as used by the odd graph.

## Injection

For a bad allocation in channel $ai\mid jk$, let $B$ be the entire blue odd component containing $j,k$. The red odd component contains $a,i$ and is vertex-disjoint from $B$. Hence an $a$-to-$i$ path exists in the fixed total multigraph with $V(B)$ removed.

The note orders simple paths of distinguishable links before considering an allocation. Therefore its selected path $P(m,B,a,i)$ depends only on information that the target can recover. It need not be a red path. This distinction is essential: a path selected from the changing red subgraph would not generally be recoverable after switching.

Flipping one selected link on each edge of this simple path changes the color boundary precisely at its two endpoints. Red becomes sourceless, and blue acquires all four sources. Because every path vertex lies outside $B$, no original edge incident to $B$ changes blue parity. Internal blue odd connections in $B$ remain, and all edges crossing from $B$ to its complement remain blue-even. Thus $B$ remains exactly the same complete blue odd component, not merely a connected subset.

In the target, each finite blue odd component contains an even number of odd-degree vertices. The sources $j,k$ occupy the unchanged component $B$, while $a,i$ lie outside it. The blue odd component of $a$ must consequently contain $i$ and cannot contain $j,k$. The target therefore identifies, in order:

* the unique other marked vertex $i$ in the blue odd component of $a$;
* the component $B$ containing the remaining two marks;
* the fixed labeled path $P(m,B,a,i)$.

Switching that path again recovers the original allocation. This proves injectivity across the disjoint union of the three bad fibers, including allocations originating in different channels. Their total number is at most $N(m)$, leaving at least $2N(m)$ good allocations. No assumption that the total odd graph connects the marks is used.

The retained remainder also follows: every image has its four blue sources divided between two components, so targets with all four blue sources in one odd component cannot lie in the image. Excluding their count $H_4$ yields $2N+H_4$ good allocations. Surjectivity onto the other targets is unnecessary.

Full-support marked components contain the marked odd components. The support assertion therefore follows directly, without requiring a second injection.

## Coincidence

The repeated-source convention is necessary and is correctly stated. A color with formal endpoints $(x,x)$ has empty parity boundary but retains the component containing the marked vertex $x$, including the isolated singleton when appropriate.

Choose any two formal occurrences occupying the same physical vertex. Exactly two of the three formal pairings separate those occurrences between colors. In both channels, the red and blue marked components contain that vertex and therefore intersect for every allocation. On a total connecting all physical marked vertices, each formal channel still has $N(m)$ allocations; equal fibers remain separately counted when their sets of allocations coincide. This proves the same lower bound $2N(m)$.

If the marked component for a coincident pair were instead defined to be empty, the claim would fail already for a one-spin observable. The canonical note does not make that mistake.

## Weight

With $W(m)=\prod_e K_e^{m_e}/m_e!$, a fixed numerical split $n_1+n_2=m$ occurs for exactly $\prod_e\binom{m_e}{n_1(e)}$ labeled colorings. Hence

\[
W(m)\prod_e\binom{m_e}{n_1(e)}
=W(n_1)W(n_2).
\]

The common fixed-total factor is therefore exact; it does not replace the original source law by uniform numerical current splits. The independent source experiments have different pair partition functions, but their unnormalized weights are handled correctly.

If an individual marked-component intersection occurs, the total support connects all four formal source positions. On such a total, every pairing channel's physical union contribution is $N(m)W(m)$. On other totals the three native intersection contributions vanish. Summing the fiber estimate gives between twice and three times the physical contribution of any one channel.

The cited physical identity has the right sign and factor: physical union mass equals $-u_4/2$. The current representation, switching lemma and four-Ursell formula were checked in the primary source, [Aizenman–Duminil-Copin, arXiv:1912.07973v4, Sections 3.1–3.2 and equation (3.11)](https://arxiv.org/html/1912.07973v4). Thus the canonical tuplewise inequality is exactly

\[
-u_4\le J_{ab\mid cd}+J_{ac\mid bd}+J_{ad\mid bc}
\le-\tfrac32u_4.
\]

Finite current partition sums converge absolutely, so regrouping by total current is legitimate. Zero couplings can be removed. The raw expressions remain meaningful even when a particular source partition function is zero.

## Source contraction

For $w\ge0$, the endpoint probabilities $w_aw_bG(a,b)/V$ are nonnegative and sum to one. Multiplication of the tuplewise inequality by $w_aw_bw_cw_d$ preserves it. Relabeling the summed formal marks makes all three native contractions equal, including diagonal and repeated-source tuples. Therefore

\[
2V^2\theta_{\mathrm{odd,int}}
\le 3V^2-\mathbb E M_w^4
\le 3V^2\theta_{\mathrm{odd,int}}.
\]

The definitions $\delta_w=(3V^2-\mathbb E M_w^4)/(2V^2)$ and $M_{\mathrm{odd}}=V^2\theta_{\mathrm{odd,int}}$ give precisely (8) and (8a). Arbitrary signed sources cannot be substituted into this probability interpretation without a new argument.

Odd intersection implies both full-support intersection and connection in the union of the two odd graphs. Each of those two events implies physical union meeting. The displayed minimum bound is consequently valid, and the note correctly avoids ordering the two intermediate events against one another.

Summing current multiplicities at fixed parity gives $\sinh K_e$ on odd edges and $\cosh K_e$ on even edges. The common product of coshes cancels, leaving the stated original high-temperature parity weights $\prod_e(\tanh K_e)^{\eta_e}$ at the prescribed sources. Independence survives taking the parity graph separately for each current.

## Sharpness

In the doubled-corridor example, the aligned channel has even red and blue multiplicity on every corridor edge. Its two marked odd components cannot enter the corridor and are disjoint in every allocation. The two crossing channels have one link of each color per corridor edge, so their odd marked components intersect in every allocation. The count is exactly $2N$ with $N=2^L$.

For full supports in the aligned channel, the only successful strings are a red prefix followed by a blue suffix. There are exactly $L+1$, including the two constant strings. This gives the asserted fraction $2/3+(L+1)/(3\cdot2^L)$ and its limit. The note correctly restricts sharpness to the fixed-total comparison; it makes no stronger sharpness claim after the full physical current and source average.

## Free limit

At each fixed source scale $N$, compact support leaves finitely many spin variables. Free-box second and fourth moments converge to those of the specified infinite free state. With $w\ge0$ and a nonzero lattice source, $V\ge\sum_xw_x^2>0$, so the normalization is stable. For a nonzero smooth nonnegative continuum test, the lattice source is nonzero for all sufficiently large $N$, which is the regime relevant to the conclusion.

Applying the finite estimate before taking the outer-box limit proves

\[
\tfrac23\delta_N
\le\liminf_R\theta_{N,R}
\le\limsup_R\theta_{N,R}
\le\delta_N.
\]

This step needs neither convergence of the native connectivity event nor an interchange of $R$ and $N$. Finite-dimensional weak convergence alone would not justify that stronger event convergence, because a connecting path could escape every fixed finite box. Equation (9) is therefore a valid statement using only the free spin-moment limit.

The added passage to actual infinite currents supplies the necessary extra input explicitly. [Aizenman–Duminil-Copin, Section 3.2, footnote 3 and its surrounding paragraph](https://arxiv.org/html/1912.07973v4) state the finite-source current weak limits and the absence of infinite positive-current paths in their two-current union at $\beta\le\beta_c$, including the critical case by the cited continuity result. These source statements were checked. On the cubic lattice, local finiteness then makes every union component finite almost surely. No four-dimensional scaling theorem is used.

For a fixed endpoint tuple, both the truncated odd-intersection event $A_r$ and the full-union escape event $E_r$ in the note depend on finitely many current coordinates. Their probabilities therefore converge under local weak convergence. On $E_r^c$, both marked odd components are entirely inside the truncation box, so $A=A_r$. Consequently the displayed estimate

\[
\limsup_{R\to\infty}|P_R(A)-P(A)|\le2P(E_r)
\]

is valid. Finiteness of the two marked union components makes its right side tend to zero as $r\to\infty$. The same reasoning treats the other three stated connectivity events and coincident marks.

At fixed $N$ there are finitely many endpoint tuples. Their physical mixture weights converge with the spin correlations, and the source variance has a positive limit. Summing the just-established convergence therefore proves $\theta_{N,R}\to\theta_N$ and

\[
\tfrac23\delta_N\le\theta_N\le\delta_N
\]

for the actual specified infinite-state sourced-current experiment. No uniform escape radius in $N$ is asserted or needed for this fixed-$N$ passage. The addition thus discharges the current-event convergence issue without exchanging the outer-volume and source-scale limits.

The reviewed result therefore removes the pairing-averaged witness-comparison gap. A positive intersection estimate with the specified endpoint law and outer-volume quantifiers remains necessary to obtain a positive critical fourth defect. The result does not establish pure-power scaling, a full field limit, or conformal covariance.
