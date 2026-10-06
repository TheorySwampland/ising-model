# Batch 10 primary checkpoints and a native entropy diagnostic

This is a limited source audit, not an inference of a scaling theorem from an abstract. It records two focused primary searches and an independent exact-model finite-source calculation. Other research units remain read-only.

## 1. Newman 1979: no new theorem adopted

Charles M. Newman, *Critical point inequalities and scaling limits*, Communications in Mathematical Physics **66** (1979), 181–196, DOI [10.1007/BF01197334](https://doi.org/10.1007/BF01197334).

The [publisher article page](https://link.springer.com/article/10.1007/BF01197334) was accessed: metadata, abstract and references were available, but the article was a subscription preview. The official [PDF endpoint](https://link.springer.com/content/pdf/10.1007/BF01197334.pdf) did not return readable full text. The [Euclid issue page](https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-66/issue-2) led to an access-blocked iframe. The [author publication list](https://math.nyu.edu/~newman/publications.html) confirmed the bibliography but supplied no accessible full proof in this inspection.

Consequently, the exact conditional non-Gaussianity theorem, its hyperscaling hypotheses, and its proof have **not** been newly audited. No theorem from this source is added as an unconditional three-dimensional input. The abstract's terminology is insufficient to identify the exact exponent assumptions or order of limits. The search was stopped after these focused routes rather than replacing primary verification by later citations.

## 2. A primary entropy/RG source: the parameter is not physical dilation

José Gaite and Denjoe O'Connor, *Field Theory Entropy, the H-theorem and the Renormalization Group*, [arXiv:hep-th/9511090v2](https://arxiv.org/html/hep-th/9511090v2), 22 July 1996; Physical Review D **54** (1996), 5163–5173, DOI [10.1103/PhysRevD.54.5163](https://doi.org/10.1103/PhysRevD.54.5163). Version 1 was withdrawn; the inspected version is v2.

The complete HTML mathematical text of §§1–5 was read, including (2.6)–(2.18) and (4.1)–(4.4). Figure images were not needed or inspected. Its direct relative-entropy identity is for a coupling variation at fixed regulators. The Gaussian cutoff calculation and the subsequent RG discussion do not prove a monotone functional for variance-normalized spatial smearings of the fixed critical three-dimensional lattice state. No such actual-scale theorem is adopted.

For clarity, the elementary identity relevant to that distinction can be proved independently on any finite probability space. Let

\[
P_z(d\sigma)=Z(z)^{-1}e^{-zV(\sigma)}P_0(d\sigma),
\qquad W(z)=-\log Z(z),\quad Z(0)=1.
\]

Then

\[
W'(z)=E_zV,\quad W''(z)=-\operatorname{Var}_z(V),
\qquad D(P_z\Vert P_0)=W(z)-zW'(z),
\]

so

\[
\frac d{dz}D(P_z\Vert P_0)
=z\operatorname{Var}_z(V).
\tag{E1}
\]

The Hessian of this convention for \(W\) is negative semidefinite; descriptive uses of the word “convex” cannot change that sign. Equation (E1) concerns exponential reweighting of a fixed observable. A family obtained by changing a smear's spatial scale and renormalizing its variance is a different family. Neither (E1) nor data processing supplies its derivative sign without an additional representation or inequality.

## 3. Exact native positive-source entropy need not be monotone

The following finite-source diagnostic takes place in the actual zero-field free critical nearest-neighbor Ising state on \(\mathbb Z^3\). It rules out a universal sign based solely on nonnegative source coefficients. It is **not** a counterexample for dilation of a fixed Gaussian or fixed smooth spatial profile.

Choose a nonzero lattice vector \(v\), and set \(g=\langle\sigma_0\sigma_v\rangle\). Ferromagnetic positivity and finite energy at finite inverse temperature give \(0<g<1\). For \(q\ge0\), define

\[
Y_q=\frac{\sigma_0+q\sigma_v}{\sqrt{1+2gq+q^2}},
\qquad U_{q,\varepsilon}=Y_q+\varepsilon Z,
\]

where \(Z\) is an independent standard Gaussian. Every \(Y_q\) is centered with variance one and is bounded by \(\sqrt2\). At any fixed \(\varepsilon>0\), write

\[
D_\varepsilon(q)=D\bigl(\mathcal L(U_{q,\varepsilon})
\,\Vert\,N(0,1+\varepsilon^2)\bigr).
\]

The pair law is exchangeable, with probabilities \((1+g)/4\) for each agreeing configuration and \((1-g)/4\) for each disagreeing configuration. Therefore

\[
D_\varepsilon(q)=D_\varepsilon(1/q),\qquad q>0.
\tag{E2}
\]

For fixed \(\varepsilon\), \(D_\varepsilon\) is continuous on \([0,\infty)\), and its limit at infinity equals its value at zero. One can check continuity directly from the four-component Gaussian mixture: all means stay in a fixed compact interval, the mixture weights are fixed and positive, and uniform Gaussian lower and upper bounds provide an integrable bound for the entropy integrand. Coalescing means at \(q=0\) or \(q=1\) cause no difficulty at fixed smoothing width.

The Gaussian-channel identity, with natural logarithms, is

\[
D_\varepsilon(q)
=\frac12\log\frac{1+\varepsilon^2}{\varepsilon^2}
-I(Y_q;Y_q+\varepsilon Z).
\tag{E3}
\]

For either fixed \(q=0\) or fixed \(q=1\), the mutual information tends to the discrete entropy of \(Y_q\) as \(\varepsilon\downarrow0\). To see this without any limiting-density claim, classify the finitely many distinct atoms by nearest mean. The error probability tends to zero by a Gaussian tail estimate; if there are \(k\) atoms, the conditional entropy is at most \(h_b(p_{\rm err})+p_{\rm err}\log(k-1)\), which tends to zero.

Now \(H(Y_0)=\log2\). Put \(b=(1-g)/2\in(0,1/2)\). The three atoms of \(Y_1\) have probabilities \((1-b)/2,b,(1-b)/2\), so

\[
H(Y_1)=h_b(b)+(1-b)\log2>\log2.
\]

The strict inequality follows already from \(-b\log b>b\log2\) and the positive remaining term in \(h_b(b)\). Subtracting (E3) at the two fixed endpoints gives

\[
\lim_{\varepsilon\downarrow0}
[D_\varepsilon(1)-D_\varepsilon(0)]
=-(H(Y_1)-H(Y_0))<0.
\]

**The order of choices is essential.** First choose one sufficiently small, fixed \(\varepsilon>0\) for which \(D_\varepsilon(1)<D_\varepsilon(0)\). Then, using continuity for that fixed \(\varepsilon\), choose \(q_\varepsilon\in(0,1)\) with

\[
D_\varepsilon(q_\varepsilon)>D_\varepsilon(1).
\]

Equation (E2) gives

\[
D_\varepsilon(1/q_\varepsilon)
=D_\varepsilon(q_\varepsilon)>D_\varepsilon(1).
\]

Hence the smoothed entropy is neither nondecreasing nor nonincreasing as the positive coefficient \(q\) varies. We did not first send \(\varepsilon\) to zero at a generic fixed \(q>0\), where there are usually four distinct atoms. Interchanging these choices would invalidate the intended endpoint argument.

## 4. Scope of the checkpoint

This diagnostic is an analytic finite-marginal calculation in the native state, not a numerical example or an arbitrary tangent law. Its admissible family changes one positive source coefficient and then variance-normalizes. It does not negate the original conformal-limit problem, establish a sign for fixed-profile dilation, or settle any Loewner-order claim about external-field covariance matrices. The latter question is being audited separately; no unproved matrix domination is used here.
