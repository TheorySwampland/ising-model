# Independent review of vacuum-cycle localization, the reflected single-current rate, and the residual total-source covariance

Research date: 2026-10-06 UTC. Reviewer: radial_batch16, independent unit 3.3.2. Source checkpoint ddff5bbf64b1068af6b1abfe727342a64bf02927, own preceding publication bfe620bfd789c0d0b9aac7b5f316db4e8df96658. The reviewed scratch manuscript is batch16-interaction-vacuum-cycle-localization.md, read in full first at the initial freeze and then at the quantitative freeze through VC37 and all prose. The final reviewed manuscript has 35,645 bytes, SHA256 8f0cf5bdc82ba15d27097616687cead724edc842003abceab3cac92446c851e6, and Git blob db30373b1107928d624d7b70b5629c9b4543fd92. The relative-deletion manuscript batch16-amplitude-relative-deletion-potential.md was also read completely, but its companion whole-history theorem is not a premise of this review.

## 1. Verdict

The finite cycle-space kernel, the exact local total variation, the escaping-original-vacuum witness, and the complete source sum in VC6–VC24 are valid. Their composition preserves the entire original integer total and source record. It closes a quantitative conditional-color localization term with its original native coefficient.

A freshly checked published reflected-current identity supplies a rate stronger than the qualitative tail used in the initial manuscript. In the prescribed homogeneous critical free model in dimension three,

\[
\mu_0\!\left(0\longleftrightarrow\partial\Lambda_r
\text{ in the positive support of one current}\right)
\le 6G(2r e_1)\le C/r.
\tag{VR1}
\]

The odd support is a subset of the positive support. Therefore the fixed-template localization error is absolutely integrable on logarithmic scale for every power radius. The quantitative freeze now implements this deduction, replacing the initial missing-moment statement. Its complete finite reflection involution in VC33–VC35 is valid; it actually gives equality in the finite folded event, though an upper bound is enough here.

The surviving radial covariance depends only on the unchanged total-source base record. The conditional-color replacement leaves that covariance exactly invariant. The new rate does not by itself bound the signed primitive in RP22. Section 6 gives this limitation as an exact measure identity.

## 2. Conditional count law and the exact finite-dimensional comparison

Fix one finite graph, one full occurrence list P, its selected index I, and the actual integer total T=n_0+n_1 of the original vacuum and sourced colors. Every source weight and the factor c_I(T)-2 are functions of this fixed base. Cancellation of those factors gives the vacuum split density

\[
\Pr(n_0=h\mid P,I,T)
\propto \prod_e\binom{T_e}{h_e}\mathbf1_{\{\partial h=\varnothing\}}.
\tag{VR2}
\]

For each positive physical edge count q, the sums of the even and odd binomial coefficients both equal 2^{q-1}. Pushing (VR2) to edge parity therefore gives a uniform element of the simple positive support's cycle space. This argument is on physical edges; it does not confuse a pair of parallel strands with a simple-graph cycle.

Conditioned on that parity, the integer counts are independent and have exactly the kernels in VC9. Projection of a uniform finite vector space to local edges is uniform on its image. If the restricted total uses a vertex window containing all template endpoints, its projected cycle space is a subspace of the full image. Write their dimension difference as d. The two local count kernels have equal conditional count laws on every common parity class, with disjoint supports for different parity classes. Consequently

\[
\|K_\infty-K_R\|_{\mathrm{TV}}=1-2^{-d},
\qquad
\operatorname{KL}(K_R\Vert K_\infty)=d\log2.
\tag{VR3}
\]

This verifies the count-level, rather than parity-only, conclusion. Absent local edges are fixed at count zero in both laws.

If a sampled vacuum parity restriction does not belong to the restricted cycle image, at least one vacuum odd component meeting an odd template edge must leave the window. Otherwise the union of those components is an even subgraph entirely in the restricted support and realizes that very restriction. Thus

\[
1-2^{-d}
\le \Pr(\mathcal A_{E_*,R}(n_0)\mid P,I,T).
\tag{VR4}
\]

This uses the original vacuum color. No new independent current has been added. The escape event is measurable from the parity edges up to the first exit of the window.

