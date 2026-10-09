# Observation-subtree source reduction on cactus graphs

2026-10-09 UTC. Unit Ising 3.3.5. Development cache 31; adoption pending. Authors: root and scale_review24 (/root/scale_review24). Root supplied the cactus observation-subtree criterion, the two attachment cases for the global source projection, the one-time application of TP, and the proposed original-experiment/PM extension. Scale_review24 independently checked and developed the separator, conditional-source, block-weight and tree-assembly proofs below and wrote this body. Both are authors; neither supplies an independent review vote for this manuscript.

This is the multi-cycle companion to the frozen [unicycle source reduction](unicycle-source-reduction.md). It proves an actual posterior fourth-square budget under a precise observation condition on a finite cactus, with a constant that does not grow with the number of cycles. Only the frozen TP tensor and response conversions are used as quantitative inputs. The original three-dimensional non-Gaussian conformal full scaling-limit problem remains OPEN.

## 1. The finite model and the observation subtree

Let \(H=(V,E)\) be a finite connected simple cactus: every block is either a bridge or a simple cycle of length at least three. Its couplings \(J_e\ge0\) are finite and its initial fields are zero. Thus
\[
 \mu_0(\sigma)\ \propto\
       \exp\Bigl\{\sum_{e=xy}J_e\sigma_x\sigma_y\Bigr\},\qquad
 r_e=\tanh J_e\in[0,1),\qquad
 G(x,y)=E_0[\sigma_x\sigma_y].
 \tag{CA1}
\]
Zero couplings are allowed. The block decomposition in this statement is that of the underlying simple graph, including its zero-coupling edges.

Let \(\mathcal B\) be the set of blocks. The block–vertex incidence graph \(\mathfrak B\) has nodes \(V\sqcup\mathcal B\) and edges \(x-b\) for \(x\in V(b)\). It is a tree. Indeed the blocks of a cactus meet only at separating physical vertices; an incidence cycle would yield a graph cycle crossing different blocks, contrary to the bridge/simple-cycle block decomposition. Adding nonseparating physical vertices to the usual block-cut tree just adds leaves. A graph consisting of one vertex is included.

Fix finite deterministic \(w_x,q_x\ge0\). Let \(O=\{x:q_x>0\}\). When \(O\ne\varnothing\), let \(\mathfrak B_O\) be the unique smallest subtree of \(\mathfrak B\) containing all physical vertices in \(O\), and put
\[
 R=V\cap V(\mathfrak B_O),\qquad
 P_b=V(b)\cap R,\qquad d_b=|P_b|
       \quad(b\in\mathcal B\cap V(\mathfrak B_O)).
\]
The symbols \(P_b\) denote port sets; the linear source map below is denoted \(P\). The required observation condition is
\[
 \boxed{\qquad d_b\le3
     \quad\hbox{for every cycle block }b\in\mathfrak B_O.\qquad}
 \tag{CA2}
\]
If \(O\) is one vertex, \(\mathfrak B_O\) consists of that vertex and the condition is empty. If \(|O|\ge2\), every leaf of the minimal subtree belongs to \(O\); hence no block node is a leaf. Every retained bridge has two ports, and every retained cycle satisfying CA2 has two or three. Since \(\mathfrak B_O\) is a subtree, all incidences between its nodes are retained.

Keep the original source and its full-graph quantities:
\[
 X_w=\sum_{x\in V}w_x\sigma_x,\qquad
 F_x=E_0[X_w\sigma_x],\qquad V_w=E_0X_w^2,\qquad
 q_xF_x\le w_x\quad(x\in V).
 \tag{CA3}
\]
The rates are not recalibrated after reduction. Observe the original physical spins through
\[
 s_x=\sqrt{q_x}\sigma_x,\qquad Y_x(u)=\sqrt u\,s_x+Z_x,\quad x\in O,
 \qquad u\ge0,
\]
with independent standard Gaussian noises, independent of the spins. For deterministic \(0\le a\le w\), define
\[
 \mathcal T_{H,q}(h;a)
   =\sum_{i,j,k\in V}q_iq_jq_k
     |\kappa_{4,H,h}(X_a,\sigma_i,\sigma_j,\sigma_k)|^2,
 \qquad h_i(Y(u))=\sqrt{u q_i}\,Y_i(u).
 \tag{CA4}
\]
Fields are zero off \(O\). Every ordered triple, including every repeated occurrence, is included.

