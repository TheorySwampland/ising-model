# Third occupation moment of the original source-current root component

Ising 3.3.5, 2026-10-12 UTC. Mathematical author: /root/advance_current_occupation.
New finite author candidate, pending a separate complete nonauthor review.
The original three-dimensional critical non-Gaussian conformal full
scaling-limit problem remains **OPEN**. At author freeze this main/source
pair has **zero independent review votes**.

## 1. Result and exact scope

Keep a finite loopless zero-field free Ising ferromagnet with finite pair
couplings \(J_e\ge0\), the unchanged full nonnegative source
\(X=\sum_xw_x\sigma_x\), and
\[
 G_{ij}=E_0\sigma_i\sigma_j,\qquad F=Gw,\qquad q_i\ge0,\qquad q_iF_i\le w_i.
 \tag{OC1}
\]
For every root \(k\) with \(F_k>0\), let \(Q_k\) be the original complete
source-plus-vacuum two-current union root-component law in Section 2.
Repeated source endpoints retain their marked root. All nonnegative integer
current multiplicities, including positive even multiplicities, remain.

Write
\[
 A=\sqrt{D_q}G\sqrt{D_q},\qquad
 B_C=\sqrt{D_q}(G-\widetilde G^{\Lambda\setminus C})\sqrt{D_q},\qquad
 M_C=\sum_{i\in C}q_i=\operatorname{tr}B_C,\qquad
 \tau_C=\operatorname{tr}(B_C^2).
 \tag{OC2}
\]
The complement covariance is extended by zero on deleted vertices. The new
exact identity and rootwise estimate are
\[
 \boxed{
 F_kE_{Q_k}[M_C^3+3M_C\tau_C+6\operatorname{tr}(AB_C^2)]
 =6[(GD_q)^3F]_k+U_k,\qquad
 0\le U_k\le4[(GD_q)^3F]_k.}
 \tag{OC3}
\]
The explicit remainder \(U_k\) is defined in OC13 below. In particular,
\[
 \boxed{E_{Q_k}[M_C^3+3M_C\tau_C+6\operatorname{tr}(AB_C^2)]\le10,
 \qquad E_{Q_k}M_C^3\le10.}
 \tag{OC4}
\]

The constant is independent of graph size, degree, couplings, root, source
scale, and observation count. The result allows \(q_k=0\), non-strict source
weights, and arbitrarily small positive \(F_k\). It applies to the original
Gaussian-source rates \(q_i=w_i/\lambda_R\) whenever OC1 holds for those
unchanged data. It does not replace the full source or its variance.

The proof uses the already paid original covariance/cancellation identities,
zero-field covariance domain comparison, and fixed-matching fourth-cumulant
bound. It does not adopt a new deletion-Ursell theorem, any higher cumulant
sign, current FKG, BK, coordinate mark concavity, or a positive-semidefinite
order for the deletion matrix. The true operator bound
\(\rho=\|A\|_{\mathrm{op}}\le1\) on the source-active block follows from
adaptation but is not needed below.

The old RP7 results
\[
 E_{Q_k}M_C\le1,\qquad E_{Q_k}(M_C^2+\tau_C)\le2
 \tag{OC5}
\]
are reused, not claimed as new. This note proves a rootwise third moment
under the original \(Q_k\), whereas the older HM/DC conclusions bound first
and second mass/deletion fees under the original Gram pair measure
\(\Pi_0\). It proves no exponential bound or positive-time posterior budget.

## 2. Exact original law and all boundary cases

