# Higher annular insertion: chain normalization and the signed remainder

Research date: 2026-10-07 UTC. Independent unit 3.3.2, batch 17, current branch. All repository files were read only. The source checkpoint supplied by the root investigator is 24ec79bc14b0d014a86616548f0d9550ccb45df8; the branch's sources are identified exactly in the companion read ledger.

## 1. Result and remaining estimate

This note investigates whether the actual critical pair-current exterior estimate \(C/\log N\) can be improved by higher annular insertions. Four conclusions are proved.

* Every fixed-order positive ordered-chain measure has mass \(1+O_r(L^{-1})\), uniformly in the allowed near roots and common far endpoint. Its normalized law has near-root response \(O_r(|x-x'|/m)\). This requires only the already proved two-hit input, not an unproved \(r\)-hit chain inequality.
* Every strictly ordered three- or four-marker insertion has an exact finite colored-current expansion. The new retained-color term is a finite difference of genuine vertex-deleted two-point functions over the partition of the unhit target components.
* The pointwise nonnegative component-record structure of the one-target gain fails at the next order. A homogeneous four-cycle, at every \(\beta>0\), has a positive-probability record for which the two-component difference is \(-(\tanh\beta)^4\). This does not assert that the fully averaged two-target gain is negative.
* Repeated-scale terms in ordinary powers have a genuine positive \(L^{-1}\) mass. A distinct-scale correction removes these terms algebraically. Its remaining signed measure, including every chain-mass and colored-insertion correction, is stated exactly. No \(O(L^{-2})\) bound for that measure is obtained.

Thus one previously conditional algebraic part of the higher-order route is resolved: positive chain masses and their normalization. The critical exterior modulus itself is not improved in this note. The original pure-power amplitude, full-sequence field law and non-Gaussian conformal target remain open.

## 2. The actual annular setup

Use precisely the setup of input/batch15-peer-3.3.3-quadratic-annular-source-comparison.md, §§1–7, and the quantitative outer cut in work/quantitative-annular-deficit.md. The original law is

\[
Q_x=\mu_{xp}\otimes\mu_0,
\qquad x,x'\in\Lambda_n,\quad p\notin\Lambda_N,
\qquad m\ge6n,\quad M\ge2m,\quad N\ge C_0M.
\tag{HI1}
\]

The observation is every integer count on \(\mathcal E_N=\mathbb E\setminus E(\Lambda_N)\), including boundary-crossing edges. Fix the same \(L\) separated critical regular radii \(R_1<\cdots<R_L\) in \([m,M/2]\) and the same nonempty admissible sets \(\mathcal A_k\) for both roots. Their definitions depend on the original critical two-point function and \(p\), not on any observable or sampled current.

\[
a_x(z)=\frac{G(x,z)G(z,p)}{G(x,p)},\quad
A_x(k)=\sum_{z\in\mathcal A_k}a_x(z),\quad
\delta_{x,k}(z)=\frac{a_x(z)}{A_x(k)},\quad
S_x(k)=G(x,p)A_x(k).
\tag{HI2}
\]

For each \(k\), \(\delta_{x,k}\) is a probability on its annulus. The normalized occupation is

\[
U_k=\frac1{A_x(k)}\sum_{z\in\mathcal A_k}I_z,\qquad
I_z=\mathbf1_{\{x\leftrightarrow z\text{ in }n_1+n_2\}},
\qquad U=\frac1L\sum_kU_k.
\tag{HI3}
\]

All random-variable identities below are first established in one finite free graph \(\Gamma\), with that graph's own positive correlations in (HI2)–(HI3). In particular \(E_\Gamma U_k=E_\Gamma U=1\) exactly. The critical deterministic chain coefficients are limits of those finite coefficients. A nonlocal occupation variable is not passed through weak convergence without a separate argument.

The two-hit proof already establishes

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}E_\Gamma U_k^2\le C,\qquad
c_{x,2}=1+O(L^{-1}),
\tag{HI4}
\]

where \(c_{x,2}\) is the limiting ordered two-chain mass defined below. The proof of (HI4) uses the actual one-target retained-color gain, the same-scale bound including coincident markers, and selected-rank decay. The free-box limit at \(\beta_c\) is taken at fixed \(m,M,N\), marker sets, source positions and \(L\).