**Theorem.** Under CA1–CA3, for every finite \(u\ge0\) and every deterministic \(0\le a\le w\),
\[
 \boxed{\qquad
 E\,\mathcal T_{H,q}(h(Y(u));a)
 \le(1+6\sqrt u)^2\mathcal T_{H,q}(0;w).
 \qquad}
 \tag{CA5}
\]
For \(O=\varnothing\) this has its direct zero interpretation without defining an observation subtree. The constant is independent of the number, lengths and couplings of the cycles, the size of the graph, all unobserved branches, and the nonnegative adapted source/rates. No spectral restriction is required for CA5.

When \(V_w>0\), write
\[
 J_{3,H}(w,q)=\frac{\mathcal T_{H,q}(0;w)}{6V_w},\qquad
 \mathcal Q_{4,H}(a;u\mid w,q)
 =\frac{E\,\mathcal T_{H,q}(h(Y(u));a)}{6V_w}.
 \tag{CA6}
\]
Thus CA5 gives \(\mathcal Q_{4,H}\le(1+6\sqrt u)^2J_{3,H}\) in the original normalization. The source \(a\) chooses an observable and does not change the original experiment.

## 2. What an unobserved branch contributes

We first record a finite separator fact, valid even when the branch contains many cycles. Suppose a subgraph is attached to the rest of a zero-field graph only through one physical spin \(\sigma_v\). Summing its other spins gives a factor independent of \(\sigma_v\): flipping all branch spins and the specified value of \(\sigma_v\) is a bijection between the two conditional partition sums. Its conditional law given \(\sigma_v\) is unaffected by anything observed outside the branch.

For a vertex \(x\) in this branch, binary conditioning and spin-flip symmetry give
\[
 E_0[\sigma_x\mid\sigma_v]=\gamma_{xv}\sigma_v,\qquad
 \gamma_{xv}=G(x,v),\qquad 0\le\gamma_{xv}\le1.
 \tag{CA7}
\]
The coefficient equals the full-graph correlation: integrating the rest of the graph also gives a spin-independent factor at \(v\), so it does not change the zero-field branch marginal. Nonnegativity follows directly by expanding each ferromagnetic edge factor \(1+r_e\sigma_y\sigma_z\); the surviving terms for a two-spin moment have nonnegative weights. The upper bound is the spin bound. No correlation is divided by, and \(\gamma_{vv}=1\).

Here is the complete geometric classification needed for global source elimination. For \(x\in V\setminus R\), let \(\pi_{\mathfrak B}(x)\) be the unique nearest node of the connected subtree \(\mathfrak B_O\) in the incidence tree. Every component of its complement attaches to that subtree at exactly one node. Therefore exactly one of the following occurs:

* The attachment is a physical vertex \(v\in R\). Removing \(v\) separates this entire outside component, including all its blocks, from \(R\setminus\{v\}\). CA7 applies directly.
* The attachment is a retained block \(b\). The unique incidence path reaches \(b\) from a physical vertex \(v\in V(b)\setminus P_b\). Removing \(b\) from the incidence tree leaves a component containing \(x\) and \(v\); its physical graph, apart from \(v\), is attached to block \(b\) only at \(v\). It has no retained physical vertices. CA7 applies to \(x\) conditional on \(\sigma_v\), with \(x=v\) allowed.

A retained bridge has both its vertices in \(R\), so the second case can only occur at a cycle block. In particular
\[
 E_0[\sigma_x\mid\sigma_R]=
 \begin{cases}
   G(x,v)\sigma_v,&\pi_{\mathfrak B}(x)=v\in R,\\
   G(x,v)\,E_0[\sigma_v\mid\sigma_R],
       &\pi_{\mathfrak B}(x)=b,\quad
          v\in V(b)\setminus P_b .
 \end{cases}
 \tag{CA8}
\]
This classification uses the full incidence tree, rather than assuming that local source replacements commute. All outside branches contain no observations because \(O\subset R\).

