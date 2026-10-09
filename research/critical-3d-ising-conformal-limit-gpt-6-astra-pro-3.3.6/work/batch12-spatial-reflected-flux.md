# Batch 12: the actual reflected flux and the missing susceptibility growth

**Unit:** Ising 3.3.6. **Status:** new theorem about the fixed critical nearest-neighbor model; the equivalent positive lower bound is not proved. This manuscript does not assert a scaling limit.

## 1. Law, geometry, and theorem

Let
\[
G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}^{f},
\quad q(k)=G(ke_1),\quad
\Lambda_n=[-n,n]^3\cap\mathbb Z^3,
\]
\[
\chi_\square(n)=\sum_{\Lambda_n}G(x),
\qquad B_\square(n)=\sum_{\Lambda_n}G(x)^2.
\tag{RF1}
\]
The coupling is the fixed unit nearest-neighbor coupling on \(\mathbb Z^3\); there is no changed model or source. Extend the cube sums to real radii by the same definition. Write \(\chi_E,B_E\) for the Euclidean-ball sums retained in Batch 11.

For an integer \(n\ge1\), reflect in the plane \(x_1=n\):
\[
\mathcal R_nx=(2n-x_1,x_2,x_3).
\]
Define the ordered-edge functional
\[
\mathcal F_n=
\sum_{\substack{x,y\in\Lambda_n\\y\sim x}}
 \bigl[G(x)-G(\mathcal R_nx)\bigr]\,
 G(y-\mathcal R_ny)
 =
\sum_{\substack{x,y\in\Lambda_n\\y\sim x}}
 \bigl[G(x)-G(\mathcal R_nx)\bigr]\,
 q\bigl(2(n-y_1)\bigr).
\tag{RF2}
\]
Every nearest-neighbor orientation is included. Both endpoints must lie in the closed cube. A vertex on the reflection plane has zero first difference; the second factor there is \(q(0)=1\). In particular, the near-plane terms must not be discarded or estimated using a nonexistent positive distance.

**Theorem.** There is a model-dependent constant \(C<\infty\), independent of \(n\), such that for all sufficiently large integer \(n\),
\[
0\le\mathcal F_n
\le C\,\frac{\chi_\square(n)}{n^{3/2}}\sqrt{B_\square(n)}
\le C B_\square(n).
\tag{RF3}
\]
The following three statements are equivalent:

1. For some \(a>0,n_0<\infty\), \(\mathcal F_n\ge aB_\square(n)\) for every integer \(n\ge n_0\).
2. \(B_E(R)\le C\chi_E(R)^2/R^3\) for every real \(R\ge1\), with one finite constant.
3. There exist \(c>0,\varepsilon>0\) such that
   \[
   \frac{\chi_E(R)}{\chi_E(r)}
   \ge c(R/r)^{3/2+\varepsilon}
   \qquad(1\le r\le R<\infty).
   \tag{RF4}
   \]

Under these equivalent conditions,
\[
\mathcal F_n\asymp B_\square(n)
\asymp \frac{\chi_\square(n)^2}{n^3}.
\tag{RF5}
\]
All constants can depend on the fixed model and on the assumed constants in the equivalent conditions. They do not depend on either scale. Statement 3 is a uniform relative estimate, not an absolute lower bound at one origin scale.

## 2. Retained inputs and exact source scope

The following inputs have already been proved or independently reconstructed in this unit:

* [Batch 11, GO15–GO16](batch11-spatial-global-observers.md):
  \[
  \chi_E(L)\le C(L/r)^2\chi_E(r)\quad(L\ge r\ge1),\qquad
  G(x)\le C\chi_E(|x|)/|x|^3.
  \tag{RF6}
  \]
  Combining them directly gives the source-free version of GO17:
  \[
  G(x)\le C\frac{\chi_E(r)}{r^2|x|}
  \quad(|x|\ge r\ge1).
  \tag{RF7}
  \]
  Thus no Gaussian source is inserted into this manuscript.
* The MMS comparison has the direction
  \[
  q(\|x\|_1)\le G(x)\le q(\|x\|_\infty),
  \quad q(k+1)\le q(k).
  \tag{RF8}
  \]
  The fixed primary source is Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/pdf/1912.07973v4), Proposition 5.1, (5.3).
