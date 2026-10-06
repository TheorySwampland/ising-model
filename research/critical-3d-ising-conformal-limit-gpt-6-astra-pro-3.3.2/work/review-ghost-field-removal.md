# Finite removal of a summable positive field from a locally observed pair current

Research date: 2026-10-06 UTC. Independent derivation and audit by source_batch14, unit 3.3.2. This manuscript records the finite strand argument proposed by root during the full Taylor ghost-annulus investigation, its independent reconstruction, and the boundary refinement checked jointly with the radial branch. Every normalizer and every ghost-count occurrence is retained. The proof is independent of a presumed power law or regularity of a field-perturbed graph.

The finite result below is used by the separate full Taylor ghost-annulus proof. It compares complete integer counts on a finite ordinary edge window. It does not identify the entire exterior source record, establish joint inner/exterior mixing, or give the signed radial first-moment estimate.

## 1. Finite model, partitions and the precise conclusion

Let \(\Gamma=(V,E)\) be a finite connected graph with ferromagnetic ordinary edge couplings \(J_e>0\). Its current weights and raw source partitions are
\[
w(n)=\prod_{e\in E}\frac{J_e^{n_e}}{n_e!},
\qquad Z_A=\sum_{\partial n=A}w(n),\qquad
g_A=Z_A/Z_\varnothing .
\tag{FR1}
\]
Write \(G(a,b)=g_{\{a\}\triangle\{b\}}\), so \(G(a,a)=1\). All source sets in this note use symmetric difference. In particular \(A=\{x\}\triangle\{v\}\) is permitted to be empty when \(x=v\).

Fix \(f:V\to[0,\infty)\), \(z\ge0\), and put
\[
Y=\sum_{y\in V}f_y\sigma_y,\qquad
\ell_y=\sum_{p\in V}G(y,p)f_p .
\]
Add one ghost vertex \(g\notin V\) and an edge \(gy\) of coupling \(h_y=zf_y\) whenever \(h_y>0\). Edges with coupling zero may equivalently be included with their current count fixed to zero. Superscript \(h\) denotes the resulting graph and its current law. The underlying spin model on the augmented graph still has zero external field; fixing the ghost spin gives the usual positive field \(zf\) on \(V\).

Define the following expectations in the original ordinary zero-field spin law:
\[
M=\langle\cosh(zY)\rangle=\langle e^{zY}\rangle,\qquad
H_y=\langle\sigma_y\sinh(zY)\rangle,\qquad
C_{xv}=\langle\sigma_x\sigma_v\cosh(zY)\rangle.
\tag{FR2}
\]
Summation of the ghost counts, or direct summation of the ghost spin, gives the exact raw identities
\[
Z_\varnothing^h=MZ_\varnothing,\qquad
Z_A^h=C_{xv}Z_\varnothing,\qquad
Z_{\{y,g\}}^h=H_yZ_\varnothing.
\tag{FR3}
\]
There is no extra factor of two in (FR3): spin partition functions acquire that factor when the ghost spin is summed, but both raw current partitions already divide by their respective spin-space cardinalities.

For \(S\subset V\), let \(E(S)\) be its internal ordinary edges, and let
\[
\partial_{\rm in}S=\{y\in S:\text{ an ordinary edge joins }y
\text{ to }V\setminus S\}.
\]
Only ordinary edges are observed. The observation takes values in the full count space \(\mathbb N^{E(S)}\); counts are not reduced to parity or support. Write \(\mu_A\) and \(\mu_A^h\) for the normalized ordinary and augmented current laws.

**Theorem 1 (finite local field removal).** With the above conventions,
\[
\boxed{
\operatorname{TV}\bigl(\mu_A^h|_{E(S)},\mu_A|_{E(S)}\bigr)
\le z^2\left[
\frac{\ell_x\ell_v}{G(x,v)}
+\frac12\sum_{y\in\partial_{\rm in}S}\ell_y^2
+\sum_{y\in S}f_y\ell_y
\right].
}
\tag{FR4}
\]
Here TV is \(\sup_B|P(B)-Q(B)|=\tfrac12\|P-Q\|_1\). The same right side bounds the local two-color TV distance after tensoring both first-current laws with any common independent ordinary current law, in particular \(\mu_\varnothing\). Thus both observed integer count arrays are retained.

