# Complete nonauthor review of HET73: a ferromagnetic hub edge and cubic compensation

**Unit:** Ising 3.3.5. **Natural batch:** 73.
**Reviewer:** `/root/resume_slp_reception`.
**Decision:** PASS for all frozen HE1–HE22 and every unnumbered mathematical,
source and finite-scope statement. Required mathematical fixes **0**, required
source fixes **0**, required scope fixes **0**. This supplies **one new complete
nonauthor mathematical vote**, finalized by actual final readback and external
handoff. The original full 3D non-Gaussian conformal-limit goal remains **OPEN**.

## 1. Independence and exact scope actually reviewed

The authors are `/root/resume_cdf_reception` and `/root`, each supplying zero
independent votes. I neither participated in HET formation nor read its draft
or derivations before the frozen assignment. I started reading HET only after
the formal final publication-preparation handoff for the separate UTH71 batch.
This is a nonblind nonauthor mathematical review within the same team, not
institutional independence. No author-side check is counted as a review vote.

I was the independent reviewer of direct predecessor UTH71 and earlier RSC2,
CKG67 and CPD69, and a mathematical coauthor of MCS63 and STPL64. Those roles
are disclosed. The old UTH review vote remains attached to UTH; it is not
transferred or counted a second time as evidence of the new hub-edge theorem.
The new proof, including the two degree-three boundary statements, is checked
here on its own stated assumptions.

The actual frozen main is 12,680 bytes / 333 LF, SHA-256
`d25b236afc53ab74d5a3797b94cfee7ee446ddc4627ec679c1e1a9804671002f`,
Git blob `c1fdbdba96cf60692c8d7cdaad1ce5b9b4978842`.
The source is 15,467 bytes / 191 LF, SHA-256
`b1e35b2f5a2b6863223d225a21f1720dbfe0f22fe3b15f3dabfe0d57ec089917`.
The author freeze is 3,545 bytes / 84 LF, SHA-256
`067eaa86fde25f75abbbe6cf5fd916562f064a883cf0bab8ae690fc4a5f767d7`.
I actually read all three completely, together with the formation gate,
root's actual reading control and the entire final three-change text diff.
The evidence gives genuine untruncated ranges and output identifiers.

All mathematics below was checked by hand. Byte and JSON verification is
administrative and does not stand in for proof or FULL semantic reading.
No mathematical program, simulation, enumeration, CAS, old checker, or received
helper was executed. AGENTS2 was not read; no old frozen object was modified.

## 2. Original experiment and finite graph: HE1–HE4

The full graph is exactly two hubs, n >= 2 leaves, all positive finite
leaf-to-hub couplings A_i and B_i, and one finite hub coupling J_0 >= 0.
J_0=0 is explicitly allowed. No additional vertices, leaf edges, negative hub
couplings, or zero leaf-edge limit are included. The field is zero and the
boundary is free. Rates are the complete original finite nonnegative q,
including the hubs, and the source w is the complete original nonnegative one.

The source-plus-vacuum integer-current law retains positive even counts and
both physical marks. Repeated source labels cancel parity but do not remove
the marked component. Raw zero expressions are interpreted without illegal
normalization. On this stated connected positive leaf graph, correlations
needed as denominators are positive; finite full spin support also supplies
the strict inequalities used in the repeated-source interface.

The new claim is the entrywise sign of the full ordered K and the consequent
adapted fixed-root retained cubic six. Adaptation qF <= w enters only in the
final chain estimate. The result includes roots with zero rate, provided
F_k > 0. Neither a PSD assumption on the deletion difference nor optimality
of the bare upper constant is introduced.

## 3. Partition weights and the complete raw branch: HE5–HE10

I independently summed over the four fixed hub-spin assignments. Agreement
has weight exp(J_0) P_+, disagreement exp(-J_0) P_-, giving exactly the
normalized partition in HE6 and the parameters pi,b in HE5. Conditional leaf
means s_i,d_i are unchanged after the hub spins are fixed. Thus all displayed
hub-leaf and distinct-leaf correlations retain their stated form with the
new pi,b. Positive leaf couplings and J_0 >= 0 imply 0<b<pi<1.

For the branch containing h1 but excluding h2, the new hub edge crosses the
component boundary. Both current counts on it must be zero, so its factor
is exactly one. It cannot acquire a cosh(J_0) factor on this event.
Each source leaf has its original odd-times-even factor sinh(A_i)cosh(A_i).
A non-source leaf contributes either sinh(A_l)^2 inside the component or
cosh(B_l)^2 in the complementary vacuum pair. Their sum is z_l^+ z_l^-.
The opposite branch swaps A and B. These are sums of all relevant integer
counts, including positive even ones; they are not parity-support surrogates.

