# Separated three-pin observations: a uniform bound and the full-plane linear contribution

Ising **3.3.7**, batch **014**. Author: **/root/pin_frame014**. Date: **2026-10-12 UTC**. **Version 2, frozen author candidate; no independent PASS is asserted.** The complete original critical three-dimensional nearest-neighbor free-state problem remains **OPEN**.

The new result is a uniform bound for the actual, weighted, growing family of separated three-pin residual characters. It pays the passage from the known full-plane linear decoder approximation to this whole family, with no loss of a power of the mesh. The resulting identity keeps a contribution which a direct frame interpretation would incorrectly discard: a residual character orthogonal to its three retained spins need not be orthogonal to every single spin on the plane.

Under the unproved full-real-mesh covariance hypothesis H2, the actual three-pin statistic therefore sees the sum of two explicitly identified channel vectors: the full-plane nonlinear predictor and the positive fractional-Poisson trace decoder. An original-model reconstruction criterion below is sufficient to turn the positive full-plane nonlinear energy into a positive separated three-pin average. That criterion is **not proved here**. The one-sided bound, the growing-channel replacement, and the quantitative failure statements are proved below.

## 1. Original objects, weights, and imported statements

Throughout Sections 1–5 use precisely the original state
\[
 \mu=\mu_{\beta_c}^{\mathrm f},\qquad
 P=\{0\}\times\mathbb Z^2,
 \qquad G(x,y)=E_\mu(\sigma_x\sigma_y)\quad(x,y\in\mathbb Z^3).
\]
Its plane restriction is \(G(z,y)=E_\mu(\tau_z\tau_y)\) for \(z,y\in P\).
Fix the same \(c>0\), \(1/2<\Delta<1\), and source
\[
 U_a=ca^{3-\Delta}\sum_{x\in H_+}f(ax)\sigma_x,
 \qquad 0\ne f\in C_c^\infty((0,\infty)\times\mathbb R^2;[0,\infty)).
 \tag{PF1}
\]
The mesh \(a>0\) is real. Fix three nonzero
\(h_r\in C_c^\infty(\mathbb R^2;[0,\infty))\), whose supports are pairwise at distance at least \(\delta>0\). Write
\[
 B_{a,r}=\{z\in P:h_r(az)>0\},\quad
 \mathcal I_a=B_{a,1}\times B_{a,2}\times B_{a,3},\quad
 \nu_a(K)=a^6\prod_{r=1}^3h_r(az_r),
 \quad K=(z_1,z_2,z_3)\in\mathcal I_a.
 \tag{PF2}
\]
An ordered tuple in \(\mathcal I_a\) represents three distinct retained pins. The order records the three prescribed weights; it does not duplicate a retained set, since the supports are disjoint. Its total mass
\(W_a=\sum_K\nu_a(K)\) tends to \(\prod_r\int h_r>0\).

The full [AF v2 manuscript](aperture-four-source.md) and its [complete review](review-aperture-four-source.md) were read before adopting their results. For every such triple put
\[
 X_K=(\tau_{z_1},\tau_{z_2},\tau_{z_3})^{\mathsf T},\quad
 C_K=E X_KX_K^{\mathsf T},\quad
 q_K=(G(z_2,z_3),G(z_1,z_3),G(z_1,z_2))^{\mathsf T},
\]
\[
 d_K=C_K^{-1}q_K,\qquad
 H_K=\tau_{z_1}\tau_{z_2}\tau_{z_3}-d_K^{\mathsf T}X_K,
 \qquad v_K=E H_K^2=1-q_K^{\mathsf T}C_K^{-1}q_K>0.
 \tag{PF3}
\]
These are the original eight-mode weights, not a product reference law. The exact AF7 identity is
\[
 \|N_K[U_a]\|_2^2=\frac{\langle U_a,H_K\rangle^2}{v_K}.
 \tag{PF4}
\]
Here \(N_K\) subtracts the best linear predictor using these three spins from their actual conditional predictor.

For the uniform bound in Section 2 it is enough to assume the original two-point envelope
\[
 0\le G(x,y)\le C_0(1+|x-y|)^{-2\Delta}.
 \tag{PF5}
\]
H2 implies this envelope through the previously reviewed BS/AF interface. H2 itself is the unproved statement that every fixed compact smooth bulk covariance of the original field, with these fixed \(c,\Delta\), converges along all real meshes to the normalized Riesz covariance. It is never replaced by PF5 when the stronger statement is needed.

Section 3 additionally imports exactly LS36 and LS39–LS44 from the fully read [LS manuscript](linear-screening.md) and [complete LS review](review-linear-screening.md). Define
\[
 \mathcal B=\sigma(\tau_z:z\in P),\qquad
 \mathcal L=\overline{\operatorname{span}_{\mathbb R}\{\tau_z:z\in P\}}^{L^2(\mu)},
 \quad \Pi=P_{\mathcal L},
\]
\[
 M_a=E(U_a\mid\mathcal B),\quad L_a=\Pi U_a,\quad N_a=M_a-L_a.
 \tag{PF6}
\]
The letter \(L_a\) here denotes the predictor vector, not the squared predictor norm used in parts of the LS notation. The imported assertions under full H2 are
\[
 Z_a=ca^{2-\Delta}\sum_{z\in P}p_f(az)\tau_z,
 \qquad \|L_a-Z_a\|_2\longrightarrow0,
 \tag{PF7}
\]
where
\[
 p_f(z)=\int_0^\infty\!\int_{\mathbb R^2}
 f(t,w)\frac{1-\Delta}{\pi}
 \frac{t^{2-2\Delta}}{(t^2+|z-w|^2)^{2-\Delta}}\,dw\,dt\ge0,
 \tag{PF8}
\]
and
\[
 \|N_a\|_2^2\longrightarrow R_\Delta(f)>0.
 \tag{PF9}
\]
The function \(p_f\) is smooth, with decay \(O((1+|z|)^{-(4-2\Delta)})\). It defines an absolutely summable coefficient vector at each fixed mesh. All of PF7–PF9 retain the full real-mesh quantifier. No Gaussian bulk law is assumed in these statements or in the new results below.

