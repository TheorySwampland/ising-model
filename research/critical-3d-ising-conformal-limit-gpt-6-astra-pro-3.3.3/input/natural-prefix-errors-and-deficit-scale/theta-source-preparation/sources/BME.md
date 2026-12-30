# Conditional Gaussianity at the three-dimensional bubble-marginal endpoint

Research date: 2026-10-06. Inspected repository baseline: `d3292f8e5292bf2bfe9588d6b737ab631dd12ea4`. Obligations investigated: O1 and O3. The complete fixed-lattice CFT proposition is not proved or refuted.

This note gives a dimension-specific adaptation of the conditional intersection argument in Aizenman--Duminil-Copin (ADC), arXiv:1912.07973v4, Section 4. Its published four-dimensional limiting theorem is NOT used as a theorem about dimension three. The finite switching identities and backbone estimates used below are separately identified. The three-dimensional shell estimates, source mixing, product-law argument, and endpoint smearing are supplied here. No literature-wide priority claim is made.

**Result.** If the prescribed critical nearest-neighbor model on Z^3 has a two-sided correlation bound of order `(1+|x|)^(-3/2)`, every fixed compact positive source has asymptotically Gaussian normalized moments. Consequently the exact non-Gaussian pure-power target can hold only with `1/2 < Delta_sigma < 3/4`, improving the inherited non-strict upper restriction. This is a restriction on possible solutions of the target, not a construction of a solution and not an unconditional assertion that the lattice exponent exists.

**Correction added 2026-10-06:** the literal upper expression ADC (6.44) is not valid as the required general repeated-label all-order inequality. Its use below has been replaced by the separately proved [Lee--Yang source bound](../../../component-small-ball-response/review/quantitative/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md). The separated fourth-point proof in Sections 2--6 is unchanged; see the repair for exact witnesses and dependency scope.

[Source record](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/input/sources/bubble-marginal-endpoint-gaussianity.json) | [Proof self-review](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/review-bubble-marginal-endpoint.md) | [Exact finite/algebraic checks](../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/checks/check_bubble_marginal_endpoint.py)

## 1. Hypothesis and statements

Throughout, G(x) is the two-point function of the infinite-volume free, zero-field, unit-coupling nearest-neighbor Ising model on Z^3 at beta_c. Norms on lattice positions in this note are maximum norms. The ADDITIONAL hypothesis is that some fixed c_-,c_+>0 satisfy

\[
 c_-(1+|x|)^{-3/2}\le G(x)\le c_+(1+|x|)^{-3/2}
 \quad(x\in\mathbb Z^3).
 \tag{H}
\]

No existence of a scaling limit is part of (H). Constants below may depend on c_-,c_+, the fixed model, and explicitly indicated tests. They never depend on source separation or outer exhaustion volume. Write p=3/2 and D_4(x,y,z,t)=-u_4(x,y,z,t)>=0.

**Theorem 1.** Under (H), there are C,gamma>0 such that, whenever four vertices are at mutual distances at least L>=2,

\[
 D_4(x,y,z,t)\le {C\over[\log L]^\gamma}
     \sum_{u\in\mathbb Z^3}G(x-u)G(y-u)G(z-u)G(t-u).
 \tag{1}
\]

The exponent gamma is positive but not optimized or given a numerical value. This is a conditional three-dimensional theorem; it is not ADC Theorem 1.3 with its dimension label omitted.

For a fixed nonzero f>=0 in C_c^infinity(R^3) and positive integer N, set M_N=sum_x f(x/N)sigma_x, V_N=E M_N^2, and delta_N=(3V_N^2-E M_N^4)/(2V_N^2).

**Theorem 2.** Under (H),

\[
 0\le\delta_N\le C_f[\log N]^{-\gamma},\qquad
 {M_N\over\sqrt{V_N}}\ \Longrightarrow\ N(0,1),
 \tag{2}
\]

