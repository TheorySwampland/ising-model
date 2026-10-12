# All deletion-matrix moments under the original current and Gram laws

**Author manuscript DHT-author-v1; zero independent mathematical votes at author freeze.**
**Unit:** Ising 3.3.9. **Date:** 2026-10-12 UTC.
**Sole new mathematical author:** /root/source_split_review.

The unresolved target motivating this note is a dimension-independent positive linear exponential moment for the mass of the original source-plus-vacuum current component. This note does not prove that target. It gives a different positive result for the actual deletion covariance: all joint integer moments of its squared Hilbert--Schmidt norm, together with the component mass, under the original current and original initial Gram laws. In particular it obtains a fixed positive exponential moment of the cube root of that squared norm. The original Gram weight is paid before the full tensor normalization is divided out.

The all-order signed deletion derivatives and the two response bounds are adopted from the closed AM59/OM/PG chain of Ising 3.3.5. Their mathematical authors retain the complete credit stated in Section 9. The new step is an explicit retained polynomial obtained from the quadratic part of each component response, followed by its original-law moment and tail consequences. Neither the old all-mass results nor the old low-order deletion fees are claimed anew.

## 1. Original finite contract and variables

Let a finite loopless pair graph carry a zero-field free Ising ferromagnet with finite couplings \(J_{uv}\ge0\). All missing pairs have coupling zero. Keep the complete original source and rates:
\[
 X=\sum_xw_x\sigma_x,\quad w_x\ge0,\quad
 G_{ij}=E_0\sigma_i\sigma_j,\quad F=Gw,\quad
 q_i\ge0,\quad q_iF_i\le w_i,\quad
 \rho=\|\sqrt{D_q}G\sqrt{D_q}\|_{\rm op}\le1 .
 \tag{DHT1}
\]
Here \(D_q=\operatorname{diag}(q_i)\). All coefficients are finite. No observation coordinate, source coefficient, root factor or normalization is rescaled. The full-space norm in DHT1 includes any source-free blocks.

For a physical root \(k\) with \(F_k>0\), choose a source endpoint \(x\) with probability \(w_xG_{xk}/F_k\). Given a positive channel, sample the two independent integer currents with source sets \(\{x\}\triangle\{k\}\) and \(\varnothing\), each with its usual weight \(\prod_eJ_e^{n_e}/n_e!\) and its own source partition normalization. Keep the entire component \(C\) of the marked root in their positive union. This is the original \(Q_k\). If \(x=k\), the source set is empty but the root remains marked. Every positive even-current edge is retained. Channels with zero numerator are handled by the unnormalized current identity and have zero probability. No \(q_k>0\) assumption is imposed for this law.

For a supported component, the complement law is the zero-field Ising model on the induced graph \(\Lambda\setminus C\). Use weighted spins \(s_i=\sqrt{q_i}\sigma_i\), extend their complement versions by zero on \(C\), and define
\[
 \begin{gathered}
 A=\sqrt{D_q}G\sqrt{D_q},\qquad
 \bar A_C=\operatorname{Cov}_{\Lambda\setminus C,0}(\widetilde s),\\
 B_C=A-\bar A_C,\quad
 M_C=\operatorname{tr}B_C=\sum_{i\in C}q_i,\quad
 \tau_C=\operatorname{tr}(B_C^2)=\|B_C\|_{\rm HS}^2 .
 \end{gathered}
 \tag{DHT2}
\]
The usual two-point deletion comparison gives \(B_C\ge0\) entrywise. It is real symmetric, but no positive-semidefinite deletion order is assumed. All ordered matrix indices, including the diagonal, occur in \(\tau_C\).

Let \(I_*=\{i:q_iF_i>0\}\), \(s_i=\sqrt{q_i}\sigma_i\), and \(f_i=\sqrt{q_i}F_i\) on \(I_*\). A root with \(F_k>0\) lies in a positive-coupling component containing a source. Its current component cannot reach a source-free block. Such a block is unchanged by deletion, so every row of \(B_C\) there is zero. Zero-rate rows also vanish. Thus restricting weighted tensor indices to \(I_*\) does not change \(M_C\), \(\tau_C\), or the original experiment. It does not discard the original rates on other blocks.