## 2. A uniform bound for the actual three-pin family

Normalize the actual residual characters and define an analysis map by
\[
 e_{a,K}=a^{-3\Delta}\frac{H_K}{\sqrt{v_K}},\qquad
 (\mathcal A_a V)(K)=\langle V,e_{a,K}\rangle_{L^2(\mu)},
 \qquad V\in L^2(\mu).
 \tag{PF10}
\]
The target coefficient space is the real finite-dimensional \(L^2(\nu_a)\). The AF16 statistic is **exactly**
\[
 \mathfrak E_a=\|\mathcal A_aU_a\|_{L^2(\nu_a)}^2.
 \tag{PF11}
\]
Indeed, multiplying PF4 by \(a^{6-6\Delta}\prod_rh_r(az_r)\) gives the term \(\nu_a(K)|\mathcal A_aU_a(K)|^2\). No orthogonality between different triples is used.

### Theorem PF1: uniform Bessel bound

Under PF5, there is \(B_h<\infty\), independent of all sufficiently small real \(a\), such that
\[
 \boxed{\quad
 \|\mathcal A_aV\|_{L^2(\nu_a)}^2\le B_h\|V\|_2^2
 \quad\text{for every real }V\in L^2(\mu).
 \quad}
 \tag{PF12}
\]
Its adjoint is the deterministic weighted synthesis
\[
 \mathcal A_a^*t=\sum_{K\in\mathcal I_a}\nu_a(K)t(K)e_{a,K},
 \qquad
 \|\mathcal A_a^*t\|_2\le\sqrt{B_h}\|t\|_{L^2(\nu_a)}.
 \tag{PF13}
\]
The proof includes triples sharing one, two, or all three physical pins.

### 2.1 The original pairing inequality, including repetitions

For original zero-field ferromagnetic Ising spins,
\[
 0\le E\prod_{j=1}^{2m}\tau_{x_j}
 \le\sum_{\pi\in\mathcal P_2(2m)}\prod_{\{i,j\}\in\pi}G(x_i,x_j).
 \tag{PF14}
\]
Only \(m\le3\) is needed. This classical inequality is the dimension-independent left side of ADC (6.44); its short finite-current recovery is included to specify exactly the input.

For a finite free graph and an even set \(A\) of distinct marked vertices, consider currents with source sets \((A,\varnothing)\). The component containing a marked root \(x\) contains another marked vertex. Union bound over that vertex, followed by switching \(x,y\), gives
\[
 G_A\le\sum_{y\in A\setminus\{x\}}G(x,y)G_{A\setminus\{x,y\}}.
\]
The switching event is \(x\leftrightarrow y\) in the total current. On the switched side one current has source set \(\{x,y\}\), so this event is automatic. Induction gives PF14 for distinct labels. Repeated physical labels may first be paired with identical copies and canceled, using \(\tau_x^2=1\) and \(G(x,x)=1\). The resulting pairings form a subset of all pairings of the original occurrences, whose other terms are nonnegative. This proves the version with repetitions. Fixed-spin free exhaustion gives the original infinite-volume inequality; no infinite connectivity event is passed through a local weak limit.

### 2.2 The planar row estimate

Set
\[
 R_a(z,y)=a^{-2\Delta}G(z,y)
 \le C_0(a+|az-ay|)^{-2\Delta}.
 \tag{PF15}
\]
For fixed supports there are constants \(m,b,D<\infty\) such that
\[
 \max_r a^2\sum_yh_r(ay)\le m,\qquad
 \sup_{z\in\cup_rB_{a,r}}\max_s
 a^2\sum_yh_s(ay)R_a(z,y)\le b,
 \tag{PF16}
\]
and \(R_a(z_i,z_j)\le D\) whenever the two points belong to different prescribed blocks.

For completeness, the second bound follows by dyadic lattice annuli about \(z\). The innermost cell has contribution at most \(C a^{2-2\Delta}\). An annulus of physical radius \(r\ge a\) contributes at most \(Cr^{2-2\Delta}\), up to the fixed maximum radius of the compact supports. Summing the dyadic radii is bounded because \(2-2\Delta>0\). This estimate includes the term \(y=z\); it is not an off-diagonal-only bound. The first bound is a compact Riemann-sum bound and the last follows from the prescribed separation \(\delta\).