with convergence of all moments. For any fixed finite collection of compact signed tests, normalized at scale N^(-9/4), the difference of each fixed mixed moment from its Wick expression tends to zero. This last statement does not require the covariance matrices themselves to converge.

**Corollary 3.** The exact target in `input/problem.md`, including its non-Gaussian requirement, is impossible at Delta_sigma=3/4. Together with the inherited bubble obstruction this gives the necessary interval

\[
 \boxed{\quad 1/2<\Delta_\sigma<3/4.\quad}
 \tag{3}
\]

Neither (H) for the actual lattice nor a value of its exponent is established here. In particular (3) does not assert an unconditional strict inequality for an exponent defined only logarithmically, which could also allow slowly varying factors.

## 2. Precisely scoped current inputs

Use independent integer currents with weights prod_e K_e^(n_e)/n_e!, the usual even-degree source condition, and free boundary. P^{ab,empty} denotes a sourced current and an independent sourceless current at the SAME couplings. Its marked full-support component is C_a. All marked vertices are retained when sources cancel. This section concerns full current support, not only odd edges and not colored FK bonds.

The following finite identities/inequalities are inputs. They hold on general finite ferromagnetic graphs; they are not four-dimensional limit results.

* Switching and the one-/two-visit formulas (ADC Proposition A.3, (A.10)--(A.13)):

\[
 P^{ab,\varnothing}(v\in C_a)={G(a,v)G(v,b)\over G(a,b)},
\]
\[
 P^{ab,\varnothing}(v,w\in C_a)
 \le {G(a,v)G(v,w)G(w,b)+G(a,w)G(w,v)G(v,b)\over G(a,b)}.
 \tag{4}
\]

* The disentangling upper bound (ADC (3.13)--(3.14)) for T=C_{n_1+n_3}(x) intersect C_{n_2+n_4}(z):

\[
 D_4(x,y,z,t)\le2G(x,y)G(z,t)P^{xy,zt,\varnothing,\varnothing}(T\ne\varnothing).
 \tag{5}
\]

* Only the following partial source monotonicity is used (ADC Corollary A.2, (A.5)): for every deterministic vertex set S,

\[
 P^{0x,0z,\varnothing,\varnothing}(C_{13}(0)\cap C_{24}(0)\cap S\ne\varnothing)
 \le P^{0x,0z,0y,0t}(C_{13}(0)\cap C_{24}(0)\cap S\ne\varnothing).
 \tag{6}
\]

Here C_ij is the component in n_i+n_j. There is no assertion of arbitrary stochastic ordering of current supports or of their intersection cardinalities when sources change.

* A backbone is a canonically ordered source path in a sourced current. Its ordered visit weights obey the correlation-chain upper bound. Conditional on that backbone, a connection avoiding its vertices, in the sourced current plus an independent sourceless current, has probability at most G(v,w)^2. These are the finite random-line/depleted-current facts used before the dimensional estimates in ADC (4.21)--(4.22). They follow from backbone disintegration, mixed switching, and GKS for the depleted interaction. Their use here is restricted to that same backbone-avoiding event; general connectivity monotonicity is not assumed.

* The geometric annular-covering lemma (ADC Lemma 4.2) holds for every finite set X in Z^d and every sequence ell_(j+1)>=2ell_j. If M_u counts annuli centered at u which meet X, then

\[
 |X|\ge 2^{\min_{u\in X}M_u/5}.
 \tag{7}
\]

* For the later all-order source deduction, use the [Lee--Yang repair](../../../component-small-ball-response/review/quantitative/preparation/source-copies/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/lee-yang-fourth-defect-repair.md), equations (5) and (7): a bounded positive Ising source has moment deficit at most binom(2j,4)(2j-5)!! D V^(j-2), and ordinary coefficientwise Wick domination extends this to signed probes by a positive envelope. The literal upper formula ADC (6.44) is not an input. These source facts are not used in the separated four-point proof.

