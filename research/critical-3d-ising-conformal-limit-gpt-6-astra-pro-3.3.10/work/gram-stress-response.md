# The actual quadratic Gram spectrum: a vanishing part of the full SCT response

**Unit:** Ising 3.3.10. **Batch:** 13, 2026-10-12 UTC.  
**Author:** `/root/sct_annulus`.  
**Read baseline:** `a0aa3b505377eb4511b69cd1e3c7cd1d4b3928c9`.  
**Owned baseline tree:** `3b8e9c6a4a283c0d512ec19b1265506f4a4364e2`.  
**Status:** GT1--GT29 and the complete manuscript passed the
[full nonauthor review](gram-stress-response-review.md) by /root,
with no mathematical revision. The reviewed author freeze is Git blob
**eb4bc3c50dbe1e14e845cf8885db0672a2379b7b**, 31,043 bytes, 729 LF.
The independent review is Git blob
**aaac12113c6867fe16cc714a7ad9d6b58502aa68**, 16,144 bytes, 325 LF.
The author read all 325 review lines and accepts its complete scope.
Only this header changed after review; Sections 0--8 remain
byte-identical to the reviewed mathematical freeze. Author readback
does not create an additional independent review vote.

## 0. What is paid

The full AN22 projection asks for the stress seen by every microscopic
central spin pair. This note proves that its small-eigenvalue component
makes a vanishing contribution to the complete physical SCT response,
and bounds the dimension of the retained component. The split is
selected by the spectrum of the **original
reflected four-spin Gram matrix**. No independent-spin matrix, diagonal
matrix, positive replacement of the response vector, or new spin law
is introduced.

The important normalization is the one for which every actual smooth
two-field source, including every source Fourier modulation, has a
bounded Euclidean coefficient vector. In that normalization the Gram
trace has an original-mesh bound under M0 and MMS. Cutting at an
eigenvalue of size \(a\zeta_a^2\), where \(\zeta_a\to0\), pays the
entire omitted response at rate \(\zeta_a\) at each fixed radius.
The retained space has dimension at most \(C/(a\zeta_a^2)\), rather
than the original \(O(a^{-6})\) pair index count.

There are three distinct versions. With only the actual critical IR
bound, a weaker dimension estimate is available without M0. With
sampled M0 plus MMS, no pure-power or full-mesh assumption is needed
for the \(C/(a\zeta_a^2)\) count. Under the additional pointwise power
used in AN10, the omitted complete recentered response has the better
bound

\[
 C|p|\zeta_a R^{1/2-2\Delta}.
\]

In particular, \(\zeta_a=a^\delta\) pays a strictly positive mesh
power \(a^\delta\) in that part of the actual response. Alternatively,
\(\zeta_a=(\log(2/a))^{-1/2}\) retains at most
\(Ca^{-1}\log(2/a)\) modes under M0.

This does not prove a bound on the retained stress. The full signed
SCT shell, compact Ward identity, common nonzero stress amplitude,
and original non-Gaussian full scaling limit remain open. The new
content is a proved physical response comparison and a quantitative
dimension reduction, not merely a different name for an unknown norm.

## 1. Original fields, complete endpoints, and physical coefficient normalization

Work in the prescribed zero-field critical free NN state
\(\mu=\mu_{\beta_c}^{\mathrm f}\), with \(\beta=\beta_c\),
\(G(u,v)=\mu(\sigma_u\sigma_v)\), and

\[
 \Phi_a(h)=b_a\sum_u h(au)\sigma_u,
 \qquad b_a\in\mathbb R\setminus\{0\},\qquad
 d_a=b_a^2a^{-3}>0.
\tag{GT1}
\]

The actual raw tensor is the same one as in BW and AN:

\[
\begin{split}
 Q^0_{ii}(x)&=\frac\beta2(1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
 Q^0_{ij}\!\left(x+\frac{e_i+e_j}{2}\right)
  &=\frac\beta2(\sigma_{x+e_i}\sigma_{x+e_j}
                        -\sigma_x\sigma_{x+e_i+e_j}),\quad i<j,\\
 T_a^0(H)&=\sum_{i\le j}\nu_{ij}
       \sum_{u\in\Gamma_{ij}^a}H_{ij}(u)\widetilde Q^0_{ij}(u),
 \qquad \nu_{ii}=1,\quad \nu_{ij}=2\ (i<j).
\end{split}
\tag{GT2}
\]

Here the last line uses the actual physical component grids and the
tracefree diagonal projection from AN2. Equivalently one can use
\(Q^0\) itself with pointwise tracefree coefficients. No factor
\(a^3\) is inserted into this raw contraction. Cubic symmetry gives
\(\mu T_a^0(H)=0\) for every such coefficient array, including each
source Fourier coefficient.

Fix a nonnegative \(\rho\in C_c^\infty\) in one fixed central ball
of radius \(r_*\ge1\). Its sampled set is
\(I_a=\{u:\rho(au)\ne0\}\), so \(|I_a|\le C_\rho a^{-3}\)
on sufficiently small meshes. For a complete SK coefficient kernel,
use its source cube and cutoff \(\rho\), with \(\rho=1\) on the
two source projections, exactly as in AN14. The same \(\rho\) is
fixed over all source parameters in any asserted bounded family.

For each of the six original coefficient caps, use its own legal
coordinate site/bond reflection \(\theta=\theta_{a,R,\gamma}\).
The entire central source support and all stress spin endpoints lie
strictly on opposite sides. For \(R\ge R_0(r_*)\) and sufficiently
small \(a\), the existing SK cap geometry gives
\(\|\theta u-v\|_\infty\ge cR/a\) for every \(u,v\in I_a\).
All estimates below keep this complete endpoint condition. Distinct
caps are never combined as vectors in a common OS space.

Let \(\mathcal E_a=\{\{u,v\}\subset I_a:u\ne v\}\) be unordered
pairs. In the source-side OS form
\((A,B)_\theta=\mu[(\theta\overline A)B]\), define

\[
 E_e=\sigma_u\sigma_v-G(u,v),\qquad B_e=d_aE_e,
 \qquad
 \mathsf K_{a,R}^{\gamma}(e,f)=(B_e,B_f)_\theta
                         =d_a^2\mathsf G_{a,R}^{\gamma}(e,f).
\tag{GT3}
\]

Thus \(\mathsf G\) is exactly AN20 and \(\mathsf K\) is its
positive scalar multiple. The full unfiltered space and its OS norm
are unchanged. The matrix is real positive semidefinite by original
RP. It is defined from the infinite free state's finite local moments
at each fixed mesh, after their finite-box limits; no spectral
projection is passed through an outer-box limit.

For any complex \(h,j\) supported in \(I_a\), the exact centered
two-field source has the expansion

\[
\begin{split}
 A_a(h,j)&=\Phi_a(h)\Phi_a(j)-\mu[\Phi_a(h)\Phi_a(j)]
          =\sum_{e\in\mathcal E_a}\alpha_e(h,j) B_e,\\
 \alpha_{\{u,v\}}(h,j)
       &=a^3[h(au)j(av)+h(av)j(au)].
\end{split}
\tag{GT4}
\]

Diagonal pairs cancel exactly because \(\sigma_u^2=1\). There is
no missing ordered-pair factor. If \(|h|,|j|\le\rho\), then

\[
 \|\alpha(h,j)\|_{\ell^2}^2
 \le 2a^6\Big(\sum_u|h(au)|^2\Big)
             \Big(\sum_v|j(av)|^2\Big)
 \le C_\rho.
\tag{GT5}
\]

The first inequality follows from \(|z+w|^2\le2|z|^2+2|w|^2\)
and the unordered-pair count; the second is an elementary compact
lattice sum. In particular it has no Fourier frequency loss when
\(h=\rho e_k\), \(j=\rho e_l\), since \(|e_k|=|e_l|=1\).
GT4--GT5 use no moment premise or pointwise spin-decay assumption.

## 2. Three actual Gram trace bounds

For one original pair \(e=\{u,v\}\), the exact four-label upper
bound, after subtracting the internal pairing, gives

\[
\begin{split}
 0\le\mathsf G(e,e)
 &=\mu(\sigma_{\theta u}\sigma_{\theta v}\sigma_u\sigma_v)
                       -G(u,v)^2\\
 &\le G(\theta u,u)G(\theta v,v)
             +G(\theta u,v)G(\theta v,u).
\end{split}
\tag{GT6}
\]

This is the finite M13/SU8 inequality used in AN8, followed by the
free local limit. Reflection invariance makes the exact internal
pairing equal to \(G(u,v)^2\). There is no subtraction of unrelated
upper bounds. Summing GT6 over the **actual** diagonal entries of
GT3 proves the following bounds.

### 2.1 The original IR bound, without M0

The actual three-dimensional critical IR estimate and the cap gap give
\(G(\theta u,v)\le C a/R\). With
\(|\mathcal E_a|\le C_\rho a^{-6}\),

\[
 \boxed{\quad
 \operatorname{tr}\mathsf K_{a,R}^{\gamma}
                    \le C_\rho b_a^4 a^{-10}R^{-2}.
 \quad}
\tag{GT7}
\]

Neither a field variance bound nor existence of a field limit enters.
For the chosen target normalization \(b_a=ca^{3-\Delta}\), this
is \(C a^{2-4\Delta}R^{-2}\). Writing down that normalization in
GT7 does not assert that it has bounded field moments.

### 2.2 Sampled M0 plus MMS, without full-mesh interpolation

Assume M0 only on the original mesh set \(\mathcal A\), with a
nonnegative bump and a finite variance bound. By the already proved
M18 envelope transfer, on sufficiently small original meshes one
may use a fixed bump which is at least one on \([-2,2]^3\).
Write its variance bound as \(\mathfrak M\), and let
\(L=\lfloor1/a\rfloor\). The actual box covariance count gives
\(\chi(L)\le C\mathfrak M a^3/b_a^2\).

For completeness, the MMS step used here is at this single sampled
radius. Every \(z\) with \(\|z\|_\infty\ge L\) satisfies
\(G(z)\le G(Le_1)\). Every \(w\) in the cube of radius
\(\lfloor L/3\rfloor\) satisfies \(G(w)\ge G(Le_1)\).
There are at least \(cL^3\) such sites, so

\[
 \sup_{\|z\|_\infty\ge L}G(z)
 \le CL^{-3}\chi(L)
 \le C\mathfrak M\,a^6/b_a^2.
\tag{GT8}
\]

For our fixed large radii, every cross-plane distance exceeds \(L\).
Consequently GT6 and \(d_a^2=b_a^4a^{-6}\) give
\(\mathsf K(e,e)\le C\mathfrak M^2 a^6\), and hence

\[
 \boxed{\quad
 \operatorname{tr}\mathsf K_{a,R}^{\gamma}
                       \le C_\rho\mathfrak M^2.
 \quad}
\tag{GT9}
\]

The constant is uniform over all sufficiently large \(R\) and small
\(a\in\mathcal A\). It supplies no radius decay. In particular
it does not claim the global pointwise exponent \(2\Delta\) from
a sparse collection of scales. No lower or upper power window for
\(b_a\) is needed in GT8--GT9 beyond the stated nonzero normalization
and M0; no nearby unsampled mesh was used.

### 2.3 The additional AN10 power gives a decaying trace

Suppose separately that

\[
 b_a=ca^{3-\Delta},\qquad \tfrac12<\Delta<1,
 \qquad G(z)\le C_G(1+\|z\|_\infty)^{-2\Delta}.
\tag{GT10}
\]

This is an additional original-model premise. As established in the
owned bubble Theorem 4.1, full-small-mesh M0 with that fixed pure power
and MMS is one sufficient way to obtain it. GT10 may also be kept
directly, without asserting M0 elsewhere.

Each cross pairing in GT6 is now at most
\(C a^{4\Delta}R^{-4\Delta}\). Therefore

\[
 \boxed{\quad
 \operatorname{tr}\mathsf K_{a,R}^{\gamma}
                   \le C_{\rho,c,C_G}R^{-4\Delta}.
 \quad}
\tag{GT11}
\]

Indeed the total power is
\(b_a^4a^{-6}a^{-6}a^{4\Delta}=c^4\). This exact cancellation
is why the physical coefficient normalization in GT3 matters.

## 3. Spectral splitting in the same original OS space

Fix one mesh and cap. For a threshold \(\ell>0\), diagonalize the
actual finite real matrix \(\mathsf K\), with orthonormal real
eigenvectors \(v_j\) and eigenvalues \(\lambda_j\ge0\). Set

\[
 Q_-={\bf1}_{[0,\ell]}(\mathsf K),\qquad
 Q_+={\bf1}_{(\ell,\infty)}(\mathsf K),\qquad Q_-+Q_+=I.
\tag{GT12}
\]

The threshold convention includes the zero eigenspace in \(Q_-\).
For \(A=\sum_e\alpha_eB_e\), put
\(A_\pm=\sum_e(Q_\pm\alpha)_eB_e\). Then \(A=A_-+A_+\)
as actual finite spin polynomials, and their OS classes are orthogonal.
The induced OS projections are denoted \(P_-\) and \(P_+\).
Zero eigenvectors may represent nonzero ordinary spin functions,
but are null in this OS space; they pair to zero with every legal
opposite-side stress by OS Cauchy--Schwarz.

The physical coefficient estimate gives

\[
 \|A_-\|_\theta^2
   =\alpha^*Q_-\mathsf K Q_-\alpha
   \le\ell\|\alpha\|_2^2
   \le C_\rho\ell,
 \qquad A=A_a(h,j),\quad |h|,|j|\le\rho.
\tag{GT13}
\]

This is a bound on the true source, not a bound on a pseudoinverse
applied to a small eigenvalue. The omitted source is small even
when the stress has a large projection onto that same space.

For a complex actual opposite-side stress \(S=T_a^0(H)\), let
\(U=\theta S\) and

\[
 t_e=(B_e,U)_\theta=d_a\mu[S E_e],\qquad
 \|P_+U\|_\theta^2
   =\sum_{\lambda_j>\ell}
          \frac{|v_j^*t|^2}{\lambda_j}
   =t^*\mathsf K_{>\ell}^+t.
\tag{GT14}
\]

The full version is exactly AN21: the scalar \(d_a\) cancels
between \(t\) and \(\mathsf K^+\). The range condition for \(t\)
follows from the same original RP argument as in AN21. The filtered
inverse in GT14 is only on the displayed positive eigenvalues and
is a finite matrix. Its dimension satisfies the numerical consequence
of the actual trace bound

\[
 \operatorname{rank}P_+
 =\#\{j:\lambda_j>\ell\}
 \le\frac{\operatorname{tr}\mathsf K}{\ell}.
\tag{GT15}
\]

For complex coefficients, \(\mu[S A]=(\theta\overline S,A)_\theta\).
The real spectral projections commute with conjugation in the
real-measure OS space; hence
\(\|P_+\theta\overline S\|_\theta=\|P_+\theta S\|_\theta\).
Thus GT13 and AN8 prove

\[
\begin{split}
 |\mu[S A_-]|&\le C_\rho\sqrt\ell\,\|\theta S\|_\theta,\\
 |\mu[S A_+]|&\le\sqrt2\,C_{a,\theta}(\rho)
                              \|P_+\theta S\|_\theta.
\end{split}
\tag{GT16}
\]

For the second line, projection contraction is applied to the
source norm AN8. No covariance has been replaced by its absolute
matrix entries. No eigenvector sign is assumed positive.

## 4. The complete nonseparable physical kernel, including its derivatives

Use the precise compact source cube, modes, cutoff and tensor kernel
of SK13--SK25 and AN14. For each cap, the exact response is

\[
\begin{split}
 \mathfrak R_a^{\rm M}(\mathbb H)
  &=\sum_{\gamma}\sum_{k,l}
       \mu[T_a^0(\mathbb H_{kl}^{\gamma}) A_{kl}],\\
 A_{kl}&=\Phi_a(\rho e_k)\Phi_a(\rho e_l)
                    -\mu[\Phi_a(\rho e_k)\Phi_a(\rho e_l)] .
\end{split}
\tag{GT17}
\]

Every stress coefficient is pointwise tracefree, so the mean
subtraction changes no summand. In the \(\gamma\) summand replace
\(A_{kl}\) by \((A_{kl})_+^{\gamma}\) or
\((A_{kl})_-^{\gamma}\) from that cap's own matrix and threshold.
This defines \(\mathfrak R_{a,+}^{\rm M}\) and
\(\mathfrak R_{a,-}^{\rm M}\), with their exact sum equal to GT17.
These are finite-spin original-state response functionals, not
expectations under a modified Gibbs measure. Their Fourier sums
converge absolutely by the bounds just below.

Equivalently, at fixed mesh one can apply \(Q_\pm^\gamma\) to
the unordered central spin-pair coefficient of the full sampled
kernel, and then take its original expectation. Linearity of this
finite operation gives GT17's Fourier definition. Thus no change
of source Fourier representation changes the filtered functional.
The original ordered source sum and its centered diagonal cancellation
are retained before applying the filter.

The projector, source set, plane, threshold and Gram matrix are fixed
when the six source variables \(Y=(y,z)\) are differentiated. Define

\[
 \mathcal N_{a,4,+}^{\gamma}(\mathbb H)^2
 =\sum_{|\alpha|\le4}\int_{Q^2}
   \|P_+^{\gamma}\theta_\gamma
            T_a^0(\partial_Y^\alpha\mathbb H(\cdot;Y))
     \|_{\theta_\gamma}^2\,dY.
\tag{GT18}
\]

It is at most the corresponding full AN24 norm. No derivative of a
moving eigenspace has been omitted: the same central source envelope
is chosen before varying \(Y\). Dependence on the mesh and the fixed
radius is not differentiated in this argument.

At fixed mesh these are smooth functions with values in a finite
OS space. The six-dimensional Fourier estimate
\(\sum_{k,l}(1+|k|^2+|l|^2)^{-4}<\infty\), followed by
Hilbert-valued Parseval and DO24, gives

\[
\begin{split}
 |\mathfrak R_{a,-}^{\rm M}(\mathbb H)|
  &\le C_\rho\sum_\gamma\sqrt{\ell_{a,R}^{\gamma}}
                          \mathcal J_{a,4}(\mathbb H^\gamma),\\
 |\mathfrak R_{a,+}^{\rm M}(\mathbb H)|
  &\le C\sum_\gamma C_{a,\theta_\gamma}(\rho)
                          \mathcal N_{a,4,+}^{\gamma}(\mathbb H^\gamma).
\end{split}
\tag{GT19}
\]

Here \(\mathcal J\) is exactly the existing source-Sobolev
Dirichlet quantity of SK/AN, including the actual component grids.
For the first line, apply the first line of GT16 to each mode,
use weighted Cauchy--Schwarz, and use DO24 for the Hilbert-valued
Fourier square sum. For the second line use GT16's second line
and the same Parseval argument with \(P_+\). GT5 is frequency
independent, so four source derivatives still suffice.

In particular, if all required source derivatives have amplitude
\(A_R\), spatial derivative amplitude \(A_R/R\), and cap support
volume \(O(R^3)\), the already proved SK17 count gives

\[
 \mathcal J_{a,4}(\mathbb H^\gamma)
                      \le C a^{-1/2}R^{1/2}A_R.
\tag{GT20}
\]

All diagonal entries use the same cap at the same original vertex,
and the off-diagonal factor two remains in GT2. DO24 is used on the
original tensor before any projection; it is not applied to a new
nonlocal spin representative pretending to be a local tensor.

For a common threshold \(\ell_{a,R}\), the **whole** SK22 profiles
therefore obey

\[
\begin{split}
 |\mathfrak R_{a,-}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|
   &\le C|p|\sqrt{\ell_{a,R}}a^{-1/2}R^{1/2},\\
 |\mathfrak R_{a,-}^{\rm M}(\mathbb H_k^{\epsilon})|
   &\le C_k|p|\sqrt{\ell_{a,R}}a^{-1/2}R^{1/2-2k},\\
 |\mathfrak R_{a,-}^{\rm M}(\mathbb H_{{\rm rem},N}^{\epsilon})|
   &\le C_N|p|\sqrt{\ell_{a,R}}a^{-1/2}R^{1/2-2N}.
\end{split}
\tag{GT21}
\]

Here \(\epsilon\in\{0,a\}\) is the original continuous/corrected
stencil convention, not the spectral threshold. SK24 identifies the
complete recentered response with the physical common-center two-field
SCT shell. The pair-midpoint cosets and the complete Taylor remainder
are unchanged. Both SK30 pieces, including the cutoff-shift term,
remain inside \(\mathbb H_{\rm rec}^{\epsilon}\); SK31's source
derivatives have not been deleted or replaced by a similarity argument.
No fixed Taylor order is used to claim that the complete remainder
vanishes in the natural radius limit.

## 5. A positive mesh power for the omitted part and the remaining dimension

Let \(\zeta_a>0\) tend to zero along the original mesh set. For one
of the explicitly stated radius weights below, take

\[
 \ell_{a,R}=a\zeta_a^2 w_R^2.
\tag{GT22}
\]

GT21 gives the actual signed comparison

\[
 \boxed{\quad
 |\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})
    -\mathfrak R_{a,+}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|
       \le C|p|\zeta_a w_R R^{1/2}.
 \quad}
