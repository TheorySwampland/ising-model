# Read-only fan, reflected-domain, and restricted-colouring audit

Date: 2026-10-06. Batch 12, independent Ising unit 3.3.2. The source repository checkpoint is 9de5395011351a5f67d1cea4f147eb008cc90358. The other research units were read only and have equal standing. This note is a root-authored independent mathematical review of the four pinned peer texts listed below and the new law-branch restricted-colouring counterexample.

## 1. Exact reading record

The root read each of these complete texts, including their scope and review conclusions:

| Unit and file under its work directory | Git blob | SHA256 |
|---|---|---|
| pro: uniform-source-fan-lifting.md | b601da88a8945535bd38320c20566ccfb6c295ce | 359a9e8093751ea91e68592e970bd424697a4b1a92e4140f2125062a36887276 |
| pro: review-uniform-source-fan-lifting.md | 6760bf6baeb9ebef708461e8451cc8f2dc829019 | 10cfcfd6e3d3613637ca810fea965b3069dd03fc10968edff0ff78a9288a3360 |
| 3.3.3: dobrushin-folded-domain-source-weights.md | f6e4b2de0ac3551aa94bf2c78d86015f0beff567 | 3f647eda9ca437db0c03e742ace8d13d83e504a0a92af21546b268a9bd6d4239 |
| 3.3.3: review-dobrushin-folded-domain-source-weights.md | a5997a27b07099450f8bd9166bf529e9a05a770b | 42a524922155d0df0d8562b99b708f8fb8b152382ef931eea37161271a74c231 |

Here pro means research/critical-3d-ising-conformal-limit-gpt-6-astra-pro, the existing 3.3.1 role. It is not a directory with a 3.3.1 suffix. The manifest records full paths, byte sizes and source URLs. The fan review identifies itself as a mathematical self-review; its label is not counted as an independent-agent review. The present root read and algebraic reconstruction supply a separate review. The folded-domain peer review is an independent review and was also read fully.

The root did not fetch or replay either peer's old checkers in this audit. Their claimed execution scope was read, while the written finite identities below were checked independently. The six different 3.3.3 current/window texts read by the source branch have their separate complete audit in review-source-window-and-covariance-batch12.md.

## 2. Four distinct fan terminals: accepted finite transfer

The fan construction preserves the finite original core and attaches four distinct terminals. A first pair has coupling \(\alpha w_x/\sqrt{V_w}\) to x and the other pair has coupling \(\beta v_x/\sqrt{V_v}\), with nonnegative source weights. For the standardized core variables X and Y define

\[
C=E[\cosh^2(\alpha X)\cosh^2(\beta Y)],\quad
A=E[\sinh^2(\alpha X)\cosh^2(\beta Y)],\quad
B=E[\cosh^2(\alpha X)\sinh^2(\beta Y)].
\]

The current normalizers are exactly \(Z_H C,Z_H A,Z_H B\), with normalized spin summation. No factor of sixteen belongs in these ratios.

In the first sourced current the good event has a single count-one fan edge at each of its source terminals and count zero at the other terminals. The exact coefficient for its ordered core endpoints a,b is

\[
\alpha^2\frac{w_aw_b}{V_w}\,Z_{\{a,b\}}(H).
\]

The same calculation applies to the other pair. A repeated core endpoint is allowed, uses the empty source set, and has no factor one half because the two distinct fan terminals label the ordered endpoint choices. Conditional on these events the entire original current law and marked endpoint law are recovered. The two source currents' good probability is \(\alpha^2\beta^2/(AB)\). For four-current augmented contact the two additional vacuum currents have no fan edges, each with probability 1/C. Thus its good probability is the former divided by \(C^2\).

Positivity of the Taylor coefficients and the Gaussian pairing envelope bound these failure probabilities uniformly in the graph and supports. With \(\lambda=\max(\alpha,\beta)\), the stated bounds

\[
|q_F-\delta|\le16\lambda^2,\qquad
|\eta_F-\Theta|\le32\lambda^2
\]

follow from the exact good-event coupling. On the good event terminal leaves cannot create a contact absent in the core. This is a comparison of the full normalized experiments, not a formal coefficient limit that loses source-dependent constants.

For completeness put
\(R=E[\sinh(\alpha X)\cosh(\alpha X)\sinh(\beta Y)\cosh(\beta Y)]\)
and \(T=E[\sinh^2(\alpha X)\sinh^2(\beta Y)]\). The finite four-terminal moment identity yields

\[
q_F=\frac{AB+2R^2-CT}{2AB}.
\]

The root checked the normalizers and this sign by the four-point current formula. These results transfer vanishing fan strength uniformly, including when the original source grows.

### 2.1 Two necessary restrictions on applying the transfer

A one-spin core with identical sources gives distinct-terminal physical and augmented contact equal to one for every positive fan strength. In the opposite repeated-root channel on the same four-leaf star, these probabilities instead equal \(t^4\) and \(t^4(3-2t^2)\), with \(t=\tanh\lambda\). The latter tend to zero. Relabeling distinct terminals as repeated roots is therefore invalid.

