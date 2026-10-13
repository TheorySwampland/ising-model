# Pendant-leaf elimination and attached-tree closure for the original cubic defect

Ising 3.3.5, natural batch 72 candidate, 2026-10-13 UTC.
Short name: **PLC**. Mathematical authors: /root and
/root/batch59_adoption_resume. Both authors contribute **zero independent
review votes**. This author candidate does not predeclare a future
nonauthor review or its acceptance. The original three-dimensional critical
non-Gaussian conformal scaling-limit problem remains **OPEN**.

## 1. Original finite law and the exact hypothesis to be propagated

Let H be any finite loopless zero-field free pair ferromagnet with finite
couplings J_e≥0. It may be disconnected. Write G for its spin two-point
matrix. For a deleted vertex set D, T^D is the induced-complement two-point
matrix, extended by zero on every deleted row and column. In particular,
T^D_ii is the indicator that i is not deleted. Keep all physical marks,
including coincident ones, and every positive even integer current count.
The original unnormalized source-plus-vacuum current-component law is
\[
 \widehat E^H_{ab}f
 =\sum_D W^H_{ab}(D)\frac{Z_{H\setminus D}(0)^2}{Z_H(0)^2}f(D),
 \qquad \widehat E^H_{ab}1=G_{ab}.
 \tag{PL1}
\]
The spin partition is normalized by 2^{-|H|}. When G_ab>0, PL1 equals
G_ab E_{Q^H_ab}f; a zero channel is the zero measure. The canceled parity
source a=b still has its marked root. Thus Q^H_vv is always well-defined.

For arbitrary finite, **unadapted** observation rates q≥0 define
\[
 \mathcal K_H(k,x;q)=\sum_{a,b,c\in H:G_{ab}>0}
 q_aq_bq_cG_{ab}^2\operatorname{Cov}_{Q^H_{ab}}(T^D_{kc},T^D_{xc}).
 \tag{PL2}
\]
All sums are ordered and allow every physical coincidence. Raw zero
channels contribute zero. This is the exact CDF cubic defect matrix.
It is symmetric and PSD as a sum of same-column covariance matrices;
PSD alone does not imply an entrywise sign. The property propagated here is
\[
 \mathsf P(H):\qquad
 \mathcal K_H(k,x;q)\ge0
 \quad\hbox{for all finite }q\ge0\hbox{ and all }k,x\in H.
 \tag{PL3}
\]
A hypothesis only for one chosen adapted q is insufficient for the
rate-substitution theorem below.

We use the already accepted RSC2 repeated-slot identities. For distinct
v,c, they imply, for every k,x including physical coincidences,
\[
 E_{Q^H_{vv}}T^D_{kc}=G_{kc}-G_{kv}G_{vc},\qquad
 \operatorname{Cov}_{Q^H_{vv}}(T^D_{kc},T^D_{xc})\ge0.
 \tag{PL4}
\]
These also hold for c=v: both random entries are zero and G_vv=1.
No association assertion for arbitrary functions of a component is used.

## 2. One positive pendant edge: the two exact formulas

