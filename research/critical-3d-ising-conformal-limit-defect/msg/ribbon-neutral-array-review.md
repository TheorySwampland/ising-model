# Review of the infinite neutral ribbon array

Research date: 2026-10-08. This is an independent review of the complete actual file [ribbon-neutral-array.md](ribbon-neutral-array.md), including the finite-length additions (14a)–(14c). The proof passes. No correction to the reviewed file is required.

The review uses the already established signed energy product comparison, disorder composition, periodic packet pressure theorem, and local continuity of the canonical critically dominated state. It checks their application here rather than replacing any of them by a stronger assumption. A separate bounded audit independently checked the separation, kernel constant, and geometric sums and also passed.

## Packet and kernel

The normal form \(A_i=D_i\oplus E_i\oplus(E_i+v)\) leaves only two endpoint copies of \(E_i\) after finite repetition. Their elementary flip cost is at most \(4\beta_c|E_i|\). For fixed finite \(I\), the resulting total error vanishes after division by \(N\). Collar (3) makes all different clusters' complete source tracks disjoint, while the normal form makes translates within each packet disjoint. The finite union is therefore a valid packet for the pressure theorem. Singleton pressure is the existing physical pair tension, independently of its endpoint connector.

For \(d=a_j-a_i\), put \(q_r=\|d+rv\|_\infty\). Every endpoint offset has norm at most \(R_i+R_j\), whereas

\[
q_r\ge\delta_{ij}\ge2(R_i+R_j)+2.
\]

Hence each propagator argument has norm at least \(q_r/2>0\). In particular, the infrared bound is never evaluated at zero. Since \(q_r\ge1\), each propagator is bounded by

\[
\frac{2K_{\rm IR}}{q_r}
\le\frac{4K_{\rm IR}}{1+q_r}.
\]

The two covariance pairings and the two source magnitudes \(2\beta_c\) give the factor \(128\beta_c^2K_{\rm IR}^2\) in front of the line sum. The phase-uniform bound \(20/(1+\delta_{ij})\) therefore gives precisely the safely generous constant \(C_*=2560\beta_c^2K_{\rm IR}^2\). Symmetry of \(K_{ij}\) follows from evenness of \(G_c\) and the substitution \(r\mapsto-r\).

At finite length, pairing periods \(k,l\in\{0,\ldots,N-1\}\) at relative shift \(r=l-k\) gives exactly \((N-|r|)_+\) pairs. This is at most \(N\), so the full line sum bounds the mixed response uniformly in length. All mixed interpolations remain critically dominated because their supports are disjoint. This verifies (8).

## Binding and the finite-length limit

Disorder composition applies to the whole finite insertions in the homogeneous critical reference state. It supplies the nonnegative sign in (9); no positivity of a signed intermediate covariance is needed. Taking one group to be a singleton gives the inclusion increment (10), including its sign.

The condition

\[
\sum_{i<j}K_{ij}<\infty
\]

then bounds the increasing net \(\mathcal B(I)\). Adding an arbitrary finite collection to \(I\) charges each new unordered pair exactly once. Thus the remaining sum is over all pairs not wholly contained in \(I\), as in (13). This proves both exhaustion independence and the stated quantitative tail, without assigning an absolute pressure to an infinite insertion.

The same argument applies before the pressure limit:

\[
0\le\mathcal B_N(I\cup\{j\})-\mathcal B_N(I)
\le N\sum_{i\in I}K_{ij}.
\]

Consequently \(\mathcal B_N(\infty)\) is a finite numerical limit for every positive integer \(N\), and (14a) follows uniformly in \(N\). To make the simultaneous-limit assertion explicit, fix a finite set \(I\) with pair tail \(\varepsilon_I\). Whenever \(I\subset I_N\),

\[
\left|\frac{\mathcal B_N(I_N)}N-\mathcal B_\infty\right|
\le
\left|\frac{\mathcal B_N(I)}N-\mathcal B(I)\right|+2\varepsilon_I.
\]

The first term tends to zero at fixed \(I\); the second tends to zero along finite exhaustions. The argument also applies with \(I_N=\infty\). It proves (14b) and the stated simultaneous limit with no rate restriction between longitudinal length and number of clusters.

