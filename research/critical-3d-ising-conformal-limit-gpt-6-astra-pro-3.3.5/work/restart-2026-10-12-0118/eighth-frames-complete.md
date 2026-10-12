# All sharp eighth-cumulant frames

**Unit:** Ising 3.3.5. **Development:** 62. **Date:** 2026-10-12 UTC.
**Principal author:** /root/fixed_time_oct12. Root selected the continuation, discussed the positive Schur route, and checked proposed contraction and symmetrization interfaces on the author side. The principal author derived the new four-tuple weight, the three-to-five and five-to-three bounds, the 34-branch classifications and polynomial weight below. These are author contributions. This author package has **zero complete independent nonauthor review votes at freeze**. The author's earlier nonauthor reviews of Developments 57, 59 and 60 remain reviews of those earlier objects only.

The original three-dimensional non-Gaussian conformal full scaling-limit problem remains **OPEN**. The new result completes the three pure zero-field eighth flattenings left open by Development 60. Its other four flattenings retain their earlier attribution. No positive-time posterior estimate or payment of RF39 is claimed.

## 1. Finite statement and exact dependencies

Take a finite zero-field pair-Ising model with finite couplings \(J_e\ge0\). Missing edges have coupling zero. Observe any subset \(I\) at fixed rates \(q_i\ge0\), retaining every unobserved physical spin in the model. Set
\[
 s_i=\sqrt{q_i}\sigma_i,\qquad A_{ij}=E_0s_is_j,\qquad
 \rho=\|A\|_{\mathrm{op}},
\]
\[
 P=-\kappa_{4,0}(s^{\otimes4}),\qquad
 Q=\kappa_{6,0}(s^{\otimes6}),\qquad
 \mathcal U=-\kappa_{8,0}(s^{\otimes8}).                         \tag{FC-1}
\]
The covariance \(A\) is positive semidefinite and entrywise nonnegative. The displayed cumulant tensors are symmetric and entrywise nonnegative by the frozen AM result. Remove only rate-zero tensor coordinates. No physical-source adaptation, source-active restriction, spatial decay, or Hilbert--Schmidt bound for \(A\) is assumed.

Each tensor index is an occurrence label. Different labels may refer to the same physical site. For a \(p\to8-p\) cut, the domain and range are the complete ordered-tuple spaces \(\ell^2(I^p)\) and \(\ell^2(I^{8-p})\), with their ordinary counting-measure norms. No factorial is divided out, and inputs are arbitrary signed arrays, not just product arrays.

**Finite theorem.** For every \(p=1,\ldots,7\),
\[
 \boxed{\quad
 \|\mathcal U_{p\to8-p}\|\le272\rho^4.
 \quad}                                                       \tag{FC-2}
\]
The new cases proved here are \(p=3,4,5\). The cases \(p=1,2,6,7\) are exactly Development 60, UF-2/UF-14. The constant is sharp in each case in the finite class.

The precise mathematical inputs to the new cases are:

1. Development 59, AM-2 and AM-17: physical zero-field signs and the marked-root odd-subset upper bound, with all occurrence collisions and zero couplings included. The required signs and the eighth cut are adopted through this frozen proof.
2. Development 57, SF-11--12, restated in Development 60, UF-3--4: for every selected four-occurrence pairing,
\[
 0\le P_{abcd}\le2A_{ab}A_{cd},
\]
and, for any selected source \(v\), root \(w\), and distinguished remaining occurrence \(a\),
\[
 Q_{vwabcd}\le
 2A_{vw}P_{abcd}
 +2A_{ab}P_{vwcd}
 +2A_{ac}P_{vwbd}
 +2A_{ad}P_{vwbc}.                                           \tag{FC-3}
\]
All sharp sixth frames are available from SF, but the new contractions below need only these explicit lower-order inequalities.
3. Development 60, UF-5: for a five-occurrence set \(S\), disjoint as labels from \(x,a,b\),
\[
 \mathcal U_{xabS}\le
 2A_{xa}Q_{bS}
 +2\sum_{z\in S}A_{bz}Q_{xa,S\setminus\{z\}}
 +2\sum_{\substack{T\subset S\\|T|=3}}P_{bT}P_{xa,S\setminus T}.
                                                               \tag{FC-4}
\]
There are six \(2AQ\) terms and ten \(2PP\) terms. A different legal matching may be selected in each occurrence of a \(P\) factor.

