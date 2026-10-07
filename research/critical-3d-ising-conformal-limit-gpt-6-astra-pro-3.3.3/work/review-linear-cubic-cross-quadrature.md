# Independent review: both sparse linear/cubic cross actions

Date: 2026-10-07. Reviewer: audit-old-unit branch, Ising 3.3.3.

The object reviewed in full is `audit-mixing/sparse-cubic-probe/linear-cubic-cross-quadrature.md`, KQ1–31, **17,648 bytes / 472 lines**, SHA-256 `0e2057f21363d5428f0075a98a78cf65fc614fd35f35705ab00c34c104f114fc`, Git blob `2d75febb1943cefc106ae4d745d12971bf081bf7`. Every equation and the complete source/scope section were read. The author file has not been edited.

**Verdict.** No mandatory mathematical correction was found. KQ18 and KQ31 follow with the stated same-law, fixed deterministic trial, planar power upper bound, and outer-volume-first qualifications. The complete rectangular cross matrix is retained. The proof estimates its action on the displayed natural-scale trial arrays; it does not require a uniform Hilbert–Schmidt bound for its full overlapping matrix. Its endpoint is an original lattice fourth-kernel action, not an independently assumed continuum fourth kernel.

## 1. Premises and source scope

The finite law is the critical nearest-neighbor, zero-field, free Ising law in a box containing the planar window. All moments within an equation belong to this one law. The input is

\[
0\le G_\infty(z,w)\le C_P(1+|z-w|_\infty)^{-p},\qquad 1<p<3/2.
\tag{RK1}
\]

Finite-volume GKS domination and bounded spins give \(0\le G_N\le\min(1,G_\infty)\). Therefore the planar square sum \(s_2\) is uniformly finite. The mean sum over a window of physical bounded size is \(O(a^{p-2})\). For independent mask probabilities \(\pi_i\le C_\pi a^{2-p}\), their sum is \(\lambda_a\le Ca^{-p}\).

The trial coefficients are fixed before sampling the mask:

\[
b=a^{p/2}/c,\qquad \ell_i=b\,u(ai),\qquad t_S=b^3h(aS),
\tag{RK2}
\]

where \(S\) is an unordered three-element set and \(h\) is symmetric in its three arguments. Boundedness of \(u,h\) suffices through KQ18; the deterministic cell comparison requires the specified smoothness and bounded first derivatives. The constants may depend on these fixed trial norms. No estimate is asserted uniformly over arbitrary mask-adaptive optimizing arrays.