For the initial Gram law, retain the old source tensor and full norm
\[
 P_{kij}=-\kappa_4(X,s_k,s_i,s_j)
       =2f_kE_{Q_k}(B_C)_{ij},\qquad
 T_0=\sum_{k,i,j\in I_*}P_{kij}^2 .
\]
When \(T_0>0\), define exactly
\[
 g(C,D)=\langle B_C,B_D\rangle_{\rm HS},\qquad
 \Pi_0(k,C,D)=\frac{4f_k^2}{T_0}Q_k(C)Q_k(D)g(C,D).
 \tag{DHT3}
\]
There is one \(g\), not \(g^2\), and the denominator is the full original \(T_0\). Both components contain their common active root; all repeated endpoint channels and all diagonal contributions remain. No assertion below identifies this law with \(Q_k\), changes the root distribution, or claims a bound under every fixed-root Gram conditional law. If \(T_0=0\), no normalized \(\Pi_0\) is formed; the current statements and unnormalized tensor inequalities still apply.

## 2. Statements and explicit constants

Use the already fixed scalar sequence
\[
 d_m=(-1)^m(\operatorname{sech}^4)^{(2m)}(0)
     =(\sec^4)^{(2m)}(0)>0,\qquad D_m=2^{-m}d_m .
 \tag{DHT4}
\]
In particular \(D_0=1\), and the first terms are \(1,2,14,188,4016\). For \(N\ge1\), put
\[
 \theta_{N,k}=\frac{[(GD_q)^NF]_k}{F_k}\le1,\qquad
 \mathcal P_N(M,\tau)=
 \sum_{\substack{a,b\ge0\\a+2b=N}}
       \frac{a+b}{a!\,b!}M^a\tau^b .
 \tag{DHT5}
\]
The inequality for \(\theta\) follows by iterating \(D_qF\le w\) through the entrywise nonnegative \(G\). No new root denominator is introduced.

**Current-law joint budget.** For every physical \(F_k>0\) root and integer \(N\ge1\),
\[
 \boxed{\quad
 E_{Q_k}\mathcal P_N(M_C,\tau_C)
 \le \frac{d_{N-1}}{2^{N-1}(N-1)!}\theta_{N,k}.
 \quad}
 \tag{DHT6}
\]
In particular every pair of nonnegative integers \(a,b\) with \(a+b\ge1\) satisfies
\[
 E_{Q_k}M_C^a\tau_C^b
 \le \frac{a!\,b!\,d_{a+2b-1}}
 {(a+b)2^{a+2b-1}(a+2b-1)!}\theta_{a+2b,k}.
 \tag{DHT7}
\]
The simultaneous sum DHT6 is stronger than merely listing its individual terms.

**Original-Gram joint budget.** Put \(A_{0,0}=1\), and, for \(a+b\ge1\), set
\[
 A_{a,b}=\frac{a!\,b!}{(a+b)(a+2b-1)!}D_{a+2b}.
\]
For all nonnegative integers \(a,b,c,d\),
\[
 \boxed{\quad
 E_{\Pi_0}
  [M_C^a\tau_C^bM_D^c\tau_D^d]
 \le A_{a,b}A_{c,d}.
 \quad}
 \tag{DHT8}
\]
This uses the unchanged original joint law in DHT3. A stronger simultaneous tensor version is proved below.

For integers \(p\ge1\) and \(q\ge0\), DHT7--8 give
\[
 E_{Q_k}\tau_C^p\le
 T_p:=\frac{(p-1)!\,d_{2p-1}}{2^{2p-1}(2p-1)!},\qquad
 E_{\Pi_0}\tau_C^p\tau_D^q\le A_pA_q,\qquad
 A_p:=\frac{(p-1)!}{(2p-1)!}D_{2p},
 \tag{DHT9}
\]
where the Gram formula includes \(p,q\ge0\) by defining \(A_0=1\). These are all-order, dimension-independent estimates. No assertion of sharp constants is made.