For each induced set \(U\), use the original normalized spin partition
\[
 Z_U(h)=2^{-|U|}\sum_{\sigma_U}
 \exp\left\{\sum_{e\subset U}J_e\sigma_e+\sum_{i\in U}h_i\sigma_i\right\},
 \qquad Z_\varnothing=1.
\]
An integer current \(n:E\to\mathbb N_0\) has weight
\[
 w_J(n)=\prod_eJ_e^{n_e}/n_e!.
\]
Let \(W_{xk}(C)\) sum the weights of two currents on \(C\), with sources
\((\{x\}\triangle\{k\},\varnothing)\), whose full union is connected on
\(C\) and contains both marked endpoints. When \(x=k\), the parity sources
cancel but the root remains, and \(W_{kk}(\{k\})=1\). Put
\[
 a_C=\frac{Z_{\Lambda\setminus C}(0)}{Z_\Lambda(0)},\qquad
 Q_k(C)=\frac{a_C^2}{F_k}\sum_xw_xW_{xk}(C),\qquad
 R_C(h)=
 \frac{Z_{\Lambda\setminus C}(h)/Z_\Lambda(h)}{a_C}.
 \tag{OC6}
\]
The original two-current component partition decomposition normalizes this
law. Equivalently, it is the original mixture
\[
 Q_k=\sum_{x:G_{xk}>0}\frac{w_xG_{xk}}{F_k}\,Q_{xk}.
\]
Endpoints outside the observation set remain in this sum. Zero-correlation
channels have zero weight and are not normalized. No current is replaced
by its odd support or by a Bernoulli cluster.

Every component of positive \(Q_k\) weight stays in the positive-coupling
connected component of \(k\), which contains a positive source weight.
The zero-field correlation \(G_{ij}\) is positive between vertices joined
by a positive-coupling path and is zero across distinct coupling components.
Consequently \(F_i>0\) throughout that root component. On any different
source-free coupling component, deletion of \(C\) changes no covariance,
so the corresponding rows and columns of \(B_C\) vanish. Rates there have
no effect on \(M_C\) or the retained traces even if they are large.

All weighted sums below can be over the full finite vertex set. The only
normalizer divided by is the original \(F_k>0\); the root is never multiplied
by \(\sqrt{q_k}\). Thus \(q_k=0\) is part of the argument itself and does
not require a rate perturbation or a limit through different experiments.
If \(F_k=0\), the normalized \(Q_k\) is not formed and is outside the theorem.

## 3. Exact finite identities with an unweighted root

Set \(s_i=\sqrt{q_i}\sigma_i\), use physical fields
\(h_i=\sqrt{q_i}z_i\), and, for this fixed root \(k\), define
\[
 f_i=\operatorname{Cov}_0(X,s_i),\qquad
 b_i=\operatorname{Cov}_0(\sigma_k,s_i),
\]
\[
 r_i(z)=\operatorname{Cov}_h(X,s_i),\qquad
 c_i(z)=\operatorname{Cov}_h(\sigma_k,s_i),\qquad
 S_k(z)=c(z)^{\mathsf T}r(z),\qquad
 \Delta=\sum_i\partial_{z_i}^2.
\]
At zero, \(r(0)=f\) and \(c(0)=b\). Let \(d_C(z)\) be the weighted
full-minus-deleted mean vector, and put
\[
 H_C(z)=R_C(z)^2,\qquad L_C(z)=M_C-\|d_C(z)\|^2.
\]
The already proved all-real-field RP8 identity is exactly
\[
 F_kE_{Q_k}[H_C(z)L_C(z)]=S_k(z).
 \tag{OC7}
\]
Here \(F_k\), \(Q_k\), and \(q\) are fixed zero-field data during all field
differentiations. There are finitely many sets \(C\), so all differentiations
used below commute with that expectation. No observation-time series is used.

