# Independent review of the usable-contact mass manuscript

Unit: Ising 3.3.9. Batch 07. Date: 2026-10-09 UTC.
Reviewer: cycle_remainder. Author: complement_mass.

## Verdict and frozen object

**PASS for CM1--CM31 with their stated finite, all-real-scale,
deep-free-outer-graph hypotheses. No mathematical correction is required.**
The lower bounds concern a smaller usable contact subset under the
unchanged original current law. The manuscript correctly leaves the
actual different-cluster mass-retention and multiplicity inputs unproved,
and does not infer a positive original fourth amplitude from capacity.

The complete [channel-mass.md](../work/channel-mass.md), including its
source record and failure discussion, was read in two consecutive
untruncated sections. Its identity was checked:

| Item | Frozen value |
|---|---|
| UTF-8 bytes | 26,193 |
| Literal LF | 628 |
| SHA-256 | 58a4c2442f5446f3da1f8d3355f727e3da52ecb614a2c6566bf5772830a61712 |
| Git blob SHA | e095be90defd1f7aad3915f9a533223cd11d6b45 |

The reviewer did not coauthor this manuscript or discuss its derivations
before receiving the completed frozen text. Root supplied a review brief
naming the packing/capacity, weighted mass inequality and finite
calibration. The reconstruction below comes from the complete text.
This review is independent of the author's own checks.

## 1. Original law, contact subset and inherited scales

The finite graph is a genuine induced nearest-neighbor subgraph of the
original cubic model, with every retained edge at the same \(\beta_c\).
The deep box has fixed ratio \(L_f\), chosen before any realization of
the current component. The source is one fixed nonzero nonnegative
\(f\in C_c^\infty\), sampled at all sufficiently large real \(N\);
\(n=\lceil N\rceil\). Both the source and the full-graph variance remain
the original ones.

The current law uses ordered marks
\(w_aw_bG_H(a,b)/V\), a sourced current and one independent vacuum,
and the complete component \(K\) of a retained physical mark. In
particular \(a=b\) is retained and has not been discarded. The contact
set is strictly smaller than \(K\): it also requires \(w_z>0\) and
both axis neighbors outside \(K\).

For its inherited lower bound, the reviewer read PC Sections 3--4
through PC19, including the full two-hole surgery and mark accounting.
Those already reviewed formulas indeed give, for all contacts in the
source cube,
\[
Q(z\in\mathcal C)\ge c_\beta(F_z-b_f)_+^2/V.
\]
The fixed deep box contains every required five-by-five-by-five local
cube. This remains valid near small positive values of \(f\); no positive
lower bound on \(w_z\) over its entire support is inserted.

The already reviewed PC14 upper count moments apply to the larger
source cube, so they apply to \(|\mathcal C|\) by inclusion. No subset
monotonicity is used for a lower bound. The CR3--CR4 finite interface
was read to check the same mark normalization in CM4. Its already
adopted two-point upper occupation estimate, including diagonal
arguments, is the one used throughout. DG Sections 1--2 through DG8
were also available from the reviewer's current work; no fresh review
of the entire primary ancestry is asserted.

The stated inputs
\(V\asymp_f N^3\chi_n\), \(W\asymp_f N^3\), \(F_*\le C_f\chi_n\)
and \(\chi_n\to\infty\) are used exactly as finite uniform estimates.
The new calculations use only fixed-factor susceptibility comparison,
not a postulated critical exponent.

## 2. Contact-measure mass and offered potential scale

For
\(\mu_K(z)=w_z\mathbf1_{\mathcal C}(z)/\chi_n\), the elementary
inequality
\((x-b)_+^2\ge x^2/2-b^2\) gives the first line of CM10.
Weighted Cauchy--Schwarz gives
\(\sum w_zF_z^2\ge V^2/W\). Thus the leading term is
\(c_\beta V/(2\chi_nW)\asymp_f1\), while the negative term is
\(c_\beta b_f^2W/(\chi_nV)=O_f(\chi_n^{-2})\).
This verifies both the sign and the power of the vanishing error.
Divergence of \(\chi_n\), with all-real uniform source estimates, is
sufficient for the positive first moment.

