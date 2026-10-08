# Non-author review of source-extinction pairing separation

2026-10-08 UTC. Ising 3.3.5, batch 18. Reviewer: root (Lacia). Author:
peer_survey_b. Verdict: PASS for the precise statements and inherited
critical-passage assumptions in the frozen manuscript. No mathematical
correction remains required.

The review is nonblind: the reviewer assigned the question and saw the author's
outline and progress messages. The reviewer did not supply the author's
sector-exclusion argument or write its checker. The review reconstructs the
complete proof, rather than counting agreement with an abstract as verification.
It is an internal non-author review, not external peer review.

## 1. Frozen object and actual reading

The reviewed [main manuscript](source-extinction-pairing-separation.md) has
15,443 UTF-8 bytes, SHA256
747423b7d7a5b0bb23a84773360f56cbf6713eab0f66fecd58ee05bbc25e0cb8
and Git blob 4a1be4ba84f75a622f75e97221bc2bc19768674a.
It contains ES1--ES13 and six sections. The reviewer read the entire initial
manuscript and then the entire final manuscript. The sole requested correction
was an ES5 typesetting comma, now the intended \(1+2\,1_{\mathcal A}\);
the proof and calculation were unchanged.

The following complete peer manuscripts were read at main
48a729d15f7fff5f7a7746963349c7dfac334e9e:

| Input | Full reading and immutable identity |
| --- | --- |
| Ising 3.3.1 SE | work/ns-two-color-source-extinction.md, SE1--SE25, 25,476 bytes, blob 856a4607086825f041d1aa055ded9d78caf8a3f5, SHA256 00037fab80f2b801e7df54305e346d9c0df03be53f3786bdf8050684da154c1a |
| Ising 3.3.1 KS | work/killed-source-critical-passage.md, KS1--KS11, 17,637 bytes, blob 4a6364627a0be2342d4c55373f211c8c0470926e, SHA256 02442e4616a29df4418a4bb0e3f8c465c247ae44a659abf51932d4240da0e6eb |
| Ising 3.3.4 SR | work/shared-root-source-splitting-batch17.md, SR1--SR31, 29,883 bytes, blob 4ea05ef25c6de8851f465e191bbe4da0d314fa91, SHA256 db9a07e1f6e3d3ab315bde2100a121cdaacab01d67bc2aca8e9fd01481ab246d |

Large raw responses were split and read without omitted middle sections.
The peer SE/KS prefix calculation and stated critical-current construction
are adopted at their actual scope. The reviewer checked the local algebra,
stopping construction, bounded path-tilt mechanism and fixed-scale ordering
used here. This is not a new full reading of their primary-paper ancestry,
nor a claim that every peer review or earlier manuscript was reread.

The new checker was read in full, including its independent parity partition
and the five-category current enumeration. Its final JSON output was read in
full. The two recorded mathematical executions are the author's runs; the
reviewer did not rerun the script or any old peer checker.

## 2. The two source laws and their normalizers

ES3 sums to one because its unnormalized four-mark mass is
\(EX^4=cV^2\). All four marks are ordered physical labels, including coincident
ones. Their symmetric difference gives a current boundary but does not delete
their multiplicity from connectivity events.

For each fixed tuple the total-support switching identity is

\[
 Z_{abxy}Z_0 E^{abxy,0}[1_{E_{ab|xy}}f]
   =Z_{ab}Z_{xy}E^{ab,xy}f.
\]

After multiplying by \(w_aw_bw_xw_y\), its respective normalizers are
\(cV^2\) and \(V^2\). This gives the factor \(1/c\) in ES4.
The admissible observable here depends on the total record. The coloured
nominal query killing event is not such an observable. The manuscript
explicitly keeps this restriction and later proves its killing assertions
without applying a colour switch to that event.

Every positive component has an even number of physical mark occurrences.
For example, two coincident occurrences contribute two to this count even
though they disappear from the boundary. The only mark partitions are
one four-block or two two-blocks. Thus the sum of the three pairing indicators
is one off \(\mathcal A\) and three on \(\mathcal A\), including all diagonal
tuples. Taking expectations gives

\[
 3/c=1+2\mathsf Q_4(\mathcal A),\qquad
 \mathsf Q_4(\mathcal A)=\delta/c.
\]

Since \(\mathcal A\subset E_{ab|xy}\), the same lawful total-record switch
gives \(\mathsf Q_{ab|xy}(\mathcal A)=\delta\).
Removing \(\mathcal A\) from any specified pairing event leaves mass
\((1-\delta)/c\). ES5--ES6 are exact.

## 3. The first-killing normalization and the deterministic separation

The first-colour source perturbation in KS changes the actual boundary to
\((abxy,0)\), while preserving the original NOMINAL initialization \((ab,0)\).
This distinction is necessary for ES7--ES9.

