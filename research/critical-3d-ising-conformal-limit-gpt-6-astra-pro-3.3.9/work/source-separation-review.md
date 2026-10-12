# SSS1–SSS23: complete designated nonauthor review

**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.  
**Author:** /root/repeated_sector_bounds.  
**Formation contributor:** Lacia /root, as disclosed in the author manuscript.  
**Designated reviewer:** /root/distinct_contact_route; nonauthor and nonblind.  
**Verdict:** **PASS for all SSS1–SSS23, with no required mathematical correction.**

The reviewer read the complete frozen manuscript and independently reconstructed its finite-measure comparison, source-current laws, contact preservation, all counting factors, infinite-state passages, Gaussian contractions, field sums, separation scales and scope. Both the contact-component surgery argument and the full-record Wick argument are complete at their stated strengths; no separation into an accepted part and an unpaid later part is needed.

The original fixed-coupling three-dimensional critical Ising non-Gaussian conformal-limit problem remains **OPEN**. This PASS does not provide positive contact or any missing original amplitude.

## 1. Frozen object and review identity

The author announced the complete freeze before the reviewer opened the new manuscript. The exact reviewed file is source-separation-surgery.md:

| Property | Frozen value |
|---|---|
| Bytes | 24,519 |
| SHA256 | 37bd0f332ee00a56017f940429c90094ea9ad45dcf478c17f00a9ec7de3d6d91 |
| Git blob | 6a4cd560fcda22367968115cf04af1339dcee86a |

The complete title, introduction, nine sections, all numbered formulas SSS1–SSS23, counterexample, source table, role disclosure and concluding limitations were read. There are no control bytes other than the permitted newline/tab characters. The main file remains unchanged.

Root supplied a broad description of the planned review scope when assigning the task. The reviewer requested a freeze notification directly from the author, read only existing frozen sources before that notification, and did not read, correct or participate in the unfinished SSS derivation. The review is therefore nonauthor, while its assignment and disclosed scope make it nonblind. Root's kernel, source contraction and pairing-count formation contributions remain credited to root and are not counted as independent review.

The reviewer separately authored DCR. That earlier authorship is not hidden, but no DCR theorem is used as a new premise of SSS and the reviewer supplied none of the new SSS constructions. Shared older CTR, CC, OSG and CPG contracts retain their own authorship.

## 2. SSS1–SSS4: original Palm law, contact and separation events

The source is the full original Gaussian \(w_N\) and the variance is exactly \(V_N\). The symbol \(\lambda_N=V_N/W_{2,N}\) has the source-square denominator, which is essential in SSS17 and SSS22. It is not a peer's source-mass or row normalization.

At fixed \(N,u\), the CTR3 augmentation has coefficient

