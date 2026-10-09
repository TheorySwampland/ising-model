# A varying auxiliary parameter and the physical cylinder response

Unit **Ising 3.3.10**, batch 09. Author: root / Lacia.
Date: 2026-10-09 UTC. Read baseline:
96ba7624f113684ccb593facf70e3261f019304d.
Status: AP1–AP29 and the complete scope passed the
[nonauthor review](review-auxiliary-parameter-response.md).
The author read the entire review and reconstructed its stated checks;
no mathematical correction was required. The reviewed original body
was Git blob febf60dd11e910f88c0c874d4745694b4ce95e7a.
Only this status text changed after approval.
The original non-Gaussian conformal scaling-limit problem remains open.

## 0. Result and the unchanged physical object

The diagonal parameter of the exact Ising/Gaussian lift may be chosen
anew at every mesh. This changes the auxiliary representation, never
the prescribed spin marginal, the physical field normalization, or
the actual tensor. The fixed-parameter bounds of CG/GC/SS are not
assumed uniform; all estimates used for this change are proved below.

Fix real \(v\in C_c^\infty(\mathbb R^3;\mathbb R^3)\), finitely many
real Schwartz \(f_1,\ldots,f_r\), \(1/2<\Delta<1\), and
\(b=b_a=c a^{3-\Delta}\). Let \(Z_a\) be real, deterministic, and
uniformly bounded. For any original-spin measurable \(H_a\) with
\(|H_a|\le1\), and \(F\in C_b^2(\mathbb R^r)\), the choice
\[
 \lambda(a)=\lambda_*+a^{-2},\qquad \lambda_*>6\beta_c,\quad\lambda_*\ge1
 \tag{AP1}
\]
gives
\[
\boxed{\begin{split}
&E_{\lambda(a)}[H_a\mathcal J_a F(\boldsymbol Y_a)]\\
&\quad=\mu\!\left[H_a\left\{
 Z_aT_a^0(\mathcal C(v))F(\boldsymbol\Phi_a)
 +\sum_{p=1}^r\Phi_a(L_v^\Delta f_p)
                  F_p(\boldsymbol\Phi_a)\right\}\right]+o(1),\\
&L_v^\Delta f=v\cdot\nabla f+
                 (3-\Delta)(\operatorname{div}v)f/3 .
\end{split}}
\tag{AP2}
\]
The error is uniform for \(|H_a|\le1\), bounded \(C_b^2\) norm of \(F\),
and bounded fixed smooth-source families. It is
\(O(\sqrt a+a^{2-2\Delta})\), with an additional superpolynomially
small term made explicit below. No physical moment premise (M) is used.
In particular the right side has no auxiliary heat operator.

The physical tensor \(Q^0\), \(\mathcal C(v)\), \(\mathcal J\), and source
weight are exactly CW's objects. AP2 does not prove its physical right
side vanishes or supply a finite nonzero common stress amplitude.
The bounded-spin multiplier permission belongs to this new varying
representation. It is not retroactively asserted for fixed-\(\lambda\)
CW28.

A slower logarithmic parameter already suffices for the deconvolved
characteristic bridge and to freeze the minimal SS positive process,
uniformly over every initial spin law. This freezing concerns the
projected score \(A_0\); the first Gaussian source contraction continues
to give the complete prescribed transport term.

## 1. Exact scalar representation and uniform rare-error bound

