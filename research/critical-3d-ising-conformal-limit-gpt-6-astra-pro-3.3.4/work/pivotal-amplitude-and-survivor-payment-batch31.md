# Pivotal currents for the unsigned NS amplitude and the necessary survivor weight

2026-10-09 UTC. Ising 3.3.4. Author: audit_native. This is a new scratch candidate, not a revision of DRC, HSA, BAC or any frozen manuscript. It gives an exact interpretation of DRC's full unsigned amplitude under a specified pair of genuine sourced integer currents. It also constructs the corresponding, generally nonmaximal, answer coupling and gives a reachable original cubic NS prefix at which this amplitude is positive while the target likelihood does not move. No cumulative unweighted occupation upper bound or critical non-Gaussian floor is proved.

The generic common-prefix finite-measure mechanism is already in peer 3.3.1 P36/FD, read in full with its complete independent review at immutable ref `1339be86bcfcfd7ab66ad27e6317414d9e514379`. P35/SD and its complete review were also read. They are credited inputs and comparisons, not discoveries of this note. The additional calculation here identifies a particular nonmaximal coupling with DRC's **unsigned** two-root amplitude; FD's maximal coupling measures the smaller absolute signed determinant. Both retain a survivor density. A pointwise counterexample below concerns a likelihood-only potential, not an annealed critical upper bound.

## 1. Actual prefix and the two auxiliary laws

First work on a finite connected free zero-field Ising graph with a common finite coupling $J>0$, $t=\tanh J\in(0,1)$. At a legal original NS prefix let $e=uv$ be the next nonbridge, $C$ its remaining component before deletion, and $D=C-e$. Let $S\subset C$ be the actual component-local first-colour residual source. It is an arbitrary feasible even set. Take targets $x,y\in C$. Every physical occurrence is retained; only spin source sets are reduced by symmetric difference. Write
\[
 a=g_D(S),\quad b=g_D(S\triangle uv),\quad
 a'=g_D(S\triangle xy),\quad b'=g_D(S\triangle uv\triangle xy),
\]
\[
 N=a+tb,\quad N'=a'+tb',\quad
 \gamma=G_D(u,v),\quad d=1+t\gamma,\quad
 h=g_D(uv\triangle xy),\quad s=g_C(S)=N/d,
\]
\[
 p=tb/N,\quad q=tb'/N',\quad r=N'/N,
 \qquad \Delta_{xy}=G_C(x,y)-G_D(x,y)
 ={t\{h-\gamma G_D(x,y)\}\over d}.
 \tag{PV1}
\]
All divided quantities are positive. Sources in other remaining components cancel from these kernels and the target response. The proper original and first-shift stopped laws are those of N-v2: the two-colour nominal policy, original marks and common normal/pre-separation stop remain unchanged. The locally introduced auxiliary currents below do not choose a next edge, resample the actual residual source or change either original law.

Under DRC's auxiliary law $\mathbb P_D^{uv\triangle xy,0}$, put $E=\{u\not\leftrightarrow v\}$ in the complete total integer-current support. On $E$, let $U=C_u\cup C_v$ be the union of the two complete root components and $f=g_{D\setminus U}(S\setminus U)$. The off-$E$ integrand is zero. DRC's formal-root proof and exterior conditional law give the **full unsigned** local amplitude
\[
 A_e^{xy}:={th\over N^2}E_D^{uv\triangle xy,0}[1_E f^2].
 \tag{PV2}
\]
It includes the no-hit contribution. It is not only DRC's positive-hit remainder $\Xi_{xy}$, nor a weak-hit restriction from HSA/BAC. DRC gives $J_{xy}=r|q-p|\le A_e^{xy}$. No assertion that the unsigned amplitude equals actual Bernoulli variation is made.

The second auxiliary law used here is
\[
 \mathbb L_C^{S,xy}:=\mathbb P_C^{S,S\triangle xy},
 \tag{PV3}
\]
two independent genuine factorial currents on the **predeletion** graph $C$. It is neither DRC's law on $D$ nor the original pair of NS currents. Its total boundary is $xy$. Let $\operatorname{Piv}_e^{xy}$ mean that $x,y$ are connected in its total positive support and become disconnected when edge $e$ is removed from that support. If $x=y$, this event is empty. It concerns complete integer support, including edges carrying positive even multiplicity.