For the upper moments,
\[
E m_K\le\frac{\sum_z w_zF_z^2}{\chi_n V}
\le F_*/\chi_n.
\]
Using CM4 in the second moment gives
\[
E m_K^2
\le\frac{2}{\chi_n^2V}
 \sum_{z,t}w_zw_tG_H(z,t)F_zF_t
\le 2F_*^2/\chi_n^2.
\]
The source weights were not inserted into \(Q\); they are deterministic
coefficients of the measured contact mass. Paley--Zygmund therefore
produces a positive-probability event uniformly in \(N,H\), as stated.

For the offered full-graph potential sum \(\mathcal O\), neighboring
GKS gives
\(G_H(b,x)\ge G_H(b,z)G_H(z,x)\ge tG_H(z,x)\).
The same inequality with \(b,z\) exchanged gives
\(tF_z\le F_b\le t^{-1}F_z\), and likewise for \(c\).
These are correlations in the full graph. They are not conditioned on
\(K\), and are not claims about the actual complement.

Multiplying the contact lower probability by \(F_bF_c\) gives CM14.
Hölder applied to \(V=\sum w_zF_z\) gives
\[
\sum_{w_z>0}F_z^4
\ge V^4/(\sum w_z^{4/3})^3
\ge c_fN^3\chi_n^4.
\]
The corresponding second-power sum is at most \(C_fN^3\chi_n^2\).
After division by \(V\), the positive contribution is \(c_f\chi_n^3\)
and the negative one at most \(C_f\chi_n\). This proves the claimed
lower scale for large \(N\). The estimate
\(\mathcal O\le C_f\chi_n^2|\mathcal C|\), together with the inherited
count upper moments, gives \(E\mathcal O^2\le C_f\chi_n^6\).
Jensen supplies the matching second-moment lower bound and
Paley--Zygmund supplies the probability statement. CM13's three
quantifiers and powers are correct.

## 3. Packing and its simultaneous radius statement

CM15 follows from the same two-point occupation estimate after restricting
the double sum to distance at most \(2r\):
\[
E L_r\le
\frac{2F_*^2}{\chi_n^2V}
 \sum_{\lVert z-t\rVert_\infty\le2r}w_zw_tG_H(z,t)
\le C_f\chi_{2r}/\chi_n
\le C_f\chi_r/\chi_n.
\]
The finite outer graph is not presumed translation invariant:
\(G_H\le G_\infty\) is used before summing the translation-invariant
original-state kernel. The stated range through \(2n\) allows the
upper dyadic rounding used later.

The deterministic packing inequality has the correct direction.
A maximal \(r\)-separated subset covers the contact set by radius-\(r\)
balls. Its assigned groups have diameter at most \(2r\), so for their
masses \(v_j\),
\[
m_K^2\le\ell\sum_jv_j^2\le\ell L_r
\le\operatorname{Pack}_r(\mathcal C)L_r.
\]
The diagonal in \(L_r\) makes its denominator positive when \(m_K>0\).
Weights arbitrarily close to zero and ties in the greedy order cause
no problem.

Intersecting the positive mass event with the Markov energy event costs
at most \(p_f/2\), with no independence assumption. This proves CM17
for each deterministic radius, uniformly over all allowed \(r,N,H\).

For the simultaneous version, choosing the failure probability at
radius \(2^j\) proportional to \((j+1)^{-2}\) has finite total,
uniformly in the maximum \(j\). Its reciprocal gives the
\((j+1)^2\) energy cost. For arbitrary integer \(r\), upward rounding
has \(r\le2^j<2r\), including \(r=1\). Monotonicity of \(L_r\) and
fixed-ratio \(\chi\) comparison then give the displayed
\([1+\log(2+r)]^2\) loss. The manuscript properly distinguishes this
simultaneous event from the sharper one-radius statement and makes
no continuum dimension claim.

## 4. Capacities and the direction of prediction

On a finite graph with finite couplings, the spin law has full support.
Consequently its covariance matrix \(G_H\) is strictly positive definite:
a linear form vanishing on every spin configuration has all coefficients
zero. On \(w_z>0\), \(F_z\ge w_z>0\), so the second kernel in CM19
is a positive diagonal congruence of \(G_H\), times \(V>0\).
The energy denominators on the finite probability simplex are therefore
strictly positive. The empty-set convention is explicit.