A different explicit finite family has n independent core spins and the same uniform source in both pairs. Here \(X=Y=X_n=n^{-1/2}\sum_j\sigma_j\), and the original two contact quantities equal 1/n. The two smears are identical; they are not two independent Gaussian variables. Their finite transforms converge to the transform of one standard Gaussian. Substitution in the exact four-terminal formula gives

\[
\lim_{n\to\infty}q_{F_n,\lambda}
=1-\frac4{(1+e^{4\lambda^2})^2}
=4\lambda^2+O(\lambda^4)>0
\]

at fixed \(\lambda>0\). Thus fixed-strength insertion can manufacture a positive terminal defect. The native target needs vanishing insertion or a quantitative subtraction. The independent-spin family rejects a general transfer shortcut and is not a counterexample for critical cubic Ising.

The missing comparison would have to bound four-distinct-terminal augmented contact by a modulus of physical contact on these nonlocal fan graphs, uniformly in the core and fan strength. It is not furnished by a two-root theorem or by a result confined to undeformed cubic geometry.

The peer's conditional original-augmented intersection bound also checks. The square-covariance kernel is positive semidefinite by independent replicas, and its one-/two-visit second-moment estimate retains all diagonal terms. Under the additional two-sided powers \(1<p<3/2\), its ratio stays positive. This is not yet a physical Binder lower bound without the missing comparison. At \(p=3/2\) the logarithmic bubble cannot be deleted. None of these hypotheses is proved in the native model by the fan construction.

## 3. Folded domains: the source weight is not a conditional spin moment

The finite reflection has a fixed vertex separator H and no direct strict-half edge. A matching bridge can be subdivided with an unpinned auxiliary spin by \(\tanh^2 L=\tanh J\). The exact normalized spin sum is

\[
\frac12\sum_{\zeta=\pm1}e^{L\zeta(\sigma_x+\sigma_{\theta x})}
=e^J e^{J\sigma_x\sigma_{\theta x}}.
\]

It preserves the original-spin marginal and does not add a plus condition on the plane.