For small enough \(a\), \(\|C_K-I\|_\infty\le2Da^{2\Delta}\le1/2\). Consequently, uniformly in every retained triple,
\[
 |d_{K,i}|\le D_1a^{2\Delta},\qquad D_1=2D,
 \qquad v_K\ge\tfrac12.
 \tag{PF17}
\]
The last inequality follows, for example, from
\(q_K^{\mathsf T}C_K^{-1}q_K\le6D^2a^{4\Delta}\).

### 2.3 All terms of the Gram bound

Let \(K=(x_1,x_2,x_3)\), \(J=(y_1,y_2,y_3)\), and write \(\chi_K=\prod_i\tau_{x_i}\). Expand
\[
 \langle H_K,H_J\rangle
 =E\chi_K\chi_J-\sum_jd_{J,j}E\chi_K\tau_{y_j}
  -\sum_id_{K,i}E\tau_{x_i}\chi_J
  +\sum_{i,j}d_{K,i}d_{J,j}G(x_i,y_j).
 \tag{PF18}
\]
We bound the absolute value term by term; no sign of the coefficients \(d\) is assumed.

For the six-spin term, the fifteen pairings have either three cross-pairs between \(K\) and \(J\), or one cross-pair and one internal pair in each triple. There are six of the first kind and nine of the second. After division by \(a^{6\Delta}\), their row integrals against \(\nu_a(J)\) are bounded respectively by
\[
 6b^3,\qquad 9D^2bm^2.
 \tag{PF19}
\]
In the first case each of the three \(y\) variables is independently summed in one PF16 row estimate. In the second, both internal pairs are uniformly bounded by \(D\), the cross-pair uses one row bound \(b\), and the other two variables contribute masses at most \(m\).

For \(E\chi_K\tau_{y_j}\), each of the three four-spin pairings has one internal \(K\) pair and one cross-pair. Together with \(|d_{J,j}|\le D_1a^{2\Delta}\), all nine terms after normalization have row integral at most \(9D_1Dbm^2\). The other mixed term has the same bound: its internal pair lies in \(J\), where separation still gives \(D\). The linear-linear term contributes at most \(9D_1^2bm^2\). These estimates use the four- and six-spin occurrence pairing bounds, so a cross-pair with equal endpoints is retained correctly.

Finally \((v_Kv_J)^{-1/2}\le2\). Thus the actual Gram kernel satisfies
\[
 \sup_K\sum_J\nu_a(J)|\langle e_{a,K},e_{a,J}\rangle|
 \le 2\{6b^3+9(D+D_1)^2bm^2\}=:B_h.
 \tag{PF20}
\]
For any real coefficient vector \(t\), symmetry and \(2|t(K)t(J)|\le t(K)^2+t(J)^2\) give
\[
 \begin{split}
 \|\mathcal A_a^*t\|_2^2
 &\le\sum_{K,J}\nu_a(K)\nu_a(J)|t(K)t(J)|
          |\langle e_{a,K},e_{a,J}\rangle|\\
 &\le B_h\sum_K\nu_a(K)t(K)^2.
 \end{split}
\]
Duality proves PF12. This completes Theorem PF1. In particular, a small error in the original \(L^2(\mu)\) norm remains small after the entire normalized growing family is observed. A pointwise Cauchy–Schwarz bound alone would instead incur the divergent factor \(a^{-6\Delta}\).

## 3. A quantitative original-model decomposition with the linear contribution retained

Because every \(e_{a,K}\) is plane-measurable, conditional projection gives
\[
 \mathcal A_aU_a=\mathcal A_aM_a
              =\mathcal A_aN_a+\mathcal A_aL_a.
 \tag{PF21}
\]
This is exact at every mesh. The equality \(E(H_K\tau_{z_i})=0\) holds for \(i=1,2,3\); it supplies no identity \(E(H_K\tau_y)=0\) for an arbitrary other plane point \(y\). In particular, deleting the last term of PF21 is not a consequence of AF's three-pin orthogonalization.

To express genuine full-plane nonlinear observations, let \(Q=I-\Pi\) on the plane-measurable Hilbert space. Then
\[
 (\mathcal A_aN_a)(K)
 =\langle U_a,Qe_{a,K}\rangle
 =\frac{a^{-3\Delta}}{\sqrt{v_K}}
      \kappa_\mu(N_a,\tau_{z_1},\tau_{z_2},\tau_{z_3}).
 \tag{PF22}
\]
The last equality uses \(E(N_a\tau_z)=0\) for every plane spin. The family \(Qe_{a,K}\) also satisfies PF12, since \(Q\) is a contraction. Its squared observations are generally different from AF16.

### Theorem PF2: simultaneous replacement by the explicit trace decoder

Assume full H2 and keep the source and weights PF1–PF2 fixed. Put
\[
 n_a=\mathcal A_aN_a,\qquad z_a=\mathcal A_aZ_a,
 \quad r_a=\|L_a-Z_a\|_2,\qquad \eta_a=\sqrt{B_h}\,r_a\longrightarrow0.
 \tag{PF23}
\]
Then
\[
 \boxed{\quad
 \|\mathcal A_aU_a-n_a-z_a\|_{L^2(\nu_a)}\le\eta_a,
 \qquad
 \left|\sqrt{\mathfrak E_a}-\|n_a+z_a\|_{L^2(\nu_a)}\right|
       \le\eta_a.
 \quad}
 \tag{PF24}
\]
In particular,
\[
 \mathfrak E_a=\|n_a+z_a\|_{L^2(\nu_a)}^2+o(1),\qquad
 \|n_a\|_{L^2(\nu_a)}^2\le B_h\|N_a\|_2^2.
 \tag{PF25}
\]