Write \(\beta=\beta_c\), \(|h|\le H_*=6\beta\), and
\[
 T_\lambda(m)=E_{Z\sim N(0,\lambda)}\tanh(m+Z),\quad
 k_\lambda=\frac{e^{-\lambda/2}}{\sqrt{2\pi\lambda}},\quad
 \epsilon_\lambda=\lambda k_\lambda .
 \tag{AP3}
\]
For \(s=\pm1\), put \(X=h+\lambda s+Z\). Its density, expressed at \(x\),
is
\[
 k_\lambda e^{-s h}e^{s x}
                         e^{-(x-h)^2/(2\lambda)} .
 \tag{AP4}
\]
Since \(e^{s x}|s-\tanh x|=\operatorname{sech}x\), it follows that
\[
 s-T_\lambda(h+\lambda s)
   =s\,k_\lambda e^{-s h}I_\lambda(h),\qquad
 I_\lambda(h)=\int_{\mathbb R}\operatorname{sech}x\,
                       e^{-(x-h)^2/(2\lambda)}\,dx .
 \tag{AP5}
\]
The scalar channel coefficient in SS10–SS13 therefore has the exact
positive integral
\[
 \boxed{\eta_\lambda(h)=k_\lambda\cosh h\,I_\lambda(h).}
 \tag{AP6}
\]
Indeed \(s-\tanh h=s e^{-s h}/\cosh h\), so AP5 is the
SS11 factorization for each of the two spins. The elementary integral
\(\int\operatorname{sech}x\,dx=\pi\) follows by \(u=e^x\).
Using \(0\le1-e^{-t}\le t\), and integrability of every fixed polynomial
times \(\operatorname{sech}x\), gives, uniformly on \(|h|\le H_*\),
\[
 I_\lambda(h)=\pi+O(\lambda^{-1}),\quad
 |\partial_h I_\lambda(h)|\le C\lambda^{-1},\quad
 \eta_\lambda(h)=\pi k_\lambda\cosh h\{1+O(\lambda^{-1})\}.
 \tag{AP7}
\]
For example
\(\partial_h I_\lambda=\lambda^{-1}\int(x-h)\operatorname{sech}x
e^{-(x-h)^2/(2\lambda)}dx\). These differentiations are dominated.

The same density calculation gives the estimates actually needed:
for any fixed \(j\ge1\),
\[
\begin{split}
 E|s-\tanh X|&\le C k_\lambda,\\
 E[|Z|\,|s-\tanh X|]&\le C\lambda k_\lambda,\\
 |T_\lambda^{(j)}(h+\lambda s)|&\le C_j k_\lambda .
\end{split}
\tag{AP8}
\]
For the second bound use \(|Z|=|x-h-\lambda s|
\le|x|+H_*+\lambda\) in AP4–AP5. For the third,
\(|\tanh^{(j)}x|\le C_j\operatorname{sech}^2x\), whose product
with \(e^{s x}\) is integrable. Constants are uniform over
\(\lambda\ge\lambda_*\); they are not borrowed from fixed-\(\lambda\) SS.

AP7 is the binary high-signal-to-noise asymptotic familiar from scalar
Gaussian estimation. Its general finite-alphabet antecedent is credited
in section 7. The exact compact-\(h\) bounds AP5–AP8 are derived here
and supply all parameter uniformity used for the lattice application.

## 2. Actual matrix and uniform source estimate

At every \(a\), take the corrected CW stencil without a row-sum-zero
assumption:
\[
\begin{split}
 u_{a,i}(z)&=v_i(z)-a^2\partial_i^2v_i(z)/24,\\
 M_{x,x+e_i}&=u_{a,i}(a(x+e_i/2))/(2a),\quad M^T=-M,\\
 \omega_x&=\tfrac23(M1)_x,\quad D=\operatorname{diag}\omega,\quad
 \kappa=\tfrac32-\Delta,\quad K=M-\kappa D,\\
 B&=\lambda I+\beta N,\quad C=B^{-1},\\
 L&=[M,B]-H_\omega,\qquad
 H_\omega=\tfrac\beta2\sum_i(D_i^\ell)^TD D_i^\ell,\\
 (D_i^\ell g)(x)&=g(x+e_i)-g(x-e_i),\qquad
 S=\tfrac12\sigma^TL\sigma=T_a^0(E^a[v]).
\end{split}
\tag{AP9}
\]
There is no mesh derivative in \(D_i^\ell\). \(K\) and \(L\) have
finite activity in a common compact collar at each mesh. \(K\) is
independent of \(\lambda\), and so is \(L\), because
\([M,\lambda I]=0\). The actual local tensor has bounded entries,
hence \(|S|\le C_v a^{-3}\). CW11, whose tensor is unchanged, gives
\[
 \|S-T_a^0(\mathcal C(v))\|_{L^2(\mu)}\le C_v\sqrt a .
 \tag{AP10}
\]

