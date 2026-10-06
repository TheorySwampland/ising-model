# Independent review: direct component deletion and the Binder-relative response

Research date: 2026-10-06. Reviewer: the independent source branch of the Ising 3.3.2 unit. The complete author manuscript reviewed is batch12-root-direct-component-response.md, GD1–GD32, 20551 bytes, SHA256 1e2e11261a57ed740166620742de3e8c2cc2a36f4aa88e4b9da93eb9753e09f1. This review does not modify that manuscript, the frozen TA proof, or any canonical or other-unit file. No checker, graph enumeration, numerical test, or later remote checkpoint was used.

**Verdict.** GD1–GD32 pass this mathematical review at the displayed hash. In particular, the new finite deletion estimate can be averaged under the complete positive Taylor law before any window cutoff. It proves the actual-model, all-source bound

\[
0\le\bar\alpha_{u\leftarrow v}
\le g^{-2}(1+6t^{-2})z^2(G^2*\ell_N^2)(v)
\le g^{-2}(1+6t^{-2})z^2T_N.
\tag{DR1}
\]

The two local even-source vacuum responses therefore have weighted norm at most \(C_Jz^4T_N\). With the explicitly additional Gaussian regular-variation hypothesis in GD22, the independently established \(T_N/B_N\) estimate makes each of them integrable relative to the actual surplus mass, uniformly for bounded positive field parameters. The local total-connection covariance divided by its own connection probability, \(z^2\), and \(B_N\) is likewise integrable in the displayed macroscopic root region. These are proved local response statements. They do not identify either response with the signed radial expression in the original scale equation.

## 1. The arbitrary-hole bound uses the correct mixed domains

Let \(\mathcal G\) be the finite induced cubic graph in GD7, with all retained bonds having coupling \(J>0\). Write \(t=\tanh J\), \(g_{\mathcal G}=G_{\mathcal G}(u,v)\ge t\), and \(\mathcal B=\mathcal G\setminus S\), where \(S\) avoids the adjacent vertices \(u,v\). The bond \(uv\) remains in \(\mathcal B\), including when \(\mathcal B\) is otherwise disconnected.

The BD mixed-domain current law is
\(\mu_{\{u,v\}}^{\mathcal G}\otimes\mu_0^{\mathcal B}\).
Only edges internal to \(\mathcal B\) are recolored. At fixed exterior first-current counts and fixed total internal counts, binomial color switching gives

\[
\begin{aligned}
\mathbb P(u\leftrightarrow v\text{ inside }\mathcal B)
&=\frac{G_{\mathcal B}(u,v)}{g_{\mathcal G}},\\
\mathbb P(u\leftrightarrow x\text{ inside }\mathcal B)
&=\frac{G_{\mathcal G}(v,x)G_{\mathcal B}(u,x)}
{g_{\mathcal G}}\qquad(x\in\mathcal B).
\end{aligned}
\tag{DR2}
\]

On the switched side the second current has boundary \(uv\), or \(ux\), and forces the required common-domain connection. The full first-current domain and its source partition are unchanged outside the switch. Disconnected vacuum components simply factor. The marked equality for \(x=u\) is the trivial path case.

If the first common-domain connection fails, a \(u\)-to-\(v\) path of the first sourced current must leave \(\mathcal B\). Its first exit supplies a vertex of the internal boundary \(\partial_{\mathcal G}\mathcal B\) connected to \(u\) inside \(\mathcal B\). A union bound and DR2 give exactly GD7. No probability of a full-domain visit has been substituted for the common-domain one.

For each boundary vertex \(x\), GKS gives

\[
G_{\mathcal B}(u,x)\le G_{\mathcal G}(u,x),\qquad
G_{\mathcal G}(v,x)\ge
g_{\mathcal G}G_{\mathcal G}(u,x).
\tag{DR3}
\]

If \(x\sim y\), \(y\in S\), a second GKS product and the retained single-bond lower bound give

