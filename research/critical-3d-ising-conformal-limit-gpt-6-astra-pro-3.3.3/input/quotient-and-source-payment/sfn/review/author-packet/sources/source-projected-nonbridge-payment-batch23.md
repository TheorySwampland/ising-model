# Source-projected nonbridge payment and an explicit remaining functional

Scratch continuation, Ising 3.3.4, audit_scale, 2026-10-08 UTC. Author-stage analytic candidate; no nonauthor review has yet been claimed. This note is outside the repository and changes no batch22, prior frozen file, or peer unit.

The input is native's frozen stopped-likelihood version 2, called N below. Its source-free payment N13--N18 extends to a genuine source-active sector. The correct condition is a source projection valid jointly with the queried endpoints and the retained target pair. A projection only onto the queried endpoints does not by itself permit the extension for arbitrary targets.

The conclusion keeps the original NS law, the original target prior, and the original ordinary loss \(l\). No new source sampling or abstract binary-tree counterexample is used. The proof also gives an explicit source-factorization error for the complement. That error is not claimed to be paid.

## 1. A real nonbridge query and its four spin correlations

At a feasible original prefix, let \(H\) be the actual remaining graph, \(e=uv\) the next queried edge, and \(D=H-e\). Assume e is a nonbridge and has coupling J, with \(t=\tanh J\in(0,1)\). In the actual critical application all original edges have the same \(t=\tanh\beta_c\). Write \(g_D(A)=\langle\sigma_A\rangle_D\), with all products of labels reduced by symmetric difference.

Let S be the original first current's feasible residual source. Put
\[
 \gamma=G_D(u,v)\in(0,1),\qquad
 a=g_D(S)>0,\qquad b=g_D(S\triangle u\triangle v)>0,
 \qquad R=b/a.
 \tag{P1}
\]
Nonbridge deletion leaves components unchanged, so all these source sectors are feasible. GKS gives
\[
 \gamma\le R\le\gamma^{-1}.
 \tag{P2}
\]
For a target pair x,y in the component containing e, set
\[
 g=G_D(x,y)>0,\quad h=g_D(x\triangle y\triangle u\triangle v)>0,
 \quad a_{xy}=g_D(S\triangle x\triangle y),\quad
 b_{xy}=g_D(S\triangle x\triangle y\triangle u\triangle v).
\]
The genuine first-current parity probabilities and source ratio are
\[
 p=\frac{tb}{a+tb},\qquad
 q_{xy}=\frac{t b_{xy}}{a_{xy}+t b_{xy}},\qquad
 r_H^{xy}=\frac{a_{xy}+t b_{xy}}{a+tb}.
 \tag{P3}
\]
These are N7's actual conditional kernels. The ordinary second current has the same kernel in the two stopped experiments and contributes no additional one-step KL. Define
\[
 I_{xy}=r_H^{xy}D_{\rm KL}(\operatorname{Ber}q_{xy}\|
                                   \operatorname{Ber}p).
 \tag{P4}
\]
All target weights below are the unchanged nonnegative \(w_xw_y\).

Targets in other components have zero one-step KL: toggling their sources affects a different independent component and does not alter the queried-edge kernel. Targets in different components are infeasible and are omitted. Diagonal targets give zero KL. Thus restricting the nonzero calculation to x,y in e's component loses no information term.

## 2. Canonical endpoint coefficients and the stronger target-sector condition

The ordinary two-endpoint conditional expectation has the unique form
\[
 E_D[\sigma_S\mid\sigma_u,\sigma_v]=A+B\sigma_u\sigma_v,
 \qquad
 A=\frac{a-\gamma b}{1-\gamma^2}\ge0,\quad
 B=\frac{b-\gamma a}{1-\gamma^2}\ge0.
 \tag{P5}
\]
The signs are the two GKS inequalities in P2. Since \(a>0\), A and B cannot both vanish. Global spin-flip parity is even. Possible sources in other components merely supply their ordinary correlation factors.