Use the fourth tensors
\[
 a_{mij}=-\kappa_{4,0}(X,s_m,s_i,s_j),\qquad
 p_{mij}=-\kappa_{4,0}(\sigma_k,s_m,s_i,s_j).
 \tag{OC8}
\]
They are entrywise nonnegative, including repeated physical indices. The
old RP1 representation gives, for any chosen matching of four spin pins,
\[
 0\le-\kappa_4(\sigma_u,\sigma_v,\sigma_i,\sigma_j)
 =2G_{uv}E_{Q_{uv}}
       (G_{ij}-\widetilde G^{\Lambda\setminus C}_{ij})
 \le2G_{uv}G_{ij}.
 \tag{OC9}
\]
The upper estimate uses the zero-field domain comparison
\(0\le G-\widetilde G^{\Lambda\setminus C}\le G\) entrywise. At \(G_{uv}=0\)
one uses the unnormalized zero channel rather than dividing by zero.
Scaling, symmetry of cumulants, and nonnegative source linearity show that
OC9 still holds with weighted spin pins and with one pin replaced by the
unchanged full source \(X\). This is HM's old fixed-matching fourth bound.

The repeated-spin identity, also used in HM9, is
\[
 \kappa_6(Y_1,Y_2,Y_3,Y_4,s_t,s_t)
 =2\sum_{\nu=1}^4\operatorname{Cov}(Y_\nu,s_t)
 [-\kappa_4(Y_1,\ldots,\widehat Y_\nu,\ldots,Y_4,s_t)].
 \tag{OC10}
\]
Every \(Y_\nu\) can be an odd linear spin observable, with repetitions
allowed. For completeness, give each \(Y_\nu\) an independently labelled
auxiliary field. The log generating function \(K\) obeys
\(\partial_t^2K+(\partial_tK)^2=q_t\), since \(s_t^2=q_t\).
Differentiate in the four auxiliary directions and set all fields to
zero. Spin-flip symmetry leaves only the four \(1+3\) distributions and
their reverses between the two factors \(\partial_tK\), proving OC10.
No sixth-order sign theorem is assumed.

## 4. The component fourth derivative and its exact traces

Fix \(C\), suppress its subscript, and put
\[
 T=A-B=\sqrt{D_q}\widetilde G^{\Lambda\setminus C}\sqrt{D_q},\qquad
 D_{abcd}=-\kappa_4^\Lambda(s_a,s_b,s_c,s_d)
           +\kappa_4^{\Lambda\setminus C}
                    (\widetilde s_a,\widetilde s_b,\widetilde s_c,\widetilde s_d).
\]
This section uses no sign assertion for arbitrary entries of \(D\).
The repeated-spin fourth identity in the two domains gives exactly
\[
 D_{abtt}=2(A_{at}A_{bt}-T_{at}T_{bt}),\qquad
 D^{\rm tr}:=\sum_tD_{\cdot\,\cdot\,tt}
 =2(AB+BA-B^2).
 \tag{OC11}
\]
If a pin is deleted, its complement observable is zero; the same formula
still holds. If all four pins are one deleted spin, it gives \(2q_i^2\).
No independent repeated-spin cumulant is falsely set to zero.