\[
G_{\mathcal G}(v,y)\ge
G_{\mathcal G}(v,x)G_{\mathcal G}(x,y)
\ge tG_{\mathcal G}(v,x).
\tag{DR4}
\]

These inequalities remain valid when a queried vertex coincides with an endpoint. Inserting DR3 into GD7 costs \(g_{\mathcal G}^{-2}\). Overcounting each boundary vertex by all of its neighbors in \(S\), then using DR4, costs \(t^{-2}\) and at most six neighbors per vertex of \(S\). Thus

\[
0\le1-\frac{G_{\mathcal G\setminus S}(u,v)}{g_{\mathcal G}}
\le\frac{6}{g_{\mathcal G}^2t^2}
\sum_{y\in S}G_{\mathcal G}(v,y)^2.
\tag{DR5}
\]

This is valid for every such finite \(S\); it need not be connected, far from the root, or source-free. If the bound exceeds one it is still a valid upper bound.

There are two legitimate critical passages. One may apply the finite averaged inequality first and use the TA fixed-list limit, as the author does. Alternatively, for any one fixed finite \(S\), exhaust free outer boxes while keeping the hole fixed. The numerator converges to the prescribed free state on the graph with that finite hole removed, the denominator to \(g\), and the finitely many boundary correlations converge. This produces precisely the deleted-domain correlation in TA3. There is no need to postulate an infinite-volume mixed-current law with a random domain.

## 2. Component source partitions and label multiplicity remain intact

At a fixed ordered marked list, let \(Q=\mu_0\otimes\mu_A\), with
\(A=\{v\}\triangle\operatorname{par}P\) in the later odd mixture. For a component record \(C_{p_j}=S\) avoiding both roots, the first color changes from vacuum to \(uv\), while the second color and all its source constraints stay fixed. The crossing currents are zero. Summing its complete inside and outside weights therefore gives

\[
Q^+(C_{p_j}=S)
=Q(C_{p_j}=S)\frac{G_{\mathcal G\setminus S}(u,v)}
{g_{\mathcal G}}.
\tag{DR6}
\]

Sources of \(A\) may lie inside \(S\). Their factors are identical in both experiments; they are not silently removed. Records having a vanishing source partition contribute zero in the unnormalized identity. No division by their probability is needed.

Under \(Q^+\), the first current connects \(u\) to \(v\); thus the augmented root component counts precisely the labels that meet either old root in the comparison. The exact TA complement sum consequently reads

\[
\alpha=E_QM_u+
\sum_j\sum_{\substack{S\ni p_j\\S\cap\{u,v\}=\varnothing}}
Q(C_{p_j}=S)\Delta(S),
\qquad
\Delta(S)=1-\frac{G_{\mathcal G\setminus S}(u,v)}
{g_{\mathcal G}}.
\tag{DR7}
\]

For fixed \(y\), after inserting DR5, the occurrence/record sum equals the expected number of marked occurrences in the component of \(y\) when that component avoids both \(u,v\). Dropping only its exclusion of \(u\) bounds it by

\[
E_QM_y,\qquad
M_y=\sum_j\mathbf1_{\{p_j\in C_y,\ v\notin C_y\}}.
\tag{DR8}
\]

It is crucial that \(M_y\) is this occurrence count, rather than the number of distinct source sites. A label at \(u\) can contribute to \(M_u\); one at \(v\) cannot contribute to a nonroot component. Repeated labels at the same site each occur separately. DR7–DR8 establish GD12 with the stated \(6/(g_{\mathcal G}^2t^2)\) coefficient.

## 3. The complete Taylor average cancels its own rare normalizer

For \(y\ne v\), the retained PT13 twice-switching estimate at an odd ordered list is

\[
g_AQ(y\leftrightarrow p_j,\ y\nleftrightarrow v)
\le\sum_{\ell\ne j}
G_{\mathcal G}(y,p_j)G_{\mathcal G}(y,p_\ell)
g_{A\triangle\{p_j\}\triangle\{p_\ell\}}.
\tag{DR9}
\]