These inputs depend on ordinary spin GKS and switching, not on the disputed CJN coupling monotonicity of Ursell functions. Identities are first used in finite free exhaustions. The standard finite-source free-current weak limits are those in ADC Section 3.2. Under (H), marked components are finite: by (4), their probability to hit a sphere of radius R outside their fixed sources is at most C_ab/R. A single current component is a subset of the component after adding a sourceless current. For a pair with sources ux and uy, ordinary switching identifies its total-support law with that under P^{xy,empty} conditioned on u belonging to the marked x-component; the normalizing event has probability G(x,u)G(u,y)/G(x,y)>0. Thus its marked component is finite as well, including coincident sources. Countably many marked vertices then suffice. This also justifies the whole-component events below by exhaustion after the local inequalities are obtained. No estimate is made uniform in a growing outer source by interchanging limits.

## 3. Dimensional estimates and a reconstructed gradient bound

Hypothesis (H) and shell counting give

\[
 \chi_r\asymp r^{3/2},\quad B_r:=\sum_{|x|\le r}G(x)^2\asymp1+\log r,
\]
\[
 \sum_{a\le|x|\le b}G(x)^2\asymp\log(b/a)\quad(b\ge2a\ge2).
 \tag{8}
\]

The positive transfer spectrum and MMS are lattice inputs valid in dimension three. Here is an additive derivation which avoids importing a printed relative-gradient formula. For fixed transverse z, put u_n=G(ne_1), v_n=G((n,z)). Both u_n+v_n and u_n-v_n have positive measures on [0,1] with moments lambda^n, by applying the matrix spectral representation to the transverse vectors delta_0+delta_z and delta_0-delta_z. At beta_c this follows by the finite-mass compactness of those measures as beta increases to beta_c and by critical continuity. Consequently

\[
 |v_{n+1}-v_n|\le u_n-u_{n+1}
 \le {2\over n}\,u_{\lfloor n/2\rfloor}\le C n^{-p-1},\quad n\ge2.
 \tag{9}
\]

For the middle inequality integrate lambda^n(1-lambda)<=2 lambda^(floor(n/2))/n. It is the elementary bound on the maximum of lambda^(ceil(n/2))(1-lambda). For a step in a coordinate other than a maximal coordinate of x, the two MMS reflections used in ADC (5.50) sandwich its change between G(x-3e_i) and G(x+3e_i). Apply (9) to these six steps. Thus |G(x+e_j)-G(x)|<=C(1+|x|)^(-p-1). Telescoping a coordinate path, and using the lower half of (H), yields

\[
 \left|{G(x-h)\over G(x)}-1\right|\le C{|h|\over |x|},
 \quad |h|\le |x|/2.
 \tag{10}
\]

Changing a fixed constant in the radius condition or using a floor changes only C.

Two estimates make wide annuli usable. If 2r<=R, then

\[
 \sum_{v\in\partial\Lambda_r,w\in\partial\Lambda_R}G(v-w)^2
 \le C r^2R^2R^{-3}=C r^2/R.
 \tag{11}
\]

Thus the probability of a sourceless double-current crossing is at most Cr^2/R, by switching and a union bound. The same is true for a single sourceless current, and for the backbone-avoiding event in Section 2. For a backbone from 0 to x, with |x|>=2R, a visit to sphere R followed by a return to sphere r has probability at most

\[
 \sum_{v\in\partial\Lambda_R,w\in\partial\Lambda_r}
 {G(v)G(v-w)G(x-w)\over G(x)}\le C r^2/R.
 \tag{12}
\]

These are genuinely three-dimensional computations: the spheres have order r^2 sites and the two far correlation factors have order R^(-3). The corresponding four-dimensional estimate has r^3/R. No numerical critical parameter is fitted.

A useful additional finite consequence of component disintegration avoids backbones in the mixing proof. In a SINGLE current with sources a,b, condition on its complete marked support component. The remaining current is a free sourceless current on the induced complement. GKS and the sourceless version of (4) bound the probability that any unmarked component joins deterministic sets A,B by sum_(v in A,w in B)G(v,w)^2, uniformly in that conditioned component. The marked component itself hits A with probability at most sum_(v in A)G(a,v)G(v,b)/G(a,b), by adding an independent sourceless current. These observations also hold in the infinite free limit with the fixed-source order described above.

