# Positive-source Taylor averaging and the nonlinear magnetization profile

Research date: 2026-10-06. This is a new finite-current derivation for Ising 3.3.2, followed by its specified critical-state passage. It extends the completely read source-multiplicity proof of the equal-status Ising 3.3.3 unit at commit `7bbe933f4e1fa24d2923d70c6992c4f2c60e5644`, Git blob `ed714c80d02efcaac1d3136261465a64e5869dd6`. The extension retains repeated Taylor labels and performs the positive-source average before estimating its normalizer. No peer file is modified.

The result identifies root multiplicity with the ratio of linear to nonlinear magnetization and proves a quantitative approximation by a current-exterior observable. The companion `positive-tilt-radial-response.md` combines this construction with positive-field comparison to control the resulting adjacent-root covariance for the complete Gaussian source average. The macroscopic radial response, scale contraction, and original pure-power/non-Gaussian full-family limit remain open.

## 1. Finite setup and the labeled source ensemble

Let the graph be finite, with free boundary, zero field, and finite ferromagnetic couplings. Delete zero-coupling edges and work within a positive connected component. Let

\[
G_{xy}=\langle\sigma_x\sigma_y\rangle_0,
\qquad
g_A=\langle\sigma_A\rangle_0=Z_A/Z_\varnothing,
\qquad
Q^{A,B}=\mu_A\otimes\mu_B.
\tag{PT1}
\]

Source sets are reduced modulo two, while all source labels below remain marked. The component of a marked vertex is its component in the positive support of the total current. A repeated endpoint may cancel from a boundary set without disappearing as a mark.

Fix nonzero weights \(w_x\ge0\), and write

\[
M=\sum_xw_x\sigma_x,
\qquad V=\langle M^2\rangle_0>0,
\qquad b=V^{-1/2},
\qquad Y=bM,
\qquad F_x=\langle\sigma_xM\rangle_0=(Gw)_x.
\tag{PT2}
\]

For a root \(u\), assume \(F_u>0\), as holds in the connected positive graph. For \(\lambda>0\), set

\[
\mathcal M(\lambda)=\langle e^{\lambda Y}\rangle_0,
\qquad
H_u(\lambda)=\langle\sigma_u\sinh(\lambda Y)\rangle_0,
\qquad
m_u(\lambda)=H_u(\lambda)/\mathcal M(\lambda).
\tag{PT3}
\]

Global spin-flip symmetry implies that \(\mathcal M=\langle\cosh(\lambda Y)\rangle_0\), and \(m_u\) is the actual magnetization in external field \(h_x=\lambda b w_x\). All coefficients in the Taylor expansion of \(H_u\) are nonnegative by zero-field GKS, and

\[
H_u(\lambda)\ge\lambda bF_u>0.
\tag{PT4}
\]

Define a probability law \(\mathcal Q_u^\lambda\) as follows. First draw an odd integer \(m\ge1\) and an ordered list of labels \(\mathbf p=(p_1,\ldots,p_m)\), with weight

\[
\frac{(\lambda b)^m}{m!H_u(\lambda)}
\left(\prod_{j=1}^mw_{p_j}\right)g_{A_u(\mathbf p)},
\qquad
A_u(\mathbf p)=\{u\}\triangle\{p_1\}\triangle\cdots\triangle\{p_m\}.
\tag{PT5}
\]

Conditional on the labels, draw \((n_0,n_1)\sim Q^{\varnothing,A_u(\mathbf p)}\). The weight sums to one by the Taylor expansion in (PT3). Labels may repeat, and labels may coincide with \(u\). No conditioning of the labels to distinct sites is performed.

Let \(C_z\) be the component of \(z\) in \(n_0+n_1\), and define

\[
K_u=\sum_{j=1}^m\mathbf1_{\{p_j\in C_u\}},
\qquad
\Omega_u(\lambda)=\mathbb E_{\mathcal Q_u^\lambda}K_u.
\tag{PT6}
\]

