# A uniform smooth-packet comparison for actual variance-normalized limits

> 第七批接续：[bond-reflection.md](bond-reflection.md) 对原始共同锚方向键差证明固定有缓冲源的反射范数平方 \(o(L^3)\)，将所需 \(O(1)\) 范数精确改写为六次低能谱质量界，并给保留全部方向标签的 GFF 比较反例，排除直接 OS slicing。[bond-contact.md](bond-contact.md) 另证普通体积协方差的正接触；它不提供本文缺少的分离 mixed response。源中点、对称 stencil 与共同锚定义的误差分别计算，不能混用其范数界。

Date: 2026-10-07. Status: complete analytic proof passed [independent review](review-smooth-packet.md), including the constants, fixed-radius limit order, signed response, and singular Gram matrix. This note combines the actual two-point regularity proved in [tangent-constraint.md](tangent-constraint.md) with the finite-lattice Gram certificate of peer unit 3.3.5. It proves a uniform Wick upper bound for finite smooth packets over the entire compact family of actual variance-normalized limits. No radial two-point law, scaling exponent, full-sequence uniqueness, or pointwise four-point regularity is assumed.

The physical mixed-response estimate remains missing. Removing the pure-power premise from the Wick comparison does not supply that estimate, and multiplying a packet by a chosen power of its radius cannot improve the normalization-invariant comparison.

## 1. Setting and precise inherited input

Use coordinates \(x=(x_0,x_1,x_2)\), the site reflection
\[
 \theta(x_0,x_1,x_2)=(-x_0,x_1,x_2),
 \qquad H_+=\{x_0>0\},
\]
and the same specified critical free zero-field nearest-neighbor Ising state as in the original problem. This merely renames the first coordinate used in the earlier local notes. Write
\[
 \Psi_L(f)=\Gamma_L^{-1}\sum_{x\in\mathbb Z^3}
                 f(x/L)\sigma_x,
 \qquad
 \Gamma_L^2=\operatorname{Var}\sum_{x\in\{0,\ldots,L-1\}^3}\sigma_x.
 \tag{1.1}
\]
Let \(\mathcal K\) be the nonempty compact set of all field-law accumulation points of \(\Psi_L\) in the common Hilbert state space. The preceding notes establish:

- All fixed real Schwartz mixed moments converge along any field-law convergent subsequence, with common moment bounds.
- For every \(P\in\mathcal K\), its displacement covariance is
  \[
  \mu_P=c_P\delta_0+k_P(z)\,dz,\qquad
  c_P\ge0,\quad k_P\ge0,\quad
  k_P\in C^\infty(\mathbb R^3\setminus\{0\}).
  \tag{1.2}
  \]
- Translation invariance, cubic symmetries, and the native coordinate reflection forms pass to every \(P\).
- The fourth defect \(Q_{4,P}=-U_{4,P}\) is a nonnegative, globally locally integrable density, with finite Schwartz integrals. Its zero set is exactly the Gaussian laws in \(\mathcal K\).

Only the positive-measure property of \(Q_4\), not positive semidefiniteness of a reflected quadratic form made from it, is used below. The latter assertion is false in the general Ising reflection setting; see [reflection-deficit.md](reflection-deficit.md), §4.

### 1.1 The two-point derivative bounds are uniform over the whole family

**Lemma 1.** For every compact \(E\subset\mathbb R^3\setminus\{0\}\) and integer \(m\ge0\), there is a finite constant \(C_{E,m}\), independent of \(P\), such that
\[
 \sup_{P\in\mathcal K}\|k_P\|_{C^m(E)}\le C_{E,m}.
 \tag{1.3}
\]
Moreover \(P\mapsto k_P\) is continuous from \(\mathcal K\) to
\(C^\infty_{\mathrm{loc}}(\mathbb R^3\setminus\{0\})\).

**Proof.** The native reflection-spectrum argument in tangent-constraint.md gives, on each fixed cone neighborhood \(U\) and for each admissible normal \(v\),
\[
 \|D_v^j k_P\|_{L^\infty(U)}
       \le A_U j! B_U^j,\qquad j\ge1.
 \tag{1.4}
\]
Its constants come from the same lattice inequality
\[
 |\Delta_{Mv}^jG(nv+y)|
 \le3j!(2M/n)^jG(\lfloor n/2\rfloor v),
 \quad y\cdot v=0,
\]
and the uniform box-susceptibility comparisons. Thus they do not depend on the chosen subsequence or on \(P\). The zeroth-order bound is uniform by the previous pointwise two-point estimate.