The theorem requires no variance normalization and no upper bound on the total field. The right side is allowed to exceed one. When \(z=0\) or \(f=0\), the two laws coincide and the conclusion is immediate.

A useful intermediate exact bound is
\[
\operatorname{TV}\bigl(\mu_A^h|_{E(S)},\mu_A|_{E(S)}\bigr)
\le 1-\alpha+\alpha\,\mu_\varnothing^h(C_g\cap S\ne\varnothing),
\qquad
\alpha=\frac{G(x,v)M}{C_{xv}}\le1,
\tag{FR5}
\]
where \(C_g\) is the complete positive-support component of the ghost in a single augmented sourceless current. Sections 2--5 prove (FR5) and the estimates that yield (FR4).

## 2. Exact ordinary switching with repeated occurrences

A finite even occurrence list is a list of vertices whose length is even; repeated positions are allowed. Its spin product depends on the parity set, but its occurrence counts use every index. For any even parity source set \(P\), standard two-current pair switching gives
\[
g_P\,Q^{P,\varnothing}(a\leftrightarrow b)
=G(a,b)\,g_{P\triangle\{a\}\triangle\{b\}} .
\tag{FR6}
\]
The connectivity is in the total support of the two currents. If \(a=b\), the event is automatic and both sides equal \(g_P\).

For completeness, (FR6) is a finite weighted bijection. Fix every total edge count, label its individual strands, and choose the first available path from \(a\) to \(b\) from that labelled total. On the connectivity event, flipping the colors on this path changes individual sources from \(P,\varnothing\) to \(P\triangle\{a\}\triangle\{b\},\{a,b\}\). On the latter side, the current with pair sources connects \(a\) and \(b\), so the total connectivity condition is automatic. The flip is its own inverse and preserves each total strand weight. Summing the resulting identity and dividing by \(Z_\varnothing^2\) gives (FR6).

Now let \(a,p_1,\ldots,p_m\) be an even occurrence list, with \(m\) odd. In a total current with this parity source set, the component of \(a\) contains an even number of list occurrences. As it contains the distinguished occurrence at \(a\), it contains at least one of the indexed \(p_i\), including when one of those indices is at \(a\) itself. Hence
\[
1\le\sum_{i=1}^m\mathbf1_{\{a\leftrightarrow p_i\}} .
\]
After multiplying by the source correlation and using (FR6), this gives the recursive marked pairing inequality
\[
g_{\{a\}\triangle P(\mathbf p)}
\le\sum_{i=1}^mG(a,p_i)\,
g_{P(\mathbf p)\triangle\{p_i\}} .
\tag{FR7}
\]
Deleting an occurrence at a repeated position is exactly the symmetric difference in (FR7). No distinct-site restriction is used.

Two consequences will be needed. First, summing (FR7) over the entire odd Taylor series gives
\[
z\ell_y\le H_y\le z\ell_y M.
\tag{FR8}
\]
The lower bound keeps only the linear term. In the upper bound, the selected index cancels \(m/m!\), and the unpaired even remainder is retained as the original \(M\), rather than replaced by a Gaussian upper bound.

Second, apply (FR7) to the occurrence list \(x,v,p_1,\ldots,p_m\), with \(m\) even. Separate the term that pairs \(x\) with \(v\), and apply (FR7) once more to the remainder of every other term. This gives
\[
0\le g_{A\triangle P(\mathbf p)}-G(x,v)g_{P(\mathbf p)}
\le\sum_{\substack{1\le i,j\le m\\i\ne j}}
G(x,p_i)G(v,p_j)\,
g_{P(\mathbf p)\triangle\{p_i\}\triangle\{p_j\}} .
\tag{FR9}
\]
The lower bound is GKS. The upper bound still uses every ordered pair of different indices even if their positions coincide. Summing with the coefficients \(z^m\prod f_{p_i}/m!\) yields
\[
0\le C_{xv}-G(x,v)M
\le z^2\ell_x\ell_v M .
\tag{FR10}
\]
Indeed the ordered-index factor is \(m(m-1)\), so the residual factorial is exactly \((m-2)!\). There is no extra factor \(1/2\), nor an omitted diagonal-position term.