The optional original fixed-real-scale statement uses only the calibration and genuine-free-box cylinder framework in SF-36--39 and UF-15--16. It does not use a positive-time density theorem, an infinite current law, or Development 61.

## 2. A selected-pair sixth expansion and auxiliary positive weights

In FC-3 choose the four respective matchings
\((ab)(cd)\), \((vw)(cd)\), \((vw)(bd)\), and \((vw)(bc)\). This gives
\[
 \boxed{\quad
 Q_{vwabcd}\le4A_{vw}
 \bigl[A_{ab}A_{cd}+A_{ab}A_{cd}
       +A_{ac}A_{bd}+A_{ad}A_{bc}\bigr].
 \quad}                                                       \tag{FC-5}
\]
The first two terms have equal final products but are retained as two branches. FC-5 holds for any selected occurrence pair \(v,w\) and any naming of the other four labels. It is a four-branch sum, not a bound by an arbitrary prescribed perfect matching of all six pins.

Applying FC-5 to one top-level \(2AQ\) term produces four branches of coefficient \(8\). Applying the selected fixed matching to both factors of one \(2PP\) term produces one branch of coefficient \(2\cdot2\cdot2=8\). Thus each application of FC-4 has exactly
\[
 6\cdot4+10=34\text{ branches of coefficient }8,\qquad
 34\cdot8=272.                                               \tag{FC-6}
\]
These are hand counts of the displayed finite families. No program enumerates or checks them.

Fix \(r>\rho\) and define the deterministic vector
\[
 u=(rI-A)^{-1}{\bf1}>0,\qquad Au=ru-{\bf1}\le ru.             \tag{FC-7}
\]
The Neumann series is norm convergent and entrywise nonnegative, so these properties hold even if the observed covariance has several physical-component blocks. For a symmetric entrywise nonnegative matrix \(B\), assume
\[
 Bu\le\beta u,\qquad \beta\ge0.
\]
Then
\[
 ABA\,u\le\beta r^2u,\qquad A^ku\le r^ku\quad(k\ge0).        \tag{FC-8}
\]
Indeed \(Au\le ru\), followed successively by \(B\) and \(A\), proves the first inequality. Commutation of \(A\) with \(B\) is not used.

All weights \(u,B,L\) below are used solely in deterministic Schur tests. They change no physical source, rate, field, probability measure or observation clock.

## 3. The balanced four-to-four cut

For an ordered four-tuple \(a_1,a_2,a_3,a_4\), let
\[
 S_B^{(4)}(a_1,a_2,a_3,a_4)
 =\sum_{1\le i<j\le4}B_{a_i a_j}
                       \prod_{k\notin\{i,j\}}u_{a_k}.
                                                               \tag{FC-9}
\]
This sum has six labelled terms, including their multiplicities when physical sites coincide. For four output occurrences \(O=\{a,b,c,d\}\), first consider only one input-weight monomial:
\[
 L_B(O)=
 \sum_{x,y,p,q}\mathcal U_{xypqO}\,u_xu_yB_{pq}.              \tag{FC-10}
\]
In FC-4 select source \(x\), root \(p\), distinguished occurrence \(y\), and remaining set \(S=\{q\}\sqcup O\). Its six AQ terms are
\[
 A_{xp}Q_{yqO},\qquad A_{yq}Q_{xpO},\qquad
 A_{yz}Q_{xpq,O\setminus\{z\}}\quad(z\in O),
\]
each with the original leading coefficient two.

### 3.1. All 34 branches have one weighted path and one unweighted path

The following table gives a template for every branch. In a row with renamed outputs, choose one deterministic naming of that row's remaining labels. Naming is not an additional summation.

