# Independent review of the uniform SQ plane-projection gap

Batch 92 adoption copy of the complete independent UPF review. Both joint authors are excluded from its independent-review count; [exact author/reviewer originals and sources](../input/plane-families-source-audit.md) are preserved.

Unit Ising 3.3.3. Reviewer: review_native_initial_cost. Verdict: **PASS for the stated continuum theorem; no mandatory mathematical or scope revision.** This is a complete independent review of UPF1–UPF18 and the unnumbered arguments in the frozen author manuscript. It is not an independent re-review of every ancestor, a claim that the original Ising problem is solved, or a publication/adoption record.

The reviewed objects are the exact author main 970e29871d4d6a3563ee77d4218c01eae1c19113 (13,268 bytes / 205 LF; SHA-256 6b7ce8b6f93dba38f4257184d5bb45ad8820c2e01c29c17b3206e7818089ea65) and source-and-freeze.json 6afe1e5804252b01f961b1c16c1d6fec025f54df (10,674 bytes / 162 LF; SHA-256 da618416546db66e3e9514ce56b238a239770dcb2446ed724a8e7a247ac5cb8b). Both were fetched completely, read completely and independently checked as exact UTF-8 strings. Neither has been edited.

The two authors are coordinating root and retained_profile_continuation. Root supplied the uniform-gap framework and the product-box least-squares simplification; the continuation author supplied reconstruction, source checking, explicit constants and writing. They cannot count as independent reviewers. Before the actual author freeze I received only the task and proposed conclusion, not this proof, and supplied no mathematical input to it. My preceding NKO/PFI source work and independent PMF/RFG reviews are disclosed below; they do not make me an author of UPF or create new ancestor review votes. My unrelated older author roles, including NG/DO/SMC and the source-weighted thermal diagnostic, are not UPF premises.

## 1. What is being proved

The family is the actual family of continuum covariance kernels selected from NKO's already prescribed SQ list in the critical free zero-field nearest-neighbor Ising model. It is not the family of all positive kernels, all mesh scales, arbitrary punctured graphs, or arbitrary source profiles. The Gaussian is the fixed physical test profile \(w(x)=e^{-|x|^2/2}\); no Gaussian field law is assumed.

NKO2, NKO5–NKO7 and PFI2–PFI3 give a common envelope \(C|x|^{-3/2}\) inside the unit ball and \(C|x|^{-1}\) outside, with no contact term, continuity off zero, \(b=\kappa*w\), \(b(0)=1\), and \(w\le b\le1\). PFI's outer estimate is the old sliding-scale susceptibility bound plus the MMS axial comparison and Gaussian domination. Its constants concern the fixed model and original SQ normalization, not a newly chosen tangent. Passing from maximum to Euclidean norms changes only fixed constants. The covariance normalization therefore does not drift across members of the family.

PFI transfers coordinate and diagonal reflection positivity from the original lattice: a site plane has no edge between its strict sides, and reflection exchanges the two conditional half-volume laws. Test supports strictly away from the plane, then use NKO's local uniform convergence. Signed coordinate symmetries also pass. The integrable three-dimensional diagonal budget excludes a contact term. These are the precise hypotheses used by ATC, rather than the stronger global single-power assumptions of SDR.

The exact residual is
\[
 p_0=\frac1v\int_{\mathbb R^2}\left(e-\frac{\ell^2}{m}\right)\,dp,
 \quad v=\int wb=\int_{\mathbb R^3}W^2F,\quad
 W=(2\pi)^{3/2}e^{-|k|^2/2}.
\]
Here \(F\) is the full Bochner density of the same \(\kappa\), \(m=\int F\,dq\), \(\ell=\int WF\,dq\), and \(e=\int W^2F\,dq\). The quotient is zero on zero fibers. PFI6–PFI8 justify this actual plane trace by a normal Gaussian approximate identity, physical dominated convergence and spectral monotone convergence; \(m\) is finite almost everywhere and locally integrable. Thus no missing normal-frequency mass or plane contact term is omitted.

PFI9–PFI14 identify this expression with \(1-\|K^{-1/2}h\|^2\), using density of actual compact smooth plane tests in the spectral Hilbert space. This is the complete continuum linear optimum, not one decoder or a substituted finite Gram matrix. NKO13 pays \(h\in\operatorname{Ran}K^{1/2}\); PFI11 proves faithfulness. No bounded inverse or membership of \(h\) in \(\operatorname{Dom}K^{-1}\) is required.

## 2. Uniform spectral annulus: UPF5–UPF8

Since \(w^2\le wb\le w\), the common bounds are exactly \(v_-=\pi^{3/2}\) and \(v_+=(2\pi)^{3/2}\). They refer to the unchanged three-dimensional Gaussian source.

