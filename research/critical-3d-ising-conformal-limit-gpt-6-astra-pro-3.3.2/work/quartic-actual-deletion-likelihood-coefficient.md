# Quartic coefficient of the actual deletion likelihood

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Author: this unit's occupied-proof investigator. The coordinating investigator selected the original-output higher-order likelihood question and required the finite-model order of limits and the real-parameter Taylor qualification. The new coefficient and its contractions were derived by the present author. The earlier independent review of ED and authorship of GE/PN/TO are disclosed separately below; none supplies a nonauthor review of this manuscript. At author freeze independent review is pending. The canonical links the [complete nonauthor review](review-quartic-actual-deletion-likelihood-coefficient.md), which found no required mathematical, normalization or scope correction. Author-freeze statements in this paragraph are historical; the review and subsequent immutable-object preservation are separate later acts.

The peer DE calculation identifies the cubic coefficient of the actual deletion likelihood. We compute the next coefficient, including all repeated observation indices. Its non-Gaussian part depends only on the fourth-cumulant deletion difference and one positive fourth-tensor contraction. The background cross term cancels exactly. ED then bounds the full quartic coefficient by (77/12) Lambda squared times Gamma plus Gamma squared/8. GE already controls the original-current average of these static quantities. This is a fixed-finite, right-sided finite-order expansion; no uniform positive-time remainder or convergent bulk power series is proved.

## 1. Actual finite model, weighted tensors and retained input

Fix a finite free zero-field ferromagnetic pair-interaction Ising graph H, a deterministic deleted vertex set C, and a finite observed set I contained in H. All couplings are finite and nonnegative. Fix deterministic q_i>=0 for i in I. Put xi_i=sqrt(q_i) sigma_i in the original graph. In the alternative experiment, xi'_i is the corresponding weighted spin in the actual induced free graph H\C when i survives and is zero when i is deleted. In particular a deleted observed coordinate carries pure Gaussian noise. The surviving alternative spin law is the free induced law, not the original spin marginal.

Let p_t and p'_t be the densities relative to standard Gaussian probability gamma on R^I of sqrt(t)xi+Z and sqrt(t)xi'+Z. Define
\[
 \begin{gathered}
 \Xi_C(t)=\int (p'_t)^2/p_t\,d\gamma
     =1+\int(p'_t-p_t)^2/p_t\,d\gamma,\qquad t\ge0,\\
 S=E_H[\xi\xi^{\mathsf T}],\quad
 T=E_{H\setminus C}[\xi'\xi'^{\mathsf T}],\quad
 B=S-T,\quad \Gamma=\operatorname{Tr}(B^2),\quad
 \Lambda=\|S\|_{\rm op}.
 \end{gathered}
 \tag{QL1}
\]
The last expression for Xi uses both probability normalizations and retains the actual original output density in its denominator.

Write L=-kappa_4(xi) for the symmetric weighted fourth-cumulant tensor in H, L'=-kappa_4(xi') for its deleted counterpart, and D=L-L'. Every tensor sum is ordered and includes all repeated indices. A deleted coordinate is embedded as the zero random variable; it is not a parity reduction of a list of cumulant occurrences. Zero weights, the empty observer, the empty deletion, and the empty surviving graph are permitted.

The retained finite ED theorem and the ordinary fourth inequality give
\[
 \begin{gathered}
 0\le D_{ijkl}\le L_{ijkl},\qquad
 L_{ijkl}\le2(S_{ik}S_{jl}+S_{il}S_{jk}),\\
 \|D\|_{\rm HS}^2\le64\operatorname{Tr}(B^2S^2)
                         \le64\Lambda^2\Gamma .
 \end{gathered}
 \tag{QL2}
\]
The first bound is the domain comparison proved there using the two four-state characters. It is not inferred from a new all-order Ursell monotonicity claim. GKS also gives 0<=T_ij<=S_ij and 0<=B_ij. Both S and T are positive semidefinite, but B need not be.

## 2. Hermite normalization and finite-order legitimacy

For a symmetric k-tensor A, write H_k(A) for its full contraction against the order-k multivariate probabilists' Hermite tensor:
\[
 \begin{gathered}
 H_k(A)(z)=\sum_{i_1,\ldots,i_k}
 A_{i_1\ldots i_k}
 \left.\partial_{v_{i_1}}\cdots\partial_{v_{i_k}}
       e^{v\cdot z-|v|^2/2}\right|_{v=0},\\
 E_\gamma[H_k(A)H_\ell(E)]
 ={\bf1}_{\{k=\ell\}}\,k!\,\langle A,E\rangle
 \quad\hbox{for symmetric tensors of the indicated orders}.
 \end{gathered}
 \tag{QL3}
\]
The inner product is the full ordered-index Euclidean contraction. This convention includes, for example, H_2(S)=z^T S z-Tr S and the usual repeated-coordinate Hermite polynomials. No distinct-index convention is used.

Let M_{2r}=E_H xi^{\otimes 2r}, M'_{2r}=E_{H\setminus C}(xi')^{\otimes2r}, and Delta_{2r}=M'_{2r}-M_{2r}. Gaussian convolution has the finite-order coefficients
\[
 \begin{split}
 p_t&=1+\frac t2H_2(S)+\frac{t^2}{4!}H_4(M_4)
                     +\frac{t^3}{6!}H_6(M_6)+\cdots,\\
 p'_t-p_t&=-\frac t2H_2(B)+\frac{t^2}{4!}H_4(\Delta_4)
                     +\frac{t^3}{6!}H_6(\Delta_6)+\cdots .
 \end{split}
 \tag{QL4}
\]
Here and below the dots are finite-order Taylor bookkeeping. They do not assert convergence after integration or a positive complex-analytic radius for Xi.