Substitution of CM4 in the two contact energies gives respectively
\[
\frac{2}{\chi_n^2V}
 \sum w_zw_tG_H(z,t)^2F_zF_t
 \le C_f B_N^f/\chi_n
\]
and
\[
\frac2{\chi_n^2}\sum w_zw_tG_H(z,t)^2
 \le C_fN^3B_N^f/\chi_n^2.
\]
The cancellation in the second line uses the same original \(F,V\)
as the kernel definition, without a change of domain or source.
The radius \(\lceil2sN\rceil\) contains every displacement between
positive-source sites. The bubble is the actual original-state
\(G_\infty^2\) sum; no translation invariance is imposed on
\(H\setminus K\).

Two Markov budgets of at most \(p_f/4\), intersected with the mass event,
leave probability at least \(p_f/2\). Inserting
\(\nu=\mu_K/m_K\) into both infima gives the two capacity lower bounds
simultaneously. This is a lower bound for the smaller usable subset
itself, because its mass lower bound was established separately.

For CM23, the change of variables
\(\nu_z=b_zF_z/\sum_tb_tF_t\) is a bijection between nonnegative
nonzero coefficient rays on \(A\) and its probability simplex.
It gives the displayed Rayleigh quotient. With
\(L_b=\sum b_z\sigma_z\),
\[
\operatorname{Cov}(M_w,L_b)
=\operatorname{Cov}(E[M_w\mid\sigma_A],L_b).
\]
Covariance Cauchy--Schwarz bounds the quotient by
\(\operatorname{Var}(E[M_w\mid\sigma_A])/V\le1\).
For a random contact set, the manuscript explicitly fixes that set
before sampling a fresh original spin field. It does not confuse this
full-graph prediction quantity with a free-deletion variance loss.
The direction of the surviving conditional-variance subtraction is
preserved; capacity is not converted into a positive merger amplitude.

## 5. Exact complement exploration and saturated multiplicity

The complement law is drawn with fresh randomness conditionally on the
original \(K\). All source masses, clusters and multiplicities in
CM24--CM30 belong to that actual complement. There is no unconditional
product law between \(K\) and its random-complement FK field.

After revealing \(A=C(b)\) and its internal FK details, all edges
crossing its vertex boundary are closed. Finite FK weights factor into
the internal connected cluster weight, boundary-closure weight, and
the ordinary free FK weight on \(B\setminus A\). The cluster factor
for \(A\) is constant. Thus the remaining law is free and CM25 is an
identity:
\[
E[m_{C(b)}m_{C(c)}\mathbf1_{\{C(b)\ne C(c)\}}]
=E[m_A\mathbf1_{\{c\notin A\}}F_{B\setminus A,c}(u)].
\]
Free-domain monotonicity and \(Em_A=F_{B,b}(u)\) give CM24.
The conclusion is an upper bound. Zero source masses, isolated
vertices and disconnected complements are all covered.

The variables \(\mathcal A,\mathcal B,\mathcal S\) use unordered
distinct cluster pairs and retain every parallel contact label. Their
multiplicity \(n\) is an integer at least one on each retained pair.
Hence \(\overline{\mathcal B}\ge\overline{\mathcal A}\).
Applying CM24 contact by contact, then using full-graph GKS for the
restricted source, proves
\(\overline{\mathcal A}\le E_Q\mathcal O\).
There is no assertion that the latter paid scale is retained below.

For an independent Bernoulli sum with \(n\) terms,
Cauchy--Schwarz against its nonzero event gives
\[
1-(1-q)^n\ge\frac{nq}{1-q+nq}.
\]
Let the combined positive measure over configurations and cluster
pairs have weights \(m_Cm_Dn_{CD}\). Cauchy--Schwarz in this one
measure gives
\[
\overline{\mathcal S}\ge
q\frac{\overline{\mathcal A}^{\,2}}
{(1-q)\overline{\mathcal A}+q\overline{\mathcal B}}.
\]
The denominator is exactly the integral of
\(m_Cm_Dn[(1-q)+qn]\). This proves the claimed lower direction
without replacing a random reciprocal by a reciprocal mean.
The upper bound uses \(1-(1-q)^n\le nq\), and the PC16 score factor
is exactly \(2/V\). CM28, including the zero-over-zero convention,
is correct.

