# Independent review of the first two root-mass Gram budgets

**Unit:** Ising 3.3.5. **Reviewed development:** 64. **Reviewer:** /root/remote_delta_oct12. **Date:** 2026-10-12 UTC.

**Verdict: PASS within the manuscript's stated scope.** This is **1 new complete nonauthor review vote** for the exact author package bound below. I found **0 mandatory corrections and 0 blocking gaps**. The reviewed conclusions are the two complete traced tensor estimates, their first and second joint budgets under the original finite initial \(\Pi_0\), their deterministic source-cube extension, and their tensor passage at each fixed real Gaussian scale. General higher-order recurrences, an infinite \(\Pi_0\), positive-time RF39/RP5 and the original conformal-limit problem remain open.

I did not participate in the Development 64 derivation. Root and /root/higher_energy_oct12 are its authors, including the repeated-pair identity and their coefficient checks. My earlier independent review of AM and my authorship of other developments do not contribute a vote to this review. I read the entire frozen Development 64 main and source record before deciding the result, then checked the needed older proofs and every new contraction by hand. I did not alter the author files.

## 1. Exact package and actual reading domain

The author main is [root-mass-traced-eighth-budget.md](root-mass-traced-eighth-budget.md), with **28884 bytes, 454 LF, 0 CR, final LF**, SHA-256 **3fec516cb21e110d8902ce7b4ffd8d54834e4294464895f3f04f04d50c7402d7**, Git blob **dd81b22fe416d8b980d33482376a838f0d1f71ee**.

Its author record is [root-mass-traced-eighth-budget-source.json](root-mass-traced-eighth-budget-source.json), with **18127 bytes, 243 LF, 0 CR, final LF**, SHA-256 **12c81fabf408c7d557b9e4ec26941bcaaf3cebe03a86230cf14e0c4fde81eb1f**, Git blob **3a7773cb5984da27dc7493aac98c1898b40c28d2**.

I independently checked those actual file identities at **2026-10-12 03:13:37 UTC**. The entire main was displayed and read in ranges **1--230 and 231--454**, and the entire **243-LF** source JSON was separately displayed and read, without truncation. Parsing that actual JSON gives **7 bound content identities: its main and its 6 listed sources**. All seven matched their actual bytes. The author source record's own identity was checked separately.

The following ledger describes my reading, not the authors' reading claims.

| Input | Actual reviewer reading | Role and limit |
| --- | --- | --- |
| AM main, 341 LF | Entire main freshly reread, 1--341 | Complete finite root identity, physical signs, deletion monotonicity, and the distinct/coincident extra-pair cuts |
| AM source, 266 LF | Identity checked in this review; previously read in full for my separate Development 59 review | No source-record assertion substitutes for the freshly read AM proof; the old vote is not a new vote |
| RP main, 266 LF | Entire main freshly read, 1--266 | Confirms the unchanged source-plus-vacuum root law, mean-before-square Gram normalization, and precise unpaid RP5 frontier |
| R6 main, 422 LF | Freshly read 286--422 | Includes the full R6-26--28 fixed-real-scale calibration and original free-box tensor interface; not a new complete review of all R6 |
| Historical E8 main, 480 LF | Identity checked here; earlier readings were 1--140 and 315--480 | No full E8 proof is used to pay a trace. The Development 64 repeated-label grouping is independently rederived below |
| RF main, 557 LF | Identity checked here; 1--180 and 378--557 were freshly read in the immediately preceding Development 63 work | Used only to preserve the original RF39 boundary; 181--377 and the entire RF drift proof are not newly certified by this review |

The source JSON accompanying this review records every exact identity and these bounded domains. No external primary theorem was newly imported; AM supplies its own finite proof. This review does not certify the external sources behind historical bibliographical assertions.

## 2. Adaptation, the active block, and zero cases

The complete physical source \(X_w\) is retained. In a finite zero-field ferromagnet, vertices in the same positive-coupling component have strictly positive two-point functions: a path current gives a positive term in the source expansion, and all remaining terms are nonnegative. Thus a component has \(F_i=0\) precisely when it carries no positive source weight. It is independent of the components supporting \(X_w\).