## 3. Complete selected weights and the cancellation at fourth order

The original selected coefficient at list length m and selected index I is proportional to

\[
\frac{z^m}{m!}\prod_j f(p_j)\,g_{A(P)}\,(c_I-2),
\]

with denominator W_f=M_fD_f. Retain every occurrence, including coincident sites. Component parity implies c_I is even and c_I\ge2; the selected weight vanishes at m=2. On m\ge4,

\[
0\le c_I-2\le m-2,\qquad
\sum_I(c_I-2)\le m(m-2).
\]

Apply this pointwise bound before using independence of the two currents in the unselected, fixed-list law. The odd-arm event then reads only the vacuum factor, whose infinite-volume probability is independent of the selected root by stationarity. This is the justified location of independence; the selected vacuum marginal itself is biased.

Since D_f/W_f=1/M_f, the resulting complete sum is

\[
D_f E_{\mathscr R}\delta_R
\le
\frac{\eta_{E_*}(R)}{M_f}
\sum_{\substack{m\ge4\\m\ {\rm even}}}
\frac{z^m}{m!}m(m-2)\langle Y_f^m\rangle.
\tag{VR5}
\]

The pairing bound with occurrence indices yields, for x=z^2v_f/2,

\[
\sum_{j\ge2}(2j)(2j-2)\frac{x^j}{j!}
=4x^2e^x.
\]

Hence the exact stated upper bound is

\[
D_f E_{\mathscr R}\delta_R
\le
\eta_{E_*}(R)\frac{z^4v_f^2e^{z^2v_f/2}}{M_f}.
\tag{VR6}
\]

There is no inverse Binder or inverse surplus in this inequality. The powers of z, the variance, and the occurrence factorials are correct.

The Gaussian radial extension is also valid. Multiplication by e^{\theta m+Q_N(P)/4} broadens f_N to the source g_N of width \sqrt2N while leaving the original denominator M_N(z). Poisson summation with every alias retained yields V_{\lambda N}\le\lambda^6V_N for \lambda\ge1 and 0\le k_N\le3. Thus v_{g_N}\le8, and the broad source has a uniform complete pairing majorant. In particular

\[
D_N E_{\mathscr R_{N,z}}
\!\left[(1+|a_N(p_I)|)\delta_R(T)\right]
\le C_Z z^4\eta_{E_*}(R).
\tag{VR7}
\]

The same reasoning covers fixed powers of the source order. It does not condition on a good event or replace its probability by one.

For an arbitrary bounded original-total/source test J and bounded local color test F, disintegration gives the claimed joint comparison. Both laws use exactly the same base measure on (P,I,T). The factor 2\|F\|_\infty\|J\|_\infty is correct with TV defined as half the l1 distance; centering J costs at most a further factor two.

## 4. Reflected-current input and the ordinary arm inclusion

The primary source is Duminil-Copin–Panis, New lower bounds for the (near) critical Ising and phi4 models' two-point functions, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), section 2.2, Lemma 2.3 and the proof of Lemma 2.4, equations (2.12)–(2.14). The definitions in section 2.1, the complete elementary switching proof, the folded multigraph construction, and the full Lemma 2.3 proof were freshly read.

For the plane x_i=r, let \mathcal M_r be the union of the left current and the reflected right current. In a finite free domain symmetric about the plane, the reflected switching identity with empty initial source gives

\[
Z_\varnothing[0\leftrightarrow \{x_i=r\}\text{ in }\mathcal M_r]
=
Z_{\{0,2re_i\}}[0\leftrightarrow \{x_i=r\}\text{ in }\mathcal M_r]
\le Z_{\{0,2re_i\}}.
\tag{VR8}
\]

The proof switches a deterministically selected path in the fixed folded multigraph; reflection preserves weights. The domain and couplings meet the reflection assumptions. Dividing and using the monotonicity of finite-volume spin correlations bounds this folded event by G(2re_i).

To pass from that published folded estimate to the actual ordinary single-current arm, use first entry. An ordinary positive path from 0 to \partial\Lambda_r first reaches one of the six faces. Until that first contact with its chosen face plane, every path edge belongs to the corresponding left current, including the final edge incident to the plane. The path is therefore a path in that folded multigraph. The ordinary face-first-entry event is contained in the corresponding folded event.