Near any point of \(E\), choose the same three linearly independent native normals with strictly positive projection as in tangent-constraint.md, §3.2. Use a fixed smaller neighborhood and a fixed smooth cutoff. In their linear coordinates, (1.4) gives uniformly bounded pure derivatives of every fixed order. For an integer \(q>m+3/2\), the cutoff and the inequality
\[
 (1+|\xi|^2)^q\le C_q
       \left(1+\sum_{i=1}^3|\xi_i|^{2q}\right)
\]
give a uniform \(H^q\) bound. Fourier inversion then bounds every derivative up to order \(m\) on the smaller neighborhood. A finite cover of \(E\) proves (1.3). The constants may depend strongly on \(m\); this is not a claim of a uniform analytic derivative estimate.

For continuity, let \(P_n\to P\) in \(\mathcal K\). The common moments pass each covariance of fixed smooth tests. The uniform local covariance-measure mass bound identifies the distributional limit of \(k_{P_n}\) on displacement sets away from zero with \(k_P\). One direct identification uses a smooth approximate delta in one covariance test and an arbitrary compact displacement test in the other; the approximation is uniform against the common local mass bound. On any fixed compact set, (1.3) at order \(m+1\) makes the kernels relatively compact in \(C^m\) after restricting from a slightly larger compact neighborhood. Every convergent subsubsequence has the just-identified distributional limit \(k_P\). Hence the full sequence converges in \(C^m\), for each \(m\). No continuity of the contact coefficient \(c_P\) is asserted or used. \(\square\)

This lemma strengthens the topology of a result already obtained from the actual lattice. It does not assert convergence of high lattice derivatives of the interpolated two-point kernel.

## 2. A two-direction packet made entirely from fixed smooth tests

Fix \(\ell>0\), put \(y=\ell e_0\), \(r=2\ell\), and choose one nonnegative radial function
\(\rho\in C_c^\infty(B(0,1))\) with integral one. Define
\[
 f_{\delta,z}(x)=\delta^{-3}\rho((x-z)/\delta).
 \tag{2.1}
\]
For
\[
 0<s\le\ell/4,\qquad 0<\delta\le s/4,
 \tag{2.2}
\]
the four tests centered at \(y\pm se_1,y\pm se_2\) have pairwise disjoint supports inside \(H_+\). Their reflected supports lie strictly in the negative half.

Let \(a_s\) be any real number, and use the specified pair representation
\[
 \begin{aligned}
 F_{s,\delta,P}
 &=X(f_{\delta,y+se_1})X(f_{\delta,y-se_1})
   -X(f_{\delta,y+se_2})X(f_{\delta,y-se_2}),\\
 P_{s,\delta,P}&=a_s F_{s,\delta,P}.
 \end{aligned}
 \tag{2.3}
\]
The same definition with \(X\) replaced by \(\Psi_L\) gives an actual finite-support lattice observable \(P_{L,s,\delta}\) at every \(L\). Its coefficients, including the two factors of \(\Gamma_L^{-1}\), are part of its quadratic pair representation.

All reflection norms below use centered quadratic observables. Cubic exchange symmetry in fact makes the mean in (2.3) zero, for both the lattice and continuum tests chosen here; centering makes that cancellation unnecessary for the algebra.

### 2.1 The smoothed cross covariance contains no contact term

Set \(\nu_\delta=\rho_\delta*\rho_\delta\), where
\(\rho_\delta(x)=\delta^{-3}\rho(x/\delta)\), and define
\[
 k_{P,\delta}=k_P*\nu_\delta
\]
only on the off-origin neighborhood where this convolution is used. Radial symmetry of \(\rho\) gives
\[
 \mathbb E_P[X(\theta f_{\delta,z})X(f_{\delta,w})]
       =k_{P,\delta}(w-\theta z)
 \tag{2.4}
\]
for the reflected centers in (2.3). Indeed the two integrated offsets have the law of their sum with density \(\nu_\delta\), using reflection and sign invariance of \(\rho\). The possible term \(c_P\nu_\delta(w-\theta z)\) is zero: its support has radius at most \(2\delta\), whereas the time component of this displacement is \(r\).

Thus no assumption \(c_P=0\), and no positive definiteness assertion for the regular covariance \(k_P\) on the full test space, is needed. The reflected two-point form itself is positive semidefinite because it is inherited from the actual field.