For the original cells \(A_i\), within-track cancellations may occur among their finite translates. This does not invalidate (14c): the actual flip mask is a subset of the unreduced multiset of source copies, and the comparison kernel is nonnegative. The unreduced pair sum therefore dominates the actual mixed comparison and retains the same longitudinal counting bound. Different clusters' tracks remain disjoint by (3). Condition (14c) gives a summable uniform tail with raw face counts, and the fixed-finite-set pressure remains unchanged by the normal form. Thus (14c) is sufficient as written. Without it, the file correctly restricts the finite-length statement to normalized cells.

## Canonical insertion interface

Local finiteness makes every external field \(\kappa_J\) well-defined. The bilateral normal-form cancellation is valid orbit by orbit: the endpoint chains occupy only orbits already present in the original finite cells. No infinite accumulation of endpoint corrections is introduced. The resulting field is periodic and critically dominated, so the existing canonical-state theorem applies.

For finite external \(J\), the sign in (16) is correct:

\[
p_{A\mid J}=\mathcal T(J)-\mathcal T(A\cup J),
\qquad
\mathcal C_A(J)=-p_{A\mid J}.
\]

The finite-baseline interior-source argument is the appropriate bridge. At a period far from the longitudinal endpoints, both the baseline field and its admissibly softened source converge locally to the corresponding bilateral periodic field. Bounded source strength permits the averaged limit and integration. This proves the pressure identity while keeping finite insertions distinct from infinite backgrounds at finite length.

Equation (17) also has the correct conditional interpretation. In background \(\kappa_I\), the normalized mixed logarithm of finite \(A\)- and \(J\)-insertions has absolute value bounded by \(N\sum_{i\in A,j\in J}K_{ij}\). Its limiting pressure is

\[
-\mathcal C_{A\cup J}(I)
+\mathcal C_A(I)+\mathcal C_J(I)
=-\big[\mathcal C_A(I\cup J)-\mathcal C_A(I)\big],
\]

using (16) for the finite groups. This verifies (17) uniformly in the signed background \(I\). It supplies an absolute bound, with no unjustified conditional monotonicity.

For an infinite external \(J\), the cross sum alone gives a Cauchy estimate. Identification with the actual canonical pressure is justified separately: at fixed \(N\), the insertion observable is bounded, strictly positive, and local, so its expectation and logarithm converge under canonical local continuity. The packet error \(Q_N^A\) is independent of the external field because its source support and absolute increments are fixed. Applying the common estimate to finite external sets and to the limiting field leaves an error at most \(2Q_N^A/N\to0\). Thus (18) and (20) concern the canonical infinite background, not merely an abstract limit of finite-cluster tensions.

The baseline in (19) is correctly \(\mathcal T(A)\). It already includes binding inside the fixed group \(A\). Relative to \(\sum_{i\in A}t_i\), the internal contribution \(\mathcal B(A)\) must be restored, exactly as the subsequent displayed formula does. The file also correctly distinguishes nonnegativity of this external binding correction from a sign for the signed insertion cost itself or monotonicity in the external set.

## Geometric check and scope

For \(a_j=L2^jw\), homogeneity of the quotient distance gives

\[
\delta_{ij}=s(2^j-2^i)\ge s2^{j-1},\qquad i<j.
\]

The condition \(s\ge4R_0+2\) supplies the collar, and transverse escape supplies local finiteness. There are exactly \(j\) preceding indices for a fixed \(j\). The identities

\[
\sum_{j\ge1}j2^{-j}=2,
\qquad
\sum_{j\ge n}j2^{-j}=2(n+1)2^{-n}
\]

give (22) and (23), including their constants. A probe at the origin is at transverse distance \(s2^j\) from cell \(j\), and

\[
\sum_{j\ge n}\frac{K_0}{s2^j}
=\frac{2K_0}{s2^n}
\]

gives (24) and its truncation error. The raw-cell summability condition is automatic for identical finite cells.

The conclusion is a finite, exhaustion-independent binding counterterm and a canonical finite-cluster insertion cost with summable remote corrections. The proof does not imply a finite absolute pressure for the entire array, a logarithmic single-ribbon tension, a summable one-step transverse force, or a bulk conformal limit. The reviewed scope statement maintains all of these distinctions.