For a target pair, the sufficient **joint projection condition** is that there exists a retained set T containing u,v,x,y for which
\[
 E_D[\sigma_S\mid\sigma_T]=A+B\sigma_u\sigma_v.
 \tag{P6}
\]
T is chosen from the actually known remaining graph, current source and retained target labels; it reveals no new current parity. The coefficients must be the same canonical A,B in P5. Because the added edge e has weight depending only on \(\sigma_u,\sigma_v\), P6 is also the conditional expectation under H. Thus the certificate is valid on both sides of the deletion.

P6 implies the two exact mixed-moment factorizations
\[
 a_{xy}=Ag+Bh,\qquad b_{xy}=Ah+Bg.
 \tag{P7}
\]
The payment proof below only needs P7. Consequently the algebraically defined zero-error sector P7 may be used even when no larger conditional projection certificate has been constructed. P5 alone does not imply P7. This distinction is substantive.

A structural sufficient condition comes from the own-unit SRB two-terminal projection. For example, all source insertions outside retained T may lie in eliminated branches attached only at u and v, with any retained source confined to those endpoints and with the resulting total parity even. Conditional independence and the nonnegative character coefficients give P6. The unmarked branch marginal is retained as part of the actual graph; no branch partition factor is discarded. Sources in one-terminal pendant branches with even source parity are another special case, giving B=0 when the retained source is empty.

At every original prefix one may choose a predictable subset \(\mathcal A_k\) of target pairs satisfying P6, or directly P7. The later NS bound only pays those pairs. It does not automatically include targets inside the eliminated source branches.

## 3. The effective anchor and both source branches

Set
\[
 \kappa=\frac{\min(A,B)}{\max(A,B)}\in[0,1],\qquad
 \zeta=\min(R,R^{-1})\in[\gamma,1].
 \tag{P8}
\]
If \(A\ne B\), let \(D^+\) be D with an extra nonnegative uv coupling of tangent \(\kappa<1\), and similarly \(H^+=D^++e\). Its anchor is
\[
 G_{D^+}(u,v)=\frac{\gamma+\kappa}{1+\kappa\gamma}=\zeta.
 \tag{P9}
\]
There are two exact branches:

* If \(A>B\), write \(A+B\sigma_u\sigma_v=A(1+\kappa\sigma_u\sigma_v)\). For targets satisfying P7, P3 is the vacuum-to-pair parity comparison on the actual ferromagnet \(D^+\), and \(r_H^{xy}=G_{H^+}(x,y)\).
* If \(B>A\), write \(A+B\sigma_u\sigma_v=B\sigma_u\sigma_v(1+\kappa\sigma_u\sigma_v)\). The same quantities become the uv-source-to-\(uv\triangle xy\) comparison on \(D^+\), with \(r_H^{xy}=g_{H^+}(uv\triangle xy)/G_{H^+}(u,v)\).

This is an equality of the displayed finite spin correlations and current partition ratios. It does not resample the physical residual source or alter the original NS graph. The auxiliary enhanced graph is used only to prove a one-step bound.

A=0 or B=0 gives \(\kappa=0\): respectively a pure uv-source or a pure vacuum comparison. These cases are included. If A=B>0, P7 gives \(a_{xy}=b_{xy}=A(g+h)\), while a=b. Thus \(q_{xy}=p=t/(1+t)\), and the cost is exactly zero. This boundary is treated directly; no infinite added coupling is required.

The condition \(\zeta\ge\eta\), for a fixed \(0<\eta<1\), is equivalently
\[
 \eta\le \frac{g_D(S\triangle uv)}{g_D(S)}\le\eta^{-1}.
 \tag{P10}
\]
It bounds the original residual source's parity odds. It may hold even when the ordinary vacuum anchor \(\gamma\) is arbitrarily small.

## 4. Adding the auxiliary ferro bond decreases this ordinary deletion drop