Here are the parameter-uniform deterministic estimates. For every fixed
integer \(j\), the Neumann series and the fact that an \(n\)-step walk
has displacement at most \(n\) give
\[
 \sum_z(1+|z|)^j|C(z)|
 \le\lambda^{-1}\sum_{n\ge0}(1+n)^j(6\beta/\lambda)^n
 \le C_{j,\lambda_*,\beta}/\lambda .
 \tag{AP11}
\]
Thus \(g_{\lambda,a}(z)=\sum_u C(u)f(z-au)\) is a continuous smooth
extension of \(Cf_a\), with every fixed Schwartz seminorm bounded
by \(C\lambda^{-1}\) times a higher fixed seminorm of \(f\).
This controls both the infinite inverse and its source tails.

Opposite shifts in \(M\), and the smooth compact extension of
\(\omega\), give
\[
 K^Tf_a=-(L_v^\Delta f)_a+O_{C^j}(a^2),
 \tag{AP12}
\]
in a fixed compact collar. The coefficient is
\(1/2+\kappa/3=1-\Delta/3\). To check the conjugated source rather
than infer it from a fixed-parameter remainder, use
\[
 BK^TC=K^T+[B,K^T]C,\qquad
 [B,K^T]=[M,B]-\kappa[B,D].
 \tag{AP13}
\]
On a smooth function, \(B=(\lambda+6\beta)I+\beta a^2\Delta_a\),
where the centered discrete Laplacian \(\Delta_a\) maps a fixed higher
\(C^j\) norm to a lower one uniformly in \(a\). The same is true of
\(M\) by its paired-shift expression. Consequently \([M,B]g\)
has an \(a^2\) factor. Likewise
\([B,D]g=\beta a^2[\Delta_a,\omega]g\) has an \(a^2\) factor.
Finally \(H_\omega g\) has two raw differences, hence again \(a^2\).
Combining with AP11 gives, with support in a common finite collar,
\[
\begin{split}
 \|LCf_a\|_{\ell^1}&\le C a^{-1}/\lambda,\\
 \|BK^TCf_a+(L_v^\Delta f)_a\|_{\ell^1}&\le C a^{-1},\\
 |f_p^T C K f_q|&\le C a^{-3}/\lambda,\qquad
 |f_p^T C L C f_q|\le C a^{-1}/\lambda^2 .
\end{split}
\tag{AP14}
\]
All smooth norms and constants are uniform on the fixed source families.
The third inequality uses \(Kf_q=O(1)\), supported in that collar.
The last uses the first inequality and
\(\|Cf_p\|_\infty\le C/\lambda\).
No spin covariance or moment estimate enters AP11–AP14.

## 3. The exact lift and its small nonlinear error

For each finite \(\lambda\ge\lambda_*\), use precisely the original
joint representation
\[
 \phi=m+\xi,\quad m=B\sigma,\quad \xi\sim N(0,B)
 \text{ independent of }\sigma,\quad
 \psi=C\phi=\sigma+C\xi .
 \tag{AP15}
\]
Every mesh has its own legitimate lift. No common Gaussian realization
across different meshes is required. The spin law is always the given
critical free NN law \(\mu\). The diagonal shift contributes only a
spin-square constant to the underlying spin action, so it does not
change that marginal.