## 3. Positive two-endpoint source projection inside a retained cycle

Integrate every outside branch except its attachment spin. Section 2 shows that this introduces only spin-independent factors. In a retained cycle, the remaining interaction is its original zero-field cycle interaction, with the port spins left unsummed.

Order its two or three ports around the cycle. A non-port vertex \(v\) lies strictly inside exactly one arc between consecutive ports \(p,s\). Let \(L_v\) and \(R_v\) be the products of \(r_e\) on the subarcs \(p\to v\) and \(v\to s\). Both subarcs contain edges, and \(L_vR_v<1\). Conditional on all retained spins, the internal spins of this arc see only the specified two endpoints. Summing its two subpaths gives
\[
 E_0[\sigma_v\mid\sigma_R]
 =\frac{L_v\sigma_p+R_v\sigma_s}
         {1+L_vR_v\sigma_p\sigma_s}
 =\alpha_v\sigma_p+\beta_v\sigma_s,
 \tag{CA9}
\]
where
\[
 \alpha_v=\frac{L_v(1-R_v^2)}{1-L_v^2R_v^2},\qquad
 \beta_v=\frac{R_v(1-L_v^2)}{1-L_v^2R_v^2},\qquad
 \alpha_v,\beta_v\ge0,\qquad
 \alpha_v+\beta_v=\frac{L_v+R_v}{1+L_vR_v}\le1.
 \tag{CA10}
\]
The denominator is strictly positive, also when a path product is zero. Other retained blocks meet this cycle only through fixed port spins and so do not alter this conditional arc law.

Define a linear map from original coefficient vectors to coefficient vectors on \(R\) by its columns:
\[
 P e_x=
 \begin{cases}
 e_x,&x\in R,\\
 G(x,v)e_v,&\pi_{\mathfrak B}(x)=v\in R,\\
 G(x,v)(\alpha_v e_p+\beta_v e_s),
   &\pi_{\mathfrak B}(x)=b,\quad
      v\in V(b)\setminus P_b,
 \end{cases}
 \tag{CA11}
\]
with \(v,p,s\) as in Sections 2–3. It depends only on the original graph, couplings and observation support \(O\), not on the source coefficients, strength, rates within that fixed support, or output.

Equations CA8–CA10 prove, first for each spin and then by linearity,
\[
 \boxed{\begin{gathered}
 E_0[X_a\mid\sigma_R]=X_{Pa}
       \quad\hbox{for every deterministic real }a,\\
 P_{yx}\ge0,\qquad \sum_{y\in R}P_{yx}\le1,\qquad
 P e_i=e_i\quad(i\in R),\\
 0\le Pa\le Pw\quad(0\le a\le w),\qquad
 (Pw)_i\ge w_i\quad(i\in R).
 \end{gathered}}
 \tag{CA12}
\]
For nonnegative sources the total coefficient mass cannot increase. The map is global: a source arbitrarily deep inside a branch containing several unobserved cycles is covered by the single separating-spin coefficient in CA7. No per-cycle estimate, error, or multiplicative loss is used.

## 4. Exact tree representation of the retained physical law

The same elimination gives a factorization of boundary weights:
\[
 \mu_0(\sigma_R)=
  \frac1{Z_R}\prod_{b\in\mathcal B\cap V(\mathfrak B_O)}
             \Psi_b(\sigma_{P_b}).
 \tag{CA13}
\]
For a bridge, \(\Psi_b\) is its original edge factor. For a cycle, it is the sum of the cycle edge weights over its non-port spins. The factors from all blocks outside the observation subtree have been absorbed into \(Z_R\). For a singleton \(R\) the empty product gives the fair one-spin law.

CA13 does not assert unconditional independence of blocks sharing a physical spin. It is an exact product of boundary weights with a single normalization. It follows by conditioning all retained spins, integrating the one-attachment branches, and summing each remaining cycle's internal spins separately.

