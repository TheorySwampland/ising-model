# Independent review of the low-branching support budget

Research date: 2026-10-08. Unit: Ising 3.3.1.

**Verdict: pass at the stated scope.** A fixed sufficiently small
positive bound on the fraction of induced vertices of degree at
least three gives an exponentially vanishing original likelihood
moment, uniformly for \(1\le q\le101/100\). The family includes
cyclic supports and all lengths and positions. Its count-subdensity
entropy can be removed from the remaining horizon-specific entropy
question. The complementary high branch-density event has
asymptotically full original bulk mass, but its entropy is not bounded
and no positive fourth defect is established.

This review binds the complete [author proof](low-branching-support-budget.md),
LB1–LB27 including LB21a, **21,351 bytes**, SHA256
**0400ba6c94e097961e3ebb8eee61d737e16b59c94549b90291429cff7f7683bc**,
Git blob **8450dac03f86b39b0cc15fcb72c76109187a8665**.

Publication whitespace check by the coordinator: exactly one trailing space
on the blank line in LB20 was removed. Reinserting that byte reproduces
the reviewed 21,352-byte author object, SHA256
`d18bf8dc46bd6516a3b643393286a6495da26f56ad342fbd91ed62133362f852`,
Git blob `d6667ce3909d6ed312ca2b7f6fe09511e9095cb1`, exactly.
All mathematical text and the review below are unchanged.
The [source record](../input/sources/low-branching-support-budget.json)
records the adopted inputs. The reviewer independently reconstructed
the activity and graph-count estimates before reading the complete
scratch proof, then read the complete manuscript and the final
LB21a addition. The probability corollary LB21a was identified during
this review and incorporated by the author; its derivation is recorded
below rather than presented as a separate new independent finding.
No new
finite-graph enumeration or numerical test is used as proof or claimed
as validation here.

## 1. Exact source convention and spanning-tree activity bounds

The source pair law and the plane-source law remain the original
laws, with the original finite-graph normalizers until the free-volume
limit. The likelihood is the unnormalized positive-contact bulk
subdensity with respect to the original plane law. The plane endpoint
sum is ordered and retains every diagonal mark. The fixed positive
profiles have opposite supports, so any contributing connected
vertex set has \(\ell=|S|-1\ge4R\).

The color count LB5 is the CS5 identity: for a fixed connected total
multigraph, the incidence matrix has rank \(|S|-1\), giving precisely
\(2^{M-|S|+1}\) color allocations and then the factor \(2^{-\ell}\).
Repeated endpoint marks correspond to empty parity but remain roots.
There is no omitted partition factor.

For a fixed spanning tree \(T\), fix every off-tree multiplicity.
Its parity leaves a prescribed even boundary on \(T\); a tree has a
unique edge-parity configuration with that boundary. Every tree edge
is required to be occupied, so its weight is either
\(E=\cosh(2\beta_c)-1\) or \(O=\sinh(2\beta_c)\). Since \(E<O\),
the sum on tree edges is at most \(O^\ell\). Each of the \(g\)
off-tree edges contributes \(e^{2\beta_c}\) after its unrestricted
multiplicity sum. A connected positive support contains a spanning
tree; summing over all \(\tau(G)\) choices can only overcount.
Thus
\[
 2^{-\ell}\tau(G)O^\ell e^{2\beta_c g}
 =\tau(G)e^{2\beta_c g}
                 (\sinh\beta_c\cosh\beta_c)^\ell
\]
is exactly the stated upper bound. This proof does not require a
support-preserving switching inequality.

For one diagonal plane mark, retain positive even total currents on
one spanning tree and zero currents on every other edge. The same
color factor gives
\(2^{-\ell}E^\ell=\sinh(\beta_c)^{2\ell}\).
This proves LB7 even in a cyclic induced graph. The source sum has
at most \(n^2\) ordered pairs, so LB8 follows from the fixed source
supremum norms. No path-only geometric summation is used in this step.

## 2. Exterior weights and the nonlinear likelihood moment

