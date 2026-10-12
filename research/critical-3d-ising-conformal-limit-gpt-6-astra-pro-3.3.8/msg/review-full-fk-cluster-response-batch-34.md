# Complete nonauthor review: full FK cluster response, batch 34

Unit **Ising 3.3.8**. Date: 2026-10-12 UTC.
Reviewer: **/root / Lacia**.
Sole mathematical author of the reviewed manuscript: **/root/linear_response**.

**Verdict: PASS for the entire frozen manuscript, FH1–FH32 and all
unnumbered arguments. Mandatory corrections: 0.**
This is one complete internal nonauthor review, not external certification
or another vote for any predecessor. The original problem remains OPEN.

## 1. Exact objects, actual reading and independence

The target is [the FH manuscript](../work/full-fk-cluster-response-batch-34.md):

- 544 LF / 22559 bytes;
- SHA256 176e5bdc9e65c1779b7d616dbcec8b2765816e9124611e2c3d13340444b5b549;
- Git blob 7e2857636973a31d2dda42f9385ef59c10450a8f.

I actually read every line in two complete, unclipped displays:
LF1–280 and LF281–544, after the author had frozen the above main.
I then read all of the handoff
[formation record](formation-full-fk-cluster-response-batch-34.md),
312 LF / 16316 bytes, SHA256
4868719dbc910944613848481fd16f704984f7383aab7b6b2b5b6c45f349c4ae,
Git blob a8f142511b952bf6b43e4ad8242ec29538e14214.

The author's message records its actual final full544 self-read followed
by metadata checks and the separate clock 14:59:23 UTC. Formation Section6
records the earlier full298 self-read and subsequent 15:03:51 UTC.
The author separately reported a complete final312 read after that append,
identity/link/control checks and 15:04:28 UTC. I received those reports;
I do not claim to have witnessed those author's tool displays.
My own full312 read is distinct from that report.

Before freeze I received candidate descriptions, selected the combined
scope and supplied a pointer to the P67 comparison source. I supplied no
formula derivation, proof construction or repair. A keyword navigation
during drafting displayed five matching lines from the then-unfrozen FH
file; it was not a full draft read or proof contribution. The actual
complete mathematical reading above occurred after the544 freeze.
I did not modify the main or its handoff formation.

The following review reconstructs all new steps. It adopts BP's already
paid covariance inequality and the recorded original-history/Gaussian
inputs with their exact source scopes; it does not promote a proposed
source-cluster or observer mechanism into an additional premise.

## 2. Graph conventions and complete kernels: FH1–FH6

The finite setting permits parallel edge copies, arbitrary positive
finite beta, nonnegative source weights including zeros, and disconnected
deleted graphs with all vertices retained. The constants
t=tanh(beta), p=1-exp(-2beta), a=min(t,1-p) obey 0<t,p<1 and a>0.
Thus c_l=t(1-p)a^(2l-2) is positive for each finite retained path length.

The quantities M_H and S^H use only H bits even when the sampling law is
phi_J for J containing H. The bound W^2 controls all source-square sums.
The complete loss ell=G_E-G_H and outside response rho=E_E I_H-G_H have
the exact difference ell-rho=E_E(I_E-I_H). Both vanish on the diagonal.
FK comparison, or the increasing positive density in FH5, gives
0<=rho<=ell. This is an entrywise statement, not a matrix-order assertion.

I checked the block density directly from Edwards–Sokal. Given old J
bits, average independent fair signs of their clusters in the product
over B of (1+t sigma_a sigma_b). This gives exactly D=sum_C t^|C| I_partialC,
including every cyclic subset and loop constant. Normalization gives the
actual Z=E_J D, with 1<=Z<infinity. Subtracting old expectations gives
FH6 for the same fixed S^H. Every summand is a covariance of increasing
functions under the actual phi_J and hence is nonnegative.

## 3. Parity collapse and conditional connection: FH7–FH10

If u,v are in distinct J clusters, toggling the marks at those two
vertices makes every cluster even precisely when these were the only
two odd A-clusters. If u,v are already connected, the leading
(1-I_uv) vanishes. This proves FH7 pointwise, also when a mark already
equals u or v. Empty A gives (1-I_uv)I_uv=0 as required.

The numerator N=sum_C t^|C| I_(partialC triangle {u,v}) is the same
cluster-sign expansion with the insertion sigma_u sigma_v.
Conditioning on old J-open bits contracts their components; conditioning
on J-closed bits removes those interactions up to constants independent
of the quotient spins. The remaining graph has the actual B copies.
Its Ising two-point function is therefore N/D, which by the actual
Edwards–Sokal coupling equals the conditional B-connection probability.
This verifies FH9 without replacing the conditional law.