For a precise real-parameter justification, set u=sqrt(t) and Q=sum_{i in I}q_i. Both signal vectors have norm at most sqrt(Q), and both are centered and spin-flip symmetric. For real |u|<=u_0,
p_{u^2}(z)=exp(-u^2 Q/2) E exp(u xi.z)>=exp(-u_0^2 Q/2) by Jensen. For every fixed derivative order k, a derivative of either finite Gaussian mixture is bounded by a finite-model constant times (1+|z|)^k exp(c|z|). Derivatives of the reciprocal original density obey a bound of the same form, by the real lower bound and the usual finite product formula. Products with the numerator and their derivatives remain gamma-integrable uniformly in this real u interval.

Thus every fixed number of u derivatives of the actual integral is justified by dominated differentiation. The integral is even in u. Taylor through order nine with a bounded tenth derivative therefore gives the t^4 expansion with O_{H,I,q,C}(t^5) remainder claimed below. Arbitrarily high but fixed orders can be treated in the same manner, with new constants depending on the model and the order. The density denominator can have complex zeros depending on z, so pointwise density power series do not justify any uniform complex radius or bulk analytic expansion.

## 3. The full quartic contraction and the exact cancellation

Let Sym denote the average over all permutations of the four tensor slots and put
\[
 R=\operatorname{Sym}(S\otimes B),\qquad
 U=\operatorname{Sym}(B\otimes B),\qquad
 V=\operatorname{Sym}(S\otimes S).
 \tag{QL5}
\]
Thus R averages the six assignments of S and B to two pairs, while U and V average their three pairings. Since L and D are fully symmetric, <L,U>=sum L_ijkl B_ij B_kl, and the same statement holds for D.