To state an explicit positive tail parameter, define
\[
 K=2\sec^4(1),\quad
 \eta_*=(4/3)^{1/3},\quad
 s_\eta=3\eta^3/4,\quad
 F_*(\eta)=1+K\,\frac{s_\eta}{1-s_\eta}
 \qquad(0\le\eta<\eta_*).
\]
Then
\[
 \boxed{\quad
 E_{Q_k}e^{\eta\tau_C^{1/3}}\le5F_*(\eta),\qquad
 E_{\Pi_0}e^{\eta\tau_C^{1/3}+\zeta\tau_D^{1/3}}
       \le25F_*(\eta)F_*(\zeta)
 \quad(0\le\eta,\zeta<\eta_*).
 \quad}
 \tag{DHT10}
\]
In particular \(\eta=\zeta=1\) is admissible and \(F_*(1)=1+6\sec^4(1)\). The exponential is in \(\tau^{1/3}=\|B\|_{\rm HS}^{2/3}\). It is not a linear exponential in \(M\) or \(\tau\).

## 3. Exactly adopted response estimates

Use physical fields \(h_i=\sqrt{q_i}z_i\) on the weighted coordinates. Write
\[
 R_C(z)=
 \frac{Z_{\Lambda\setminus C}(h)/Z_{\Lambda\setminus C}(0)}
      {Z_\Lambda(h)/Z_\Lambda(0)},\quad
 \phi_C=\log R_C,\quad H_C=R_C^2,\quad
 d_C=E_hs-\widetilde E_{\Lambda\setminus C,h}s,\quad
 L_C=M_C-\|d_C\|^2 .
 \tag{DHT11}
\]
The finite partition ratios are analytic near zero; no common analytic radius across graphs is assumed. All field differentiations keep the original \(Q_k,F,w,q\) fixed.

The established OM current identity and connected two-endpoint contraction give
\[
 \begin{aligned}
 F_kE_{Q_k}[H_C(z)L_C(z)]&=S_k(z),\\
 S_k(z)&=\sum_mq_m\operatorname{Cov}_h(\sigma_k,\sigma_m)
                       \operatorname{Cov}_h(X,\sigma_m),\\
 0\le(-1)^{N-1}\Delta^{N-1}S_k(0)
 &\le d_{N-1}[(GD_q)^NF]_k .
 \end{aligned}
 \tag{DHT12}
\]
Here \(S_k\) is the original physical-root response in OM, not a reweighted source. DHT12 is precisely OM's response identity and OM14; its full-source, physical-root, repeated-label and source-free-block scope is retained. It is an adopted result, not a new contraction theorem in this note.

For the Gram part let \(\mathcal C(z)=\operatorname{Cov}_h(s)\) and \(r(z)=\operatorname{Cov}_h(X,s)\) on \(I_*\). The established PG identity is
\[
 f_kE_{Q_k}[H_CL_C]=(\mathcal C r)_k .
\]
For \(N\ge1\), PG19 and PG21 give
\[
 (\Gamma_N)_{kij}
 =(-1)^N\partial_i\partial_j\Delta^{N-1}
                    (\mathcal C r)_k(0),\qquad
 \|\Gamma_N\|_{\rm HS}\le\frac{d_N}{2}\|P\|_{\rm HS}.
 \tag{DHT13}
\]
This is PG's complete connected four-endpoint network estimate with the full source factor and all active root indices. The two occurrences \(i,j\) and the \(2N-2\) internal derivative occurrences are labelled separately even when their physical coordinates coincide. We do not replace the source endpoint by an independent vector norm.

The required all-order finite signed cumulant and coupling-monotonicity premise is the separately proved and closed AM59 theorem, adopted into OM and PG by their actual source records and author receptions. For every even occurrence list it yields the entrywise nonnegative deletion tensor
\[
 \mathcal D_C^{(2r)}
 =(-1)^{r-1}
  [\kappa_{2r}^{\Lambda}(s)-\kappa_{2r}^{\Lambda\setminus C}(\widetilde s)]
 \ge0,\qquad r\ge1,\qquad \mathcal D_C^{(2)}=B_C.
 \tag{DHT14}
\]
If every pin survives, this follows by turning off the couplings touching \(C\) and using monotonicity. If a pin is deleted, its zero-extended complement cumulant vanishes, and the full signed cumulant is nonnegative. Repeated pins obey the same labelled statement. This use does not import the disputed auxiliary CJN proof step or assume an unverified high-order sign.

## 4. A coefficientwise quadratic subcollection

All series in this section are formal Taylor series at zero. Each asserted derivative comparison concerns a finite jet. For a series in real variables, \(\succeq\) means coefficientwise domination by nonnegative coefficients; it is unrelated to matrix positive semidefiniteness.