In a finite box containing the full ambient collar,
\[
 m=\ell+g,\qquad b=6n-2m=4\ell+6-2g.
\]
Retaining independent even currents on every crossing edge gives
one factor \(\cosh(\beta_c)^b\) in the vacuum partition function.
Retaining even currents on all internal edges gives
\(Z_G\ge\cosh(\beta_c)^m\). These use disjoint edge sets. After
squaring the partition ratio the exponent is
\(-2(m+b)=-2(5\ell+6-g)\), as in LB9.

Combining this with the activity numerator gives the per-edge factor
\[
 (\sinh\beta_c\cosh\beta_c)\cosh(\beta_c)^{-10}
                   =t(1-t^2)^4.
\]
The remaining excess factor is
\(\tau(G)e^{2\beta_c g}\cosh(\beta_c)^{2g}\).
For \(q\ge1\), the exact atom identity
\[
 E_{Q_p}[L_{uv}^q;C=S]
       =Q_{uv}(C=S)L_{uv}(S)^{q-1}
\]
then gives the factor
\[
 \tau(G)^q e^{2q\beta_c g}\cosh(\beta_c)^{2g}
                   [t^{2-q}(1-t^2)^4]^\ell .
\]
In particular the exponent of the last hyperbolic-cosine correction
is \(2g\), not \(2qg\). The polynomial factors are
\(n^{2q}\) and \(R^{-2q-5/2}\): the latter is
\(R^{-9/2}R^{-2(q-1)}\). This checks both lines of LB10.
Zero-density atoms contribute zero and require no division by a zero
bulk weight.

## 3. Induced graph count and a fixed positive density threshold