For \(\overline{\mathcal A}>0\), \(D=\overline{\mathcal B}/
\overline{\mathcal A}\ge1\). The denominator factor
\((1-q)+qD\le D\) yields the stated lower comparison, while the
upper one has no multiplicity attenuation. Using
\(E_Q\mathcal O\asymp\chi_n^3\) and \(V\asymp N^3\chi_n\)
then gives
\[
c_f\frac{\chi_n^2}{N^3}\frac{\varepsilon}{D}
\le E_Q\mathfrak M_H
\le C_f\frac{\chi_n^2}{N^3}\varepsilon.
\]
The parameters \(\varepsilon,D\) remain exact definitions with unpaid
lower-retention and upper-multiplicity estimates. If
\(\overline{\mathcal A}=0\), the score is zero and no spurious
multiplicity ratio is assigned.

The conditional obstruction at
\(\chi_n=o(N^{3/2})\) follows immediately from the upper bound and
\(\varepsilon\le1\). It applies only to this direct connection score.
It is not an upper bound on the full covariance response, the
multistep channel score, or the actual fourth deficit. No claim that
the original model satisfies that regime is made.

## 6. Six-vertex induced cubic calibration

The coordinates give precisely the two square cells sharing the edge
\(a-s\): the retained edges are \(a-b,a-c,a-s,b-d,d-s,s-e,e-c\).
Removing \(a\) leaves the genuine five-site path \(b-d-s-e-c\).
The extra \(a-s\) edge is correctly acknowledged; discarding it in a
weaker singleton-channel comparator does not change the actual
complement being used for the calculation.

Free FK on a finite tree has independent edge openings of probability
\(t=\tanh J\), obtained directly from its cluster-count factor.
The disjoint two-edge branches connect \(b,s\) and \(s,c\)
independently with probability \(g=t^2\).
Source-free internal sites carry no mass even when a branch is partly
open. The three source vertices have weights \(\epsilon,1,\epsilon\).

The endpoint potentials are
\(g+\epsilon(1+g^2)\), because the endpoint-to-middle correlation is
\(g\) and endpoint-to-endpoint correlation is \(g^2\).
For different clusters, both failed branches contribute
\((1-g)^2\epsilon^2\); exactly one successful branch contributes
\(2g(1-g)\epsilon(1+\epsilon)\). Both successful branches contribute
zero because the endpoint clusters coincide. Their sum is
\[
2g(1-g)\epsilon+(1-g^2)\epsilon^2,
\]
as in CM31. With fixed \(J>0\), the potential product tends to \(g^2>0\)
while this mass product tends to zero as \(\epsilon\downarrow0\).
The endpoint sources are strictly positive at every \(\epsilon>0\).
At zero, only one FK cluster can have positive mass and the source
magnetization is one spin with coupling-independent variance one.

This exactly refutes a source-uniform positive lower version of CM24
with constants depending only on the indicated finite couplings and
degree. It does not refute a growing-source statement averaged under
the original current law; the manuscript explicitly preserves that
distinction and makes no assertion that this deleted set is typical.

## 7. Scope and verification boundary

CM1--CM31 have been independently reconstructed at the level used in
the manuscript. The reviewer used the already reviewed own finite
occupation, contact, scale and deletion interfaces, and checked the
specific PC and CR passages described above. This is not a claim of
a new independent audit of every old primary source or all earlier
manuscripts.

The two peer bodies listed in the author's source record were not
freshly read by this reviewer. Their methods are credited, while the
CM estimates actually needed here have complete local derivations.
No peer Gaussian-source Riesz exponent, selected scale list, hidden-FK
inverse bound or unchecked full-record ancestor is a premise of this
review's PASS.

No mathematical program, simulation, numerical correlation estimate,
or old checker was run. Only frozen-object metadata was computed using
uv-managed Python. The new finite arithmetic and all inequality
directions were checked analytically. No source or author manuscript
was modified by the reviewer.

The manuscript supplies original-model spatial and capacity control of
the usable subset, the full-graph potential scale, and an exact
source-mass/multiplicity interface. Its actual positive merger
amplitude remains unproved, and the complete original non-Gaussian
conformal-limit problem remains open.