## 2. Exact positive pivotal representation

For a total integer current let $F_A$ mean that each of its support components, including singletons, contains an even number of vertices of $A$. The fixed-total-current allocation proof of SFN2 and SD3 also holds after multiplication by any nonnegative function of that same total current. In particular it can retain $1_E$. Define
\[
 c_+=\mathbb P_D^{S,S\triangle uv\triangle xy}(E),\qquad
 c_-=\mathbb P_D^{S\triangle uv,S\triangle xy}(E).
 \tag{PV4}
\]
Both laws exist since $D$ is connected and all their source sets are even. The allocation identity with $1_E$ retained gives
\[
 h\mathbb P_D^{uv\triangle xy,0}(E\cap F_S)=ab'c_+,
 \qquad
 h\mathbb P_D^{uv\triangle xy,0}(E\cap F_{S\triangle uv})=ba'c_-.
 \tag{PV5}
\]
For clarity, conditional on a fixed total current of boundary $uv\triangle xy$, the number of first-colour allocations with any feasible boundary is the same. Changing its prescribed boundary to $S$, or to $S\triangle uv$, does not change the total weight or $E$. Dividing by the positive vacuum partition squared gives PV5, with exactly the products $ab'$ and $ba'$. This is ordinary labelled-copy switching; no independent support completion or sign convention is inserted.

On $E$, the events $F_S,F_{S\triangle uv}$ are disjoint. Conditional on the two complete root data in DRC, their sum has expectation $f^2$. Indeed equal even root parities allow $F_S$, equal odd root parities allow $F_{S\triangle uv}$, and unequal root parities make the exterior source odd and $f=0$. Consequently
\[
 hE_D^{uv\triangle xy,0}[1_Ef^2]=ab'c_++ba'c_-,\qquad
 ab'-ba'=ab'c_+-ba'c_-.
 \tag{PV6}
\]
The second equality also follows directly from SFN3, since the indicators agree off $E$. The first is the unsigned version and is the relevant new identification with PV2.

Now sample the currents in PV3. Conditional on their parities at $e$, their restrictions to $D$ are independent currents with the corresponding toggled sources. Their parity probabilities are $p,q$. This uses the exact even/odd edge sums $\cosh J,\sinh J$; the remaining conditional integer magnitudes are retained. The probabilities of the two directed pivotal sectors are therefore
\[
 \alpha:=\mathbb L_C^{S,xy}(\operatorname{Piv}_e^{xy},n_1(e)\text{ even},n_2(e)\text{ odd})
 ={tab'\over NN'}c_+,
\]
\[
 \beta:=\mathbb L_C^{S,xy}(\operatorname{Piv}_e^{xy},n_1(e)\text{ odd},n_2(e)\text{ even})
 ={tba'\over NN'}c_-.
 \tag{PV7}
\]
Here is the event equivalence needed for these formulas. If $e$ is $xy$-pivotal, sum the total boundary $xy$ over the $x$-component after deleting $e$. Only $e$ crosses it in the original positive support, so the total count on $e$ is odd. Thus exactly one of its two counts is odd, and its endpoints are disconnected in the support on $D$. Conversely, if the two parities at $e$ differ and $u,v$ are disconnected on $D$, the total source on $D$ is $uv\triangle xy$. The same formal-root parity proof as DRC3 places exactly one target occurrence in each of the $u,v$ components. The occupied edge $e$ joins them and is $xy$-pivotal. This also covers targets coinciding with query endpoints. Positive double-even occupation cannot create an omitted pivotal case: a pivotal cut with total boundary $xy$ requires odd total multiplicity.

Combining PV2 and PV6–7 proves
\[
 \boxed{\quad A_e^{xy}=r(\alpha+\beta)
 =r\,\mathbb L_C^{S,xy}(\operatorname{Piv}_e^{xy}),\qquad
 q-p=\alpha-\beta.\quad}
 \tag{PV8}
\]
Thus the two positive orientations can cancel in the actual kernel difference. All repeated source labels are already handled by the source-set notation. If $x=y$, $E$, both pivotal sectors and both sides of the amplitude identity are zero.

