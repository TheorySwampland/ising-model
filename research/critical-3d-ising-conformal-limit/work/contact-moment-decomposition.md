# Gaussian contact contraction in every Ising moment

Written 2026-10-02. Every normalized field tangent of the exact critical model has covariance \(C=c\delta_0+C_0(x)\,dx\). The covariance atom determines **all** collision terms in its higher moments: they are Gaussian pair contractions of strength \(c\). Every connected cumulant of order at least four is absolutely continuous, even when \(c>0\). This extends the separated-current non-Gaussianity criterion to tangents with mixed contact covariance. The result does not assert that an independent white-noise field can be subtracted from the law.

The later [Gibbs cell theorem](gibbs-contact-splitting.md) now realizes this regular hierarchy by a genuine random tempered distribution and proves an independent white-noise decomposition for every tangent of the exact critical model. The normal-order proof below remains valid; its ordinary-positivity question is resolved there using additional Gibbs and reflection-screen information.

## Setting and statement

Let \(X\) be any field tangent obtained by susceptibility normalization or normalization by a fixed positive test, as in [compactness](compactness-route.md) and [arbitrary covariance](arbitrary-tangent-covariance.md). Write its full two-point measure as

\[
S_2(dx_1,dx_2)
=c\,dx_1\delta_{x_1}(dx_2)
+C_0(x_1-x_2)\,dx_1dx_2,
\qquad c\ge0.
\tag{1}
\]

The function \(C_0\ge0\) is radial and locally integrable. Each even moment is a locally finite positive measure \(S_n\), and its restriction to the space of distinct points has the real-analytic density \(s_n\) from [the lattice hierarchy theorem](lattice-higher-point-convergence.md). Set \(s_0=1\), and set \(s_n=0\) at odd orders. Values assigned to \(s_n\) on collision sets are immaterial.

Let \(\mathcal P_{\le2}(n)\) denote the set of partial matchings of the labelled indices \(1,\ldots,n\): each \(\pi\) consists of disjoint unordered pairs, and the unmatched set is \(R_\pi\). Define the product measure

\[
\delta_\pi s_{R_\pi}
:=
\left(\prod_{\{i,j\}\in\pi}dx_i\delta_{x_i}(dx_j)\right)
s_{|R_\pi|}((x_k)_{k\in R_\pi})
\prod_{k\in R_\pi}dx_k.
\tag{2}
\]

Different factors have disjoint variable sets. In particular (2) never multiplies singular distributions in the same variables. The full moment identity is

\[
\boxed{
S_n=\sum_{\pi\in\mathcal P_{\le2}(n)}
c^{|\pi|}\delta_\pi s_{R_\pi}.
}
\tag{3}
\]

For the empty matching the term is the ordinary density \(s_n\,dx_1\cdots dx_n\). For a full matching the term is a product of covariance contacts. The regular densities obey

\[
0\le s_{2m}(x)
\le\sum_{\pi\in\mathcal P_2(2m)}
\prod_{\{i,j\}\in\pi}C_0(x_i-x_j)
\quad\text{almost everywhere}.
\tag{4}
\]

Thus each term in (3) is locally finite, including at collisions among the unmatched variables.

## A recursive lattice sandwich

At any lattice mesh and normalization, the Griffiths inequality and the random-current pairing recursion give

\[
0\le S_{n,a}-S_{2,a}^{12}\otimes S_{n-2,a}^{\widehat{12}}
\le\sum_{j=3}^n
S_{2,a}^{1j}\otimes S_{n-2,a}^{\widehat{1j}}.
\tag{5}
\]

Here a superscript indicates the assigned labelled coordinates, and \(n\) is even. The inequalities are inequalities of atomic measures on the whole product space. The lower inequality is GKS for the two even spin products \(\sigma_{x_1}\sigma_{x_2}\) and \(\prod_{j\ge3}\sigma_{x_j}\). The upper inequality is the recursive estimate

\[
\left\langle\prod_{i=1}^n\sigma_{x_i}\right\rangle
\le\sum_{j=2}^nG(x_1,x_j)
\left\langle\prod_{i\ne1,j}\sigma_{x_i}\right\rangle.
\tag{6}
\]

