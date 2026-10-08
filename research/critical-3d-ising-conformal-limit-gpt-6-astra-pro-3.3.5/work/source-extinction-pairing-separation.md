# Source extinction is asymptotically an alternative-pairing record

Research date: 2026-10-08. Unit: Ising 3.3.5, batch 18. Author candidate;
complete nonauthor review is not yet claimed. This is a failed-route certificate,
not a positive fourth-defect theorem. It identifies the large new P22 response
mass under its actual changed-source law, including an exact total-variation
identity. No other unit is modified.

## 1. The source input and the question being tested

Read at remote main `48a729d15f7fff5f7a7746963349c7dfac334e9e`:

* Ising 3.3.1, `work/ns-two-color-source-extinction.md`, blob
  `856a4607086825f041d1aa055ded9d78caf8a3f5`, complete SE1--SE25.
* The same unit, `work/killed-source-critical-passage.md`, blob
  `4a6364627a0be2342d4c55373f211c8c0470926e`, complete KS1--KS11.
* Ising 3.3.4, `work/shared-root-source-splitting-batch17.md`, blob
  `4ea05ef25c6de8851f465e191bbe4da0d314fa91`, complete SR1--SR31.

The peer P22 source-response identities and its killed critical passage are
adopted and credited. The elementary switching identity below is reconstructed
for the declared laws. No fresh full audit of their external current-finiteness
ancestry, or repository-wide novelty claim, is made.

Write \(X=\sum_iw_i\sigma_i\), \(V=EX^2>0\), and
\[
 \delta=\frac{3V^2-EX^4}{2V^2},\qquad c=3-2\delta=EX^4/V^2.
 \tag{ES1}
\]
Initially the graph is finite and connected, with finite positive constant
coupling and nonzero \(w\ge0\). All physical marks are retained, including
coincidences. The original P22 law \(\mu\) chooses ordered \((a,b)\) with
weight \(w_aw_bG_{ab}/V\), takes sourced plus vacuum currents, and runs its
original synchronous parity-query algorithm until both nominal boundaries
vanish. Let \(H_\beta\) be the actual remaining graph,
\(\ell=1-V_{H_\beta}(w)/V\), and \(l=E_\mu\ell\). P22 gives
\[
 0\le l\le\delta,\qquad E_\mu\mathcal X_1/V=2-2\delta+l,
 \qquad E_\mu\mathcal X_2/V=l.
 \tag{ES2}
\]
The concern is that the first expectation stays positive if \(\delta\to0\).
Can its changed-source interpretation supply a genuine collision or native
posterior lower bound? The exact answer below identifies which connectivity
sector carries that positivity.

## 2. Two laws and the complete positive-support record

Let \(g(S)=Z_S/Z_0\). On four ordered physical marks use the law
\[
 \mathsf Q_4(a,b,x,y)=\frac{w_aw_bw_xw_y g(a\triangle b\triangle x\triangle y)}
                              {cV^2},
 \qquad (n_1,n_2)\mid(a,b,x,y)\sim P^{a\triangle b\triangle x\triangle y,0}.
 \tag{ES3}
\]
Here singleton notation in a boundary means symmetric difference. Integer
currents, and therefore their full positive union, are retained. We run the
KS first-colour changed-source algorithm on their parities, initialized with
the NOMINAL boundaries \((a\triangle b,0)\). It is killed on the first branch
with an infeasible nominal remaining source. Write \(K\) for killing before
normal stopping. This is the exact KS changed experiment; neither the query
rule nor its charge initialization is changed to the four-source boundary.

For comparison, \(\mathsf Q_{ab|xy}\) chooses the four marks with density
\(w_aw_bw_xw_yG_{ab}G_{xy}/V^2\), then independent currents with boundaries
\((a\triangle b,x\triangle y)\). This is the original independent two-pair
law. These two probability measures have different source weights and
different colour allocations.