\tag{GT23}
\]

The precise three regimes, combining GT7, GT9 or GT11 with GT15, are:

| Premise | Weight \(w_R\) | Retained rank per cap | Omitted complete response |
|---|---|---|---|
| Actual critical IR only | \(R^{-1}\) | \(C b_a^4a^{-11}\zeta_a^{-2}\) | \(C|p|\zeta_a R^{-1/2}\) |
| Original sampled M0 and MMS | \(1\) | \(C\mathfrak M^2a^{-1}\zeta_a^{-2}\) | \(C|p|\zeta_a R^{1/2}\) |
| GT10, the target normalization and pointwise power | \(R^{-2\Delta}\) | \(Ca^{-1}\zeta_a^{-2}\) | \(C|p|\zeta_a R^{1/2-2\Delta}\) |

In the first row, the target normalization specializes its rank to

\[
 \operatorname{rank}P_+
     \le C_c a^{-(4\Delta-1)}\zeta_a^{-2}.
\tag{GT24}
\]

Thus even that version gives a smaller count than the original
\(O(a^{-6})\) space for a suitable slow tolerance, and uses no M0.
In the other two rows, examples are

\[
\begin{array}{c|c|c}
\zeta_a&\operatorname{rank}P_+&
\text{mesh factor in the omitted response}\\\hline
a^\delta\ (0<\delta<5/2)&O(a^{-1-2\delta})&a^\delta\\
(\log(2/a))^{-1/2}&O(a^{-1}\log(2/a))&(\log(2/a))^{-1/2}.
\end{array}
\tag{GT25}
\]

