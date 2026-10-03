# Source-pairing symmetry: odd cores already carry at least two thirds of the physical defect

Research date: 2026-10-04. Read baseline: `8f945715910d29656dbd33a5b10218582fdba9b7`. This returns to the four source labels before optimizing the previous optional-edge contact expansion. It proves a finite-graph comparison between physical meeting and meeting in the UNION of the two odd-edge subgraphs. It does not give a positive critical meeting estimate. The estimate concerns a single nonnegative source, or the explicitly symmetrized three fixed-label channels; it is false for an arbitrary one of those channels by itself.

## 1. Measures and the theorem

Let H be a finite free zero-field ferromagnetic pair-interaction Ising graph, with finite K_e>=0. Write Z=Z_H^empty for the sourceless CURRENT partition function, W(n)=prod_e K_e^(n_e)/n_e!, and G(a,b)=E_H sigma_a sigma_b. Marks remain present when repeated arguments cancel in a parity source set.

For four labels a,b,c,d define the three pairing channels ab|cd, ac|bd and ad|bc. Let

\[
 \mathcal K_{ab|cd}=Z^{-2}\!\sum_{\partial n_1=a\triangle b,\ \partial n_2=c\triangle d}
 W(n_1)W(n_2)\,
 1_{\{a\leftrightarrow c\text{ in }\eta_1\cup\eta_2\}},
 \qquad\eta_j=\{e:n_j(e)\text{ odd}\}.
 \tag{1}
\]

The raw sum in (1) is defined even if a source partition function vanishes. When G(a,b)G(c,d)>0 it equals that product times the conditional two-current odd-core meeting probability. All odd loops are retained. The total-odd subgraph eta_1 triangle eta_2 and the odd UNION eta_1 union eta_2 are different objects.

Put D(a,b,c,d)=-u_4(a,b,c,d)>=0. The finite physical four-Ursell identity is

\[
 Z^{-2}\!\sum_{\partial n_1=a\triangle b,\ \partial n_2=c\triangle d}
 W(n_1)W(n_2)\,
 1_{\{a\leftrightarrow c\text{ in supp}(n_1+n_2)\}}
 =D(a,b,c,d)/2.
 \tag{2}
\]

This is the standard random-current switching formula, as in Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3.1 and (3.11). Only this finite identity is used, not the paper's dimension-four limit theorem. Repeated arguments are retained; alternatively their cases follow by cancelling sigma_i squared in the spin expression.

**Theorem 1 (four-label form).** For every four labels, including repetitions,

\[
 \boxed{D(a,b,c,d)\le
 \mathcal K_{ab|cd}+\mathcal K_{ac|bd}+\mathcal K_{ad|bc}
 \le\tfrac32 D(a,b,c,d).}
 \tag{3}
\]

The three channels are weighted by their ORIGINAL pair partition functions as in (1), not equally weighted conditional probabilities.

For a nonzero nonnegative source M=sum_x w_x sigma_x, set V=E M^2 and delta=(3V^2-E M^4)/(2V^2). Draw the two ordered endpoint pairs independently with probabilities w_a w_b G(a,b)/V and then their two sourced currents. Denote this PHYSICAL joint law by P_w. Let

\[
 \theta_{\rm odd}=P_w(a\leftrightarrow c\text{ in }\eta_1\cup\eta_2).
\]

The physical meeting probability in the entire current support is delta. Summing (3) with w_a w_b w_c w_d, and relabeling the three equal source contractions, proves

\[
 \boxed{\frac23\delta\le\theta_{\rm odd}\le\delta.}
 \tag{4}
\]

No graph-size, degree, coupling-range or dimension dependent constant occurs. Neither Gaussianity, selected scales, a source plateau nor a continuum assumption is required. This is not an assertion about the two independent AUGMENTED source clusters used elsewhere in the unit.

## 2. Equal current-allocation fibers

Here is a direct finite proof of the new comparison. Fix a total current n and four FORMALLY LABELLED occurrences 1,2,3,4 at a,b,c,d. Suppose all four marks belong to one component of Omega=supp n and that partial n=a triangle b triangle c triangle d. Temporarily distinguish the n_e copies of each occupied edge. A choice of red copies determines n_1, with the others determining n_2.

The incidence map over F_2 from link colors to vertex parity has rank |V(H)|-k(Omega), counting isolated vertices in k. Its image consists of subsets even in every support component. Consequently, for each of the three source pairings the number of admissible link colorings is the SAME:

\[
 N(n)=2^{|n|-|V(H)|+k(\Omega)}.
 \tag{5}
\]

All three are feasible because every marked source pair lies in the common support component. This fiber count can also be proved with a spanning forest: choose the nontree link colors freely, then solve the tree colors from the leaves inward. Thus no equality of differently normalized source probabilities has been assumed.

Every link coloring has the common total-current factor W(n). Grouping by its red edge counts yields exactly W(n_1)W(n_2), since the number of colorings with those counts is prod_e binom(n_e,n_1(e)). Thus (5) gives a weight-preserving comparison in the original current sums, including arbitrary positive even multiplicities.

Now fix the TOTAL-ODD graph

\[
 \xi=\{e:n_e\text{ odd}\}=\eta_1\triangle\eta_2\subseteq\eta_1\cup\eta_2.
 \tag{6}
\]

Every connected component of xi contains an EVEN number of the four marked OCCURRENCES. Indeed, the number of odd-degree vertices of that component is even, and partial xi is the parity of those marks. Repeated occurrences contribute even multiplicity in precisely the needed way. There are only two possibilities for the components carrying marks:

