# B12 complete nonparticipant review: the actual reflected flux

Reviewer: linear/cycle contributor. Unit: Ising 3.3.6. Date: 2026-10-09 UTC.

**Verdict: PASS.** This review covers the complete [reflected-flux manuscript](../work/batch12-spatial-reflected-flux.md), Sections 1–7 and RF1–RF21, including the theorem's scale quantifiers, boundary convention, provenance and limitations. The reviewed frozen SHA256 is `f5dc52ec013655c0d2a986280a1ade803af520f760b1c03113592d0313c33a08`. Direct byte hashing agrees. No correction or manuscript modification is requested.

## 1. Independence, accepted dependencies and source inspection

The reviewer did not participate in developing RF1–RF21. The manuscript was assigned after its mathematical freeze. The new proof has been independently reconstructed below; its conclusion is not inferred from an author's summary, a numerical fit or another review's verdict.

Two accepted B11 inputs retain their previous status:

| Input | Frozen SHA256 | Exact use |
| --- | --- | --- |
| [Global observer manuscript](../work/batch11-spatial-global-observers.md), GO15–GO16 | `ae91d66afb3af76438ad4ba5e76dfdab04c6bb6251fee23a99250deff8918081` | Sliding susceptibility upper bound and the physical pointwise response bound |
| [Growth criterion](../work/batch11-spatial-growth-criterion.md), HG1–HG16 | `edbae054deece1a4550a0482307f4ae37c8a88bb7da5b22d1c0e9515a0ff08e0` | Equivalence of bubble anti-concentration with one uniform relative growth exponent strictly above \(3/2\) |

The full HG manuscript was read to verify the imported quantifiers and its eventual-to-global extension. This does not create another independent review of its old proof. GO was already inspected in B11; its displayed physical inequalities, rather than a Gaussian-source interpretation, are the dependencies here.