The harmless range \(\delta<5/2\) makes the first count strictly
smaller than \(a^{-6}\). It is not a new exponent restriction on
the field. No lower bound on the actual retained rank is asserted;
the matrix may have further null directions or a smaller spectrum.

At every sufficiently large **fixed** \(R\), GT23 tends to zero.
Consequently, with the relevant premises and original mesh set,

\[
\begin{split}
 \limsup_{a\downarrow0}
  |\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|
 &=\limsup_{a\downarrow0}
  |\mathfrak R_{a,+}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|,\\
 \lim_{R\to\infty}\limsup_{a\downarrow0}
  |\mathfrak R_a^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|=0
 &\Longleftrightarrow
 \lim_{R\to\infty}\limsup_{a\downarrow0}
  |\mathfrak R_{a,+}^{\rm M}(\mathbb H_{\rm rec}^{\epsilon})|=0.
\end{split}
\tag{GT26}
\]

The first equality permits an infinite value; it does not claim that
either sequence has a limit. The second statement uses the ordinary
meaning of vanishing in the outer radius limit. No choice \(R(a)\)
has been used. In particular the growing \(R^{1/2}\) error factor
in the sampled M0 row is harmless for this comparison's actual
mesh-first order, but would not license a reversed limit.

Under GT10, the second line of GT19 and AN11 show that a sufficient
remaining condition is