**Proof.** Subtract \(\mathcal A_aN_a+\mathcal A_aZ_a\) from PF21 and use PF12 and the imported LS36. This gives the first inequality. The reverse triangle inequality gives the second. The relevant norms are uniformly bounded: \(\|U_a\|_2\) is bounded by H2, \(\|N_a\|_2\le\|U_a\|_2\), and PF7 bounds \(\|Z_a\|_2\). This proves the squared version. No supremum over observation coefficients is moved through a limit without the bound PF12. \(\square\)

### 3.1 The decoder contribution is an original trace four-source density

Define two raw, original zero-field densities on the same separated triples:
\[
 k_a^{\rm bulk}(K)=-a^{-3\Delta}
      \kappa_\mu(U_a,\tau_{z_1},\tau_{z_2},\tau_{z_3}),
\]
\[
 k_a^{\rm trace}(K)=-a^{-3\Delta}
      \kappa_\mu(Z_a,\tau_{z_1},\tau_{z_2},\tau_{z_3}).
 \tag{PF26}
\]
Both are nonnegative, and both have a uniform finite upper bound. The first assertion for the bulk density and its bound are AF12–AF13. Here is the additional verification for \(Z_a\), including its source weights and its possible contacts with retained pins.

By PF8 and \(4-2\Delta>2\), for \(z\) in the fixed union of pin supports,
\[
 \begin{split}
 E(Z_a\tau_z)
 &=ca^{2-\Delta}\sum_y p_f(ay)G(y,z)\\
 &=ca^\Delta\left[a^2\sum_y p_f(ay)R_a(y,z)\right]
 \le C_fa^\Delta.
 \end{split}
 \tag{PF27}
\]
On a fixed compact region the bracket is bounded by the same integrable planar row estimate. Outside a sufficiently large compact region, the product of the decoder tail and the covariance kernel is at most \(C(1+|ay|)^{-4}\), whose discrete integral is uniformly finite. In particular the single term \(y=z\) is present and harmless.

The finite-current formula AF20, first applied to finite nonnegative truncations of the decoder coefficients and then passed through their absolutely summable limit at fixed \(a\), gives
\[
 0\le-\kappa_\mu(Z_a,\tau_{z_1},\tau_{z_2},\tau_{z_3})
 \le 2G(z_2,z_3)E(Z_a\tau_{z_1})\le C_fa^{3\Delta}.
 \tag{PF28}
\]
This uses the original \(Z_a\), not a Gaussian replacement or a posterior cumulant. All repeated source occurrences in the sum are allowed by AF20.

For either \(V_a=U_a\) or \(V_a=Z_a\), the same exact AF7 algebra applies. In the decoder case one can first truncate the absolutely summable source. Its pin covariance vector has norm \(O(a^\Delta)\) by PF27. Thus the difference between \(\langle V_a,H_K\rangle\) and its raw fourth cumulant is uniformly \(O(a^{5\Delta})\), and \(v_K=1+O(a^{4\Delta})\). It follows that
\[
 \mathcal A_aU_a=-k_a^{\rm bulk}+O_{\ell^\infty(\mathcal I_a)}(a^{2\Delta}),
 \qquad
 z_a=-k_a^{\rm trace}+O_{\ell^\infty(\mathcal I_a)}(a^{2\Delta}).
 \tag{PF29}
\]
Combining PF24 and PF29 gives the more explicit original-model identity
\[
 \boxed{\quad
 \left\|n_a-\big(k_a^{\rm trace}-k_a^{\rm bulk}\big)\right\|_{L^2(\nu_a)}
 \le\eta_a+C_fa^{2\Delta}\longrightarrow0.
 \quad}
 \tag{PF30}
\]
The spatial mass \(W_a=O(1)\) is absorbed in the constant; no factor counting the \(O(a^{-6})\) triples is lost.

For comparison with the fixed trace sources
\(T_{a,r}=ca^{2-\Delta}\sum_zh_r(az)\tau_z\), exact multilinearity gives
\[
 -\kappa(U_a,T_{a,1},T_{a,2},T_{a,3})
       =c^3\sum_K\nu_a(K)k_a^{\rm bulk}(K),
\]
\[
 -\kappa(Z_a,T_{a,1},T_{a,2},T_{a,3})
       =c^3\sum_K\nu_a(K)k_a^{\rm trace}(K).
 \tag{PF31}
\]
These formulas preserve every factor of \(c\), every power of \(a\), and the original nonnegative source weights. PF30 shows that the globally nonlinear channel vector is asymptotically the **difference** of two original four-source densities, although each of those densities is separately nonnegative. Its sign is not determined by that fact.

## 4. A sufficient original-model reconstruction mechanism

The previous section pays an upper bound and a replacement, not a lower bound. The following consequences isolate a quantitative mechanism that would actually suffice, without hiding the linear contribution.