For arbitrary x,y define the ordinary target covariance drop
\[
 \Delta_{xy}=G_H(x,y)-G_D(x,y)
            =\frac{t(h-\gamma g)}{1+t\gamma}\ge0.
 \tag{P11}
\]
The exact one-bond formulas for adding \(\kappa\) on uv give
\[
 G_{D^+}(x,y)=\frac{g+\kappa h}{1+\kappa\gamma},\quad
 g_{D^+}(uv\triangle xy)=\frac{h+\kappa g}{1+\kappa\gamma}.
\]
Subtracting their product with the new anchor yields the covariance multiplier
\[
 \operatorname{Cov}_{D^+}(\sigma_x\sigma_y,\sigma_u\sigma_v)
 =\frac{1-\kappa^2}{(1+\kappa\gamma)^2}
   (h-\gamma g).
\]
Therefore the actual deletion of the original edge e in the enhanced graph has
\[
 \Delta^+_{xy}:=G_{H^+}(x,y)-G_{D^+}(x,y)
 =F(\gamma,\kappa,t)\Delta_{xy},
\]
\[
 F(\gamma,\kappa,t)=
 \frac{(1-\kappa^2)(1+t\gamma)}
 {(1+\kappa\gamma)\,[1+t\gamma+\kappa(\gamma+t)]}
 \in[0,1].
 \tag{P12}
\]
All denominator factors are positive. The upper bound follows since the numerator is at most \(1+t\gamma\) and the denominator is at least that quantity. The equality is undivided in \(\Delta_{xy}\), so zero drops pose no exception.

The multiplier does not depend on x,y. Hence every nonnegative target sub-sum of the enhanced drop is bounded by its original sub-sum and therefore by
\[
 \Delta_k=V_{H_k}(w)-V_{H_k-e_k}(w).
 \tag{P13}
\]
This special comparison is for an added coupling on the *same endpoints* as the queried edge. No general monotonicity of thermal responses under arbitrary coupling changes is asserted.

## 5. The uv-source comparison also has a paid covariance factor

The vacuum branch on \(D^+\) is precisely N13--N15, with anchor \(\zeta\):
\[
 I_{xy}\le2\log(1/\zeta)\,\Delta^+_{xy}.
 \tag{P14}
\]
For the uv-source branch, temporarily write its anchor as z, and abbreviate its pair and four-point functions as g,h. Its original and shifted odd probabilities and response ratio are
\[
 p_*=\frac{t}{z+t},\qquad
 q_*=\frac{tg}{h+tg},\qquad
 r_*=\frac{h+tg}{z+t}.
\]
GKS gives \(zg\le h\le g/z\). Thus \(q_*\le p_*\) and
\[
 0\le\operatorname{logit}p_*-\operatorname{logit}q_*
 =\log\frac{h}{zg}\le2\log(1/z).
\]
The exact difference identity is
\[
 r_*(p_*-q_*)=
 \frac{t(h-zg)}{(z+t)^2}
 =\frac{1+tz}{(z+t)^2}\,\Delta^+_{xy}.
 \tag{P15}
\]
The Bernoulli symmetrized-divergence identity and nonnegativity of the reverse divergence give
\[
 I_{xy}\le
 2\log(1/\zeta)\frac{1+t\zeta}{(\zeta+t)^2}\Delta^+_{xy}
 \le2t^{-2}\log(1/\zeta)\Delta^+_{xy}.
 \tag{P16}
\]
For the last bound, \((1+tz)/(z+t)^2\) decreases on \(0\le z\le1\), since its derivative has numerator \(t^2-2-tz<0\). Its maximum is \(t^{-2}\). This avoids an inverse *target* correlation. The endpoint uv itself always has its original queried edge available before deletion.

Combining both branches, the zero-cost A=B boundary, and P12 proves for every pair satisfying P7 and \(\zeta\ge\eta\),
\[
 \boxed{\quad I_{xy}\le
 2t^{-2}\log(1/\eta)\,[G_H(x,y)-G_D(x,y)].\quad}
 \tag{P17}
\]
In particular S=uv is a charged-source example satisfying P7 for every target pair on every graph. Its strong-anchor cost is paid, although it lies outside native's globally source-free condition.

## 6. Cancellation into the unchanged original NS loss

Use exactly N-v2's two common-prefix probability laws P and Q, the pre-separation stopping time T, and the original source variance V. Its initial graph is a connected free cubic box, or the established original infinite critical cubic state at a fixed summable source. Let \(c=3-2\delta\). The original physical pair and record are sampled under \(\mu\); the independent indexing target pair has original prior \(w_xw_yG_G(x,y)/V\).