Since \(C_{xv}\ge G(x,v)M>0\),
\[
0<\alpha\le1,\qquad
1-\alpha
=\frac{C_{xv}-G(x,v)M}{C_{xv}}
\le z^2\frac{\ell_x\ell_v}{G(x,v)} .
\tag{FR11}
\]
For \(x=v\), the difference on the left of (FR10) is zero; the displayed upper bound remains valid.

The same calculation also proves the ordinary uncentered field comparison
\[
G(x,v)\le G_h(x,v):=\frac{C_{xv}}M
\le G(x,v)+z^2\ell_x\ell_v .
\tag{FR12}
\]
No covariance domination theorem is needed for (FR10)--(FR12).

## 3. Canonical transfer of all ghost strands

Introduce two temporary product laws:
\[
P_{\rm in}=\mu_A^h\otimes\mu_\varnothing,
\qquad
P_{\rm out}=\mu_A\otimes\mu_\varnothing^h .
\tag{FR13}
\]
Their raw normalizing constants are
\[
\mathcal Z_{\rm in}=Z_A^h Z_\varnothing
=C_{xv}Z_\varnothing^2,\qquad
\mathcal Z_{\rm out}=Z_A Z_\varnothing^h
=G(x,v)MZ_\varnothing^2 .
\tag{FR14}
\]
Ordinary currents are viewed as augmented currents with all their ghost counts fixed to zero. Thus initially every ghost strand is in color one, and in the target law every ghost strand is in color two.

Fix a total edge-count array \(N=n_1+n_2\) on the augmented graph and label its strands by a predetermined order within each edge. Every assignment of colors to these strands has the common weight
\[
w^h(N)=\prod_{e\in E\cup E_g}\frac{(J_e^h)^{N_e}}{N_e!}.
\]
There are \(\binom{N_e}{n_{1,e}}\) assignments realizing given counts on an edge. Summing their common strand weights recovers exactly \(w^h(n_1)w^h(n_2)\). No probability-level binomial factor is suppressed.

Call this labelled total feasible if it contains a strand subset \(k\) with all three properties:
\[
\partial k=\varnothing,\qquad
k|_{E(S)}=0,\qquad
k\text{ contains every strand on every ghost edge}.
\tag{FR15}
\]
If feasible, choose the first such subset under a fixed ordering of finite strand subsets. This choice depends only on the labelled total \(N\), never on the colors. Denote feasibility by \(\mathcal F\).

Flip the color of every strand in the selected \(k\). The following checks are the whole content of the switch.

* The total array and all strand labels remain unchanged, so the selected subset remains the same on the return map.
* The source set of either individual color changes by \(\partial k=\varnothing\). Thus both individual source sets remain \(A,\varnothing\).
* Every ghost strand changes color. Therefore the restriction that all ghost counts are in color one is changed precisely into the restriction that all ghost counts are in color two, and conversely.
* No strand on an observed ordinary edge changes color. Both complete local integer count arrays on \(E(S)\) are identical before and after the map.
* The common strand weight is unchanged. The map is an involution between the restricted color-assignment fibers of (FR13).

The subset \(k\) need not be monochromatic. Eulerian parity is sufficient for preservation of each individual source set. Requiring that it contain only odd ghost edges would be insufficient: the argument explicitly transfers the entire integer count on every ghost edge, including every even multiplicity.

Let \(\mathcal O(n_1,n_2)\) be the ordered pair of ordinary count arrays on \(E(S)\). For every subset \(D\) of its countable observation space, the raw bijection and (FR14) give
\[
P_{\rm in}\{\mathcal O\in D,\mathcal F\}
=\alpha\,P_{\rm out}\{\mathcal O\in D,\mathcal F\}.
\tag{FR16}
\]
This is an equality of projected subprobability measures. Feasibility need not be measurable from the local observation.

Under \(P_{\rm out}\), the second current is sourceless on the augmented graph. Its entire component containing \(g\) is an Eulerian strand subset, contains all ghost strands, and contains no observed ordinary edge whenever that component avoids \(S\). It is therefore a feasible candidate in (FR15). The canonical subset may be different; its existence is all that is needed. Consequently
\[
P_{\rm out}(\mathcal F^c)
\le\mu_\varnothing^h(C_g\cap S\ne\varnothing).
\tag{FR17}
\]