Let \(\mathcal A\) be the event that all four physical marks are in ONE
component of the complete positive support of \(n_1+n_2\). Let
\(E_{ab|xy}\) require that a and b are connected and that x and y are connected;
connections of a mark to itself hold, even if its current component is a
singleton. Define \(E_{ax|by},E_{ay|bx}\) similarly. They are events of the
total record, not of the odd component of one colour.

Switching labelled links along the specified pair gives, for every bounded
total-record observable \(f\),
\[
 E_{\mathsf Q_4}[1_{E_{ab|xy}}f]
       =\frac1cE_{\mathsf Q_{ab|xy}}f.
 \tag{ES4}
\]
For each fixed tuple, the unnormalized identity is
\(Z_{abxy}Z_0E^{abxy,0}[1_E f]=Z_{ab}Z_{xy}E^{ab,xy}f\).
It holds with repeated labels and zero-length switching paths. Summing the
original product \(w_aw_bw_xw_y\), with each law's own normalizer, proves ES4.
We do NOT apply ES4 to the coloured killing event K.

Every positive component contains an even number of physical mark occurrences:
this is the even boundary condition on a current component, with repeated
marks counted with their original multiplicity. Consequently the marked
component partition is either one block of four or two blocks of two. Thus,
pointwise under \(\mathsf Q_4\),
\[
 1_{E_{ab|xy}}+1_{E_{ax|by}}+1_{E_{ay|bx}}=1+2\,1_{\mathcal A}.
 \tag{ES5}
\]
In particular, repeated marks do not create an omitted contact contribution.
Taking expectations and using ES4 for the three pairings gives
\[
 \mathsf Q_4(E_{ab|xy})=1/c,
 \qquad \mathsf Q_4(\mathcal A)=\delta/c,
 \qquad \mathsf Q_{ab|xy}(\mathcal A)=\delta.
 \tag{ES6}
\]
The last equality uses ES4 only for the total-record event \(\mathcal A\subset E\).
Each of the three disjoint two-component pairing sectors has probability
\((1-\delta)/c\) under \(\mathsf Q_4\).

## 3. Exact separation of killing from the collision sector

The KS prefix cancellation, now summed over all four marks, identifies the
cumulative first-colour extinction mass with the total mass of first killing:
\[
 \mathsf Q_4(K)=\frac{E_\mu\mathcal X_1}{cV}
              =\frac{2-2\delta+l}{c}.
 \tag{ES7}
\]
One can verify the first equality directly at each possible killed prefix:
the original prefix probability times its forbidden shifted numerator equals
the corresponding changed-source cylinder weight. First-killing cylinders
are disjoint. The sum of the changed four-source weights is \(cV^2\), whereas
the original endpoint mixture contributes its factor \(1/V\). This explains
the factor \(cV\); \(V^2\) cannot be silently inserted in its place.

There is also a deterministic inclusion, which is stronger than a mere
comparison of the two probabilities. At a NORMAL stop the queried odd edges
of colour 1 have boundary \(a\triangle b\), because its nominal residual
boundary is empty. If a and b are distinct, a finite graph with precisely
those two odd vertices contains an a--b path. This path lies in the actual
full positive support. If a=b, the connection is automatic. The total
four-mark parity condition then also connects x and y. Therefore
\[
 \{\hbox{normal stop}\}\subset E_{ab|xy}.
 \tag{ES8}
\]
There is a converse sector exclusion. Suppose \(E_{ab|xy}\setminus\mathcal A\)
occurs. The positive component U of a,b is disjoint from the positive
component of x,y. Every nominal charged vertex stays in the explored odd
core rooted at a,b, hence in U: an odd reveal attaches a vertex through a
positive edge, while two even reveals create no new charge. Every queried
edge is incident to U. Consequently a positive x--y path in the other
component remains unqueried, and stays in the remaining graph throughout.
The actual remaining colour-1 boundary is the nominal boundary toggled by
\(x\triangle y\). Toggling the surviving x--y path supplies a feasible
completion of the nominal boundary. Colour 2 is unchanged and feasible.
Thus no original-infeasible branch can be reached. This argument uses a path
in the remaining GRAPH; it need not lie in one specified colour. When x=y
the empty path supplies the same argument. Therefore
\(K\cap E_{ab|xy}\subset\mathcal A\).