Since pi b=P_+P_- divided by the square of the full weighted denominator,
P_+P_-/Z^2=4 pi b. The two hub-edge exponential factors cancel in that product.
Multiplying the source-edge factors therefore gives exactly HE9's two raw
branch masses. They are masses under G_ij Q_ij; division by g_ij is required
only to call them probabilities. The subsequent covariance keeps those
normalizations and cancels them against g_ij^2.

Two distinct leaf sources cannot connect without a hub. The two hub-to-third-
leaf variables are supported on mutually exclusive single-hub branches, so
their joint moment is zero. The retained-leaf averages are a_l,b_l and their
product is x_l/4. Subtracting their mean product proves the exact negative
coefficient -c x_i x_j x_l in HE10. It remains symmetric in the three leaf
slots even with arbitrary imbalance and a positive hub edge.

## 4. Directed repeated-source coefficient: HE11–HE15

Under the marked vacuum-pair law Q_ii, both hubs survive precisely when the
marked component is the singleton {i}. Its probability is Z_minus_i^2/Z^2;
the complementary graph retains the original hub edge. Multiplying the
induced-graph product of hub-to-j correlations by this probability gives
HE11 exactly. In every other branch at least one hub variable is identically
zero. No induced hub correlation is divided out.

The general RSC2 mean identity E_Qii T_kj=G_kj-G_ij G_ki gives HE12 without
changing current law. Subtracting the two means' product from HE11 yields
g_ij^2 times pi^2(1-s_i^2)-b^2(1-d_i^2). I hand-expanded the cancellation
using u=s_i s_j, v=d_i d_j, g=pi u+bv and pi+b=1. The intermediate term
-pi^2 u^2+b^2 v^2+2g(pi^2 u-b^2 v) equals (pi-b)g^2 as asserted.

The new part is (pi/b)^2=exp(4J_0)(P_+/P_-)^2. The i factor cancels against
(1-s_i^2)/(1-d_i^2), leaving exactly the product over l != i in HE13.
Consequently E=exp(4J_0), not exp(2J_0), is the correct factor. The omitted
index is the source i, so the directed coefficients cannot be interchanged.
Setting J_0=0 recovers the UTH formula algebraically.

The lower bound g_ij >= pi sqrt(x_i x_j) remains valid for opposite signs
of d_i and d_j. It follows from b<=pi and the nonnegative square difference
(s_i |d_j|-s_j |d_i|)^2. All terms in the finite product expansion are
nonnegative. Writing E times that product minus one as E-1 plus E times
the remaining terms gives HE15, including its extra (E-1)theta_i term.
The omitted j linear term and higher terms are nonnegative, so their removal
has the correct inequality direction. No optimality is claimed for this step.

## 5. Ordered compensation, strict remainder, and all roots: HE16–HE19

For each unordered three-leaf set the six directed rate-and-theta monomials
have product (q_i q_j q_l)^6. Every theta appears twice in the numerator and
twice in the denominator. AM–GM is applied only after this complete grouping;
no individual ratio is discarded. This proves HE17 with the E-enhanced
distinct-leaf payment and the separate polynomial P term. Zero rates satisfy
the same inequality without division by rates.

I checked every type in the hub cross entry's ordered sum. A hub source
deletes its corresponding root, hence one entire variable vanishes. If a hub
is the column with two distinct leaf sources, the cross-hub correlation to
that column is identically zero: every component deletes at least one hub.
Thus this case is zero covariance, not an unjustified inference from a zero
joint moment alone. The all-distinct leaf terms are exactly -c S.
Among repeated leaf slots only (i,i,j) survives, with coefficient q_i^2 q_j;
the other placements delete the column. No multiplicity three is inserted.
All other repeated slots, including original hub rates, remain in the
nonnegative general-graph RSC2 remainder.

The exact decomposition followed by HE17 gives HE18 with coefficients
c(4E-1), 4c(E-1), and the unchanged nonnegative hub remainder. For n=2 the
distinct triple sum is empty. If J_0>0 and at least two leaf rates are positive,
the P term is strictly positive since theta_i,x_i,x_j,c are all positive.
This proves the stated strict lower bound but is not a zero-set classification
or a necessary condition for a positive K entry.

The UTH local transfer lemma explicitly allows an arbitrary remaining core;
the hub edge lies inside that core. With one hub deleted the edge itself is
absent from the complementary graph and has zero crossing current, so the
local pendant retention calculation is unchanged. With both hubs retained,
the fixed-hub conditional-spin identity still holds with the original hub edge.
With both deleted the off-root columns vanish. Distinct-root local retention
independence is used only on the appropriate single-hub branch.

Setting the transferred root rates to zero removes only zero source terms
or nonnegative root-column covariances. The remaining same-graph sum obeys
HE19. Hub roots use coordinate vectors, and equal roots use variance sums.
The full-q comparison restores all original rates. Thus the hub cross sign
and the diagonal variance signs imply every physical root entry in HE3.