The first switch is along the marked connection \(y,p_j\). If \(p_j=y\), this is a length-zero path and the canceled boundary is retained. If \(p_j=v\), the left event is empty. In the second single current, the component of \(y\) avoiding \(v\) contains one observation mark and an odd number of remaining occurrences. It therefore contains at least one remaining marked index \(\ell\). This parity argument is on occurrences and remains true when sites repeat or the source at \(y\) cancels. Adding an independent vacuum to that single-current visit and switching again gives DR9.

Multiply DR9 by the original weight

\[
\frac{z^m\prod_j f(p_j)}
{m!\,H_v(z)}
\]

and sum over the chosen pair of distinct indices, all ordered sites, and all odd \(m\). Summing the two selected sites yields
\(\ell_y^2=(\sum_pG_{\mathcal G}(y,p)f(p))^2\).
The factorial identity \(m(m-1)/m!=1/(m-2)!\) leaves exactly the same odd root-\(v\) series \(H_v(z)\), because deleting two indices leaves an odd list. Hence

\[
E_{\mathcal Q_v^z}M_y\le z^2\ell_y^2.
\tag{DR10}
\]

At \(y=v\), its left side is zero. This derivation requires no variance-one convention for a finite nonnegative \(f\); rescaling \(f\) only changes its parameterization. There is no first-term lower bound for \(H_v\), no \(H_v^{-1}\) loss, and no Taylor exponential factor in DR10.

Inserting DR10 in GD12 gives

\[
\bar\alpha\le z^2\ell_u^2+
\frac{6z^2}{g_{\mathcal G}^2t^2}
\sum_yG_{\mathcal G}(v,y)^2\ell_y^2.
\]

The \(y=u\) summand is \(g_{\mathcal G}^2\ell_u^2\). Absorbing the first term gives exactly GD14 and its coefficient
\(g_{\mathcal G}^{-2}(1+6t^{-2})\).
This is a complete source-list average, not an average of covariances separately normalized under a changed root law.

## 4. Limit order and the positive-definite convolution maximum

The author keeps \(N\) fixed during the current and source passages. A precise permissible order is finite spatial support, finite odd-list cutoff, outer free volume tending to infinity for each fixed list, removal of the list cutoff using the retained factorial moments, and then removal of the Gaussian source cutoff. The already reviewed finite-component localization passes the marked connections. The augmented expectation may also be reconstructed by the bounded-score identity in GD15 and the same nonroot counts.

When finite sources are literal restrictions of the actual \(f_N\), their finite-state variances are at most one, and their convolutions are bounded by the actual \(\ell_N=G*f_N\). Thus one need not impose an incompatible new variance normalization. The Gaussian source and its polynomially weighted versions are summable. The marked pairing estimates give the needed spatial and Taylor uniform integrability. A proof that first normalizes finite sources by their own variances has the same limit, but the two conventions should not be mixed within a single displayed finite identity.

For each fixed \(N\), the native infrared bound
\(G(y)\le C(1+|y|)^{-1}\), together with the full Gaussian convolution, gives
\(\ell_N(y)\le C_N(1+|y|)^{-1}\).
Consequently \(T_N<\infty\), since its far summands are \(O_N(|y|^{-4})\). The translated convolution is finite as well. This supplies the domination for the finite averages. No decay of \(T_N\) as \(N\to\infty\) is claimed from this finiteness argument.

The covariance \(G\) is even, nonnegative, and positive definite on \(\mathbb Z^3\). The centered lattice Gaussian has a nonnegative Fourier transform by the full Poisson formula. If \(\rho_G\) is the finite spectral measure of \(G\), then

\[
\ell_N(x)=\int e^{ip\cdot x}\widehat f_N(p)\,\rho_G(dp)
\]

