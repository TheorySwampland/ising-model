# Independent full review of the history-score and local-stress manuscript

**Unit:** Ising 3.3.10.  
**Batch:** 12, 2026-10-11.  
**Reviewer:** /root/sct_annulus.  
**Author under review:** /root/history_stress.  
**Read baseline:** 36dd5e1c01205d9a62dc71c9704ccd316e4aabaa.  
**Initial complete manuscript:** [history-stress-response.md](history-stress-response.md),
Git blob `a0cf3feace02d7b3bb502768ed80de2fec6c2890`, 33,996 bytes, 771 lines.  
**Final reviewed mathematical freeze:** Git blob
`b08be55edc29b20434f05d4d7bddc1b8bcefdd58`, 34,758 bytes, 784 lines.  
**Current verdict:** PASS for HS1--HS30 with their stated assumptions,
after the full-label containment correction R1 and clarity correction
R2 below. The exact revision and its affected contexts have been read
back and independently checked; no unresolved objection remains.

## 0. Independence and what was actually reviewed

I did not derive, propose, or supply an estimate used in HS1--HS30.
Root assigned this review after my separate annulus manuscript was
frozen; root's message identified the scope and potential contact and
completion issues, not a mathematical solution. The HS author supplied
the frozen file and a list of matters to check. The discovery and proposed
repair of the label-scope issue below occurred during this review.
That ordinary review correction does not make this an author readback.

I read the complete frozen HS manuscript, including all displayed
formulas HS1--HS30, every proof, failure record, assumptions, source
ledger, and collaboration account. Its initial contents were preserved
separately in the author's scratch freeze. I reconstructed the finite
identities and estimates described below. I did not infer any result
from another manuscript's PASS label. No numerical experiment or old
checker was run: all issues here are exact formulas or quantifiers.

The local review also retains the task's full distinction between
conditional fixed-source results and the original full real-mesh,
non-Gaussian, fully conformally covariant field target. HS supplies no
new unconditional critical exponent or normalization. In particular,
the spatial lattice radius in HS18--HS19 is not substituted for the
macroscopic SCT radius in the mesh-first Ward limit.

## 1. Coupling-coordinate scores and the negative odd-query contact

### HS1--HS4: direct differentiation checks the actual experiment

For a fixed feasible history, its query support is fixed while
couplings vary in the strictly positive orthant. The numerator of
HS1 contains the product over queried odd edges and the vacuum HT
partition function on the graph with **every** queried edge deleted.
Queried zero edges do not appear in the odd product but do disappear
from the vacuum graph. Vertices remain present. These conventions
agree with the fully read EX algorithm and RN identity.

Writing \(t=\tanh\kappa_e\), I obtain the following numerator
logarithmic derivatives:

* unqueried edge: \(\mu_{\kappa,F_h}(\tau_e)-t\);
* queried zero edge: \(0=t-t\);
* queried odd edge: \((\log\tanh\kappa_e)'=\coth\kappa_e-t\).

The denominator derivative is \(r_{B,e}-t\). Thus HS4 is exactly
\(\partial_e\log\pi=m_{h,e}-r_{B,e}\). Summing the derivative of
the normalized finite history law proves the displayed zero mean.
The comparison is in the original coupling \(\kappa_e\), not in
\(\tanh\kappa_e\) or a current fugacity with different contacts.

The distinction between a probability covariance and the signed
source insertion in HS2 is correct. Its matrix \(C^B\) is the
Hessian of the logarithm of the positive unnormalized sourced spin
numerator, but the spin measure with density \(\sigma_B/G_B\) is
not positive. Positivity of that Hessian is not available.

### HS5--HS8: every contact and the source derivative survive

Differentiating \(m_{h,e}\) for fixed \(h\) gives the covariance
when both edges remain unqueried. A deleted coupling no longer
occurs in the fresh law. The only nonzero queried diagonal terms
are therefore

\[
 (\tanh\kappa_e)'=\operatorname{sech}^2\kappa_e,
 \qquad
 (\coth\kappa_e)'=-\operatorname{csch}^2\kappa_e.
\]

This independently verifies all four cases of HS5, including the
negative sign. In particular, the distinct-edge factorial record
cannot be extended to an equal-edge covariance formula.

Differentiating \(\mathbb E_\pi S_e=0\) gives

\[
 0=\mathbb E_\pi[J_{ef}-C^B_{ef}]
      +\mathbb E_\pi[S_eS_f],
\]

which is HS6. No term has been centered by a vacuum expectation
in place of its true sourced mean. For the actual source set
\(B=\partial e\), \(\sigma_B=\tau_e\) and \(\tau_e^2=1\)
give \(r=1/G(e)\) and \(C^B_{ee}=1-G(e)^{-2}\). A fixed positive
HT path gives \(G(e)>0\); the conditional expectation at one
endpoint gives \(G(e)\le\tanh(6\beta_c)<1\). This verifies the
strict negative witness in HS7 in the actual model, rather than
in a formal auxiliary covariance model.

Also \(\partial_e\log G_B=r_{B,e}-\mu\tau_e\), proving HS8
without a cancellation assumption. I checked BW5--BW9 directly:
the antisymmetric two-edge direction squares to the diagonal
distance-two tensor, the four-edge mixed direction gives the
plaquette tensor, and the generic shared-vertex Hessian has its
two additional first-derivative terms. The relation claimed in HS8
therefore retains normalized response contacts.

### Infinite-state qualification in Section 1

The manuscript correctly proves the score equations first in finite
boxes. For a fixed finite set of varied couplings in a compact
positive interval, the queried values \(\tanh\kappa_e\),
\(\coth\kappa_e\) and their derivatives are uniformly bounded.
A fixed source-connecting path set gives a uniform positive lower
bound on \(G_B\) once the boxes contain those paths. Hence the
fixed local \(r,S,C^B\) are bounded as well.

BW24 compares correlations under these finite coupling changes
with the original ones by a constant depending on the finite
variation budget. Applying the same finite switching and boundary
estimate with that comparison makes the later completion bound
uniform on the compact parameter set. Finite-history truncation
therefore passes the finite identities to the prescribed free
limit. This checks the stated limit argument without exchanging
an uncontrolled infinite derivative and sum. It does not assert a
dense deformation, a uniform raw-volume Hessian, or completion for
an arbitrary macroscopic number of perturbed couplings.

## 2. Visited vertices, arbitrary even lists, and queried zero edges

### HS9--HS12: switching and the factor one half

I reconstructed HS9 by fixing the total two-current multigraph,
labelling its copies, and recoloring a deterministic connecting
path between \(x\) and \(y\). On the switched side the second
current has source \(\{x,y\}\), so that connection is automatic.
The weight-preserving involution gives exactly
\(G_B\mathbb P^{B,\varnothing}(x\leftrightarrow y)
 =G(x,y)G_{B\triangle\{x,y\}}\).
For coincident endpoints the toggled set is empty and the
length-zero connection produces the identity, as stated.

Every actually visited vertex lies on an odd trail from a source.
After adding the independent vacuum current, its component has
an even number of original source vertices. On the visited event
that number is at least two. The bound

\[
 \mathbf1_{\{x\in V_H\}}
 \le\frac12\sum_{y\in B}
             \mathbf1_{\{x\leftrightarrow y\}}
\]

is thus pointwise before averaging. It proves HS11 with the
correct factor; applying it to a two-point source also gives HS10.

For a repeated even labelled list, choose one representative for
each vertex of its parity set \(B\). For its representative
\(i\), the remaining correlation in HS11 is represented by the
distinguished new label \(x\) and all original labels except
\(i\). M12 first pairs that distinguished label with some
\(j\ne i\), and M13 pairs the rest. Enlarging the representative
sum to all \(i\) is legitimate because every term is nonnegative.
The two ordered choices \((i,j)\) and \((j,i)\) cancel precisely
the factor \(1/2\). This proves HS12 with its unordered sum and
with every repeated label retained. If \(B=\varnothing\), the
algorithm makes no query and its left side is zero. No loss of a
factor, distinctness assumption on the original labels, or false
positive spin conditioning is present.

### HS13: zero-parity endpoints are paid separately

Every queried edge has at least one actually visited endpoint,
which gives the edge weight \(H(u)+H(v)\). Its unvisited endpoint
can lie off the occupied trail when the answer was zero. The
replacement \(w(x)+\sum_{u\sim x}w(u)\) therefore correctly
controls the full set of queried endpoints. Each edge is queried
once; at most six queries are charged to any visited vertex.
These arguments are independent of revisiting a vertex and of
the deterministic neighbor order.

This is a source-weighted query estimate. It is not an identity
between the queried set and the occupied current, nor an estimate
of its total mean without summing the actual attachment kernel.

## 3. Local free-deletion stress and the containment correction

### HS14--HS17 and HS20

For nonnegative couplings along an actual deletion path, the
derivative of a spin pair is its bond covariance. The finite
four-label inequality gives its upper bound by the two crossing
pairings, after the exact internal pairing has been subtracted.
All intermediate two-point functions are dominated by the
original \(G\). Integrating over the removed couplings gives
HS15 with its factor \(\beta\), including zero final couplings
and coincident spin labels. This is an inequality for the actual
difference of expectations, not the difference of two majorants.

For a random history, average that actual difference and use the
edge query bound HS13. The two local spin attachments multiply
the two source attachments, giving exactly \(\Xi\) in HS16 and
HS17. Prefixes use the same argument. Positivity permits every
nonnegative sum interchange, so no assumption on
\(\mathbb E|K_H|\) appears.

The recorded tensor in EX16--EX17 is also treated correctly.
After retaining the same queried constants in both fresh laws,
its terms are constants or spin pairs at endpoints of the same
actual star or plaquette. If one factor is queried the remaining
factor is one bond; if neither is queried the two adjacent bonds
multiply to their endpoint pair. Constants cancel between the
two normalized expectations. Thus HS19 retains the genuine
deletion mean, all diagonal/off-diagonal multiplicities, and the
raw coefficient sum \(\mathcal A(E)\), without an inserted
\(a^3\).

For HS20, split the queried event from the unqueried bond deficit,
then use HS13 and HS15. Since \(0\le m_e\le\coth\beta\),
\(\operatorname{Var}(m_e)\le\mathbb E(m_e-G(e))^2
 \le C_\beta\mathbb E|m_e-G(e)|\).
The score variance equals this variance. This proves the finite
local Fisher bound while retaining, rather than replacing, HS5.

### R1: the pointwise four-leg tail proof needs the full label list

In the initial freeze, the sentence before HS18 assumed only
\(B,r,s\subset Q_{R/2-2}\), and the sentence following HS19
again referred to \(B\). But \(\Xi_{\mathbf y}\) is defined
using the full repeated label list \(\mathbf y\), not only its
parity set. A pair of labels outside the inner cube may cancel
from \(B\) while still appearing in \(\mathcal H_{\mathbf y}\).
The displayed proof that all four attachments are pointwise of
order \(\mathrm{radius}^{-1}\) does not cover that configuration.

The smallest adequate repair is to require every label \(y_i\),
and all specified local endpoints, to lie in the inner cube in
HS18 and the last line of HS19. Then an edge outside
\(\mathcal I_R\) has both endpoints at comparable distance from
all these vertices. The IR bound gives four factors of order
\(j^{-1}\), at most \(Cj^2\) edges lie in a unit shell, and
\(\sum_{j\ge R}j^{-2}\le C/R\). All other pairing factors are
at most one. This directly proves the claimed tail with a constant
depending on the number of labels, not their positions in the
inner cube. The same finite tail plus a finite interior sum
justifies HS20 for each fixed source list.

An alternative would be to prove a uniform displaced convolution
bound, but no such extra argument is needed for the stated
application. I do not claim that the numerical inequality HS18
is false without the strengthened condition; the initial
pointwise proof had a scope gap. This review asks for the precise
condition that its actual proof establishes.

The same full-list convention must be stated in HS22 and HS24
where both distinguished attachments are treated as far from
the boundary. For completion of a fixed source set \(B\), one
can always choose its distinct canonical label list. Thus these
corrections do not strengthen the original fixed-\(B\) hypothesis
of HS23 or change its conclusion. The source-summed estimates
HS27--HS30 do not use the restricted pointwise tail to discard
Schwartz source contributions.

## 4. Completion on sampled scales and the all-integer tail

### HS21--HS23: no passage to unsampled meshes

Finite prefixes are finite parity cylinders, and their compatible
free limits exist by the CF/EX finite local RN argument. At any
finite query count, all queried edges remain within a finite
distance of the fixed source set. These observations justify
the infinite procedure without identifying nonlocal current
connection events by weak convergence. Noncompletion forces
departure from every finite cube because each visited vertex
has only six incident queries.

On an original mesh \(a\), take \(L=\lfloor1/a\rfloor\).
The plateau bump variance bounds \(\chi(L)\le C\mathfrak M
a^3/b_a^2\). MMS compares \(G(Le_1)\) to all points of a cube
of side comparable to \(L\). Its average therefore yields
\(G(Le_1)\le C\mathfrak M a^6/b_a^2\). With the full source
list in the stated inner cube (or the canonical list for fixed
\(B\)), the two distinguished boundary attachments each obey
this estimate. The boundary has \(O(a^{-2})\) sites, giving

\[
 G_B\mathbb P_B(V_H\not\subset Q_{8L})
       \le C_n\mathfrak M^2 a^{10}/b_a^4.
\]

The finite-box proof is uniform in its outer volume. First pass
each prefix to its cylinder limit, then increase the prefix.
This is the correct event limiting argument in HS22.

If \(\tau>6|Q_{8L}|\), the visited set cannot stay in that cube.
Together with
\(a^{10}/b_a^4=(a^{5/2}/|b_a|)^4\to0\), this proves
HS23 on the specified mesh set alone. A fixed positive lower
path bound for \(G_B\) permits division for each nonempty
feasible fixed \(B\). The decreasing tail \(q_{B,N}\) then
tends to zero along all integer query counts. An unbounded
sequence of original lattice radii suffices; there is no
interpolation of M0 to a missing mesh. Empty \(B\) gives the
empty history directly.

The result is almost sure finite completion and full countable
history mass. It is not a finite mean query count, nor a small
raw tensor error. At the target pure power the rate becomes
\(a^{4\Delta-2}\), exactly as written.

### HS24--HS25: the optimized local query count

Under the separately assumed pointwise bound with
\(1<\alpha<2\), the boundary estimate is
\(CR^{2-2\alpha}\). On the event of no departure from \(Q_R\),
charge every query, including its zero responses, to its visited
endpoint in \(Q_R\). Markov's inequality and HS13 give the
second term \(6N^{-1}\sum_{x\in Q_R}\mathcal H_{\mathbf y}(x)\).

For each of its two-attachment factors, Cauchy--Schwarz reduces
the inner sum to sums of \(G^2\) over a cube of radius \(2R\)
when the full source list is contained in the indicated inner
cube. Summing \(j^{2-2\alpha}\) produces precisely the three
branches of \(L_\alpha\). The remaining pairings are bounded by
one and only contribute a degree-dependent constant.

Taking \(R=N\) is legitimate for all sufficiently large integers
relative to a fixed source radius and gives HS25. In the first
regime both terms have order \(N^{-(2\alpha-2)}\); at
\(\alpha=3/2\) the logarithmic term dominates; above that
threshold the global attachment sum is finite and directly
bounds the mean query count. The fractional-moment statements
follow by the ordinary tail integral and have the correct strict
endpoints. No finite mean is claimed below or at that threshold.

The stated derivation \(\alpha=2\Delta\) from Theorem 4.1 of
the owned bubble note correctly requires full-small-mesh M0 and
the fixed pure power. That hypothesis is separate from the
sampled-scale condition HS21. I checked its actual MMS proof,
not only the theorem statement. The label containment and
\(G_B\) factor remain necessary in any uniform use for
mesh-dependent source locations.

## 5. Physical source sums and the exact weighted budget

### HS26--HS28 and R2

The absolute cube-majorant argument in WM5--WM7 and M9 gives
HS26 on the original mesh set, with
\(q_a=a^3/|b_a|\). Smoothness of \(|f_i|\) is not used.
In HS27 each of the two source legs gets one \(|b_a|\) from
its attachment \(h_i\); each paired remaining pair gets
\(b_a^2\) in \(V_{kl}\). The total factor is exactly
\(|b_a|^n\). All summands in this estimate are nonnegative,
so finite tuple/box/prefix truncations and the proven completion
justify the full sum at fixed mesh.

R2 asks that Section 5 explicitly declare a fixed even \(n\)
before HS27. The entire construction already has this meaning
in Section 2, and HS28 explicitly says even, but the local
statement should not leave an isolated odd-source reading open.
For \(n=0\) the history is empty and all left sides vanish;
the nonempty derivation concerns even \(n\ge2\).

EX20 bounds a changed recorded component by a constant times
its local query-hit indicators. Applying HS27 with the six
neighbor correction from HS13 and then HS26 gives
\(Cq_a^2\mathcal A(E)\). For a raw compact tensor this is
\(O(a^{2\Delta-3})\), as HS28 records. A microscopic mean or
volume factor has not been lost. This controls the record
difference, while HS16--HS19 separately control fresh-law
deletion. It does not identify either expectation with a
vacuum mean.

### HS29--HS30: four physical attachments and the normalizer

For two nonnegative tests, take the vertex weight in HS13 to be
\(h_\psi^2\), multiply by \(b_a^2 f(ay)g(az)\), and sum the
two-source inequality HS10. The source sums factor exactly as
\(h_f(x)h_g(x)\). This proves HS29 with no missing
normalizer or extra power of \(b_a\). The queried-endpoint
version uses \(h_\psi(x)^2+\sum_{u\sim x}h_\psi(u)^2\),
which matches the stated neighbor correction.

If the history mixture is made into a probability law by
normalizing its physical source weight, its denominator really
is \(V_a(f,g)>0\), and the bound must be divided by that exact
quantity. M0 alone provides no positive lower bound on it.
The zero-weight case is harmless in the unnormalized expression.
The fresh spin law in any subsequent experiment is
\(\mu_{K_h}\), not the original spin law conditioned on a
current event. This is explicitly preserved.

For HS30 I recalculated the lattice convolution at
\(b_a=ca^{3-\Delta}\):

\[
 h_f(x)\le C|b_a|a^{2\Delta-3}
 \left[a^3\sum_y(a+|ax-ay|)^{-2\Delta}|f(ay)|\right].
\]

The bracket is uniformly bounded by
\(C_f(1+|ax|)^{-2\Delta}\). Near its singularity the lattice
shell integral is uniformly finite since \(2\Delta<3\);
away from it, the Schwartz decay and the split relative to
\(|ax|/2\) supply the displayed far decay. Thus each physical
attachment is of order \(a^\Delta\), with its stated weight.
Multiplying four such attachments and summing lattice sites
gives \(a^{4\Delta}a^{-3}\), since \(8\Delta>3\) makes
the spatial weight integrable. Fixed neighbor shifts preserve
that bound. This verifies \(a^{4\Delta-3}\), including the
failure to vanish throughout \(\Delta\le3/4\).

At a fixed mesh, using the IR exponent one instead produces a
summable fourth power at infinity. That finite-mesh fact is
weaker than the uniform all-small-mesh rate and is not used to
change its assumptions.

## 6. Exact source audit and exclusions

The reviewer read the root-supplied current repository guide
in full, at blob `0f0b092d419aeb62b1cccce22a8c66929b38e05a`,
and the owned ENTRY.md, input/problem.md, and input/README.md
in full. No other unit or AGENTS2.md was read or modified. The
old local shared guide was not edited.

The following owned proofs, rather than their review labels,
were actually read for this review or had already been read in
full in the same batch before being used here:

* `source-exterior-response.md`: complete Sections 0--6, through
  EX24, including its query algorithm, all queried edge records,
  finite factorization, and finite-history RN/free limit. The
  Section 7 opening was also visible; no later unproved spin-law
  identification is imported.
* `current-fusion-response.md`: complete Section 6, the finite
  parity cylinder and finite-deletion RN limit.
* `bond-ward-response.md`: complete Sections 1--2, BW2--BW9,
  plus the complete finite-perturbation comparison and actual
  derivative passage BW23--BW27 in Section 5. Parts of the
  opening of Section 3 were visible but are not inputs here.
* `moment-transfer.md`: complete M1--M18 and their proofs,
  including collisions in the first-spin recursion, finite
  switching, pair majorants, and the original-mesh envelope
  qualification. No later virial assertion is used.
* `ward-matching-response.md`: complete Section 1, WM2--WM8,
  including the bump susceptibility and the translated-cube
  convolution bounds.
* `bubble-from-spin-normalization.md`: complete Sections 1--4
  and Theorem 4.1's proof, including the full-mesh versus
  same-subsequence qualifications.
* `sparse-upward-response.md`: complete Sections 1--3 and 7
  had already been read for the separate annulus work. For
  this review only its finite four-spin inequality and the
  IR/full-radius distinction are relevant; no inverse
  resolvent theorem is an HS premise.

Primary-source verification was also performed directly on
2026-10-11 at
[Duminil-Copin--Panis, arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2),
version 10 January 2025. I read the model and free-limit
definitions (1.1)--(1.3), infinity-norm convention, the precise
MMS comparison in footnote 1, and the infrared inequality (1.6)
for \(\beta\le\beta_c\). These match the actual free
nearest-neighbor model used in the manuscript. Other retrieved
lower-bound or regularity statements were not adopted. The
original historical MMS/IR papers were not reread. The HS
author's separate Peccot-source inspection was not counted as
my own inspection; the finite switching identity was instead
independently reconstructed above and from the complete owned
M proof.

No proof from the contemporaneous fresh-spin branch was needed
or used to verify HS29. It is a standalone weighted graphical
inequality. This review does not certify an adaptive-spin
theorem merely because that theorem might later consume the
budget.

## 7. Required changes and verification record

The initial freeze has one mathematical scope correction:

1. **R1, required:** HS18 and the final line of HS19 must
   require the complete labelled source list and local
   endpoints in their inner cube. HS22 and HS24 must use the
   same full-list convention, or explicitly use the canonical
   distinct list of the fixed source set. State that fixed-set
   completion HS23 is unchanged by the canonical choice.
2. **R2, clarity:** locally specify fixed even degree before
   HS27, and treat the empty-source case as the empty history.

I sent these precise requests to the author after completing
the full reconstruction. The author had already accepted the
R1 concern and agreed to preserve the original freeze while
waiting for the full review. No other unresolved mathematical
objection remains as of this review version. The verdict is
limited to the statements with their actual assumptions; it
does not upgrade M0, prove a common nonzero stress amplitude,
or close the original signed Ward/SCT problem.

### Final revision readback

The author froze the corrected mathematical manuscript as Git
blob `b08be55edc29b20434f05d4d7bddc1b8bcefdd58`, 34,758 bytes,
784 lines. I independently recomputed that identity and read the
entire old-to-new diff. It has exactly seven local changes: the
full-list assumptions before HS18 and after HS19; the canonical
list and optional fully contained list before HS22; the explicit
fixed-set completion clarification after HS22; the complete-list
source radius before HS24; the matching uniform-constant scope
after HS24; and the fixed-even-degree/empty-history convention
before HS27. No displayed formula or formula number changed.

These changes precisely implement R1 and R2. I read their complete
surrounding proofs in the full initial manuscript, then checked
each changed context against the reconstructed arguments in
Sections 2--5 above. The revised conditions now imply that every
attachment used in the pointwise far-field arguments is far from
the boundary. The canonical list leaves the fixed-\(B\)
completion claim unchanged. No stronger convolution estimate,
new conditional spin law, or unsampled-mesh premise was introduced.

**Final disposition: PASS for the complete revised HS1--HS30
manuscript.** The score contacts, source-weighted query bounds,
local deletion continuity, sampled-scale completion, additional
full-power tail, and physical weighted budget have been checked
with all of their hypotheses. The signed Ward and conformal-limit
obligations remain open exactly as stated. This review is frozen
for the author's complete readback; that readback does not count
as a second independent review.