A retained bridge stays unchanged. For a two-port cycle, the two arc transmissions \(r_1,r_2<1\) give the boundary weight proportional to
\((1+r_1\sigma_p\sigma_s)(1+r_2\sigma_p\sigma_s)\).
Replace it by one edge with
\[
 J^{\rm eff}=\operatorname{arctanh}r_1+
            \operatorname{arctanh}r_2,\qquad
 r^{\rm eff}=\frac{r_1+r_2}{1+r_1r_2}<1.
 \tag{CA14}
\]
This is finite, including zero transmissions.

For a three-port cycle, summing the three arcs gives a triangle with edge transmissions \(p,s,t\in[0,1)\) on \(12,23,31\). If any is zero, delete that zero edge and use the other two as a tree on the three ports. Remaining zero couplings are allowed.

If all three are positive, its isolated three-spin marginal has correlations
\[
 g_{12}=\frac{p+st}{1+pst},\qquad
 g_{23}=\frac{s+pt}{1+pst},\qquad
 g_{31}=\frac{t+ps}{1+pst}.
 \tag{CA15}
\]
Define a new binary center \(z_b\), specific to this block, and edge transmissions
\[
 \eta_1=\sqrt{g_{12}g_{31}/g_{23}},\qquad
 \eta_2=\sqrt{g_{12}g_{23}/g_{31}},\qquad
 \eta_3=\sqrt{g_{31}g_{23}/g_{12}}.
 \tag{CA16}
\]
They are strictly between zero and one because, for example,
\[
 g_{23}-g_{12}g_{31}
 =\frac{s(1-p^2)(1-t^2)}{(1+pst)^2}>0
 \tag{CA17}
\]
and the two cyclic identities hold. Thus the three new couplings are finite ferromagnetic ones.

Summing the center of this star gives
\[
 \frac1{16}\sum_{\zeta=\pm1}
   \prod_{i=1}^3(1+\eta_i\zeta\sigma_i)
 =\frac18(1+g_{12}\sigma_1\sigma_2
             +g_{23}\sigma_2\sigma_3+g_{31}\sigma_3\sigma_1).
 \tag{CA18}
\]
A zero-field law on three binary spins is determined by these three even pair coefficients; the odd coefficients vanish by spin flip. Hence CA18 is the exact triangle marginal. In particular its unnormalized boundary weight is proportional to \(\Psi_b\), with a positive constant independent of the port spins. This is the property required to replace it inside the product CA13; no assumption about the marginal law of that block inside the full cactus is needed.

Let \(Z\) be the set of added centers. Extend \(P\) by zero rows there and set
\[
 \widehat q_i=q_i\quad(i\in R),\qquad
 \widehat q_z=0,\qquad
 W=Pw,\quad W_z=(Pa)_z=0\quad(z\in Z).
 \tag{CA19}
\]
No center is observed or carries an original source. Its posterior mean is not asserted to vanish.

These replacements form a single graph \(\widehat T\) on \(R\sqcup Z\). It is connected because every retained block is replaced by a connected tree on its ports. Distinct blocks share at most one physical vertex, so they introduce no parallel edges. The incidence-tree edge count is
\[
 \sum_b d_b=|R|+|\mathcal B\cap V(\mathfrak B_O)|-1.
\]
A replacement has \(d_b-1\) edges plus one extra edge for each added center. Therefore
\[
 |E(\widehat T)|=\sum_b(d_b-1)+|Z|
               =|R|+|Z|-1.
 \tag{CA20}
\]
The connected simple graph \(\widehat T\) is a tree. For a singleton observation subtree, it is the one-vertex tree. Zero couplings do not affect this topological argument.

Multiplying the exact local boundary-weight identities in CA13 proves
\[
 \boxed{\quad
 (\sigma_i)_{i\in R}\text{ has exactly the same joint prior law
 under }H\text{ and }\widehat T.
 \quad}
 \tag{CA21}
\]
The result is equality of the whole retained-spin distribution. A pair-correlation cover would not suffice for this step.

## 5. One global tree theorem, with the original normalization

