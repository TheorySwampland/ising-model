# FK overlap does not uniformly transfer to marked parity contact

Research date: 2026-10-04. Pinned remote main: `e6a6260ae7d473cecceb669884e48fe74e1c8c78`. Original obligation: O3, non-Gaussianity of the prescribed critical lattice limit. The attempted route was to turn the preceding numerical marked-contact signal into a lower bound by first controlling ordinary FK clusters and then resampling their affine parity subgraphs. This note disproves a natural UNIFORM conditional transfer premise, even with the correct same-source average, a fixed smooth source, cubic nearest-neighbour geometry, and volume-order overlap of the marked FK clusters. It also identifies the exact cut-rank data needed for a valid conditional lower certificate. No positive critical lower bound is proved.

The previous diagnostic archive is preserved separately; its 13 prepared file hashes were checked against its manifest. It remains an unpublished package, not a silently imported remote batch. Its simulations motivate the attempt but are not premises of any theorem below. See [pending-package record](../input/pending-rooted-contact-package.json). Historical proof/source/checker bytes and the CJN source warning remain unchanged. In particular no coupling monotonicity of Ursell functions is used.

## 1. Probability spaces and the source weight

Let G=(V,E) be a finite free zero-field ferromagnetic Ising graph, with 0<K_e<infinity. Fix w>=0, not identically zero, M=sum_x w_x sigma_x and V_w=E M^2. Write t_e=tanh K_e and let phi be FK-Ising with p_e=1-exp(-2K_e). In an FK support omega put W_C=sum_(x in C)w_x and S_2(omega)=sum_C W_C^2. Independent cluster colours give E_phi S_2=V_w.

Sample omega with density S_2/V_w relative to phi, choose a cluster with probability W_C^2/S_2, and choose two ORDERED endpoints a,b there independently with weights w/W_C. Given these, sample eta uniformly from

\[
 \mathcal A_{ab}(\omega)=\{\eta\subseteq\omega:\partial\eta=a\triangle b\}.
 \tag{1}
\]

Coincident endpoints are included. Affine parity classes on omega have size 2^(|omega|-|V|+k(omega)) whenever feasible; k counts isolated vertices too. The fixed-source FK/affine coupling is standard graphical material, recorded in Hansen--Jiang--Klausen [HJK, Proposition B.2]. For clarity its source-averaged normalization follows directly: after the tilt and endpoint choice, the marked FK weight is phi(omega) w_a w_b/V_w on {a connected to b in omega}. Dividing by the affine cardinality cancels the FK cluster factor. Summing omega containing a fixed eta gives

\[
 \Pr(a,b,\eta)=\frac{w_aw_b}{V_w Z_{\rm even}}
             \prod_{e\in\eta}t_e\,1_{\{\partial\eta=a\triangle b\}}.
 \tag{2}
\]

For example p_e/(2-p_e)=t_e is the edge ratio in that summation. Thus (2) is exactly the source-averaged odd part of one sourced random current, not an unweighted FK event.

Use two independent copies. Conditional on omega_1,omega_2 AND their chosen endpoint pairs, the two affine graphs are independent. Let Omega=eta_1 union eta_2, let H_odd denote a connected to c in Omega, and set

\[
 \delta=\frac{3V_w^2-E M^4}{2V_w^2},\qquad \theta=\Pr(H_{\rm odd}).
\]

The standard finite current identity [ADC, (3.11)] and the rechecked [same-source comparison](rooted-parity-corridors.md) give 2delta/3<=theta<=delta. These statements concern the COMPLETE physical source average. They are not statements conditional on arbitrary FK supports or on one fixed endpoint channel.

For ordinary, untilted independent FK supports, followed by the conditional marked draws just specified, a functional H has expectation

\[
 E_{\rm source}H=\frac{E_{\phi\otimes\phi}[S_2(\omega_1)S_2(\omega_2)H]}{V_w^2}.
 \tag{3}
\]

All later source averages use (3). No mixing assumption or Monte Carlo estimate enters it.

## 2. A cubic counterexample WITH the conditional source average retained

A proposed shortcut would assert that, once the two marked FK clusters have a large common vertex set and diameter comparable to the source scale, resampling eta_1,eta_2 retains marked meeting or one-step contact with probability bounded below independently of the supports. This is false even after averaging the marks with their CORRECT common source weights.

Take the full cubic nearest-neighbour box {0,...,L-1}^3 with L=4N and N>=2. Construct two FK supports:

* omega_- contains EVERY vertical z-edge in every (x,y) column, and any fixed spanning tree of the bottom plane z=0; it has no other edges.
* omega_+ contains the same vertical edges and a spanning tree of the top plane z=L-1; it has no other edges.

Each support is a spanning tree of the entire cube. There are L^3-L^2 vertical edges and L^2-1 plane edges, hence L^3-1 edges altogether. Both supports are connected, have degree at most six, have diameter at least L-1, and have the SAME full vertex set. Both marked FK clusters therefore contain every source vertex and overlap in all L^3 vertices. At every finite positive uniform coupling, including the exact beta_c on a finite box, these are possible FK configurations of positive probability. No numerical critical temperature is needed for this observation.

Put all source weight in columns/heights inside the middle region, at least two lattice steps from both special planes. Conditional on either spanning support, S_2=(sum w)^2, so all four endpoints are independent with common distribution nu(x)=w_x/sum w. The source tilt does not change that conditional statement. On a tree the affine class (1) is a SINGLE graph: the unique path between its endpoints (the empty edge set, with the marked vertex retained, when they coincide).

The red path runs down its endpoint columns to the bottom plane, and the blue path runs up its endpoint columns to the top plane. If both endpoints of one pair are in the same column, its path stays in that column instead. Consequently:

* A red/blue path intersection requires a red endpoint column to equal a blue endpoint column.
* If the paths are disjoint, a nearest-neighbour edge between them requires such endpoint columns to be at horizontal l1 distance at most one. The plane parts cannot make that contact, because every endpoint is separated from the opposite plane by the source padding.

Let pi(q)=sum_z nu(q,z) be the source marginal on horizontal columns q=(x,y). A union bound over the four cross-pair endpoint comparisons proves

\[
 \boxed{\Pr(H_{\rm odd}\mid\omega_-,\omega_+)
       \le4\sum_q\pi(q)^2\le4\|\pi\|_\infty,}
 \tag{4}
\]

\[
 \boxed{\Pr(A_{\rm adj}\mid\omega_-,\omega_+)
       \le4\sum_q\pi(q)\sum_{|q-q'|_1\le1}\pi(q')
       \le20\|\pi\|_\infty.}
 \tag{5}
\]

Here A_adj means that the two marked Omega-components are DISTINCT and an original nearest-neighbour edge joins them. Since each eta is one path, H_odd is precisely path intersection and (5) is the native one-edge contact event, not unrooted odd overlap. Even allowing H_odd OR A_adj gives an O(||pi||_infinity) bound.

For a uniform source in an N by N by N interior cube, ||pi||_infinity=N^(-2). More importantly, take ONE fixed nonzero nonnegative f in C_c^infinity((1,3)^3), with w_x=f(x/N). A Riemann sum gives sum w>=c_f N^3, whereas every column has weight at most C_f N. Thus

\[
 \boxed{\Pr(H_{\rm odd}\mid\omega_-,\omega_+)
       +\Pr(A_{\rm adj}\mid\omega_-,\omega_+)=O_f(N^{-2}).}
 \tag{6}
\]

Translation by (2,2,2) gives the product-bump convention of the diagnostic. The source shape is not concentrated onto a thin line and does not change with N.

The same obstruction survives a symmetric macroscopic separation restriction. Choose a small fixed rho>0 such that four disjoint balls in {f>0} have all pairwise distances greater than rho. Independent endpoints land in those four balls with probability bounded below by a positive constant. Therefore the event J_rho that all six endpoint distances are at least rho N has a nonvanishing conditional probability. Multiplying (4)--(5) by J only decreases their left sides; conditioning on J divides by a quantity bounded below. The conditional separated probabilities still tend to zero. The report uses all-six-distance masks without changing the original source denominator.

**Scope.** This refutes a SUPPORT-UNIFORM conditional lower comparison based only on FK overlap, source separation and macroscopic diameter/mass. The specific two tree supports may be extremely rare at criticality. Their probability is NOT bounded below here. Consequently (6) does not disprove an averaged critical FK-to-parity estimate, the preceding numerical signal, or the original Ising conjecture. An argument using typical source-biased critical FK geometry may avoid these supports, but must actually establish the required typicality. The point is to identify the missing input before importing a false per-configuration lemma.

## 3. Exact erased-edge probabilities reveal the missing information

There is a positive replacement for the invalid transfer rule. Fix one support omega and a feasible parity source set A. For an arbitrary set of erased edges F, put F_omega=F intersection omega. The restriction of the cycle space of omega to F_omega has dimension