For distinct sites, (6) follows by following the current component of source \(x_1\), which must reach another source, and applying switching after a union bound. This is the recursion already proved in [the lattice moment bound](compactness-route.md#lattice-moment-inequality); its standard quantitative strengthening is recorded in [Aizenman, Proposition 7.2](https://arxiv.org/pdf/2112.04248).

The extension to repeated labels needed here is explicit. If \(x_1=x_j\) for some \(j>1\), that summand in (6) equals the entire left side, because \(G(x_1,x_j)=1\) and \(\sigma_{x_1}\sigma_{x_j}=1\); all remaining summands are nonnegative. Otherwise remove repeated-site pairs among \(x_2,\ldots,x_n\). Apply the distinct-source recursion to the reduced even set, keeping \(x_1\). Its summands form a subset of the original nonnegative sum, since adding back the removed spin pairs changes none of their values. This proves (6) and hence (5) on every labelled tuple.

The [moment-measure argument](correlation-measure.md#atomic-measure-proof) gives vague convergence of the lattice measures and of their tensor products on disjoint variable blocks. Passing (5) against nonnegative compact continuous tests yields

\[
0\le S_n-S_2^{12}\otimes S_{n-2}^{\widehat{12}}
\le\sum_{j=3}^nS_2^{1j}\otimes S_{n-2}^{\widehat{1j}}.
\tag{7}
\]

Full Wick domination also passes to the limit:

\[
0\le S_{2m}\le\sum_{\pi\in\mathcal P_2(2m)}S_2^{\otimes\pi}.
\tag{8}
\]

No restriction to a measure-zero diagonal has been passed through weak convergence. The restrictions below are applied only to the already obtained limiting measure inequalities.

## Restriction to a collision diagonal

Put \(D_{12}=\{x_1=x_2\}\). Every Wick term whose matching omits \(\{1,2\}\) assigns zero measure to \(D_{12}\). To see this, \(x_1\) and \(x_2\) then belong to two different two-point factors. Each factor in (1) has a Lebesgue anchor coordinate and a locally finite displacement measure \(C\). On a compact set its marginal in either coordinate is absolutely continuous with respect to Lebesgue measure. The product of two such marginals assigns zero mass to equality of those coordinates, by Fubini. The same argument works for each contact or density term separately.

Apply this fact and (8) to every term on the right of (7). Its matching always pairs (1) to \(j\ne2\), so the right side has zero \(D_{12}\) mass. The positive difference on the left therefore vanishes on that diagonal. Equation (1) then gives the exact restriction

\[
\boxed{
S_n\big|_{D_{12}}
=c\,dx_1\delta_{x_1}(dx_2)
\otimes S_{n-2}^{\widehat{12}}.
}
\tag{9}
\]

The density part of \(S_2^{12}\) gives no \(D_{12}\) mass. The identity holds as a measure on the whole diagonal; it includes any further disjoint pair collisions in the remaining variables.

There is no mass on a triple collision \(x_i=x_j=x_k\). In any Wick matching at least two of those labels belong to different pair factors, and their anchors must coincide, an event of zero measure by the preceding argument. The same reasoning excludes every equality pattern containing a block of size at least three.

The singular part of (8) is supported on the finite union of pair diagonals. Outside all those diagonals, (8) reduces to the ordinary density bound (4), whose right side is locally integrable because each covariance pair has disjoint variables. The complement therefore has density \(s_n\).

Partition the product space into exact equality strata. A stratum with positive possible mass consists of disjoint equal pairs \(\pi\), with every resulting pair center and every unmatched coordinate distinct from all the others. Repeated application of (9) identifies its measure with \(c^{|\pi|}\delta_\pi s_{R_\pi}\). The product in (2) puts zero mass on any additional equality not prescribed by \(\pi\): two pair centers have independent Lebesgue anchors, and the remaining factor has an ordinary density. Consequently these strata neither overlap in positive measure nor omit any possible singular mass. Summing them proves (3).

## Connected cumulant and a separated witness

Every cumulant of order \(n\ge3\) is an absolutely continuous signed measure. One transparent proof uses finite-order formal power series. For a finite list of compact tests and their formal linear combination \(f\), write

\[
\mathcal M(f)=\sum_{n\ge0}\frac{S_n(f^{\otimes n})}{n!},
\qquad
\mathcal R(f)=\sum_{n\ge0}\frac{s_n(f^{\otimes n})}{n!}.
\]

Counting the partial matchings in (3) gives

\[
\mathcal M(f)
=\exp\left(\frac c2\int f(x)^2dx\right)\mathcal R(f).
\tag{10}
\]

This can be used purely formally at each finite degree; it requires no division of probability laws. Taking the formal logarithm shows that the cumulant of order \(n\ge3\) equals that of the regular hierarchy \(s_n\). Its moment–cumulant formula is a finite sum of products of the locally integrable densities \(s_{|B|}\) on disjoint variable blocks \(B\). Hence it is locally integrable on the entire product space. The second cumulant alone retains the contact in (1). Odd orders vanish.

For \(n=4\), this gives explicitly

\[
U_4(dx)=u_4(x)\,dx,
\qquad
u_4=s_4-C_{0,12}C_{0,34}
-C_{0,13}C_{0,24}-C_{0,14}C_{0,23}.
\tag{11}
\]

The current identity and positivity pass to the limiting measures. Restricted off collisions they imply

\[
0\le-u_4(x)
\le2\min\{C_{0,12}C_{0,34},
C_{0,13}C_{0,24},C_{0,14}C_{0,23}\}.
\tag{12}
\]

Since (11) is the whole cumulant measure, its density satisfies (12) almost everywhere on the whole product space. If \(X\) is non-Gaussian, the [all-order Wick-defect criterion](non-gaussian-route.md#weighted-connection-criterion) makes \(U_4\ne0\). It cannot be concentrated on collisions. Analyticity on \(\operatorname{Conf}_4(\mathbb R^3)\) and (12) therefore provide four distinct points with \(u_4<0\), and four disjoint sufficiently small balls supporting nonnegative smooth tests \(f_i\) with

\[
\kappa_4(X(f_1),X(f_2),X(f_3),X(f_4))<0.
\tag{13}
\]

Thus **every non-Gaussian tangent has a separated four-point witness**, without a contact-free hypothesis. If \(C_0=0\), (4) makes every positive-order \(s_n\) vanish and (3) is exactly the white-noise Gaussian hierarchy, so this case is necessarily Gaussian.

If \(C_0\ne0\), its positive mass representation makes it strictly positive at every nonzero displacement. The separated lattice hierarchy theorem then gives, along the same field sequence, locally uniform convergence of the original two-source-pair current probability to

\[
p(y)=\frac{-u_4(y)}{2C_0(y_1-y_2)C_0(y_3-y_4)}.
\tag{14}
\]

The finite-free-box exhaustion convention is exactly that of [the current theorem](lattice-higher-point-convergence.md#a-pointwise-current-consequence). Equation (14) is real analytic with values in \([0,1]\). Either the tangent is Gaussian and \(p\equiv0\), or \(p>0\) on an open dense subset of configuration space and its zero set has Lebesgue measure zero. Connectedness of \(\operatorname{Conf}_4(\mathbb R^3)\), real analyticity, and the nonzero witness prove this alternative. A contact term in the two-point measure does not change it.

## Regular hierarchy and reflection positivity

There is a useful positive quadratic form after removing the contact contractions. For a polynomial \(P(z_1,\ldots,z_k)\) in fields with compact tests \(f_i\), define the finite triangular operator

\[
\mathcal W_cP
=\exp\left[-\frac c2\sum_{i,j=1}^k
\left(\int f_if_j\right)\partial_{z_i}\partial_{z_j}\right]P.
\tag{15}
\]

The exponential terminates on polynomials. It is independent of any chosen presentation after passing to the symmetric test-function algebra, and its inverse changes the sign of the exponent. Let \(L\) and \(L_0\) be the moment functionals associated with \(S_n\) and \(s_n\,dx\), respectively. Formula (3) says \(L_0(P)=L(\mathcal W_cP)\).

If \(P,Q\) have tests supported strictly in the positive half-space of an inherited reflection \(\theta\), the reflected and unreflected supports are disjoint. Every contact contraction between them vanishes. The remaining internal contractions therefore factor, giving

\[
L_0((\Theta P)Q)
=L\big((\Theta\mathcal W_cP)(\mathcal W_cQ)\big).
\tag{16}
\]

In particular the regular hierarchy is polynomial reflection positive for every inherited plane. The map \(P\mapsto\mathcal W_cP\) induces a unitary map of its completed polynomial OS space onto that of the full field. It preserves the vacuum, commutes with common translations and cubic isometries, and is onto on the polynomial algebra because it is triangular and invertible. Consequently the time semigroup, transverse translation group, and full [round spectral cone](polynomial-round-cone.md) transfer to the regular OS space unchanged.

This is reflection positivity, not ordinary moment positivity. No argument above proves \(L_0(P^*P)\ge0\) for arbitrary overlapping Euclidean tests. Although (10) resembles Gaussian deconvolution, it does not prove a stochastic decomposition \(X=W_c+X_0\) with independent summands. Such a decomposition would require positivity of the proposed residual characteristic functional. The moment identity, cumulant conclusion, and OS isometry do not require it.

## Scope and review

The theorem applies to already constructed subsequential field laws and does not eliminate their contact coefficient, construct a unique limit, or prove a nonzero fourth cumulant. Its new constraint is that Gaussian pair contacts are the only possible higher-moment collision contribution. In particular, a failure of Gaussianity cannot be hidden at coincident points even when the covariance itself has an atom.

An independent reviewer read the complete written note and passed the repeated-label recursion, the order of vague limiting and diagonal restriction, the diffuse-anchor argument, exact-stratum counting, cumulant cancellation, separated current consequence, and contact-normal-order OS isometry. A second reviewer independently checked the OS-space identification and translation intertwining. The distinction from ordinary stochastic positivity remains essential.