Set \(\widehat\phi_C(z)=\phi_C(iz)\), and similarly \(\widehat H_C=H_C(iz)\), \(\widehat L_C=L_C(iz)\). The sign in DHT14 gives
\[
 \partial_{i_1}\cdots\partial_{i_{2r}}\widehat\phi_C(0)
       =\mathcal D_C^{(2r)}(i_1,\ldots,i_{2r})\ge0 .
\]
Odd derivatives vanish. Since \(\phi_C(0)=0\),
\[
 \widehat\phi_C(z)\succeq\tfrac12z^{\mathsf T}B_Cz,\qquad
 \widehat H_C=e^{2\widehat\phi_C}
             \succeq e^{z^{\mathsf T}B_Cz}.
 \tag{DHT15}
\]
The sign of the \(L_C\) term matters. From \(\nabla\phi_C=-d_C\), the chain rule gives \(d_C(iz)=i\nabla\widehat\phi_C(z)\), whence
\[
 \widehat L_C=M_C+\sum_u(\partial_u\widehat\phi_C)^2
       \succeq M_C+z^{\mathsf T}B_C^2z.
\]
All coefficients in both factors are nonnegative. Thus
\[
 \widehat H_C\widehat L_C
 \succeq e^{z^{\mathsf T}B_Cz}
                 (M_C+z^{\mathsf T}B_C^2z).
 \tag{DHT16}
\]
This is a formal coefficient comparison. No imaginary-field probability law or Gaussian integral of the full meromorphic component response is introduced.

Here is a complete finite-dimensional calculation for the retained quadratic expression. For a real symmetric matrix \(B\), the formal heat equation gives
\[
 \left.e^{t\Delta}e^{z^{\mathsf T}Bz}\right|_{z=0}
        =\det(I-4tB)^{-1/2}=:D_B(t).
\]
Indeed the full solution is
\(D_B(t)\exp[z^{\mathsf T}B(I-4tB)^{-1}z]\); differentiating in \(t\) and applying \(\Delta\) verifies the same equation and the same initial formal series. Coefficient recursion in \(t\) gives uniqueness. Differentiating this identity after replacing \(B\) by \(B+uB^2\), and then setting \(u=0\), gives
\[
 \begin{aligned}
 \sum_{m\ge0}\frac{t^m}{m!}
       \Delta^m e^{z^{\mathsf T}Bz}\big|_0&=D_B(t),\\
 \sum_{m\ge0}\frac{t^m}{m!}
       \Delta^m[e^{z^{\mathsf T}Bz}z^{\mathsf T}B^2z]\big|_0
 &=2tD_B(t)\operatorname{tr}[B^2(I-4tB)^{-1}].
 \end{aligned}
 \tag{DHT17}
\]
Only the quadratic expression is used here. These identities can be read purely coefficientwise, so no model-uniform analytic convergence is needed.

For our entrywise nonnegative \(B\), every cycle sum \(\operatorname{tr}B^j\) is nonnegative. Therefore
\[
 D_B(t)=
 \exp\!\left(\sum_{j\ge1}\frac{4^j}{2j}t^j\operatorname{tr}B^j\right)
 \succeq e^{2tM+4t^2\tau},\qquad
 \operatorname{tr}[B^2(I-4tB)^{-1}]\succeq\tau .
 \tag{DHT18}
\]
No spectral sign for \(B\) is used; in particular negative eigenvalues do not invalidate this cycle-sum argument. Applying the positivity-preserving functional \(\Delta^m|_0\) to DHT16 and using DHT17--18 gives
\[
 \sum_{m\ge0}\frac{t^m}{m!}
       (-1)^m\Delta^m(H_CL_C)(0)
 \succeq (M_C+2t\tau_C)e^{2tM_C+4t^2\tau_C}.
 \tag{DHT19}
\]