Every source cumulant with a pin in an independent source-free component vanishes. This remains true when the pin is repeated as a traced pair; the joint cumulant still splits between independent groups. A rate-zero slot vanishes by its literal square-root factor. Consequently the restriction to
\[
 I_*=\{i:q_i>0,\ F_i>0\}
\]
removes only zero source-tensor coordinates and their zero trace contributions. It does not delete observations from the original experiment.

On this block \(f_i=\sqrt{q_i}F_i>0\). I checked the exact contraction
\[
 (Af)_i=\sqrt{q_i}\sum_{j\in I_*}G_{ij}q_jF_j
 \le\alpha\sqrt{q_i}\sum_{j\in\Lambda}G_{ij}w_j
 =\alpha f_i.
\]
Weighted Schur therefore gives \(\rho\le\alpha\). The physical source represented by \(\sum_i f_i s_i\) has coefficients \(q_iF_i\le\alpha w_i\). Linearity in the source and the physical fourth/sixth signs give
\[
 P(f)\le\alpha a,\qquad P(Af)\le\alpha^2a,\qquad
 Q(f)\le\alpha H .
\]
These statements use the original upper source; they impose no new adaptation requirement on a smaller cube source.

The repeated-spin identities
\[
 a_{ixx}=2f_xA_{ix},\qquad P_{ijxx}=2A_{ix}A_{jx}
\]
follow directly from the centered fourth-moment formula and \(s_x^2=q_x\). There is no division by \(q_x\). In particular an active root has \(a_{kkk}=2q_k^{3/2}F_k>0\), so \(T_0>0\). If there is no active root, all source tensors and both trace tensors are zero, and no normalized \(\Pi_0\) or quotient is formed. This includes \(\alpha=0\) and zero source.

The matching inequality \(0\le P_{ij,kl}\le2A_{ik}A_{jl}\) follows from AM's exact fourth root formula and its order-two deletion bounds. Taking absolute values of a signed input before applying this entrywise bound proves
\[
 \|P_{2|2}\|_{\rm op}\le2\|A\otimes A\|=2\rho^2.
\]
This is an ordinary operator estimate. It requires no PSD assertion for the balanced fourth flattening.

## 3. First trace and the internal sixth contraction

Write \(F(z)=\log Z(z)\), using the scaled field paired with \(s_x\), and use a separate auxiliary source variable for \(X_w\). The exact spin-square identity is
\[
 D_x^2F+(D_xF)^2=q_x.
\]
Differentiate in the four labelled occurrences \((X_w,s_i,s_j,s_k)\) at zero. Each surviving derivative split of \((D_xF)^2\) has sizes \(1+3\) or \(3+1\). The fourth cumulant carries the negative sign, so moving the product terms to the other side gives exactly
\[
 H_{ijkxx}=2f_xP_{xijk}
    +2(A_{xi}a_{xjk}+A_{xj}a_{xik}+A_{xk}a_{xij}).
\]
Physical collisions among any of the labels do not remove a product-rule term. Summing \(x\) gives
\[
 L^{(1)}=2P(f)+2(A_1+A_2+A_3)a.
\]
The source payment and \(\|A_\ell\|=\rho\) give
\[
 \|L^{(1)}\|\le(2\alpha+6\rho)\sqrt{T_0}.
\]

I separately checked the coupling-cut step for the internal contraction
\[
 C^H_{ijk}=\sum_{x,y}A_{xy}H_{ijkxy}.
\]
For a distinct physical extra pair, differentiating \(-\kappa_4\) in its coupling and using its nonnegative derivative gives the eight-term AM-19 upper bound: two source-covariance terms and two terms for each of \(i,j,k\). Expand the source into its original physical coefficients before applying the cut. For coincident extra pins, AM-21 gives the same formula as an equality.