| Top-level family | Number of top-level terms | FC-5 selection or two \(P\) matchings | Branch count |
|---|---:|---|---:|
| \(A_{xp}Q_{yqabcd}\) | 1 | selected pair \((y,a)\), remaining order \((q,b,c,d)\) | 4 |
| \(A_{yq}Q_{xpabcd}\) | 1 | exchange \(x\leftrightarrow y,\ p\leftrightarrow q\) in the preceding row | 4 |
| \(A_{yz}Q_{xpq,O\setminus z}\) | 4 | selected pair \((x,p)\), remaining order \((q,a,b,c)\) | 16 |
| PP with \(q\notin T\) | 4 | \(T=\{a,b,c\}\), leftover output \(d\): \((ya)(bc)\), \((xp)(qd)\) | 4 |
| PP with \(q\in T\) | 6 | \(T=\{q,a,b\}\), leftover outputs \(c,d\): \((yq)(ab)\), \((xc)(pd)\) | 6 |

In the first row, FC-5 produces
\[
 A_{xp}A_{ya}
 [A_{qb}A_{cd}+A_{qb}A_{cd}
                 +A_{qc}A_{bd}+A_{qd}A_{bc}],
\]
apart from the common coefficient eight. Its contraction against \(u_xu_yB_{pq}\) is respectively
\((Au)_a(ABA\,u)_bA_{cd}\), its duplicate, and the indicated output permutations. The second row gives the same types by the stated exchange.

For a fixed output \(z\), the third row produces
\[
 A_{yz}A_{xp}
 [A_{qa}A_{bc}+A_{qa}A_{bc}
                 +A_{qb}A_{ac}+A_{qc}A_{ab}].                \tag{FC-11}
\]
Every branch keeps the factor \(A_{xp}\). Thus \(B_{pq}\) is on the path from the \(u_x\) endpoint to one output. The other path carries \(u_yA_{yz}\). The contractions are \((Au)_z(ABA\,u)_aA_{bc}\) and the stated permutations. No output \(ABA\) matrix or independent covariance cycle is left.

The fourth table row has product \(A_{ya}A_{bc}A_{xp}A_{qd}\), yielding
\((Au)_a(ABA\,u)_dA_{bc}\). The fifth has product
\(A_{yq}A_{ab}A_{xc}A_{pd}\), yielding
\((Au)_c(ABA\,u)_dA_{ab}\). Both matchings are between the four actual occurrence labels of the respective \(P\) factor.

Consequently every one of the 34 branches, after its coefficient eight is removed, is at most
\[
 \beta r^3 u_a u_b A_{cd}
\]
with some permutation of the four free output labels, by FC-8. The two \(u\) endpoints are never joined to each other; this avoids an uncontrolled scalar \(u^{\mathsf T}ABA u\). Every summed index is on one of the displayed open paths.

### 3.2. The factors six and one-sixth cancel

The left side \(L_B(O)\) is symmetric in all four outputs. Averaging any output monomial \(u_a u_bA_{cd}\) over their permutations gives exactly \(S_A^{(4)}/6\). This is a labelled permutation average, valid also on diagonal physical tuples. Thus
\[
 L_B\le\frac{272}{6}\beta r^3 S_A^{(4)}.
\]
By symmetry in the four input labels, each of the six terms of \(S_B^{(4)}\) gives precisely the same complete input sum as FC-10. Hence
\[
 \mathcal U_{4\to4}S_B^{(4)}=6L_B,\qquad
 \boxed{\ \mathcal U_{4\to4}S_B^{(4)}
             \le272\beta r^3S_A^{(4)}.\ }                    \tag{FC-12}
\]
There is no additional factor six.

Take \(B=A\), \(\beta=r\). Then
\[
 \mathcal U_{4\to4}S_A^{(4)}\le272r^4S_A^{(4)}.              \tag{FC-13}
\]
The positive-weight and full signed-input justification in Section 6 gives
\(\|\mathcal U_{4\to4}\|\le272r^4\).

## 4. The three-to-five side of a rectangular Schur pair