Set \(n=Km\), \(d_x=(KB)_{xx}\). The actual stencil gives
\[
 |n_x|\le C\lambda a^{-1},\quad
 d_x=(3\beta/2-\kappa\lambda)\omega_x,\quad |d_x|\le C\lambda .
 \tag{AP16}
\]
At a site \(x\), \(m_x=\lambda\sigma_x+h_x\) with
\(|h_x|\le6\beta\). For the correlated Gaussian factor
\(V_x=(K\xi)_x\), regress only on \(\xi_x\):
\[
 V_x=(d_x/\lambda)\xi_x+V_x^\perp,\qquad
 V_x^\perp\ \text{independent of }\xi_x,\quad
 E|V_x^\perp|\le C\sqrt\lambda\,a^{-1}.
 \tag{AP17}
\]
The variance bound follows from
\(\|B\|_{\ell^2\to\ell^2}\le\lambda+6\beta\) and the finite
\(O(a^{-1})\) row of \(K\). AP8 and AP16–AP17 prove
\[
 \boxed{\quad
 \sup_\sigma E_\xi\left|
 \mathcal N_\lambda\right|
 \le C\epsilon_\lambda a^{-4},\qquad
 \mathcal N_\lambda
   =\sum_x(\sigma_x-\tanh\phi_x)(K\phi)_x .
 \quad}
 \tag{AP18}
\]
Indeed the \(n_x\) contribution per site is at most
\(C\lambda a^{-1}k_\lambda\); the correlated part in AP17 costs
\(C|d_x|k_\lambda\), and the independent part costs
\(C\sqrt\lambda a^{-1}k_\lambda\). Sum over \(O(a^{-3})\) active sites.

The full score has the exact decomposition
\[
 \mathcal A_K
 =(C\xi)^TKB\sigma+
     \{(C\xi)^TK\xi-\operatorname{Tr}K\}
       +\mathcal N_\lambda .
 \tag{AP19}
\]
The quadratic term has zero conditional mean, since its trace is
\(\operatorname{Tr}(CKB)=\operatorname{Tr}K\).
In particular
\[
 \sup_\sigma|A_0(\sigma)|\le C\epsilon_\lambda a^{-4},
 \quad A_0=E_\xi[\mathcal A_K\mid\sigma].
 \tag{AP20}
\]
Only the nonlinear term is small in the asserted norm.
The linear and quadratic Gaussian terms are kept exactly.
No estimate asserting that the complete score tends to zero in
ordinary \(L^2\) is made.

## 4. Exact conditional cylinder identity

Let \(f_p\) also denote its mesh sampling, and put
\[
 X_p=\Phi_a(f_p),\quad W_p=b f_p^TC\xi,\quad Y_p=X_p+W_p,\qquad
 Q_{pq}=E[W_pW_q]=b^2f_p^TCf_q .
\]
Let \(\mathsf P_Q F(X)=E_WF(X+W)\), including singular \(Q\).
The insertion remains
\[
 \mathcal Q_L=\tfrac12\{\psi^TL\psi-\operatorname{Tr}(CL)\},
 \qquad \mathcal J=Z_a\mathcal Q_L-\mathcal A_K .
 \tag{AP21}
\]
For \(F\in C_b^2(\mathbb R^r)\), Gaussian integration by parts once
or twice, conditional on all spins, gives
\[
\begin{split}
 E_\xi[\mathcal J F(\boldsymbol Y)\mid\sigma]
 ={}&Z_aS\,\mathsf P_QF(\boldsymbol X)
       +\sum_p U_p(\sigma)\mathsf P_QF_p(\boldsymbol X)\\
 &+\sum_{p,q}D_{pq}\mathsf P_QF_{pq}(\boldsymbol X)
       +\mathfrak r_F(\sigma),\\
 U_p&=b\{Z_a\sigma^TLCf_p-\sigma^TBK^TCf_p\},\\
 D_{pq}&=b^2\{(Z_a/2)f_p^TCLC f_q-f_p^TCK f_q\},\\
 \mathfrak r_F(\sigma)&=-E_\xi[\mathcal N_\lambda
                                      F(\boldsymbol Y)\mid\sigma].
\end{split}
\tag{AP22}
\]
This formula is exact; the displayed sum is over ordered \(p,q\).
For example
\[
 E_\xi[(C\xi)^Tn F(\boldsymbol Y)]
       =b\sum_p(Cf_p)^Tn\,\mathsf P_QF_p,
\]
and for the centered quadratic term in AP19, the result is
\(b^2\sum_{p,q}f_p^TCK f_q\,\mathsf P_QF_{pq}\), without an
extra \(1/2\). The \(1/2\) in the stress quadratic term is retained
in \(D_{pq}\). This checks the sign and source multiplicity.