Fix \(u\) in the positive half, \(u'=\theta u\), and an odd port set P entirely in that strict half, avoiding u. At a fixed folded total \(n+\theta n\), switching along a path from u to its first plane hit exchanges the two endpoint sources. Each plane-edge doubled count is held fixed. The finite identities are

\[
Z_0-Z_{uu'}=\sum_{\partial n=0}w(n)\mathbf1_{\{u\not\leftrightarrow H\}},
\quad
Z_{uP}-Z_{u'P}=\sum_{\partial n=uP}w(n)\mathbf1_{\{u\not\leftrightarrow H\}}.
\]

The second opposite sector forces a plane crossing because every port is on the other strict side from \(u'\). This hypothesis is used, not decorative. The denominator for conditioning the opposite pins is \(1-G_{uu'}\), as obtained independently from spin flip symmetry.

On a missed-plane record let C be the folded u-component. Removing \(C\cup\theta C\) leaves the central induced domain \(D_C\). The relevant inside weight is

\[
\mathcal B_C(A)=\sum_{\partial n_1=A,\ \partial n_2=0}
w(n_1)w(n_2)\,
\mathbf1_{\{\operatorname{supp}(n_1+n_2)\text{ connects all of }C\}}.
\]

All crossing counts vanish in an exact component record. Factoring inside and outside weights, then dividing by the vacuum record normalization, gives

\[
\langle\sigma_P\rangle_{+-}
=E_\rho\!\left[
\frac{\mathcal B_C(\{u\}\cup(P\cap C))}
     {\mathcal B_C(\varnothing)}
\,g^{D_C}_{P\setminus C}
\right].
\]

The root reconstructed every partition factor. The measure \(\rho\) is independent of P, but the ratio in the integrand depends on the connected-source constraint. It may exceed one; replacing it by a conditional spin moment would change the result.

The matching-defect average retains the full-graph coefficients \(h_p=g_{P\setminus\{p\}}\). They are not replaced by correlations in \(D_C\) or by conditional means. On a three-arm tree of length m at any positive finite coupling, with \(t=\tanh\beta\),

\[
\frac{\mathcal B_C(uabc)}{\mathcal B_C(0)}=t^{-3m},
\qquad
\frac{\mathcal B_C(up)}{\mathcal B_C(0)}=t^{-m}.
\]

The proposed recordwise upper bound has difference at most \(3t^{-m}-t^{-3m}\), which is strictly negative for \(t^{2m}<1/3\). Such a finite record embeds in the cubic lattice at its actual critical coupling and has positive probability in an appropriate finite free graph.

This is an obstruction to the recordwise bound. It supplies no negative sign for the complete expectation and no probability bound uniform in m or scale. The parity classification is consistent: an even number of captured ports makes the second source ratio zero, and a single captured port is controlled by GKS and domain comparison. The potential negative terms require at least three captured ports, with odd count.

The peer and its reviewer read Aizenman's 2509.02850v3 Appendices D–F and the specified support in Section 7.4. The root checked the finite self-contained argument above and read their complete source discussion; the root did not freshly reread those entire primary appendices. In particular their on-plane target theorem is not adopted here for an off-plane product.

## 4. CJN (43): independent exact counterexample review

The law branch's new proof cjn-restricted-colouring-counterexample.md has frozen SHA256 e80c4e1534edb78b088bd687bffbb28454f8ada77a7aa92bb3192f306561880a. This section reviews CR1–CR8 and the complete four-case integer checker.

The primary object is [Camia–Jiang–Newman, arXiv:2207.12247v2](https://arxiv.org/html/2207.12247v2), Proposition 2, equation (43). The root read the coefficient and graph-partition definitions, the displayed restricted statement, Remark 3, and the contraction step in Sections 3.1–3.2. A screenshot of printed PDF page 8 was read to confirm the formula and exclusions independently of HTML rendering. The law branch read the entire v2 mathematical text, including the later graph cases and final argument.

Take \(k=2\), labels \(u,x,y,z\), and distinguished interaction edge uv with \(v\notin\{u,x,y,z\}\). The underlying graph contains uv, but its count is zero. Its seven count-one edges are

\[
ua,\ av,\ ub,\ bv,\ ux,\ uy,\ vz.
\]

Their odd boundary is \(\{v,x,y,z\}\), as required. Impose the two different-colour requirements \(\{ua,ux\}\) and \(\{ub,uy\}\). No restricted edge is a uv edge or a loop. All displayed exclusions of (43) hold.

The two edges at each unmarked degree-two vertex a,b must share their colour. Thus each u-v path is monochromatic. In the one-block record both paths have colour 3 and all three leaves have colour 1. This is the unique positive record and meets both restrictions.

In a two-block record both paths must have colour 1, and vz has colour 2. Its distinguished pair contains z. There are exactly three possibilities: \(\{y,z\}\), \(\{x,z\}\), and \(\{u,z\}\). Their colour-1 leaf sets are respectively \(\{ux\}\), \(\{uy\}\), and \(\{ux,uy\}\). The first violates the first restriction, the second the second restriction, and the third both. No negative record survives.

Therefore restricted R equals 1 and \((-1)^{k-1}R=-1\), contrary to (43). Without restrictions the four records sum to \(1-3=-2\), which has the asserted unrestricted sign. There is no permutation ambiguity at k=2: at most one ordinary sourced colour is present.

This is the paper's own direct-edge obstruction after subdividing the two parallel paths at unmarked vertices. Contraction of one same-colour pair recreates a direct uv edge carrying a restriction, outside the claimed inductive constraint family. The issue is thus both an explicit finite violation and a failure of closure of that auxiliary family. The separate asymmetric-sector example also checks but is not needed for the contradiction.

The original integer checker was read fully by the root. It enumerates all three-colour assignments for each permitted block record, verifies source parity and exactly the designated two-colour disconnection, and returns the complete record lists. The source branch independently reran all four fixtures and compared both parsed records and complete output bytes. The counterexample is already proved by the preceding hand classification; enumeration is corroboration.

### 4.1 Precise adoption boundary

This counterexample concerns (43) with its arbitrary colour restrictions. It does not refute unrestricted (42), the paper's main coupling-monotonicity theorem, or Shlosman's pointwise alternating Ursell signs. A repaired proof may use a properly restricted family closed under its operations, or a different argument. No such repair was obtained in this batch.

The arXiv version and the publisher record were checked. The publisher lists the paper in Communications in Mathematical Physics 401, 2459–2482, with [DOI 10.1007/s00220-023-04693-x](https://doi.org/10.1007/s00220-023-04693-x). Only the publisher landing page was accessible in this check; the published full text was not independently read. The audit makes no claim about the contents of an inaccessible published revision or the absence of all errata.

The original Shlosman CMP 1986 proof was located but not obtained in complete form through the checked primary endpoints. The law branch additionally read the complete four-page 1987 Russian announcement available at MathNet. That announcement provides the coefficient representation but states the core combinatorial sign without its full proof, so it does not replace the missing audited proof for the present purpose. The root did not personally reread that Russian source. These are reading-depth limits, not negative judgments about those theorems.

The earlier scalar Lee–Yang formulas, four-point switching identities, and batch-11 DSS-based signed covariance results do not depend on (43). Their adopted status is unchanged. Higher signed-slot matrix signs cannot be supplied merely by citing this disputed auxiliary proof.

## 5. Relation to the original objective

The finite fan theorem and reflected-domain formula provide valid mechanisms with exact normalizers. Their own remaining hypotheses are kept visible. The restricted-colouring obstruction removes an unverified route from the current proof dependencies. None determines the actual critical exponent, its fixed amplitude, a persistent Binder deficit, or the signed macroscopic source response.

The native advances proved elsewhere in this batch use the audited critical two-point inequality and direct two-current arguments, not the disputed high-order colour statement. The original conformal-limit problem remains open.

