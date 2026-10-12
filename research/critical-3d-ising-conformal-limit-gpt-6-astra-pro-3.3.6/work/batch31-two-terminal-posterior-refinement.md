# Exact two-terminal posterior refinement and a signed coefficient increment

Unit **Ising 3.3.6**. Author: **/root/peer_survey_early**. Development direction and reception: **/root**. Date: **2026-10-12 UTC**. This author manuscript awaits complete nonauthor review of its exact final bytes. All older freezes and both earlier general-core checkpoints remain unchanged. The original non-Gaussian conformal scaling-limit problem remains **OPEN**.

The result is a finite two-terminal comparison. It identifies the exact change of a native pair-kernel coefficient when exterior overlap information is revealed after an exact original Ising marginal compression. The change has a signed posterior-variance formula; it is nonnegative for the stated single-replica and terminal test classes, is zero for equal tests, and is strictly negative for another even-even test on an actual uniform four-cycle. In that example the full coefficient itself remains strictly positive. No general property P or fixed-native exterior-baseline counterexample is asserted.

## 1. Exact original compression and posterior fields

Let finite free zero-field ferromagnets G_1=(V_1,E_1), G_2=(V_2,E_2) have precisely two distinct common vertices T={u,v}, disjoint edge sets and no additional cross edges. All strengths J_e, including inverse temperature, are finite and nonnegative. Their union is G. Disconnected pieces and zero strengths are allowed. A common physical edge must be assigned to one piece and is not counted twice. Write
\[
 h_i=\langle\sigma_u\sigma_v\rangle_{G_i,J},\quad
 Q_i=1+h_i^2,\quad d=1+h_1h_2,\quad
 h=\frac{h_1+h_2}{d}.
 \tag{T1}
\]
Global spin-flip symmetry gives the exact original partition factors
\(Z_i(s_u,s_v)=Z_i(1+h_i s_us_v)/4\), so
\(Z_G=Z_1Z_2d/4\), by summing their product over the four terminal spin assignments. Nonnegative original GKS gives \(h_i\ge0\), and finite strengths give \(h_i<1\). In particular the G-marginal on V_1 is exactly the free Ising law on \(\overline G_1\), obtained by adding strength
\[
 L=\operatorname{arctanh}h_2
 \tag{T2}
\]
between u,v to G_1. If that edge already exists, the strengths add. This is an exact marginal identity, not stochastic domination. Under two independent original replicas the marginal on V_1 is exactly \(\mu_{\overline G_1}^{\otimes2}\). Both the full and compressed native kernels use twice their respective original strengths; the compression is not a claim that the old G_1 native functional is unchanged.

Put \(\eta=\sigma\sigma'\). Throughout, probability means two independent original replicas at J. For a fixed overlap pattern, direct substitution \(\sigma'=\eta\sigma\) gives the conditional exponent
\[
 \sum_{\{x,y\}}J_{xy}\sigma_x\sigma_y(1+\eta_x\eta_y).
\]
Thus the conditional first-replica law consists exactly of the independent induced free zero-field sectors at strengths 2J. The conditional two-point kernel is zero if its distinct roots have different overlap signs; otherwise it is the native correlation in their common sector. This finite bijection is the duplication input. There is no assumed infinite-domain state or new prior.

In the original free pair of G_i let
\[
 k_i=\kappa_T^{(i)}=E[\sigma_u\sigma_v\mid\eta^i],
 \quad
 \lambda_i=\mathop{\rm Law}(\eta^i\mid\eta_u=\eta_v=+1),
 \quad
 m_i=E_{\lambda_i}k_i=\frac{2h_i}{Q_i}.
 \tag{T3}
\]
To check the mean in T3, independence gives \(P(\eta_u=\eta_v)=Q_i/2\); the two equal-color events have the same kernel distribution by reversing the second replica. Since \(Ek_i=h_i\) and the unequal-color kernel is zero, \(h_i=(Q_i/2)m_i\). Finite strengths imply \(0\le k_i<1\), including disconnected induced domains where k_i=0. The value \(m_2=\tanh(2L)\) is exactly the compressed native edge parameter, rather than h_2.