The degree sum gives
\(2g-2=\sum_x(\deg_G(x)-2)\le4B\), including the pure-cycle case
\(B=0,g=1\). The bound on spanning-tree count is simply
\(\tau(G)\le\binom{\ell+g}{g}\). Its entropy exponent is
\(\ell\zeta(g/\ell)\), and
\(\zeta'(x)=\log(1+1/x)>0\) for \(x>0\).

Choose an anchor in the nonzero bulk-source support and one canonical
spanning tree for each set. The anchor has at most \(C_uR^3\)
choices. Removing induced edges cannot create tree vertices of larger
degree, so the tree has at most \(B\) branch vertices. Its number of
unrooted leaves is at most \(4B+2\). The rooted vertices having at
least two children number at most \(B+1\). Therefore the preorder
offspring word has at most \(5B+3\) non-unary entries; the proof's
larger \(5B+6\) bound is valid.

Each non-unary entry has at most six possible values. For a chosen
word, edge directions have at most
\(6^{d_{\rm root}}5^{\ell-d_{\rm root}}
 \le(6/5)^6 5^\ell\)
choices. Counting invalid words, repeated sites, incorrect child
orders, or extra nearest-neighbor chords only enlarges this count.
A valid embedded tree determines its entire vertex set, and that
vertex set determines the induced graph. Consequently no separate
choice of chords and no factor such as \(n^{2g}\) is missing.
This is a count over all of space; the anchor removes the translation
freedom without imposing a bounding box.

For \(\ell\ge6/\varepsilon\), both
\(g/\ell\le3\varepsilon\) and
\(5B+6\le6\varepsilon(\ell+1)\) hold. With
\(0<6\varepsilon<1/2\),
\[
 \sum_{k\le6\varepsilon n}\binom nk6^k
 \le6^{6\varepsilon n}
        \sum_{k\le6\varepsilon n}\binom nk
 \le e^{n\eta(6\varepsilon)}.
\]
The usual lower-tail binomial entropy bound is valid with the
integer part of \(6\varepsilon n\); no omitted polynomial factor is
needed in LB14.

The strict path constant \(\lambda_*<1\) is an already certified
input. Each additional contribution in \(\Omega(\varepsilon)\)
tends to zero as \(\varepsilon\downarrow0\). Hence one fixed
\(\varepsilon_*>0\) and one \(\Theta<1\) work throughout the stated
\(q\)-interval. The exponent from \(n=\ell+1\), rather than
\(\ell\), contributes only the fixed factor \(e^{\eta}\).
Multiplying LB10 by the support count gives
\[
 C_{q,L}R^{1/2-2q}
               \sum_{\ell\ge4R}(\ell+1)^{2q}\Theta^\ell.
\]
The geometric tail is at most \(C_qR^{2q}\Theta^{4R}\).
This proves the stated \(R^{1/2}\Theta^{4R}\) bound. Its constants
may depend on the chosen positive threshold and the strict gap;
neither depends on \(R\). Finite excess without a branch-density
bound would not give this argument, since arbitrary trees have
excess zero.

## 4. Entropy decomposition and the order of limits

The elementary bound
\(x\log_+x\le x^{q_*}/(q_*-1)\) is sufficient for LB19.
For the contact-count pushforward, the reference distribution
\(q_k=Q_p(M=k)\) is unchanged. Conditional Jensen applies to
\(L_{uv}1_{\mathcal A}\), not to a conditional or renormalized
likelihood. It gives exactly the first bound in LB21.

For \(a,b\ge0\),
\[
 \phi(b)\le\phi(a+b)
 \le\phi(a)+\phi(b)+(a+b)\log2,\qquad
 \phi(x)=x\log_+x.
\]
Integration uses the total bulk positive-contact mass at most one.
Thus the additive error is at most \(\log2\), with no unknown
conditioning mass. Since the low-family count entropy tends to zero,
the stated equivalence of the two \(o(\log(1/\delta_R))\) conditions
is valid along a vanishing-defect branch. Almost-sure finiteness of
the actual critical source components is an explicitly inherited
input when the remaining positive-mass records are described solely
as finite supports of branch density above the threshold. The
low-family estimate itself concerns finite records and does not
require proving that finiteness again.

For LB21a, the \(q=1\) moment is exactly
\(Q_{uv}(E_{\rm low},M>0)\), with no factor from conditional
normalization. The original zero-contact bound
\(Q_{uv}(M=0)\le C/L\) is given independently of any entropy
premise in [horizon-entropy-clearing-criterion.md](horizon-entropy-clearing-criterion.md),
Section 2; that passage was read again. Thus
\[
 Q_{uv}(E_{\rm low})
   \le C_LR^{1/2}\Theta^{4R}+C/L.
\]
Here \(E_{\rm low}\) and the chosen \(\varepsilon_*\) do not depend
on \(L\). Taking the selected-radius limsup at each fixed \(L\),
then increasing \(L\), proves that this bulk probability tends to
zero. This does not choose a patch size \(L(R)\), and the constants
\(C_L\) need not be uniform in \(L\). Together with the inherited
finite-component screen it proves asymptotically full mass on the
high branch-density event. No vanishing-defect assumption or HE5
entropy condition enters this corollary. It says nothing about that
event's likelihood ratio relative to the plane law.

For each fixed \(R,L,S\), genuine free boxes eventually contain the
full collar. The exact finite normalizers and closed-record
probabilities then converge. Only after this fixed-atom passage are
the original infinite-state normalizer estimates used. Nonnegative
countable summation in the original law comes next, followed by the
selected-scale limit in \(R\). This avoids an unjustified uniform
collar bound at a finite outer boundary and does not interchange a
support-family sum with the outer limit by an assumed UI estimate.
The patch factor \(L\) remains fixed.

## 5. The unrestricted tree majorant really has the stated boundary

For \(q\ge1\), convexity of the power function gives
\((\sum_{i=1}^K a_i)^q\le K^{q-1}\sum_i a_i^q\).
Using at most \(n^2\) endpoint pairs and then their coefficient
suprema proves LB23. The source restrictions can first be kept;
dropping them later is an explicit enlargement.

On a tree the combined activity/exterior weight before the marked
distance factor is
\(z=t^2(1-t^2)^4\) per edge. In the relaxed coordinate-slot tree
model, a side branch, including its first edge, has generating
function \(T=z(1+T)^5\). The power-series solution is the smallest
nonnegative root. Setting \(s=T/(1+T)\) gives
\(z=s(1-s)^4\), which is increasing through \(s=1/5\).
Since the certified critical bound has \(t^2<1/5\), the relevant
root is exactly \(T=t^2/(1-t^2)\). The side-branch sum is finite.

A distinguished backbone of length \(j\ge1\) has six initial choices
and five subsequent choices. Its two endpoints have five side slots
each and its internal vertices four each, giving \(4j+6\) slots.
Its relaxed base term is consequently
\[
 \frac65(1+T)^6
        [5zt^{-q}(1+T)^4]^j ,
 \qquad 5zt^{-q}(1+T)^4=5t^{2-q}.
\]
This independently checks the exact cancellation LB27. The removal
of \(n^{2(q-1)}\ge1\) at this point is understood as taking a smaller
nonnegative sum to demonstrate divergence of the relaxed majorant.
It is not a claim that deleting that factor preserves a termwise
upper bound on the actual moment. Restoring the factor cannot restore
convergence.

The final proof's finite high-temperature argument is correct:
every odd-boundary edge set contains a self-avoiding source path;
deleting that path leaves a disjoint even edge set. Summing over
paths overcounts, and each residual positive even sum is bounded
by the full even partition sum. Thus
\(G_H(x,y)\le\sum_{\gamma:x\to y}t^{|\gamma|}\).
The resulting uniform susceptibility bound when \(5t<1\) passes
under free exhaustion. The adopted critical bubble divergence,
together with \(0\le G^2\le G\), contradicts such a bound at
criticality. It follows that \(t_c\ge1/5\), so
\(\mu_1\ge1\) and \(\mu_q>1\) for \(q>1\).
There is no need to identify the relaxed slot-tree susceptibility
with that of the actual cubic model.

This proves failure of this unrestricted upper-majorant summation
method. Its relaxed objects admit collisions, chords, unrestricted
endpoints, and no enforced plane contact. Their divergent sum does
not show that the actual induced-tree moment or entropy diverges.
The manuscript's distinction is mathematically necessary and is
preserved.

## 6. Reading boundary and remaining original obligations

The full final [induced-path proof](induced-path-likelihood-budget.md)
was read again for this audit. Its exact \(\beta_c\) certificate and
strict \(q\)-interval were previously independently audited in
[review-induced-path-likelihood-budget.md](review-induced-path-likelihood-budget.md);
no rerun of that arithmetic or new primary FSS inspection is claimed
here. The final [cyclic proof](connected-support-separator-obstruction.md)
and its color count were independently reviewed in
[review-connected-support-separator-obstruction.md](review-connected-support-separator-obstruction.md).

The [contact-count proof](contact-count-entropy-reduction.md),
C14–C16 and the surrounding definitions, was read for the
unchanged-reference decomposition. The independently established
zero-contact localization in the horizon proof, Section 2, was
checked for LB21a; its conditional entropy conclusion is not used.
The critical bubble-divergence
input is the same Duminil-Copin–Panis Theorem 1.8 recorded in
[augmented-iic-infinite-overlap.md](augmented-iic-infinite-overlap.md),
Section 1; it is reused only to infer divergent susceptibility in
the high-temperature comparison. The earlier critical-component
finiteness screen is retained at its stated scope. These adopted
inputs are not replaced by the finite combinatorial argument.

The theorem removes a fixed positive low-branch-density family from
the actual remaining count-entropy question. That low-density family
has vanishing original bulk probability; the complementary family
has probability tending to one. An entropy estimate for this
branching-dense remainder, a positive original fourth amplitude,
all-scale uniqueness and the full conformal/OS target remain unproved.
The original O1–O5 problem is not solved. Only this new review file
was written by this reviewer; the author revised the main proof
separately, and every peer manuscript remained unchanged.