For tangential vectors \(z\), define
\[
 g_{P,\delta}(z)
       =k_{P,\delta}(re_0+z)\,k_{P,\delta}(re_0-z).
 \tag{2.5}
\]
This function is even in \(z\). The Wick reference of two antipodal pair positions \(u,v\) is
\[
 \mathcal W_{P,\delta}(u,v)
       =g_{P,\delta}(u-v)+g_{P,\delta}(u+v).
 \tag{2.6}
\]
It is even in each variable separately. In the present tangential geometry reflection fixes \(u,v\); for non-tangential pair displacements, the first variable in (2.6) must be replaced by \(\theta u\).

### 2.2 Uniform fourth-order comparison

Let \(c_0,c_1,\ldots,c_4\) be uniform operator-norm bounds for the respective derivatives of \(k_P\) on the closed ball
\[
 E_\ell=\{z:|z-re_0|\le\ell\}.
 \tag{2.7}
\]
Lemma 1 supplies these constants. Every argument used in the convolutions and Taylor remainders below lies in this ball. Convolution with the probability density \(\nu_\delta\) preserves the corresponding derivative bounds. Consequently
\[
 \sup\|D^4g_{P,\delta}\|_{\rm op}
 \le B_\ell:=2c_0c_4+8c_1c_3+6c_2^2.
 \tag{2.8}
\]
The supremum is over \(P\in\mathcal K\), the radii in (2.2), and \(|z|\le2s\). Bounds on the slightly larger set needed for derivative evaluation are included by (2.7).

**Theorem 2.** The Wick reference of every packet (2.3) satisfies
\[
 \boxed{\qquad
 0\le N_{W,P}(P_{s,\delta,P})
       \le C_\ell a_s^2s^4,\qquad C_\ell=2B_\ell,
 \qquad}
 \tag{2.9}
\]
uniformly for all \(P\in\mathcal K\) and all radii in (2.2).

**Proof.** With \(c_1'=1,c_2'=-1\), the exact Wick expression is
\[
 N_{W,P}(P_{s,\delta,P})
  =a_s^2\sum_{\alpha,\beta=1}^2
       c_\alpha'c_\beta'
       \mathcal W_{P,\delta}(se_\alpha,se_\beta).
 \tag{2.10}
\]
The reflected two-point matrix of the four smooth fields is a positive Gram matrix. Its symmetric tensor square, with pair vector
\((v_f\otimes v_g+v_g\otimes v_f)/\sqrt2\), is exactly the two cross contractions in (2.10). This proves nonnegativity for signed pair coefficients.