Multiplication by \(A_{xy}\) and summation gives precisely
\[
 C^H\le2P(Af)+2\{(A^2)_1+(A^2)_2+(A^2)_3\}a.
\]
For example, \(\sum_x A_{xy}A_{xi}=(A^2)_{yi}\), so this is actual matrix composition on a free slot. It is not a sum of independent covariance diagonals. Hence
\[
 \|C^H\|\le(2\alpha^2+6\rho^2)\sqrt{T_0}.
\]
No \(\operatorname{Tr}A^2\), dimension factor, or unsupported entrywise inequality for powers of \(A\) occurs.

## 4. Second trace: complete product-rule counts and costs

For the repeated pair \(x,x\) in \(K_{ijkxxyy}\), the remaining six labelled occurrences are \((X_w,s_i,s_j,s_k,s_y,s_y)\). The same spin-square identity has twelve \(1+5\) terms and twenty \(3+3\) terms. The products are nonnegative in the signed notation of the author main.

I independently obtained the following complete ledger. The two \(y\) occurrences remain different labels throughout.

| Group | Number of labelled terms | Summed representative or exact action | Total norm cost divided by \(\sqrt{T_0}\) |
| --- | ---: | --- | ---: |
| Source is the covariance occurrence | 2 | \(f_xQ_{xijkyy}\), then \(Q(f)\le\alpha H\) | \(2\alpha b_1\) |
| One of \(i,j,k\) is the covariance occurrence | 6 | \(2(A_1+A_2+A_3)L^{(1)}\) | \(6\rho b_1\) |
| One of the two \(y\) labels is the covariance occurrence | 4 | \(C^H\) for each term | \(4(2\alpha^2+6\rho^2)\) |
| Source fourth factor chooses no free label from \(i,j,k\) | 2 | \(\sum_{x,y}a_{xyy}P_{xijk}=2P(Af)_{ijk}\) | \(4\alpha^2\) |
| Source fourth factor chooses one free label | 12 | \(\sum_{x,y}a_{ixy}P_{jkxy}\) | \(24\rho^2\) |
| Source fourth factor chooses two free labels | 6 | \(\sum_{x,y}a_{xij}P_{xkyy}=2\sum_xa_{xij}(A^2)_{xk}\) | \(12\rho^2\) |

For the fourth-product groups, the source-containing block chooses two labels from \((i,j,k,y_1,y_2)\), and the two source-block placements multiply every count by two. The three choices are therefore \(2,12,6\), exactly twenty terms.

For the middle fourth-product group, regard \(a\) as a matrix with free row \(i\) and columns \((x,y)\). Its product with the transpose of \(P_{2|2}\) has HS norm at most \(\|a\|_{\rm HS}\|P_{2|2}\|_{\rm op}\le2\rho^2\sqrt{T_0}\). This keeps both internal summed indices and all three free output indices; a full pure fourth HS bound is not substituted.

The first and last fourth-product representatives use the repeated-spin identities checked above. Their costs are \(2\alpha^2\) and \(2\rho^2\) per term, respectively. All free-slot permutations preserve the HS norm. Summing the table gives
\[
 \begin{split}
 b_1^2+4(2\alpha^2+6\rho^2)+4\alpha^2+36\rho^2
 &=16\alpha^2+24\alpha\rho+96\rho^2\\
 &=b_2.
 \end{split}
\]
Thus both trace indices have been explicitly paid. The proof does not apply a dimension-free trace map to the unweighted eighth HS tensor.

## 5. The original complete-root and Gram laws

I compared RT-24--28 directly with the full RP manuscript and the complete AM root reconstruction. The normalized partitions use \(2^{-|U|}\); the source-plus-vacuum weight \(W_{xk}(C)\) includes the complete union component containing both marked physical endpoints. The marked root is retained when the source parity cancels, including \(W_{kk}(\{k\})=1\).

AM proves that
\[
 \omega_{xk}(C)=
 \frac{W_{xk}(C)Z_{C^c}(0)^2}{Z_\Lambda(0)^2},
 \qquad \sum_C\omega_{xk}(C)=G_{xk}.
\]
Therefore \(\mathbb Q_k=F_k^{-1}\sum_xw_x\omega_{xk}\) is exactly the old root law, with the complete physical source sum. AM also proves its all-real-field covariance identity by finite analytic continuation of the correctly normalized current identity; no signed-current positivity is assumed.