* [Batch 11, HG1–HG16](batch11-spatial-growth-criterion.md) proves the equivalence of statements 2 and 3, including every real scale pair and eventual-to-global extension. That Hardy equivalence is used here, not reproved.
* Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.2, (1.12), gives
  \[
  \mathcal F_n\ge c>0
  \tag{RF9}
  \]
  at the critical endpoint for all eligible large \(n\), since \(L(\beta_c)=\infty\). The fixed \(\beta_c\) factor is absorbed into \(c\). Its Section 2 reflected-current identity, Lemma 2.3, also gives
  \[
  G(x)-G(\mathcal R_nx)\ge0\quad(x_1\le n).
  \tag{RF10}
  \]
  These are properties of the original critical Ising law. The inequality (RF9) is background motivation; it is not needed for the equivalence proof.

For the derivative estimate below, we use only the positive **quadratic** spectral measure of Aizenman–Duminil-Copin, Proposition 5.3, (5.16)–(5.17), and its Appendix A.3 proof. We do not assign a positive spectral measure to a general off-axis entry. The same repair of the off-axis shorthand was recorded in the peer review archived in [the fixed Batch 12 intake](../input/batch12-spatial-peer-bubble.json). Its use is credited; the needed estimate is reconstructed in Section 3.

The same archive contains the complete Ising 3.3.3 manuscript and review for the already established critical bound
\[
B_\square(R)\ge c\log(2+R).
\tag{RF11}
\]
The source is peer manuscript H2, with proof H5–H15, at commit b30254c00b4bf9e5e6e52951ba0e11b69f0fa8d9. The Hardy-operator proof has been independently checked in this intake. We use (RF11) only to quantify the size of the remaining gap in Section 6; it is not a new result of this unit.

## 3. A uniform off-axis finite-difference estimate

Fix \(z\in\mathbb Z^2\), and write
\[
v_j=G((j,z)),\qquad w_j=q(j)+v_j,\quad j\ge0.
\]
For \(z\ne0\), the transverse test function \(\delta_0+\delta_z\) in the positive quadratic spectral statement has correlation \(2w_j\), by translation and reflection symmetry. Consequently
\[
w_j=\int_{[0,1]}t^j\,d\mu_z(t),
\qquad \mu_z([0,1])=1+G((0,z))\le2.
\tag{RF12}
\]
For \(z=0\), the corresponding axial test gives the same assertion with \(w_j=2q(j)\). Initially the proposition applies at \(\beta<\beta_c\). Its mass identity (5.16) bounds these measures uniformly. Weak compactness on \([0,1]\), followed by pointwise convergence of the free correlations as \(\beta\uparrow\beta_c\), gives (RF12) at the endpoint. Each monomial is continuous, including the zeroth one. The exact mass identity is used; no generic bound on arbitrary transverse test functions is needed.

For every \(j\ge1\) and \(0\le t\le1\),
\[
j\,t^j(1-t)\le C t^{\lfloor j/2\rfloor}.
\]
Indeed, factor out \(t^{\lfloor j/2\rfloor}\) and maximize
\(j(1-t)t^{j-\lfloor j/2\rfloor}\). As \(q(j)\) decreases,
\[
\begin{split}
v_j-v_{j+1}
&=(w_j-w_{j+1})-(q(j)-q(j+1))\\
&\le \frac{C}{j}\,w_{\lfloor j/2\rfloor}
\le \frac{C}{j}\,q(\lfloor j/2\rfloor).
\end{split}
\tag{RF13}
\]
The last step uses \(v_k\le q(k)\), which follows from (RF8), since
\(\|(k,z)\|_\infty\ge k\). Positivity of the measure for \(v\) was never asserted.

If \(n\ge8\) and \(n/2<x_1\le n\), telescope (RF13) from \(x_1\) to \(2n-x_1\), keeping \(z=(x_2,x_3)\) fixed. Every summation index is at least \(n/2\). Thus
\[
0\le G(x)-G(\mathcal R_nx)
\le C\frac{n-x_1}{n}\,q(\lfloor n/4\rfloor).
\tag{RF14}
\]
The lower inequality is (RF10), and the upper bound is uniform in the transverse coordinates. When \(x_1=n\), both sides are zero.

