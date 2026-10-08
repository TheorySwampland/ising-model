# Source core pruning review

Research date: 2026-10-08. Independent full actual-file audit of [the canonical pruning theorem](../work/source-core-pruning.md), equations (1)–(25), and the complete derivations in [neutral branch domination](neutral-branch-domination.md), [terminal core factorization](source-core-factorization.md), and [root conditioning](neutral-root-conditioning-obstruction.md).

## Verdict

Pass. The fixed-attachment record comparison, inclusion moments, vacuum-current coupling, critical branch estimates, exact terminal-core fiber, entropy identities, and both induced cubic counterexamples are justified. The audit accepts the established four-charge representation, fourth-deficit coupling comparison, critical internal-record passage, and credited free-graph current screen as inputs, and checks the new uses of those results.

The final files explicitly handle the two setup qualifications: the charged normalizer is positive, and conditioning or division by a record mass is used only for positive-weight records. Zero-weight records have zero mass under both laws. The infrared constants were corrected to use \(K_*=2K_{\rm IR}\) when passing from the standing denominator \(1\vee r\) to \(1+r\). The opening of the root-conditioning section now restricts its obstruction to the complete-record comparison. No unresolved correction remains.

The finite graph geometries and polynomial signs were checked analytically. A separate independent read agreed on the terminal-core fiber, entropy signs, and the first cubic example. Its subsequent actual-file check also passed canonical (23)–(25) and the complete root-conditioning source, including the induced paths, both occupation masses, contraction limit, conditional record ratios, and final scope wording. No numerical calculation, scan, or previously passed proof was rerun for this review.

## Complete branch record

A branch record fixes all internal residues, all attachment residues, and zero residues on every other boundary edge. Its vertices have zero divergence and contain none of the sampled physical marks. Summing the divergence over the branch proves that its net contribution at the retained attachment vertex is zero modulo four. This remains true when the attachment is itself one of the four sources.

After deleting the branch vertices, the remaining charged sum is exactly the original ordered four-source sum restricted to surviving coordinates. Thus the two record masses in canonical (2) have the common factor \(b(B,r)\). Their ratio is

\[
\frac{\mathcal A_{G\setminus B}/\mathcal A_G}
{\Psi_0(G\setminus B)/\Psi_0(G)}
=\frac{Q_{G\setminus B}}{Q_G}.
\]

The fourth-deficit coupling comparison applies tuple by tuple after deleting the incident couplings. Restoring the omitted source tuples only increases the original positive sum. This gives the coefficient-one bound without an inverse joining probability or a change of source normalization. Requiring that the attachment belong to the charged skeleton only reduces the charged event.

For a finite vertex set \(F\), reveal precisely the components of the occupied graph with the root removed that contain vertices of \(F\). Their complete unordered record is determined uniquely. Each selected charged component is source-free, and the same mass calculation applies to their union. The corresponding vacuum records are disjoint and partition the event that every vertex of \(F\) connects to the root. Several vertices of \(F\) in one branch cause no overcount. This proves canonical (4), including the empty-set case.

Expanding a nonnegative weighted occupation power gives repeated inclusion indicators, which reduce to the indicator of the set of distinct labels. Expanding the exponential as a finite product also has nonnegative coefficients. Hence both inequalities in (5) follow. This does not imply domination of arbitrary increasing events of the complete branch collection, as the source correctly states.

## Vacuum and critical passage

The zero-charge orientation count is correct, including isolated vertices and zero total multiplicities. For a fixed labeled total support, odd total degree at any vertex excludes both admissible orientations and two sourceless colorings. With all degrees even, the orientation constraint is the incidence equation \(Ab=d_0/2\pmod2\). Its right side sums to zero in each support component, so it has \(2^{M-|V|+c}\) solutions. The red-copy constraint \(Ab=0\) has the same number; the blue constraint then follows from even total degree. The common coefficient is \(\prod_eJ_e^{N_e}/N_e!\).

The edge residue weights obtained by summing orientations are \(\cosh^2J_e(1,t_e,t_e^2,t_e)\). Removing the common edge factors gives the stated vacuum residue law. The equality of total-multiplicity laws therefore supplies a coupling in which every nonzero residue edge lies in the double-vacuum support. The switching identity \(\mathbf P^{00}(a\leftrightarrow z)=G(a,z)^2\) yields the occupation estimate with its original normalization.

For the displayed constants, the corrected \(K_*\) gives \(G_c(a,z)\le K_* /(1+\|z-a\|_\infty)\). The shell count \(24r^2+2\) then bounds the window occupation by \(26K_*^2L\).

A neutral branch needs at least two nonzero attachment edges, since a single nonzero residue cannot have zero total attachment flux. At most three such branches therefore meet a cubic root. Summing individual complete records gives the expected branch-count comparison; this sum deliberately counts branches rather than disjoint configurations. The vacuum expectation is at most three times the double-vacuum exit probability.

