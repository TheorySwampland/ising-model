# P28: a second-colour Hellinger budget and matched-source query information

Research date: 2026-10-09 UTC. Unit: Ising 3.3.1. Main derivation: root;
projected-source extension: p26_native, incorporated by root.
This is a complete author-stage scratch manuscript, prepared for independent
nonauthor review. No canonical or peer file is modified by this manuscript.
The original non-Gaussian conformal scaling-limit problem and all O1–O5
remain open.

The result pays a different, explicitly delimited part of the original
first-colour predictable information cost. The second-colour source change
has the same normally completed joint submeasure as the first-colour
change, but its total mass is one. This gives an actual
deletion-loss bound for its entire Hellinger chain. On queries where the
two residual sources agree in the queried component, or on an actual
one-vertex-separated side containing the query and both targets, a bounded late
likelihood and a bounded actual detour convert that budget into a
first-colour KL budget. Neither restriction can be dropped here.

## 1. Unchanged experiment and the second changed law

Use the original experiment of
[IH](ns-predictable-prefix-information.md),
[UF](ns-normal-completion-information-budget.md),
[AD](ns-articulation-detour-information.md),
[KS](killed-source-critical-passage.md) and
[SP](single-stop-prediction-budget.md).
First let G be a finite connected loopless free zero-field ferromagnetic
graph, with a common coupling J>0 on its edges, t=tanh J, and a
nonzero nonnegative source w. The infinite application is the original
critical free nearest-neighbour state on the full cubic lattice, at
each fixed real Gaussian scale R. All couplings of surviving edges,
all source coefficients and all ordered physical marks remain unchanged.

Write
\[
 G_{xy}=g_G(x\triangle y),\quad
 V=\sum_{x,y}w_xw_yG_{xy},\quad
 \pi(x,y)=w_xw_yG_{xy}/V,\quad
 \delta=\frac{3V^2-\langle M_w^4\rangle}{2V^2}.
 \tag{HG1}
\]
P first samples independent ordered pairs (a,b) and (x,y) with law
\(\pi\otimes\pi\). Given these four marks u, its current law is
\(P_G^{a\triangle b,\varnothing}\). It follows the original simultaneous
NS rule, driven by the nominal charges initially
\((a\triangle b,\varnothing)\). Let \(\tau\) be its ordinary completion
time, \(H_k=G\setminus F_k\), and \(S_{1,k},S_{2,k}\) its two feasible
nominal residual boundaries.

As in IH, stop the observation at T immediately BEFORE the first query
whose deletion would separate x from y, or at ordinary completion if
there is no such query. Let E be the first alternative. The answer
to the first separating query is not observed. At k<T the next edge
and its two residual sources are functions of the already observed
prefix. The two targets remain connected, including at a successful
terminal pre-query prefix. The terminal E flag is observable at T,
and is not supplied at time zero. Write \(K^u\) for this original
conditional prefix law.

Put
\[
 r_{j,k}(u)=
 \frac{g_{H_k}(S_{j,k}\triangle x\triangle y)}
      {g_{H_k}(S_{j,k})},\qquad
 L_{2,k}=\frac{r_{2,k}}{G_{xy}} .
 \tag{HG2}
\]
All these denominators are positive on a feasible retained prefix.
In particular \(r_{2,0}=G_{xy}>0\) and \(L_{2,0}=1\).
The subscript 2 denotes the initially vacuum colour, not a second
independent NS history.

Define \(\widehat K_2^u\) by sampling the actual independent currents
\[
                 P_G^{a\triangle b,x\triangle y},
 \tag{HG3}
\]
then using the SAME nominal initial charges, query rule and stopping
observation T as above. Its nominal charges are not reinitialized
to the actual changed boundaries.

**Proper likelihood.** This is a probability on the same countable
terminal prefix space, and
\[
 \frac{d\widehat K_2^u}{dK^u}
      =L_{2,T}=\frac{r_{2,T}}{G_{xy}},\qquad
 E_{K^u}L_{2,T}=1,\qquad
 L_{2,n\wedge T}=E_{K^u}[L_{2,T}\mid\mathcal F_{n\wedge T}].
 \tag{HG4}
\]
Here the finite graph is immediate; the same statements hold directly
in the actual critical law.