\[
 \limsup_{\substack{a\downarrow0\\a\in\mathcal A}}
   \sum_\gamma\mathcal N_{a,4,+}^{\gamma}
       ((\mathbb H_{\rm rec}^{\epsilon})^\gamma)
 \le C_{f,g}|p|R^\kappa,
 \qquad \kappa<2\Delta,
 \qquad R\ge R_0(f,g).
\tag{GT27}
\]

The same constant must work for all such large fixed radii. It gives
the retained signed shell bound \(C_{f,g}|p|R^{\kappa-2\Delta}\),
and GT26 then gives the full physical shell condition. This is
a weaker requirement on the controlled subspace than AN29, since it
omits an actual
orthogonal part whose physical contribution has now been proved
small. It is not claimed to be a strictly smaller norm for every
particular Ising profile, nor is GT27 proved here.

For a compact smooth source family, choose one common envelope,
source set and projection at each \(a,R,\gamma\). The proved
omitted-response bound is then uniform whenever the existing SK
coefficient derivative bounds are uniform on that family. A uniform
GT27 conclusion separately requires
\(\limsup_a\sup_{(f,g)\in\mathcal K}\) of its left-side sum, with
one constant, exponent and starting radius. A common envelope does
not supply that additional retained-stress estimate. A fixed safe
SCT time tube can be treated in this way after those same hypotheses
are supplied. The projectors are fixed during its source derivatives.