Every finite total-current component contains an even number of reduced boundary sources. Counting the original labels modulo two, its label count therefore has the same parity as the number of root marks it contains. Hence \(K_u\) is odd, \(1\le K_u\le m\), and every other component has an even label count. This reasoning includes \(A_u=\varnothing\): if a label coincides with the root and cancels its source parity, both marks are still counted in the parity statement. For \(m=1\), the sole label always belongs to \(C_u\), so \(K_u=1\).

## 2. The exact nonlinear magnetization ratio

**Theorem 1.** For the law (PT5),

\[
\boxed{
\Omega_u(\lambda)
=\frac{\lambda bF_u\mathcal M(\lambda)}{H_u(\lambda)}
=\frac{\lambda bF_u}{m_u(\lambda)}.
}
\tag{PT7}
\]

**Proof.** Fix the ordered labels. The standard switching identity, including a repeated marked endpoint, gives

\[
g_{A_u(\mathbf p)}
Q^{\varnothing,A_u(\mathbf p)}(u\leftrightarrow p_j)
=G_{up_j}\,
g_{\{p_1\}\triangle\cdots\widehat{\{p_j\}}\cdots\triangle\{p_m\}}.
\tag{PT8}
\]

If \(p_j=u\), both sides equal \(g_{A_u(\mathbf p)}\); this case requires no division by a vanishing correlation. Sum (PT8) over the \(m\) labels and insert (PT5). The selected label contributes \(\sum_pw_pG_{up}=F_u\). The remaining even number \(m-1\) of ordered labels contributes \(\langle M^{m-1}\rangle_0\). The factor \(m/m!\) is \(1/(m-1)!\). Thus

\[
H_u(\lambda)\Omega_u(\lambda)
=\lambda bF_u
\sum_{\ell\ge0,\ \ell\ \mathrm{even}}
\frac{(\lambda b)^\ell}{\ell!}\langle M^\ell\rangle_0
=\lambda bF_u\mathcal M(\lambda).
\]

All sums are nonnegative, so their reordering is justified. This proves (PT7). \(\square\)

Ordinary Ising pairing gives \(\mathcal M(\lambda)\le e^{\lambda^2/2}\). Together with (PT4), parity, and (PT7), this yields

\[
1\le\Omega_u(\lambda)\le e^{\lambda^2/2},
\qquad
\lambda bF_u e^{-\lambda^2/2}
\le m_u(\lambda)\le\lambda bF_u.
\tag{PT9}
\]

The upper magnetization estimate is also the usual positive-field linear-response bound, but (PT7) gives its exact labeled-current factor. Neither bound determines its spatial dependence.

For completeness, the ordinary coefficientwise pairing bound with one distinguished spin is

\[
\langle\sigma_u M^{2n+1}\rangle_0
\le (2n+1)!! F_uV^n.
\tag{PT10}
\]

This coefficientwise bound can be derived from the same switching identity without a further input. For an even list of marked spins, choose its first label as a root and regard the remaining odd list as ports. Summing (PT8) and using the fact that the root component contains at least one other mark gives the recursive upper bound by the sum of the two-point factor for the selected partner times the remaining even correlation. Repetition of the same argument gives all Wick pairings, including coincident labels. For \(\sigma_uM^{2n+1}\), the distinguished spin pairs with one of the \(2n+1\) copies of \(M\), and the others pair among themselves, proving (PT10). The even version also proves the sub-Gaussian bound used in (PT9). It follows that

\[
\mathbb E_{\mathcal Q_u^\lambda}m^2
\le e^{\lambda^2/2}(1+4\lambda^2+\lambda^4).
\tag{PT11}
\]

To check the arithmetic, put \(s=\lambda^2/2\) and use
\(\sum_{n\ge0}(2n+1)^2s^n/n!=e^s(1+8s+4s^2)\), dividing the upper Taylor numerator by (PT4). In particular \(K_u\) and the exterior variables below have uniformly bounded second moments on every bounded real \(\lambda\)-interval. They are not pointwise bounded independently of the random source order.