Define
\[
 S_B^{(3)}(a,b,c)=u_aB_{bc}+u_bB_{ac}+u_cB_{ab},             \tag{FC-14}
\]
and
\[
 W_5(a_1,\ldots,a_5)=
 \sum_{i=1}^5 u_{a_i}
 \sum_{\text{three pairings of the other four labels}}
                         A_{a_j a_k}A_{a_\ell a_m}.           \tag{FC-15}
\]
The latter has \(5\cdot3=15\) labelled terms, with no normalization factor.

First contract the three inputs \(x,p,q\) against \(u_xB_{pq}\), with five outputs \(O\). In FC-4 use source \(p\), root \(x\), distinguished \(q\) and \(S=O\):
\[
 \mathcal U_{xpqO}\le
 2A_{px}Q_{qO}
 +2\sum_{z\in O}A_{qz}Q_{px,O\setminus z}
 +2\sum_{\substack{T\subset O\\|T|=3}}P_{qT}P_{px,O\setminus T}.
                                                               \tag{FC-16}
\]

| Top-level family | Number of terms | Legal selection | Branch count |
|---|---:|---|---:|
| \(A_{px}Q_{qO}\) | 1 | FC-5 pair \((q,a)\), with \(a\in O\), and the other four outputs remaining | 4 |
| \(A_{qz}Q_{px,O\setminus z}\) | 5 | FC-5 pair \((p,x)\) | 20 |
| \(P_{qT}P_{px,O\setminus T}\) | 10 | if \(T=\{a,b,c\}\) and the remaining outputs are \(d,e\), match \((qa)(bc)\), \((px)(de)\) | 10 |

For the first row the products are
\(A_{px}A_{qa}[A_{bc}A_{de}+A_{bc}A_{de}
+A_{bd}A_{ce}+A_{be}A_{cd}]\).
For the second row they all contain \(A_{qz}A_{px}\) and a pairing of the other four outputs. The PP row has
\(A_{qa}A_{bc}A_{px}A_{de}\).
Thus each branch contains exactly one open weighted path
\(u_x,A_{xp},B_{pq},A_{qa}\) to an output, and two output covariance pairs. Its complete input sum, without the coefficient eight, is bounded by
\[
 \beta r^2 u_aA_{bc}A_{de}.                                  \tag{FC-17}
\]
There are again precisely 34 branches.

The average of the displayed output monomial over all five labelled outputs is \(W_5/15\). The complete \(S_B^{(3)}\) input is three copies of the same contracted sum by symmetry. Therefore
\[
 \boxed{\quad
 \mathcal U_{3\to5}S_B^{(3)}
       \le\frac{272}{5}\beta r^2W_5.
 \quad}                                                       \tag{FC-18}
\]
The ratio \(3/15\), rather than either factor separately, is responsible for \(1/5\). This inequality holds for every \(B\) satisfying FC-8.

## 5. The five-to-three side and its retained cubic matrix

Here the five input labels are \(x,p,q,h,k\), with input monomial
\[
 u_xA_{pq}A_{hk},
\]
and the three output labels are \(O=\{a,b,c\}\). In FC-4 choose source \(x\), root \(p\), distinguished \(q\), and \(S=\{h,k\}\sqcup O\). This notation keeps the input labels distinct from the scalar parameter \(r\).

### 5.1. The 24 AQ branches

| Top-level AQ family | Number of terms | FC-5 selection | Types of its four branches |
|---|---:|---|---|
| \(A_{xp}Q_{qhkabc}\) | 1 | selected pair \((q,h)\), remaining order \((k,a,b,c)\) | four \((A^5u)_{\rm out}A_{\rm other\ pair}\) branches |
| \(A_{qh}Q_{xpkabc}\), \(A_{qk}Q_{xphabc}\) | 2 | selected pair \((x,p)\) | four branches of the same type in each term |
| \(A_{qz}Q_{xphk,O\setminus z}\), \(z\in O\) | 3 | selected pair \((x,h)\), remaining order \((k,p,b,c)\) | two \(A^5u\) branches and two \(A^3u\) times output \(A^3\) branches |