Because \(\alpha\le1\), (FR16) is a common submeasure of the two projected product laws, with total mass at least
\[
\alpha\,[1-\mu_\varnothing^h(C_g\cap S\ne\varnothing)].
\]
Two probability measures with a common submeasure of mass \(b\) have TV distance at most \(1-b\). This proves the joint temporary-pair estimate with right side (FR5), and hence proves (FR5) after projection to the first color.

The auxiliary second color in (FR13) changes its law. The field-removal conclusion is obtained by projecting it out. If the desired observed law also includes an independent ordinary vacuum, tensor that same vacuum law with both projected first-current laws. Tensoring with a common independent probability measure preserves TV exactly. This justifies the two-color version of (FR4) without claiming that the temporary target vacuum in (FR13) was ordinary.

## 4. Exact even Taylor expansion and its complete occurrence identity

Expand \(\mu_\varnothing^h\) over all ghost counts. If the total number of ghost strands is \(m\), then \(m\) is even. An ordered list \(\mathbf p=(p_1,\ldots,p_m)\) of their ordinary endpoints has law
\[
\mathcal E_f^z(m,\mathbf p)
=\frac{z^m\prod_{i=1}^m f_{p_i}\,g_{P(\mathbf p)}}{m!\,M},
\qquad m\ge0\text{ even}.
\tag{FR18}
\]
Conditional on that list, the ordinary current has law \(\mu_{P(\mathbf p)}\). A ghost count array with endpoint multiplicities \(a_y\) has \(m!/\prod_y a_y!\) orderings; their total coefficient is \(\prod_y(zf_y)^{a_y}/a_y!\), exactly the raw ghost-edge current weight. Thus (FR18) retains all ghost strands, not merely the parity set. The term \(m=0\) remains present.

Add an independent ordinary vacuum current solely for an upper bound on ordinary connectivity. For a vertex \(y\), let
\[
K_y=\sum_{i=1}^m
\mathbf1_{\{y\leftrightarrow p_i\text{ in the two ordinary currents}\}}.
\]
At a fixed list, (FR6) gives
\[
g_{P(\mathbf p)}
Q^{P(\mathbf p),\varnothing}(y\leftrightarrow p_i)
=G(y,p_i)\,
g_{P(\mathbf p)\triangle\{y\}\triangle\{p_i\}}.
\tag{FR19}
\]
When \(p_i=y\), the identity still has both sides equal to \(g_{P(\mathbf p)}\). Sum over every index and all even lists. Selecting the index changes \(m!\) to \((m-1)!\); its endpoint sum supplies \(\ell_y\); the remaining odd series is exactly \(H_y\). Hence
\[
\boxed{
\mathbb E_{\mathcal E_f^z}K_y
=z\ell_y\,\frac{H_y}{M}
\le z^2\ell_y^2 .
}
\tag{FR20}
\]
The last inequality is (FR8). In particular, the denominator here is the even source partition \(M\), not an odd root partition.

If the original augmented sourceless ghost component reaches \(y\), then after deleting the ghost edges the ordinary component of \(y\) contains at least one ghost-endpoint occurrence. Every ordinary component has an even number of such occurrences: summing its ordinary source parity gives zero, while its source parity at each vertex is the incident ghost-count parity. Therefore it contains at least two occurrences. Adding the ordinary vacuum can merge components but preserves even total occurrence parity. It follows that
\[
\mu_\varnothing^h(g\leftrightarrow y)
\le \tfrac12\mathbb E_{\mathcal E_f^z}K_y
\le\tfrac12 z^2\ell_y^2 .
\tag{FR21}
\]
This implication does not require an uncancelled parity source at \(y\), or anywhere in the component. Two coincident ghost strands suffice and are counted.

Equation (FR20) is the complete even-source occupation identity already retained as TC19 in the own full Taylor local-current theorem. The derivation here repeats its finite proof because the ghost-component interpretation needs all occurrences, including those whose parity cancels.

## 5. The boundary improvement and the second ghost normalization