## 3. A nonmaximal coupling and its exactly weighted time account

PV7 gives $0\le\alpha\le(1-p)q$, $0\le\beta\le p(1-q)$. In view of PV8 the following array is a coupling of a Bernoulli $p$ answer $i$ and a Bernoulli $q$ answer $j$:
\[
 K_{01}=\alpha,\quad K_{10}=\beta,\quad
 K_{00}=1-p-\alpha=1-q-\beta,\quad
 K_{11}=p-\beta=q-\alpha.
 \tag{PV9}
\]
All entries are nonnegative; in particular $K_{00}\ge(1-p)(1-q)$ and $K_{11}\ge pq$. The mismatch probability is $d_e=\alpha+\beta=A_e^{xy}/r$. The common diagonal mass is $1-d_e$. Usually this is not the maximal coupling: its mismatch can exceed $|q-p|$. The individual current pair of PV3 defines the two numbers in PV7, but PV9 is a coupling of answer laws; it is not asserted to arise by revealing that fixed auxiliary current pair along the entire NS history.

Use N-v2's actual original four-mark probability $P$, proper shifted probability $Q$, $c=3-2\delta\in[1,3]$, and $b_0=G_G(x,y)>0$. Write
\[
 R_k={r_k^{xy}\over b_0}=c\,{dQ|_{\mathcal F_k}\over dP|_{\mathcal F_k}},\qquad
 \xi=R_0,\qquad d\Gamma=\xi\,dP_0,\qquad \Gamma(1)=c.
 \tag{PV10}
\]
These $R_k$ are finite-measure densities, not fixed-tuple mean-one likelihoods. Fix any same-observed-tree stop $\sigma\le T$ and optional initial event $B$. On nonbridge queries with targets in the queried component use PV9's diagonal as a substochastic common first-answer kernel; use the identical second-colour kernel in both laws. Elsewhere use their full identical kernel. A nonseparating bridge has identical forced first answers; the target-separating edge is not answered. Stop decisions and the next edge remain the original ones.

Start the common finite measure at $1_B\Gamma$. Its alive density $L_k$ against the original $P$ is recursively multiplied, on a common first answer $i$, by $K_{ii}/P(i\mid\mathcal F_k)$; the common second-answer factor cancels. Denominators occur only on supported branches. Since $K_{ii}\le P(i\mid\mathcal F_k)$ and $K_{ii}\le Q(i\mid\mathcal F_k)$,
\[
 0\le L_k\le1_B\min\{\xi,R_{k\wedge\sigma}\}.
 \tag{PV11}
\]
This is the same two-domination mechanism proved for the maximal common kernel in FD5–10. It applies to PV9 because both diagonal inequalities hold. The reference with the same initial marks is $1_B\xi P$, not $P$. Future killing can change terminal-survivor marginals, so $L_k$ denotes **alive** prefix mass throughout.

At bounded horizons the conditional mean decrement is exactly $L_kd_{e_k}$. The bound by the single integrable initial variable $1_B\xi$, together with $\sigma<\infty$ under $P$, proves $L^1$ convergence of the padded alive densities. Domination by $R_k$ also bounds alive mass on $\{\sigma>n\}$ by $cQ(\sigma>n)\to0$. Thus the terminal measure $K_\sigma$ exists, has no escaped infinite-record mass, and
\[
 \boxed{\quad E_P\sum_{k<\sigma}L_kd_{e_k}
 =\Gamma(B)-K_\sigma(1)\le\Gamma(B)\le c.\quad}
 \tag{PV12}
\]
Nonnegative sums permit Tonelli; no expected lifetime is required. This construction is already justified directly on the actual critical countable transcript by the proper-law input, rather than by passing a discontinuous threshold through weak convergence.