is positive definite. Pointwise products give positive definiteness of \(G^2\) and \(\ell_N^2\). It would be unjustified to multiply their Fourier distributions before proving summability. GD16 avoids that step: each factor is multiplied by the positive-definite Gaussian \(e^{-|x|^2/R^2}\). The resulting two functions are summable and positive definite. Their convolution has nonnegative Fourier transform, so its absolute value at \(v\) is at most its value at zero. It is also pointwise nonnegative.

As \(R\to\infty\), each summand of the convolution increases, including at a translated \(v\). Monotone convergence and the established finiteness at zero yield

\[
(G^2*\ell_N^2)(v)
\le(G^2*\ell_N^2)(0)
=\sum_yG(y)^2\ell_N(y)^2=T_N.
\tag{DR11}
\]

Thus the root-uniform bound is valid for the complete Gaussian source centered at zero. It does not translate or independently renormalize that source with the observation root. Hard spatial cutoffs, which need not preserve positive definiteness, are not used here.

## 5. Parity and integer-count Palm responses

The source branch rechecked the full current-count supplement VC1–VC13 at its current hash listed below. The integer identity is especially direct. For a nonnegative partition-measurable observable \(F\),
\(n_0(e)w(n_0)=Jw(n_0-1_e)\).
The resulting current has boundary \(uv\) and already joins \(u\) to \(v\); adding its one edge unit back changes no total-current partition. Including the partition ratio gives

\[
E_Q[n_0(e)F]=JgE_{Q^+}F.
\tag{DR12}
\]

The sign-sensitive version requires \(E_Q[n_0(e)|F|]<\infty\), which the supplement states explicitly. For finite marked counts this condition is automatic. The critical whole-list passage uses the uniform count exponential bound
\(E_{\mu_0}e^{s n_0(e)}\le e^{J(e^s-1)}\)
and factorial list moments, rather than boundedness of the parity score.

Together with TA9, this yields the complete odd-law identities

\[
0\le\operatorname{Cov}(\Psi_e^0,K_v)
=g\bar\alpha-tEM_u\le g\bar\alpha,
\qquad
0\le\operatorname{Cov}(n_0(e),K_v)=Jg\bar\alpha.
\tag{DR13}
\]

The conditional vacuum means are \(g\) and \(Jg\) for every list, so these really are covariances of the full mixture. This averaging property does not apply indiscriminately to the total-connection covariance.

In the even Palm map, selecting and removing one occurrence at \(x\) leaves the same current source boundary after inserting the root mark \(x\). Its remaining root-component count is \(K_x=c_C-1\). The original occurrence's surplus is \(c_C-2=K_x-1\), and the constant disappears after subtracting the vacuum mean. The factorial cancellation supplies exactly

\[
\pi_x=zf_N(x)H_x(z)/M_N(z)=zf_N(x)m_x(z),
\]

not the pair measure \(\mu_N(x)\). Therefore GD19 follows without a missing factor of \(z\), \(g\), \(J\), or two. Since \(m_x(z)\le z\ell_N(x)\),
\(\pi_x\le z^2\mu_N(x)\). DR1 and DR13 then give

\[
0\le\zeta_N^i(x;z)\le gC_Jz^4\mu_N(x)T_N,\qquad
0\le\mathfrak c_N^i(x;z)\le JgC_Jz^4\mu_N(x)T_N.
\tag{DR14}
\]