Each component drawn from this law lies inside a source-bearing positive-coupling component. On an independent source-free component the full and deleted models coincide. A deletion cumulant with pins in multiple independent components is zero; one lying entirely in an unchanged source-free component has zero difference. Thus the deletion matrices and fourth/sixth deletion tensors have only zero entries involving the removed source-free operator blocks. This justifies preserving \(g,T_0,\Pi_0\) while ignoring arbitrary large rates in such blocks. The actual observations are still retained.

At zero field, a retained spin's variance is one, so
\[
 (B_C)_{xx}=q_x{\bf1}_{x\in C},\qquad
 \operatorname{Tr}B_C=M_C.
\]
The matrices \(B_C\) are symmetric and entrywise nonnegative. They are not assumed PSD.

The exact root mean is \(a_{k,ij}=2f_kE_{\mathbb Q_k}(B_C)_{ij}\). Hence
\[
 T_0=4\sum_k f_k^2
       E_{\mathbb Q_k\otimes\mathbb Q_k}\langle B_C,B_D\rangle,
\]
and the density \(4f_k^2g/T_0\) gives exactly the original RP3 \(\Pi_0\). For each active root, both components contain \(k\), so \(g\ge q_k^2>0\). This verifies every division in the joint formulas. In particular the calculation squares the original component mean; it never replaces it by the mean component square.

## 6. Root polynomials, all pair partitions, and the joint fees

Let \(\Delta F_C(z)=\log\zeta_\Lambda(z)-\log\zeta_{C^c}(z)\), so the scalar likelihood ratio squared is \(\exp[-2\Delta F_C]\). At zero,
\[
 D^2\Delta F_C=B_C,\qquad
 D^4\Delta F_C=-D_C^{(4)},\qquad
 D^6\Delta F_C=D_C^{(6)}.
\]
Odd derivatives vanish. The exponential derivative formula therefore gives the fourth derivative \(2D_C^{(4)}+4\sum_{\rm pairings}B_C\otimes B_C\). Its sixth derivative is the negative of
\[
 2D_C^{(6)}+4\sum_{\mathcal P_{2,4}}B_C\otimes D_C^{(4)}
                         +8\sum_{\rm pairings}B_C^{\otimes3}.
\]
That negative sign is removed by the definition \(K=-\kappa_8\). This explicitly checks the signs and coefficients in RT-30 and RT-35.

### 6.1. First trace and polarization

The three pairings of \((i,j,x,x)\) are \(B_{ij}B_{xx}\) and two copies of \(B_{ix}B_{jx}\). Summing \(x\) gives \(M_CB_C+2B_C^2\), using symmetry for the second term. Thus
\[
 L^{(1)}_{k,ij}
 =2f_kE_{\mathbb Q_k}
       [R_C^{[4]}+2M_CB_C+4B_C^2]_{ij}.
\]
Taking the inner product against \(a_k=2f_kE B_D\) and only then applying the original Gram density proves precisely
\[
 \frac{\langle a,L^{(1)}\rangle}{T_0}
 =E_{\Pi_0}\left[
 \frac{\langle B_D,R_C^{[4]}\rangle}{g}
 +2M_C+4\frac{\langle B_D,B_C^2\rangle}{g}\right]\le b_1.
\]
All three fees are nonnegative. In particular \(E_{\Pi_0}M_C\le b_1/2=\alpha+3\rho\).

### 6.2. The fifteen triple-pair partitions

For the six labels \((i,j,x_1,x_2,y_1,y_2)\), pairing \(i\) with \(j\) leaves one \(xx,yy\) pairing and two \(xy,xy\) pairings. They contribute
\[
 B_C(M_C^2+2\|B_C\|_{\rm HS}^2).
\]
If \(i,j\) attach to the two labels of the same summed physical site, there are two assignments to the \(x\) labels and two to the \(y\) labels, contributing \(4M_CB_C^2\). If they attach to different summed sites, each orientation has four choices, contributing \(8B_C^3\). Thus the exhaustive count \(1+2+4+8=15\) gives
\[
 \Gamma_C=B_C(M_C^2+2\|B_C\|_{\rm HS}^2)
                     +4M_CB_C^2+8B_C^3.
\]
It remains valid if any physical sites coincide, because its partitioning and multiplicities concern labels.