For FH10, BP5 is applied with one and the same fixed u,v,P for every
subset C. Inserting FH7 into the complete sum leaves the single factor
N. Multiplying and dividing by the pointwise D, applying the true
marginal D/Z, and then conditioning on J bits gives exactly the last
line of FH10 under phi_(J union B). The H masses and J-disconnection
event are measurable at that conditioning step.

No normalizer disappears without this change of integration law.
No sample-dependent choice of path is made. The final event has two
distinct H clusters, so source-pair diagonals contribute zero. Existing
source coincidences only affect symmetric differences and do not add
an extra parity mark. The previously reviewed BP constant is preserved.

## 4. Whole K, ordered restoration and the entrywise ratio: FH11–FH13

Setting J=H and B=K makes the upper law in FH10 exactly phi_E. This
proves FH11 with the actual restriction of that one full FK sample.
For ordered blocks, each increment instead has its own upper law
phi_(J_i union B_i). Telescoping the fixed S^H proves FH12; replacing
those intermediate laws by phi_E would not be licensed by this proof.

For the entrywise statement, use BP12 itself with source anchors
u=x, v=y. Its two anchor events are then identically true, leaving
Cov_H(I_xy,I_A)>=c_|P| E_H Xi_(A;x,y).
The same full parity collapse yields rho>=c_|P| E_E(I_E-I_H).
Since ell=rho+E_E(I_E-I_H), elementary rearrangement gives
rho>=c_|P| ell/(1+c_|P|), as written in FH13.

That constant depends on a genuinely existing retained x-to-y path.
There is no assertion when that path is absent and no uniform
long-distance constant. The finite series obstruction from BP33 is
therefore respected. Supremums are of already integrated scalar
bounds; no common-sample maximum is inserted into these expectations.

## 5. Exact avoiding-cluster comparison: FH14–FH16

Let T be all endpoints of K, including endpoints of zero history
queries. If C avoids T, no K edge is internal or incident to C.
Thus an exact H cluster C is unchanged after adding K, and conversely
a full E cluster C has the same H restriction. This proves FH14.

Under phi_H, an exact cluster event C_H(x)=C forces its boundary closed
and its interior connected. Summing all connected interior configurations
leaves the outside free FK law; the single cluster-count factor for C
is constant. All marks entering D_K lie outside C. Consequently the
conditional expectation of the true marginal density numerator is
E_(H_negC) D_K, proving the probability ratio in FH15.

Deleting the internal/boundary H edges of C can only decrease the
expectation of the increasing function D_K. Hence this ratio is at
most one. Impossible cluster events have zero probability under both
laws by FH14. Summing the disjoint exact-cluster events containing
x and y establishes FH16 on a finite graph. No adaptive coupling
preserving every remote cluster is assumed or needed.

## 6. Complete loss, not only a lower certificate: FH17–FH20

The avoiding contribution under the full law, whether expressed using
full or H connections, is the same a_E by FH14. Therefore
E_E I_H=a_E+b_Hplus, G_H=a_H+b_Hminus and G_E=a_E+b_E.
Subtracting gives both exact decompositions FH18 with
delta=a_H-a_E>=0.

Together with the previously paid kernel nonnegativity this proves
all FH19 inequalities, including the retained hit-surplus bound.
Multiplying ell<=b_E by nonnegative ordered source weights and summing
gives exactly the full-cluster square mass in FH20. Its law is phi_E,
with clusters independent of the separate original history in the later
average. The retained hit bound instead has K-dependent H clusters;
the manuscript correctly does not treat those as independent of K.

These facts prove a true upper bound for the entire physical variance
loss and hence its outside response. They do not identify the loss
with a proposed common-sample disagreement support.

## 7. Infinite-volume passage and countable objects

For each assertion, K, blocks, paths and the summable source are fixed
before taking the increasing free boxes at the original beta_c.
Each fixed pair connection converges in the monotone free FK coupling:
a true limiting connection has a finite path witness. This applies
simultaneously to a fixed full sample and its H restriction.

Differences/products of finitely many such convergent indicators pass
even when nonmonotone. The marked finite partition stabilizes, paying
the parity-polynomial passage. D and Z are bounded for each fixed
finite block and Z>=1; W^2 pays the source summations and covariance
limits. No uniform W_N or exp(|K_h|) integrability is being used.

For the upper bound the proof passes FH17 hit events, each a finite
union over T of conjunctions of fixed-vertex connections. It does
not need convergence of the exact entire infinite-cluster event from
FH15. Taking connection minus hit then passes the avoiding probabilities
and the exact FH18 decomposition as well.

All infinite cluster sums have countable nonnegative terms and are
bounded by W^2. Infinite clusters are permitted and still have finite
source mass. The proof therefore does not assume absence of infinite
critical FK clusters or exchange its box limit with a growing N.