To justify all of HG4, a nonseparating retained deletion leaves the
targets in one remaining component. Toggling their two charges
therefore preserves feasibility, in both directions, for every
retained original answer. This is the second-colour instance of IH's
support argument. The first-colour law is unchanged. A first
target-separating bridge would force the opposite second-colour
answer under the changed law, so the process stops before that
answer. Cancellation of finite-prefix parity partitions gives
\(r_{2,n\wedge T}/G_{xy}\). It does not by itself prove total mass.

For that last step use KS4 and Lemma KS-A, which explicitly include
the actual two-source law HG3. For every fixed tuple its nominal
killed or normally completed lifetime is almost surely finite.
Stopping just before killing consequently gives a genuine finite
terminal prefix almost surely. Summing the finite-cylinder densities
over all terminal atoms proves their mass is one. Taking marginals
of this same terminal probability gives the conditional-expectation
identity in HG4 and uniform integrability of the stopped likelihood.
No finite mean query time, full-current absolute continuity, or
entropy continuity across outer boxes has been assumed.

Define the joint probability
\[
             \widehat P_2(du,do)=P_U(du)\widehat K_2^u(do).
 \tag{HG5}
\]
Its initial mark marginal is exactly the original \(P_U=\pi\otimes\pi\).
The marked-prefix density \(d\widehat P_2/dP\) is \(L_{2,T}\).
In particular there is no first-colour initial measure \(\Gamma\)
or mass \(3-2\delta\) in HG5.

## 2. Common normal-completion measure and an actual Hellinger payment

Let
\[
 \ell_\beta=1-\frac{V_{H_\tau}(w)}V,\qquad
 l=E_\mu\ell_\beta,\qquad 0\le l\le\delta,
 \tag{HG6}
\]
where \(\mu\) is the original generating-pair NS law with ordinary
completion. SP9 gives the last inequality under precisely this law.

On \(E^c\), the second residual boundary is empty at \(\tau=T\).
Thus the restriction of \(\widehat P_2\) to normal completion has
original joint density
\[
 z=\mathbf1_{E^c}\frac{G_{H_\tau}(x,y)}{G_{xy}},
             \qquad 0\le z\le1,\qquad E_Pz=1-l.
 \tag{HG7}
\]
The upper bound is genuine edge-deletion GKS for the two-point
function. The mass calculation is the same as UF3–UF4: only to
compute this mass, restore the ordinary completed original record.
After a first target separation no later deletion reconnects the
targets, so its final covariance is zero. Summation over the
independent original target law cancels \(G_{xy}\) and gives
\(E_\mu V_{H_\tau}(w)/V=1-l\). Diagonal targets retain their
original contribution.

Consequently the finite measure \(\mathfrak F=zP\) is dominated by
BOTH P and \(\widehat P_2\), and has mass \(1-l\). It is exactly UF's
normally completed joint measure, not a newly conditioned reference.
The positive remainders \(P-\mathfrak F\) and
\(\widehat P_2-\mathfrak F\) each have mass l. Therefore, with total
variation in the sup-event convention and squared Hellinger distance
in the convention displayed here,
\[
 d_{\rm TV}(\widehat P_2,P)\le l,\qquad
 \mathfrak h^2(\widehat P_2,P)
 :=E_P(\sqrt{L_{2,T}}-1)^2
 =2-2E_P\sqrt{L_{2,T}}
 \le2l\le2\delta .
 \tag{HG8}
\]
For the last inequality, \(\sqrt{L_{2,T}}\ge z\) on \(E^c\)
because \(L_{2,T}=z\le1\) there, and z is zero on E. Thus the
affinity is at least \(1-l\). Equivalently use the common-mass
bound on total variation. This proof does not infer a forward or
reverse KL upper bound from small total variation.