\[
\frac{a^j}{(j-1)!\,uL_N'(u)}
\prod_iw_{x_i}\,G(S(x))\,P_0^{S(x)}.
\]

Its full count includes the reattached marked occurrence, and its physical source is the parity of the complete tuple. The marked root is its first slot. Removing that occurrence gives residual odd set \(A=S(x)\triangle\{r\}\), with every physical edge count unchanged. Thus \(H\) is the same actual response contact throughout the manuscript.

The density at each fixed even \(j\) is symmetric in all \(j\) formal slots. This is the exact symmetry later used for mark exchange; it is not an assumption about a uniformly sampled physical site or an unweighted current. The factor \((j-1)!\) already contains the original Palm marking.

The event \(\mathcal N_h\) concerns every unordered pair of occurrences, including coincidences and pairs outside the contact component. The event \(\mathcal N_h^C\) is explicitly restricted to occurrences in the actual root component. These events are not interchanged in the later estimates. On \(D^c\), every spatial tuple label is different, so any such near pair has a nonzero displacement. In particular \(\mathcal N_0^C\cap D^c\) is empty.

The read GHSC proof gives \(F_N(r)\le F_N(0)\), \(F_N(r)\ge w_rF_N(0)\), hence \(V_N\ge F_N(0)W_{2,N}\), and the stated Gaussian sum constants. Positive correlations and \(G(r,r)=1\) give \(V_N\ge W_{2,N}\), so \(\lambda_N\ge1\). The all-real divergence of \(\lambda_N\) is an inherited CPG18 input with its original critical susceptibility provenance, not a new exponent assertion.

Repeated-label Wick domination holds before any physical labels are removed. Its contracted even moments and exact quadratic coefficient imply \(uL_N'(u)\ge u^2\), uniformly down to arbitrarily small positive \(u\). All source and moment sums are finite at each fixed \(N,u\), since the full Gaussian belongs to \(\ell^1\).

## 3. SSS5–SSS7: the bounded parity kernel and full infinite-law domination

The finite measure \(G_H(S)P_{H,0}^S\) is exactly the integer-current weight with source \(S\), divided by the same physical vacuum partition function for every source. This undivided convention is what makes the source comparison valid without an unaccounted correlation ratio.

Conditional on the counts outside the fixed simple path \(P\), flip the parity on each path edge. At an internal path vertex two incident parities change, while at each endpoint one changes. Thus the physical boundary changes by \(\{r\}\triangle\{z\}\), including when other sources lie on the path. The old and new admissible parity vectors are in bijection. The path is simple, so no repeated edge or branching multiplicity alters this boundary calculation.

For an old even parity, summing all old magnitudes gives \(\cosh J_e\), while the new odd-positive law has normalizer \(\sinh J_e\). Relative to the target current weight its density factor is therefore \(\coth J_e\). For an old odd parity, the old sum is \(\sinh J_e\), while the new strictly positive even sum is \(\cosh J_e-1\), giving

\[
\frac{\sinh J_e}{\cosh J_e-1}=\coth(J_e/2).
\]

The first ratio is at most the second. Target outputs with a zero even path count have zero pushforward mass, which is consistent with domination. Multiplying the factors gives exactly SSS6. This is a finite-measure bound with the common vacuum partition retained; it does not compare normalized source laws after dropping their denominators.

Every output path edge is positive. Every old positive edge outside the path is unchanged, and every old positive path edge remains positive. Hence the support identity is precisely

\[
\operatorname{supp}_+(n')=\operatorname{supp}_+(n)\cup P.
\]

Counts need not increase, and no such stronger claim is used. The magnitude of an old count is integrated out by the kernel, so no unbounded \(n_e\)-dependent Radon–Nikodym factor is concealed in the estimate. At the original common coupling the product bound is \(\kappa^{|P|}\), with \(\kappa=\coth(\beta_c/2)>1\).

For SSS7 fix \(S,P,r,z\) before exhausting free boxes. Applying the finite-path kernel to a bounded output cylinder function produces another bounded function of only finitely many old counts: the observed coordinates together with \(P\). The path transition probabilities do not depend on the outer box. CC's actual fixed-source finite-edge laws converge in total variation on that finite discrete count space, with their positive fixed source factors converging as spin correlations. Therefore the finite domination passes to every finite cylinder event.

Both limiting measures are finite. Their difference is a finite signed measure that is nonnegative on the cylinder algebra; continuity under increasing and decreasing limits, followed by the monotone-class theorem, extends nonnegativity to the complete product sigma-field. This justifies applying SSS7 to the nonlocal contact event later. It is not a claim of total-variation convergence of the entire infinite current. The same explicitly defined finite-edge kernel preserves the support inclusion pathwise in the infinite law.

No double-current component finiteness, support FKG, or simultaneous moving-source thermodynamic limit is required by this argument.

## 4. SSS8–SSS12: actual contact preservation and the displaced-root contraction

On \(D^c\), the root occurs once, so \(r\notin A\), whereas any other occurrence \(z\) belongs to \(A\). Moving that occurrence to \(r\) changes the residual set to

\[
A'=(A\setminus\{z\})\cup\{r\}
\]

and the physical boundary by \(\{r\}\triangle\{z\}\). After the kernel, the new root component contains the old root component and the whole joining path, including \(r,z\). Thus removing \(z\) and adding \(r\) changes its odd-source count by exactly zero within that new component. It can only have acquired additional original odd sites while components merged. This proves SSS8 and preserves the actual event \(H\).

The stated three-vertex obstruction correctly shows why this cannot be extended indiscriminately to colliding records. With a doubled root, moving the endpoint occurrence to the root removes two residual odd sites rather than exchanging one odd site for one absent site. The displayed counts give new residual odd set \(\{y\}\), despite unchanged positive support. The restriction \(D^c\) is therefore mathematically consequential, not a dispensable label.

For a fixed \(d\ne0\), each summand of \(K_d\) marks a residual slot at \(r+d\). Slot symmetry supplies \(J-1\) choices, changing the denominator from \((J-1)!\) to \((J-2)!\). With \(\ell=J-2\) and \(T\) the remaining tuple parity, the original physical source is \(T\triangle\{r\}\triangle\{r+d\}\). The kernel changes it to \(T\), while the output contact is exactly

\[
|(T\triangle\{r\})\cap C_r|\ge3.
\]

For each fixed distinct source tuple the kernel sends its old contact configurations into that target event. Full measure domination therefore bounds its original contact mass by the target contact mass with factor \(\kappa^{|d|_1}\). Only then are distinctness and other old tuple restrictions dropped to form a larger nonnegative sum. This ordering validates SSS10.

The selected pair retains its original weight \(w_rw_{r+d}\). It is neither replaced by \(w_r^2\) nor estimated by an unbounded pointwise Gaussian ratio. The two removed formal occurrences account for the outer \(a^2\); the remaining tuple has exactly \(a^\ell/\ell!\). There is no lost count bias or altered variance.

The inner contact contraction is the complete accepted RSC one, and its calculation is valid with the changed outer pair weight. Contact implies that at least two remaining formal slots hit the root component. The one-hit upper bound gives

\[
G(T)P_0^T(H_r)
\le\frac12\sum_{i=1}^{\ell}
G(r,x_i)G(T\triangle\{r\}\triangle\{x_i\}).
\]

The second correlation has formal slots \(r\) and \(x_j\), \(j\ne i\). Wick pairing the distinguished \(r\) gives \(\ell-1\) possible partners and \((\ell-3)!!\) pairings of the remaining slots. After summing all \(\ell\) choices of \(i\), the contracted coefficient is

\[
\frac{\ell(\ell-1)!!}{2}
F_N(r)^2 V_N^{\ell/2-1}.
\]

Repeated physical sites remain formal slots. The \(\ell=2\) case uses \((-1)!!=1\) and is correct; the \(\ell=0\) contact is empty.

With \(\ell=2k\), the full scalar series is exactly

\[
\sum_{k\ge1}
\frac{a^{2k}V_N^{k-1}}{2^k(k-1)!}
=\frac{a^2}{2}e^{u^2/2}.
\]

The only new spatial contraction is bounded by

\[
\sum_rw_rw_{r+d}F_N(r)^2
\le F_N(0)^2\sum_rw_rw_{r+d}
\le F_N(0)^2W_{2,N},
\]

where the last inequality is ordinary \(\ell^2\) Cauchy–Schwarz and lattice translation. The denominator \(uL_N'\ge u^2\), together with \(V_N\ge F_N(0)W_{2,N}\), gives SSS9 with precisely \(u^2e^{u^2/2}/(2W_{2,N})\).

The extra \(J\) in SSS12 is unchanged by the path kernel and equals \(\ell+2=2k+2\). Put \(m=k-1\); its added factor becomes \(2m+4\), whose exponential sum is

\[
\sum_{m\ge0}(2m+4)\frac{(u^2/2)^m}{m!}
=(u^2+4)e^{u^2/2}.
\]

Thus the counted estimate has exactly the factor \(u^2+4\). Its leading four-occurrence term receives the required factor four. All even counts are summed, and an unbounded-\(J\) remainder is not left pending.

## 5. SSS13–SSS16: component-restricted relabeling and its paid \(J\) factor

Summing SSS9 over the nonzero displacements of \(\ell^1\) length at most \(h\) gives SSS13 by the union bound. The root-near partner need not have belonged to the old root component; SSS8 already joins it through the new path. Thus the stated scope of SSS13 is justified.

The broader relabeling in SSS14 is restricted to pairs in the original contact component. At fixed \(J=j\), on \(D^c\) the physical source set consists of the \(j\) distinct tuple sites. If another such source in \(C_r\) becomes the mark, the component remains \(C_r\) and its residual odd-source count remains \(|S\cap C_r|-1\). Therefore the event \(H\) is preserved.

For each ordered close pair of tuple slots in \(C_r\), exchange its first slot with the marked slot. The fixed-\(j\) density is invariant. The close partner becomes one of the \(j-1\) residual slots near the new root. The transformed condition that the old mark also belongs to that component may be dropped for an upper bound, as may the partner's component restriction. Summing over the \(j\) possible first slots and dividing ordered pairs by two gives exactly

\[
E[1_H1_{D^c}(\text{number of unordered close pairs in }C_r)]
\le \frac12 E\!\left[J1_H1_{D^c}
\sum_{0<|d|_1\le h}K_d\right].
\]

The factor \(J\) cannot be replaced by a constant before evaluating its series. SSS12 has already paid it, so the resulting denominator in SSS14 is \(4W_{2,N}\), as displayed. The argument never moves the mark to a source in an unrelated component while assuming contact persists there.

The estimate \(\Sigma_\kappa(h)\le(2h+1)^3\kappa^h\) is valid, with zero at \(h=0\). For \(h=\lfloor c\log N\rfloor\), the Gaussian lower bound on \(W_{2,N}\) gives the stated error

\[
O_{\beta_c,c,U}\bigl(u^2(\log N)^3N^{-3+c\log\kappa}\bigr)
\]

on a sufficiently large real-\(N\) tail. The condition \(c<3/\log\kappa\) makes its exponent negative. Its bounded-field constant multiplies \(u^2\), so integration against \(du/u\) is finite and tends to zero. The accepted RSC collision removal then gives precisely the additive contact-component separation reduction stated in the manuscript.

It does not give all-pairs separation outside that component, a relative cutoff for arbitrary rare contact, or separation proportional to \(N\).

## 6. SSS17–SSS20: all-record near pairs and the two Wick classes

For the global estimate the author correctly returns to the complete original tuple law and integrates out its physical current. Since \(H\) implies \(J\ge4\), the near-contact indicator is at most \(1_{\{J\ge4\}}C_h\), with \(C_h\) counting unordered close formal-slot pairs. The actual normalizer remains \(uL_N'\) throughout this upper bound.

Fix one close pair in \(j=2k\) formal slots. If its slots pair with each other, there are \((j-3)!!\) residual Wick pairings, and the source contraction is \(A_hV_N^{k-1}\). If they pair with different slots, the first chooses among \(j-2\) partners, the second among \(j-3\), and the rest have \((j-5)!!\) pairings. This is \((j-2)(j-3)!!\), with source contraction \(B_hV_N^{k-2}\). The count is also correct at \(j=4\), where the residual empty pairing has value \((-1)!!=1\).

The Gaussian near-pair condition is applied to the two selected original slots before their partners are summed. Their partners then produce \(F_N(p)F_N(q)\), exactly the displayed \(B_h\). This does not assert that the slots or their current connections are independent. Repeated physical labels remain valid in both Wick classes.

Multiplying by the \(\binom j2\) possible close pairs and dividing by the marked factorial yields

\[
\frac{\binom{2k}{2}(2k-3)!!}{(2k-1)!}
=\frac{k}{2^{k-1}(k-1)!}.
\]

The powers \(a^{2k}=u^{2k}/V_N^k\) leave \(A_h/V_N\) and \(B_h/V_N^2\) as in SSS18. With \(x=u^2/2\), after using the lower normalizer \(u^2\), the scalar sums are independently verified as

\[
\sum_{k\ge2}\frac{kx^{k-1}}{(k-1)!}=(1+x)e^x-1,
\]

\[
\sum_{k\ge2}\frac{k(2k-2)x^{k-1}}{(k-1)!}
=2x(x+2)e^x.
\]

The subtraction in the first line is the absent \(J=2\) sector; that removal is needed for a uniform \(u^2\) error. The second line has no nonzero \(k=1\) term. At \(J=4\), these coefficients begin with \(u^2\) and \(2u^2\), which also agrees with the direct two Wick classes.

Translation and Cauchy–Schwarz give \(\sum_pw_pw_{p+d}\le W_{2,N}\) for every displacement, including zero. Therefore

\[
A_h/V_N\le\chi_1(h)/\lambda_N,\qquad
B_h/V_N^2\le v_h/W_{2,N}.
\]

Here the second bound uses \(F_N\le F_N(0)\) and \(V_N\ge F_N(0)W_{2,N}\) after the complete source sum. This proves SSS17 for every finite integer \(h\ge0\), including coincidences at \(h=0\), and for every even count in the contact event.

For \(0<u\le U\), let \(X=U^2/2\). Integrating the derivative \((2+x)e^x\), or bounding its maximum on \([0,x]\), gives

\[
(1+x)e^x-1\le x(2+x)e^x.
\]

Also \(2x(x+2)e^x=u^2(x+2)e^x\). Thus the common constant \(C_U=e^X(2+X)\) in SSS20 is valid; the first coefficient has an unused factor \(1/2\), which merely makes the stated common constant looser. No factor is missing in the second coefficient.

At \(h=0\) this direct global estimate may be weaker than the contact-sensitive RSC collision bounds. No claim in the manuscript requires it to improve those sharper earlier bounds.

## 7. SSS21–SSS23: paid growing radius and all-real-field limits

For \(h_N=\lfloor\lambda_N^{1/6}\rfloor\), the already proved \(\lambda_N\ge1\) gives \(h_N\ge1\). Hence

\[
\chi_1(h_N)\le v_{h_N}\le(2h_N+1)^3
\le27\lambda_N^{1/2},
\]

using only \(0\le G\le1\) and three-dimensional lattice site counting. No infrared estimate or critical exponent is needed.

The Gaussian source bounds and \(|M_N|\le W_{1,N}\) give

\[
\frac{\lambda_N}{W_{2,N}}
=\frac{V_N}{W_{2,N}^2}
\le\frac{256}{\pi^3}=C_G.
\]

Thus the two terms of SSS20 are bounded respectively by \(27/\sqrt{\lambda_N}\) and \(27C_G/\sqrt{\lambda_N}\). This gives exactly SSS22, including \(27C_U(1+C_G)\).

The inherited limit \(\lambda_N\to\infty\) implies \(h_N\to\infty\) along all real scales, without requiring monotonicity of \(\lambda_N\). Conversely

\[
\lambda_N\le(256/\pi^{3/2})N^3
\]

gives the displayed \(h_N/N=O(N^{-1/2})\). Therefore the source separation grows in lattice units and is still microscopic after the original rescaling. This is consistent with the claimed scope.

The scale \(h_N\) depends only on the zero-field variance and on \(N\), not on \(u\). It may consequently remain fixed in the \(du/u\) integration at that scale. Integrating SSS22 gives the factor \(U^2/2\) in SSS23. Nonnegative summation and its explicit \(u^2\) factor pay the lower endpoint. The difference between \(q_N\) and the actual separated-subevent probability tends to zero uniformly on bounded fields and in this integral.

These are additive statements. Dividing by a potentially vanishing contact probability requires the extra lower premise expressly stated after SSS23. The reviewer accepts no relative conclusion for arbitrary rare contact and no positive limiting contact from the separation estimate alone.

## 8. Direct source reading and limit boundary

The following describes the reviewer's actual reading and identity checks. It does not claim a fresh full review of every primary ancestor.

| Source | Reading and exact use |
|---|---|
| SSS frozen author manuscript | Complete SSS1–SSS23, all nine sections and final source/role limitations; identity bound in Section 1 of this review. |
| Accepted RSC main | Complete RSC1–RSC28 freshly read before SSS freeze. 21,564 bytes; SHA256 b690d20a63704dfadb174beeae092687af3672998d384740853f909a2a36eb52; Git blob b549c52db78c7cbf889357026be168bddc7fe38b. Exact one-hit law, marked-root contraction, collisions and additive/integrated separation of repeated records. |
| RSC designated review and author reception | Both complete, freshly read. Review: SHA256 5d4e2566b1facaabeff05864b8a1f408993bea27fe53ac56e6c65df97b33dede, Git blob f5cdbe33e5f78889d7544ade7b7eeabe66537248. Reception: SHA256 8c8533c582b10440a372863a8a428d738acb982dfb697fce20c953f491683ffb, Git blob e1943e037dbb34f866933bface3d255fbbca3586. Their accepted scope is RSC, not the new SSS claims. |
| Peer 3.3.3 GHSC | The complete manuscript was freshly fetched from immutable 29b5113e6cea30791a528bbb1d042bc81406edce and read before SSS freeze. Cached as source-separation-review-ghsc.md; 26,872 bytes; SHA256 43ce0e3c934d14aa073be18d93015d6cd11280c65548609bf817adfc9910f0da; Git blob e6ef035f99f0058436c54cf3563d6a8c9a8a991e. Only the Gaussian envelope and sums in GHSC2/GHSC4 are premises here. |
| Own CTR | Original current-center.md, Git blob ffcb3017dab219b18c9129e8966cbb0f1262a7d4. The actual CTR1–CTR4 law and complete slot symmetry were read earlier in this same continuation, including their factorial derivation. No center-localization theorem is used in this review. |
| Own CC | component-contact.md, Git blob 346c3ea2404ebf954a6e28aac260766700c41dd2. Complete Section 6 was read earlier in this continuation, including fixed-source finite-coordinate convergence, the parity-change density and exponential integrability, and the full summable-field mixture. Those unchanged contracts are the infinite-current premises here. |
| Own OSG | odd-source-gas.md, Git blob 49e08922eb59f3782205d2d406f34d19ac55e7ec. The actual factorial conventions and the complete OSG17 repeated-label proof were read earlier in this continuation. RSC's use and the two new SSS Wick contractions were independently checked in full above. |
| CPG | contact-path-growth.md, SHA256 934521da870c934cfd7dd45b8bf7a85978e20e9018797361e18037d6c49086b3, read completely earlier in this continuation. Only CPG18's original \(\lambda_N\) divergence and its explicitly inherited critical susceptibility provenance are used. No optional infrared upgrade is adopted. |

For the one-hit inequality, the accepted RSC7–RSC8 proof was read completely and reconstructed: add a vacuum only for an upper bound, perform the finite source-allocation switch, pass fixed finite connection witnesses, then increase witnesses. Thus no high-moment result or source prior from the different peer OPRM experiment is imported here. OPRM is a credited ancestor of that already accepted argument, not a newly read or newly adopted high-order theorem in this review.

All new infinite arguments first fix \(S,P,N,u\) as appropriate. The path-kernel measure comparison is completed on the original infinite count law before summing over source tuples or applying nonlocal contact events. The later tuple sums are nonnegative and bounded by the explicit complete Wick series. Gaussian translation is used only in the constructed homogeneous infinite state. The variance-defined \(h_N\) and the logarithmic scale are chosen only after their finite-\(N,u\) bounds hold.

## 9. Acceptance and original-problem scope

The complete frozen manuscript may be adopted without mathematical modification. The path surgery retains every old positive edge, pays its source change as a finite-measure domination, and applies contact preservation only under a sufficient all-distinct hypothesis. The contact-component mark exchange pays its full \(J\) weight. The independent all-record argument counts both Wick pairing classes and excludes \(J=2\) before normalization. Both routes have their original infinite-law and all-real-\(N\) passages supplied.

The two outcomes have distinct scopes: the logarithmic bound has an \(N^{-3}\) starting error for marked-root/contact-component pairs after collision removal, while SSS22 treats every occurrence pair at a growing variance-defined microscopic radius. Neither statement yields macroscopic separation or a positive contact amplitude. An additive vanishing error is not a relative estimate on arbitrary rare histories.

The fixed pure-power field normalization, the non-Gaussian original amplitude, unique whole real-mesh field limit and all Schwartz mixed moments, full scalar OS/clustering, smooth separated kernels and complete finite-image Möbius/SCT covariance remain unproved. The original problem is neither solved nor disproved by this PASS.

No mathematical program, simulation, enumeration, numerical search, symbolic checker or old mathematical checker was run. Tools performed source retrieval, text reading, byte identification and creation of this review. Python was used only through uv for administrative hashes. The frozen author manuscript, prior accepted work, other units, remote refs and Forum were not modified; AGENTS2 was not read.