## 8. Original history, full FK potential and tails: FH21–FH27

The history prior remains w_x w_y G_E(x,y) pi_(x->y)/V.
The adopted visit bound and active-endpoint inclusion give
V(K_h) subset V_h+B1 and nu(a in V_h)<=F(a)^2/V.
Diagonal histories stay empty; zero-query endpoints are covered through
their actually visited active endpoint. This justifies the seven-point
B1 and, by a countable union bound, FH23 for finite or infinite C.

Fixing the auxiliary full FK sample makes each of its clusters
deterministic for this original nu calculation. Tonelli then proves
FH24. The upper bound Q_w<=V uses q_w<=1 and E_E S^E=V, not an
unproved history-length or cluster-size moment.

For any real M>=0 the expected square mass of clusters with size
at most M is exactly V-T_w(M). On those clusters
q_w<=min(1,7M F_*^2/V), proving both lines of FH26. Infinite
clusters enter the tail. This splits the dominating Q_w, not the
physical response into an asserted independent cluster sum.

FH27 is a legitimate probability measure after integrating both
omega and C: its total mass is E_E S^E/V=1. Its geometry marginal
is (S^E/V)phi_E, not phi_E alone; this is a normalized way to report
FH24, and is not substituted for either the original history or the
unbiased FK expectation in that formula. The two displayed expectation
identities follow directly from its definition.

## 9. Gaussian scales, necessity and far masks: FH28–FH32

FH28 uses the original variance normalizer A_N, not a claimed fixed
pure power. The credited PB input represents the full actual critical
covariance density, including the no-omitted-atom requirement.
Gaussian Fourier positivity, A_N^2>=c_G N^3 Gamma_N and
Gamma_N<=C N^2 yield the stated F_*^2<=1/(c_eff N) at every
real N>=4. FH30 and FH31 are direct substitutions with V=1.

Taking a liminf in FH30 for M_N/N->0 proves precisely FH32 along
the stated unbounded family. It is only necessary. The manuscript
does not prove that a positive size tail supplies an intersection,
retained split, positive response, or the original non-Gaussian field.
This review does not elevate that coarse cardinality condition to
a closed macroscopic-mass mechanism.

After h is fixed, testing z_h between zero and w_N leaves all history
weights and FK normalizers unchanged. Entrywise positivity gives
R_K(z_h)<=R_K(w_N)<=1. The stated outside-buffer mask is exactly
the old MB far observable. Countable supremums over finite prechosen
choices remain dominated, so original averaging needs no |K_h| moment.

## 10. Reviewer-specific source scope and checks

I previously completed the full BP564 review235 and the full MB408
review194, and actually read their author-acceptance appends in the
recorded stages. Their exact current bytes were verified in the
published B33 packet. This review does not add predecessor votes.
I was a PB18 mathematical collaborator and had read PB746 and its
complete review477; I do not present myself as a new independent PB
reviewer. During this continuation I newly read PB410–525 completely.

My previous actual SP coverage included all current677 and review652;
HS coverage remained main1–52 and166–450 plus complete review536.
The exact current/older-main bindings and inaccessible old blobs remain
as recorded in B26/MB32, without a claimed fresh old/current byte diff.
I newly fetched/read SP1–180 at pin63a39a234d604e289221b6c7de66893e6e23f8b2,
blob eb56daf5ed8006712e83bbf71421c4c724e27535. I also newly fetched/read
MH1–240 at pin e2b23524f92a8807ac1993f75d6ca8f174e81fa8, blob
b6c3f672efa74661a22e5d0118b1b03fe135aea2, for a separate history-law
exploration. No new full MH or full SP/HS review reading is claimed.

The P67 final intake451 was fully received after the earlier cached
CB197 read; the other six underlying P67 sources were not thereby
fully read by me. Neither that intake nor the author's narrower CB197
comparison is an FH proof premise. New NG500–630 reading, private
cardinality-route deductions, and two public arXiv search result sets
are separate postfreeze exploration/navigation, not FH contributions,
additional proof assumptions or a complete primary-literature audit.
No new primary theorem was adopted from those search results.

All main definitions, FH1–32, unnumbered proofs, source/role statements,
counterexample boundaries, laws, normalizers and limiting orders have
been checked. No mathematical program, simulation, enumeration, CAS,
formal prover or old diagnostic rerun was used. Document checks use
Python only through uv run. Other units and frozen sources are read-only.

**Final verdict: complete PASS, mandatory repairs 0.** The original
fixed-power, all-positive-real-mesh, unique non-Gaussian field and all
mixed moments, full OS/clustering and finite-image Möbius/SCT obligations
remain unresolved. Author acceptance must be recorded only after the
author actually reads this complete review.