A path from \(g\) first entering \(S\) either uses an ordinary edge into \(\partial_{\rm in}S\), or uses a positive ghost edge \(gy\) with \(y\in S\). Consequently
\[
\begin{aligned}
\mu_\varnothing^h(C_g\cap S\ne\varnothing)
&\le \sum_{y\in\partial_{\rm in}S}
 \mu_\varnothing^h(g\leftrightarrow y)
 +\sum_{y\in S}\mu_\varnothing^h(n_{gy}\ge1)\\
&\le \frac{z^2}{2}\sum_{y\in\partial_{\rm in}S}\ell_y^2
 +\sum_{y\in S}\mathbb E_{\mu_\varnothing^h}n_{gy}.
\end{aligned}
\tag{FR22}
\]
Ordinary-boundary hits and direct ghost entries are distinct geometric possibilities; neither is omitted.

Decreasing one ghost-edge count by one gives the exact current-weight identity
\[
\mathbb E_{\mu_\varnothing^h}n_{gy}
=h_y\,\frac{Z_{\{y,g\}}^h}{Z_\varnothing^h}
=z f_y\,\frac{H_y}{M}
\le z^2 f_y\ell_y.
\tag{FR23}
\]
This uses \(n(J^n/n!)=J(J^{n-1}/(n-1)!)\), and toggles the two endpoints \(y,g\). It counts every positive multiplicity exactly. There is no replacement of \(\mathbb E n_{gy}\) by the probability of an odd ghost count.

Combining (FR22)--(FR23) with (FR5) and (FR11) proves (FR4). A coarser but sometimes useful version follows directly from (FR21):
\[
\operatorname{TV}(\mu_A^h|_{E(S)},\mu_A|_{E(S)})
\le z^2\left[\frac{\ell_x\ell_v}{G(x,v)}
+\frac12\sum_{y\in S}\ell_y^2\right].
\tag{FR24}
\]
The boundary form (FR4) is the version used for growing cubes.

## 6. Companion finite estimate for an exterior ghost-source component

The other switch in the ghost-annulus proof has a second current with sources \(\{v,g\}\), where \(v\notin S\), rather than a sourceless ghost current. Suppose \(H_v>0\). Adding an independent augmented vacuum and applying ordinary pair switching on the augmented finite graph gives
\[
\mu_{\{v,g\}}^h(v\leftrightarrow y)
\le Q_h^{\{v,g\},\varnothing}(v\leftrightarrow y)
=G_h(v,y)\frac{H_y}{H_v}.
\tag{FR25}
\]
The equality uses the same raw current partitions as (FR3). It does not use reflection or translation on the augmented graph.

A path from \(v\notin S\) into \(S\) either first enters through an ordinary inner boundary vertex or uses a positive ghost edge into \(S\). The latter possibility cannot be bounded solely by an ordinary-boundary union. Decrementing that edge in this pair-source law gives
\[
\boxed{
\mathbb E_{\mu_{\{v,g\}}^h}n_{gy}
=zf_y\,\frac{Z_{\{v,y\}}^h}{Z_{\{v,g\}}^h}
=zf_y\,\frac{C_{vy}}{H_v}
=zf_y\,\frac{M G_h(v,y)}{H_v}.
}
\tag{FR26}
\]
The denominator is now \(H_v\), in contrast to the vacuum formula (FR23). The numerator has the full even pair partition \(C_{vy}=M G_h(v,y)\).

Thus the following exact finite inequality holds:
\[
\begin{aligned}
\mu_{\{v,g\}}^h(C_v\cap S\ne\varnothing)
\le{}&
\sum_{y\in\partial_{\rm in}S}
G_h(v,y)\frac{H_y}{H_v}\\
&+\frac{zM}{H_v}\sum_{y\in S}f_yG_h(v,y).
\end{aligned}
\tag{FR27}
\]
The augmented auxiliary vacuum is used only to dominate the first probability in (FR25); it does not change the original pair-source law in (FR27). Equations (FR23) and (FR26) are different exact decrement identities and must not be interchanged.

## 7. Passing to the prescribed critical Gaussian source

The following passage fixes the normalizer before any source cutoff.