For \(m=N-1\), the term \(M e^{2tM+4t^2\tau}\) contributes, for \(a\ge1\),
\(2^{N-1}M^a\tau^b/((a-1)!b!)\), with \(a+2b=N\).
The term \(2t\tau e^{2tM+4t^2\tau}\) contributes, for \(b\ge1\),
\(2^{N-1}M^a\tau^b/(a!(b-1)!)\).
Adding these disjoint choices gives
\[
 (-1)^{N-1}\Delta^{N-1}(H_CL_C)(0)
 \ge2^{N-1}(N-1)!\mathcal P_N(M_C,\tau_C).
 \tag{DHT20}
\]
This includes \(N=1\). The original finite current law has only finitely many possible component sets, so taking its expectation commutes with each finite derivative. DHT12 and DHT20 prove DHT6, and discarding the other nonnegative terms proves DHT7.

For orientation, the first four retained polynomials after multiplication by \(2^{N-1}(N-1)!\) are
\[
 M,\qquad
 2(M^2+\tau),\qquad
 4(M^3+4M\tau),\qquad
 8(M^4+9M^2\tau+6\tau^2).
\]
The mass terms and several of these low-order deletion terms already occur in QTM/QFM/OC3/OC4/DC. This display checks the general formula against those structures; it is not a claim of new low-order priority.

## 5. Paying the original Gram weight

Define the nonnegative marked tensors
\[
 (c_{a,b})_{kij}=2f_kE_{Q_k}
                  [M_C^a\tau_C^b(B_C)_{ij}],\qquad c_{0,0}=P,
\]
and, for \(N\ge1\),
\[
 \mathcal C_N=
 \sum_{a+2b=N}\frac{a+b}{a!\,b!}c_{a,b}
 =2f_kE_{Q_k}[\mathcal P_N(M_C,\tau_C)B_C]
 \quad\hbox{componentwise in }(k,i,j).
 \tag{DHT21}
\]
Here \(\mathcal C_N\) is a fixed zero-field tensor; it is distinct from the posterior covariance \(\mathcal C(z)\) in DHT13.

In the \(2N\) labelled derivatives
\(i,j,\ell_1,\ell_1,\ldots,\ell_{N-1},\ell_{N-1}\), retain exactly those exponential-derivative partitions for which the specified external occurrences \(i,j\) form one two-element block of \(\widehat H=e^{2\widehat\phi}\). That block has weight \(2B_{ij}\). The remaining \(2N-2\) occurrence slots retain the scalar subcollection in DHT20, including the permitted derivatives of \(\widehat L\). Every retained partition has a unique specified external block, so this selection has no extra multiplicity and no factorial division.

All discarded terms are nonnegative by DHT14--16. Consequently
\[
 \Gamma_N\ge
     2^{N-1}(N-1)!\,\mathcal C_N\ge0
 \quad\hbox{entrywise},\qquad
 \|\mathcal C_N\|_{\rm HS}
 \le \frac{d_N}{2^N(N-1)!}\|P\|_{\rm HS}.
 \tag{DHT22}
\]
For example the factors are \(f_k\cdot2B_{ij}\) times the scalar factor \(2^{N-1}(N-1)!\); the \(2f_k\) is already in DHT21. The upper norm is DHT13 divided by \(2^{N-1}(N-1)!\), with no lost factor two. Coincident physical indices do not change this argument: the occurrences in the set partition are still distinct. There is no assumption that distinct derivative slots mean distinct physical sites.

Since every \(c_{a,b}\) is entrywise nonnegative, its term in DHT22 gives
\[
 \|c_{a,b}\|_{\rm HS}\le A_{a,b}\|P\|_{\rm HS}
 \qquad(a+b\ge1).
 \tag{DHT23}
\]
For \(a=b=0\), the identity \(c_{0,0}=P\) supplies the separate bound with \(A_{0,0}=1\). No negative-order Laplacian is used.

The exact original Gram pairing is
\[
 E_{\Pi_0}[M_C^a\tau_C^bM_D^c\tau_D^d]
       =\frac{\langle c_{a,b},c_{c,d}\rangle_{\rm HS}}{T_0}.
 \tag{DHT24}
\]
To verify it, expand both tensors before taking their scalar product: the factors are \(4f_k^2Q_k(C)Q_k(D)\), and summing the ordered indices \(i,j\) gives exactly \(\sum_{ij}(B_C)_{ij}(B_D)_{ij}=g(C,D)\). This is one shared root and the original complete component pair. The factorization used is the conditional independence of \(C,D\) under \(Q_k\otimes Q_k\) before Gram reweighting, not independence under \(\Pi_0\).

