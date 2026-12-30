# Balanced cavity means do not imply a quadratic edge response

Unit Ising 3.3.8, batch 16. Author: Lacia / /root/audit_scale.
Date: 2026-10-12 UTC. Status: completed author manuscript;
independent nonauthor review pending. The original non-Gaussian
conformal-limit problem remains open.

[ER] rules out a lower edge-response bound by full present-edge
endpoint source fields. This companion rules out a different repair:
using the two source fields in the missing-edge model and requiring
their means to be comparable. It also treats the elementary linear
residuals obtained by subtracting the endpoint two-point correlation.
A square attached to the rest of the lattice at one vertex gives
comparable diverging means, while the entire edge response grows only
linearly in the common large source field.

These are actual free Ising models at the original critical coupling,
with only a fixed finite set of bonds deleted and the unchanged
positive Gaussian source. The construction does not assert that these
deleted graphs have positive macroscopic weight under the original
adaptive history law. It is an obstruction to a statewise comparison,
not a counterexample to a macroscopic history-averaged lower bound.

## 1. Construction and exact assertion

Put \(t=\tanh\beta_c\in(0,1)\). On the cubic lattice let
\[
 z=(0,0,0),\quad a=(-1,0,0),\quad
 u=(-1,1,0),\quad v=(0,1,0),\quad S_0=\{a,u,v\}.
 \tag{CM1}
\]
Delete every bond incident to \(S_0\) except the four square bonds
\(za,au,uv,vz\). Call the resulting graph \(H_+\).
Let \(e=uv\), \(H_-=H_+\setminus e\), and let
\(C=\mathbb Z^3\setminus S_0\), with all induced original bonds.
Thus the decoration and \(C\) share only \(z\). Every retained coupling
is precisely \(\beta_c\), and the deletion sets are independent of
the scale.

Use the summable source \(w_N(x)=\exp(-|x|_2^2/N^2)\), \(N\ge1\).
Write
\[
 \begin{split}
 V_\pm(N)&=E_{H_\pm}\Big(\sum_xw_N(x)\sigma_x\Big)^2,\\
 F_\pm(r;N)&=\sum_xw_N(x)G_{H_\pm}(r,x),\\
 F_N&=\sum_{x\in C}w_N(x)G_C(z,x),\qquad
 D_N=V_+(N)-V_-(N).
 \end{split}
 \tag{CM2}
\]
All infinite laws here are the actual free-box limits.
Then \(F_N\to\infty\), and, through all real \(N\to\infty\),
\[
 \frac{F_-(u;N)}{F_-(v;N)}\longrightarrow t,\qquad
 \boxed{\frac{D_N}{F_-(u;N)F_-(v;N)}\longrightarrow0.}
 \tag{CM3}
\]
In particular the two missing-edge means have a fixed positive
comparability constant for every sufficiently large scale. There
cannot be a positive uniform quadratic lower bound under only that
comparability hypothesis.

Here \(g_-=G_{H_-}(u,v)=t^3\). The two linear residuals
\[
 R_u(N)=F_-(u;N)-g_-F_-(v;N),\qquad
 R_v(N)=F_-(v;N)-g_-F_-(u;N)
 \tag{CM4}
\]
are positive and comparable for large \(N\), yet satisfy
\[
 \frac{R_u(N)}{R_v(N)}\longrightarrow\frac{t}{1+t^2},
 \qquad
 \boxed{\frac{D_N}{R_u(N)R_v(N)}\longrightarrow0.}
 \tag{CM5}
\]
Inserting a fixed positive factor depending only on \(g_-\) and
\(\beta_c\), such as a power of \(1-g_-^2\), does not change this
failure. No assertion about every possible cavity functional follows.

## 2. One-vertex attachment separates the large source field

For a finite graph consisting of a core \(C\) and a finite decoration
\(Q\) meeting only at \(z\), put
\[
 Y_Q=\sum_{r\in Q\setminus\{z\}}w_r\sigma_r,\qquad
 B_Q=\sum_{r\in Q\setminus\{z\}}w_rG_Q(z,r),\qquad
 C_Q=E_QY_Q^2.
 \tag{CM6}
\]
At zero field the conditional partition function of \(Q\) is the same
for \(\sigma_z=+1\) and \(-1\), by spin flip. Attaching \(Q\) therefore
leaves the core spin marginal unchanged. Conditional on \(\sigma_z\),
the two pieces are independent and
\(E_Q[Y_Q\mid\sigma_z]=B_Q\sigma_z\). Consequently
\[
 \begin{split}
 V_{C\cup Q}(w)&=V_C(w|_C)+2F_C(z;w|_C)B_Q+C_Q,\\
 F_{C\cup Q}(r;w)&=G_Q(r,z)F_C(z;w|_C)+E_Q[\sigma_rY_Q],
       \qquad r\in Q\setminus\{z\}.
 \end{split}
 \tag{CM7}
\]
The second formula uses the spin-flip symmetry of the core root as
well. These identities hold in finite free boxes and pass to the
free infinite-volume limits for a fixed summable source.