\[
 r_\omega(F)=|F_\omega|-k(\omega\setminus F)+k(\omega)\ge0.
 \tag{7}
\]

Let epsilon_A(omega,F) be one if EVERY component of omega minus F contains an even number of A-vertices, and zero otherwise. Then a uniform eta in the affine class with boundary A satisfies

\[
 \boxed{\Pr(\eta\cap F=\varnothing\mid\omega,A)
     =\epsilon_A(\omega,F)\,2^{-r_\omega(F)}.}
 \tag{8}
\]

**Proof.** The full affine class has dimension |omega|-|V|+k(omega). An empty restriction to F is feasible exactly under the stated even-source condition. When feasible its dimension is |omega|-|F_omega|-|V|+k(omega minus F). The ratio of the two cardinalities is (8). Equivalently, the kernel of the cycle-space restriction is the cycle space of omega minus F, giving (7). This also handles isolated vertices, repeated endpoints through parity cancellation, and a disconnected support. It is an exact binary linear-algebra calculation, not a new general graphical-coupling theorem.

For two supports and their feasible source sets A_1=a triangle b, A_2=c triangle d, independence CONDITIONAL ON THESE DATA gives

\[
 \boxed{\Pr((\eta_1\cup\eta_2)\cap F=\varnothing\mid\omega_1,\omega_2,A_1,A_2)
   =\epsilon_{A_1}(\omega_1,F)\epsilon_{A_2}(\omega_2,F)
    2^{-r_{\omega_1}(F)-r_{\omega_2}(F)}.}
 \tag{9}
\]

For several cut events, F is their UNION. Edge-disjoint cut sets do NOT by themselves make these events independent. A single four-cycle has only one cycle bit: two disjoint two-edge cuts each have empty probability 1/2, but their joint empty probability is also 1/2. With two replicas the corresponding values are 1/4 and 1/4, not a joint probability 1/16. Conversely the rank alone is insufficient: erasing the only edge of a sourced one-edge path has rank zero but is infeasible, so its probability is zero rather than one.

Thus the relevant conditional information is the rank AND the placement of sources across the remaining components. Vertex-set overlap alone contains neither. The opposite-comb example has rank-zero cut restrictions; source parity, not random cycle mixing, selects its two paths.

## 4. A valid conditional connection minorant

Let Q be the component of omega_1 union omega_2 containing a. If c is outside Q, the conditional odd-meeting probability is zero. If a=c it is one. Otherwise let B_ac be the inclusion-minimal a-c edge cuts of the connected ambient graph on Q. They can be listed by shores S containing a but not c, with both ambient shores connected. Components outside Q need not be enumerated.

For each cut F define its weight by the right side of (9), and put

\[
 \mathfrak L(\omega_1,\omega_2;a,b,c,d)
 =\left[1-\sum_{F\in\mathcal B_{ac}}
   \epsilon_{A_1}(\omega_1,F)\epsilon_{A_2}(\omega_2,F)
       2^{-r_{\omega_1}(F)-r_{\omega_2}(F)}\right]_+.
 \tag{10}
\]

Then

\[
 \boxed{\Pr(H_{\rm odd}\mid\omega_1,\omega_2,a,b,c,d)\ge\mathfrak L.}
 \tag{11}
\]

Indeed disconnection in Omega means that some ambient a-c cut is empty of Omega edges. Choose an inclusion-minimal such cut; minimality makes both ambient shores connected. Thus disconnection is the union of the empty events for the cuts in B_ac. Apply the union bound and (9). No independence between different cuts is assumed. The empty-sum case has lower bound one; if there is an unavoidable feasible rank-zero separator, the bound may be zero. The sum can exceed one, and is then clipped only AFTER summing.

In source-averaged form, for any endpoint mask 0<=J<=1,

\[
 \boxed{\delta\ge\theta\ge
 \frac{E_{\phi\otimes\phi}\left[S_2(\omega_1)S_2(\omega_2)
             E_{\rm marks|\omega_1,\omega_2}(J\mathfrak L)\right]}{V_w^2}.}
 \tag{12}
\]

Unlike a factor-three corridor estimate, (12) uses only theta<=delta and does not require permutation symmetry of J. A symmetric separation mask is still the natural comparison with the diagnostic. The nonlinear source weights and normalizer in (12) have not been replaced by ordinary FK probabilities.