Expanding the actual inverse denominator through order two in t, QL3--4 give the quartic coefficient
\[
 \begin{split}
 c_4(C):=[t^4](\Xi_C(t)-1)
  ={}&\frac{\|\Delta_4\|_{\rm HS}^2}{24}
      +\frac12\langle R,\Delta_4\rangle\\
    &+\frac1{16}E_\gamma[H_2(S)^2H_2(B)^2]
      -\frac14\langle M_4,U\rangle .
 \end{split}
 \tag{QL6}
\]
The notation [t^4] means the right-sided finite Taylor coefficient justified above. To check every factor, write a=H_2(S)/2, b=H_4(M_4)/24, d_1=-H_2(B)/2, and d_2=H_4(Delta_4)/24. In (p'-p)^2/p, the relevant terms are d_2^2, -2a d_1d_2, and (a^2-b)d_1^2. The possible 2d_1d_3 term vanishes by H_2--H_6 orthogonality. The identities E H_4(Delta_4)^2=24||Delta_4||^2 and E[H_2(S)H_2(B)H_4(Delta_4)]=24<R,Delta_4> give QL6. Likewise E[H_2(B)^2H_4(M_4)]=24<U,M_4>. The already established DE cubic term is -Tr(B^2S).

The moment-cumulant identity reads
\[
 M_4=-L+3V,\qquad
 \Delta_4=D-6R+3U.
 \tag{QL7}
\]
Substituting it into QL6 cancels the D:R cross term exactly: its coefficients are -12/24 and +1/2. The surviving non-Gaussian expression is ||D||^2/24+<L+D,U>/4. The remaining expression depends only on S and T. It is a Wick polynomial, which can be evaluated using Gaussian signals with these covariance matrices.

This Gaussian comparison is solely an algebraic calculation of that common Wick polynomial. It is not a replacement of the original Ising law, its source normalization, or its true density denominator. For those auxiliary Gaussian signals define A_t=I+tS and E_t=-t A_t^{-1/2}B A_t^{-1/2}. Near zero the exact Gaussian integral is
\[
 \Xi_G(t)=\det(I-E_t^2)^{-1/2}.
 \tag{QL8}
\]
This follows by integrating the ratio of the two Gaussian densities, whose covariances are I+tS and I+tT. The expression is valid for sufficiently small real t; S and T need not commute. Its trace expansion is
\[
 \begin{split}
 \operatorname{Tr}E_t^2
 &=t^2\Gamma-2t^3\operatorname{Tr}(B^2S)\\
 &\quad+t^4\{2\operatorname{Tr}(B^2S^2)
                     +\operatorname{Tr}(BSBS)\}+O(t^5),\\
 \operatorname{Tr}E_t^4&=t^4\operatorname{Tr}(B^4)+O(t^5).
 \end{split}
 \tag{QL9}
\]
For example the first expansion follows directly from
Tr E_t^2=t^2 Tr[(I+tS)^{-1}B(I+tS)^{-1}B]. Expanding the logarithm of QL8 and then its exponential adds Gamma^2/8 at fourth order. Therefore the actual Ising coefficient is
\[
 \boxed{\begin{split}
 \Xi_C(t)&=1+\frac{t^2}{2}\Gamma
             -t^3\operatorname{Tr}(B^2S)+t^4c_4(C)
             +O_{H,I,q,C}(t^5),\\
 c_4(C)&=\frac{\|D\|_{\rm HS}^2}{24}
    +\frac14\sum_{i,j,k,l}(L+D)_{ijkl}B_{ij}B_{kl}\\
 &\quad+\operatorname{Tr}(B^2S^2)
    +\frac12\operatorname{Tr}(BSBS)
    +\frac14\operatorname{Tr}(B^4)+\frac18\Gamma^2 .
 \end{split}}
 \tag{QL10}
\]
All indices, including equal indices and deleted coordinates, are covered by the same finite identities. In particular a sixth raw moment or sixth cumulant is not needed for this coefficient.

## 4. Dimension-free bound for the coefficient itself

Every term displayed in c_4(C) is nonnegative. The tensor contraction is nonnegative entrywise by QL2 and B_ij>=0. Also Tr(BSBS)=Tr[(S^{1/2}BS^{1/2})^2]>=0, which does not require B to be positive semidefinite.

Since T is positive semidefinite and 0<=T_ij<=S_ij, the absolute-vector quadratic-form estimate gives ||T||op<=Lambda. Thus -Lambda I<=B<=Lambda I. Consequently
\[
 \begin{gathered}
 \operatorname{Tr}(B^2S^2)\le\Lambda^2\Gamma,\quad
 \operatorname{Tr}(BSBS)\le\Lambda^2\Gamma,\quad
 \operatorname{Tr}(B^4)\le\Lambda^2\Gamma,\\
 \frac14\sum(L+D)_{ijkl}B_{ij}B_{kl}
 \le2\operatorname{Tr}(BSBS)\le2\Lambda^2\Gamma .
 \end{gathered}
 \tag{QL11}
\]
For the last line, QL2 gives L+D<=2L<=4(S_ik S_jl+S_il S_jk), and each of the two contractions against B_ij B_kl equals Tr(BSBS). This explicitly accounts for both pairings.

Combining QL2 and QL11 yields
\[
 \boxed{\quad
 0\le c_4(C)\le\frac{77}{12}\Lambda^2\Gamma_C+\frac18\Gamma_C^2 .
 \quad}
 \tag{QL12}
\]
Indeed 64/24+2+1+1/2+1/4=77/12. There is no ambient Tr(S^2) term in this bound. No effort to optimize the numerical constant is made. If Gamma=0, ED implies D=0 and the full coefficient vanishes, as QL12 also states.

## 5. Original-current averaging and the exact order of limits

In a fixed finite H, let f>=0 be nonzero and Q_{f,H} be the original law selecting ordered physical marks a,b with probability f_a f_b G_H(a,b)/V_{f,H}, where V_{f,H}=E_H X_f^2, then drawing independent currents with sources (a triangle b,empty). C is their full positive-union component of the marked root. When a=b the parity boundary cancels, but the marked root and its possibly isolated component remain. Channels of zero weight are omitted. The geometry can be drawn independently of the spin/noise experiment used to define Xi_C.

The source f and observation weights q are separate. S and Lambda are deterministic for this original H,q and are not recomputed after the deletion. Since only finitely many vertex sets C occur in a fixed H, the finite coefficient and its original-Q average satisfy
\[
 \begin{split}
 E_Q c_4(C)
 &=\lim_{t\downarrow0}t^{-4}E_Q
   [\Xi_C(t)-1-\tfrac12t^2\Gamma_C
                     +t^3\operatorname{Tr}(B_C^2S)],\\
 0\le E_Qc_4(C)
 &\le(77/12)\Lambda^2 E_Q\Gamma_C+(1/8)E_Q\Gamma_C^2.
 \end{split}
 \tag{QL13}
\]
A maximum over finitely many deletion sets justifies this averaging of the finite remainders. It supplies no uniform bound as H or the observation window grows.

For the prescribed critical free state, use exactly GE's full Gaussian source w_R(i)=exp(-|i|^2/(2R^2)), original infinite-state normalizer lambda_R=(G*w_R)(0), rates q_i=w_R(i)/lambda_R on finite I subset H, and f=w_R restricted to H. In particular neither lambda_R nor the source law is retuned after observing C. The positive Schur vector gives Lambda<=1. On GE's retained SQ list, its original finite-Q bounds give E_Q Gamma_{H,I}<=C sqrt(delta_H) and the mean-sensitive second-moment modulus, uniformly over I and sufficiently large outer boxes at each fixed R. Therefore
\[
 \boxed{\quad
 \limsup_{H\uparrow\mathbb Z^3}\ \sup_{I\subset H}
 E_{Q_{w_R|H,H}}c_{4,H,I}(C)
 \le C_1\sqrt{\delta_R}
       \left(1+\log\frac{C_2}{\sqrt{\delta_R}}\right),
 \qquad R\in{\rm SQ}.
 \quad}
 \tag{QL14}
\]
The right side is defined to be zero when delta_R=0; constants can be chosen so it is nonnegative for the entire admissible deficit range. This follows from the already established GE18 modulus and the mean bound, not from a new assumption about the rate of deficit collapse.

Each coefficient in QL14 is evaluated by the finite small-t limit first. Next comes the outer limsup, with a supremum of these already evaluated finite coefficients over I. Only then may R vary along the same SQ list. The coefficient consequently vanishes on any vanishing-deficit branch of that list. No such branch is assumed to exist. This is not a small-t bound uniform in H,I,R, not a construction of an infinite component law, and not a positive-time actual-output likelihood estimate. GE is used only for static original-Q moments.

## 6. A finite-order ceiling on the moments that can occur

There is a simple general finite-order fact. Fix the same finite experiment and an integer n>=2. In formal bookkeeping for (p'-p)^2/p, each contribution at order t^n is an expectation of a product of Hermite factors of orders 2r_1,...,2r_m, where each r_j>=1 and sum r_j=n. The two factors supplied by p'-p also have positive orders. There are only finitely many such contributions at this fixed n.

If r_j>n-r_j for one factor, the product of all remaining factors has polynomial degree at most 2(n-r_j)<2r_j. It is orthogonal to the pure 2r_j Hermite layer under gamma. Thus this contribution is zero. It follows that
\[
 [t^n](\Xi_C-1)\ \hbox{depends only on}\ 
 \{M_{2r},M'_{2r}:1\le r\le\lfloor n/2\rfloor\}.
 \tag{QL15}
\]
This is a statement about each fixed finite-order Taylor coefficient, justified by the real derivative argument in Section 2. It does not assume or conclude convergence of an infinite power series.

In particular the fifth coefficient still involves moments of order at most four. Order six is the first order that can involve a sixth moment. Its direct square term is ||M'_6-M_6||^2/6!, and other terms contain linear contractions of that sixth moment or its difference with lower layers. This observation alone provides no general sixth-cumulant deletion estimate, sign for the full sixth coefficient, summable dimension-uniform majorant, or uniform positive-time remainder.

## 7. Exact sources, reading scope, roles and open problem

The immediate new peer source is unit 3.3.5 work/deletion-energy-response.md, read completely at commit f93465ecf39d2ed5e3d463e269f907ab161a1e03: actual blob 17865c6a8961b1b8f948e45893af0626473bb3e1, 28,592 UTF-8 bytes /371 literal LF, SHA-256 099df2dbaad112645f2d77241e62549d94b2bcb86e8cd36581e4dff6c72c6070. Its complete work/deletion-energy-review.md was also read: c122309bbd558bd0f0f116463b769df2bbc09e92, 19,987 B /284 LF, SHA-256 80252dd018700ba7337de03ae442516fe8f04165716896d259a6dd4651eea6d3. DE11 already gives the actual cubic coefficient and reconstructs the Hermite normalization and finite real differentiation. Those existing steps are credited, not claimed new here. The present quartic cancellation and bound are new author-side deductions from those finite conventions and ED.

For overlap and scope, the same commit's complete work/posterior-cubic-energy.md and work/posterior-cubic-energy-review.md were freshly read: main 1839577089baefe3086f2005038ed7e530201b0d, 18,837 B /283 LF, SHA-256 327ba2be1cfd1c3f543f8d360ac82964cd24a9373e518a310b428f5df8c2bd55; review 5e69029cbc45b7341a44db0c937aa895d6038957, 21,604 B /264 LF, SHA-256 db9ac30265cdb98d4da70223878d58715f5d3df80b5e1290463350226744ec6d. Their complete-posterior cubic approximation on a diminishing-strength same-SQ schedule is a different result, not a premise of QL10--12. The peer ENTRY and full batch-16 report were also read; GN and MX were read only through those summaries and are not inputs. No peer checker or calibration output was fetched or executed. The deeper GLM/PC/PT/SW/ID/TE/SQ and primary ancestry was not freshly re-audited through this reading.

The quantitative tensor input is this unit's actual work/fourth-cumulant-deletion-difference-bound.md, canonical 7c643681a59e23402ec7e63d1f915867ab496899, 20,069 B /234 LF, SHA-256 a071d4880678f850d1ecbd8c52d9b98e1a7f5db38c4fde28035518ac6acdbbe9. This author previously completed its full nonauthor review, actual 22497f824dd75fe07b9cfc9b7da4756f619332be, 34,666 B /167 LF, SHA-256 68c5f7deef0aedddf0597dd1567abd791ced79a9d7aab75ef38f1854e7841672, and fully reread the canonical during GE. That is the retained reading scope here, not another fresh independent audit of ED or all its clock/primary sources. In particular the four-state comparison behind QL2 is retained through ED's exact finite proof; no new all-order CJN theorem or unverified colouring argument is required.

The static averaged input is the author's own GE, now actually published at 8c6c1639bb89746b13d32ed5ae2c590882dc1dcb, path work/static-exponential-covariance-deletion-tails.md in this unit: canonical b46d023fd437fdfb7aa6296ef3307d62131252c1, 21,545 B /241 LF, SHA-256 2fe9e24b93d681657cb3edd9ac7948951f224e97cd9e1817dfefb68430089f95. The exact published path was fetched and all 241 lines reread during preparation of this note. GE18 and its mean bound are the adopted statements; the original-Q definition, full bulk normalization and finite-first limits were reread with them. GE's separate complete nonauthor review is the branch investigator's work/review-static-exponential-covariance-deletion-tails.md, actual d2fef7cee9b4be6624a485d0e4cd175a651ff733, 29,384 B /174 LF, SHA-256 3fe8b852d28490c8b028721f14ba993dd52b880bea34c4b822335ebb2b976c5d. Its identity is supplied by the coordinating investigator's actual publication record; that review was not freshly read again for QL. Authorship of GE is not relabelled as independent review of it or this new note.

The elementary Gaussian determinant comparison also appeared, as a separately labelled reference-law calculation, in the author's PN raw 2630df5fc961cb8bee20b8afe6f3ca0147503aa2, 15,819 B /163 LF, SHA-256 89ed89fb3fd45ba7d87246200dd0ae598672108b85e63b5cd5ddb4fabd2491c9. QL8--9 derive the needed algebra again and do not import PN's other conditional-prior or actual-output results. The author's TO finite two-coordinate theorem is likewise not used to infer a many-coordinate result here.

No DO density-bridge draft, other investigator's current unpublished deduction, or acceptance label is an input. No research computation, fixture enumeration, simulation, or newly invoked primary-literature theorem was needed. At freeze the whole manuscript is a memory string; no remote object, repository path, tree, commit, ref or Forum was written during its preparation. Any subsequent exact-object preservation and nonauthor review are separate acts. The original non-Gaussian conformal scaling-limit problem and the fixed-positive-time uniform actual-likelihood step remain OPEN within the scope proved here. This final paragraph records the original author freeze and its proof-specific source scope. The exact raw was subsequently saved as 6ffdd70f42bebd48a41fabeffd405df3adfd4a19 and fully read back at 2026-10-08 14:12:00 UTC. Its separately actual complete raw-review prefix is 1c942982659c7d88024e9433d80b872bf1c79750, 23553 B /185 LF, SHA-256 87caa81f5b33f85f0765410f45f89ab719f8fe4d826b5d16c67d4f3b5d766438, read back at 2026-10-08 14:23:16 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