The finite algorithm terminates, and KS proves the corresponding fixed-scale
critical termination. Hence \(B:=E_{ab|xy}^{\,c}\subset K\). Combining both
inclusions with ES6--ES7 yields the exact disjoint decomposition
\[
 \boxed{\quad
 \mathsf Q_4(B)=\frac{2-2\delta}{c},\qquad
 K=B\mathbin{\dot\cup}(K\cap\mathcal A),\qquad
 \mathsf Q_4(K\cap\mathcal A)=\frac{l}{c}.
 \quad}
 \tag{ES9}
\]
Killing does not generally equal failure of connection: its remaining
probability \(l/c\) consists exactly of killed all-four-connected records.

For \(\delta<1\), both conditioning events below have positive probability.
The convention for total variation is \(\sup_A|P(A)-Q(A)|\). Since \(B\subset K\),
the conditional law on K is an exact mixture of the conditional law on B
and a law on the disjoint event \(K\setminus B\). Therefore
\[
 \boxed{\quad
 d_{\rm TV}\bigl(\mathsf Q_4(\cdot\mid K),\mathsf Q_4(\cdot\mid B)\bigr)
       =\frac{l}{2-2\delta+l},\qquad
 \mathsf Q_4(\mathcal A\mid K)
       =\frac{l}{2-2\delta+l}.
 \quad}
 \tag{ES10}
\]
These are laws of the SAME complete marks/currents/nominal-query experiment.
They do not compare coloured laws after applying a source switch. The two
alternative two-component pairing sectors have equal mass and exhaust B.
Thus their conditional weights inside B are exactly one half each.

Along any sequence on which \(\delta\to0\), ES2 and ES7--ES10 prove
\[
 \mathsf Q_4(K)\to2/3,\qquad
 d_{\rm TV}(\mathsf Q_4(\cdot\mid K),\mathsf Q_4(\cdot\mid B))\to0,
 \qquad \mathsf Q_4(\mathcal A\mid K)\to0.
 \tag{ES11}
\]
The positive extinction probability has a precise alternative-pairing
origin. It is not a positive four-point collision probability. This statement
neither proves that such a vanishing-defect sequence exists nor produces a
positive lower bound for \(\delta\).

## 4. The source amplification that a transfer would have to pay

For the original P22 experiment let \(L_{j,k}\) be its nonnegative extinction
loss at query k. Only actual remaining-graph bridges contribute. Define a
probability on original records with one distinguished queried bridge by
\[
 \widehat\mu_1(d\beta,k)
     =\frac{L_{1,k}(\beta)}{V(2-2\delta+l)}\,\mu(d\beta).
 \tag{ES12}
\]
The denominator is positive when \(\delta<1\). On its support put
\(A_k=L_{1,k}/L_{2,k}\), with \(A_k=+\infty\) if \(L_{2,k}=0\).
For every deterministic finite \(L>0\),
\[
 \boxed{\qquad
 \widehat\mu_1\{A_k\le L\}
 \le\frac{L E_\mu\sum_kL_{2,k}}{E_\mu\sum_kL_{1,k}}
 =\frac{Ll}{2-2\delta+l}
 \le\frac{L\delta}{2-2\delta+l}.
 \qquad}
 \tag{ES13}
\]
The proof is just \(L_{1,k}1_{A_k\le L}\le L L_{2,k}\), followed by
nonnegative summation; no moment of the query count is needed. In particular
on a vanishing-defect sequence, A tends to infinity in probability under
THIS explicitly extinction-weighted law. For any deterministic
\(L_R\delta_R\to0\), its mass below \(L_R\) tends to zero.

SE11 identifies A exactly as the ratio of the two source-inserted side
potential products, including its \(t^{1-2r_j}\) parity factors. SE17's
equal-anchored-source case has \(A\le t^{-2}\) and is covered by ES13. This
does not say that amplification diverges with high probability under the
unweighted original record law, nor that many bridges are present. It
quantifies why fixed-source killed-tail integrability cannot be promoted to
a source-scale-uniform upper comparison with the initially vacuum colour.

