# Universal transport intake and local magnetic–thermal response

Ising 3.3.4, continuation batch 20, 2026-10-08 UTC. Initial read-only remote-main snapshot: `af963525edfaa99e6a50b92c84ebebe627a43117`. Author: `audit_scale`, with parallel derivation and direction from the root investigator. Status: the peer transport proof has been read and independently reconstructed; the new consequences below are author-derived and await a separate nonauthor review. The complete original critical-lattice target remains unresolved.

## 1. The finite sign question has already been closed

The following peer texts were fetched at the immutable snapshot and read completely, including their exceptions and review scope:

| Source below `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/` | Git blob | Use |
| --- | --- | --- |
| `work/three-current-transport-and-universal-corners.md` | `d28f46e81cadd418704b3916a46686a911a38602` | TC1–TC28; finite all-graph transport, the three-current slack, every parity corner, occurrences and limiting scope |
| `work/review-three-current-transport-and-universal-corners.md` | `47e549c686bb08df43b8880f5674c1d0ee85f78a` | Complete previous nonauthor review; its actual proof freeze, computational scope and publication-label correction |
| `input/primary-scope-and-three-current-transport-intake.md` | `4a9819937df5e0f93b45d0f5b9a89f5aa75793aa` | Complete source-scope checkpoint; in particular TC does not control a different four-current vacuum-attachment event |

The two local ancestor manuscripts were also read completely at that snapshot:

| Local source | Git blob | Use |
| --- | --- | --- |
| [Six-core proof](even-source-six-core-batch18.md) | `7a425908f5f398ee7a691d8102ae9400ac422122` | S6.1–S6.11, exact numerator/corner conventions and the former finite scope |
| [Terminal response](terminal-response-batch19.md) | `a363480c6e6c62ad31aa9d6beea3bedc4d41527f` | ER1–ER15, exact one-bond response and its stated critical passage |

Put

\[
Q(a,b,c,d)=-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d).
\]

For the peer's odd occurrence list `P=(b,c,d)`, its `D(z;P)` is exactly `Q(z,b,c,d)`. Set its roots `u=y,w=x`. Its numerator `Z_0^3[D(y;P)-G_xy D(x;P)]` is exactly the eight-term numerator in S6.2. There is no change of source normalization or of physical marks.

The adopted theorem therefore gives

\[
\boxed{Q(y,b,c,d)\ge G_{xy}Q(x,b,c,d)}
\tag{TI1}
\]

on **every finite zero-field pair-ferromagnetic graph**, at every finite nonnegative coupling array, with all physical repetitions. It also proves every parity Bernstein corner of S6.3 nonnegative at arbitrary graph size. The six-vertex enumeration and its exact marginalization remain valid historical results; further seven-core enumeration is unnecessary for this sign question.

### Reconstruction of the decisive proof step

For distinct root and port labels, let `A_z=z triangle P`, let `f_z=<sigma_z sigma_P>`, and let `K_z` count the ports in the root component under the pair of currents with sources `(A_z,0)`. Switching gives

\[
D(z;P)=f_z E(K_z-1).
\]

The root component contains an odd positive number of ports. The peer splits the transport slack into: the root-disconnected part; ports in the other root's separate component; and a nonnegative domain-deletion determinant. For an induced `H` containing distinct roots `u,w`, the latter has the exact representation

\[
\mathcal Z_{uw}(G)\mathcal Z_0(H)
-\mathcal Z_0(G)\mathcal Z_{uw}(H)
=\sum_{\partial n=uw\text{ on }G,\,\partial m=0\text{ on }H}
w(n)w(m)\,
1_{\{u\not\leftrightarrow w\text{ in }(n+m)|_H\}}.
\tag{TI2}
\]

A path switch wholly inside `H` pairs the connected portion with the subtracted partition product. At fixed total multigraph, labeled edge-copy switching is an involution and preserves the factorial weights after summing colorings. A path through a deleted vertex stays in the remainder. This restriction is essential.

For a port component `S` avoiding the two roots, its first-current inside source set can be nonempty. Retaining that inside source and its full outside partition, TI2 supplies the outside part of the already present vacuum current and one additional full-domain pair current. There are exactly three currents, with sectors `(A_u,0,0)` and `(A_w,0,uw)`, as in TC16. Each observable is a nonnegative integer. Thus the unnormalized slack has nonnegative multivariate Taylor coefficients in the original couplings.