Put $D_k=L_k/R_k\in[0,1]$; $R_k>0$ on the supported common stopped tree. Then the exact original-law rewriting is
\[
 E_P\sum_{k<\sigma}L_kd_{e_k}
 =E_P\sum_{k<\sigma}D_k{A_{e_k}^{xy}\over b_0}
 ={1\over V}E_\mu\sum_{x,y}w_xw_y
       \sum_{k<\sigma(x,y)}D_k A_{e_k}^{xy}\le c.
 \tag{PV13}
\]
Here every target occurrence retains its original weight, and the equality uses $\pi_{xy}=w_xw_yb_0/V$ exactly. Contributions at nodes outside the queried target component or at bridges are zero. With $B=\Omega$, under each fixed tuple's proper shifted conditional law, $D_0=1$, its nonbridge update is $D_{k+1}=D_kK_{ii}/Q(i\mid\mathcal F_k)$, and its expected loss is $D_kd_{e_k}$. For a general initial $B$, the extra indicator is retained. No independent target or auxiliary-history expectation replaces the left side.

The weight $D_k$ cannot be dropped by these calculations. Indeed PV9 implies $K_{ii}/Q(i\mid\mathcal F_k)\ge P(i\mid\mathcal F_k)$, so with $B=\Omega$ and $k\le\sigma$
\[
 D_k\ge\prod_{j<k}P(\xi_{1,j}\mid\mathcal F_j)
 ={t^{\sum_{j<k}\xi_{1,j}}g_{H_k}(S_{1,k})
   \over G_G(a,b)\prod_{j<k}(1+t\gamma_j)}.
 \tag{PV14}
\]
The last equality is the exact first-colour partition telescope on the realized nominal record, including forced nonseparating bridges; $\gamma_j=G_{H_j-e_j}(u_j,v_j)$, which is zero for a bridge. It is not an estimate bounded below independently of source or time. The second colour selects some future queries, and its answers have not been omitted from the record; the displayed product simply isolates the first-colour conditional factors along that record. Finite-horizon positivity gives no uniform inverse-survivor bound.

For comparison with the proved FD moment, set $Z_k=\max(a,b)$ at a nonbridge. Since $f^2\le1$, the very same DRC vacuum comparison gives
\[
 {A_e^{xy}\over b_0}\,Z_k^2
 \le { (1+t)^2\over t^2}\,\Delta\kappa_k,
 \qquad \Delta\kappa_k=\Delta_{xy}/b_0.
 \tag{PV15}
\]
One can obtain this safe constant from $A\le\Delta_{xy}/(ds^2)$ and $s\ge tZ_k/(1+t)$. Multiplication by $D_k\le1$ and the **original** loss telescope gives $\int Z^2d\mathfrak D_{\rm piv}\le((1+t)^2/t^2)l$, where $d\mathfrak D_{\rm piv}=L_kd_{e_k}dP$ on the pre-answer node space. Its total is bounded by PV12. This is FD's source-moment argument applied to the explicitly identified nonmaximal mismatch. It is not an unweighted occupation bound, and it is not a new claim that small residual sources are unlikely. The generic FD crossing lower bound and initial-Hölder hitting mechanism can likewise be applied if their exact assumptions are imposed; no new such asymptotic theorem is needed or claimed here.

## 4. A genuinely reachable cubic prefix with constant target likelihood

The following analytic example establishes a pointwise limitation even on an admissible original cubic NS instance. It is not a macroscopically separated four-mark example. Fix coordinates
\[
 u=(0,0,0),\quad v=(0,1,0),\quad z=(0,0,1),\quad
 x=(1,0,0),\quad y=(-1,0,0),\quad f=zu,\quad e=uv.
 \tag{PV16}
\]
Before any currents or marks are sampled, fix a deterministic ambient vertex well-order with $u\prec z\prec x$, and incidence orders for which $f$ is first at $z$, while $e$ is first at $u$. Restrict these same orders to growing boxes. Such orders are allowed by the original NS policy; no history-dependent policy change occurs. This example is conditional on these specified order relations. It does not assert reachability under a different pre-selected ordering, for example a separately fixed radial policy.