For \(f(a,b)=(a+b)/(1+ab)\), the full and partial posterior fields are
\[
 K=E_G[\sigma_u\sigma_v\mid\eta]=f(k_1,k_2),\qquad
 \overline K=E_G[\sigma_u\sigma_v\mid\eta^1]=f(k_1,m_2)
 \tag{T4}
\]
on equal terminal overlaps. Both fields vanish on unequal terminal overlaps. The first is the full G native root kernel, and the second is exactly the \(\overline G_1\) native root kernel. Native duplication and the tower property, not an arbitrary surrogate predictor, give these identifications.

Here is a direct proof of the full overlap normalization. Let \(Z_i^{\rm n}(\eta^i)\) be the complete native partition function on V_i with only equal-overlap edges retained at 2J. The unnormalized original overlap weight is exactly \(Z_i^{\rm n}(\eta^i)\). On \(\eta_u=\eta_v=+1\), its fixed-terminal factor at native spins \(s_u,s_v\) is
\(Z_i^{\rm n}(1+k_i s_us_v)/4\). Multiplying these two factors and summing the shared terminal spins therefore gives
\[
 Z_G^{\rm n}(\eta)
 =\frac14 Z_1^{\rm n}(\eta^1)Z_2^{\rm n}(\eta^2)(1+k_1k_2).
\]
Its native terminal moment is \(f(k_1,k_2)\), proving the first part of T4. Both partition functions include all other free components and their sign factors; none is dropped. Define \(\lambda_G=\operatorname{Law}_G(\eta\mid\eta_u=\eta_v=+1)\). Normalizing the fixed positive-color overlap weights proves
\[
 d\lambda_G=\frac{1+k_1k_2}{1+m_1m_2}\,
                         d\lambda_1d\lambda_2 .
 \tag{T5}
\]
Consequently, conditional on \(\eta^1\) with \(\eta_u=\eta_v=+1\), the full law of the exterior overlap is exactly
\[
 \frac{1+k_1k_2}{1+k_1m_2}\,d\lambda_2 .
 \tag{T6}
\]
For negative equal terminal colors, the actual conditional exterior law is the globally reversed pushforward of T6, with \(\eta^1\) reversed as well. All tests used below are even in each replica, so this reversal preserves them; every native k_i is also invariant. This precisely identifies the two equal-color contributions. The product \(\lambda_1\lambda_2\) alone is not the full overlap law.

## 2. Complete local test slope

