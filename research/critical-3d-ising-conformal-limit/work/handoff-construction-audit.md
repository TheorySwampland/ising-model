# Candidate construction and regulator audit

Written 2026-10-02 after reading [ENTRY.md](../ENTRY.md), the [exact problem](../input/problem.md), and all three [handoff references](../handoff/README.md). The handoff contains useful obstruction arguments, but none constructs a limit of the specified critical nearest-neighbor Ising measure or refutes that limit. This note checks the main construction arguments, extends the exclusion to countable homogeneous local Wick series, and supplies quantitative fourth-moment stability and multiplicative-regulator obstructions. No novelty claim is made.

## Applicable Ising input

Every field limit considered here is centered by spin-flip symmetry. For a nonnegative real compactly supported smooth test \(f\), write \(X=\Phi(f)\) and \(v=\mathbb EX^2\). The inherited Ising pairing inequality gives

\[
\mathbb EX^{2m}\le (2m-1)!!\,v^m,
\qquad
\kappa_4(X)=\mathbb EX^4-3v^2\le0.
\tag{1}
\]

The required moment passage is justified for the actual normalized Ising family in [the compactness proof](compactness-route.md). The resulting exponential-square estimate is

\[
\mathbb E e^{tX^2}
\le \sum_{m=0}^{\infty}\frac{t^m(2m-1)!!v^m}{m!}
=(1-2tv)^{-1/2},
\qquad 0\le t<(2v)^{-1}.
\tag{2}
\]

When \(v=0\), \(X=0\) almost surely and the statement has its evident interpretation. Only positive tests have been used. None of these inequalities supplies the strict negative fourth cumulant needed to select a non-Gaussian limit.

## Checked construction exclusion

The [candidate handoff](../handoff/candidate-construction.md) establishes three distinct exclusions, each with its own assumption.