At fixed \(a,\lambda\), only finitely many Gaussian linear forms
\(\phi_x,\psi_x,W_p\) enter. Choosing a basis for their span proves
these identities even when those forms are linearly dependent.
Alternatively approximate summable \(C\)-source tails and pass in
Gaussian \(L^2\). Bounded first and second derivatives suffice;
higher derivatives of \(F\) are not used.

AP14 and AP18 give
\[
\begin{split}
 |U_p-\Phi_a(L_v^\Delta f_p)|&\le C|b|a^{-1},\\
 \sum_{p,q}|D_{pq}|&\le Cb^2a^{-3}/\lambda,\\
 |\mathfrak r_F(\sigma)|&\le
              C\epsilon_\lambda a^{-4}\|F\|_\infty .
\end{split}
\tag{AP23}
\]
These are uniform over all original spin configurations.
Consequently any spin-measurable \(|H_a|\le1\) can multiply AP22
before averaging; no posterior spin substitution or spin-flip
invariance of the record is required.

### Deconvolved characteristic consequence

For one source and \(F(t)=e^{it}\), every heat average in AP22 has
the same exact factor \(e^{-q/2}\), where \(q=b^2f^TCf\).
For target \(b\), \(q\le Cb^2a^{-3}/\lambda\) is uniformly bounded
and tends to zero. AP10, AP22–AP23 therefore yield
\[
\boxed{\begin{split}
&\left|e^{q/2}E_\lambda[H_a\mathcal J e^{iY_a(f)}]
 -\mu[H_a\{Z_aT_a^0(\mathcal C(v))
          +i\Phi_a(L_v^\Delta f)\}e^{i\Phi_a(f)}]\right|\\
&\qquad\le C\{\sqrt a+\epsilon_\lambda a^{-4}
                      +|b|a^{-1}+b^2a^{-3}/\lambda\}.
\end{split}}
\tag{AP24}
\]
AP10 is used only after averaging, by Cauchy–Schwarz and
\(|H_ae^{i\Phi}|\le1\). It is not a pointwise tensor error bound.
For \(a<e^{-1}\), the logarithmic choice
\[
 \lambda(a)=\lambda_*+\gamma\log(1/a),\qquad\gamma>8
 \tag{AP25}
\]
makes every term in AP24 vanish. Indeed
\(\epsilon_{\lambda(a)}a^{-4}
=O(\sqrt{\log(1/a)}\,a^{\gamma/2-4})\).
The constant \(8\) is a sufficient bound from the total activity
estimate, not an asserted optimal physical threshold.

## 5. Removing heat smoothing for a general bounded cylinder