In the missing-edge decoration the retained graph is the tree
\(u-a-z-v\). Its two-point function is \(t^{\text{distance}}\);
this follows by multiplying the independent zero-field edge spin
increments on a tree. Writing \(w_r=w_N(r)\), CM7 gives exactly
\[
 \begin{split}
 F_-(u;N)&=t^2F_N+w_u+t w_a+t^3w_v,\\
 F_-(v;N)&=tF_N+w_v+t^2w_a+t^3w_u.
 \end{split}
 \tag{CM8}
\]

On the full four-cycle the high-temperature expansion has denominator
\(1+t^4\). For adjacent vertices the two odd-boundary paths have weights
\(t,t^3\); for opposite vertices they have weights \(t^2,t^2\).
Thus, with
\[
 \begin{split}
 \delta_1&=\frac{t+t^3}{1+t^4}-t
           =\frac{t^3(1-t^2)}{1+t^4}>0,\\
 \delta_2&=\frac{2t^2}{1+t^4}-t^2
           =\frac{t^2(1-t^4)}{1+t^4}>0,\\
 \delta_e&=\frac{t+t^3}{1+t^4}-t^3
           =\frac{t(1-t^6)}{1+t^4}>0,
 \end{split}
 \tag{CM9}
\]
the two changes in CM6 are
\[
 \begin{split}
 \Delta B_N&=(w_a+w_v)\delta_1+w_u\delta_2,\\
 \Delta C_N&=2(w_aw_u\delta_1+w_aw_v\delta_2+w_uw_v\delta_e),\\
 D_N&=2F_N\Delta B_N+\Delta C_N .
 \end{split}
 \tag{CM10}
\]
In particular \(\Delta B_N\to2\delta_1+\delta_2>0\), while
\(\Delta C_N\) stays bounded. Once \(F_N\to\infty\) is paid, these are
exactly \(D_N=\Theta(F_N)\) and
\(F_-(u;N)F_-(v;N)\sim t^3F_N^2\).
This proves CM3. CM8 also gives
\[
 R_u(N)=t^2(1-t^2)F_N+O(1),\qquad
 R_v(N)=t(1-t^4)F_N+O(1),
 \tag{CM11}
\]
which proves CM5. All bounded remainders use only \(0<w_r\le1\);
their constants depend on the fixed coupling, not on \(N\).

## 3. The original critical divergence survives this finite defect

This step uses only the original critical susceptibility divergence
adopted in [OE], OE1--4. It does not assume criticality or translation
invariance of \(C\).

Let \(B=\{-2,-1,0,1,2\}^3\). The induced graph \(B\setminus S_0\)
is connected: a point with third coordinate zero can first move to
third coordinate one; away from that zero plane it can move its first
two coordinates to zero and then reach \(z\). A point already off the
zero plane starts with the latter moves. Fix a spanning tree \(T\)
of this graph. It has \(125-3-1=121\) edges, contains \(z\), and
connects every boundary vertex of \(B\). Every bond removed in forming
the core lies inside \(B\).

In a finite free box containing \(B\), view removed vertices as
isolated vertices. In the core FK law, every retained bond has
conditional open probability at least \(t\), under every assignment
of the other bonds. Hence \(P_C(T\text{ open})\ge t^{121}\).
Conditional on \(T\) open, all boundary vertices of \(B\) are wired
together and to \(z\). This maximal boundary partition stochastically
dominates the outside law induced by any original internal bond
configuration. The finite \(q=2\) boundary comparison follows from
the monotonicity of its one-edge conditional probabilities, exactly
as in [ER], ER12--14.