For the first row the products have a path from \(u_x\) through
\[
 x,p,q,h,k,\text{one output}
\]
and one covariance between the other two outputs. The second row has the same path, with \(h,k\) interchanged for its second term. All five edges on this path are actual \(A\) factors, including the two original input factors \(A_{pq},A_{hk}\). Complete summation gives \(A^5u\), not a scalar trace.

For the third row, name the other two outputs \(b,c\). Its four products, apart from the common coefficient eight, are
\[
 A_{qz}A_{xh}
 [A_{kp}A_{bc}+A_{kp}A_{bc}
                  +A_{kb}A_{pc}+A_{kc}A_{pb}].              \tag{FC-19}
\]
Contracting the input monomial gives exactly
\[
 (A^5u)_zA_{bc},\quad (A^5u)_zA_{bc},\quad
 (A^3u)_b(A^3)_{zc},\quad (A^3u)_c(A^3)_{zb}.               \tag{FC-20}
\]
For example the third branch consists of the open paths
\(x,h,k,b\) and \(z,q,p,c\). Their factors are the three \(A\) factors on each path. No endpoints are summed away. By FC-8 these expressions are bounded respectively by
\[
 r^5u_zA_{bc},\quad r^5u_zA_{bc},\quad
 r^3u_b(A^3)_{zc},\quad r^3u_c(A^3)_{zb}.                    \tag{FC-21}
\]
The matrix \(A^3\) in the last two terms is retained. In particular no entrywise inequality \(A^3\le r^2A\) is assumed.

Thus the AQ total is 18 branches of type \(r^5uA\) and six of type \(r^3uA^3\).

### 5.2. All ten PP branches

Classify the three-element subset \(T\subset\{h,k,a,b,c\}\) by the number of labels it contains from \(\{h,k\}\).

| Class | Number | Matchings in the two actual \(P\) factors | Open weighted path and remaining output pair |
|---|---:|---|---|
| \(T=\{a,b,c\}\) | 1 | \(P_{qabc}:(qa)(bc)\); \(P_{xphk}:(xh)(pk)\) | \(x,h,k,p,q,a\), and \(A_{bc}\) |
| \(T=\{h,a,b\}\), or interchange \(h,k\) | 6 | \(P_{qhab}:(qh)(ab)\); \(P_{xpkc}:(xp)(kc)\) | \(x,p,q,h,k,c\), and \(A_{ab}\) |
| \(T=\{h,k,a\}\) | 3 | \(P_{qhka}:(qh)(ka)\); \(P_{xpbc}:(xp)(bc)\) | \(x,p,q,h,k,a\), and \(A_{bc}\) |

In the middle row the count is two choices of the retained input endpoint and three choices of the two output occurrences. In the last row there are three choices of its output occurrence. Each row retains the original pair of input covariance factors; the displayed five-edge path is exactly their union with the selected matching factors. The ten resulting complete input sums are all of type \((A^5u)_{\rm out}A_{\rm other\ pair}\), bounded by \(r^5uA\). There is no closed two-edge or four-edge covariance component.

Combining the AQ and PP classifications gives exactly
\[
 \boxed{\quad
 28\text{ branches of type }r^5uA,\qquad
 6\text{ branches of type }r^3uA^3.
 \quad}                                                       \tag{FC-22}
\]

### 5.3. The factors fifteen and one-third, and the polynomial weight

The complete kernel is symmetric in the three outputs. The output averages of the two types in FC-22 are \(S_A^{(3)}/3\) and \(S_{A^3}^{(3)}/3\). Symmetry in the five inputs makes the full \(W_5\) contraction fifteen times the contraction against \(u_xA_{pq}A_{hk}\). Including the coefficient eight in each branch gives
\[
 \boxed{\quad
 \mathcal U_{5\to3}W_5
 \le1120r^5S_A^{(3)}+240r^3S_{A^3}^{(3)}.
 \quad}                                                       \tag{FC-23}
\]
The coefficients are \(15\cdot8\cdot28/3=1120\) and
\(15\cdot8\cdot6/3=240\). All 34 branches and the labelled input/output multiplicities have been paid.