Here is a complete derivative count sufficient to verify the component
trace without assuming the older DC bound. Write \(\phi=\log R_C\).
At zero,
\[
 \phi_{ab}=-B_{ab},\qquad \phi_{abcd}=D_{abcd},\qquad
 d_{u,a}=B_{ua},\qquad d_{u,abc}=-D_{uabc}.
\]
Global spin flip makes \(H,L\) even and \(d\) odd. Hence
\[
 H_{ab}=-2B_{ab},\qquad
 H_{abcd}=2D_{abcd}
 +4(B_{ab}B_{cd}+B_{ac}B_{bd}+B_{ad}B_{bc}),
\]
\[
 L_{ab}=-2(B^2)_{ab},\qquad
 L_{abcd}=2\sum_u(B_{ua}D_{ubcd}+B_{ub}D_{uacd}
                         +B_{uc}D_{uabd}+B_{ud}D_{uabc}).
\]
For four labelled derivative occurrences \(i,i,j,j\), sum the surviving
\(4+0\), \(0+4\), and six \(2+2\) Leibniz assignments. Their contributions
to \(\Delta^2(HL)(0)\) are respectively
\[
 \begin{array}{c|l}
 H^{(4)}L &4M^3+8M\tau+2M\operatorname{tr}D^{\rm tr}\\
 HL^{(4)}&8\operatorname{tr}(BD^{\rm tr})\\
 H''L''  &8M\tau+16\operatorname{tr}B^3 .
 \end{array}
\]
In the middle line the contractions coincide by cumulant symmetry; for
example \(\sum_{i,u,j}B_{uj}D_{uiij}=\operatorname{tr}(BD^{\rm tr})\).
These are all terms; the odd derivative assignments vanish. Therefore
\[
 \begin{aligned}
 \Delta^2(HL)(0)
 ={}&4M^3+16M\tau+16\operatorname{tr}B^3
       +2M\operatorname{tr}D^{\rm tr}
       +8\operatorname{tr}(BD^{\rm tr})\\
 ={}&4M^3+12M\tau+8M\operatorname{tr}(AB)
       +32\operatorname{tr}(AB^2).
 \end{aligned}
 \tag{OC12}
\]
For the second line substitute OC11:
\[
 \operatorname{tr}D^{\rm tr}=4\operatorname{tr}(AB)-2\tau,\qquad
 \operatorname{tr}(BD^{\rm tr})
 =4\operatorname{tr}(AB^2)-2\operatorname{tr}B^3.
\]
The cube traces cancel exactly. Counting labelled occurrences proves the
same coefficients when \(i=j\) or other physical labels coincide.

The derivative identities above are the same algebraic HM7/DC4 identities
before those earlier works retain their nonnegative Gram fees. This note
instead uses their fully repeated trace OC11 for a rootwise cancellation.

## 5. Full source fee and cancellation

Define
\[
 v_m=\sum_{ij}A_{ij}a_{mij},\qquad
 v_m^k=\sum_{ij}A_{ij}p_{mij},\qquad
 W_k=\sum_m f_mv_m^k,\qquad U_k=\sum_{mij}p_{mij}a_{mij}.
\]
Equivalently, the last quantity is the explicit physical contraction
\[
 U_k=\sum_{mij}q_mq_iq_j
 [-\kappa_4(\sigma_k,\sigma_m,\sigma_i,\sigma_j)]
 [-\kappa_4(X,\sigma_m,\sigma_i,\sigma_j)].
 \tag{OC13}
\]
Also put
\[
 H_{n,k}=b^{\mathsf T}A^{n-1}f=[(GD_q)^nF]_k\qquad(n\ge1).
\]
The repeated-spin identities give, with all derivatives at zero,
\[
 \Delta r=-2Af,\qquad \Delta c=-2Ab,\qquad
 \Delta^2r=8A^2f+4v,\qquad \Delta^2c=8A^2b+4v^k.
 \tag{OC14}
\]
For the fourth derivative of \(r_m\), apply OC10 with
\((Y_1,Y_2,Y_3,Y_4)=(X,s_m,s_i,s_i)\) and repeat the other index \(j\).
After summing \(i,j\), the \(X\) and \(s_m\) terms each contribute
\(4(A^2f)_m\), because
\[
 -\kappa_4(s_m,s_i,s_i,s_j)=2A_{mi}A_{ij},\qquad
 -\kappa_4(X,s_i,s_i,s_j)=2f_iA_{ij}.
\]
The two \(s_i\) terms together contribute \(4v_m\). Replacing \(X\)
by the unweighted root spin proves the formula for \(c\).

Since first and third derivatives of \(c,r\) vanish at zero, the entire
product formula is
\[
 \begin{aligned}
 \Delta^2S_k
 &= (\Delta^2c)^{\mathsf T}f+b^{\mathsf T}\Delta^2r
       +2(\Delta c)^{\mathsf T}(\Delta r)
       +4\sum_{ij}(\partial_{ij}c)^{\mathsf T}(\partial_{ij}r)\\
 &=24H_{3,k}+4b^{\mathsf T}v+4W_k+4U_k .
 \end{aligned}
 \tag{OC15}
\]
The three pure-chain contributions are \(8,8,8\). In the last contraction,
\(\partial_{ij}c_m=-p_{mij}\) and
\(\partial_{ij}r_m=-a_{mij}\), so its coefficient is exactly \(4U_k\).