The fixed primary versions were reopened: [Aizenman–Duminil-Copin, 1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Proposition 5.3 and the full Appendix A.3 argument, and [Duminil-Copin–Panis, 2404.05700v2](https://arxiv.org/html/2404.05700v2), Definition 1.1, Theorems 1.2–1.3 and their relevant reflected-current proofs, especially Lemmas 2.3–2.5. The adopted spectral statement is a positive quadratic measure with its exact zeroth moment. The reflected sum has both ordered endpoints inside the closed cube. Criticality removes the sharp-length cutoff. No Griffiths–Simon extension or subcritical scale enlargement is needed here.

The [peer archive](../input/batch12-spatial-peer-bubble.json) was read for the credited log-bubble consequence and spectral repair. Its author text has SHA256 `3ee408346c6e3a7f8882b1a16e6b8a5f4cb12cc6a6f82d516772c6e71fc33669` and Git blob `fc7b6a9e885b49b49d32bb7dbfece789aa22b1da`; its review has SHA256 `eb0e9f21c17d3082131113f2e1d7cc3785827ce571db237daff74fa3b6529b25` and Git blob `1ac8e108bdd66cf4eb26aabae48a1ec70af15276`. These identifiers were recomputed from the archived complete text. Both belong to the stated intake commit `b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9`. The peer review discloses participation in its development and is not counted as an additional nonparticipant vote. Only H2 with proof H5–H15 is used by RF; neither its annular conclusion nor its matrix consequence is needed.

## 2. The physical law, positivity and the off-axis repair

All correlations in RF are observations of the same infinite-volume critical free law on \(\mathbb Z^3\). Restricting their summation to a cube does not replace that law by a finite-volume free measure. Translation invariance gives the second factor exactly \(q(2(n-y_1))\), including value one when \(y_1=n\). Reversing an edge creates a separate permitted term; no factor of two has been silently removed.

For the nonnegative first difference, one can work in a finite free domain symmetric about the reflecting plane. The reflected switching identity changes sources \(\{0,x\}\) to \(\{0,\mathcal R_nx\}\) on the event that the folded component reaches the plane. Under the latter source set a connecting path necessarily reaches that plane. Consequently the difference of the two correlation numerators is the nonnegative weight of the complementary event under sources \(\{0,x\}\). Coincident sources are interpreted by parity, and a point on the plane has zero difference. Exhausting symmetric domains passes this correlation inequality to the fixed free state; no nonlocal current event needs to survive that limit.

The off-axis spectral step has the correct object and normalization. For \(z\ne0\), the quadratic transverse test \(\delta_0+\delta_z\) has longitudinal correlation

\[
2q(j)+G((j,z))+G((j,-z))=2(q(j)+v_j).
\]

Thus division of its positive measure by two produces RF12, with mass \(1+G((0,z))\le2\). At \(z=0\), use twice the axial measure rather than identifying the two-delta formula with a unit test. The critical passage is legitimate on the compact interval \([0,1]\): bounded exact masses give a weakly convergent subsequence, and every integer monomial, including the zeroth one, is continuous. The free two-point correlations converge from below in \(\beta\); equivalently, finite-volume continuity and monotone exhaustion permit interchanging the two suprema. No Fourier transform at criticality is needed in this step.

The scalar estimate follows directly after factoring out \(t^{\lfloor j/2\rfloor}\): with \(m=j-\lfloor j/2\rfloor\ge j/2\), the maximum of \(j(1-t)t^m\) is uniformly bounded. Integrating and subtracting the nonnegative axial increment gives

\[
v_j-v_{j+1}\le Cj^{-1}(q(\lfloor j/2\rfloor)+v_{\lfloor j/2\rfloor})
\le Cj^{-1}q(\lfloor j/2\rfloor).
\]

This is only an upper bound for the off-axis increment. It assigns no positive measure to \(v_j\) itself and does not require that increment to be nonnegative. Telescoping from \(x_1\) to \(2n-x_1\), with \(x_1>n/2\), uses at most \(2(n-x_1)\) increments, all with indices at least \(n/2\). Their half-indices are at least \(\lfloor n/4\rfloor\). This proves RF14 uniformly in the transverse displacement. The endpoint \(x_1=n\) is an empty telescoping sum.

## 3. Complete upper estimate, especially the plane-adjacent terms

Let \(m=\lfloor n/4\rfloor\). In the far part \(x_1\le n/2\), each permitted neighbor has \(2(n-y_1)\ge n-2\ge m\), while the first difference is at most \(G(x)\). Six possible neighbors therefore cost at most \(6q(m)\chi_\square(n)\).

In the near part, the integer variables \(h=n-x_1\) and \(t=n-y_1\) obey \(t\ge0\), \(|t-h|\le1\), and \(h\le t+1\). The first difference costs \(Chq(m)/n\). At fixed \(t\), at most a constant times \(n^2\) ordered edges occur: there are at most three adjacent \(x_1\) values and only six orientations. Enlarging \(t+1\) to \(t+2\) gives the near contribution in RF15. When \(t=0\), one has \(h\le1\); the bound retains its possible nonzero contribution with \(q(0)=1\). Terms with \(h=0\) have zero first factor. Neither case invokes a decay estimate at positive distance zero.

The two shell uses in RF16–RF17 have the required directions. The \(\ell^1\) sphere at radius \(k\ge1\) contains \(4k^2+2\) sites, lies inside the radius-\(n\) cube for \(k\le n\), and contributes at least \((4k^2+2)q(k)^2\) to its bubble. The onsite term supplies \(k=0\). Cauchy–Schwarz on this axial sum gives

\[
\sum_{k=0}^n(k+2)q(k)\le C\sqrt n\sqrt{B_\square(n)}.
\]

Independent Cauchy–Schwarz on the cube gives \(\chi_\square(n)\le Cn^{3/2}\sqrt{B_\square(n)}\). Conversely, a positive fraction of \(n^3\) sites have \(\ell^1\) norm at most \(m\), where \(G\ge q(m)\); hence \(q(m)\le C\chi_\square(n)/n^3\). The finite initial range is covered by a fixed constant. Substitution gives exactly

\[
\mathcal F_n\le C\chi_\square(n)n^{-3/2}\sqrt{B_\square(n)}\le CB_\square(n).
\]

Every constant remains independent of \(n\). The first bound has not lost the susceptibility factor to a coarse infrared estimate.

## 4. Both directions of the equivalence and all scale quantifiers

If \(\mathcal F_n\ge aB_\square(n)\) eventually, division by the positive square root of the bubble in the first upper bound gives RF18. Integer rounding preserves this eventual estimate for real cube radii: a real cube is its floor-radius cube, and the large radii are comparable. Norm inclusion and the accepted sliding upper bound compare \(\chi_E(R)\), \(\chi_\square(R)\) and \(\chi_E(\sqrt3R)\) by fixed constants. Applying the bubble estimate at the appropriately larger ball or cube therefore transfers anti-concentration in both directions. On any bounded interval, the sums are finite and at least one. This proves the all-real-scale statement 2, after which HG supplies statement 3 with one pair of uniform constants.

For the converse, statement 3 first gives the same relative growth for cube sums, since their comparison with ball sums is uniform. Choose one \(L_0>3\) so that \(\chi_\square(L_0n)\ge2\chi_\square(3n)\) for every \(n\). The mass in the intervening annulus is then at least \(\chi_\square(3n)\ge\chi_\square(n)\). The upper MMS bound puts every annular correlation below \(q(3n)\). Its volume is \(O(L_0^3n^3)\), proving RF19 with a constant depending only on this fixed \(L_0\).

RF7 follows from GO15–GO16 by substituting the sliding susceptibility bound at radius \(|x|\); it involves no source. On \(x\in\Lambda_r\), \(r=\lfloor n/L\rfloor\), every reflected point is at Euclidean distance at least \(n\). Summing RF7 with reference radius \(r\ge1\) gives at most \(C(r/n)\chi_E(r)\le C(r/n)\chi_\square(r)\). One fixed sufficiently large \(L\) makes this at most half the inner susceptibility. This proves RF20, with \(n\ge2L\) guaranteeing the needed floor bounds.

All edges \(y=x+e_2\) for \(x\in\Lambda_r\) are internal to the large cube. Their second factor is at least \(q(3n)\), because \(2(n-x_1)\le3n\). Nonnegativity permits retaining precisely these edges. Finally the sliding upper estimate gives \(\chi_\square(r)\ge c_L\chi_\square(n)\), since \(n/r\le2L\). Combining these facts proves the first inequality in RF21. The second is the assumed anti-concentration transferred to cubes. Hence statement 1 holds for every sufficiently large integer, rather than merely on a favorable sequence. Combining with cube Cauchy–Schwarz gives all three comparisons in RF5.

## 5. The peer lower bound and the exact unresolved statement

The quoted logarithmic lower bound was checked at its used level. Put \(a_k=(k+1)q(k)\). The critical axial inequality and the upper MMS cube shells give \(c/n\le a_n(Ka)_n\), where \(K_{nk}=n^{-1}{\bf1}_{k\le4n}\). The weight \((k+1)^{-1/2}\) yields uniform row and column Schur bounds, including the zero column. Summing the unsquared inequality and using the resulting \(\ell^2\) bound gives \(\sum_{k\le4N}a_k^2\ge c\log N-C\). The lower MMS \(\ell^1\) shells place this sum below \(B_\square(4N)\). This verifies precisely the consequence attributed to the peer, including real-radius extension. It is not newly credited to this unit.

Accordingly, the existing constant lower bound for \(\mathcal F_n\) cannot pay the unbounded bubble denominator by merely increasing that constant. RF establishes a new equivalence for the actual law; it does not establish any of its three positive conditions. The companion auxiliary endpoint construction has been reviewed separately and is not a physical-law premise of the equivalence. No current intersection bound, non-Gaussian field limit, all-mesh limit or conformal covariance is proved here.

This is a complete nonparticipant review of RF1–RF21. No graph scan, old checker or unrelated proof verification was repeated. The frozen mathematical manuscript is unchanged.