Choose the physical generating pair $(a,b)=(x,z)$ and targets $(x,y)$. The original two current sources are $(xz,0)$. They give positive initial mark probability under every full Gaussian at fixed $R$. Initially $z$ is the first charged vertex; its first query is $f=zu$. Prescribe its answers to be $(0,1)$. This has strictly positive probability: $G-f$ is connected, so both first-source sectors and the nontrivial vacuum odd sector are feasible and positive. The first-colour residual source remains $\{x,z\}$; the second becomes $\{u,z\}$. The next query is therefore $e=uv$ at the newly charged first vertex $u$. Both $f$ and $e$ are nonbridges; deleting either at its query does not separate $x,y$. The ordinary extinction or common pre-separation stop has not fired. This proves legality and positive probability of the prefix, rather than merely embedding a convenient graph into the lattice.

The resulting predeletion graph is $C=\mathbb Z^3-f$, with $D=C-e$, and $S=\{x,z\}$. On symmetric containing free boxes the same finite description holds. Reflection of the first coordinate exchanges $x,y$, fixes $u,v,z$, and preserves both deleted edges. It maps $S$ to $S\triangle xy=\{y,z\}$ and $S\triangle uv$ to $S\triangle uv\triangle xy$. Hence on this actual prefix
\[
 a'=a,\qquad b'=b,\qquad r=1,\quad q=p,
 \qquad r_{\rm even}=a'/a=1,\quad r_{\rm odd}=b'/b=1.
 \tag{PV17}
\]
Both first answers are feasible. The common second answer cannot alter the first-source response once the same edge has been deleted. Thus every finite-valued potential depending only on the target likelihood $r$, or only on $R=r/b_0$ with these fixed marks, has zero one-step drift at this prefix. Ordinary target covariance, the actual residual source and geometry are not fixed by this observation; potentials depending on them are not excluded.

Nevertheless the pivotal probability in PV8 is strictly positive. Under $\mathbb L_C^{xz,xy}=\mathbb P_C^{xz,yz}$, prescribe the first current to have count one along
\[
 x-u-v-(0,1,1)-z,
\]
and the second to have count one along
\[
 z-(-1,0,1)-y.
\]
Set all their other counts on edges incident to the union $U_0$ of these seven vertices to zero. These paths use no deleted edge $f$; the resulting total support on $U_0$ is a simple six-edge $xy$ path with $e$ pivotal. All boundary-crossing counts are zero, so any pair of exterior vacuum completions preserves this event. Let $F_0$ be all edges of $C$ incident to $U_0$; $\lvert F_0\rvert\le42$. In a finite containing box its probability is exactly
\[
 J^6\,{\mathbf Z_0(C-F_0)^2\over
              \mathbf Z_{xz}(C)\mathbf Z_{yz}(C)}
 \ge J^6e^{-2J|F_0|}\ge J^6e^{-84J}>0.
 \tag{PV18}
\]
Here $\mathbf Z$ is the factorial-current partition sum. Each denominator is at most $\mathbf Z_0(C)$, since a spin-product expectation is at most one. The vacuum ratio is at least $e^{-J|F_0|}$ by bounded positive spin edge-removal tilt. The prescribed nonzero counts have factorial one; four belong to the first current and two to the second. The finite local event and its uniform positive bound pass to the actual critical sourced current law. Therefore
\[
 A_e^{xy}\ge J^6e^{-84J}>0,\qquad J_{xy}=0
 \tag{PV19}
\]
at this genuinely attainable prefix, with $J=\beta_c$ in the critical model. The two directional probabilities in PV7 are equal and positive here. This is cancellation of positive orientations, not absence of pivotal geometry.

The generating and target pairs share $x$. Consequently the example fails RA's four distinct macroscopic-mark separation condition and is not used to contradict a retained-sector bound. Its probability is only asserted positive for each fixed width, not bounded below as $R\to\infty$. It excludes any pointwise upper payment of the full unsigned amplitude by the local drift of a likelihood-only potential with no other term. It neither excludes a genuine original-law averaged time bound nor proves one. In particular the separately established ordinary source-weighted bound PV15 remains valid.

## 5. Critical and full-source passage

All local identities hold for fixed feasible sources and a fixed finite deleted prefix before taking a growing-scale limit. DRC v2's Section 6 supplies the precise auxiliary-law foundation: condition both critical vacuum currents to be zero on a fixed finite deleted edge set, then use bounded finite-path parity tilts, finite edge toggles and the independent even decoration to construct any fixed feasible finite-source pair. The resulting complete root components are finite almost surely. This is not absolute continuity of two raw current laws with different deterministic source boundaries.