Add a new vertex r joined only to v∈H by a finite coupling J>0.
Write H^+ for the new graph and t=tanh J∈(0,1). All G, Q, and T on the
right sides of the following formulas refer to H. Given arbitrary finite
rates on H^+, define the auxiliary rates
\[
 q'_u=q_u+t^2q_r\mathbf1_{\{u=v\}},\qquad u\in H.
 \tag{PL5}
\]
They are comparison rates on H, not a replacement of the actual full
experiment. For all original k,x∈H the exact core-block identity is
\[
 \boxed{\begin{aligned}
 \mathcal K_{H^+}(k,x;q)
 &=\mathcal K_H(k,x;q')\\
 &\quad+q_r^2t^2(1-t^2)\sum_{c\in H}q_c
 \left\{\operatorname{Cov}_{Q^H_{vv}}(T^D_{kc},T^D_{xc})
                  +G_{kv}G_{xv}G_{vc}^2\right\}.
 \end{aligned}}\tag{PL6}
\]
The weights in the correction are the **original q_c**, not q'_c.
Every displayed correction entry is nonnegative by PL4. As a matrix
indexed by k,x∈H, that correction is also PSD, since each summand is
a covariance matrix plus a nonnegative rank-one matrix.

For each x∈H, the new-root row has a different exact formula:
\[
 \boxed{\begin{aligned}
 \mathcal K_{H^+}(r,x;q)
 &=t\mathcal K_H(v,x;q|_H)\\
 &\quad+q_rt^3\sum_{a,b\in H}q_aq_b
    \bigl(\widehat E^H_{ab}\mathbf1_{\{v\in D\}}\bigr)
    \bigl(\widehat E^H_{ab}T^D_{xv}\bigr).
 \end{aligned}}\tag{PL7}
\]
Its correction is nonnegative, including all raw zero channels.
The new diagonal is nonnegative by the variance definition PL2.
Consequently PL6–7 and symmetry prove
\(\mathsf P(H)\Rightarrow\mathsf P(H^+)\).
The identities themselves require no hypothesis \(\mathsf P(H)\).

## 3. Exact edge-current marginals with marks retained

The elementary spin factorization gives
\[
 Z_{H^+}=\cosh J\, Z_H,\qquad
 G^{H^+}_{ab}=G_{ab}\ (a,b\in H),\qquad
 G^{H^+}_{rb}=tG_{vb},\qquad G^{H^+}_{rr}=1.
 \tag{PL8}
\]
For a positive pair channel, sample the two full-graph currents with
sources (a triangle b, empty), with probability proportional to their
product integer-current weights. Their normalizer is Z_{H^+}^2 G^{H^+}_ab.
The union component of the marked endpoints has exactly PL1's normalized
law: summing the two currents outside that component produces the squared
complement partition. Thus the following factorization is performed under
the original law, not under a substituted percolation model.

**Both marked endpoints in H.** Each current on the pendant edge is even.
Its even-weight sum is cosh J and its zero-count weight is 1. The two
edge counts are independent of the core currents. If E denotes the event
that at least one edge count is positive, then
\[
 P(E)=1-(\cosh J)^{-2}=t^2.
 \tag{PL9}
\]
The original core marked component D_0 has law Q^H_ab, including a=b.
The new marked component is D_0, with r added exactly if v∈D_0 and E.
All its core deletion correlations are T^{D_0}. Pointwise, for core k,c,
\[
 T^{D}_{kr}=tT^{D_0}_{kv},\qquad
 T^{D}_{rc}=tT^{D_0}_{vc}.
 \tag{PL10}
\]
If v is deleted but r is not, the retained r is isolated and these
cross-correlations are zero; PL10 therefore includes that case.

**Exactly one endpoint r.** The source current on the edge is odd and
hence positive; the vacuum current is even. Deleting the edge transfers
the source r to v. Thus r,v belong to the marked component, whose core
part has law Q^H_vb. This includes b=v, where the core parity source
cancels but the physical root v is retained. Core deletion correlations
are unchanged and the r and v columns are zero. The channel multiplier
is the exact G^{H^+}_rb=tG_vb from PL8. Zero channels remain raw zero.

**Both endpoints r.** Both edge counts are even. The core currents are
both source-free and independent of the two edge counts. If the edge
union is empty, the marked component is {r}; if it is positive, that
component is {r} together with the vacuum-pair component of v. Hence for
core deletion matrices there is the exact mixture
\[
 T^{D}|_{H\times H}=
 \begin{cases}
 G,&\text{with probability }1-t^2,\\
 T^{D_0},\quad D_0\sim Q^H_{vv},&\text{with probability }t^2.
 \end{cases}
 \tag{PL11}
\]
In both branches r is deleted. Keeping the positive-even branch is
essential; parity alone would miss the entire mixture correction.

## 4. Core-block expansion, including the repeated-source term

For core k,x,c put X=T^{D_0}_kc and Y=T^{D_0}_xc with D_0∼Q^H_vv.
The mixture PL11 has covariance
\[
 \begin{aligned}
 &t^2\operatorname{Cov}(X,Y)
   +t^2(1-t^2)(G_{kc}-EX)(G_{xc}-EY)\\
 &\qquad=t^2\operatorname{Cov}(X,Y)
   +t^2(1-t^2)G_{kv}G_{xv}G_{vc}^2,
 \end{aligned}\tag{PL12}
\]
where PL4 supplies the mean differences, including c=v.

Expand PL2 on H^+ by whether zero, one, or two marked source slots
are r. With both slots in H, a core column gives the old covariance;
the column r gives t^2 times column v by PL10. Their total is exactly
the old source-rate contribution with column rates q'. With precisely
one source slot r, PL8 and the second case of Section 3 give the two
ordered cross terms of the source-rate shift q_v↦q_v+t^2q_r. The deleted
column v is zero, so using q' rather than q on that column adds nothing.

The term with both source slots r has coefficient q_r^2 and covariance
PL12, summed against original q_c over core columns; its column r is
zero. The corresponding double source-rate-shift term in
\(\mathcal K_H(k,x;q')\) is
\(t^4q_r^2\sum_cq_c\operatorname{Cov}_{Q^H_{vv}}(T_{kc},T_{xc})\).
Its additional column-v rate is again zero. Subtracting this term from
PL12 yields exactly PL6. This ordered expansion accounts for every
source coincidence and the possible cubic term q_r^3: the latter is
zero on both sides before the displayed quadratic correction is taken.

The c=v summand in PL6 has zero covariance, but its rank-one term is
G_kv G_xv, which is generally nonzero. Therefore **q_c cannot be replaced
by q'_c in the full correction**. The smallest hand-check makes this
visible: let H consist only of v. Then \(\mathcal K_H(q')=0\), whereas
\[
 \mathcal K_{\{v,r\}}(v,v;q)=q_r^2q_vt^2(1-t^2).
 \tag{PL13}
\]
Under Q_rr, the indicator that v survives is Bernoulli with parameter
1−t^2, so PL13 also follows directly. Replacing q_v by q_v+t^2q_r
would add the false term q_r^3t^4(1−t^2), even when q_v=0.

## 5. The new-root row and closure on all physical vertices

If a source slot is r, the marked component deletes r, and its entire
row in PL2 is zero. Thus only a,b∈H contribute to
\(\mathcal K_{H^+}(r,x;q)\). For a core column c, PL10 gives exactly
\(t\operatorname{Cov}_{Q^H_{ab}}(T_{vc},T_{xc})\). Summing those
columns is the first term of PL7 with the unshifted core rates.

For the sole remaining column r, T^D_rr=1_{r∉D}, whereas T^D_xr is
nonnegative and vanishes if r∈D. Thus, on a positive core channel,
\[
 \begin{aligned}
 \operatorname{Cov}(T^D_{rr},T^D_{xr})
 &=P(r\in D)\,E T^D_{xr}\\
 &=t^3P_{Q^H_{ab}}(v\in D_0)\,E_{Q^H_{ab}}T^{D_0}_{xv}.
 \end{aligned}\tag{PL14}
\]
Here PL9 supplies the first t^2 and PL10 supplies t. Multiplication
by the PL2 channel weight G_ab^2 converts this product into the two
raw expectations in PL7. The formula also holds on raw zero channels.
No conditional independence between the two displayed core functions
is asserted; the product arises from the covariance identity itself.

If \(\mathsf P(H)\) holds for all finite rates, PL6 applies it at q'
and PL7 at q|_H. Both corrections are nonnegative. Together with the
variance diagonal and symmetry this proves \(\mathsf P(H^+)\) for every
entry and every finite rate choice on H^+.

## 6. Any finite forest attached to a core at single vertices

Let H^* be obtained by attaching finitely many finite trees to H, each
meeting H at exactly one attachment vertex and having no other edges
to H or to another attached tree (trees may share their attachment
vertex). All added couplings are finite and positive. For arbitrary
finite q≥0 define, for each core vertex v,
\[
 q^{\mathrm{eff}}_v=q_v+
 \sum_{u\text{ in trees attached at }v}
 q_u\prod_{e\in\operatorname{path}(v,u)}\tanh^2J_e.
 \tag{PL15}
\]
Successively remove terminal noncore leaves, transferring each current
leaf rate to its parent multiplied by tanh^2 of the removed edge.
Every original rate reaches the attachment vertex with exactly the
product in PL15, independently of the leaf-removal order. This follows
by induction on the number of noncore vertices; each step is the linear
update PL5, including all rates already accumulated from descendants.

At each elimination PL6 gives an entrywise nonnegative correction on
the remaining vertices, without assuming any sign for their own K.
Restricting to the original core indices and telescoping therefore gives
\[
 \mathcal K_{H^*}(k,x;q)\ge
 \mathcal K_H(k,x;q^{\mathrm{eff}}),\qquad k,x\in H.
 \tag{PL16}
\]
The difference is also PSD on the core, by the PSD correction in PL6
and restriction to principal submatrices. These are comparison statements
for arbitrary H; no general-graph entrywise sign is being presumed.

If \(\mathsf P(H)\) holds, construct each attached tree from its root
outward, adding one leaf at a time. The whole-graph closure of Section 5
then covers both original and newly added vertices. Consequently
\(\mathsf P(H^*)\) holds for all finite rates on H^*. No adaptation
condition on q' or q_eff is needed or assumed in this argument.
For example, a one-vertex core has K=0, so this also recovers the finite
tree sign statement. A separate core theorem can be supplied as a premise;
this result does not prove that premise for arbitrary cyclic cores.

## 7. Consequence for the unchanged full-source cubic experiment

Only now choose the original full source w≥0 on H^*, put F=G^{H^*}w,
and impose the original full-graph adaptation q_iF_i≤w_i. Let Q_k be
the original mixture in PL1 with source weights w, normalized by F_k>0.
Use the unchanged weighted matrices and traces
\[
 A=\sqrt{D_q}G^{H^*}\sqrt{D_q},\quad
 B_C=\sqrt{D_q}(G^{H^*}-T^C)\sqrt{D_q},\quad
 M_C=\operatorname{tr}B_C,\quad \tau_C=\operatorname{tr}(B_C^2).
 \tag{PL17}
\]
CDF's exact matrix identity CF21, multiplied by the original full w,
gives
\[
 \begin{aligned}
 F_kE_{Q_k}[M_C^3+3M_C\tau_C+2\operatorname{tr}(AB_C^2)]
 &=6[(G^{H^*}D_q)^3F]_k-4[\mathcal K_{H^*}(q)w]_k\\
 &\le6[(G^{H^*}D_q)^3F]_k\le6F_k,
 \end{aligned}\tag{PL18}
\]
provided the core satisfies \(\mathsf P(H)\). The first inequality uses
the full entrywise conclusion for H^*; the second iterates
G^{H^*}D_qF≤G^{H^*}w=F three times. The rate and source are never
reoptimized on a deleted graph. A root with q_k=0 is allowed, and
source-free observed blocks and unobserved vertices are retained.
The retained scalar fees are nonnegative by entrywise A,B_C≥0, so the
bare third moment is also at most 6. No PSD assertion about B_C is used.
If F_k=0, only the raw identity is asserted, with no normalized Q_k.

This is an exact graph transformation and a finite rootwise corollary.
It does not establish the entrywise sign on arbitrary cyclic cores,
a general gluing theorem with multiple attachment vertices, or a new
sharpness theorem. It does not estimate positive-time posterior covariance
order, pay the original Gram weighted exit fee, or establish the nonlinear
budget or any three-dimensional scaling limit. Those gaps remain **OPEN**.

## 8. Provenance and formation roles

The only mathematical predecessor inputs are the actually reviewed and
author-accepted CDF package (original law and CF19–21) and RSC2 package
(RS3–4, with the repeated-column degeneracy explicitly checked). Their
frozen candidate headers are historical; actual review and acceptance
status is supplied by their separate immutable records and real external
gates in this note's compact source file. No historical reviewer reading
or vote is transferred to this work.

/root proposed the leaf transformation, tree closure, and effective-rate
interface. /root/batch59_adoption_resume checked the full integer-current
edge factorization, derived the new-root raw-expectation row, identified
and corrected the invalid q_c→q'_c substitution in the rank-one correction,
and wrote and hand-checked this complete proof. Both are mathematical
coauthors and contribute zero independent votes. Administrative scripts
may record bytes and provenance only; no mathematical enumeration,
simulation, or symbolic algebra program was used. A separate full
nonauthor review must assess the frozen proof without a preassigned verdict.