Define
\[
 L=\frac{14}{17}A+\frac{3}{17r^2}A^3.                        \tag{FC-24}
\]
This is symmetric and entrywise nonnegative, and FC-8 gives
\[
 Lu\le\frac{14}{17}ru+\frac{3}{17r^2}r^3u=ru.
\]
Since \(1120/1360=14/17\) and \(240/1360=3/17\), linearity of \(S_B^{(3)}\) gives
\[
 \boxed{\quad
 \mathcal U_{5\to3}W_5\le1360r^5S_L^{(3)},\qquad
 \mathcal U_{3\to5}S_L^{(3)}
          \le\frac{272}{5}r^3W_5.
 \quad}                                                       \tag{FC-25}
\]
The second inequality is FC-18 with \(B=L,\beta=r\). This is the required two-sided closure; it does not use interpolation between any flattenings.

## 6. Full Schur tests, null coordinates and sharpness

Partition the observed coordinates by the positive-coupling connected components of the full physical graph. A product of physical components with no positive coupling between them is an independent spin system. A joint cumulant vanishes unless all its pins lie in one such component. Hence the pure eighth matrix has nonzero blocks only between tuples lying wholly in the same physical component; every mixed-component tuple is a zero row or zero column.

Inside one such observed block, every \(A_{ij}>0\). A finite positive-coupling path gives this by ordinary ferromagnetic correlation positivity, including diagonal entries \(A_{ii}=q_i>0\). Thus \(S_A^{(4)}\), \(W_5\), and \(S_L^{(3)}\) are strictly positive on every nonzero block: \(u>0\) and \(L\ge(14/17)A\). If one of these formula weights vanishes on a zero row or column, assign that tuple any positive weight. Such an assignment affects no nonzero matrix entry and preserves the inequalities. Positive formula weights on other zero tuples need not be changed.

For the symmetric balanced matrix \(K=\mathcal U_{4\to4}\), FC-13 and a strictly positive weight \(W\) give, for any real four-index array \(f\),
\[
 \begin{split}
 |\langle f,Kf\rangle|
 &\le\sum_{\xi,\eta}K_{\xi\eta}|f_\xi f_\eta|\\
 &\le\frac12\sum_{\xi,\eta}K_{\xi\eta}
 \left(f_\xi^2\frac{W_\eta}{W_\xi}
             +f_\eta^2\frac{W_\xi}{W_\eta}\right)\\
 &=\sum_\xi f_\xi^2\frac{(KW)_\xi}{W_\xi}
 \le272r^4\|f\|^2 .
 \end{split}                                                 \tag{FC-26}
\]
Symmetry then gives the complete operator norm bound. No positive-semidefinite order for \(K\) is asserted.

For the rectangular matrix \(M=\mathcal U_{3\to5}\), use \(v=S_L^{(3)}\) on its domain and \(w=W_5\) on its range, with the zero-block modification just described. Write
\[
 a=\frac{272}{5}r^3,\qquad b=1360r^5.
\]
FC-25 says \(Mv\le aw\) and \(M^{\mathsf T}w\le bv\). For every real or complex three-index array \(f\), positivity and weighted Cauchy--Schwarz give
\[
 \begin{split}
 \sum_\eta\left|\sum_\xi M_{\eta\xi}f_\xi\right|^2
 &\le\sum_\eta
 \left(\sum_\xi M_{\eta\xi}v_\xi\right)
 \left(\sum_\xi M_{\eta\xi}\frac{|f_\xi|^2}{v_\xi}\right)\\
 &\le a\sum_\xi\frac{|f_\xi|^2}{v_\xi}
                    (M^{\mathsf T}w)_\xi
 \le ab\|f\|^2,
 \end{split}
\]
\[
 ab=\left(\frac{272}{5}r^3\right)(1360r^5)=272^2r^8.
                                                               \tag{FC-27}
\]
Thus \(\|M\|\le272r^4\), and transposition gives the \(5\to3\) case. The real symmetric balanced matrix also has the same operator norm over its complexification.