At an actual nonbridge prefix, the N1 density is \(r_k^{xy}/[cG_G(x,y)]\). Multiplying by that target prior cancels the undeleted correlation. Since a currently connected pair has not previously separated, the exact local conversion for any predictable pair-sector is
\[
 E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}
 1_{\{(x,y)\in\mathcal A_k,\ \zeta_k\ge\eta\}}\mathfrak d_k
 =
 \frac1{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
 1_{\{\zeta_k\ge\eta\}}
 \sum_{(x,y)\in\mathcal A_k}w_xw_y I_{xy,k}.
 \tag{P18}
\]
Here \(\mathcal A_k\) may depend on the known prefix and the retained target labels, but must satisfy P7 on that actual state. The value \(\zeta_k\) depends only on the original source and queried edge, not on x,y. Current answers at that step have not been inspected. This is the original Q/P density calculation, not a conditional law given a future terminal event.

Apply P17 and sum the ordinary drops over the chosen target subset. Positivity lets that subset be enlarged to all targets only on the *right-hand drop bound*. The actual NS telescope then proves
\[
 \boxed{\quad
 E_Q\sum_{\rm displayed\ paid\ sector}\mathfrak d_k
 \le \frac{2}{ct^2}\log(1/\eta)\,
       E_\mu\sum_{k<\tau}\frac{\Delta_k}{V}
 =\frac{2}{ct^2}\log(1/\eta)\,l
 \le\frac{2}{ct^2}\log(1/\eta)\,\delta.
 \quad}
 \tag{P19}
\]
No H-scale regularity is required for this paid bound. It holds at each fixed real Gaussian width in the actual original critical setting, with the inherited fixed-source passage. It does not assert that a positive proportion of the terminal response meets this sector.

A particularly simple extension of N18 is component-local vacuum: S may be nonempty in other remaining components, while its restriction to the component of e is empty. Its external source correlation factors cancel, giving B=0 and P7 for every target with nonzero one-step cost. Thus global source emptiness was sufficient but not necessary. The two-terminal branch condition gives source-active examples even within e's component.

## 7. A finite real-Ising example with a weak vacuum anchor and a strong source anchor

This example certifies that the added sector need not be empty and that \(\zeta\ge\eta\) is genuinely broader than \(\gamma\ge\eta\). It is not an averaged critical counterexample and does not claim positive frequency in the original full cubic experiment.

Take a homogeneous even cycle of length \(2m\), \(m\ge2\), with all bond tangents t. Let e=uv be one edge. In D the remaining path from u to v has length \(2m-1\). Let z be its vertex at distance \(m-1\) from u and choose original source S=\(u\triangle z\). The exact tree correlations give
\[
 \gamma=t^{2m-1},\qquad
 a=t^{m-1},\qquad b=t^m,\qquad
 R=t,\qquad\zeta=t.
 \tag{P20}
\]
Retaining T={u,v} gives P6, including the retained source factor \(\sigma_u\). With target pair u,v, P3 reads
\[
 p=\frac{t^2}{1+t^2},\qquad q_{uv}=\frac12,\qquad
 r_H^{uv}=\frac{2t}{1+t^2}.
 \tag{P21}
\]
Thus the actual one-step cost is positive for every \(0<t<1\), while the ordinary anchor tends to zero as m grows. The payment uses the fixed source anchor t.

This is a genuine finite zero-field pair-Ising model and genuine current parity kernel. Give all source weights positive values, retain the original physical pair u,z and target u,v (both have positive prior mass), and order the finite NS policy so u is its first charged vertex and e its first unread incident edge. Then P20--P21 occur at its initial actual nonbridge query. No abstract binary tree replaces the physical law.

An even cycle can be realized as a finite lattice subgraph, but it is not the initial connected free cubic box in N-v2. This illustration therefore establishes only the finite local mechanism. The all-real critical assertion P19 is the conditional sector theorem on whatever actual prefixes satisfy its hypotheses; no reachability, frequency or critical macroscopic capture is inferred from the cycle.

## 8. General sources: a canonical projected comparator, not a false factorization