Tilting either prior by any finite real field supported in \(R\) preserves the conditional law of eliminated original spins given \(\sigma_R\). Combining CA12 and CA21 gives
\[
 \kappa_{4,H,h}(X_a,\sigma_i,\sigma_j,\sigma_k)
 =\kappa_{4,\widehat T,h}(X_{Pa},\sigma_i,\sigma_j,\sigma_k),
 \qquad i,j,k\in R.
 \tag{CA22}
\]
Every moment containing one source occurrence and a product of retained spins agrees after conditional expectation, which proves the cumulant identity, including repeated indices. It does not assert preservation of moments with several source occurrences or of the source variance.

Couple the retained spins according to CA21 and use identical Gaussian noises. This preserves the actual output law in CA4. More strongly, with common Brownian noise one obtains the same full observation record
\[
 H_u=u s+B_u,\qquad u\ge0,
 \tag{CA23}
\]
under both priors. Original removed spins and added latent spins can be sampled conditionally on the common retained spins; neither changes this record. The finite endpoint is sufficient in both experiments.

For every \(i\in R\), the original response is retained exactly:
\[
 \widehat F_i(W)
 =E_{\widehat T,0}[X_W\sigma_i]
 =E_{H,0}[X_w\sigma_i]=F_i,\qquad
 q_i\widehat F_i(W)\le w_i\le W_i.
 \tag{CA24}
\]
At a new center, \(\widehat q_z\widehat F_z=0\le W_z=0\). Thus the reduced tree satisfies TP's source-adaptation hypothesis for \(W\). The source \(Pa\) is between zero and \(W\); it need not satisfy its own adaptation inequality.

Only original indices in \(O\subset R\) have nonzero tensor weights. CA22 and the identical actual output law give
\[
 \begin{split}
 \mathcal T_{H,q}(0;w)
   &=\mathcal T_{\widehat T,\widehat q}(0;W),\\
 E_H\mathcal T_{H,q}(h(Y(u));a)
   &=E_{\widehat T}
       \mathcal T_{\widehat T,\widehat q}(h(Y(u));Pa).
 \end{split}
 \tag{CA25}
\]
Apply the frozen TP5 exactly once to this entire finite tree. It gives the upper bound in CA5 with factor \((1+6\sqrt u)^2\). This is not an iteration of a per-cycle budget, and the number of replaced blocks introduces no multiplicative constant.

The reduced source variance obeys
\[
 \widehat V_W
 =E_{H,0}\bigl(E_{H,0}[X_w\mid\sigma_R]\bigr)^2
 \le V_w.
 \tag{CA26}
\]
It may be strictly smaller or zero. CA25 and TP5 are used before any normalization; then both original quantities are divided by the same \(6V_w\). There is no replacement of \(V_w\) by \(\widehat V_W\). If \(W=0\), TP5 gives a zero tensor directly. If \(V_w=0\), nonnegative correlations imply \(V_w\ge\sum_xw_x^2\), so \(w=a=0\), and CA5 holds unnormalized. If \(O=\varnothing\), every weighted tensor is zero. This completes the theorem and its degenerate cases.

## 6. The original fixed-terminal PM source and response

For these corollaries additionally assume \(V_w>0\), \(\rho\le1\), and terminal strength below one. On the original positive-rate observation set put
\[
 A_{ij}=\sqrt{q_iq_j}G(i,j),\qquad
 f_i=\sqrt{q_i}F_i,\qquad
 \rho=\|A\|_{\rm op}\le1,\qquad
 b_T=(I+TA)^{-1}f,\quad0<T<1.
 \tag{CA27}
\]
CA21 and CA24 make \(A,f,\rho,b_T\) identical in the reduced tree. Zero-rate coordinates, including all new centers, merely add zero rows.

Adaptation and entrywise nonnegative \(G\) imply \(Af\le f\). The convergent grouped Neumann series
\[
 b_T=\sum_{k\ge0}T^{2k}A^{2k}(f-TAf)\ge0,\qquad
 f-b_T=TAb_T\ge0
\]
gives \(0\le b_T\le f\). Therefore the deterministic original effective source is
\[
 \begin{gathered}
 a_i(T,u)=w_i-(T-u)\sqrt{q_i}(b_T)_i\quad(i\in O),\qquad
 a_x(T,u)=w_x\quad(x\notin O),\\
 (1-T+u)w_x\le a_x(T,u)\le w_x,\qquad 0\le u\le T.
 \end{gathered}
 \tag{CA28}
\]
There is no extra adaptation assumption on this moving source.