## 3. Root exclusion with repeated labels

For fixed odd ordered labels and \(z\ne u\), put

\[
M_z^{\mathrm{nr}}
=\sum_{j=1}^m\mathbf1_{\{p_j\in C_z,\ u\notin C_z\}}.
\tag{PT12}
\]

A nonzero value is even and at least two. The statement below allows \(z\) to coincide with some of the labels.

**Lemma 2.** With \(A=A_u(\mathbf p)\), for every label index \(j\),

\[
\boxed{
Q^{\varnothing,A}(z\leftrightarrow p_j,\ z\not\leftrightarrow u)
\le
\sum_{\ell\ne j}
\frac{G_{zp_j}G_{zp_\ell}\,
g_{A\triangle\{p_j\}\triangle\{p_\ell\}}}{g_A}.
}
\tag{PT13}
\]

**Proof.** Set \(A_j=A\triangle\{z\}\triangle\{p_j\}\). Switching the two marks \(z,p_j\) gives the exact identity

\[
Q^{\varnothing,A}(z\leftrightarrow p_j,\ z\not\leftrightarrow u)
=\frac{G_{zp_j}g_{A_j}}{g_A}
Q^{\{z\}\triangle\{p_j\},A_j}(z\not\leftrightarrow u).
\tag{PT14}
\]

This includes \(p_j=z\): the first sourced boundary is then empty, the marked self-connection is automatic, and the identity is unchanged. If \(p_j=u\), both event probabilities in (PT14) are zero.

On the event on the right, the component of \(z\) in the second single current avoids \(u\). Its boundary is the parity of one root mark \(u\), one mark \(z\), and the remaining labeled ports \(p_\ell\), \(\ell\ne j\). The component contains the \(z\) mark and avoids the \(u\) mark. Parity therefore forces it to contain an odd number of the remaining labels, hence at least one. This remains correct when some remaining labels coincide with \(z\), with each other, or with \(u\); labels at \(u\) cannot be in this component.

Thus the probability is bounded by the sum of the single-current events \(z\leftrightarrow p_\ell\). Add an independent vacuum current to each such single-current event, and switch \(z,p_\ell\) once more. This gives

\[
Q^{\{z\}\triangle\{p_j\},A_j}(z\not\leftrightarrow u)
\le\sum_{\ell\ne j}
\frac{G_{zp_\ell}
g_{A\triangle\{p_j\}\triangle\{p_\ell\}}}{g_{A_j}}.
\]

Multiplication by the prefactor in (PT14) proves (PT13). The proof adds a vacuum only after passing to a single-current event; it does not delete a sourced current from an arbitrary union event. \(\square\)

When \(m=1\), the sum is empty. This agrees with the deterministic absence of nonroot labels. Repeated labels \(p_j=p_\ell\) contribute \(G_{zp_j}^2g_A/g_A\), so no diagonal term is discarded.

## 4. The complete Taylor average cancels the rare normalizer

**Theorem 3.** Under \(\mathcal Q_u^\lambda\),

\[
\boxed{
\mathbb E M_z^{\mathrm{nr}}
\le\lambda^2\frac{F_z^2}{V}
\qquad(z\ne u).
}
\tag{PT15}
\]