Cauchy--Schwarz, DHT23, and \(T_0=\|P\|_{\rm HS}^2\) prove DHT8. Likewise DHT22 pays the stronger simultaneous budget
\[
 E_{\Pi_0}[
 \mathcal P_N(M_C,\tau_C)\mathcal P_L(M_D,\tau_D)]
 \le
 \frac{d_Nd_L}
 {2^{N+L}(N-1)!(L-1)!},\qquad N,L\ge1 .
 \tag{DHT25}
\]
The complete source/root norm is divided out only at this last step. In particular no lower bound on a replacement deterministic denominator, fixed-root normalization, or individual component probability is required.

## 6. A genuine positive stretched exponential

This section sums nonnegative moments of the actual laws, not the formal field expansion of Section 4. The finite graph has finitely many component sets, and Tonelli additionally justifies the displayed nonnegative series directly. The uniform bounds obtained below therefore remain uniform over all finite graphs satisfying DHT1.

The scalar series
\[
 \sec^4 z=\sum_{m\ge0}\frac{d_m}{(2m)!}z^{2m}
\]
has nonnegative coefficients and converges at \(z=1<\pi/2\). Thus
\(d_m\le(2m)!\sec^4(1)\). For the scalar constants in DHT9 this gives, for \(p\ge1\),
\[
 \begin{aligned}
 A_p&\le
 2\sec^4(1)\frac{(4p)!\,p!}{4^p(2p)!},\\
 T_p&\le
 4\sec^4(1)\frac{(4p-2)!\,p!}{4^p(2p)!}
 \le
 2\sec^4(1)\frac{(4p)!\,p!}{4^p(2p)!}.
 \end{aligned}
 \tag{DHT26}
\]
The last ratio is \(2/[(4p)(4p-1)]\le1\). This \(T_p\) is the scalar sequence defined only for \(p\ge1\); it does not redefine the full original tensor norm \(T_0\).

The elementary factorial comparison
\[
 \frac{(4p)!\,p!}{(2p)!(3p)!}
 =\prod_{j=1}^{p}\frac{3p+j}{p+j}\le3^p
\]
therefore proves
\[
 A_p,\ T_p\le K(3/4)^p(3p)!,\qquad K=2\sec^4(1).
 \tag{DHT27}
\]
All these constants are explicit; no asymptotic estimate or numerical computation is needed.

For \(x\ge0\), define the nonnegative series
\(\mathcal E_3(x)=\sum_{p\ge0}x^{3p}/(3p)!\).
The elementary roots-of-unity identity is
\[
 3\mathcal E_3(x)=e^x+
       2e^{-x/2}\cos(\sqrt3x/2).
\]
It follows that \(e^x\le3\mathcal E_3(x)+2\le5\mathcal E_3(x)\). DHT9 and DHT27, summed with nonnegative coefficients, give
\[
 \begin{aligned}
 E_{Q_k}\mathcal E_3(\eta\tau_C^{1/3})&\le F_*(\eta),\\
 E_{\Pi_0}\bigl[
   \mathcal E_3(\eta\tau_C^{1/3})
   \mathcal E_3(\zeta\tau_D^{1/3})\bigr]
       &\le F_*(\eta)F_*(\zeta),
 \end{aligned}
 \qquad 0\le\eta,\zeta<\eta_* .
 \tag{DHT28}
\]
Indeed the positive-order majorant in each variable is the geometric sum
\(K\sum_{p\ge1}(3\eta^3/4)^p\).
The term of order zero is exactly one. No assumption of independence under \(\Pi_0\) enters this double series. The inequality \(e^x\le5\mathcal E_3(x)\) now proves DHT10.

Consequently, for any \(u>0\) and fixed \(0<\eta<\eta_*\),
\[
 Q_k(\tau_C\ge u)\le5F_*(\eta)e^{-\eta u^{1/3}},
\]
\[
 \Pi_0(\tau_C+\tau_D\ge u)
 \le25F_*(\eta)^2e^{-\eta u^{1/3}} .
 \tag{DHT29}
\]
For the second inequality use
\((\tau_C+\tau_D)^{1/3}\le\tau_C^{1/3}+\tau_D^{1/3}\).
The right sides may of course be replaced by their minimum with one.