Let A,B be arbitrary even subsets of V_1, allowing empty or overlapping sets; reduce repeated labels modulo two. Write \(\sigma_A=\prod_{x\in A}\sigma_x\), with empty product one. Set \(C=A\triangle B\) and \(Y=\sigma_A\sigma'_B\). On equal terminal overlaps abbreviate \(k=k_1\) and \(\kappa_C=E_{\mu_{G_1}^{\otimes2}}[\sigma_C\mid\eta^1]\). These local conditional moments use the isolated original G_1 pair, before either exterior addition or compression. In that original G_1 pair,
\[
 a=E[Y\mid\eta^1]=\eta_B\kappa_C,\qquad
 b=E[\sigma_u\sigma_vY\mid\eta^1]
       =\eta_B\kappa_{C\triangle T}.
 \tag{T7}
\]
Given \(r=\sigma_u\sigma_v=\pm1\), the exact conditional test mean is
\[
 E[Y\mid\eta^1,r]=c_Y+d_Yr,\quad
 c_Y=\frac{a-kb}{1-k^2},\qquad
 d_Y=\frac{b-ka}{1-k^2}.
 \tag{T8}
\]
This follows from \((a+rb)/(1+rk)=c_Y+d_Yr\). The denominators are positive at finite strengths.

The external graph, or its exact effective edge, changes only the probabilities of the terminal pair once \(\eta^1,r\) are fixed. Given those variables, the second terminal product is also fixed, and the only unrevealed common terminal sign can be reversed simultaneously in both replicas. The even tests preserve Y under this reversal. The conditional law needed for T8 therefore remains the same in G and in \(\overline G_1\). Given \(\eta^1,\eta^2,r\), the exterior still does not change that conditional mean. This is finite conditional independence through the two actual terminal spins; it requires no conditional uniqueness at doubled coupling.

Native GKS in the induced finite zero-field sign sectors gives both
\[
 \kappa_{C\triangle T}-k\kappa_C\ge0,\qquad
 \kappa_C-k\kappa_{C\triangle T}\ge0 .
 \tag{T9}
\]
Thus \(c_Y=\eta_B c_C\) and \(d_Y=\eta_B d_C\) with \(c_C,d_C\ge0\). Also \(c_C+d_C\le1\), since their sum is the conditional expectation of \(\sigma_C\) given r=+1. The common signed factor \(\eta_B\) has not disappeared. The statement uses native correlations at 2J and original probabilities at J separately.

## 3. Exact coefficient increment and posterior-variance formula

Define the two coefficients under their own exact original pair laws:
\[
 {\cal P}_G(T;A,B)=\operatorname{Cov}_{\mu_G^{\otimes2}}(K,Y),
 \qquad
 {\cal P}_{\overline G_1}(T;A,B)
   =\operatorname{Cov}_{\mu_{\overline G_1}^{\otimes2}}
                              (\overline K,Y).
 \tag{T10}
\]
The original marginal identity makes \(EY\), \(E\sigma_u\sigma_v\) and the law of \(\eta^1\) exactly the same in this comparison. Applying the tower property to T8 gives the complete equality
\[
 \boxed{\quad
 {\cal P}_G(T;A,B)-{\cal P}_{\overline G_1}(T;A,B)
 =E_G\!\left[
 {\bf1}_{\{\eta_u=\eta_v\}}\,
 \eta_B\frac{\kappa_{C\triangle T}-k\kappa_C}{1-k^2}
           \operatorname{Var}(K\mid\eta^1)\right].
 \quad}
 \tag{T11}
\]
Indeed \(E[Y\mid\eta^1,\eta^2]=c_Y+d_YK\), so
\(E[KY\mid\eta^1]=\overline K E[Y\mid\eta^1]+
d_Y\operatorname{Var}(K\mid\eta^1)\).
On unequal terminal overlaps \(K=\overline K=0\), so that part contributes no increment. No information variance or signed terminal residual is discarded.

Let \(m=m_2\), \(z=k_2\), and write \(V(k)=\operatorname{Var}(K\mid\eta^1)\) on the equal-color sector. From T6 and
\[
 f(k,z)-f(k,m)=\frac{(1-k^2)(z-m)}
                         {(1+kz)(1+km)}
\]
one obtains the exact nonnegative variance formula
\[
 \boxed{\qquad
 V(k)=\frac{(1-k^2)^2}{(1+km)^3}
           E_{\lambda_2}\frac{(z-m)^2}{1+kz}.
 \qquad}
 \tag{T12}
\]
In particular it is zero if \(k_2=m\) almost surely, as for a single exterior edge. Neither \(V(k)\) nor its distribution has been replaced by an independent or zero-field variance from another law.

Restoring all original normalizers, T11 is equivalently
\[
 \begin{split}
 \Delta
 &=\frac{Q_1Q_2}{2d^2}
 E_{\lambda_1}\left[
 \eta_B(\kappa_{C\triangle T}-k\kappa_C)
       \frac{1-k^2}{(1+km)^2}
       E_{\lambda_2}\frac{(z-m)^2}{1+kz}
             \right].
 \end{split}
 \tag{T13}
\]
Here \(P_G(\eta_u=\eta_v)/(1+m_1m_2)=Q_1Q_2/(2d^2)\). This equality is useful when the signed average has to be evaluated exactly.

The following subclasses are completely paid:

* If B is empty or B=T, the multiplier in T11 is nonnegative; hence \(\Delta\ge0\). The same conclusion holds if A is empty or A=T by replica exchange. This includes arbitrary even single-replica tests supported in V_1, on graphs with arbitrary finite overlapping or dense structure in the other piece.
* If A=B, then C is empty and the numerator in T11 is identically zero; thus \(\Delta=0\).
* If \(A\triangle B=T\), the slope is simply \(d_Y=\eta_B\), so the exact remaining condition is \(E_G[{\bf1}_{\rm equal}\eta_B V(k)]\ge0\). This condition is not generally true.

For the first item, the corresponding full coefficient is nonnegative whenever the compressed graph's same coefficient has separately been proved nonnegative. The increment alone does not assert property P for an arbitrary compressed graph, does not cover tests using additional vertices of both pieces, and does not permit iteration under unrelated tilted laws.

## 4. A strictly negative general-test increment in an actual uniform four-cycle

Take G to be the four-cycle u–z–v–w–u, with all four original strengths
\(J=\operatorname{arctanh}(1/2)\). Let G_1 be u–z–v and G_2 be u–w–v. The root is T={u,v}; take \(A=\{u,z\}\), \(B=\{v,z\}\). The vertices u,v are nonadjacent in the full graph. These are actual original ferromagnetic pairs, not freely assigned marginal moments.

Put \(r=\tanh J=1/2\). Then
\[
 h_1=h_2=r^2=\frac14,\quad Q_1=Q_2=d=\frac{17}{16},
 \quad h=\frac8{17},\quad
 \tau=\tanh(2J)=\frac45,\quad k_*=\tau^2=\frac{16}{25}.
 \tag{T14}
\]
In \(\lambda_i\), the middle overlap is + with probability a and - with probability b. The two possible native root kernels are respectively \(k_*\) and 0. Formula T3 yields
\[
 a=\frac{25}{34},\quad b=\frac9{34},\quad
 m=ak_*=\frac8{17},\quad
 s^2:=\operatorname{Var}_{\lambda_i} k_i
       =abk_*^2=\frac{576}{7225}.
 \tag{T15}
\]
These probabilities can also be obtained by the two fixed-middle native partition sums. They are not a numerical fit or enumeration.

The exact compressed original graph is the triangle u–z–v–u, whose two path edges retain J and whose u–v edge has
\(L=\operatorname{arctanh}(1/4)\). Its doubled edge parameter is \(m=8/17\). Thus the full square and compressed triangle have exactly the same original marginal on u,z,v, although their native posterior fields reveal different overlap information.

Since \(A\triangle B=T\), the slope in T11 is \(\eta_B=\eta_v\eta_z\). On the representative sector \(\eta_u=\eta_v=+1\) used by \(\lambda_1\), it equals \(\eta_z\): +1 in the active G_1 path state and -1 in its inactive state. The opposite equal-color sector contributes identically by global overlap reversal. For the binary exterior kernel, T12 reduces to
\[
 V(0)=s^2,\qquad
 V(k_*)=s^2\frac{(1-k_*^2)^2}
                          {(1+ak_*^2)^2(1+k_*^2)} .
 \tag{T16}
\]
Use the exact same-color density T5, whose outer normalizer is
\(Q_1Q_2/(2d^2)=1/2\). The coefficient increment is therefore
\[
 \begin{split}
 \Delta
 &=\frac{s^2}{2}
   \left\{
    \frac{a(1-k_*^2)^2}{(1+ak_*^2)(1+k_*^2)}-b
   \right\}\\
 &=\frac{288}{7225}
       \left(\frac{136161}{974386}-\frac9{34}\right)<0 .
 \end{split}
 \tag{T17}
\]
The last strict sign is exact: \(974386=2\cdot553\cdot881\), and after a common denominator the bracket's numerator is
\[
 17\cdot136161-9\cdot553\cdot881=-2070000<0.
 \tag{T18}
\]
This calculation is entirely by hand and uses rational identities, not a mathematical program.

For clarity the full square coefficient itself is strictly positive. On the two-active state,
\(K=2k_* /(1+k_*^2)\); the two one-active contributions to \(E_G[\eta_v\eta_zK^2]\) cancel exactly. Hence
\[
 E_G[KY]=\frac{2m^2}{1+k_*^2}
           =\frac{80000}{289\cdot881}.
 \tag{T19}
\]
The original adjacent correlations are
\(g_A=g_B=(r+r^3)/(1+r^4)=10/17\): the original cycle's even-edge denominator is \(1+r^4\), while the two edge subsets with an adjacent source pair have products r and \(r^3\). These are original-J, not native-2J moments. Therefore
\[
 {\cal P}_G(T;A,B)
 =\frac{80000}{289\cdot881}-\frac{800}{4913}
 =\frac{655200}{4913\cdot881}>0.
 \tag{T20}
\]
The compressed coefficient is larger by \(-\Delta\), so it is positive as well. Thus this is a counterexample only to universally nonnegative posterior-refinement increments for general even-even tests. It is not a negative property-P coefficient, not a fixed-native exterior-baseline counterexample, and not a statement at the prescribed critical cubic coupling.

## 5. What this pays, exact sources and formation

The retained mechanism is T11–13: exact original compression plus a signed posterior-information cost. The actual nonnegative test classes and zero class above are proved; the general sign fails already on a four-cycle even though its complete coefficient remains positive. Any proof for overlapping cores must pay the remaining signed average or retain enough of the original compressed coefficient to absorb it.

The two-terminal effective-edge reduction is old **[AD18–19]** and is rederived here with both original and doubled parameters displayed. The original-J marginal statement is distinct from AD's prescribed fixed native functional: this manuscript deliberately compares the full native kernel with the exact compressed model's own doubled kernel, which is the partial conditional expectation in T4. No comparison of two arbitrary nonconstant exterior tilts is inferred.

**[BG]** is the earlier authored articulation-native-baseline.md, with its complete independent report **[BGR]**. **[AD]** is the earlier authored forest-and-two-terminal-cycle-comparison.md, with its complete independent report **[ADR]**. Their exact local frozen identities, full retained source copies and the actual personal read boundaries are in the accompanying source ledger and manifest. All four bodies were read completely in this general-core chain. The adopted finite inputs are the standard GKS inequalities and finite duplication; both are re-applied to their explicit hypotheses above. BG's one-articulation coefficient factorization does not apply to a two-vertex overlap. AD's fixed-native uniform-square exterior theorem neither asserts nor forbids the posterior increment in T11. No ancestor infinite conditional-state theorem is a premise of this finite manuscript.

The classical attribution is J. L. Lebowitz, [GHS and other Inequalities, CMP 35 (1974), 87–92](https://sites.math.rutgers.edu/~lebowitz/PUBLIST/jll.pub_101.pdf). Its complete returned renderer LF0–201 was personally read in the earlier AD author intake, which is preserved in [AD]; that finite GKS/duplication scope is reused here. No fresh PDF-byte identity, successful visual page inspection, recursive rereading of every ancestor, or new proof of the original GKS theorem is claimed.

Root supplied the general-core research direction and requested the exact posterior-refinement result and its sign boundary be preserved as a complete bounded result. This author derived T1–20 and the actual square calculation. Root's direct mathematical reception is development-side work, not an independent vote. This author previously authored AD and BG and accepted their complete nonauthor reviews. Those source roles and earlier reviews do not provide an independent review of this manuscript. The parallel NK investigation was reported by its author to contain a fixed-root kernel association result, but its manuscript and proof were not used here; its author and root are separately developing that question.

The two preceding general-core checkpoints are retained only as formation history. During author readback of checkpoint-02, before its reported checksum or any freeze/review, two uses of an unqualified \(\eta_z\) in the example were clarified: the full-law character is \(\eta_v\eta_z\), which becomes \(\eta_z\) only in the representative positive-terminal sector. The rational formulas were unchanged. The final manuscript additionally defines \(\lambda_G\) on that positive sector and states the negative-sector law as its reversed pushforward. The signed character and both equal-color sectors are explicit.

All mathematics above is analytic. No mathematical, symbolic, numerical, enumeration, scan, simulation, fit or old checker was run. Python is restricted to uv run --no-project text/byte/JSON formation metadata. Only general-core-native-investigation/ is written. All older author/reviewer/source freezes, other units, repository and Forum remain unchanged. No AGENTS2 file or Actions job is used. General dense-core property P, an actual negative property-P coefficient, full-Gaussian native retention, a Binder floor and the original critical non-Gaussian conformal scaling limit remain unproved here.