* If the conditional law given a latent variable \(H\) is centered Gaussian, then \(\mathbb EX^4=3\mathbb E Q_H^2\), where \(Q_H=\mathbb E[X^2\mid H]\). Equation (1) forces \(\operatorname{Var}Q_H=0\). Apply this to a countable dense family of positive tests and their sums, then polarize and use covariance continuity. The conditional covariance is deterministic, so the complete law is Gaussian. This checks the random-amplitude and random-orientation exclusions without assuming rotation invariance beforehand.
* If all finite-dimensional distributions are infinitely divisible with finite fourth moments, their Lévy measures have nonnegative fourth cumulants along each positive coordinate. Equation (1) forces the one-dimensional Lévy measure to vanish. The vector Lévy measure is then supported on the intersection of all coordinate hyperplanes, which is \(\{0\}\), and therefore vanishes. Positive compact tests span the compact test space; approximation extends Gaussianity to Schwartz tests.
* If a positive smear belongs to a finite sum of Wiener chaoses, its projection onto a suitable one-dimensional Gaussian direction is a polynomial of the same highest nonzero degree. A degree of at least two contradicts (2) by conditional Jensen. This uses the projection identity recorded in [Malicet–Nourdin–Peccati–Poly, §3.5](https://arxiv.org/pdf/1503.02154); it can also be derived directly by orthogonal projection of the symmetric chaos kernel onto the tensor power of that direction.

For the last point, if \(X=\sum_{q=0}^{Q}I_q(u_q)\) and \(u_Q\ne0\), polarization gives a unit direction \(h\) with \(\langle u_Q,h^{\otimes Q}\rangle\ne0\). Thus, for \(Z=W(h)\),

\[
\mathbb E[X\mid Z]
=\sum_{q=0}^{Q}\langle u_q,h^{\otimes q}\rangle H_q(Z)
=P(Z).
\]

If \(Q\ge2\), the Gaussian integral of \(e^{tP(Z)^2}\) diverges for every \(t>0\). This contradicts \(\mathbb Ee^{tP(Z)^2}\le\mathbb Ee^{tX^2}\). Consequently \(X\) is affine Gaussian, and centering removes its constant part.

In particular, the field exclusion needs no common finite chaos-degree bound over all tests. On a common Gaussian probability space, each nonnegative compact smear can have its own finite degree: the argument puts each of them in first chaos, differences give every real compact smear, and Schwartz approximation finishes the field statement. The conclusion does not exclude infinite-chaos constructions. It also does not assert that arbitrary limits of finite-chaos laws have a common finite-chaos representation.

Conditional centering in the first exclusion is essential. For independent standard Gaussian \(Z\) and fair sign \(\varepsilon\),

\[
Y=bZ+a\varepsilon,\qquad a\ne0,
\]

is a non-Gaussian mixture of Gaussian locations, with \(\kappa_4(Y)=-2a^4\). Its odd moments vanish, and expanding each even moment using independence and \(\mathbb E\varepsilon^{2j}=1\le(2j-1)!!\) proves all the bounds in (1), with \(v=a^2+b^2\). Thus the positive-test inequalities do not exclude general Gaussian location mixtures. This is a scalar logical counterexample, not an Ising field or a counterexample to the research problem.

## Homogeneous Wick series

Exact homogeneity closes one particular infinite-chaos loophole. Suppose \(\Phi\) is a centered derivative-free local Wick series over finitely or countably many independent centered homogeneous Gaussian sectors, each with dimension \(\delta_j>0\). Assume every component exists after smearing, the series converges in \(L^2\) for every compact smooth test, and each component has its canonical scaling law. For a finitely supported multi-index \(q\ne0\), write its component as \(\Phi_q\), its Gaussian degree as \(|q|\), and its physical dimension as

\[
\alpha_q=\sum_jq_j\delta_j.
\]

Different multi-index sectors are orthogonal in \(L^2\). If the covariance of the complete field is homogeneous of dimension \(\Delta>0\), then, with \(f_t(x)=t^{-3}f(x/t)\),

\[
\sum_qt^{-2\alpha_q}v_q(f)
=\mathbb E\Phi(f_t)^2
=t^{-2\Delta}\mathbb E\Phi(f)^2,
\qquad
v_q(f)=\mathbb E\Phi_q(f)^2\ge0.
\tag{H1}
\]

For a fixed \(q\), positivity gives

\[
v_q(f)\le t^{2(\alpha_q-\Delta)}\mathbb E\Phi(f)^2
\quad\text{for every }t>0.
\]

Let \(t\downarrow0\) if \(\alpha_q>\Delta\), and \(t\uparrow\infty\) if \(\alpha_q<\Delta\). Both cases force \(v_q(f)=0\). Every surviving component therefore has \(\alpha_q=\Delta\).

First suppose \(\delta_*:=\inf_j\delta_j>0\). Every surviving degree then satisfies

\[
|q|\le\Delta/\delta_*.
\tag{H2}
\]

Consequently each smear belongs to a finite sum of total Wiener chaoses, despite the series potentially having infinitely many sector labels. Equation (2) then forces Gaussianity.

No uniform positive lower bound on the dimensions is actually needed. Let \(\mathcal G_M\) be the sigma algebra generated by the first \(M\) complete Gaussian sectors and set \(F_M=\mathbb E[\Phi(f)\mid\mathcal G_M]\), with \(f\ge0\). Conditional expectation retains exactly the multi-indices supported on those sectors. Each retained component has weight \(\Delta\), so its degree is at most \(\Delta/\min_{j\le M}\delta_j<\infty\). Moreover,

\[
\mathbb Ee^{sF_M^2}\le\mathbb Ee^{s\Phi(f)^2}<\infty
\]

for a fixed small positive \(s\), by conditional Jensen and (2). The finite-chaos argument puts every \(F_M\) in first chaos. The martingale convergence \(F_M\to\Phi(f)\) in \(L^2\), and closedness of first chaos, therefore put \(\Phi(f)\) in first chaos. Positive compact tests again suffice to identify the entire field as Gaussian.

Thus even a countable \(L^2\)-convergent derivative-free Wick series of positive-dimension Gaussian fields cannot evade the Ising obstruction while retaining exact covariance homogeneity. Orthogonality of the independent sectors and canonical local scaling are substantive assumptions. This does not exclude a general infinite-chaos representation, nonlocal kernels with separate scaling, zero-dimension or logarithmically scaling Gaussian fields, or derivative series: distinct derivative orders within one chaos sector need not be orthogonal.

## Quantitative homogeneous-polynomial statement

The local-Wick proof in the handoff is valid for the centered fields relevant to the target. Centering should be explicit: homogeneity of a covariance alone does not give the displayed scaling law for an uncentered \(L^2\) norm. For independent centered Gaussian bases of positive physical dimensions \(\delta_j\), a centered finite local differential Wick polynomial decomposes into scaling weights

\[
\alpha=\sum_jq_j\delta_j+N,
\]

where \(N\) is total derivative order. Homogeneous covariance of dimension \(0<\Delta<1\) eliminates every nonzero weight except \(\Delta\): examine the largest and smallest powers in the squared norm under dilations. Positivity of all \(\delta_j\) then excludes derivatives. For the weighted Ornstein–Uhlenbeck generator \(L=\sum_j\delta_jL_j\), every centered smear \(F\) consequently satisfies

\[
LF=-\Delta F.
\tag{3}
\]

The Gaussian sectors may each be infinite dimensional. Their finite chaos expansions ensure all moments and the required integration-by-parts identities; finite-dimensional projections followed by convergence give the same formulas.

Here is a quantitative extension. More generally, assume (3) for an ergodic weighted Gaussian Ornstein–Uhlenbeck generator, so its zero eigenspace consists of constants, and assume \(F^2\) has a finite spectral decomposition supported in \([0,2\Delta]\) for \(-L\). A finite weighted Wick polynomial of weight \(\Delta\) has this property because each Wick contraction removes a nonnegative weight. Write

\[
v=\mathbb EF^2>0,\quad
a_\kappa=\|J_\kappa(F^2)\|_2^2,\quad
\Gamma(F)=\tfrac12(L+2\Delta)F^2.
\]

The diffusion chain rule and Gaussian integration by parts give

\[
\begin{aligned}
\sum_\kappa\kappa a_\kappa
&=-\mathbb E[F^2L(F^2)]
=4\mathbb E[F^2\Gamma(F)]
=\frac{4\Delta}{3}\mathbb EF^4,\\
\kappa_4(F)
&=\frac{3}{2\Delta}
\sum_{\kappa>0}(2\Delta-\kappa)a_\kappa\ge0,\\
\operatorname{Var}\Gamma(F)
&=\frac14\sum_{\kappa>0}(2\Delta-\kappa)^2a_\kappa
\le\frac{\Delta^2}{3}\kappa_4(F).
\end{aligned}
\tag{4}
\]

The identity in the second line includes the constant projection \(J_0(F^2)=v\) when eliminating the first line. In the last line use \(0\le2\Delta-\kappa\le2\Delta\).

Let \(\varphi(t)=\mathbb Ee^{itF}\). Applying integration by parts to \(e^{itF}\) yields

\[
\varphi'(t)+vt\varphi(t)
=-\frac{t}{\Delta}
\mathbb E[(\Gamma(F)-\Delta v)e^{itF}].
\]

Cauchy–Schwarz, (4), and the integrating factor \(e^{vt^2/2}\) give, for every real \(t\),

\[
\boxed{
\left|\mathbb Ee^{itF}-e^{-vt^2/2}\right|
\le\frac{\sqrt{\kappa_4(F)/3}}{v}
\left(1-e^{-vt^2/2}\right).
}
\tag{5}
\]

This provides a stable version of the obstruction. If \(F_n\) satisfies these hypotheses and \(\kappa_4(F_n)/(\mathbb EF_n^2)^2\to0\), then the standardized variables converge in law to a standard Gaussian. No common chaos degree or common value of \(\Delta\) is needed for this assertion. Moment convergence still requires separate uniform integrability if the degrees vary.

For an exact Ising candidate, (1) and (4) force \(\kappa_4(F)=0\), and (5) immediately identifies each positive smear as Gaussian. For an approximate construction, a vanishing standardized fourth excess already forces Gaussianization whenever the spectral hypotheses above remain exact. Neither statement supplies a representation of the actual Ising limit by such Gaussian polynomials.

## Multiplicative regulator obstruction

The [Coulomb handoff](../handoff/coulomb-point-insertion.md) states a regulator limitation without proof. The following verifies a precise version using the positive mass representation already proved in [the radial covariance note](radial-mass-representation.md).

Assume an auxiliary translation-invariant scalar field has a radial second-moment kernel, away from coincidence, of the form

\[
D(r)=b+\frac1{4\pi r}\int_{[0,\infty)}e^{-mr}\,d\mu(m),
\quad b\ge0,\quad\mu\ge0,
\quad\int\frac{d\mu(m)}{1+m^2}<\infty.
\tag{6}
\]

The term \(b\) is a possible spatially constant mode; it includes the square of a constant mean. The integral is finite at every positive \(r\). This is the positive Yukawa-mixture class of Euclidean scalar covariances with the stated spectral regularity. Reflection positivity without these representation hypotheses is not silently substituted for (6). Contact terms, if present in a larger distributional covariance, do not change the following off-diagonal argument.

For \(b=0\), direct differentiation, or comparison of the nonnegative integrands, gives

\[
rD(r)\ge RD(R),\qquad 0<r<R.
\tag{7}
\]

Indeed \(rD(r)\) is completely monotone. Let \(\epsilon=\max\{|D(r)-1|,|D(R)-1|\}\). Equation (7) implies

\[
R(1-\epsilon)\le RD(R)\le rD(r)\le r(1+\epsilon),
\]

and hence the scale-independent obstruction

\[
\boxed{
\max\{|D(r)-1|,|D(R)-1|\}
\ge\frac{R-r}{R+r}.
}
\tag{8}
\]

Thus zero-mode-free covariances in this class cannot approximate the identity multiplier even at two fixed distinct radii. This is stronger than merely observing that each individual kernel eventually decays.

To connect this with the contemplated regularization, take a centered Coulomb field with covariance \(C(r)=c/r\), \(c>0\), independent of the auxiliary multiplier. Whenever their product exists as a random distribution and its second moment factors as expected, its covariance away from coincidence is

\[
C_{\mathrm{prod}}(r)=\frac c rD(r).
\tag{9}
\]

The [bounded point-insertion lemma](euclidean-tangent-field.md#an-integrable-tail-point-insertion-lemma) requires a radially integrable far-tail envelope. Such an envelope for (9) would imply

\[
\int_1^\infty\frac{D(r)}r\,dr<\infty.
\tag{10}
\]

Since all terms in (6) are nonnegative, (10) forces \(b=0\). Equation (8) then forbids recovering \(C(r)\) at both radii while retaining this regulator condition. Allowing \(b>0\) can recover the identity multiplier, but its surviving Coulomb tail makes (10) fail. The obstruction covers the stated independent multiplication scheme; it does not exclude additive massive approximation, nonlocal regularization, or a different proof using an unbounded point operator.

## Massive Gaussian product and Ising pairing

There is a second, independent obstruction to the most direct multiplication scheme. Let \(G\) be a massless scalar Gaussian free field and \(H_m\) an independent massive scalar Gaussian free field in three dimensions, with covariances

\[
C_G(r)=\frac1{4\pi r},\qquad
C_{H_m}(r)=\frac{e^{-mr}}{4\pi r}.
\]

Their product \(P=GH_m\) exists after smearing as an \(L^2\) limit: its covariance is \(e^{-mr}/(16\pi^2r^2)\), locally integrable in three dimensions. It belongs to second Gaussian chaos; the fourth moments converge along the mollifier limit by the fixed-chaos moment bound. Independence and covariance reflection positivity preserve polynomial reflection positivity of this product, but that alone does not preserve (1).

For a nonzero nonnegative compact smooth \(f\), the bilinear Gaussian representation has singular values \(s_j\), with

\[
P(f)\overset{\mathrm{law}}=\sum_js_jA_jB_j,
\qquad \sum_js_j^2<\infty,
\]

where the pairs \((A_j,B_j)\) are independent and their coordinates are standard Gaussians. This follows by singular-value decomposition of the Hilbert–Schmidt tensor defining the smeared independent Gaussian product. The tensor is nonzero, since

\[
\mathbb EP(f)^2
=\iint f(x)f(y)C_G(x-y)C_{H_m}(x-y)\,dx\,dy>0.
\]

As \(\kappa_4(A_jB_j)=9-3=6\), independence and \(L^4\) convergence give

\[
\boxed{\kappa_4(P(f))=6\sum_js_j^4>0.}
\tag{11}
\]

It therefore violates the Ising pairing inequality already at fourth order, even though its covariance has the desired improved tail. This verifies the massive-product warning in the handoff with a concrete well-defined product, without asserting the same outcome for every possible random multiplier.

## Consequence for the active problem

These arguments remove several explicit auxiliary constructions and close the two stated regulator objections under precise assumptions. They do not rule out a non-Gaussian critical Ising field. The finite-chaos and independent-mixture assumptions have not been derived from the lattice model, and no positive fourth-cumulant defect for that model follows from excluding these constructions.

The modular handoff also identifies an additional-assumption gap rather than an Ising contradiction: geometric modular action on translates of one wedge does not itself identify the original scalar field under arbitrary rotations or special conformal maps. Its derivative examples explicitly lack relevant hypotheses of the target. The present audit does not certify the source-specific modular factorization, which is unnecessary for the algebraic construction and regulator results above.

The full normalization across scales, uniqueness of the limiting law, a surviving non-Gaussian witness, and special conformal covariance remain distinct tasks. The current [Euclidean tangent construction](euclidean-tangent-field.md) already avoids extending the bounded point-insertion argument to its exact Coulomb branch by identifying that branch as Gaussian; the regulator obstruction does not invalidate that separate proof.

An independent reviewer checked the complete quantitative and regulator proofs, including the ergodicity qualification, the constant-mode distinction, and the coefficient in (11). The same reviewer checked the homogeneous Wick-series argument and supplied the finite-sector conditional-expectation step that removes a uniform lower bound on the positive Gaussian dimensions. The cited conditional-projection formula was also checked directly in the primary source.