Let \(\operatorname{proj}_{z_a}\) be the orthogonal projection in \(L^2(\nu_a)\) onto \(\operatorname{span}\{z_a\}\), with the zero projection when \(z_a=0\), and set
\[
 D_a=\|(I-\operatorname{proj}_{z_a})n_a\|_{L^2(\nu_a)}.
 \tag{PF32}
\]
Projection of PF24 onto the perpendicular complement of \(z_a\) gives the rigorous inequality
\[
 \boxed{\qquad \mathfrak E_a\ge(D_a-\eta_a)_+^2.\qquad}
 \tag{PF33}
\]
In particular, a positive full-real-mesh lower limit of \(D_a\) would prove the positive lower limit required by AF16. No such lower limit is established here. The norm of \(N_a\) in PF9 gives only an upper bound for \(\|n_a\|\) through PF12; it gives no lower bound for PF32.

A formulation as an actual reconstruction statement is sometimes more useful. Let \(t_a(K)\) be deterministic real coefficients, chosen without looking at the sampled spins, such that for all small meshes
\[
 \|t_a\|_{L^2(\nu_a)}\le L<\infty,\qquad
 \langle t_a,z_a\rangle_{L^2(\nu_a)}=0,
 \quad
 \|\mathcal A_a^*t_a-N_a\|_2\le\epsilon_a.
 \tag{PF34}
\]
Here the synthesis in PF13 uses the same three separated supports and the same actual eight-mode weights. There is no independent fair-spin expansion in PF34. Then
\[
 \boxed{\quad
 \mathfrak E_a\ge
 \frac{\big(\|N_a\|_2^2-\|N_a\|_2\epsilon_a-L\eta_a\big)_+^2}{L^2}
 \quad(L>0).
 \quad}
 \tag{PF35}
\]
Indeed,
\[
 \begin{split}
 L\sqrt{\mathfrak E_a}
 &\ge\langle t_a,\mathcal A_aU_a\rangle\\
 &\ge\langle\mathcal A_a^*t_a,N_a\rangle-L\eta_a\\
 &\ge\|N_a\|_2^2-\|N_a\|_2\epsilon_a-L\eta_a.
 \end{split}
\]
Taking the positive part proves the assertion. Thus, if PF34 could be proved with
\(\limsup\epsilon_a<\sqrt{R_\Delta(f)}\), the original AF16 statistic would have a positive lower limit. This criterion makes two unpaid tasks explicit: reconstruction from separated cubic observations at bounded coefficient cost, and control of the contribution of the trace decoder. It is not an assertion that either task follows from H2.

## 5. What cannot be a general lower-frame theorem

### 5.1 Failure on the entire original nonlinear boundary space

Even for the actual original Ising state, at each fixed mesh the finite family in PF10 cannot have a positive lower-frame bound on the entire nonlinear boundary Hilbert space
\[
 \mathcal H_{\rm nl}=
 \{F\in L^2(\mathcal B):F\text{ odd under global flip},\ F\perp\mathcal L\}.
 \tag{PF36}
\]
Here is a direct proof which also verifies that this space has arbitrarily large finite-dimensional subspaces; it does not infer that merely from formal character counting under a product measure.

Let \(B\subset P\) have \(m\) spins. The original finite-energy bound gives a constant
\(\varepsilon=(1+e^{12\beta_c})^{-1}>0\) such that, almost surely,
\[
 \mu(\tau_B=\eta\mid\tau_{P\setminus B})\ge\varepsilon^m
 \qquad\text{for every }\eta\in\{\pm1\}^B.
 \tag{PF37}
\]
One obtains this by sequential conditioning and the single-spin DLR bound; conditioning on fewer outside spins preserves the same lower bound by the tower property.

Let \(V_B\) be the vector space of odd Boolean polynomials on \(B\) containing only monomials of degree at least three. Its dimension is \(2^{m-1}-m\). For \(F\in V_B\) and any finite plane linear combination \(\ell\), conditioning on the plane outside \(B\) and using PF37 gives
\[
 E(F-\ell)^2\ge(2\varepsilon)^m E_{\rm unif}F^2.
 \tag{PF38}
\]
Indeed, conditional on the outside, \(\ell\) is an affine function of the \(B\)-spins, and the uniform Boolean norm of its difference from \(F\) is at least the uniform norm of \(F\), by ordinary character orthogonality. The uniform measure is used only for this deterministic lower bound, not as the original pin law. Passing to the closed linear span shows
\(\|QF\|_2^2\ge(2\varepsilon)^m E_{\rm unif}F^2\). Thus \(Q\) is injective on \(V_B\), and \(QV_B\subset\mathcal H_{\rm nl}\) has that same dimension.

Choose \(m\) with \(2^{m-1}-m>|\mathcal I_a|\). Since \(\mathcal A_a\) has only \(|\mathcal I_a|\) coordinates, its restriction to \(QV_B\) has a nonzero kernel vector. After normalization, this gives
\[
 F_a\in\mathcal H_{\rm nl},\quad \|F_a\|_2=1,
 \qquad \mathcal A_aF_a=0.
 \tag{PF39}
\]
This is a counterexample to a general frame theorem in the **actual original probability space**, with the actual finite-energy weights. It is not a counterexample for \(N_a[U_a(f)]\): the constructed \(F_a\) need not be the predictor of a positive bulk linear source, and it depends on the mesh. That distinction is essential.

### 5.2 An original positive-source obstruction to geometry-independent coercivity

There is also a failure statement retaining exactly the original positive bulk source normalization, the critical state, the prescribed three separated probe blocks, and all-real-mesh limits.