Let \(L_x=\#\{j:p_j=x\}\) be the label multiplicity at a site. Then

\[
\boxed{
\mathbb E\bigl[L_x\mathbf1_{\{x\not\leftrightarrow u\}}\bigr]
\le\lambda^2\frac{w_xF_x}{V}.
}
\tag{PT16}
\]

For \(x=u\) the left side in (PT16) is zero.

**Proof.** Sum (PT13) over the selected label index \(j\) and insert (PT5). For each ordered distinct pair of indices \((j,\ell)\), the selected labels contribute independently
\(\sum_pw_pG_{zp}=F_z\). Removing these two labels leaves the root mark and an odd number \(m-2\) of labels. Their Taylor sum is exactly \(H_u(\lambda)\). Since \(m(m-1)/m!=1/(m-2)!\), the full upper bound is

\[
\frac{(\lambda b)^2F_z^2}{H_u(\lambda)}
\sum_{r\ge1,\ r\ \mathrm{odd}}
\frac{(\lambda b)^r}{r!}\langle\sigma_u M^r\rangle_0
=\lambda^2b^2F_z^2.
\]

This proves (PT15). For (PT16), select only indices \(j\) with \(p_j=x\), set \(z=x\) in (PT13), and use \(G_{xx}=1\). The two selected labels now contribute \(w_xF_x\); the same Taylor cancellation proves the stated bound. All repeated labels are included in these sums. \(\square\)

The cancellation takes place before estimating \(H_u\). A lower bound by its first Taylor term is neither needed nor inserted in (PT15)–(PT16). In particular these bounds do not carry an inverse distant two-point function or inverse root magnetization.

## 5. A window with or without internal source labels

Let \(W\) be a finite vertex set containing \(u\). Define

\[
M_W^{\mathrm{nr}}
=\sum_{C:\ u\notin C,\ C\cap W\ne\varnothing}
\#\{j:p_j\in C\}.
\tag{PT17}
\]

Each component contributes once. Write \(\partial_{\mathrm{in}}W\) for the inner vertex boundary, and let \(E(W)\) contain edges wholly inside \(W\). After deleting \(E(W)\), wire all vertices of \(W\) and count all labels in its wired component:

\[
\widehat K_W
=\#\{j:p_j\leftrightarrow W
\text{ using only edges in }E\setminus E(W)\}.
\tag{PT18}
\]

A label already in \(W\) is counted by its length-zero path. The following identity is exact:

\[
\boxed{\widehat K_W=K_u+M_W^{\mathrm{nr}}.}
\tag{PT19}
\]

A label in a component meeting \(W\) has an exterior first-entry path, or already lies in \(W\). Conversely an exterior path is a full-current path. Components meeting \(W\) are exactly the root component and the nonroot components counted in (PT17), which proves the identity.

**Theorem 4.** For arbitrary nonnegative source weights, including sources inside \(W\),

\[
\boxed{
\mathbb E M_W^{\mathrm{nr}}
\le\frac{\lambda^2}{V}
\left[
\sum_{z\in\partial_{\mathrm{in}}W\setminus\{u\}}F_z^2
+\sum_{x\in W}w_xF_x
\right].
}
\tag{PT20}
\]

If \(\operatorname{supp}w\cap W=\varnothing\), the second sum vanishes.

**Proof.** A nonroot component meeting both \(W\) and its complement contains an inner-boundary vertex different from \(u\). Its entire label count is included at least once in \(\sum_{z\in\partial_{\mathrm{in}}W\setminus\{u\}}M_z^{\mathrm{nr}}\). A nonroot component contained wholly in \(W\) has all of its labels inside \(W\), and their count is included in \(\sum_{x\in W}L_x\mathbf1_{\{x\not\leftrightarrow u\}}\). These two estimates may overcount components, which is harmless. Apply (PT15) and (PT16). \(\square\)

The word exterior needs care. Conditional on the full label record, \(\widehat K_W\) uses only exterior current counts. When the source support avoids \(W\), all labels are remote, so it is also a spatially separated observable of the exterior current and remote source record. When source labels can lie inside \(W\), (PT18) additionally uses that internal random label record. The latter case is not a claim of independence, or of a strictly separated source/current exterior sigma field.

## 6. Moving the root: the exact signed response

Let \(e=\{u,v\}\subset E(W)\) have positive coupling, and set

\[
t=\tanh J_e,
\qquad
\Psi_e=t^{1-2(n_1(e)\bmod2)},
\qquad
r_\lambda=H_v(\lambda)/H_u(\lambda)=m_v(\lambda)/m_u(\lambda).
\tag{PT21}
\]

The multiplier obeys \(t\le\Psi_e\le t^{-1}\). Under \(\mathcal Q_u^\lambda\),