The following deterministic consequence of regularity will be useful. For \(k<l\), \(z\in\mathcal A_k\), \(w\in\mathcal A_l\), put

\[
T_x(k,z;l,w)
=\frac{G(x,p)}{G(z,p)}\frac{G(z,w)}{G(x,w)}.
\tag{HI5}
\]

The admissible-set inequality controls the first ratio by \(1+C R_k/|p|\). Both \(w-z\) and \(w-x\) lie in the enlarged regular annulus at \(R_l\), so the second ratio is at most \(1+C R_k/R_l\). Therefore

\[
0<T_x(k,z;l,w)\le1+C\,2^{-(l-k)}.
\tag{HI6}
\]

Here \(l-k\) is the rank difference in the retained list. Fixed geometric thinning ensures \(R_k/R_l\le C2^{-(l-k)}\); no dense sequence of dyadic labels is assumed. Because \(|p|\ge N\ge C_0M\ge C_0R_l\), the far-endpoint term has the same bound. The constant is uniform in the actual far endpoint and both allowed near roots.

## 3. All fixed-order chain masses follow from the two-chain mass

For \(1\le r\le L\), define the positive measure

\[
\mathcal C_{x,r}
=\frac{r!}{L^r}
\sum_{\substack{k_1<\cdots<k_r\\z_j\in\mathcal A_{k_j}}}
\frac{G(x,z_1)G(z_1,z_2)\cdots G(z_{r-1},z_r)G(z_r,p)}
{G(x,p)\prod_{j=1}^r A_x(k_j)}\,\mu_{z_rp}.
\tag{HI7}
\]

Let \(c_{x,r}=\mathcal C_{x,r}(1)\), \(q_{L,r}=(L)_r/L^r\), and \(\Pi_{x,r}=\mathcal C_{x,r}/c_{x,r}\). All summands are positive. In particular \(c_{x,r}>0\) whenever \(L\ge r\). The first mass is exactly one.

**Theorem 1.** For every fixed integer \(r\ge1\), there is \(C_r<\infty\), depending only on \(r\) and the retained regularity constants, such that

\[
\boxed{|c_{x,r}-1|\le C_r/L.}
\tag{HI8}
\]

For large enough \(L\), \(c_{x,r}\ge1/2\). Moreover,

\[
\boxed{
\|\Pi_{x,r}-\Pi_{x',r}\|_{\rm TV}
\le C_r |x-x'|/m.
}
\tag{HI9}
\]

The measures in (HI9) retain the entire exterior count record when so projected, and the same estimate holds for their complete-current mixture law because their constituent laws \(\mu_{z_rp}\) are identical at both roots.

### 3.1 The aggregate absolute two-link error

Let \(E_{k,l}\) integrate \(z,w\) independently under \(\delta_{x,k}\otimes\delta_{x,l}\). Rewriting the two-chain coefficient gives

\[
c_{x,2}=\frac2{L^2}\sum_{k<l}E_{k,l}T_x.
\tag{HI10}
\]

Since \(q_{L,2}=1-L^{-1}\), (HI4) implies

\[
\left|\sum_{k<l}(E_{k,l}T_x-1)\right|\le CL.
\tag{HI11}
\]

The one-sided pointwise bound (HI6) implies

\[
\sum_{k<l}E_{k,l}(T_x-1)_+
\le C\sum_{k<l}2^{-(l-k)}\le CL.
\tag{HI12}
\]

Using \(|t-1|=1-t+2(t-1)_+\) and combining (HI11)–(HI12) gives the genuinely absolute bound

\[
\boxed{\sum_{k<l}E_{k,l}|T_x-1|\le CL.}
\tag{HI13}
\]

Only the scalar two-chain mass and the pointwise upper regularity bound have entered. No three- or four-hit expectation has been used.

### 3.2 Product telescoping and its combinatorial factor

Apart from the common factor \(r!/L^r\), the coefficient of a fixed chain in (HI7) is

\[
\prod_{j=1}^r\delta_{x,k_j}(z_j)
\prod_{j=1}^{r-1}T_x(k_j,z_j;k_{j+1},z_{j+1}).
\tag{HI14}
\]

This is an exact identity: every intermediate \(G(z_j,p)\) and every factor of \(G(x,p)\) cancels. In particular the unnormalized source partition in (HI7) is unchanged.

By (HI6), each \(T\) is at most a fixed \(D\ge1\). Thus

\[
\left|\prod_{j=1}^{r-1}T_j-1\right|
\le D^{r-2}\sum_{j=1}^{r-1}|T_j-1|
\quad(r\ge2).
\tag{HI15}
\]

For a fixed pair \(k<l\), the number of increasing \(r\)-tuples in which this pair is consecutive is at most \(\binom{L-2}{r-2}\). All other independent marker weights integrate to one. Consequently (HI13)–(HI15) yield

\[
\begin{aligned}
|c_{x,r}-q_{L,r}|
&\le
\frac{r!}{L^r}D^{r-2}\binom{L-2}{r-2}
\sum_{k<l}E_{k,l}|T_x-1|\\
&\le C_r/L.
\end{aligned}
\tag{HI16}
\]

Also \(0\le1-q_{L,r}\le r(r-1)/(2L)\), by the collision union bound for \(r\) independent uniform indices. This proves (HI8). The constants need not be uniform in a growing \(r\); (HI15) explicitly allows an exponential dependence on \(r\).

The same calculation controls the total variation of the normalized full chain-index law relative to independent \(\delta_{x,k_j}\) markers on a uniformly chosen increasing \(r\)-tuple. Its bound is \(C_r/L\). This is an index-law statement; it is not an \(r\)-hit current estimate.

### 3.3 Near-root response and every far-source factor

Set \(h=|x-x'|/m\). Regularity gives \(G(x',z)/G(x,z)=1+O(h)\) on every marker annulus. If \(h\) is larger than a fixed small constant, (HI9) follows from TV \(\le1\) after increasing \(C_r\). Assume otherwise.