For any actual source S, A,B in P5 exist even when P6--P7 fail. Define the *canonical comparison numerators*
\[
 a^0_{xy}=Ag+Bh,\qquad b^0_{xy}=Ah+Bg,
\]
and the two nonnegative two-coordinate vectors
\[
 z_{xy}=\frac{(a_{xy},t b_{xy})}{a+tb},\qquad
 z^0_{xy}=\frac{(a^0_{xy},t b^0_{xy})}{a+tb}.
 \tag{P22}
\]
The original denominator and parity p are the same for both vectors, since \(a=A+B\gamma\), \(b=A\gamma+B\). These canonical numerators reproduce the enhanced-graph vacuum or uv-source calculation, and hence its P17 bound, regardless of whether they equal the actual target numerators. They are only a comparator when factorization fails.

For a nonnegative vector z=(z_0,z_1), let
\[
 \Phi_p(z)=
 \sum_{i=0}^1z_i\log\frac{z_i}{p_i(z_0+z_1)},\qquad
 (p_0,p_1)=(1-p,p),
 \tag{P23}
\]
with value zero at the zero vector and the usual \(0\log0=0\) convention. Then \(I_{xy}=\Phi_p(z_{xy})\), while \(I^0_{xy}=\Phi_p(z^0_{xy})\) is the paid canonical cost on \(\zeta\ge\eta\).

The exact nonnegative local excess is
\[
 \mathcal R_k=\sum_{x,y\ {\rm in}\ C(e_k)}
 w_xw_y[\,I_{xy,k}-I^0_{xy,k}\,]_+.
 \tag{P24}
\]
This is the smallest nonnegative term at each target pair that, added to its canonical cost, bounds its actual cost. It is an explicit function of the four actual source correlations in P1--P3 and the ordinary g,h; it is not claimed to be an ordinary variance loss. It vanishes on the factorization sector.

## 9. A quantitative upper bound for the nonfactorization excess

Define the mixed source residuals
\[
 E_{xy}=a_{xy}-Ag-Bh,\qquad
 F_{xy}=b_{xy}-Ah-Bg,\qquad
 e_{xy}=\frac{|E_{xy}|+t|F_{xy}|}{a+tb}
       =\|z_{xy}-z^0_{xy}\|_1.
 \tag{P25}
\]
Equivalently E and F test the real signed residual
\[
 \sigma_S-E_D[\sigma_S\mid\sigma_u,\sigma_v]
\]
against \(\sigma_x\sigma_y\) and \(\sigma_u\sigma_v\sigma_x\sigma_y\). Its first two endpoint moments vanish, but these additional mixed moments need not. Thus this error identifies precisely the unsupported step in replacing P5 by P6.

On \(\zeta\ge\eta\), the original p obeys
\[
 \min(p,1-p)\ge p_\eta:=\frac{t\eta}{1+t\eta},\qquad
 L_\eta=\log(1/p_\eta).
 \tag{P26}
\]
For any two nonnegative two-vectors z,z0 with \(e=\|z-z0\|_1\), \(s0=\|z0\|_1\), one has
\[
 [\Phi_p(z)-\Phi_p(z0)]_+
 \le e\left[L_\eta+1+\log\left(1+\frac{s0}{e}\right)\right],
 \tag{P27}
\]
interpreting the right side as zero when e=0.