\[
\mathbb E\Psi_e=r_\lambda,
\qquad
G_{uv}\le r_\lambda\le G_{uv}^{-1}.
\tag{PT22}
\]

To prove the second assertion, apply GKS to \(\sigma_{A_u(\mathbf p)}\) and \(\sigma_u\sigma_v\), obtaining \(g_{A_v}\ge G_{uv}g_{A_u}\), and reverse the roots for the opposite bound. Sum with the positive Taylor coefficients.

Tilt \(\mathcal Q_u^\lambda\) by \(\Psi_e/r_\lambda\), retain the ordered labels and the vacuum current, and resample only \(n_1(e)\) from its opposite-parity count law. This produces exactly \(\mathcal Q_v^\lambda\). Indeed, conditional on all other counts, the edge normalizer is \(\cosh J_e\) for even parity or \(\sinh J_e\) for odd parity. Multiplication by \(\Psi_e\) changes it to the opposite normalizer. After including the Taylor weight, the factor \(g_{A_u}\) has already canceled the sourced current partition function up to the common vacuum normalizer. Thus the simultaneous tilt also changes the label weights to the correct \(g_{A_v}/H_v\) weights. It is not a family of kernels with the old label distribution artificially held fixed.

Every transition leaves the labels and the current exterior of \(W\) unchanged, hence leaves \(\widehat K_W\) unchanged. Therefore

\[
\boxed{
\Omega_v(\lambda)-\Omega_u(\lambda)
=\frac{\operatorname{Cov}_{\mathcal Q_u^\lambda}
(\Psi_e,\widehat K_W)}{r_\lambda}
+\mathbb E_{\mathcal Q_u^\lambda}M_W^{\mathrm{nr}}
-\mathbb E_{\mathcal Q_v^\lambda}M_W^{\mathrm{nr}}.
}
\tag{PT23}
\]

This follows by applying (PT19) to both tilted expectations. The covariance is finite, with second moments controlled by (PT11). The local factor \(r_\lambda^{-1}\) is uniformly bounded for the fixed moved edge.

Let the square bracket in (PT20) include all boundary vertices, so that it is independent of the chosen root inside \(W\), and call the resulting upper bound \(\mathcal B_W\). The signed difference of the two nonnegative nonroot expectations in (PT23) has absolute value at most \(\mathcal B_W\), rather than twice that bound. This gives

\[
\left|
\Omega_v-\Omega_u-r_\lambda^{-1}
\operatorname{Cov}_{\mathcal Q_u^\lambda}(\Psi_e,\widehat K_W)
\right|\le\mathcal B_W.
\tag{PT24}
\]

By (PT7), the normalized spatial magnetization profile is exactly

\[
\boxed{
\frac{m_v(\lambda)}{m_u(\lambda)}
=\frac{F_v}{F_u}\frac{\Omega_u(\lambda)}{\Omega_v(\lambda)}.
}
\tag{PT25}
\]

Thus (PT23) is a signed formula for the deviation of nonlinear profile transport from linear profile transport. The finite source construction leaves the local-score/exterior covariance as an explicit object. Section 8 records its subsequent quantitative control for Gaussian sources in the companion profile proof, together with the macroscopic limitation of that result.

At \(\lambda=0\), define the law by its limit: \(m=1\), one label with weight \(w_pG_{up}/F_u\), then \(Q^{\varnothing,\{u\}\triangle\{p\}}\). Here \(K_u=\widehat K_W=1\), all nonroot counts vanish, and \(r_0=F_v/F_u\). Equations (PT7), (PT23), and (PT25) have their corresponding continuous interpretations, with \(m_u(\lambda)/(\lambda bF_u)\to1\). No division by \(H_u(0)=0\) is made.

## 7. Passage to the prescribed critical state and the scale budget