The raw chain coefficient can be written as

\[
\frac{r!}{L^r}\,
\frac{G(x,p)^{r-1}G(x,z_1)G(z_1,z_2)\cdots G(z_r,p)}
{\prod_{j=1}^r S_x(k_j)}.
\tag{HI17}
\]

Each \(S_{x'}(k)/S_x(k)=1+O(h)\). Therefore the ratio of the coefficient at \(x'\) to the one at \(x\) is

\[
\left(\frac{G(x',p)}{G(x,p)}\right)^{r-1}
(1+O_r(h)).
\tag{HI18}
\]

The first factor is common to every chain index. It appears with the same relative error in \(c_{x',r}/c_{x,r}\), and cancels after each chain is divided by its own exact mass. This proves (HI9) by comparing positive weights of identical constituent laws. There is no assumption that \(G(x',p)/G(x,p)\) already has a quantitative rate.

Distinct retained annuli are disjoint after the fixed thinning; all strictly ordered chain markers are distinct physical vertices. The root lies strictly inside the first marker annulus and \(p\) lies beyond the last. Thus no source pair in (HI7) collapses. Repeated vertices within powers of one \(U_k\) are retained separately in section 6 and are not covered up by ordering.

## 4. Exact higher insertion with a retained exterior color

This section is an exact finite-graph calculation. Source sets always use symmetric difference. Let \(z_0=x\), and let \(z_1,\ldots,z_r\in\Lambda_M\) be distinct ordered markers. The far endpoint \(p\) is distinct from all of them.

For distinct \(a,b,p\) and a finite target set \(W\) avoiding \(b\), define

\[
J_{a,b,p;W}(F)
=E_{\mu_{bp}\otimes\mu_{ab}}
 \left[F(m)\prod_{w\in W}\mathbf1_{\{b\leftrightarrow w\}}\right]
-E_{\mu_{bp}\otimes\mu_0}
 \left[F(m)\prod_{w\in W}\mathbf1_{\{b\leftrightarrow w\}}\right].
\tag{HI19}
\]

Here \(m\) is the retained \(bp\)-color; both connectivities use the union of that color with the displayed independent auxiliary current. The bounded function \(0\le F\le1\) depends only on the retained color's exterior integer counts. It is never replaced by a function of the total current.

Put

\[
b_i=\frac{G(z_{i-1},z_i)G(z_i,p)}{G(z_{i-1},p)},\qquad
C_i=\prod_{j=1}^i b_j
=\frac{G(x,z_1)\cdots G(z_{i-1},z_i)G(z_i,p)}{G(x,p)}.
\tag{HI20}
\]

**Theorem 2.** There is an exact decomposition

\[
\boxed{
E_{Q_x}\left[F(n_1)\prod_{j=1}^r I_{z_j}\right]
=C_r\mu_{z_rp}(F)
+\sum_{i=1}^{r-1}C_iJ_{z_{i-1},z_i,p;\{z_{i+1},\ldots,z_r\}}(F)
+\varepsilon_r(F),
}
\tag{HI21}
\]

where, with the finite graph's actual pair-source tail,

\[
|\varepsilon_r(F)|\le\rho_M^\Gamma(N)\sum_{i=1}^rC_i,
\qquad \varepsilon_r(1)=0.
\tag{HI22}
\]

In particular the three-marker terms are exactly \(C_1J_{\{z_2,z_3\}}+C_2J_{\{z_3\}}\); the four-marker terms are exactly \(C_1J_{\{z_2,z_3,z_4\}}+C_2J_{\{z_3,z_4\}}+C_3J_{\{z_4\}}\), with the roots and retained sources prescribed in (HI21).

**Proof.** The finite exterior switch chooses a labeled subcurrent from the total with boundary \(\{z_1,p\}\) which equals the total on every observed edge. Toggling its allocation transfers the original first-color exterior to the second-color exterior. The source allocation changes from \((xp,0)\) to \((xz_1,z_1p)\), with exact partition ratio \(b_1\). Fixed-total labeled allocations have equal common weights; counting allocations recovers the original factorial current weights.

On the switched law \(x\leftrightarrow z_1\) is forced, so all remaining total-current hit indicators are hits from \(z_1\). Subtract the fresh original vacuum auxiliary law from the actual \(xz_1\) auxiliary law; their difference is exactly (HI19). Apply the same operation recursively only to the resulting base \(\mu_{z_1p}\otimes\mu_0\). The source factors telescope as in (HI20).

At step \(i\), the omitted good-event restriction has signed error bounded by \(b_i\rho_M^\Gamma(N)\) times the incoming prefix factor. Indeed the good exterior allocation exists whenever the \(z_{i-1}z_i\) source component remains inside \(\Lambda_N\): take the whole \(z_ip\) color and add the sourceless components of the other color touching observed edges. Remaining hit indicators are retained until the bound by one. This gives the sum in (HI22). When \(F=1\), ordinary switching applies without the exterior good-event restriction, so every such remainder vanishes exactly. QED.

The auxiliary color is freshly vacuum only in each expressly subtracted base law. The discarded difference (HI19) remembers the replaced source pair. The original total is retained through each individual switch, not through a fictitious common total for all stages.

### 4.1 Explicit outer budget after the strict-order sum

Let \(B_x=\max_k|\mathcal A_k|/A_x(k)\). Sum (HI22) over the strict \(r\)-chain marker weights \(r!/(L^r\prod_jA_x(k_j))\). For a prefix of length \(i\), the remaining marker sums cost \(B_x^{r-i}\), and the increasing remaining index count is at most \(L^{r-i}/(r-i)!\). Thus

\[
\boxed{
|\mathcal E_{x,r}^{\rm out}(F)|
\le \rho_M^\Gamma(N)
\sum_{i=1}^r\binom ri c_{x,i}^\Gamma B_x^{r-i}.
}
\tag{HI23}
\]

Here the tail, masses and \(B_x\) all belong to that same finite graph. After the fixed-parameter free limit, Theorem 1 bounds each \(c_{x,i}\), the existing pair-source estimate gives \(\rho_M(N)\le CM^3/N\), and \(B_x\le C/g_*(M)\le CM^2\). Also \(B_x\ge1\), since the one-hit probability \(a_x(z)\le1\). Hence the limiting upper budget is

\[
C_r B_x^{r-1}\rho_M(N)
\le C_r M^{2r+1}/N.
\tag{HI24}
\]

For \(r=4\) this is \(C_4M^9/N\), not the quadratic \(CM^5/N\). These are only the outer switching errors in the higher identity. Choosing a small positive power for \(M\) controls them; it does not control the signed insertion terms in (HI21).

## 5. The exact component-partition formula and a negative record

Fix the retained current \(m\). For nonempty \(B\subseteq W\), let \(C(B)\) be the union of the complete components of \(m+n_0\) meeting \(B\), with \(n_0\sim\mu_0\). If \(b\notin C(B)\), the component-record argument gives

\[
\Pr_{\mu_{ab}}\big(b\not\leftrightarrow B\mid m\big)
=E_{\mu_0}\left[
\mathbf1_{\{b\notin C(B)\}}
\frac{G_{ab}^{\Gamma\setminus C(B)}}{G_{ab}^{\Gamma}}
\right].
\tag{HI25}
\]

Deleted correlations are zero if a required source vertex is deleted. Thus a record containing \(a\) but avoiding \(b\) receives zero augmented weight, as required by source parity. No zero partition function is divided out. Fixing the complete record forces the auxiliary crossing counts to vanish and leaves its exact outside partition function; if a crossing count of the retained color is positive, both record probabilities are zero. This proves (HI25) directly.

For a sample \(m,n_0\), discard targets already connected to \(b\), and let \(C_1,\ldots,C_q\) be the distinct complete components containing the remaining targets. A component can contain several target vertices. Define \(H_0=0\), and, for \(q\ge1\),

\[
\boxed{
H_q(C_1,\ldots,C_q)
=\sum_{J\subseteq\{1,\ldots,q\}}(-1)^{|J|}
\frac{G_{ab}^{\Gamma\setminus\bigcup_{j\in J}C_j}}{G_{ab}^\Gamma}.
}
\tag{HI26}
\]

Then the exact retained-color gain is

\[
\boxed{
J_{a,b,p;W}(F)
=E_{\mu_{bp}\otimes\mu_0}
\left[F(m)\,H_q(C_1,\ldots,C_q)\right].
}
\tag{HI27}
\]

**Proof.** Expand the all-target hit indicator by inclusion-exclusion over the events that a given target avoids the root. Apply (HI25) to every nonempty subset. For any one unhit component, the alternating sum over its nonempty subsets of target vertices is \(-1\). Grouping terms by which distinct components are selected therefore gives (HI26). If every target already meets the root, all nonempty avoidance indicators vanish and the integrand is zero, explaining the separate \(H_0=0\) convention. Repeated physical target labels in a product of indicators first collapse to one target; distinct components, not occurrence multiplicities, index (HI26). QED.

For \(q=1\), (HI26) is \(1-G_{ab}^{\Gamma\setminus C_1}/G_{ab}\ge0\), the retained one-target gain. For \(q=2\), it is

\[
H_2=1-\frac{G_{ab}^{\Gamma\setminus C_1}}{G_{ab}}
-\frac{G_{ab}^{\Gamma\setminus C_2}}{G_{ab}}
+\frac{G_{ab}^{\Gamma\setminus(C_1\cup C_2)}}{G_{ab}}.
\tag{HI28}
\]

Ordinary GKS domain monotonicity does not determine this second difference's sign.

### 5.1 A strict negative finite current record at the original coupling

Take a nearest-neighbor square with cyclic order \(b,v,a,w\), and attach a leaf \(p\) to \(b\) in the third coordinate direction. All five edges have the same coupling \(\beta>0\). This is a finite subgraph of \(\mathbb Z^3\); the example is valid at \(\beta=\beta_c\) as a finite-graph identity test.

Fix the retained \(bp\)-current to have count one on the leaf edge and zero elsewhere; choose the vacuum current to have every count zero. Both complete count configurations have positive probability in their actual source sectors. For targets \(W=\{v,w\}\), the unhit components are exactly \(\{v\}\) and \(\{w\}\).

Writing \(t=\tanh\beta\), the square's high-temperature expansion gives

\[
G_{ab}=\frac{2t^2}{1+t^4},\qquad
G_{ab}^{\Gamma\setminus\{v\}}=
G_{ab}^{\Gamma\setminus\{w\}}=t^2,\qquad
G_{ab}^{\Gamma\setminus\{v,w\}}=0.
\tag{HI29}
\]

The free leaf contributes a common \(\cosh\beta\) and cancels. The even square polygons are the empty set and full cycle; the \(ab\)-source graphs are its two length-two paths. Substituting (HI29) into (HI28) gives

\[
\boxed{H_2=-t^4<0.}
\tag{HI30}
\]

This is a strict failure of pointwise nonnegative component-record gain at the first higher insertion. It is not a counterexample to a three-hit Hamiltonian-chain upper bound, not a proof that \(J_{a,b,p;\{v,w\}}(F)<0\) after all vacuum records have been averaged, and not a claim about the same fixed record in an infinite critical box. The finite positive-record counterexample suffices to invalidate a proposed universal finite proof that applies GKS to make every term of (HI26) nonnegative.

### 5.2 What the inspected four-source Holder bound does not identify

The new peer two-source-deletion-stability.md was read in full. It proves, for nonnegative spin sources,

\[
\mathcal D(u,u,v,v)^2\le d(u)d(v),\qquad
E_{Q_u}\left[1-\frac{V_v^{(K)}}{V_v}\right]
=\frac{\mathcal D(u,u,v,v)}{2V_uV_v}.
\tag{HI31}
\]

Here \(Q_u\) first samples a pair with \(u_au_bG_{ab}/V_u\) and then its complete sourced-plus-vacuum root component. This is a useful bound for precisely that actual one-hole average.

In (HI27), the several disjoint holes are components of the same vacuum current together with a retained, observed \(bp\)-color. Their distribution depends on all targets and on that retained current. The multiplier \(F(m)\) observes its complete exterior counts. Neither this joint component law nor the alternating union deletion in (HI26) is the independent second-source query in (HI31). An identification or domination retaining that law would be new input. The finite negative value (HI30) is compatible with the nonnegative fourth-cumulant form in (HI31).

The root investigator's overlap audit found the same four-source Holder inequality already in this unit's gaussian-pinning-residual.md §7, with an independent review in review-pinning-and-inverse-covariance.md §7. This branch has not independently reread those two older sections and does not treat (HI31) as a newly available stronger premise. No conclusion from the external DSS theorem is adopted in Theorems 1–2 or the counterexample, and a new whole-primary reading claim is not made.

## 6. Ordinary powers contain unavoidable positive collisions

In every finite current law above, define the positive repeated-scale functional

\[
\operatorname{Col}_r(F)
=E\left[
\left(U^r-\frac{r!}{L^r}
\sum_{k_1<\cdots<k_r}\prod_{j=1}^rU_{k_j}\right)F
\right],
\qquad F\ge0.
\tag{HI32}
\]

All ordered tuples with a repeated scale are included. For example,

\[
L^3U^3
=\sum_iU_i^3+3\sum_{i\ne j}U_i^2U_j
+6\sum_{i<j<k}U_iU_jU_k,
\tag{HI33}
\]

\[
\begin{aligned}
L^4U^4={}&\sum_iU_i^4+4\sum_{i\ne j}U_i^3U_j
+6\sum_{i<j}U_i^2U_j^2\\
&+12\sum_{\substack{i;\ j<k\\j,k\ne i}}U_i^2U_jU_k
+24\sum_{i<j<k<l}U_iU_jU_kU_l.
\end{aligned}
\tag{HI34}
\]

Markers can coincide physically inside each repeated-scale power. They remain in these exact expressions.

**Proposition 3.** For every \(L\ge r\),

\[
\boxed{\operatorname{Col}_r(1)\ge1-\frac{(L)_r}{L^r}.}
\tag{HI35}
\]

In particular the lower bounds at \(r=2,3,4\) are respectively

\[
\frac1L,\qquad \frac3L-\frac2{L^2},\qquad
\frac6L-\frac{11}{L^2}+\frac6{L^3}.
\tag{HI36}
\]

**Proof.** For any nonnegative numbers \(u_1,\ldots,u_L\), their elementary symmetric polynomial satisfies

\[
\frac{e_r(u_1,\ldots,u_L)}{\binom Lr}
\le\left(\frac1L\sum_ku_k\right)^r.
\]

One direct proof fixes the sum and averages a pair of coordinates. The terms containing both coordinates have a nonnegative coefficient and their product increases under averaging; the remaining terms are unchanged. Compactness and successive pair averaging maximize \(e_r\) at equal coordinates. This gives the stated inequality, including zero coordinates.

Consequently the pointwise collision density in (HI32) is at least \((1-q_{L,r})U^r\). Jensen and \(EU=1\) give \(EU^r\ge1\). Every finite-volume moment exists because \(0\le U\le B_x^\Gamma<\infty\). This proves (HI35). The bound survives as a lower limit at fixed radii through free exhaustion; convergence of nonlocal \(U_\Gamma\) has not been asserted.

Thus bounding the repeated-scale measures of \(U^2,U^3,U^4\) separately in absolute variation really incurs \(L^{-1}\). The lower bound concerns these actual positive auxiliary measures, not the desired exterior response. It does not preclude cancellation between their signed coefficients.

## 7. A distinct-scale correction and its exact remaining colored measure

There is a useful algebraic way to remove the preceding collision altogether. For \(0\le j\le r\le L\), set

\[
V_j=\binom Lj^{-1}\sum_{k_1<\cdots<k_j}\prod_{i=1}^jU_{k_i},
\qquad V_0=1,
\]

\[
W_r=\sum_{j=1}^r(-1)^{j+1}\binom rj V_j,\qquad
R_r=\binom Lr^{-1}\sum_{k_1<\cdots<k_r}\prod_{i=1}^r(1-U_{k_i}).
\tag{HI37}
\]

Counting the number \(\binom{L-j}{r-j}\) of \(r\)-subsets containing a fixed \(j\)-subset proves the exact identity

\[
\boxed{1-W_r=R_r.}
\tag{HI38}
\]

This is sampling without replacement. Every repeated-scale term is absent before an absolute value is taken. The residual \(R_r\) can have either sign. Neither \(W_r\) nor the signed mixture below is claimed to be a positive reweighting.

Let \(\widetilde c_{x,j}=c_{x,j}/q_{L,j}\). Theorem 1 gives \(\widetilde c_{x,j}=1+O_j(L^{-1})\). Sum the higher insertion (HI21) with the \(V_j\) normalization and define \(\widetilde{\mathcal G}_{x,j}\) to be its explicit sum of the \(C_iJ\) terms. This gives the exact identity (HI39) below.

In the exact finite identities (HI39)–(HI41), every symbol carries the same suppressed superscript \(\Gamma\): in particular \(c^\Gamma,\Pi^\Gamma,A^\Gamma,U^\Gamma\) and every source correlation are computed in that finite graph. The critical quantities of Theorem 1 enter only after passage of their finite spin coefficients. No critical normalizer is inserted into a finite expectation.

\[
E[V_jF]
=\widetilde c_{x,j}\Pi_{x,j}(F)
+\widetilde{\mathcal G}_{x,j}(F)
+\widetilde{\mathcal E}_{x,j}^{\rm out}(F).
\tag{HI39}
\]

The \(j=1\) gain is zero. Each outer remainder has mass zero and satisfies (HI23) multiplied by \(q_{L,j}^{-1}\); for fixed \(j\) and large \(L\), this costs at most a fixed factor.

Writing \(b_{rj}=(-1)^{j+1}\binom rj\), define the exact signed remainder

\[
\begin{aligned}
\mathscr R_{x,r}(F)
={}&E[R_rF]\\
&+\sum_{j=1}^r b_{rj}
\left[
(\widetilde c_{x,j}-1)\Pi_{x,j}(F)
+\widetilde{\mathcal G}_{x,j}(F)
\right].
\end{aligned}
\tag{HI40}
\]

Equations (HI38)–(HI39) give

\[
\boxed{
\mu_{xp}(F)-\sum_{j=1}^rb_{rj}\Pi_{x,j}(F)
=\mathscr R_{x,r}(F)
+\sum_{j=1}^rb_{rj}\widetilde{\mathcal E}_{x,j}^{\rm out}(F).
}
\tag{HI41}
\]

At \(F=1\), the left side is zero, since \(\sum_jb_{rj}=1\), and every outer error is zero. Hence \(\mathscr R_{x,r}(1)=0\) exactly. This scalar cancellation does not bound its variation over exterior tests.

For \(r=4\), a sufficient new estimate is

\[
\sup_{0\le F\le1,\ F\ {\rm exterior}}
|\mathscr R_{x,4}(F)|\le C/L^2.
\tag{HI42}
\]

Together with (HI9), (HI23) and an admissible choice of polynomially separated radii, it would improve the corresponding fixed-pair exterior comparison to an integrable inverse-square logarithm. Equation (HI42) is not proved here. All its terms are specified in the actual finite color laws, and all source-normalized outer costs are separate.

Here is a concrete conditional consequence, with its limiting premise made explicit. Assume that there exists \(C_*<\infty\) such that, for every admissible geometric setup held fixed during free exhaustion, every allowed \(x,p\), and every fixed finite set of exterior edges,

\[
\limsup_{\Gamma\uparrow\mathbb Z^3}
\sup_{\substack{0\le F\le1\\F\text{ on that finite count projection}}}
|\mathscr R_{x,4}^{\Gamma}(F)|\le C_*/L^2,
\tag{HI43}
\]

where \(C_*\) is independent of \(n,m,M,N,L\), the admissible marker sets, near root, far endpoint and finite projection. Choose

\[
n\le N^{1/100},\qquad
m=\lceil N^{1/40}\rceil,\qquad
M=\lfloor N^{1/12}\rfloor.
\]

The critical regular-scale parameter \(\gamma=3\) is allowed: \(M/2\ge m^3\) eventually since \(1/12>3/40\). Fixed thinning leaves \(L\ge c\log N\). The original hierarchy holds on a tail, and the two additional budgets are \(n/m\le N^{-3/200}\) and \(M^9/N\le N^{-1/4}\). Apply (HI41) at both roots, compare its four normalized chain laws by (HI9), and pass each fixed count projection. The countable exterior argument in section 8 then gives

\[
\boxed{
\|\mu_{xp}|_{\mathcal E_N}-\mu_{x'p}|_{\mathcal E_N}\|_{\rm TV}
\le C\left[(\log N)^{-2}+N^{-3/200}+N^{-1/4}\right].
}
\tag{HI44}
\]

This conditional rate is integrable against \(dN/N\). Its sufficient near window is smaller than the unconditional quadratic window; it is a conditional gain in rate, not an unconditional improvement or a claim about comparable scales. The missing premise is exactly (HI43), including its uniformity and all colored remainder terms.

The distinction from the earlier ordinary polynomial is substantive: the same-scale positive measures (HI32) have been removed exactly. The remaining problem is a centered, distinct-scale multi-target deletion estimate, plus cancellation of the explicit chain-mass terms. A fourth moment for the ordinary \(U-1\), or the scalar identity \(\mathscr R_{x,4}(1)=0\), cannot replace this retained-exterior variation estimate.

## 8. Limit order, source scope and proof boundary

Theorem 1 concerns finite sums of critical spin coefficients and positive mixtures of the actual fixed-pair current laws. Its finite coefficients use each finite graph's own normalizer; fixing the critical marker sets and passing those coefficients proves the stated critical theorem. The two-chain input is obtained by finite moment bounds before this passage, as in the fully read quadratic proof.

Theorem 2 and (HI25)–(HI41) are exact finite-graph identities. All their source partitions, complete integer counts and same-scale partitions are explicit. No existence or weak continuity of an infinite-volume multi-target component record is assumed. A future proof of (HI42) must first bound its finite version uniformly or in the appropriate fixed-parameter upper limit. At fixed radii, the source-component tails in (HI22) are cylinder events and their coefficients converge; the critical upper budget (HI24) follows.

Once a finite-count exterior bound is obtained independently of the selected finite exterior edge set, it extends to the complete countable exterior sigma-algebra. For two finite signed measures use their total variation sum as a dominating finite measure; finite-coordinate conditional expectations converge in \(L^1\), so the supremum over finite count projections is the full variation. This extension supplies no missing estimate for (HI42).

The primary [ADC v4 Appendix A.2](https://arxiv.org/html/1912.07973v4) states after (A.11) that its proof does not extend to more than two steps. Its full component-record argument (A.1)–(A.3), two-hit proof (A.10)–(A.17), and Proposition 6.6's complete same-scale/ordered-scale proof were freshly read. [Panis v1 §5](https://arxiv.org/html/2406.15243v1#S5) was freshly read in full; it supplies the critical \(d=3\) regular-scale setup and first/second moment argument. This note preserves the corrected selected-rank interpretation and the finite colored switch instead of copying inconsistent labels in the printed displays.

The older own-unit audit work/review-local-source-and-annular-comparison.md, §§9 and 12–12.1, was read and searched against other own-unit work. It already identified the need for higher colored insertions and collision cancellation, but did not prove (HI8), (HI26), (HI30), (HI35), or the no-replacement formulation (HI37)–(HI41). No contradictory pre-existing higher moment theorem was found in the targeted own-unit search; this is not a claim of an exhaustive world-literature survey.

A small floating-point finite-graph search was used only to look for a negative fully averaged two-target gain, and did not produce a certified counterexample. It had no role in any displayed proof. The exact negative record (HI29)–(HI30) follows from the two square paths and its empty/full polygon expansion, with no count cutoff or numerical critical value. The search script and its limited record are retained separately; no infinite critical simulation was run.