## 4. Proof of the upper comparison

Set \(m=\lfloor n/4\rfloor\). Split the ordered sum (RF2) according to \(x_1\le n/2\) or \(x_1>n/2\).

In the first part, \(y_1\le x_1+1\le n/2+1\), so
\(2(n-y_1)\ge n-2\ge m\). The first difference is at most \(G(x)\), and each \(x\) has at most six permitted neighbors. This part is bounded by
\[
6q(m)\chi_\square(n).
\]

In the second part, put \(h=n-x_1\) and \(t=n-y_1\).
Then \(t\ge0\), \(|t-h|\le1\), and \(h\le t+1\). There are at most
\(C n^2\) vertices per slab and six choices of neighbor. By (RF14) and axial monotonicity \(q(2t)\le q(t)\), this part is at most
\[
C n q(m)\sum_{t=0}^{n}(t+2)q(t).
\]
This bound includes \(t=0\). We have proved
\[
\mathcal F_n\le Cq(m)
\left[\chi_\square(n)+n\sum_{k=0}^{n}(k+2)q(k)\right].
\tag{RF15}
\]

The \(\ell^1\)-sphere of integer radius \(k\ge1\) has \(4k^2+2\) vertices and is contained in \(\Lambda_n\) for \(k\le n\). By the lower MMS comparison,
\[
\sum_{k=0}^{n}(k+1)^2q(k)^2\le C B_\square(n).
\]
Consequently,
\[
\sum_{k=0}^{n}(k+2)q(k)\le C\sqrt n\sqrt{B_\square(n)},
\qquad
\chi_\square(n)\le C n^{3/2}\sqrt{B_\square(n)}.
\tag{RF16}
\]
The second inequality is ordinary Cauchy–Schwarz on the cube.

There are at least \(c n^3\) lattice points with \(\|x\|_1\le m\) when \(n\ge8\), with a smaller fixed constant covering the first few values. On that set, \(G(x)\ge q(m)\). Thus
\[
q(m)\le C\chi_\square(n)/n^3.
\tag{RF17}
\]
Substitution of (RF16)–(RF17) in (RF15) proves the first upper bound in (RF3); the second follows from the second inequality of (RF16).

If statement 1 holds, (RF3) gives
\[
B_\square(n)\le C_a\chi_\square(n)^2/n^3
\tag{RF18}
\]
for all sufficiently large integers. Real cube radii change these estimates only by fixed constants, using monotonicity and (RF6). Moreover,
\[
\chi_E(R)\le\chi_\square(R)\le\chi_E(\sqrt3R)
\le C\chi_E(R),
\]
and similarly the anti-concentration inequalities for \(B_E\) and \(B_\square\) imply each other by inclusion and the displayed comparison for \(\chi\). For example,
\(B_E(R)\le B_\square(R)\) proves one direction; for the other use
\(B_\square(R)\le B_E(\sqrt3R)\).
Finite bounded scales are absorbed using \(1\le\chi_E(R)\) and the finite number of lattice sites in a fixed ball. Hence statement 2 follows, and Batch 11 HG gives statement 3.

## 5. Proof of the converse

Assume statement 3, and therefore statement 2 by the retained HG theorem. The same strict relative lower growth holds for \(\chi_\square\), because it is uniformly comparable with \(\chi_E\) at each scale by (RF6).

Choose a fixed large integer \(L_0>3\) such that, for all \(n\ge1\),
\[
\chi_\square(L_0n)\ge2\chi_\square(3n).
\]
Such an \(L_0\) exists from the uniform ratio lower bound. On
\(\Lambda_{L_0n}\setminus\Lambda_{3n}\), the upper MMS comparison gives \(G(x)\le q(3n)\). Counting these sites yields
\[
q(3n)\ge
\frac{\chi_\square(L_0n)-\chi_\square(3n)}
{|\Lambda_{L_0n}|}
\ge c\,\frac{\chi_\square(n)}{n^3}.
\tag{RF19}
\]
The constant may depend on \(L_0\), but not on \(n\).