## 4. Single-current mixing, proved under (H)

Inner events depend on edges whose endpoints are in the CLOSED cube Lambda_n. Outer events depend on edges whose endpoints satisfy |v|>=R (the complement of the OPEN cube D_R). This convention includes the boundary vertices of annuli and avoids a hidden one-lattice-spacing measurability shift.

**Lemma 4.** For sufficiently large integer n, R>=n^4096, |x|>=2R, and any such events E,F,

\[
 |P^{0x}(E\cap F)-P^{0x}(E)P^{0x}(F)|\le C/\sqrt{\log n}.
 \tag{13}
\]

Only this deliberately coarse scale separation is required. The proof is included; the dimension-restricted mixing theorem of ADC is not being invoked.

### 4.1 A concentrated insertion

Choose m,M with m>=n^16, M>=m^2, and R>=M^4. In both applications below m,M are fixed integer powers of n, so log(M/m) is a fixed positive multiple of log n. Select disjoint dyadic annuli A_j={r_j<=|v|<2r_j}, r_j=2^j m, lying between 2m and M. Their number q has order log n. Put alpha_j=sum_(v in A_j)G(v), so alpha_j is comparable to r_j^(3-p), and define on P^{0x,empty}

\[
 Z={1\over q}\sum_{j=1}^q{1\over\alpha_j}
              \sum_{v\in A_j}\mathbf1_{\{v\in C_0\}}.
 \tag{14}
\]

The one-visit identity and (10) give E Z=1+O(M/|x|). For j<k-1, (4) and (10) give

\[
 {1\over\alpha_j\alpha_k}\sum_{v\in A_j,w\in A_k}
 P^{0x,\varnothing}(v,w\in C_0)
 \le1+C2^{j-k}+C2^{p(j-k)}+CM/|x|.
 \tag{15}
\]

Indeed the first chain in (4) is G(v)G(w)[1+O(2^(j-k)+M/|x|)]; the reverse chain divided by G(v)G(w) is at most C2^(p(j-k)). If |j-k|<=1, sum G(v)G(v-w) by using sum_(|z|<=Cr_k)G(z)<=Cr_k^(3-p). After division by alpha_j alpha_k the result is bounded by C. Repeated visits v=w are included in this estimate. Summing the geometric errors in (15) gives

\[
 E(Z-1)^2\le C/q+CM/|x|\le C/\log n.
 \tag{16}
\]

### 4.2 A switch which preserves the two observation regions

For an insertion vertex v, let H_v be the event depending on the TOTAL current N=n_1+n_2 that there is a subcurrent k<=N with boundary {x,v}, equal to zero on inner edges and equal to N on outer edges. In each finite total-current multigraph, distinguish all copies of each edge and select one such k deterministically. Toggle their colors. It changes red sources {0,x} to {0,v} and blue sources empty to {v,x}; it leaves red inner edges unchanged and replaces red outer edges by blue outer edges. The toggle is an involution at fixed total, preserving the common link-allocation weight. Therefore

\[
 P^{0x,\varnothing}(n_1\in E\cap F,\ v\leftrightarrow0,H_v)
 ={G(v)G(x-v)\over G(x)}
 P^{0v,vx}(n_1\in E,n_2\in F,H_v).
 \tag{17}
\]

The same identity with no region restrictions is ordinary switching, and holds with H_v replaced by H_v^c as well. That observation controls the *weighted* bad-event error without asserting that H_v itself is typical under the original unweighted source law.

Here is an explicit bound under the split-source law. H_v holds if the first current has no support component crossing Ann(2M,R) and the second none crossing Ann(n,m). For a witness k, retain the first current's complete components meeting {|z|>=R}, and the second current's complete components meeting {|z|>=m}. The first retained part has no sources, the second has sources v,x, neither meets Lambda_n, and together they include all outer current edges.