The factor `prod_e cosh(J_e)^3` is even in every edge coupling. A finite sign projection onto each edge-parity sector converts Taylor positivity to positivity of the corresponding multi-affine polynomial in `tanh(J_e)^2`. These variables range over the whole open unit cube; continuity and multi-affine interpolation give every corner. This does not assert positivity of the ordinary monomial coefficients in the `tanh J` variables. Pendant vertices, one per marked occurrence, transfer the theorem to repeated labels by coefficient extraction; they avoid applying a distinct-port current formula to a canceled source set. Zero couplings, disconnected graphs, loops and parallel edges have the explicitly checked limiting/factor conventions of TC23–TC24.

No defect was found in this reconstruction. The peer review is a separate historical nonauthor review. No peer current checker was replayed here: the all-graph conclusion rests on the written switching and parity proof, not an enlarged finite screen. The original normalized two-current comparison still has `G_xy^2`; TI1 is not a lower bound on the critical-scale mass of a positive current event.

## 2. A rooted fourth response is monotone in its incident bond

Let `x != y` be vertices of a finite zero-field ferromagnet. Hold all couplings except `J_xy` fixed. All couplings, including the varying one, remain nonnegative and finite. Choose three fixed finite nonnegative spin sums `M_1,M_2,M_3`, allowing repeated or overlapping sources. Define

\[
\begin{aligned}
g&=\langle\sigma_x\sigma_y\rangle,\qquad
q_z=-\kappa_4(\sigma_z,M_1,M_2,M_3),\\
h_{z,i}&=\langle\sigma_zM_i\rangle,\qquad
V_{jk}=\langle M_jM_k\rangle,\\
E_{jk}&=\operatorname{Cov}(\sigma_x\sigma_y,M_jM_k)
      =\partial_{J_{xy}}V_{jk}.
\end{aligned}
\tag{TI3}
\]

All `h` and `E` are nonnegative by GKS and positive source contraction. Let `sum_cyc` denote `(i,j,k)=(1,2,3),(2,1,3),(3,1,2)`. Moment differentiation gives the exact identities

\[
\partial_{J_{xy}}h_{x,i}=h_{y,i}-g h_{x,i},\qquad
\partial_{J_{xy}}\langle\sigma_xM_1M_2M_3\rangle
=\langle\sigma_yM_1M_2M_3\rangle
-g\langle\sigma_xM_1M_2M_3\rangle.
\]

Differentiating `q_x=sum_cyc h_x,i V_jk-<sigma_x M_1M_2M_3>` therefore proves

\[
\boxed{
\partial_{J_{xy}}q_x
 =q_y-gq_x+\sum_{\rm cyc}h_{x,i}E_{jk}
 \ge\sum_{\rm cyc}h_{x,i}E_{jk}\ge0.
}
\tag{TI4}
\]

The first inequality is precisely the newly adopted all-graph transport TI1, contracted against the three nonnegative sources. This is a monotonicity theorem for a **rooted fourth response when the changed bond is incident to that root**. It does not use CJN general coupling monotonicity; no audit of that full theorem is claimed here. The formula with `x,y` exchanged is also valid.

For one source `M=M_1=M_2=M_3`, put

\[
V=\langle M^2\rangle,\quad h_z=\langle\sigma_zM\rangle,
\quad q_z=-\kappa_4(\sigma_z,M,M,M),
\quad E=\partial_{J_{xy}}V.
\]

Then

\[
\boxed{\partial_{J_{xy}}q_x=q_y-gq_x+3h_x E\ge3h_x E.}
\tag{TI5}
\]

In particular every finite increase of incident couplings raises `q_x`. If several edges incident to `x` are changed along a differentiable coordinatewise increasing path, summing TI4 with their nonnegative velocities proves the same monotonicity and its integrated lower-response inequality. This statement keeps `x` fixed; derivatives of `q_z` at an edge not incident to `z` are not covered.

### Odd product version

For any fixed odd occurrence list `P`, put

\[
D_x=\sum_i G_{x p_i}\,g(P\setminus i)-g(xP).
\]

The same differentiation gives

\[
\partial_{J_{xy}}D_x
=D_y-gD_x
+\sum_iG_{x p_i}
  \operatorname{Cov}(\sigma_x\sigma_y,\sigma_{P\setminus i})
\ge0.
\tag{TI6}
\]

