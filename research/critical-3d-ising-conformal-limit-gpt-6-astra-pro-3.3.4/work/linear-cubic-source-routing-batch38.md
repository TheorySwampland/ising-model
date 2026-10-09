# Linear total source routing after cubic NS deletions

2026-10-09 UTC. Ising 3.3.4. Author: audit_native. New scratch candidate requiring a separate complete nonauthor review. Root asked whether the frozen CDT volume cost can be improved, and requested preservation of the actual law and geometric boundaries. Root supplied no formula, proof step or repair. This manuscript does not alter CDT or any earlier frozen object.

A finite connected skeleton containing all source sites and all damaged-edge origins suffices. Timár's visible *-boundary theorem makes each excursion into a complementary component replaceable inside a one-layer neighborhood. One spanning tree then pays the entire source T-join. The resulting exponent is linear in the complete-root size and the original generating-mark distance, including arbitrary second sources. It does not pay inverse-source moments.

## 1. Deterministic host and the precise external input

Let G be the nearest-neighbor graph on Z³, or on a finite axis-aligned integer cube with at least two sites per side. Let G* have the same vertices and adjacency at infinity-norm distance one. For a finite nearest-neighbor connected S⊂G and a connected component C of G\S, define
\[
 \partial^*_C S
 =\{v\in C:\ \|v-u\|_\infty=1\text{ for some }u\in S\}.
 \tag{LR1}
\]
We use the following existing theorem, with its attribution retained:

**Timár, Theorem 4, arXiv:0711.1713v2, pp. 6–7:** the set in LR1 is connected in the nearest-neighbor graph. Choose any vertex of C as the visibility point. This covers a bounded hole and the infinite complementary component. The finite-cube version is explicitly included in the theorem. Its hypotheses hold for nearest and * lattice graphs: unit-square cycles generate the nearest graph's cycle space, and each additional edge has a nearest path within its unit cube. Those cycles are chordal in G*. The one-site cube is trivial and may be treated separately.

The boundary here is the **outer *-boundary**; its connecting paths are **nearest-neighbor paths**. Nearest outer boundary being merely *-connected would not suffice. We use no path to infinity when C is finite.

The whole eight-page primary was read, including the visibility definition, Lemma 1 and Theorem 4's proof. Its retrieved text identifies version v2 dated 27 September 2011. The precise successful URL and retrieval cache are in the ledger. That cache is a full text-tool response, not raw PDF bytes. A failed explicit-version URL is separately retained.

## 2. A finite skeleton preserving all relevant connections

Let F⊂E(G) be finite, H=G\F, and let S⊂G be finite and nearest-neighbor connected. Assume
\[
   \text{every edge of F has at least one endpoint in S}.
 \tag{LR2}
\]
Define its one-layer skeleton
\[
 \mathcal N=\{v\in G:\operatorname{dist}_\infty(v,S)\le1\},
 \qquad |\mathcal N|\le27|S|.
 \tag{LR3}
\]
Then, for every v,w∈S,
\[
 v\leftrightarrow w\text{ in }H
 \quad\Longleftrightarrow\quad
 v\leftrightarrow w\text{ in }H[\mathcal N].
 \tag{LR4}
\]

Only the forward implication requires proof. Choose a finite H-path from v to w. A maximal nonempty excursion outside S has first and last outside vertices p,q, both nearest neighbors of S. Its interior lies in one component C of G\S, so p,q∈\(\partial_C^*S\). LR1 supplies a nearest path between p and q entirely in that boundary. Every edge of this replacement has both endpoints outside S and is therefore present in H by LR2. Keep the original, surviving entry and exit edges between S and p,q. All resulting vertices lie in \(\mathcal N\). There are finitely many excursions; after replacing them, erase loops.

This proof also permits p=q, repeated visits to S, a finite H-component, bounded complementary holes, and a path that originally went arbitrarily far away. It does not require occupied replacement edges or connectedness of H. In a finite cube it uses the boundary visible within that same cube; it does not route through missing exterior vertices. If S is the whole host there is no excursion.