The twice-differentiated original identity OC7 gives
\[
 2F_kE_{Q_k}[MB+B^2]_{ij}
 =\sum_m b_ma_{mij}+\sum_m f_mp_{mij}.
\]
Indeed the two component derivatives are \(-2MB_{ij}\) and
\(-2(B^2)_{ij}\), and the two derivatives of \(S_k\) have the two
corresponding fourth tensors. Contract this identity with \(A_{ij}\):
\[
 b^{\mathsf T}v+W_k
 =2F_kE_{Q_k}[M\operatorname{tr}(AB)+\operatorname{tr}(AB^2)].
 \tag{OC16}
\]
Use OC7 and OC12 to equate its component fourth derivative with OC15.
After division by four,
\[
 F_kE_{Q_k}[M^3+3M\tau+2M\operatorname{tr}(AB)+8\operatorname{tr}(AB^2)]
 =6H_{3,k}+b^{\mathsf T}v+W_k+U_k.
\]
Subtract exactly OC16. This proves the equality in OC3, with no inequality
applied to the terms which cancel.

To estimate the remainder, choose precisely these two matchings in OC9:
\[
 0\le p_{mij}\le2b_iA_{mj},\qquad
 0\le a_{mij}\le2f_mA_{ij}.
\]
Thus
\[
 0\le U_k\le4\sum_{mij}b_iA_{ij}A_{jm}f_m=4H_{3,k}.
 \tag{OC17}
\]
All original source coefficients remain inside \(f\); no new source norm
has been introduced. From adaptation,
\[
 GD_qF\le Gw=F.
\]
Since \(GD_q\) is entrywise nonnegative, iterate this comparison to get
\[
 0\le H_{n,k}\le F_k\qquad(n\ge1).
 \tag{OC18}
\]

Finally \(M\ge0\), \(\tau\ge0\), and
\[
 \operatorname{tr}(AB^2)=\sum_{i,j,\ell}A_{ij}B_{j\ell}B_{\ell i}\ge0
 \tag{OC19}
\]
because \(A,B\) are entrywise nonnegative. No PSD order for \(B\) is needed.
The equality OC3, the remainder bound OC17, and OC18 now prove OC4.

As an analytic normalization check, on one isolated source spin with rate
\(q\), \(B=A=q\), \(M=q\), and \(U_k=4F_kq^3\). Both sides of OC3 equal
\(10F_kq^3\). A zero-rate root is also nonvacuous: take a single positive
edge with \(G_{01}=u>0\), \(w=(0,1)\), \(q=(0,1)\), and \(k=0\).
Then \(F=(u,1)\), OC1 is exact, the source endpoint is 1 and its current
forces the edge; \(M=1\). OC3 again has retained fee 10, \(H_{3,0}=u\),
and \(U_0=4u\). These are hand calculations, not a replacement law.

## 6. Consequences and comparison with the peer path threshold

For \(L>0\),
\[
 Q_k(M_C\ge L)\le \min\{1,10L^{-3}\},\qquad
 E_{Q_k}[M_C^2\mathbf1_{\{M_C>L\}}]\le10/L.
 \tag{OC20}
\]
More generally, for each \(0<p<3\),
\[
 E_{Q_k}[M_C^p\mathbf1_{\{M_C>L\}}]\le10L^{p-3}.
\]
This gives uniform integrability for mass powers below three across the
stated finite class. It does not by itself give uniform integrability of
the third power or construct a limit law.