### 6.3. The fifteen \(2+4\) partitions

The size-two block uniquely specifies each such partition. It is \(ij\) once, \(xx\) or \(yy\) twice, a cross \(xy\) pair four times, or a free label joined to a summed label eight times. These give respectively
\[
 d_CB_C,\quad 2M_CR_C^{[4]},\quad 4E_C,\quad
 4(B_CR_C^{[4]}+R_C^{[4]}B_C).
\]
The two orders of the final matrix product are retained; they need not commute. This confirms the full RT-34 expression, not merely its total count.

### 6.4. Second polarization and nonnegative components

The checked sixth root polynomial gives
\[
 L^{(2)}_{k,ij}
   =2f_kE_{\mathbb Q_k}
       [R_C^{[6]}+2J_C^{[24]}+4\Gamma_C]_{ij}.
\]
The unchanged second component mean again yields RT-36. Inserting the explicit \(\Gamma_C\) produces exactly the six RT-37 fees:
\[
 \begin{split}
 &\frac{\langle B_D,R_C^{[6]}\rangle}{g}
 +2\frac{\langle B_D,J_C^{[24]}\rangle}{g}
 +4M_C^2+8\|B_C\|_{\rm HS}^2\\
 &\qquad+16M_C\frac{\langle B_D,B_C^2\rangle}{g}
 +32\frac{\langle B_D,B_C^3\rangle}{g}.
 \end{split}
\]
The deletion signs are supplied by AM. Products of entrywise nonnegative matrices have nonnegative entries, so \(B_C^2,B_C^3\) and both matrix products in \(J_C^{[24]}\) have the needed entry signs without a PSD assumption. Symmetry alone gives \(\operatorname{Tr}B_C^2=\|B_C\|_{\rm HS}^2\). Inner products with \(B_D\) are therefore nonnegative.

The full expectation is at most \(b_2\), by Cauchy--Schwarz and the independently proved traced norm. Keeping the \(4M_C^2\) fee gives
\[
 E_{\Pi_0}M_C^2\le b_2/4
       =4\alpha^2+6\alpha\rho+24\rho^2.
\]
Every other displayed nonnegative fee is also jointly paid, with the exact stated coefficient. Exchange of \(C,D\) preserves the original density and gives the corresponding bounds for \(D\). No posterior component law or differently biased root law has entered.

## 7. Sharpness and deterministic source cube

For one unbiased spin, \(a=2wq^{3/2}\), \(H=16wq^{5/2}\), \(K=272wq^{7/2}\), and \(\alpha=\rho=q\). The repeated-pair rule gives the last coefficient from twelve products \(1\cdot16\) and twenty products \(2\cdot2\). It follows that
\[
 L^{(1)}=8q\,a,\qquad L^{(2)}=136q^2a.
\]
Thus the two simplified trace constants are attained in a legal finite experiment.

The singleton component also has \(B=q\), \(R^{[4]}=2q^2\), \(R^{[6]}=16q^3\), \(J^{[24]}=30q^3\), and \(\Gamma=15q^3\). The joint expressions give \((2+2+4)q\) and \((16+60+60)q^2\), verifying the joint upper constants independently. The separate mass constants need not be sharp and the author makes no such claim.

For every deterministic \(0\le\eta\le w\), the physical sixth and eighth signs plus source linearity give \(0\le L^{(r)}(X_\eta)\le L^{(r)}(X_w)\) entrywise. Hence the same norm bounds use the original upper-source \(T_0\). The \(\Pi_0\) in the joint identities remains the original law of \(w\), not an \(\eta\)-dependent replacement.

## 8. Fixed real scale: strong complete-tensor passage