Suppose B is a genuine CP core in one H-component. Thus B is the retained subgraph and every erased piece in that component is attached at only one B vertex; distinct pieces do not supply a second connection between retained vertices. Then every simple H-path with endpoints in B lies in B. Applying loop erasure to the path just constructed gives
\[
 v,w\in S\cap B,\ v\leftrightarrow_B w
 \quad\Longrightarrow\quad
 v\leftrightarrow_{B[\mathcal N]}w .
 \tag{LR5}
\]
This uses the actual one-vertex attachment property. It is not asserted for an arbitrary subgraph named a core, nor for a core joined to an erased region at two different retained vertices.

Let A⊂S∩B be finite and even, in connected B. All vertices of A lie in one finite connected component of \(B[\mathcal N]\), by LR5. Take one spanning tree of that component, and retain the tree edge whose removal separates an odd number of A vertices on either side. The resulting edge set Γ has boundary A, and
\[
       |\Gamma|\le|\mathcal N|-1\le27|S|-1.
 \tag{LR6}
\]
For A=∅ use Γ=∅. This is a bound for the **whole T-join**. It does not route source pairs independently and multiply a path bound by their number. Infinite B causes no difficulty because the skeleton is finite.

## 3. Specialization to the two complete original roots

Let K be the union of two finite nearest-neighbor connected sets containing a and b, whose sizes sum to at most u. Put D=\(\|a-b\|_\infty\). Suppose every F edge is incident to K. Choose a coordinate-order nearest path from a to b of length \(\|a-b\|_1\le3D\). For a finite cube this path remains inside the cube. Its union S with K is connected and satisfies
\[
    |S|\le u+3D.
 \tag{LR7}
\]
Every F edge is incident to S, so LR6 gives, simultaneously for every feasible even A⊂K∩B,
\[
 \boxed{\quad
 \text{there is a T-join in the actual }B
 \text{ with length at most }27(u+3D)-1.
 \quad}
 \tag{LR8}
\]
Repeated roots a=b and overlapping connected sets are allowed. Only the upper bound on the size of their union is used. This deterministic statement covers finite free cubes without CDT's additional enclosing-box condition, as well as the infinite lattice. It is not a theorem on arbitrary finite graphs.

For equal real-edge tangent t∈(0,1), GKS applied to the edge-spin products along Γ gives
\[
       g_B(A)\ge t^{|\Gamma|}
                    \ge t^{27(u+3D)}.
 \tag{LR9}
\]
Here each surviving real edge has two-point correlation at least t, and the product of all its edge-spin monomials is σ_A. No coupling is inserted and no source kernel is changed. Infinite genuine B uses the already adopted fixed finite-path free exhaustion. Empty A gives g_B(A)=1.

## 4. Exact original NS and CP variables

We retain CDT/RSO's actual critical free nearest-neighbor cubic model, complete Gaussian \(w_R\), \(V=EX_R^2\), \(c=EX_R^4/V^2=3-2\delta\), and proper four-mark law
\[
 Q_0(a,b,x,y)=
 \frac{w_aw_bw_xw_y\,g_G(a\triangle b\triangle x\triangle y)}
      {cV^2}.
 \tag{LR10}
\]
The actual currents have sources \((a\triangle b\triangle x\triangle y,\varnothing)\); the unchanged nominal NS rule is initialized with \((a\triangle b,\varnothing)\). Both parity histories remain separately recorded. The common stop T, original P and μ, and the independent target prior under P are unchanged.

At prefix k choose a valid, original-prefix measurable CP core B_k containing both targets and retain its exact projected nominal source sets A1,k,A2,k. For the current source correlation write \(s_k=g_{B_k}(A_{1,k})\). Define, from the **original complete actual Q union**, the positive-support components Ka,Kb including singletons and
\[
 K=K_a\cup K_b,\quad U=|K_a|+|K_b|,\quad
 M_w=\sum_{K_a}w+\sum_{K_b}w,\quad D=\|a-b\|_\infty .
 \tag{LR11}
\]
Overlaps count twice in U and Mw. These are not auxiliary roots.

The existing CDT/RSO pathwise facts are
\[
 A_{1,k}\subset K,\qquad
 \text{every deleted edge is incident to }K,\qquad
 \sum_{k<T}w(z_k)\le6M_w.
 \tag{LR12}
\]
A query origin is a nominal charge reached through previously observed odd edges from an original root. Even-answer queried edges need not be occupied, but still have that origin in K. CP projection keeps a source root only when odd attachment parity supplies an occupied connection back to an original nominal source. Fixed-source finite-cluster input makes K finite almost surely. The inherited proof applies to repeated physical marks and the countable four-mark mixture.