* All four occurrences lie in one xi component. Then the odd union already connects every mark, for every allocation in every pairing.
* Two different xi components carry two occurrences each. Exactly TWO of the three formal pairings cross between them. In either crossing pairing, the red odd subgraph has a path between its two distinct source vertices, one in each xi component. Adding xi to that path connects both marked xi components and hence all four marks. Thus the odd union meets for EVERY allocation in those two channels. The third, aligned channel contributes a nonnegative amount.

Therefore the sum of odd-meeting coloring counts in the three channels is between 2N(n) and 3N(n). A total current for which the four marks are not all support-connected contributes to neither full meeting nor odd meeting. Summing W(n) over the connected totals proves (3), using (2) to identify each full channel as D/2. The proof remains valid with zero couplings by deleting zero-weight edges, or finite-volume continuity.

In particular, actual pairing normalizers G(a,b)G(c,d) cancel only after passing to the RAW sums. It would be incorrect to fix the total current and declare all endpoint pairings equiprobable under independently normalized, unrelated experiments. The equal fibers above and the symmetric source contraction are the justification.

## 3. Consequences for the earlier frozen flow and contact hierarchy

The old frozen-parity curve Theta(lambda) holds the original source/parity distribution fixed and opens each unforced edge with probability lambda tanh^2 K_e. Its endpoints are now comparable:

\[
 \boxed{\tfrac23\delta\le\Theta(0)=\theta_{\rm odd}
 \le\Theta(\lambda)\le\Theta(1)=\delta\quad(0\le\lambda\le1).}
 \tag{7}
\]

The previously proved nonnegative response identity therefore also obeys

\[
 \boxed{\int_0^1\Theta'(\lambda)d\lambda
 =\delta-\theta_{\rm odd}\le\delta/3.}
 \tag{8}
\]

This controls the TOTAL response mass, not the derivative at a specified lambda or its curvature. No bound on conditional pivotal multiplicity is inferred.

The comparison gives an equivalence of candidate degenerations:

\[
 \delta_N\to0\quad\Longleftrightarrow\quad\theta_{{\rm odd},N}\to0.
 \tag{9}
\]

A positive lower bound on the pure odd-union meeting probability would suffice to exclude a vanishing-defect branch. Such a bound is NOT proved here. The full odd union can connect through alternating components and loops; it is not necessarily the direct intersection of the two marked components of each individual odd graph. It is also not identified with the Brownian occupation law of the different augmented source experiment.

There is a concrete improvement for ANY valid positive optional-cut allocation, including the previous harmonic cuts and the companion minimum-cut policy. If c_m denotes its conditional-disconnection mean of the terms with at most m inserted optional edges, its unnormalized contribution obeys

\[
 (1-\delta)c_m\le\delta-\theta_{\rm odd}\le\delta/3.
\]

Thus, for delta<1,

\[
 \boxed{\delta\ge\frac{3c_m}{1+3c_m}.}
 \tag{10}
\]

This strengthens the comparator c_m/(1+c_m) without separately estimating theta_odd. It applies ONLY after the complete physical nonnegative-source average. A fixed arbitrary Bernoulli base or a single aligned endpoint channel does not satisfy (4) and must use the older general bound. If theta_odd itself is available, the independent bound (theta_odd+c_m)/(1+c_m) remains valid as well.

## 4. Exact guards and what is sharp

Take a path with positive even total current on every edge and four marks (x,x,y,y) at its opposite ends. The total-odd graph is empty. In the aligned pairing xx|yy, both red and blue parity sets are empty: full support meeting occurs but odd meeting does not. In each crossing pairing xy|xy, both odd graphs contain the full path. The three-channel average is exactly 2/3. This proves sharpness of the FIBERWISE argument; no sharpness assertion for all fully averaged positive-source Ising models is needed.

In particular, the source average or three-channel symmetrization cannot be omitted: with the aligned repeated pairs fixed, theta_odd=0 while the physical meeting probability on an L-edge path is tanh^(2L)K>0. Signed source coefficients, differently weighted unsymmetrized channels, unequal replica couplings and mixed boundary fields are not included by assertion.

For a full source example, one edge with tanh K=1/2 and w=(1,1) gives delta=5/6 and theta_odd=7/9. The entire optional-decoration response has mass 1/18, consistent with (8). On the homogeneous four-cycle at tanh K=1/3 with all source weights one, delta=503/800 and theta_odd=59389/102400. These values are checked from direct spins and two distinct current constructions.

## 5. Verification and remaining mathematical obligation

The checker computes full spin moments, two independent high-temperature parity laws, and their optional Bernoulli decorations. Independently it sums total currents into zero / positive-even / odd support classes and averages uniform red-parity fibers. This is an EXACT aggregation of all multiplicities: after canceling cosh normalizers the edge weights are 1-t_e^2, 2t_e^2 and 2t_e, accompanied by 2^(k(Omega)-|V|). Source multiset permutation factors are retained. The two reconstructions agree on delta and theta_odd.

A third finite check enumerates distinguishable link colors for representative multigraphs and verifies (5), including repeated labels. It is labeled a combinatorial regression, not a truncation used to approximate current probabilities. The full theorem is the counting proof above.

The result identifies where a fixed fraction of the defect resides. It does not make that fraction positive uniformly at criticality. The unresolved target is still a genuine lower bound on parity-union meeting, or a positive finite-order contact estimate. Pure-power normalization, full field-law uniqueness and special conformal covariance remain separate obligations. No literature-wide novelty, independent-agent review or proof-assistant certification is claimed.