Section 3 bounds the first failure probability by C(M^p/R+M^2/R). Its marked component must hit sphere R, while all unmarked components use (11) between spheres 2M and R. The second failure is at most C(n^2/m^p+n^2/m): the marked component from v to x must hit sphere n, where G(x-z)/G(x-v) is bounded, and |v-z|>=m; the other components again use (11). Since p=3/2,

\[
 P^{0v,vx}(H_v^c)\le C(M^2/R+n^2/m).
 \tag{18}
\]

The estimate conditions on full marked components in each SINGLE current, not on an augmented union with an incorrectly identified exterior law.

Here is the exhaustion convention in (14)--(19). First perform the switches and disintegrations in a finite free outer box. Keep n,R,x, the finite insertion bands, and finite-cylinder E,F fixed while the outer box grows. Every needed finite-source correlation converges to G; upper-bound numerators can also be dominated by their infinite counterparts by GKS, and the finitely many positive denominators converge. Thus concentration and split-source failure bounds can first be passed as limsup estimates and only then evaluated using (H) and (10). The event H_v itself need not be passed to an infinite configuration: its weighted complement has already been discarded on both sides of the finite identity. This obtains (19) for infinite-current cylinder events without imposing (H) uniformly on the free-box correlations. Approximation in L1 by cylinder events extends the eventual mixing bound, which is uniform in E,F, to their full inner and outer sigma-fields.

Multiply (17) by 1/(q alpha_j), sum v, and use (16), (18), and (10). With pi(v)=G(v)/(q alpha_j) on A_j, sum pi=1, this yields

\[
 \left|P^{0x}(E\cap F)-\sum_v\pi(v)P^{0v}(E)P^{vx}(F)\right|
 \le C/\sqrt{\log n}+C(M^2/R+n^2/m+M/R).
 \tag{19}
\]

The two discarded H_v^c terms are bounded by their split-source probabilities through ordinary switching; no unjustified unweighted conditioning step occurs.

### 4.3 Remove the mixture

First apply (19) with m=n^16, M=n^32, R=n^128 and F the certain event. The mixture of inner laws is independent of x. Hence for any x,x' outside Lambda_(2n^128),

