# Nonlocal compression can increase the actual odd-minus-even deficit

Publication navigation: [NLC batch report](../output/continuation-nonlocal-compression-2026-10-09.md) · [complete nonauthor review](review-nonlocal-compression-and-odd-even-deficit.md) · [four exact frozen originals](../input/nonlocal-compression-intake/frozen-manuscripts.json). Only this navigation was added; original OC labels, author/reviewer text and historical status remain unchanged.

Ising 3.3.3. Author: retained_profile_continuation. Research date: 2026-10-09. Author-side candidate; an independent review is still required. The root coordinator supplied the research question and old-source navigation, but no step of the construction below.

## Result and exact scope

There is an eight-vertex induced subgraph of the cubic lattice, with the same positive coupling \(\beta\) on every edge, and a fixed nonnegative four-site source, for which a deterministic compression of an actual finite-noise product-sign record increases the odd-minus-even explained energy. The compressed value is strictly larger than the original physical fourth deficit. The compression commutes with global color interchange and uses no revealed source marks, source tilt, or altered source normalizer. It applies for every \(0<\beta<\infty\), in particular at the value \(\beta_c\) on this finite free graph.

The result rejects extension of the allocation-coordinate deficit certificate to arbitrary nonlocal record compressions. It does not reject that certificate for the full independent-coordinate experiment, bound its true posterior below at critical scale, or establish a counterexample for the full infinite cubic model. In particular, the result does not pay the source-attached loop budget in the original full noisy denominator.