Fix \(f\) as in PF1 and a unit tangential vector \(e\). For fixed \(R\), put
\[
 f_R(t,z)=f(t,z-Re).
 \tag{PF40}
\]
The plane tests \(h_1,h_2,h_3\) stay fixed. For every sufficiently large \(R\), the tangential distance from the translated bulk support to all probe supports is at least a constant times \(R\). The source remains at the same strictly positive distance from the plane.

### Theorem PF3: tangential translation estimate

Under PF5 there exist \(C,R_0,a_0>0\), independent of \(R\ge R_0\) and \(0<a\le a_0\), such that
\[
 \mathfrak E_a[f_R;h_1,h_2,h_3]\le C R^{-4\Delta}.
 \tag{PF41}
\]
Under full H2, for **each fixed** \(R\), the imported LS result also gives
\[
 \|N_a[f_R]\|_2^2\longrightarrow R_\Delta(f_R)=R_\Delta(f)>0.
 \tag{PF42}
\]
Consequently
\[
 \lim_{R\to\infty}\limsup_{a\downarrow0}
 \frac{\mathfrak E_a[f_R;h_1,h_2,h_3]}{\|N_a[f_R]\|_2^2}=0.
 \tag{PF43}
\]

**Proof.** The absolute coefficient sum of the sampled translated source is at most \(C_fa^{-\Delta}\), uniformly in translations and in \(a\le1\). The source-to-pin distance and PF5 give, uniformly in the retained triple,
\[
 \|E(X_KU_a(f_R))\|_1\le C_f a^\Delta R^{-2\Delta}.
\]
AF20 and the separation of the other two pins imply
\[
 |\kappa(U_a(f_R),\tau_{z_1},\tau_{z_2},\tau_{z_3})|
       \le C_fa^{3\Delta}R^{-2\Delta}.
\]
The exact local linear-screening correction AF7 is at most
\(C_fa^{5\Delta}R^{-2\Delta}\), and \(v_K\ge1/2\). Hence
\[
 \|N_K[U_a(f_R)]\|_2^2\le C_fa^{6\Delta}R^{-4\Delta}.
\]
Multiplication by the AF16 weights gives
\(\mathfrak E_a\le C_fW_aR^{-4\Delta}\), which is PF41. The constants depend on the untranslated source shape, the fixed probe supports and weights, the envelope and \(\Delta,c\), but not on \(R\).

For every fixed translation \(R\), LS39–LS44 apply to the fixed test \(f_R\). The reflected covariance and the full linear prediction energy are invariant under simultaneous continuum tangential translation of the source: in the LS44 representation, translation multiplies \(H_f(q,r)\) by the unit phase \(e^{-iRq\cdot e}\). Thus \(R_\Delta(f_R)=R_\Delta(f)>0\). This proves PF42 and then PF43. The order is fixed \(R\), full real-mesh limit, then \(R\to\infty\). No lower estimate for \(\|N_a[f_{R(a)}]\|\) with a moving translation is asserted. \(\square\)

PF43 rules out a positive coercivity constant uniform over the relative location of the positive bulk source and the fixed probe blocks. It does **not** rule out a positive bound depending on that relative geometry, nor a positive lower limit for each fixed admissible source and probe family. It does not refute H2 or the original target.

## 6. An auxiliary ferromagnetic check with a positive linear bulk source

The finite-dimensional obstruction in Section 5.1 allows arbitrary nonlinear vectors. The following separate example shows that mere ferromagnetism, finite energy, reflection positivity, and a positive linear upper source do not supply a general separated-block lower bound either. Its graph and its missing original hypotheses are stated explicitly.