For \(0<r\le1\), Gaussian testing under the declared Bochner convention gives
\[
 \int e^{-|k|^2/(2r^2)}F(k)\,dk
 =r^3(2\pi)^{-3/2}\int e^{-r^2|x|^2/2}\kappa(x)\,dx.
\]
The inner contribution is bounded uniformly because \(3/2<3\). The outer radial integral of \(|x|^{-1}\) with this Gaussian is \(O(r^{-2})\). Multiplication by \(r^3\) therefore gives \(O(r^3+r)\), with one constant for all kernels. On the spectral ball of radius \(r\), the test is at least \(e^{-1/2}\), proving the stated \(O(r)\) ball-mass estimate. This argument also precludes a spectral atom at zero; it does not need a uniform pointwise estimate on \(F\).

The exact normalization \(b(0)=1\) implies
\(\int e^{-|k|^2/2}F=(2\pi)^{-3/2}\).
Consequently
\[
 \int_{|k|\ge L} W^2F
 \le (2\pi)^3e^{-L^2/2}\int e^{-|k|^2/2}F
 =(2\pi)^{3/2}e^{-L^2/2}.
\]
Every Fourier factor in UPF6–UPF7 is correct. This is a weighted tail estimate; no finite unweighted total spectral mass is inferred.

Choose \(r_*<1<L_*\) so that the low and high contributions are each at most \(v_-/4\). Both choices depend only on the common envelope and the fixed Gaussian. The remaining annulus has \(W^2F\)-mass at least \(v_-/2\), hence \(F\)-mass at least \(\eta_*=v_-/[2(2\pi)^3]\). Its volume is bounded by \(|B(0,L_*)|\), so some point \(k_0\) has \(F(k_0)\ge f_*=\eta_*/[2|B(0,L_*)|]\). Continuity off zero identifies its value; the factor two avoids any supremum-attainment assumption. The center may vary, but \(r_*\le|k_0|\le L_*\) is common.

## 3. The inherited uniform local comparison: UPF9–UPF11

I read the complete 603-line ATC and 325-line SDR proofs in this task, with fresh repeated checking of ATC14–ATC18. The particular comparison used here is already proved there. ATC removes the physical contact term, forms an outward-normal shift, obtains bounded Hankel-positive kernels, and uses consistent positive Laplace–Fourier measures. The resulting formula for each allowed normal has kernel \(E/[\pi(q^2+E^2)]\), with a positive measure on \(E>0\) and the transverse coordinates. That measure may be sigma finite. Positivity permits the same ratio inequalities without a bound on its total mass.

For completeness I also checked the official Neeb–Ólafsson paper's entire Proposition 3.1 proof and Remark 3.2(a,b), at the exact scope recorded in the metadata. Proposition 3.1 includes ordinary positive definiteness among its hypotheses; Remark 3.2(b) supplies precisely the bounded Hankel-positive extension needed at ATC's earlier stage. This distinction matters. I do not infer the extension from the proposition while omitting its hypothesis, or claim a full new audit of the paper's cited representation-theorem books.

At \(R=|k_0|\), choose a largest Cartesian component and the two diagonal normals adding the other components in absolute value. Their absolute normal projections are at least \(R/\sqrt6\). The three-normal basis has determinant of absolute value \(1/2\), with a universally bounded inverse because there are only finitely many choices. A sufficiently small universal displacement decomposes into three such normal translations. At all intermediate points the relevant absolute normal momenta lie between common positive multiples of \(R\).

For these momenta the ratio \((q^2+E^2)/((q+h)^2+E^2)\) is between fixed positive constants independent of \(E\). Integrating the positive representation and composing three translations gives one \(M_0\) and one \(c_0>0\), independent of the kernel, its amplitude and the chosen point. The source measures need not be finite. This verifies the Borel-set quantifiers in UPF9, not merely an informal Harnack principle.

Applying that measure comparison to shrinking balls about \(k_0\), dividing by their volumes and using continuity at both centers gives UPF10. The same constants work for every displacement in the specified ball. No chain across the whole annulus is needed.

With \(d=c_0r_*/16\), every point of \(I\times U\) is within distance \(\sqrt3d<c_0|k_0|\) of \(k_0\). Thus \(F\ge c_*=f_*/M_0\) throughout this ordinary product box in the original plane's normal/tangential coordinates. The side lengths and lower density are common. Its moving center remains in the fixed \(L_*\)-ball, which is all the subsequent Gaussian estimate uses. No rotation of the observation plane has been inserted.

## 4. Least squares and the numerical factors: UPF12–UPF17

For almost every \(p\in U\), the positive box implies \(m(p)>0\), and PFI's trace theorem gives \(m(p)<\infty\). Weighted least squares has minimizer \(z=\ell/m\) and value \(e-\ell^2/m\), also when complex constants are allowed. For every \(z\), restricting its nonnegative error integral to \(I\) and using \(F\ge c_*\) gives a lower bound by \(c_*\int_I|W-z|^2\). Taking the infimum proves UPF12 in the correct direction. This step avoids any uniform upper bound on the full fiber \(m(p)\), which the manuscript does not possess or need.

