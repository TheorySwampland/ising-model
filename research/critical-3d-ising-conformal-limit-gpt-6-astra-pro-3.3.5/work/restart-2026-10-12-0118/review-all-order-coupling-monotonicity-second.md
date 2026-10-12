# Second independent review of Development 59: the marked-block coupling induction

**Unit:** Ising 3.3.5. **Development reviewed:** 59. **Date:** 2026-10-12 UTC.
**Reviewer:** /root/fixed_time_oct12.
**Verdict:** **PASS** for the complete finite proof AM-2 through AM-21 and for the replacement of the declared H4Mon/H6Mon input interface in AM-22.
**Required mathematical amendments:** none found.
**Original conformal full-limit problem:** **OPEN**.

This is a complete nonauthor review of the two exact frozen Development 59 files below. Root assigned it as the second independent review. I was not involved in deriving the AM proof and am neither its principal nor contributing author. I did not read or use the earlier Development 59 review to reach this verdict. This file supplies one additional nonauthor vote, not a recount of another reviewer or an author check.

The AM-22 scope needs care: I verify that the new proof supplies the exact physical monotonicity and deletion premises of the old conditional Development 55 argument. I have not newly reread the whole old eighth-energy/source/Gram proof or its full source and independent-review files. Thus this review is not an additional full audit of the old numerical constant or Gram algebra. That earlier conditional proof remains a separately identified ancestor.

## 1. Exact objects, complete reading and independence

| Frozen object | Bytes | LF / CR | SHA256 | Git blob SHA |
|---|---:|---:|---|---|
| all-order-coupling-monotonicity.md | 23307 | 341 / 0 | 67ee0dfe71695629221c9cadc630db5b735a9b0b2cc8bb8dcbbdd1548c09a25e | 46c8717eda97e0b68b39a30870c454fee9cbeb36 |
| all-order-coupling-monotonicity-source.json | 14209 | 266 / 0 | a48c3b3c3262600277971d576d1e45f46815f964c860a1b566723d7966a04183 | 1e0763bcc81f4e29c03809c81d4e392d62941efd |

The directory is work/restart-2026-10-12-0118 within the existing Ising 3.3.5 unit. I independently recomputed both identities from the actual UTF-8 bytes; they match root's freeze and the author-source main binding. The main was read without truncation in 1-175 and 176-341; the author source was read in full, 1-266, and parsed as JSON.

Root and /root/higher_energy_oct12 are the authors of the reviewed proof. I separately authored Development 58 and reviewed Development 57. Neither activity contributed to the AM induction before its freeze, and neither is used as an independent review vote for my own work. The AM argument itself does not require either Development 57 or Development 58.

The old eighth manuscript was read only through 245 of its 480 lines in this turn, with its explicit premise declarations and coupling/deletion interface reread for this review. Prior complete reading of the 422-line Development 56 manuscript supplies context, not an assumed sixth sign in the AM induction. Exact scopes and identities appear in the companion source record. The old author/source/review files and the first AM review were not modified.

## 2. Statement, attribution and what is actually proved

For every finite zero-field pair-Ising model with finite nonnegative couplings, the manuscript proves simultaneously
\[
 U_J(A)=(-1)^{m+1}\kappa_J(A)\ge0,\qquad
 \partial_{J_{uv}}U_J(A)\ge0,\qquad |A|=2m,\quad u\ne v.
\]
The quantifiers include every fixed finite \(m\), all finite graphs, all lists of labelled physical occurrences, arbitrary repetitions, and zero or missing edges. The derivative is a finite analytic partition-function derivative at the stated coupling, not a derivative of an already established inequality. Monotonicity between two ordered arrays follows by integrating a nonnegative finite sum of such derivatives.