All statements include l=0. In that case the two joint probabilities
coincide and their Hellinger chain below vanishes. If a=b, the
nominal experiment ends at time zero and the second-colour
likelihood is one. If x=y there is no source change and its entire
local cost is zero.

## 3. Exact predictable Hellinger chain

At an unabsorbed query write \(p_{2,k}\) and \(\widehat p_{2,k}\)
for the two probabilities of second-colour odd parity under the
original and unconditioned changed kernels, respectively. Define
\[
 \begin{split}
 h_{2,k}^2
  &=\left(\sqrt{\widehat p_{2,k}}-\sqrt{p_{2,k}}\right)^2\\
  &\quad+\left(\sqrt{1-\widehat p_{2,k}}
                     -\sqrt{1-p_{2,k}}\right)^2.
 \end{split}
 \tag{HG9}
\]
The notation \(h_{2,k}^2\) is a local squared Hellinger distance;
it is not a squared Bernoulli KL. Set it to zero after absorption
and on a common forced transition.

The first-colour conditional transition is identical under the two
laws. Given the prefix, the two remaining currents are independent.
Hence the affinity of the joint next parity answer is the affinity
of the second-colour Bernoulli answer,
\[
 A_k=\sqrt{p_{2,k}\widehat p_{2,k}}+
       \sqrt{(1-p_{2,k})(1-\widehat p_{2,k})}
       =1-\tfrac12h_{2,k}^2 .
 \tag{HG10}
\]
The query choice and the absorption rule are deterministic functions
of the prefix. Queried integer magnitudes, if retained, have the
same source-independent conditional law given the two parity bits;
they multiply this affinity by one. This does not add unqueried
complete currents to the observation.

The likelihood update and conditional expectation now give
\[
 E_P[\sqrt{L_{2,(k+1)\wedge T}}\mid\mathcal F_{k\wedge T}]
  =\sqrt{L_{2,k\wedge T}}\,
       (1-\tfrac12\mathbf1_{\{k<T\}}h_{2,k}^2).
 \tag{HG11}
\]
This is an exact identity even at a common deterministic bit;
the infeasible zero branches are simply absent from both kernels.
Telescoping from the initial value one proves
\[
 E_P\sum_{k<n\wedge T}\sqrt{L_{2,k}}\,h_{2,k}^2
        =2\left(1-E_P\sqrt{L_{2,n\wedge T}}\right).
 \tag{HG12}
\]

As \(n\to\infty\), HG4 gives almost sure convergence to \(L_{2,T}\).
The square roots are uniformly integrable: for \(B>0\),
\[
 E_P[\sqrt{L_{2,n\wedge T}};
                \sqrt{L_{2,n\wedge T}}>B]
       \le B^{-1}E_PL_{2,n\wedge T}=B^{-1}.
 \tag{HG13}
\]
Their means therefore converge. The sum on the left increases
monotonically. Combining HG8 and HG12 proves the exact chain and
the actual budget
\[
 \boxed{\;
 E_P\sum_{k<T}
       \sqrt{\frac{r_{2,k}}{G_{xy}}}\,h_{2,k}^2
   =\mathfrak h^2(\widehat P_2,P)
   \le2l\le2\delta .
 \;}
 \tag{HG14}
\]
This is a full fixed-scale statement, with no H-envelope hypothesis.
It controls all second-colour queries together, irrespective of
whether their actual residual sources are empty.
The square-root late likelihood is essential: HG14 is not a bound
with \(r_{2,k}/G_{xy}\) in its place.

For any measurable initial four-mark event B, or any predictable
nonnegative mask bounded by one, insertion of that mask on the
left of HG14 only decreases the nonnegative sum. In particular
its unnormalized restricted value is at most \(2l\), with no
division by the initial sector mass.

## 4. An elementary KL-to-Hellinger comparison with an explicit cost