Merely knowing \(Q\to0\) is insufficient in front of the large raw
tensor. The required products are estimated explicitly here.
For a fixed finite family,
\[
 \sum_{p,q}|Q_{pq}|\le C b^2a^{-3}/\lambda,\qquad
 \sum_p E|W_p|\le C|b|a^{-3/2}/\sqrt\lambda .
\]
Centered Gaussian Taylor expansion, and Lipschitz continuity of
\(F_p\), give
\[
\begin{split}
 |\mathsf P_QF-F|&\le
             Cb^2a^{-3}\lambda^{-1}\|D^2F\|_\infty,\\
 |\mathsf P_QF_p-F_p|&\le
             C|b|a^{-3/2}\lambda^{-1/2}\|D^2F\|_\infty .
\end{split}
\tag{AP26}
\]
Use the deterministic bounds \(|S|\le Ca^{-3}\) and
\(|\Phi_a(L_v^\Delta f_p)|\le C|b|a^{-3}\).
Combining AP10 and AP22–AP26 proves
\[
\boxed{\begin{split}
&\left|E_\lambda[H_a\mathcal J F(\boldsymbol Y)]
 -\mu\!\left[H_a\left\{
 Z_aT_a^0(\mathcal C(v))F(\boldsymbol\Phi)
 +\sum_p\Phi_a(L_v^\Delta f_p)F_p(\boldsymbol\Phi)
                        \right\}\right]\right|\\
&\quad\le C\left[
  (\sqrt a+\epsilon_\lambda a^{-4})\|F\|_\infty
  +|b|a^{-1}\|\nabla F\|_\infty\right.\\
&\hspace{33mm}\left.
  +b^2\left\{a^{-6}/\lambda+a^{-9/2}/\sqrt\lambda
                         +a^{-3}/\lambda\right\}\|D^2F\|_\infty
                    \right].
\end{split}}
\tag{AP27}
\]
The second heat term uses only bounded second derivatives, not \(C_b^3\).
This is the place where a mere logarithmic choice has not paid the
general cylinder estimate: its \(b^2a^{-6}/\lambda\) term need not
vanish. Failure of this sufficient bound is not an impossibility theorem
for slower choices.

The choice AP1 has \(1/\lambda\le a^2\), so the heat terms in AP27
are bounded by \(C b^2a^{-4}\). The rare term satisfies
\(\epsilon_\lambda a^{-4}\le C a^{-5}e^{-1/(2a^2)}\).
Also \(|b|a^{-1}=c a^{2-\Delta}\). This proves AP2 and the stated
\(O(\sqrt a+a^{2-2\Delta})\) error. More generally
\(\lambda_*+a^{-p}\) suffices if \(p>2\Delta\); \(p=2\) works
simultaneously for the whole target interval without knowing \(\Delta\).

No field moment, limiting field, continuous stress tensor, or
deformed Gibbs estimate is assumed. Bounded cylinders are the asserted
class. Unbounded polynomial tests are not silently inserted into AP27.

## 6. The projected positive process can freeze completely