For \(x\notin B\), an original \(z\)-to-\(x\) connection has, after
its last exit from \(B\), an outside connection from the boundary of
\(B\) to \(x\). That outside event is increasing and, when \(T\) is
open, implies a core \(z\)-to-\(x\) connection. Edwards--Sokal gives
the uniform finite-box comparison, and then its free limit,
\[
 G_C(z,x)\ge t^{121}G_c(z,x),\qquad x\notin B.
 \tag{CM12}
\]
Consequently
\[
 F_N\ge t^{121}(\lambda_N-125),\qquad
 \lambda_N=\sum_xw_N(x)G_c(z,x)\longrightarrow\infty .
 \tag{CM13}
\]
The last limit is monotone convergence through all real \(N\), using
\(w_N(x)\uparrow1\) and the adopted original \(\chi_c=\infty\).
All source sums are finite at fixed \(N\), since \(w_N\) is summable.
This completes the proof of CM3--5.

The same counterexample exists along finite free-box sequences.
For each fixed \(N\), bounded correlations and the summable source
make the finite-box variances and fields converge to CM2. Choose the
box size after that scale, so that its displayed ratios approximate
the infinite-volume ones. A uniform finite-graph inequality would
therefore also contradict CM3 or CM5. Multiplying every \(w_N\) by
any positive scalar, including NI's original Gaussian normalizer
\(A_N^{-1}\), leaves every ratio in CM3 and CM5 unchanged.

## 4. The genuine separated-cluster product is only linear

Let \(\varphi_-\) be the ordinary unweighted FK law in \(H_-\), with
\(p=1-e^{-2\beta_c}\) and \(q=2\), and let \(M_r\) be the total source
weight of the FK cluster of \(r\). The genuine cavity quantity is
\[
 \alpha_N=E_{\varphi_-}
     [\,{\bf1}_{\{u\not\leftrightarrow v\}}M_uM_v\,].
 \tag{CM14}
\]
It is a joint cluster product on the separation event. It is not the
product of two separately averaged endpoint fields.

The FK core and tree-decoration laws are independent: identifying
their common vertex subtracts exactly one from the sum of their
cluster counts, giving a constant factor in the random-cluster
weight. The three decoration edges are therefore independent
Bernoulli \(t\) edges. On \(\{u\not\leftrightarrow v\}\), at most one
endpoint cluster can meet the core. The other is contained in \(S_0\),
so, pointwise,
\[
 {\bf1}_{\{u\not\leftrightarrow v\}}\min(M_u,M_v)
       \le W_{\rm dec}:=w_a+w_u+w_v\le3 .
 \tag{CM15}
\]
By Edwards--Sokal, \(E_{\varphi_-}M_r=F_-(r;N)\). It follows that
\[
 \alpha_N\le W_{\rm dec}
       \big(F_-(u;N)+F_-(v;N)\big)=O(F_N).
 \tag{CM16}
\]
There is a matching linear lower bound: on the decoration event
\(za\) closed and \(au,zv\) open, of probability \((1-t)t^2\), the
two clusters are \(\{a,u\}\) and the core cluster of \(z\) joined to
\(v\). Independence from the core gives
\[
 \alpha_N\ge (1-t)t^2(w_a+w_u)(F_N+w_v).
 \tag{CM17}
\]
The right-hand side of CM17 is \(\Theta(F_N)\).
Together CM16--17 give \(\alpha_N=\Theta(F_N)\).
Large comparable endpoint means can here be supplied by the same
large core, in mutually exclusive separated-cluster assignments.
They give neither two large distinct clusters in a common sample
nor a quadratic response. CM10 computes the entire variance
response, including every covariance contribution, so the obstruction
does not rely on dropping a potentially helpful response term.

## 5. Source and observer boundaries

- [OE] is this unit's [thermal observation escape, batch 14](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/thermal-observation-escape-batch-14.md),
  OE1--4, used only for the adopted original \(\chi_c=\infty\).
- [ER] is this unit's [leaf obstruction, batch 15](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/edge-response-obstruction-batch-15.md),
  ER12--16. Its finite local FK comparison is extended above with the
  three-vertex set explicitly checked.
- NI refers to this unit's [information response, batch 14](../../../../../../critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/information-response-batch-14.md),
  Section 8, solely for the original source-normalization and history
  terminology. No history identity is needed to prove CM3--17.

The square calculation is an independently formed finite-decoration
argument by the named author; root selected the cavity-interface
question and the placement as a companion. This note supplies no
review vote on any source or on its own proof.

The deterministic deletion set has not been shown to occur with a
fixed positive probability under the original history prior, its
source-weighted mixture, or any favorable prefix event. No such
probability is used. The result prevents replacing a correctly
sampled joint cavity product by balanced separate means without an
additional joint hypothesis. It leaves the positive original
history-averaged response, and the original conformal-limit problem,
open. No numerical experiment, formal prover, or external theorem
lookup is reported.