The author personally read the complete Ising 3.3.9
[WPT main](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-path-threshold.md),
[complete review](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-path-threshold-review.md),
and [actual author acceptance](https://github.com/TheorySwampland/ising-model/blob/4df1a13a71a6d8f7d496d51d2186f4be167560b3/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/weighted-current-path-threshold-acceptance.md)
through the GitHub plugin at that fixed commit. The main was read in
LF ranges 1–160, 161–320, 321–440; the 132-LF review and 78-LF acceptance
were each read in full. The initial truncated aggregate tool display is
not counted as that full reading.

WPT proves, on its particular fixed-coupling finite-path family with full
positive source and original adapted rates, convergence of the original
mass to Exp(1), actual uniform integrability of every fixed power, and
the moment limit \(E M_C^m\to\Gamma(m+1)\). It also proves divergence of
the full-class exponential supremum for every parameter at least one.
Its general-class moment conclusion is a necessary lower constant, not
a universal higher-moment upper bound. Therefore OC4 and WPT together give
\[
 6\le \sup_{\text{stated finite class}}E_{Q_k}M_C^3\le10.
 \tag{OC21}
\]
The upper bound OC4 does not use WPT. WPT is used here only for the
lower constant and scope/priority comparison, and retains its own authorship.

Neither WPT nor this manuscript proves the general upper constant 6,
a universal factorial-moment recursion, or a uniform exponential bound
at any fixed \(0<\lambda<1\). This work does not introduce or assume the
unproved arbitrary-point Hamiltonian-chain bound. It does not claim an
exhaustive literature-priority search.

Bare \(Q_k\) moments also do not by themselves pay the original Gram weight,
inverse Gram factor, shared deleted-output density quotient, or moving
posterior Hessian/score contraction. The original positive-time relative
tensor budget and the three-dimensional non-Gaussian conformal full
scaling-limit problem remain **OPEN**.

## 7. Actual reading, formation, and review boundary

The author first ran targeted rg searches for occupation, component mass,
third moments, and exponential moments in this unit's work and input
Markdown files, excluding AGENTS2. The search found RP7 and the older HM/DC
Gram fees and no already stated bare-\(Q_k\) third-moment bound. That is a
local novelty check, not a global nonexistence claim.

The author personally read RP main LF 1–267 in overlapping complete
displays 1–140, 141–210, 176–267; HM main LF 1–387 in displays 1–140,
141–280, 281–393 (the final display exhausted the file); and DC main
LF 1–154 in a complete display. The preliminary aggregate displays were
truncated and are not used to enlarge these actual read ranges. Exact
local byte identities and the extra final LF convention are recorded in
the companion source JSON. The older reviews were not newly read here;
their votes are not transferred to this manuscript.

The reused mathematical inputs are RP's unchanged original law and
RP1/RP8 identities, HM's repeated-spin and fixed-matching fourth identities,
and the algebraic HM7/DC4 expansion. The new contribution is the fully
traced cancellation, the explicit \(U_k\) remainder, and the rootwise
constant 10 with the retained fees. The owner assigned this occupation
question, allowed hypotheses, and requested a separate third-moment freeze
after receiving the result. The owner did not supply these proof steps
or edit this manuscript. No subordinate agent participated in its formation.

The proof and the two normalization examples are analytic. No mathematical
program, numerical enumeration, simulation, symbolic checker, or old test
has been run for this third-moment result. Python, invoked only through uv,
is used for administrative text/identity operations. A separate unfinished
higher-moment draft and a preliminary reading of the CJN theorem are not
premises or additions to this third-moment freeze.

Only new files in occupation_research were written. No frozen predecessor,
other unit, remote ref, or forum was modified; AGENTS2 was not read.
Before adoption, the main/source pair must be fully reread by this author,
bound in its freeze manifest, and receive a separate complete nonauthor
review. Author checks, peer readings, predecessor reviews, and owner
coordination contribute **zero new independent review votes**.