Let \(\sigma,\tau\) be independent copies of a finite free, zero-field Ising model. For a fixed positive source \(X=\sum_i w_i\sigma_i\), put \(X'=\sum_i w_i\tau_i\), \(q_i=\sigma_i\tau_i\), and
\[
 C=\mathbb E X^2,\qquad
 \delta=\frac{3C^2-\mathbb E X^4}{2C^2},\qquad
 T_d=\frac{XX'}C,\quad T_m=\frac{X^2}C-1.
 \tag{OC1}
\]
An observation is \(q\)-only when its conditional distribution given the two replicas depends only on their actual product \(q\). For any such record \(\mathcal O\), define
\[
 {\cal D}(\mathcal O)
 =\|\mathbb E(T_d\mid\mathcal O)\|_2^2
  -\|\mathbb E(T_m\mid\mathcal O)\|_2^2 .
 \tag{OC2}
\]
All expectations below use this same original two-replica probability. The two targets are centered. We never replace their difference by the first nonnegative term.

The theorem proved below supplies nested finite-valued \(q\)-only records \(\mathcal O_0\subset\mathcal O_1\), both deterministic statistics of one actual finite-precision physical paired-Gaussian quotient experiment, such that
\[
 {\cal D}(\mathcal O_0)>\delta,\qquad
 {\cal D}(\mathcal O_1)-{\cal D}(\mathcal O_0)<0 .
 \tag{OC3}
\]
The full independent-coordinate record underlying them remains a different experiment. Each separate explained energy obeys data processing; their difference need not.

## The hard-core identity, with both physical terms retained

Suppose initially that a record contains \(q_H\), where \(H\) contains the support of \(w\). Define the record-measurable color partition of the source and its physical spin sums by
\[
 X_+=\sum_{i\in H:q_i=+1}w_i\sigma_i,\quad
 X_-=\sum_{i\in H:q_i=-1}w_i\sigma_i,\quad
 A_{\mathcal O}=\mathbb E(X_+^2\mid\mathcal O),\quad
 B_{\mathcal O}=\mathbb E(X_-^2\mid\mathcal O).
 \tag{OC4}
\]
Replica interchange fixes \(q\) and the observation kernel, fixes \(X_+\), and negates \(X_-\). Hence the conditional mean of \(X_+X_-\) is zero. Since \(X=X_++X_-\) and \(X'=X_+-X_-\),
\[
 \mathbb E(T_d\mid\mathcal O)=\frac{A_{\mathcal O}-B_{\mathcal O}}C,\qquad
 \mathbb E(T_m\mid\mathcal O)=\frac{A_{\mathcal O}+B_{\mathcal O}}C-1,\qquad
 {\cal D}(\mathcal O)=1-\frac4{C^2}\mathbb E A_{\mathcal O}B_{\mathcal O}.
 \tag{OC5}
\]
Here \(\mathbb E(A_{\mathcal O}+B_{\mathcal O})=C\), using independence and zero means of the original replicas.

For nested records containing the same hard source overlaps, the tower property gives the exact difference
\[
 {\cal D}(\mathcal O_1)-{\cal D}(\mathcal O_0)
 =-\frac4{C^2}\,
 \mathbb E\operatorname{Cov}(A_{\mathcal O_1},B_{\mathcal O_1}\mid\mathcal O_0).
 \tag{OC6}
\]
This covariance has no asserted sign for an arbitrary nonlocal compression. For source support of size at most three, one color has at most one source site on every history, so one of \(X_+^2,X_-^2\) is a record-measurable constant. The difference in (OC6) then vanishes. Four distinct source sites are the first possible mechanism. This observation does not discard repeated labels from the source powers in (OC1).

These identities are elementary versions of the previously established allocation odd/even decomposition. The new content below is an actual finite ferromagnetic realization of a strictly positive opposite-color covariance after a nonlocal compression, followed by its finite-noise implementation.

## An induced cubic graph and the original normalizer

Take vertices
\[
\begin{array}{llll}
 a=(0,0,0),&x=(1,0,0),&b=(1,1,0),&z=(0,1,0),\\
 c=(-1,0,0),&y=(-2,0,0),&d=(-2,-1,0),&v=(-1,-1,0).
\end{array}
\tag{OC7}
\]
The induced nearest-neighbor edges are exactly \(ax,xb,bz,za,cy,yd,dv,vc,ac\). Thus the graph consists of two four-cycles joined by the bridge \(ac\), and has maximum degree three. This edge list follows by the Manhattan distance-one test on (OC7); in particular there is no second edge joining the two cycles. Every listed edge has coupling \(\beta>0\). Put
\[
 X=\sigma_a+\sigma_b+\sigma_c+\sigma_d,\qquad H=\{a,b,z,c,d,v\}.
 \tag{OC8}
\]
If \(t=\tanh\beta\) and \(r_2=2t^2/(1+t^4)\), the single-copy partition function and source variance are
\[
 Z_\beta=2^8\cosh^9\!\beta\,(1+t^4)^2,\qquad
 C=4+4r_2+2t(1+r_2)^2.
 \tag{OC9}
\]
Indeed each square has only its empty and full-cycle even subgraphs; the bridge cannot occur in an even subgraph. Its spin correlation is \(t\), and cross-square correlations factor through the bridge endpoints. Within a square the opposite-vertex correlation is \(r_2\). These give all six cross terms in \(X^2\). In particular \(4\le C<16\). The fourth moment in (OC1) remains the original full polynomial expectation, including every repeated source label.

For \(\varepsilon\in\{+1,-1\}\), let
\[
 E_\varepsilon=\{q_a=q_b=q_z=\varepsilon,\ q_c=q_d=q_v=-\varepsilon\},\qquad
 E_*=E_+\cup E_-,\quad p_*=\mathbb P(E_*)>0.
 \tag{OC10}
\]
The event is a core observation, not a change of the ambient source law. Write
\[
 s=\tanh(2\beta),\quad
 R=\frac{1+s^4}{1-s^2},\quad m=\frac{R-1}{R+1},\quad
 g_1=\frac{2s^2}{1+s^4},\quad g_0=s^2,\quad
 \Delta=g_1-g_0>0,\quad a_0=2+g_0+g_1.
 \tag{OC11}
\]
Here \(R>1\) and \(0<m<1\). On \(E_\varepsilon\), the bridge has opposite endpoint colors and disappears from the conditional spin weight. The remaining two allocation bits are independent and have means \(\varepsilon m,-\varepsilon m\), respectively.

For clarity, this independence and all its weights follow from the original replica partition function. At \(E_+\), the left-square weight is \(16\cosh^4(2\beta)(1+s^4)\) for \(q_x=+\), and \(16\cosh^2(2\beta)\) for \(q_x=-\); their ratio is \(R\). The second square has the reversed alternatives. The map \((\sigma,\tau)\leftrightarrow(\sigma,q)\) is bijective, so the common denominator is \(Z_\beta^2\), with no additional source tilt. If desired the event probability is explicitly
\[
 p_*=\frac{2[16\cosh^2(2\beta)(R+1)]^2}{Z_\beta^2}.
 \tag{OC12}
\]
Given all \(q\), the left pair correlation is \(g_1\) or \(g_0\): these are respectively the opposite-corner correlation of the doubled-coupling square and the two-edge chain correlation. Thus, on \(E_+\),
\[
 \mathbb E(X_+^2\mid q)=a_0+\Delta q_x,\qquad
 \mathbb E(X_-^2\mid q)=a_0-\Delta q_y .
 \tag{OC13}
\]
At \(E_-\), the colors interchange and the corresponding formulas follow by replacing \(q\) with \(-q\).

## The actual noisy gate and its true denominator

At \(x,y\), use independent binary symmetric channels of reliability \(0<\theta<1\):
\[
 \mathbb P(S_i=h\mid q)=\frac{1+\theta hq_i}{2},
 \quad h\in\{\pm1\},\quad i=x,y,\qquad \Pi=S_xS_y .
 \tag{OC14}
\]
All channel coins are independent of the original replicas and of one another. For now set
\(\mathcal F_1=\sigma(q_H,S_x,S_y)\). Let \(\mathcal F_0\) retain \(q_H,\Pi\); on \(E_*\cap\{\Pi=-1\}\) it erases the individual pair \((S_x,S_y)\), while on its complement it retains both bits. Explicitly the output is
\((q_H,\Pi,J,JS_x,JS_y)\), where \(J=1-\mathbf1_{E_*\cap\{\Pi=-1\}}\).
This is a deterministic coarsening of \(\mathcal F_1\), with zero sentinels when \(J=0\).

The gate is invariant under global color interchange. The record involution sends \(q_H\) and retained \(S_i\) to their negatives and preserves \(\Pi,J\) and the zero sentinels. Thus no loss of global odd/even symmetry is used.

On \(E_+\), put \(k=\theta^2\). Direct Bayes normalization gives
\[
 \mathbb P(\Pi=-1\mid E_+)=\frac{1+km^2}{2},\qquad
 \mathbb P(q_x,q_y\mid E_+,\Pi=-1)
 \ \propto\ \mathbb P(q_x\mid E_+)\mathbb P(q_y\mid E_+)(1-kq_xq_y).
 \tag{OC15}
\]
The factor \(1+km^2\) is the actual output denominator. It is not a Gaussian-reference denominator or a removed likelihood factor. In particular
\[
 \operatorname{Cov}(q_x,q_y\mid E_+,\Pi=-1)
 =-\frac{k(1-m^2)^2}{(1+km^2)^2}.
 \tag{OC16}
\]
One can check both the sign and the full energy increment without appealing to (OC16). On this gate write \(S_x=h,S_y=-h\). Under the fine record the two posteriors are independent and their means are \(r_h,-r_h\), where
\[
 r_h=\frac{m+\theta h}{1+m\theta h},\qquad
 \mathbb P(h\mid E_+,\Pi=-1)=\frac{(1+m\theta h)^2}{2(1+km^2)},\qquad
 \operatorname{Var}(r_h\mid E_+,\Pi=-1)=
 \frac{k(1-m^2)^2}{(1+km^2)^2}.
 \tag{OC17}
\]
The displayed variance follows from the two possible values, whose difference is \(2\theta(1-m^2)/(1-km^2)\). Equation (OC13) gives
\(A_{\mathcal F_1}=B_{\mathcal F_1}=a_0+\Delta r_h\) on the gate.
Consequently the odd predictor has no increment there at all, whereas the even predictor gains variance \(4\Delta^2\operatorname{Var}(r_h)/C^2\). The same calculation holds on \(E_-\) by the global color involution. Outside the gate the two records coincide. Therefore
\[
 {\cal D}(\mathcal F_1)-{\cal D}(\mathcal F_0)=-\gamma,\qquad
 \gamma=\frac{2p_*\Delta^2k(1-m^2)^2}{C^2(1+km^2)}>0.
 \tag{OC18}
\]
Equivalently the conditional covariance in (OC6), averaged over the gate, is strictly positive. This is the four-distinct-mark term with the original physical weights and denominator.

## The fine hard-core record already captures the whole physical deficit

In this particular graph,
\[
 {\cal D}(\mathcal F_1)=\delta,\qquad
 {\cal D}(\mathcal F_0)=\delta+\gamma .
 \tag{OC19}
\]
To prove the first equality for every core history, integrate the source-free vertex \(x\) conditional on \(q_H\) and its bit likelihood \(\ell(q_x)>0\). Its weight, apart from constants not involving the terminal spins, is
\[
 2\sum_{r=\pm1}\ell(r)
 \cosh\{\beta[(1+r q_a)\sigma_a+(1+r q_b)\sigma_b]\}.
 \tag{OC20}
\]
If \(q_a=q_b\), this is a factor involving only two spins of that same color. If \(q_a=-q_b\), each summand contains a single spin inside a hyperbolic cosine and is independent of both terminal spin orientations. The same applies to \(y\) and terminals \(c,d\). Every original core edge either has equal endpoint colors and belongs wholly to that color, or has opposite endpoint colors and contributes no interaction. Thus the conditional physical core spin law under \(\mathcal F_1\) factors between the two colors. No ferromagnetism assertion about a more general effective interaction is required.

Since the source is supported in the core, this gives
\(A_{\mathcal F_1}B_{\mathcal F_1}=\mathbb E(X_+^2X_-^2\mid\mathcal F_1)\).
The original independent-replica identity
\[
 \mathbb E X_+^2X_-^2
 =\frac{\mathbb E(X^2-X'^2)^2}{16}
 =\frac{\mathbb E X^4-C^2}{8}
 \tag{OC21}
\]
and (OC5) prove (OC19). This calculation uses the complete original source powers, rather than conditioning a four-mark source event.

## Remove every hard observation at a finite noise level

The hard-core calculation is only an intermediate exact evaluation. Replace its six hard bits by independent BSC outputs \(W_h=q_h\xi_h\), \(h\in H\), of reliability \(\theta_L<1\), where \(\theta_L\uparrow1\). Keep the same actual replicas and the same \(x,y\) outputs. Under this joint coupling,
\[
 \epsilon_L:=\mathbb P(W_H\ne q_H)\le 3(1-\theta_L)\longrightarrow0.
 \tag{OC22}
\]
Let \(\mathcal O_1=\sigma(W_H,S_x,S_y)\). Define \(\mathcal O_0\) by precisely the same compression rule as \(\mathcal F_0\), replacing \(q_H\) by its observed value \(W_H\). This is again a deterministic coarsening, equivariant under color interchange. The fine records agree on \(\{W_H=q_H\}\); so do the coarse records. Their record spaces can be identified using the same sign-vector labels and zero sentinels.

For any bounded physical target \(|T|\le K\), and two records \(R,\widetilde R\) on the same target probability space which agree outside an event of probability \(\epsilon\),
\[
 \big|\|\mathbb E(T\mid R)\|_2^2-\|\mathbb E(T\mid\widetilde R)\|_2^2\big|
 \le4K^2\epsilon .
 \tag{OC23}
\]
Indeed the squared projection is
\(\sup_{|h|\le K}\mathbb E[2T h(R)-h(R)^2]\).
The range of \(2Tz-z^2\) on \([-K,K]\), for fixed \(|T|\le K\), has width at most \(4K^2\). Compare each admissible test on the two records and take suprema in both directions. This proves (OC23) without any continuity claim for a conditional density at a null output.

Here \(|T_d|,|T_m|\le K=16/C\). Both observed deficits change by at most \(8K^2\epsilon_L\). Choose a finite \(L\) with
\(\epsilon_L<\gamma/(32K^2)\). Equations (OC18)–(OC23) imply
\[
 {\cal D}(\mathcal O_0)>\delta+\frac{\gamma}{2},\qquad
 {\cal D}(\mathcal O_1)-{\cal D}(\mathcal O_0)<-\frac{\gamma}{2}.
 \tag{OC24}
\]
All sources, couplings, and their variance \(C\) were held fixed throughout this choice. There are no infinite-volume or scale exchanges.

Finally these BSC records are exact statistics of finite-precision physical Gaussian observations of the two original spins. At a site of precision \(r>0\), take
\(Y=\sqrt r\,\sigma+N,\ Y'=\sqrt r\,\tau+N'\), with independent standard Gaussian noises. Then
\(S=\operatorname{sgn}(Y)\operatorname{sgn}(Y')\) is a BSC of \(q\), with reliability
\[
 \theta(r)=[\,2\Phi(\sqrt r)-1\,]^2.
 \tag{OC25}
\]
This follows by absorbing each spin sign into its independent symmetric noise. The bit is invariant under simultaneous sign reversal of the two observed coordinates, so it belongs to their physical quotient. Use any finite \(r\) at \(x,y\), and a sufficiently large but finite common precision at the six core sites. Formula (OC25) has limit one, so (OC22)–(OC24) apply. Direct noisy-\(q\) Gaussian signs also realize the BSC with reliability \(2\Phi(\sqrt r)-1\); that is a separate permitted realization, not an identification of the two experiments.

## Relation to the existing results and the still-open task

The peer query bridge proves monotonicity for revealed allocation coordinates and legal coordinate histories. Its proof retains pinned allocation FKG. Independent coordinate BSC or Gaussian likelihoods similarly multiply the allocation weight by one-site factors. Our compressed parity gate inserts \(1-kq_xq_y\) on the selected histories; it is not such a coordinate likelihood. Thus (OC24) does not contradict the original coordinate theorem. It identifies why an unrestricted data-processing argument for the difference of odd and even energies would fail.

The defect unit already gave a source-conditioned color-FKG counterexample. That result changes to a specified FK-source-conditioned law; the present construction never does. Its only conditioning is on outputs of one original experiment. The existing one-terminal cancellation and two-terminal hidden-energy decomposition describe integrations of source-bearing components. Formula (OC20) is the elementary source-free two-terminal elimination needed here, followed by a nonlocal compression. We do not claim the basic terminal elimination or the replica polynomial identities as new.

The new result is (OC18), (OC19), and the fully finite-noisy, color-equivariant realization (OC24) on a fixed induced cubic graph. It gives no contradiction to the infinite critical model, no positive macroscopic deficit, no transfer of a hard-plane budget to a cheap noisy-plane experiment, and no payment for the full physical-quotient denominator. A successful loop-cancellation estimate for that full record must exploit its actual coordinate structure, or directly control the two source terms together; arbitrary \(q\)-only coarsening is insufficient.

The credited immutable repository sources are the [query bridge](https://github.com/TheorySwampland/ising-model/blob/0c683707cc4ddedc252f4b73759ff85fe62d47ea/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/query-bridge.md), [source-conditioned color obstruction](https://github.com/TheorySwampland/ising-model/blob/0c683707cc4ddedc252f4b73759ff85fe62d47ea/research/critical-3d-ising-conformal-limit-defect/msg/source-conditioned-color-obstruction.md), [one-terminal source reduction](https://github.com/TheorySwampland/ising-model/blob/0c683707cc4ddedc252f4b73759ff85fe62d47ea/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch12-thermal-articulation-reduction.md), [two-terminal source reduction](https://github.com/TheorySwampland/ising-model/blob/0c683707cc4ddedc252f4b73759ff85fe62d47ea/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.6/work/batch13-two-terminal-source.md). Their exact blobs and differentiated reading scopes accompany this text. These citations establish provenance and comparison; the finite construction and all its inequalities have been proved above.

All computations above are analytic. No enumerator, received checker, or numerical experiment was executed. Exact source identities and the actual reading scope are recorded separately.