For one feasible original prefix, multiplying its original probability by
the forbidden shifted numerator cancels the original remaining source
denominator. The result is the changed-source mass of the corresponding
first-killed cylinder. Those cylinders are disjoint. After the original
ordered \((a,b)\) mixture and the additional \(w_xw_y\) sum, the original
normalizer is \(V\), while the changed four-mark normalizer is \(cV^2\).
Consequently

\[
 \mathsf Q_4(K)=E_\mu\mathcal X_1/(cV).
\]

Using the inherited SE/KS extinction identity gives ES7. The proof does
not silently normalize by \(V^2\) twice. The finite initial connected-graph
assumption ensures the source ratios are defined; disconnected initial
graphs would require SE's missing-source correction and are not included
in this general statement. The singleton calibration is the connected
one-vertex case. It has \(\delta=1\) and is excluded from the later
conditional-law assertion that requires \(\delta<1\).

The normal-stop inclusion is a path argument, not a comparison of
expectations. The queried odd first-colour subgraph has boundary \(ab\)
when the nominal residual source has vanished. It therefore connects
distinct \(a,b\). When \(a=b\), their physical self-connection is automatic.
The total four-mark even-parity condition then forces \(x,y\) to be connected.
This proves normal stop is contained in \(E_{ab|xy}\).

The stronger exclusion on \(E_{ab|xy}\setminus\mathcal A\) is also valid.
Let \(U_0\) be the positive component containing \(a,b\). Every nominal
charged vertex remains in \(U_0\): an odd revealed edge can transport charge
only through a positive edge, and even revealed parities create no new charge.
Every queried edge is therefore incident to \(U_0\). A positive \(x\)--\(y\)
path in the other component is never queried. In the remaining graph,
toggle that path on the actual first-colour parity configuration.
Its actual residual boundary differs from the nominal boundary by \(xy\);
the toggle supplies a feasible nominal completion. The second-colour
boundary was not changed and remains feasible. Thus killing cannot occur
in this sector. The path need not have one specified current colour, because
only feasibility in the remaining graph is at issue. The empty path handles
\(x=y\).

The finite algorithm terminates. At criticality KS pays termination for each
fixed marked tuple. Hence there is no third nonterminating event, and
\(B=E_{ab|xy}^c\subset K\). Together with the preceding exclusion and
\(\mathcal A\subset E_{ab|xy}\), this gives the exact set decomposition

\[
 K=B\mathbin{\dot\cup}(K\cap\mathcal A).
\]

Subtracting the calculated \(B\) mass from ES7 gives
\(\mathsf Q_4(K\cap\mathcal A)=l/c\). No independence or conditional
monotonicity is presumed in this subtraction.

## 4. Total variation and extinction-weighted amplification

For \(\delta<1\), \(B\) has positive mass and \(B\subset K\).
Conditional on \(K\), the law is a mixture of the conditional law on \(B\)
and a law on the disjoint set \(K\setminus B\). With total variation defined
as the supremum over events, its exact distance from the first component is
the second mixture weight:

\[
 d_{\rm TV}\bigl(\mathsf Q_4(\cdot\mid K),
                \mathsf Q_4(\cdot\mid B)\bigr)
 =\frac{\mathsf Q_4(K\setminus B)}{\mathsf Q_4(K)}
 =\frac{l}{2-2\delta+l}.
\]

The same fraction is \(\mathsf Q_4(\mathcal A\mid K)\).
These are conditional laws on the same coloured marked experiment.
This is not a total-variation comparison of two laws after an untracked
source switch. The two alternative pairing sectors each have probability
\((1-\delta)/c\) and exhaust \(B\), so each has conditional weight \(1/2\).
Together with \(0\le l\le\delta\), all limits in ES11 follow under their
explicit hypothesis \(\delta\to0\). They do not prove existence of that
sequence or a positive defect floor.

The normalization in ES12 is the complete expected first-colour loss,
\(V(2-2\delta+l)>0\). Under this specified loss-weighted bridge law,
\(L_1 1_{\{L_1/L_2\le L\}}\le L L_2\). The convention \(L_1/L_2=\infty\)
when \(L_2=0<L_1\) removes no positive weighted mass. Nonnegative summation
and the second loss identity prove ES13 without a query-count moment.
The diverging-ratio conclusion holds only in this weighted law. It is
not a high-probability statement in the unweighted original P22 law.

## 5. Fixed-scale completion and source boundaries

The critical passage has the right order. At a fixed real \(R\) and a fixed
finite tuple, KS's bounded finite-path parity tilts transfer finite
complete rooted components from the adopted critical vacuum construction.
The original nominal exploration has finite lifetime within those marked
components. Feasibility after finitely many deleted edges stabilizes in
large genuine free boxes: a feasible finite-source connection has a finite
witness, while a genuine component parity obstruction persists.