This is a sufficient lower certificate, not an equivalent restatement or a positive bound at criticality. Its cut sum can be too large even when actual connection is likely, and enumerating every cut may be expensive. One useful sufficient *additional* input would be a source-biased probability bounded below of environments where the entire compatible-cut sum is at most 1-c. That input has not been proved for the prescribed critical lattice. A count of cycles or a maximum-flow value alone does not supply it.

The exact checker compares (12) to direct spins in a square at tanh K=1/3 and source (1,2,1,1): delta=181969/271441, theta=340949/542882, the cut minorant is 167331/271441, and its all-distinct part is 2664/271441. These finite rational values demonstrate that the minorant need not be vacuous. They are not extrapolated to growing cubes.

## 5. A fixed-endpoint ladder check

A second example isolates a different failure: simply requiring each conditioned FK support to contain cycles is insufficient for a support-uniform fixed-endpoint bound. Take both supports to be the complete two-rail ladder with columns 0,...,4N, and sources at lower-rail columns 0,N and 3N,4N. All four marks are mutually separated by at least N. Each affine graph is its baseline source path plus independent fair plaquette bits; all plaquettes form a cycle basis.

On each of the 2N gap cells between N and 3N, both horizontal edges are present in Omega exactly when at least one of the two independent plaquette bits is one. These gap variables are independent Bernoulli(3/4). There is odd meeting precisely when no gap cell is empty. There is direct adjacency of DISTINCT marked components precisely when exactly one gap cell is empty. Thus

\[
 \Pr(H_{\rm odd}\mid\text{supports,marks})=(3/4)^{2N},\qquad
 \Pr(A_{\rm adj}\mid\text{supports,marks})=\frac{2N}{4}(3/4)^{2N-1}.
 \tag{13}
\]

The single missing cut has one or two native edges between the marked components; two is not always correct at a gap endpoint. The proof and checker retain that detail. This is a FIXED-ENDPOINT example, unlike the stronger same-source-averaged comb result. It does not assert that the original three-channel comparison holds after this conditioning. The underlying ladder can be the two conditioned FK supports inside a larger cubic graph with all their other FK edges absent. Optional even-current edges outside the ladder are irrelevant to (13), but would matter to FULL physical support meeting; no such full-meeting formula is inferred from (13).

## 6. Route decision, sources, and verification boundary

The planned conditional FK-overlap transfer is closed: the comb counterexample defeats it even with correct mark averaging and a fixed smooth source. The source-weighted critical LOWER BOUND remains open. The finite rank formula identifies what that failed argument omitted, but it is not a new claim that favorable cuts are typical. Continued work must estimate actual marked-parity contact or compatible low-rank separators under the critical source-biased FK law. Another generic cut identity, a larger sampler grid, or a better union-bound constant alone is not the next success criterion. The thermal route remains parked and the original O1--O5 obligations are unchanged.

All statements here use finite affine spaces and the established current/FK couplings. [The source record](../input/sources/fk-parity-cut-transfer.json) pins HJK (arXiv:2506.10765v1, Proposition B.2) and ADC (arXiv:1912.07973v4, finite (3.11)), and separates them from the new counting proofs. No literature-wide novelty is claimed. The source alert concerning CJN7 has no role in these proofs and remains active elsewhere.

[The checker](../checks/check_fk_parity_cut_transfer.py) independently enumerates affine spaces, erasures, binary ranks and complete source-weighted FK kernels. It verifies the cut minorant on unequal supports and disconnected supports, handles repeated marks, and separately computes direct Ising second/fourth moments. The two comb examples average all endpoint quadruples and compare explicit source paths in actual cubic spanning trees. Two ladders enumerate all pairs of plaquette bits; the all-size formula is the proof (13), not an extrapolation. All acceptance arithmetic is integer/Fraction. No Monte Carlo is added. The preserved rooted-parity checker was rerun from unchanged bytes and reproduces its report; other historical suites are not claimed rerun.

The new report is [fk-parity-cut-transfer-checks.json](../output/fk-parity-cut-transfer-checks.json). Counts include 2,300 erased-edge identities, 2,300 independent binary-rank checks, 2,849 conditional connection certificates, 26,896 source-weighted FK terms, 535,537 comb endpoint quadruples and 65,792 ladder affine pairs. Exact finite tests supplement the proofs, not certify a critical limit. Evidence is a written derivation, labelled self-audit and separately organized deterministic calculation; no independent-agent or proof-assistant certification is asserted.