These tail bounds imply uniform integrability of every fixed positive power of \(\tau_C\) under the family of original \(Q_k\)'s, and of every fixed positive power of \(\tau_C+\tau_D\) under the family of original \(\Pi_0\)'s. Explicitly, for \(r>0\) and \(L>0\),
\[
 E[Z^r\mathbf1_{\{Z>L\}}]
 \le C_\eta
       \sup_{x>L}x^r e^{-\eta x^{1/3}}
 \longrightarrow0,
 \tag{DHT30}
\]
where \(Z=\tau_C\) or \(\tau_C+\tau_D\), and the corresponding constants are \(5F_*(\eta)\) and \(25F_*(\eta)^2\). This uses the actual exponential bounds, not merely bounded moments at their own endpoint. No claim is made at \(\eta=\eta_*\).

## 7. Joint matrix and mass consequences at initial time

The one Gram contraction is nonnegative and obeys
\(g(C,D)\le\sqrt{\tau_C\tau_D}\).
Thus
\[
 E_{\Pi_0}e^{2\eta\,g(C,D)^{1/3}}
 \le25F_*(\eta)^2,\qquad 0\le\eta<\eta_* .
 \tag{DHT31}
\]
Indeed \(2g^{1/3}\le\tau_C^{1/3}+\tau_D^{1/3}\).
This supplies all fixed positive Gram-factor moments and their uniform integrability in the same initial law. It does not control \(1/g\), and it does not remove any inverse-Gram factor from a later response estimate.

One can combine the new deletion tail with the already paid PG square-root mass tail. PG2 and \(e^x\le2\cosh x\) give
\[
 E_{\Pi_0}e^{u(\sqrt{M_C}+\sqrt{M_D})}
       \le4\sec^8(u/\sqrt2),\qquad 0\le u<\pi/\sqrt2.
\]
Cauchy--Schwarz with this old estimate and DHT10 yields
\[
 \boxed{\quad
 E_{\Pi_0}\exp\!\left[
   a(\sqrt{M_C}+\sqrt{M_D})
  +b(\tau_C^{1/3}+\tau_D^{1/3})\right]
 \le10\sec^4(\sqrt2a)F_*(2b),
 \quad}
 \tag{DHT32}
\]
for \(0\le a<\pi/(2\sqrt2)\) and \(0\le b<\eta_*/2\).
The factors on the right are the square roots of
\(4\sec^8(\sqrt2a)\) and \(25F_*(2b)^2\).
The old PG mass exponential itself receives no new authorship or review credit here. DHT32 is a combined bound, and no optimality of its parameter region is asserted.

Choosing both parameters strictly positive in DHT32 pays all fixed nonnegative real powers and uniform integrability of mixed monomials in \(M_C,M_D,\tau_C,\tau_D\). For example each such monomial is bounded by a fixed power of
\(1+\sqrt{M_C}+\sqrt{M_D}+\tau_C^{1/3}+\tau_D^{1/3}\);
a larger fixed polynomial times a smaller exponential gives the required vanishing tail. This statement uses an actual strictly positive exponential parameter and includes the original positive diagonal.

## 8. What this pays and what remains open

The new result controls the full squared Hilbert--Schmidt norm of the zero-field deletion covariance, including its off-diagonal entries. It supplies its all-order original-\(Q_k\) and original-\(\Pi_0\) moment budgets, the simultaneous mass/deletion tensors in DHT22--25, and actual stretched exponential tails. The constants do not depend on graph size, root, source scale or number of observations.

The \(b=0\) part of DHT7 is precisely OM's old mass estimate, and the \(b=d=0\) part of DHT8 is precisely PG's old joint mass estimate. Their constants are not improved by the present extraction. In particular the desired original-\(Q_k\) positive linear exponential \(E e^{\lambda M_C}\), at any fixed dimension-independent \(\lambda>0\), remains unproved. A majorant that does not give that window is not a counterexample to the window.

The existing low-order fees retain their priority. QTM/RP already identify \(E_{Q_k}(M^2+\tau)\). QFM25--28 provide a no-general-monotonicity fourth-mass/deletion-square budget. DC5--7 retain the original-\(\Pi_0\) first deletion fee and explicit matrix contractions. E8-43--45 retain particular deletion-tensor and Gram-square contractions. The current all-order theorem uses the subsequently closed AM59 premise and the OM/PG full-order response bounds; it does not rewrite those older proofs or claim that they had already adopted this stronger premise.

