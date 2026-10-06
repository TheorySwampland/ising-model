# Boundary saturation from the actual half-space response

Written 2026-10-06. This note continues the uniform saturation question in [the boundary-information note, equation (28)](boundary-information.md#the-additional-saturation-gap). The conditional expectation, observation, and response kernel below belong to the prescribed nearest-neighbor Ising model. No replacement boundary model is used.

There is an exact finite inequality that turns coordinate sensitivity of the bulk conditional mean into a noisy-boundary approximation bound. At natural surface precision, a free-half-space bulk-to-boundary bound with decay exponent exactly 2 would imply the needed uniform saturation, including a quantitative error for a finite observation patch. The available full-space comparison only supplies exponent \(2\Delta<2\), so this does not establish saturation. Moreover, an exponent strictly larger than 2 would contradict the target's nondegenerate reflected covariance. Thus the sufficient pointwise hypothesis sits at a sharply constrained borderline; it is not an estimate supplied by the inherited comparison theorem.

The sensitivity formula and its unconditional association argument are already present in the inherited [white-tangent domain-transfer note, equations (19)–(21)](../../critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md#an-explicit-closed-boundary-criterion). The contribution here is their posterior extension, the averaged linear-prediction bound, and the resulting natural-scale criterion and patch estimate. The use of those inherited ingredients is reconstructed below.

## Finite setting

Let \(\Lambda\subset\mathbb Z^3\) be a finite free box symmetric under reflection in the site plane \(P=\{x_1=0\}\). Put \(P_\Lambda=P\cap\Lambda\), \(H_\Lambda=\Lambda\cap\{x_1\ge1\}\), and let \(B=(\sigma_i)_{i\in P_\Lambda}\) be the full plane vector. For a real linear source supported in \(H_\Lambda\), define

\[
U=\sum_xw_x\sigma_x,\qquad m(b)=\mathbb E[U\mid B=b],\qquad M=m(B).
\tag{1}
\]

Write \(G_{ij}=\mathbb E[B_iB_j]\) for the zero-field full-box plane covariance, and \(G_{H_\Lambda}^{\mathrm f}\) for the zero-field free covariance in the positive half-box. The source need not be increasing. All configurations have positive probability at finite inverse temperature, so \(m\) is defined on the entire boundary hypercube.

For an observed set \(I\subset P_\Lambda\), use the coordinatewise Gaussian channel

\[
Y_i=\sqrt{s_i}B_i+Z_i,\qquad s_i>0,\quad i\in I,
\tag{2}
\]

where \(Z_i\) are independent standard Gaussians independent of every spin. The finite nearest-neighbor Markov property gives \(\mathbb E[U\mid Y]=\mathbb E[M\mid Y]\). If \(U^-\) is the reflection of \(U\), then conditional independence of the two half-boxes also gives

\[
\mathbb E[UU^-]-\mathbb E\big(\mathbb E[U\mid Y]\big)^2
=\mathbb E\operatorname{Var}(M\mid Y).
\tag{3}
\]

Thus it is exactly the posterior variance of \(M\), rather than the full posterior variance of \(U\), that must vanish for saturation.

## Actual half-space sensitivity

For \(i\in P_\Lambda\), let \(v_i=i+e_1\in H_\Lambda\). Define the nonnegative deterministic envelope

\[
\ell_i=\tanh(\beta_c)\sum_x|w_x|G_{H_\Lambda}^{\mathrm f}(x,v_i).
\tag{4}
\]

Then the oscillation under one boundary spin flip satisfies

\[
\operatorname{osc}_i m
:=\sup_{b_{P_\Lambda\setminus\{i\}}}|m(b_i=+1)-m(b_i=-1)|
\le2\ell_i.
\tag{5}
\]

For completeness, fixing the whole plane leaves an Ising model on \(H_\Lambda\) with its original pair couplings and site fields \(\beta_c b_j\) at its first layer. Changing \(b_i\) changes the field by \(\pm\beta_c\) only at \(v_i\), against a fixed signed background \(g\) from the other boundary sites. [Ding–Song–Sun, Theorem 1.1, equation (1.3)](https://arxiv.org/pdf/2107.09243v3) bounds

\[
0\le\langle\sigma_x\rangle_{g+\beta_c\delta_{v_i}}
      -\langle\sigma_x\rangle_{g-\beta_c\delta_{v_i}}
\le\langle\sigma_x\rangle_{\beta_c\delta_{v_i}}
      -\langle\sigma_x\rangle_{-\beta_c\delta_{v_i}}.
\tag{6}
\]

In the symmetric zero-field half-box, expansion of the one-site tilt gives

\[
\langle\sigma_x\rangle_{\pm\beta_c\delta_{v_i}}
=\pm\tanh(\beta_c)G_{H_\Lambda}^{\mathrm f}(x,v_i).
\tag{7}
\]

Multiplying by \(|w_x|\) and summing proves (5). This retains the actual free-half-space response. Replacing it by a full-space correlation is a further, usually much weaker, estimate. The finite-change theorem gives the factor \(\tanh\beta_c\); integrating only the central-covariance corollary would give the weaker factor \(\beta_c\).

## Posterior association bound

The following statement applies to any deterministic \(m\) satisfying (5), with the same \(\ell_i\ge0\). Let

\[
L(B)=\sum_{i\in P_\Lambda}\ell_iB_i.
\tag{8}
\]

The two functions \(L+m\) and \(L-m\) are increasing in every boundary spin. For every output value \(y\), the posterior full-spin measure is still a ferromagnetic Ising measure: the channel likelihood adds the fields \(\sqrt{s_i}y_i\) on \(I\), while its quadratic term \(-\frac12\sum_i s_iB_i^2\) is constant. Hence its boundary marginal is associated, even though these fields can have either sign. Applying association to \(L+m\) and \(L-m\) gives the pointwise scalar inequality

\[
0\le\operatorname{Cov}(L+M,L-M\mid Y=y)
=\operatorname{Var}(L\mid Y=y)-\operatorname{Var}(M\mid Y=y).
\tag{9}
\]

Consequently

\[
\boxed{\quad
\mathbb E\operatorname{Var}(M\mid Y)
\le\mathbb E\operatorname{Var}(L\mid Y).
\quad}
\tag{10}
\]

This uses a scalar variance comparison for a particular monotone envelope. It does not assert a pointwise Loewner comparison between posterior and zero-field spin covariance matrices.

There is a useful legitimate matrix bound after averaging over the output. Let \(A:\mathbb R^{P_\Lambda}\to\mathbb R^I\) be \((Ab)_i=\sqrt{s_i}b_i\). For every vector \(v\), the conditional mean of \(v^{\mathsf T}B\) minimizes squared error over all predictors of \(Y\), including linear predictors. The normal equations therefore imply

\[
\mathbb E\operatorname{Cov}(B\mid Y)
\preceq Q_A:=G-GA^{\mathsf T}(I+AGA^{\mathsf T})^{-1}AG.
\tag{11}
\]

No posterior matrix-order hypothesis is needed for (11). Combining it with (10),

\[
\boxed{\quad
\mathbb E\operatorname{Var}(M\mid Y)\le\ell^{\mathsf T}Q_A\ell.
\quad}
\tag{12}
\]

If the whole finite plane is observed at a common precision \(s\), then \(Q_A=G(I+sG)^{-1}\preceq s^{-1}I\), and

\[
\mathbb E\operatorname{Var}(M\mid Y)\le s^{-1}\sum_{i\in P_\Lambda}\ell_i^2.
\tag{13}
\]

For a finite observed patch, an even simpler explicit bound keeps the unobserved tail. Estimate \(L\) by

\[
\widehat L(Y)=\sum_{i\in I}\frac{\ell_i}{\sqrt{s_i}}Y_i.
\]

Its error is \(L-\widehat L=\sum_{i\notin I}\ell_iB_i-\sum_{i\in I}\ell_iZ_i/\sqrt{s_i}\). The noise term is independent of the spin term and centered; the prior plane spins are centered. Conditional-mean optimality and (10) therefore prove

\[
\boxed{\quad
\mathbb E\operatorname{Var}(M\mid Y)
\le\sum_{i\in I}\frac{\ell_i^2}{s_i}
  +\sum_{i,j\in P_\Lambda\setminus I}\ell_iG_{ij}\ell_j.
\quad}
\tag{14}
\]

There is no cross term or factor (2) in (14). Correlation between the observed and unobserved spins does not change this calculation, because the observed spin contribution has been canceled exactly in \(L-\widehat L\).

## Natural surface scale

Take \(1/2<\Delta<1\), a fixed real \(f\in C_c^\infty(\{x_1\ge d\})\), \(d>0\), and

\[
w_{a,x}=c a^{3-\Delta}f(ax),\qquad
s_a=\alpha c^2a^{2-2\Delta},\qquad \alpha>0.
\tag{15}
\]

As in [the information bound](boundary-information.md#source-and-hypothesis), assume the bulk envelope

\[
\tau(z):=\mathbb E_{\mu_{\beta_c}^{\mathrm f}}\sigma_0\sigma_z
\le C(1+|z|)^{-2\Delta}.
\tag{16}
\]

The target's full pure-power second-moment convergence supplies (16) by the inherited MMS argument. It remains an explicit premise if only a sparse scaling subsequence is considered.

Let \(H=\{x_1\ge1\}\), and suppose, additionally, that its zero-field free two-point function obeys the native bound

\[
G_H^{\mathrm f}(x,i+e_1)\le C(1+|x-i-e_1|)^{-q},
\qquad x\in H,\ i\in P.
\tag{17}
\]

Only the source sites \(x\in a^{-1}\operatorname{supp}f\) are needed in (17); a uniform constant over these sites and small \(a\) suffices. This extra half-space hypothesis is not derived from (16).

Domain monotonicity gives \(G_{H_\Lambda}^{\mathrm f}\le G_H^{\mathrm f}\). For sufficiently small \(a\), separation of the source from the plane and compactness of its support give, uniformly in the outer box and \(i\in P_\Lambda\),

\[
\ell_{a,i}\le C_f a^{q-\Delta}(1+|ai|)^{-q},\qquad
\sum_{i\in P_\Lambda}\ell_{a,i}^2\le C_f a^{2q-2\Delta-2}
\quad(q>1).
\tag{18}
\]

Indeed the correlation in (17) contributes \(a^q(1+|ai|)^{-q}\); the \(O(a^{-3})\) source sites multiply \(a^{3-\Delta}\). The plane Riemann sum then contributes \(a^{-2}\). Thus (13) reads

\[
\mathbb E\operatorname{Var}(M_a\mid Y_{a,\alpha})
\le\frac{C_f}{\alpha}a^{2q-4}.
\tag{19}
\]

The exponent \(\Delta\) cancels from this threshold. The majorant in (19) is uniform as \(a\downarrow0\) when \(q\ge2\). The underlying sufficient norm condition, independent of this pointwise parametrization, is

\[
\sum_i\ell_{a,i}^2\le C_fa^{2-2\Delta}.
\tag{20}
\]

More generally, the actual sufficient requirement is the coefficient criterion

\[
\sup_{a,\Lambda}a^{2\Delta-2}\sum_{i\in P_\Lambda}\ell_{a,i}^2<\infty,
\qquad
\lim_{R\to\infty}\sup_{a,\Lambda}
\sum_{\substack{i,j\in P_\Lambda\\|ai|,|aj|>R}}
\ell_{a,i}G_{ij}\ell_{a,j}=0,
\tag{20a}
\]

where the suprema range over sufficiently small \(a\) and the symmetric free boxes containing the source. Equation (14) then gives \(C_f/\alpha+t_f(R)\), with \(t_f(R)\to0\). The pointwise hypothesis (17) with \(q=2\) is a convenient stronger condition that will verify (20a), not a necessary characterization of saturation.

## Finite patch and tail

Assume (17) with \(q=2\). Observe only \(I_{a,R}=\{i\in P_\Lambda:|ai|\le R\}\) at precision (15), and take \(R\ge2\), after a fixed rescaling of constants depending on the source support. Then (14) and (18) give

\[
\boxed{\quad
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})
\le \frac{C_f}{\alpha}+C_fR^{-2\Delta}.
\quad}
\tag{21}
\]

Here is a uniform tail proof, including the diagonal. By (16), \(G_{ij}\le C a^{2\Delta}(a+|ai-aj|)^{-2\Delta}\), while (18) gives \(\ell_{a,i}\le C_f a^{2-\Delta}W(ai)\) with \(W(z)=(1+|z|)^{-2}\). Hence the tail in (14) is at most

\[
C_fa^4\sum_{|ai|,|aj|>R}
W(ai)W(aj)(a+|ai-aj|)^{-2\Delta}.
\tag{22}
\]

Associate each plane site with its square of side \(a\). Distances inside a pair of squares differ from the center distance by \(O(a)\), and \(W\) is uniformly comparable within each square. The expression in (22) is therefore bounded by a constant times

\[
\int_{|z|,|w|>R/2}|z|^{-2}|w|^{-2}|z-w|^{-2\Delta}\,dz\,dw
=C_\Delta R^{-2\Delta}.
\tag{23}
\]

The integral after scaling \(R=1\) is finite for \(0<\Delta<1\). Its diagonal singularity is locally integrable since \(2\Delta<2\). For \(|z|=r\ge2\), splitting the \(w\)-integral into \(|w|<r/2\), \(|w-z|<r/2\), and their complement bounds it by \(C r^{-2\Delta}(1+\log r)\); the remaining radial integral is bounded by \(C\int_2^\infty r^{-1-2\Delta}(1+\log r)dr<\infty\). The bounded annulus contributes a finite constant as well. This also shows why no logarithmic dependence on \(R\) is lost in (23): scale the two tail variables together before applying the unit-cutoff bound.

All constants in (21) are independent of the symmetric finite outer box. The same safe diagonal free-box exhaustion used for (3) in the information note can therefore approximate the prescribed infinite-free marginal for each finite source and record, without claiming an infinite-plane conditional-independence theorem. Taking \(a\downarrow0\), then enlarging \(R\) and \(\alpha\), would prove

\[
\inf_{R,\alpha}\limsup_{a\downarrow0}
\mathbb E\operatorname{Var}(M_a\mid Y_{a,R,\alpha})=0.
\tag{24}
\]

Thus the patch question has an explicit answer conditional on the stated half-space bound; it is not hidden inside a fixed-cutoff reconstruction argument.

## Calibration and missing estimate

The established domain comparison is \(G_H^{\mathrm f}(x,v)\le\tau(x-v)\). Together with (16), it supplies only \(q=2\Delta\) in (17). Throughout the target interval \(1/2<\Delta<1\), this gives \(1<q<2\). Equation (19) then becomes the divergent upper majorant \(C_f\alpha^{-1}a^{4\Delta-4}\). This divergence says that the estimate does not prove saturation; it is not a lower bound on the actual approximation error.

The inherited [image comparison, equation (9)](../../critical-3d-ising-conformal-limit/work/white-tangent-domain-transfer.md#a-pointwise-image-inequality) has direction

\[
0\le G_{\rm full}(x,y)-G_H^{\mathrm f}(x,y)
\le G_{\rm full}(x,\theta y).
\tag{25}
\]

It therefore gives \(G_H^{\mathrm f}(x,y)\ge G_{\rm full}(x,y)-G_{\rm full}(x,\theta y)\). Turning this into an upper bound by an image difference would reverse the proved inequality. Neither (25) nor the signed-field comparison establishes the \(q=2\) input.

There is also a restriction in the opposite direction. Under (17) with any \(q>2\), the same association argument with no observation gives

\[
\operatorname{Var}(M_a)\le\ell_a^{\mathsf T}G\ell_a
\le C_f a^{2q-4}.
\tag{26}
\]

For the last inequality use (18), (16), and the finite integral with \(W_q(z)=(1+|z|)^{-q}\) in place of \(W\). Its local singularity is integrable and its tail is finite for \(q>2\). But reflection gives \(\operatorname{Var}(M_a)=\mathbb E[U_aU_a^-]\), and the target's second-moment convergence for a nonnegative nonzero test gives

\[
\mathbb E[U_aU_a^-]\longrightarrow
\iint f(x)f(y)|x-\theta y|^{-2\Delta}\,dx\,dy>0.
\tag{27}
\]

Therefore a uniform \(q>2\) envelope is incompatible with that nondegenerate scaling premise. Within this pointwise family, \(q=2\) is the only exponent both sufficient for the uniform bound and compatible with reflected covariance. This does not prove its validity, and it does not exclude other averaged or nonlinear saturation mechanisms.

For a clearly separated physics calibration, boundary scaling would associate a bulk-to-first-layer decay exponent \(q=\Delta+\Delta_1\) when source depth and separation are comparable, where \(\Delta_1\) is the ordinary free-surface spin dimension. This power follows by scaling the bulk and boundary operators together; the boundary conformal two-point form is displayed in [Zhou–Zou, equation (2)](https://arxiv.org/html/2407.15914v2). Thus the criterion asks for \(\Delta_1\ge2-\Delta\). [Hasenbusch's Monte Carlo study, arXiv:1012.4986](https://arxiv.org/abs/1012.4986), on an improved Blume–Capel model in the three-dimensional Ising universality class, estimates the ordinary surface field exponent \(y_{h_1}=0.7249(6)\), or \(\Delta_1=2-y_{h_1}=1.2751(6)\). Combining that numerical boundary value with the bulk conformal-bootstrap value \(\Delta_\sigma=0.5181489(10)\) reported by [Kos–Poland–Simmons-Duffin–Vichi, arXiv:1603.04436](https://arxiv.org/abs/1603.04436), would give \(q\) near \(1.793<2\). Neither the boundary exponent, its universality transfer, nor the bulk bootstrap value is an exact-lattice theorem assumed here. This calibration is a reason to treat \(q=2\) as a demanding sufficient hypothesis, rather than as an expected consequence of known half-space decay. The exact-model conclusions (4)–(27) do not use these numerical values.

## Status

The finite response bound (5), posterior association inequality (10), averaged matrix estimate (12), and sharp patch estimate (14) hold in the actual finite free Ising graph with signed source coefficients and arbitrary positive site precisions. They provide a rigorous reduction of uniform boundary saturation to a deterministic sensitivity norm and a covariance tail. A \(q=2\) free-half-space envelope would meet both requirements and prove (24). The inspected comparison inputs do not provide that envelope; a \(q>2\) envelope is incompatible with the target covariance, and the available \(q=2\Delta\) bound is insufficient. Uniform saturation and the full research goal remain unresolved.

The [independent review](boundary-saturation-review.md) passed the complete written argument, including the direct finite-change sensitivity proof, an alternative centered-leaf check of the \(\tanh\beta_c\) factor, posterior association, the rectangular matrix bound, the sharp patch estimator, criterion (20a), the diagonal and tail estimate, and the \(q>2\) exclusion. The primary physics citations and their separation from exact-lattice theorems were also checked. No numerical experiment is used as evidence for the stated inequalities.