| Source | Exact version and review use |
|---|---|
| KQ author | Identity above; all 472 lines. |
| NK | `normal-ordered-kernel-notes.md`, 21,197 bytes / 524 lines, SHA-256 `772ae11f613ce91a855d49d1270bfa41aed8278474df0a5c53b322752753aa51`, blob `93dc5cace74b63ef73d407937f148d9cff052f6f`. The entire frozen proof was independently reviewed immediately before this task; the current bytes and the four-cycle/cell estimates NK23–24 were rechecked. |
| BF | `disjoint-triple-fluctuation.md`, 13,936 bytes / 356 lines, SHA-256 `768d94b5c2ebd0f3d1cabb51e2f2d708cfc30cbdd37dfe3bd56826972a28ec36`, blob `3aa7e880c9148fdfe112f9d7b8dc88e742b7a7e8`. §1, BF1–7, was read in full and its independent Bernoulli counting was reconstructed below. The later sixth-cumulant/overlap theorem stack is not a dependency of this KQ review. |
| SR | `sparse-row-norm.md`, 7,422 bytes / 201 lines, SHA-256 `9d0953e2f6fe03123191a96d50dba31d52eaf14329c60e244cd9ebae3237df67`, blob `62edd493f4c00dc80d825b5365f7bf39086c29e1`. All 201 lines were independently reviewed immediately before this task. Only its fixed-parameter exponential estimate, independently repeated here, is necessary. |
| SL | Own `work/sparse-plane-linear-observation.md`, 15,560 bytes / 263 lines, SHA-256 `5c0eccff5905fd707015010bde3cd6d4954a27d657caabc9f58e1d3a51138c19`, blob `7fc53abfeee95250f5fd8c4670724ccffe7121cc`. The exact mask and coefficient normalization is used. Its Riesz/noise-limit theorem is not assumed in KQ. |
| Finite current input | The actual four-point inequality in NK follows from finite switching in Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §3.1–3.2](https://arxiv.org/html/1912.07973v4#S3). The finite identity and the repeated-label leaf argument were reconstructed and directly source-checked in the preceding NK/SR reviews. No high-dimensional scaling consequence or infinite-current construction is imported. |

The point-kernel/AS bridge is deliberately not reviewed or assumed here. KQ only requires RK1, which remains a conditional actual-model bound rather than a proved value of the critical exponent.

## 2. Exact same-law cross matrix and its disjoint weighted budget

For three distinct sites \(S=\{j,k,l\}\),

\[
\zeta_S=\sigma_j\sigma_k\sigma_l
-G_N(j,k)\sigma_l-G_N(j,l)\sigma_k-G_N(k,l)\sigma_j.
\]

Expanding \(E_N[\sigma_i\zeta_S]\) subtracts precisely the three pairings in the fourth cumulant. Thus

\[
\mathsf K_{N,B}(i,S)=U_{4,N}(i,S)
\tag{RK3}
\]

holds also when the singleton row \(i\) belongs to \(S\). Such a row coincidence is a repeated labelled spin, not an extra independent observation.

For the off-overlap portion, \(i\notin S\), all four observed sites are distinct. The exact probability of that row and input is \(\pi_i\pi_S\), so

\[
Q_{4,a,N}=E_B\|\mathsf K^{\rm off}_{N,B}\|_{\rm HS}^2
=\sum_{i\notin S}\pi_i\pi_SU_{4,N}(i,S)^2.
\]

By the probability upper bound and the labelled four-cycle volume sum,

\[
Q_{4,a,N}\le C a^{8-4p}
\sum_{z_1,z_2,z_3,z_4\in\Lambda_a}U_{4,N}(z_1,z_2,z_3,z_4)^2\le C.
\tag{RK4}
\]

This enlarges an unordered sum to an ordered one by an inequality. It does not assert a missing-factor equality. NK's volume estimate includes repeated labels in the larger sum; its four-cycle integrability requires the strict inequality \(p<3/2\).

Define the deterministic disjoint means

\[
q_1(i)=\sum_{S\not\ni i}\pi_S b^3h(aS)U_{4,N}(i,S),\qquad
q_3(S)=\sum_{i\notin S}\pi_i b\,u(ai)U_{4,N}(i,S).
\tag{RK5}
\]

They agree with the corresponding disjoint-action means when the output row is present. They are not the mean of the complete matrix with its overlapping sources included.

## 3. Two disjoint fluctuation estimates, with their actual mask weights

For any two triples,

\[
\operatorname{Cov}(\xi_S,\xi_T)
=\pi_{S\cup T}(1-\pi_{S\cap T})\ge0.
\tag{RK6}
\]

For disjoint triples the convention \(\pi_\varnothing=1\) makes this covariance zero. If the intersection is nonempty, it is bounded by \(\pi_S\pi_{T\setminus S}\). For a fixed \(S\), splitting by \(|S\cap T|=3,2,1\) gives

\[
\sum_T\operatorname{Cov}(\xi_S,\xi_T)
\le\pi_S L_a,\qquad
L_a=1+3\lambda_a+\frac32\lambda_a^2.
\tag{RK7}
\]

The identical triple contributes one term, at most \(\pi_S\). A shared pair has three choices and one external site, giving \(3\pi_S\lambda_a\). A shared singleton has three choices and an unordered external pair, giving \(3\pi_S\lambda_a^2/2\). Omitting exclusions can only enlarge these nonnegative sums. No inverse probability or division by a potentially zero \(\pi_S\) is involved.

For a fixed singleton output row \(i\), each input triple avoids \(i\). Therefore \(\xi_i\) is independent of the centered off-action sum. Write \(d_{i,S}=h(aS)U_{4,N}(i,S)\). The variance is a quadratic sum in RK6. Taking absolute values and using \(2|d_{i,S}d_{i,T}|\le d_{i,S}^2+d_{i,T}^2\), symmetry in \(S,T\) and RK7 give

\[
\begin{split}
E_B\|\mathsf K^{\rm off}t-q_1|_B\|_2^2
&\le b^6\|h\|_\infty^2 L_a
\sum_i\pi_i\sum_{S\not\ni i}\pi_SU_{4,N}(i,S)^2\\
&\le C b^6(1+\lambda_a+\lambda_a^2)Q_{4,a,N}\le Ca^p.
\end{split}
\tag{RK8}
\]

The exponent is \(3p-2p=p\). Terms of higher powers \(a^{2p},a^{3p}\) are harmless. Deterministic signed \(h\) is allowed; no sign of a fourth-cumulant bilinear form is assumed.

In the adjoint direction, condition only in the algebraic sense of multiplying by \(\xi_S\); all singleton input variables \(\xi_i\), \(i\notin S\), are mutually independent and independent of that row indicator. The exact variance is

\[
E_B\|({\mathsf K}^{\rm off})^T\ell-q_3|_{\binom B3}\|_2^2
=b^2\sum_S\pi_S\sum_{i\notin S}\pi_i(1-\pi_i)u(ai)^2U_{4,N}(i,S)^2
\le Ca^p.
\tag{RK9}
\]

There is no triple-intersection counting factor in this direction. The formulas remain valid for empty masks and probabilities zero or one. The proof does not condition on a probability-zero row event.

## 4. Repeated observed sources: both overlap actions vanish, at different rates

The exact binary-spin calculation is

\[
U_{4,N}(i,i,j,k)
=G_N(j,k)-G_N(i,i)G_N(j,k)-2G_N(i,j)G_N(i,k)
=-2G_N(i,j)G_N(i,k).
\tag{RK10}
\]

For an observed singleton row, let \(V_i^-=\sum_{j\ne i}\xi_jG_N(i,j)\). It is independent of \(\xi_i\). The unordered input pairs give

\[
|({\mathsf K}^{\rm ov}t)_i|
\le2b^3\|h\|_\infty\sum_{\substack{j<k\\j,k\ne i}}\xi_j\xi_kG_N(i,j)G_N(i,k)
\le b^3\|h\|_\infty(V_i^-)^2.
\tag{RK11}
\]

The mean of \(V_i^-\) is uniformly bounded by the planar first sum and the factor \(a^{2-p}\). Moreover,

\[
\begin{split}
\log E_Be^{V_i^-}
&\le\sum_{j\ne i}\pi_j(e^{G_N(i,j)}-1)\\
&\le E_BV_i^-+(e-2)C_\pi a^{2-p}\sum_jG_N(i,j)^2\le C.
\end{split}
\tag{RK12}
\]

Thus \(E_B(V_i^-)^4\le4!E_Be^{V_i^-}\le C\), uniformly. Independence of the one actual row indicator proves

\[
E_B\|{\mathsf K}^{\rm ov}t\|_2^2
\le Cb^6\sum_i\pi_i E_B(V_i^-)^4
\le C a^{3p}a^{-p}=Ca^{2p}.
\tag{RK13}
\]

No second copy of the row probability appears even though the row label is also a member of the input triple.

For an observed triple \(S=\{i,j,k\}\), its three overlapping singleton inputs are already present. Applying RK10 and the three-term square inequality gives

\[
|((\mathsf K^{\rm ov})^T\ell)_S|^2
\le Cb^2\bigl[G_{ij}^2G_{ik}^2+G_{ji}^2G_{jk}^2+G_{ki}^2G_{kj}^2\bigr],
\]

where the constant contains \(\|u\|_\infty^2\). Multiplying by the one triple probability \(\pi_S\), enlarging the unordered anchor sums, and using the square sum twice gives

\[
E_B\|({\mathsf K}^{\rm ov})^T\ell\|_2^2
\le Cb^2a^{6-3p}|\Lambda_a|s_2^2
\le Ca^{4-2p}.
\tag{RK14}
\]

The distinction between RK13 and RK14 is necessary. In particular \(4-2p<p\) when \(p>4/3\), so the adjoint overlap estimate has not been uniformly replaced by \(O(a^p)\).

Combining disjoint fluctuations and overlaps with a square triangle inequality gives exactly KQ18:

\[
E_B\|\mathsf Kt-q_1|_B\|_2^2\le Ca^p,
\qquad
E_B\|\mathsf K^T\ell-q_3|_{\binom B3}\|_2^2
\le C(a^p+a^{4-2p}).
\tag{RK15}
\]

This does not imply boundedness of the full matrix's Hilbert–Schmidt norm. The same actual repeated-label identity is the reason that the stronger Hilbert–Schmidt assertion can fail in the range discussed in NK31.

## 5. Exact cell means: powers of the mesh and two different unordered factors

Now fix \(\alpha,c>0\), \(\rho\in C_c^\infty(\mathbb R^2)\) nonnegative, and a rectangle with a fixed margin around its support. Use the prescribed mask

\[
\pi_i=1-e^{-\alpha c^2a^{2-p}\rho(ai)},\qquad
\rho_a|_{C_{a,i}}=\frac{\pi_i}{\alpha c^2a^{2-p}},
\qquad u_{4,a,N}|_{C_{a,z_1}\times\cdots\times C_{a,z_4}}
=c^4a^{-2p}U_{4,N}(z_1,z_2,z_3,z_4).
\tag{RK16}
\]

The half-open cell convention makes every displayed value at a lower cell corner unambiguous. Excluding a source coincidence means excluding equal cell labels, not merely excluding a null geometric diagonal of continuous variables.

For a singleton row and an unordered input triple, substitution gives

\[
b^2\pi_SU_{4,N}(i,S)
=\frac{a^p}{c^2}\,\alpha^3c^6a^{6-3p}\,
  \frac{a^{2p}}{c^4}u_{4,a,N}(ai,aS)\prod_{j\in S}\rho_a(aj)
=\alpha^3a^6u_{4,a,N}(ai,aS)\prod_{j\in S}\rho_a(aj).
\]

The three input cells have volume \(a^6\), and their integral counts each unordered triple six times. Therefore \(q_1(i)=b m_1(ai)\) with the prefactor \(\alpha^3/6\) in KQ22.

For a triple output row and one singleton input,

\[
b^{-2}\pi_iU_{4,N}(i,S)
=c^2a^{-p}\,\alpha c^2a^{2-p}\,
  \frac{a^{2p}}{c^4}u_{4,a,N}(ai,aS)\rho_a(ai)
=\alpha a^2u_{4,a,N}(ai,aS)\rho_a(ai).
\]

There is one input cell, so \(q_3(S)=b^3m_3(aS)\) with prefactor \(\alpha\), without an input ordering factor. All normalization constants \(c\) cancel. This proves KQ23–24 exactly, before any limit.

The output norm has its own, separate ordering factor. For deterministic cellwise errors \(e_1,e_3\), with \(e_3\) symmetric,

\[
E_B\sum_{i\in B}|b e_1(ai)|^2
=\alpha\int\rho_a|e_1|^2,
\]
\[
E_B\sum_{S\in\binom B3}|b^3 e_3(aS)|^2
=\frac{\alpha^3}{6}\int
\mathbf1_{\{\text{three row cell labels distinct}\}}|e_3|^2
\prod_{j=1}^3\rho_a(y_j)\,d\mathbf y.
\tag{RK17}
\]

The second formula follows from \(b^6\pi_S=\alpha^3a^6\prod_{j\in S}\rho_a(aj)\). It is an equality on the actual observed unordered triples. It is not a probability assigned to six independent labels.

## 6. Removing cell exclusions and sampled weights in the deterministic action

Let \(E_a\) be the four-distinct-cell event in KQ22. Its complement implies \(|x_j-x_k|_\infty<a\) for at least one pair of the four continuous variables. NK's common four-cycle majorant therefore gives

\[
\|u_{4,a,N}\|_{L^2(K_a^4)}^2\le C,
\qquad
\|\mathbf1_{E_a^c}u_{4,a,N}\|_{L^2(K_a^4)}^2\le Ca^{\eta_4},
\quad 0<\eta_4<2-\frac{4p}{3}.
\tag{RK18}
\]

The domain lies in one common bounded enlargement of the observation rectangle. The same bound covers repeated output triple cells; on those cells \(m_3=0\). These are volume norms used only for the deterministic mean comparison. The actual lower-order mask weights for overlap terms have already been treated in §4 and are not replaced by RK18.

For \(i\in\Lambda_a\) and \(x\in C_{a,i}\), the exponential remainder yields

\[
|\rho_a(x)-\rho(ai)|\le\frac{\alpha c^2}{2}a^{2-p}\|\rho\|_\infty^2.
\]

Smooth sampling adds \(O(a)\). The fixed margin around \(\operatorname{supp}\rho\) ensures that all sufficiently small-mesh support cells are represented; enlarging constants deals with the remaining bounded range of meshes. Smooth trials can be taken on the fixed common neighborhoods used by the author. Thus the actual weight errors satisfy

\[
\|u_a\rho_a-u\rho\|_{L^2(K_a)}
+\left\|h_a\prod\rho_a-h\prod\rho\right\|_{L^2(K_a^3)}
\le Ca^{2-p}.
\tag{RK19}
\]

Here \(a\le a^{2-p}\) since \(1<p<2\). All input functions have uniformly bounded norms and support in one fixed region.

For example, writing \(\kappa_a=u_{4,a,N}\), \(w_a=h_a\prod\rho_a\), and \(w=h\prod\rho\), the singleton-output difference, apart from its fixed prefactor, is

\[
\int\mathbf1_{E_a}\kappa_a(w_a-w)
-\int\mathbf1_{E_a^c}\kappa_a w.
\]

Cauchy–Schwarz in the input variables followed by integration in the output bounds the first squared norm by \(\|\kappa_a\|_2^2\|w_a-w\|_2^2\), and the second by \(\|\mathbf1_{E_a^c}\kappa_a\|_2^2\|w\|_2^2\). The same argument with one input variable proves the triple-output bound. Hence

\[
\|m_1-v_1\|_{L^2(K_a)}^2+
\|m_3-v_3\|_{L^2(K_a^3)}^2
\le C(a^{\eta_4}+a^{4-2p})\le Ca^{\eta_4}.
\tag{RK20}
\]

This proves KQ29, including output cell repetitions. Since both means and the final \(v_1,v_3\) remain cellwise constant in their output variables, RK17 converts RK20 directly into the correctly weighted finite coefficient norm. No evaluation of an arbitrary continuum \(L^2\) representative at a lattice point occurs.

Combining RK15, the exact cell identities, and RK20 gives the author's full conclusion

\[
\boxed{
E_B\|\mathsf K_{N,B}t_{a,B}-b v_{1,a,N}|_B\|_2^2
+E_B\|\mathsf K_{N,B}^{T}\ell_{a,B}
          -b^3v_{3,a,N}|_{\binom B3}\|_2^2
\le Ca^{\eta_4},\quad 0<\eta_4<2-\frac{4p}{3}.}
\tag{RK21}
\]

The comparison of exponents is valid: \(\eta_4<p\) and \(\eta_4<4-2p\) throughout \(1<p<3/2\). A squared triangle inequality suffices; no cross-error independence is needed.

## 7. Continuous normalization check and strict remaining scope

If a later independent argument identifies the same-law fourth-kernel limit, KQ's two action constants fit the continuous bilinear form. The singleton output norm has mass \(\alpha\); its cubic-to-linear mean has factor \(\alpha^3/6\). The triple output norm has mass \(\alpha^3/6\); its linear-to-cubic mean has factor \(\alpha\). Both products are

\[
\frac{\alpha^4}{6}\int
u_4(x,y_1,y_2,y_3)u(x)h(y_1,y_2,y_3)
\rho(x)\prod_j\rho(y_j)\,dx\,d\mathbf y.
\tag{RK22}
\]

This is an algebraic interface check only. In particular, KQ31 stops at the deterministic lattice kernel \(u_{4,a,N}\). Strong convergence to a specified continuous action requires the same actual sequence and an additional kernel-identification input. Weak moment convergence alone does not provide it. This review neither presupposes nor independently reaudits AS or that bridge.

All finite estimates are uniform in free outer boxes containing the observation window. At fixed real \(a\), there are finitely many sites, masks, moment entries, and coefficient sums. Free-volume convergence of the same-law moments therefore passes every displayed matrix action and deterministic cell integral to the infinite free state first. The deterministic integrals are finite sums of moments with fixed cell weights. No infinite covariance inverse, infinite conditional denominator, or exchange of a volume limit with a continuum optimization is involved.

The result does not prove uniform bounds for arbitrary adaptive cubic coefficients, convergence of optimized complete Gram inverses, full microscopic posterior convergence, a strict actual four-point amplitude, or boundary sufficiency. The nonzero exponent \(\eta_4\) also disappears at \(p=3/2\); that endpoint is not included.

This review uses exact finite calculations and the already checked cycle-envelope theorem, rather than numerical checks or another review's status label. The current author bytes and every frozen dependency used above remain unchanged.


## Publication adoption record

The root read all 472 author lines and all 334 lines of this complete non-author review. The [adopted source](linear-cubic-cross-quadrature.md) changes only its opening review status and appends a publication/source-location note. All preceding review bytes are preserved, including the exact frozen author and source identities. Both actual cross actions end at the original deterministic lattice fourth kernel under the planar upper bound. No additional continuum identification has been inserted into KQ.