Let \(r\downarrow\rho\) in these numerical norm bounds. No limit of \(u\) or of the Schur weights is required. If effective coordinates are nonempty, \(\rho>0\) because \(A_{ii}=q_i>0\). If they are empty, every tensor is zero and all statements have their zero interpretation. Together with UF's four already proved cuts, this proves FC-2.

All proof choices concern occurrence labels. A physical collision does not merge vertices in a contraction template, remove an input factor, alter the six/three/fifteen permutation counts, or change a cumulant's ordered-index multiplicity. Zero physical couplings cause no division by a possibly zero covariance. The physical components here are those of the full model, not the induced graph on the observation coordinates.

For one zero-field spin and \(s=\sqrt q\,\sigma\), \(q>0\), AM-21 or the finite one-spin cumulant calculation gives
\[
 A=q,\quad\rho=q,\quad P=2q^2,\quad Q=16q^3,\quad
 \mathcal U=272q^4.                                         \tag{FC-28}
\]
Each flattening is one-by-one, so the constant 272 in every case is sharp. This asserts finite-class sharpness, not saturation by the critical lattice.

A direct consequence of the newly completed rectangular cut, for arbitrary signed arrays \(f\in\ell^2(I^3)\) and \(g\in\ell^2(I^5)\), is
\[
 |\langle g,\mathcal U_{3\to5}f\rangle|
 \le272\rho^4\|f\|\,\|g\|.                                  \tag{FC-29}
\]
This is the complete three-index/five-index interface; its validity is not limited to tensors obtained from physical sources.

## 7. The complete original tensor at every fixed real lattice scale

At each fixed real \(R\ge1\), retain the prescribed infinite critical free state, its covariance \(G\), and exactly
\[
 w_R(x)=e^{-|x|^2/(2R^2)},\qquad
 \lambda_R=(G*w_R)_0,\qquad q_{R,i}=w_R(i)/\lambda_R,
\]
\[
 A_R(i,j)=\sqrt{q_{R,i}q_{R,j}}G(i-j),\qquad
 \rho_R=\|A_R\|\le1.                                        \tag{FC-30}
\]
The center-maximum and positive Schur calibration, with the original infinite-state \(\lambda_R\), are the frozen SF-36--39/UF-15 input. In particular \(q_R\) is summable at this fixed scale. No power-law or scale-uniform HS hypothesis is added.

Let \(H_n\) be genuine finite free boxes exhausting the lattice, and choose growing finite observation sets \(I_n\subset H_n\) exhausting the same lattice. Retain the original \(q_R\) on \(I_n\), all unobserved physical spins of \(H_n\), and the original retained couplings. Zero-extend the observed covariance \(A_{R,n}\). Zero-field comparison gives \(0\le A_{R,n}\le A_R\) entrywise. Since these are covariance operators,
\[
 \|A_{R,n}\|
 =\sup_{\|f\|=1}\langle f,A_{R,n}f\rangle
 \le\sup_{\|f\|=1}\langle |f|,A_R|f|\rangle
 \le\rho_R.
\]
This is an absolute-vector estimate, not a claim that \(A_R-A_{R,n}\) is positive semidefinite. FC-2 therefore gives every finite cut the bound \(272\rho_R^4\).