For \(0<p<1\), \(0\le q\le1\), suppose both likelihood ratios
\(q/p\) and \((1-q)/(1-p)\) are at most B, where \(B\ge1\).
Then
\[
 d_{\rm Ber}(q\Vert p)
       \le (4+\log B)\,
          \big[(\sqrt q-\sqrt p)^2+
                 (\sqrt{1-q}-\sqrt{1-p})^2\big].
 \tag{HG15}
\]

Here is a direct proof. Write \(f(s)=s\log s-s+1\), with \(f(0)=1\).
For \(0\le s\le1\), the elementary inequality \(\log s\le s-1\)
gives
\[
 f(s)\le(s-1)^2\le4(\sqrt s-1)^2 .
 \tag{HG16}
\]
At s=0 use continuity. For \(1<s\le B\),
\[
 \frac{f(s)}{(\sqrt s-1)^2}
 \le\frac{(s-1)\log s}{(\sqrt s-1)^2}
 =2\log\sqrt s+\frac{4\log\sqrt s}{\sqrt s-1}
 \le\log B+4 .
 \tag{HG17}
\]
The first inequality uses \(s-1-\log s\ge0\); the last uses
\(\log v\le v-1\). At s=1 use the continuous limit.
Multiply these pointwise inequalities by the two original
Bernoulli probabilities and add. The linear terms cancel because
both Bernoulli distributions have mass one. This proves HG15
without any source-model assertion.

For an actual nonbridge query edge \(e\), let \(\ell_e\) be the
shortest alternate-path length in the actual \(H_k\setminus e\).
AD14 applies separately to each feasible residual source and its
target toggle. If \(\ell_e\le D\), \(D\ge1\), both original and
changed Bernoulli probabilities lie in
\[
 [\varepsilon_D,1-\varepsilon_D],\qquad
 \varepsilon_D=\frac{t^{D+1}}{1+t^{D+1}}.
 \tag{HG18}
\]
Indeed their odds lie between \(t^{\ell_e+1}\) and
\(t^{1-\ell_e}\). The smaller possible reference probability is
at least \(\varepsilon_D\). Thus HG15 applies with
\[
        B_D=\varepsilon_D^{-1}=1+t^{-(D+1)},\qquad
        4+\log B_D\le4+\log2+(D+1)\log(1/t).
 \tag{HG19}
\]
An ambient plaquette with a deleted edge is not an alternate path
for this argument.

## 5. Payment of matched-source first-colour queries

Let \(C_k\) be the actual connected component of \(H_k\) containing
the query edge. For deterministic \(M>0\) and integer \(D\ge1\),
let \(\mathcal A_k(M,D)\) be the following predictable marked-prefix
condition:

- \(k<T\), the query edge is a nonbridge, and \(\ell_e\le D\);
- \(x,y\in C_k\) and \(S_{1,k}\cap C_k=S_{2,k}\cap C_k\);
- \(L_{2,k}=r_{2,k}/G_{xy}\le M\).

All these conditions use the current graph, current sources,
initial marks and current correlations; none uses a future event.
The equality of residual boundaries is within the queried
component only. Other components can have different residual sources.

Component factorization of the parity partition gives, on this
sector,
\[
 r_{1,k}=r_{2,k},\qquad
 p_{1,k}=p_{2,k},\qquad
 \widehat p_{1,k}=\widehat p_{2,k}.
 \tag{HG20}
\]
The targets lie in the queried component, so every untouched
component factor cancels from both source ratios. The two original
boundaries and their two toggled boundaries then coincide inside
that component. This proves all three equalities, including
nonempty common residual boundaries. If instead the connected
target pair lies in another component, the first-colour edge law
does not change and its local KL is zero; such terms need not be
included in the sector.