## 6. Original full-source retained bound: HE20 and finite boundaries

CDF's original matrix equality contracts with the complete original w to
give HE20. It is an exact finite identity before adaptation. HE3 and w>=0
make its final subtraction favorable. The original qF<=w gives GD_q F<=F;
nonnegative matrix iteration gives the third iterate bound. Only F_k>0 is
divided out, so no positivity of q_k is required.

M and tau are nonnegative, and tr(AB_D^2) is a sum of products of nonnegative
entries. No PSD claim about B_D is needed to obtain the bare upper bound.
All-zero q gives zero fees; channels without F_k>0 are not normalized.
The proof uses finite-model positive denominators and does not assume a
uniform correlation gap or a uniform parameter bound over the graph family.
J_0=0 is a permitted specialization throughout, with its E-1 term zero.

The lower bound is within a fixed model: pi,b,c and correlations themselves
vary with J_0. It does not prove monotonicity of K between different models.
The frozen manuscript's final clarification expressly retains this distinction.

## 7. The degree-three boundary calculations: HE21–HE22

For three equal positive neighbor couplings, the odd permutation-symmetric
conditional mean has linear-sum and triple-spin terms. Substitution at +++
and ++- gives 3a+c=tanh(3J) and a-c=tanh(J)=u. Solving by hand with
tanh(3J)=(3u+u^3)/(1+3u^2) gives
a=u(1+u^2)/(1+3u^2) and c=-2u^3/(1+3u^2), exactly HE21.
Permutation and spin flip cover all remaining assignments. The strictly
negative, nonzero triple coefficient prevents the same exact formula from
being represented using only the three single-spin terms. This is a local
algebraic obstruction to that transfer formula, not a negative complete-K
example or a prohibition of every possible degree-three argument.

If one neighbor is deleted and two remain, summing a retained zero-field
root gives 2cosh(A sigma_1+B sigma_2). The ratio of the equal- and unequal-
spin factors is cosh(A+B)/cosh(A-B), yielding the stated effective coupling
one half of its logarithm. Its hyperbolic tangent is tanh(A)tanh(B), by the
sum-and-difference hyperbolic identities. It is strictly positive for A,B>0.
A deleted root supplies no such additional edge; the remaining core
correlation can therefore depend on whether this root survives. The old
degree-two pendant argument cannot simply ignore that change.

Neither calculation assigns a new current-branch probability, supplies a
complete-K counterexample, or claims a general series-parallel graph theorem.
Their exact limited interpretation in the manuscript is correct.

## 8. Actual direct sources, reading attribution, and finalization

The necessary original CDF CF1–CF21 interface was actually read at lines
1–420 in this session, and RSC2 was actually FULL437 read. UTH main392,
source220, freeze115, its review pair252/306 and actual author acceptance
pair91/300 plus author gate163 were all previously actually FULL read by me
in their own review and reception stages. These are explicit same-session
reads, not invented fresh FULL reads of every ancestor for HET. In particular
CDF934 is not claimed newly FULL, and no prior vote replaces the new proof
inspection above. Current direct bytes remain equal to those read identities.

My own administrative replay resolved all 12 selected original carrier nodes
against 13 actual direct objects. It separately reconstructed source13,
prefreeze15 and formation16 protections. The source14, freeze2, formation4
and root-control1 current descriptor occurrences all match actual bytes.
The UTH gate's selected acceptance fields match the real gate, and the root
reading record matches its original control. The source does not substitute
the earlier root main read for a new final full read: it accurately records
the earlier full333 plus the complete final text delta. I read that delta
myself and bind it as a supplemental reviewer input; no root act is signed
by me. The three edits change acceptance status and exclude a cross-model
monotonicity interpretation, without changing a mathematical formula.

The 17-object base protection digest is
`361e99def53d7d214051d2bcb63fae470de5fce1d74c072bcc9c0298e72182c5`.
The 12-route digest is
`50fed993eec6449f249e850f6a089aaae31a2f62ddff0e2c1183141632e7a4a0`.
The actual instruction cache identities are used; they are not falsely
identified with canonical repository bytes lacking one terminal LF.
No unrelated recursive ancestor replay or foreign helper execution occurred.

At save time, this review and its evidence still await their own actual
post-save FULL reads. A separate genuine external gate will subsequently
record those completed reads, repeat the current input checks, and bind the
final review pair and supplemental delta. This statement is closed by that
later handoff, not by rewriting frozen files or inventing a future read.
Author reception and publication are not pre-signed by this reviewer.

**PASS at the complete stated finite scope, 0 required fixes, one new
nonauthor vote after actual final handoff. General K/Kw signs, bare-six
sharpness, original weighted exit/Hessian/nonlinear costs, and the original
full 3D conformal scaling-limit problem remain OPEN.**