I checked the all-real-scale input in the indicated R6 domain. The covariance of the prescribed translation-invariant critical free state is positive definite, hence has a positive spectral measure. The lattice Gaussian has nonnegative Fourier transform by its Poisson formula. Weighting the former measure by the latter gives
\[
 F_{R,i}=(G*w_R)_i\le(G*w_R)_0=\lambda_R,\qquad
 1\le\lambda_R\le W_R,\qquad
 \sum_iq_{R,i}=W_R/\lambda_R<\infty.
\]
This argument fixes no exponent or selected sequence of scales. All subsequent boxes retain this \(\lambda_R\) and these rates.

The complete matrix \(A_R\) is HS because
\[
 |(A_R)_{ij}|^2\le q_{R,i}q_{R,j}.
\]
Schur gives \(\rho_R\le1\). Each zero-extended finite covariance is entrywise bounded by \(A_R\). Applied to absolute vectors, this gives its ordinary operator norm at most \(\rho_R\); it is not a claim that covariance matrices or their powers are ordered entrywise after arbitrary operations.

For genuine free boxes and increasing observation sets, I checked the limiting argument in its required order:

1. For a fixed finite list of pins, free cylinder convergence gives convergence of the physical cumulant. The summable original source weights and the finite-order moment-partition bound pass the complete source sum.
2. For each fixed free triple, the repeated trace indices carry the original \(q_x\), or \(q_xq_y\). Their sums are absolutely dominated by \((Q_R^{\rm rate})^r\), so the entire traced coordinate converges.
3. The traced coordinate is uniformly bounded by
   \[
   C_{2r+4}W_R(Q_R^{\rm rate})^r
             \sqrt{q_{R,i}q_{R,j}q_{R,k}},\qquad r=1,2.
   \]
   The square of this array is summable over all three free indices. Dominated convergence of the squared differences therefore gives strong \(\ell^2((\mathbb Z^3)^3)\) convergence.

The fourth tensor uses the analogous \(4W_R\sqrt{q_{R,i}q_{R,j}q_{R,k}}\) bound. Consequently its finite energy converges to the original \(T_{4,R}=6V_RJ_3(R)\); norm and inner-product inequalities pass with the sharper \(\rho_R\) constants as stated. The same domination handles the full deterministic source cube pointwise in each \(\eta\).

The proof neither asserts continuity of an unweighted diagonal-trace map on arbitrary HS tensors nor uses a limit of current configurations. The dominators depend on the fixed \(R\), while the numerical inequalities are uniform in \(R\); no uniform convergence rate is claimed.

The finite \(\Pi_0^{(n)}\) laws separately obey the initial mass bounds. This does not construct a limiting \(\Pi_0\) or show convergence of its deletion matrices. The author explicitly keeps that distinction, and no infinite component law is needed for the tensor result.

## 9. Acceptance boundary and process

The proof supplies all new constants and every displayed joint fee under exactly the original finite initial measure. I found no use of an entrywise \(A^3\le\rho^2A\) assertion, no PSD order for \(B_C\), no mean-square substitution for the square of the root mean, and no unstated diagonal-trace continuity.

The conclusions stop at the two traced tensor bounds and first two root-mass moments. Finite initial moments do not pay RP5's one actual-output density and joint deleted-likelihood/Hessian factor. They do not establish an exponential component-mass moment, an all-order energy recurrence or RF39's positive-time full-source-cube fee. The original non-Gaussian conformal scaling-limit conjunction remains open.

This is one complete nonauthor review of Development 64, with no mandatory correction. It is not a new review of every historical manuscript cited by the authors and does not change their frozen review states. Final package readback and exact source bindings are recorded in the companion review source and handoff.

All mathematical identities, contractions, occurrence counts, signs, constants and limiting arguments in this review were checked by hand. Code was used only for reading and writing text, UTF-8, JSON, path existence, line endings and hashes. Only the two authorized new Development 64 review paths are written. The author pair, earlier files, other units, root guides, human STATUS and Git objects or references remain unchanged. AGENTS2 body was not read.