For the same parameter, SS13 gives
\[
 q_x=\eta_\lambda(h_x)u_x+
         d_x\{\eta_\lambda'(h_x)-\eta_\lambda(h_x)\tanh h_x\},
 \quad u_x=n_x-d_x\sigma_x .
\]
By AP6,
\(\eta_\lambda'-\eta_\lambda\tanh h
 =k_\lambda\cosh h\,\partial_h I_\lambda\).
Together with AP7 and AP16, this gives
\[
 \sup_\sigma|q_x|\le C\epsilon_\lambda a^{-1},\qquad
 \sup_\sigma\sum_x c_x(\sigma)
       \le C\epsilon_\lambda a^{-4},\quad
 c_x=\tfrac12(|q_x|-\sigma_xq_x)(1-\sigma_x\tanh h_x).
 \tag{AP28}
\]
The first inequality is needed only on active rows; elsewhere the
rates are zero. The second follows by summing the finite active set.

For any initial spin law, couple the process with the constant path
having the same initial configuration. Dominate all possible jumps by
a Poisson process of rate \(C\epsilon_\lambda a^{-4}\).
For every fixed \(T\),
\[
 \boxed{\quad
 \Pr(\text{at least one spin flip before }T)
       \le C T\epsilon_\lambda a^{-4}.
 \quad}
 \tag{AP29}
\]
This also bounds total variation between the full path law and that
constant-path law. Both AP25 and AP1 make AP29 tend to zero, uniformly
over initial laws. This is stronger than a small field martingale,
but refers specifically to the projected minimal SS rates with this
varying auxiliary parameter.

The full auxiliary score is not \(A_0\). In AP19, the first linear
Gaussian term contracts with the small Gaussian source to produce
\(b\,\sigma^TBK^TCf=-\Phi_a(L_v^\Delta f)+O(|b|a^{-1})\).
That exact contraction remains in AP22–AP24 even while \(A_0\) and the
entire projected jump activity vanish. Thus changing the auxiliary
parameter cannot turn positive projected rates into a proof of the
physical stress amplitude or a finite conformal flow. The limiting
value of the physical source response itself is not asserted nonzero
without the required physical inputs.

## 7. Provenance, scope and failed shortcut

The full owned ENTRY, input/problem and input/README were read.
This branch fully read SS1–SS38 (including SS32a–b) and CG1–CG27.
CW1–CW17 and CW24–CW29 with their proofs were read for the unchanged
tensor, trace matrix, source weight, true score and CW11 comparison.
GC sections 0–1 were read for the finite Gaussian-span justification;
its fixed-\(\lambda\) interpolation estimate is not invoked as a
parameter-uniform theorem. The earlier checked exact lift originates
in the credited 3.3.5 construction through the owned CW/AC interface;
no new peer critical theorem was adopted.

For classical scalar asymptotic provenance, root read the arXiv
metadata and the author-hosted version of:

A. Alvarado, F. Brännström, E. Agrell, T. Koch,
*High-SNR Asymptotics of Mutual Information for Discrete Constellations
with Applications to BICM*, IEEE Transactions on Information Theory
60(2) (2014), 1061–1076,
[DOI 10.1109/TIT.2013.2291865](https://doi.org/10.1109/TIT.2013.2291865),
[author PDF](https://www.tsc.uc3m.es/~koch/files/IEEE_TIT_60%282%29.pdf),
[arXiv:1212.6526v4](https://arxiv.org/abs/1212.6526v4).

Theorem 2, its constant (14), and Appendix B were read; the whole
article and its upstream references were not independently reaudited.
For binary prior \(p_\pm=e^{\pm h}/(2\cosh h)\), the stated theorem
specializes to
\(\mathrm{MMSE}(\lambda)\sim\pi Q(\sqrt\lambda)/\cosh h\),
in agreement with
\(\eta_\lambda(h)(1-\tanh^2h)\) and AP7.
No new-priority claim is made for the scalar asymptotic.
AP5–AP8 rederive the binary case and its needed uniform bounds, so
no general-alphabet theorem is a premise of the lattice proof.

The new contribution is the actual-lattice, parameter-uniform score
and cylinder estimate AP18–AP27, including arbitrary bounded spin
records, together with the full-path freezing AP29. All powers of
\(\lambda\), mesh volume, heat covariance and source error used in
that statement are explicit. The root shared the prospective scalar
integral/freezing idea with spin_drift before review; the ensuing
nonauthor review must disclose that exchange.

1. Fixed-\(\lambda\) constants in CG/GC/SS do not justify a
   mesh-dependent choice. AP4–AP18 provide replacement estimates.
2. A logarithmic parameter pays AP24 and AP29 but the displayed
   deterministic general-cylinder heat budget needs a faster choice.
3. Suppression of \(A_0\) does not suppress the first Gaussian source
   contraction, the physical tensor, or its unknown Ward amplitude.
4. The fixed-\(\lambda\) GS/GC ordinary-variance lower bounds are not
   asserted uniform along this family. There is no contradiction with
   those fixed-parameter statements.
5. The tensor error AP10 is an original-law \(L^2\) estimate, used
   against bounded records after averaging. It is not a bound under
   arbitrary changed laws.
6. AP2 and AP24 identify an unproved physical response; neither proves
   its vanishing. Signed SCT shells, the original one-bump/M premise,
   one fixed pure power, all-real-mesh field and moment limits,
   non-Gaussianity, scalar OS, smooth kernels and complete Möbius
   covariance remain open.

No numerical checker was run, no exponent was fitted, and no old
finite verification was repeated. A nonauthor should reconstruct the
Gaussian signs and ordered-pair factors, the \(C\)-kernel uniformity,
the rare correlated product AP17–AP18, the two different heat budgets,
and the distinction between projected and full score.