For each fixed eight-tuple of physical sites, genuine free-cylinder moment convergence and the finite moment-partition formula imply convergence of its weighted eighth cumulant, including every collision. Denote the actual limiting entry by
\[
 \mathcal U_R(i_1,\ldots,i_8)
 =-\kappa_{8,0}^{\mathrm f}
   (\sqrt{q_{R,i_1}}\sigma_{i_1},\ldots,
                         \sqrt{q_{R,i_8}}\sigma_{i_8}).
\]
Fix \(p\), a finitely supported ordered \(p\)-index input \(f\), and a finite set \(E\) of ordered \((8-p)\)-index output coordinates. All finitely many relevant sites eventually lie in \(I_n\). Pass the finite inequality
\[
 \sum_{\eta\in E}
 \left|\sum_\xi\mathcal U_{R,n}(\eta,\xi)f_\xi\right|^2
 \le272^2\rho_R^8\|f\|^2
\]
to the limit on those finitely many entries. Increase \(E\) to the complete countable output set and use monotone convergence of the nonnegative squared sums. The resulting actual infinite tensor maps every finite-support input to \(\ell^2\) with the same bound. Density of finite-support inputs then gives a unique bounded operator on the full input Hilbert space. Testing a coordinate input identifies every matrix coefficient with the displayed actual free-state cumulant. Consequently
\[
 \boxed{\quad
 \|\mathcal U_{R,p\to8-p}\|
 \le272\rho_R^4\le272,\qquad
 p=1,\ldots,7,\quad R\ge1\text{ real}.
 \quad}                                                       \tag{FC-31}
\]
Transposed cuts agree on finite-support matrix tests and hence on the extended operators. Their nonnegative entries are inherited coordinatewise. The bound neither assumes nor proves that the complete pure eight-index tensor is Hilbert--Schmidt.

This passage fixes \(R\) before taking free-box and observation-set limits. It supplies no convergence rate uniform in \(R\), constructs no infinite current or Gram law, and exchanges no positive-time derivative with an infinite-volume limit. It changes no physical source or variance.

## 8. Exact gain and remaining obligations

The new finite content is the sharp \(4\to4\) proof FC-12--13, the two-sided \(3\to5/5\to3\) closure FC-18--27, and their full fixed-real-scale extensions. Together with UF's four earlier cuts, all seven pure zero-field eighth flattenings are now accounted for in the author proof. The auxiliary polynomial \(L=(14A+3A^3/r^2)/17\) retains and pays the six open \(A^3\) branches; no covariance trace or observation-count factor is introduced.

FC-29 closes the generic signed three/five tensor pairing left outside UF's scope. This manuscript does not derive or review a complete one-physical-source tenth-energy theorem, and it uses no unpublished Development 61 argument. It also does not transfer an initial zero-field frame to actual mixed posterior fields.

In particular the actual positive-time source-cube eighth energy in Development 58, and its original weighted cumulative criterion RF39, remain unpaid by this result. No all-order heat-time Taylor expansion, uniform inverse-density bound, absolute variance budget, altered root law, or changed observation clock is substituted for that condition.

The original fixed positive amplitude and scaling dimension, unique all-real-mesh non-Gaussian field law, complete real-Schwartz moments, full scalar Osterwalder--Schrader requirements, separated-point regularity, and finite-admissible Möbius/special-conformal covariance remain unresolved as a conjunction.

### Sources, authorship and process

Exact UTF8 identities and actual read domains are in the accompanying author source JSON. Before this continuation the principal author had completely read the frozen main/source pairs for SF57, AM59 and UF60 in separate nonauthor-review tasks. Those previous verdicts are not votes on the present proof. This continuation reread the precise lower-order/marked-cut ranges and the complete SF/UF fixed-real-scale interfaces; the source record distinguishes those targeted rereads from earlier complete reads. No new external-paper proof is adopted here.

Root authorized only the two new Development 62 author paths after reporting a read-only local and remote-own-tree absence check at 2026-10-12 02:55:11 UTC, relative to remote parent a54bc0030d81a6bb68d6348e3434cc42afb17c5c. The principal author additionally checked local path absence before writing. These checks do not certify old-session backend termination or recovery of unknown unpublished work.

Every branch choice, contraction, coefficient, permutation count, Schur argument, null case and sharpness statement above was derived and checked by hand. Code was used only for text retrieval/writing, paths, UTF8/line endings, JSON and content hashes. No mathematical program, symbolic or numerical calculation, automated enumeration, matching/connectivity checker, simulation or legacy mathematical test was run. Only this new main manuscript and its new author source record are written by the principal author. Earlier files, other units, root guides and human status files remain unchanged; no Git or remote mutation is performed by this author. This package awaits a complete independent nonauthor review.