This note treats quadratic physical sources. It does not turn a
two-field spectral count into a bound for arbitrary higher-degree
Gram spaces or sum such degree-dependent spaces for characteristic
sources. AN's previously proved all-even source bound remains
available with its original assumptions.

## 6. The retained vector still has its original NN and current meaning

The entries in GT14 can be computed by the actual finite metric
responses of BW, without changing the spin field or its Gram matrix.
For the precise local functional \(\mathscr R_{a,H}^{h}\) in BW17,
at a fixed legal nonzero coupling parameter \(h\), BW18 gives

\[
 t_e=d_a\mathscr R_{a,H}^{h}(\sigma_u\sigma_v)
     =d_aG(u,v)\,
        \mathbb E^{\{u,v\}}_{\rm HT}
                         [\langle H,P(\eta)\rangle_a].
\tag{GT28}
\]

The second expression is CF16--CF18, first in finite boxes and
then in its specified finite-source free limit. These are reused
identities, not new local-response discoveries. The normalized
four-endpoint differences, local partition factors, diagonal
companion, actual tensor centers and factor two remain exactly
as in BW/CF. In a spectral component \(v_j^*t\), the coefficients
are signed, and possibly complex after forming a source combination.
That sum is not a positive sourced probability law. The source
denominators cannot be dropped by changing to a fresh spin mixture.