## 5. Critical passage and the actual scope of the failed route

At criticality fix real R and the complete original Gaussian w_R first.
For each finite tuple, KS supplies almost sure termination and the exact
killed-prefix mass; its fixed-path tilt constants are not uniform as marks
separate. Complete rooted-current localization gives finite marked total
components. On each completed finite record, the event E and the nominal
stopping/killing decisions are determined in sufficiently large genuine
free boxes; finite deleted-graph feasibility stabilizes as in KS. Thus the
inclusion ES8 and finite switching event identity have their actual
fixed-tuple critical meaning.

Next restore the full Gaussian source at this fixed R. The fourfold product
of source coefficients is summable; correlations are at most one. This pays
the marked mixture tails for both source laws. KS pays the unbounded
extinction response before using ES7, rather than relying on total-variation
localization alone. ES9--ES13 now hold for the full fixed-R critical laws.
Only after these laws have been constructed is R allowed to grow. No growing
outer-box/source-scale exchange, SQ assumption, or uniform query-time moment
is required by these identities. ES11 and the last assertion in ES13 have
the additional explicitly stated hypothesis \(\delta_R\to0\).

The relevant NPG experiment samples an original single-current native odd
component S independently of fresh Ising spins and Gaussian noises, and
compares its hard-pinned posterior with the unpinned Gaussian posterior.
Its original source-plus-vacuum comparison component C is an independent
third object. Neither \(\mathsf Q_4\mid K\) nor \(\widehat\mu_1\) is any of
these laws. ES10 shows in addition that restricting the positive killed
mass to actual four-mark collision keeps at most an l-sized budget. Thus
this P22 positive mass, by itself, supplies no positive liminf for NPG's
whole-process posterior gain or its unweighted covariance-discrepancy
integral, and no noncircular defect floor.

The full SR proof was checked for a different positive input. SR3 gives a
shared-root TWO-sourced full-positive-union law conditioned on an augmented
component's visit; SR22--SR25 give positive mass windows in those specified
laws. Their coupling to a one-current native S is in the direction
\(S\subset C\), which transfers upper moments. SR26's lower meeting
certificate correctly retains the native occupation probabilities in its
numerator. Its fixed-coupling connected-path calculation SR29--SR31 already
proves that positive native normalized mass and bounded first three mass
moments can coexist with defect tending to zero. We obtain no missing native
occupation, actual remaining-boundary energy, or spatial meeting lower
bound from these inputs. Replacing one of these laws by another is not a
remaining algebraic simplification.

## 6. A separate finite exact calibration

The new [checker](../check/source_extinction_pairing_separation_exact.py) was
run by the author through `uv run --offline python`; its actual final stdout
is [saved here](../check/source_extinction_pairing_separation_exact.json).
It imports no peer code. Each edge has the five analytically summed
two-current categories (double-even absent, double-even positive, odd/even,
even/odd, odd/odd), with respective weights
\(1-t^2,t^2,t,t,t^2\) after removing the common cosh factors. Thus there is
no integer-count cutoff. Independent parity-partition sums compute the
second/fourth spin moments and each actual remaining-graph variance.

The singleton, unequal-weight edge, triangle and square fixtures have
756 compressed configurations in all and 3,912 admissible four-mark atoms,
including every repeated tuple. Exact Fraction calculations passed the
pairing partition, \(B\subset K\), ES6, ES7, ES9, and the collision budget.
The finite fixtures do not prove the critical passage or any scale lower
bound; the arguments above do. There were two author executions: the first
checked the weaker collision upper bound, and the second additionally
asserted the proved pointwise sector exclusion and exact collision equality;
both passed with the same displayed values. No old P22 checker was rerun.

The new content here is ES8--ES13: an exact law-level dissection of the P22
positive response and its forced amplification escape on a putative
vanishing-defect branch. The original three-dimensional positive amplitude,
fixed-power full scaling limit and conformal covariance remain unresolved.
