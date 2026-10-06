# Independent acceptance: finite field removal and the infinite hitting passage

Research date: 2026-10-06 UTC. Reviewer: amplitude_batch14, independent unit 3.3.2. This is a bounded independent reconstruction record for the source branch's complete field-removal manuscript. It does not replace its full finite proof.

## 1. Exact reading scope and verdict

The entire initial manuscript, all sections and FR1--FR38, was read and reconstructed. Its identity is:

* batch14-source-field-removal-pre-review.md: 29,137 bytes; SHA-256 6870b3cd3935af53dc77b40e3c2f630dd099421a35b3aebeb91d67480b2847a9; Git blob d40083883cd0e41ed577e8314e164ac1eb603b7d.
* Final batch14-source-field-removal-lemma.md: 30,505 bytes; SHA-256 bee16280f089ad2395d06518d77b7119842e04771d1dddc04116b15e8acf1b48; Git blob 6bfce97d4d257e23b9b96f55e5ef5f0c5b0c43aa.

The final addition consists exactly of the finite-path-cylinder paragraph in Section 7 and the appended clarification note. Both were read, and the complete diff against the preserved initial bytes was inspected. The subsequent native application was also reread around FR32--FR38. No other mathematical estimate changed.

**Verdict: the finite theorem, its complete-count scope, its native application and the final infinite-law hitting passage pass independent reconstruction.** This record expressly does not infer a joint source-record mixing theorem or a centered radial primitive.

## 2. Finite normalizers and the exchange

On a finite connected ordinary graph with positive couplings, augment by a ghost with couplings \(h_y=zf_y\). The original zero-field expectations are
\[
M=\langle\cosh(zf\cdot\sigma)\rangle,\quad
H_y=\langle\sigma_y\sinh(zf\cdot\sigma)\rangle,\quad
C_{xv}=\langle\sigma_x\sigma_v\cosh(zf\cdot\sigma)\rangle.
\]
The raw current partitions are respectively \(MZ_\varnothing\), \(H_yZ_\varnothing\) and \(C_{xv}Z_\varnothing\). There is no spin-space factor of two in these current identities.

For \(A=\{x\}\triangle\{v\}\), the compared raw pair products are
\[
\mu_A^h\otimes\mu_\varnothing
\quad\hbox{and}\quad
\mu_A\otimes\mu_\varnothing^h .
\]
The color without superscript has every ghost count fixed to zero. Their normalizing ratio is
\[
\alpha=\frac{G(x,v)M}{C_{xv}}\le1.
\]
This ratio retains both the original \(M\) and the actual \(C_{xv}\).

After fixing and labelling every total strand, the canonical selected subset is Eulerian, contains every ghost strand, and avoids the observed internal ordinary edges. Its color flip is an involution on the feasible allocations. It preserves both source sets and both observed ordinary count vectors. In the target product, if the second color's ghost component avoids the observed vertex set, that component itself supplies a feasible subset. Summing the fixed-total weights therefore gives a common observed submeasure and the bound
\[
\operatorname{TV}(\mu_A^h|_{E(S)},\mu_A|_{E(S)})
\le1-\alpha+\alpha\mu_\varnothing^h(C_g\cap S\ne\varnothing).
\]
The temporary second color is projected out. Tensoring the same independent ordinary vacuum afterward retains the full desired two-color observation. It would be incorrect to identify the temporary second color with that final observed vacuum.

The coefficientwise pairing estimate uses occurrence indices before parity reduction. Its two marked sums give
\[
z\ell_y\le H_y\le z\ell_yM,\qquad
0\le C_{xv}-G(x,v)M\le z^2\ell_x\ell_vM,
\quad \ell=Gf.
\]
Thus \(1-\alpha\le z^2\ell_x\ell_v/G(x,v)\). Repeated sites, and the case \(x=v\) with \(A=\varnothing\), are covered by the stated symmetric-difference convention.

## 3. The boundary term and every direct ghost entry