The relevant connectivity event is localized by a complete finite marked
component, not by weak convergence of a bare finite cylinder. This matters
for the decomposition involving \(B\) and \(\mathcal A\).
For fixed \(R\), the full fourfold Gaussian source product is summable and
spin correlations are bounded by one. This pays the tuple-mixture tails
after the fixed-tuple construction. KS separately supplies the integrability
of the unbounded extinction response needed for ES7; record localization
alone would not supply it. Only after completing these steps may \(R\)
increase. The argument neither needs SQ nor claims a bound uniform in
source separation or query duration.

The full SR reading supports the manuscript's source distinctions.
Its positive complete/shared-root mass windows concern their own exact
laws. Its native meeting numerator retains native occupation probabilities.
Its connected-path SR27--SR31 already exhibits positive normalized native
mass with a vanishing fourth defect. ES does not claim that general
obstruction as a first discovery. Nor does it replace the original native
hard-record law by \(\mathsf Q_4\mid K\), by \(\widehat\mu_1\), or by a
complete-cluster visit-conditioned law.

## 6. Finite calibration and final verdict

The final checker has 6,342 bytes, SHA256
984a89be02fa25acf1ca8873f3e8edecc537c7a6e7c91db1f85c477e34165185,
blob 018d2d5901811fd6be2fd54d5808bd9f06e528d5.
Its saved output has 2,457 bytes, SHA256
ccd1c63f8984f06107343792aacad1055d09a7b3d41c59cc21258a567b49a813,
blob 120b4020d71226d008c66c2ca7d826969bd14dd1.

The analytically summed two-current categories have weights
\((1-t^2,t^2,t,t,t^2)\) after removal of the common cosh factor.
They distinguish double-even absence from positive even support, so a
parity-only connectivity substitution is not hidden in the check.
The independently evaluated parity partition supplies correlations and
remaining-graph variance. The original nominal exploration checks actual
remaining-graph feasibility, and the mark loop retains repeated labels.
The four fixtures have 756 compressed candidates and 3,912 admissible
four-mark atoms. The final exact Fraction output reports every fixture PASS.
The author's two runs checked the initial bound and its subsequent
pointwise/equality strengthening; the reviewer counts neither as an
independent mathematical rerun. The infinite critical passage is analytic.

ES8--ES13 establish a precise new dissection of a positive P22 response:
on a putative zero-defect branch, its order-one killing mass lies
asymptotically in alternative pairings, while its actual four-mark collision
fraction vanishes. This is useful negative information about that proposed
transfer. It does not weaken the need to prove a positive original-native
witness, a nonzero fixed-power full scaling limit, or higher conformal
covariance. PASS is restricted to this stated result.
## 7. Later P23 source discovery and overlap boundary

After the above review and author object had been completed, a publication
refresh found Ising 3.3.1 P23, commit
4825e9fab40d862f52de04ed085cb2b318fd624c, published at
2026-10-08 16:59:47 UTC. The reviewer then read the complete
work/ns-marked-extinction-localization.md (ME1--ME33, 24,179 bytes,
SHA256 d030bd204397f08a4d59e4a08c5986859a78fa5f49aaff20aa220757783ba53a,
blob f11045beddaf1d943b3d9d513d5c3c92d28e0863), and the complete
work/review-p23-marked-island.md (34,747 bytes,
SHA256 63518c71050d490eda156e6be5195afbcb1512ecb7ffdc5971ed015ffd9da675,
blob e7fb7e01ec6e2609a7018e42b88c36af1bd2b7c0).
The source paths belong to research/critical-3d-ising-conformal-limit-gpt-6-astra-pro.
They were not inputs read before the frozen ES proof.

P23 ME10--ME12a already establishes that the expected first-extinction
four-mark marginal is dominated by the mass-two cross-Wick measure,
with exact missing mass \(2\delta-l\) and normalized probability TV
at most \((2\delta-l)/2\). ME17 explicitly identifies the same KS
first-killing kernel with its original nominal charges. Accordingly
the general asymptotic alternative-pairing explanation has a prior
published counterpart when ES is published; it is not claimed as a
first observation of this unit. The report and source ledger record
this late discovery and concurrent independent overlap.

The complete-record statements reviewed in Sections 3--4 are distinct.
P23 explicitly restricts its domination to the four-mark marginal,
not the joint coloured record. ES proves the deterministic sector
identity \(K=B\mathbin{\dot\cup}(K\cap\mathcal A)\) under the same
complete coloured law, identifies \(l/c\) as its killed-collision mass,
and obtains an exact conditional-law TV value
\(l/(2-2\delta+l)\). Its reference \(\mathsf Q_4\mid B\) is not
the four-mark reference \(\Xi/2\). ES13 concerns the response ratio
at a loss-weighted selected bridge; P23 ME28--ME31 concerns its
query horizon. Neither inference is a joint-history domination by
independent pair-current histories.

This later source note changes attribution, not the frozen ES formulas,
model assumptions or PASS verdict. It adds no unrecorded P23 checker
execution and does not treat a full reading of P23's review as a new
full audit of all its primary sources. The original unweighted
native-information and positive-defect lower bounds remain unpaid.