The first avenues checked in this batch do not add an estimate here:

* Exchange E5/E19 already gives exact separated-source cancellation
  for the local permutation scores. The full exchange proof also
  retains the nonlinear Gibbs density and the missing SCT Weyl
  multiplication term. Those identities do not identify the actual
  tensor with the contact score.
* The existing PI24--PI26 proves that checkerboard conditional
  prediction preserves the separated OS pairing exactly while the
  growing supports remain apart. Applying such a prediction before
  AN22 cannot create a smaller OS norm. This was found and read
  before treating conditional projection as a new candidate.
* CF16's shear parity is already fixed by the exterior/source parity;
  mixing the internal plaquette cycle does not change it. CF9 also
  retains its signed occupation term in addition to the localized
  joint deletion event. Neither may be discarded in GT28.

The new spectral splitting is a finite operation on the actual
central response space, followed by the quantitative physical
source bound GT13. It is not another application of those old
local cancellation identities.

## 7. A small rank alone cannot pay the remaining stress

The preceding dimension reduction does not imply GT27. This logical
boundary can be demonstrated while retaining even the entry scale
used to prove GT11. Consider the following finite matrix interface,
without claiming an Ising realization. Let \(M\asymp a^{-6}\),
take a positive unit vector \(v\) with
\(\max_e v_e\le Ca^3\), and put

\[
 \mathsf K=R^{-4\Delta}vv^*,\qquad
 \alpha=v,\qquad
 t=a^{-1/2}R^{1/2-2\Delta}v,
 \qquad B=a^{-1}R.
\tag{GT29}
\]

Such a vector can also be taken proportional to the GT4 coefficients
of two equal fixed positive compact smooth tests. Their coefficient
norm has positive finite upper and lower bounds on sufficiently small
meshes, so this unit normalization is harmless for the demonstrated
divergence. The maximum entry remains of order \(a^3\).
This matrix has the trace bound \(R^{-4\Delta}\), positive entries
of size at most \(Ca^6R^{-4\Delta}\), rank one, and
\(\begin{pmatrix}\mathsf K&t\\t^*&B\end{pmatrix}\succeq0\).
Indeed \(t^*\mathsf K^+t=B\). For all sufficiently small meshes,
its only nonzero eigenvalue exceeds the GT22 threshold of the GT10
row. The retained physical pairing is still
\(\alpha^Tt=a^{-1/2}R^{1/2-2\Delta}\).

This is only a non-implication among the trace, physical coefficient,
block-positivity and old stress bounds used above. It does not obey a
claimed complete Ising moment specification and is not a counterexample
to the original model or to a future stronger angular response theorem.
It shows precisely why counting the retained modes or bounding their
Gram trace cannot alone remove the remaining negative mesh power.
Control of their actual signed coupling vector is still required.

## 8. Source record, reading scope, and next obligation

The current repository guide was read completely from the root-supplied
`batch13-remote-repository-guide.md`, blob
`0f0b092d419aeb62b1cccce22a8c66929b38e05a`. Its first requested read
preceded the root's save and returned a missing-file result; it was
then read successfully in full. ENTRY, input/problem.md and input/README.md
were read completely at the new baseline. No AGENTS2.md or other unit's
proof was opened. Shared files and other units were not modified.

Actual source scopes for this new argument are recorded below. A source
read in full during the preceding batch and unchanged at this baseline
is distinguished from a new full read. These readings do not create
additional independent proof votes for the old manuscripts.