Take reflection-symmetric free-box exhaustion for each face separately. The ordinary cube-first-entry event is a finite cylinder event, so it passes directly at fixed r. There is no need to claim continuity of unrestricted folded connectivity in the weak limit. A union bound over the six faces and cubic symmetry give the first inequality of (VR1). The retained native spatial infrared estimate gives its second inequality.

The estimate concerns a single original vacuum current at beta_c. It is not a theorem about a two-current arm, and it uses no dimension-greater-than-four hypothesis. Positive-support arm bounds automatically dominate the odd-support arm needed in (VR4). It also shows directly that this fixed single-current component has a finite logarithmic radius moment.

For a finite edge template with endpoints in \Lambda_s, choose one endpoint of each edge. Escape beyond \Lambda_R gives a positive-support arm from that endpoint of radius at least R-s, with integer floors handled by reducing the radius by one. Thus, for R>s+2,

\[
\eta_{E_*}(R)\le
\min\!\left\{1,\frac{C|E_*|}{R-s-1}\right\}.
\tag{VR9}
\]

This establishes the explicit cardinality dependence that a growing template requires.

## 5. Integrable localization and the remaining selected normalizer

For a fixed template, (VR7) and (VR9) yield

\[
D_N E_{\mathscr R_{N,z}}
\!\left[(1+|a_N(p_I)|)\delta_R(T)\right]
\le C_{Z,E_*}z^4/R.
\tag{VR10}
\]

Setting R=N^\alpha for any \alpha>0 makes the right side integrable against dN/N. More generally, if the local template is all edges of a radius-s cube, its size is O(s^3), and

\[
D_N E[(1+|a_N|)\delta_R]\le C_Zz^4s^3/(R-s-1).
\tag{VR11}
\]

For s=N^\gamma and R=N^\alpha with 0<3\gamma<\alpha, this is O(z^4N^{3\gamma-\alpha}), hence logarithmically integrable. Such radii can both be submacroscopic by taking \alpha<1. This is a quantitative improvement over a merely fixed-template qualitative limit.

The prefactor D_N is still meaningful. Equation (VR10) alone is not an unweighted TV estimate uniform over all N if D_N tends to zero. A limited extra deduction uses the already retained scalar Lee–Yang product, without assuming a positive limiting Binder defect. Write

\[
M_N(z)=e^{g_Nz^2/2}\prod_j(1+p_{j,N}z^2/2),
\quad g_N+\sum_jp_{j,N}=1,
\quad B_N=3\sum_jp_{j,N}^2.
\]

For real z\ne0,

\[
D_N(z)
=\frac{z^4}{2}\sum_j\frac{p_{j,N}^2}{1+p_{j,N}z^2/2}
\ge \frac{z^4B_N}{6(1+Z^2/2)}
\quad(0<|z|\le Z).
\tag{VR12}
\]

Consequently the stronger but more costly unweighted consequence for a fixed template is

\[
E_{\mathscr R_{N,z}}\delta_R
\le C_Z\min\{1,(B_NR)^{-1}\}.
\tag{VR13}
\]

Using the retained native lower estimate N^{3/4}\log(2+N)B_N\to\infty, a power R=N^\alpha with \alpha>3/4 makes this unweighted bound logarithmically integrable. This deduction is not needed to control a native flow term which already carries D_N. For a growing cube template it requires \alpha>3\gamma+3/4 under the same available lower bound.

The denominator issue is therefore quantifiable. Neither (VR12) nor (VR13) proves B_N bounded away from zero, and neither estimates the total-source covariance below.

## 6. Exact invariance of the present radial residual under recoloring

This is a measure-theoretic scope check specific to the actual current flow, not a general warning about mixing.

Let \mathcal B=(P,I,T) be the base record of the original surplus law. The original local-color extension and its localized extension have forms