Use LR8–9 with u=U at every reached prefix. It follows that
\[
 \boxed{\quad s_k\ge t^{\,27(U+3D)}.\quad}
 \tag{LR13}
\]
This allows every projected second source. It neither conditions on a remaining target connection nor requires a lower bound on ζ or on SC's γ. The full integer roots only witness the deterministic implication; they are not added to the algorithm's observation or used to choose its next edge or CP core.

## 5. Paid linear-logarithmic occupation on the original law

Let \(d_k\in[0,1]\) be any original predictable mask/cost, zero outside the inherited allowed query and pre-separation stop domain. In particular one may take \(d_k=m_kb_{F,k}\), where BK's auxiliary expectation has already been performed and \(b_F=\mathcal A_F/r\in[0,1]\). For every real n≥0, LR12–13 imply
\[
 \boxed{\quad
 E_Q\sum_{k<T}w(z_k)d_k
       1_{\{s_k<t^{27(n+3D)}\}}
 \le6E_Q[M_w1_{\{U>n\}}].
 \quad}
 \tag{LR14}
\]
Indeed the displayed small-source event is impossible when U≤n. The threshold uses only n and the recorded original generating marks. The hidden event U>n appears only after this pathwise implication and is not moved through a prefix change of measure.

With \(d=mb_F\), any predictable flag \(\mathcal J_k\) in LR14 or below has the exact original account
\[
 cE_Q\sum w(z_k)m_kb_{F,k}\mathcal J_k
 =
 \frac1V E_\mu\sum_k\sum_{x,y}
  w_xw_yw(z_k)m_k^{xy}\mathcal A_{F,k}^{xy}\mathcal J_k^{xy}.
 \tag{LR15}
\]
The target prior \(w_xw_yG_G(x,y)/V\), the prefix density \(r/(cG_G(x,y))\), and \(b_F=\mathcal A_F/r\) cancel exactly as in RSO/CDT. Each target's actual core, sources, stop and flags stay inside its sum. This is not a claim that the hidden complete root can be substituted inside that cancellation.

For a fixed initial mark flag D≤AR, LR14 also holds with that flag and threshold \(t^{27(n+3AR)}\). Removing the flag incurs at most
\[
 6E_Q[M_w1_{\{D>AR\}}]
 \le6\sqrt{E_QM_w^2}\sqrt{Q(D>AR)}.
 \tag{LR16}
\]
The last probability is under LR10. Fixed-R tightness as A increases is sufficient for this statement; no uniform-in-R diameter estimate or relation between R and susceptibility is asserted.

## 6. All-real critical scale statement and retained macro marks

Adopt the reviewed RSO/RM-v2 inputs, with this unit's deficit convention:
\[
 E_{Q_R}M_{w_R}^2\le60\lambda_R^2/c_R,\qquad
 Q_R(U\ge L\lambda_R)\le
 p_R(L):=\min\{1,(2\delta_R+C_*L^{-1/2})/c_R\}
 \tag{LR17}
\]
for every real R≥R0 and L≥16, where \(\lambda_R=\max_zE(X_R\sigma_z)\). No new moment theorem or growth exponent is claimed. Setting n=Lλ_R in LR14 gives
\[
 \boxed{\quad
 \frac1{\lambda_R}E_{Q_R}\sum w_R(z_k)d_k
  1_{\{s_k<\exp[-27\log(1/t)(L\lambda_R+3D)]\}}
 \le6\sqrt{60/c_R}\sqrt{p_R(L)}.
 \quad}
 \tag{LR18}
\]
All projected second sources are allowed. On D≤AR use the deterministic exponent \(27\log(1/t)(L\lambda_R+3AR)\); removing that flag adds \(6\sqrt{60/c_R}\sqrt{Q_R(D>AR)}\).