First all displayed algebra and switches are on finite ordinary graphs with finitely many ghost edges. For the critical lattice application, fix a real width \(N\), put
\[
w_N(y)=e^{-|y|^2/(2N^2)},\qquad
V_N=\langle(w_N\cdot\sigma)^2\rangle_{\beta_c}^{\rm f},
\qquad b_N=V_N^{-1/2},\qquad f_N=b_Nw_N,
\tag{FR28}
\]
and fix the observation window and ordinary marks. For a finite source cutoff \(D\), use
\[
f_{N,D}=f_N\mathbf1_{\Lambda_D}.
\]
The coefficient \(b_N\) is the original full critical Gaussian coefficient; it is not replaced by the variance normalization of \(f_{N,D}\) or of a finite box.

For that fixed \(D\), take an increasing free ordinary volume containing \(\Lambda_D\), the observed edges and all ordinary marks. Pass each finite-source current to its prescribed critical free local law. Every fixed spin product converges, and the finite sums \(\ell\), \(M\), \(H\), \(C\) converge with their exact normalizers. The finite proof of (FR4) bounds local count laws; no limiting assertion about the event that an entire ghost component is finite is needed.

Now remove \(D\). At this fixed \(N\), \(f_N\in\ell^1\), and \(f_{N,D}\to f_N\) in \(\ell^1\). The spin variables \(f_{N,D}\cdot\sigma\) converge uniformly, and the exponentials are bounded by \(e^{z\|f_N\|_1}\). Therefore \(M,H,C,\ell\) converge to their complete-source values. If a ghost pair partition is used, \(H_v\ge z\ell_v>0\) for \(z>0\), so the limiting denominator is nonzero.

The ordered Taylor list space is countable. For the even augmented pair law its exact weights are
\[
\frac{z^m\prod_i f_{N,D}(p_i)\,
g_{A\triangle P(\mathbf p)}}{m!\,C_{xv}(f_{N,D})},
\qquad m\ge0\text{ even}.
\tag{FR29}
\]
For an odd ghost pair, the weights are
\[
\frac{z^m\prod_i f_{N,D}(p_i)\,
g_{\{v\}\triangle P(\mathbf p)}}{m!\,H_v(f_{N,D})},
\qquad m\ge1\text{ odd}.
\tag{FR30}
\]
Both have pointwise limits whose total mass is one by their full Taylor sums. Hence their list measures converge in total variation. Mixing the fixed-source critical current kernels preserves that convergence. The same statement applies to (FR18). These facts justify the complete-source current construction without an infinite-strand switch.

On any fixed finite edge set, the local count space is discrete and countable. Finite-source free-current convergence together with the usual uniform parity-conditioned Poisson bound gives tightness there; convergence of all count atoms then implies TV convergence. This is the local integer-count passage already retained in TC27 and its proof. It also handles the temporary auxiliary color before projection.

For the actual infinite-law hitting probability in (FR37)--(FR38), one further passage is required. The ordered-list construction also retains each ghost count as the number of occurrences at its endpoint. Thus every event specifying a finite ordinary/ghost path is a finite-edge cylinder and passes through the same successive volume and source limits. The event that \(C_v\) meets the finite set \(S\) is the increasing union of finite collections of such path cylinders: the augmented graph is countable and every connection is witnessed by a finite path. For each fixed finite collection, its limiting probability is bounded by the iterated lower limit of the corresponding finite-graph upper bounds from (FR27). Their spin coefficients have the limits just described. Taking the increasing union afterwards proves the upper bound for the infinite hitting event. This argument asserts no convergence of the unrestricted global connectivity-event probabilities and requires no finiteness of the ghost component.

Only after the source cutoff and the ordinary volume limits have defined the complete critical source law are \(N\), the observed radius, or the ordinary marks allowed to vary in the estimates below. In the declared order: prove finite identities; choose a finite source cutoff with the original \(b_N\); exhaust the ordinary free volume at that fixed cutoff; remove the \(\ell^1\) source cutoff; finally take large \(N\). A simultaneous cutoff sequence could be chosen afterwards, but no uniform-in-\(N\) finite-volume mixing statement is assumed.

## 8. Native growing-cube consequences