Since \(P e_i=e_i\) at every observed physical vertex,
\[
 P a(T,u)=W-(T-u)\sum_{i\in O}(b_T)_i\sqrt{q_i}\,e_i .
 \tag{CA29}
\]
This is exactly the reduced tree's PM effective source, with the same fixed \(T\), original observation support and original resolvent. In the common record CA23 the source conditional means and the corresponding effective-source covariances agree. In particular, if
\[
 M_T=E[X_w\mid H_v:0\le v\le T],\qquad
 N_H(T)=E|M_T-b_T\cdot H_T|^2,
\]
then
\[
 N_H(T)=N_{\widehat T,W}(T).
 \tag{CA30}
\]
The term \(b_T\cdot H_T\) is the original optimal linear predictor, since
\(E[H_TH_T^{\mathsf T}]=T(I+TA)\) and \(E[X_wH_T]=Tf\).
The equality is in the same actual Brownian experiment, rather than in an independently selected external-field law.

Apply CA5 at each \(u\) to CA28, retaining the original denominator:
\[
 \mathcal Q^{\rm eff}_{4,H}(T,u)
 :=\frac{E\,\mathcal T_{H,q}(h(Y(u));a(T,u))}{6V_w}
 \le(1+6\sqrt u)^2J_{3,H}(w,q).
 \tag{CA31}
\]
Integrating the same normalized time weight as in TP28 gives
\[
 \frac3{T^3}\int_0^T u^2\mathcal Q^{\rm eff}_{4,H}(T,u)\,du
 \le\left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,H}(w,q).
 \tag{CA32}
\]
The coefficients are obtained from integrating
\(u^2(1+12\sqrt u+36u)\). The prior, rates and output process remain fixed while the deterministic source changes.

The frozen TP29 and TP30 conversions then imply
\[
 \boxed{\begin{aligned}
 \frac{N_H(T)}{T^3V_w}
 &\le\frac{e^{T^2/2}}{(1-T)^2}
    \left(1+\frac{72}{7}\sqrt T+27T\right)J_{3,H}(w,q),
       &&0<T<1,\\
 \frac{N_H(t)}{t^3V_w}
 &\le\frac{(1+6\sqrt t)^2}{(1-t)^3}J_{3,H}(w,q),
       &&0<t<1.
 \end{aligned}}
 \tag{CA33}
\]
If \(\widehat V_W>0\), multiply the relevant normalized tree inequality by
\(t^3\widehat V_W\). The product
\(\widehat V_WJ_{3,\widehat T}=\mathcal T_{H,q}(0;w)/6\)
is exact by CA25. Now use CA30 and divide by the original \(t^3V_w\).
If \(\widehat V_W=0\), the nonnegative tree source is zero and \(N_H=0\), so the bound is immediate. This verifies the original variance explicitly in both response conversions.

No additional CV/TP response-asymptotic statement from a later report is a premise. These are exactly the fixed TP cumulative and response consequences.

## 7. Heredity, examples and the method's boundary