The credited [free-graph screen](../../critical-3d-ising-conformal-limit/work/white-source-occupation.md#a-free-graph-current-screen), equation (10), explicitly permits coincident marked endpoints and retains the marked singleton. With the pair \((a,a)\), its normalization is \(G(a,a)=1\). The six reflected separations for the open radius-\(L\) cube have length \(2L\). Thus the screen is \(12K_* /(1+2L)\); multiplying by the branch factor three gives canonical (9), including its \(18K_*/L\) consequence. The outer-box requirement is retained.

At fixed source scale, the branch count and every fixed-window occupation moment are bounded functions of the finite internal skeleton record. The accepted total-variation passage therefore transfers the inequalities to the actual critical law. The formulation with a lower limit of finite-box vacuum expectations does not assume an infinite vacuum residue law. Conditioning on a deterministic source tuple, applying the uniform root estimate at one of its physical marks, and averaging with the original tuple probability proves the four-source bound. It introduces neither new source weights nor conditioning on an adaptive internal root.

## Terminal-core fiber and entropy

The minimal marked subtree in the occupied block-cut tree retains whole blocks and its bridges. Every discarded occupied part attaches to that core at one vertex. Keeping all vertices while removing the retained edge set is essential: an exterior cycle may pass through a retained vertex.

An exterior component cannot meet two distinct retained vertices. Such a connection would merge a retained block or create another path in the block-cut tree. All its other vertices are source-free; summing divergence forces zero divergence at its possible attachment as well. Conversely, a vacuum exterior field whose components meet the retained vertex set at most once adds only disjoint components or neutral pendant blocks. It changes no terminal-spanning block. These two directions identify the conditional fiber exactly with the separation event in canonical (11).

Weight multiplication gives (12), with the original ordered source tuple included in the core record. The zero exterior flow ensures a positive conditional normalizer for each feasible record. The constrained exterior is neither the ordinary law on the induced vertex complement nor a product of independent root laws.

Under cooling, the logarithmic derivative of its exterior-to-full-vacuum ratio is \(M_0^G-M_{\mathcal C}^{\rm sep}\), with the sign in (14). The full charged exponential-family identity is

\[
D(\rho_0\Vert\rho_\tau)-D(\nu_{0,0}^G\Vert\nu_{0,\tau}^G)
=\tau\delta_0-L.
\]

Applying the entropy chain rule over the complete core record gives (15). Centering the two exterior transforms gives \(\tau A_{\mathcal C}(0)-\int_0^\tau A_{\mathcal C}(u)\,du\), exactly as in (16). No sign for the integrand has been inserted.

## Induced cubic exterior example

The three length-six paths have 17 vertices and 18 edges. The length-24 path adds 23 vertices and 24 edges; the four leaves give 44 vertices and 46 edges. Checking the listed coordinate pieces excludes all additional unit-distance pairs. The source leaves have only their designated hub neighbors. Thus the graph really is induced, with one common positive coupling on every present edge.

The indicated core has forced leaf residues and residue two along its connecting path. With the exterior set to zero it is feasible. Removing its edges leaves the theta graph; the only core vertices in that graph are \(v,w\). Separation excludes exactly the configurations with both outer theta paths active. The remaining residue sums give

\[
\Theta(c)=1+4xc+2x^2c^2.
\]

The full-vacuum source leaves are bridges and carry zero residue. Contracting the unmarked degree-two paths introduces no factor in these tangent polynomials. The resulting four-vertex complete graph has the empty even subgraph, four triangles, and three four-cycles, giving

\[
H(c)=1+x^2+2xc+2xy+2xyc,
\qquad\Psi_0=H(c)^2.
\]

The chosen edge lies outside the core and source set; its mean residue degree is \(c\partial_c\) of the logarithmic normalizer. This gives both means in (21). Subtracting them has numerator

\[
4x^2[x^4-y(1-2x+2x^2-2x^3)].
\]

At \(y=x^4\), this is \(8x^7(1-x+x^2)>0\), proving (22). The exterior quotient therefore decreases below one at small positive cooling. Its centered entropy difference is \(O(\tau^2)\), while \(\tau A_{\mathcal C_*}(0)\) is negative and linear, proving the stated failure of the pointwise mean-deletion upper bound. This does not test or disprove an averaged core screen.

## Conditioning on root occupation

The second example also uses an actual induced cubic graph and fixed source coordinates. Its base square has one source leaf at one hub and three at the other. The two path residues sum to three in the final source convention. Their weights are \(w,w^3,w^3,w\). Restricting to a nonzero root path gives

\[
H_a^{\rm sk}(G_\square)=H_a^{\rm core}(G_\square)
=\frac{2cw(1+2w^2)}{(1+w^2)^2}.
\]

Deleting the opposite unmarked square vertex leaves the charged tree with deficit \(2cw\). The difference is exactly \(2t^{14}/(1+t^4)^2>0\).

The two added paths have lengths \(4n+2\) and \(2n+2\). Their planar and negative-height coordinate pieces have no unintended nearest-neighbor contacts with each other, the old square, or the four fixed leaves for \(n\ge3\). Their union minus the root is connected through the opposite square vertex and contains no source. Assigning residues one and three on the paths and zero to its two remaining square boundary edges is a complete neutral record of weight \(t^{6n+4}\). Its remaining charged tree forces the root to lie both in the source skeleton and in the terminal core.

Contracting only unmarked degree-two path interiors preserves both root-membership events, even though they can differ in the enlarged graph. On the resulting fixed multigraph their restricted charged numerators are finite polynomials in the two added tangent products; the vacuum denominator is positive at zero. Both occupation masses consequently converge to their common square value. The strict gap persists for sufficiently large finite \(n\), proving both conditional record ratios in (25).

The selected record requires two edges to be zero and is not an increasing event. Its coefficient-one failure therefore does not establish failure of conditional inclusion moments, increasing events, radius tails, or every constant-factor bound. The corrected opening and final scope paragraph maintain that distinction. The result rules out the particular record comparison that would simply factor out root occupation when summing over an adaptive core.

## Scope

The positive theorem controls fixed attachments and the four original source vertices. It leaves attachments to an adaptively sampled internal core and excursions inside a retained source-bearing block unresolved. The two counterexamples concern finite induced cubic graphs, at uniform coupling including \(\beta_c\), and refute the specified universal pointwise comparisons. They do not refute every averaged estimate or a statement restricted to the full homogeneous infinite critical lattice. None of these results supplies a positive critically normalized fourth amplitude.