Everything here is at the initial zero-field laws. No bound is established for the actual positive-time factor \(R_C^2R_D^2\) under one shared output integral, the common density denominator \(p_t^3\), posterior Hessians, or inverse Gram factors. The stretched tails do not authorize integrating a linear exponential upper envelope in \(\tau\) or \(M\). They also do not prove the original moving-source relative cumulative budget or justify an unproved exchange of observation, volume or time limits.

The theorem is finite. Any application to an actual infinite current law or an infinite \(\Pi_0\) needs its own law construction and limit argument. The original three-dimensional critical positive fourth amplitude and full non-Gaussian conformal scaling-limit conjunction remain OPEN.

## 9. Actual formation, sources and status

The exact source identities, closed predecessor chains, fresh and reused reading scopes, protected inputs, and this manuscript's author readback are recorded in [the author-freeze ledger](original-deletion-matrix-moments-and-tail-author-freeze.json). The direct mathematical interfaces are:

| Source | Fixed main Git blob | Interface used here |
|---|---|---|
| AM59, Ising 3.3.5 | 46c8717eda97e0b68b39a30870c454fee9cbeb36 | All finite even orders, labelled repetitions, signed deletion monotonicity |
| OM, Ising 3.3.5 | 453bb1a9849a4697717470f5b80b214584a3deb8 | OM5 and OM14, original physical-root scalar response |
| PG, Ising 3.3.5 | 63293e3867731fa0c277c012db9b7b39914f711c | PG18--23 and PG26--27, original four-endpoint response and full Gram normalization; PG2 only for DHT32 |

AM59/OM are taken at public ref bf34186611504c9fef7cb4314d176889d339b5f3; PG is taken at public ref fa6fdeae29dc130681241f080832edcf9318a0b1. The frozen manuscripts' historical pending-review or external-premise sentences are preserved. Their separately bound complete reviews, actual author receptions, and AM59 premise adoption supply the subsequent source state; no candidate bytes are rewritten.

The present author independently formed the retained heat-coefficient polynomial, its specified-external-pair tensor extraction, all-order mass/deletion budgets, and positive cube-root deletion tails. The supervising /root assigned the original-law exponential question, sent public source locators and received a scope-only progress message; it supplied no new formula or proof step for this manuscript and has not been preselected as a reviewer. /root/repeated_sector_bounds supplied only locators and already-read scopes for old DC and E8; it supplied no part of the new derivation. No other agent was asked to help form or verify this candidate.

Within Ising 3.3.5, OM and PG record /root/advance_current_occupation and that unit's /root as their mathematical authors. AM59 records that unit's /root as principal author and /root/higher_energy_oct12 as contributing author. AM59 gives an internal proof of the all-order sign and coupling-monotonicity assertions credited there to Shlosman and Camia--Jiang--Newman. This note adopts that closed internal proof, not an unchecked assertion that an audited auxiliary statement was repaired. The OM/AM59 premise adoption and PG author reception explicitly close those inputs.

This author previously read the complete OM/AM59 and PG main proof chains, their complete designated reviews and actual author receptions/adoptions, and their specified source records, as recorded in the two exact frozen source intakes. That historical full reading is reused honestly. This phase additionally reread the necessary OM and PG response intervals, the original finite setup, the AM59 theorem and repeated-label statement, all 153 lines of DC, and selected QFM and E8 comparison passages. The final author-freeze file records exact per-file identities and actual fresh/historical reading ranges; no other agent's reading is claimed as this author's own. E8 is a comparison source, not a proof premise of DHT1--32.

The present author also authored this unit's old QTM/QFM/WPT/GMR/CGE and reviewed several later manuscripts. Those old relationships are disclosed; they provide no independent vote for this new candidate. No claim of priority over all other units or all literature is made. This is a new analytical author manuscript awaiting its own complete nonauthor review after exact author freeze. It presently has zero such votes and no actual author reception of a future review.

All derivations are analytic. Programs are limited to text and identity administration using the required Python invocation when Python is needed. No numerical experiment, simulation, enumeration, symbolic checker or received mathematical program is used. Only new scratch objects are written; frozen predecessors, peers, canonical repository files and remote state remain unchanged.