The existing identity \(\mu_N(1+q_N)=1+k_N\le4\) proves GD6, for example with \(C_J'=4gC_J(1+J)\). This is valid uniformly in the observation point and for every positive \(z\). The later bounds after division by the surplus mass are uniform on \(0<z\le Z\), because their same-scale denominator comparison depends on \(Z\).

This norm also controls an outer centered radial weight, since
\(|q_N-k_N|\le3(1+q_N)\). It does not turn the local edge score, whose edge varies with \(x\), into a physical common-temperature derivative or the original radial drift.

## 6. Conditional squared-convolution rates and actual denominators

The entire SC1–SC17 and GP1–GP19 proofs were read for this review. They both keep the actual Gaussian source and variance. Their shared additional assumption is
\(V_{\lambda N}/V_N\to\lambda^{3+\alpha}\) for every fixed positive \(\lambda\), with \(3/2\le\alpha<2\); write \(p=3-\alpha\in(1,3/2]\) and
\(L(N)=H_N/N^\alpha\).

The retained GM radial-mass conclusion gives
\(M(rN)/H_N\to c_\alpha r^\alpha\).
SC obtains its pointwise comparison from MMS: an inner cube bounds \(q(n)\) above by \(CH_n/n^3\), while a fixed annulus outside Euclidean radius \(\sqrt3n\) has mass at least \(cH_n\) and all its correlations at most \(q(n)\), proving the reverse bound. MMS then extends to every direction. This proves a two-sided envelope, not a pointwise amplitude limit.

The two-scale slow-factor estimate in SC8 follows from the ratio of \(H\) at two and monotonicity. In the Gaussian convolution its two power envelopes preserve the inner prefactor \(N^{-p}L(N)\); no extra \(N^\varepsilon\) is lost there. Splitting the \(G^2\ell_N^2\) sum at \(N\) gives

\[
T_N\le CN^{3-3p}L(N)^3\qquad(1<p<3/2).
\tag{DR15}
\]

At the endpoint the inner \(G^2\) shell sum must retain
\[
K_L(N)=1+\sum_{j\le\lceil2N\rceil}\frac{L(j)^2}{j},
\]
and the result is
\(T_N\le CN^{-3/2}L(N)[K_L(N)+L(N)^2]\).
The author correctly does not replace this sum by \(L(N)^2\log N\).

For the denominator, GP gives a useful independent route that requires only the upper axial comparison and the same radial mass limit. Since \(p>1\), the path majorant
\(\sum_j q(j)\) is finite. A fixed annulus inside the positive source region has two-point mass at least \(cH_N\), and its path numerator is at least \(cN\). The retained native capacity inequality therefore gives

\[
B_N\ge cH_N/N^2=cN^{1-p}L(N).
\tag{DR16}
\]

The native and independent augmented components are distinct experiments with the identical pair-source normalization \(V_N\). GP's second derivation checks that a fixed positive native-pair probability of macroscopic separation follows from the Gaussian radial mass, rather than assuming it from connectivity. Its query path is selected from the native record before sampling the independent augmented component, so its one- and two-visit formulas remain applicable. The outer-volume limit is at fixed \(N\).

Combining DR15–DR16 reproduces GD24–GD25, and slow factors are subpower. In particular their right sides are integrable in \(dN/N\). Under a separate pure-power envelope, the rates are \(N^{2-2p}\), and \(N^{-1}\log(2+N)\) at \(p=3/2\), respectively. The old native-path note already supplied the pure-power Binder lower bound; that special-case denominator is not a new theorem of GD.

The scalar surplus comparison in GD27 has its correct coefficient. From the retained same-source product,
\[
B_N=3\sum_jp_j^2,\qquad
\mathscr D_N(z)=\frac{z^4}{2}
\sum_j\frac{p_j^2}{1+p_jz^2/2},\qquad 0\le p_j\le1,
\]
one obtains
\[
\frac{z^4B_N}{6(1+z^2/2)}
\le\mathscr D_N(z)\le\frac{z^4B_N}{6}.
\tag{DR17}
\]

This is an exact comparison for the complete Gaussian, with its original variance; it is not an asymptotic expansion requiring \(z\to0\). DR14–DR17 therefore prove GD28 with the displayed supremum over \(0<z\le Z\) and all-real-width integral.

The full-mixture identity TA33 supplies
\(\bar\delta_u/\bar q_u=\Omega_v-\Omega_u+\bar\alpha\).
The retained adjacent profile error is \(C_{A,Z}z^2/N\), and the new augmentation is \(C_Jz^2T_N\). This proves GD29. The extra term \(1/(NB_N)\) is unconditionally integrable from the existing
\(N^{3/4}\log(2+N)B_N\to\infty\), since its eventual majorant is \(CN^{-1/4}\log(2+N)\). Its source normalization matches the Gaussian used here. The conditional assumption is still needed for \(T_N/B_N\).

## 7. Concrete risk findings and the remaining obstruction

No blocking mathematical correction was found. The potentially consequential issues have been resolved in the author text as follows.

| Potential issue | Checked resolution |
| --- | --- |
| Deleting a component carrying sources | The sourced-color inside and outside factors remain identical; only the vacuum factor changes in TA3. |
| A disconnected complement | The root edge survives, which suffices for BD's normalized switch; other vacuum components factor. |
| Repeated labels and labels inside the deleted region | Occurrences remain separate, and PT13 includes canceled boundaries and length-zero paths. |
| Small root magnetization or distant-source partition | The exact remaining odd series cancels \(H_v\) before estimation. |
| Infinite or nonsummable Fourier factors | Each positive-definite factor receives a Gaussian cutoff before convolution; nonnegative monotone convergence is used afterward. |
| Changing the Gaussian center with the root | The source is fixed at zero, and positive definiteness bounds the translated observation convolution. |
| An unbounded integer-current observable | VC uses uniform exponential count moments and independent list moments, not the bounded-score argument alone. |
| Wrong even Palm mass or surplus offset | The factor is \(zf_Nm_x\); the residual count is \(K_x-1\), whose constant vanishes in covariance. |
| Endpoint slowly varying loss | The sum \(K_L(N)\) is retained explicitly at \(p=3/2\). |
| Replacing a local response by a scale derivative | GD31 explicitly leaves the signed radial expression unidentified. |

The new result closes the previously missing relative integrability of the two particular local vacuum responses under Gaussian regular variation. It is quantitatively stronger than the earlier deterministic-window estimate for this application. The earlier exact parity identity, count identity, radial mass theorem, pure-power path lower bound, and amplitude primitive remain independently retained inputs with their original novelty boundaries.

An absolute sum of the common-response relative bound over order \(N\) adjacent roots still has majorant \(N^{3-2p}\), or \(\log N\) at the endpoint. Its failure to tend to zero is a limitation of that bound, not proof that the actual signed sum diverges. More directly, the original equation involves
\(-\nu_{N,z}(q_N-k_N)\), not either response measure in DR14. GD28 supplies no identity or summable majorant for that centered expression. The separate primitive
\(\int(k_N-(3+\alpha)/2)\,dN/N\) also lacks a proven finite limit. Thus no fixed amplitude, persistent Binder limit, full field law, or conformal covariance is inferred.

## 8. Exact source and reading record

The accompanying batch12-source-deletion-kernel-inputs.json records the full local input hashes, byte counts, and actual reading depths. The author GD manuscript and the new SC, GP, and current VC manuscripts were read completely. BD had already been fully and independently reviewed by this branch and was fully reread. TA was authored here, reviewed independently by the amplitude branch, and the source, score, mixture, Palm, and limiting sections were reread for this deduction. The complete PT12–PT16 proof was reread with its repeated-label cases. The relevant native capacity proof through (4.7), plus its conditional power section and strict radial consequence, was reread; this review does not claim a fresh full reading of its final geometric examples.

The GM radial mass theorem and strict weighted-radial growth are retained, already reviewed own-unit results. Their complete primary-source chains were not freshly reopened for this short deduction. The exact ES24 scalar formula and its stated Gaussian passage were reread; its underlying complete Lee–Yang audit was performed earlier in this source branch. No new external theorem is imported here and no result is treated as authoritative merely because it belongs to another unit.