The retained finite-source current theorem applies to the critical, infinite-volume free nearest-neighbor Ising state on \(\mathbb Z^3\): for every fixed finite source set, the relevant marked two-current components are almost surely finite, and their finite free-box laws pass through finite-component localization. For a fixed finite label list, all component, exclusion, wiring, and multiplicity identities above therefore pass first on finite candidate marked components, including their zero crossing edges, and then by exhaustion of the candidate components. This is the same justified critical passage as in the fully read peer source proof and the own-unit batch-10 source-coupling audit.

For a fixed finite source \(w\), the Taylor law is a countable mixture of these fixed-source laws. Its coefficients are nonnegative and sum to \(H_u\). Tonelli proves the summed bounds. The bounded parity kernel passes first for cylinders and then for the integrable variables above; (PT11), or the finite source exponential series at fixed \(w\), controls the remaining source-order tail. This does not assume a uniform convergence theorem for an increasing number of current sources.

### Fixed-scale summable sources

The same result holds for every fixed nonnegative \(w\in\ell^1(\mathbb Z^3)\), with \(w\ne0\). This includes the Gaussian source at every fixed real scale. To prove the passage, truncate \(w\) to increasing finite sets, obtaining \(w^{(L)}\to w\) in \(\ell^1\). The spin sums converge uniformly over configurations. Since \(|G_{xy}|\le1\), the variances converge to a strictly positive \(V\), so the normalized sums \(Y^{(L)}\) also converge uniformly over configurations. Consequently \(F_u^{(L)}\), \(\mathcal M^{(L)}(\lambda)\), and \(H_u^{(L)}(\lambda)\) converge to their displayed limits, and the last one is positive for \(\lambda>0\).

The set of all finite ordered lattice label lists is countable. For each fixed list, its probability in (PT5) converges pointwise. The limiting Taylor series sums to one because the \(\ell^1\) source gives a bounded spin sum and all Taylor coefficients are nonnegative. Pointwise convergence of probability masses on a countable set, with limiting mass one, implies total variation convergence: restrict first to a finite set carrying arbitrarily large limiting mass and then bound its complement. Conditional on any particular list, its two-current law is identical for every source cutoff. Hence the full label/current mixtures converge in total variation as well.

The uniform bound (PT11) makes \(K_u\), \(M_W^{\mathrm{nr}}\), and \(\widehat K_W\), all at most \(m\), uniformly integrable: their tails are bounded by \(\mathbb E[m^2]/A\) above a cutoff \(A\). The limiting source-order second moment has the same upper bound by Fatou. Their expectations, and their covariances with the bounded \(\Psi_e\), therefore pass to the summable source. The finite window sums in (PT15)–(PT24) pass by pointwise convergence of \(F^{(L)}\), \(w^{(L)}\), and \(V^{(L)}\). This order first fixes the physical scale and window, then removes the source cutoff. It uses no growing-source current convergence theorem and introduces no cutoff-dependent pure-power normalization.

### Actual critical scale budget

Now let \(f\in C_c^\infty(\mathbb R^3)\) be fixed, nonnegative, and nonzero, and take all sufficiently large real scales \(N\),

\[
w_{N,x}=f(x/N),
\qquad
V_N=\langle M_N^2\rangle_0,
\qquad
F_{N,z}=\sum_xw_{N,x}G(z-x),
\qquad
\chi_N=\sum_{\|x\|_\infty\le\lfloor N\rfloor}G(x).
\tag{PT26}
\]

Use the already proved all-ratio susceptibility inequality and the infrared bound of the specified state:

\[
\chi_L/L^2\le C\chi_K/K^2\quad(L\ge K\ge1),
\qquad \chi_N\le CN^2.
\tag{PT27}
\]