| Source | Exact use and read scope | Baseline blob |
|---|---|---|
| ENTRY | Complete current file and unchanged full target | `04351493f90131f488c66a025239f77ccf8da0ba` |
| input/problem.md | Complete current 18-line formal problem | `30a1064c0386821a8a3653fa52eb0e8791b92a76` |
| input/README.md | Complete current input and provenance | `900acd4fa53f3bb5ce4c5524a1c43387a612e159` |
| exchange-stress.md | Complete E1--E30 and all prose freshly read; exclude repeated exchange/loop identities and retain nonlinear RN/Weyl scope | `ccdf281da6844366a06e87c28e9a32296f107db8` |
| tensor-projection-iteration.md | Sections 1--3 and 7--9 completely freshly read, with the opening of Section 4 visible; adopted only the complete PI24--PI26 separation proof and its limitation | `6b9cb974dba315ef68ea01428b961e9a33bb483a` |
| bond-ward-response.md | Sections 3--4 freshly read in full; Sections 1--2 and BW23--BW27 had been read completely in the preceding HS review, unchanged here; reuse the actual normalized finite NN responses | `cab446978ca44a1c0847ac9bed13b1a425efb013` |
| current-fusion-response.md | Sections 0--4 freshly read in full, CF1--CF24; Section 6's free finite-source limit had been read completely in the preceding batch; preserve occupation, deletion, parity and diagonal companion | `bd902462ce68d91e63f4829f3084a753d159d99c` |
| sct-annulus-response.md | Complete proof authored and read with its full nonauthor review in batch 12; complete Sections 4--6 freshly read here, including AN14--AN29 and uniform-family correction, with AN12--AN13 visible; actual Gram and full Fourier interface reused | `ae92dbb0c8db014ba6f5d4a268658d9a80ed0b7a` |
| sct-kernel-response.md | Complete SK1--SK33 read in batch 12, unchanged; use SK13--SK25 and the fully retained SK30--SK31 through the freshly read AN interface; no old stencil/Wick proof is rerun | `ab6a66483a2f77c5729476148818ce14c04bb6f7` |
| diagonal-os-response.md | Complete DO1--DO28 read in batch 12, unchanged; retain DO24 with full endpoints and actual tracefree component grids | `fc15d04a61a85a048f4346d6f7bac748339fa43f` |
| moment-transfer.md | Complete M1--M18 read in batch 12, unchanged; finite four-label inequality and original-mesh positive-envelope transfer are the inputs | `7bb8d3ce97680dc8e090ef863e077c9bf85d811e` |
| bubble-from-spin-normalization.md | Sections 1--4 read completely in batch 12, unchanged; Sections 3--4 freshly read in full here and their preceding/following passages visible; use the sampled MMS cube argument separately from full-mesh Theorem 4.1 | `eb93f67f9ac9c5d2f8b654d1fbc4fe63dc6b042f` |
| history-stress-response.md | Complete HS1--HS30 independently reviewed by this author in batch 12, followed by the exact full-label correction and author readback; GT8 uses the same sampled-radius mechanism as HS22, not its later completion result | `541a45753ca72db4e239b3e4250cdd1427b57f18` |

The classical IR/MMS external input remains the fixed primary inspected
directly in batch 12: H. Duminil-Copin and R. Panis, *New lower bounds
for the (near) critical Ising and phi-four models' two-point functions*,
[arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), version
10 January 2025. That read covered the exact model/free prescription
(1.1)--(1.3), infinity norm, the MMS comparisons and axis monotonicity
in footnote 1, and IR (1.6) for \(\beta\le\beta_c\). No new theorem
from its remaining text is used here, and no fresh full-paper read is
claimed. The finite spectral decomposition and every new normalization,
trace, response and dimension estimate are proved in this manuscript.

Root assigned the actual AN22/AN29 bottleneck without a mathematical
conclusion. This branch selected and derived GT3--GT27 independently,
reported the normalization and cutoff mechanism, and only then formed
this manuscript. No new theorem from a concurrent author is an input.
The future full nonauthor review must be recorded separately; an author
readback is not an additional independent vote. The author has now read
the entire GT1--GT29 manuscript, including all source and limitation
paragraphs, and checked its new equation tags and text integrity. No
numerical or earlier proof checker was rerun.

The next concrete obligation is the original signed vector GT14/GT28
on the retained actual modes, with its complete source Sobolev budget
GT27. The small-eigenvalue response has been paid, but a collective
large mode can still carry the old divergence as GT29 explains.
General Schwartz sources crossing the shell, compact Ward, trace/source
matching, a common finite nonzero \(Z_T\), M0, the effective fixed pure
power and the entire full-mesh non-Gaussian conformal field target
remain separate obligations. No numerical checker or old enumeration
was run, and no navigation, source ledger, publication or forum action
was performed by this branch.