Let
\[
\chi_N=\sum_{\|y\|_\infty\le\lfloor N\rfloor}G(y),
\qquad \rho_N=\chi_N/N^3.
\]
The retained native Gaussian estimates, with the normalization (FR28), imply
\[
V_N\asymp N^3\chi_N,\qquad
\sup_y\ell_N(y)^2\le C\rho_N,\qquad
\sup_y f_N(y)\ell_N(y)\le C N^{-3}.
\tag{FR31}
\]
These are exact-model bounds, not asymptotics with an unknown exponent. For \(S=x+\Lambda_n\), \(n\ge1\), its inner boundary has order \(n^2\) vertices and its volume has order \(n^3\). Therefore (FR4) gives
\[
\operatorname{TV}(\mu_{\{x,v\}}^{zf_N}|_{E(S)},\mu_{\{x,v\}}|_{E(S)})
\le C_Z\left[
\frac{\rho_N}{G(x,v)}+n^2\rho_N+\frac{n^3}{N^3}
\right],\qquad 0\le z\le Z,
\tag{FR32}
\]
where symmetric difference of the two singleton sources remains understood. The same bound holds for the two observed colors with a common independent ordinary vacuum.

The coarse native two-point lower bound \(G(x,v)\ge c(1+\|v-x\|_\infty)^{-2}\) gives, when \(\|v-x\|_\infty\le M\),
\[
\operatorname{TV}\le C_Z\left[
((1+M)^2+n^2)\rho_N+\frac{n^3}{N^3}\right].
\tag{FR33}
\]
A stronger estimate is available on a selected ordinary regular annulus. Let \(R\le N\) be regular with the fixed constants of the independently reviewed critical-annulus theorem, and suppose \(v-x\in\operatorname{Ann}(R,2R)\). Put \(g_R=G(Re_1)\). Ordinary P1 gives \(G(x,v)\ge c_\gamma g_R\), and the actual native sliding bound gives
\[
\frac{\rho_N}{g_R}\le C_\gamma\frac RN .
\tag{FR34}
\]
Consequently
\[
\boxed{
\operatorname{TV}\le C_{\gamma,Z}\left[
\frac RN+n^2\rho_N+\frac{n^3}{N^3}
\right].
}
\tag{FR35}
\]
This is uniform in the window center; no macroscopic-center hypothesis is needed for field removal itself. The ordinary covariance is translation invariant even though the Gaussian field profile is not. Regularity is invoked only for the ordinary pair denominator. If \(1\le n\le N\), the native lower bound \(\chi_N\ge cN\) permits absorption of the last term into \(Cn^2\rho_N\).

For the companion exterior-current estimate, suppose \(S=x+\Lambda_n\), \(v\) is at ordinary distance at least \(r\) from \(S\), \(1\le n\le N\), and \(\|v\|_\infty\le AN\). The native Gaussian lower profile bound gives
\[
\ell_N(v)\ge c_A b_N\chi_N,\qquad
f_N(y)/\ell_N(v)\le C_A/\chi_N.
\tag{FR36}
\]
Using (FR8), \(M\le e^{Z^2/2}\), and (FR12), one obtains
\[
H_y/H_v\le C_{A,Z},\qquad
G_h(v,y)\le C_Z(r^{-1}+\rho_N)
\quad(y\in S).
\]
Substitution into the exact (FR27) yields
\[
\begin{aligned}
\mu_{\{v,g\}}^{zf_N}(C_v\cap S\ne\varnothing)
\le C_{A,Z}\left[
\frac{n^2}{r}+n^2\rho_N
+\frac{n^3}{r\chi_N}+\frac{n^3}{N^3}
\right].
\end{aligned}
\tag{FR37}
\]
Since \(\chi_N\ge cN\) and \(n\le N\), the last two terms are bounded by fixed multiples of the first two. Thus
\[
\boxed{
\mu_{\{v,g\}}^{zf_N}(C_v\cap S\ne\varnothing)
\le C_{A,Z}\left[\frac{n^2}{r}+n^2\rho_N\right].
}
\tag{FR38}
\]
The factor \(M/H_v\) in the direct ghost decrement was retained until (FR36) canceled the original \(b_N\). The estimate would not follow with a silently normalized or even-source denominator.