The same construction applies to both laws on $D$ in PV4 and to PV3 on $C$. For $E$, and for the $xy$-pivotal event, record the complete relevant root components with both integer currents on their incident edges. Their outcomes form a countable space of finite data, every atom is a cylinder, and the limiting data have total mass one. Atom convergence therefore gives total-variation convergence of this rooted datum. It does **not** give total-variation convergence of the whole infinite current law. Pivotality and the parity at $e$ are determined by these data; all probabilities used in PV4–8 are bounded. Positive finite-source normalizers converge at the fixed prefix. Thus PV5–8 pass without inverse-source uniformity. One can alternatively pass the already proved DRC auxiliary expectation first and its bounded directional probabilities second; the prefactors are the same fixed positive ones.

The example uses symmetric free boxes containing its finite pattern, then this fixed-source critical cylinder limit. Reflection symmetry survives that limit. Its prescribed prefix has positive actual probability because each of its finitely many feasible local kernels is positive. It requires no whole-law TV or tail estimate for the stopping time.

Only after the original critical $P,Q$ laws have been constructed at one fixed real Gaussian width are PV9–15 defined on their common countable stopped record tree. Their inherited almost-sure finite stopping under both proper laws and $L\le\xi$ prove the terminal statements directly. No equality between an unbounded finite-box occupation expectation and its infinite-volume limit is asserted. Full-source sums in PV13 and PV15 use the actual original Gaussian and nonnegative Tonelli, with $\Gamma(1)=c<\infty$. Extra predictable retained masks may restrict the paid nonnegative sums, but cannot remove $D$. None of these steps enlarges the same-H scale family in previous work or proves its intersection with an arbitrary deficit-collapse sequence.

## 6. Attribution, scope and the remaining payment

The new calculations are PV5–9's unsigned pivotal/coupling identification and PV16–19's reachable pointwise cancellation example. PV5 uses the already proved SFN/SD fixed-total allocation, PV6 uses DRC's complete-root exterior factor, and the generic survivor machinery of PV10–13 follows P36/FD. PV14 is the standard exact source partition telescope; PV15 is the already available DRC/SFN-style source-weighted domination, now applied to the identified nonmaximal mismatch. These reused mechanisms are expressly not claimed as new foundational results or as first proofs of finite common-prefix mass.

P35 already pays the one-good-post-source $R$-weighted TV sector and retains complementary original KL. P36 already proves finite maximal first-disagreement mass, its prospective-source second moment and an original $P$ predictable hitting lower bound under its precise same-H/crossing assumptions. Those manuscripts and their entire independent reviews were read, with exact identities in this note's ledger; no unseen ancestry is silently added. The new pivotal measure can lose mass even when P36's maximal mismatch is zero, exactly as PV19 shows. This distinction prevents replacing the DRC unsigned time integral by an already paid target-likelihood fluctuation account.

The open payment remains an upper bound for the original, **undiscounted** weak-source amplitude or its retained restrictions. PV13 pays only its explicitly survivor-weighted version by a constant $c$, not by $O(l)$. A once-only pivotal count for a single sampled graph would require a new coupling of all nodewise auxiliary laws; none is provided. A terminal feasibility or entropy argument would have to retain its actual Radon–Nikodym factors and account for the orientation cancellation. No mean lifetime, source-pair persistence, macro-event frequency or small source denominator is assumed.

Root requested research on original time/density payment and, after receiving the candidate formulas, requested exact integer-current, overlap, policy and proper-law checks. Root supplied no new equation or proof of this candidate. Audit_scale's parallel branch-biased source-law research was not merged into it. The author is the upstream N/RB author and DRC/HSA/BAC nonauthor reviewer; those roles do not provide an independent vote for this successor. A separate full nonauthor review is required. Only new scratch files and exact source caches were written. No mathematical program, graph enumeration, simulation, symbolic checker or previous checker was run; scripts only handled metadata and file identity. All frozen predecessors, repository files and peer units remain unchanged. The original non-Gaussian conformal scaling-limit problem is open.