\[
d\mathfrak Q(\mathcal B,h)=d\mathscr R^{\rm tot}(\mathcal B)K_{\infty,T}(dh),
\qquad
d\mathfrak Q_R(\mathcal B,h)=d\mathscr R^{\rm tot}(\mathcal B)K_{R,T}(dh).
\tag{VR14}
\]

For every integrable function A(\mathcal B),

\[
E_{\mathfrak Q}A=E_{\mathfrak Q_R}A
=E_{\mathscr R^{\rm tot}}A.
\tag{VR15}
\]

For every two such functions with integrable product, their covariance is likewise unchanged. This is exact because both kernels have mass one; there is no localization error.

The native selected radial observable a_N(p_I)1_{\mathsf F_{I,d}} is a function of P,I alone. It is therefore unchanged in (VR15). After occurrence switching, the current exact flow is

\[
\partial_{\log N}\log M_N(z)
=-z^2\operatorname{Cov}_{\Pi_{N,z}}
\!\left(a_N(U),b_{U,s}\mathbf1_{\mathsf F_{U,d}}\right)
+\varepsilon_{N,z;s,d}.
\tag{VR16}
\]

Here the pair Palm base consists of its ordered pair, complete even spectator list, and actual two-current integer total. Both covariance factors are functions of this base. Any conditional-color replacement preserving that base leaves the covariance exactly invariant, just as in (VR15).

The pair Palm first current generally has two sources, so its conditional parity fiber is affine rather than the vacuum cycle space. Applying the vacuum-color estimate directly to that color would also violate its hypothesis. Returning to the original selected vacuum/sourced law through the proved occurrence identity is legitimate, but (VR15) then still applies.

Thus the new localization operation has no effect on the current residual in (VR16). It can control a genuine local-color/exterior error in an adjacent-root response decomposition. The surviving local-total/exterior term of that decomposition is a new function on \mathcal B and remains unestimated. The amplitude branch's revealed-backbone comparison concerns a different marginal: it omits the untested current field and is not itself a comparison of this total-source base.

In particular a successful next estimate must provide an actual signed response of the total-source measure to root displacement or dilation, or another identity expressing the primitive by a controlled quantity. The microscopic rate does not turn local slow variation into macroscopic constancy. This identifies precisely which part of the earlier gap is now closed and which part is unchanged.

## 7. Finite-source passage and reading scope

The finite kernel calculation is passed to the prescribed critical free state with N,z,R and the finite source cutoff held fixed. At one fixed occurrence list, finite components meeting the template have countable finite component records with zero crossing counts. The adopted critical fixed-finite-source no-infinite-path input gives total limiting mass one on those records. Finite-family truncation therefore passes the full projected cycle image and its bounded tests. Start with cylinder tests of the exterior total; equality of finite measures and the monotone-class theorem extend the result to all bounded original-total tests.

Only then sum the complete Taylor series and remove the spatial source cutoff. The pairing and broadened-Gaussian majorants in section 3 control all signs, radial weights, and source-order powers. The vacuum arm event is a finite parity cylinder at fixed R, and stationarity is used after the limiting vacuum law is obtained. No result uniform in a growing source cardinality is assumed.

Fresh complete reads for this review: both interaction freezes, with the final one through VC37 and all prose; the relative-deletion manuscript through RD21 and all prose; the own pair-palm-signed-flow.md through RP22 and all prose; and the own lee-yang-coordinates.md. The primary Aizenman–Duminil-Copin [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), section 3.1 and section 3.2 through (3.14), including footnote 3, were freshly read. The deep critical-continuity theorem cited there remains an adopted published input, not a theorem reproved here.

The complete relevant reflected-current proof is specified in section 4. The native Binder lower bound and its reviews were freshly read for the Gaussian-convolution companion; their primary deep inputs retain the scopes recorded in that proof's source ledger. The source identities and current-domain assumptions are unchanged.

The finding in section 4 was suggested by root's direct source search, then reconstructed independently by the radial branch. The cycle-space localization mechanism belongs to the interaction branch. Equations (VR12)–(VR13) are a further scalar normalization deduction, and (VR14)–(VR16) record the exact scope of applying localization to the current radial residual. No simulation, mathematical executable, current truncation, or enumeration was used. Hashing is source metadata only.