TC1 and GKS supply the signs. Every physical occurrence is retained in the sum. For more than three ports this is the specified singleton–product defect, not the fully connected cumulant of the whole list.

## 3. The whole single-bond response is an exact positive mixture

Start from a lower coupling on `xy`, increase that coupling by `K>=0`, and write `t=tanh K`, `Z=1+t g`. Primes denote the upper-coupling state. The exact density is `(1+t sigma_x sigma_y)/Z`. Thus

\[
h'_{x,i}=\frac{h_{x,i}+t h_{y,i}}Z,
\quad
V'_{jk}-V_{jk}=\frac{t E_{jk}}Z,
\]

and the three-source rooted defect obeys

\[
\boxed{
q'_x=\frac{q_x+tq_y}Z
 +\sum_{\rm cyc}h'_{x,i}(V'_{jk}-V_{jk}).
}
\tag{TI7}
\]

This follows directly by reweighting its single third-moment term and its three products of first and second moments. It includes arbitrary marked coincidences. As a check, subtract `q_x` from TI7: its first contribution is `t(q_y-gq_x)/Z`, so TI1 and GKS recover the finite monotonicity without differentiating a comparison inequality.

For the single positive source, suppose `h_x,h_y>0` and set `a_z=q_z/h_z`. Division in TI7 gives