\[
 |P^{0x}(E)-P^{0x'}(E)|\le C/\sqrt{\log n}.
 \tag{20}
\]

For (13), use (19) with m=n^256, M=n^512, and the specified R>=n^4096. Every insertion endpoint v is outside Lambda_(2n^128), so (20) replaces P^{0v}(E) by P^{0x}(E) in that mixture. Taking E certain in the same (19) replaces the remaining outer mixture by P^{0x}(F). All power errors tend to zero faster than the displayed logarithmic error. This proves (13), uniformly in the far endpoint and in the two events.

Sourceless currents satisfy the stronger mixing error Cn^2/R. To see this, take two independent sourceless currents and swap their colors on every total-support component meeting Lambda_n. Unless a component reaches {|z|>=R}, this exchanges the inner records but preserves the outer record. The probability of that exception is at most (11). Comparing both sides off the exception costs at most twice its probability.

Finally (13) tensorizes for a fixed number s of independent currents, including sourceless ones: the error is at most Cs/sqrt(log n). This does not invoke total-variation mixing. Replace the joint inner/outer law of one current at a time by the product of its two marginals. Conditional on all other records, the sections of E and F are respectively an inner event and an outer event for that current, so (13) bounds that replacement. After s replacements the entire inner vector and outer vector are independent, with their original marginals. This proves the needed four-current version.

## 5. A local annular intersection event with positive probability

Fix the integer A=4096 and a large integer a; put b=a^A. For four independent currents with sources 0x,0z,empty,empty, where |x|,|z|>=2b, let I(a,b) be the event that each of the two sums n_1+n_3 and n_2+n_4 has a unique connected component crossing Ann(a,b), and those two local crossing components intersect. Connectivity here uses only edges with both endpoints in that annulus. In particular I(a,b) is a local event, measurable outside D_a and inside Lambda_b.

**Lemma 5.** There is c_*>0, independent of a,x,z, such that P(I(a,b))>=c_* for all sufficiently large a.

Choose n=a^4, m=a^16, M=a^32, N=a^128. Let X count vertices of Ann(m,M) belonging to BOTH marked augmented components. Formula (4), independence, and (8) give

\[
 E X\ge c\log(M/m),\qquad E X^2\le C B_M B_(2M)\le C(\log M)^2.
 \tag{21}
\]

For the second bound, square the two-chain upper bound in (4), use (s+t)^2<=2(s^2+t^2), and sum G(v)^2 G(v-w)^2. Endpoint ratios are bounded since the annulus is well inside their distance. Because log(M/m)=(log M)/2, Cauchy--Schwarz gives P(X>0)>=c_1>0.

To make this a *local crossing* intersection, exclude four events for each pair: its source backbone goes to radius n and then returns to a; its backbone-avoiding remainder crosses Ann(n,m); that remainder crosses Ann(M,N); or the backbone reaches b and then returns to N. The chain and backbone-avoiding bounds of Section 2, with the three-dimensional calculations (11)--(12), give total failure probability at most

\[
 C(a^2/n+n^2/m+M^2/N+N^2/b)
 =C(a^{-2}+a^{-8}+a^{-64}+a^{256-A}).
 \tag{22}
\]

The deterministic implication is as follows. With no inner return or outer return, all backbone visits to Ann(n,N) belong to one segment staying within Ann(a,b). A remainder path from a vertex in Ann(m,M) to the backbone cannot attach inside Lambda_n or beyond Lambda_N, and cannot leave that intermediate annulus before attaching: any such path, up to its first backbone hit, would give one of the two excluded backbone-avoiding crossings. Thus every counted middle vertex belongs to the same local crossing component. An additional local crossing component would also have to cross Ann(n,m) without hitting that backbone segment, which is excluded. Apply this separately to both sums. On {X>0} outside the failures, I(a,b) holds.

For large a, (22) is at most c_1/2. Lemma 5 follows. This is the geometric use of the finite backbone input, with every dimensional sum made explicit; it is not an assertion that arbitrary critical paths in three dimensions have a positive meeting probability.

## 6. Accumulation over annuli and the improved tree bound

Choose a sufficiently large integer ell_0 and ell_j=ell_0^(A^j), A=4096. Consider k annuli Ann(ell_j,ell_(j+1)), 1<=j<=k, and far endpoints x,z with |x|,|z|>=2ell_(k+1). Use only even j when decoupling. If S is a set of those even indices, let A_S be the event that none of its I_j occurs.

Writing s=max S, the smaller events are inner-measurable in Lambda_(ell_(s-1)), and I_s is outer-measurable outside D_(ell_s). Lemma 4 and the product argument imply

\[
 P(A_S)\le(1-c_*)P(A_{S\setminus\{s\}})
             +{C\over\sqrt{\log\ell_(s-1)}}.
 \tag{23}
\]

Choose 0<c_0<=min(c_*/2,1/8). Since the error is C A^(-(s-1)/2)/sqrt(log ell_0), taking ell_0 large makes it at most c_0(1-c_0)^(|S|-1) for EVERY such S. Here s>=2|S| and A^(-1)<1-c_0. Induction gives

\[
 P^{0x,0z,\varnothing,\varnothing}(A_S)\le(1-c_0)^{|S|}.
 \tag{24}
\]

Let B_S mean that the two complete marked components have no common vertex in the UNION of the annuli indexed by S. Then B_S is contained in A_S. Apply only (6), with that deterministic union, to obtain for arbitrary additional endpoints y,t

\[
 P^{0x,0z,0y,0t}(B_S)\le(1-c_0)^{|S|}.
 \tag{25}
\]

If their intersection occupies fewer than a_0 k of all k annuli, it misses at least floor(k/2)-ceil(a_0 k) of the even ones. A union bound over missing subsets and (25) gives

\[
 P^{0x,0z,0y,0t}(M_0<a_0 k)
 \le {\lfloor k/2\rfloor\choose\lceil a_0k\rceil}
 (1-c_0)^{\lfloor k/2\rfloor-\lceil a_0k\rceil}
 \le C e^{-c_2 k}.
 \tag{26}
\]

Choose a_0>0 sufficiently small; the binary entropy tends to zero as a_0 decreases, whereas log(1-c_0)<0. Fixed small k can be absorbed into C. This proves the last bound for all k with common constants. Crucially, (25) uses a *missed-set* event; no stochastic ordering of annular counts has been inferred from (6).

Return to four mutually L-separated source sites and T in (5). Choose k maximal with 4ell_(k+1)<=L, so k has order log log L. For any u, each source pair has an endpoint at distance at least L/2 from u. Exchange the two current labels within each augmented pair if needed, so those are the far endpoints for the translated form of (26). The other two endpoints are unrestricted.

Put h=2^(a_0k/5). The covering lemma (7) says that 0<|T|<h implies existence of u in T for which M_u<a_0k. Switching inside the two augmented pairs, while retaining their total supports, gives

\[
 P^{xy,zt,\varnothing,\varnothing}(u\in T,M_u<a_0k)
 ={G(x-u)G(y-u)G(z-u)G(t-u)\over G(x-y)G(z-t)}
 P^{ux,uz,uy,ut}(M_u<a_0k).
 \tag{27}
\]

It is important that the event in the right member refers to the same two total-support components. Their sums are unchanged by switching. Sum (27), use (26), and bound P(|T|>=h) by E|T|/h. The latter expectation is the same sum of four two-point products divided by G(x-y)G(z-t), by (4). Combining with (5) yields

\[
 D_4(x,y,z,t)\le C(e^{-c_2k}+2^{-a_0k/5})
                 \sum_u G(x-u)G(y-u)G(z-u)G(t-u).
 \tag{28}
\]

The sum is finite by (H), including its |u|^(-6) tail. Since k=(log log L)/(log A)+O(1), (28) proves Theorem 1, with any sufficiently small positive gamma. Initial separations below the selected ell_0 are covered by the ordinary tree bound and a larger C.

## 7. Smearing, collisions, and all moments

For fixed nonzero f>=0, (H) gives V_N comparable to N^(6-p)=N^(9/2). Write F_N(u)=sum_x f(x/N)G(u-x). Shell summation gives

\[
 F_N(u)\le C_fN^{3/2}\quad(|u|\le C_fN),\qquad
 F_N(u)\le C_fN^3|u|^{-3/2}\quad(|u|>C_fN),
\]
\[
 \sum_uF_N(u)^4\le C_fN^9\le C_f'V_N^2.
 \tag{29}
\]

The last inequality is precisely where the exponent p=3/2 is marginal in dimension three. The same bound for p<3/2 has a positive power of N after dividing by V_N^2 and does not prove Gaussianity.

Split the source-contracted D_4 sum into tuples with minimum separation at least l=floor(sqrt N), and its complement. Theorem 1 and (29) bound the first part by C_f(log N)^(-gamma)V_N^2. For a tuple with, say, |x_1-x_2|<=l, use the OTHER pairing in the four-point bound,

\[
 D_4(x_1,x_2,x_3,x_4)\le2G(x_1-x_3)G(x_2-x_4).
\]

Sum x_1 over the source support, x_2 in its l-neighborhood, and the other two labels by susceptibility row bounds. The resulting sum is at most C_f N^3 l^3 N^(3/2) N^(3/2)=C_f N^6l^3. There are only six possible close pairs, including repeated labels. Dividing by V_N^2 leaves C_f(l/N)^3, which tends to zero faster than the logarithmic error. This proves the first assertion in (2) without applying a separated-point theorem on collision diagonals.

Apply the repaired Lee--Yang positive-source coefficient bound from Section 2, with D=2 delta_N V_N^2. It gives, for each fixed j>=2,

\[
 0\le(2j-1)!!-{E M_N^{2j}\over V_N^j}\le 2{2j\choose4}(2j-5)!!\,\delta_N.
 \tag{30}
\]

Odd moments vanish. The Gaussian moment sequence determines its law, and the second moment gives tightness, proving the univariate convergence in Theorem 2. For signed compact tests choose one smooth compact positive envelope h dominating their absolute values. The coefficientwise moment deficit has nonnegative entries. Expanding the signed tests and taking absolute values bounds their mixed Wick error by the corresponding h-contracted error. Formula (30) and V_(N,h) comparable to N^(9/2) prove the last assertion of Theorem 2. No convergence of all covariance profiles is inferred from (H).

## 8. Consequence for the fixed target and its exact scope

The predecessor's `work/exponent-obstruction.md`, at the inspected baseline, proves from the target's smeared covariance and MMS that

\[
 G(x)\asymp(1+|x|)^{-2\Delta_\sigma}.
 \tag{31}
\]

For clarity, the upper bound follows by testing one nonnegative bump with a positive plateau and retaining order N^6 pairs in its variance. MMS makes each retained correlation at least G(Ne_1), so bounded normalized variance bounds N^(2Delta)G(Ne_1). Two separated positive bumps have a strictly positive limiting covariance; bounding their correlations above by G(Ne_1) gives the reverse inequality. Axial MMS comparisons give (31) in every direction. This needs neither a fitted exponent nor pointwise convergence of rescaled correlations.

At Delta_sigma=3/4, (31) is (H). Theorem 2 makes every fixed compact signed test of the claimed limiting field Gaussian, by its required moment convergence. For any real Schwartz test g, take smooth compact cutoffs g_R converging to g in the Schwartz topology. A random tempered distribution is continuous on that topology, so Phi(g_R) tends almost surely to Phi(g). Centered Gaussian laws are closed under such weak convergence. Hence Phi(g) is Gaussian. This contradicts the target's specified non-Gaussian marginal. The endpoint is excluded.

For Delta_sigma>3/4, (31)'s upper bound would make sum_xG(x)^2 finite, contradicting Duminil-Copin--Panis, arXiv:2404.05700v2, Theorem 1.8. This is the inherited argument, not a new result. Together they give (3). A Gaussian field with exponent 3/4 would not be an example satisfying the target: non-Gaussianity is part of its conjunction.

The conclusion does NOT prove non-Gaussianity at any exponent strictly below 3/4, rule out an unnormalized Gaussian subsequence of the actual model, establish pure-power normalization, or prove special conformal covariance. It does not refute the original existential proposition. A statement only that the logarithmic exponent is 3/2, allowing unbounded slowly varying factors, is weaker than (H) and is outside Theorems 1--2.

The earlier uniform native localization and actual colored-fragment capture remain useful and unchanged. The next actual positive-defect problem is still the original source-weighted critical meeting estimate (or the equivalent captured geometric deficit). The present conditional endpoint result narrows the admissible pure-power range; it does not supply that positive estimate by a reversal of any upper bound.

## 9. Evidence and publication boundary

The checker validates the finite constrained link-color switch, an explicit sufficient component construction, untruncated single-current support disintegration against independent spin sums, source-component hitting upper bounds, unmarked-component crossing bounds, the spectral difference algebra, and the product mixing calculation. It also checks the dimensional exponents and finite examples of the imported geometric covering inequality. These tests do not sample the critical lattice or prove a scale-uniform estimate by extrapolation. The infinite statements rest on the written analytic argument and the named finite/lattice inputs.

Review is self-review, not an independent-agent or formal certification. The distinction matters for the new source-mixing and endpoint deduction. The primary four-dimensional theorem and the different long-range-interaction theorem of Panis are not substituted for the derivation above; their exact scope is recorded in the source file.

Only pro-unit files are part of this batch. A full repository consistency check requires a complete checkout; no partial inventory is substituted for one. The final publication record states separately whether the branch update and the full-checkout checker were available.