I independently checked the historical statement scope in [CJN v2, Theorem 1](https://arxiv.org/html/2207.12247v2), including its explicitly permitted repeated pins and finite ferromagnetic pair model. The [official Shlosman abstract and metadata](https://link.springer.com/article/10.1007/BF01221652) support the sign attribution. These checks establish attribution only. I did not read or adopt either external full proof for this review, and no theorem-statement priority or complete literature novelty is certified.

The proof being reviewed is the self-contained finite construction AM-3 through AM-21. Its induction needs only the directly expanded nonnegative two-point function at the start. It does not import the external all-order sign, a higher coupling inequality, the previously audited edge-partition proposition, or the graph-contraction equalities.

## 3. Current expansion and the normalization at the ghost

For each induced finite \(H\), the manuscript uses
\[
 Z_H(h)=2^{-|H|}\sum_{\sigma_H}
     e^{\sum_{\{x,y\}\subseteq H}J_{xy}\sigma_x\sigma_y+\sum_xh_x\sigma_x}.
\]
Expanding the edge exponentials and averaging the independent fair spins leaves exactly the even-current terms. With a product \(\sigma_x\sigma_y\), it instead leaves source set \(\{x\}\triangle\{y\}\). For \(x=y\), the product is one and the source set is empty. Thus AM-5 gives the two-point sign including the diagonal. The current series are absolutely convergent on each finite graph, including zero-edge weights with the declared \(0^0=1\) convention.

At nonnegative real fields, the added ghost \(g\) carries couplings \(h_x\). Its normalized zero-field partition is exactly \(Z_\Lambda(h)\). Indeed the two ghost-spin values give equal physical sums by global spin flip; their factor two cancels the extra fair-spin normalization. For the same reason,
\[
 E_{\widehat J}(\sigma_u\sigma_g)=E_{J,h}\sigma_u,\qquad
 E_{\widehat J}(\sigma_u\sigma_r)=E_{J,h}(\sigma_u\sigma_r).
\]
This remains valid when \(u=r\). No field at the ghost and no extra factor \(2^{|C|}\) enter the component identity.

## 4. The exact switching step and the complete component

For fixed total current \(N\), label all \(N_e\) copies of each edge. Every red-blue coloring has the same prefactor
\(\prod_e\widehat J_e^{N_e}/N_e!\). Summing colorings with a given red multiplicity supplies the binomial factors and recovers the product of the two usual current weights. This is the correct combinatorial measure on which a color-flip involution preserves weight.

On the event that \(r\) is connected to \(g\) in the total support, select a path using only a fixed ordering of the labelled total graph, independent of all colors. Switching its colors toggles both currents' source parities at \(r,g\) and nowhere else. The path and total graph remain the same after the switch, so this is an involution. Its source classes are exactly
\[
 (\{u\}\triangle\{r\},\varnothing)
 \longleftrightarrow
 (\{u\}\triangle\{g\},\{r\}\triangle\{g\}).
\]
Every coloring of the right-hand class has an \(r\)-to-\(g\) path in its second current: a finite component contains an even number of current sources. The converse path condition on the left is precisely the event on which the map was defined. Thus subtracting the product of the means leaves the full first current class with the condition \(r\not\leftrightarrow g\).

The component of the marked root then contains \(u\). If \(u\ne r\), its two source endpoints cannot be in different components by parity. If \(u=r\), the root is still marked even though the source set cancels. Its singleton component has weight one in the zero-edge case.

For a given complete component \(C\), every current crossing its boundary and every ghost edge from \(C\) has count zero. The induced currents on \(C\) contribute exactly \(W_{ur}(C)\). Both currents on the augmented complement have empty source sets and are unrestricted, contributing \(Z_{\Lambda\setminus C}(h)^2\). No boundary factor is left unpaid. This gives the displayed AM-8 numerator and the normalization \(Z_\Lambda(h)^2\).

The resulting measure
\[
 \omega_{ur}(C)
 =W_{ur}(C)Z_{\Lambda\setminus C}(0)^2/Z_\Lambda(0)^2
\]
is positive and unnormalized, with mass \(G_J(u,r)\). No step divides by \(G_J(u,r)\). Zero-correlation channels therefore have literal zero mass rather than requiring a conditional probability definition. The repeated-root and singleton channels are retained.

## 5. Analytic extension and the labelled derivative identity

Multiplying AM-8 by \(Z_\Lambda(h)^2\) makes its left side
\[
 Z_\Lambda(h)\,\partial_u\partial_rZ_\Lambda(h)
   -\partial_uZ_\Lambda(h)\,\partial_rZ_\Lambda(h),
\]
including \(u=r\). It is entire in the finitely many fields, as is the right side. The equality on the positive real orthant extends to the entire numerator identity by applying the one-variable identity theorem successively in each coordinate. Dividing back is legitimate near zero and for all real fields because the corresponding finite partition is positive there. Complex partition zeros away from that domain are irrelevant. This validates all field derivatives used by AM-11 and AM-12.

For a block \(B\) with \(2j\) occurrence labels,
\[
 \partial_B\log R_C^2(0)
   =2(\kappa_{\Lambda\setminus C}(B)-\kappa_\Lambda(B))
   =2(-1)^jD_C(B).
\]
An occurrence at a deleted vertex means the corresponding complement observable is the zero variable. It does not mean that a retained isolated spin is zero. Separate auxiliary variables assigned to the occurrences make the usual product and partition differentiation formulas valid under all collisions.

Odd derivatives of \(\log R_C^2\) vanish by spin flip. The derivative of its exponential is a sum over labelled set partitions. For a list \(L\) with \(2k\) labels, every even-block partition has total sign \((-1)^k\), independently of its number of blocks. The same sign converts the differentiated covariance into \(U_\Lambda(u,r,L)\). Hence AM-12 follows with weights \(2^{|\pi|}\), without a positivity assumption on any \(D_C(B)\).

The illustrative coefficients in AM-13 are correct: at order four there are three pair partitions; at order six there are fifteen choices of the two-element block in a \((2,4)\) partition and fifteen pair partitions. The factor \(2^{|\pi|}\) gives respectively \(2,4,8\). These are checks of labelled derivative multiplicities, not enumerations of distinct physical sites.

Every even partition has exactly one block containing the distinguished label \(v\). Removing that block gives the precise recurrence AM-14, including the empty remaining list with polynomial equal to one. No block is counted twice.

## 6. Deletion comparison and the induction hypothesis

I checked the required order of quantifiers. \(S_j\) and \(M_j\) range over all finite nonnegative-coupling models, not just one fixed graph, so they apply to the induced complement and to every point of a boundary-coupling interpolation.

If a pin is in \(C\), the complement cumulant is zero and \(D_C(B)=U_\Lambda(B)\ge0\) follows from \(S_j\). Otherwise set every crossing coupling between \(C\) and its complement to zero while retaining all vertices and all internal couplings. The two spin systems then factor; the cumulant of the retained pins is exactly the induced-complement cumulant. Restoring the crossing couplings along a finite nonnegative straight path and integrating \(M_j\) gives \(D_C(B)\ge0\). The upper bound \(D_C(B)\le U_\Lambda(B)\) separately uses only \(S_j\) on the complement.

At stage \(m\), the assumptions are \(S_1,\ldots,S_m\) and \(M_1,\ldots,M_{m-1}\). They make deletion differences of orders at most \(2m-2\), and every corresponding even-partition polynomial, nonnegative. For the order \(2m\) difference, only
\(D_C(B)\le U_\Lambda(B)\) is available and only this direction is used. The argument never assumes \(M_m\) or the sign \(S_{m+1}\) in proving \(M_m\).

The current weights depend on the couplings, but no monotonicity of those weights is needed. The proof first establishes an upper bound for \(U(u,v,A)\) at a fixed coupling array, and then combines it with a separately differentiated finite partition identity.

## 7. The marked block gives the necessary upper bound

Fix \(A\) with \(2m\) labels, choose a root occurrence \(r\in A\), and use the complete component measure with marked source \(u\) and root \(r\). Its derivative list is
\(L=\{v\}\sqcup(A\setminus\{r\})\), which has \(2m\) labels.

In the recurrence, the marked block is \(B=\{v\}\sqcup S\), where \(S\) is an odd subset of \(A\setminus\{r\}\). The remaining list has even size \(2m-1-|S|\le2m-2\), so its polynomial is nonnegative at this stage. We may therefore replace \(D_C(B)\) by \(U_\Lambda(v,S)\), even when the original highest-order difference is signed.

The latter factor is independent of \(C\). After summing the positive measure, the remaining factor is exactly AM-12 with the same marked pair and fewer derivative labels:
\[
 \sum_C\omega_{ur}(C)\,
      {\cal P}_C((A\setminus\{r\})\setminus S)
 =U_\Lambda(u,A\setminus S).
\]
In particular this is not an expectation under another root law. It proves
\[
 U_\Lambda(u,v,A)
 \le2\sum_{\substack{S\subseteq A\setminus\{r\}\\ |S|\ {\rm odd}}}
        U_\Lambda(v,S)U_\Lambda(u,A\setminus S).
\]
Both factors have positive even order at most \(2m\). No sign for the left side has entered this step.

## 8. Both averages and the exact coupling product rule

There are exactly \(2m\) root occurrences, whether or not their physical sites repeat. A fixed odd subset \(S\subseteq A\) excludes \(2m-|S|\) possible roots. Averaging the preceding inequalities gives coefficient
\((2m-|S|)/m\). Interchanging the extra labels \(u,v\), applying the same bound, and replacing \(S\) by its odd complement gives coefficient \(|S|/m\) for the identical product. Their arithmetic mean is exactly one, proving AM-19.

For a distinct physical pair \(u,v\), the finite coupling derivative is
\[
 \partial_{J_{uv}}\log Z(h)
 =\kappa_{2,h}(\sigma_u,\sigma_v)+M_u(h)M_v(h).
\]
Apply the \(2m\) labelled field derivatives for \(A\) at zero. Oddness of each mean leaves exactly the odd subsets in the product rule; neither the empty set nor the whole even set contributes. The two product cumulants have total signed factor \((-1)^{m+3}\). Multiplication by \((-1)^{m+1}\) makes each product positive, while the order-\(2m+2\) cumulant acquires a minus sign. Therefore
\[
 \partial_{J_{uv}}U_J(A)
 =\sum_{\substack{S\subseteq A\\|S|\ {\rm odd}}}
        U_J(v,S)U_J(u,A\setminus S)-U_J(u,v,A).
\]
The coefficient-one bound from the averages is exactly what makes this derivative nonnegative. There is no differentiation of AM-19 itself.

All these derivatives commute by finite partition analyticity near the real parameter point. This includes zero couplings; they are ordinary analytic derivatives with the claimed nonnegative value at the boundary of the ferromagnetic cone. A finite path inside the cone then gives monotonicity under missing-edge addition as well.

## 9. Closing the simultaneous induction and all exceptional cases

At \(m=1\), the required \(S_1\) is already proved by the positive current series. The marked-block remainder is empty, so its polynomial is one and there is no prior monotonicity premise. The preceding upper bound and coupling identity prove \(M_1\). Deletion comparison then proves all order-two differences nonnegative, and AM-12 proves \(S_2\).

At a general stage, the same argument proves \(M_m\) from precisely the available lower information. Only after this conclusion does it use the order-\(2m\) deletion comparison. Every factor in the polynomial with \(2m\) derivative labels is now nonnegative, and AM-12 yields \(S_{m+1}\). This verifies
\[
 S_1\ \Longrightarrow\ M_1\ \Longrightarrow\ S_2
       \ \Longrightarrow\ M_2\ \Longrightarrow\cdots
\]
as an induction over finite integers. No analytic or limiting assertion as the order tends to infinity is required.

Repeated physical pins are already treated by independent occurrence variables, counts and marked singleton components. They require neither an auxiliary graph nor a limiting strong coupling.

For coincident extra sites \(u=v\), a formal factor \(e^{t\sigma_u^2}=e^t\) gives
\(\partial_t\log Z=1\). All positive-order field derivatives vanish. The same product rule yields the exact identity AM-21, with no actual self-interaction introduced. It correctly covers the equal-pair cut later used in the old eighth calculation.

At \(J=0\), cumulants with all pins at the same isolated spin need not vanish: the displayed \(\kappa_2=1,\kappa_4=-2,\kappa_6=16\) follow by differentiating \(\log\cosh h\). The proof starts from \(S_1\) and propagates signs; it never initializes higher orders by a false universal zero value. Empty or disconnected physical components and zero-correlation marked channels cause no division. Only nonnegative, not strict, signs and derivatives are asserted.

## 10. The exact AM-22 input interface

The old Development 55 declarations H4Mon and H6Mon require respectively
\(-\partial_J\kappa_4\ge0\) and \(\partial_J\kappa_6\ge0\) for all finite zero-field ferromagnetic pair models, repeated pins, induced models and zero-coupling additions. AM-2 at \(m=2,3\) provides exactly these quantified premises. AM-15 also provides the zero-extended deletion differences needed by old E8-17 and E8-18. The physical signs at those orders are separately included in the same induction.

Old E8-21's full coupling product rule is the order-six case of AM-20, extended by multilinearity to its fixed odd linear observables. Its equal-site case is AM-21. The nonnegative physical source and nonnegative fixed rate scalings preserve the inequalities term by term. When these quantities are used in the old source proof, the original \(w,q\) are kept fixed during coupling differentiation; no derivative of a recalibrated rate, adaptation inequality, or source is being inserted.

Thus the mathematical input hold identified by AM-22 is supplied by a separate proved argument. The displayed \(136^2\alpha^4T_0\) source-energy result and the quoted initial Gram coefficients remain conclusions of the already frozen conditional Development 55 proof after that replacement. My bounded old-source reading verifies the premise match, not every subsequent contraction or every fixed-scale passage in that ancestor. I do not present this as a second full review of old E8-39, E8-42, E8-45 or E8-47.

No repair of the separately audited printed restricted-coefficient or graph-contraction assertions is needed or claimed. Neither the old audit findings nor the old conditional author/review records are overwritten.

## 11. What remains outside the theorem

AM-2 proves only finite zero-field physical signs and coupling monotonicity, and their stated deletion and cut consequences. It makes no claim about arbitrary mixed external fields, general Griffiths-Simon single-site laws, or the actual positive-time source-cube eighth energy.

An all-order collection of zero-time inequalities does not by itself supply a convergent observation-time expansion or a uniform positive-time relative remainder. The already read single-observation endpoint note B32.3-5 gives the explicit zero-radius boundary under its stated prior spectral input. I have not reread the full underlying SB spectral manuscript as part of this review. AM does not attempt to defeat that example by changing the clock or probability law.

The original problem asks for one fixed \(c>0\), an exponent in \((1/2,1)\), the full limit over all real meshes, all real-Schwartz joint moments, non-Gaussianity, the full scalar OS requirements, smooth separated-point functions and the stated Möbius covariance. No such conjunction follows from the finite induction alone. The remaining actual positive-time relative fee remains a separate task.

## 12. Verdict, source limits and process

**PASS:** the entire new finite derivation AM-3 through AM-21 proves AM-2 with all its labelled, zero-edge and repeated-pin quantifiers. The precise H4Mon/H6Mon and deletion-input replacement asserted in AM-22 is valid. No correction is required in the frozen Development 59 package for this scope.

This verdict counts as one additional complete nonauthor review of exactly the identities in Section 1. It is independent of the first review, which I did not consult, and does not turn root's or the contributing author's checks into nonauthor votes. It does not certify later amendments, an external full paper, or unseen portions of the old eighth proof.

All current expansions, path-coloring multiplicities, derivative signs, subset counts, coupling paths and induction steps were checked by hand. Code was used only for text reads/writes, UTF-8 and JSON, paths, line endings, byte counts and cryptographic/Git text identities, with Python only through uv run. No mathematical code, enumeration, simulation, symbolic computation, numerical calculation or proof-test helper ran.

Only the two parent-assigned second-review paths were written for this review. No author manuscript, first review, old frozen source, other unit, root guide or human STATUS was changed. The AGENTS2 body was not read. This reviewer made no Git or remote mutation and does not claim old-backend termination or complete recovery of unpublished work.