The complete even Taylor law of the augmented vacuum includes the empty list and has normalizer \(M\). After adding an independent ordinary vacuum, let \(K_y\) count every source-list occurrence connected to \(y\) in the total ordinary current. The finite pair switch and the full Taylor sum give the exact identity
\[
E K_y=z\ell_yH_y/M\le z^2\ell_y^2.
\]
On the original event \(g\leftrightarrow y\), the ordinary component of \(y\) meets a positive even number of ghost strands. It therefore contributes at least two occurrences; adding the auxiliary ordinary vacuum cannot reduce that count. Consequently
\[
\mu_\varnothing^h(g\leftrightarrow y)\le\tfrac12 z^2\ell_y^2.
\]

A path from the ghost first enters \(S\) either through an ordinary inner boundary vertex or through a direct ghost edge \(gy\), \(y\in S\). The latter term cannot be omitted. Its exact count decrement is
\[
E_{\mu_\varnothing^h}n_{gy}=zf_yH_y/M\le z^2f_y\ell_y.
\]
These estimates prove FR4 with its exact coefficient \(1/2\) on the boundary sum.

For the ghost-pair source \(\{v,g\}\), the corresponding decrement has a different normalizer:
\[
E_{\mu_{vg}^h}n_{gy}
=zf_yC_{vy}/H_v
=zf_yM G^h(v,y)/H_v.
\]
FR26--FR27 keep this \(M/H_v\) factor. The native bounds then give the stated boundary and direct-entry errors separately. No boundary-only shortcut is used.

## 4. Successive local limits and the final hitting clarification

The Gaussian normalization \(b_N=V_N^{-1/2}\) is fixed before truncating the source. First exhaust the ordinary free volume at a fixed finite source cutoff; then exhaust the source support; only afterward vary \(N\), the window or the annular markers.

At fixed source support, current convergence and the parity-conditioned count kernel give convergence in total variation on each finite ordinary count vector. The positive Taylor list weights have pointwise limits and limiting total mass one, hence converge in total variation. Retaining the endpoint multiplicities of these lists also retains the ghost counts. Every event specifying a finite ordinary/ghost path therefore passes through the same two local limits.

Here is the precise added argument for the infinite hitting event. Fix any finite collection \(\mathcal P\) of paths witnessing a connection from \(v\) to \(S\), and let \(B_{\mathcal P}\) be the union of their occurrence events. Its probability converges through the stated successive limits. In every finite approximation it is at most the whole hitting probability, which is bounded by the finite right side of FR27. Therefore
\[
P_\infty(B_{\mathcal P})
\le\liminf_{\text{source cutoff}}\,
   \liminf_{\text{ordinary volume}}
   [\text{finite FR27 upper bound}].
\]
The right side's spin coefficients have the previously justified limits and do not depend on \(\mathcal P\). The augmented graph is countable, and every connection has a finite path witness. Exhausting all finite path collections monotonically proves the same bound for the actual infinite hitting event.

This direction uses only probabilities of finite cylinders and increasing unions. It does not assume convergence of unrestricted global connectivity-event probabilities, or finiteness of the infinite ghost component. The final inserted paragraph supplies exactly the previously implicit step.

## 5. Native range and the remaining obligations

For the variance-normalized Gaussian source,
\[
\ell_y^2\le C\chi_N/N^3,\qquad
f_N(y)\ell_y\le C/N^3.
\]
At an ordinary critical regular radius \(R\), the independently read critical-annulus theorem gives
\[
G(x,v)\asymp\chi_R/R^3,\qquad
\frac{\chi_N/N^3}{G(x,v)}\le CR/N .
\]
These are ordinary zero-field inputs. No reflection positivity or geometric regularity of a field-perturbed graph is assumed.

The finite field-removal theorem itself needs neither variance normalization nor bounded total field, and permits a right side larger than one. The subsequent macroscopic source-hit estimate states its fixed \(A,Z\) dependence and uses \(n\le N\) when absorbing the direct-entry term. Those are separate scopes and are not interchanged.

This lemma controls a local current count law. A fixed pure-power amplitude, the Cauchy estimate for its signed primitive, the selected-surplus centered far expectation and uniqueness or non-Gaussianity of the continuum field remain open.

The source ledger is batch14-source-field-removal-input.json, 10,647 bytes, SHA-256 78deb11116d345084e665e0be38d93de2e6d0c0900c2fe6dcf4a59639afd8122. Its identity and relevant source scopes were inspected; this independent record's own exact read history is the one stated above. The companion batch14-amplitude-final-acceptance-sources.json preserves the target and review fingerprints. No simulation, current truncation or mathematical executable was used.