There is a genuine enlargement of the same sector. Suppose the actual
query component has a one-vertex decomposition
\(C_k=H_0\cup H_1\), with intersection exactly \(\{z\}\), no edge
between the two exclusive sides, and the query edge and both targets
in \(H_0\). For \(j=1,2\), define its projected first-side boundary by
\[
 S_j^0=(S_{j,k}\cap(V(H_0)\setminus\{z\}))
       \mathbin{\triangle}
       \begin{cases}
        \{z\},&|S_{j,k}\cap(V(H_0)\setminus\{z\})|\text{ odd},\\
        \varnothing,&\text{otherwise}.
       \end{cases}
 \tag{HG20a}
\]
Allow this certificate as an alternative to equality on the whole
component whenever \(S_1^0=S_2^0\), still with the same M,D cutoffs.
The projected sets can be nonempty, and the two original source sets
elsewhere need not agree.

To prove HG20 for this enlargement, apply the exact articulation
factorization AD9–AD10 separately to each colour. Toggling both targets
in \(H_0\) leaves the other-side projected boundary unchanged and
changes \(S_j^0\) to \(S_j^0\triangle x\triangle y\).
The other-side factor cancels from each source ratio, even if its
two-colour values differ. The original and changed edge laws depend
only on the corresponding first-side projected boundary. Its equality
therefore proves the same three identities HG20. The argument includes
a target equal to z. The source at z is allocated by the parity rule
HG20a, not by silently copying its original membership to both sides.
Only an actual one-vertex factorization is used; no infinite block
tree or artificial deletion to create such a factorization is invoked.
Hereafter \(\mathcal A_k(M,D)\) includes this enlarged, predictable
certificate sector as well.

The original first-colour information cost on this sector is
\[
 \mathcal C_{\rm match}(M,D)
 :=E_P\sum_{k<T}\mathbf1_{\mathcal A_k(M,D)}
       \frac{r_{1,k}}{G_{xy}}\,
              d_{\rm Ber}(\widehat p_{1,k}\Vert p_{1,k}).
 \tag{HG21}
\]
It is a subcost of IH's original \(\mathcal C_R\), not the KL of a
newly conditioned current law. By HG15 and HG20 its summand is at
most
\[
 (4+\log B_D)L_{2,k}h_{2,k}^2
 \le\sqrt M(4+\log B_D)\sqrt{L_{2,k}}h_{2,k}^2 .
 \tag{HG22}
\]
Nonnegative summation and HG14 give the genuine original-law payment
\[
 \boxed{\;
 \mathcal C_{\rm match}(M,D)
       \le2\sqrt M(4+\log B_D)\,l
       \le2\sqrt M(4+\log B_D)\,\delta .
 \;}
 \tag{HG23}
\]
The same bound holds after restricting to any initial four-mark
sector, without renormalizing that sector. Common nonseparating
bridges have zero information under both laws and may be added.

Unlike the first-source-empty sector, HG23 allows a nonempty
residual source set in the query component. Unlike a bound for
all charged queries, it requires exact agreement of the two
sources in the component or of their projections on the certified
side. It also keeps the late-likelihood cutoff; the
Hellinger chain has not silently been converted into a full KL chain.

## 6. Growing cutoffs and the remaining first-colour obligation

At each fixed real critical Gaussian radius R, all the preceding
inequalities hold for every deterministic M,D with the explicit
same constants. After this fixed-R construction, consider a
branch with \(0<\delta_R\to0\). Choosing
\[
 M_R=\delta_R^{-1},\qquad D_R=\lceil\delta_R^{-1/4}\rceil
 \tag{HG24}
\]
in HG23 gives
\[
 \mathcal C_{{\rm match},R}(M_R,D_R)
              =O_t(\delta_R^{1/4})\longrightarrow0.
 \tag{HG25}
\]
For example the explicit upper bound is
\(2\delta_R^{1/2}
[4+\log2+(\delta_R^{-1/4}+2)\log(1/t)]\).
More generally \(M_R=\delta_R^{-a}\) and
\(D_R=\lceil\delta_R^{-b}\rceil\) are paid at order
\(O_t(\delta_R^{1-a/2-b})\) when \(a,b\ge0\) and \(a/2+b<1\).
These cutoffs are not a growing plane-patch parameter: the
challenger's fixed L and its distinct bulk/plane source family
do not occur anywhere in HG1–HG25.