\[
\boxed{
a'_x=
 \frac{h_x a_x+t h_y a_y}{h_x+t h_y}
 +3(V'-V),\qquad
a'_y=
 \frac{h_y a_y+t h_x a_x}{h_y+t h_x}
 +3(V'-V).
}
\tag{TI8}
\]

The first term is an actual convex combination with positive deterministic weights from the lower model. Consequently

\[
\begin{aligned}
\min(a_x,a_y)+3(V'-V)
 &\le \min(a'_x,a'_y),\\
\max(a'_x,a'_y)
 &\le\max(a_x,a_y)+3(V'-V).
\end{aligned}
\tag{TI9}
\]

The difference has the exact contraction

\[
a'_x-a'_y
=\frac{(1-t^2)h_xh_y}
        {(h_x+t h_y)(h_y+t h_x)}(a_x-a_y).
\tag{TI10}
\]

This contraction concerns two rooted ratios along one local coupling path with a fixed source. It is not contraction of the field when its physical observation scale changes. Infinitesimally,

\[
\partial_{J_{xy}}a_x
=\frac{h_y}{h_x}(a_y-a_x)+3\partial_{J_{xy}}V,
\quad
\partial_{J_{xy}}a_y
=\frac{h_x}{h_y}(a_x-a_y)+3\partial_{J_{xy}}V.
\tag{TI11}
\]

If either lower-model `h` vanishes, TI7 remains the appropriate denominator-free identity. For positive source coefficients on every vertex of a finite connected graph, and for the Gaussian lattice source below, both are strictly positive throughout the path.

## 4. A local deletion bound and its exact attribution

In the upper model let the complete current interaction on `xy` be `J>0`, and put

\[
t_e=\tanh J,\qquad
c_e=\frac{t_e}{1-t_e g_e},\qquad
\Delta_eV_{jk}=V_{jk}-V_{jk}^{\setminus e}.
\]

The superscript means deletion of that one interaction, retaining the vertices, source coefficients, and all other couplings. Reweighting by `(1-t_e sigma_x sigma_y)/(1-t_e g_e)` gives exactly

\[
\Delta_eV_{jk}=c_e E_{jk}.
\tag{TI12}
\]

Combining ER3 for the reverse edge update with TI1 in the deleted model gives, in the upper model,

\[
q_y-gq_x\ge c_e\sum_{\rm cyc}
(h_{y,i}-g h_{x,i})E_{jk}.
\tag{TI13}
\]

Add `g` times its reverse-root version and divide by `1-g^2>0`. This yields the stronger endpointwise statement

\[
\boxed{
q_x\ge\sum_{\rm cyc}h_{x,i}\Delta_eV_{jk},\qquad
q_y\ge\sum_{\rm cyc}h_{y,i}\Delta_eV_{jk}.
}
\tag{TI14}
\]

For a single source it reads

\[
\boxed{3h_x\Delta_eV\le q_x,\qquad
       3h_y\Delta_eV\le q_y.}
\tag{TI15}
\]

There is an important simplification of its dependence: TI14–TI15 can also be proved by applying TI7 from the deleted graph to the full graph and retaining only its second, nonnegative term. The deleted-model rooted defects are nonnegative by the ordinary zero-field Lebowitz inequality and positive source contraction. Thus **these endpointwise deletion bounds do not require the newly adopted Harnack theorem**. TI4–TI6, which control the derivative of the raw rooted defect, do use Harnack. This distinction prevents the elementary deletion bound from being advertised as a critical estimate obtained only by the new three-current theorem.

The root investigator and `audit_scale` arrived in parallel at TI13; `audit_scale` then derived TI14–TI15 and this shorter proof. Those activities are co-development, not an independent review of the new result.

## 5. A genuine weighted thermal budget in the original measure

Fix a nonzero finite nonnegative source `M=sum_x w_x sigma_x`, and define

\[
\mathcal Q=-\kappa_4(M,M,M,M)=\sum_x w_xq_x,\qquad
\delta=\mathcal Q/(2V^2).
\tag{TI16}
\]

This is the unit's existing deficit convention, `0<=delta<=1`.

For each incidence `x in e`, choose a nonnegative deterministic allocation `b_{x,e}` satisfying `sum_{e contains x} b_{x,e}<=w_x`. Applying TI15 and summing gives

\[
\boxed{
\sum_{e=xy}(b_{x,e}h_x+b_{y,e}h_y)\Delta_eV
\le\frac{\mathcal Q}{3}.
}
\tag{TI17}
\]

Every deletion loss is computed from the **same unchanged upper model**. No successive-deletion law or source reweighting is implicit in this sum. For a graph of degree at most `d`, the allocation `b_{x,e}=w_x/d` gives

\[
\boxed{
\sum_{e=xy}(w_xh_x+w_yh_y)\Delta_eV
\le\frac d3\mathcal Q.
}
\tag{TI18}
\]

At the critical cubic state, `d=6` and `g_e` is the nearest-neighbor correlation. With `c_beta=tanh(beta_c)/(1-tanh(beta_c)g_e)>0`,

\[
\boxed{
c_\beta\sum_{e=xy}(w_xh_x+w_yh_y)
 \partial_{J_e}V\le2\mathcal Q.
}
\tag{TI19}
\]

An exact derivative form uses the probability weights `rho_x=w_xh_x/V`, whose sum is one. For the fixed coefficient array `rho` evaluated in the original state,

\[
\left.\frac d{ds}\log V\big(J_e+s c_\beta(\rho_x+\rho_y)\big)
\right|_{s=0}
\le4\delta.
\tag{TI20}
\]

This is a derivative at a specified native coupling configuration. It is not an autonomous flow inequality with an unchanged `rho` at later times. It is linear in the standardized fourth deficit, and it keeps the actual magnetic source and actual local energy insertion.

### What its scaling budget does and does not provide

If a source and its covariance profile are roughly constant on a bulk region of diameter `L`, then `rho_x` there is of order `L^-3`. In that regime TI20 controls a perturbation with volume-normalized local coefficients. It does not establish a thermal window of inverse susceptibility order. In particular, simply discarding the spatial weights can introduce the volume factor `L^3`, and does not improve an existing susceptibility-scale stability theorem.

The estimate therefore supplies a precise native obstruction to simultaneously having a small fourth deficit and a large **weighted** one-bond response. A nonvanishing lower bound on that weighted response, or a new way to accumulate it across physical scales without paying a volume loss, is not proved here. No positive Binder amplitude follows from the inequality alone.

## 6. Critical-state passage and source quantifiers

For a fixed finite source and finitely many changed edges, TI1 and TI3–TI20 involve finitely many spin moments or their explicit bounded-density reweightings. They pass through genuine free-box exhaustion to the prescribed critical state. The resulting locally perturbed measure is exactly the measure with density `(1+t sigma_x sigma_y)/(1+t g)` relative to that free critical state. Nothing is asserted about the thermodynamic derivative of an infinite partition function.

At every fixed real `R>0`, the complete source

\[
M_R=\sum_{z\in\mathbb Z^3}e^{-|z|^2/(2R^2)}\sigma_z
\tag{TI21}
\]

is bounded by its deterministic summable coefficient norm. Finite source truncation passes every displayed fixed-order moment identity and inequality at fixed `R`. The same holds for any nonnegative sampled Schwartz source. For the Gaussian source, `w_x>0` and `h_x>=w_x>0` at every site, including the single-bond-deleted state, so the ratios in TI8–TI11 are well defined.

For TI17–TI19 on infinitely many edges, first retain a finite edge set. All its summands are nonnegative. Increasing the edge set and applying monotone convergence gives the full budget; the right side is finite at fixed `R`. TI20 can either be read as this absolutely convergent directional derivative, or obtained from finite perturbations followed by the same limit. The perturbing coefficients are summable: `sum_x rho_x=1` and degree is six. Bounded-density differentiation is consequently legitimate.

The inequalities hold at every fixed real `R`; their constants depend only on the stated coupling and degree when displayed as `c_beta` and `d`. They do not state convergence as `R` tends to infinity. In particular, the complete original Gaussian source has not been replaced by a compact source without paying its tail.

## 7. Relation to existing thermal work and remaining proof gate

The plain unit's [current Hessian proof](../../critical-3d-ising-conformal-limit/work/current-hessian-bound.md), Git blob `1f532fed21c335683b4dd328e2196a79e020b79b`, was read completely. It controls the **second coupling derivative of a two-point function** by eight positive chains and supplies a weighted thermal Hessian estimate. Its proof, scope and source correction remain distinct from the incident-root fourth-response monotonicity here.

The peer [finite-bond ledger](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/finite-bond-ledger.md), Git blob `c83eabbb55f5c54adfbcf1ae900d1cbccb133cfe`, was read completely as a bounded source check. Its one-bond variance resummation already contains the scalar identity TI12. Its further square budget for the **unrooted** raw fourth defect explicitly attributes a nonnegative initial slope to CJN coupling monotonicity. The present manuscript does not use that general monotonicity input and does not claim to audit its full theorem or the full descendant proof behind the brief ledger.

TI5 does not repair that general claim. In the derivative of `mathcal Q=sum_z w_zq_z` with respect to `J_xy`, most roots `z` are not endpoints of `xy`; TI5 gives no sign for those terms. A coordinatewise monotonicity or telescoping square budget for the whole unrooted fourth defect would require a separate proof. Source normalization can also change with the coupling, so monotonicity of `q_x` is not monotonicity of its standardized counterpart.

The useful next task is to estimate the spatial distribution of the nonnegative magnetic–thermal response appearing in TI17–TI20, or the original current event in TC16, at the actual critical scales. The complete target still needs fixed pure-power amplitude, full real-mesh law uniqueness, a non-Gaussian witness and special conformal covariance. The former finite corner sign is resolved; these critical estimates remain unresolved.

## 8. Verification boundary

The complete peer proof and its review, and the complete local batch-18 and batch-19 manuscripts, were read. The TC restricted switch, component source accounting, three-current gluing, finite sign projection and pendant transfer were reconstructed independently of the peer checker. No enlarged parity-corner enumeration was performed.

TI3–TI20 are explicit differentiations, one-bond reweightings, positive contractions and finite sums. They are author-derived in this manuscript. The equality between the source-Harnack definitions and the eight-term numerator was checked algebraically. A separate nonauthor review of these new implications remains required before labeling them independently reviewed; the old TC review does not cover them.

The new, small [response checker](../check/transport_intake_batch20.py) independently enumerates all spin configurations of six specified graphs with 2–5 vertices, using exact rational weights `prod_e(1+t_e sigma_x sigma_y)`. Its [recorded result](../check/transport_intake_batch20_result.json) is `PASS`: 368 three-source finite-update identities TI7, 84 quotient contractions TI10 (46 with nonzero initial quotient difference), 184 exact deleted-remainder identities and strengthened inequalities TI13, and 12 cases each of the nonuniform incidence budget TI17 and degree budget TI18. The source cases include rational nonuniform coefficients, three overlapping sources, repeated endpoint ports, deleted bridges and an isolated source with zero `h`; the latter uses the denominator-free formula. TI4 and TI12–TI16 are also checked within the same fixtures. The checker is separate from the symbolic reweighting derivation, but is author-written and supplies finite regression evidence only. It proves no critical estimate and replaces no all-graph proof.

Reproduction from this unit: `uv run python check/transport_intake_batch20.py --output check/transport_intake_batch20_result.json`.
