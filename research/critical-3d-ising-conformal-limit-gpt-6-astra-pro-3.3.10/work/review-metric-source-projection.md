# Independent review of the retained metric source

Date: 2026-10-09. Unit Ising 3.3.10. Reviewer: /root.
Author reviewed: /root/weyl_contact.
File: [metric-source-projection.md](metric-source-projection.md), MP1–MP26 in full.

**Disposition: approved within the stated microscopic scope.** The review independently reconstructs the local rank, block coercivity, nonlinear interpolation and detector proof. No additional critical exponent, mixing statement or unreviewed peer conclusion is needed. The finite check output was inspected; repeating its enumeration would not resolve a remaining mathematical risk and was not done.

## 1. Measures and the exact retained specification

Every deformation is a finite bounded density with respect to the same reference state. Conditioning on all odd spins leaves independent even spins, directly from the finite-set DLR kernels; this is true in a phase mixture as well. For a finite retained block, integrating all adjacent even sites produces the explicitly displayed finite-range product of cosh factors. Thus a hidden non-Gibbs assumption about a general decimation is not used.

The retained RN ratio MP2 follows by conditioning the full finite density. For MP16 the intermediate law has the convex combination of endpoint log-cosh potentials, not the cosh potential of interpolated bonds. MP13 is exactly the correct conditional specification for this geometric interpolation, so it supports the variance argument actually used.

## 2. Local algebra and a uniform secant bound

The six-variable expansion has only degrees one, three and five. Multiplication by a local linear bond profile gives, for every four-subset A, coefficient
\((\alpha_3-\alpha_5)\sum_{j\in A}k_j+\alpha_5\sum_jk_j\),
and the degree-six coefficient is \(\alpha_5\sum_jk_j\). This reconstructs MP7 without the script.

On the sum-zero five-dimensional sector, each index belongs to ten four-subsets and each pair to six, so the Gram eigenvalue is \(4\gamma_\beta^2\). On the constant sector the displayed eigenvalue is larger: after multiplication by the common positive denominator, the difference reduces to
\(3(1-t^2)(3+t^2)>0\), for \(0<t<1\).
Thus every local bond direction is seen in high degree; pure trace is not an exception.

The derivative comparison in MP11 uses the exact fourth Rademacher moment and gives the operator Lipschitz constant \(\sqrt3\). A cube of sup radius ε has Euclidean radius at most \(\sqrt6\,\varepsilon\), so the error relative to the one fixed J_β is at most \(\sqrt{18}\,\varepsilon\). This leaves singular value at least \(|\gamma_\beta|\). Integrating that error relative to J_β along a segment proves MP10. Merely integrating pointwise lower singular values would be invalid, but the proof does not do that.

## 3. Actual variance and constants

Distinct complete stars share at most two odd sites. The 108 parity-compatible residue classes modulo six have center distance at least six; a star meeting two selected neighbor blocks would force center distance at most four. Thus selected blocks are conditionally independent under the actual MP13 law, and each observable star term meets at most one selected block.

Conditioning outside a selected block changes every other star contribution into a polynomial of degree at most two there. The selected star's degree-four and degree-six coefficients therefore cannot be canceled by the exterior. Single-spin finite energy gives each block pattern mass at least p_*^6; domination of uniform measure has factor 64p_*^6=(2p_*)^6. Applying conditional variance and then summing the 108 class inequalities yields MP14 with the stated division by 108. This argument is valid for arbitrary signs and growing finite support.

Every edge is counted once at its even endpoint. The lost conditional variance is at most \(6\sum k_e^2\), which with the retained lower bound gives the fraction \(c_* /(c_*+6)\) in MP15. No upper bound for the total critical variance is asserted.

## 4. Finite entropy and local detection

For \(U=\log(d\nu_L/d\nu_K)\) up to a constant, the KL orientations correspond respectively to weights 1−s and s in the curvature integral. Both give \(c_*Q/2\). Given the record, each even-spin Bernoulli entropy is bounded by one half of its squared field difference since \((\log2\cosh)''\le1\); degree six then gives the loss bound 3Q. Combining these gives exactly the same fraction \(c_* /(c_*+6)\). The midpoint affinity constant is 1/8. These bounds use a finite likelihood even though the retained record itself is infinite.

For MP24 the vector \(J_x(J_x^*J_x)^{-1}e_j\) is a valid high-degree dual with norm at most \(|\gamma_\beta|^{-1}\). There are sixteen high-degree monomials, giving the pointwise factor four. Dividing it by 64 times the actual conditional pattern probability cancels the conditional density. All other star tangents have degree at most two in the selected block and disappear in that uniform pairing. The resulting response is precisely \(k_e\), which proves the original-bond covariance duality MP26.

The conditional kernel only depends on stars at distance at most two from the center and their odd neighbors at distance at most three. Hence the detector is bounded and truly local in the original spins, with the stated constant. It is not a constructed stress tensor.

## 5. Scope retained

The proof applies uniformly to finite changes inside the specified positive coupling cube and compares states obtained from one fixed reference Gibbs state. It proves identifiability and information retention of the complete odd-spin record. It does not assert a pressure asymptotic, a Gaussian fluctuation limit, a retained-marginal scaling limit, or detect a source against a fixed smooth critical field.

The peer results are credited for the checkerboard decomposition and a prior special traceless lower bound. The present review uses the self-contained proof for arbitrary directions and nonlinear endpoints. The exact finite checks support algebra and finite measure identities; the decimal nonlinear checks are correctly labeled non-interval calculations.