For \(\|z\|_\infty\le N\), compact support and positivity give \(F_{N,z}\le C_f\chi_{C_fN}\le C_f'\chi_N\). A positive plateau in \(f\) contains a physical cube of fixed side. At every sufficiently small real mesh, its lattice translate contains at least \(c_fN^3\) ordered pairs for each displacement of norm at most \(c_fN\). Hence

\[
V_N\ge c_fN^3\chi_{c_fN}\ge c_f'N^3\chi_N.
\tag{PT28}
\]

All covariances in this counting argument are those of the fixed infinite critical state. The cube is a set of insertions, not a substitute finite-volume Gibbs law. The last inequality follows from (PT27) with a fixed scale factor. Floor changes alter constants only.

For \(W=\Lambda_R\), \(1\le R\le N\), (PT20) now yields

\[
\boxed{
\mathcal B_{N,R}(\lambda)
\le C_f\lambda^2
\left(\frac{R^2\chi_N}{N^3}+\frac{R^3}{N^3}\right)
\le C_f'\lambda^2
\left(\frac{R^2}{N}+\frac{R^3}{N^3}\right).
}
\tag{PT29}
\]

If the support of \(f\) is separated from the origin and \(R\) is less than its scaled separation, the \(R^3/N^3\) term is absent and the exterior covariance is spatially separated also in its source labels. The estimate is uniform on bounded nonnegative \(\lambda\)-intervals, on all the displayed real scales, and on moved roots in \(W\). In particular \(R_N=o(N^{1/2})\) gives a vanishing geometric error. This statement improves the earlier fixed-arbitrary-port boundary budget after the complete positive-source average; it does not improve that fixed-port theorem itself.

The same bound (PT29) holds for the actual Gaussian source \(w_{N,x}=\exp[-|x|^2/(2N^2)]\), for every sufficiently large real \(N\), with a fixed constant. Here is a direct shell proof. Uniformly for \(\|z\|_\infty\le N\), shells at distance comparable to \(2^jN\) from \(z\) carry Gaussian weight at most \(Ce^{-c4^j}\), once the first bounded number of shells is included in the constant. Thus (PT27) gives

\[
F_{N,z}\le C\chi_N\left(1+\sum_{j\ge1}4^je^{-c4^j}\right)\le C'\chi_N.
\]

The Gaussian has a positive fixed-height plateau on a cube of size proportional to \(N\), so the pair-counting lower bound in (PT28) is unchanged. For the matching upper bound, completing the square gives

\[
\sum_xw_{N,x}w_{N,x+y}
=e^{-|y|^2/(4N^2)}
\sum_xe^{-|x+y/2|^2/N^2}
\le CN^3e^{-|y|^2/(4N^2)}.
\]

The translated lattice Gaussian sum is uniformly bounded by \(CN^3\), including half-integer centers. Summation in dyadic displacement shells, followed by (PT27), proves \(V_N\le CN^3\chi_N\). Therefore \(V_N\asymp N^3\chi_N\), and substitution in (PT20) yields precisely (PT29), including its internal-label term. These estimates are taken after the fixed-scale \(\ell^1\) passage above. A Gaussian source does have internal labels; the source-record caveat following (PT20) still applies.

For subsequent translations, the convolution upper bound is in fact uniform over the entire lattice. Here is its full native Fourier proof. The positive-definite covariance has the retained spectral representation

\[
G(y)=\int_{[-\pi,\pi]^3}e^{ip\cdot y}\,\nu(dp),\qquad \nu\ge0,\quad \nu([ -\pi,\pi]^3)=G(0)=1.
\]

With the Fourier convention \(\widehat w_L(p)=\sum_xw_L(x)e^{-ip\cdot x}\), the all-index Poisson formula reads

\[
\widehat w_L(p)=(2\pi)^{3/2}L^3
\sum_{m\in\mathbb Z^3}e^{-L^2|p+2\pi m|^2/2}>0.
\]

Absolute summability of \(w_L\) allows interchange with the finite measure \(\nu\), so

\[
0\le F_{L,z}=\int e^{ip\cdot z}\widehat w_L(p)\,\nu(dp)
\le\int\widehat w_L(p)\,\nu(dp)=F_{L,0}.
\]

The first inequality uses \(G,w_L\ge0\); the upper inequality uses the absolute value of the integral, whose value is real. Apply the preceding shell estimate at zero and (PT27). For every fixed \(c\ge1\), this gives

\[
\boxed{
\sup_{z\in\mathbb Z^3}F_{cN,z}\le C_c\chi_N,
\qquad V_{cN}/V_N\le C_c.
}
\tag{PT29a}
\]

The variance ratio follows from \(V_L\asymp L^3\chi_L\) and the same all-ratio inequality. These are all-real-scale estimates. In particular, the Gaussian version of (PT29) holds with the same constant for every translated cube of radius \(R\le N\): its boundary has at most \(CR^2\) sites, its interior at most \(CR^3\), and \(w_N\le1\). The source-geometry budget alone needs no bound on the cube's location.

The strictly stronger retained susceptibility lower bound \(\chi_N/N^{4/3}\to\infty\) is not required for (PT29). No pure-power asymptotic, critical exponent, or near-critical extension is assumed here.

## 8. Companion estimate and the remaining macroscopic response

The finite source construction isolates the following exact covariance for the real positive tilt:

\[
\frac{1}{r_{\lambda,N}}
\operatorname{Cov}_{\mathcal Q_{u,N}^{\lambda}}
(\Psi_e,\widehat K_{W_N}).
\tag{PT30}
\]

The nonroot attachment error is controlled on windows growing as any fixed power below \(N^{1/2}\). Boundedness of the local parity score, the uniform source-order second moment, and cancellation of the rare source normalizer do not alone estimate (PT30). The companion `positive-tilt-radial-response.md` supplies the additional positive-field argument for the Gaussian source. Writing \(\rho_{N,x}(\lambda)=\Omega_{N,x}(\lambda)^{-1}\), it proves, uniformly for \(|u|,|v|\le AN\), \(|v-u|\le N\), and \(0\le\lambda\le Z\),

\[
|\Omega_{N,v}(\lambda)-\Omega_{N,u}(\lambda)|
+|\rho_{N,v}(\lambda)-\rho_{N,u}(\lambda)|
\le C_{A,Z}\lambda^2\frac{|v-u|}{N}.
\]

For adjacent roots, combine this with (PT23), (PT24), and (PT29). If \(R_N=\max\{2,\lfloor N^\alpha\rfloor\}\) with fixed \(0<\alpha<1/2\), the absolute value of (PT30) is at most

\[
C_{A,Z}\lambda^2\bigl(N^{-1}+N^{2\alpha-1}+N^{3\alpha-3}\bigr),
\]

which is integrable in \(dN/N\). This completes the local covariance estimate for the actual complete Gaussian source mixture. It does not extend to a fixed arbitrary remote odd source set, and internal random labels remain part of \(\widehat K_W\).

Order \(N\) adjacent moves still allow an order-one change in the macroscopic profile. The companion therefore retains the exact centered radial flow \(\partial_{\log N}\log\mathcal M_N(\lambda)=\lambda^2\operatorname{Cov}_{\mu_N}(q_N,\rho_{N,\cdot}(\lambda))\), with \(\mu_N(x)=b_Nw_N(x)(Gb_Nw_N)_x\) and \(q_N(x)=|x|^2/N^2\). Convergence of the relevant signed radial integrals, and the centered variance primitive needed for a fixed pure-power amplitude, remain unproved. The ensemble here is the actual nonlinear positive-source ensemble with a random finite number of labels; it is not an unconditioned vacuum ensemble or an assumed quantitative IIC mixing theorem.

The new finite arguments use only the ordinary switching lemma, zero-field positivity and pairing, and the displayed all-ratio/infrared inputs for the final scale estimate. The source-multiplicity proof at blob `ed714c80d02efcaac1d3136261465a64e5869dd6` supplies the distinct-port predecessor, but its review label is not used as a premise. Repeated-label parity, cancellation of the complete Taylor series, source labels inside the window, the simultaneous source-law tilt, and the nonlinear profile identity are proved explicitly above. No numerical experiment or literature-wide novelty claim is part of this derivation.