Only when composing with IH's necessary lower bound impose
EXACTLY the original IP-H small-deficit family. On that same
family, with \(m_R=2-2\delta_R+l_R\),
\[
 \mathcal C_R
 \ge m_R[\log(1/\delta_R)-C]
                    -(3-2\delta_R)\log2 .
 \tag{HG26}
\]
Define the remaining cost by summing the nonnegative first-colour
summands on the COMPLEMENT of \(\mathcal A_k(M_R,D_R)\).
HG25 is finite, so subtracting this paid subcost from HG26 is
legitimate even if the remaining cost is infinite. It follows
that the complement still has the necessary logarithmic lower
cost, up to the same fixed constants and an \(O_t(\delta_R^{1/4})\)
term. This is a localization of the unproved upper estimate,
not a contradiction or a positive fourth-defect amplitude.

In particular, HG23 does not control unequal residual sources,
the event of a larger late source ratio, or the contribution of
longer actual detours. Small total variation in HG8 alone does
not pay any of these KL tails. The source-free/certified-vacuum
query estimate in the separate P28 manuscript may be combined
by a union of nonnegative sectors after its own proof and review;
it is not assumed in HG1–HG26.

## 7. Critical passage and exact source-reading boundary

For fixed physical marks and a finite queried prefix, KS supplies
the actual feasible finite-deletion free-state correlations and
their positive source normalizers. Its two independent
fixed-source tilts and critical nonpercolation input prove a
finite nominal lifetime for BOTH changed laws in KS4. HG4–HG14
are then derived directly on those actual countable prefix
probabilities. The full Gaussian four-mark mixture is taken only
at fixed R, where its total mass is one. Nonnegative cost sums
use Tonelli. No entropy or affinity limit through changing
outer-volume probabilities is invoked.

The component and one-vertex factorizations in HG20–HG20a can first be checked in
fixed finite graphs. On an actual fixed prefix it follows as
well by eventual feasibility and the component spin-flip
factorization in KS, together with AD9–AD10. For a fixed actual
one-vertex certificate, its separation persists in every containing
subgraph, and its finitely many source-connecting paths are eventually
present. The finite parity factorization then passes with positive
normalizers as in AD's fixed-prefix passage. A shortest actual alternate path is finite
and is eventually present in genuine free outer boxes; the
local AD odds bound therefore holds at the fixed critical
prefix. These arguments do not require an infinite block-cut
tree, a mean query-clock bound, or a source-uniform local-tilt
constant. M and D are chosen after the fixed-scale construction.

Root's substantive inputs and actual reading:

- IH, UF and AD were each completely read during the P27
  integration and remain at their exact independently reviewed
  freezes. Their proper first-colour likelihood, normal-completion
  density, local odds bound and stated scope are reused.
- KS was authored by root in P22 and freshly read in full in P28,
  all 146 LF, including its explicit second-colour experiment
  and both-colour finite-source lifetime proof. Its primary ADS
  and rooted-current qualifications remain inherited; no fresh
  whole-paper review is claimed.
- SP's complete original budget and critical passage were
  retained from the earlier own work. Its first 165 LF, including
  SP1–SP11, were freshly read for this derivation; SP9 is the
  original-law loss input. This is not a claim of a second fresh
  whole-file reading.
- HR's first 170 LF were reread as context about distinct
  accepted histories and query clocks. HR is not an additional
  premise of any HG estimate.

The proper second-colour likelihood uses the already proved KS
mechanism rather than introducing a new critical input. The common
normal-completion comparison, Hellinger chain, elementary comparison
and matched-component payment are derived here by root.
p26_native completely read the original 489-LF author manuscript
as an author-side sanity check, then contributed the projected-source
one-vertex extension HG20a. Root checked and incorporated that
extension and its critical qualification. Neither contributor's
checks are an independent review.
No numerical, symbolic, finite-enumeration or old checker program
was used to prove these analytic statements. Source identity and
later assembly checks are distinct operations. Independent
nonauthor review and any actual publication receipt must be
recorded separately; neither is asserted here as already completed.