The zero-order term in either Taylor expansion disappears because
\(\sum_\alpha c_\alpha'=0\). The first derivative in either variable at zero vanishes because \(\mathcal W\) is separately even. Taylor's formula with integral remainder, first in \(u\) and then in \(v\), therefore gives
\[
 \begin{aligned}
 N_{W,P}/a_s^2
 =s^4\sum_{\alpha,\beta=1}^2c_\alpha'c_\beta'
 \int_0^1\!\!\int_0^1(1-t)(1-u)\,
 D_u^2D_v^2\mathcal W_{P,\delta}
 &(tse_\alpha,use_\beta)\\[-2mm]
 &[e_\alpha,e_\alpha,e_\beta,e_\beta]\,dt\,du .
 \end{aligned}
 \tag{2.11}
\]
The same formula is understood trivially when \(a_s=0\). Equation (2.6) gives
\(\|D_u^2D_v^2\mathcal W\|_{\rm op}\le2B_\ell\).
There are four coefficient products of absolute value one and the two integral weights have total mass \(1/4\). This yields (2.9). \(\square\)

The four derivatives in this theorem belong to the separated two-point reference. No derivative, pointwise representative, or mollifier limit of the actual fourth cumulant is used.

### 2.3 The point reference is optional and its approximation is uniform

One can set \(\delta=0\) in (2.5)–(2.10) to define a numerical Wick reference made from \(k_P\). This does not define point fields or point-pair random variables. The same bound (2.9) holds. Moreover
\[
 |N_{W,P}(P_{s,\delta})-N_{W,P}(P_{s,0})|
       \le C_\ell' a_s^2s^4\delta^2
 \tag{2.12}
\]
uniformly in \(P,s,\delta\) as in (2.2), for a finite \(C_\ell'\).

To see this, \(\nu_\delta\) has mean zero and support in the ball of radius \(2\delta\). On the smaller argument region used in (2.5), second-order Taylor expansion gives, for \(0\le j\le4\),
\[
 \|D^jk_{P,\delta}-D^jk_P\|_{\rm op}
       \le2\delta^2 c_{j+2},
 \tag{2.13}
\]
where Lemma 1 now supplies derivatives through order six on \(E_\ell\).
Leibniz bounds the fourth derivative of \(g_{P,\delta}-g_{P,0}\) by a uniform constant times \(\delta^2\). Apply the same cancellation formula (2.11) to this difference. This proves (2.12).

Cubic symmetry gives a useful check on the first allowed coefficient:
\[
 \frac{N_{W,P}(P_{s,0})}{a_s^2}
 =s^4\big[\partial_1^4g_{P,0}(0)
               -\partial_1^2\partial_2^2g_{P,0}(0)\big]
       +O_\ell(s^6),
 \tag{2.14}
\]
with a uniform remainder over \(\mathcal K\). The coefficient is nonnegative by (2.9). In terms of the actual kernel at \(re_0\), it is
\[
 2k_P\big(\partial_1^4k_P-\partial_1^2\partial_2^2k_P\big)
       +4(\partial_1^2k_P)^2,
 \tag{2.15}
\]
where all factors are evaluated at \(re_0\). Transverse coordinate flips remove the first and mixed second derivatives there; exchange of \(e_1,e_2\) makes their pure second and fourth derivatives equal.

These formulas allow the actual covariance to give a sharper comparison constant than (2.9). Neither (2.14) nor (2.15) supplies a strictly positive actual connected cumulant.

## 3. An actual-lattice non-Gaussian certificate with the correct quantifiers

For any real finite-support observable \(A_L\) in \(H_+\), center it and the prescribed packet, and put
\[
 m_L^2=\operatorname{Cov}(\theta A_L,A_L),\qquad
 b_L=\operatorname{Cov}(\theta A_L,P_{L,s,\delta}).
 \tag{3.1}
\]
Define the normalization-invariant response
\[
 R_L(A_L;P_{L,s,\delta})=
 \begin{cases}
 |b_L|^2/m_L^2,&m_L^2>0,\\
 0,&m_L^2=0.
 \end{cases}
 \tag{3.2}
\]
In the zero-norm case reflection Cauchy–Schwarz gives \(b_L=0\).

The finite-lattice certificate of peer unit 3.3.5, reconstructed directly here, is
\[
 \boxed{\quad
 K_{4,L}(P_{L,s,\delta})
 \ge R_L(A_L;P_{L,s,\delta})-N_{W,L}(P_{L,s,\delta}).
 \quad}
 \tag{3.3}
\]
Indeed the centered packet's actual reflection norm is exactly \(N_W+K_4\); the mixed Gram inequality bounds it below by (3.2). Here \(K_4\) is the signed quadratic contraction of \(U_4\), so it need not have the sign of any one pointwise entry.

For fixed \(s,\delta\), each test in (2.3) is an ordinary fixed compact smooth function. If \(\Psi_{L_j}\Rightarrow P\), the already proved moment transfer gives
\[
 N_{W,L_j}\longrightarrow N_{W,P},\qquad
 K_{4,L_j}\longrightarrow K_{4,P}.
 \tag{3.4}
\]
There is no assumption of convergence, ordinary-variance boundedness, or a continuum distributional limit for \(A_L\).

**Corollary 3.** For one such field subsequence, if
\[
 \liminf_j R_{L_j}(A_{L_j};P_{L_j,s,\delta})
          \ge C_\ell a_s^2s^4+\varepsilon,
 \qquad \varepsilon>0,
 \tag{3.5}
\]
then \(K_{4,P}(P_{s,\delta,P})\ge\varepsilon\), and \(P\) is non-Gaussian.

More generally the right comparison in (3.5) can use the exact limiting \(N_{W,P}\). All strict claims in this corollary concern one finite smooth packet; no limit as \(\delta\downarrow0\) is taken in its actual fourth cumulant.

Since every lattice subsequence has a further field limit, Theorem 2 also gives the all-scale asymptotic reference bound
\[
 \limsup_{L\to\infty}N_{W,L}(P_{L,s,\delta})
       \le C_\ell a_s^2s^4
 \tag{3.6}
\]
for every fixed pair of radii. Therefore
\[
 \begin{array}{ll}
 \limsup_L R_L>C_\ell a_s^2s^4
   &\Longrightarrow\text{at least one }P\in\mathcal K
                          \text{ is non-Gaussian},\\
 \liminf_L R_L>C_\ell a_s^2s^4
   &\Longrightarrow\text{every }P\in\mathcal K
                          \text{ is non-Gaussian}.
 \end{array}
 \tag{3.7}
\]
For the first line take a sequence realizing a strictly positive response margin and then a field subsubsequence. The finite packet moments bound \(R_L\) above by its actual reflection norm, so this scalar extraction is bounded. The second line applies (3.5) to every field sequence. Neither line is proved to hold for the actual critical model.

Equation (3.6) has no asserted rate uniform as \(s,\delta\downarrow0\) with \(L\). A hypothetical estimate using bumps that shrink with the mesh still needs its own justification.

### 3.1 A response lower bound and a bounded reflection norm

An often convenient sufficient input is, for fixed \(s,\delta\),
\[
 \limsup_j m_{L_j}^2\le M^2,\qquad
 \liminf_j|b_{L_j}|\ge b_{s,\delta}\ge0,\qquad 0<M<\infty.
 \tag{3.8}
\]
Using \(M+\eta\) for large \(j\) and then \(\eta\downarrow0\) yields
\[
 K_{4,P}(P_{s,\delta,P})
       \ge b_{s,\delta}^2/M^2-C_\ell a_s^2s^4.
 \tag{3.9}
\]
The lower bound on the absolute response is explicitly nonnegative before squaring.

If one independently proves a common \(M\), a nonnegative function \(b(s)\), and errors tending to zero as \(\delta\downarrow0\) at each fixed \(s\), it suffices that
\[
 b_{s,\delta}\ge(b(s)-\epsilon_{s,\delta})_+,\qquad
 \epsilon_{s,\delta}\to0,\qquad
 b(s)^2/M^2>C_\ell a_s^2s^4
 \tag{3.10}
\]
for one small fixed \(s\). Choose that \(s\), then one sufficiently small but positive \(\delta\), and finally take the field subsequence limit at those fixed tests. Equivalently one may first prove the limit inequality for every fixed pair of radii and then select them. No actual pointwise four-point limit or diagonal choice of radii with \(L\) is involved.

Both \(R_L\) and the Wick term scale by \(a_s^2\); rescaling \(A_L\) by a nonzero deterministic factor leaves \(R_L\) unchanged. The substantive condition is thus an advantage over \(s^4\) for the squared response of the unscaled pair difference.

For comparison with the peer formulation, taking \(a_s=s^{2\Delta}\) and assuming \(b(s)\ge cs^3\) gives
\[
 \frac{b(s)^2}{M^2a_s^2s^4}
       \ge(c^2/M^2)s^{2-4\Delta}.
 \tag{3.11}
\]
This diverges when \(\Delta>1/2\), reproducing the peer exponent comparison. Here a pure-power law for the actual two-point function is unnecessary for the Wick estimate. However the lower bound \(cs^3\) for this chosen normalization remains an equally substantive physical input; no exponent or such response follows by choosing \(a_s\).

## 4. Quantitative conversion to the fixed positive detector

Let
\[
 h_*(x)=
 \begin{cases}
 \exp(-|x|^2-x_0^{-2}),&x_0>0,\\
 0,&x_0\le0,
 \end{cases}
\qquad
 d(P)=-\kappa_{4,P}(X(h_*),X(h_*),
                    X(\theta h_*),X(\theta h_*)).
 \tag{4.1}
\]
This is the same detector as reflection-deficit.md with the coordinate relabeling specified above. It is continuous on \(\mathcal K\), is nonnegative, and is positive exactly for the non-Gaussian laws.

The signed certificate has a direct quantitative interface with this fixed statistic. Consider any finite pair list
\[
 Q=\sum_{j=1}^N w_j X(f_j)X(g_j),\qquad
 f_j,g_j\in C_c^\infty(H_+),\quad f_j,g_j\ge0.
 \tag{4.2}
\]
Choose finite constants \(F_j,G_j\) with \(f_j\le F_jh_*\),
\(g_j\le G_jh_*\). Define
\[
 B_+=\sum_{w_j>0}|w_j|F_jG_j,\qquad
 B_-=\sum_{w_j<0}|w_j|F_jG_j.
 \tag{4.3}
\]
Then
\[
 \boxed{\quad K_{4,P}(Q)\le2B_+B_-\,d(P).\quad}
 \tag{4.4}
\]

**Proof.** Each entry
\[
 q_{ij}=-\kappa_{4,P}(X(\theta f_i),X(\theta g_i),
                                 X(f_j),X(g_j))
\]
is nonnegative. Positivity of the defect measure gives
\[
 q_{ij}\le F_iG_iF_jG_j\,d(P).
 \tag{4.5}
\]
Now \(K_{4,P}(Q)=-\sum_{i,j}w_iw_jq_{ij}\).
Terms with equal coefficient sign are nonpositive and may be discarded in an upper bound. The two opposite-sign orders contribute at most the right side of (4.4). This is entrywise positive domination, not a Cauchy–Schwarz argument for \(Q_4\). \(\square\)

If a Gram certificate supplies \(K_{4,P}(Q)\ge\varepsilon>0\), it therefore supplies
\[
 d(P)\ge\frac{\varepsilon}{2B_+B_-}.
 \tag{4.6}
\]
Both signs must occur for such a certificate. For (2.3), write
\[
 C_{\alpha,\pm}
   =\sup_x\frac{f_{\delta,y\pm se_\alpha}(x)}{h_*(x)}<\infty.
\]
The convention is zero outside the support of the numerator. For \(a_s\ne0\), (4.6) becomes
\[
 d(P)\ge
 \frac{\varepsilon}
 {2a_s^2C_{1,+}C_{1,-}C_{2,+}C_{2,-}}.
 \tag{4.7}
\]
Thus a signed angular response, if established, leads to a nonnegative matched four-point witness in the same actual normalization and along the same field subsequence.

The constants in (4.7) grow as the bumps shrink; for the present bumps each \(C_{\alpha,\pm}\) is bounded by a fixed geometric factor times \(\delta^{-3}\). This does not give a positive lower bound after sending \(\delta\) to zero. It does give one for the single finite bump radius selected in (3.10). If the response estimate and its error are uniform over every actual field subsequence, the same finite \(s,\delta\) and constants work for all \(P\), yielding a strictly positive minimum of \(d(P)\).

Finally the one real nonnegative Schwartz test
\[
 T_*=h_*+\theta h_*
\]
satisfies
\[
 -\kappa_{4,P}(X(T_*))\ge6d(P),
 \tag{4.8}
\]
by retaining the six two-plus-two terms in its nonnegative cumulant expansion. This gives the original type of one-test non-Gaussian witness without polarization of the signed packet.

## 5. A finite hierarchy with further cancellations

The comparison is not restricted to the fourth power in (2.9). This extension concerns a family of genuine finite smooth tests; whether a useful physical response survives the additional cancellations is a separate question.

Fix a positive integer \(m\). Let \(\eta=\sum_j c_j\delta_{v_j}\) be a finite signed measure on the tangential plane, supported in \(|v|\le R\), with all tensor moments below order \(m\) equal to zero:
\[
 \sum_jc_jv_j^{\otimes q}=0,\qquad 0\le q<m.
 \tag{5.1}
\]
Use the same bump radius \(\delta\) for every point of the stencil and define
\[
 Q_{s,\delta}^{\eta}
 =a_s\sum_jc_j
       X(f_{\delta,y+sv_j})X(f_{\delta,y-sv_j}).
 \tag{5.2}
\]
The measure may be replaced by its even part without changing the observable, since the two factors in each antipodal pair commute. Duplicate representations remain part of the specified pair list.

For \(sR\le\ell/4\) and a small fixed positive \(\delta\le\min(s/4,\ell/4)\), the same covariance construction applies. Taylor expansion to order \(m-1\) in each variable of (2.6) gives
\[
 \boxed{\quad
 0\le N_{W,P}(Q_{s,\delta}^{\eta})
 \le
 \frac{2a_s^2s^{2m}}{(m!)^2}
 \sup\|D^{2m}g_{P,\delta}\|_{\rm op}
 \left(\sum_j|c_j|\,|v_j|^m\right)^2 .
 \quad}
 \tag{5.3}
\]
All constants are uniform over \(\mathcal K\) and these radii.

To verify the coefficient, a one-variable Taylor remainder of order \(m\) carries the weight
\((1-t)^{m-1}/(m-1)!\), whose integral is \(1/m!\).
The two Wick contractions bound
\(\|D_u^mD_v^m\mathcal W\|\) by
\(2\|D^{2m}g\|\). Apply (5.1) to remove every lower Taylor polynomial and bound the two remaining signed integrals in total variation. Lemma 1 supplies the required fixed finite number of derivatives. This proves (5.3) without assigning any higher regularity to \(U_4\).

### 5.1 A four-pair example

Let \(F_{s,\delta}\) denote the unscaled two-direction difference in (2.3), and fix \(\lambda>1\). Then
\[
 Q^{(4)}_{s,\delta}
    =a_s\big(F_{s,\delta}-\lambda^{-2}F_{\lambda s,\delta}\big)
 \tag{5.4}
\]
has a Wick reference bounded by
\[
 0\le N_{W,P}(Q^{(4)}_{s,\delta})
      \le C_{\ell,\lambda}^{(4)}a_s^2s^8,
 \qquad s\lambda\le\ell/4.
 \tag{5.5}
\]
Indeed symmetrize each direction pair in its displacement argument. The tensor moment of order two of the radius-one difference is
\(e_1^{\otimes2}-e_2^{\otimes2}\).
The second radius, multiplied by \(\lambda^{-2}\), has exactly the same moment. Their difference has zero moments through order three: constants vanish within each angular difference and odd moments vanish by antipodality. Apply (5.3) with \(m=4\). This construction uses four quadratic pairs, with one common mollifier radius, not separately rescaled mollifiers at the two radii.

For a precise sufficient response hypothesis, suppose that for every fixed small \(s>0\) and positive \(\delta\) there is one common actual insertion \(A_{L,s,\delta}\) for the two unscaled packets at radii \(s,\lambda s\). Its reflected norm has one uniform finite bound \(M^2\), and for \(j=0,1\) assume
\[
 \limsup_{L\to\infty}
 \left|\operatorname{Cov}
       (\theta A_{L,s,\delta},F_{L,\lambda^j s,\delta})
       -b_{\mathrm{unscaled}}(\lambda^j s)\right|
       \le e_{j,s,\delta},
 \qquad e_{j,s,\delta}\to0\quad(\delta\downarrow0)
 \tag{5.6a}
\]
at each fixed \(s\). The same statement along a specified field subsequence is sufficient for a subsequential conclusion. Both response errors concern a common mollifier radius and a common insertion, and the bound is on signed responses. Suppose additionally the independently identified response numbers obey
\[
 b_{\mathrm{unscaled}}(s)
      =c\,s^\alpha+o(s^\alpha),\qquad c\ne0,
 \tag{5.6}
\]
as \(s\downarrow0\). These numbers are assumptions on the actual mixed response, not point values of a four-field distribution. The response to (5.4) then has leading coefficient
\[
 a_s c\big(1-\lambda^{\alpha-2}\big)s^\alpha.
 \tag{5.7}
\]
For \(\alpha\ne2\) this coefficient survives; if also \(\alpha<4\), its squared response beats (5.5). More explicitly, choose one sufficiently small \(s\) with a strict margin, then one common positive \(\delta\) making \(e_{0,s,\delta}+\lambda^{-2}e_{1,s,\delta}\) smaller than a fixed fraction of the leading signed response, and use the finite-packet mesh-limit inequality. Equivalently, establish that inequality for each fixed \(s,\delta\) before selecting them. No simultaneous radius and mesh limit, or pointwise four-field limit, is required. A lower bound on the absolute response to each radius separately is insufficient for (5.7): the signs and the common insertion must be controlled, or the combined response must be estimated directly.

At \(\alpha=2\) the leading response is canceled too. In particular this procedure does not turn an ordinary Gaussian quadratic Taylor response into a contradiction. Higher finite radial combinations can cancel additional even moments, but the physical response must be tracked through every cancellation.

## 6. Optimizing over finitely many actual insertions

The underlying estimate has a useful finite-dimensional version. Let \(A_{1,L},\ldots,A_{n,L}\) be actual positive-half observables, center them, and define
\[
 M_{ij,L}=\operatorname{Cov}(\theta A_{i,L},A_{j,L}),\qquad
 b_{i,L}=\operatorname{Cov}(\theta A_{i,L},Q_L).
 \tag{6.1}
\]
The reflection matrix \(M_L\) is positive semidefinite. Positivity of its joint Gram matrix with \(Q_L\) gives
\[
 b_L\in\operatorname{Ran}M_L,\qquad
 \|Q_L-\mathbb E Q_L\|_\theta^2
       \ge b_L^{\mathsf T}M_L^+b_L
       =\sup_{c:\ c^{\mathsf T}M_Lc>0}
          \frac{|c^{\mathsf T}b_L|^2}{c^{\mathsf T}M_Lc}.
 \tag{6.2}
\]
Here \(M_L^+\) is the Moore–Penrose inverse; the supremum is zero if the range is zero. To justify the range assertion, any null vector of \(M_L\) is orthogonal in the positive reflection form to the centered packet. Diagonalize the remaining positive finite matrix and complete the square to obtain (6.2).

Consequently
\[
 K_{4,L}(Q_L)
       \ge b_L^{\mathsf T}M_L^+b_L-N_{W,L}(Q_L).
 \tag{6.3}
\]
The right response is invariant under an invertible real change of the insertion basis. It can improve a chosen single insertion by projecting onto their actual common reflection span.

For a finite packet basis, let \(W_L\) be its Wick Gram matrix and let \(B_L\) be the matrix of its mixed responses to the insertion family. If \(J_L\) is its signed fourth-cumulant matrix, the same joint Gram argument gives
\[
 J_L\succeq B_L^{\mathsf T}M_L^+B_L-W_L.
 \tag{6.4}
\]
A positive quadratic direction of the right side supplies a signed packet certificate. This is a lower bound derived from a joint actual positive form; it does not assert \(J_L\succeq0\) or \(-J_L\succeq0\). The failure of negative-cumulant Gram positivity in reflection-deficit.md is fully compatible with (6.4).

If only a positive definite matrix upper bound \(M_L\preceq U\) is available, one may use
\[
 K_{4,L}(Q_L)\ge b_L^{\mathsf T}U^{-1}b_L-N_{W,L}(Q_L)
 \tag{6.5}
\]
by choosing coefficients \(U^{-1}b_L\) in the variational inequality. Estimating the signed physical sector of \(M_L\), or the optimized response in (6.2), is still an actual cubic-lattice problem. Ordinary variance reduction that preserves the reflection class does not alter (6.2).

## 7. What this bridge changes, and what is still missing

The inherited scalar moment passage is already available for every actual \(\Gamma\)-normalized field subsequence. Lemma 1 and Theorem 2 make the finite smooth Wick comparison uniform over all those subsequences, including any with covariance contact. A proposed physical tensor insertion may therefore be tested against this family before proving a unique radial power-law two-point function, before identifying a scaling exponent, and before constructing a pointwise four-point kernel.

The remaining useful input is concrete: produce a genuine positive-half observable, or a finite family of them, whose normalization-invariant mixed response beats the known finite smooth Wick reference on at least one fixed packet and on the required actual scales. To obtain one non-Gaussian accumulation law, a strict limsup margin suffices. To exclude every Gaussian accumulation law, a strict liminf margin for a common finite witness suffices. A successful signed witness then yields a quantitative value of the fixed nonnegative detector by §4.

No bound on the physical stress-sector reflection norm or nonzero response is proved here. The smooth covariance bounds alone concern the Gaussian reference and cannot establish either. No higher-moment density regularity beyond the earlier results, exponent selection, pure-power amplitude, full-sequence law, full rotation invariance, or Möbius covariance is obtained.

## Source and review boundary

The peer sources below were read at the common fixed repository commit
\(3697dfc93bba9aa679522cf7c0ab0f71cb6f657c\), on 2026-10-07:

- Unit 3.3.5, [lattice-os-certificate.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/lattice-os-certificate.md): exact centered pair decomposition, signed Gram certificate, finite smooth non-Gaussian witness, and the order of limits. The proof is reconstructed in §3; no unproved stress estimate is imported.
- Unit 3.3.5, [plane-os-gaussian-criterion.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/plane-os-gaussian-criterion.md): the antipodal angular cancellation and its two-direction simplification. Its conditional radial power-law and conventional stress three-point premises are not used to prove Theorem 2.
- Unit 2, [plane-os-adoption-review.md](https://github.com/TheorySwampland/ising-model/blob/3697dfc93bba9aa679522cf7c0ab0f71cb6f657c/research/critical-3d-ising-conformal-limit-2/msg/plane-os-adoption-review.md): independent audit of the peer certificate and the unresolved signed physical tensor susceptibility. This note does not claim to answer that susceptibility question.
- This unit, [tangent-constraint.md](tangent-constraint.md) and its [review](review-tangent-constraint.md): native reflection spectra and actual off-origin \(C^\infty\) covariance kernels. Lemma 1 tracks uniform constants already present in that proof.
- This unit, [moment-transfer.md](moment-transfer.md), [schwinger-measure.md](schwinger-measure.md), and [reflection-deficit.md](reflection-deficit.md): actual scalar moment passage, positivity of the fourth-defect measure, the fixed detector, and its precise limit quantifiers.

The new claims requiring independent review are the uniform \(C^m\) family statement, the finite-mollifier comparison and constant, the order of the mesh and radius choices, the positive-envelope conversion, the higher finite stencil, and the matrix formulation. No numerical check is proposed as evidence for the missing critical estimate.