Take three independent copies, indexed by \(r=1,2,3\), of the abstract graph \(K_{2,3}\). Copy \(r\) has three observed pins \(X_{r,1},X_{r,2},X_{r,3}\), one upper spin \(S_r\), and its reflected lower spin \(S'_r\). Its only six edges join each \(S_r,S'_r\) to each of the three pins, all with ferromagnetic coupling \(J>0\). Let
\[
 U=S_1+S_2+S_3,
 \qquad P_{\rm aux}=\{X_{r,i}:1\le r,i\le3\}.
 \tag{PF44}
\]
The upper source has three positive unit coefficients. Reflection fixes every observed pin and swaps \(S_r,S'_r\). The upper and lower spins are conditionally independent given the pins, so the model is reflection positive across this prescribed cut by
\(E(F\theta F)=E[E(F\mid P_{\rm aux})^2]\ge0\). It has zero field, global spin-flip symmetry, ferromagnetic pair interactions, and full support.

For one copy, with \(T=X_1+X_2+X_3\), the pin law and conditional magnetization are exactly
\[
 \mu_J(X=\eta)\ \propto\ \cosh^2(JT),\qquad
 M(X)=E(S\mid X)=\tanh(JT)=\alpha T+\gamma X_1X_2X_3,
\]
\[
 \gamma=\frac{\tanh(3J)-3\tanh J}{4}
       =-\frac{2(\tanh J)^3}{1+3(\tanh J)^2}<0.
 \tag{PF45}
\]
The common pin correlation is
\[
 \rho=
 \frac{\cosh^2(3J)-\cosh^2J}{\cosh^2(3J)+3\cosh^2J}\in(0,1).
\]
The actual weighted residual character and its norm are
\[
 H=X_1X_2X_3-\frac{\rho}{1+2\rho}T,
 \qquad v=1-\frac{3\rho^2}{1+2\rho}
         =\frac{(1-\rho)(1+3\rho)}{1+2\rho}>0.
 \tag{PF46}
\]
The full-plane nonlinear predictor for one copy is \(\gamma H\). Independence of copies therefore gives
\[
 \|N_{P_{\rm aux}}[U]\|_2^2=3\gamma^2v>0.
 \tag{PF47}
\]
But for every retained triple containing one pin from each of the three different blocks, independence and two-state flip symmetry imply
\[
 E(U\mid X_{1,i},X_{2,j},X_{3,k})
    =gX_{1,i}+gX_{2,j}+gX_{3,k}
\]
with the corresponding one-pin correlation \(g\). Hence **every** such three-pin nonlinear energy is zero. Any nonnegative spatial weights on these 27 cross-block triples give zero average, while PF47 is positive. All nonlinear energy is visible within blocks and invisible to these cross-block channels.

The example has a connected uniform-coupling extension. Join \(X_{1,1}\) to \(X_{2,1}\) by a path of length \(L\), and \(X_{2,2}\) to \(X_{3,1}\) by a second disjoint path of length \(L\). Put every internal path spin in the observed cut; keep every present edge coupling equal to the same \(J\). This is a connected abstract graph of maximum degree three. Its single-spin finite-energy constant can be chosen uniformly in \(L\), for example \((1+e^{6J})^{-1}\). Reflection still fixes all path spins, and the same conditional-independence proof gives reflection positivity.

Summing an Ising path with fixed endpoints gives a constant times
\(1+(\tanh J)^L X Y\). Thus the law of the nine original core pins is the product law just analyzed, multiplied and normalized by two factors of this form. It differs uniformly in relative density from the product law by \(O((\tanh J)^L)\).

There is no extra full-plane linear-prediction effect hidden in the added path pins. Given the nine core pins, the conditional mean of an internal path spin depends only on its two endpoints and is odd under their simultaneous flip; every such two-bit odd function is a linear combination of those endpoints. The residual after projection of \(M\) onto the nine core spins is therefore also orthogonal to every internal path spin. Consequently the full-plane nonlinear norm is determined by the finite core covariance projection and converges to PF47.

All finite core mode weights remain bounded away from zero. Conditional means and covariance inverses for the 27 retained cross-block triples are analytic functions of \(\varepsilon_L=(\tanh J)^L\) near zero. Their nonlinear parts vanish at \(\varepsilon_L=0\), so uniformly over those triples
\[
 \|N_K[U]\|_2^2=O((\tanh J)^{2L}),\qquad
 \|N_{P_{\rm aux}}[U]\|_2^2\longrightarrow3\gamma^2v>0.
 \tag{PF48}
\]
This rules out a graph-uniform positive lower coefficient even in connected zero-field ferromagnetic graphs with a common strictly positive edge coupling, a uniform finite-energy bound, an exact reflection cut, and a positive linear upper source.

**Boundary of the example.** Its actual geometry is the specified three \(K_{2,3}\) cells joined by two paths. It is not the complete nearest-neighbor graph on \(\mathbb Z^3\), is not translation invariant, and has no claimed critical Riesz H2 limit. PF44 is a fixed three-spin positive source, not the original fixed smooth source at positive physical distance with normalization \(ca^{3-\Delta}\). Thus PF47–PF48 do not refute any assertion about the exact critical target or a source- and geometry-specific AF16 lower bound. They isolate the need for quantitative spatial propagation of nonlinear prediction, beyond the listed general ferromagnetic and reflection properties.

## 7. What has and has not been transferred

The correspondence with frame/observability language is exact: the observed vectors are PF10 in the actual original weighted Hilbert space; the sampling measure is PF2; the natural normalization is the factor \(a^{-3\Delta}\); and the resulting observation energy is precisely AF16. Six-spin pairing plus the two-dimensional integrability threshold \(\Delta<1\) pays a uniform **upper** frame bound. The new use of that bound is PF24/PF30: it transfers the complete-plane LS decoder approximation into a family with \(O(a^{-6})\) microscopic channels.

The following tempting inferences fail or remain unpaid.

1. A local three-pin residual is not automatically a globally linear-orthogonal observable. PF21 retains its full-plane linear contribution, and PF24 identifies that contribution through the original trace decoder.
2. Positivity of \(\|N_a\|_2^2\) is not a lower bound for \(\|\mathcal A_aN_a\|^2\). PF39 gives exact null vectors on the whole original nonlinear Hilbert space. The actual bulk predictor family would need additional structure.
3. A lower constant cannot be uniform over arbitrary relative source/probe displacement. PF41–PF43 prove this with the original model, exact positive source weights, fixed separated probes, and the required order of limits. They leave geometry-dependent estimates open.
4. Positive linear sources plus general ferromagnetic/reflection properties still permit block-localized nonlinear information. The auxiliary example verifies that mechanism, while explicitly failing the critical lattice and scaling hypotheses.
5. PF33–PF35 are useful sufficient original-model estimates, not newly proved positivity. A bounded-cost approximation of \(N_a\) by the specified separated cubic synthesis, with its decoder contribution removed, remains a concrete target.

The extra branch G means convergence of every fixed finite real Schwartz bulk vector to a centered Gaussian law with the H2 covariance. It is not assumed here, not a consequence of H2, and not disproved. The previously reviewed BS4-plus-AF17 implication H2+G \(\Rightarrow\mathfrak E_a\to0\) remains in force. This manuscript does not repeat that implication as new progress, does not prove a positive original \(\liminf\mathfrak E_a\), and does not construct the full scaling field. The fixed pure-power normalization, all-real-mesh law and Schwartz moment requirements, non-Gaussianity, complete OS/clustering, smooth separated kernels, and full finite-image Möbius/SCT covariance all retain their original scope and remain open.

## 8. Formation, exact reading scope, and source provenance

The initial connection was weighted Boolean harmonic analysis and observability, formed before reading LS or PK. The author first fully read the local guide, unit entry and both input files, then the complete AF proof and review. Initial feedback to root identified both the local/global linear distinction and a proposed ferromagnetic failure test before expanding the proof. The uniform Gram bound and the growing-channel replacement were then formed in this branch. Root supplied task/scope guidance and asked that the leakage term and original-model quantifiers remain explicit; root supplied no step of these proofs. No weak-observation result from another batch014 branch is adopted here.

Actual repository reads and adoption boundaries are:

| Object | Actual read scope | Use |
| --- | --- | --- |
| local `AGENTS.md` | complete, 31 LF | repository guide; `AGENTS2.md` was not opened |
| own `ENTRY.md` | complete, 67 LF | unchanged exploration goal and authority |
| own `input/problem.md`, `input/README.md` | complete, 18 and 19 LF | complete original target and source boundary |
| `work/aperture-four-source.md` | complete, 562 LF, by ranges 1–280 and 281–562 | actual pin Gram law, exact AF7 screening, AF12–AF13 envelope estimates, AF16 normalization, AF20 finite-current formula |
| `work/review-aperture-four-source.md` | complete, 352 LF; after combined-output truncation, full re-read plus explicit 154–205 supplement | checked adopted scope, all AF proofs and source/failure distinctions; no new ancestor review vote |
| `work/linear-screening.md` | complete, 483 LF, by ranges 1–246 and 247–483 | exact LS36 decoder approximation and LS39–LS44 strict full-plane nonlinear energy under full H2 |
| `work/review-linear-screening.md` | complete, 325 LF | complete adopted LS proof/review and its inherited scope; no fresh audit of all LS ancestors |
| `work/boundary-screening.md` | keyword locations, then LF278–325 only | comparison with the short pairing recovery; no claim of complete fresh BS reading or a new BS theorem review |
| PK files | not read or adopted | not needed for this proof |

An initial command addressed `input/problem.md` and `input/README.md` at repository root and returned file-not-found for those two paths. The correct own-unit input files were immediately read in full; no missing document was counted as read. The first combined AF/read output exceeded its output allowance; the missing proof portion and full review were fetched again, with a separate supplement for the review's middle segment. Keyword search outputs were used only for location.

The nontrivial inherited inputs are the **read complete proofs and their existing reviews**, not status-only summaries. Their byte identities at adoption were:

| File | Bytes | LF | SHA256 | Ordinary blob SHA1 |
| --- | ---: | ---: | --- | --- |
| `work/aperture-four-source.md` | 33454 | 562 | `3e1be65dc6acc609bc10bf390eb23d3f30021eff47010ab1b9e4cfcd94ce16d2` | `68b3d2b25ca79d05ca621799108ea1ebcde2562a` |
| `work/review-aperture-four-source.md` | 29901 | 352 | `a3f9e55c682605d23f50614de0357170d2c3e6962529f3fe8869886fbb0467c2` | `686cda4f3811d3c9ab79c10855bbc93c0e49050a` |
| `work/linear-screening.md` | 26713 | 483 | `9aa370fcbf174892058b41223413fcf587b4ffeffb76ef80769e2ac2efd562c5` | `9dbe56fbf0fde5fbff8b3551bb11c09a4d7d6f53` |
| `work/review-linear-screening.md` | 19940 | 325 | `5c497a86ebe5909e8f027897d638d3b5b0f834e09ea7b5203e7441649b174eca` | `4a8fdb22872e26d593208c3f983fbf2d0e1bc1c4` |

**Primary literature actually accessed.** M. Aizenman and H. Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), *Marginal triviality of the scaling limits of critical 4D Ising and \(\phi^4_4\) models*. Opened the original HTML and located Section 6.3, especially renderer LF1215–1219 and equation (6.44). Only its dimension-independent Gaussian pairing upper bound is used; Section 2.1 supplies the finite-current proof needed here. No four-dimensional triviality estimate, logarithmic rate, or critical exponent is transferred. General switching and pairing are classical; this manuscript claims no priority for them. No external Boolean/frame theorem is imported: PF12–PF13 are proved directly from their finite Gram matrix.

**Execution.** New mathematical programs: 0. Numerical experiments: 0. Old checker reruns: 0. Simulations: 0. One metadata-only Python invocation used `uv run --no-project --python "$CODEX_PRIMARY_RUNTIME_PYTHON" python` to compute bytes, LF/CR and hashes of read inputs; it did not run a mathematical check. All files listed in the table have zero CR. The author writes only `work/pin-frame.md` and its own `msg/pin-frame.md`; other files and units remain read-only. No Git or Forum mutation is performed.