Here is a direct proof. Write coordinatewise \(c=\min(z,z0)\), \(a'=z-c\), \(b'=z0-c\). Let their masses be \(s_c,s_a,s_b\), so \(s_a+s_b=e\). Convexity and homogeneity give \(\Phi_p(c+a')\le\Phi_p(c)+\Phi_p(a')\), with \(\Phi_p(a')\le s_aL_\eta\). The exact entropy of mixing gives
\[
 \Phi_p(c+b')\ge \Phi_p(c)+\Phi_p(b')
 -(s_c+s_b)H\!\left(\frac{s_b}{s_c+s_b}\right),
\]
where H is binary entropy and \(\Phi_p(b')\ge0\). Consequently the difference is at most
\[
 s_aL_\eta+s0\,H(s_b/s0).
\]
The elementary bound \(s0H(s_b/s0)\le
s_b[1+\log(1+s0/s_b)]\) and monotonicity of
\(x\mapsto x\log(1+s0/x)\) bound this by the right side of P27. Zero masses follow by continuity. No lower bound on the *vacuum* anchor \(\gamma\) has been used.

Let
\[
 \mathcal E_k=\sum_{x,y\ {\rm in}\ C(e_k)}w_xw_y e_{xy,k},
 \qquad
 \mathcal M_k=\sum_{x,y\ {\rm in}\ C(e_k)}
 w_xw_y\|z^0_{xy,k}\|_1.
\]
The perspective concavity of \(\log(1+s/e)\), or the log-sum inequality, yields
\[
 \mathcal R_k\le\mathcal F_k:=
 \mathcal E_k
 \left[L_\eta+1+\log\left(1+\frac{\mathcal M_k}{\mathcal E_k}\right)\right]
 \quad(\zeta_k\ge\eta),
 \tag{P28}
\]
with zero value when \(\mathcal E_k=0\).

There is also a simple ordinary-source ceiling on \(\mathcal M_k\). On H let \(G=G_H(u,v)\ge t\). GKS gives
\[
 g_H(uv\triangle xy)\le G_H(x,y)/G.
\]
Therefore
\[
 \|z^0_{xy}\|_1
 =\frac{A G_H(x,y)+B g_H(uv\triangle xy)}{A+BG}
 \le G_H(x,y)/G^2\le t^{-2}G_H(x,y).
\]
It follows that
\[
 \mathcal M_k\le t^{-2}V_{H_k}(w)\le t^{-2}V.
 \tag{P29}
\]
This bounds the logarithmic scale in P28. It does not control the annealed time-sum of \(\mathcal E_k\), which contains actual residual-source denominators.

## 10. An exact remaining functional after subtracting the paid sector

Write the total actual nonbridge information as
\[
 \mathcal I=E_Q\sum_{k<T,\ e_k\ {\rm nonbridge}}\mathfrak d_k,
\]
and put
\[
 \Psi_k=\sum_{x,y\ {\rm in}\ C(e_k)}w_xw_y I_{xy,k}.
\]
The same exact prior cancellation as P18, now for all pairs, gives
\[
 \mathcal I=\frac1{cV}E_\mu
 \sum_{k<\tau,\ e_k\ {\rm nonbridge}}\Psi_k.
 \tag{P30}
\]
For a fixed threshold eta define
\[
 \mathcal U_\eta=
 \frac1{cV}E_\mu\sum_{k<\tau,\ e_k\ {\rm nonbridge}}
 \left[
 1_{\{\zeta_k<\eta\}}\Psi_k+
 1_{\{\zeta_k\ge\eta\}}\mathcal R_k
 \right].
 \tag{P31}
\]
All summands are nonnegative and extended expectations are allowed. Since
\([I-I^0]_+\le I\), and the canonical comparison has the ordinary-drop payment, one obtains
\[
 \boxed{\quad
 0\le\mathcal U_\eta\le\mathcal I
 \le\mathcal U_\eta+
 \frac{2}{ct^2}\log(1/\eta)\,l.
 \quad}
 \tag{P32}
\]
Thus the information outside the new paid comparison is, up to an \(O(l)\) error, exactly an original-law functional with two explicit parts: extreme original source odds, and failure of endpoint projection at otherwise balanced source odds. P28--P29 give a further concrete upper test for its latter part.

This is not a proof that \(\mathcal U_\eta\) is bounded. On the same H family where native N5--N10 applies, its lower requirement implies
\[
 \mathcal U_\eta\ge
 \frac{m}{c}\log(1/\delta)-C-
 \frac{2}{ct^2}\log(1/\eta)\,\delta.
 \tag{P33}
\]
A hypothetical small-deficit sequence inside that H family therefore forces this remaining functional to diverge. An independent uniform upper bound on it would be a new substantive estimate, sufficient to rule out that sequence. It would not by itself justify transfer to every real scale; the H-family scope and any actual scale-transfer hypothesis remain necessary.

## 11. Fixed-source critical passage and what is not proved

The local algebra P1--P17 is finite zero-field pair-Ising algebra with arbitrary feasible S. In the prescribed critical application each NS prefix has finitely many revealed edges and a finite residual source. The one-bond identities, GKS inequalities and source-ratio kernels are the inherited actual remaining-graph quantities of N-v2, not conditional probabilities from a substituted Gibbs model.

At each fixed nonnegative summable source, including the full Gaussian at each fixed real width, target sums are finite at a fixed prefix. For example \(g_D(S)>0\) and the source correlations are at most one, so every relevant source ratio has a fixed-prefix finite bound. The ordinary source sum is bounded by \((\sum_xw_x)^2\). All information sums in P18--P33 are nonnegative, and Tonelli together with the original total-drop telescope passes their inequalities without assuming a finite mean lifetime.

For a structural use of P6 in the infinite graph, a finite eliminated branch with the specified boundary supplies a finite conditional Markov calculation. That certificate persists on sufficiently large finite free boxes before the established fixed-prefix limit. More generally P7 can simply be tested on the actual limiting correlation functions; no unsupported claim that a full infinite conditional spin law commutes with a thermodynamic limit is needed.

The canonical-comparator and residual formulations use only these actual local correlation identities; the complete target set in a component is measurable from the remaining graph. Restricting the pair-sector by a terminal event can reduce its nonnegative paid total, but must not be redescribed as a new one-step conditional KL given that event.

No estimate here proves positive frequency or positive macroscopic response capture by the paid source-projection sector. No bound on the total nonfactorization defect, or on the extreme-source-odds part, has been obtained. Weak vacuum anchors are handled only when the actual source produces a balanced effective anchor and the target projection error is paid or zero. The original fixed-power non-Gaussian conformal-limit goal remains open.

## 12. Inputs, development and verification boundary

The fully read initial scratch input was native's N1--N19. Its complete v1-to-v2 diff and root's entire v2 independent review were then read; every added scope and provenance paragraph, and the unchanged mathematical body, were thereby checked against the preserved v1. The adopted identity record is:

* next-batch-native-nonbridge-likelihood-v2.md: 26,982 bytes, blob 9c0e770c037ee8761b78518038f82f69f725e84b, SHA256 2baece75353be80b48639350aa0bce9ffe8ee4882510d952ac07ce8cfc2fa8e8.
* review-next-batch-native-nonbridge-likelihood-v2.md: blob 3b137dfc89c7c1022a6b9f404083667d23b4bc3b, SHA256 bf6d0bbd23cc7c97d728a31da7611a705de073e0060a4dbd070ce50fdde4fc19.

N supplies the two actual stopped laws, their prefix density, the nonbridge KL account, the actual source-free payment, the ordinary original loss telescope and the stated fixed-source and H-family scopes. Its prehistory is not re-audited as a new theorem here.

The own-unit source-ratio-budget-batch20.md, blob be0db6d13c9b29e838c6ff83a3b2705187bcb5b6, was freshly read through Sections 1--4 for its two-terminal conditional projection, nonnegative coefficients, source feasibility, and original NS definitions. Its later sections and its existing review were not freshly reread in this branch. The elementary one-bond calculation is shared with the earlier own-unit ER work and native N; its complete calculation needed here appears in P11--P16.

The new extension was developed by audit_scale after root assigned the source-active/weak-anchor continuation. Root received the candidate and requested the correct joint-target projection scope, all A/B boundaries and the finite-cycle limitation; that is task and scope feedback, not an independent mathematical review. Native supplied the frozen input identities and did not develop this extension. No nonauthor PASS is yet claimed for this manuscript.

The proposed new results are the all-A/B endpoint-projected charged-source payment with its source-induced anchor, the exact annealed conversion into l, and the explicit nonfactorization functional and entropy-continuity bound. Generic conditional-expectation, Bernoulli KL, convexity and entropy mixing facts are not novelty claims.

No mathematical program, old checker, parameter scan or asymptotic simulation was run. The finite cycle was computed analytically from its exact path correlations and genuine parity partition ratios. No actual critical counterexample, arbitrary-history counterexample or general binary-tree surrogate is asserted. All files in the repository and all frozen inputs are preserved.