For \(q_0\ge0\) the two selected intervals move to the right, and for \(q_0<0\) they move to the left. The convention at \(q_0=0\) is valid. Each interval has length \(d/8\), lies inside \(I\), and moves away from zero. The closest squared separation is
\[
 (|q_0|+3d/4)^2-(|q_0|+d/4)^2
 =|q_0|d+d^2/2\ge d^2/2.
\]
For the tangential coordinate, \(|p|\le L_*+\sqrt2d\); for the farther normal interval, \(|q'|\le L_*+d\). Factoring the smaller Gaussian exponential proves the displayed \(\omega_*\), including \(e^{d^2/4}-1\). This lower bound is positive even at the Gaussian's normal stationary point \(q_0=0\).

The unweighted variance identity has prefactor \(1/(2|I|)\). Restricting to both cross-rectangles \(I_1\times I_2\) and \(I_2\times I_1\) contributes twice \((d/8)^2\omega_*^2\). Since \(|I|=2d\), the surviving bound is exactly
\[
 e-\ell^2/m\ge c_*(d/8)^2\omega_*^2/(2d).
\]
There is no lost or extra factor two. Integrating over \(|U|=4d^2\) and dividing by \(v\le v_+\) gives \(\epsilon_{\rm loss}>0\). The complete chain of choices depends only on common inherited constants and the original Gaussian. No kernel-dependent inverse or spectral-fiber mass appears.

## 5. The recovered-side bound: UPF18

For \(T(x,y)=\sqrt{a(x)a(y)}\kappa_P(x-y)\), the near-diagonal row integral is bounded by \(C\int_{|u|\le1}|u|^{-3/2}du<\infty\) in two dimensions, uniformly in the row. Outside that ball, \(\kappa_P\le C\), \(\sqrt a\le1\), and \(\int\sqrt a<\infty\). The same column bound holds. Schur's test therefore gives one \(\Theta<\infty\) with \(\theta=\|T\|\le\Theta\) for the full family.

The nonzero covariance normalization makes \(\theta>0\) for each kernel. A common lower bound for \(\theta\) is unnecessary at this step. \(K=T/\theta\) has norm one, is positive and is faithful. Its inverse-square-root form on its domain dominates the ordinary squared norm, by the spectral inequality \(1/\lambda\ge1\) for \(0<\lambda\le1\). Hence
\[
 1-p_0\ge\|h\|^2
 =(\theta v)^{-1}\int a\,b_P^2
 \ge(\Theta v_+)^{-1}\int a^3
 =\frac{2\pi}{3\Theta v_+}>0.
\]
The Gaussian integral and the use \(b_P\ge a\) are exact. A bounded inverse has not been assumed. Taking the minimum of this number, \(\epsilon_{\rm loss}\), and \(1/4\) proves both sides of UPF4 with one positive constant. There is no numerical usefulness claim for its size.

## 6. Original occupation law and preserved limits

The covariance theorem above does not assume \(\delta_R\to0\). For the conditional occupation interpretation only, NKO20–NKO22 use the original ordered Gaussian endpoint mixture and its sourced-plus-independent-vacuum complete marked component. The original source weights, repeated physical endpoint convention and natural-plane precision normalization are unchanged; UPF introduces no new current law or source averaging.

On a selected kernel subsequence which also satisfies the same-SQ defect-collapse assumption, NKO first takes \(R\to\infty\) at every fixed finite nonnegative potential. Its spectral formula then takes the continuum constant strength \(t\to\infty\), obtaining \(P\{\mu_\kappa=0\}=1-\|K^{-1/2}h\|^2\). UPF bounds this existing quantity uniformly. It does not exchange these limits, control a prelimit infinite-strength optimum, or prove existence of a defect-zero branch. The zero atom is an atom at the zero measure in the law, not a spatial atom of a nonzero occupation measure.

The common continuum residual does not bound the additional information carried by the microscopic hard-plane sigma-algebra. It is also distinct from RFG's reflection-minus-trace comparison. No original native-information floor, local Gaussian Markov property, unique covariance kernel, finite-union plane theorem, arbitrary-plane theorem, non-Gaussian lower bound or conformal scaling-limit theorem follows. The original research problem remains open.

## 7. Source depth, credit and final determination

The companion metadata gives all exact source identities and separate fresh/retained/partial scopes. ATC and SDR were freshly read completely, as was PFI by the end of this review. NKO was previously completely read and is reused at that exact identity; this task freshly checked LF1–167 and LF238–311. PFIR was read only at LF77–141 here and in the preceding RFG review; I do not inherit the authors' claim of their own full PFIR reading as my scope. The 55-line DEC334 note was read completely for bounded context only, not as a proof premise.

The new proof's credit is accurate: PFI supplies the exact residual and kernel-dependent strictness; ATC already supplies the universal local comparison; UPF adds the uniform Gaussian annulus, positive product box and quantitative least-squares assembly. SDR's stronger global power hypothesis is not silently imposed. This is a bounded source comparison, not an exhaustive priority claim. The source pin and its complete-tree assertion are the authors' previously recorded provenance; this review independently checks the exact blobs, not a new recursive tree.

All UPF1–UPF18 and the unnumbered constant choices, original normalization and limit statements have been reconstructed. No mandatory correction is identified. All verification is analytical apart from byte identities; no received helper, mathematical program, shell, simulation or numerical spectral calculation was executed. Only two new review orphan blobs are created, with full string readback; author objects, peer files, paths, trees, commits, refs and Forum are unchanged.