## 9. Interface with the full Taylor ghost-annulus theorem

The full rooted odd Taylor current is exactly the ordinary projection of \(\mu_{\{x,g\}}^{zf_N}\), with the original odd denominator \(H_x\). Equations (FR29)--(FR30) explain this identification and preserve every repeated ghost endpoint occurrence. Its extra observed ordinary vacuum is independent.

The annulus construction first inserts an intermediate ordinary vertex \(v\), producing a local first current with sources \(\{x,v\}\) in the augmented graph and a second current with sources \(\{v,g\}\). Two distinct estimates from this note are then available.

* Equation (FR38) controls the chance that the exterior second source component reaches the observed cube, including direct ghost entries.
* Equation (FR35) removes the positive field from the first pair current on the observation window. This returns to an ordinary pair source at an ordinary regular annular radius.

The first operation uses the odd ghost denominator \(H_v\); the second uses the pair partition ratio \(G(x,v)M/C_{xv}\). They are separate switches. Neither divides by the probability of a far Taylor-list event.

The remaining annular occupation concentration and the comparison of the resulting ordinary pair mixture with the local IIC law belong to the companion proof. In that proof, additive field errors on ordinary legs are of size \(C_Z\rho_N\); (FR34) converts them to relative \(CR/N\) at the selected ordinary radii. The same cancellation is already present in field removal. It replaces the weaker denominator estimate in (FR33), without asserting any regularity of the ghost graph.

This manuscript does not assume the companion theorem in order to prove field removal. Its inputs are finite current coloring and parity, GKS, the native Gaussian scalar estimates, and, only for (FR34)--(FR35), the separately proved ordinary critical-annulus input. The field-removal lemma is therefore available as a prior finite step in the ghost-annulus proof.

## 10. Sources, novelty and audit record

Root proposed the canonical total-strand removal mechanism and the raw ratio in (FR5). The source branch independently reconstructed the fixed-total fiber map, checked the transfer of all ghost multiplicities, and verified both marked pairing sums. The radial branch independently checked the annular application and supplied the sharper boundary/direct-ghost-entry organization; root and source each checked the two decrement normalizers. This note retains a complete independent proof rather than treating those communications as a substitute for the argument.

The finite switching and positive Taylor mechanisms are standard current identities and were already used in the retained own-unit source notes. In particular, FR20 repeats the earlier TC19 occupation identity, and the boundary estimate has the same occurrence accounting as TC22. The new ingredient relevant here is the Eulerian all-ghost-strand transfer between the two raw pair products, with the precise ratio in (FR14), and its use to remove a summable field from an ordinary pair current observed locally.

The complete own file “full-taylor-local-current-limit.md” was read and reconstructed, including TC1--TC27 and the exact source-cutoff passage. The source-profile and critical-annulus dependencies, exact byte fingerprints, read scopes and primary versions are recorded in “batch14-source-field-removal-input.json”. The critical-annulus author theorem and independent review remain frozen separately. The peer finite-cube polynomial density theorem is not needed to prove (FR4); it is a later input if the companion local TV estimate is converted to repaired or conditioned local density bounds.

Relevant primary finite-current background is [Aizenman--Duminil-Copin, arXiv:1912.07973v4, Section 3 and Appendix A](https://arxiv.org/html/1912.07973v4), and [Aizenman--Duminil-Copin--Tassion--Warzel, the finite switching principle](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf). The proof above writes the finite weighted bijections in full. The new field-removal estimate does not require a field-version reflection theorem or an infinite-volume switching principle at a ghost of infinite degree.

Every other unit remained read only. No finite-current numerical truncation, simulation, executable mathematical test or numerical value of the critical coupling is used. Source fingerprints verify document identity only.

The result controls local count laws. It does not show logarithmic integrability of the signed centered radial primitive, convergence of a pure-power amplitude, or uniqueness and non-Gaussianity of the full continuum field. Those original obligations remain distinct from this quantified local step.

Final limit clarification after the root's complete independent read: Section 7 now gives the finite-path-cylinder exhaustion needed for the infinite-law hitting bound in (FR37)--(FR38), in addition to the ordinary local TV passage. It does not assume convergence of global connectivity events; the finite estimates and their constants are unchanged.