For a scale-only threshold on the actual separated-mark sector, fix A>0 and ρ>0 before choosing R and retain
\[
 \mathsf I_{A,\rho,R}
 =\{\text{four distinct labels},\ D\le AR,\
       \min_{v=b,x,y}\|a-v\|_\infty\ge\rho R\}.
 \tag{LR19}
\]
The actual first current has a source at a and its finite component contains another of b,x,y. Thus \(U\ge\rho R\), whence \(D\le(A/\rho)U\). This is the existing CDT path argument, not a pure-power assumption. Consequently
\[
 \boxed{\quad
 \frac1{\lambda_R}E_{Q_R}\sum w_R(z_k)d_k
  1_{\mathsf I_{A,\rho,R}}
  1_{\{s_k<\exp[-C_{A,\rho,t}L\lambda_R]\}}
 \le6\sqrt{60/c_R}\sqrt{p_R(L)},\qquad
 C_{A,\rho,t}=27(1+3A/\rho)\log(1/t).
 \quad}
 \tag{LR20}
\]
Any existing stronger four-mark window/separation and the old likelihood, covariance, clock and auxiliary masks may remain. LR20 needs none of those masks to manufacture a remaining-connection lower bound. It does not prove the frequency of LR19.

Along any actual sequence Rj→∞ with δ_Rj→0, the right side tends to zero in the order \(\lim_{L\to\infty}\limsup_j\). On LR19 this controls general-second-source occupation at a logarithmic threshold linear in Lλ_R. CDT's cubic exponent is replaced only in this new manuscript, not overwritten in its frozen record. For untruncated marks LR18 retains D exactly. No new H-family intersection or arbitrary-scale lower obligation follows.

## 7. Limits and unpaid costs

The deterministic skeleton is constructed in the actual infinite graph after a fixed finite history; finite complete roots hold almost surely under each fixed physical source tuple and then under the full countable mark mixture. The skeleton or optimal join is not an observable current and is not passed through an unproved weak-limit continuity assertion. All spin lower bounds use only finite paths in genuine CP pieces with the inherited fixed-source free-limit factorization.

The finite-box routing statement is independently valid in its host cube. The critical theorem is proved directly on the already constructed infinite law, first at finite deterministic histories/horizons, then by nonnegative Tonelli, then with the original full Gaussian at fixed R. LR17 alone supplies the subsequent scale estimate. No whole-current-law TV, terminal reciprocal UI, finite mean lifetime or simultaneous growing-source/volume limit is used.

LR20 improves a real all-source threshold. It does not prove a fixed positive connection/certificate lower bound, and it does not make SC's γ<ε occupation small at fixed ε. Nor does the polynomial tail in the variable \(\log(1/s)/\lambda_R\) integrate the exponential factor needed for any useful \(s^{-\alpha}\) estimate. In particular no original inverse-source joint time budget is paid by this manuscript.

The origin weight remains the Gaussian w_R and the time normalization remains λ_R. POS's larger polynomial spatial weight, its λ_R(1+R) clock, true terminal masks and HSA/BAC's dynamic auxiliary factors are not replaced by this result. No O(δ) payment of the entire unsigned amplitude, positive capture, uniform deficit floor, pure-power normalization or non-Gaussian conformal scaling limit is established.

## 8. Credit, reading and execution

The lattice visible-boundary input is Timár's Theorem 4, including its finite-box and arbitrary-visibility-point clauses. We do not claim that input as new, do not substitute the weaker nearest-boundary/*-connectivity result, and do not claim to have freshly read its older Kesten or other cited primary sources. The new combination here is the deletion-safe excursion skeleton LR4, one-tree total source routing LR6–9, and its original-law linear occupation LR13–20.

CDT supplies the previously frozen original-root geometry, projected-source containment, law and clock, macro-mark conversion, and normalization. RSO supplies its reviewed RM-v2 moments/tail and critical source construction. CP's genuine one-vertex core and fixed-history critical interface retain their peer attribution. Their actual fresh and inherited reads are separately recorded in the ledger; no new ancestor vote is added.

The author is audit_native. Root supplied the problem and requested boundary/role checks, not a derivation. Scale and response have not participated in this new proof. Separate complete nonauthor review is required. No frozen object, repository file or other unit is changed. Mathematical programs, enumeration, simulation, symbolic/numerical checks and old-checker execution: 0. Metadata Python uses uv exclusively.