Reducing rates coordinatewise preserves both hypotheses. If \(0\le q'\le q\), then \(q'_iF_i\le w_i\), and its positive-rate set satisfies \(O'\subseteq O\). For nonempty \(O'\), uniqueness of paths in the incidence tree gives
\[
 \mathfrak B_{O'}\subseteq\mathfrak B_O,\qquad
 \deg_{\mathfrak B_{O'}}(b)\le
 \deg_{\mathfrak B_O}(b)
 \quad\hbox{at each retained block}.
 \tag{CA34}
\]
Thus CA2 is inherited. The new projection may be different, but CA5 applies with the same original source and variance. Empty and singleton observation sets have already been handled.

Every finite cactus whose cycle blocks are triangles satisfies CA2 for every observation set, regardless of how many triangles or bridge blocks it has. Arbitrarily long cycles are also allowed when each retained cycle has at most three ports in the observation subtree. Entire excluded branches may contain any number of cycles and arbitrary source mass. For at most three observed physical vertices, CA2 is automatic: every component adjacent to a retained block in the minimal subtree contains an observed vertex, so its degree cannot exceed their number.

Zero couplings within these models need no continuity argument, division by a vanishing correlation, or infinite-coupling tree representation. The criterion is sufficient rather than necessary; this manuscript does not claim that every graph failing its topological port condition fails the budget.

A fully observed positive-coupling four-cycle has four retained ports and is outside CA2. The equal-coupling four-cycle in UR44–UR47 already obstructs a general exact binary latent-tree representation of its observed law. This is a limitation of this representation method, not an actual \(\mathcal Q_4\) counterexample. A different cyclic payment could still prove a budget there.

The use of a cycle block is essential for the present source proof: an internal cycle spin between consecutive ports sees only two fixed endpoint spins, so CA9 is linear and positive. Arbitrary multi-cycle blocks do not have that arc separation merely because they have a small observed boundary. The original cubic lattice has such more complicated blocks and is outside the stated cactus class.

All statements here concern a fixed finite graph and its actual finite observation process. No infinite-volume limit, observation exhaustion, original-lattice source scaling, nonzero limiting fourth amplitude or conformal scaling limit follows. The original complete problem remains OPEN.

## 8. Exact source and author scope

The quantitative input is the frozen TP body, batch29-tree-path-source-payment.md, 19896 bytes / 398 LF, SHA256 571617eafbd08c80750dae1428377a02019879ca523df2a1b1682f8cea313d8e, Git blob d57c59a75bd25a7cafaad877de2eec5f21ea85ad. The current author task freshly read LF 1–70 and 306–375, containing the exact unnormalized theorem and the fixed response conversions. The same author had completely read all 398 LF in the preceding UR task. Only TP5 and its already stated finite TP26–TP30 calibration/conversions are imported; TP is applied once to the final global tree.

The author precursor is batch30-unicycle-source-reduction.md, 33153 bytes / 539 LF, SHA256 35ac48ddedff2823f9ac56579ea2d7c6efe814e50c12ac4f713d5336872ebdd8, Git blob ec9163cb2a2863d9f61f79bc034c14acaa52fc2a. The current task freshly read LF 95–375, covering its positive source map, exact finite star, original-law transfer and PM/response interface. Its elementary local identities are explicitly rederived here. The preceding author's complete body read and exact final-line readback are recorded in its frozen source ledger; they are historical, not a new independent review of the cactus theorem.

The PM/PP manuscript supplies the earlier terminology and finite Brownian interpretation through these fixed TP/UR interfaces. In the preceding UR task the author freshly read its LF 1–328 and 661–807 at SHA256 bd585083bc056f8cf1f26aab30feb04fe9c83711c05c093bf406fe323693e84e; no fresh PM body or external-ancestry reading is claimed in this cactus task.

The separate post-freeze UR peer intake fully read Ising 3.3.9 CY1–CY33 and its designated review at commit b3a200aa61af022da8d17954e05929f73b4c42fa. That source concerns original complete-current overlap and identifies a more general prior zero-field fourth-kernel monotonicity behind UR7. Neither current overlap nor that monotonicity is a premise of CA5. The elementary positive source/bridge overlap remains credited in the separate supplement; no new initial-monotonicity claim is made here. The new 3.3.6 B13 cactus submission remains an unread metadata lead, and none of its mathematical claims is adopted. All research units have equal standing as sources; no literature-priority claim is made.

Root's candidate route was a substantive author input, not a review instruction alone. Scale_review24's verification and development of its global separator and block assembly are also author work. The independent review of UR, and any earlier review of TP, cannot replace a complete new nonauthor review of CA1–CA34 and the intervening proof.

The root AGENTS.md was freshly read in full; AGENTS2.md was not read. Mathematics was derived analytically. Mathematical programs, enumeration, simulation, symbolic or numerical proof checking, and old-checker replays: zero. Tools are used for reading, text creation and exact byte/LF/hash identities. Only new batch31-cactus-source-reduction.* scratch artifacts are written for this author task; the repository, remote, peer units, prior frozen manuscripts and prior reviews are not modified.