Next choose a fixed integer \(L\) sufficiently large, independently of \(n\), and put \(r=\lfloor n/L\rfloor\), restricting initially to \(n\ge2L\). If \(x\in\Lambda_r\), then \(|\mathcal R_nx|\ge n\). Equation (RF7) therefore gives
\[
\sum_{x\in\Lambda_r}G(\mathcal R_nx)
\le C r^3\,\frac{\chi_E(r)}{r^2n}
\le C\frac{r}{n}\chi_\square(r)
\le \frac12\chi_\square(r),
\]
after fixing \(L\) large enough. Thus
\[
\sum_{x\in\Lambda_r}
 [G(x)-G(\mathcal R_nx)]
\ge\frac12\chi_\square(r).
\tag{RF20}
\]

In (RF2), retain only the ordered edges \(y=x+e_2\) for \(x\in\Lambda_r\). They lie inside \(\Lambda_n\), and
\(0\le2(n-x_1)\le3n\). Nonnegativity (RF10) permits deletion of all other terms. By (RF19)–(RF20),
\[
\mathcal F_n\ge\frac12q(3n)\chi_\square(r)
\ge c\frac{\chi_\square(n)\chi_\square(r)}{n^3}.
\]
Finally, (RF6) and norm inclusions imply
\[
\chi_\square(n)
\le \chi_E(\sqrt3n)
\le C(n/r)^2\chi_E(r)
\le C(n/r)^2\chi_\square(r).
\]
Here \(n/r\le2L\), so \(\chi_\square(r)\ge c_L\chi_\square(n)\). It follows that
\[
\mathcal F_n\ge c\frac{\chi_\square(n)^2}{n^3}
\ge c' B_\square(n).
\tag{RF21}
\]
The final inequality is statement 2 transferred to cubes. This proves statement 1 for all sufficiently large integers. Equation (RF5) now follows from (RF3), (RF21), and Cauchy–Schwarz.

## 6. Meaning of the reduction and remaining work

The actual current argument of Duminil-Copin–Panis supplies a fixed positive lower bound on \(\mathcal F_n\). The missing lower bound is a fixed positive fraction of \(B_\square(n)\). The peer result (RF11) shows that this denominator is at least logarithmically unbounded. Therefore merely improving the fixed constant in the existing endpoint estimate does not establish statement 1.

The companion [spectral endpoint calibration](batch12-spatial-spectral-endpoint.md) constructs a lattice covariance with the relevant positivity, reflection positivity, MMS, infrared, and endpoint reflected-flux bounds, but with
\(\mathcal F_n\asymp1\), \(B_\square(n)\asymp\log n\), and
\(\chi_\square(n)\asymp n^{3/2}\). It does not identify that covariance with the actual Ising law. Its role is to delimit the force of the listed two-point inputs.

This theorem gives a new interface to the original reflected-current geometry. It neither proves the ratio in statement 1 positive nor replaces a missing nearest-neighbor Ising mechanism by a spectral assumption. A useful next attempt would need an additional lower contribution in that geometry that accumulates on the bubble scale, with its overlap and current conditioning controlled. No such accumulation estimate is claimed here.

## 7. Provenance and audit boundary

The fixed primary versions above were checked specifically for their used statements. For Duminil-Copin–Panis v2, the read scope includes Theorems 1.2, 1.3, 1.5, 1.8, Remark 1.9, and the Ising reflected-switching and random-set proof in Section 2; the Griffiths–Simon extension is not an input. For Aizenman–Duminil-Copin v4, the adopted positive-quadratic statement and its full Appendix A.3 transfer-matrix proof were checked; Batch 11 already reconstructed the separate sliding-scale application.

The peer intake includes exact commit, paths, complete text, computed Git blob identifiers, SHA256 hashes, and read/adoption scope. It is not counted as the independent review of this new manuscript. All new implications (RF3), (RF18)–(RF21), and the resulting reflected-flux equivalence await a separate complete nonparticipant review.
